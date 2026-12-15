# Blueprint Proyek & Panduan Kerja Tim (6 Anggota)
**Tugas Besar Software Defined Network (SDN) — Kelompok 2 (Kelas 23-GAB-02)**  
**Topologi Terpilih:** Leaf-Spine Data Center (*M. Sultan et al., 2020 — arXiv:2009.08492*)  
**Alur Kolaborasi:** Kirim-kiriman file lewat **Grup WhatsApp** → Dikumpulkan & disatukan oleh **Anggota 6**

---

## 1. Gambaran Keseluruhan Proyek (*Big Picture*)

Secara sederhana, tujuan tugas besar kita adalah **membangun miniatur jaringan Data Center (arsitektur Leaf-Spine)** di dalam emulator **Mininet (VM Linux)**, mengendalikannya secara terpusat memakai **POX Controller**, mengujinya dengan **4 skenario beban trafik QoS**, lalu menuangkan seluruh hasilnya ke dalam **Paper Konferensi IEEE (6–8 halaman)** dan **Presentasi 15 menit (+ 5 menit tanya jawab)**.

### Kenapa Kita Tidak Menyalin 1:1 Paper Referensi?
Paper *Sultan et al. (2020)* kita jadikan **titik awal topologi**, tetapi ada **4 pembeda utama** yang menjadi kontribusi kelompok kita:
1. **Control Plane Deterministik & Ringan**: Paper asli memakai **POX** ditambah Kafka & Machine Learning (LSTM). Kelompok kita menjalankan **POX Controller (OpenFlow 1.0)** murni dengan fitur **Spanning Tree (`openflow.discovery` + `openflow.spanning_tree` + `forwarding.l2_learning`)** agar bebas *broadcast storm*, ringan dijalankan di VM, dan dapat diaudit via `ovs-ofctl -O OpenFlow10 dump-flows`.
2. **Pengukuran QoS Empiris Lengkap (4 Metrik)**: Paper asli hanya menampilkan grafik prediksi *latency*. Kelompok kita mengukur langsung **Delay** (`ping`), **Throughput TCP** (`iperf3`), serta **Jitter & Packet Loss UDP** (`iperf3 -u`), masing-masing **minimal 3× pengulangan**, lalu menilainya memakai standar **ITU-T G.114** dan **ETSI TIPHON**.
3. **4 Skenario Uji Terkontrol (Termasuk Perbandingan QoS HTB)**:
   - **Skenario 1 (Baseline)**: Kondisi normal tanpa gangguan.
   - **Skenario 2A (Background Traffic — Tanpa QoS)**: Jaringan dipadati trafik lain tanpa pembatasan.
   - **Skenario 2B (Background Traffic + Antrean QoS HTB)**: Kondisi padat yang sama, tetapi trafik utama dilindungi antrean prioritas HTB (`enqueue`) di Open vSwitch (untuk membuktikan perbedaan *Tanpa QoS vs Dengan QoS*).
   - **Skenario 3 (Link/Spine Failure + Waktu Pemulihan)**: Salah satu kabel/link Spine aktif (`link s5 s1 down`) diputus saat trafik berjalan untuk membuktikan ketahanan jalur cadangan & mengukur waktu pemulihan (*recovery time*).
4. **Pembakuan Topologi**: Paper asli menampilkan 2 Leaf pada gambar (*Fig. 1*), menyebut 5 Spine & 3 Leaf di *Section III.A*, serta menganalisis pengurangan node Spine di *Section IV*. Kelompok kita membakukan versi **4 Spine × 3 Leaf = 7 Switch (12 link)** ditambah **6 Host** (2 host per Leaf) agar tetap memenuhi syarat minimal 5 switch dan rapi untuk pengujian paralel.

---

### Alur Kerja Keseluruhan (Dari Awal Sampai Pengumpulan)

