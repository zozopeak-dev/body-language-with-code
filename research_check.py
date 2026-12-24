"""One offline entrypoint for the repository's two independent experiments."""
import argparse
import sys
import unittest

from test_offline import FrozenStepTests, FrozenWristTests, StepInputTests


def main(argv: list[str] | None = None) -> int:
    """Validate options before running any checks and return a process status."""
    parser = argparse.ArgumentParser(description='Check synthetic coordinate experiments; no video or model.')
    parser.add_argument('--experiment', choices=('all', 'wrist', 'step'), default='all')
    args = parser.parse_args(argv)
    groups = []
    if args.experiment in ('all', 'wrist'):
        groups.append(FrozenWristTests)
    if args.experiment in ('all', 'step'):
        groups.extend((StepInputTests, FrozenStepTests))
    checks = unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromTestCase(group) for group in groups)
    result = unittest.TextTestRunner(stream=sys.stdout, verbosity=2).run(checks)
    if result.wasSuccessful():
        print('Synthetic checks only. Not a vision evaluation or a claim about people.')
    return 0 if result.wasSuccessful() else 1


if __name__ == '__main__':
    sys.exit(main())
