# Draf Analisis Hasil & Pembahasan (Bagian IV.A – IV.C)

Draf ini disusun berbasis bukti aktual dari tangkapan layar VM Ubuntu (`diagrams/`, `diagrams/qos/`), *packet capture* Wireshark (`results/raw/openflow_capture.pcapng`), 18 log mentah `iperf3` verbatim sesi **`2026-12-21`** (`results/raw/*_iperf_*.txt`), dan rekap otomatis `scripts/parse_qos.py` (`results/processed/rekap_qos.csv` & [tabel-3-qos.md](./tabel-3-qos.md)).

---

## IV.A Verifikasi Konektivitas, *Capture* OpenFlow 1.0, & *Flow Table*

1. **Konektivitas Penuh (`mininet> pingall`)**  
   Bukti pada [pingall.png](../diagrams/pingall.png) (transkrip di [pingall_verify.txt](../results/raw/pingall_verify.txt)) menunjukkan topologi **Leaf-Spine 4×3** (4 Spine `s1..s4`, 3 Leaf `s5..s7`, 12 *fabric link* `100 Mbps / 2 ms`, 6 host `h1..h6` dengan *access link* `100 Mbps / 1 ms`) mencapai konektivitas penuh **`0% dropped (30/30 received)`** setelah konvergensi **POX Spanning Tree** (`openflow.discovery --eat-early-packets`, `openflow.spanning_tree --no-flood --hold-down`, `forwarding.l2_learning`). Log Terminal 1 ([pox_stp_status.png](../diagrams/pox_stp_status.png)) mengonfirmasi seluruh 12 tautan dua arah terdeteksi melalui LLDP dan port redundan diatur otomatis untuk memutus *loop* Layer-2.
2. **Inspeksi Kanal Kontrol Southbound (`OpenFlow 1.0`, port `6633`)**  
   Perekaman **Wireshark GUI** pada antarmuka `Loopback: lo` ([openflow_capture.pcapng](../results/raw/openflow_capture.pcapng), tangkapan layar [wireshark_openflow.png](../diagrams/wireshark_openflow.png)) dengan *display filter* `openflow_v1` menangkap **2.442 dari 3.872 paket (63,1%)** berupa pesan kontrol OpenFlow 1.0 (`OFPT_PACKET_OUT`, `OFPT_PACKET_IN`) antara switch OVS dan POX Controller (`127.0.0.1:6633`).
3. **Verifikasi *Flow Table* (`ovs-ofctl -O OpenFlow10 dump-flows`)**  
   Pada tangkapan layar [dump_flows.png](../diagrams/dump_flows.png) (`2026-12-18 19:46`, terkonfirmasi ulang pada [vm_env_specs.png](../diagrams/vm_env_specs.png) `2026-12-21 09:41`), perintah `dump-flows s5` dan `dump-flows s1` menampilkan entri permanen penemuan topologi LLDP:
   - `s5` (*Leaf-1*): `priority=65000, dl_dst=01:23:20:00:00:01, dl_type=0x88cc actions=CONTROLLER:65535` (`n_packets=756` pada sesi 18 Des; `n_packets=957` pada sesi 21 Des).
   - `s1` (*Spine-1*): `priority=65000, dl_dst=01:23:20:00:00:01, dl_type=0x88cc actions=CONTROLLER:65535` (`n_packets=570` pada sesi 18 Des; `n_packets=720` pada sesi 21 Des).
   - **Catatan Teknis `hard_timeout=30s`**: Aturan penerusan L2 (`in_port`, `dl_dst`, `actions=output:...`) dari `pingall` tidak lagi tampil setelah 30 detik karena modul bawaan POX `forwarding.l2_learning` memberikan `hard_timeout=30` detik. Hal ini menjelaskan mekanisme alami saat pemulihan jalur pada Skenario 3.
