# Analisis Lengkap Keseluruhan — Emulasi Jaringan Leaf-Spine 4×3 Berbasis SDN POX (OpenFlow 1.0)

> **Identitas Dokumen**: Analisis komprehensif end-to-end Tugas Besar *Software Defined Network* (SDN) — **Kelompok 2 (`23-GAB-02`)**, S1 Teknik Telekomunikasi, Telkom University Jakarta.  
> **Sumber Data Terverifikasi**: Sesi pengujian terpadu **`2026-12-21 09:09–09:41`** pada VM Ubuntu 20.04 LTS (`Linux 5.15.0-139-generic`, VirtualBox `7.2.20`, `4 vCPU`, `5,8 GiB RAM`), 18 log mentah `iperf3` verbatim (`results/raw/*_iperf_*.txt`), *packet capture* Wireshark (`results/raw/openflow_capture.pcapng`), rekap otomatis `scripts/parse_qos.py` (`results/processed/rekap_qos.csv` & [tabel-3-qos.md](./tabel-3-qos.md)), 19 tangkapan layar QoS (`diagrams/qos/`), dan 9 tangkapan layar arsitektur/verifikasi (`diagrams/`).  
> **Fungsi Dokumen**: Referensi analitik mendalam bagi seluruh anggota tim dengan gaya **Hybrid** — memadukan **narasi akademik formal bergaya IEEE** (siap kutip ke Bab IV dan Bab V naskah paper 6–8 halaman) serta **tabel & poin teknis terstruktur** (untuk pendalaman materi dan presentasi). Dokumen ringkas khusus Bab IV paper tetap tersimpan terpisah di [analisis-qos-bab4.md](./analisis-qos-bab4.md).

---

## Ringkasan Eksekutif

Implementasi topologi **Leaf-Spine Data Center 4×3** (4 *Spine* `s1..s4`, 3 *Leaf* `s5..s7`, 12 tautan *full bipartite mesh* `100 Mbps / 2 ms`, dan 6 *host* `h1..h6` dengan tautan akses `100 Mbps / 1 ms`) yang dikendalikan oleh **POX SDN Controller `0.8.0 (halosaur)`** melalui protokol **OpenFlow 1.0** (`TCP port 6633`) berhasil divalidasi secara menyeluruh pada lapisan *control plane* maupun *data plane*.

| Dimensi Evaluasi | Temuan Kunci Terverifikasi | Implikasi Teknis |
| :--- | :--- | :--- |
| **Konektivitas & Anti-Loop** | `pingall` mencapai **`0% dropped (30/30 received)`** | Modul `openflow.discovery` + `openflow.spanning_tree --no-flood --hold-down` sukses memutus 6 siklus *loop* Layer-2 pada *full bipartite mesh* 12 tautan. |
| **Kanal Kontrol OpenFlow 1.0** | **`2.442 / 3.872` paket (`63,1%`)** pada `lo:6633`; entri LLDP `0x88cc` permanen (`priority=65000`) | Pemisahan *control plane* dan *data plane* berjalan aktif secara deterministik; `hard_timeout=30s` pada `l2_learning` mempercepat penyegaran rute pasca-kegagalan. |
| **Throughput TCP (`iperf3`)** | **S1 `31.10 Mbps`** → **S2 `28.87 Mbps` (`-7,18%`)** → **S3 `29.63 Mbps` (`-4,72%` / pulih `95,3%`)** | Urutan **S1 > S3 > S2** konsisten secara teoritis; retransmisi TCP meningkat **5,5×** pada S2 (`1,3` → `7,3`) akibat kompetisi jalur *fabric* `h2 → h6` dan beban OVS `h3 → h4`. |
| **Delay One-Way (`ping`)** | **S1 `9.574 ms`** → **S2 `14.059 ms` (`+46,85%`)** → **S3 `20.520 ms` (`+114,33%`; *steady-state* R2–R3 `12.715–13.200 ms`)** | Seluruh 9 *run* (`0% loss`) masuk kategori **Sangat Bagus (< 150 ms)** TIPHON & **Sangat Baik (≤ 150 ms)** ITU-T G.114; rincian penuh pada [analisis-delay-ping.md](./analisis-delay-ping.md). |
| **Jitter UDP (`-b 50M`)** | **S1 `0.524 ms`** → **S2 `0.598 ms` (`+14,13%`)** → **S3 `0.631 ms` (`+20,50%`)** | Seluruh skenario masuk kategori **Bagus (≤ 75 ms)** standar **ETSI TS 101 329-5 (TIPHON)** dengan stabilitas sub-milidetik. |
| **Packet Loss UDP (`-b 50M`)** | **S1 `45.845%`** → **S2 `45.559%`** → **S3 `44.032%`** (*CV* rapat `4,0%–8,8%`) | Seluruh skenario masuk kategori **Sangat Buruk (> 25%)** TIPHON; bukan cacat topologi, melainkan *saturation effect* antara laju kirim UDP konstan `50 Mbps` (`~4.315 pps`) dan *effective PPS ceiling* emulasi *single-VM* (`~25–31 Mbps`). |
| **Ketahanan *Failover* (S3)** | `link s5 s1 down` → port `1(s5-eth1)` `PORT_DOWN`/`LINK_DOWN`, pulih `0% loss` via `s2` (RTT rata-rata `56,029 ms`) | Redundansi 4 jalur *Spine* simetris (`2 hop`, `100 Mbps / 2 ms`) memulihkan **95,3%** kapasitas *throughput* TCP pasca-konvergensi STP. |

---

## Bagian 1 — Bedah *Control Plane*, Protokol OpenFlow 1.0, & Mekanisme STP

### 1.1 Narasi Akademik (Siap Kutip — Subbab IV.A)

