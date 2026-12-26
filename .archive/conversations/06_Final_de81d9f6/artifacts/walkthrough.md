# Walkthrough — Draft Laporan Paper IEEE (Word `.docx`, 8 Halaman)

Draf laporan lengkap siap langsung dibuka dan diedit di Microsoft Word pada [Draft_Laporan_SDN_Kel2_23-GAB-02.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Draft_Laporan_SDN_Kel2_23-GAB-02.docx) (`1.355.340` byte, **8 halaman A4** terverifikasi melalui ekspor PDF MS Word) telah selesai disusun menggunakan alur **`/sitaka` + `/swarm`**, sambil menjaga [Template Laporan Tugas Besar SDN GANJIL 2627.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/references/template%20laporan/Template%20Laporan%20Tugas%20Besar%20SDN%20GANJIL%202627.docx) asli tetap utuh. Tidak ada `git commit` maupun `git push` yang dijalankan.

---

## 1. Berkas Utama yang Dihasilkan

| Komponen | Lokasi | Keterangan |
| :--- | :--- | :--- |
| **Laporan Word Siap Edit (`.docx`)** | [Draft_Laporan_SDN_Kel2_23-GAB-02.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Draft_Laporan_SDN_Kel2_23-GAB-02.docx) | **8 halaman A4** (Section 1: 1-kolom header; Section 2: 2-kolom IEEE; Section 3: 1-kolom Lampiran A–C), 10 gambar (`Gbr. 1`–`9` incl. `6a`/`6b`), 4 tabel (`Tabel I–III`, `Lampiran A`), persamaan `(1)–(3)` dalam `Times New Roman`, 14 referensi IEEE `[1]–[14]` |
| **Naskah Sumber & Polish Sitaka** | [draft-paper.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/draft-paper.md) & [draft-paper-polished.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/draft-paper-polished.md) | Lulus `sitaka_metrics.py --preset akademik` (`0` pelanggaran pada 11 kaidah/wacana) |
| **Bagian Modular & Audit Literatur** | [verified_refs.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/sections/verified_refs.md), [part1_front.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/sections/part1_front.md), [part2_method_eval.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/sections/part2_method_eval.md) | 14 referensi *open-access* terverifikasi langsung dari PDF lokal (memperbaiki metadata usang di `docs/topology_and_references.md`) |
| **Gambar Topologi Asli (`Gbr. 1`)** | [gbr1_asli.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/gbr1_asli.png) | Ekstraksi resolusi penuh *Fig. 1* `arxiv-2009-08492.pdf` hal. 2 (`1046×1404` px) |
| **Skrip Pembangun DOCX** | [build_paper_docx.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/build_paper_docx.py) | `LF`-only, dapat dijalankan ulang jika ada revisi naskah |
| **Log Penggunaan AI** | [ai-usage-log.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/ai-usage-log.md) | Diperbarui +1 baris aktivitas `2026-12-22` (`ieee-paper-drafter` & `/sitaka` + `/swarm`) |

---

## 2. Catatan Pembaruan Data Aktual (`2026-12-21`)

Swarm mendeteksi dan menyelaraskan seluruh isi laporan (Abstrak, Tabel II–III, Bab IV, Kesimpulan) dengan data terverifikasi terbaru di workspace (`2026-12-21` single-session dataset):
- **Tabel II Lingkungan**: **100% terverifikasi** (`0` placeholder `[CEK DI VM]`) — `Ubuntu 20.04 LTS (Linux 5.15.0-139-generic, x86_64)`, VirtualBox `7.2.20`, `4 vCPU`, `5,8 GiB` RAM, Mininet `2.3.1b4`, OVS `2.13.8-0ubuntu1.4`, POX `0.8.0 (halosaur)`, `iperf3 3.7 (cJSON 1.5.2)`, Wireshark/`tshark 3.2.3-1`.
- **Tabel III QoS (`results/processed/rekap_qos.csv`)**:
  - **Skenario 1 (Baseline)**: `31,10 Mbps` | Loss `45,845%` (*Sangat Buruk > 25%*) | Jitter `0,524 ms` (*Bagus ≤ 75 ms*)
  - **Skenario 2 (Background Traffic `25M × 2`)**: `28,87 Mbps` | Loss `45,559%` (*Sangat Buruk > 25%*) | Jitter `0,598 ms` (*Bagus ≤ 75 ms*)
  - **Skenario 3 (Link Failure `link s5 s1 down`)**: `29,63 Mbps` (pulih `95,3%`) | Loss `44,032%` (*Sangat Buruk > 25%*) | Jitter `0,631 ms` (*Bagus ≤ 75 ms*)