```mermaid
flowchart LR
    A1["Anggota 1\nTopologi Mininet,\nTabel I, pingall & Flow Table"]
    A2["Anggota 2\nVM Utama, POX STP,\nOVS HTB QoS & Tabel II"]
    A3["Anggota 3\nJalankan 4 Skenario QoS\n(Min. 3x Pengulangan)"]
    A4["Anggota 4\nOlah Rata-rata Tabel III,\n4 Grafik & Analisis TIPHON"]
    A5["Anggota 5\nDiagram Topologi,\nBab II & Referensi IEEE"]
    A6["Anggota 6\nBab I, Satukan Paper Word/PDF,\nSlide 15 Menit & File ZIP"]

    A1 <-->|"Cocokkan Mininet + POX"| A2
    A1 -->|"Kirim Skrip Topologi via WA"| A3
    A2 -->|"Kirim Setting POX & HTB via WA"| A3
    A3 -->|"Kirim Log Mentah (.txt) via WA"| A4
    A1 -->|"Kirim Bab III.A, IV.A & Screenshot"| A6
    A2 -->|"Kirim Tabel II & Bab III.B"| A6
    A3 -->|"Kirim Bab III.C & Log Mentah"| A6
    A4 -->|"Kirim Tabel III, 4 Grafik & Bab IV.B-C"| A6
    A5 -->|"Kirim Gbr 1-2, Bab II & Referensi"| A6
```

---

## 2. Acuan Nama Node & IP Bersama (Wajib Sama di Semua Anggota)

Supaya gambar diagram, kode Mininet, tabel laporan, dan slide presentasi tidak saling bentrok, seluruh anggota wajib memakai penamaan berikut:
- **4 Switch Spine**: `s1` (`Spine-1`), `s2` (`Spine-2`), `s3` (`Spine-3`), `s4` (`Spine-4`).
- **3 Switch Leaf**: `s5` (`Leaf-1`), `s6` (`Leaf-2`), `s7` (`Leaf-3`) — setiap Leaf terhubung ke seluruh 4 Spine (total **12 link**).
- **6 Host (2 Host per Leaf)**:
  - `h1` (`10.0.0.1`) dan `h2` (`10.0.0.2`) terhubung ke `s5` (`Leaf-1`)
  - `h3` (`10.0.0.3`) dan `h4` (`10.0.0.4`) terhubung ke `s6` (`Leaf-2`)
  - `h5` (`10.0.0.5`) dan `h6` (`10.0.0.6`) terhubung ke `s7` (`Leaf-3`)
- **Pasangan Pengujian Utama**:
  - **Aliran Uji Utama**: `h1` (Client di Leaf-1) → `h5` (Server di Leaf-3)
  - **Aliran Trafik Latar (*Background Traffic* Skenario 2A & 2B)**: `h2 → h6` dan `h3 → h4`

---

## 3. Panduan Detail per Anggota (`Anggota 1` s.d. `Anggota 6`)

> **Tips Kirim File di WhatsApp**: Untuk gambar diagram, grafik, dan screenshot, kirim lewat menu **Document** (bukan Gallery/Photo) agar kualitas gambar tidak pecah saat dimasukkan ke laporan Word dan slide.

---

### Anggota 1 — Perancang Topologi Mininet & Bukti Konektivitas
- **Inti Peran**: Membangun bentuk jaringan 7 switch & 6 host di Mininet, lalu membuktikan semua host saling terhubung dan aturan alir (*flow table*) sudah tercatat.
- **Terima Bahan Dari**: Desain gambar topologi dari **Anggota 5** (untuk menyamakan label) dan controller POX dari **Anggota 2**.
- **Langkah Kerja**:
  1. **Minggu 1**: Susun **Tabel I (Pemetaan Node)** di Word (jelaskan 4 Spine `s1..s4`, 3 Leaf `s5..s7`, 6 Host `h1..h6`, serta klarifikasi perbedaan *Fig. 1* vs *Section III.A & IV* paper asli).
  2. **Minggu 1**: Siapkan **VM Linux cadangan** (supaya tim tidak bergantung pada 1 laptop saja) dan buat **skrip Python Mininet** berisi 7 switch, 12 link dengan batasan bandwidth & delay (`TCLink`), dan 6 host.
  3. **Minggu 1 Akhir**: Jalankan topologi bersama POX dari Anggota 2, pastikan perintah `pingall` menghasilkan **0% dropped**, lalu ambil tangkapan layar `pingall` dan hasil perintah `ovs-ofctl -O OpenFlow10 dump-flows` (simpan juga teksnya).
  4. **Minggu 1–2**: Tulis naskah **Bagian III.A (Sumber & Rancangan Topologi)** dan **Bagian IV.A (Penjelasan Hasil `pingall` & Isi Flow Table)**.