Pemisahan fungsi kendali (*control plane*) dan penerusan paket (*data plane*) pada arsitektur Leaf-Spine 4×3 diverifikasi melalui empat bukti empiris saling silang: verifikasi konektivitas `pingall`, rekaman kanal *southbound* pada Wireshark, inspeksi *flow table* Open vSwitch (`ovs-ofctl -O OpenFlow10 dump-flows`), serta pengujian kegagalan tautan fisik (`link s5 s1 down`). Pada topologi *full bipartite mesh* dengan 4 switch *Spine* (`s1..s4`) dan 3 switch *Leaf* (`s5..s7`), terdapat 12 tautan *fabric* yang secara inheren membentuk banyak jalur siklik Layer-2. Tanpa mekanisme pencegahan *loop*, paket *broadcast* ARP akan memicu *broadcast storm* yang melumpuhkan seluruh switch virtual.

Untuk mengatasi hal tersebut, POX Controller `0.8.0 (halosaur)` dijalankan dengan komposisi tiga modul terintegrasi: `openflow.discovery --eat-early-packets`, `openflow.spanning_tree --no-flood --hold-down`, dan `forwarding.l2_learning`. Modul `openflow.discovery` menyuntikkan paket *Link Layer Discovery Protocol* (LLDP, *EtherType* `0x88cc`, alamat multicast `01:23:20:00:00:01`) secara periodik ke seluruh port switch untuk membangun graf topologi global secara otomatis. Selanjutnya, `openflow.spanning_tree` menghitung *minimum spanning tree* bebas *loop* dan menonaktifkan penerusan *flooding* (`config: NO_FLOOD`) pada port-port redundan. Setelah konvergensi selesai, perintah `mininet> pingall` ([pingall.png](../diagrams/pingall.png), [pingall_verify.txt](../results/raw/pingall_verify.txt)) mengonfirmasi seluruh 30 pasangan komunikasi antar-6 *host* (`h1..h6`) mencapai **`0% dropped (30/30 received)`**.

### 1.2 Bedah Teknis Bukti *Control Plane*

1. **Inspeksi *Packet Capture* Wireshark (`openflow_capture.pcapng` & `wireshark_openflow.png`)**
   - Perekaman dilakukan pada antarmuka `Loopback: lo` (kanal komunikasi lokal antara 7 *datapath* Open vSwitch `2.13.8` dan POX Controller pada `127.0.0.1:6633`).
   - Dengan *display filter* `openflow_v1`, tercatat **2.442 dari total 3.872 paket (`63,1%`)** merupakan pesan kontrol **OpenFlow 1.0** yang didominasi oleh **`OFPT_PACKET_OUT`** (injeksi *probe* LLDP dari POX ke switch serta instruksi penerusan paket awal) dan **`OFPT_PACKET_IN`** (pelaporan paket LLDP dari switch tetangga dan *table-miss* ARP/ICMP ke controller).
   - Dominasi `63,1%` lalu lintas kontrol pada antarmuka `lo` merupakan bukti autentik bahwa *data plane* OVS sepenuhnya tunduk pada instruksi terpusat POX Controller, bukan bekerja sebagai switch L2 otonom (*standalone*).

2. **Inspeksi *Flow Table* OVS (`dump-flows s5` & `dump-flows s1`)**
   - Bukti pada [dump_flows.png](../diagrams/dump_flows.png) (`2026-12-18 19:46`) yang terkonfirmasi ulang pada [vm_env_specs.png](../diagrams/vm_env_specs.png) (`2026-12-21 09:41`) menampilkan aturan permanen berprioritas tertinggi yang dipasang oleh `openflow.discovery`:
     ```text
     priority=65000, dl_dst=01:23:20:00:00:01, dl_type=0x88cc actions=CONTROLLER:65535
     ```
   - **Pembuktian Aktivitas Berkelanjutan (*Packet Counter*)**:
     | Switch | Peran | `n_packets` (18 Des) | `n_packets` (21 Des) | Makna Teknis |
     | :--- | :--- | :---: | :---: | :--- |
     | **`s5`** | *Leaf-1* (`h1, h2`) | `756` | `957` | Menerima *probe* LLDP dari 4 tautan *Spine* (`s1..s4`) secara kontinu. |
     | **`s1`** | *Spine-1* | `570` | `720` | Menerima *probe* LLDP dari 3 tautan *Leaf* (`s5..s7`) secara kontinu; rasio `756/570 = 1,33` dan `957/720 = 1,33` tepat menyamai rasio jumlah port *fabric* (`4 port / 3 port = 1,333`)! |
   - **Efek `hard_timeout=30s` pada `forwarding.l2_learning`**: Aturan penerusan L2 (`in_port`, `dl_dst`, `actions=output:...`) yang dibuat saat `pingall` atau `iperf3` tidak bersifat permanen, melainkan diberi `idle_timeout=10s` dan `hard_timeout=30s` oleh modul standar POX. Konsekuensinya, apabila `dump-flows` dieksekusi >30 detik setelah trafik berhenti, hanya aturan LLDP `0x88cc` yang tersisa. Mekanisme *timeout* ini justru menguntungkan pada Skenario 3 karena entri jalur lama menuju `s1` otomatis kedaluwarsa tanpa memerlukan skrip *flow-flush* manual yang kompleks.

