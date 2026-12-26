# Sintesis Audit Final 3-Lensa, Panduan Presentasi (15+5 Menit), & Packaging Pengumpulan — Kelompok 2 (`23-GAB-02`)

**Mata Kuliah / Program Studi**: Software Defined Network (SDN) — S1 Teknik Telekomunikasi, Telkom University Jakarta  
**Judul Laporan**: *Implementasi dan Evaluasi QoS Jaringan SDN Leaf-Spine 4×3 Menggunakan Mininet dan POX Controller*  
**Dokumen yang Diaudit**: [Laporan_SDN_Kel2_23-GAB-02.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Laporan_SDN_Kel2_23-GAB-02.docx) (`3.083.011 B`, **8 Halaman A4**) beserta kode simulasi, 18 log mentah `iperf3`, rekaman Wireshark, dan grafik 300 DPI  
**Target Arsip Akhir**: `submission/TUBES_SDN_Kel2_23-GAB-02.zip`

> [!IMPORTANT]
> **Kesimpulan Kesiapan Tim**: Secara substansi teknis dan integritas ilmiah, pekerjaan Kelompok 2 (`23-GAB-02`) berada dalam kondisi **sangat kuat dan 100% jujur secara empiris**: seluruh **18 log mentah `iperf3`** cocok dengan `rekap_qos.csv`, `Tabel III`, ketiga grafik `300 DPI`, dan naskah `.docx` dengan **selisih `0,000`**; seluruh **14 referensi IEEE (`[1]`–`[14]`) terbukti nyata (`0` fiktif, `0` dicabut/retraksi)**; serta struktur laporan memenuhi batas **8 halaman A4** dan **Lampiran A–C**. Sebelum mengeksekusi arsip final `.zip`, tim hanya perlu menuntaskan **3 Tindakan Wajib (*Blockers*) pada Bagian 2.1** (mengganti placeholder email ketua di halaman 1 `.docx`, menaruh slide `.pptx`/`.pdf` di `slides/`, dan menjalankan skrip *packaging* bersih pada Bagian 5).

---

## Bagian 1 — Ringkasan Eksekutif Audit 3-Lensa

Naskah akhir dan repositori kerja Kelompok 2 telah diperiksa secara silang (*read-only*, `0` berkas kerja dimodifikasi selama audit) melalui tiga instrumen audit independen yang seluruh keluarannya lulus validasi skema terprogram (`exit code 0` pada keempat validator):

### 1.1 Dasbor Perbandingan Hasil Audit Lintas-Lensa

| Dimensi Pemeriksaan | Lensa 1 — `/sitaka-audit`<br>*(Bibliografi & Klaim Teks Penuh)* | Lensa 2 — `/audit`<br>*(Kepatuhan Panduan & Koherensi Riset)* | Lensa 3 — `/submission-auditor`<br>*(Kesiapan Paket & Presentasi 5-Gate)* |
| :--- | :--- | :--- | :--- |
| **Fokus Utama** | Keaslian 14 referensi IEEE, sapuan DOI CrossRef/OpenAlex, & uji fakta 66 klaim terhadap PDF sumber | Kepatuhan rubrik PPTX/Templat DOCX (`Gates 0–6`) + rantai penalaran ilmiah (`RC01`–`RC10` & 5 Lensa Penelaah) | Kelengkapan artefak kode, paritas numerik data mentah QoS, format 8 hlm. A4, Lampiran A–C, slide, & skrip `.zip` |
| **Status Validator Skema** | **`0 / 0 / 0` (`VALID`)**<br>(`extraction.json`, `verification.json`, `fact_check.json`) | **`0` (`OK`)**<br>(`validate_research_audit.py` pada `audit.json`) | **`PASS` Verifikasi Programatik**<br>(Rekalkulasi parser QoS `0,000` deviasi & AST PowerShell `0` galat) |
| **Skor / Putusan Utama** | • **14 Referensi**: `11 CORRECT`, `3 MINOR_INCONSISTENCY`, **`0 MAJOR`**, **`0 RETRACTED`**, **`0` Fiktif**<br>• **7/7 DOI CrossRef**: `HTTP 200 OK`<br>• **66 Klaim (`12/14` teks penuh, `sim=1.000`)**: `43 SUPPORTED` (`65,2%`), `16 INCONCLUSIVE` (`24,2%`), `7 NO_FULLTEXT` (`10,6%`) | • **Jalur 1 (`Gates 0–6`)**: `Gates 0, 1, 2, 3` **Pass**; `Gates 4, 5, 6` **Needs work**<br>• **Jalur 2 (`RC01`–`RC10`)**: `4/10` bersih penuh (`RC01, RC02, RC03, RC10`); `6/10` memuat catatan terarah<br>• **8 Temuan**: **`0` Critical**, **`0` Major**, **`5` Moderate**, **`3` Minor** | • **Gate 1 (Topologi & Simulasi)**: **`[PASS]` (`10/10`)**<br>• **Gate 2 (Data Mentah & QoS)**: **`[PASS]` (`8/8`)**<br>• **Gate 3 (Paper 8 Hal. A4)**: **`[FAIL]`** *(1 placeholder email)*<br>• **Gate 4 (Lampiran A–C)**: **`[PASS]` (`3/3`)**<br>• **Gate 5 (Slide & ZIP)**: **`[FAIL]`** *(menunggu slide & build)* |
| **Kekuatan Utama Terbukti** | Ketujuh angka kuantitatif studi terkait (`[2]`, `[9]`–`[14]`), rumus jitter RFC 3550 `[8]`, dan dokumentasi `ovs-ofctl` `[5]` terverifikasi langsung pada dokumen sumber *open-access*. | Logika deduktif masalah *loop* L2 Leaf-Spine → 4 kontribusi POX STP → kesimpulan sangat solid; pelaporan *loss* `~45%` & *outlier* TCP jujur tanpa manipulasi data. | `7` switch (`≥5`), `12` tautan `100M/2ms`, `18` log `iperf3` + `pcapng` (`597.448 B`) + `3` grafik `2250×1350 @ 300 DPI` + `6` NIM anggota cocok 100% dengan Slide 7 PPTX dosen. |
| **Temuan Kunci yang Perlu Ditindaklanjuti** | 1. Label Leaf `b1/b2` di naskah vs `s1/s2` pada `Fig. 1` `[2]` (`#54`).<br>2. Tabel 5 kategori TIPHON tidak berada di `ETSI TS 101 329-5` `[3]`, melainkan `TR 101 329` (`#20, #21, #64, #65`).<br>3. PDF `[7]` Kaur et al. di balik *login* ResearchGate. | 1. Placeholder `[email.ketua@...]` di hlm. 1 (`F-07`) & paket `slides/` + `.zip` (`Gate 6`).<br>2. Label `b1/b2` vs `s1/s2` `Gbr. 1` (`F-06`) & kualifikasi *failover* `~32 s` (`F-05`).<br>3. Pertahanan metodologi *Delay* (`F-01`), plafon PPS VM (`F-02`), & variansi TCP `n=3` (`F-03`). | 1. Ganti `[email.ketua@student.telkomuniversity.ac.id]` di hlm. 1 `.docx`.<br>2. Simpan slide final `.pptx`/`.pdf` ke `slides/`.<br>3. Kemas `submission/TUBES_SDN_Kel2_23-GAB-02.zip` memakai *clean-staging whitelist* (kecualikan 12 file draf di `report/`). |

### 1.2 Catatan Atribusi Layanan Metadata Ilmiah (`CrossRef` & `OpenAlex`)

> [!NOTE]
> **Atribusi Sumber Verifikasi Bibliografi**: Pemeriksaan metadata daftar pustaka dan status pencabutan (*retraction check* via ruas `update-to` dan `relation`) memanfaatkan **CrossRef REST API** (`https://api.crossref.org/works/<doi>`, ketentuan layanan: `https://www.crossref.org/documentation/retrieve-metadata/rest-api/tips-for-using-the-crossref-rest-api/`) serta katalog terbuka **OpenAlex API (CC0)** (`https://help.openalex.org/`). Verifikasi klaim teks penuh dilakukan terhadap dokumen akses-terbuka dari repositori resmi masing-masing penerbit (`arxiv.org`, `etsi.org`, `usenix.org`, `conferences.sigcomm.org`, `rfc-editor.org`, dan `docs.openvswitch.org`) sesuai ketentuan hak cipta dan batas akses wajar (*fair use*) akademik.

---

## Bagian 2 — Rekonsiliasi Temuan & Rencana Tindak Lanjut Terprioritas

