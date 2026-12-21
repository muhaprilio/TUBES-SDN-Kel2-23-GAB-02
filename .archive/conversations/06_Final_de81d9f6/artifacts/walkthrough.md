# Walkthrough — Penataan Bukti Simulasi & Penyelesaian Tahap 4 QoS

Seluruh 51 screenshot dari arsip `.rar` telah dirapikan, dideduplikasi (prioritas paling *recent* yang valid), dipetakan sesuai panduan [vm_execution_runbook.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/vm_execution_runbook.md), direkonstruksi verbatim menjadi log mentah di `results/raw/`, dan diolah penuh menjadi **Tabel III**, **3 grafik 300 DPI**, serta **draf analisis Bab IV.A–IV.C**. Tidak ada `git commit` atau `git push` yang dilakukan (tetap lokal untuk Anda tinjau).

---

## 1. Ringkasan Perubahan

| Komponen | Lokasi / File | Hasil |
| :--- | :--- | :--- |
| **Screenshot Utama Tahap 1–3** | `diagrams/*.png` | **7 file** baru (`vm_env_check.png`, `pingall.png`, `pox_stp_status.png`, `wireshark_openflow.png`, `dump_flows.png`, `stp_failover.png`, `stp_failover_ovs.png`) — total 9 PNG termasuk 2 diagram rancangan |
| **Screenshot Tahap 3B (QoS)** | `diagrams/qos/*.png` | **19 file** (S1–S3 × Run 1–3 TCP/UDP + `s3_link_failure_ping_recovery.png`) |
| **Backup Arsip & 25 Duplikat** | `.archive/raw_screenshots/capture ss beserta data log.rar` | Arsip asli dipindahkan aman keluar dari `results/` agar siap dikemas untuk `submission/` |
| **Packet Capture Wireshark** | `results/raw/openflow_capture.pcapng` | Direname dari nama panjang berkarakter unicode (`—`) |
| **Manifest Audit 51 File** | [INVENTORY.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/INVENTORY.md) | Pemetaan lengkap seluruh 51 file (7 + 19 terpilih + 25 diarsipkan beserta alasan deduplikasi) |
| **Log Mentah Verbatim** | `results/raw/` | **18 file** `*_iperf_{tcp,udp}_run{1..3}.txt` (koreksi typo `run1`→`run2` pada S2 `17:31`/`17:33`) + [pingall_verify.txt](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/raw/pingall_verify.txt) |
| **Sinkronisasi `70M` → `25M`** | [run_qos_tests.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/run_qos_tests.py), [vm_execution_runbook.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/vm_execution_runbook.md) | Default `--bg-bw` & perintah manual Skenario 2 diselaraskan menjadi **`25M`** |
| **Tabel II Lingkungan** | [tabel-2-lingkungan.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/tabel-2-lingkungan.md) | Dikunci dengan versi terverifikasi (Ubuntu 20.04, VirtualBox 7.2.20, OVS `2.13.8`, POX `0.8.0 halosaur`, `iputils-ping`, Wireshark/tshark `3.2.3-1`); sisa 4 `[CEK DI VM]` |
| **Output Tahap 4 (CSV & Tabel III)** | [rekap_qos.csv](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/processed/rekap_qos.csv), [tabel-3-qos.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/tabel-3-qos.md) | Dihasilkan otomatis oleh `scripts/parse_qos.py` |
| **3 Grafik Batang 300 DPI** | `results/processed/grafik_*.png` | Dihasilkan oleh `scripts/plot_qos.py` via `matplotlib 3.11.2` |
| **Analisis Bab IV & Tracker** | [analisis-qos-bab4.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/analisis-qos-bab4.md), [ai-usage-log.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/ai-usage-log.md), [README.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/README.md) | Draf Bab IV.A–IV.C (ETSI TIPHON), +1 baris log AI, dan checklist Fase 3 ditandai selesai |

---

## 2. Ringkasan Hasil Pengukuran QoS (Tabel III)

| Skenario | Throughput (Mbps) | Packet Loss (%) | Jitter (ms) | Kategori TIPHON (Loss / Jitter) |
| :--- | :---: | :---: | :---: | :--- |
| Skenario 1 — Baseline (Normal) | **39.50** | **16.118** | **0.719** | Buruk (≤ 25%) / Bagus (≤ 75 ms) |
| Skenario 2 — Background Traffic (East-West, `25M × 2`) | **36.10** | **11.152** | **147.197** | Sedang (≤ 15%) / Buruk (≤ 225 ms) |
| Skenario 3 — Link Failure (`link s5 s1 down`) | **63.80** | **4.451** | **0.234** | Sedang (≤ 15%) / Bagus (≤ 75 ms) |

---

## 3. Visualisasi Grafik QoS (300 DPI)

````carousel
![Throughput TCP Rata-Rata per Skenario (300 DPI)](C:/Users/Pongo/.gemini/antigravity/brain/de81d9f6-4538-46c5-aef8-027236943889/grafik_throughput.png)
<!-- slide -->
![Packet Loss UDP Rata-Rata per Skenario (300 DPI)](C:/Users/Pongo/.gemini/antigravity/brain/de81d9f6-4538-46c5-aef8-027236943889/grafik_packet_loss.png)
<!-- slide -->
![Jitter UDP Rata-Rata per Skenario (300 DPI)](C:/Users/Pongo/.gemini/antigravity/brain/de81d9f6-4538-46c5-aef8-027236943889/grafik_jitter.png)
````

---

## 4. Hasil Verifikasi

- **Kelengkapan Berkas**: `diagrams\*.png` = `9`, `diagrams\qos\*.png` = `19`, `results\raw\*_iperf_*.txt` = `18`, `openflow_capture.pcapng` = `True`, `pingall_verify.txt` = `True`, `.archive\raw_screenshots\capture ss beserta data log.rar` = `True`, `results\capture ss beserta data log.rar` sudah tidak ada (`True`).
- **Eksekusi `parse_qos.py` & `plot_qos.py`**: Keduanya keluar dengan exit code `0`, `pingall_verify=OK`, dan nilai rata-rata cocok persis dengan bukti screenshot.
- **Kualitas Skrip & Konsistensi**:
  - `python3.14.exe -m py_compile scripts/run_qos_tests.py scripts/parse_qos.py scripts/plot_qos.py` → exit code `0`.
  - Pencarian `70M` pada `scripts/run_qos_tests.py` dan `docs/vm_execution_runbook.md` → `0` kecocokan tersisa.
  - Akhiran baris ketiga skrip Python → murni `LF` (`has CRLF: False`).
- **Status Git**: Seluruh perubahan masih lokal (belum di-commit / di-push) sesuai preferensi Anda.
