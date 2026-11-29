"""Unit test otomatis untuk modul PIDController pada ros2_ws/src/robot_control."""

import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from pid_controller import PIDController


class TestPIDController(unittest.TestCase):
    """Menguji respons kendali dasar, saturasi aktuator, dan validasi masukan."""

    def test_positive_error_produces_positive_output(self) -> None:
        pid = PIDController(kp=2.0, ki=0.0, kd=0.0)
        out = pid.compute(setpoint=10.0, measured=4.0, dt=0.1)
        self.assertAlmostEqual(out, 12.0)

    def test_output_clamped_to_actuator_limits(self) -> None:
        pid = PIDController(kp=50.0, ki=0.0, kd=0.0, output_limits=(-100.0, 100.0))
        self.assertEqual(pid.compute(setpoint=10.0, measured=0.0, dt=0.1), 100.0)
        self.assertEqual(pid.compute(setpoint=-10.0, measured=0.0, dt=0.1), -100.0)

    def test_step_response_converges_to_setpoint(self) -> None:
        pid = PIDController(kp=1.2, ki=0.4, kd=0.05, output_limits=(-100.0, 100.0))
        velocity = 0.0
        setpoint = 5.0
        dt = 0.05
        for _ in range(400):
            control = pid.compute(setpoint=setpoint, measured=velocity, dt=dt)
            # Simulasi plant motor orde-1 hingga kondisi tunak (steady state)
            velocity += (0.5 * control - 0.4 * velocity) * dt
        self.assertAlmostEqual(velocity, setpoint, delta=0.05)

    def test_non_positive_dt_raises_value_error(self) -> None:
        pid = PIDController()
        with self.assertRaises(ValueError):
            pid.compute(setpoint=1.0, measured=0.0, dt=0.0)
        with self.assertRaises(ValueError):
            pid.compute(setpoint=1.0, measured=0.0, dt=-0.05)

    def test_reset_clears_integral_and_derivative_state(self) -> None:
        pid = PIDController(kp=1.0, ki=1.0, kd=0.5)
        pid.compute(setpoint=5.0, measured=0.0, dt=0.1)
        pid.reset()
        self.assertEqual(pid.integral, 0.0)
        self.assertEqual(pid.prev_error, 0.0)

    def test_anti_windup_stops_integral_growth_when_saturated(self) -> None:
        pid = PIDController(kp=2.0, ki=1.0, kd=0.0, output_limits=(-10.0, 10.0), integral_limit=50.0)
        for _ in range(30):
            out = pid.compute(setpoint=100.0, measured=0.0, dt=0.1)
            self.assertEqual(out, 10.0)
        # Karena keluaran jenuh terus searah error positif, integral tidak boleh membengkak
        self.assertEqual(pid.integral, 0.0)

    def test_integral_limit_clamps_accumulator_even_before_saturation(self) -> None:
        pid = PIDController(kp=0.1, ki=0.5, kd=0.0, output_limits=(-100.0, 100.0), integral_limit=2.0)
        for _ in range(25):
            pid.compute(setpoint=10.0, measured=0.0, dt=0.2)
        self.assertLessEqual(pid.integral, 2.0)


if __name__ == "__main__":
    unittest.main()
