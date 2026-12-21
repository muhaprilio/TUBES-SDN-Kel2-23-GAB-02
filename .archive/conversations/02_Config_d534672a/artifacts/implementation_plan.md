# Implementation Plan — Sinkronisasi `Topologi&Analysis` & Workspace ke GitHub + Google Drive

## Goal Description

Seluruh hasil integrasi dataset retake 1-sesi (`2026-12-21`) dan perapihan workspace dari [Topologi&Analysis](conversation://cd1a0d20-4dc3-4426-af56-5d1035ee913a) saat ini masih tersimpan secara lokal (belum di-commit ke GitHub maupun diunggah ke Google Drive):
- `results/raw/`: 18 log verbatim `iperf3` (`LF`), `pingall_verify.txt`, dan `openflow_capture.pcapng`
- `results/processed/`: `rekap_qos.csv` dan 3 grafik 300 DPI (`grafik_throughput.png`, `grafik_packet_loss.png`, `grafik_jitter.png`)
- `diagrams/`: 9 PNG utama (termasuk `vm_env_specs.png`), `gbr2_rancangan.drawio`, `INVENTORY.md`, dan `diagrams/qos/` (19 PNG unik sesi `2026-12-21`)
- `report/`: `tabel-2-lingkungan.md` (100% terisi), `tabel-3-qos.md`, `analisis-qos-bab4.md`, dan `ai-usage-log.md`
- `references/`: tambahan `MATERI DAN TUGAS SDN-07.docx`, `Pengenalan Mininet-40275.pdf`, `SDN-PERTEMUAN 08.pdf`
- Perapihan: penghapusan file lama/duplikat dari `diagrams/` & `scripts/` ke `.archive/`

Rencana ini menyinkronkan kedua tujuan sesuai pilihan Anda:
1. **GitHub (`muhaprilio/TUBES-SDN-Kel2-23-GAB-02`, Private, `origin/main`)**: seluruh file aktif terbaru `2026-12-21` + pembaruan penuh `.archive/conversations/` untuk **6 percakapan workspace**, sambil mengecualikan `.archive/raw_screenshots/` (13,6 MB) dan `.archive/legacy_diagrams/` melalui `.gitignore`.
2. **Google Drive (`aprilioarifinganteng@gmail.com`, Private)**: membuat folder root baru **`TUBES_SDN_Kel2_23-GAB-02`** berisi **8 folder tim** (`report/`, `results/`, `diagrams/`, `docs/`, `topology/`, `controller/`, `scripts/`, `references/`) + `README.md` (~32,6 MB, tanpa `.archive/`, `.agent/`, `.git/`, maupun `.gitkeep`).

---

## User Review Required

> [!IMPORTANT]
> **Pengecualian `.gitignore` untuk GitHub**
> Folder `.archive/raw_screenshots/` (22 file, **13,6 MB** termasuk arsip `.rar` dan backup dataset `2026-12-20`) serta `.archive/legacy_diagrams/` (2 file diagram usang 5×3) akan ditambahkan ke `.gitignore` agar tetap aman di lokal tetapi tidak membebani repository GitHub. Sementara `.archive/advanced_optional/run_qos_tests.py` (hasil pemindahan dari `scripts/`) dan `.archive/conversations/` (arsip 6 percakapan) tetap masuk GitHub.

> [!IMPORTANT]
> **Izin Tulis & Privasi Google Drive**
> Saat eksekusi unggah ke Google Drive, Antigravity akan meminta persetujuan izin tulis plugin (`gdrive.write({"id":"*"})`). Folder baru **`TUBES_SDN_Kel2_23-GAB-02`** dibuat berstatus **Private** dan tidak akan dibagikan ke publik/email lain sampai Anda memintanya secara eksplisit.

### Matriks Sinkronisasi (GitHub vs Google Drive)

| Folder / File | Ukuran / Isi | GitHub (`origin/main`) | Google Drive (`TUBES_SDN_Kel2_23-GAB-02`) |
| :--- | :--- | :---: | :---: |
| `report/` | 5 file aktif (Tabel I–III, Bab IV, AI log) | Ya | Ya (tanpa `.gitkeep`) |
| `results/` | 24 file aktif (18 log `iperf3`, `pingall_verify.txt`, `.pcapng`, CSV, 3 grafik) | Ya | Ya (tanpa `.gitkeep`) |
| `diagrams/` | 30 file aktif (9 PNG utama, `.drawio`, `INVENTORY.md`, 19 PNG `qos/`) | Ya | Ya (tanpa `.gitkeep`) |
| `docs/` | 9 file (sitasi IEEE, Q&A, runbook VM, blueprint, tracker) | Ya | Ya |
| `topology/` | `custom_topo.py` | Ya | Ya (tanpa `.gitkeep`) |
| `controller/` | `start_pox_stp.sh` | Ya | Ya (tanpa `.gitkeep`) |
| `scripts/` | 5 skrip aktif (`setup_vm_ubuntu.sh`, `parse_qos.py`, `plot_qos.py`, dll.) | Ya | Ya (tanpa `.gitkeep`) |
| `references/` | 17 file (PPT, template DOCX, materi 07/08, 12 PDF paper) | Ya | Ya |
| `README.md` | Panduan utama workspace | Ya | Ya |
| `GEMINI.md` & `.agent/` | Aturan & 4 skill workspace | Ya | Tidak |
| `.archive/conversations/` | Transkrip, `chat_readable.md`, & artefak **6 percakapan** | Ya | Tidak |
| `.archive/advanced_optional/` | `run_qos_tests.py` & skrip opsional | Ya | Tidak |
| `.archive/raw_screenshots/` | 22 file (13,6 MB `.rar` & backup 20 Des) | Tidak (di `.gitignore`) | Tidak |
| `.archive/legacy_diagrams/` | 2 file diagram usang 5×3 | Tidak (di `.gitignore`) | Tidak |
| `.git/` | Metadata Git | — | Tidak |

---

## Proposed Changes

### 1. Git Hygiene & Pengecualian Backup Lokal

#### [MODIFY] `.gitignore`
Tambahkan pengecualian untuk backup screenshot mentah dan diagram lama agar tidak ikut ter-commit ke GitHub:

```diff
 # Browser temp profiles
 chrome_prof/
+
+# Local raw screenshot archives & obsolete diagrams (keep local only)
+.archive/raw_screenshots/
+.archive/legacy_diagrams/
```

---

### 2. Pembaruan Arsip 6 Percakapan Workspace (`.archive/conversations/`)

Melakukan penyalinan terfokus dari direktori brain (1 perintah PowerShell `BypassSandbox: true`), lalu sanitasi JSONL (sensor token/rahasia jika ada) dan pembuatan ulang `chat_readable.md` menggunakan skrip Node.js `export_chats.js` di dalam sandbox:

- #### [MODIFY] `.archive/conversations/01_Preparation_86d14273/`
  Perbarui `transcript.jsonl`, `chat_readable.md`, dan 9 file artefak (`all_10_topologies_visual.html`, `implementation_plan.md`, `qos_delay_compliance_plan.md`, `team_workflow_visual.html`, `timeline_tracker.html`, `topology_matrix_explorer.html`, `topology_preview.html`, `topology_recommendations_plan.md`, `walkthrough.md`).
- #### [MODIFY] `.archive/conversations/02_Config_d534672a/`
  Perbarui `transcript.jsonl`, `chat_readable.md` (snapshot sebelum push), dan `learning_proposal.md`.
- #### [MODIFY] `.archive/conversations/03_Topologi_cd1a0d20/` (*Topologi&Analysis*)
  Perbarui `transcript.jsonl`, `chat_readable.md`, serta 8 file artefak (`gbr2_rancangan.png`, `gbr2_rancangan_4x3.png`, `grafik_jitter_2026-12-21.png`, `grafik_packet_loss_2026-12-21.png`, `grafik_throughput_2026-12-21.png`, `topologi_leaf_spine.html`, `topologi_leaf_spine_rancangan.png`, `walkthrough.md`).
- #### [NEW] `.archive/conversations/04_TaskBesar_09749dc2/`
  Salin `transcript.jsonl`, generate `chat_readable.md`, dan artefak (`implementation_plan.md`, `walkthrough.md`) dari *Task Besar Step-by-Step Planning*.
- #### [NEW] `.archive/conversations/05_BugAudit_3ec79448/`
  Salin `transcript.jsonl`, generate `chat_readable.md`, dan artefak (`implementation_plan.md`, `walkthrough.md`) dari *Pemeriksaan Bug Script Qos*.
- #### [NEW] `.archive/conversations/06_Final_de81d9f6/`
  Salin `transcript.jsonl`, generate `chat_readable.md`, dan artefak (`walkthrough.md`, `grafik_jitter.png`, `grafik_packet_loss.png`, `grafik_throughput.png`) dari *Final*.
- #### [MODIFY] `.archive/conversations/INDEX.md`
  Perbarui ringkasan konteks terkunci agar selaras dengan keputusan akhir saat ini (**4 Spine × 3 Leaf = 7 switch, 12 link**, **POX OpenFlow 1.0 + STP**, **3 metrik QoS + ETSI TIPHON**, hasil retake `2026-12-21`) dan perluas tabel indeks menjadi **6 percakapan**.

---

### 3. Commit & Push ke GitHub (`origin/main`)

1. Jalankan `git add -A` di sandbox, lalu periksa `git status --short` untuk memastikan:
   - Nol file `.rar`, nol `.archive/raw_screenshots/`, nol `.archive/legacy_diagrams/`, nol `__pycache__/`, dan nol file > 50 MB yang ter-stage.
   - Penghapusan `diagrams/perkiraan_topologi_leaf_spine.svg`, `diagrams/topologi_leaf_spine_rancangan.png`, dan `scripts/run_qos_tests.py` tercatat bersih (karena sudah dipindahkan ke `.archive/`).
2. Commit perubahan:
   ```bash
   git commit -m "feat(qos): integrate 2026-12-21 retake dataset, tidy workspace & sync 6 conversation archives"
   ```
3. Push ke `origin main` (`BypassSandbox: true`):
   ```bash
   git push origin main
   ```

---

### 4. Pembuatan Folder & Upload ke Google Drive (`TUBES_SDN_Kel2_23-GAB-02`)

1. Minta izin tulis `gdrive.write({"id":"*"})` melalui `ask_custom_permission` jika perintah `gdrive mutate` pertama diblokir kebijakan plugin.
2. Buat folder root **`TUBES_SDN_Kel2_23-GAB-02`** dan struktur 13 subfolder cermin workspace:
   ```text
   TUBES_SDN_Kel2_23-GAB-02/
   ├── README.md
   ├── report/
   ├── results/
   │   ├── raw/
   │   └── processed/
   ├── diagrams/
   │   └── qos/
   ├── docs/
   ├── topology/
   ├── controller/
   ├── scripts/
   └── references/
       ├── template laporan/
       └── papers/
   ```
3. Buat skrip bantu PowerShell di direktori scratch percakapan (`upload_to_gdrive.ps1`) yang:
   - Membuat folder satu per satu dengan `gdrive mutate mkdir ... --json` dan menyimpan ID folder ke `gdrive_sync_manifest.json`.
   - Mengunggah seluruh file aktif (mengecualikan `.gitkeep`, `~$*`, `__pycache__`) menggunakan `gdrive mutate upload <path> --parent <FOLDER_ID> --json`.
   - Mencatat jumlah file sukses/gagal dan mencetak URL web folder root (`gdrive readonly url <ROOT_ID>`).

*(Catatan: `gdrive_sync_manifest.json` dan `upload_to_gdrive.ps1` disimpan di folder `scratch/` percakapan, bukan di dalam workspace, agar repo & Drive tetap bersih.)*

---

## Verification Plan

### Automated Checks
1. **Sanitasi Arsip Percakapan**:
   - Skrip `export_chats.js` keluar dengan kode `0` dan mencetak `SECRET_SCAN_HITS=0` untuk seluruh 6 folder di `.archive/conversations/`.
2. **Integritas Git & GitHub**:
   - `git status -sb` menampilkan `## main...origin/main` (working tree bersih).
   - `git ls-files .archive/raw_screenshots .archive/legacy_diagrams` mengembalikan kosong.
   - `git log -n 2 --oneline` dan `gh repo view muhaprilio/TUBES-SDN-Kel2-23-GAB-02 --json name,visibility,url,defaultBranchRef` terkonfirmasi `PRIVATE` dan tersinkron.
3. **Integritas Google Drive**:
   - `gdrive readonly count <ROOT_ID>` dan `gdrive readonly tree <ROOT_ID>` mencocokkan jumlah folder (`13` subfolder) dan jumlah file lokal non-`.gitkeep` dari 8 folder tim + `README.md`, dengan nol entri `.archive`, `.agent`, `.git`, atau `.gitkeep`.
   - `gdrive readonly url <ROOT_ID>` menampilkan tautan valid folder Google Drive.

### Manual Verification
- Buka repository GitHub `https://github.com/muhaprilio/TUBES-SDN-Kel2-23-GAB-02` untuk memastikan commit terbaru dan folder `.archive/conversations/` (6 percakapan) sudah tampil.
- Buka tautan Google Drive yang dilaporkan setelah eksekusi, periksa sampel file grafik/laporan, lalu bagikan folder secara manual ke rekan kelompok bila sudah siap.
- Setelah seluruh eksekusi & verifikasi selesai, ringkasan lengkap akan dicatat di `walkthrough.md`.
