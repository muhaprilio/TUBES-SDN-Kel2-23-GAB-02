# Laporan Audit Kesiapan Pengumpulan Tugas Besar SDN — Kelompok 2 (`23-GAB-02`)

**Program Studi**: S1 Teknik Telekomunikasi, Telkom University Jakarta  
**Topologi & Controller**: *Leaf-Spine Data Center* 4×3 (`7` Switch OpenFlow 1.0, `12` Tautan *Full Bipartite Mesh*, `6` Host) + POX `0.8.0 (halosaur)` STP  
**Target Arsip Final**: `submission/TUBES_SDN_Kel2_23-GAB-02.zip`  
**Mode Eksekusi**: *Pure Diagnostic Audit* (*Read-Only Workspace* — belum mengeksekusi `.zip` sebelum 2 blocker pra-pengumpulan diselesaikan)

> [!IMPORTANT]
> **Kesimpulan Eksekutif**: Dari **5 Gerbang Audit Deterministik**, **3 Gerbang berstatus `[PASS]` sempurna** (Gate 1, Gate 2, Gate 4), sedangkan **2 Gerbang tertahan pada blocker pra-pengumpulan yang mudah diselesaikan** (Gate 3: 1 placeholder email ketua di halaman 1 `.docx`; Gate 5: berkas slide presentasi `.pptx`/`.pdf` belum dimasukkan ke `slides/` sehingga build `TUBES_SDN_Kel2_23-GAB-02.zip` ditunda). Seluruh kode simulasi, 18 log mentah `iperf3`, *capture* Wireshark, grafik 300 DPI, paritas angka QoS, 14 referensi IEEE, dan Lampiran A–C telah **100% terverifikasi valid**.

---

## Ringkasan Scorecard 5 Gerbang Audit & Daftar Perbaikan Prioritas

```mermaid
flowchart LR
    G1["Gate 1: Topologi & Simulasi\nSTATUS: PASS (10/10)"] --> G2["Gate 2: Data Mentah & QoS\nSTATUS: PASS (8/8)"]
    G2 --> G3["Gate 3: Paper Konferensi 8 Hal.\nSTATUS: FAIL (1 Placeholder Email)"]
    G3 --> G4["Gate 4: Lampiran Wajib A-C\nSTATUS: PASS (3/3)"]
    G4 --> G5["Gate 5: Slide & Packaging ZIP\nSTATUS: FAIL (Slide Belum Ada)"]
```

| Gerbang Audit | Status | Ringkasan Bukti Kunci Terverifikasi | Temuan / Tindak Lanjut |
| :--- | :---: | :--- | :--- |
| **Gate 1 — Topologi & Simulasi** | **`[PASS]`** | `7` switch (`s1..s7`, `≥ 5`), `12` tautan *fabric* (`100M/2ms`), `6` tautan akses (`100M/1ms`), POX STP port `6633`, `10` bukti visual di `diagrams/` + `19` di `diagrams/qos/`, pendaftaran dosen terkonfirmasi. | Siap dikemas tanpa perubahan. |
| **Gate 2 — Data Mentah & Validitas QoS** | **`[PASS]`** | `18` log verbatim `results/raw/*_iperf_*.txt` (`LF`), `pingall_verify.txt` (`393 B`), `openflow_capture.pcapng` (`597.448 B`), `3` grafik `2250×1350 px` @ `300 DPI`, selisih angka **`0,000`** di seluruh artefak. | Siap dikemas tanpa perubahan. |
| **Gate 3 — Kepatuhan Paper Konferensi** | **`[FAIL]`** | [Laporan_SDN_Kel2_23-GAB-02.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Laporan_SDN_Kel2_23-GAB-02.docx) (`3.083.011 B`, **8 halaman A4**): judul `13` kata, Abstrak `220` kata (`1` paragraf, `0` sitasi), `5` kata kunci, `14` referensi IEEE urut `[1]`–`[14]`. | **Blocker #1**: Ganti `[email.ketua@student.telkomuniversity.ac.id]` di hal. 1 & kecualikan `12` berkas draf di `report/` saat *packaging*. |
| **Gate 4 — Lampiran Wajib (A–C)** | **`[PASS]`** | Lampiran A memuat `6` anggota + NIM identik 100% dengan Slide 7 PPTX dosen; Lampiran B memuat string eksak `TUBES_SDN_Kel2_23-GAB-02.zip`; Lampiran C sinkron dengan `ai-usage-log.md`. | Siap dikemas tanpa perubahan. |
| **Gate 5 — Presentasi & Packaging** | **`[FAIL]`** | `slides/` baru berisi `.gitkeep` (`0 B`); `submission/` baru berisi `.gitkeep` (`0 B`). Skrip *clean-staging* PowerShell 5.1 (`0` *parse error*) & Linux `zip` + panduan 15+5 menit telah disiapkan di bawah. | **Blocker #2**: Tambahkan slide final (`.pptx`/`.pdf`) ke `slides/`, lalu jalankan skrip *packaging* di Bagian 5.3. |

### Daftar Perbaikan Prioritas Sebelum Eksekusi `.zip` (H-1 Pengumpulan)

1. **[PRIORITAS 1 — Gate 3] Ganti Placeholder Email Ketua di Halaman 1 Laporan**:
   - Buka [Laporan_SDN_Kel2_23-GAB-02.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Laporan_SDN_Kel2_23-GAB-02.docx), ubah baris `[email.ketua@student.telkomuniversity.ac.id]` (tanpa tanda kurung siku) menjadi email mahasiswa resmi Telkom University milik Ketua Kelompok (**Gerald Habibie Tanod**), pastikan panjang dokumen tetap **8 halaman A4**, simpan `.docx`, dan ekspor salinan `report/Laporan_SDN_Kel2_23-GAB-02.pdf`.
2. **[PRIORITAS 2 — Gate 5] Simpan Materi Presentasi Final ke Folder `slides/`**:
   - Susun slide presentasi **12 slide** mengacu cetak biru Bagian 5.1 di bawah, lalu simpan ke `slides/Presentasi_SDN_Kel2_23-GAB-02.pptx` (dan disarankan beserta `slides/Presentasi_SDN_Kel2_23-GAB-02.pdf`).
3. **[PRIORITAS 3 — Gate 5] Bangun Arsip Bersih `submission/TUBES_SDN_Kel2_23-GAB-02.zip`**:
   - Tutup Microsoft Word/PowerPoint agar tidak ada file *lock* `~$*`, kemudian jalankan skrip PowerShell 5.1 teruji pada **Bagian 5.3** yang otomatis memvalidasi hilangnya placeholder email, mengecek isi `slides/`, dan mengecualikan seluruh draf perantara.