- **Kirim ke Grup WA (untuk A2, A3, & A6)**:
  - `A1_Topologi_LeafSpine.py` (skrip Mininet)
  - `A1_Screenshot_Pingall.png` & `A1_Screenshot_DumpFlows.png` + `A1_FlowTable.txt`
  - `A1_Tabel1_Bab3A_Bab4A.docx`
- **Bekal Tanya Jawab Dosen**: Pahami alasan memakai 4 Spine × 3 Leaf (7 switch) dan arti kolom dasar pada `dump-flows` (`in_port`, `dl_dst`, `actions=output`).

---

### Anggota 2 — Pengelola VM Utama, POX Controller STP & OVS HTB QoS
- **Inti Peran**: Mengatur "otak" jaringan (POX Controller OpenFlow 1.0), mencegah terjadinya looping paket (*broadcast storm*), serta menyiapkan aturan antrean QoS HTB dan skenario putus kabel.
- **Terima Bahan Dari**: Skrip topologi Mininet dari **Anggota 1**.
- **Langkah Kerja**:
  1. **Minggu 1**: Siapkan **VM Linux utama** (Ubuntu / Mininet VM) terpasang Mininet, Open vSwitch, POX, `iperf3`, dan `tshark`. Catat versi asli tiap software ke **Tabel II (Spesifikasi Lingkungan Pengujian)**.
  2. **Minggu 1**: Jalankan **POX Controller (`openflow.discovery + openflow.spanning_tree + forwarding.l2_learning`)** pada OpenFlow 1.0 bersama topologi dari Anggota 1 hingga bebas loop dan `pingall` berhasil penuh.
  3. **Minggu 1 Akhir**: Siapkan skrip/perintah **OVS HTB QoS Queue (`enqueue`)** untuk **Skenario 2B** (membatasi trafik latar dan menjaga jatah bandwidth trafik utama `h1 → h5`), serta pastikan link Spine aktif mana yang diputus untuk **Skenario 3** (`link s5 s1 down` atau link aktif sesuai STP).
  4. **Minggu 1–2**: Tulis naskah **Bagian III.B (Lingkungan Pengujian)** dan dampingi Anggota 3 saat menjalankan Skenario 2B dan Skenario 3.
- **Kirim ke Grup WA (untuk A1, A3, & A6)**:
  - `A2_Controller_POX_dan_HTB.zip` (berisi skrip/perintah POX & OVS HTB)
  - `A2_Tabel2_Bab3B.docx`
- **Bekal Tanya Jawab Dosen**: Pahami alasan wajib memakai Spanning Tree (`openflow.spanning_tree`) pada topologi Leaf-Spine dan bagaimana antrean HTB (`enqueue`) bekerja melindungi trafik prioritas.

---

### Anggota 3 — Eksekutor Pengujian QoS (4 Skenario × 3 Pengulangan)
- **Inti Peran**: Menjalankan eksperimen `ping` dan `iperf3` secara rapi dan konsisten untuk mengumpulkan seluruh bukti data mentah.
- **Terima Bahan Dari**: Skrip topologi (**Anggota 1**) dan konfigurasi POX + HTB QoS (**Anggota 2**).
- **Langkah Kerja**:
  1. **Minggu 1**: Sepakati durasi pengujian (mis. `iperf3` 15 detik, `ping` 30 paket, target rate UDP) bersama Anggota 1, 2, dan 4. Siapkan skrip/urutan perintah uji lalu lakukan **uji coba (*dry-run*) 1×** untuk memastikan hasil teks log bersih dan mudah dibaca Anggota 4.
  2. **Minggu 2**: Jalankan pengambilan data penuh **minimal 3× pengulangan (`Run 1`, `Run 2`, `Run 3`)** dengan jeda 3–5 detik antar-run untuk keempat skenario:
     - **Skenario 1**: Baseline (`h1 → h5`)
     - **Skenario 2A**: Background Traffic Tanpa QoS (`h1 → h5` + `h2 → h6` & `h3 → h4`)
     - **Skenario 2B**: Background Traffic + OVS HTB QoS *(dibantu Anggota 2)*
     - **Skenario 3**: Link/Spine Failure (`link s5 s1 down` saat trafik berjalan + ukur waktu pemulihan pakai `ping -i 0.2`)
  3. **Minggu 2**: Pastikan setiap skenario punya file teks log mentah untuk **Delay (`ping`)**, **Throughput TCP (`iperf3`)**, dan **Jitter + Packet Loss UDP (`iperf3 -u`)**.
  4. **Minggu 2**: Tulis naskah **Bagian III.C (Skenario Pengujian)** yang menjelaskan peran server/client, perintah, durasi, dan 3× pengulangan.
