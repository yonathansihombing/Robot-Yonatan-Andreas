# Changelog

Semua perubahan penting pada proyek **Robot-Yonatan-Andreas** dicatat mengacu pada standar *Semantic Versioning* (`MAJOR.MINOR.PATCH`).

## `[v0.1.0]` - Rilis Awal Praktikum
### Ditambahkan
- Struktur monorepo robotika lengkap (`hardware/`, `firmware/`, `ros2_ws/src/`, `docker/`, `docs/`, `.github/workflows/`).
- Konfigurasi `.gitignore` dan `.gitattributes` (dukungan Git LFS untuk mesh CAD).
- Implementasi modul pengendali motor `PIDController` beserta batas saturasi aktuator dan fitur *anti-windup* integrator.
- Suite unit test otomatis respons *step*, batas keluaran, dan pencegahan *integral windup*.
- Pipeline CI GitHub Actions (`.github/workflows/robot-ci.yml`) untuk verifikasi sintaks, validasi YAML, dan unit test otomatis pada setiap *push* dan *Pull Request*.
