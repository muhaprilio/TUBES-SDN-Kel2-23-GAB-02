# Walkthrough: Persiapan Workspace Tugas Besar SDN

## Perubahan yang Dilakukan
1. **Struktur Direktori Workspace** dibuat di `c:\Users\Pongo\Documents\SDN TUBES\`:
   - `docs/`, `topology/`, `controller/`, `scripts/`, `results/raw/`, `results/processed/`, `diagrams/`, `report/`, `slides/`, dan `submission/` beserta `.gitkeep` pada folder kerja kosong.
   - Folder `references/` (PPT instruksi dan template DOCX) tetap utuh tanpa perubahan.
2. **[README.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/README.md)** dibuat berisi:
   - Ringkasan seluruh ketentuan wajib dari PPT dan template laporan DOCX.
   - Alur kerja bertahap (Fase 1–5) dan panduan setup VM Linux (Mininet, Open vSwitch, Ryu, `iperf3`, `tshark`).
   - Checklist pengumpulan akhir (`TUBES_SDN_Kel<nomor>_<kode kelas>.zip`).
3. **[topology_and_references.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/topology_and_references.md)** dibuat berisi:
   - 3 kandidat topologi **open-access / bebas paywall** (Abilene Network, NSFNET, dan topologi ringkas dari *Internet Topology Zoo*) lengkap dengan tautan unduh langsung.
   - Template **Tabel I Pemetaan Node** (siap diisi setelah memilih topologi).
   - Daftar 10 referensi awal format **IEEE** yang bersifat terbuka/open-access (termasuk PDF arXiv, dataset Topology Zoo & SNDlib, dokumentasi Ryu & OVS, serta standar ITU-T G.114 dan ETSI TIPHON).

## Verifikasi
- Diverifikasi dengan `Get-ChildItem -Recurse -Force` bahwa seluruh direktori, `.gitkeep`, [README.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/README.md), dan [topology_and_references.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/topology_and_references.md) telah terbuat dengan benar.

---

## Pembaruan: Katalog 10 Opsi Paper Sumber All-in-One + Visualisasi Topologi

### Perubahan yang Dilakukan
1. **[topology_recommendations.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/topology_recommendations.md)** disusun ulang untuk **10 opsi paper sumber all-in-one open-access** (masing-masing membahas topologi, emulator Mininet/GNS3, controller, dan pengukuran QoS dalam satu paper utama):
   - **3 Recommended**: NSFNET 14S/21L (İpek et al., 2024 — `arXiv:2409.10512`), 5 Topologi Ryu 10S Ring/Tree (Ramdhani et al., 2021 — *J. FUSE*), Diverse Topologies Tree `(3,3)` 13S / Linear 9S (Hui et al., 2025 — *JARD*).
   - **5 Alternative**: Leaf-Spine 8S/15L (Sultan et al., 2020 — `arXiv:2009.08492`), Scalable Topologies D 6S / E 7S (Jayawardena et al., 2025 — `arXiv:2504.12770`), Denah Jaringan SMKN 3 Bangkalan 1 OVS → ekspansi ≥6S + HTB (Tahir et al., 2022 — *Edutic*), Topologi Tree `tree,4,2` 15S/16H (Eka Pratama & Bakkara, 2021 — *Sisfokom*), Multi-Tenant Edge-Cloud 7S/10L (Shahriar et al., 2024 — `arXiv:2403.15975`).
   - **2 Bonus / Niche**: Fat-Tree $k=4$ 20S/32L (Fawzi & Din, 2024 — *Edelweiss*), IdREN Kampus Indonesia 5–8S (Lahusen et al., 2019 — *IJID*).
   - Dilengkapi **Matriks Perbandingan 10 Opsi** dan **Final Summary & Conclusion** (strategi pendaftaran Plan A / Plan B / Plan C).
2. **[topology_and_references.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/topology_and_references.md)** memuat **17 referensi awal format IEEE open-access** serta **Bagian 4 (Katalog 12 Jurnal Referensi QoS Lengkap)** yang sudah disinkronkan dengan skala switch dan metrik QoS aktual dari masing-masing PDF.
3. **[topology_matrix_explorer.html](file:///C:/Users/Pongo/.gemini/antigravity/brain/86d14273-fc12-4492-ac5a-e31234e3ca70/topology_matrix_explorer.html)** dan **[all_10_topologies_visual.html](file:///C:/Users/Pongo/.gemini/antigravity/brain/86d14273-fc12-4492-ac5a-e31234e3ca70/all_10_topologies_visual.html)** disinkronkan untuk seluruh 10 opsi all-in-one, dilengkapi mode **Detail Topologi**, **Grid Semua (10)**, dan toggle **Simulasi Link Putus** (link putus + rute pemulihan alternatif).

### Verifikasi Pembaruan
- Diverifikasi melalui pengecekan file dan inspeksi PDF langsung pada seluruh paper sumber open-access sehingga jumlah switch, jumlah link, controller asli, dan metrik QoS yang tercatat akurat.

---

## Pembaruan: Skrip Otomasi QoS + Arsip Data Mentah `ping` (Tetap 3 Metrik Utama)

### Perubahan yang Dilakukan
1. **[run_qos_tests.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/run_qos_tests.py)**:
   - Menjalankan otomatis **3 skenario wajib × 3× run** (`baseline`, `bg_traffic` paralel `h2→h6` & `h3→h4` `70M`, dan `link_failure` `link s5 s1 down` pasca-failover STP) untuk `iperf3` TCP & UDP (`-t 15`, `-b 50M`).
   - Menambahkan perekaman arsip data mentah `ping` pendukung PPT Slide 5: `results/raw/pingall_verify.txt` serta `results/raw/<skenario>_ping_run1..3.txt` (`ping -c 20 -i 0.2 10.0.0.5`), menghasilkan total **28 file log mentah** per eksekusi penuh.
2. **[parse_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/parse_qos.py)** & **[plot_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/plot_qos.py)**:
   - Mempertahankan **3 metrik QoS terkunci** (`Throughput`, `Packet Loss`, `Jitter` + klasifikasi **ETSI TIPHON**, tanpa kolom Delay) pada `results/processed/rekap_qos.csv`, `report/tabel-3-qos.md`, dan 3 grafik 300 DPI.
   - Menambahkan fungsi `summarize_ping_archives()` non-blocking di `parse_qos.py` untuk melaporkan status ketersediaan arsip `pingall_verify.txt` & `<skenario>_ping_run*.txt`.
3. **[vm_execution_runbook.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/vm_execution_runbook.md)** & **[ai-usage-log.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/ai-usage-log.md)**:
   - Memperbarui Tahap 3B, Tahap 4, dan Langkah Akhir (daftar 28 file log mentah + perintah manual singkat `mininet>`) serta mencatat 1 baris aktivitas di log penggunaan AI.
   - [GEMINI.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/GEMINI.md) dan `scripts/plot_qos.py` tetap utuh sesuai keputusan 3 metrik.

### Validasi
- `python -m py_compile topology/custom_topo.py scripts/run_qos_tests.py scripts/parse_qos.py scripts/plot_qos.py`: **PASS** (`4` file).
- Guardrail anti-fabrikasi `python scripts/parse_qos.py` saat `results/raw/` belum memiliki log `iperf3`: **PASS** (`exit=1`, `[STOP] Log baseline (tcp) di results/raw/ baru ditemukan 0 file; minimal 3 run wajib tersedia.`).
- Unit test terisolasi pada `parse_tcp_log`, `parse_udp_log`, dan `summarize_ping_archives`: **PASS** (`pingall=True, ping_files=9, tcp=90.4 Mbps, jitter=0.145 ms, loss=0.018%`, termasuk pengujian non-blocking saat folder kosong).