---

## 3. Hasil Audit Independen 6 Gerbang (`verifier`)

| Gerbang | Status | Bukti Utama |
| :--- | :---: | :--- |
| **1. Header, Abstrak & Kebersihan Template** | **PASS** | Template asli utuh; Judul `13` kata (`≤ 15`); Abstrak `1` paragraf `210` kata (`150–250`, `0` sitasi); `5` kata kunci; `6` nama+NIM Slide 7 lengkap; `3` `<w:sectPr>` A4 2-kolom IEEE; hanya `[email.ketua@student.telkomuniversity.ac.id]` & `[Online]` yang tersisa |
| **2. Sitasi & Referensi (1:1 Parity)** | **PASS** | `14/14` sitasi `[1]–[14]` urut kemunculan pertama (`0` lompatan, `0` yatim, `0` tak terpakai); `10` jurnal/prosiding/preprint (`≥ 5`), `0` berbayar; klaim Bab II.D cocok 100% dengan `verified_refs.md` |
| **3. Rujukan Lintas-Bagian** | **PASS** | Seluruh `Gbr. 1`–`Gbr. 9` (incl. `6a`/`6b`), `Tabel I`–`Tabel III`, dan `persamaan (1)`–`(3)` terpasang dan dirujuk eksplisit di teks |
| **4. Konsistensi Angka QoS & Tabel II** | **PASS** | Seluruh angka Abstrak, Tabel III `.docx`, Bab IV, Kesimpulan, dan Tabel II cocok 100% dengan `rekap_qos.csv` & `tabel-2-lingkungan.md` |
| **5. Sitaka Polish (`--preset akademik`)** | **PASS** | Rerata kalimat `19.1` kata, SD `7.9`, `≥ 28` kata `12.1%`, `light verbs 0.00`, `merupakan 0.00`, `0` pelanggaran pada seluruh 11 kaidah (`0` `saya`/`aku`/`bila`/`dimana`/`yang mana`) |
| **6. Jumlah Halaman (6–8) & Visual PDF** | **PASS** | Ekspor MS Word COM = **8 halaman A4**; seluruh 8 halaman diinspeksi visual — layout 2-kolom IEEE tajam, bebas teks/tabel terpotong, `Referensi` rapi di hal. 7, `Lampiran A–C` bersih di hal. 8 |

---

## 4. Pratinjau Halaman PDF Hasil Ekspor Microsoft Word

````carousel
![Halaman 1 — Judul, 6 Penulis, Abstrak, Bab I & awal Bab II](C:/Users/Pongo/.gemini/antigravity/brain/de81d9f6-4538-46c5-aef8-027236943889/page_01.png)
<!-- slide -->
![Halaman 3 — Perancangan Topologi Gbr. 1, Gbr. 2 & Tabel I](C:/Users/Pongo/.gemini/antigravity/brain/de81d9f6-4538-46c5-aef8-027236943889/page_03.png)
<!-- slide -->
![Halaman 6 — Tabel III QoS, Grafik 300 DPI & Analisis](C:/Users/Pongo/.gemini/antigravity/brain/de81d9f6-4538-46c5-aef8-027236943889/page_06.png)
<!-- slide -->
![Halaman 7 — Kesimpulan & Daftar Referensi IEEE](C:/Users/Pongo/.gemini/antigravity/brain/de81d9f6-4538-46c5-aef8-027236943889/page_07.png)
<!-- slide -->
![Halaman 8 — Lampiran A (6 Anggota), B (ZIP), & C (AI Log)](C:/Users/Pongo/.gemini/antigravity/brain/de81d9f6-4538-46c5-aef8-027236943889/page_08.png)
````

