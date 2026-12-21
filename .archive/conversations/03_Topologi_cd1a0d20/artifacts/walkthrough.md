# Walkthrough — Integrasi Dataset Retake 1-Sesi (`2026-12-21`) & Perapihan Workspace

Seluruh dataset retake 1-sesi (`2026-12-21 09:09–09:41`) dari `results/skenario test.rar` beserta foto asli susulan **Skenario 3 Run 2 UDP (`09:36`, port `47738`)** telah diintegrasikan penuh ke workspace, disertai perapihan file lama/duplikat dan pengolahan ulang seluruh output Tahap 4 QoS. **Tidak ada `git commit` atau `git push` yang dilakukan** — seluruh perubahan tersimpan lokal untuk Anda tinjau.

---

## 1. Ringkasan Perubahan

| Komponen | Lokasi / File | Hasil |
| :--- | :--- | :--- |
| **Backup Dataset Lama (`2026-12-20`)** | `.archive/raw_screenshots/dataset_2026-12-20_backup/` | **19 file** tersimpan aman (18 log `*_iperf_*.txt` lama + `s3_link_failure_ping_recovery_2026-12-20.png`) |
| **Arsip Sumber & Foto Susulan `s3r2`** | `.archive/raw_screenshots/` | `skenario_test_2026-12-21.rar` dipindahkan keluar dari `results/`; foto asli unggahan user S3 Run 2 UDP dibackup ke `s3r2_udp_2026-12-21_09_36.png` |
| **Perapihan File Lama & Cache** | `.archive/legacy_diagrams/`, `.archive/advanced_optional/` | Dipindahkan: `perkiraan_topologi_leaf_spine.svg`, `topologi_leaf_spine_rancangan.png`, dan `scripts/run_qos_tests.py`; cache `scripts/__pycache__/` & `topology/__pycache__/` dihapus |
| **Screenshot Resmi Tahap 1–3** | `diagrams/*.png` | **9 PNG** (`gbr2_rancangan.png` + 8 bukti termasuk `vm_env_specs.png` baru dari `uname.png`) |
| **Screenshot Resmi Tahap 3B QoS** | `diagrams/qos/*.png` | **19 file unik** 1-sesi `2026-12-21` (18 run TCP/UDP + `s3_link_failure_ping_recovery.png` `09:28`) |
| **Log Mentah Verbatim (`LF`)** | `results/raw/*_iperf_*.txt` | **18 file** ditulis ulang verbatim 100% termasuk `link_failure_iperf_udp_run2.txt` lengkap dengan header `port 47738` |
| **Tabel II Lingkungan (100% Terisi)** | [tabel-2-lingkungan.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/tabel-2-lingkungan.md) | 4 placeholder `[CEK DI VM]` digantikan bukti `vm_env_specs.png` (`Linux 5.15.0-139-generic`, `4 vCPU`, `5,8 GiB RAM`, `Mininet 2.3.1b4`, `iperf3 3.7`) |
| **Rekap CSV, Tabel III & 3 Grafik** | [rekap_qos.csv](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/processed/rekap_qos.csv), [tabel-3-qos.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/tabel-3-qos.md), `results/processed/grafik_*.png` | Dihitung ulang oleh `scripts/parse_qos.py` & `scripts/plot_qos.py` (Python 3.14 `-B`, tanpa membuat `__pycache__`) |
| **Dokumentasi & Jejak Audit** | [INVENTORY.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/INVENTORY.md), [analisis-qos-bab4.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/analisis-qos-bab4.md), [vm_execution_runbook.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/vm_execution_runbook.md), [ai-usage-log.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/ai-usage-log.md) | Diperbarui menyeluruh termasuk statistik deskriptif (Mean/Median/SD/CV), persentase antarskenario eksak, & jejak audit substitusi `s3r2` |

---

## 2. Penanganan Khusus `s3r2` (Jejak Audit Transparan)

