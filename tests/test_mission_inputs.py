"""Check the input interface without fixing the design to a particular orbit."""

import math
import unittest

from inputs.mission_analysis import hermes_1, hermes_2


class MissionInputTests(unittest.TestCase):
    def test_same_fields(self):
        names_1 = {key for key in vars(hermes_1) if not key.startswith("_")}
        names_2 = {key for key in vars(hermes_2) if not key.startswith("_")}
        self.assertEqual(names_1, names_2)

    def test_orbit_and_delta_v(self):
        for spacecraft in (hermes_1, hermes_2):
            with self.subTest(spacecraft=spacecraft.__name__):
                for value in (
                    spacecraft.semi_major_axis_km,
                    spacecraft.eccentricity,
                    spacecraft.inclination_deg,
                    spacecraft.raan_deg,
                    spacecraft.argument_periapsis_deg,
                    spacecraft.mean_anomaly_deg,
                    spacecraft.orbital_period_h,
                    spacecraft.total_delta_v_m_s,
                ):
                    self.assertTrue(math.isfinite(value))
                self.assertGreater(spacecraft.semi_major_axis_km, 0)
                self.assertTrue(0 <= spacecraft.eccentricity < 1)
                self.assertTrue(0 <= spacecraft.inclination_deg <= 180)
                self.assertGreater(spacecraft.orbital_period_h, 0)
                self.assertGreaterEqual(spacecraft.total_delta_v_m_s, 0)

    def test_eclipse_data_can_be_pending(self):
        for spacecraft in (hermes_1, hermes_2):
            with self.subTest(spacecraft=spacecraft.__name__):
                for value in (
                    spacecraft.maximum_eclipse_duration_h,
                    spacecraft.eclipses_per_year,
                    spacecraft.total_eclipse_time_per_year_h,
                ):
                    if value is not None:
                        self.assertTrue(math.isfinite(value))
                        self.assertGreaterEqual(value, 0)