---

## Gate 1 — Topologi & Simulasi (`STATUS: [PASS]`)

| No | Kriteria Pemeriksaan | Status | Bukti Berkas, Ukuran Byte, & Verifikasi Programatik |
| :-: | :--- | :---: | :--- |
| 1.1 | Skrip topologi Mininet tersedia & jumlah switch `≥ 5` (di luar host) | **`[PASS]`** | [custom_topo.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/topology/custom_topo.py#L24-L61) (`3.806 B`, `LF`): mendefinisikan `LeafSpineTopo` dengan **7 switch OpenFlow 1.0** (`s1..s4` *Spine*, `s5..s7` *Leaf*; `DPID 0000000000000001..07`), melampaui batas minimal 5 switch pada Slide 4 [TUGAS BESAR SDN 23-GAB-02 GANJIL 2627.pptx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/references/TUGAS%20BESAR%20SDN%2023-GAB-02%20GANJIL%202627.pptx). |
| 1.2 | Spesifikasi tautan `TCLink`, host, & kompatibilitas eksekusi | **`[PASS]`** | [custom_topo.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/topology/custom_topo.py#L39-L89): **12 tautan *fabric* *full bipartite mesh*** (`bw=100, delay='2ms'`), **6 host** (`h1..h6`, `10.0.0.1/24`–`10.0.0.6/24`, MAC `00:00:00:00:00:01`–`06`), **6 tautan akses** (`bw=100, delay='1ms'`), `RemoteController('127.0.0.1', port=6633)`, mendukung `sudo python3` maupun `sudo mn --custom ... --topo leafspine`. |
| 1.3 | Skrip *controller* OpenFlow & pencegahan *loop* Layer-2 | **`[PASS]`** | [start_pox_stp.sh](file:///c:/Users/Pongo/Documents/SDN%20TUBES/controller/start_pox_stp.sh#L40-L45) (`2.010 B`, `LF`) & [setup_vm_ubuntu.sh](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/setup_vm_ubuntu.sh) (`9.529 B`, `LF`): menjalankan POX `0.8.0 (halosaur)` pada port TCP `6633` dengan modul bawaan `openflow.discovery --eat-early-packets`, `openflow.spanning_tree --no-flood --hold-down`, dan `forwarding.l2_learning`. |
| 1.4 | Paritas 1:1 antara kode Mininet, Tabel I, diagram rancangan, & `.docx` | **`[PASS]`** | [tabel-1-pemetaan.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/tabel-1-pemetaan.md) (`3.857 B`, `LF`), [gbr1_asli.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/gbr1_asli.png) (`96.874 B`, `1046×1404 px`, `300 DPI`), [gbr2_rancangan.drawio](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/gbr2_rancangan.drawio) (`12.970 B`), dan [gbr2_rancangan.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/gbr2_rancangan.png) (`150.441 B`, `2400×1536 px`, `300 DPI`) selaras 100% pada node `s1..s7`, `h1..h6`, parameter `100 Mbps / 2 ms / 1 ms`, port `6633`, serta klarifikasi perbedaan *Fig. 1* (2 Leaf) vs *Sec. III.A* (3 Leaf) & penyederhanaan `switch4` (*Sec. IV*) *Sultan et al.* |
| 1.5 | Bukti tangkapan layar lingkungan VM & Tabel II | **`[PASS]`** | [vm_env_check.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/vm_env_check.png) (`196.957 B`, `1440×900 px`), [vm_env_specs.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/vm_env_specs.png) (`176.460 B`, `925×970 px`), dan [pox_stp_status.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/pox_stp_status.png) (`237.312 B`, `1440×900 px`) cocok 100% dengan [tabel-2-lingkungan.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/tabel-2-lingkungan.md) (`1.511 B`, `LF`). |
| 1.6 | Bukti wajib konektivitas `pingall` | **`[PASS]`** | [pingall.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/pingall.png) (`167.864 B`, `1440×900 px`): menampilkan inisialisasi `7 Switch, 12 Link, 6 Host` diikuti `mininet> pingall` dengan hasil **`0% dropped (30/30 received)`**. |
| 1.7 | Bukti wajib isi *flow table* (`ovs-ofctl dump-flows`) | **`[PASS]`** | [dump_flows.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/dump_flows.png) (`171.404 B`, `1440×900 px`): menampilkan `sudo ovs-ofctl -O OpenFlow10 dump-flows s5` dan `s1` berisi aturan LLDP permanen `priority=65000, dl_dst=01:23:20:00:00:01, dl_type=0x88cc, actions=CONTROLLER:65535`. |
| 1.8 | Bukti inspeksi kanal kontrol OpenFlow 1.0 di Wireshark | **`[PASS]`** | [wireshark_openflow.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/wireshark_openflow.png) (`235.591 B`, `1440×900 px`): tangkapan layar Wireshark pada `lo` dengan filter `openflow_v1` mencatat **`2.442 / 3.872` paket (`63,1%`)** didominasi `OFPT_PACKET_OUT` dan `OFPT_PACKET_IN`. |
| 1.9 | Bukti *Link Failure* & konvergensi *STP Failover* | **`[PASS]`** | [stp_failover.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/stp_failover.png) (`178.913 B`, `1440×900 px`), [stp_failover_ovs.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/stp_failover_ovs.png) (`181.890 B`, `1440×900 px`), dan [s3_link_failure_ping_recovery.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/qos/s3_link_failure_ping_recovery.png) (`212.459 B`, `925×970 px`) membuktikan `s5-eth1` `PORT_DOWN`/`LINK_DOWN`, `s5-eth3/4` `NO_FLOOD`, dan pengalihan rute ke *Spine* `s2` (`0% loss`, RTT rata-rata `56,029 ms`). |
| 1.10 | Pendaftaran judul & sumber topologi kepada dosen | **`[PASS]`** | Dikonfirmasi langsung oleh pengguna bahwa pendaftaran sumber topologi *M. Sultan et al. (`arXiv:2009.08492`, 2020)* untuk Kelompok 2 (`23-GAB-02`) telah tercatat pada dosen pengampu (sesuai Slide 3 PPTX). |

---

## Gate 2 — Data Mentah & Validitas QoS (`STATUS: [PASS]`)

### 2.1 Verifikasi Berkas Mentah (`results/raw/`) & Kelengkapan Slide 5 PPTX

Slide 5 [TUGAS BESAR SDN 23-GAB-02 GANJIL 2627.pptx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/references/TUGAS%20BESAR%20SDN%2023-GAB-02%20GANJIL%202627.pptx) mensyaratkan pengumpulan **"Data mentah ping, iperf, capture"**. Hasil pemeriksaan fisik direktori `results/raw/` (`20` berkas data aktif, bebas file kosong/korup):

1. **Data Mentah `iperf` (`18` berkas `.txt`, format `LF`, `100%` memiliki baris ringkasan `receiver` utuh)** — **`[PASS]`**:
   - **Skenario 1 (*Baseline*)**: [baseline_iperf_tcp_run1.txt](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/raw/baseline_iperf_tcp_run1.txt) (`1.714 B`), [run2](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/raw/baseline_iperf_tcp_run2.txt) (`1.714 B`), [run3](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/raw/baseline_iperf_tcp_run3.txt) (`1.714 B`); [baseline_iperf_udp_run1.txt](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/raw/baseline_iperf_udp_run1.txt) (`1.581 B`), [run2](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/raw/baseline_iperf_udp_run2.txt) (`1.581 B`), [run3](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/raw/baseline_iperf_udp_run3.txt) (`1.581 B`).
   - **Skenario 2 (*Background Traffic*)**: [bg_traffic_iperf_tcp_run1.txt](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/raw/bg_traffic_iperf_tcp_run1.txt) (`1.742 B`), [run2](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/raw/bg_traffic_iperf_tcp_run2.txt) (`1.742 B`), [run3](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/raw/bg_traffic_iperf_tcp_run3.txt) (`1.742 B`); [bg_traffic_iperf_udp_run1.txt](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/raw/bg_traffic_iperf_udp_run1.txt) (`1.609 B`), [run2](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/raw/bg_traffic_iperf_udp_run2.txt) (`1.609 B`), [run3](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/raw/bg_traffic_iperf_udp_run3.txt) (`1.609 B`).
   - **Skenario 3 (*Link Failure*)**: [link_failure_iperf_tcp_run1.txt](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/raw/link_failure_iperf_tcp_run1.txt) (`1.740 B`), [run2](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/raw/link_failure_iperf_tcp_run2.txt) (`1.740 B`), [run3](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/raw/link_failure_iperf_tcp_run3.txt) (`1.740 B`); [link_failure_iperf_udp_run1.txt](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/raw/link_failure_iperf_udp_run1.txt) (`1.607 B`), [run2](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/raw/link_failure_iperf_udp_run2.txt) (`1.668 B`), [run3](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/raw/link_failure_iperf_udp_run3.txt) (`1.607 B`).
   - Seluruh 18 berkas `.txt` terverifikasi berpasangan 1:1 dengan 18 tangkapan layar terminal asli sesi tunggal `2026-12-21` pada `diagrams/qos/*.png` sebagaimana tercatat pada [INVENTORY.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/INVENTORY.md).
2. **Data Mentah `capture`** — **`[PASS]`**:
   - [openflow_capture.pcapng](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/raw/openflow_capture.pcapng) (`597.448 B`, *Section Header Block magic* `0x0a0d0d0a` valid): rekaman paket kanal *southbound* OpenFlow 1.0 pada antarmuka `lo:6633`.
3. **Data Mentah `ping`** — **`[PASS]`**:
   - [pingall_verify.txt](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/raw/pingall_verify.txt) (`393 B`, `LF`, hasil `0% dropped (30/30 received)`, `Status: PASS`), diperkuat bukti tangkapan layar [pingall.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/pingall.png) (`167.864 B`) serta bukti pemulihan `h1 ping -c 4 10.0.0.5` pasca-failover (`0% packet loss`, `min/avg/max/mdev = 32.602/56.029/68.414/14.305 ms`) pada [s3_link_failure_ping_recovery.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/qos/s3_link_failure_ping_recovery.png) (`212.459 B`). *(Catatan: berkas `<skenario>_ping_run*.txt` sengaja `0` file karena sesuai ruang lingkup terkunci di Bab II.C & III.C, `ping` dipakai murni untuk verifikasi konektivitas & pemulihan jalur, bukan kolom Delay pada Tabel III — lihat antisipasi Q&A #6 pada Bagian 5.2).*

### 2.2 Rekalkulasi Programatik 18 Log Mentah vs CSV, Tabel III, Grafik 300 DPI, & DOCX

Eksekusi ulang parser [parse_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/parse_qos.py) menggunakan `python3.14.exe` terhadap ke-18 berkas `results/raw/*_iperf_*.txt` menghasilkan kecocokan **100% identik (selisih `0,000`)** terhadap [rekap_qos.csv](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/processed/rekap_qos.csv) (`462 B`), [tabel-3-qos.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/tabel-3-qos.md) (`1.575 B`), dan Tabel III di dalam [Laporan_SDN_Kel2_23-GAB-02.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Laporan_SDN_Kel2_23-GAB-02.docx):

| Skenario | Rincian 3 Run TCP (`Mbps`) | Rata-Rata TCP (`Mbps`) | Rincian 3 Run Loss UDP (`Lost/Total` → `%`) | Rata-Rata Loss (`%`) | Rincian 3 Run Jitter (`ms`) | Rata-Rata Jitter (`ms`) | Klasifikasi ETSI TIPHON (Loss / Jitter) | Paritas 5 Artefak |
| :--- | :--- | :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| **S1 — Baseline** | `27,90`; `41,20`; `24,20` | **`31,10`** (`31.1000`) | `29325/64739` (`45,297%`); `28722/64740` (`44,365%`); `30918/64585` (`47,872%`) | **`45,845`** (`45.8447%`) | `0,592`; `0,477`; `0,502` | **`0,524`** (`0.5237`) | Sangat Buruk (`> 25%`) / Bagus (`≤ 75 ms`) | **`[PASS]`** |
| **S2 — Background** | `30,90`; `30,20`; `25,50` | **`28,87`** (`28.8667`) | `28697/64715` (`44,344%`); `27650/64732` (`42,715%`); `32118/64729` (`49,619%`) | **`45,559`** (`45.5591%`) | `0,572`; `0,709`; `0,512` | **`0,598`** (`0.5977`) | Sangat Buruk (`> 25%`) / Bagus (`≤ 75 ms`) | **`[PASS]`** |
| **S3 — Link Failure** | `26,40`; `40,60`; `21,90` | **`29,63`** (`29.6333`) | `25881/64688` (`40,009%`); `28670/64696` (`44,315%`); `30928/64741` (`47,772%`) | **`44,032`** (`44.0319%`) | `0,751`; `0,609`; `0,533` | **`0,631`** (`0.6310`) | Sangat Buruk (`> 25%`) / Bagus (`≤ 75 ms`) | **`[PASS]`** |

### 2.3 Inspeksi Resolusi & Dimensi Piksel Grafik (`PIL.Image`)

Ketiga grafik hasil generator [plot_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/plot_qos.py) (`figsize=(7.5, 4.5), dpi=300`) telah diperiksa metadata pikselnya melalui `Pillow`:
- [grafik_throughput.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/processed/grafik_throughput.png) (`89.908 B`): dimensi **`2250 × 1350 px`**, mode `RGBA`, metadata DPI **`(299.9994, 299.9994)` (`300 DPI`)** — **`[PASS]`**.
- [grafik_packet_loss.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/processed/grafik_packet_loss.png) (`87.981 B`): dimensi **`2250 × 1350 px`**, mode `RGBA`, metadata DPI **`(299.9994, 299.9994)` (`300 DPI`)** — **`[PASS]`**.
- [grafik_jitter.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/results/processed/grafik_jitter.png) (`88.557 B`): dimensi **`2250 × 1350 px`**, mode `RGBA`, metadata DPI **`(299.9994, 299.9994)` (`300 DPI`)** — **`[PASS]`**.

---

## Gate 3 — Kepatuhan Paper Konferensi (`STATUS: [FAIL]` — 1 Placeholder Email)

Audit XML mendalam terhadap dokumen final [Laporan_SDN_Kel2_23-GAB-02.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Laporan_SDN_Kel2_23-GAB-02.docx) (`3.083.011 B`) dibandingkan langsung terhadap [Template Laporan Tugas Besar SDN GANJIL 2627.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/references/template%20laporan/Template%20Laporan%20Tugas%20Besar%20SDN%20GANJIL%202627.docx) (`15.281 B`):

| No | Parameter Kepatuhan Template IEEE | Syarat Wajib | Hasil Audit Aktual pada `Laporan_SDN_Kel2_23-GAB-02.docx` | Status |
| :-: | :--- | :--- | :--- | :---: |
| 3.1 | Jumlah Halaman & Ukuran Kertas | `6–8` halaman A4 | **Tepat `8` halaman A4** (`docProps/app.xml <Pages>8</Pages>`, terkonfirmasi di MS Word; `pgSz = 11906×16838 dxa`, `3 <w:sectPr>`: header 1 kolom, isi Bab I–Referensi 2 kolom, Lampiran A–C 1 kolom; font `Times New Roman`). | **`[PASS]`** |
| 3.2 | Panjang Judul Paper | `≤ 15` kata | **`13` kata**: *"Implementasi dan Evaluasi QoS Jaringan SDN Leaf-Spine 4×3 Menggunakan Mininet dan POX Controller"*. | **`[PASS]`** |
| 3.3 | Blok Penulis & Email Korespondensi | Nama, NIM, Kelompok/Kelas, Prodi, Email Ketua | Nama & NIM ke-6 anggota lengkap; `Kelompok 2 — Kelas 23-GAB-02`; namun baris email halaman 1 **masih tertulis placeholder `[email.ketua@student.telkomuniversity.ac.id]`**. | **`[FAIL]`** |
| 3.4 | Struktur & Panjang Abstrak | `150–250` kata, `1` paragraf, `0` sitasi | **`220` kata**, **`1` paragraf tunggal**, **`0` sitasi `[n]`**, seluruh singkatan dijabarkan pada kemunculan pertama, memuat latar belakang, topologi/sumber, metode, angka hasil 3 skenario, & kesimpulan. | **`[PASS]`** |
| 3.5 | Kata Kunci (*Keywords*) | `4–6` kata kunci | **`5` kata kunci**: *Software Defined Network, Leaf-Spine, Mininet, POX Controller, Quality of Service*. | **`[PASS]`** |
| 3.6 | Keterujukan Persamaan `(1)`–`(3)` | Semua persamaan bernomor dirujuk di teks | `3` persamaan di Bab II.C (`Throughput = D / t (1)`, `Packet loss = (Pk − Pt) / Pk × 100% (2)`, `J = J + (|D(i−1, i)| − J) / 16 (3)`); dirujuk eksplisit di teks (`persamaan (1)`: `2×`, `persamaan (2)`: `1×`, `persamaan (3)`: `1×`). | **`[PASS]`** |
| 3.7 | Keterujukan Gambar & Tabel | Seluruh gambar & tabel dirujuk di teks | `10` media gambar tersemat (`word/media/image1.png..image10.png` → `Gbr. 1` s.d. `Gbr. 9` termasuk `Gbr. 6a` & `Gbr. 6b`) dan `3` tabel utama (`Tabel I`, `Tabel II`, `Tabel III`) seluruhnya memiliki rujukan aktif di naskah (`≥ 1×` per item). | **`[PASS]`** |
| 3.8 | Daftar Referensi Gaya IEEE | `≥ 10` total, `≥ 5` jurnal/prosiding (incl. sumber topologi), urut kemunculan, `0` tag belum terverifikasi | **`14` referensi *open-access*** dengan urutan kemunculan pertama **`[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]`** (`100%` sekuensial!): terdiri atas **8 artikel jurnal/prosiding peer-reviewed** (`[1]`, `[4]`, `[6]`, `[7]`, `[9]`, `[12]`, `[13]`, `[14]`), **3 *preprint* ilmiah arXiv** termasuk sumber topologi utama `[2]` *Sultan et al.*, **2 standar resmi** (`[3]` ETSI TIPHON, `[8]` RFC 3550), & **1 dokumentasi OVS** (`[5]`). **`0` tag `[PERLU VERIFIKASI REFERENSI]`** tersisa. | **`[PASS]`** |

> [!WARNING]
> **Catatan Kebersihan Direktori `report/` untuk Pengemasan Final**: Direktori `report/` saat ini menyimpan **12 berkas kerja/draf perantara** (`Draft_Laporan_SDN_Kel2_23-GAB-02.docx`, `Draft_Laporan_SDN_Kel2_23-GAB-02-polished.docx`, `draft-paper.md`, `draft-paper-polished.md`, `draft-paper-polished-v2.md`, `draft-paper-final-clean.md`, `analisis-lengkap-keseluruhan.md`, `analisis-qos-bab4.md`, `tabel-1-pemetaan.md`, `tabel-2-lingkungan.md`, `tabel-3-qos.md`, `ai-usage-log.md`) serta subdirektori `report/sections/` (`3` file `.md`). Seluruh berkas perantara tersebut **WAJIB dikecualikan** dari `submission/TUBES_SDN_Kel2_23-GAB-02.zip` (sudah diotomasi melalui *clean staging whitelist* pada Bagian 5.3).

---

## Gate 4 — Lampiran Wajib (`STATUS: [PASS]`)

1. **Lampiran A — Pembagian Tugas Anggota (`[PASS]`)**:
   - Memuat tabel `4` kolom (`No`, `Nama`, `NIM`, `Kontribusi`) untuk **6 anggota Kelompok 2** yang telah dicocokkan karakter-demi-karakter terhadap daftar resmi **Slide 7** [TUGAS BESAR SDN 23-GAB-02 GANJIL 2627.pptx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/references/TUGAS%20BESAR%20SDN%2023-GAB-02%20GANJIL%202627.pptx):
     1. **Gerald Habibie Tanod** (`101072300099`) — Pemetaan topologi Leaf-Spine 4×3 Mininet, verifikasi konektivitas & *flow table*, Bagian III.A & IV.A.
     2. **Muhammad Aprilio Rizal Arifin** (`101072300040`) — Lingkungan VM Ubuntu, POX OpenFlow 1.0 ber-STP, rekaman Wireshark, pengujian *failover*, Bagian III.B.
     3. **Rezky Gilar Dharmawan** (`101072300145`) — Desain 3 skenario uji *East-West*, eksekusi 18 sesi `iperf3`, Bagian III.C.
     4. **Andika Dwiki Kurnia** (`101072300051`) — Rekapitulasi data QoS, penyusunan Tabel III & grafik 300 DPI, analisis ETSI TIPHON Bagian IV.B & IV.C.
     5. **Atthaya Nur Ihsan** (`101072300043`) — Diagram topologi asli & rancangan, Tinjauan Pustaka Bagian II, verifikasi 14 Referensi IEEE.
     6. **Johan Tumpal Hutagaol** (`101072300053`) — Abstrak, Pendahuluan Bagian I, Kesimpulan Bagian V, Lampiran, penyuntingan akhir, & materi presentasi.
2. **Lampiran B — Berkas Pendukung (`[PASS]`)**:
   - Tertulis persis mengikuti format satu baris pada template resmi: `Berkas pendukung: TUBES_SDN_Kel2_23-GAB-02.zip`.
3. **Lampiran C — Pernyataan Penggunaan Alat Bantu AI (`[PASS]`)**:
   - Pernyataan di halaman 8 [Laporan_SDN_Kel2_23-GAB-02.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Laporan_SDN_Kel2_23-GAB-02.docx) menyebutkan secara jujur pemanfaatan terbatas **Antigravity AI** (kerangka kode konfigurasi emulasi, peninjauan pengolahan data, dan penyuntingan bahasa) dengan penegasan validasi eksperimen langsung oleh anggota kelompok, konsisten penuh dengan rekam jejak 14 entri pada [ai-usage-log.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/ai-usage-log.md) (`10.523 B`).

---

## Gate 5 — Kesiapan Presentasi (15+5 Menit) & Packaging (`STATUS: [FAIL]` — Menunggu Slide & Build Final)

- **Pemeriksaan Direktori `slides/`**: Saat ini hanya memuat `slides/.gitkeep` (`0 B`) tanpa berkas `.pptx` atau `.pdf` → **`[FAIL]`**.
- **Pemeriksaan Direktori `submission/`**: Saat ini hanya memuat `submission/.gitkeep` (`0 B`); pembangunan `submission/TUBES_SDN_Kel2_23-GAB-02.zip` ditunda hingga placeholder email halaman 1 `.docx` diperbaiki dan berkas slide ditempatkan di `slides/` → **`[FAIL]` (*Pending Final Build*)**.

---

### 5.1 Alokasi Waktu Presentasi 15 Menit & Outline Slide-by-Slide (6 Pembicara @ `2,5 Menit`)

Pembagian di bawah ini dirancang untuk **12 slide inti** dengan durasi tepat **`02:30` (`2,5 menit`) per anggota** (`Total = 15:00`) dan **dipetakan 1:1 sesuai porsi kontribusi setiap anggota pada Lampiran A**, sehingga setiap pembicara menguasai penuh bagian yang dipresentasikannya ketika diuji pada sesi tanya jawab (Slide 5 PPTX: *"Semua anggota siap ditanya"*).

| Urutan & Waktu | Pembicara (Nama, NIM, Kode Lampiran A) | Nomor & Judul Slide | Poin Teknis & Visual Wajib Ditampilkan di Slide |
| :---: | :--- | :--- | :--- |
| **Giliran 1**<br>`00:00 – 02:30`<br>*(2,5 menit)* | **Johan Tumpal Hutagaol**<br>`101072300053` *(Anggota 6)*<br>*PIC Bab I, Abstrak, & Bab V* | **Slide 1**: Judul, Identitas Tim, & Konteks Tugas Besar<br>**Slide 2**: Latar Belakang *East-West*, Masalah *Loop* L2, & 4 Pembeda Kelompok | • Pergeseran trafik pusat data *North-South* → *East-West* (`2 hop` seragam pada *Leaf-Spine*).<br>• Risiko *broadcast storm* pada *full bipartite mesh* Layer-2 & celah studi *Sultan et al.* (`arXiv:2009.08492`) yang hanya memprediksi latensi via Kafka/LSTM tanpa uji empiris *Throughput, Jitter, Loss*.<br>• Ringkasan 4 kontribusi non-1:1 kelompok (POX OpenFlow 1.0 STP murni, 3 metrik `iperf3` + ETSI TIPHON + Wireshark, 3 skenario *East-West*, pembakuan 4×3). |
| **Giliran 2**<br>`02:30 – 05:00`<br>*(2,5 menit)* | **Atthaya Nur Ihsan**<br>`101072300043` *(Anggota 5)*<br>*PIC Bab II, Diagram, & Referensi* | **Slide 3**: Arsitektur SDN OpenFlow 1.0, Modul POX STP, & Rumus QoS<br>**Slide 4**: Posisi Penelitian Terkait (*Related Work*) & Standar ETSI TIPHON | • Pemisahan *control plane* (POX port `6633`) vs *data plane* (OVS `2.13.8`) lewat pesan `PACKET_IN`, `PACKET_OUT`, `FLOW_MOD`.<br>• Sinergi 3 modul POX (`discovery`, `spanning_tree --no-flood --hold-down`, `l2_learning`).<br>• Rumus Persamaan `(1)` *Throughput*, `(2)` *Packet Loss*, `(3)` *Interarrival Jitter* RFC 3550, serta tabel ambang **ETSI TS 101 329-5 (TIPHON)** & matriks ringkas komparasi *Sultan (2020)*, *Jayawardena (2025)*, *Hui (2025)*. |
| **Giliran 3**<br>`05:00 – 07:30`<br>*(2,5 menit)* | **Gerald Habibie Tanod**<br>`101072300099` *(Anggota 1 / Ketua)*<br>*PIC Bab III.A & IV.A (Topo & Flow)* | **Slide 5**: Adaptasi Topologi *Sultan et al.* (`Gbr. 1`) ke Leaf-Spine 4×3 (`Gbr. 2` & `Tabel I`)<br>**Slide 6**: Bukti Konektivitas `pingall` (`Gbr. 3`) & Bedah *Flow Table* (`Gbr. 5`) | • Tampilkan berdampingan `gbr1_asli.png` vs `gbr2_rancangan.png`: jelaskan inkonsistensi *Fig. 1* (`5×2`) vs *Sec. III.A* (`5×3`) & *spine removal* `switch4` (`< 6 μs`, *Sec. IV*) → menghasilkan **4 Spine (`s1..s4`) × 3 Leaf (`s5..s7`) = 7 switch, 12 tautan `100M/2ms`, 6 host `100M/1ms`**.<br>• Tampilkan `pingall.png` (`0% dropped, 30/30`) & `dump_flows.png` (aturan LLDP `0x88cc`, `priority=65000`, rasio paket `s5/s1 ≈ 1,33` = `4/3` port *fabric*). |
| **Giliran 4**<br>`07:30 – 10:00`<br>*(2,5 menit)* | **Muhammad Aprilio Rizal Arifin**<br>`101072300040` *(Anggota 2)*<br>*PIC Bab III.B, Wireshark, & Failover* | **Slide 7**: Lingkungan VM (`Tabel II`), Launcher POX, & Bukti Wireshark (`Gbr. 4`)<br>**Slide 8**: Mekanisme *Link Failure* `s5–s1` & Pemulihan STP ke *Spine* `s2` (`Gbr. 6a–6b`) | • Ringkasan spesifikasi terverifikasi Tabel II (`Ubuntu 20.04`, `VirtualBox 7.2.20`, `4 vCPU`, `5,8 GiB RAM`, `Mininet 2.3.1b4`, `OVS 2.13.8`, `POX 0.8.0`).<br>• Tampilkan `wireshark_openflow.png`: **`2.442 / 3.872` paket (`63,1%`)** pada `lo:6633` berfilter `openflow_v1`.<br>• Tampilkan `stp_failover.png` & `stp_failover_ovs.png`: saat `link s5 s1 down`, port `1(s5-eth1)` menjadi `PORT_DOWN/LINK_DOWN`, `s5-eth3/4` tetap `NO_FLOOD`, trafik beralih mulus lewat *Spine* `s2` (`0% loss`, RTT `56,029 ms`). |
| **Giliran 5**<br>`10:00 – 12:30`<br>*(2,5 menit)* | **Rezky Gilar Dharmawan**<br>`101072300145` *(Anggota 3)*<br>*PIC Bab III.C & 18 Run Pengujian* | **Slide 9**: Desain 3 Skenario Uji *East-West* & Metodologi Pengambilan Data<br>**Slide 10**: Rekapitulasi 18 Sesi Pengukuran `iperf3` & `Tabel III` | • Diagram alur trafik utama `h1 (10.0.0.1) → h5 (10.0.0.5)` (`15 s` × `3 run` TCP & UDP `-b 50M`, pembacaan sisi **`receiver`**).<br>• Rincian S1 (*Baseline*), S2 (*Background* UDP `2×25M -t 20` pada `h2→h6` & `h3→h4` agar LLDP POX tidak *timeout*), S3 (`link s5 s1 down` + jeda `32 s` + `ip neigh flush all`).<br>• Tampilkan **Tabel III** lengkap (`31,10 / 28,87 / 29,63 Mbps`; `45,845% / 45,559% / 44,032%`; `0,524 / 0,598 / 0,631 ms`) beserta konsistensi satu sesi VM `2026-12-21`. |
| **Giliran 6**<br>`12:30 – 15:00`<br>*(2,5 menit)* | **Andika Dwiki Kurnia**<br>`101072300051` *(Anggota 4)*<br>*PIC Bab IV.B–C Analisis & Penutup* | **Slide 11**: Grafik 300 DPI (`Gbr. 7–9`), Analisis ETSI TIPHON, & *Single-VM Ceiling*<br>**Slide 12**: Kesimpulan Utama & Saran Pengembangan Lanjutan | • Tampilkan ketiga grafik batang (`grafik_throughput.png`, `grafik_packet_loss.png`, `grafik_jitter.png`): jelaskan urutan TCP **`S1 > S3 (pulih 95,3%) > S2 (-7,18%, Retr naik 5,5×)`**.<br>• Jelaskan kontras TIPHON: **Jitter Bagus (`≤ 75 ms`)** sub-milidetik vs **Packet Loss Sangat Buruk (`> 25%`)** seragam (`~44–46%`) akibat laju UDP `50 Mbps` (`~4.310 pps`) melebihi kapasitas efektif satu VM (`~25–31 Mbps`).<br>• Tutup dengan kesimpulan terukur & saran migrasi ke **OpenFlow 1.3 ECMP Group Table** serta **OVS HTB / Meter Table**. |

---

### 5.2 Daftar 7 Pertanyaan Antisipasi Dosen & Jawaban Teknis Tajam (Sesi 5 Menit Tanya Jawab)

> [!TIP]
> **Strategi Menjawab 5 Menit Tanya Jawab**: Jawab langsung ke inti mekanisme dalam **30–45 detik pertama** sambil menyebutkan angka/bukti gambar di laporan, lalu tawarkan menunjukkan file log/screenshot terkait bila dosen ingin melihat bukti mentahnya.

#### Q1. *"Mengapa kelompok kalian memakai topologi Leaf-Spine 4×3 (7 switch), padahal di paper Sultan et al. (2020) gambar Fig. 1 menunjukkan 5×2 dan teks Section III.A menyebut 5×3?"*
- **PIC Utama**: Gerald Habibie Tanod (`A1`) | **PIC Cadangan**: Atthaya Nur Ihsan (`A5`)
- **Jawaban Teknis**:
  > "Di dalam PDF asli *Sultan et al.* (`arXiv:2009.08492`), memang terdapat inkonsistensi internal: **Fig. 1** hanya menggambar **5 Spine dan 2 Leaf** (`b1, b2`), sedangkan teks **Section III.A** menulis **5 Spine dan 3 Leaf**, lalu pada **Section IV** penulis membuktikan bahwa node Spine berlatensi prediksi di bawah `6 mikrosekon` (`switch0` dan `switch4`) dapat dikurangi (*spine removal*) tanpa menurunkan kesehatan jaringan. Oleh karena itu, kami mengadopsi **3 Leaf (`s5..s7`)** sesuai *Section III.A* agar variasi trafik *East-West* antar-rak tetap representatif, dan menyederhanakan lapisan Spine sebanyak 1 node (`switch4`) menjadi **4 Spine (`s1..s4`)**. Hasilnya adalah **7 switch OpenFlow dan 12 tautan *full bipartite mesh*** — tetap di atas syarat minimal 5 switch tugas besar, terdokumentasi eksplisit pada **Tabel I**, dan membuat verifikasi konvergensi STP jauh lebih deterministik."

#### Q2. *"Di data center nyata, Leaf-Spine biasanya memakai ECMP supaya semua Spine aktif bersamaan. Mengapa kelompok kalian memakai POX OpenFlow 1.0 dengan STP `NO_FLOOD` dan `hard_timeout=30s`, bukan OpenFlow 1.3 ECMP?"*
- **PIC Utama**: Muhammad Aprilio Rizal Arifin (`A2`) | **PIC Cadangan**: Gerald Habibie Tanod (`A1`)
- **Jawaban Teknis**:
  > "Betul Pak/Bu, pada pusat data produksi berbasis Layer-3 atau OpenFlow 1.3 ke atas, *load-sharing* aktif paralel dijalankan memakai *ECMP Group Table (`SELECT`)*. Namun, sesuai studi *baseline* yang menggunakan **POX Controller (OpenFlow 1.0)**, spesifikasi OpenFlow 1.0 belum memiliki fitur *Group Table*. Karena 12 tautan *full bipartite mesh* pada Layer-2 membentuk 6 siklus *loop*, menjalankan `forwarding.l2_learning` saja akan langsung memicu *ARP broadcast storm*. Dengan mengombinasikan `openflow.discovery` dan `openflow.spanning_tree --no-flood --hold-down`, POX memberi flag `NO_FLOOD` pada port Spine redundan sehingga jaringan bebas *loop* dalam mode *active-standby*. Adapun `hard_timeout=30s` bawaan `l2_learning` sangat membantu saat *failover* karena aturan MAC lama menuju `s1` otomatis kedaluwarsa tanpa perlu skrip *flow-flush* kustom, sementara migrasi ke OpenFlow 1.3 ECMP sudah kami cantumkan sebagai rekomendasi utama di **Bab V**."

#### Q3. *"Mengapa pada screenshot `ovs-ofctl dump-flows` (Gbr. 5) yang muncul hanya aturan LLDP `dl_type=0x88cc` dengan `priority=65000` dan rasio paket sekitar 1,33, sedangkan flow L2 bekas `pingall` tidak terlihat?"*
- **PIC Utama**: Gerald Habibie Tanod (`A1`) | **PIC Cadangan**: Muhammad Aprilio Rizal Arifin (`A2`)
- **Jawaban Teknis**:
  > "Ada dua alasan teknis dari mekanisme internal POX. Pertama, modul `forwarding.l2_learning` memasang aturan penerusan L2 secara **reaktif** dengan `idle_timeout=10 detik` dan `hard_timeout=30 detik`; karena perintah `dump-flows` pada **Gbr. 5** dijalankan lebih dari 30 detik sesudah `pingall` selesai, entri L2 sementara tersebut sudah otomatis dihapus oleh OVS. Sebaliknya, modul `openflow.discovery` memasang aturan **proaktif permanen** (`hard_timeout=0`, `priority=65000`, `dl_type=0x88cc`, `actions=CONTROLLER:65535`) untuk menangkap *probe* LLDP antar-switch. Kedua, rasio pencacah paket `n_packets` antara Leaf `s5` dan Spine `s1` (`756 / 570 = 1,326` pada 18 Des dan `957 / 720 = 1,329` pada 21 Des) tepat bernilai **`~1,33`** karena Leaf `s5` menerima *heartbeat* LLDP dari **4 port Spine**, sedangkan Spine `s1` menerima *heartbeat* dari **3 port Leaf** (`4 / 3 = 1,333`). Ini bukti matematis bahwa seluruh 12 tautan *fabric* aktif dipantau oleh POX."

#### Q4. *"Mengapa Packet Loss UDP `-b 50M` sangat tinggi (~44%–46%, kategori Sangat Buruk TIPHON) dan hampir sama di ketiga skenario termasuk Baseline, padahal Jitter-nya sangat kecil (0,524–0,631 ms, kategori Bagus)?"*
- **PIC Utama**: Andika Dwiki Kurnia (`A4`) | **PIC Cadangan**: Rezky Gilar Dharmawan (`A3`)
- **Jawaban Teknis**:
  > "Fenomena tersebut membuktikan bahwa *packet loss* ~45% bukan disebabkan oleh kerusakan topologi atau kegagalan STP, melainkan oleh ***single-VM PPS ceiling*** pada lingkungan emulasi VirtualBox (`4 vCPU`, `5,8 GiB RAM`) yang menjalankan 7 switch OVS, 6 host, dan POX sekaligus. Dari data kami, batas kapasitas penerusan efektif *receiver* di VM ini konsisten berada di pita **`~25–31 Mbps`**, baik saat diuji dengan TCP (`28,87–31,10 Mbps`) maupun UDP (`23,9–28,8 Mbps` diterima). Bedanya, TCP memiliki *congestion control* (CUBIC) yang menyesuaikan laju kirim sehingga minim *loss*, sedangkan `iperf3 -u -b 50M` memaksa pengiriman konstan sekitar **`4.310` datagram/detik (`50 Mbps`)** tanpa *backoff*, sehingga selisih `~22 Mbps` (`~44–46%`) terbuang seragam di *socket/interface buffer*. Sementara itu, *jitter* dihitung mengikuti RFC 3550 hanya atas datagram yang **berhasil tiba** berurutan di *receiver*; karena seluruh paket melewati 2 *hop* virtual yang stabil tanpa *routing loop*, variasi waktu kedatangannya tetap sub-milidetik (`0,524–0,631 ms`, kategori **Bagus ≤ 75 ms**)."

#### Q5. *"Mengapa pada Skenario 3 (setelah link `s5–s1` putus!) rata-rata Throughput TCP (`29,63 Mbps`) justru lebih tinggi daripada Skenario 2 saat semua link normal (`28,87 Mbps`)?"*
- **PIC Utama**: Andika Dwiki Kurnia (`A4`) | **PIC Cadangan**: Rezky Gilar Dharmawan (`A3`)
- **Jawaban Teknis**:
  > "Urutan **`S1 (31,10 Mbps) > S3 (29,63 Mbps) > S2 (28,87 Mbps)`** sangat logis secara arsitektural. Pada **Skenario 2**, meskipun link `s5–s1` utuh, aliran utama `h1 → h5` harus **berebut kapasitas antrean pada jalur *fabric* `s5–s1–s7` yang persis sama** dengan aliran latar UDP `h2 → h6` (`25 Mbps`), ditambah beban *kernel datapath* OVS dari aliran `h3 → h4` (`25 Mbps`) di `s6`. Akibatnya, rata-rata retransmisi TCP melonjak **5,5 kali lipat** (dari `1,33` ke `7,33`) yang memangkas `Cwnd` TCP. Sebaliknya, pada **Skenario 3**, pengukuran dilakukan pada fase *steady-state* pasca-*failover* tanpa gangguan trafik latar: berkat simetri topologi Leaf-Spine 4×3, jalur cadangan melalui **Spine `s2` (`s5–s2–s7`)** memiliki jumlah *hop* (`2 hop`), *bandwidth* (`100 Mbps`), dan *delay* (`2 ms`) yang **100% identik** dengan jalur `s1`, sehingga retransmisi turun kembali ke `2,00` dan *throughput* pulih **95,3%** terhadap *Baseline*."

#### Q6. *"Di Slide 4 PPTX dan contoh Tabel III template disebutkan Delay dari `ping`. Mengapa Tabel III kelompok kalian hanya menampilkan 3 metrik `iperf3` (Throughput, Packet Loss, Jitter) tanpa kolom Delay, dan mengapa Bab II.C memakai rumus Jitter RFC 3550?"*
- **PIC Utama**: Johan Tumpal Hutagaol (`A6`) | **PIC Cadangan**: Atthaya Nur Ihsan (`A5`)
- **Jawaban Teknis**:
  > "Keputusan ini kami kunci demi ketepatan metodologi alat ukur dan transparansi ilmiah. Pada template Bab II.C tertulis keterangan *'Definisikan parameter yang diukur. Contoh penulisan persamaan bernomor...'*. Dalam implementasi kami, seluruh evaluasi kuantitatif Tabel III distandarkan menggunakan satu instrumen terukur pada sisi *receiver*, yakni **`iperf3`** (TCP untuk *Throughput* Persamaan `(1)`, serta UDP `-b 50M` untuk *Packet Loss* Persamaan `(2)` dan *Interarrival Jitter* RFC 3550 Persamaan `(3)` — karena algoritma internal `iperf3` memang menghitung *jitter* memakai estimator eksponensial RFC 3550 `J = J + (|D| - J)/16`). Adapun utilitas `ping` tetap kami jalankan dan lampirkan buktinya secara lengkap (`pingall_verify.txt` `0% dropped 30/30` serta `ping -c 4` pemulihan S3 dengan RTT rata-rata `56,029 ms` pada Bab IV.A), khusus sebagai verifikasi konektivitas dan konvergensi *failover*."

#### Q7. *"Pada Skenario 3, mengapa kalian menunggu sekitar 32 detik lalu menjalankan `ip neigh flush all` sebelum mengukur QoS pasca-`link s5 s1 down`? Bagaimana dampaknya terhadap pemulihan failover?"*
- **PIC Utama**: Rezky Gilar Dharmawan (`A3`) | **PIC Cadangan**: Muhammad Aprilio Rizal Arifin (`A2`)
- **Jawaban Teknis**:
  > "Langkah tersebut memisahkan secara tegas antara fase **transisi konvergensi *control plane*** dan fase **kinerja *data plane* pasca-*failover***. Ketika `link s5 s1 down` dieksekusi, terjadi dua hal: (1) modul `openflow.discovery` membutuhkan sekitar 5–10 detik batas *link timeout* LLDP untuk memicu `openflow.spanning_tree` membuka blokir `NO_FLOOD` pada Spine cadangan `s2`, dan (2) switch OVS masih menyimpan aturan `forwarding.l2_learning` lama menuju port `s5-eth1` yang baru kedaluwarsa setelah **`hard_timeout = 30 detik`**. Menunggu `~32 detik` memastikan aturan L2 lama sudah bersih sepenuhnya. Selanjutnya, `ip neigh flush all` pada `h1` dan `h5` diikuti `h1 ping -c 4 10.0.0.5` memaksa pengiriman *ARP Request broadcast* baru melewati pohon STP `s2` yang sudah aktif, sehingga POX langsung mempelajari port `s5–s2–s7` secara bersih sebelum 6 *run* `iperf3` Skenario 3 dimulai."

---

### 5.3 Perintah CLI Packaging Bersih (`submission/TUBES_SDN_Kel2_23-GAB-02.zip`)

> [!CAUTION]
> **Jangan jalankan perintah di bawah ini sebelum**:
> 1. Placeholder `[email.ketua@student.telkomuniversity.ac.id]` pada halaman 1 [Laporan_SDN_Kel2_23-GAB-02.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Laporan_SDN_Kel2_23-GAB-02.docx) diganti dengan email asli ketua kelompok (dan opsional diekspor ke `report/Laporan_SDN_Kel2_23-GAB-02.pdf`).
> 2. File slide presentasi final (`.pptx` dan/atau `.pdf`) sudah disimpan ke dalam folder `slides/`.
>
> Skrip di bawah ini telah dilengkapi *Pre-Flight Guard* otomatis yang akan **menolak membuat ZIP** apabila placeholder email masih tertinggal atau folder `slides/` masih kosong!

#### Daftar Whitelist vs Blacklist Pengemasan (*Clean Staging Approach*)

- **DIMASUKKAN (*Whitelist* — `61` file dasar terverifikasi + file `slides/` + `.pdf` laporan jika ada)**:
  - `report/Laporan_SDN_Kel2_23-GAB-02.docx` (+ `report/Laporan_SDN_Kel2_23-GAB-02.pdf` otomatis jika tersedia)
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
  - Direktori dokumentasi internal, referensi dosen, & sistem: `docs/`, `references/`, `.agent/`, `.agents/`, `.archive/`, `.git/`, `.gitignore`, `.gitattributes`, `GEMINI.md`, `README.md`, seluruh `.gitkeep`, `.DS_Store`, `Thumbs.db`, dan file lock Office `~$*`.

#### Opsi A — Windows PowerShell 5.1 (*Syntax-Tested: `0` Parse Errors*)

Salin dan jalankan blok berikut di **Windows PowerShell 5.1**:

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

#### Opsi B — Linux / Ubuntu VM (`bash` + `zip` & `unzip`)

Jika pengemasan dijalankan dari dalam VM Ubuntu (setelah repositori disinkronkan):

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
