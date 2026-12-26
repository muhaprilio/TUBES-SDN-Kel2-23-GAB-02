# Rencana Implementasi — Pengujian Delay (`ping`) untuk Skenario 1, 2, dan 3

## Goal Description
Menambahkan dukungan penuh **pengukuran Delay (`ping`, 3× run per skenario)** untuk **Skenario 1 (*Baseline*)**, **Skenario 2 (*Background Traffic* East-West `25M × 2`)**, dan **Skenario 3 (*Link Failure* `link s5 s1 down`)** agar melengkapi 3 metrik `iperf3` yang sudah selesai diambil (`Throughput`, `Packet Loss`, `Jitter`) menjadi **4 metrik QoS lengkap** sesuai standar **ETSI TS 101 329-5 (TIPHON)** dan **ITU-T G.114**.

Pengujian *delay* dirancang agar **dapat dijalankan dalam 1 sesi VM baru (~3–5 menit) secara mandiri** tanpa perlu mengulang 18 *run* `iperf3` yang datanya sudah terverifikasi di `results/raw/`.

---

## User Review Required

> [!IMPORTANT]
> **Keputusan Metode Nilai Delay di Tabel III & Grafik**
> Perintah `ping` menghasilkan **RTT (*Round-Trip Time*)**, sedangkan standar **ETSI TIPHON** dan **ITU-T G.114** menggunakan **One-Way Delay** (`Delay = RTT_avg / 2` pada jalur simetris Leaf-Spine 4×3).
> - Rencana ini memakai **`Delay = RTT_avg / 2` (ms)** sebagai kolom utama di **Tabel III** dan **`grafik_delay.png`**, sembari tetap menyimpan **`rtt_avg_ms`** di `rekap_qos.csv` dan rincian audit per-run di `report/tabel-3-qos.md` agar transparan saat ditanya dosen.
> - **Silakan beri tahu jika Anda lebih ingin menampilkan nilai `RTT avg` langsung** (tanpa dibagi 2) di Tabel III.

> [!NOTE]
> **Sinkronisasi Aturan 3 Metrik → 4 Metrik**
> Sebelumnya `GEMINI.md` dan `README.md` mengunci 3 metrik QoS (*tanpa kolom Delay*). Dengan penambahan pengujian *delay* ini, keduanya akan diperbarui menjadi **4 metrik QoS (`Delay`, `Throughput`, `Packet Loss`, `Jitter`)** dengan evaluasi **ETSI TIPHON & ITU-T G.114**. Dokumen analisis Bab IV/V (`report/analisis-qos-bab4.md`, `report/analisis-lengkap-keseluruhan.md`) **tidak** akan diisi angka perkiraan — baru diperbarui setelah 9 file `*_ping_run1..3.txt` nyata dari VM tersedia.

---

## Proposed Changes

### 1. Panduan Eksekusi VM Ubuntu (Manual `mininet>` + `| tee`)

#### [MODIFY] [vm_execution_runbook.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/vm_execution_runbook.md)
Menambahkan seksi **Tahap 3C — Pengambilan Data Pengukuran Delay (`ping`, 3 Skenario × 3 Run)** tepat setelah Tahap 3B, yang dapat langsung dijalankan di VM Ubuntu tanpa mengulang tes `iperf3`:
- **Parameter baku `ping`**: `h1 ping -c 20 -i 0.2 10.0.0.5` (20 paket ICMP, interval `0,2 s` ≈ `4 s` per run → 60 sampel per skenario, cukup cepat untuk berjalan di dalam durasi beban latar `18 s` pada Skenario 2).
- **Format file keluaran** (`9` file di `results/raw/`):
  - Skenario 1: `results/raw/baseline_ping_run{1..3}.txt`
  - Skenario 2 (dengan beban latar `h2 → h6` & `h3 → h4` UDP **`-b 25M -t 18`**, identik dengan Skenario 2 `iperf3`): `results/raw/bg_traffic_ping_run{1..3}.txt`
  - Skenario 3 (pasca `link s5 s1 down`, tunggu ~32 s, `ip neigh flush all`, verifikasi `ping -c 4` 0% loss): `results/raw/link_failure_ping_run{1..3}.txt`
- Memperbarui **Tahap 4** & **Langkah Akhir** agar mencantumkan `grafik_delay.png` (4 grafik 300 DPI) dan 9 file `*_ping_run1..3.txt`.

---

### 2. Parser QoS & Generator Tabel III (`4 Metrik + Graceful Fallback`)

#### [MODIFY] [parse_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/parse_qos.py)
- Menambahkan regex parser RTT `ping` Linux (`iputils-ping`):
  ```python
  RTT_RE = re.compile(
      r'(?:rtt|round-trip)\s+min/avg/max/(?:mdev|stddev)\s*=\s*'
      r'([0-9.]+)/([0-9.]+)/([0-9.]+)/([0-9.]+)\s*ms',
      re.IGNORECASE,
  )
  ```