---

## 5. Yang Tinggal Anda Sesuaikan Sebelum Pengumpulan
1. Ganti placeholder **`[email.ketua@student.telkomuniversity.ac.id]`** pada halaman 1 dengan email ketua kelompok.
2. Setelah selesai tinjau, ekspor ke PDF final di Microsoft Word untuk diunggah bersama `slides/` dan `submission/TUBES_SDN_Kel2_23-GAB-02.zip`.

---

## 6. Pembaruan Revisi Final (`2026-12-23`) — Penyelarasan Template 1:1, Laporan Murni Analitis, & Rumus Bab II.C

Berdasarkan audit menyeluruh dan penyelarasan `/grill-me`, revisi final disusun secara non-destruktif melalui `/swarm` 3-worker (`md-editor`, `docx-engineer`, `qa-auditor`) ke [draft-paper-final-clean.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/draft-paper-final-clean.md) dan [Laporan_SDN_Kel2_23-GAB-02.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Laporan_SDN_Kel2_23-GAB-02.docx) (`1.353.682` byte, `--img-scale 0.92`, **8 halaman A4** tepat, seluruh berkas lama & template asli tetap utuh):

- **Kepatuhan Template 1:1**: Judul `24 pt`, **100% `Times New Roman`** (`0` *Courier New*, `0` *Gungsuh*), seluruh 4 tabel (`Tabel I–III` dan `Lampiran A`) bergaya **horizontal-only `0,5 pt` `#000000`**, `8 pt`, header `#F2F2F2`, margin sel `40/80 dxa`, lebar kolom & header Tabel I (`Node pada topologi asli | Switch/host Mininet | Keterangan`) persis template, `Referensi` rata kiri-kanan (*justify*), urutan penempatan III.A/III.B/IV.B sesuai template, serta `Lampiran B` tepat 1 baris (`Berkas pendukung: TUBES_SDN_Kel2_23-GAB-02.zip`).
- **Murni Analitis (0 Path/Filename/GitHub)**: Seluruh path lokal, nama skrip/folder, `/opt/pox-venv`, `bg_traffic`/`link_failure`, label `(Peran sementara A1–A6)`, backtick, dan tautan `github.com` dibersihkan; Referensi `[7]` diganti publikasi konferensi open-access *Kaur et al. (ICCCS 2014)*.
- **Keselarasan Penuh Bab II.C & Data QoS Aktual**: Tiga persamaan pada Bab II.C kini 100% mencerminkan tiga metrik `iperf3` aktual — `(1) Throughput = D / t`, `(2) Packet loss = (Pk − Pt) / Pk × 100%`, dan `(3) J = J + (|D(i−1, i)| − J) / 16` (*interarrival jitter* RFC 3550 `[8]`, menggantikan persamaan *Delay* dan ITU-T G.114), ditambah koreksi presisi `4.310` datagram/detik, `-0,286` pp, dan narasi eksekusi interaktif CLI Mininet.
- **Lulus Seluruh 7 Gerbang Audit Independen (`qa-auditor`)**: Higiene analitis `0` temuan, paritas 100% terhadap 18 log `2026-12-21`, `sitaka_metrics.py --preset akademik` lulus semua target (rerata `18,9` kata, SD `7,0`, `≥ 28` kata `9,1%`, `0` kaidah/wacana), audit XML `0` isu, **8 halaman** PDF Word COM (`Lampiran` bersih di hal. 8), serta inspeksi visual 8/8 halaman PNG.

