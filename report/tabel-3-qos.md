# TABEL III — Rata-Rata Hasil Pengukuran QoS

Dihitung otomatis oleh `scripts/parse_qos.py` langsung dari log mentah di `results/raw/`.

> **Catatan Delay**: Kolom `Delay (ms)` menggunakan *One-Way Delay* (`RTT_avg / 2`) pada jalur simetris Leaf-Spine 4×3 agar sejalan dengan ambang standar **ETSI TS 101 329-5 (TIPHON)** dan **ITU-T G.114**. Nilai `rtt_avg_ms` tercatat lengkap di `results/processed/rekap_qos.csv` dan rincian audit per-run di bawah.

| Skenario | Delay (ms) | Throughput (Mbps) | Packet loss (%) | Jitter (ms) | Kategori TIPHON (Delay / Loss / Jitter) | Kategori ITU-T G.114 (Delay) |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| Skenario 1 — Baseline (Normal) | 9.574 | 31.10 | 45.845 | 0.524 | Sangat Bagus (< 150 ms) / Sangat Buruk (> 25%) / Bagus (≤ 75 ms) | Sangat Baik (≤ 150 ms) |
| Skenario 2 — Background Traffic (East-West) | 14.059 | 28.87 | 45.559 | 0.598 | Sangat Bagus (< 150 ms) / Sangat Buruk (> 25%) / Bagus (≤ 75 ms) | Sangat Baik (≤ 150 ms) |
| Skenario 3 — Link Failure (link s5 s1 down) | 20.520 | 29.63 | 44.032 | 0.631 | Sangat Bagus (< 150 ms) / Sangat Buruk (> 25%) / Bagus (≤ 75 ms) | Sangat Baik (≤ 150 ms) |

## Ringkasan Audit Per-Run (`results/raw/`)

- **Skenario 1 — Baseline (Normal)**: Run 1: Tput=27.90 Mbps, Loss=45.297%, Jitter=0.592 ms; Run 2: Tput=41.20 Mbps, Loss=44.365%, Jitter=0.477 ms; Run 3: Tput=24.20 Mbps, Loss=47.872%, Jitter=0.502 ms | **Ping**: Run 1: Delay=12.223 ms (RTT=24.446 ms); Run 2: Delay=8.273 ms (RTT=16.546 ms); Run 3: Delay=8.227 ms (RTT=16.454 ms)
- **Skenario 2 — Background Traffic (East-West)**: Run 1: Tput=30.90 Mbps, Loss=44.344%, Jitter=0.572 ms; Run 2: Tput=30.20 Mbps, Loss=42.715%, Jitter=0.709 ms; Run 3: Tput=25.50 Mbps, Loss=49.619%, Jitter=0.512 ms | **Ping**: Run 1: Delay=13.425 ms (RTT=26.849 ms); Run 2: Delay=15.761 ms (RTT=31.523 ms); Run 3: Delay=12.992 ms (RTT=25.985 ms)
- **Skenario 3 — Link Failure (link s5 s1 down)**: Run 1: Tput=26.40 Mbps, Loss=40.009%, Jitter=0.751 ms; Run 2: Tput=40.60 Mbps, Loss=44.315%, Jitter=0.609 ms; Run 3: Tput=21.90 Mbps, Loss=47.772%, Jitter=0.533 ms | **Ping**: Run 1: Delay=35.644 ms (RTT=71.287 ms); Run 2: Delay=13.200 ms (RTT=26.400 ms); Run 3: Delay=12.715 ms (RTT=25.430 ms)

## Status Log Data Mentah `ping` (`results/raw/*_ping_run*.txt`)

- `results/raw/pingall_verify.txt`: Tersedia (PASS)
- Log `<skenario>_ping_run*.txt`: 9 file valid (baseline=3 file valid, bg_traffic=3 file valid, link_failure=3 file valid)