Seluruh temuan dari ketiga auditor telah digabungkan berdasarkan **akar masalah hulu (*deduplicated by root cause*)** agar anggota tim tidak mengerjakan revisi ganda dan tahu persis mana yang wajib diselesaikan sebelum membuat `.zip`, mana penyempurnaan teks cepat yang disarankan, dan mana yang cukup disiapkan sebagai amunisi jawaban saat sesi tanya jawab dosen.

### 2.1 Prioritas 1 — Wajib Sebelum Pengumpulan (`Blockers` Pengemasan Akhir)

Ketiga butir berikut **wajib tuntas** sebelum arsip `submission/TUBES_SDN_Kel2_23-GAB-02.zip` dikumpulkan:

1. **Ganti Placeholder Email Ketua di Halaman 1 Laporan (`Gate 3.3` / `F-07`) — *PIC: Johan (`A6`) & Gerald (`A1`)***
   - **Lokasi**: Halaman 1 [Laporan_SDN_Kel2_23-GAB-02.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Laporan_SDN_Kel2_23-GAB-02.docx), baris ke-6 tepat di bawah afiliasi program studi, masih tertulis literal `[email.ketua@student.telkomuniversity.ac.id]`.
   - **Tindakan**: Ganti seluruh string tersebut (**hapus tanda kurung siku `[` dan `]`**) dengan alamat email mahasiswa resmi Telkom University milik Ketua Kelompok (**Gerald Habibie Tanod**). Pastikan jumlah halaman dokumen tetap **tepat 8 halaman A4** (rentang wajib 6–8 halaman), simpan `.docx`, dan disarankan mengekspor salinan pendamping `report/Laporan_SDN_Kel2_23-GAB-02.pdf`.
2. **Masukkan Berkas Presentasi Final ke Direktori `slides/` (`Gate 5` / `Gate 6`) — *PIC: Johan (`A6`) & Seluruh Anggota***
   - **Lokasi**: Direktori `slides/` saat ini baru berisi `.gitkeep` (`0 B`).
   - **Tindakan**: Susun dek presentasi **12 slide** mengikuti cetak biru **Bagian 3** di bawah, lalu simpan berkas final `slides/Presentasi_SDN_Kel2_23-GAB-02.pptx` (dan sangat disarankan beserta `slides/Presentasi_SDN_Kel2_23-GAB-02.pdf` untuk mencegah pergeseran font saat ditampilkan di komputer kelas).
3. **Bangun Arsip Bersih `submission/TUBES_SDN_Kel2_23-GAB-02.zip` (`Gate 5`) — *PIC: Johan (`A6`)***
   - **Tindakan**: Tutup Microsoft Word dan PowerPoint terlebih dahulu (agar tidak ada berkas sementara `~$*`), lalu jalankan skrip *clean-staging* pada **Bagian 5**. Skrip tersebut otomatis menolak berjalan bila placeholder email masih tersisa atau `slides/` masih kosong, serta otomatis membuang **12 berkas draf kerja** dan folder `report/sections/` agar isi `.zip` 100% bersih.

---

### 2.2 Prioritas 2 — Penyempurnaan Presisi Ilmiah Laporan (Opsional Cepat Sebelum Kunci Final `.docx`)

Selagi membuka [Laporan_SDN_Kel2_23-GAB-02.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Laporan_SDN_Kel2_23-GAB-02.docx) untuk mengganti email ketua pada halaman 1, tim sangat disarankan menerapkan 4 pelurusan presisi ringan berikut (tanpa mengubah jalannya simulasi maupun angka data QoS, dan tetap menjaga panjang 8 halaman A4):