````carousel
![Final Hal. 1 — Judul 24 pt, 100% Times New Roman, Abstrak & Bab I](C:/Users/Pongo/.gemini/antigravity/brain/de81d9f6-4538-46c5-aef8-027236943889/final_page_01.png)
<!-- slide -->
![Final Hal. 2 — Bab II.C Parameter QoS dengan 3 Rumus Aktual (Throughput, Loss, Jitter RFC 3550)](C:/Users/Pongo/.gemini/antigravity/brain/de81d9f6-4538-46c5-aef8-027236943889/final_page_02.png)
<!-- slide -->
![Final Hal. 4 — Tabel I & Tabel II Horizontal-Only 8 pt Persis Template](C:/Users/Pongo/.gemini/antigravity/brain/de81d9f6-4538-46c5-aef8-027236943889/final_page_04.png)
<!-- slide -->
![Final Hal. 7 — Kesimpulan & Daftar Referensi [1]–[14] Justify Bebas GitHub](C:/Users/Pongo/.gemini/antigravity/brain/de81d9f6-4538-46c5-aef8-027236943889/final_page_07.png)
<!-- slide -->
![Final Hal. 8 — Lampiran A (Horizontal-Only), B (1 Baris ZIP), & C (Murni Analitis)](C:/Users/Pongo/.gemini/antigravity/brain/de81d9f6-4538-46c5-aef8-027236943889/final_page_08.png)
````

---

## 7. Audit Diagnostik Komprehensif 3-Lensa (`2026-12-24` — `/sitaka-audit` + `/audit` + `/submission-auditor`)

Audit murni diagnostik (*100% read-only* terhadap [Laporan_SDN_Kel2_23-GAB-02.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Laporan_SDN_Kel2_23-GAB-02.docx) `3.083.011` B, [draft-paper-final-clean.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/draft-paper-final-clean.md) `35.589` B, dan kode simulasi; seluruh 4 validator JSON `exit code 0`) menghasilkan empat dokumen luaran:

1. **Laporan `/sitaka-audit` (Bibliografi & Fact-Checking PDF)**: [audit_report.md](file:///C:/Users/Pongo/.gemini/antigravity/brain/de81d9f6-4538-46c5-aef8-027236943889/audit_report.md) (`14` referensi, `7/7` DOI CrossRef `HTTP 200`, `0` *retracted/fabricated*, `11` `CORRECT`, `3` `MINOR_INCONSISTENCY`; `66` klaim diuji terhadap `12/14` teks penuh).
2. **Laporan `/audit` (Kepatuhan Panduan & Koherensi `RC01`–`RC10` + 5 Reviewer)**: [research_coherence_audit.md](file:///C:/Users/Pongo/.gemini/antigravity/brain/de81d9f6-4538-46c5-aef8-027236943889/research_coherence_audit.md) (`0` *critical*, `0` *major*, `5` *moderate*, `3` *minor*; `validate_research_audit.py` `exit 0`).
3. **Laporan `/submission-auditor` (5 Gerbang + Presentasi 15+5m + Skrip ZIP)**: [submission_readiness_audit.md](file:///C:/Users/Pongo/.gemini/antigravity/brain/de81d9f6-4538-46c5-aef8-027236943889/submission_readiness_audit.md) (`Gate 1, 2, 4 PASS`; `Gate 3 & 5` menunggu email ketua, berkas `slides/`, dan eksekusi skrip *clean-staging* `.zip`).
4. **Dokumen Gabungan Siap-Bagikan untuk 6 Anggota Tim (`LF`-only)**: [audit_final_dan_panduan_presentasi.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/audit_final_dan_panduan_presentasi.md) (`392` baris: ringkasan 3 audit, ceklis tindakan prioritas, alokasi bicara 12 slide × 6 anggota, bank 8 Q&A dosen, dan perintah PowerShell/Linux packaging `submission/TUBES_SDN_Kel2_23-GAB-02.zip`).

---

## 8. Penerapan Seluruh Rekomendasi Perbaikan Audit 3-Lensa (`2026-12-24`)

Seluruh rekomendasi ilmiah, sitasi, dan visual dari ketiga laporan audit telah diterapkan ke [draft-paper-final-clean.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/draft-paper-final-clean.md), [tabel-1-pemetaan.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/tabel-1-pemetaan.md), [plot_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/plot_qos.py), dan [build_paper_docx.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/build_paper_docx.py), lalu dibangun ulang menjadi [Laporan_SDN_Kel2_23-GAB-02.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Laporan_SDN_Kel2_23-GAB-02.docx) (`1.277.247` B, `--img-scale 0.92`, `--check-clean` **`0 issues`**) dan [Laporan_SDN_Kel2_23-GAB-02.pdf](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Laporan_SDN_Kel2_23-GAB-02.pdf) (`681.717` B, **tepat 8 halaman A4**):

- **Grafik 300 DPI Baru (`±1 SD` + Koma Desimal Indonesia)**: `plot_qos.py` diperbarui agar menghitung simpangan baku sampel langsung dari 18 log mentah `results/raw/` dan memformat label batang serta sumbu-Y memakai koma desimal (`2250×1350` px, `300 DPI`).
- **`Gbr. 6a` Sesi `21 Des 2026` (`F-08`)**: Menggunakan potongan tajam [gbr6a_s3_recovery.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/gbr6a_s3_recovery.png) (`853×422` px, file asli `diagrams/qos/s3_link_failure_ping_recovery.png` utuh) yang selaras penuh dengan protokol Bab III.C (`pingall 30/30` → `link s5 s1 down` → `ip neigh flush all` → `ping -c 4`, `avg 56,029 ms`), serta sanitasi `pic:cNvPr/@name` pada `build_paper_docx.py` agar nol nama file internal bocor ke XML.
- **Pelurusan Presisi Ilmiah & Sitasi**: Label *Leaf* `Gbr. 1` dikoreksi `b1/b2` → `s1/s2 (Fig. 1)` + alasan pemangkasan `switch4`; judul resmi `[3]` `ETSI TS 101 329-5 V1.1.1` + atribusi skema 5 kategori `ETSI TR 101 329`; pemisahan ko-sitasi `[4]`/`[5]`; tanggal akses `[5]`; nuansa target `[11]`; kualifikasi *failover* (`30 s` + *ARP flush*), RTT `56,029 ms` vs `12 ms` `TCLink`, `h2→h6` vs *intra-Leaf* `h3→h4`, `CV` TCP & lonjakan retransmisi `5,5×`, serta saturasi *buffer* VM.
- **Placeholder & Non-Destruktif**: `[email.ketua@student.telkomuniversity.ac.id]` tetap dibiarkan sesuai keputusan pengguna; seluruh draf lama dan template asli tidak diubah; tanpa `git commit`/`git push`/`.zip`.

````carousel
![Rev2 Hal. 4 — Tabel I (s1/s2 Fig. 1) & Tabel II Horizontal-Only 8 pt](C:/Users/Pongo/.gemini/antigravity/brain/de81d9f6-4538-46c5-aef8-027236943889/rev2_page_04.png)
<!-- slide -->
![Rev2 Hal. 6 — Gbr. 6a Sesi 21 Des, Tabel III, & Grafik 300 DPI ±1 SD](C:/Users/Pongo/.gemini/antigravity/brain/de81d9f6-4538-46c5-aef8-027236943889/rev2_page_06.png)
<!-- slide -->
![Rev2 Hal. 7 — Analisis Terkualifikasi, Kesimpulan, & Referensi [1]–[14]](C:/Users/Pongo/.gemini/antigravity/brain/de81d9f6-4538-46c5-aef8-027236943889/rev2_page_07.png)
````