- **Kirim ke Grup WA (untuk A4 & A6)**:
  - `A3_Log_Mentah_QoS_4Skenario.zip` (berisi seluruh file `.txt` Run 1–3)
  - `A3_Skrip_Uji_QoS.py` (atau `.sh`) + `A3_Bab3C.docx`
- **Bekal Tanya Jawab Dosen**: Pahami kenapa tiap skenario wajib diulang minimal 3 kali dan bagaimana proses pembangkitan trafik latar serta pemutusan link dilakukan.

---

### Anggota 4 — Pengolah Data, Pembuat Grafik & Analis Standar QoS
- **Inti Peran**: Mengubah kumpulan log mentah menjadi angka rata-rata (**Tabel III**), 4 gambar grafik yang tajam, serta analisis ilmiah berbasis standar telekomunikasi.
- **Terima Bahan Dari**: Kumpulan log mentah `.txt` (4 skenario × 3 run) dari **Anggota 3**.
- **Langkah Kerja**:
  1. **Minggu 1**: Siapkan format tabel hitung rata-rata (boleh di **Excel / Google Sheets** atau skrip Python) sesuai 3 rumus baku template dosen (`Throughput`, `Packet Loss`, `Delay`, ditambah `Jitter`), lalu tes memakai hasil *dry-run* Anggota 3.
  2. **Minggu 2**: Cek kelengkapan seluruh 12 set log dari Anggota 3 (pastikan tidak ada run yang gagal/kosong). Hitung rata-rata tiap skenario untuk menyusun **Tabel III**.
  3. **Minggu 2**: Buat **4 gambar grafik terpisah resolusi tinggi** (1 grafik untuk Delay, 1 untuk Throughput, 1 untuk Packet Loss, 1 untuk Jitter) dengan label sumbu berbahasa Indonesia, satuan jelas, dan angka di atas batang.
  4. **Minggu 2**: Tulis **Bagian IV.B (Hasil Pengukuran QoS)** dan **Bagian IV.C (Analisis)** — bandingkan persentase kenaikan/penurunan antarskenario (terutama S2A vs S2B dan dampak failover S3), lalu klasifikasikan hasilnya ke standar **ITU-T G.114** dan **ETSI TIPHON**.
- **Kirim ke Grup WA (untuk A6)**:
  - `A4_Rekap_Data_QoS.xlsx` (atau `.csv`)
  - 4 gambar grafik: `A4_Grafik_Delay.png`, `A4_Grafik_Throughput.png`, `A4_Grafik_PacketLoss.png`, `A4_Grafik_Jitter.png`
  - `A4_Tabel3_Bab4B_Bab4C.docx`
- **Bekal Tanya Jawab Dosen**: Pahami alasan perubahan angka dari S1 → S2A → S2B → S3 serta ambang batas kategori kualitas pada standar ETSI TIPHON / ITU-T G.114.

---

### Anggota 5 — Desainer Diagram, Penulis Tinjauan Pustaka & Referensi IEEE
*(Bisa langsung mulai bekerja di Minggu 1 tanpa perlu menunggu VM selesai)*
- **Inti Peran**: Membuat visual topologi yang rapi dan menyusun fondasi teori + daftar referensi jurnal ilmiah format IEEE.
- **Terima Bahan Dari**: Kesepakatan penamaan node (`s1..s7`, `h1..h6`) dan paper sumber `arXiv:2009.08492`.
- **Langkah Kerja**:
  1. **Minggu 1**: Ambil gambar topologi asli dari paper *Sultan et al. (2020)* sebagai **Gbr. 1**, lalu gambar ulang rancangan topologi kelompok (**4 Spine × 3 Leaf + 6 Host + IP**) di **draw.io / Visio / Canva** sebagai **Gbr. 2**.
  2. **Minggu 1**: Tulis **Bagian II (Tinjauan Pustaka)** di Word:
     - `II.A` SDN & OpenFlow
     - `II.B` Mininet & POX Controller
     - `II.C` Parameter QoS (tulis lengkap persamaan bernomor `(1)`, `(2)`, `(3)` dan penjelasan Jitter sesuai template dosen)
     - `II.D` Penelitian Terkait (ringkas 3–5 paper sejenis open-access, lalu tunjukkan bedanya dengan proyek kelompok kita).
  3. **Minggu 2**: Susun **minimal 10 Referensi gaya IEEE** (minimal 5 dari jurnal/prosiding, termasuk *Sultan et al., 2020*, Mininet, OpenFlow, ITU-T G.114, dan ETSI TIPHON) serta cek ulang urutan nomor sitasi `[1], [2], ...` setelah naskah disatukan oleh Anggota 6.