1. **Koreksi Label 2 Switch Leaf pada `Gbr. 1` (*Sultan et al.* `[2]` `Fig. 1`) dari `b1, b2` Menjadi `s1, s2` *(Temuan Konvergen `/audit F-06` & `/sitaka-audit #54` — PIC: Gerald `A1` & Atthaya `A5`)***
   - **Akar Masalah**: Inspeksi resolusi tinggi atas halaman 2 PDF asli [arxiv-2009-08492.pdf](file:///c:/Users/Pongo/Documents/SDN%20TUBES/references/papers/arxiv-2009-08492.pdf) dan [gbr1_asli.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/gbr1_asli.png) yang tercetak pada `Gbr. 1` membuktikan bahwa kedua switch Leaf di bawah `NAT 1` dan `NAT 0` berlabel **`s2` dan `s1`** (terhubung ke host `h2` dan `h1`, ditambah switch publik `s0` di atas lapisan Spine), **bukan `b1` dan `b2`**.
   - **Perbaikan Cepat**:
     - Pada **Bab III.A paragraf 1**: ubah frasa *"dua Leaf (b1 dan b2)"* menjadi *"dua Leaf (s1 dan s2 pada Fig. 1)"*, serta tambahkan satu klausa singkat bahwa dari dua kandidat Spine berlatensi `< 6 mikrosekon` (`switch0` dan `switch4` di Bab II.D & Sec. IV `[2]`), kelompok mempertahankan `switch0` sebagai `s1` dan hanya menyederhanakan satu node (`switch4`) agar konfigurasi simetris **4×3 (7 switch)** tetap terjaga.
     - Pada **Tabel I baris 6–7**: ubah `Leaf Node 1 (b1)` dan `Leaf Node 2 (b2)` menjadi `Leaf Node 1 (s1, Fig. 1)` dan `Leaf Node 2 (s2, Fig. 1)`. *(Bab II.D paragraf 1 sendiri sudah aman karena menulis "lima Spine dan dua Leaf beserta switch publik s0" tanpa menyebut `b1/b2`).*

2. **Lengkapi Atribusi Standar ETSI TIPHON `[3]` *(Temuan `/sitaka-audit #20, #21, #64, #65` & `/audit F-04` — PIC: Atthaya `A5` & Andika `A4`)***
   - **Akar Masalah**: Pemeriksaan penuh seluruh 35 halaman PDF resmi `ETSI TS 101 329-5 V1.1.1 (2000-11)` membuktikan bahwa dokumen *Part 5* tersebut memiliki judul sampul resmi ***"TIPHON Release 3; Technology Compliance Specification; Part 5: Quality of Service (QoS) measurement methodologies"*** dan hanya mengatur **metodologi pengukuran** *Packet Delay Variation* (jitter) serta *Packet Loss*, tanpa memuat tabel klasifikasi 5 tingkat (*Sangat Bagus* s.d. *Sangat Buruk*: `0 / ≤75 / ≤125 / ≤225 / >225 ms` dan `0% / ≤3% / ≤15% / ≤25% / >25%`). Pembagian kelas QoS berasal dari keluarga dokumen induk **`ETSI TR 101 329 V2.1.1 (1999-06)`** (*General aspects of Quality of Service*) sebagaimana diadaptasi luas dalam literatur pengujian QoS jaringan IP/SDN di Indonesia.
   - **Perbaikan Cepat**:
     - Pada **Referensi `[3]`**: gunakan judul resmi sampul ETSI: `ETSI, TIPHON Release 3; Technology Compliance Specification; Part 5: Quality of Service (QoS) measurement methodologies, ETSI TS 101 329-5 V1.1.1, Nov. 2000.`
     - Pada **Bab II.C paragraf terakhir & Bab IV.C**: sebutkan secara presisi bahwa metodologi evaluasi mengacu pada standar ETSI TIPHON (`ETSI TS 101 329-5` [3] beserta skema klasifikasi indeks 5 kategori berbasis seri `ETSI TR 101 329`).

3. **Guardrail Sumber Open-Access (`GEMINI.md`) pada Referensi `[7]` *Kaur et al. (2014)* & Kosmetik Minor Pustaka *(Temuan `/sitaka-audit NO_FULLTEXT` & `/audit Bab 7` — PIC: Atthaya `A5`)***
   - **Akar Masalah**: Metadata `[7]` (*S. Kaur, J. Singh, dan N. S. Ghumman, "Network programmability using POX controller," Proc. ICCCS, 2014, hlm. 134–138*) 100% nyata (OpenAlex `W6922374580`), namun tautan PDF-nya di ResearchGate berada di balik *login gate* dan berkas PDF-nya belum diarsipkan di `references/papers/`. Seluruh klaim teknis POX OpenFlow 1.0 pada naskah sesungguhnya sudah didukung silang secara terbuka oleh `[2]` (*Sultan et al.*) dan `[9]` (*Jayawardena et al.*).
   - **Perbaikan / Kesiapan**: Pastikan tim menyimpan salinan PDF bebas *login gate* (misalnya dari cermin repositori akademik terbuka) apabila dosen meminta bukti PDF seluruh 14 referensi. Secara opsional cepat: pada Bab II.A paragraf 2, geser `[4]` ke akhir kalimat *"...menyediakan kernel datapath berkinerja tinggi [4]."* dan sisakan `[5]` pada kalimat `ovs-ofctl`; pada Bab II.D paragraf 4 (`[11]`), tambahkan kata *"target"* (*"menjaga target aliran prioritas f1 sebesar 6 Mbps dan f2 sebesar 4 Mbps secara proporsional"*); serta pada Referensi `[5]`, tambahkan tahun/tanggal akses (`[Diakses: 21 Des. 2026]`).

4. **Kualifikasi Kalimat Klaim *Failover* STP (`~32 Detik` Jeda `hard_timeout=30` + `ip neigh flush all`) *(Temuan `/audit F-05` & `F-08` — PIC: Johan `A6` & Aprilio `A2`)***
   - **Akar Masalah**: Prosedur aktual Skenario 3 di Bab III.C menunggu `~32 detik` hingga aturan reaktif `forwarding.l2_learning` (`hard_timeout=30` detik) kedaluwarsa lalu menjalankan `ip neigh flush all` sebelum mengukur 3× `iperf3`. Oleh sebab itu, pernyataan di Abstrak (*"failover STP pada POX OpenFlow 1.0 bekerja andal"*) dan Bab IV.A (*"arus data otomatis berpindah"*) perlu dikualifikasi agar tidak disalahartikan sebagai *sub-second in-flight automatic failover*.
   - **Perbaikan Cepat**: Sisipkan keterangan singkat pada Abstrak/Bab IV.A bahwa **sesudah jeda konvergensi STP/`hard_timeout` 30 detik dan pembaruan ARP**, kapasitas jalur cadangan melalui Spine `s2` pulih **95,3%** (`29,63 Mbps`). Catat pula bahwa tangkapan layar `Gbr. 6a` berasal dari sesi verifikasi *control plane* 18 Desember 2026 (`-t 10`), sedangkan data kuantitatif S3 diambil pada sesi terpadu 21 Desember 2026 (`-t 15`, selaras [s3_link_failure_ping_recovery.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/qos/s3_link_failure_ping_recovery.png)).

---

### 2.3 Prioritas 3 — Catatan Metodologis untuk Pertahanan Presentasi (Tanpa Mengubah Data Mentah)

Ketiga poin berikut merupakan karakteristik inheren eksperimen emulasi satu VM yang **sudah dilaporkan secara jujur di naskah** dan cukup dikuasai oleh seluruh anggota sebagai argumen metodologis saat presentasi:

1. **Absennya Kolom `Delay` (`ping` ≥3×) pada Tabel III vs Slide 4 PPTX (`/audit F-01`, `/submission-auditor Gate 2.1`)**:
   - Kelompok mengunci evaluasi kuantitatif Tabel III pada **3 metrik `iperf3` sisi *receiver*** (*Throughput* TCP, *Packet Loss* UDP, dan *Interarrival Jitter* UDP sesuai RFC 3550) agar seluruh metrik utama diukur oleh satu instrumen trafik ujung-ke-ujung yang konsisten.
   - Utilitas `ping` tetap dijalankan dan dilampirkan buktinya secara utuh khusus untuk **verifikasi konektivitas matriks penuh** ([pingall_verify.txt](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/raw/pingall_verify.txt): `0% dropped, 30/30 received`) dan **verifikasi pemulihan jalur pasca-failover S3** (`ping -c 4`: `0% loss`, RTT rata-rata `56,029 ms`), sementara delay propagasi dasar `TCLink` 2-hop telah ditentukan secara deterministik sebesar **`12 ms` RTT** (`1 + 2 + 2 + 1 = 6 ms` searah).

2. **Efek *Single-VM PPS Ceiling* (`~25–31 Mbps`) pada *Packet Loss* UDP `-b 50M` (`~44%–46%`) & Sifat Beban Latar S2 (`/audit F-02`)**:
   - Satu VM VirtualBox (`4 vCPU`, `5,8 GiB RAM`) yang menjalankan 7 switch OVS + 6 *namespace* host + POX Python memiliki plafon penerusan efektif di pita **`~25–31 Mbps`** (terlihat konsisten baik pada TCP `28,87–31,10 Mbps` maupun laju terima aktual UDP `23,90–28,80 Mbps`).
   - Karena uji UDP menembakkan laju konstan `-b 50M` (`~4.310` datagram/detik) tanpa kendali kongesti, kelebihan `~22 Mbps` langsung terbuang sejak Skenario 1 (`45,845%`). Akibat saturasi plafon ini, selisih tipis `45,845%` (S1) vs `45,559%` (S2) vs `44,032%` (S3) adalah fluktuasi normal di sekitar batas *socket buffer* VM — **bukan** indikasi bahwa pemutusan kabel memperbaiki *packet loss*.
   - Pada Skenario 2, pahami pula pembedaan jujur dua aliran latar: `h2 → h6` (`25 Mbps`) benar-benar membebani jalur *fabric* lintas-Leaf `s5–s1–s7` bersama aliran utama `h1 → h5`, sedangkan `h3 → h4` (`25 Mbps`) berada di switch Leaf `s6` yang sama (*intra-Leaf*) sehingga membebani *kernel datapath* OVS dan CPU VM bersama.

3. **Variansi *Throughput* TCP (`CV 28,75%–32,94%` pada `n=3`) yang Diperkuat Bukti Konvergen Retransmisi `5,5×` pada S2 (`/audit F-03`)**:
   - Pada ukuran sampel `n=3` per skenario (sesuai syarat minimal 3× pengulangan Slide 4 PPTX), fluktuasi penjadwalan vCPU menghasilkan simpangan baku TCP `8,94 Mbps` di S1 (`27,90; 41,20; 24,20`, median `27,90`) dan `9,76 Mbps` di S3 (`26,40; 40,60; 21,90`, median `26,40`) dibanding `2,94 Mbps` di S2 (`30,90; 30,20; 25,50`, median `30,20`).
   - Jika dosen menyoroti bahwa urutan median berbalik (`S2 > S1 > S3`) atau selisih rata-rata (`0,76–2,23 Mbps`) lebih kecil daripada simpangan baku, tunjukkan **bukti konvergen utama kongesti S2**: cacah **retransmisi TCP** melonjak secara konsisten di setiap *run* S2 menjadi **`[8, 3, 11]` (rata-rata `7,33`, naik `5,5×`)** dibandingkan S1 **`[0, 0, 4]` (`1,33`)** dan turun kembali di S3 **`[0, 4, 2]` (`2,00`)** ketika jalur cadangan `s2` bebas dari trafik latar!

---

## Bagian 3 — Panduan Presentasi 15 Menit (12 Slide, 6 Pembicara × 2,5 Menit)

Sesuai ketentuan Slide 5 PPTX Tugas Besar (*presentasi 15 menit + 5 menit tanya jawab, seluruh anggota wajib berperan aktif dan siap ditanya*), alokasi pembicara di bawah ini disusun tepat **`02:30` (`2,5 menit`) per orang** dan **dipetakan 1:1 dengan tabel kontribusi Lampiran A**.

### 3.1 Matriks Jadwal & Alokasi 12 Slide Lintas 6 Pembicara

| Giliran & Waktu | Pembicara (Nama, NIM, & Porsi Lampiran A) | Slide yang Dibawakan | Aset Visual Wajib dari Repositori |
| :---: | :--- | :--- | :--- |
| **Giliran 1**<br>`00:00 – 02:30` | **Johan Tumpal Hutagaol** (`101072300053`)<br>*Lampiran A #6: Abstrak, Bab I, Bab V, Lampiran, & Materi Presentasi* | **Slide 1**: Judul, Tim Kel. 2 (`23-GAB-02`), & Gambaran Umum<br>**Slide 2**: Latar Belakang *East-West*, Masalah *Loop* L2, & 4 Pembeda Non-1:1 | Diagram skematik *East-West* `2-hop` & kartu ringkas 4 kontribusi kelompok vs *Sultan et al.* `[2]` |
| **Giliran 2**<br>`02:30 – 05:00` | **Atthaya Nur Ihsan** (`101072300043`)<br>*Lampiran A #5: Diagram Topologi, Tinjauan Pustaka Bab II, & 14 Referensi IEEE* | **Slide 3**: Arsitektur OpenFlow 1.0, Sinergi 3 Modul POX STP, & Rumus QoS `(1)`–`(3)`<br>**Slide 4**: Posisi Penelitian Terkait (`[2], [9]–[14]`) & Standar Evaluasi ETSI TIPHON | Bagan *Control/Data Plane* POX–OVS (`port 6633`), Persamaan `(1)`–`(3)`, tabel ambang TIPHON & matriks studi terkait |
| **Giliran 3**<br>`05:00 – 07:30` | **Gerald Habibie Tanod** (`101072300099`) *(Ketua)*<br>*Lampiran A #1: Pemetaan Topologi 4×3 Mininet, Konektivitas, Flow Table, Bab III.A & IV.A* | **Slide 5**: Adaptasi *Sultan et al.* (`Gbr. 1`) → Leaf-Spine 4×3 (`Gbr. 2` & `Tabel I`)<br>**Slide 6**: Verifikasi Konektivitas `pingall` (`Gbr. 3`) & Analisis *Flow Table* LLDP (`Gbr. 5`) | `diagrams/gbr1_asli.png`, `diagrams/gbr2_rancangan.png`, `Tabel I`, `diagrams/pingall.png`, `diagrams/dump_flows.png` |
| **Giliran 4**<br>`07:30 – 10:00` | **Muhammad Aprilio Rizal Arifin** (`101072300040`)<br>*Lampiran A #2: VM Ubuntu, POX STP, Wireshark, Uji Failover, & Bab III.B* | **Slide 7**: Spesifikasi Lingkungan VM (`Tabel II`) & Bukti Kanal Kontrol Wireshark (`Gbr. 4`)<br>**Slide 8**: Uji *Link Failure* `s5–s1` & Konvergensi STP ke *Spine* `s2` (`Gbr. 6a–6b`) | `Tabel II`, `diagrams/pox_stp_status.png`, `diagrams/wireshark_openflow.png`, `diagrams/stp_failover_ovs.png`, `diagrams/qos/s3_link_failure_ping_recovery.png` |
| **Giliran 5**<br>`10:00 – 12:30` | **Rezky Gilar Dharmawan** (`101072300145`)<br>*Lampiran A #3: Desain 3 Skenario Uji East-West, Eksekusi 18 Sesi `iperf3`, & Bab III.C* | **Slide 9**: Desain 3 Skenario *East-West* & Protokol Eksperimen Terkendali<br>**Slide 10**: Pelaksanaan 18 Sesi `iperf3` Satu Sesi VM & Rekapitulasi `Tabel III` | Skema aliran `h1→h5`, `h2→h6`, `h3→h4`, cuplikan log `results/raw/`, serta **Tabel III** lengkap |
| **Giliran 6**<br>`12:30 – 15:00` | **Andika Dwiki Kurnia** (`101072300051`)<br>*Lampiran A #4: Rekapitulasi Data QoS, Grafik 300 DPI, Analisis TIPHON Bab IV.B–C* | **Slide 11**: Visualisasi Grafik 300 DPI (`Gbr. 7–9`), Evaluasi TIPHON, & Diagnosis Plafon VM<br>**Slide 12**: Kesimpulan Terukur & Rekomendasi Pengembangan (OpenFlow 1.3 ECMP & HTB) | `results/processed/grafik_throughput.png`, `grafik_packet_loss.png`, `grafik_jitter.png`, & kartu ringkasan Bab V |

### 3.2 Poin Bicara (*Talking Points*) Terarah per Anggota (`@ 2,5 Menit`)

1. **Johan Tumpal Hutagaol (`00:00 – 02:30` | Slide 1–2 — Pembuka & Kontribusi)**:
   - Buka presentasi secara ringkas (`20 detik`): perkenalkan Kelompok 2 (`23-GAB-02`) dan judul implementasi jaringan SDN *Leaf-Spine* 4×3 pada Mininet dan POX Controller.
   - Jelaskan masalah utama (`65 detik`): trafik pusat data modern didominasi arus *East-West* antar-server yang membutuhkan jarak seragam `2 hop` pada topologi *Leaf-Spine*. Namun, *full bipartite mesh* pada Layer-2 membentuk *loop* yang memicu *ARP broadcast storm* bila tanpa mekanisme anti-loop, sementara paper acuan *Sultan et al.* (`arXiv:2009.08492`, 2020) hanya memprediksi latensi lewat Kafka + LSTM tanpa menguji *throughput*, *jitter*, *packet loss*, maupun *failover* secara empiris.
   - Tekankan **4 pembeda kelompok** (`65 detik`): (1) POX OpenFlow 1.0 deterministik ber-STP tanpa beban Kafka/LSTM; (2) evaluasi 3 metrik `iperf3` berbasis standar ETSI TIPHON + inspeksi Wireshark; (3) 3 skenario *East-West* terstruktur termasuk putus tautan `s5–s1`; (4) pembakuan topologi 4 Spine × 3 Leaf (`7 switch, 12 tautan, 6 host`).

2. **Atthaya Nur Ihsan (`02:30 – 05:00` | Slide 3–4 — Landasan Teori & Standar Evaluasi)**:
   - Jelaskan arsitektur kerja (`75 detik`): POX (`port 6633`) terpisah dari *data plane* OVS `2.13.8` dan berkomunikasi lewat `OFPT_PACKET_IN`, `PACKET_OUT`, serta `FLOW_MOD`. Untuk menjinakkan *loop* pada 12 tautan *mesh*, tiga modul POX bekerja serentak: `openflow.discovery --eat-early-packets` (probe LLDP `0x88cc`), `openflow.spanning_tree --no-flood --hold-down` (memasang `NO_FLOOD` pada port redundan), dan `forwarding.l2_learning` (`hard_timeout=30s`).
   - Paparkan rumus & posisi literatur (`75 detik`): tunjukkan Persamaan `(1)` *Throughput*, `(2)` *Packet Loss*, dan `(3)` *Interarrival Jitter* RFC 3550 (`J = J + (|D| - J)/16`) yang diukur pada sisi *receiver* `iperf3`, kriteria kategori *Jitter* & *Packet Loss* berbasis ETSI TIPHON, serta celah 6 studi pembanding (`Sultan 2020`, `Jayawardena 2025`, `İpek 2024`, `Shahriar 2024`, `Hui 2025`, `Fawzi 2024`) yang ditutup oleh penelitian ini.

3. **Gerald Habibie Tanod (`05:00 – 07:30` | Slide 5–6 — Rancangan Topologi 4×3, `pingall`, & `dump-flows`)**:
   - Jelaskan rasionalisasi topologi 4×3 (`80 detik`): sandingkan `Gbr. 1` vs `Gbr. 2`. Tunjukkan bahwa paper *Sultan et al.* memiliki perbedaan antara gambar `Fig. 1` (`5 Spine × 2 Leaf`, berlabel `s1, s2` di bawah `NAT`) dan teks `Section III.A` (`5 Spine × 3 Leaf`), sementara `Section IV` menunjukkan node Spine berlatensi `< 6 μs` (`switch0, switch4`) dapat dipangkas. Kelompok mengadopsi **3 Leaf (`s5..s7`)** dari Sec. III.A dan memangkas satu Spine (`switch4`) menjadi **4 Spine (`s1..s4`)** → total **7 switch OpenFlow (`DPID 01..07`, memenuhi syarat `≥ 5` switch)**, **12 tautan *fabric* (`100 Mbps, 2 ms`)**, dan **6 host (`h1..h6`, `100 Mbps, 1 ms`)**.
   - Tunjukkan dua bukti verifikasi pertama (`70 detik`): `Gbr. 3` (`pingall` mencapai **`0% dropped, 30/30 received`** — bukti bebas *broadcast storm*) dan `Gbr. 5` (`ovs-ofctl -O OpenFlow10 dump-flows s5` & `s1` memuat aturan proaktif LLDP `0x88cc` `priority=65000` dengan rasio cacah paket `s5/s1 = 756/570 ≈ 957/720 ≈ 1,33`, cocok eksak dengan rasio **`4` port *fabric* Leaf : `3` port *fabric* Spine**).

4. **Muhammad Aprilio Rizal Arifin (`07:30 – 10:00` | Slide 7–8 — Lingkungan VM, Wireshark, & Failover STP)**:
   - Paparkan lingkungan & bukti Wireshark (`70 detik`): rangkum `Tabel II` (`Ubuntu 20.04 LTS`, `VirtualBox 7.2.20`, `4 vCPU`, `5,8 GiB RAM`, `Mininet 2.3.1b4`, `OVS 2.13.8`, `POX 0.8.0 halosaur`). Tunjukkan `Gbr. 4`: tangkapan Wireshark pada `lo:6633` berfilter `openflow_v1` merekam **`2.442` dari `3.872` paket (`63,1%`)**, didominasi pertukaran aktif `OFPT_PACKET_OUT` dan `OFPT_PACKET_IN`.
   - Bedah mekanisme *failover* S3 (`80 detik`): tunjukkan `Gbr. 6b` (`ovs-ofctl show s5`) dan pemulihan `ping -c 4`. Saat tautan utama diputus (`link s5 s1 down`), port `1(s5-eth1)` berubah menjadi `PORT_DOWN / LINK_DOWN`, port `3` dan `4` tetap ditahan `NO_FLOOD` oleh STP agar tidak muncul *loop* baru, sedangkan port `2(s5-eth2)` menuju **Spine cadangan `s2`** aktif mengambil alih arus trafik sehingga `h1 ping -c 4 10.0.0.5` kembali mencapai **`0% packet loss`** (RTT rata-rata `56,029 ms`).

5. **Rezky Gilar Dharmawan (`10:00 – 12:30` | Slide 9–10 — Metodologi 3 Skenario & Data 18 Run `iperf3`)**:
   - Jelaskan desain 3 skenario *East-West* (`80 detik`): aliran uji utama `h1 (10.0.0.1, Leaf s5) → h5 (10.0.0.5, Leaf s7)` diukur selama `15 detik × 3 pengulangan` baik untuk TCP maupun UDP `-b 50M` (diambil dari baris **`receiver`**). Rinci pembeda tiap skenario: **S1 (*Baseline*)** tanpa gangguan lewat `s5–s1–s7`; **S2 (*Background Traffic*)** dibebani 2 aliran UDP paralel `-b 25M -t 20` (`h2 → h6` lintas-Leaf di `s5–s1–s7` + `h3 → h4` *intra-Leaf* di `s6`, dibatasi `25M × 2` agar paket kontrol LLDP POX tidak gugur melewati *timeout* 5 detik); **S3 (*Link Failure*)** memutus `s5–s1`, menunggu `~32 detik` (`hard_timeout=30s` + konvergensi STP), membersihkan ARP (`ip neigh flush all`), lalu menguji 3× TCP & UDP lewat `s2`.
   - Sajikan `Tabel III` (`70 detik`): tegaskan seluruh **18 sesi pengukuran** diambil dalam satu sesi VM kontinu (`21 Desember 2026`) tanpa membuang *outlier*: TCP rata-rata **`31,10` / `28,87` / `29,63 Mbps`**, *Packet Loss* UDP **`45,845%` / `45,559%` / `44,032%`**, dan *Jitter* UDP **`0,524` / `0,598` / `0,631 ms`**.

6. **Andika Dwiki Kurnia (`12:30 – 15:00` | Slide 11–12 — Analisis Grafik QoS, TIPHON, & Kesimpulan)**:
   - Analisis ketiga grafik 300 DPI (`95 detik`):
     1. **Throughput TCP (`Gbr. 7`)**: berpola `S1 (31,10) > S3 (29,63; pulih 95,3%) > S2 (28,87; turun 7,18%)`. Tekankan bahwa bukti kongesti S2 diperkuat lonjakan **retransmisi TCP `5,5×`** (`1,33 → 7,33`), sedangkan S3 pulih hampir penuh karena jalur cadangan `s5–s2–s7` memiliki kapasitas dan *hop* `2-hop` yang simetris dengan jalur utama.
     2. **Jitter (`Gbr. 9`) vs Packet Loss (`Gbr. 8`) menurut TIPHON**: *Jitter* naik tipis secara monotonik (`0,524 → 0,598 → 0,631 ms`), seluruhnya berpredikat **Bagus (`≤ 75 ms`)**. Sebaliknya, *Packet Loss* berkumpul rapat di `~44–46%` (**Sangat Buruk, `> 25%`**) akibat ***single-VM PPS ceiling***: kapasitas efektif 1 VM VirtualBox berada di `~25–31 Mbps`, sehingga tembakan UDP `-b 50M` (`~4.310` datagram/detik) tanpa kendali kongesti membuang selisih paket secara seragam di *socket buffer*.
   - Tutup dengan Kesimpulan & Saran (`55 detik`): rangkum keberhasilan topologi Leaf-Spine 4×3 ber-STP pada POX OpenFlow 1.0, lalu sampaikan saran pengembangan ke **OpenFlow 1.3 ECMP Group Table** (agar ke-4 Spine aktif membagi beban paralel), **OVS HTB / Meter Table**, dan pengujian pada *bare-metal* Linux.

---

## Bagian 4 — Bank 8 Pertanyaan Antisipasi Dosen & Jawaban Teknis Ringkas (Sesi 5 Menit Tanya Jawab)

> [!TIP]
> **Aturan Emas Sesi Tanya Jawab (5 Menit)**: Jawab inti mekanisme teknis dalam **30–45 detik pertama** sambil menunjuk nomor Tabel/Gambar di slide, jangan bertele-tele, dan sebutkan anggota cadangan bila ingin menambahkan bukti log mentah.

### Q1. *"Mengapa kelompok kalian memakai topologi Leaf-Spine 4×3 (7 switch), padahal di paper Sultan et al. (2020) gambar Fig. 1 menunjukkan 5×2 dan teks Section III.A menyebut 5×3?"*
- **PIC Utama**: Gerald Habibie Tanod (`A1`) | **PIC Cadangan**: Atthaya Nur Ihsan (`A5`)
- **Jawaban Teknis**:
  > "Di dalam PDF asli *Sultan et al.* (`arXiv:2009.08492`), memang terdapat inkonsistensi internal antara gambar dan teks: **Fig. 1** hanya menggambar **5 Spine dan 2 Leaf** (berlabel `s1` dan `s2` di bawah blok `NAT`, ditambah switch publik `s0`), sedangkan teks **Section III.A** menulis **5 Spine dan 3 Leaf**, lalu pada **Section IV** penulis membuktikan bahwa node Spine berlatensi prediksi di bawah `6 mikrosekon` (`switch0` dan `switch4`) merupakan kandidat *spine removal* yang dapat dipangkas tanpa menurunkan kesehatan jaringan. Oleh karena itu, kami mengadopsi **3 Leaf (`s5..s7`)** dari *Section III.A* agar pola trafik *East-West* antar-rak representatif, serta menyederhanakan lapisan Spine sebanyak 1 node (`switch4`) menjadi **4 Spine (`s1..s4`)**. Hasilnya adalah **7 switch OpenFlow dan 12 tautan *full bipartite mesh*** — melampaui syarat minimal 5 switch tugas besar, terdokumentasi transparan pada **Tabel I**, dan membuat audit *flow table* serta *failover* STP jauh lebih deterministik."

### Q2. *"Di pusat data nyata, Leaf-Spine memakai ECMP supaya semua Spine aktif bersamaan. Mengapa kelompok kalian memakai POX OpenFlow 1.0 dengan STP `NO_FLOOD` dan `hard_timeout=30s`, bukan OpenFlow 1.3 ECMP?"*
- **PIC Utama**: Muhammad Aprilio Rizal Arifin (`A2`) | **PIC Cadangan**: Gerald Habibie Tanod (`A1`)
- **Jawaban Teknis**:
  > "Betul Pak/Bu, pada pusat data produksi berbasis Layer-3 atau OpenFlow 1.3 ke atas, pembagian beban paralel dijalankan memakai *ECMP Group Table (`SELECT`)*. Namun, mengacu pada *controller* studi *baseline* yaitu **POX (OpenFlow 1.0)**, spesifikasi OpenFlow 1.0 belum memiliki fitur *Group Table*. Karena 12 tautan *full bipartite mesh* pada Layer-2 membentuk 6 siklus *loop*, menjalankan `forwarding.l2_learning` saja langsung memicu *ARP broadcast storm*. Dengan mengaktifkan `openflow.discovery` bersama `openflow.spanning_tree --no-flood --hold-down`, POX menandai port Spine redundan dengan flag `NO_FLOOD` sehingga jaringan beroperasi bebas *loop* dalam skema *active-standby*. Adapun `hard_timeout=30s` bawaan `l2_learning` memastikan aturan MAC lama menuju `s1` otomatis kedaluwarsa saat *failover*, sedangkan migrasi ke OpenFlow 1.3 ECMP sudah kami rekomendasikan secara eksplisit di **Bab V**."

### Q3. *"Mengapa pada screenshot `ovs-ofctl dump-flows` (Gbr. 5) yang muncul hanya aturan LLDP `dl_type=0x88cc` dengan `priority=65000` dan rasio paket sekitar 1,33, sedangkan flow L2 bekas `pingall` tidak terlihat?"*
- **PIC Utama**: Gerald Habibie Tanod (`A1`) | **PIC Cadangan**: Muhammad Aprilio Rizal Arifin (`A2`)
- **Jawaban Teknis**:
  > "Ada dua alasan teknis dari mekanisme POX. Pertama, modul `forwarding.l2_learning` memasang aturan penerusan L2 secara **reaktif** dengan `idle_timeout=10 detik` dan `hard_timeout=30 detik`; karena `dump-flows` pada **Gbr. 5** diambil lebih dari 30 detik sesudah `pingall`, aturan L2 sementara tersebut sudah dibersihkan otomatis oleh OVS. Sebaliknya, modul `openflow.discovery` memasang aturan **proaktif permanen** (`hard_timeout=0`, `priority=65000`, `dl_type=0x88cc`, `actions=CONTROLLER:65535`) untuk menangkap *probe* LLDP antar-switch. Kedua, rasio pencacah paket `n_packets` antara Leaf `s5` dan Spine `s1` (`756 / 570 = 1,326` pada 18 Des dan `957 / 720 = 1,329` pada 21 Des) tepat bernilai **`~1,33`** karena Leaf `s5` menerima *heartbeat* LLDP dari **4 port Spine**, sedangkan Spine `s1` menerima *heartbeat* dari **3 port Leaf** (`4 / 3 = 1,333`). Ini bukti matematis bahwa ke-12 tautan *fabric* aktif terpantau penuh oleh POX."

### Q4. *"Mengapa Packet Loss UDP `-b 50M` sangat tinggi (~44%–46%, kategori Sangat Buruk) bahkan sejak Baseline, dan mengapa angka S3 (44,032%) sedikit lebih rendah dari S1 (45,845%) padahal Jitter-nya sangat bagus (~0,5–0,6 ms)?"*
- **PIC Utama**: Andika Dwiki Kurnia (`A4`) | **PIC Cadangan**: Rezky Gilar Dharmawan (`A3`)
- **Jawaban Teknis**:
  > "Data tersebut justru membuktikan secara jujur fenomena ***single-VM PPS ceiling*** pada lingkungan emulasi VirtualBox (`4 vCPU`, `5,8 GiB RAM`) yang menjalankan 7 switch OVS, 6 host, dan POX sekaligus. Laju terima efektif *receiver* di VM kami konsisten tertahan di pita **`~25–31 Mbps`**, baik pada TCP (`28,87–31,10 Mbps`) maupun UDP (`23,90–28,80 Mbps` diterima). Pada TCP, mekanisme *congestion control* otomatis menyesuaikan jendela kirim sehingga tidak memicu buangan paket besar; sebaliknya, `iperf3 -u -b 50M` memaksa injeksi konstan sekitar **`4.310` datagram/detik (`50 Mbps`)** tanpa *backoff*, sehingga kelebihan `~22 Mbps` (`~44–46%`) terbuang seragam di *socket buffer* host sejak S1. Karena sudah berada di batas saturasi VM, selisih tipis `1,8` poin persentase antara S1 (`45,845%`) dan S3 (`44,032%`) hanyalah fluktuasi alokasi CPU antar-menit (`1–2 Mbps`), bukan perbaikan jaringan akibat putus kabel. Sementara itu, *jitter* RFC 3550 dihitung khusus atas paket yang **berhasil tiba** berurutan; karena jalur virtual `2 hop` bebas *loop*, variasi kedatangannya tetap sub-milidetik (`0,524–0,631 ms`)."

### Q5. *"Mengapa rata-rata Throughput TCP Skenario 3 saat link putus (`29,63 Mbps`) lebih tinggi daripada Skenario 2 (`28,87 Mbps`), dan bagaimana kalian menyikapi variasi antar-run (`n=3`) di mana median S2 (`30,20 Mbps`) tampak tinggi?"*
- **PIC Utama**: Andika Dwiki Kurnia (`A4`) | **PIC Cadangan**: Rezky Gilar Dharmawan (`A3`)
- **Jawaban Teknis**:
  > "Secara arsitektural, pada **Skenario 2** aliran utama `h1 → h5` harus berbagi kapasitas antrean jalur *fabric* `s5–s1–s7` dengan aliran latar lintas-Leaf `h2 → h6` (`25 Mbps`) sekaligus berbagi sumber daya *kernel datapath* OVS di VM dengan aliran *intra-Leaf* `h3 → h4` (`25 Mbps` di `s6`). Memang pada `n=3` pengulangan terdapat variasi penjadwalan vCPU VirtualBox (`SD 2,94–9,76 Mbps`), sehingga kami tidak hanya mengandalkan selisih rata-rata throughput, melainkan memeriksa **retransmisi TCP** di log mentah: pada S2 retransmisi melonjak konsisten **`5,5 kali lipat`** (`[8, 3, 11]`, rata-rata `7,33`) dibanding S1 (`[0, 0, 4]`, rata-rata `1,33`). Sebaliknya, pada **Skenario 3**, pengukuran dilakukan pada kondisi *steady-state* pasca-*failover* tanpa trafik latar melewati **Spine cadangan `s2` (`s5–s2–s7`)** yang memiliki *hop* (`2 hop`), *bandwidth* (`100 Mbps`), dan *delay* (`2 ms`) 100% simetris dengan jalur utama, sehingga retransmisi turun kembali ke `2,00` (`[0, 4, 2]`) dan kapasitas pulih **95,3%**."

### Q6. *"Di Slide 4 PPTX dan contoh Tabel III template disebutkan Delay dari `ping`. Mengapa Tabel III kalian hanya memuat 3 metrik `iperf3` tanpa kolom Delay, dan mengapa Bab II.C memakai rumus Jitter RFC 3550?"*
- **PIC Utama**: Johan Tumpal Hutagaol (`A6`) | **PIC Cadangan**: Atthaya Nur Ihsan (`A5`)
- **Jawaban Teknis**:
  > "Keputusan tersebut kami tetapkan agar seluruh metrik kuantitatif pada **Tabel III** berasal dari satu instrumen pengukuran aliran trafik ujung-ke-ujung pada sisi *receiver*, yakni **`iperf3`**: TCP untuk *Throughput* Persamaan `(1)`, serta UDP `-b 50M` untuk *Packet Loss* Persamaan `(2)` dan *Interarrival Jitter* Persamaan `(3)`. Kami menuliskan rumus estimator RFC 3550 `J = J + (|D(i-1,i)| - J)/16` di Bab II.C karena kode sumber `iperf3` memang menghitung *jitter* UDP menggunakan rumus eksponensial RFC 3550 tersebut. Adapun pengujian `ping` tetap kami laksanakan dan sertakan bukti mentahnya di dalam paket pengumpulan — yakni `pingall_verify.txt` (`0% dropped, 30/30`) untuk verifikasi konektivitas penuh serta `ping -c 4` pada Skenario 3 (`0% loss`, RTT rata-rata `56,029 ms`) untuk memastikan pemulihan jalur pasca-*failover*."

### Q7. *"Pada Skenario 3, mengapa kalian menunggu sekitar 32 detik lalu menjalankan `ip neigh flush all` sebelum mengukur QoS pasca-`link s5 s1 down`? Bukankah itu berarti failover-nya tidak instan?"*
- **PIC Utama**: Rezky Gilar Dharmawan (`A3`) | **PIC Cadangan**: Muhammad Aprilio Rizal Arifin (`A2`)
- **Jawaban Teknis**:
  > "Tepat sekali Pak/Bu, dan hal itu kami jelaskan secara transparan pada protokol **Bab III.C**. Pada POX OpenFlow 1.0 bawaan, modul `forwarding.l2_learning` bersifat reaktif dan tidak otomatis menghapus aturan MAC lama di OVS saat menerima pesan `PORT_DOWN`. Akibatnya, setelah `link s5 s1 down`, dibutuhkan waktu sekitar 5–10 detik bagi `openflow.discovery` (LLDP) dan `openflow.spanning_tree` untuk membuka status `NO_FLOOD` pada Spine cadangan `s2`, serta hingga **`hard_timeout = 30 detik`** agar entri flow lama menuju `s5-eth1` kedaluwarsa. Oleh sebab itu, kami memisahkan masa transisi konvergensi *control plane* (`~32 detik` + `ip neigh flush all` agar host mengirim *ARP Request* segar melewati pohon STP baru `s2`) dari pengukuran kapasitas *steady-state* jalur cadangan. Hasil `95,3%` pada Tabel III membuktikan bahwa begitu konvergensi STP selesai, jalur Spine `s2` menopang beban *data plane* setara jalur utama."

### Q8. *"Bagaimana penjelasan detail kalian terkait dua hal ini: (a) atribusi tabel 5 kategori TIPHON pada standar `ETSI TS 101 329-5`, dan (b) mengapa RTT `ping -c 4` pasca-failover S3 tercatat `56,029 ms` padahal delay `TCLink` bolak-balik hanya `12 ms` (serta mengapa `dump-flows s2` di Gbr. 6b hanya menampilkan flow LLDP)?"*
- **PIC Utama**: Atthaya Nur Ihsan (`A5`) *(bagian TIPHON)* & Muhammad Aprilio Rizal Arifin (`A2`) *(bagian RTT `56 ms` vs `12 ms` & `Gbr. 6b`)*
- **Jawaban Teknis**:
  > "Untuk bagian pertama **(standar ETSI TIPHON)**: dalam keluarga standar ETSI TIPHON, dokumen **`ETSI TS 101 329-5 V1.1.1`** mengatur spesifikasi metodologi pengukuran *Packet Delay Variation* (jitter) dan *Packet Loss*, sedangkan pembagian kelas kualitas layanan berasal dari dokumen kerangka induk **`ETSI TR 101 329 V2.1.1 (1999)`** yang diadaptasi menjadi indeks 5 kategori (*Sangat Bagus* s.d. *Sangat Buruk*: ambang jitter `≤ 75 ms` untuk *Bagus* dan packet loss `> 25%` untuk *Sangat Buruk*). Perlu digarisbawahi pula bahwa ambang jitter `≤ 75 ms` dirancang untuk toleransi *jitter buffer* suara/VoIP; jadi meskipun jitter paket yang lolos sangat rendah (`0,524–0,631 ms`), aplikasi *real-time* tetap tidak layak dijalankan selama *packet loss* berada di ~45%.
  >
  > Untuk bagian kedua **(RTT `56,029 ms` vs `12 ms` `TCLink` & `Gbr. 6b`)**: benar bahwa delay propagasi murni `TCLink` pada jalur 2-hop `h1–s5 (1 ms) + s5–s2 (2 ms) + s2–s7 (2 ms) + s7–h5 (1 ms)` adalah `6 ms` searah atau **`12 ms` RTT**. Namun, `ping -c 4` pada Skenario 3 dijalankan **tepat sesudah `ip neigh flush all`** dan kedaluwarsanya flow lama, sehingga paket pertama hingga keempat (`66,8 ms; 32,6 ms; 68,4 ms; 56,3 ms` → rata-rata **`56,029 ms`**) ikut memuat waktu pemrosesan reaktif `OFPT_PACKET_IN` dan pemasangan `OFPT_FLOW_MOD` oleh *controller* POX berbasis Python *user-space* di tiga switch berurutan (`s5`, `s2`, `s7`) ditambah latensi penjadwalan vCPU VirtualBox. Adapun pada **Gbr. 6b**, `dump-flows s2` hanya menampilkan flow permanen LLDP `0x88cc` karena diambil >30 detik setelah trafik uji berhenti (`hard_timeout=30s`), sedangkan bukti tak terbantahkan bahwa jalur beralih ke `s2` tampak pada keluaran `ovs-ofctl show s5` tepat di atasnya: port `1(s5-eth1)` berstatus `PORT_DOWN`, port `3` dan `4` terkunci `NO_FLOOD`, dan hanya port **`2(s5-eth2)` menuju Spine `s2`** yang berstatus aktif meneruskan paket."

---

## Bagian 5 — Skrip Siap-Salin Packaging `submission/TUBES_SDN_Kel2_23-GAB-02.zip`

### 5.1 Daftar Periksa Pra-Eksekusi (*Pre-Flight Checklist*)

Sebelum menjalankan salah satu skrip di bawah ini, pastikan 4 kotak berikut sudah terpenuhi:
- [ ] Placeholder `[email.ketua@student.telkomuniversity.ac.id]` pada halaman 1 [Laporan_SDN_Kel2_23-GAB-02.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Laporan_SDN_Kel2_23-GAB-02.docx) sudah diganti dengan email mahasiswa resmi ketua kelompok (tanpa kurung siku), jumlah halaman tetap **8 halaman A4**, dan (opsional) sudah diekspor ke `report/Laporan_SDN_Kel2_23-GAB-02.pdf`.
- [ ] Opsional perbaikan cepat **Prioritas 2** (label `s1, s2` pada `Fig. 1` / Tabel I, judul resmi `ETSI TS 101 329-5` `[3]`, dan kualifikasi kalimat *failover* `~32 detik`) sudah dipertimbangkan/disimpan sebelum `.docx` dikunci.
- [ ] Berkas salindia presentasi final (`.pptx` dan/atau `.pdf`) sudah disimpan ke dalam direktori `slides/`.
- [ ] Aplikasi Microsoft Word dan PowerPoint sudah ditutup agar tidak ada file *lock* sementara (`~$*`).

### 5.2 Aturan *Clean Staging* (`Whitelist` vs `Blacklist`)

- **DIMASUKKAN (*Whitelist* — `61` file dasar terverifikasi + file `slides/` + `.pdf` laporan jika tersedia)**:
  - `report/Laporan_SDN_Kel2_23-GAB-02.docx` (+ `report/Laporan_SDN_Kel2_23-GAB-02.pdf` otomatis jika ada)
  - `slides/*` (seluruh file materi presentasi `.pptx`/`.pdf`, mengecualikan `.gitkeep` & `~$*`)
  - `topology/custom_topo.py`
  - `controller/start_pox_stp.sh`
  - `scripts/setup_vm_ubuntu.sh`, `scripts/parse_qos.py`, `scripts/plot_qos.py`
  - `results/raw/*` (`18` log `*_iperf_*.txt` + `openflow_capture.pcapng` + `pingall_verify.txt`)
  - `results/processed/*` (`rekap_qos.csv` + `3` grafik PNG 300 DPI)
  - `diagrams/*` & `diagrams/qos/*` (`10` PNG utama + `gbr2_rancangan.drawio` + `INVENTORY.md` + `19` PNG QoS)
- **DIKECUALIKAN KERAS (*Blacklist*)**:
  - Seluruh draf & file kerja di `report/`: `Draft_Laporan_*.docx`, `draft-paper*.md`, `report/sections/`, `analisis-*.md`, `tabel-*.md`, `ai-usage-log.md`
  - Skrip builder internal & cache: `scripts/build_paper_docx.py`, `scripts/__pycache__/`
  - Direktori dokumentasi internal, referensi dosen, & konfigurasi agen/git: `docs/`, `references/`, `.agent/`, `.agents/`, `.archive/`, `.git/`, `.gitignore`, `.gitattributes`, `GEMINI.md`, `README.md`, seluruh `.gitkeep`, `.DS_Store`, `Thumbs.db`, dan file lock Office `~$*`.

### 5.3 Opsi A — Skrip Windows PowerShell 5.1 (*AST-Verified: `0` Parse Errors*)

Salin dan tempel seluruh blok berikut pada **Windows PowerShell 5.1**:

```powershell
$ErrorActionPreference = 'Stop'
$RepoRoot  = 'c:\Users\Pongo\Documents\SDN TUBES'
$DocxFinal = Join-Path $RepoRoot 'report\Laporan_SDN_Kel2_23-GAB-02.docx'
$PdfFinal  = Join-Path $RepoRoot 'report\Laporan_SDN_Kel2_23-GAB-02.pdf'
$SlidesDir = Join-Path $RepoRoot 'slides'
$OutDir    = Join-Path $RepoRoot 'submission'
$ZipPath   = Join-Path $OutDir 'TUBES_SDN_Kel2_23-GAB-02.zip'
$ExcludeNames = @('.gitkeep', '.DS_Store', 'Thumbs.db', 'desktop.ini')

# 1. Pre-flight Gate: pastikan laporan final ada, email placeholder sudah diganti, dan slide tersedia
if (-not (Test-Path -LiteralPath $DocxFinal)) {
    throw "[STOP] Laporan final tidak ditemukan: $DocxFinal"
}
Add-Type -AssemblyName System.IO.Compression.FileSystem
$DocArchive = [System.IO.Compression.ZipFile]::OpenRead($DocxFinal)
try {
    $XmlStream = $DocArchive.GetEntry('word/document.xml').Open()
    $Reader = New-Object System.IO.StreamReader($XmlStream)
    $DocXmlText = $Reader.ReadToEnd()
    $Reader.Close()
    if ($DocXmlText -match 'email\.ketua@student\.telkomuniversity\.ac\.id') {
        throw "[STOP] Placeholder [email.ketua@student.telkomuniversity.ac.id] masih ada di halaman 1 Laporan_SDN_Kel2_23-GAB-02.docx!"
    }
} finally {
    $DocArchive.Dispose()
}

$SlideFiles = @(Get-ChildItem -LiteralPath $SlidesDir -File | Where-Object {
    ($ExcludeNames -notcontains $_.Name) -and ($_.Name -notlike '~$*')
})
if ($SlideFiles.Count -eq 0) {
    throw "[STOP] Folder slides/ belum berisi materi presentasi (.pptx/.pdf). Simpan slide final ke slides/ terlebih dahulu."
}

# 2. Bangun folder staging bersih di %TEMP% (whitelist ketat, bebas draf & folder internal)
$StageDir = Join-Path ([System.IO.Path]::GetTempPath()) ("TUBES_SDN_Kel2_23-GAB-02_stage_" + [guid]::NewGuid().ToString('N'))
try {
    $SubDirs = @(
        'report', 'slides', 'topology', 'controller', 'scripts',
        'results\raw', 'results\processed', 'diagrams', 'diagrams\qos'
    )
    foreach ($sub in $SubDirs) {
        New-Item -ItemType Directory -Path (Join-Path $StageDir $sub) -Force | Out-Null
    }

    # report/ (HANYA Laporan_SDN_Kel2_23-GAB-02.docx + .pdf jika sudah diekspor)
    Copy-Item -LiteralPath $DocxFinal -Destination (Join-Path $StageDir 'report\') -Force
    if (Test-Path -LiteralPath $PdfFinal) {
        Copy-Item -LiteralPath $PdfFinal -Destination (Join-Path $StageDir 'report\') -Force
    }

    # slides/ (semua slide final kecuali .gitkeep / file lock ~$*)
    foreach ($sf in $SlideFiles) {
        Copy-Item -LiteralPath $sf.FullName -Destination (Join-Path $StageDir 'slides\') -Force
    }

    # topology/, controller/, scripts/ (whitelist file produksi)
    Copy-Item -LiteralPath (Join-Path $RepoRoot 'topology\custom_topo.py') -Destination (Join-Path $StageDir 'topology\') -Force
    Copy-Item -LiteralPath (Join-Path $RepoRoot 'controller\start_pox_stp.sh') -Destination (Join-Path $StageDir 'controller\') -Force
    foreach ($sc in @('setup_vm_ubuntu.sh', 'parse_qos.py', 'plot_qos.py')) {
        Copy-Item -LiteralPath (Join-Path $RepoRoot "scripts\$sc") -Destination (Join-Path $StageDir 'scripts\') -Force
    }

    # results/raw/, results/processed/, diagrams/, diagrams/qos/ (kecualikan .gitkeep, .DS_Store, ~$*)
    foreach ($relDir in @('results\raw', 'results\processed', 'diagrams', 'diagrams\qos')) {
        $srcDir = Join-Path $RepoRoot $relDir
        $dstDir = Join-Path $StageDir $relDir
        Get-ChildItem -LiteralPath $srcDir -File | Where-Object {
            ($ExcludeNames -notcontains $_.Name) -and ($_.Name -notlike '~$*')
        } | ForEach-Object {
            Copy-Item -LiteralPath $_.FullName -Destination $dstDir -Force
        }
    }

    # 3. Kemas ke submission/TUBES_SDN_Kel2_23-GAB-02.zip & verifikasi isi arsip
    New-Item -ItemType Directory -Path $OutDir -Force | Out-Null
    if (Test-Path -LiteralPath $ZipPath) {
        Remove-Item -LiteralPath $ZipPath -Force
    }
    Compress-Archive -Path (Join-Path $StageDir '*') -DestinationPath $ZipPath -CompressionLevel Optimal -Force

    $VerifyZip = [System.IO.Compression.ZipFile]::OpenRead($ZipPath)
    try {
        $EntryCount = ($VerifyZip.Entries | Where-Object { $_.Name -ne '' }).Count
        $ZipSizeMB  = [math]::Round((Get-Item -LiteralPath $ZipPath).Length / 1MB, 2)
        Write-Host "[OK] Arsip berhasil dibuat: $ZipPath ($EntryCount file, $ZipSizeMB MB)" -ForegroundColor Green
        $VerifyZip.Entries | Where-Object { $_.Name -ne '' } | Sort-Object FullName | ForEach-Object {
            Write-Host ("  - {0} ({1:N0} B)" -f $_.FullName, $_.Length)
        }
    } finally {
        $VerifyZip.Dispose()
    }
} finally {
    if (Test-Path -LiteralPath $StageDir) {
        Remove-Item -LiteralPath $StageDir -Recurse -Force
    }
}
```

### 5.4 Opsi B — Skrip Linux / Ubuntu VM (`bash` + `zip` & `unzip`)

Apabila pengemasan dilakukan dari terminal Linux / VM Ubuntu sesudah repositori disinkronkan:

```bash
#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(pwd)"
DOCX_FINAL="${REPO_ROOT}/report/Laporan_SDN_Kel2_23-GAB-02.docx"
PDF_FINAL="${REPO_ROOT}/report/Laporan_SDN_Kel2_23-GAB-02.pdf"
ZIP_OUT="${REPO_ROOT}/submission/TUBES_SDN_Kel2_23-GAB-02.zip"

# 1. Pre-flight Gate
if [[ ! -f "${DOCX_FINAL}" ]]; then
    echo "[STOP] Laporan final tidak ditemukan: ${DOCX_FINAL}" >&2
    exit 1
fi
if unzip -p "${DOCX_FINAL}" word/document.xml | grep -q 'email\.ketua@student\.telkomuniversity\.ac\.id'; then
    echo "[STOP] Placeholder [email.ketua@student.telkomuniversity.ac.id] masih ada di halaman 1 DOCX!" >&2
    exit 1
fi
shopt -s nullglob
SLIDE_FILES=()
for f in "${REPO_ROOT}"/slides/*; do
    base="$(basename "$f")"
    if [[ -f "$f" && "$base" != ".gitkeep" && "$base" != ".DS_Store" && "$base" != ~\$* ]]; then
        SLIDE_FILES+=("$f")
    fi
done
if [[ ${#SLIDE_FILES[@]} -eq 0 ]]; then
    echo "[STOP] Folder slides/ belum berisi file presentasi (.pptx/.pdf)!" >&2
    exit 1
fi

# 2. Clean Staging Whitelist
STAGE_DIR="$(mktemp -d)"
trap 'rm -rf "${STAGE_DIR}"' EXIT

mkdir -p "${STAGE_DIR}"/{report,slides,topology,controller,scripts,results/raw,results/processed,diagrams/qos}

cp -p "${DOCX_FINAL}" "${STAGE_DIR}/report/"
[[ -f "${PDF_FINAL}" ]] && cp -p "${PDF_FINAL}" "${STAGE_DIR}/report/"
cp -p "${SLIDE_FILES[@]}" "${STAGE_DIR}/slides/"
cp -p "${REPO_ROOT}/topology/custom_topo.py" "${STAGE_DIR}/topology/"
cp -p "${REPO_ROOT}/controller/start_pox_stp.sh" "${STAGE_DIR}/controller/"
cp -p "${REPO_ROOT}/scripts/"{setup_vm_ubuntu.sh,parse_qos.py,plot_qos.py} "${STAGE_DIR}/scripts/"

for rel in results/raw results/processed diagrams diagrams/qos; do
    for item in "${REPO_ROOT}/${rel}"/*; do
        base="$(basename "$item")"
        if [[ -f "$item" && "$base" != ".gitkeep" && "$base" != ".DS_Store" && "$base" != "Thumbs.db" && "$base" != ~\$* ]]; then
            cp -p "$item" "${STAGE_DIR}/${rel}/"
        fi
    done
done

# 3. Build & Verify ZIP
mkdir -p "${REPO_ROOT}/submission"
rm -f "${ZIP_OUT}"
(
    cd "${STAGE_DIR}"
    zip -r -9 "${ZIP_OUT}" report slides topology controller scripts results diagrams \
        -x "*.gitkeep" "*.DS_Store" "*Thumbs.db" "*__pycache__*" "*~\$*"
)

echo "[OK] Arsip berhasil dibuat: ${ZIP_OUT}"
unzip -l "${ZIP_OUT}"
```
