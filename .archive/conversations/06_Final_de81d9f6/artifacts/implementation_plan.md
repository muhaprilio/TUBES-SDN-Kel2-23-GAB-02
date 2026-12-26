# Rencana Implementasi — Penerapan Rekomendasi Perbaikan Audit 3-Lensa

## Tujuan & Ruang Lingkup

Menerapkan seluruh rekomendasi perbaikan ilmiah, ketertelusuran visual, dan ketepatan sitasi dari ketiga laporan audit ([audit_report.md](file:///C:/Users/Pongo/.gemini/antigravity/brain/de81d9f6-4538-46c5-aef8-027236943889/audit_report.md), [research_coherence_audit.md](file:///C:/Users/Pongo/.gemini/antigravity/brain/de81d9f6-4538-46c5-aef8-027236943889/research_coherence_audit.md), dan [submission_readiness_audit.md](file:///C:/Users/Pongo/.gemini/antigravity/brain/de81d9f6-4538-46c5-aef8-027236943889/submission_readiness_audit.md)) ke dalam laporan final [Laporan_SDN_Kel2_23-GAB-02.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Laporan_SDN_Kel2_23-GAB-02.docx) beserta salinan PDF-nya (`report/Laporan_SDN_Kel2_23-GAB-02.pdf`) tanpa mengubah data mentah simulasi dan tetap menjaga batas **tepat 8 halaman A4** (Lampiran A–C utuh di halaman 8).

> [!IMPORTANT]
> **Keputusan Terkunci dari `/grill-me`:**
> - **Placeholder Email Ketua**: `[email.ketua@student.telkomuniversity.ac.id]` pada halaman 1 **tetap dibiarkan** untuk diisi manual di Microsoft Word sebelum pengumpulan final.
> - **Pembaruan Visual (`F-08`, `F-03`, `F-07`)**: Ganti `Gbr. 6a` dengan screenshot sesi `21 Desember 2026` ([s3_link_failure_ping_recovery.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/qos/s3_link_failure_ping_recovery.png)) DAN perbarui [plot_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/plot_qos.py) agar memplot **koma desimal Indonesia** (`31,10`, `45,845`, `0,524`) + ***error bar* `±1 SD`** (dari 18 log mentah `results/raw/`) pada resolusi `300 DPI`.
> - **Target Berkas**: Perbarui langsung [draft-paper-final-clean.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/draft-paper-final-clean.md), bangun ulang [Laporan_SDN_Kel2_23-GAB-02.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Laporan_SDN_Kel2_23-GAB-02.docx), ekspor `report/Laporan_SDN_Kel2_23-GAB-02.pdf`, sinkronkan label `s1/s2` di [tabel-1-pemetaan.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/tabel-1-pemetaan.md), dan tambahkan 1 baris di [ai-usage-log.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/ai-usage-log.md).
> - **Non-Destruktif & Git**: Seluruh berkas draf lama (`Draft_Laporan_SDN_Kel2_23-GAB-02*.docx`, `draft-paper-polished*.md`, `draft-paper.md`) dan template asli [Template Laporan Tugas Besar SDN GANJIL 2627.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/references/template%20laporan/Template%20Laporan%20Tugas%20Besar%20SDN%20GANJIL%202627.docx) **tidak diubah**. Tidak ada `git commit`, `git push`, maupun pembuatan `.zip`.

---

## Rencana Perubahan Detail

### Komponen 1 — Pembaruan Grafik 300 DPI dengan Koma Desimal & *Error Bar* `±1 SD`

#### [MODIFY] [plot_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/plot_qos.py)
- Tambahkan fungsi pembacaan simpangan baku sampel (`statistics.stdev`, `ddof=1`) langsung dari 18 log mentah `results/raw/*_iperf_*.txt` (memakai utilitas parser yang sama dengan `parse_qos.py`: baris `receiver` TCP untuk *throughput*, rumus eksak `lost/total × 100%` dan *jitter* UDP untuk `packet_loss` & `jitter`), dengan fallback aman `sd = 0.0` bila `results/raw/` tidak tersedia.
- Tambahkan *error bar* `±1 SD` (`yerr=sds, capsize=5, ecolor='#0f172a', elinewidth=1.2`) pada `ax.bar(...)`, sesuaikan `compute_ylim(values, sds)` agar puncak label + *error bar* tidak terpotong (`max(v + s) * 1.24`), dan format label batang serta sumbu-Y memakai **koma desimal Indonesia** (`31,10`, `45,845`, `0,524`, dll.) sambil mempertahankan `figsize=(7.5, 4.5)` dan **`300 DPI`** (`2250×1350` px).
- Jalankan `plot_qos.py` untuk meregenerasi ketiga berkas:
  - [grafik_throughput.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/processed/grafik_throughput.png) (`±8,94`, `±2,94`, `±9,76 Mbps`)
  - [grafik_packet_loss.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/processed/grafik_packet_loss.png) (`±1,817%`, `±3,609%`, `±3,889%`)
  - [grafik_jitter.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/processed/grafik_jitter.png) (`±0,061`, `±0,101`, `±0,111 ms`)

---

### Komponen 2 — Penyempurnaan Presisi Ilmiah, Sitasi, & Visual pada Naskah Final

#### [MODIFY] [draft-paper-final-clean.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/draft-paper-final-clean.md)
Seluruh perubahan menjaga aturan **murni analitis** (`0` file path/filename/folder/GitHub/backtick), `LF`-only, serta **tetap lulus `sitaka_metrics.py --preset akademik`**:

1. **Abstrak (`F-05` — Kualifikasi *Failover* STP)**:
   - Ubah kalimat penutup agar jujur terhadap jeda konvergensi: *"Temuan tersebut menunjukkan bahwa jalur cadangan STP pada POX OpenFlow 1.0 memulihkan kapasitas steady-state pasca-jeda konvergensi 30 detik dan pembaruan ARP, sedangkan kapasitas efektif satu mesin virtual membatasi pengiriman UDP tanpa kendali kongesti."* (Jaga panjang Abstrak tetap `150–250` kata, `1` paragraf, `0` sitasi).
2. **Bab II.A (`#11` — Pemisahan Ko-sitasi `[4], [5]`)**:
   - Geser `[4]` ke akhir kalimat *"...yang menyediakan kernel datapath berkinerja tinggi [4]."* dan biarkan `[5]` khusus pada kalimat *"OVS juga menyediakan utilitas ovs-ofctl untuk memeriksa isi tabel flow secara langsung [5]."*
3. **Bab II.C (`#20, #21, #64, #65` & `F-01` — Atribusi Presisi ETSI TIPHON & Konteks *Delay* `12 ms`)**:
   - Tambahkan penegasan singkat bahwa *delay* propagasi dasar 2-*hop* `TCLink` telah ditetapkan deterministik sebesar `12 ms` RTT (`6 ms` searah), sedangkan `ping` (`pingall` dan `ping -c 4`) dipakai untuk verifikasi konektivitas dan pemulihan jalur.
   - Jelaskan secara akurat bahwa metodologi pengukuran *packet loss* dan *jitter* mengacu pada `ETSI TS 101 329-5` `[3]`, sedangkan pengelompokan indeks 5 kategori (*Sangat Bagus* s.d. *Sangat Buruk*) mengacu pada skema klasifikasi QoS berbasis seri `ETSI TR 101 329` (TIPHON).
4. **Bab II.D (`#44` — Nuansa Target QoS `[11]`)**:
   - Haluskan kalimat *Shahriar et al.* `[11]`: *"...mampu menjaga target aliran prioritas f1 sebesar 6 Mbps dan f2 sebesar 4 Mbps secara proporsional sembari mempertahankan batas minimum 1 Mbps bagi trafik non-prioritas."*
5. **Bab III.A & Tabel I (`F-06` & `#54` — Koreksi Label Leaf `b1/b2` → `s1/s2` & Alasan Pemangkasan `switch4`)**:
   - Ubah *"dua Leaf (b1 dan b2)"* menjadi *"dua Leaf (s1 dan s2 pada Fig. 1)"*, serta tambahkan klausa singkat bahwa dari dua kandidat berlatensi `< 6 mikrosekon` (`switch0` dan `switch4`), kelompok mempertahankan `switch0` sebagai `s1` dan hanya menyederhanakan `switch4` guna menjaga susunan simetris 4×3 (7 switch).
   - Pada **Tabel I baris 6–7**: ubah `Leaf Node 1 (b1)` dan `Leaf Node 2 (b2)` menjadi `Leaf Node 1 (s1, Fig. 1)` dan `Leaf Node 2 (s2, Fig. 1)`.
6. **Bab IV.A (`F-04`, `F-05`, `F-08` — Penggantian `Gbr. 6a` Sesi 21 Des + Konteks RTT `56,029 ms` & `Gbr. 6b`)**:
   - Ganti marker `Gbr. 6a` dari `diagrams/stp_failover.png` (`18 Des`, `-t 10`) menjadi **`diagrams/qos/s3_link_failure_ping_recovery.png`** (`21 Des`, menampilkan `link s5 s1 down`, `ip neigh flush all`, dan `ping -c 4 10.0.0.5` dengan `0% loss`, `avg 56,029 ms` persis protokol III.C!) dengan takarir yang selaras.
   - Jelaskan ringkas bahwa RTT `56,029 ms` (dibanding `12 ms` propagasi murni `TCLink`) mencerminkan beban pemasangan aturan reaktif `OFPT_PACKET_IN`/`OFPT_FLOW_MOD` POX pasca-pembersihan ARP, serta perjelas bahwa pengalihan ke *Spine* `s2` terkonfirmasi melalui status port pada `ovs-ofctl show s5` (`s5-eth1` `PORT_DOWN`, `s5-eth3/4` `NO_FLOOD`, sehingga hanya port `s5-eth2` menuju `s2` yang aktif meneruskan, sementara entri L2 pada `s2` sudah kedaluwarsa melewati `hard_timeout=30` detik).
7. **Bab IV.B & IV.C (`F-02`, `F-03`, `F-04` — Ketajaman Statistik `n=3`, Pembedaan `h2→h6` vs `h3→h4`, & Konteks TIPHON)**:
   - Tambahkan keterangan *error bar* `±1 SD` pada takarir `Gbr. 7–9`.
   - Di **Bab IV.C**: (a) kualifikasikan peringkat rata-rata *throughput* TCP `n=3` di bawah rentang variansi vCPU (`SD 2,94–9,76 Mbps`, median S2 `30,20 Mbps`) dengan menekankan lonjakan **retransmisi TCP `5,5×`** (`1,33` → `7,33`) sebagai bukti konvergen utama kongesti S2; (b) bedakan kontensi tautan *fabric* lintas-*Leaf* (`h2` ke `h6`) dari kontensi CPU/datapath *intra-Leaf* (`h3` ke `h4` di `s6`); (c) tegaskan bahwa selisih tipis *packet loss* (`45,845%` vs `45,559%` vs `44,032%`) adalah fluktuasi di sekitar batas saturasi buffer VM (bukan perbaikan *loss* akibat *failover*); dan (d) tambahkan catatan bahwa ambang *jitter* `≤ 75 ms` merupakan batas toleransi VoIP sehingga layanan *real-time* tetap terhambat bila *packet loss* berada di ~45%.
8. **Daftar Pustaka (`[3]` & `[5]`)**:
   - **`[3]`**: Gunakan judul sampul resmi ETSI:
     `[3] ETSI, *TIPHON Release 3; Technology Compliance Specification; Part 5: Quality of Service (QoS) measurement methodologies*, ETSI TS 101 329-5 V1.1.1, Nov. 2000.`
   - **`[5]`**: Tambahkan tahun & tanggal akses IEEE daring:
     `[5] Open vSwitch Project, *Open vSwitch Documentation (ovs-ofctl and OpenFlow)*, 2026. [Online]. Tersedia: https://docs.openvswitch.org/ [Diakses: 21 Des. 2026].`

---

### Komponen 3 — Sinkronisasi Berkas Pendukung, Rebuild DOCX 8 Halaman, & Ekspor PDF

#### [MODIFY] [tabel-1-pemetaan.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/tabel-1-pemetaan.md)
- Sinkronkan label `b1`/`b2` → `s1`/`s2` (`Fig. 1`) pada tabel dan catatan klarifikasi agar konsisten 100% dengan `Gbr. 1` dan `Laporan_SDN_Kel2_23-GAB-02.docx`.

#### [MODIFY] [Laporan_SDN_Kel2_23-GAB-02.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Laporan_SDN_Kel2_23-GAB-02.docx) & [NEW] `report/Laporan_SDN_Kel2_23-GAB-02.pdf`
- Bangun ulang `report/Laporan_SDN_Kel2_23-GAB-02.docx` menggunakan `scripts/build_paper_docx.py --check-clean` sambil menyetel `--img-scale` tertinggi (mis. `0.92`, `0.88`, `0.85`, atau `0.82`) agar dokumen **tetap tepat 8 halaman A4** dengan `Lampiran` A–C utuh di halaman 8.
- Ekspor langsung `report/Laporan_SDN_Kel2_23-GAB-02.pdf` melalui Microsoft Word COM (`SaveAs2([ref]$pdf, [ref]17)`) dan render seluruh 8 halaman PNG (`rev2_page_01..08.png`) untuk inspeksi visual.

#### [MODIFY] [ai-usage-log.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/ai-usage-log.md)
- Tambahkan 1 baris entri (`2026-12-24`) yang mencatat penerapan seluruh rekomendasi audit 3-lensa (grafik 300 DPI `±1 SD` & koma desimal, penggantian `Gbr. 6a`, pelurusan label `s1/s2`, atribusi ETSI `[3]`/`[5]`/`[11]`, kualifikasi *failover*/PPS/CV, serta build ulang DOCX + PDF 8 halaman).

---

## Rencana Verifikasi

### Pengujian Otomatis
1. **Regenerasi & Validasi Grafik 300 DPI**:
   ```powershell
   & "C:\Users\Pongo\AppData\Local\Python\bin\python3.14.exe" scripts/plot_qos.py
   ```
   Verifikasi via `PIL` bahwa ketiga PNG berukuran `2250×1350`, `300 DPI`, dan inspeksi visual via `read_file` (koma desimal + *error bar* `±1 SD` tajam tanpa bertumpuk).
2. **Metrik Prosa Akademik (`sitaka_metrics.py`)**:
   ```powershell
   & "C:\Users\Pongo\AppData\Local\Python\bin\python3.14.exe" "C:\Users\Pongo\.gemini\config\skills\sitaka-polish\scripts\sitaka_metrics.py" "report/draft-paper-final-clean.md" --preset akademik
   ```
   Seluruh target harus **LULUS** (`rerata 14–20`, `SD ≥ 6,4`, `≥28w ≤ 20%`, `0` kaidah/wacana/verba ringan/`merupakan`/prose em-dash).
3. **Audit XML, Higiene Analitis, & Validasi Skema `/audit`**:
   - `build_paper_docx.py --check-clean` exit `0` (`0` *Courier New*, `0` *Gungsuh*, `0` `github`, `0` file path/skrip, `3` `<w:sectPr>`, `100% Times New Roman`, semua 4 tabel horizontal-only `8 pt`).
   - Cek `Abstrak` `150–250` kata (`0` sitasi), `[1]`–`[14]` berurutan 1:1, `0` kemunculan `b1`/`b2`, `CRLF=False` pada semua berkas teks/skrip yang diubah.
4. **Verifikasi Halaman PDF (Tepat 8 Halaman A4)**:
   - Cek `pymupdf` pada `report/Laporan_SDN_Kel2_23-GAB-02.pdf`: tepat **8 halaman** dengan `Referensi [14]` berakhir di halaman 7 dan `LAMPIRAN` utuh di halaman 8.

### Verifikasi Visual Manual
- Inspeksi visual via `read_file` terhadap ketiga grafik baru (`grafik_*.png`) dan halaman kunci PDF hasil render (`rev2_page_01`, `02`, `04`, `06`, `07`, `08`) untuk memastikan tidak ada teks/tabel/grafik terpotong, dan perbarui `walkthrough.md`.
