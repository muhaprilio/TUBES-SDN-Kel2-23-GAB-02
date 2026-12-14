---
name: qos-bench-analyzer
description: Merancang skrip otomasi pengujian QoS (ping & iperf/iperf3) minimal 3x pengulangan per skenario, mem-parse log mentah dari results/raw/, menghitung rata-rata untuk Tabel III dan results/processed/, menghasilkan grafik 300 DPI, dan menyusun analisis berbasis standar QoS.
---

# Ruang Lingkup
- **Gunakan saat:** Menyiapkan skenario & skrip pengujian QoS, mengolah log mentah `ping`/`iperf`/`iperf3`, mengisi Tabel III, menyimpan rekap/grafik di `results/processed/`, atau menulis analisis Bagian IV.B dan IV.C.
- **JANGAN gunakan saat:** Membuat skrip topologi Mininet (gunakan `mininet-topo-builder`) atau menulis Pendahuluan/Tinjauan Pustaka (gunakan `ieee-paper-drafter`).

# Input Gate (Wajib Ada Sebelum Eksekusi)
Tentukan mode kerja terlebih dahulu:
- **Mode A (Persiapan & Skrip Uji):** Wajib tahu daftar skenario (mendukung 3 skenario standar maupun 4 skenario diferensiasi: Skenario 1 Baseline/Normal, Skenario 2A Background Traffic Tanpa QoS, Skenario 2B Background Traffic + OVS HTB QoS Queue [opsional], dan Skenario 3 Link/Spine Failure + pengukuran *STP recovery time*), host Server & Client, durasi uji (detik), dan target bandwidth UDP untuk uji jitter & packet loss.
- **Mode B (Parsing, Grafik & Analisis):** Wajib ada file log mentah di folder `results/raw/` minimal 3 pengulangan (`run1`, `run2`, `run3`) per skenario. **Jika file belum ada, BERHENTI dan minta pengguna menjalankan Mode A terlebih dahulu.**

# Prosedur Eksekusi Deterministik

## Mode A: Persiapan Skenario & Skrip Otomasi
1. Buat skrip pengujian di `scripts/run_qos_tests.py` (atau `.sh`) dengan konvensi penamaan log baku di `results/raw/`:
   - `results/raw/<skenario>_ping_run<1|2|3>.txt`
   - `results/raw/<skenario>_iperf_tcp_run<1|2|3>.txt` (untuk Throughput)
   - `results/raw/<skenario>_iperf_udp_run<1|2|3>.txt` (untuk Jitter & Packet Loss)
   - `results/raw/<skenario>_recovery_ping_run<1|2|3>.txt` (opsional, untuk mencatat *STP recovery time* via `ping -i 0.2` saat link/spine failure)
2. Pastikan setiap skenario dijalankan **minimal 3 kali pengulangan** dengan jeda cooldown 3–5 detik antar-run agar buffer bersih.
3. Dokumentasikan perintah persis, durasi, jumlah paket `ping` (mis. `-c 30` atau `-c 50`), dan peran server/client untuk bahan Bagian III.C.

## Mode B: Parsing Log Mentah, Tabel III, Grafik & Analisis
1. **Validasi Log:** Periksa semua file di `results/raw/`. Pastikan setiap skenario memiliki >= 3 run yang utuh (tidak error/kosong).
2. **Ekstraksi & Perhitungan (`scripts/parse_qos.py`):**
   - Tulis skrip parser Python yang membaca langsung file di `results/raw/` (tanpa hardcode angka).
   - Hitung rata-rata dari seluruh run per skenario mengacu pada rumus baku template:
     - Persamaan (1): `Throughput = D / t` (Mbps)
     - Persamaan (2): `Packet loss = (Pk - Pt) / Pk * 100%` (%)
     - Persamaan (3): `Delay = Σd / N` (ms)
     - Jitter (ms): diambil dari hasil UDP `iperf`/`iperf3`.
   - Format seluruh angka menjadi 2 desimal (kecuali jika packet loss sangat kecil, tampilkan hingga 3 desimal agar tidak terpotong menjadi `0.00%`).
   - Simpan tabel rekap rata-rata ke `results/processed/rekap_qos.csv` untuk arsip olah data.
3. **Output Tabel III (`report/tabel-3-qos.md`):**
   - Gunakan struktur kolom wajib:
     `| Skenario | Delay (ms) | Throughput (Mbps) | Packet loss (%) | Jitter (ms) |`
   - Sertakan lampiran ringkasan angka per-run (`run1`, `run2`, `run3`) di bagian komentar/catatan bawah agar bisa diaudit saat tanya jawab.
4. **Generasi Grafik (`scripts/plot_qos.py`):**
   - Buat grafik batang/garis terpisah per parameter (Delay, Throughput, Packet Loss, Jitter) menggunakan `matplotlib`.
   - Spesifikasi wajib: resolusi `300 DPI`, label sumbu berbahasa Indonesia lengkap dengan satuan, nilai angka ditampilkan di atas setiap batang, simpan ke `results/processed/grafik_<parameter>.png`.
5. **Penyusunan Poin Analisis (Bagian IV.C):**
   - Bandingkan performa antarskenario secara kuantitatif (persentase naik/turun).
   - Jika Skenario 2A (Tanpa QoS) dan 2B (OVS HTB QoS Queue) dijalankan, soroti perbandingan efektivitas antrean QoS serta dampak *STP recovery time* pada Skenario 3.
   - Kaitkan angka dengan karakteristik topologi (jumlah hop, bottleneck link, mekanisme instalasi flow rule OpenFlow).
   - Petakan dan bandingkan hasil dengan kategori standar **ITU-T G.114** dan **ETSI TS 101 329-5 (TIPHON)** (sudah tersedia di `docs/topology_and_references.md`), dan tandai sumber standar lain dengan `[PERLU VERIFIKASI REFERENSI]` jika belum ada di daftar pustaka.

# Guardrails (Larangan Keras)
- DILARANG KERAS mengarang, menebak, atau menyimulasikan angka QoS jika log di `results/raw/` tidak ada.
- DILARANG menghapus outlier dari 3 run tanpa persetujuan tertulis pengguna.
- DILARANG mencampur satuan (mis. Kbps dan Mbps) dalam satu kolom Tabel III.

# Definition of Done (Cek Mandiri)
- [ ] Seluruh angka di `report/tabel-3-qos.md` terverifikasi berasal dari `scripts/parse_qos.py` atas file di `results/raw/`.
- [ ] Minimal 3 run per skenario tercatat lengkap di `results/raw/`.
- [ ] Rekap `results/processed/rekap_qos.csv` dan grafik 300 DPI (`results/processed/grafik_<parameter>.png`) tersimpan di `results/processed/`.
- [ ] 1 baris log aktivitas ditambahkan ke `report/ai-usage-log.md`.
