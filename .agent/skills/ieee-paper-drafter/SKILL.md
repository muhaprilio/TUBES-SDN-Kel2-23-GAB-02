---
name: ieee-paper-drafter
description: Menyusun dan menyunting naskah paper konferensi 6–8 halaman sesuai template resmi Tugas Besar SDN (Bagian I–V, Referensi gaya IEEE, dan Lampiran A–C) secara modular per bagian.
---

# Ruang Lingkup
- **Gunakan saat:** Menulis, merevisi, atau memformat bagian paper (Abstrak, Bagian I–V, Referensi, Lampiran A–C) ke dalam `report/draft-paper.md` (mengacu pada `references/template laporan/Template Laporan Tugas Besar SDN GANJIL 2627.docx`).
- **JANGAN gunakan saat:** Mem-parse log QoS mentah (gunakan `qos-bench-analyzer`) atau melakukan audit final kelengkapan arsip `.zip` (gunakan `submission-auditor`).

# Input Gate (Wajib Ada Sebelum Eksekusi)
Sebelum menulis, pastikan:
1. Pengguna menentukan **bagian spesifik** yang akan dikerjakan (kerjakan 1–2 bagian per sesi agar kedalaman dan akurasi terjaga).
2. Jika menulis Bagian III atau IV, file `report/tabel-1-pemetaan.md`, `report/tabel-2-lingkungan.md`, atau `report/tabel-3-qos.md` WAJIB sudah tersedia di workspace.
3. Jika menulis sitasi, pengguna sudah menyertakan daftar referensi (lihat daftar referensi open-access di `docs/topology_and_references.md`) atau menyetujui penandaan placeholder verifikasi.

# Prosedur Eksekusi Deterministik
Ikuti struktur dan batas ketat template resmi (`references/template laporan/Template Laporan Tugas Besar SDN GANJIL 2627.docx`) tanpa mengubah penomoran:
1. **Header & Identitas (Kelompok 2 — Kelas 23-GAB-02):**
   - Judul: maksimal 15 kata, mencerminkan topologi + fokus pengujian QoS.
   - Daftar 6 anggota + NIM lengkap, afiliasi Program Studi S1 Teknik Telekomunikasi, Telkom University Jakarta.
2. **Abstrak & Kata Kunci:**
   - Abstrak: **150–250 kata**, tepat **1 paragraf**. Wajib memuat: latar belakang singkat, topologi & sumbernya, metode (Mininet, controller, skenario), angka hasil utama QoS, dan kesimpulan.
   - Kata kunci: **4–6 frasa** dipisahkan koma.
3. **Bagian I. Pendahuluan:**
   - Latar belakang (dengan sitasi `[1]`, `[2]`), rumusan masalah, tujuan pengujian, kontribusi pembeda kelompok terhadap paper referensi *baseline* (prinsip non-1:1), dan susunan paper ("Bagian II membahas..., Bagian III...").
4. **Bagian II. Tinjauan Pustaka:**
   - `A. Software Defined Network dan OpenFlow` (pemisahan control/data plane, controller, OpenFlow).
   - `B. Mininet dan Controller` (Mininet sebagai emulator + controller POX OpenFlow 1.0 beserta modul `openflow.discovery`, `openflow.spanning_tree`, dan `forwarding.l2_learning`).
   - `C. Parameter QoS`: cantumkan persamaan bernomor `(1)`, `(2)`, `(3)` beserta definisi variabel dan jitter; rujuk di teks sebagai `persamaan (1)` dst.
   - `D. Penelitian Terkait`: ringkas 3–5 penelitian sejenis (topologi, controller, parameter, hasil; lihat katalog di `docs/topology_and_references.md`) lalu jelaskan celah/perbedaan konkret Kelompok 2 terhadap paper referensi utama (pendekatan POX OF1.0 deterministik + STP bawaan tanpa beban Kafka/LSTM, pembakuan Leaf-Spine 4×3 + 6 host, **3 metrik QoS empiris `iperf3` — Throughput, Jitter, Packet Loss — dievaluasi dengan ETSI TIPHON** + analisis **Wireshark**, serta 3 skenario uji terstruktur *Baseline*, *Background Traffic*, & *Link Failure* `link s5 s1 down`).
