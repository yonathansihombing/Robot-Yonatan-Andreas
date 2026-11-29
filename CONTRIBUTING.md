# Panduan Kontribusi (`CONTRIBUTING.md`)

1. **Strategi Branch (`GitHub Flow`)**
   - Branch `main` dijaga agar selalu stabil dan lolos seluruh pemeriksaan CI.
   - Setiap fitur baru atau perbaikan bug wajib dikerjakan pada branch terpisah (`feature/<nama-fitur>` atau `fix/<nama-bug>`).

2. **Format Pesan Commit (`Conventional Commits`)**
   Gunakan pola `tipe(lingkup): deskripsi singkat`:
   - `feat(ctrl): ...` untuk fitur kendali baru
   - `fix(fw): ...` untuk perbaikan bug pada firmware atau driver
   - `tune(ctrl): ...` untuk penyesuaian parameter PID / kalibrasi
   - `test(ctrl): ...` untuk penambahan atau pembaruan unit test
   - `ci(workflow): ...` untuk perubahan pipeline GitHub Actions
   - `docs(repo): ...` untuk dokumentasi arsitektur, README, atau hardware

3. **Prosedur Pull Request & Review**
   - Buka Pull Request ke `main` dan pastikan seluruh *job* CI berstatus hijau.
   - Wajib memperoleh peninjauan dari minimal 1 rekan sebelum melakukan *merge* ke `main`.
