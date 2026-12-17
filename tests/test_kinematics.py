"""Data-free regression checks for the tracking and phase-analysis code."""

from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from features.cut_windows import cut_metrics, dagger_phases, detect_cut
from preprocessing.tracking import contiguous_segments, planar_signal


class KinematicsTests(unittest.TestCase):
    def test_constant_velocity_and_straight_path(self):
        time = np.arange(41) / 10
        path = np.column_stack((3 * time, -2 * time))
        for window in (None, 5, 7, 9):
            with self.subTest(window=window):
                position, velocity = planar_signal(path, window=window)
                np.testing.assert_allclose(position, path, atol=1e-12)
                np.testing.assert_allclose(velocity, np.tile([3, -2], (41, 1)), atol=1e-12)
                metrics = cut_metrics(position, velocity, center=20, radius=5, speed_floor=1)
                self.assertAlmostEqual(metrics["M03_speed_retention"], 1)
                self.assertAlmostEqual(metrics["M07_directional_efficiency"], 1)
                self.assertAlmostEqual(metrics["M09_peak_centripetal_acceleration"], 0)
                self.assertIsNone(detect_cut(velocity, 1, margin=11))

    def test_gap_duplicate_and_missing_coordinate_split_segments(self):
        time = np.array([0, 100, 200, 300, 400, 600, 600, 700, 800])
        path = np.zeros((time.size, 2))
        path[2, 0] = np.nan
        segments = [(part.start, part.stop) for part in contiguous_segments(time, path)]
        self.assertEqual(segments, [(0, 2), (3, 5), (5, 6), (6, 9)])

    def test_dagger_order_and_mirror_invariance(self):
        heading = np.r_[np.zeros(15), np.linspace(0, -.9, 4), np.full(13, -.9),
                       np.linspace(-.9, 0, 4), np.zeros(15)]
        velocity = np.column_stack((np.cos(heading), np.sin(heading)))
        entry, exit_, status = dagger_phases(velocity, .5)
        self.assertEqual(status, "assigned_pair")
        self.assertLess(entry, exit_)
        self.assertEqual(dagger_phases(velocity * [1, -1], .5), (entry, exit_, status))

    def test_recovery_remains_missing_if_window_ends_below_threshold(self):
        velocity = np.tile([2., 0.], (41, 1))
        velocity[20:] = [1., 0.]
        path = np.cumsum(velocity, axis=0) / 10
        metrics = cut_metrics(path, velocity, center=20, radius=5, speed_floor=.5)
        self.assertEqual(metrics["recovery_status"], "right_censored")
        self.assertIsNone(metrics["M04_reacceleration_s"])