5. **Bagian III. Perancangan dan Metodologi:**
   - `A. Sumber dan Rancangan Topologi`: sumber `[n]`, alasan pemilihan, klarifikasi penyesuaian dari sumber asli (*Fig. 1* 2-Leaf vs *Section III.A* 3-Leaf, penyederhanaan menjadi 4 Spine × 3 Leaf = 7 switch / 12 link selaras *Sec. IV*, + 6 host `h1..h6` & parameter `TCLink`), rujukan `Gbr. 1` (asli di `diagrams/gbr1_asli.png`), `Gbr. 2` (rancangan di `diagrams/gbr2_rancangan.png`), dan `Tabel I` (`report/tabel-1-pemetaan.md`).
   - `B. Lingkungan Pengujian`: rujukan `Tabel II` (`report/tabel-2-lingkungan.md`).
   - `C. Skenario Pengujian`: host server/client, perintah, durasi, minimal 3x pengulangan, variasi skenario.
6. **Bagian IV. Hasil dan Pembahasan:**
   - `A. Pengujian Konektivitas dan Flow Table`: penjelasan isi screenshot `pingall` (`diagrams/pingall.png`) dan `ovs-ofctl dump-flows` (`diagrams/dump_flows.png`).
   - `B. Hasil Pengukuran QoS`: rujukan `Tabel III` (`report/tabel-3-qos.md`) dan grafik per parameter (`results/processed/grafik_<parameter>.png`).
   - `C. Analisis`: perbandingan antarskenario, kaitan dengan topologi, perbandingan dengan standar QoS (**ETSI TS 101 329-5 / TIPHON**), serta perbandingan terhadap temuan paper *baseline*.
7. **Bagian V. Kesimpulan:**
   - Jawab langsung tujuan di Bagian I disertai angka hasil utama, tutup dengan saran pengembangan konkret.
8. **Referensi (Gaya IEEE):**
   - Urut sesuai kemunculan di teks (`[1]`, `[2]`, ...).
   - Minimal **10 referensi**, dengan minimal **5 artikel jurnal/prosiding** (termasuk sumber topologi; rujuk daftar terverifikasi pada `docs/topology_and_references.md`).
9. **Lampiran:**
   - `A. Pembagian Tugas Anggota` (tabel 6 anggota Kelompok 2; lihat draf peran pada `docs/team_jobdesk_leaf_spine.md`).
   - `B. Berkas Pendukung` (`TUBES_SDN_Kel2_23-GAB-02.zip` di folder `submission/`).
   - `C. Pernyataan Penggunaan Alat Bantu AI` (dirangkum dari `report/ai-usage-log.md`).

# Guardrails (Larangan Keras)
- DILARANG memasukkan sitasi, gambar, atau singkatan yang belum dijelaskan di dalam Abstrak.
- DILARANG mengarang judul paper, nama penulis, tahun, atau DOI, serta DILARANG memakai sumber berbayar (*paywalled*) atau menyalin klaim jumlah switch/metrik dari snippet pencarian tanpa mengecek isi PDF asli. Jika referensi belum diverifikasi pengguna, tulis `[PERLU VERIFIKASI REFERENSI: topik X]`.
- DILARANG membuat narasi terlalu panjang hingga melewati target **6–8 halaman** (jaga total draf teks di kisaran 3.000–4.500 kata).
- DILARANG membiarkan gambar, tabel, atau persamaan tidak dirujuk di dalam paragraf.

# Definition of Done (Cek Mandiri)
- [ ] Jumlah kata Abstrak diverifikasi berada di rentang 150–250 kata (jika menyusun Abstrak).
- [ ] Seluruh nomor referensi berurutan tanpa lompatan.
- [ ] Semua `Gbr. X`, `Tabel X`, dan `persamaan (X)` dirujuk eksplisit di teks.
- [ ] 1 baris log aktivitas ditambahkan ke `report/ai-usage-log.md`.
