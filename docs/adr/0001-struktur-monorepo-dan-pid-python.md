# ADR-0001: Struktur Monorepo dan Implementasi Awal PID Berbasis Python

- **Status:** Disetujui
- **Tanggal:** 2026-11-29

## Konteks
Proyek robotika memadukan lapisan *hardware*, *firmware*, navigasi ROS 2, dan persepsi dalam satu siklus pengembangan tim kecil.

## Keputusan
1. Menggunakan pola **Monorepo** sesuai Contoh 5.2 agar seluruh perubahan antar-lapisan selalu tersinkronisasi dalam satu riwayat *commit*.
2. Mengimplementasikan modul `PIDController` dalam bahasa Python agar mudah dijalankan, dibaca, dan diuji otomatis di *pipeline* CI tanpa kompilasi silang perangkat keras.

## Konsekuensi
Setiap penambahan fitur kendali wajib disertai unit test di `ros2_ws/src/robot_control/` serta melalui Pull Request dan pengecekan CI sebelum masuk ke `main`.