3. **Mekanisme *Link Failure* & *STP Failover* (`link s5 s1 down`)**
   - Pada tangkapan layar [stp_failover.png](../diagrams/stp_failover.png), [stp_failover_ovs.png](../diagrams/stp_failover_ovs.png), dan [s3_link_failure_ping_recovery.png](../diagrams/qos/s3_link_failure_ping_recovery.png) (`2026-12-21 09:28`), pemutusan tautan aktif utama `s5–s1` memicu urutan peristiwa terverifikasi berikut:
     1. OVS menandai port fisik `1(s5-eth1)` dengan flag **`config: PORT_DOWN`** dan **`state: LINK_DOWN`**, lalu mengirim pesan `OFPT_PORT_STATUS` ke POX.
     2. Modul `openflow.discovery` mendeteksi hilangnya *heartbeat* LLDP pada tautan `s5–s1` dan memicu penghitungan ulang pohon merentang pada `openflow.spanning_tree`.
     3. Port redundan yang tidak aktif pada `s5`, yaitu **`3(s5-eth3)`** dan **`4(s5-eth4)`**, tetap dipertahankan pada status **`config: NO_FLOOD`** untuk mencegah *loop*, sementara port menuju Spine cadangan **`s2`** dibuka penuh sebagai jalur aktif baru.
     4. Setelah pembersihan entri ARP lama (`ip neigh flush all`) dan pemicu resolusi ulang (`h1 ping -c 4 10.0.0.5`), konektivitas pulih **`0% packet loss`** melalui jalur **`h1 → s5 → s2 → s7 → h5`** dengan RTT `min/avg/max/mdev = 32,602 / 56,029 / 68,414 / 14,305 ms`.

---

## Bagian 2 — Bedah Mikro Per-Skenario & Per-Run (`results/raw/`)

Pengujian QoS dijalankan pada sesi terpadu **`2026-12-21 09:09–09:41`** dengan aliran utama *East-West* **`h1 (10.0.0.1) → h5 (10.0.0.5)`** selama **15 detik** per *run* (3× pengulangan TCP dan 3× pengulangan UDP `-b 50M` per skenario; total 18 berkas log verbatim di `results/raw/`). Sesuai kaidah pengukuran `iperf3`, seluruh metrik pada Tabel III diambil dari baris **`receiver`** untuk merepresentasikan kapasitas dan kualitas aktual yang benar-benar diterima di ujung tujuan (`h5`).

### 2.1 Tabel Rekapitulasi Mikro 18 *Run* (`Sender` vs `Receiver`, `Cwnd`, `Retr`, & `PPS`)

#### A. Pengukuran TCP (`iperf3 -c 10.0.0.5 -t 15`)

| Skenario | Run | `Sender` (Mbps) | `Receiver` (Mbps) | Selisih `S−R` (Mbps) | Durasi `Receiver` (s) | Total `Retr` | `Cwnd` Awal → Akhir | Karakteristik Mikro |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **S1 — Baseline** | R1 | 33.7 | **27.9** | 5.8 | 16.12 | `0` | `246 KB → 2.61 MB` | *Ramp-up* mulus tanpa *loss* TCP; *buffer drain* +1,12 s di akhir. |
| **S1 — Baseline** | R2 | 47.2 | **41.2** | 6.0 | 15.54 | `0` | `583 KB → 2.57 MB` | Performa puncak (interval menyentuh ~79,6 Mbps); nol retransmisi. |
| **S1 — Baseline** | R3 | 26.7 | **24.2** | 2.5 | 15.26 | `4` | `212 KB → 1.17 MB` | Terjadi 4 retransmisi yang menahan pertumbuhan `Cwnd` hingga 1,17 MB. |
| **S2 — Background** | R1 | 32.0 | **30.9** | 1.1 | 15.10 | `8` | `170 KB → 376 KB` | Retransmisi berulang menjaga `Cwnd` tetap sempit (`≤ 376 KB`). |
| **S2 — Background** | R2 | 36.0 | **30.2** | 5.8 | 15.88 | `3` | `174 KB → 2.29 MB` | Kompetisi moderat; `Cwnd` sempat pulih ke 2,29 MB di paruh akhir. |
| **S2 — Background** | R3 | 27.7 | **25.5** | 2.2 | 15.22 | `11` | `109 KB → 960 KB` | Retransmisi tertinggi (`11`); interval detik 1–4 tertekan di `4,17–6,26 Mbps`. |
| **S3 — Link Failure** | R1 | 31.1 | **26.4** | 4.7 | 15.65 | `0` | `146 KB → 2.41 MB` | Jalur cadangan `s2` bersih tanpa retransmisi; pertumbuhan `Cwnd` mulus. |
| **S3 — Link Failure** | R2 | 44.0 | **40.6** | 3.4 | 15.25 | `4` | `153 KB → 1.59 MB` | Mendekati performa terbaik S1 R2 (`40,6` vs `41,2 Mbps`). |
| **S3 — Link Failure** | R3 | 25.5 | **21.9** | 3.6 | 15.67 | `2` | `86.3 KB → 1.37 MB` | Variasi penjadwalan CPU host; retransmisi tetap sangat rendah (`2`). |

#### B. Pengukuran UDP (`iperf3 -c 10.0.0.5 -u -b 50M -t 15`)

| Skenario | Run | `Sender` (Mbps) | `Receiver` (Mbps) | `PPS` Min / Avg / Max | `Lost / Total` Datagram | Packet Loss (%) | Jitter (ms) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **S1 — Baseline** | R1 | 50.0 | 26.4 | `4.255 / 4.316,1 / 4.382` | `29.325 / 64.739` | **45.297%** | **0.592** |
| **S1 — Baseline** | R2 | 50.0 | 26.8 | `4.253 / 4.316,1 / 4.381` | `28.722 / 64.740` | **44.365%** | **0.477** |
| **S1 — Baseline** | R3 | 49.9 | 25.1 | `4.212 / 4.305,8 / 4.383` | `30.918 / 64.585` | **47.872%** | **0.502** |
| **S2 — Background** | R1 | 50.0 | 26.9 | `4.233 / 4.314,4 / 4.400` | `28.697 / 64.715` | **44.344%** | **0.572** |
| **S2 — Background** | R2 | 49.9 | 26.8 | `4.112 / 4.315,5 / 4.510` | `27.650 / 64.732` | **42.715%** | **0.709** |
| **S2 — Background** | R3 | 50.0 | 23.9 | `4.036 / 4.315,5 / 4.630` | `32.118 / 64.729` | **49.619%** | **0.512** |
| **S3 — Link Failure** | R1 | 49.7 | 28.8 | `4.113 / 4.313,2 / 4.518` | `25.881 / 64.688` | **40.009%** | **0.751** |
| **S3 — Link Failure** | R2 | 49.9 | 26.8 | `4.219 / 4.313,6 / 4.475` | `28.670 / 64.696` | **44.315%** | **0.609** |
| **S3 — Link Failure** | R3 | 50.0 | 25.4 | `4.220 / 4.316,1 / 4.409` | `30.928 / 64.741` | **47.772%** | **0.533** |