4. **Verifikasi *Link Failure* & *STP Failover* (`link s5 s1 down`)**  
   Tangkapan layar [stp_failover.png](../diagrams/stp_failover.png), [stp_failover_ovs.png](../diagrams/stp_failover_ovs.png), dan [s3_link_failure_ping_recovery.png](../diagrams/qos/s3_link_failure_ping_recovery.png) (`2026-12-21 09:28`) membuktikan secara langsung bahwa setelah `link s5 s1 down`:
   - Status fisik port `1(s5-eth1)` berubah menjadi `config: PORT_DOWN` dan `state: LINK_DOWN`.
   - Port redundan `3(s5-eth3)` dan `4(s5-eth4)` berstatus `config: NO_FLOOD` sebagai pencegahan *broadcast storm* oleh `openflow.spanning_tree`.
   - Setelah konvergensi STP, pembersihan cache ARP (`ip neigh flush all`), dan pemicu ARP baru (`h1 ping -c 4 10.0.0.5`), konektivitas pulih **`0% packet loss`** melalui Spine cadangan `s2` (RTT `min/avg/max/mdev = 32,602 / 56,029 / 68,414 / 14,305 ms`).

---

## IV.B Hasil Pengukuran QoS (Tabel III & 3 Grafik 300 DPI)

Pengujian dilakukan **dalam 1 sesi VM Ubuntu terpadu (`2026-12-21 09:09–09:41`)** tanpa *crash* maupun *stall*, menggunakan **`iperf3 3.7`** untuk trafik *East-West* utama **`h1 → h5` (`10.0.0.1 → 10.0.0.5`, durasi 15 detik)** dengan **3× pengulangan per skenario** (TCP untuk *Throughput*, UDP `-b 50M` untuk *Jitter* dan *Packet Loss*). Ringkasan rata-rata otomatis dari `scripts/parse_qos.py` ([tabel-3-qos.md](./tabel-3-qos.md)):

| Skenario | Delay (ms) | Throughput (Mbps) | Packet Loss (%) | Jitter (ms) | Kategori TIPHON (Delay / Loss / Jitter) | Kategori ITU-T G.114 (Delay) |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| Skenario 1 — Baseline (Normal) | **9.574** | **31.10** | **45.845** | **0.524** | Sangat Bagus (< 150 ms) / Sangat Buruk (> 25%) / Bagus (≤ 75 ms) | Sangat Baik (≤ 150 ms) |
| Skenario 2 — Background Traffic (East-West, `25M × 2`) | **14.059** | **28.87** | **45.559** | **0.598** | Sangat Bagus (< 150 ms) / Sangat Buruk (> 25%) / Bagus (≤ 75 ms) | Sangat Baik (≤ 150 ms) |
| Skenario 3 — Link Failure (`link s5 s1 down`) | **20.520** | **29.63** | **44.032** | **0.631** | Sangat Bagus (< 150 ms) / Sangat Buruk (> 25%) / Bagus (≤ 75 ms) | Sangat Baik (≤ 150 ms) |

### Statistik Deskriptif & Rincian Per-Run (`results/raw/`)

