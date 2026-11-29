# Dokumentasi Wiring & Pemetaan Pinout (`docs/hardware/`)

| Sinyal | Pin Mikrokontroler | Tujuan / Perangkat |
| :--- | :---: | :--- |
| `PWM_LEFT` | GPIO 25 | Pin `ENA` Driver Motor L298N |
| `IN1 / IN2` | GPIO 26 / 27 | Arah putaran motor kiri |
| `PWM_RIGHT` | GPIO 32 | Pin `ENB` Driver Motor L298N |
| `IN3 / IN4` | GPIO 33 / 14 | Arah putaran motor kanan |
| `ENC_L_A/B` | GPIO 34 / 35 | Sinyal kuadratur *encoder* roda kiri |
| `ENC_R_A/B` | GPIO 36 / 39 | Sinyal kuadratur *encoder* roda kanan |