#### C. Pengukuran Delay (`LC_ALL=C ping -c 20 -i 0.2 -W 1 10.0.0.5`, Sesi `2026-12-26`)

| Skenario | Run | Paket Diterima | `RTT min / avg / max / mdev` (ms) | **One-Way Delay (`RTT_avg / 2`)** | Karakteristik Mikro |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **S1 — Baseline** | R1 | 20/20 (0%) | `14.083 / 24.446 / 54.905 / 9.213` | **12.223 ms** | Variasi CPU awal ringan; jauh di bawah 150 ms. |
| **S1 — Baseline** | R2 | 20/20 (0%) | `14.306 / 16.546 / 20.196 / 1.417` | **8.273 ms** | Sangat rapat di atas *propagation floor* `TCLink` (6 ms searah). |
| **S1 — Baseline** | R3 | 20/20 (0%) | `14.060 / 16.454 / 18.782 / 1.065` | **8.227 ms** | Paling stabil (`mdev 1,065 ms`); identik dengan R2. |
| **S2 — Background** | R1 | 20/20 (0%) | `13.229 / 26.849 / 102.875 / 18.775` | **13.425 ms** | *Queuing delay* akibat trafik latar UDP `25M × 2`. |
| **S2 — Background** | R2 | 20/20 (0%) | `14.806 / 31.523 / 177.304 / 36.679` | **15.761 ms** | *Spike* antrean pada `seq=4 (87 ms)` & `seq=9 (177 ms)`. |
| **S2 — Background** | R3 | 20/20 (0%) | `14.328 / 25.985 / 91.407 / 17.336` | **12.992 ms** | Konsisten dengan R1 (`mdev 17,336 ms`). |
| **S3 — Link Failure** | R1 | 20/20 (0%) | `25.156 / 71.287 / 216.216 / 50.170` | **35.644 ms** | Transien pasca-*failover* (`seq=9: 216 ms`, `seq=14: 184 ms`). |
| **S3 — Link Failure** | R2 | 20/20 (0%) | `23.621 / 26.400 / 30.233 / 1.775` | **13.200 ms** | *Steady-state* sangat stabil pada Spine cadangan `s2`. |
| **S3 — Link Failure** | R3 | 20/20 (0%) | `22.927 / 25.430 / 29.721 / 1.656` | **12.715 ms** | *Steady-state* stabil & konsisten dengan R2. |

### 2.2 Statistik Deskriptif Agregat (`Mean`, `Median`, `SD`, `CV`)

| Metrik | Skenario | Mean | Median | SD (Sampel) | CV (%) | Rata-Rata `Retr` TCP |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Throughput TCP (Mbps)** | S1 — Baseline | **31.10** | 27.90 | 8.94 | 28.7% | 1.33 |
| **Throughput TCP (Mbps)** | S2 — Background | **28.87** | 30.20 | 2.94 | 10.2% | **7.33** |
| **Throughput TCP (Mbps)** | S3 — Link Failure | **29.63** | 26.40 | 9.76 | 32.9% | 2.00 |
| **Packet Loss UDP (%)** | S1 — Baseline | **45.845** | 45.297 | 1.816 | 4.0% | — |
| **Packet Loss UDP (%)** | S2 — Background | **45.559** | 44.344 | 3.609 | 7.9% | — |
| **Packet Loss UDP (%)** | S3 — Link Failure | **44.032** | 44.315 | 3.889 | 8.8% | — |
| **Jitter UDP (ms)** | S1 — Baseline | **0.524** | 0.502 | 0.060 | 11.6% | — |
| **Jitter UDP (ms)** | S2 — Background | **0.598** | 0.572 | 0.101 | 16.9% | — |
| **Jitter UDP (ms)** | S3 — Link Failure | **0.631** | 0.609 | 0.111 | 17.5% | — |
| **Delay One-Way (`ping`, ms)** | S1 — Baseline | **9.574** | 8.273 | 2.294 | 24.0% | — |
| **Delay One-Way (`ping`, ms)** | S2 — Background | **14.059** | 13.425 | 1.490 | 10.6% | — |
| **Delay One-Way (`ping`, ms)** | S3 — Link Failure | **20.520** | 13.200 | 13.100 | 63.8% | — |

### 2.3 Bedah Dinamika Per-Skenario

1. **Skenario 1 — *Baseline* (Kondisi Normal, Jalur `h1 → s5 → s1 → s7 → h5`)**
   - **Perilaku TCP**: Pada R1 dan R2, TCP tidak mengalami satu pun retransmisi (`0 Retr`), memungkinkan *congestion window* (`Cwnd`) berkembang bebas dari `246–583 KB` hingga melampaui **`2,57–2,61 MB`**. Perbedaan antara *bitrate* `sender` (`33,7` / `47,2 Mbps`) dan `receiver` (`27,9` / `41,2 Mbps`) sebesar `5,8–6,0 Mbps` disertai durasi penerimaan `15,54–16,12 detik` menunjukkan adanya *in-flight buffering* di tumpukan antrean virtual `TCLink` yang baru selesai dikuras (*drained*) 0,5–1,1 detik setelah *sender* berhenti pada detik ke-15.
   - **Perilaku UDP**: *Sender* memancarkan datagram secara sangat stabil pada rata-rata **`4.306–4.316 pps`** (~64.700 datagram / 15 s, ukuran datagram standar `iperf3` ~1.448 byte). Namun, ujung penerima hanya mampu memproses efektif **`25,1–26,8 Mbps`**, sehingga `~44,4%–47,9%` datagram terbuang dengan variasi sangat rapat (*CV* `4,0%`). Jitter berada pada titik terendah (`0,524 ms`, *SD* `0,060 ms`).

