# Rencana Sinkronisasi GitHub & Google Drive (`2026-12-26`)

## Goal Description

Menyinkronkan seluruh pembaruan terbaru dari percakapan **Topologi&Analysis** dan **Task Besar Step-by-Step Planning** (termasuk analisis QoS 4 metrik dengan tambahan *Delay* dari `ping`, 2 screenshot bukti uji `ping` otomatis via skrip `scripts/run_qos_tests.py --metric delay` yang baru diunggah, laporan akhir v4 `Laporan_SDN_Kel2_23-GAB-02.docx`, skrip *builder* & pengujian, grafik versi lokal Bahasa Indonesia, dan modul `pox_stp_fix.py`) ke dua tujuan privat:

- **GitHub (Private)**: `https://github.com/muhaprilio/TUBES-SDN-Kel2-23-GAB-02` (remote `origin`, branch `main`, akun `muhaprilio`)
- **Google Drive (Private)**: Folder `TUBES_SDN_Kel2_23-GAB-02` (ID: `11LAca34O35jEKN24squhOyAAm0_IuxwZ`, URL: `https://drive.google.com/drive/folders/11LAca34O35jEKN24squhOyAAm0_IuxwZ`, akun `aprilioarifinganteng@gmail.com`)

Rencana ini disusun sesuai keputusan `/grill-me` yang telah Anda konfirmasi:
1. Draf lama (`report/`) dan `results/backup_results/` dipindahkan ke `.archive/legacy_drafts/` dan ditambahkan ke `.gitignore`.
2. Seluruh **7 percakapan workspace** di `.archive/conversations/` diperbarui dan disinkronkan ke GitHub.
3. Sinkronisasi Google Drive dilakukan secara ***in-place*** pada folder yang ada (`11LAca34O35jEKN24squhOyAAm0_IuxwZ`) tanpa duplikasi file.

---

## User Review Required

> [!IMPORTANT]
> **Rekonsiliasi Git Linear (`git reset --soft origin/main`)**
> Cabang lokal `main` (`ed58772`) saat ini berada 1 commit di belakang `origin/main` (`d0eca5f`, yang berisi unggahan data VM Tahap 1–4). Perintah `git reset --soft origin/main` akan memindahkan `HEAD` ke `d0eca5f` **tanpa mengubah isi *working tree***, sehingga ketiga grafik lokal Bahasa Indonesia (`results/processed/grafik_{jitter,packet_loss,throughput}.png`) tetap dipertahankan (tidak tertimpa versi VM di `d0eca5f`) dan seluruh perubahan tergabung dalam **1 commit linear bersih** tanpa *merge conflict* maupun *force-push*.

> [!WARNING]
> **Pemindahan Draf Lama & `results/backup_results/` ke `.archive/legacy_drafts/`**
> Seluruh draf laporan/paper usang dan folder cadangan `results/backup_results/` akan dipindahkan ke `.archive/legacy_drafts/` (tidak dihapus permanen dari disk lokal), lalu diabaikan oleh `.gitignore` sehingga GitHub dan Google Drive hanya memuat versi final bersih `2026-12-26` (`Laporan_SDN_Kel2_23-GAB-02.docx` v4 + `draft-paper-final-v4.md`). Folder cache `scripts/__pycache__/` akan dihapus.

> [!NOTE]
> **Sinkronisasi Google Drive *In-Place* (Mempertahankan File ID & Izin)**
> Perubahan file yang sudah ada di folder `11LAca34O35jEKN24squhOyAAm0_IuxwZ` akan diperbarui menggunakan `gdrive mutate update <FILE_ID> <local_path>` agar ID, tautan, dan izin berbagi tetap sama. File baru ditambahkan menggunakan `gdrive mutate upload <local_path> --parent <FOLDER_ID>`. Total file di Drive akan berubah dari **93 file** menjadi **115 file** di **13 subfolder** yang sama (`14 update + 22 upload`).

---

## Proposed Changes

