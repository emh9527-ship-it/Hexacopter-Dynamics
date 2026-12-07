"""Lightweight sanity checks: python -m unittest discover -s simulation."""
import math
import unittest
import numpy as np
from propeller_kinematics import model, DX_MM, DY_MM, RPM


class TestKinematics(unittest.TestCase):
    def test_constant_radius_and_speed(self):
        r = math.hypot(DX_MM, DY_MM) / 1000
        t = np.linspace(0, 2, 21)
        _, x, y, vx, vy, ax, ay = model(r, RPM, t)
        self.assertTrue(np.allclose(np.hypot(x, y), r))
        self.assertTrue(np.allclose(np.hypot(vx, vy),
                                    r * RPM * 2 * math.pi / 60))
        self.assertTrue(np.allclose(np.hypot(ax, ay),
                                    r * (RPM * 2 * math.pi / 60)**2))

    def test_velocity_perpendicular_to_radius(self):
        r = math.hypot(DX_MM, DY_MM) / 1000
        _, x, y, vx, vy, _, _ = model(r, RPM, np.linspace(0, 1, 20))
        self.assertTrue(np.allclose(x*vx + y*vy, 0, atol=1e-12))

    def test_zero_rpm(self):
        _, _, _, vx, vy, ax, ay = model(0.2, 0, np.array([0, 1]))
        self.assertTrue(np.allclose([vx, vy, ax, ay], 0))


if __name__ == "__main__":
    unittest.main()