2. **Skenario 2 — *Background Traffic* (`h2 → h6` & `h3 → h4` @ UDP `25M -t 20`)**
   - **Pemetaan Rute Latar terhadap Topologi**:
     - Aliran **`h2 → h6` (`25 Mbps`)** berasal dari *Leaf-1* (`s5`) menuju *Leaf-3* (`s7`), sehingga **berbagi jalur fisik *fabric* yang persis sama (`s5–s1–s7`)** dengan trafik utama `h1 → h5`.
     - Aliran **`h3 → h4` (`25 Mbps`)** merupakan trafik *intra-Leaf* pada *Leaf-2* (`s6`), yang tidak memakai tautan `s5–s1–s7` secara fisik, tetapi tetap membebani *kernel datapath* Open vSwitch dan penjadwalan `4 vCPU` VM secara bersamaan.
   - **Perilaku TCP**: Efek kongesti dan persaingan antrean terlihat paling eksplisit pada lonjakan retransmisi TCP dari rata-rata **`1,33` (S1)** menjadi **`7,33` (S2)** — meningkat **5,5×**. Pada R1 (`8 Retr`), `Cwnd` tertahan di `376 KB`, sedangkan pada R3 (`11 Retr`), *throughput* sempat jatuh ke `4,17–6,26 Mbps` pada 4 detik pertama sebelum pulih bertahap. Menariknya, *CV* *throughput* S2 justru paling rendah (`10,2%`) karena adanya beban latar konstan `50 Mbps` membatasi puncak *burst* (tidak ada lonjakan hingga `41 Mbps` seperti pada S1 R2 maupun S3 R2).
   - **Perilaku UDP**: Fluktuasi *pacing* `PPS` melebar (rentang `4.036–4.630 pps` pada R3 dibanding `4.212–4.383 pps` pada S1), yang berkorelasi langsung dengan kenaikan rata-rata jitter sebesar **`+14,13%`** (`0,524` → `0,598 ms`).

3. **Skenario 3 — *Link Failure* (`link s5 s1 down`, Pasca-*Failover* via Spine `s2`)**
   - **Perilaku TCP**: Setelah STP menyelesaikan konvergensi ke jalur cadangan **`h1 → s5 → s2 → s7 → h5`**, karakteristik TCP kembali menyerupai kondisi *Baseline*: retransmisi turun **72,7%** dibanding S2 (`7,33` → `2,00`), `Cwnd` kembali mampu tumbuh di atas `1,37–2,41 MB`, dan R2 mencapai **`40,6 Mbps`** (hampir identik dengan S1 R2 `41,2 Mbps`). Rata-rata *throughput* **`29,63 Mbps`** memulihkan **95,3%** kapasitas *Baseline*.
   - **Perilaku UDP**: *Packet loss* rata-rata **`44,032%`** sedikit lebih rendah dari S1 (`-1,813 pp`) terutama karena R1 mencatat penerimaan tertinggi (`28,8 Mbps`, *loss* `40,009%`). Sementara itu, jitter rata-rata naik moderat menjadi **`0,631 ms`** (`+20,50%` vs S1), tetap jauh di dalam batas sub-milidetik.

---

## Bagian 3 — Komparasi Antarskenario, Standar ETSI TIPHON, & Perbandingan Paper Referensi

### 3.1 Narasi Akademik Komparasi & Evaluasi TIPHON (Siap Kutip — Subbab IV.C)

Perbandingan kuantitatif antar-skenario pada [tabel-3-qos.md](./tabel-3-qos.md) memperlihatkan pola kinerja yang konsisten dengan prinsip teoretis arsitektur *Leaf-Spine*. Pada metrik **Throughput TCP**, skenario *Baseline* mencatat nilai tertinggi (**`31,10 Mbps`**), diikuti oleh skenario *Link Failure* pasca-*failover* (**`29,63 Mbps`**, turun `4,72%` atau pulih **`95,3%`** terhadap *Baseline*), dan terendah pada skenario *Background Traffic* (**`28,87 Mbps`**, turun `7,18%` terhadap *Baseline* dan `2,59%` di bawah S3). Penurunan paling signifikan pada Skenario 2 dikonfirmasi oleh lonjakan retransmisi TCP sebesar **5,5×** (`1,33` → `7,33`) akibat kompetisi antrean pada tautan *fabric* `s5–s1–s7` oleh aliran `h2 → h6` serta beban pemrosesan *kernel* OVS dari aliran `h3 → h4`. Sebaliknya, pemulihan *throughput* hingga `95,3%` pada Skenario 3 membuktikan keunggulan simetri arsitektur **Leaf-Spine 4×3**: keempat switch *Spine* memiliki jarak *hop* identik (`2 hop` antar-*Leaf*) dan kapasitas tautan seragam (`100 Mbps, 2 ms`), sehingga pengalihan jalur dari `s1` ke `s2` oleh POX Spanning Tree tidak menimbulkan *bottleneck* struktural.

Pada metrik **Jitter UDP**, terjadi kenaikan gradual yang monotonik dari **`0,524 ms`** (S1) menjadi **`0,598 ms`** (S2, **`+14,13%`**) dan **`0,631 ms`** (S3, **`+20,50%`** vs S1; **`+5,58%`** vs S2). Berdasarkan standar **ETSI TS 101 329-5 (TIPHON)**, seluruh nilai jitter di ketiga skenario berada jauh di bawah ambang `75 ms` sehingga seluruhnya masuk kategori **Bagus (≤ 75 ms)**. Kestabilan sub-milidetik ini menegaskan tidak adanya *routing loop* maupun osilasi *control plane* selama pengujian.

