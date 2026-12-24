"""Run from the project root with Python >=3.10: python step_benchmark_v1.py test."""
from collections import Counter
from dataclasses import replace
from math import sqrt
from sys import argv

from step_cases_v1 import suite
from step_rules_v1 import detect

LABELS = ('step', 'no_step', 'unknown')


def wilson(k, n):
    z = 1.95996398454
    p = k/n
    d = 1+z*z/n
    m = (p+z*z/(2*n))/d
    r = z*sqrt((p*(1-p)+z*z/(4*n))/n)/d
    return f'{k}/{n} = {p:.1%} (95% Wilson {max(0,m-r):.1%} to {min(1,m+r):.1%})'


def evaluate(split):
    ts = tuple(suite(split))
    assert len({t.group for t in ts}) == len(ts)
    if split == 'test':
        assert Counter(t.ref for t in ts) == {'step':10,'no_step':12,'unknown':8}
    print(f'{split}: {len(ts)} synthetic trajectory groups; no video or humans')
    print('rows = reference; columns = prediction:', *LABELS)
    for method in ('endpoint','sequence'):
        table = Counter()
        reasons = Counter()
        misses = []
        for t in ts:
            a = detect(t.frames, usable_axis=t.usable_axis, method=method)
            # A scene dossier is not an input. Attach distinct narratives to
            # identical coordinates and verify calls give the same result.
            if t.ref == 'step':
                for scene in ('staged retreat','making room'):
                    record = {'scene':scene,'frames':t.frames,'usable_axis':t.usable_axis}
                    assert detect(record['frames'], usable_axis=record['usable_axis'], method=method) == a
            table[t.ref,a.label] += 1
            reasons[a.reason] += 1
            if t.ref != a.label:
                misses.append(f'{t.group} {t.ref}->{a.label} ({a.reason})')
        n = lambda ref: sum(table[ref,p] for p in LABELS)
        print(method)
        for r in LABELS:
            print(' ', r, *(table[r,p] for p in LABELS))
        print(' step recall:      ', wilson(table['step','step'],n('step')))
        print(' false alarms:     ', wilson(table['no_step','step'],n('no_step')))
        known = ('step','no_step')
        print(' known coverage:   ', wilson(sum(table[r,p] for r in known for p in known),sum(map(n,known))))
        print(' correct abstention:', wilson(table['unknown','unknown'],n('unknown')))
        print(' disagreement:', '; '.join(misses) or 'none')
        print(' reasons:', ', '.join(f'{k}={v}' for k,v in sorted(reasons.items())))


def contract_checks():
    t = next(suite('development'))
    fs = t.frames
    classify = lambda frames, ok=True: detect(frames, usable_axis=ok)
    assert classify(fs, False).reason == 'unusable_axis'
    assert classify(fs[:6]).reason == 'too_few_frames'
    assert classify((replace(fs[0], pelvis=float('nan')), *fs[1:])).reason == 'missing_or_invalid_sample'
    assert classify((replace(fs[0], left=(0.,-1.)), *fs[1:])).reason == 'missing_or_invalid_sample'
    assert classify((fs[1], *fs[1:])).reason == 'bad_time_or_gap'
    assert classify((*fs[:4], *fs[6:])).reason == 'bad_time_or_gap'
    assert classify((replace(fs[0], right=None), *fs[1:])).reason == 'missing_or_invalid_sample'
    print('7/7 contract checks passed')


if __name__ == '__main__':
    contract_checks()
    evaluate(argv[1] if len(argv)>1 else 'development')
