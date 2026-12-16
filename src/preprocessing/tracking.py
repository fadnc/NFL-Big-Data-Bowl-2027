"""Preprocessing for nominally 10 Hz planar tracking."""

import numpy as np
from scipy.signal import savgol_filter


def contiguous_segments(time_ms, xy, step_ms=100):
    """Yield slices with finite coordinates and consecutive timestamps."""
    valid = np.isfinite(time_ms) & np.isfinite(xy).all(axis=1)
    indices = np.flatnonzero(valid)
    if not indices.size:
        return
    breaks = np.flatnonzero(
        (np.diff(indices) != 1) | (np.diff(time_ms[indices]) != step_ms)
    ) + 1
    for segment in np.split(indices, breaks):
        yield slice(segment[0], segment[-1] + 1)


def planar_signal(xy, dt=0.1, window=None):
    """Return positions and velocity from one complete contiguous segment."""
    if window is None:
        return xy.copy(), np.gradient(xy, dt, axis=0, edge_order=2)
    return (
        savgol_filter(xy, window, 3, axis=0, mode="interp"),
        savgol_filter(xy, window, 3, deriv=1, delta=dt, axis=0, mode="interp"),
    )