| Metrik & Skenario | Run 1 | Run 2 | Run 3 | Mean | Median | SD | CV (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput TCP (Mbps)** — S1 Baseline | 27.90 *(0 Retr)* | 41.20 *(0 Retr)* | 24.20 *(4 Retr)* | **31.10** | 27.90 | 8.94 | 28.7% |
| **Throughput TCP (Mbps)** — S2 Background | 30.90 *(8 Retr)* | 30.20 *(3 Retr)* | 25.50 *(11 Retr)* | **28.87** | 30.20 | 2.94 | 10.2% |
| **Throughput TCP (Mbps)** — S3 Link Failure | 26.40 *(0 Retr)* | 40.60 *(4 Retr)* | 21.90 *(2 Retr)* | **29.63** | 26.40 | 9.76 | 32.9% |
| **Packet Loss UDP (%)** — S1 Baseline | 45.297 | 44.365 | 47.872 | **45.845** | 45.297 | 1.816 | 4.0% |
| **Packet Loss UDP (%)** — S2 Background | 44.344 | 42.715 | 49.619 | **45.559** | 44.344 | 3.609 | 7.9% |
| **Packet Loss UDP (%)** — S3 Link Failure | 40.009 | 44.315 | 47.772 | **44.032** | 44.315 | 3.889 | 8.8% |
| **Jitter UDP (ms)** — S1 Baseline | 0.592 | 0.477 | 0.502 | **0.524** | 0.502 | 0.060 | 11.6% |
| **Jitter UDP (ms)** — S2 Background | 0.572 | 0.709 | 0.512 | **0.598** | 0.572 | 0.101 | 16.9% |
| **Jitter UDP (ms)** — S3 Link Failure | 0.751 | 0.609 | 0.533 | **0.631** | 0.609 | 0.111 | 17.5% |
| **Delay One-Way (`ping`, ms)** — S1 Baseline | 12.223 *(RTT 24.446)* | 8.273 *(RTT 16.546)* | 8.227 *(RTT 16.454)* | **9.574** | 8.273 | 2.294 | 24.0% |
| **Delay One-Way (`ping`, ms)** — S2 Background | 13.425 *(RTT 26.849)* | 15.761 *(RTT 31.523)* | 12.992 *(RTT 25.985)* | **14.059** | 13.425 | 1.490 | 10.6% |
| **Delay One-Way (`ping`, ms)** — S3 Link Failure | 35.644 *(RTT 71.287)* | 13.200 *(RTT 26.400)* | 12.715 *(RTT 25.430)* | **20.520** | 13.200 | 13.100 | 63.8% |

- **Visualisasi Grafik 300 DPI** (`results/processed/`):
  - Delay One-Way (`ping`): [grafik_delay.png](../results/processed/grafik_delay.png) *(analisis rinci di [analisis-delay-ping.md](./analisis-delay-ping.md))*
  - Throughput TCP: [grafik_throughput.png](../results/processed/grafik_throughput.png)
  - Packet Loss UDP: [grafik_packet_loss.png](../results/processed/grafik_packet_loss.png)
  - Jitter UDP: [grafik_jitter.png](../results/processed/grafik_jitter.png)

---

## IV.C Analisis Perbandingan & Evaluasi Standar ETSI TS 101 329-5 (TIPHON)

1. **Perbandingan Kuantitatif Antarskenario**
   - **Throughput TCP**: Skenario 1 (`31.10 Mbps`) → Skenario 2 (`28.87 Mbps`, **turun 7,18%**, retransmisi TCP naik dari rata-rata **1,3** menjadi **7,3**) → Skenario 3 pasca-failover (`29.63 Mbps`, hanya **turun 4,72%** dibanding S1 atau **pulih 95,3%**, dan **naik 2,66%** dibanding S2). Urutan ini konsisten secara teoritis (**S1 > S3 > S2**).
   - **Jitter UDP**: Skenario 1 (`0.524 ms`) → Skenario 2 (`0.598 ms`, **naik 14,13%**) → Skenario 3 (`0.631 ms`, **naik 20,50%** dibanding S1 dan **naik 5,58%** dibanding S2). Kenaikan berlangsung gradual dan monotonik tanpa lonjakan ekstrem, menandakan kestabilan antrean di seluruh skenario.
   - **Packet Loss UDP**: Skenario 1 (`45.845%`) → Skenario 2 (`45.559%`, **turun 0,286 poin persentase**) → Skenario 3 (`44.032%`, **turun 1,813 poin persentase** dibanding S1). Selisih antar-skenario sangat tipis dengan koefisien variasi (*CV*) sangat rapat (**4,0%–8,8%**).
   - **Delay One-Way (`ping -c 20 -i 0.2`, `0% loss`)**: Skenario 1 (`9.574 ms`) → Skenario 2 (`14.059 ms`, **naik 46,85%** akibat *queuing* trafik latar) → Skenario 3 (`20.520 ms`, **naik 114,33%** vs S1 dan **naik 45,95%** vs S2 akibat fase transien pasca-*failover* pada R1 `35.644 ms`, sebelum kembali stabil di `12.715–13.200 ms` pada R2–R3).

2. **Pemetaan terhadap Standar ETSI TS 101 329-5 (TIPHON) & ITU-T G.114**  
   Mengacu kategori **ETSI TS 101 329-5 (TIPHON)** dan **ITU-T G.114** *(terdaftar di `docs/topology_and_references.md`)*:
   - **Delay One-Way**: Ketiga skenario (**`9.574 ms`**, **`14.059 ms`**, **`20.520 ms`**) seluruhnya berada jauh di bawah ambang `150 ms` sehingga masuk kategori **Sangat Bagus (< 150 ms)** menurut **ETSI TIPHON** dan **Sangat Baik (≤ 150 ms)** menurut **ITU-T G.114**.
   - **Jitter**: Ketiga skenario (**`0.524 ms`**, **`0.598 ms`**, **`0.631 ms`**) seluruhnya berada jauh di bawah batas `75 ms` dan masuk kategori **Bagus (≤ 75 ms)** — sangat stabil dan layak untuk layanan waktu nyata (*real-time*).
   - **Packet Loss**: Ketiga skenario (**`45.845%`**, **`45.559%`**, **`44.032%`**) berada pada kategori **Sangat Buruk (> 25%)**. Nilai *drop* tinggi namun sangat seragam ini tidak disebabkan oleh kegagalan topologi ataupun *loop* STP, melainkan akibat ketidakseimbangan antara laju kirim UDP konstan (`50 Mbps` tanpa mekanisme *congestion control*) dan batas kapasitas pemrosesan efektif VM (dijelaskan pada poin 3).

3. **Keterkaitan dengan Arsitektur Leaf-Spine 4×3, Rute Trafik Latar, & Batas Emulasi Single-VM**
   - **Efek Rute Trafik Latar Skenario 2 (`25M × 2`)**: Pada topologi Leaf-Spine 4×3 (`h1,h2@s5`, `h3,h4@s6`, `h5,h6@s7`), aliran latar **`h2 → h6` (`25 Mbps`)** benar-benar berbagi jalur fisik *fabric* **`s5–s1–s7`** bersama trafik utama `h1 → h5`, sementara **`h3 → h4` (`25 Mbps`)** merupakan trafik *intra-Leaf* lokal pada `s6` yang menambah beban pemrosesan switch lunak OVS dan penjadwalan vCPU. Kombinasi persaingan antrean dan beban vCPU ini menjelaskan kenaikan rata-rata *retransmission* TCP (`1,3` → `7,3`), penurunan throughput sebesar **7,18%**, dan kenaikan jitter sebesar **14,13%**.
   - **Ketahanan Redundansi (*Failover*) Skenario 3**: Arsitektur **Leaf-Spine 4×3** menyediakan **4 jalur Spine paralel simetris** (semuanya `2 hop`, `TCLink 100 Mbps, 2 ms`). Saat link aktif `s5–s1` diputus, POX Spanning Tree mengalihkan trafik ke Spine cadangan `s2` dengan spesifikasi identik — sehingga pasca-konvergensi, **throughput pulih 95,3% (`29.63` vs `31.10 Mbps`)** dan jitter tetap sub-milidetik (`0.631 ms`).
   - **Batas Kapasitas Pemrosesan *Single-VM VirtualBox***: Seluruh 7 switch OVS, 6 host Mininet, `TCLink` berbasis perangkat lunak, dan POX Controller dijalankan di dalam satu VM VirtualBox (`Ubuntu 20.04 LTS`, `Linux 5.15.0-139-generic`, `4 vCPU`, `5,8 GiB RAM`). Pada sesi `2026-12-21`, kapasitas efektif *packets-per-second* (PPS) emulasi tersebut bertahan stabil di kisaran **~25–31 Mbps** (terlihat konsisten baik pada TCP *receiver* `24.2–41.2 Mbps` dengan retransmisi sangat rendah maupun pada UDP *receiver* `23.9–28.8 Mbps`). Karena UDP `iperf3 -u -b 50M` mengirim ~64.700 datagram tanpa *backoff*, kelebihan ~21–25 Mbps dibuang di *socket buffer* penerima secara konsisten (~44–46% di ketiga skenario). Temuan ini sekaligus mempertegas rekomendasi bahwa untuk pengujian UDP tanpa *packet loss* buatan pada *single-VM*, target *offered load* (`-b`) atau kapasitas `TCLink` perlu disesuaikan dengan *effective PPS ceiling* mesin host.
