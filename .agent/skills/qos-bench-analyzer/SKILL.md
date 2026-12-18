---
name: qos-bench-analyzer
description: Merancang skrip otomasi pengujian QoS (ping & iperf/iperf3) minimal 3x pengulangan per skenario, mem-parse log mentah dari results/raw/, menghitung rata-rata untuk Tabel III dan results/processed/, menghasilkan grafik 300 DPI, dan menyusun analisis berbasis standar QoS.
---

# Ruang Lingkup
- **Gunakan saat:** Menyiapkan skenario & skrip pengujian QoS, mengolah log mentah `ping`/`iperf`/`iperf3`, mengisi Tabel III, menyimpan rekap/grafik di `results/processed/`, atau menulis analisis Bagian IV.B dan IV.C.
- **JANGAN gunakan saat:** Membuat skrip topologi Mininet (gunakan `mininet-topo-builder`) atau menulis Pendahuluan/Tinjauan Pustaka (gunakan `ieee-paper-drafter`).

# Input Gate (Wajib Ada Sebelum Eksekusi)
Tentukan mode kerja terlebih dahulu:
- **Mode A (Persiapan & Skrip Uji):** Wajib tahu daftar skenario (**3 Skenario Wajib aktif workspace**: Skenario 1 Baseline/Normal, Skenario 2 Background Traffic East-West, Skenario 3 Link Failure `link s5 s1 down`), host Server & Client, durasi uji (detik), dan target bandwidth UDP untuk uji jitter & packet loss. *(Pilihan aktif Kelompok 2: **3 metrik QoS via `iperf3`**: Throughput TCP, Jitter UDP, & Packet Loss UDP — tanpa kolom Delay; Wireshark untuk capture OpenFlow 1.0).*
- **Mode B (Parsing, Grafik & Analisis):** Wajib ada file log mentah di folder `results/raw/` minimal 3 pengulangan (`run1`, `run2`, `run3`) per skenario. **Jika file belum ada, BERHENTI dan minta pengguna menjalankan Mode A terlebih dahulu.**

# Prosedur Eksekusi Deterministik

## Mode A: Persiapan Skenario & Skrip Otomasi
1. Buat skrip pengujian di `scripts/run_qos_tests.py` (atau `.sh`) dengan konvensi penamaan log baku di `results/raw/`:
   - `results/raw/<skenario>_iperf_tcp_run<1|2|3>.txt` (untuk **Throughput**)
   - `results/raw/<skenario>_iperf_udp_run<1|2|3>.txt` (untuk **Jitter & Packet Loss**)
   - *(Opsional bila suatu saat Delay diminta: `results/raw/<skenario>_ping_run<1|2|3>.txt`)*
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
   - Gunakan struktur kolom aktif Kelompok 2 (3 metrik `iperf3`):
     `| Skenario | Throughput (Mbps) | Packet loss (%) | Jitter (ms) |`
   - Sertakan lampiran ringkasan angka per-run (`run1`, `run2`, `run3`) di bagian komentar/catatan bawah agar bisa diaudit saat tanya jawab.
4. **Generasi Grafik (`scripts/plot_qos.py`):**
   - Buat **3 grafik** batang/garis terpisah per parameter (**Throughput**, **Jitter**, **Packet Loss**) menggunakan `matplotlib`.
   - Spesifikasi wajib: resolusi `300 DPI`, label sumbu berbahasa Indonesia lengkap dengan satuan, nilai angka ditampilkan di atas setiap batang, simpan ke `results/processed/grafik_<parameter>.png`.
5. **Penyusunan Poin Analisis (Bagian IV.C):**
   - Bandingkan performa antarskenario secara kuantitatif (persentase naik/turun) antara Skenario 1, Skenario 2, dan Skenario 3.
   - Kaitkan angka dengan karakteristik topologi (jumlah hop Leaf-Spine 4×3, bottleneck link, mekanisme instalasi flow rule OpenFlow 1.0 & failover STP).
   - Petakan dan bandingkan hasil dengan kategori standar **ETSI TS 101 329-5 (TIPHON)** (sudah tersedia di `docs/topology_and_references.md`), dan tandai sumber standar lain dengan `[PERLU VERIFIKASI REFERENSI]` jika belum ada di daftar pustaka.

# Guardrails (Larangan Keras)
- DILARANG KERAS mengarang, menebak, atau menyimulasikan angka QoS jika log di `results/raw/` tidak ada.
- DILARANG menghapus outlier dari 3 run tanpa persetujuan tertulis pengguna.
- DILARANG mencampur satuan (mis. Kbps dan Mbps) dalam satu kolom Tabel III.

# Definition of Done (Cek Mandiri)
- [ ] Seluruh angka di `report/tabel-3-qos.md` terverifikasi berasal dari `scripts/parse_qos.py` atas file di `results/raw/`.
- [ ] Minimal 3 run per skenario tercatat lengkap di `results/raw/`.
- [ ] Rekap `results/processed/rekap_qos.csv` dan grafik 300 DPI (`results/processed/grafik_<parameter>.png`) tersimpan di `results/processed/`.
- [ ] 1 baris log aktivitas ditambahkan ke `report/ai-usage-log.md`.