- **Kirim ke Grup WA (untuk A1 & A6)**:
  - `A5_Gbr1_Topologi_Asli.png` & `A5_Gbr2_Topologi_Rancangan.png`
  - `A5_Bab2_dan_Referensi_IEEE.docx`
- **Bekal Tanya Jawab Dosen**: Pahami perbedaan kontribusi proyek kita dibandingkan paper referensi *Sultan et al. (2020)* dan penelitian terkait lainnya.

---

### Anggota 6 — Penulis Pendahuluan, Penyatuan Paper, Desainer Slide & Finalisasi ZIP
*(Mulai bekerja sejak Minggu 1 agar tidak kewalahan di akhir)*
- **Inti Peran**: Menerima seluruh kiriman file dari Anggota 1–5 di grup WA, menyatukannya sesuai template resmi dosen, membuat slide presentasi, dan mengemas arsip ZIP final.
- **Terima Bahan Dari**: Semua file Word, gambar, grafik, kode, dan log mentah dari **Anggota 1–5** lewat grup WhatsApp.
- **Langkah Kerja**:
  1. **Minggu 1**: Buka file **Template Laporan Word resmi dari dosen** sebagai dokumen induk, buat kerangka **Slide PowerPoint (15 menit)**, lalu tulis **Bagian I (Pendahuluan)** (latar belakang Data Center, rumusan masalah, tujuan, dan 4 poin kontribusi kelompok).
  2. **Minggu 2**: Satukan seluruh kiriman Bab II, III, IV, Gambar, Tabel, dan Referensi ke dokumen induk Word. Setelah angka Tabel III final diterima dari Anggota 4, tulis **Abstrak (150–250 kata, 1 paragraf, tanpa sitasi)**, **Bagian V (Kesimpulan)**, serta lengkapi **Lampiran A (Tabel Tugas 6 Anggota + NIM)**, **Lampiran B (Nama Berkas ZIP)**, dan **Lampiran C (Pernyataan Penggunaan AI)**.
  3. **Minggu Presentasi (H-3 s.d. H-1)**:
     - Pastikan judul maksimal **15 kata**, seluruh gambar/tabel/persamaan dirujuk di teks, dan hasil ekspor **PDF tepat 6–8 halaman**.
     - Rampungkan **Slide Presentasi 15 menit** (dibagi 6 bagian bicara @ 2–3 menit/orang) dan atur **gladi bersih 1×** bersama seluruh tim.
     - Kemas semua berkas wajib (Paper PDF/DOCX, Slide PPTX, Skrip Mininet, Skrip/Config Ryu & HTB, Log Mentah `ping`/`iperf3`, Rekap & Grafik, Diagram & Screenshot) ke dalam **1 file ZIP bernama persis `TUBES_SDN_Kel2_23-GAB-02.zip`**, lalu kumpulkan **paling lambat 1 hari sebelum jadwal presentasi (H-1)**.
- **Kirim ke Grup WA (untuk Review Final Tim)**:
  - `Paper_Final_Kel2_23-GAB-02.pdf` (cek silang seluruh anggota)
  - `Slide_Presentasi_Kel2_23-GAB-02.pptx`
  - Konfirmasi paket `TUBES_SDN_Kel2_23-GAB-02.zip` siap dikumpulkan.
- **Bekal Tanya Jawab Dosen**: Pahami kesimpulan utama berbasis angka hasil QoS dan saran pengembangan selanjutnya.

---

## 4. Ringkasan Cepat Siap Copas ke Grup WhatsApp

