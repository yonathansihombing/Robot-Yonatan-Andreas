"""Modul pengendali PID sederhana untuk kontrol kecepatan motor robot."""


class PIDController:
    """Pengendali Proportional-Integral-Derivative diskret untuk aktuator motor."""

    def __init__(
        self,
        kp: float = 1.2,
        ki: float = 0.4,
        kd: float = 0.05,
        output_limits: tuple[float, float] = (-100.0, 100.0),
    ) -> None:
        if output_limits[0] >= output_limits[1]:
            raise ValueError("Batas bawah output_limits harus lebih kecil dari batas atas.")
        self.kp = float(kp)
        self.ki = float(ki)
        self.kd = float(kd)
        self.min_output, self.max_output = float(output_limits[0]), float(output_limits[1])
        self.integral = 0.0
        self.prev_error = 0.0

    def reset(self) -> None:
        """Mengatur ulang memori integral dan galat sebelumnya."""
        self.integral = 0.0
        self.prev_error = 0.0

    def compute(self, setpoint: float, measured: float, dt: float) -> float:
        """Menghitung sinyal kendali terbatasi berdasarkan target, nilai terukur, dan dt."""
        if dt <= 0.0:
            raise ValueError("Selang waktu dt harus bernilai positif.")
        error = setpoint - measured
        self.integral += error * dt
        derivative = (error - self.prev_error) / dt
        self.prev_error = error
        raw_output = (self.kp * error) + (self.ki * self.integral) + (self.kd * derivative)
        return max(self.min_output, min(self.max_output, raw_output))
