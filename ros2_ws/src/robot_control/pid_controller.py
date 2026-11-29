"""Modul pengendali PID sederhana untuk kontrol kecepatan motor robot."""


class PIDController:
    """Pengendali Proportional-Integral-Derivative diskret untuk aktuator motor."""

    def __init__(
        self,
        kp: float = 1.2,
        ki: float = 0.4,
        kd: float = 0.05,
        output_limits: tuple[float, float] = (-100.0, 100.0),
        integral_limit: float | None = 100.0,
    ) -> None:
        if output_limits[0] >= output_limits[1]:
            raise ValueError("Batas bawah output_limits harus lebih kecil dari batas atas.")
        if integral_limit is not None and integral_limit < 0.0:
            raise ValueError("Batas integral_limit tidak boleh negatif.")
        self.kp = float(kp)
        self.ki = float(ki)
        self.kd = float(kd)
        self.min_output, self.max_output = float(output_limits[0]), float(output_limits[1])
        self.integral_limit = None if integral_limit is None else float(integral_limit)
        self.integral = 0.0
        self.prev_error = 0.0

    def reset(self) -> None:
        """Mengatur ulang memori integral dan galat sebelumnya."""
        self.integral = 0.0
        self.prev_error = 0.0

    def compute(self, setpoint: float, measured: float, dt: float) -> float:
        """Menghitung sinyal kendali dengan proteksi saturasi dan anti-windup."""
        if dt <= 0.0:
            raise ValueError("Selang waktu dt harus bernilai positif.")
        error = setpoint - measured
        derivative = (error - self.prev_error) / dt
        candidate_integral = self.integral + error * dt
        if self.integral_limit is not None:
            candidate_integral = max(-self.integral_limit, min(self.integral_limit, candidate_integral))

        raw_output = (self.kp * error) + (self.ki * candidate_integral) + (self.kd * derivative)
        clamped_output = max(self.min_output, min(self.max_output, raw_output))

        # Anti-windup clamping: hentikan integrasi bila keluaran jenuh searah error
        saturating_high = clamped_output >= self.max_output and error > 0.0
        saturating_low = clamped_output <= self.min_output and error < 0.0
        if not (saturating_high or saturating_low):
            self.integral = candidate_integral

        self.prev_error = error
        return clamped_output
