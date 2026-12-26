# Walkthrough — Sinkronisasi GitHub & Google Drive (`2026-12-21`)

Seluruh hasil integrasi dataset retake 1-sesi (`2026-12-21`) dan perapihan workspace dari [Topologi&Analysis](conversation://cd1a0d20-4dc3-4426-af56-5d1035ee913a) beserta arsip lengkap **6 percakapan workspace** telah berhasil disinkronkan ke **GitHub** dan **Google Drive**.

---

## 1. Hasil Sinkronisasi

| Platform | Tujuan / Tautan | Status & Ringkasan |
| :--- | :--- | :--- |
| **GitHub** | https://github.com/muhaprilio/TUBES-SDN-Kel2-23-GAB-02 | **`PRIVATE`**, branch `main` (`origin/main`), commit **`4986625`** (`100 files changed, 6262 insertions(+), 512 deletions(-)`) |
| **Google Drive** | https://drive.google.com/drive/folders/11LAca34O35jEKN24squhOyAAm0_IuxwZ | **`Private`**, folder root **`TUBES_SDN_Kel2_23-GAB-02`** (`9` item root: `README.md` + `8` folder tim; total **`13` subfolder** & **`93` file**, `0` gagal) |

---

## 2. Perubahan yang Dilakukan

1. **Git Hygiene (`.gitignore`)**:
   - Menambahkan `.archive/raw_screenshots/` dan `.archive/legacy_diagrams/` ke [.gitignore](file:///c:/Users/Pongo/Documents/SDN%20TUBES/.gitignore) agar backup arsip `.rar`, dataset `2026-12-20`, dan diagram lama 5×3 tetap tersimpan lokal tanpa membebani repository GitHub.
2. **Pembaruan Arsip 6 Percakapan (`.archive/conversations/`)**:
   - Disalin, disanitasi token/rahasia (via `export_chats.js`), diekspor ke `chat_readable.md`, dan dirangkum di [INDEX.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/.archive/conversations/INDEX.md):
     - `01_Preparation_86d14273/` — `653` baris transkrip, `100` turn (`9` artefak)
     - `02_Config_d534672a/` — `193` baris transkrip, `14` turn (`2` artefak, snapshot sebelum push)
     - `03_Topologi_cd1a0d20/` (*Topologi&Analysis*) — `408` baris transkrip, `66` turn (`8` artefak)
     - `04_TaskBesar_09749dc2/` — `547` baris transkrip, `55` turn (`2` artefak)
     - `05_BugAudit_3ec79448/` — `103` baris transkrip, `20` turn (`2` artefak)
     - `06_Final_de81d9f6/` — `208` baris transkrip, `10` turn (`4` artefak)
3. **Commit & Push ke GitHub (`origin/main`)**:
   - Menyimpan seluruh dataset `2026-12-21` (`results/raw/`, `results/processed/`, `diagrams/`, `diagrams/qos/`, `report/`), materi referensi baru (`references/`), serta penghapusan file duplikat/lama yang dipindahkan ke `.archive/`.
   - Commit: `4986625 feat(qos): integrate 2026-12-21 retake dataset, tidy workspace & sync 6 conversation archives` (`7aa2e5f..4986625 main -> main`).
4. **Pembuatan Folder & Upload ke Google Drive**:
   - Membuat folder **`TUBES_SDN_Kel2_23-GAB-02`** (ID: `11LAca34O35jEKN24squhOyAAm0_IuxwZ`) beserta 13 subfolder cermin untuk 8 folder tim: `report/`, `results/` (`raw/`, `processed/`), `diagrams/` (`qos/`), `docs/`, `topology/`, `controller/`, `scripts/`, dan `references/` (`template laporan/`, `papers/`), ditambah `README.md`.
   - Seluruh **93 file** aktif (tanpa `.archive/`, `.agent/`, `.git/`, maupun `.gitkeep`) berhasil diunggah (`uploaded=93 skipped=0 failed=0`).
   - Manifest ID folder/file disimpan di direktori scratch (`gdrive_sync_manifest.json`) agar unggahan ulang di masa depan dapat berjalan idempoten.

---

## 3. Hasil Verifikasi

- **Sanitasi Transkrip**: `node export_chats.js` → exit `0`, **`SECRET_SCAN_HITS=0`**.
- **Pre-commit Check**: `STAGED_CLEAN`, `NO_LARGE_STAGED`.
- **Git & GitHub**:
  - `git status -sb` → `## main...origin/main` (working tree bersih).
  - `git ls-files .archive/raw_screenshots .archive/legacy_diagrams` → `EMPTY_OK`.
  - `gh repo view muhaprilio/TUBES-SDN-Kel2-23-GAB-02 --json name,visibility,url,defaultBranchRef` → `PRIVATE`, `main`.
- **Google Drive**:
  - `gdrive readonly count 11LAca34O35jEKN24squhOyAAm0_IuxwZ` → `Total items in folder ...: 9`.
  - `gdrive readonly tree 11LAca34O35jEKN24squhOyAAm0_IuxwZ` → `TREE_CLEAN_OK` (seluruh 13 subfolder dan 93 file sesuai, nol `.archive`, `.agent`, `.git`, `.gitkeep`).

---

## 4. Tindak Lanjut Opsional
- Folder Google Drive masih berstatus **Private** — Anda dapat langsung membuka tautan di atas untuk membagikannya secara manual ke rekan kelompok (email/viewer/editor).
- Untuk mengambil pembaruan terbaru dari GitHub di perangkat lain/VM: `git pull origin main`.
