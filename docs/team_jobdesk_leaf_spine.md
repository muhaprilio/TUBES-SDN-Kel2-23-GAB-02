# Pembagian Jobdesk Tim (6 Anggota) — Topologi Opsi 4: Leaf-Spine Data Center

Dokumen ini mengatur pembagian kerja fungsional untuk **6 anggota kelompok** (**Kelompok 2 — Kelas 23-GAB-02**) pada implementasi **Opsi 4: Leaf-Spine Data Center** berbasis paper **M. Sultan et al. (2020), *Designing Knowledge Plane to Optimize Leaf and Spine Data Center*, `arXiv:2009.08492`**.

> **Panduan Detail & Diagram Alur Kerja Tim**: Lihat blueprint konsep keseluruhan dan langkah kerja *step-by-step* per anggota di [`docs/team_blueprint_leaf_spine.md`](./team_blueprint_leaf_spine.md), serta tracker interaktif di [`docs/timeline_tracker.html`](./timeline_tracker.html) / [`docs/timeline_tracker.csv`](./timeline_tracker.csv).

---

## 1. Ringkasan Teknis Pilihan Topologi (Opsi 4 — Leaf-Spine 4×3 + POX)

Agar ke-6 anggota bekerja dengan acuan yang seragam, berikut spesifikasi baku rancangan kelompok:
- **Sumber Topologi Asli**: M. Sultan et al., *arXiv:2009.08492* (2020) — mengacu **Section III.A** (3 Leaf) dan **Section IV** (analisis *spine removal*) sehingga dibakukan menjadi **4 Spine switch + 3 Leaf switch = 7 switch** (**12 link** *full bipartite mesh*, setiap Leaf terhubung ke seluruh 4 Spine).
  - *Catatan Penyesuaian (untuk Bagian III.A & Tabel I)*: Pada **Fig. 1** paper asli digambarkan 2 Leaf (`b1`, `b2`) & 5 Spine, teks **Section III.A** menyebut 5 Spine & 3 Leaf, dan **Section IV** menyimpulkan 1–2 Spine berlatensi rendah dapat disederhanakan tanpa mengganggu jaringan. Kelompok mengadopsi versi **4 Spine × 3 Leaf = 7 switch (12 link)** sehingga tetap aman memenuhi syarat minimal **5 switch** sekaligus lebih ringkas diaudit.
- **Pemetaan Node & Host di Mininet**:
  - **Switch Spine (4)**: `s1` (`Spine-1`) s.d. `s4` (`Spine-4`).
  - **Switch Leaf (3)**: `s5` (`Leaf-1`), `s6` (`Leaf-2`), `s7` (`Leaf-3`).
  - **Host Server & Client (6 host, 2 host per Leaf)**: `h1, h2` di `Leaf-1` (`s5`); `h3, h4` di `Leaf-2` (`s6`); `h5, h6` di `Leaf-3` (`s7`). Pemasangan 2 host per Leaf memudahkan pembangkitan trafik latar (*background traffic* East-West) pada Skenario 2.
- **Pembeda Inti dari Paper Referensi (Non-1:1)**:
  1. **Control Plane**: Menggunakan **POX Controller (`OpenFlow10`, port `6633`)** secara deterministik dengan **Spanning Tree (`openflow.discovery` + `openflow.spanning_tree --no-flood --hold-down` + `forwarding.l2_learning`)** tanpa overhead Kafka/LSTM, agar 12 link *full bipartite mesh* bebas *broadcast storm* dan bisa diaudit via `ovs-ofctl -O OpenFlow10 dump-flows`.
  2. **QoS Empiris Lengkap**: Dari 1 metrik prediksi *latency* di paper asli menjadi **4 metrik empiris wajib** (**Delay `ping`**, **Throughput TCP `iperf3`**, **Jitter & Packet Loss UDP `iperf3 -u`**), minimal **3× pengulangan per skenario**, dievaluasi dengan **ITU-T G.114** & **ETSI TIPHON**.
  3. **Skenario Uji Terstruktur (4 Skenario Terkunci)**: `Baseline`, `Background Traffic (Tanpa QoS)`, `Background Traffic + OVS HTB QoS Queue (enqueue)`, serta `Link/Spine Failure` (`link s5 s1 down` + pengukuran *STP recovery time*).

---

## 2. Pembagian Jobdesk Detail untuk 6 Anggota (Seimbang / *Rebalanced*)