Pada metrik **Packet Loss UDP**, ketiga skenario menghasilkan tingkat kehilangan paket yang tinggi namun sangat seragam: **`45,845%`** (S1), **`45,559%`** (S2, `-0,286 pp`), dan **`44,032%`** (S3, `-1,813 pp`), dengan koefisien variasi (*CV*) sangat rapat antara **`4,0%` hingga `8,8%`**. Mengacu standar **ETSI TS 101 329-5 (TIPHON)**, nilai tersebut berada pada kategori **Sangat Buruk (> 25%)**. Fenomena *packet loss* yang hampir identik bahkan pada kondisi *Baseline* tanpa gangguan membuktikan secara empiris bahwa kehilangan paket tersebut bukan bersumber dari desain topologi maupun kegagalan POX STP, melainkan berasal dari saturasi kapasitas penerusan *packets-per-second* (PPS) emulasi *single-VM* ketika dibebani aliran UDP laju tetap `50 Mbps` (`~4.315 pps`) tanpa mekanisme *congestion control*.

### 3.2 Matriks Komparasi Antarskenario & Pemetaan Standar ETSI TS 101 329-5 (TIPHON)

| Metrik QoS | S1 (*Baseline*) | S2 (*Bg Traffic*) | S3 (*Link Failure*) | Delta S2 vs S1 | Delta S3 vs S1 | Delta S3 vs S2 | Ambang & Kategori ETSI TIPHON |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Throughput TCP** | **31.10 Mbps** | **28.87 Mbps** | **29.63 Mbps** | **`-7,18%`** | **`-4,72%`** *(95,3% pulih)* | **`+2,66%`** | *Relatif terhadap kapasitas efektif VM (~25–31 Mbps)* |
| **Delay One-Way (`ping`)** | **9.574 ms** | **14.059 ms** | **20.520 ms** | **`+46,85%`** | **`+114,33%`** *(median S3: `13.200 ms`)* | **`+45,95%`** | **Sangat Bagus (`< 150 ms`)** TIPHON & **Sangat Baik (`≤ 150 ms`)** ITU-T G.114 |
| **Jitter UDP** | **0.524 ms** | **0.598 ms** | **0.631 ms** | **`+14,13%`** | **`+20,50%`** | **`+5,58%`** | **Bagus (`≤ 75 ms`)** di seluruh skenario *(0–75 ms = Bagus; 75–125 = Sedang; 125–225 = Buruk; >225 = Sangat Buruk)* |
| **Packet Loss UDP** | **45.845%** | **45.559%** | **44.032%** | **`-0,286 pp`** | **`-1,813 pp`** | **`-1,527 pp`** | **Sangat Buruk (`> 25%`)** di seluruh skenario *(0–3% = Sangat Bagus; 3–15% = Bagus; 15–25% = Sedang; >25% = Sangat Buruk)* |
| **Retransmisi TCP (avg)** | `1,33` | `7,33` | `2,00` | **`+450%` (5,5×)** | `+50%` | **`-72,7%`** | Indikator empiris kongesti jalur *fabric* `s5–s1–s7` pada S2 |

> **Visualisasi 300 DPI Terkait**: [grafik_delay.png](../results/processed/grafik_delay.png), [grafik_throughput.png](../results/processed/grafik_throughput.png), [grafik_packet_loss.png](../results/processed/grafik_packet_loss.png), dan [grafik_jitter.png](../results/processed/grafik_jitter.png). *(Bedah mendalam khusus Delay tersedia di [analisis-delay-ping.md](./analisis-delay-ping.md)).*

### 3.3 Perbandingan terhadap Paper Referensi (*M. Sultan et al., 2020*, `arXiv:2009.08492`)

Sesuai prinsip *non-1:1 differentiation*, penelitian kelompok ini tidak menyalin paper referensi secara mentah, melainkan mengadaptasi fondasi arsitektur Leaf-Spine + POX dan mengalihkan fokus evaluasi dari *ML-based latency forecasting* menuju **evaluasi empiris QoS multi-metrik, ketahanan *failover* STP, dan observabilitas protokol OpenFlow 1.0**.

| Aspek Pembanding | Paper Referensi (*M. Sultan et al., 2020*, `arXiv:2009.08492` / IEEE Cloud 2020) | Implementasi Kelompok 2 (`23-GAB-02`) | Kontribusi / Nilai Tambah Kelompok |
| :--- | :--- | :--- | :--- |
| **Arsitektur Topologi** | Leaf-Spine pada Mininet + OvS; terdapat inkonsistensi internal: *Fig. 1* menggambar 2 Leaf × 5 Spine, sedangkan *Sec. III.A* menyebut 5 Spine × 3 Leaf (`switch0..switch4` pada *Fig. 3*). | **Baku & konsisten**: **4 Spine (`s1..s4`) × 3 Leaf (`s5..s7`) = 7 switch, 12 *full bipartite mesh* link** (`TCLink 100 Mbps, 2 ms`) + **6 host (`h1..h6`, `100 Mbps, 1 ms`)**. | Menghilangkan ambiguitas topologi, menyertakan klarifikasi eksplisit di Tabel I & Bab III.A, serta membakukan parameter `TCLink` yang tidak dirinci di paper asli. |
| **Arsitektur *Control Plane*** | POX Controller + *pipeline* Apache Kafka + Keras v2.3.0 / TensorFlow v2.1 (1-D CNN + 2-layer stacked LSTM) sebagai *Knowledge Plane*. | **POX `0.8.0` (OpenFlow 1.0, port `6633`) deterministik murni**: `openflow.discovery --eat-early-packets`, `openflow.spanning_tree --no-flood --hold-down`, `forwarding.l2_learning`. | Bebas *overhead* komputasi Kafka/TensorFlow; fokus penuh pada mekanisme anti-loop STP, observabilitas OpenFlow 1.0, dan *reproducibility* di VM standar. |
| **Fokus & Metrik Evaluasi** | **1 metrik prediktif**: prediksi *hourly latency* link Spine selama 120 jam (mikrodetik) menggunakan LSTM untuk memutuskan penghapusan node rendah latensi (`switch0` & `switch4` < 6 μs, *Sec. IV*). | **3 metrik QoS empiris terukur** (`iperf3` TCP **Throughput**, UDP **Packet Loss**, UDP **Jitter**, 3× *run*/skenario) + standar **ETSI TS 101 329-5 (TIPHON)** + inspeksi **Wireshark OpenFlow 1.0** (`2.442/3.872` paket) & `dump-flows`. | Mengisi celah evaluasi empiris *data plane* & *control plane* yang belum diukur pada paper asli (paper asli hanya melakukan *transfer file* besar tanpa pelaporan Throughput, Jitter, maupun Packet Loss). |
| **Skenario Pengujian** | Trafik generik (*transfer large files*) tanpa skenario kongesti terkontrol maupun simulasi kegagalan tautan fisik. | **3 Skenario *East-West* terstruktur**: (1) *Baseline*, (2) *Background Traffic* (`h2 → h6` & `h3 → h4` @ `25M`), (3) *Link Failure* (`link s5 s1 down`) + verifikasi *failover* & QoS pasca-pemulihan. | Membuktikan secara kuantitatif ketahanan redundansi Leaf-Spine (**95,3% pemulihan *throughput***) dan dampak kongesti lintas-*Leaf* (**5,5× retransmisi TCP**). |

