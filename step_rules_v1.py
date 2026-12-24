"""Educational coordinate rules; not a vision model or a person assessment."""
from dataclasses import dataclass
from math import isfinite
from statistics import median

FOOT, PELVIS, MARGIN = .205, .125, .028
LIFT, CONTACT = .055, .025


@dataclass(frozen=True)
class Output:
    label: str
    reason: str


def detect(frames, *, usable_axis: bool, method: str = 'sequence') -> Output:
    """Frozen v1 rules: signed ground positions normalized by reference leg length.

    Provide known direction, calibrated/static camera, immutable time order,
    and screened finite inputs. Treat missing data as unknown; no imputation.
    """
    if method not in ('endpoint', 'sequence'):
        raise ValueError('unknown method')
    if usable_axis is not True:
        return Output('unknown', 'unusable_axis')
    fs = tuple(frames)
    if len(fs) < 8:
        return Output('unknown', 'too_few_frames')
    try:
        if not all(isfinite(f.t) and isfinite(f.pelvis) and
                   all(len(p) == 2 and all(isfinite(v) for v in p) and p[1] >= 0
                       for p in (f.left, f.right)) for f in fs):
            return Output('unknown', 'missing_or_invalid_sample')
    except (AttributeError, TypeError, ValueError):
        return Output('unknown', 'missing_or_invalid_sample')
    if not (.65 <= fs[-1].t-fs[0].t <= 1.25) or any(
        not 0 < b.t-a.t <= .19 for a,b in zip(fs,fs[1:])
    ):
        return Output('unknown', 'bad_time_or_gap')
    dp = median(f.pelvis for f in fs[:2]) - median(f.pelvis for f in fs[-2:])
    decisive_feet = []
    near = False
    for side in ('left','right'):
        points = tuple(getattr(f,side) for f in fs)
        start = median(x for x,_ in points[:2])
        end = median(x for x,_ in points[-2:])
        dx = start-end
        grounded = all(h <= CONTACT for _,h in (*points[:2],*points[-2:]))
        if not grounded:
            near = True
            continue
        if ((abs(dx-FOOT) <= MARGIN and dp >= PELVIS-MARGIN) or
            (dx >= FOOT-MARGIN and abs(dp-PELVIS) <= MARGIN)):
            near = True
        if dx > FOOT+MARGIN and dp > PELVIS+MARGIN:
            decisive_feet.append((points,end))
    if method == 'endpoint' and decisive_feet:
        return Output('step', 'rear_foot_and_pelvis_endpoints')
    for points,end in decisive_feet:
        for i,(_,h) in enumerate(points[2:-2], start=2):
            if h >= LIFT and any(
                all(height <= CONTACT and abs(x-end) <= .05 for x,height in points[k:k+2])
                for k in range(i+1,len(points)-1)
            ):
                return Output('step','lift_then_stable_rear_contact')
    if near:
        return Output('unknown', 'near_boundary_or_no_stable_end')
    return Output('no_step', 'no_qualifying_sequence' if decisive_feet else 'no_rear_relocation')
