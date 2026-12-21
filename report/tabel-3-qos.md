# TABEL III — Rata-Rata Hasil Pengukuran QoS

Dihitung otomatis oleh `scripts/parse_qos.py` langsung dari log mentah di `results/raw/`.

| Skenario | Throughput (Mbps) | Packet loss (%) | Jitter (ms) | Kategori TIPHON (Loss / Jitter) |
| :--- | :---: | :---: | :---: | :--- |
| Skenario 1 — Baseline (Normal) | 31.10 | 45.845 | 0.524 | Sangat Buruk (> 25%) / Bagus (≤ 75 ms) |
| Skenario 2 — Background Traffic (East-West) | 28.87 | 45.559 | 0.598 | Sangat Buruk (> 25%) / Bagus (≤ 75 ms) |
| Skenario 3 — Link Failure (link s5 s1 down) | 29.63 | 44.032 | 0.631 | Sangat Buruk (> 25%) / Bagus (≤ 75 ms) |

## Ringkasan Audit Per-Run (`results/raw/`)

- **Skenario 1 — Baseline (Normal)**: Run 1: Tput=27.90 Mbps, Loss=45.297%, Jitter=0.592 ms; Run 2: Tput=41.20 Mbps, Loss=44.365%, Jitter=0.477 ms; Run 3: Tput=24.20 Mbps, Loss=47.872%, Jitter=0.502 ms
- **Skenario 2 — Background Traffic (East-West)**: Run 1: Tput=30.90 Mbps, Loss=44.344%, Jitter=0.572 ms; Run 2: Tput=30.20 Mbps, Loss=42.715%, Jitter=0.709 ms; Run 3: Tput=25.50 Mbps, Loss=49.619%, Jitter=0.512 ms
- **Skenario 3 — Link Failure (link s5 s1 down)**: Run 1: Tput=26.40 Mbps, Loss=40.009%, Jitter=0.751 ms; Run 2: Tput=40.60 Mbps, Loss=44.315%, Jitter=0.609 ms; Run 3: Tput=21.90 Mbps, Loss=47.772%, Jitter=0.533 ms

## Status Arsip Data Mentah `ping` (Pendukung Slide 5 — Non-Tabel III)

- `results/raw/pingall_verify.txt`: Tersedia (PASS)
- Arsip `<skenario>_ping_run*.txt`: 0 file valid (baseline=0 file valid, bg_traffic=0 file valid, link_failure=0 file valid)