```text
*BLUEPRINT & PEMBAGIAN TUGAS TUBES SDN — KELOMPOK 2 (23-GAB-02)*
Topologi: Leaf-Spine Data Center (4 Spine s1-s4 x 3 Leaf s5-s7 = 7 Switch, 12 Link, 6 Host h1-h6)
Referensi: Sultan et al. (2020) arXiv:2009.08492
Controller: POX OpenFlow 1.0 (openflow.spanning_tree + l2_learning) + OVS HTB QoS
4 Skenario Uji (min. 3x run): S1 Baseline | S2A BG Tanpa QoS | S2B BG + HTB QoS | S3 Link Failure + Recovery

*ALUR KERJA*: Semua hasil dikerjakan per role lalu dikirim ke grup WA (gambar kirim via Document biar ga pecah), nanti disatukan di Anggota 6.

*1. Anggota 1 (Topologi & Mininet)*
- Buat Tabel I (pemetaan 7 switch + 6 host) & VM cadangan
- Buat skrip Mininet Leaf-Spine (7 switch, 12 link, 6 host)
- Ambil screenshot pingall (0% drop) & dump-flows + tulis Bab III.A & IV.A
-> Kirim ke WA: Skrip .py, Screenshot pingall/dump-flows, Word Bab III.A & IV.A

*2. Anggota 2 (VM Utama, POX STP & HTB QoS)*
- Setup VM Linux utama (Mininet, OVS, POX, iperf3) & isi Tabel II
- Jalankan POX STP (openflow.spanning_tree + l2_learning) + siapkan setting OVS HTB QoS (S2B) & uji putus link (S3)
- Tulis Bab III.B
-> Kirim ke WA: File/catatan config POX & HTB, Word Tabel II & Bab III.B

*3. Anggota 3 (Eksekutor Uji QoS)*
- Dry-run 1x dulu bareng A4, lalu jalankan 4 skenario x min. 3x pengulangan (ping Delay, iperf3 TCP Throughput, iperf3 UDP Jitter & Loss + recovery S3)
- Tulis Bab III.C
-> Kirim ke WA: ZIP semua log mentah (.txt), skrip uji, Word Bab III.C

*4. Anggota 4 (Olah Data, Grafik & Analisis TIPHON)*
- Cek kelengkapan log A3, hitung rata-rata Tabel III (Excel/Sheets/Python)
- Buat 4 grafik tajam (Delay, Throughput, Packet Loss, Jitter)
- Tulis Bab IV.B & IV.C (bandingkan ke standar ITU-T G.114 & ETSI TIPHON)
-> Kirim ke WA: File rekap Excel/CSV, 4 gambar grafik .png, Word Tabel III & Bab IV.B-C

*5. Anggota 5 (Diagram, Bab II & Referensi)* [Bisa langsung jalan Minggu ini!]
- Ambil Gbr.1 (topologi asli paper) & gambar Gbr.2 (rancangan 4 Spine x 3 Leaf + 6 Host di draw.io/Visio/Canva)
- Tulis Bab II (SDN/OpenFlow, Mininet/POX, Rumus QoS 1-3, Penelitian Terkait) + min. 10 Referensi IEEE
-> Kirim ke WA: 2 gambar diagram .png (via Document), Word Bab II & Referensi

*6. Anggota 6 (Bab I, Gabung Paper, Slide & ZIP)* [Bisa langsung jalan Minggu ini!]
- Mulai Minggu ini: tulis Bab I, siapkan Word template dosen & kerangka Slide
- Gabungkan semua kiriman A1-A5 jadi PDF 6-8 halaman (tambah Abstrak, Bab V, Lampiran A-C)
- Rampungkan Slide 15 menit & kemas TUBES_SDN_Kel2_23-GAB-02.zip (maks. H-1 presentasi)

*TARGET SINGKAT*:
- Minggu Ini: VM siap, skrip topologi + POX + HTB jalan, pingall/dump-flows beres, dry-run 1x, Gbr 1-2 & Bab I-II selesai.
- Minggu Depan: Pengambilan data penuh 3x run, 4 grafik & Tabel III jadi, draf lengkap paper selesai.
- Minggu Presentasi: Gladi bersih 15+5 menit, PDF final 6-8 hal & ZIP dikumpul maks. H-1.
```