---

## Bagian 4 — Evaluasi Validitas Eksperimen, Keterbatasan, & Draf Bab V (Kesimpulan)

### 4.1 Evaluasi Validitas Eksperimen (*Single-VM VirtualBox PPS Ceiling*)

Salah satu temuan metodologis paling berharga dari eksperimen ini adalah pembuktian kuantitatif **batas kapasitas emulasi *single-VM*** pada VirtualBox `7.2.20` (`4 vCPU`, `5,8 GiB RAM`, Ubuntu 20.04 LTS):

1. **Bukti Konvergensi Batas Efektif `~25–31 Mbps`**:
   - Meskipun seluruh tautan `TCLink` dikonfigurasi `bw=100 Mbps`, kapasitas penerusan aktual baik pada mode **TCP *receiver*** (`21,9–41,2 Mbps`, rata-rata lintas skenario `28,87–31,10 Mbps`) maupun **UDP *receiver*** (`23,9–28,8 Mbps`, rata-rata lintas skenario `~26,3 Mbps`) secara konsisten bertemu pada pita **`~25–31 Mbps`**.
   - **Mengapa TCP dan UDP bereaksi berbeda terhadap batas yang sama?**
     - **TCP (*elastic traffic*)** memiliki algoritma *congestion control* (CUBIC) yang secara otomatis menyesuaikan *sending rate* mengikuti kapasitas pemrosesan *kernel* OVS dan *buffer* `TCLink` — sehingga tetap berjalan mulus dengan retransmisi sangat rendah (`0–4` pada S1/S3).
     - **UDP `-b 50M` (*inelastic CBR traffic*)** memaksa *sender* mengirim `~4.315 pps` (`50 Mbps`) tanpa mekanisme *backoff*. Ketika laju *arrival* (`50 Mbps`) melampaui laju pemrosesan efektif emulasi (`~26–29 Mbps`), selisih `~21–24 Mbps` (`~44%–46%`) secara deterministik terbuang di *receive socket buffer* / antrean *interface* virtual.
2. **Validitas Internal Tinggi (Bebas Anomali Lintas-Sesi)**:
   - Seluruh 18 pengukuran diambil dalam **satu sesi VM kontinu (`2026-12-21 09:09–09:41`)** tanpa Wireshark GUI berjalan bersamaan selama *benchmark* `iperf3`, tanpa *stall* 40+ detik, dan tanpa *background process* menggantung. Hal ini menjamin perbandingan relatif antar-skenario (`S1 vs S2 vs S3`) **valid secara internal** (*fair apple-to-apple comparison*).

### 4.2 Keterbatasan Penelitian & Saran Pengembangan

| Keterbatasan Aktual | Dampak pada Hasil | Saran Pengembangan Lanjutan |
| :--- | :--- | :--- |
| **Emulasi *Single-VM* (`4 vCPU`, *software* `TCLink` + 7 OVS)** | *Effective PPS ceiling* berada di `~25–31 Mbps`, memicu *packet loss* UDP `~44–46%` saat diuji dengan `-b 50M`. | Menyesuaikan *offered load* UDP (`-b 10M`–`20M`) atau menskalakan `bw` `TCLink` (misal `10–20 Mbps`) saat memakai *single-VM*, atau memigrasikan emulasi ke *bare-metal* Linux / *multi-VM* dengan OVS-DPDK. |
| **POX STP Memblokir Jalur Redundan (*Active-Standby*)** | Hanya 1 dari 4 *Spine* aktif per jalur *Leaf-to-Leaf*; 3 *Spine* lainnya berstatus `NO_FLOOD` sebagai cadangan (*failover* murni, belum *load-sharing* aktif). | Mengimplementasikan *Equal-Cost Multi-Path* (ECMP) berbasis **OpenFlow 1.3 Group Table (`SELECT`)** menggunakan controller Ryu/ONOS agar keempat *Spine* dapat membagi beban secara paralel. |
| **Belum Ada Isolasi *Queue* QoS (*Best-Effort* Murni)** | Pada Skenario 2, trafik *background* UDP `h2 → h6` langsung menekan *throughput* TCP `h1 → h5` (`-7,18%`) dan menaikkan retransmisi **5,5×**. | Menerapkan *Hierarchical Token Bucket* (OVS HTB Queue) atau *OpenFlow 1.3 Meter Table* untuk memisahkan kelas trafik prioritas (*real-time*/kritis) dari trafik *background* *best-effort*. |
| **Pengujian S3 pada Fase *Steady-State* Pasca-Konvergensi** | Mengukur kualitas jangka panjang setelah *failover* selesai, belum mencatat durasi milidetik *convergence time* secara otomatis saat transisi tautan putus. | Menambahkan perekaman *ping* berinterval rapat (`-i 0.1`) secara sinkron saat eksekusi `link s5 s1 down` untuk mengukur *exact failover convergence time* (ms). |

