---
name: submission-auditor
description: Melakukan audit final berbasis bukti (Pass/Fail) terhadap kelengkapan kode, data mentah QoS, kepatuhan paper 6–8 halaman, kesiapan presentasi 15+5 menit, dan membuat perintah packaging submission/TUBES_SDN_Kel2_23-GAB-02.zip.
---

# Ruang Lingkup
- **Gunakan saat:** H-2 atau H-1 sebelum pengumpulan tugas besar untuk memverifikasi semua rubrik dosen (`references/TUGAS BESAR SDN 23-GAB-02 GANJIL 2627.pptx`) dan mengemas arsip `.zip` final ke `submission/`.
- **JANGAN gunakan saat:** Masih di tahap awal perancangan topologi atau penulisan draf pertama.

# Input Gate (Wajib Ada Sebelum Eksekusi)
Pastikan AI memiliki akses baca ke seluruh direktori proyek (`topology/`, `controller/`, `scripts/`, `results/raw/`, `results/processed/`, `diagrams/`, `report/`, `slides/`, `submission/`). Jika file laporan final dalam format `.docx`/`.pdf` di `report/` sudah diekspor, minta pengguna mengonfirmasi jumlah halaman aktualnya.

# Prosedur Eksekusi Deterministik
Jalankan pemeriksaan **5 Gerbang Audit** secara berurutan dan laporkan status setiap item (`[PASS]`, `[FAIL]`, atau `[PERLU CEK MANUAL]`) disertai path file sebagai bukti:

1. **Gate 1 — Topologi & Simulasi:**
   - Cek `topology/` dan `controller/`: skrip Mininet dan controller tersedia; jumlah switch >= 5 (belum termasuk host).
   - Cek konsistensi node antara skrip Mininet (`topology/*.py`), `report/tabel-1-pemetaan.md`, dan `diagrams/gbr2_*`.
   - Cek keberadaan bukti screenshot `pingall` dan `ovs-ofctl dump-flows` di `diagrams/`.
2. **Gate 2 — Data Mentah & Validitas QoS:**
   - Cek `results/raw/`: file log mentah `ping`, `iperf`/`iperf3`, dan capture (jika ada) tersedia minimal 3 run per skenario.
   - Cocokkan ulang angka rata-rata dari `results/raw/` dengan angka di `report/tabel-3-qos.md` serta file olahan di `results/processed/`.
3. **Gate 3 — Kepatuhan Paper Konferensi:**
   - Judul <= 15 kata; Abstrak 150–250 kata (1 paragraf, nol sitasi); Kata kunci 4–6.
   - Panjang dokumen final di `report/` 6–8 halaman (sesuai `references/template laporan/Template Laporan Tugas Besar SDN GANJIL 2627.docx`).
   - Referensi gaya IEEE urut kemunculan: total >= 10 referensi, minimal 5 jurnal/prosiding (termasuk sumber topologi), nol tag `[PERLU VERIFIKASI REFERENSI]` tersisa.
   - Semua gambar, tabel, dan persamaan (1)–(3) dirujuk di teks.
4. **Gate 4 — Lampiran Wajib:**
   - Lampiran A: Tabel pembagian tugas berisi lengkap 6 anggota Kelompok 2 (nama, NIM, kontribusi spesifik).
   - Lampiran B: Nama arsip tertulis persis `TUBES_SDN_Kel2_23-GAB-02.zip` (disimpan di `submission/`).
   - Lampiran C: Pernyataan penggunaan alat bantu AI telah disalin rapi dari `report/ai-usage-log.md`.
5. **Gate 5 — Kesiapan Presentasi & Packaging:**
   - Cek materi presentasi di `slides/` dan susun pembagian waktu presentasi **15 menit** untuk 6 anggota (sekitar 2–3 menit/orang) + daftar 5–7 pertanyaan antisipasi dosen untuk sesi **5 menit tanya jawab** (fokus pada alasan topologi, isi flow table, dan penyebab angka QoS).
   - Hasilkan perintah CLI packaging (sediakan versi PowerShell `Compress-Archive` atau Linux `zip`) untuk menghasilkan `submission/TUBES_SDN_Kel2_23-GAB-02.zip` yang hanya memasukkan folder/file pengumpulan (laporan final di `report/`, `slides/`, `topology/`, `controller/`, `scripts/`, `results/raw/`, `results/processed/`, `diagrams/`) dan **mengecualikan** `.agent/`, `.agents/`, `.archive/`, `.git/`, `.gitignore`, `__pycache__/`, `.DS_Store`, `~$*`, serta file temporer.

# Guardrails (Larangan Keras)
- DILARANG menandai `[PASS]` pada item yang filenya tidak ditemukan di workspace.
- DILARANG menyertakan folder `.agent/`, `.agents/`, `.archive/`, `.git/`, file lock `~$*`, atau kredensial lokal ke dalam perintah packaging `.zip`.

# Definition of Done (Cek Mandiri)
- [ ] Laporan audit 5 Gerbang ditampilkan lengkap dengan daftar perbaikan prioritas (jika ada `[FAIL]`).
- [ ] Perintah CLI packaging untuk `submission/TUBES_SDN_Kel2_23-GAB-02.zip` siap dijalankan.
- [ ] Outline presentasi 15 menit (6 pembicara) dan daftar pertanyaan tanya jawab tersedia.
