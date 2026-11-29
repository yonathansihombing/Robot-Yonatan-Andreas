# Robot-Yonatan-Andreas

> **Praktikum Version Control System & CI/CD untuk Robotika**  
> **Nama / NIM:** Yonatan Andreas (`4222411028`)  
> **Mata Kuliah:** Version Control dan DevOps untuk Robotika *(Arsitektur Sistem Robot Cerdas — RET502)*  
> **Topik:** *Version Control System dalam Pengembangan Sistem Robot dari Low Level hingga High Level Control*

---

## Ringkasan Proyek

Repositori **monorepo** ini menerapkan standar *Version Control System (Git)*, struktur multi-lapisan sistem robot (*Hardware → Low Level → Mid Level → High Level*), konvensi *Conventional Commits*, alur kerja *GitHub Flow* (`feature/anti-windup` → Pull Request ke `main`), *Continuous Integration* (GitHub Actions), serta rilis bertag `v0.1.0`.

## Struktur Monorepo

```text
Robot-Yonatan-Andreas/
├── hardware/                    # Skematik, Bill of Materials (BOM), & spesifikasi komponen
├── firmware/                    # Low level control: konfigurasi MCU STM32/ESP32
├── ros2_ws/
│   └── src/
│       ├── robot_description/   # Deskripsi geometri & kinematika robot (URDF/Xacro)
│       ├── robot_control/       # Pengendali PID motor + anti-windup & unit test
│       ├── robot_navigation/    # Placeholder konfigurasi navigasi & perencanaan jalur
│       └── robot_perception/    # Placeholder modul persepsi kamera & deteksi objek
├── docker/                      # Dockerfile untuk lingkungan build ROS 2 Jazzy yang reproducible
├── docs/
│   ├── adr/                     # Architecture Decision Records (catatan keputusan teknis)
│   └── hardware/                # Diagram wiring dan pemetaan pinout mikrokontroler
├── .github/workflows/           # Pipeline CI otomatis (GitHub Actions)
├── .gitignore                   # Pengecualian berkas hasil build, cache, rosbag, & biner
├── .gitattributes               # Pelacakan berkas biner 3D (.stl, .dae, .step) via Git LFS
├── CHANGELOG.md                 # Catatan perubahan per versi rilis (SemVer)
└── CONTRIBUTING.md              # Panduan format branch, Conventional Commits, & review PR
```

## Cara Menjalankan Program & Unit Test PID Secara Lokal

```bash
# 1. Clone repositori
git clone https://github.com/yonathansihombing/Robot-Yonatan-Andreas.git
cd Robot-Yonatan-Andreas

# 2. Jalankan seluruh unit test pengendali PID
python3 -m unittest discover -s ros2_ws/src/robot_control -v
```