> **Catatan Identitas Kelompok**: Berdasarkan slide pembagian kelompok pada `references/TUGAS BESAR SDN 23-GAB-02 GANJIL 2627.pptx` (Slide 7), **Kelompok 2 (23-GAB-02)** beranggotakan 6 mahasiswa (`Gerald Habibie Tanod`, `Muhammad Aprilio Rizal Arifin`, `Rezky Gilar Dharmawan`, `Andika Dwiki Kurnia`, `Atthaya Nur Ihsan`, `Johan Tumpal Hutagaol`). Silakan pasangkan nama masing-masing pada **Anggota 1–6** sesuai minat teknis. *(Penunjukan ketua/koordinator dapat menyusul belakangan).*

### Anggota 1 — Topology Architect, Mininet Builder & Bukti Konektivitas
- **Fokus Kerja**: Desain topologi Mininet, VM cadangan (#1), dan pembuktian konektivitas/flow table.
- **Tugas Konkrit**:
  1. Menyusun **Tabel I Pemetaan Node** (`report/tabel-1-pemetaan.md`) — termasuk menjelaskan adopsi **4 Spine × 3 Leaf (7 switch, 12 link)** dan 6 host East-West (`h1..h6`).
  2. Menulis skrip topologi Mininet `topology/custom_topo.py` (`Topo`, `TCLink` dengan parameter `bw` & `delay`, `OVSSwitch`, 7 switch ber-DPID eksplisit `0000000000000001..7`, 12 link Spine–Leaf + link host).
  3. Menyiapkan **VM Linux cadangan** (agar tidak bergantung pada 1 laptop saja), menjalankan verifikasi **`pingall`** (0% dropped) serta **`sudo ovs-ofctl -O OpenFlow10 dump-flows`** pada switch Spine & Leaf (`results/raw/flow_table.txt`, `diagrams/pingall.png`, `diagrams/dump_flows.png`).
  4. Menulis draf **Bagian III.A (Sumber dan Rancangan Topologi)** dan **Bagian IV.A (Pengujian Konektivitas dan Flow Table)**.
- **Deliverable**: `topology/custom_topo.py`, `report/tabel-1-pemetaan.md`, `results/raw/flow_table.txt`, `diagrams/pingall.png`, `diagrams/dump_flows.png`, draf Bagian III.A & IV.A.

### Anggota 2 — SDN Controller, OVS QoS & VM Utama Engineer
- **Fokus Kerja**: VM Linux utama (#2), POX OpenFlow 1.0 (`openflow.spanning_tree + l2_learning`), konfigurasi OVS HTB QoS (`enqueue`), dan mekanisme failover.
- **Tugas Konkrit**:
  1. Menyiapkan **VM Linux utama** (Ubuntu/Mininet VM: `mininet`, `openvswitch-switch`, `pox`, `iperf3`, `tshark`), lalu mengisi **Tabel II Spesifikasi Lingkungan Pengujian** (`report/tabel-2-lingkungan.md`).
  2. Menyiapkan konfigurasi **POX Controller (`controller/start_pox_stp.sh` — `openflow.discovery`, `openflow.spanning_tree --no-flood --hold-down`, `forwarding.l2_learning`)** agar topologi loop *full bipartite mesh* Leaf–Spine berjalan stabil tanpa *broadcast storm*.
  3. Menyiapkan konfigurasi antrean **OVS HTB QoS Queue** dengan aksi `enqueue` OpenFlow 1.0 (untuk skenario perbandingan *Tanpa QoS vs Dengan QoS*) serta memverifikasi mekanisme pemutusan link Spine aktif (`link s5 s1 down`) untuk **Skenario Link Failure**.
  4. Menulis draf **Bagian III.B (Lingkungan Pengujian)**.
- **Deliverable**: `controller/`, konfigurasi OVS HTB QoS, `report/tabel-2-lingkungan.md`, draf Bagian III.B.

### Anggota 3 — QoS Benchmark Executor & Scenario Engineer
- **Fokus Kerja**: Otomasi skrip uji & pengambilan seluruh data mentah `ping` + `iperf3` (semua skenario × min. 3 run).
- **Tugas Konkrit**:
  1. Merancang & menulis skrip uji QoS (`scripts/run_qos_tests.py` / `.sh`) bersama Anggota 1 & 2 untuk skenario khas Leaf-Spine:
     - **Skenario 1 (Baseline East-West)**: `h1 (Leaf-1) → h5 (Leaf-3)` tanpa beban latar.
     - **Skenario 2A (Background Traffic — Tanpa QoS)**: `h1 → h5` bersamaan dengan trafik latar paralel East-West (`h2 → h6`, `h3 → h4`).
     - **Skenario 2B (Background Traffic + OVS HTB QoS)**: skenario sama dengan 2A namun dengan antrean prioritas OVS HTB aktif dari Anggota 2 (membandingkan langsung efek *Tanpa QoS vs Dengan QoS*).
     - **Skenario 3 (Link/Spine Failure)**: memutus 1 link aktif Spine–Leaf (`link s5 s1 down`) saat trafik berjalan + mencatat waktu pemulihan STP (`ping -i 0.2`).
  2. Menjalankan **minimal 3× pengulangan (`run1`, `run2`, `run3`)** per skenario untuk `ping` (Delay), `iperf3` TCP (Throughput), dan `iperf3 -u` UDP (Jitter & Packet Loss).
  3. Menyimpan seluruh log mentah berstandar penamaan baku ke `results/raw/` dan menulis draf **Bagian III.C (Skenario Pengujian)**.
- **Deliverable**: `scripts/run_qos_tests.py`, seluruh log mentah di `results/raw/`, draf Bagian III.C.

### Anggota 4 — QoS Data Analyst, Visualizer & TIPHON Evaluator
- **Fokus Kerja**: Validasi log mentah, kalkulasi rata-rata, grafik 300 DPI, dan analisis standar QoS.
- **Tugas Konkrit**:
  1. Mengecek keutuhan log `results/raw/` bersama Anggota 3 secara langsung saat pengujian berlangsung agar tidak ada log error/kosong.
  2. Menulis skrip parser (`scripts/parse_qos.py`) untuk menghitung rata-rata 3 run per skenario sesuai **Persamaan (1)–(3)** (`Throughput`, `Packet Loss`, `Delay`, `Jitter`), menghasilkan `results/processed/rekap_qos.csv` dan **Tabel III** (`report/tabel-3-qos.md`).
  3. Menulis skrip plotting (`scripts/plot_qos.py`) untuk menghasilkan **4 grafik terpisah beresolusi 300 DPI** (`grafik_delay.png`, `grafik_throughput.png`, `grafik_packet_loss.png`, `grafik_jitter.png`) di `results/processed/`.
  4. Menulis **Bagian IV.B (Hasil Pengukuran QoS)** dan **Bagian IV.C (Analisis)** — membandingkan antarskenario (%), mengaitkan dengan karakter *2-hop Leaf-Spine* & STP failover, serta mengevaluasi terhadap **ITU-T G.114** dan **ETSI TIPHON**.
- **Deliverable**: `scripts/parse_qos.py`, `scripts/plot_qos.py`, `results/processed/*`, `report/tabel-3-qos.md`, draf Bagian IV.B & IV.C.

### Anggota 5 — Diagram Designer, Literature Reviewer & IEEE Reference Manager
*(Dapat bekerja paralel sejak Hari ke-1 tanpa menunggu simulasi VM selesai)*
- **Fokus Kerja**: Gambar topologi formal (`Gbr. 1`, `Gbr. 2`), Bagian II (Tinjauan Pustaka), dan daftar Referensi IEEE.
- **Tugas Konkrit**:
  1. Menyimpan tangkapan gambar topologi asli dari *Sultan et al. (2020)* ke `diagrams/gbr1_asli.png`, lalu menggambar ulang rancangan kelompok **Leaf-Spine 4 Spine × 3 Leaf + 6 Host** di **draw.io / Visio** ke `diagrams/gbr2_rancangan.png` (sinkron dengan `s1..s7` & `h1..h6`).
  2. Menulis draf **Bagian II (Tinjauan Pustaka)**: `A. SDN & OpenFlow`, `B. Mininet & POX`, `C. Parameter QoS (Persamaan 1–3)`, dan `D. Penelitian Terkait` (3–5 paper dari `docs/topology_and_references.md`).
  3. Mengelola daftar **Referensi gaya IEEE** (≥ 10 referensi, ≥ 5 artikel jurnal/prosiding) agar urut sesuai kemunculan sitasi `[1], [2], ...`.
- **Deliverable**: `diagrams/gbr1_asli.png`, `diagrams/gbr2_rancangan.png`, draf Bagian II, Daftar Referensi IEEE.

### Anggota 6 — Pendahuluan, Paper Assembler, Slide Designer & Submission Auditor
*(Mulai bekerja sejak Hari ke-1 pada Bagian I, template DOCX, dan kerangka slide agar tidak menumpuk di akhir)*
- **Fokus Kerja**: Bagian I (Pendahuluan), integrasi paper 6–8 halaman, slide presentasi, dan packaging `.zip`.
- **Tugas Konkrit**:
  1. **Sejak Fase 1**: Menulis draf **Bagian I (Pendahuluan)** (latar belakang data center East-West & SDN, rumusan masalah, tujuan, kontribusi pembeda kelompok) serta menyiapkan file template DOCX (`references/template laporan/Template Laporan Tugas Besar SDN GANJIL 2627.docx`) dan kerangka `slides/`.
  2. **Fase Akhir**: Menggabungkan seluruh bagian hingga rapi **6–8 halaman**, menulis **Abstrak (150–250 kata, 1 paragraf, tanpa sitasi)** dan **Bagian V (Kesimpulan)** setelah `Tabel III` keluar, serta melengkapi **Lampiran A–C**.
  3. Menyelesaikan **slide presentasi** (`slides/`) untuk durasi **15 menit** + daftar pertanyaan antisipasi sesi **5 menit tanya jawab**.
  4. Menjalankan audit akhir H-1 dan mengemas arsip **`submission/TUBES_SDN_Kel2_23-GAB-02.zip`** (mengecualikan `.agent/`, `.git/`, `__pycache__/`, dan file temporer).
- **Deliverable**: Draf Bagian I, `report/` (DOCX & PDF final 6–8 hal), `slides/`, `submission/TUBES_SDN_Kel2_23-GAB-02.zip`.

---

## 3. Alur Eksekusi Paralel (Agar Tidak Saling Menunggu)

| Fase | Jalur Teknis & Simulasi (Anggota 1, 2, 3, 4) | Jalur Diagram & Penulisan (Anggota 5, 6) |
| :--- | :--- | :--- |
| **Fase 1: Persiapan & Desain Awal** | **[SELESAI]** Daftar Opsi 4 ke dosen; **A1** susun `Tabel I` & VM cadangan; **A2** siapkan VM utama + POX + `Tabel II`; **A3 & A4** siapkan kerangka skrip `run_qos_tests.py` & `parse_qos.py` | **A5** simpan `Gbr. 1`, cek kesesuaian `Gbr. 2` (`.drawio`/`.png` sudah ada) & tulis **Bagian II**; **A6** tulis **Bagian I**, siapkan template DOCX & kerangka `slides/` |
| **Fase 2: Implementasi & Simulasi** | **A1** tulis `custom_topo.py`, ambil bukti `pingall` & `dump-flows`; **A2** jalankan POX STP, OVS HTB QoS, & siapkan *Link Failure*; **A3** (divalidasi **A4**) eksekusi semua skenario × 3 run ke `results/raw/` | **A5** lengkapi Referensi IEEE (≥ 10 sitasi); **A6** isi slide bagian Pendahuluan, Arsitektur Topologi, dan Metodologi |
| **Fase 3: Olah Data & Analisis** | **A4** parse `results/raw/` → `Tabel III` + 4 grafik 300 DPI + tulis **Bagian IV.B–C** (TIPHON/ITU-T); **A1–A3** selesaikan draf **Bagian III & IV.A** | **A6** gabungkan seluruh bagian naskah, rapikan halaman (**6–8 hal**), tulis **Abstrak**, **Bagian V**, dan **Lampiran A–C** |
| **Fase 4: Final Audit & Gladi Bersih** | **Semua anggota (A1–A6)** cek silang angka & flow table; latihan menjawab pertanyaan teknis dosen | **A6** ekspor PDF, audit isi ZIP, kemas `submission/TUBES_SDN_Kel2_23-GAB-02.zip` H-1 presentasi |

---

### 3A. Timeline Pengerjaan Mingguan (*Accelerated Weekly Sprint* — Sisa 2–3 Minggu)

**Status Terkini**:
- **Sudah selesai**: Pendaftaran **Opsi 4 Leaf-Spine (`arXiv:2009.08492`)** ke dosen *(2 minggu lalu)* dan file rancangan `diagrams/gbr2_rancangan.drawio` / `diagrams/gbr2_rancangan.png`.
- **Belum ada di workspace**: skrip `topology/`, `controller/`, `scripts/`, log mentah `results/raw/`, hasil olahan `results/processed/`, `diagrams/gbr1_asli.png`, naskah `report/`, `slides/`, dan arsip `submission/`.

Karena pendaftaran sudah dilakukan ± 2 minggu lalu (menuju batas presentasi **Minggu 15–16** serta pengumpulan **H-1 jadwal presentasi**), timeline dipadatkan langsung ke fase eksekusi:

| Minggu | Target / Milestone Utama (*Definition of Done*) | Fokus Kerja per Anggota (A1–A6) |
| :--- | :--- | :--- |
| **Minggu Ini (Sprint 1)** **Setup VM, Kode Inti, & Draf Awal** | • 2 VM Linux siap jalan (`mn`, `ovs`, `pox`, `iperf3`)<br>• `topology/custom_topo.py` + POX STP (`openflow.spanning_tree`) berjalan & **`pingall` 0% dropped**<br>• Bukti `dump-flows`, `diagrams/gbr1_asli.png`, `Tabel I–II`, & draf Bagian I–II selesai<br>• *Dry-run* 1× semua skenario berhasil | • **A1**: Finalisasi `Tabel I`, siapkan VM cadangan (#1), tulis `custom_topo.py`, uji `pingall` & `ovs-ofctl dump-flows` (`diagrams/*.png`, `flow_table.txt`), tulis Bagian III.A & IV.A<br>• **A2**: Setup VM utama (#2), isi `Tabel II`, jalankan POX STP + siapkan aturan **OVS HTB QoS** (Skenario 2B) & uji `link s5 s1 down`, tulis Bagian III.B<br>• **A3**: Susun `run_qos_tests.py` & lakukan *dry-run* 1× semua skenario untuk cek format log<br>• **A4**: Buat & uji `parse_qos.py` + `plot_qos.py` memakai log *dry-run* A3<br>• **A5**: Simpan `diagrams/gbr1_asli.png`, sinkronkan label `gbr2_rancangan`, tulis Bagian II + ≥ 10 Referensi IEEE<br>• **A6**: Siapkan dokumen template DOCX + kerangka `slides/`, tulis Bagian I (Pendahuluan) |
| **Minggu Depan (Sprint 2)** **Pengambilan Data 3× Run, Grafik & Paper Utuh** | • Seluruh data mentah **min. 3× pengulangan (`run1..3`)** lengkap di `results/raw/`<br>• `Tabel III` & **4 grafik 300 DPI** final<br>• Draf utuh paper **6–8 halaman** (Bagian I–V + Abstrak + Lampiran) selesai | • **A3** *(didampingi A2)*: Eksekusi pengambilan data penuh 3× run seluruh skenario (*Baseline*, *BG No-QoS*, *BG + HTB QoS*, *Link Failure + recovery*) → `results/raw/`, tulis Bagian III.C<br>• **A4**: Validasi kelengkapan log, jalankan `parse_qos.py` (`rekap_qos.csv` & `Tabel III`) + `plot_qos.py` (4 grafik 300 DPI), tulis Bagian IV.B & IV.C (ITU-T G.114 / ETSI TIPHON)<br>• **A1 & A2**: Review teknis kesesuaian angka topologi & flow table di Bagian IV<br>• **A5**: Rapikan penomoran sitasi `[1]..[n]` seluruh naskah<br>• **A6**: Gabungkan seluruh bab ke DOCX, tulis **Abstrak (150–250 kata)**, **Bagian V**, & **Lampiran A–C**; sesuaikan panjang **6–8 halaman** |
| **Minggu Presentasi (Sprint 3 — Maks. H-1)** **Audit Final, ZIP & Gladi Bersih** | • Paper PDF final tervalidasi **6–8 halaman**<br>• Slide **15 menit** siap tampil<br>• Arsip `submission/TUBES_SDN_Kel2_23-GAB-02.zip` terkumpul **paling lambat H-1 jadwal presentasi** | • **A6**: Audit seluruh ketentuan template DOCX/PDF, rampungkan `slides/`, kemas `submission/TUBES_SDN_Kel2_23-GAB-02.zip` (mengecualikan `.agent/` & file temporer)<br>• **A1–A5**: Review silang berkas masing-masing & lengkapi `report/ai-usage-log.md`<br>• **A1–A6 (Semua)**: **Gladi bersih presentasi 15 menit** + simulasi Q&A 5 menit (alasan 4×3 Leaf-Spine, POX `spanning_tree`, pembacaan `dump-flows`, efek HTB QoS, & kategori TIPHON) |

> **Catatan Jika Presentasi Sudah Tinggal 1–2 Minggu**: Padatkan **Sprint 1** menjadi target **Hari 1–4 minggu ini** dan **Sprint 2** pada **Hari 5–7 minggu ini**, sehingga minggu depan langsung fokus ke **Sprint 3** (audit, slide, gladi bersih, dan pengumpulan H-1).

---

## 4. Pembagian Waktu Presentasi (15 Menit + 5 Menit Tanya Jawab)

Pembagian porsi bicara (± 2–3 menit/orang) agar seluruh anggota siap menjawab pada sesi tanya jawab:
1. **Anggota 6 (± 2,0 menit)**: Pembukaan, latar belakang Data Center East-West & SDN, rumusan masalah, serta kontribusi pembeda dari *Sultan et al. (2020)*.
2. **Anggota 5 (± 2,5 menit)**: Tinjauan singkat literatur terkait serta visual **Gbr. 1 vs Gbr. 2** (*4 Spine × 3 Leaf*).
3. **Anggota 1 (± 2,5 menit)**: **Tabel I Pemetaan Node**, arsitektur `custom_topo.py` (7 switch, 12 link, 6 host), serta bukti **`pingall` & `ovs-ofctl dump-flows`**.
4. **Anggota 2 (± 2,5 menit)**: Spesifikasi VM (**Tabel II**), implementasi **POX STP (`openflow.spanning_tree + l2_learning`)**, konfigurasi **OVS HTB QoS (`enqueue`)**, dan mekanisme *Link Failure*.
5. **Anggota 3 (± 2,5 menit)**: Rancangan & eksekusi skenario pengujian (Baseline, Background Traffic, Link Failure) beserta minimal 3× pengulangan.
6. **Anggota 4 (± 3,0 menit)**: Pemaparan **Tabel III**, 4 grafik QoS, analisis standar **ITU-T G.114 / ETSI TIPHON**, dan penutup/kesimpulan menuju sesi Q&A 5 menit.

---

## 5. Draf Siap Salin — Lampiran A Template DOCX (`Pembagian Tugas Anggota`)

| No | Nama | NIM | Kontribusi |
| :-: | :--- | :--- | :--- |
| 1 | `[Nama Anggota 1]` | `[NIM]` | Pemetaan node Leaf-Spine (`Tabel I`), penulisan skrip topologi Mininet 7 switch / 12 link (`custom_topo.py`), verifikasi `pingall` & `ovs-ofctl dump-flows`, serta penyusunan Bagian III.A & IV.A. |
| 2 | `[Nama Anggota 2]` | `[NIM]` | Konfigurasi VM Linux dan pencatatan lingkungan pengujian (`Tabel II`), implementasi POX Controller OpenFlow 1.0 (`openflow.spanning_tree + l2_learning`), konfigurasi OVS HTB QoS & mekanisme failover, serta penyusunan Bagian III.B. |
| 3 | `[Nama Anggota 3]` | `[NIM]` | Perancangan skenario uji East-West (Baseline, Background Traffic, Link Failure), pembuatan skrip otomasi `ping` & `iperf3`, pengambilan log mentah minimal 3× pengulangan per skenario, serta penyusunan Bagian III.C. |
| 4 | `[Nama Anggota 4]` | `[NIM]` | Validasi log mentah, pembuatan skrip parser & rata-rata QoS (`Tabel III`), pembuatan 4 grafik QoS 300 DPI, serta analisis hasil perbandingan terhadap standar ITU-T G.114 / ETSI TIPHON pada Bagian IV.B & IV.C. |
| 5 | `[Nama Anggota 5]` | `[NIM]` | Penyusunan gambar topologi asli (`Gbr. 1`) dan desain draw.io/Visio (`Gbr. 2`), penulisan Bagian II (Tinjauan Pustaka & Penelitian Terkait), serta pengelolaan daftar Referensi gaya IEEE. |
| 6 | `[Nama Anggota 6]` | `[NIM]` | Penulisan Bagian I (Pendahuluan), Abstrak, Bagian V (Kesimpulan), Lampiran A–C, penyuntingan akhir paper 6–8 halaman sesuai template resmi, desain slide presentasi 15 menit, dan pengemasan arsip `TUBES_SDN_Kel2_23-GAB-02.zip`. |
