"""Predeclared synthetic coordinate fixtures; no footage or personal data."""
from dataclasses import dataclass
from math import pi, sin
from random import Random


@dataclass(frozen=True)
class Frame:
    t: float
    left: tuple[float, float] | None  # (forward position, elevation)
    right: tuple[float, float] | None
    pelvis: float | None


@dataclass(frozen=True)
class Trial:
    ref: str
    group: str
    frames: tuple[Frame, ...]
    usable_axis: bool


DEV = ('back', 'quick_back', 'forward', 'lean', 'tap', 'slide', 'spike',
       'occluded', 'camera', 'border')
TEST = ('back', 'back', 'back', 'quick_back', 'quick_back', 'quick_back',
        'small_back', 'small_back', 'small_back', 'small_back',
        'forward', 'forward', 'lean', 'lean', 'tap', 'tap', 'tap', 'slide',
        'slide', 'slide', 'spike', 'spike',
        'occluded', 'occluded', 'camera', 'camera', 'border', 'border',
        'missing_pelvis', 'gap')


def suite(split: str):
    if split not in ('development', 'test'):
        raise ValueError('unknown split')
    test = split == 'test'
    for i, kind in enumerate(TEST if test else DEV):
        group = f'{split}-{i:02d}'
        r = Random((300 if test else 900) + i)
        switch = bool(i % 2)
        baseline = r.uniform(-0.70, 0.70)
        scale = r.uniform(0.93, 1.12)
        speed = r.uniform(0.09, 0.13)
        positive = kind in ('back', 'quick_back', 'small_back')
        ambiguous = kind in ('occluded', 'camera', 'border', 'missing_pelvis', 'gap')
        ref = 'step' if positive else 'unknown' if ambiguous else 'no_step'
        # Simulated path parameters, fixed before adding nuisance to coordinates.
        move = {'back': (-.42,-.24), 'quick_back': (-.32,-.18), 'small_back': (-.265,-.155),
                'forward': (.40,.24), 'lean': (0,-.31), 'tap': (-.38,-.025),
                'slide': (-.34,-.20), 'spike': (0,0), 'border': (-.205,-.135)}
        dx, dp = move.get(kind, (-.41,-.25))
        points = []
        for j in range(10):
            f = max(0., min(1., (j-(4 if kind == 'quick_back' else 2))/(2 if kind == 'quick_back' else 4)))
            p = ((1. - (1. - f)**2) if i % 2 else f*f*(3.-2.*f)) if test else f
            h = (sin(pi*f) * .15) if dx and kind != 'slide' else 0.
            if kind == 'tap' and j > 6:
                p = .5 if j == 7 else 0.
                h = .12 if j == 7 else 0.
            jitter = lambda: r.uniform(-.009,.009)
            a = (baseline + (dx*p + jitter())*scale, max(0., (h+jitter())*scale))
            b = (baseline + (.095+jitter())*scale, max(0., jitter()*scale))
            if kind == 'spike' and j == 6:
                a = (baseline - .60, .19)
            if kind == 'occluded' and 3 <= j <= 6:
                a = None
            z = baseline + (dp*p + jitter())*scale
            if kind == 'missing_pelvis' and j == 1:
                z = None
            if kind == 'gap' and j in (4,5):
                continue
            points.append(Frame(j * speed, b if switch else a, a if switch else b, z))
        yield Trial(ref, group, tuple(points), kind != 'camera')
