"""Modul pengendali PID sederhana untuk kontrol kecepatan motor robot."""


class PIDController:
    """Pengendali Proportional-Integral-Derivative diskret untuk aktuator motor."""

    def __init__(self, kp: float = 1.0, ki: float = 0.0, kd: float = 0.0) -> None:
        self.kp = float(kp)
        self.ki = float(ki)
        self.kd = float(kd)
        self.integral = 0.0
        self.prev_error = 0.0

    def reset(self) -> None:
        """Mengatur ulang memori integral dan galat sebelumnya."""
        self.integral = 0.0
        self.prev_error = 0.0

    def compute(self, setpoint: float, measured: float, dt: float) -> float:
        """Menghitung sinyal kendali berdasarkan target, nilai terukur, dan selang waktu dt."""
        error = setpoint - measured
        self.integral += error * dt
        derivative = (error - self.prev_error) / dt
        self.prev_error = error
        return (self.kp * error) + (self.ki * self.integral) + (self.kd * derivative)
