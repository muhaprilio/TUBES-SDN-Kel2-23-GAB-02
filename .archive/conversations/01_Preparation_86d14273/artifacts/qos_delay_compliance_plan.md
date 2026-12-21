# Rencana Penambahan Arsip Data Mentah `ping` (Tetap 3 Metrik QoS Utama)

## Goal Description
Menyelaraskan berkas data mentah proyek terhadap ketentuan PPT Slide 5 (*`Data mentah ping, iperf, capture`*) **tanpa mengubah keputusan terkunci 3 metrik QoS utama** pada [GEMINI.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/GEMINI.md) (`Throughput TCP`, `Jitter UDP`, dan `Packet Loss UDP` via `iperf3`, tanpa kolom Delay pada Tabel III & grafik).

Sesuai hasil diskusi (`/grill-me`), perubahan difokuskan secara minimal hanya pada penambahan perekaman arsip mentah `ping` secara otomatis di `scripts/run_qos_tests.py`, pencatatan status arsip non-blocking di `scripts/parse_qos.py`, serta pembaruan dokumentasi runbook VM.

---

## User Review Required

> [!NOTE]
> **Keputusan Terkunci (Tidak Mengubah `GEMINI.md` maupun `plot_qos.py`)**:
> - **Tabel III** (`report/tabel-3-qos.md`), **`rekap_qos.csv`**, dan **3 grafik 300 DPI** (`scripts/plot_qos.py`) tetap menggunakan **3 metrik QoS utama** (`Throughput`, `Packet Loss`, `Jitter`) tanpa kolom Delay.
> - **Arsip data mentah `ping`** tetap direkam otomatis oleh `scripts/run_qos_tests.py` (`pingall_verify.txt` + 3× run `ping -c 20 -i 0.2 10.0.0.5` per skenario = 10 file `.txt`) agar arsip `TUBES_SDN_Kel2_23-GAB-02.zip` memenuhi ketentuan berkas pendukung PPT Slide 5.
> - Estimasi tambahan waktu di VM sangat ringan: ± 4 detik per run × 9 run = **± 36 detik total**.

---

## Proposed Changes

### 1. Skrip Pengujian & Audit Arsip QoS (`scripts/`)

#### [MODIFY] [run_qos_tests.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/run_qos_tests.py)
- Tambahkan argumen CLI `--ping-count` (default `20`) dan `--ping-interval` (default `0.2`).
- Perbarui `wait_for_connectivity()` agar menyimpan bukti hasil verifikasi `pingall` (`0.0% dropped` + timestamp + ringkasan percobaan) ke **`results/raw/pingall_verify.txt`**.
- Tambahkan helper `run_single_ping(h1, srv_ip, count, interval, out_path)` untuk merekam `ping -c 20 -i 0.2 10.0.0.5` pada setiap `run1..3` di ketiga skenario (`baseline`, `bg_traffic` bersamaan background traffic `70M`, dan `link_failure` pasca failover STP):
  - `results/raw/baseline_ping_run<1|2|3>.txt`
  - `results/raw/bg_traffic_ping_run<1|2|3>.txt`
  - `results/raw/link_failure_ping_run<1|2|3>.txt`
- Total file mentah yang dihasilkan satu kali eksekusi penuh: **28 file** (`1` `pingall_verify.txt` + `9` log arsip `ping` + `18` log `iperf3` TCP/UDP).

```python
# Cuplikan urutan per run di execute_scenario():
for run_idx in range(1, runs + 1):
    for mode in ('ping', 'tcp', 'udp'):
        out_file = (
            os.path.join(RAW_DIR, f'{scenario}_ping_run{run_idx}.txt')
            if mode == 'ping'
            else os.path.join(RAW_DIR, f'{scenario}_iperf_{mode}_run{run_idx}.txt')
        )
        # Background traffic h2->h6 & h3->h4 tetap aktif saat scenario == 'bg_traffic'
        ...
```

#### [MODIFY] [parse_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/parse_qos.py)
- **Tidak menambah kolom Delay** pada `results/processed/rekap_qos.csv` maupun **Tabel III** (`report/tabel-3-qos.md`) — tetap 3 metrik murni (`Throughput (Mbps)`, `Packet loss (%)`, `Jitter (ms)` + klasifikasi ETSI TIPHON).
- Tambahkan fungsi audit non-blocking `summarize_ping_archives()` yang menghitung keberadaan `results/raw/pingall_verify.txt` serta jumlah file `<skenario>_ping_run*.txt` di `results/raw/`, lalu menampilkannya di stdout dan di subbagian catatan audit bawah `report/tabel-3-qos.md` (tidak menyebabkan error bila file arsip `ping` tidak ada).

---

### 2. Dokumentasi Runbook & Log Aktivitas (`docs/`, `report/`)

#### [MODIFY] [vm_execution_runbook.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/vm_execution_runbook.md)
- Perbarui Tahap 3B dan Langkah Akhir agar mencantumkan tambahan 10 file arsip `ping` (`pingall_verify.txt` + `<skenario>_ping_run1..3.txt`) yang ikut dihasilkan otomatis oleh `scripts/run_qos_tests.py`, serta tambahkan catatan bahwa Tabel III & 3 grafik 300 DPI tetap 3 metrik utama.

#### [MODIFY] [ai-usage-log.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/ai-usage-log.md)
- Tambahkan 1 baris log aktivitas penambahan arsip data mentah `ping` pada `scripts/run_qos_tests.py` dan audit arsip pada `scripts/parse_qos.py`.

*(File berikut **tidak diubah**: `GEMINI.md`, `README.md`, `scripts/plot_qos.py`, `.agent/skills/qos-bench-analyzer/SKILL.md`, dan dokumen tim lainnya).*

---

## Verification Plan

### Automated Tests
1. Validasi sintaks Python:
   ```powershell
   python -m py_compile topology/custom_topo.py scripts/run_qos_tests.py scripts/parse_qos.py scripts/plot_qos.py
   ```
2. Validasi guardrail anti-fabrikasi (`parse_qos.py` tetap keluar `exit=1` dengan pesan `[STOP]` saat log `iperf3` mentah di `results/raw/` masih kosong).
3. Unit test terisolasi di direktori temporer (lalu dihapus bersih) untuk memverifikasi:
   - `parse_qos.py` tetap menghasilkan tepat 3 metrik (`Throughput`, `Packet Loss`, `Jitter`) tanpa kolom Delay.
   - `summarize_ping_archives()` melaporkan status ada/tidaknya `pingall_verify.txt` dan `*_ping_run*.txt` secara non-blocking.

### Manual Verification
Di **VM Ubuntu** setelah perubahan di-push:
1. `git pull` di folder repo VM.
2. Terminal 1: `sudo bash controller/start_pox_stp.sh`.
3. Terminal 2: `sudo python3 scripts/run_qos_tests.py` → cek terbentuk **28 file** di `results/raw/` (`pingall_verify.txt`, 9 file `*_ping_run1..3.txt`, 18 file `*_iperf_{tcp,udp}_run1..3.txt`).
4. Jalankan `python3 scripts/parse_qos.py` & `python3 scripts/plot_qos.py` → pastikan `report/tabel-3-qos.md` memuat 3 metrik QoS + catatan status arsip `ping`, dan `results/processed/` memuat 3 grafik PNG 300 DPI.