### 1. Pembersihan Draf Lama, Bukti Screenshot `ping` Baru & Pembaruan `.gitignore`

- Buat folder `.archive/legacy_drafts/` dan pindahkan **10 item usang** dari `report/` serta **1 folder** dari `results/`:
  - `report/Draft_Laporan_SDN_Kel2_23-GAB-02.docx`
  - `report/Draft_Laporan_SDN_Kel2_23-GAB-02-polished.docx`
  - `report/Laporan_SDN_Kel2_23-GAB-02-v3.docx`
  - `report/Laporan_SDN_Kel2_23-GAB-02.pdf` *(bertanggal 24 Des, pra-Delay)*
  - `report/draft-paper.md`
  - `report/draft-paper-polished.md`
  - `report/draft-paper-polished-v2.md`
  - `report/draft-paper-final-clean.md`
  - `report/draft-paper-final-v3.md`
  - `report/sections/`
  - `results/backup_results/`
- Hapus folder cache `scripts/__pycache__/` (`build_paper_docx.cpython-314.pyc`, `parse_qos.cpython-314.pyc`).
- Tambahkan entri `.archive/legacy_drafts/` ke [`.gitignore`](file:///c:/Users/Pongo/Documents/SDN%20TUBES/.gitignore).
- **Salin 2 screenshot bukti uji `ping`-delay (`2026-12-26`, via `sudo python3 scripts/run_qos_tests.py --metric delay`) ke `diagrams/qos/`**:
  - `media_1798256587168_14f7b90e.png` → `diagrams/qos/s1_s2_ping_delay_runs.png` *(S1 Baseline Run 1–3: `12.223 / 8.273 / 8.227 ms` & S2 BG_Traffic Run 1–3: `13.425 / 15.761 / 12.992 ms`, `0% loss`)*
  - `media_1798256587176_732a27f6.png` → `diagrams/qos/s3_link_failure_ping_delay_runs.png` *(S3 Link_Failure Run 1–3: `35.644 / 13.200 / 12.715 ms`, `0% loss`, failover pulih percobaan `1/6`, + output `parse_qos.py` & `plot_qos.py`)*
- **Perbarui [`diagrams/INVENTORY.md`](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/INVENTORY.md)** untuk mencatat:
  - Kedua screenshot uji `ping`-delay baru tersebut (total menjadi **21 PNG** di `diagrams/qos/`).
  - 9 log `results/raw/*_ping_run*.txt` (`2026-12-26` via `scripts/run_qos_tests.py --metric delay`).
  - `diagrams/gbr1_asli.png` dan `diagrams/gbr6a_s3_recovery.png`.
- Pertahankan seluruh file aktif `2026-12-26`:
  - `diagrams/gbr1_asli.png`, `diagrams/gbr6a_s3_recovery.png`
  - `docs/audit_final_dan_panduan_presentasi.md`
  - `report/Laporan_SDN_Kel2_23-GAB-02.docx` (`1,378,954` byte, v4)
  - `report/analisis-delay-ping.md`, `report/analisis-lengkap-keseluruhan.md`, `report/draft-paper-final-v4.md`
  - `scripts/build_paper_docx.py`

---

### 2. Pembaruan Arsip 7 Percakapan Workspace & `INDEX.md`

- Perbarui skrip `scratch/export_chats.js` untuk mencakup seluruh **7 percakapan workspace** (menambahkan percakapan baru `07_QoSEval_00d52fc9`):
  1. `01_Preparation_86d14273` — *Preparation&brainstorm* (`86d14273-fc12-4492-ac5a-e31234e3ca70`, `transcript.jsonl` + 9 artefak)
  2. `02_Config_d534672a` — *Config* (`d534672a-6f81-4a9b-931c-89883a67bd19`, `transcript.jsonl` + 3 artefak)
  3. `03_Topologi_cd1a0d20` — *Topologi&Analysis* (`cd1a0d20-4dc3-4426-af56-5d1035ee913a`, `transcript.jsonl` + 8 artefak)
  4. `04_TaskBesar_09749dc2` — *Task Besar Step-by-Step Planning* (`09749dc2-469d-4a84-86ad-4ce48976d910`, `transcript.jsonl` + 2 artefak)
  5. `05_BugAudit_3ec79448` — *Pemeriksaan Bug Script Qos* (`3ec79448-19e1-4789-8e2d-981418088fc2`, `transcript.jsonl` + 2 artefak)
  6. `06_Final_de81d9f6` — *Final* (`de81d9f6-4538-46c5-aef8-027236943889`, `transcript.jsonl` + 21 artefak)
  7. `07_QoSEval_00d52fc9` — *SDN Leaf-Spine QoS Evaluation* (`00d52fc9-02aa-43e7-9436-4e1c6db48694`, `transcript.jsonl` + 4 artefak)
- Salin `transcript.jsonl` dan seluruh artefak tingkat atas (kecuali `*.metadata.json`) ke `.archive/conversations/{01..07}_*/`.
- Jalankan `node .../export_chats.js` untuk menyensor secret/token secara aman berbasis `JSON.parse`/`JSON.stringify` (target: exit code `0`, `SECRET_SCAN_HITS=0`; file biner gambar/PDF/RAR dilewati oleh pemindai teks).
- Perbarui `.archive/conversations/INDEX.md` dengan daftar 7 percakapan, ringkasan artefak final `Laporan_SDN_Kel2_23-GAB-02.docx` v4, serta angka QoS 4 metrik terverifikasi (`2026-12-26`):
  - **Delay One-Way (`ping -c 20 -i 0.2 -W 1`, 0% loss)**: S1 `9.574 ms`, S2 `14.059 ms`, S3 `20.520 ms` (steady-state R2–R3 `12.715–13.200 ms`) — *Sangat Bagus / Sangat Baik* (TIPHON / ITU-T G.114).
  - **Throughput TCP (`iperf3`)**: S1 `31.10 Mbps`, S2 `28.87 Mbps`, S3 `29.63 Mbps`.
  - **Packet Loss UDP (`50M`)**: S1 `45.845%`, S2 `45.559%`, S3 `44.032%`.
  - **Jitter UDP**: S1 `0.524 ms`, S2 `0.598 ms`, S3 `0.631 ms`.

---

### 3. Rekonsiliasi Git Linear, Commit & Push ke GitHub

- Jalankan `git reset --soft origin/main` untuk menyelaraskan `HEAD` ke `d0eca5f` tanpa menimpa perubahan lokal (termasuk 3 grafik Bahasa Indonesia).
- Jalankan `git add -A`, lalu audit daftar *staged files* untuk memastikan **tidak ada** file `.archive/legacy_drafts/`, `results/backup_results/`, `__pycache__/`, `.rar`, atau file berukuran > 50 MB.
- Buat commit dengan pesan:
  `feat(report,qos): integrate 4-metric Delay analysis, final v4 DOCX & sync 7 conversation archives`
- Push ke remote: `git push origin main`.

---

### 4. Sinkronisasi *In-Place* ke Google Drive

Buat dan jalankan skrip `scratch/sync_gdrive_20261226.ps1` berbasis `scratch/gdrive_sync_manifest.json` untuk menyinkronkan ke root `11LAca34O35jEKN24squhOyAAm0_IuxwZ` (tidak mengunggah `.archive/`, `.agent/`, `.git/`, maupun `.gitkeep`):

**A. 14 file diperbarui *in-place* (`gdrive mutate update`)**:
- `README.md`
- `controller/start_pox_stp.sh`
- `diagrams/INVENTORY.md`
- `docs/vm_execution_runbook.md`
- `report/ai-usage-log.md`
- `report/analisis-qos-bab4.md`
- `report/tabel-1-pemetaan.md`
- `report/tabel-3-qos.md`
- `results/processed/grafik_jitter.png` *(versi lokal Bahasa Indonesia)*
- `results/processed/grafik_packet_loss.png` *(versi lokal Bahasa Indonesia)*
- `results/processed/grafik_throughput.png` *(versi lokal Bahasa Indonesia)*
- `results/processed/rekap_qos.csv`
- `scripts/parse_qos.py`
- `scripts/plot_qos.py`

**B. 22 file baru diunggah (`gdrive mutate upload --parent <FOLDER_ID>`)**:
- `controller/pox_stp_fix.py` (`1fomHzZjSo1L-CbUGbPYKdlvaY6myZerO`)
- `diagrams/gbr1_asli.png`, `diagrams/gbr6a_s3_recovery.png` (`1rrKBzCFAhS-QpI4-KSQRiZEBnV1IpiKY`)
- `diagrams/qos/s1_s2_ping_delay_runs.png`, `diagrams/qos/s3_link_failure_ping_delay_runs.png` (`1eDYCXrnhf5yr5MyDml_HSrqXd-XVb-nH`)
- `docs/audit_final_dan_panduan_presentasi.md` (`1sAJCvlPcAF13H4QK_lADsJur-vHdNjPo`)
- `report/Laporan_SDN_Kel2_23-GAB-02.docx`, `report/analisis-delay-ping.md`, `report/analisis-lengkap-keseluruhan.md`, `report/draft-paper-final-v4.md` (`1DrDlKmhHEUsIhLAg9CBlIb1YI1dtapKx`)
- `results/processed/grafik_delay.png` (`1OffgX2ll1WCcu2HpYNLfNku3yK9DMBtP`)
- 9× `results/raw/{baseline,bg_traffic,link_failure}_ping_run{1..3}.txt` (`1_L_0KwmO642Zv3_828MfR-vhvDiwUm1z`)
- `scripts/build_paper_docx.py`, `scripts/run_qos_tests.py` (`12rQUDebgOVYKQQlUPSatCYtEENo6roLh`)

Simpan hasil pembaruan ID file ke `scratch/gdrive_sync_manifest.json` (target: `0` gagal).

---

## Verification Plan

Setelah seluruh langkah dijalankan, verifikasi otomatis berikut harus lulus seluruhnya:

1. **Sanitasi arsip percakapan**:
   - Output `node .../export_chats.js` menampilkan exit code `0` dan `SECRET_SCAN_HITS=0`.
   - Seluruh 7 folder `.archive/conversations/01..07_*/` dan `INDEX.md` ada serta valid.
2. **Kebersihan & sinkronisasi Git/GitHub**:
   - `git status -sb` menampilkan `## main...origin/main` (tanpa file *untracked*/kotor yang tidak diinginkan).
   - `git ls-files .archive/legacy_drafts results/backup_results` menghasilkan output kosong.
   - `git log -n 3 --oneline` menunjukkan riwayat linear bersih tepat di atas `d0eca5f`.
   - `diagrams/qos/s1_s2_ping_delay_runs.png` dan `diagrams/qos/s3_link_failure_ping_delay_runs.png` tercatat ter-commit di Git.
3. **Integritas struktur Google Drive**:
   - `gdrive readonly tree 11LAca34O35jEKN24squhOyAAm0_IuxwZ` mengonfirmasi **115 file** di **13 subfolder**, tanpa duplikasi nama file dalam folder yang sama, serta tidak ada `.archive`, `.agent`, `.git`, atau `.gitkeep`.
   - Kedua file `diagrams/qos/s1_s2_ping_delay_runs.png` dan `diagrams/qos/s3_link_failure_ping_delay_runs.png` ada di subfolder `diagrams/qos` Drive.
4. **Dokumentasi hasil**:
   - Perbarui [`walkthrough.md`](file:///C:/Users/Pongo/.gemini/antigravity/brain/d534672a-6f81-4a9b-931c-89883a67bd19/walkthrough.md) dengan hash commit baru, daftar 7 arsip percakapan, tautan Drive, dan bukti verifikasi.