- File `s3r2VirtualBox_mininet-ubuntu 20.04_21_12_2026_09_37_48.png` di dalam `.rar` ter-scroll ke atas sehingga menampilkan duplikat **S3 Run 1 UDP (`port 48221`)**. File tersebut dikecualikan dan tetap tersimpan di `.archive/raw_screenshots/skenario_test_2026-12-21.rar`.
- File `ofctls2VirtualBox_mininet-ubuntu 20.04_21_12_2026_09_26_50.png` (duplikat `dump-flows s5` & `s1`) juga dikecualikan karena sudah termuat pada `diagrams/vm_env_specs.png` dan `diagrams/dump_flows.png`.
- Bukti resmi **`diagrams/qos/s3_link_failure_udp_run2.png`** diisi langsung dari foto asli susulan yang Anda unggah (`2026-12-21 09:36`, `port 47738`, `26.8 Mbits/sec`, `0.609 ms`, `28670/64696 (44%)`), sekaligus dibackup permanen ke `.archive/raw_screenshots/s3r2_udp_2026-12-21_09_36.png` dan direkonstruksi lengkap beserta header di `results/raw/link_failure_iperf_udp_run2.txt`.

---

## 3. Hasil Pengolahan QoS Resmi (`2026-12-21`)

| Skenario | Throughput TCP (Mbps) | Packet Loss UDP (%) | Jitter UDP (ms) | Kategori TIPHON (Loss / Jitter) |
| :--- | :---: | :---: | :---: | :--- |
| Skenario 1 — Baseline (Normal) | **31.10** | **45.845** | **0.524** | Sangat Buruk (> 25%) / Bagus (≤ 75 ms) |
| Skenario 2 — Background Traffic (`25M × 2`) | **28.87** | **45.559** | **0.598** | Sangat Buruk (> 25%) / Bagus (≤ 75 ms) |
| Skenario 3 — Link Failure (`link s5 s1 down`) | **29.63** | **44.032** | **0.631** | Sangat Buruk (> 25%) / Bagus (≤ 75 ms) |

### Pratinjau 3 Grafik 300 DPI Terbaru

````carousel
![Throughput TCP Rata-Rata per Skenario](C:/Users/Pongo/.gemini/antigravity/brain/cd1a0d20-4dc3-4426-af56-5d1035ee913a/grafik_throughput_2026-12-21.png)
<!-- slide -->
![Packet Loss UDP Rata-Rata per Skenario](C:/Users/Pongo/.gemini/antigravity/brain/cd1a0d20-4dc3-4426-af56-5d1035ee913a/grafik_packet_loss_2026-12-21.png)
<!-- slide -->
![Jitter UDP Rata-Rata per Skenario](C:/Users/Pongo/.gemini/antigravity/brain/cd1a0d20-4dc3-4426-af56-5d1035ee913a/grafik_jitter_2026-12-21.png)
````

---

## 4. Hasil Verifikasi Otomatis

- `diagrams\*.png`: **9** (sesuai target)
- `diagrams\qos\*.png`: **19** (seluruhnya unik 1-sesi `2026-12-21`)
- `results\raw\*_iperf_*.txt`: **18** (`CRLF` = **0**, seluruhnya format `LF`)
- `results\*.rar`: **0** (dipindahkan ke `.archive\raw_screenshots\`)
- `__pycache__` di `scripts\` & `topology\`: **0**
- Sisa penanda `CEK DI VM` di `report\tabel-2-lingkungan.md`: **0**
- `scripts/parse_qos.py` & `scripts/plot_qos.py`: **exit code 0**, seluruh angka `rekap_qos.csv` dan `tabel-3-qos.md` cocok eksak hingga 3 desimal
- Seluruh 6 file backup/arsip pada `.archive/` terverifikasi ada (`True`)
- Persentase perubahan pada `report/analisis-qos-bab4.md` telah disinkronkan eksak terhadap nilai *unrounded* (`TCP: -7,18% / -4,72% / +2,66%`, `pulih 95,3%`; `Jitter: +14,13% / +20,50% / +5,58%`; `Loss: -0,286 pp / -1,813 pp`)
- Inspeksi visual ketiga grafik 300 DPI: label sumbu Bahasa Indonesia, nilai di atas setiap batang, dan skala sumbu-Y bersih tanpa tumpang tindih.