- Menambahkan fungsi `parse_ping_log(path)` yang mengekstrak `rtt_avg_ms`, menghitung `delay_ms = rtt_avg_ms / 2.0`, dan memvalidasi log tidak `100% packet loss`.
- Menambahkan klasifikasi standar:
  - `tiphon_delay_grade(delay_ms)` (**ETSI TS 101 329-5**: `< 150 ms` Sangat Bagus, `150–300 ms` Bagus, `300–450 ms` Sedang, `> 450 ms` Buruk).
  - `itut_delay_grade(delay_ms)` (**ITU-T G.114**: `≤ 150 ms` Sangat Baik, `≤ 400 ms` Dapat Diterima, `> 400 ms` Tidak Dapat Diterima).
- Menambahkan kolom `delay_ms`, `rtt_avg_ms`, `kategori_delay_tiphon`, dan `kategori_delay_itut` ke `results/processed/rekap_qos.csv` dan kolom **`Delay (ms)`** ke `report/tabel-3-qos.md`.
- **Backward-compatible / non-blocking**: Apabila 9 file `*_ping_run1..3.txt` belum diambil di VM, `parse_qos.py` tetap sukses berjalan dengan kolom delay bernilai kosong (`-` di Markdown) dan menampilkan pesan `[INFO]` agar pipeline 3 metrik yang sudah ada tidak patah.

---

### 3. Generator Grafik 300 DPI (`4 Grafik`)

#### [MODIFY] [plot_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/plot_qos.py)
- Menambahkan definisi grafik ke-4:
  - **`results/processed/grafik_delay.png`** — judul `'Delay (One-Way) Rata-Rata per Skenario (±1 SD)'`, sumbu-Y `'Delay (ms)'`, warna `#059669` (hijau emerald), format 3 angka desimal koma ID (`{:.3f}`).
- Menambahkan perhitungan simpangan baku `±1 SD` untuk `delay_ms` dari `results/raw/<skenario>_ping_run*.txt` (`rtt_avg / 2.0`) di fungsi `compute_raw_sds()`.
- **Graceful**: Jika kolom `delay_ms` pada `rekap_qos.csv` masih kosong (belum ada log `ping` dari VM), `plot_qos.py` tetap membuat 3 grafik utama tanpa error dan mencetak `[INFO] Melewati grafik_delay.png (data delay belum tersedia)`.

---

### 4. Sinkronisasi Aturan Workspace & Dokumentasi Utama

#### [MODIFY] [GEMINI.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/GEMINI.md)
- Memperbarui poin 2 pada Bagian 3 (*Prinsip Non-1:1 Differentiation*) dari 3 metrik QoS (*tanpa kolom Delay*) menjadi **4 metrik QoS empiris terukur** (`Delay` via `ping`, `Throughput` via `iperf3` TCP, `Jitter` & `Packet Loss` via `iperf3 -u` UDP; minimal 3× run/skenario) berbasis standar **ITU-T G.114 & ETSI TS 101 329-5 (TIPHON)**.

#### [MODIFY] [README.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/README.md)
- Memperbarui Bagian 2 poin 3 (*Pengukuran Parameter QoS*) dan Bagian 4 (*Checklist Pengumpulan Akhir*) agar mencantumkan `ping` untuk **Delay**, 4 grafik QoS, serta standar **ITU-T G.114 & ETSI TS 101 329-5 (TIPHON)**.

---

## Verification Plan

### Automated Tests (Di Host Windows / VM Ubuntu)
1. **Validasi Sintaks & Logika Parser/Plotter**:
   - Memeriksa tidak ada syntax error atau broken regex pada `scripts/parse_qos.py` dan `scripts/plot_qos.py`, serta memastikan line ending **LF** tanpa BOM tetap terjaga.
   - Uji *backward compatibility* terhadap data `results/raw/` saat ini (sebelum 9 file `*_ping_run*.txt` ada) dan uji unit dengan log `ping` sintetis sementara di folder scratch (bukan di `results/raw/`) untuk memastikan `parse_ping_log()`, `tiphon_delay_grade()`, `itut_delay_grade()`, dan `compute_raw_sds()` menghasilkan angka yang akurat.
2. **Validasi Format Runbook**:
   - Memastikan ke-9 nama file `results/raw/{baseline,bg_traffic,link_failure}_ping_run{1..3}.txt` pada `docs/vm_execution_runbook.md` 100% cocok dengan pola regex `parse_qos.py`.

### Manual Verification (Oleh Pengguna di VM Ubuntu Setelah Rencana Dieksekusi)
1. Jalankan `git pull` di VM Ubuntu (jika sudah di-push) lalu ikuti **Tahap 3C** di `docs/vm_execution_runbook.md` untuk menghasilkan 9 file `results/raw/*_ping_run1..3.txt`.
2. Jalankan:
   ```bash
   sudo chown -R "$USER:$USER" results/
   python3 scripts/parse_qos.py
   python3 scripts/plot_qos.py
   ```
3. Pastikan `report/tabel-3-qos.md` memuat 4 kolom metrik (`Delay`, `Throughput`, `Packet Loss`, `Jitter`) dan `results/processed/grafik_delay.png` (300 DPI) terbentuk dengan rapi.