---

### 4.3 Draf Bab V — Kesimpulan & Saran (Siap Salin ke Template Laporan IEEE)

> **Catatan Penggunaan**: Teks di bawah ini telah disesuaikan dengan gaya bahasa akademik formal Bahasa Indonesia untuk **Bagian V (Kesimpulan)** pada template laporan Tugas Besar SDN (`references/template laporan/Template Laporan Tugas Besar SDN GANJIL 2627.docx`).

#### V. KESIMPULAN

Penelitian ini telah berhasil merancang, mengimplementasikan, dan mengevaluasi kinerja jaringan pusat data berbasis arsitektur **Leaf-Spine 4×3** (4 *Spine* `s1..s4`, 3 *Leaf* `s5..s7`, 12 tautan *full bipartite mesh* `100 Mbps / 2 ms`, dan 6 *host* `h1..h6`) yang dikendalikan secara terpusat oleh **POX SDN Controller `0.8.0`** melalui protokol **OpenFlow 1.0** pada lingkungan emulasi Mininet dan Open vSwitch `2.13.8`. Berdasarkan hasil verifikasi *control plane* serta pengujian empiris QoS pada tiga skenario trafik *East-West* (`h1 → h5`), diperoleh kesimpulan utama sebagai berikut:

1. **Verifikasi *Control Plane* & Pencegahan *Loop***: Integrasi modul POX `openflow.discovery`, `openflow.spanning_tree --no-flood --hold-down`, dan `forwarding.l2_learning` berhasil menghilangkan potensi *broadcast storm* pada topologi *full bipartite mesh* dan mencapai konektivitas penuh **`0% dropped (30/30 received)`** pada uji `pingall`. Inspeksi Wireshark pada antarmuka `lo` (`port 6633`) mengonfirmasi **`2.442` dari `3.872` paket (`63,1%`)** merupakan pesan kontrol OpenFlow 1.0, selaras dengan keberadaan aturan permanen LLDP `0x88cc` (`priority=65000`) pada *flow table* switch `s5` dan `s1`.
2. **Dampak *Background Traffic* (Skenario 2)**: Penambahan dua aliran latar UDP `25 Mbps` (`h2 → h6` yang berbagi tautan *fabric* `s5–s1–s7` dan `h3 → h4` *intra-Leaf* pada `s6`) menurunkan rata-rata *throughput* TCP sebesar **`7,18%`** (dari **`31,10 Mbps`** menjadi **`28,87 Mbps`**), meningkatkan rata-rata retransmisi TCP sebesar **5,5×** (dari `1,33` menjadi `7,33`), serta menaikkan *jitter* UDP sebesar **`14,13%`** (dari **`0,524 ms`** menjadi **`0,598 ms`**).
3. **Ketahanan *Link Failure* & *Failover* (Skenario 3)**: Pemutusan tautan aktif utama `s5–s1` (`link s5 s1 down`) ditangani secara otomatis oleh POX Spanning Tree dengan mengalihkan trafik ke *Spine* cadangan `s2` hingga konektivitas pulih `0% packet loss` (RTT rata-rata `56,029 ms`). Pasca-konvergensi, *throughput* TCP pulih sebesar **`95,3%`** terhadap kondisi *Baseline* (**`29,63 Mbps`**, hanya turun `4,72%`) dengan *jitter* tetap sub-milidetik (**`0,631 ms`**), membuktikan efektivitas redundansi simetris arsitektur Leaf-Spine 4×3.
4. **Evaluasi Standar ETSI TS 101 329-5 (TIPHON), ITU-T G.114, & Batas Emulasi *Single-VM***: Seluruh skenario mencatat *One-Way Delay* berbasis `ping` (`0% loss` pada 9 pengulangan) pada kategori **Sangat Bagus (< 150 ms)** TIPHON dan **Sangat Baik (≤ 150 ms)** ITU-T G.114 (**`9,574 ms`** S1, **`14,059 ms`** S2, dan **`20,520 ms`** S3 dengan *steady-state* R2–R3 `12,715–13,200 ms`), serta nilai *jitter* pada kategori **Bagus (≤ 75 ms)** (`0,524–0,631 ms`). Sebaliknya, *packet loss* UDP berada pada kategori **Sangat Buruk (> 25%)** secara seragam (`44,032%–45,845%`, *CV* `4,0%–8,8%`). Keseragaman *drop* ini teridentifikasi bukan akibat kegagalan topologi SDN, melainkan akibat *offered load* UDP konstan `50 Mbps` (`~4.315 pps`) yang melampaui *effective PPS ceiling* emulasi *single-VM* VirtualBox (`4 vCPU`, `5,8 GiB RAM`) pada kisaran `~25–31 Mbps`.

Sebagai **saran pengembangan** untuk penelitian selanjutnya, implementasi dapat ditingkatkan melalui: (a) migrasi ke **OpenFlow 1.3** (Ryu/ONOS) dengan mekanisme *ECMP Group Table* agar keempat switch *Spine* dapat membagi beban secara paralel (*active-active*), (b) penerapan antrean QoS (OVS HTB / *Meter Table*) untuk mengisolasi trafik prioritas dari kongesti latar, serta (c) penyesuaian laju uji UDP (`-b`) terhadap kapasitas PPS host atau penggunaan lingkungan emulasi *bare-metal* Linux guna meminimalkan *packet loss* artifisial akibat virtualisasi.
