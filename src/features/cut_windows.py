"""Exploratory cut detection and planar metrics on contiguous WR tracks."""

import numpy as np
from scipy.signal import find_peaks


def detect_cut(velocity, speed_floor, margin, min_angle_degrees=20):
    """Find the strongest supported heading change over four sample intervals."""
    centers = np.arange(margin, len(velocity) - margin)
    before = velocity[centers - 2]
    after = velocity[centers + 2]
    cross = before[:, 0] * after[:, 1] - before[:, 1] * after[:, 0]
    dot = np.sum(before * after, axis=1)
    angle = np.abs(np.degrees(np.arctan2(cross, dot)))
    valid = (
        (np.linalg.norm(before, axis=1) >= speed_floor)
        & (np.linalg.norm(after, axis=1) >= speed_floor)
        & (angle >= min_angle_degrees)
    )
    if not valid.any():
        return None
    choice = int(np.argmax(np.where(valid, angle, -np.inf)))
    return int(centers[choice]), float(angle[choice])


def cut_metrics(position, velocity, center, radius, speed_floor, dt=0.1):
    """Compute candidate metrics inside an inclusive window around center."""
    start, stop = center - radius, center + radius + 1
    window = slice(start, stop)
    speed = np.linalg.norm(velocity, axis=1)
    derivative = lambda values: np.gradient(values, dt, axis=0, edge_order=2)
    acceleration = derivative(velocity)
    tangential = derivative(speed)[window]
    jerk = derivative(acceleration)[window]
    path = position[window]
    length = np.linalg.norm(np.diff(path, axis=0), axis=1).sum()
    values = speed[window]
    entry, exit_speed = np.median(values[:3]), np.median(values[-3:])
    floor = max(speed_floor, np.finfo(float).eps)
    nadir = radius + int(np.argmin(values[radius:]))
    recoveries = np.flatnonzero(values[nadir + 1:] >= .95 * entry)
    recovery = None
    if entry < floor:
        recovery_status = "low_entry_speed"
    elif values[nadir] >= .95 * entry:
        recovery_status = "no_speed_loss"
    elif recoveries.size:
        recovery_status = "recovered"
        recovery = (1 + int(recoveries[0])) * dt
    else:
        recovery_status = "right_censored"

    moving = values >= floor
    v, a = velocity[window][moving], acceleration[window][moving]
    normal = np.abs(v[:, 0] * a[:, 1] - v[:, 1] * a[:, 0]) / values[moving]
    curvature = normal / values[moving] ** 2
    # Scale curvature by the distance covered at entry speed in one sample.
    adjusted = values[moving] / (1 + curvature * entry * dt)
    squared_jerk = np.sum(jerk ** 2, axis=1)
    return {
        "M01_peak_acceleration": float(max(0., tangential.max())),
        "M02_peak_deceleration": float(max(0., -tangential.min())),
        "M03_speed_retention": float(exit_speed / entry) if entry >= floor else None,
        "M04_reacceleration_s": recovery,
        "M05_curvature_adjusted_speed": float(np.median(adjusted)) if adjusted.size and entry >= floor else None,
        "M06_squared_jerk_integral": float(dt * (squared_jerk[:-1] + squared_jerk[1:]).sum() / 2),
        "M07_directional_efficiency": float(np.linalg.norm(path[-1] - path[0]) / length) if length else None,
        "M09_peak_centripetal_acceleration": float(normal.max()) if normal.size else None,
        "recovery_status": recovery_status,
    }


def dagger_phase_pairs(velocity, speed_floor, *, min_angle=20, min_spacing=13,
                       max_spacing=35, heading_tolerance=15):
    """Identify an ordered pair of opposite turns around a sustained diagonal."""
    margin = 11
    centers = np.arange(margin, len(velocity) - margin)
    speed = np.linalg.norm(velocity, axis=1)
    heading = np.unwrap(np.arctan2(velocity[:, 1], velocity[:, 0]))
    angle = np.degrees(heading[centers + 2] - heading[centers - 2])
    supported = (speed[centers - 2] >= speed_floor) & (speed[centers + 2] >= speed_floor)
    strength = np.where(supported, np.abs(angle), 0.)
    peaks = find_peaks(np.r_[0., strength, 0.], height=min_angle)[0] - 1
    pairs = []
    opposite = spaced = False
    for first in peaks:
        for second in peaks[peaks > first]:
            entry, exit_ = centers[first], centers[second]
            if angle[first] * angle[second] >= 0:
                continue
            opposite = True
            if not min_spacing <= exit_ - entry <= max_spacing:
                continue
            spaced = True
            middle = slice(entry + 3, exit_ - 2)
            relative = np.degrees(heading[middle] - np.median(heading[middle]))
            consistent = (np.abs(relative) <= heading_tolerance) & (speed[middle] >= speed_floor)
            if len(consistent) < 3 or not np.any(consistent[:-2] & consistent[1:-1] & consistent[2:]):
                continue
            pairs.append((float(strength[first] + strength[second]), int(entry), int(exit_)))
    return pairs, (len(peaks) >= 2, opposite, spaced, bool(pairs))


def dagger_phases(velocity, speed_floor, **criteria):
    """Resolve pair candidates, allowing either phase to remain ambiguous."""
    pairs, _ = dagger_phase_pairs(velocity, speed_floor, **criteria)
    if not pairs:
        return None, None, "no_supported_pair"
    score, entry, exit_ = max(pairs, key=lambda pair: pair[0])
    near = [pair for pair in pairs if pair[0] >= .9 * score]
    entry = entry if all(abs(first - entry) <= 2 for _, first, _ in near) else None
    exit_ = exit_ if all(abs(second - exit_) <= 2 for _, _, second in near) else None
    return entry, exit_, "assigned_pair" if entry is not None and exit_ is not None else "competing_pairs"
