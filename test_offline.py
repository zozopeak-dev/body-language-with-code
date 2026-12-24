"""Independent checks for the frozen synthetic experiments; no external inputs."""
import hashlib
import io
import json
import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from dataclasses import replace
from pathlib import Path

from step_cases_v1 import suite
from step_rules_v1 import Output, detect

ROOT = Path(__file__).resolve().parent
FROZEN = ('STEP_PROTOCOL_AR.md', 'step_cases_v1.py', 'step_rules_v1.py',
          'step_benchmark_v1.py')


class StepInputTests(unittest.TestCase):
    def setUp(self):
        self.frames = next(suite('development')).frames

    def expect_unknown(self, frames, reason, *, axis=True):
        for method in ('endpoint', 'sequence'):
            with self.subTest(method=method):
                self.assertEqual(detect(frames, usable_axis=axis, method=method),
                                 Output('unknown', reason))

    def test_unusable_axis(self):
        self.expect_unknown(self.frames, 'unusable_axis', axis=False)

    def test_too_few_frames(self):
        self.expect_unknown(self.frames[:7], 'too_few_frames')

    def test_nonfinite_pelvis(self):
        for value in (float('nan'), float('inf'), float('-inf')):
            with self.subTest(value=value):
                self.expect_unknown((replace(self.frames[0], pelvis=value), *self.frames[1:]),
                                    'missing_or_invalid_sample')

    def test_missing_or_invalid_foot(self):
        for value in (None, (0., -1.), (0.,), ('wrong type', 0.), (float('nan'), 0.)):
            with self.subTest(value=value):
                self.expect_unknown((replace(self.frames[0], left=value), *self.frames[1:]),
                                    'missing_or_invalid_sample')

    def test_nonmonotonic_time(self):
        self.expect_unknown((self.frames[1], *self.frames[1:]), 'bad_time_or_gap')
        self.expect_unknown(self.frames[::-1], 'bad_time_or_gap')

    def test_temporal_gap(self):
        self.expect_unknown((*self.frames[:4], *self.frames[6:]), 'bad_time_or_gap')

    def test_eight_valid_samples_are_enough_for_this_step(self):
        eight = (*self.frames[:3], *self.frames[4:7], *self.frames[-2:])
        self.assertEqual(len(eight), 8)
        eight = tuple(replace(f, t=i*.12) for i, f in enumerate(eight))
        self.assertEqual(detect(eight, usable_axis=True).label, 'step')

    def test_threshold_case_abstains(self):
        trial = next(t for t in suite('development') if t.group == 'development-09')
        self.expect_unknown(trial.frames, 'near_boundary_or_no_stable_end')

    def test_scene_description_not_a_detector_input(self):
        expected = Output('step', 'lift_then_stable_rear_contact')
        for scenario in ('scripted retreat', 'making room'):
            with self.subTest(scenario=scenario):
                case = {'frames': self.frames, 'scene': scenario}
                self.assertEqual(detect(case['frames'], usable_axis=True), expected)


class FrozenStepTests(unittest.TestCase):
    def test_frozen_inputs_and_output(self):
        published = (ROOT / 'step_results_v1.txt').read_text(encoding='utf-8')
        output, hashes = published.strip().rsplit('\n\n', 1)
        entries = dict(reversed(line.split(maxsplit=1)) for line in hashes.splitlines())
        self.assertEqual(set(entries), set(FROZEN))
        for name in FROZEN:
            with self.subTest(name=name):
                self.assertEqual(hashlib.sha256((ROOT / name).read_bytes()).hexdigest(),
                                 entries[name])
        # -E ignores PYTHONOPTIMIZE; the archived v1 assertions really run.
        child = subprocess.run([sys.executable, '-E', '-B', str(ROOT / 'step_benchmark_v1.py'), 'test'],
                               cwd=ROOT, capture_output=True, text=True, timeout=15, check=False)
        self.assertEqual(child.returncode, 0, child.stderr)
        self.assertEqual(child.stdout.strip(), output.strip())


class FrozenWristTests(unittest.TestCase):
    def test_notebook_code_and_stored_output(self):
        notebook = json.loads((ROOT / 'body-language-pilot.ipynb').read_text(encoding='utf-8'))
        cells = [cell for cell in notebook['cells'] if cell['cell_type'] == 'code']
        self.assertEqual(len(cells), 1)
        cell = cells[0]
        self.assertEqual([o['output_type'] for o in cell['outputs']], ['stream'])
        self.assertEqual([o['name'] for o in cell['outputs']], ['stdout'])
        expected = ''.join(cell['outputs'][0]['text']).strip()
        self.assertIn('6 / 6 synthetic rule checks passed;', expected)
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            exec(compile(''.join(cell['source']), 'body-language-pilot.ipynb', 'exec', optimize=0), {})
        self.assertEqual(buffer.getvalue().strip(), expected)
