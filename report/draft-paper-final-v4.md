# Implementasi dan Evaluasi QoS Jaringan SDN Leaf-Spine 4×3 Menggunakan Mininet dan POX Controller

Gerald Habibie Tanod (101072300099), Muhammad Aprilio Rizal Arifin (101072300040), Rezky Gilar Dharmawan (101072300145),
Andika Dwiki Kurnia (101072300051), Atthaya Nur Ihsan (101072300043), Johan Tumpal Hutagaol (101072300053)
Kelompok 2 — Kelas 23-GAB-02
Program Studi S1 Teknik Telekomunikasi, Telkom University Jakarta
[email.ketua@student.telkomuniversity.ac.id]

***Abstrak***—Di pusat data modern, trafik *East-West* antar-server terus bertambah sehingga jaringannya perlu berlatensi rendah dan mudah dikelola dari satu titik kendali melalui *Software Defined Network* (SDN). Kebutuhan itu dijawab dengan merancang topologi *Leaf-Spine* 4×3 yang diadaptasi dari studi Sultan et al. (2020), lalu mengevaluasi *Quality of Service* (QoS) di atasnya. Empat switch *Spine* dan tiga switch *Leaf* di dalamnya saling terhubung lewat 12 tautan *full bipartite mesh*, dengan enam host di sisi akses. Seluruhnya diemulasikan di Mininet dan dikendalikan POX Controller berbasis OpenFlow 1.0. Untuk mencegah perulangan bingkai Layer-2, cukup modul *Spanning Tree Protocol* (STP) bawaan POX yang diaktifkan, tanpa beban tambahan *machine learning*. Tiap skenario diuji tiga kali dengan ping dan iperf3, yaitu pada kondisi normal, di bawah trafik latar paralel *East-West* 25 Mbps ganda, dan sesudah tautan s5 ke s1 diputus. Pada uji ping (0% *loss*), *one-way delay* tercatat 9,574 ms, 14,059 ms, dan 20,520 ms (Sangat Bagus, < 150 ms menurut TIPHON dan Sangat Baik, ≤ 150 ms menurut ITU-T G.114). Pada kondisi normal, rata-rata *throughput* *Transmission Control Protocol* (TCP) mencapai 31,10 Mbps, lalu turun ke 28,87 Mbps ketika trafik latar ikut mengalir. Ketika tautan diputus, *throughput* tetap bertahan pada 29,63 Mbps atau pulih 95,3% melalui *Spine* cadangan s2. Pada uji *User Datagram Protocol* (UDP) berlaju 50 Mbps, *jitter* tercatat 0,524 ms, 0,598 ms, dan 0,631 ms (Bagus, ≤ 75 ms). Sebaliknya, *packet loss* tercatat 45,845%, 45,559%, dan 44,032% (Sangat Buruk, > 25%) menurut standar *Telecommunications and Internet Protocol Harmonization Over Networks* (TIPHON). Temuan tersebut menunjukkan bahwa jalur cadangan STP pada POX OpenFlow 1.0 memulihkan kapasitas *steady-state* pasca-jeda konvergensi 30 detik dan pembaruan ARP, sedangkan kapasitas efektif satu mesin virtual membatasi pengiriman UDP tanpa kendali kongesti.

***Kata kunci***—Software Defined Network, Leaf-Spine, Mininet, POX Controller, Quality of Service

## I. Pendahuluan

Komputasi awan dan aplikasi terdistribusi telah mengubah arah arus data di pusat data: yang kini dominan adalah pola *East-West*, yaitu komunikasi langsung antar-server di dalam rak maupun lintas klaster, menggantikan pola *North-South*. Masalahnya, jaringan tradisional masih menyatukan fungsi *control plane* dan *data plane* di dalam setiap switch. Akibatnya, perubahan kebijakan perutean harus dikerjakan satu per satu pada tiap perangkat. Pendekatan *Software Defined Network* (SDN) menjawab kendala itu dengan memisahkan kedua bidang tersebut dan menempatkan logika jaringan pada *controller* terpusat berbasis OpenFlow [1]. Untuk melayani trafik *East-West*, topologi *Leaf-Spine* banyak dipilih karena setiap jalur antar-switch *Leaf* melewati jarak seragam dua *hop* dengan jalur cadangan paralel [2].

Meskipun topologi *Leaf-Spine* menyediakan redundansi jalur yang tinggi, pola sambungan *full bipartite mesh* akan otomatis membentuk jalur melingkar (*loop*) pada Layer-2. Tanpa mekanisme pencegah perulangan yang tepat, paket siaran (*broadcast*) akan terus berputar di jalur itu hingga jaringan emulasi lumpuh. Di sisi lain, penelitian *baseline* oleh Sultan et al. [2] lebih memusatkan perhatian pada integrasi Apache Kafka dan model *deep learning* untuk memprediksi latensi. Karena berorientasi pada prediksi, studi itu belum menyajikan hasil ukur langsung saat jaringan dibebani trafik latar atau tautannya terganggu, baik untuk *delay* dan *throughput* maupun untuk *jitter* dan *packet loss*.

Berangkat dari celah tersebut, penelitian ini merancang dan menguji perilaku *control plane* POX OpenFlow 1.0 dengan *Spanning Tree Protocol* (STP) bawaan pada topologi *Leaf-Spine* 4×3 di Mininet. Evaluasi kinerja difokuskan pada empat parameter *Quality of Service* (QoS) yang diukur langsung memakai ping dan iperf3. Keempatnya meliputi *one-way delay* berbasis ping, *throughput* *Transmission Control Protocol* (TCP), serta *jitter* dan *packet loss* pada *User Datagram Protocol* (UDP). Seluruh pengukuran dijalankan pada tiga skenario *East-West* yang meliputi kondisi normal, trafik latar paralel, dan pemutusan tautan *Spine* (link s5 s1 down). Perilaku *control plane* juga diverifikasi secara terpisah: konektivitas diperiksa dengan pingall, sementara isi *flow table* OpenFlow 1.0 dibaca memakai ovs-ofctl dan paket *southbound* direkam melalui Wireshark.

Rancangan kelompok ini berbeda dari studi *baseline* [2] dalam empat hal. Yang pertama menyangkut *control plane*, yaitu penerapan POX OpenFlow 1.0 deterministik dengan modul openflow.discovery, openflow.spanning_tree, serta forwarding.l2_learning agar jaringan bebas *loop* tanpa beban tambahan *pipeline* Kafka dan TensorFlow LSTM. Kinerjanya lalu dinilai dengan empat metrik QoS empiris dari ping serta iperf3 TCP dan UDP, masing-masing dengan tiga pengulangan per skenario, terhadap standar ETSI TS 101 329-5 (TIPHON) [3] dan ITU-T G.114 [15], sedangkan tangkapan paket kontrol OpenFlow 1.0 pada Wireshark menjadi bukti pendukungnya. Pengujian *East-West* juga disusun terstruktur dalam tiga skenario, yakni kondisi normal, tekanan trafik latar paralel 25 Mbps ganda, serta pemulihan konektivitas sesudah tautan s5 ke s1 diputus. Adapun topologinya dibakukan pada empat *Spine* dan tiga *Leaf* (tujuh switch dan 12 tautan) dengan parameter TCLink yang seragam serta enam host (h1 sampai h6).

Susunan naskah ini dibagi ke dalam lima bagian utama. Bagian II menguraikan landasan teori mengenai SDN, OpenFlow, Mininet, POX, parameter QoS, dan penelitian terkait. Bagian III memaparkan perancangan topologi, spesifikasi lingkungan pengujian, serta rincian skenario eksperimen. Bagian IV menyajikan hasil verifikasi konektivitas, pengukuran QoS, dan analisis perbandingan terhadap standar TIPHON, ITU-T G.114, maupun studi rujukan. Kesimpulan utama beserta saran pengembangan lanjutan dirangkum pada Bagian V.

## II. Tinjauan Pustaka

### A. Software Defined Network dan OpenFlow

Dalam arsitektur *Software Defined Network* (SDN), perangkat lunak yang memutuskan perutean (*control plane*) dipisahkan dari elemen perangkat keras atau virtual yang meneruskan paket (*data plane*) [1]. Melalui pemisahan ini, switch jaringan berfungsi sebagai perangkat penerusan yang dapat diprogram lewat antarmuka *southbound*, sementara seluruh logika jaringan dipusatkan pada *controller*. Karena semua keputusan berasal dari satu *controller*, topologi lebih mudah dipantau secara menyeluruh dan aturan di setiap switch tetap konsisten. Bagi eksperimen laboratorium, keuntungan lainnya adalah skenario uji yang mudah diulang.

Protokol OpenFlow berperan sebagai antarmuka *southbound* standar yang mengatur isi *flow table* di dalam tiap switch [1]. Setiap entri di dalam tabel tersebut memuat syarat pencocokan (*match*), prioritas, pencacah paket, masa kedaluwarsa (*timeout*), dan aksi penerusan (*action*). Apabila ada paket datang yang belum memiliki aturan cocok, switch meneruskannya ke *controller* dalam pesan OFPT_PACKET_IN. Selanjutnya, *controller* merespons dengan mengirim OFPT_PACKET_OUT atau memasang aturan baru menggunakan OFPT_FLOW_MOD. Pada sistem operasi Linux, fungsi *data plane* tersebut dijalankan oleh Open vSwitch (OVS) yang menyediakan *kernel datapath* berkinerja tinggi [4]. Isi tabel *flow* pada OVS dapat diperiksa langsung dengan utilitas ovs-ofctl [5].

### B. Mininet dan POX Controller

Mininet adalah emulator jaringan berbasis *container* Linux yang menjalankan switch virtual, tautan berbatas *bandwidth* dan *delay* (TCLink), serta beberapa host terisolasi pada satu mesin virtual [6]. Karena setiap host memiliki *network namespace* tersendiri, perkakas seperti ping dan iperf3 dapat dipakai layaknya pada perangkat fisik. Kinerja agregat seluruh node tetap dibatasi oleh ketersediaan CPU dan memori mesin virtual.

Untuk mengendalikan jaringan tersebut, dipakai POX, yakni *controller* SDN sumber terbuka berbasis Python yang mendukung OpenFlow 1.0 [7]. Karena topologi *Leaf-Spine* memiliki jalur melingkar (*loop*), penelitian ini mengaktifkan tiga modul bawaan POX secara bersamaan:
1. openflow.discovery --eat-early-packets, yang menyebarkan bingkai *Link Layer Discovery Protocol* (LLDP) bertipe 0x88cc untuk memetakan sambungan antar-switch secara berkala.
2. openflow.spanning_tree --no-flood --hold-down, modul penghitung pohon rentang bebas *loop*. Port redundan diberi status NO_FLOOD olehnya sehingga siaran ARP tidak memicu *broadcast storm*.
3. forwarding.l2_learning, untuk mempelajari pasangan alamat MAC dan port masuk secara reaktif. Setiap aturan yang dipasangnya memakai hard_timeout=30 detik, sehingga trafik dapat beralih ke *Spine* cadangan begitu aturan lama kedaluwarsa.

### C. Parameter QoS

Studi ini mengevaluasi empat parameter *Quality of Service* (QoS), yaitu *one-way delay* berbasis ping serta *throughput* TCP, *packet loss* UDP, dan *jitter* UDP yang diukur langsung oleh iperf3 di sisi penerima. Parameter *throughput* menyatakan laju data yang benar-benar diterima dan dihitung dengan persamaan (1).

[[EQ:1|Throughput = D / t]]

Pada persamaan (1), *D* adalah total data yang berhasil diterima (bit atau megabit) dan *t* adalah lama pengamatan (detik). Persamaan (2) merumuskan *packet loss*, yaitu persentase datagram UDP yang hilang karena antrean penuh atau gangguan tautan.

[[EQ:2|Packet loss = (Pk − Pt) / Pk × 100%]]

Nilai *Pk* adalah jumlah datagram dikirim, *Pt* adalah jumlah datagram diterima, dan *Pk* − *Pt* menunjukkan cacah datagram hilang yang dilaporkan iperf3. Selanjutnya, *jitter* mengukur variasi waktu tunda kedatangan antar-datagram UDP pada sisi penerima iperf3 mengikuti algoritma *interarrival jitter* RFC 3550 [8] sesuai persamaan (3).

[[EQ:3|J = J + (|D(i−1, i)| − J) / 16]]

Variabel *J* menyatakan estimasi *jitter* berjalan, sedangkan *D*(*i*−1, *i*) adalah selisih waktu transit relatif antara dua datagram UDP berurutan.

Untuk parameter *delay*, karena lintasan lintas-*Leaf* pada topologi *Leaf-Spine* 4×3 bersifat simetris, *one-way delay* diturunkan dari rata-rata *Round-Trip Time* (RTT) ping melalui hubungan Delay = RTT_avg / 2, dengan *delay* propagasi dasar dua *hop* TCLink bernilai deterministik 12 ms RTT (6 ms searah). Metodologi pengukuran mengacu pada ETSI TS 101 329-5 [3] dan seri ETSI TR 101 329, serta ITU-T G.114 [15] khusus *one-way delay*. Kategori TIPHON *delay* adalah Sangat Bagus (< 150 ms), Bagus (150–300 ms), Sedang (300–450 ms), dan Buruk (> 450 ms), sedangkan ambang ITU-T G.114 adalah Sangat Baik (≤ 150 ms), Dapat Diterima (≤ 400 ms), dan Tidak Dapat Diterima (> 400 ms). Kategori *jitter* TIPHON adalah Sangat Bagus (0 ms), Bagus (≤ 75 ms), Sedang (≤ 125 ms), Buruk (≤ 225 ms), dan Sangat Buruk (> 225 ms). Kategori *packet loss* adalah Sangat Bagus (0%), Bagus (≤ 3%), Sedang (≤ 15%), Buruk (≤ 25%), dan Sangat Buruk (> 25%).

### D. Penelitian Terkait

Segmen jaringan pusat data *Leaf-Spine* pada studi Sultan et al. [2] dibangun di Mininet dengan Open vSwitch dan POX. Sistem tersebut menggabungkan Apache Kafka dan model *deep learning* (1D-CNN serta *stacked* LSTM dua lapis pada Keras dan TensorFlow) untuk memprediksi latensi per jam selama 120 jam. Dari hasil prediksi itu, peneliti mengidentifikasi switch0 dan switch4 yang memiliki latensi prediksi di bawah 6 mikrosekon sebagai kandidat penghapusan node secara terprogram. Naskah asli [2] mengandung ketidakkonsistenan internal antara Fig. 1 (lima *Spine* dan dua *Leaf* beserta switch publik s0) dan teks Section III.A (lima *Spine* dan tiga *Leaf*). Tabel empiris *throughput*, *jitter*, dan *packet loss* juga belum tersedia di dalamnya, begitu pula pembahasan pencegahan *loop* dengan STP pada *full bipartite mesh*.

Jayawardena et al. [9] membandingkan performa POX (OpenFlow 1.0) dan Ryu pada lima topologi bertingkat di Mininet. Cakupan topologinya membentang dari Topo A (satu switch dan dua host) sampai Topo E (tujuh switch dan delapan host). Pengujian memakai iperf dan ping dengan ukuran paket 128, 192, serta 256 byte. Rata-rata *throughput* tertinggi dicapai oleh Ryu pada Topo A sebesar 70,00 Mbps (dibandingkan POX 55,75 Mbps). Pada Topo E, POX justru mengungguli Ryu sebesar 55,03 Mbps berbanding 37,21 Mbps. Perbandingan antar-controller itu cukup rinci, tetapi *packet loss* belum dievaluasi. Kelima topologinya juga belum mencakup *full bipartite mesh* yang memerlukan STP, dan skenario kegagalan tautan tidak diuji.

Pendekatan pembelajaran mesin untuk rekayasa trafik diuji oleh İpek, Cicioğlu, dan Çalhan [10] pada topologi WAN NSFNET (14 switch) di Mininet. Eksperimennya memadukan *controller* Floodlight, iperf3, ping, NFStream, dan FFmpeg untuk perutean aliran video. Klasifikasi Logistic Regression (nilai F1 sebesar 0,964) memilih rute lima *hop* yang berhasil menekan RTT rata-rata dari 2.063,14 ms menjadi 354,05 ms. *Throughput* juga meningkat dari 2.135,90 bps menjadi 6.313,50 bps. Mutu video ikut naik dengan PSNR dari 21,45 dB ke 37,27 dB dan SSIM dari 0,927 ke 0,997. Studi tersebut berfokus pada jaringan WAN dan transmisi video, bukan trafik *East-West* pada topologi *Leaf-Spine* maupun karakter *jitter* UDP pada POX OpenFlow 1.0.

Rekayasa trafik prioritas *multi-tenant* pada jaringan *edge cloud* dikaji oleh Shahriar et al. [11] di Mininet dengan OpenDaylight dan *meter tables* (*drop meters*). Pengujian memakai tiga aliran (f1, f2, dan f3) pada tautan bersama 10 Mbps selama 25 detik. Hasilnya memperlihatkan bahwa *drop meter* dinamis mampu menjaga target aliran prioritas (f1 sebesar 6 Mbps dan f2 sebesar 4 Mbps) secara proporsional sembari mempertahankan batas minimum 1 Mbps bagi trafik non-prioritas. Namun, laporan tersebut belum mencantumkan *jitter*, *packet loss*, maupun uji pemutusan tautan.

Hui et al. [12] juga membandingkan Ryu, OpenDaylight, dan Floodlight pada tiga topologi Mininet yang memuat 27 host (Single 1 switch, Linear 9 switch, dan Tree 13 switch) memakai ping serta iperf3. Pada topologi Tree, Ryu memperoleh *throughput* TCP 55,8 Mbps, UDP 39 Mbps, *jitter* 0,005 ms, dan PDR 100%. Di sisi lain, studi *sleep mode* pada topologi Fat-Tree k=4 (20 switch dan 16 host) memakai ONOS 2.5.1 belum melaporkan *jitter* serta *packet loss* [13]. Perbandingan lima topologi Ryu pada [14] juga masih menyisakan perbedaan jumlah switch dan host antara uraian teks dan gambarnya.

Dari kelima rujukan itu terlihat bahwa POX OpenFlow 1.0 ber-STP anti-loop pada topologi *Leaf-Spine* 4×3 masih jarang dievaluasi secara utuh. Untuk mengisi celah tersebut, penelitian ini memadukan uji empiris empat metrik QoS (ping dan iperf3) berbasis ETSI TS 101 329-5 (TIPHON) dan ITU-T G.114 dengan validasi Wireshark. Evaluasi juga mencakup tiga skenario *East-West*, termasuk *failover* tautan s5 ke s1.

## III. Perancangan dan Metodologi

### A. Sumber dan Rancangan Topologi

Rancangan topologi jaringan ini diadaptasi dari arsitektur *Leaf-Spine Data Center* pada studi *baseline* [2]. Dalam naskah [2], gambar arsitektur (Fig. 1) hanya melukiskan dua *Leaf* (s1 dan s2 pada Fig. 1) bersama lima *Spine*, sedangkan uraian pada Section III.A menyebutkan lima *Spine* dan tiga *Leaf*. Pada Section IV, penulis [2] menganalisis pengurangan dua switch *Spine* berlatensi rendah (switch0 dan switch4, di bawah 6 mikrosekon) yang tidak mengganggu kesehatan jaringan secara keseluruhan. Mengacu pada kedua bagian tersebut, kelompok ini mengadopsi tiga *Leaf* dari Section III.A, mempertahankan switch0 sebagai s1, dan hanya menyederhanakan switch4 guna menjaga susunan simetris empat *Spine* serta tiga *Leaf* (tujuh switch). Pola *Leaf-Spine* dipilih karena sesuai bagi trafik *East-West* antar-server dengan jarak seragam dua *hop* dan jalur cadangan paralel, seperti perbandingan topologi asli dan rancangan kelompok pada Gbr. 1 serta Gbr. 2.

[[IMG:gbr1_asli|diagrams/gbr1_asli.png|Gbr. 1. Topologi asli Leaf-Spine. Sumber: [2].]]

[[IMG:gbr2_rancangan|diagrams/gbr2_rancangan.png|Gbr. 2. Rancangan topologi SDN Leaf-Spine 4×3 kelompok.]]

Dari adaptasi itu diperoleh empat *Spine* (s1 sampai s4) dan tiga *Leaf* (s5 sampai s7) yang tersusun simetris. Ketujuh switch OpenFlow 1.0 tersebut dihubungkan oleh 12 tautan *full bipartite mesh*, sedangkan enam *end-host* (h1 sampai h6) ditempatkan dua per *Leaf* di dalam subnet 10.0.0.0/24. Jumlah tujuh switch sudah memenuhi syarat minimal lima switch di luar host dan tetap memudahkan pemeriksaan tabel *flow* serta pemulihan *Spanning Tree Protocol* (STP). Di Mininet, semua tautan *fabric* dibakukan dengan TCLink berkapasitas 100 Mbps dan *delay* 2 ms, sementara tautan *access* memakai 100 Mbps dan 1 ms. Agar identifikasi port tidak berubah selama pengujian, setiap switch diberi *Datapath ID* (DPID) eksplisit dari 0000000000000001 hingga 0000000000000007. Pemetaan node secara lengkap dirangkum pada Tabel I.

**Tabel I. Pemetaan Node Topologi Asli ke Mininet**

| Node pada topologi asli | Switch/host Mininet | Keterangan |
| :--- | :--- | :--- |
| Spine Switch 1 (switch0) | s1 | *Spine-1* (DPID ..0001), *Root Bridge* STP |
| Spine Switch 2 (switch1) | s2 | *Spine-2* (DPID ..0002), jalur *failover* S3 |
| Spine Switch 3 (switch2) | s3 | *Spine-3* (DPID ..0003), *full-mesh* s5..s7 |
| Spine Switch 4 (switch3) | s4 | *Spine-4* (DPID ..0004), *full-mesh* s5..s7 |
| Spine Switch 5 (switch4) | Disederhanakan | Selaras *spine removal* (< 6 mikrosekon) Sec. IV [2] |
| Leaf Node 1 (s1, Fig. 1) | s5 | *Leaf-1* (DPID ..0005), akses h1, h2 |
| Leaf Node 2 (s2, Fig. 1) | s6 | *Leaf-2* (DPID ..0006), akses h3, h4 |
| Leaf Node 3 (Sec. III.A) | s7 | *Leaf-3* (DPID ..0007), akses h5, h6 |
| Tambahan | h1, h2 | 10.0.0.1-2/24 pada s5 (klien utama & latar) |
| Tambahan | h3, h4 | 10.0.0.3-4/24 pada s6 (latar *intra-Leaf*) |
| Tambahan | h5, h6 | 10.0.0.5-6/24 pada s7 (server utama & latar) |

### B. Lingkungan Pengujian

Seluruh emulasi dijalankan di dalam satu mesin virtual Linux pada VirtualBox yang memuat Mininet [6], Open vSwitch (OVS) [5], serta POX SDN Controller [7] berbasis OpenFlow 1.0 pada port TCP 6633. Penyusunan konfigurasi dan dokumentasi dikerjakan pada komputer host Windows, sedangkan eksekusi simulasi dijalankan terpadu di VM Ubuntu 20.04 LTS. Rincian spesifikasi perangkat lunak dan alokasi mesin virtual yang diverifikasi langsung melalui terminal VM dicantumkan pada Tabel II.

**Tabel II. Spesifikasi Lingkungan Pengujian**

| Komponen | Spesifikasi |
| :--- | :--- |
| Sistem operasi / VM | Ubuntu 20.04 LTS (Linux 5.15.0-139-generic, x86_64) pada VirtualBox 7.2.20 (4 vCPU, 5,8 GiB / 6 GiB RAM) |
| Mininet | Mininet 2.3.1b4 |
| Open vSwitch | Open vSwitch 2.13.8-0ubuntu1.4 (Protokol OpenFlow 1.0) |
| Controller | POX SDN Controller 0.8.0 (halosaur) (Python 3.9, TCP port 6633), modul openflow.discovery --eat-early-packets, openflow.spanning_tree --no-flood --hold-down, dan forwarding.l2_learning |
| Alat ukur | iputils-ping (3:20190709-3ubuntu1), iperf3 3.7 (cJSON 1.5.2), Wireshark 3.2.3-1 (GUI), dan tshark 3.2.3-1 (CLI) |

Pada lingkungan tersebut, modul openflow.discovery mendeteksi tautan antar-switch melalui *Link Layer Discovery Protocol* (LLDP), sementara openflow.spanning_tree memblokir port redundan agar *full bipartite mesh* terhindar dari *broadcast storm*. Pendekatan deterministik ini sengaja meniadakan *pipeline* Kafka dan TensorFlow LSTM dari [2]. Akibatnya, pengujian dapat dipusatkan pada perilaku protokol OpenFlow 1.0, dan beban komputasinya tetap ringan bagi mesin virtual standar.

### C. Skenario Pengujian

Pengujian diarahkan pada pola trafik *East-West* lintas *Leaf*. Host h5, h6, dan h4 diaktifkan sebagai server iperf3 -s -D. Host h1 bertindak sebagai klien utama menuju h5 (10.0.0.1 ke 10.0.0.5), sedangkan h2 dan h3 membangkitkan trafik latar. Pemeriksaan konektivitas penuh memakai pingall, sedangkan pemulihan jalur sesudah tautan diputus pada Skenario 3 diverifikasi terlebih dahulu dengan ping -c 4.

Setiap skenario diulang sebanyak tiga kali untuk menjaga konsistensi statistik. Pengukuran *one-way delay* dilakukan menggunakan perintah LC_ALL=C ping -c 20 -i 0.2 -W 1 10.0.0.5 (20 paket ICMP per pengulangan; Delay = RTT_avg / 2). Pengukuran *throughput* dijalankan selama 15 detik melalui perintah iperf3 -c 10.0.0.5 -t 15 (TCP), sedangkan *packet loss* dan *jitter* diukur melalui iperf3 -c 10.0.0.5 -u -b 50M -t 15 (UDP). Seluruh angka evaluasi iperf3 diambil dari baris ringkasan receiver pada tiga skenario berikut:

1. **Skenario 1 (Kondisi Normal / Baseline)**: hanya aliran uji h1 ke h5 yang aktif, melintasi jalur s5-s1-s7 tanpa trafik lain di jaringan.
2. **Skenario 2 (Beban Trafik Latar Paralel)**: aliran h1 ke h5 berjalan bersamaan dengan dua aliran trafik latar UDP paralel. Kedua aliran latar tersebut adalah h2 ke h6 pada jalur s5-s1-s7 serta h3 ke h4 secara *intra-Leaf* di s6. Masing-masing memakai parameter -u -b 25M -t 20 (50 Mbps agregat) agar beban latar melingkupi durasi uji utama. Pembatasan itu menjaga agar paket kontrol LLDP milik POX tidak gugur melewati batas waktu lima detik.
3. **Skenario 3 (Pemutusan Tautan Spine)**: tautan aktif diputus melalui perintah link s5 s1 down. Pengujian lalu menunggu sekitar 32 detik hingga aturan l2_learning (hard_timeout=30 detik) kedaluwarsa dan pohon STP selesai konvergen. Sesudah itu, tabel ARP pada h1 dan h5 dibersihkan memakai perintah ip neigh flush all, lalu konektivitas dipicu kembali melalui h1 ping -c 4 10.0.0.5. Setelah balasan ping kembali normal, tiga pengulangan ping, TCP, dan UDP dijalankan melewati *Spine* cadangan s2.

## IV. Hasil dan Pembahasan

### A. Pengujian Konektivitas dan Flow Table

Integrasi *control plane* POX dengan *data plane* OVS diperiksa melalui empat bukti empiris yang saling melengkapi. Bukti pertama terlihat pada Gbr. 3: setelah tujuh switch, 12 tautan, dan enam host selesai diinisialisasi, perintah pingall menghasilkan 0% dropped (30/30 received). Artinya, setiap host dapat menjangkau host lain, dan STP berhasil mencegah perulangan bingkai Layer-2.

[[IMG:gbr3_pingall|diagrams/pingall.png|Gbr. 3. Inisialisasi topologi Leaf-Spine 4×3 dan hasil pingall (0% dropped, 30/30 received).]]

Kedua, perekaman kanal *southbound* pada antarmuka Loopback lo (port 6633) menggunakan Wireshark pada Gbr. 4 dengan filter openflow_v1 menangkap 2.442 dari 3.872 paket (63,1%). Paket tersebut didominasi oleh pesan OFPT_PACKET_OUT dan OFPT_PACKET_IN. Proporsi paket kontrol itu mengonfirmasi bahwa seluruh switch OVS telah terhubung dan dikendalikan secara terpusat oleh POX.

[[IMG:gbr4_wireshark|diagrams/wireshark_openflow.png|Gbr. 4. Rekaman OpenFlow 1.0 pada lo (filter openflow_v1: 2.442/3.872 paket atau 63,1%).]]

Ketiga, tabel *flow* switch s5 dan s1 dibaca dengan perintah ovs-ofctl -O OpenFlow10 dump-flows (Gbr. 5), dan keduanya memuat entri permanen LLDP priority=65000, dl_dst=01:23:20:00:00:01, dl_type=0x88cc, actions=CONTROLLER:65535. Pada sesi 18 Desember 2026, entri itu mencatat n_packets=756 di s5 dan 570 di s1, sedangkan angka pada sesi 21 Desember 2026 lebih tinggi, yaitu 957 di s5 dan 720 di s1. Perbandingan cacah paket sekitar 1,33 tersebut cocok dengan rasio jumlah port *fabric* aktif, yakni empat port pada switch *Leaf* berbanding tiga port pada switch *Spine*. Adapun aturan penerusan L2 bekas pingall tidak lagi terlihat pada Gbr. 5 karena sudah melewati hard_timeout=30 detik bawaan modul forwarding.l2_learning.

[[IMG:gbr5_dump_flows|diagrams/dump_flows.png|Gbr. 5. Flow table OpenFlow 1.0 pada s5 (Leaf-1) dan s1 (Spine-1) berisi entri permanen LLDP 0x88cc.]]

Keempat, bukti *failover* Skenario 3 ditampilkan pada Gbr. 6a dan 6b. Pada Gbr. 6a (21 Desember 2026), pemutusan s5–s1 dan ip neigh flush all diikuti ping -c 4 10.0.0.5 mencatat 0% loss dan RTT rata-rata 56,029 ms (32,602/56,029/68,414/14,305 ms). RTT tersebut melampaui *delay* propagasi TCLink (12 ms) akibat beban OFPT_PACKET_IN/OFPT_FLOW_MOD POX pada tiga switch pasca-pembersihan ARP. Pada Gbr. 6b, ovs-ofctl -O OpenFlow10 show s5 menunjukkan port 1(s5-eth1) berstatus PORT_DOWN/LINK_DOWN dan port 3–4 berstatus NO_FLOOD, sehingga arus berpindah lewat *Spine* s2 pasca-konvergensi STP (tabel s2 hanya menyisakan LLDP setelah hard_timeout=30 detik).

[[IMG:gbr6a_stp_failover|diagrams/gbr6a_s3_recovery.png|Gbr. 6a. Pemutusan tautan s5-s1, pembersihan ARP, dan pemulihan ping -c 4 pada sesi 21 Desember 2026.]]

[[IMG:gbr6b_stp_failover_ovs|diagrams/stp_failover_ovs.png|Gbr. 6b. Status port s5-eth1 (PORT_DOWN/LINK_DOWN), s5-eth3/4 (NO_FLOOD), dan entri LLDP pada s2.]]

### B. Hasil Pengukuran QoS

Seluruh 18 sesi pengukuran iperf3 dijalankan berturut-turut pada 21 Desember 2026 dalam satu sesi mesin virtual, dan dilengkapi 9 sesi pengukuran ping (3 pengulangan × 20 paket ICMP per skenario, seluruhnya 0% *packet loss*) pada 26 Desember 2026. Nilai rata-rata keempat parameter QoS disajikan pada Tabel III, sedangkan sebaran grafiknya ditampilkan pada Gbr. 7, Gbr. 8, Gbr. 9, dan Gbr. 10.

**Tabel III. Rata-Rata Hasil Pengukuran QoS**

| Skenario | Delay (ms) | Tput (Mbps) | Loss (%) | Jitter (ms) | Kategori TIPHON |
| :--- | :---: | :---: | :---: | :---: | :--- |
| S1: Baseline | 9,574 | 31,10 | 45,845 | 0,524 | SBg / SBr / Bg |
| S2: Background | 14,059 | 28,87 | 45,559 | 0,598 | SBg / SBr / Bg |
| S3: Link Failure | 20,520 | 29,63 | 44,032 | 0,631 | SBg / SBr / Bg |

*Catatan: Delay adalah one-way delay (RTT_avg / 2). Urutan TIPHON (Delay / Loss / Jitter): SBg = Sangat Bagus (< 150 ms; ITU-T G.114 Sangat Baik ≤ 150 ms), SBr = Sangat Buruk (> 25%), Bg = Bagus (≤ 75 ms).*

Tidak ada *outlier* yang dipangkas, sehingga variasi emulasi pada setiap pengulangan terlihat apa adanya. *Throughput* TCP Skenario 1 bervariasi cukup lebar, yakni 27,90, 41,20, dan 24,20 Mbps pada pengulangan pertama sampai ketiga (retransmisi 0, 0, dan 4). Uji UDP pada skenario itu menghasilkan *packet loss* 45,297%, 44,365%, dan 47,872% dengan *jitter* 0,592, 0,477, dan 0,502 ms, sedangkan *one-way delay* ping tercatat 12,223, 8,273, dan 8,227 ms (RTT rata-rata 24,446, 16,546, dan 16,454 ms). Untuk Skenario 2, hasil TCP tercatat 30,90, 30,20, dan 25,50 Mbps (retransmisi 8, 3, dan 11), *packet loss* UDP 44,344%, 42,715%, dan 49,619%, *jitter* 0,572, 0,709, dan 0,512 ms, serta *delay* ping 13,425, 15,761, dan 12,992 ms (RTT 26,849, 31,523, dan 25,985 ms). Adapun Skenario 3 mencatat TCP 26,40, 40,60, dan 21,90 Mbps (retransmisi 0, 4, dan 2), *packet loss* 40,009%, 44,315%, dan 47,772%, *jitter* 0,751, 0,609, dan 0,533 ms, serta *delay* ping 35,644, 13,200, dan 12,715 ms (RTT 71,287, 26,400, dan 25,430 ms).

[[IMG:gbr7_throughput|results/processed/grafik_throughput.png|Gbr. 7. Rata-rata throughput TCP (h1 ke h5) beserta simpangan baku (±1 SD).]]

[[IMG:gbr8_packet_loss|results/processed/grafik_packet_loss.png|Gbr. 8. Rata-rata packet loss UDP (-b 50M) beserta simpangan baku (±1 SD).]]

[[IMG:gbr9_jitter|results/processed/grafik_jitter.png|Gbr. 9. Rata-rata jitter UDP (-b 50M) beserta simpangan baku (±1 SD).]]

[[IMG:gbr10_delay|results/processed/grafik_delay.png|Gbr. 10. Rata-rata one-way delay berbasis ping (h1 ke h5) beserta simpangan baku (±1 SD).]]

### C. Analisis

Berdasarkan Tabel III dan Gbr. 7, rata-rata *throughput* TCP tertinggi dicatat Skenario 1 (31,10 Mbps), diikuti Skenario 3 (29,63 Mbps), dan Skenario 2 (28,87 Mbps). Beban latar 25 Mbps ganda pada Skenario 2 menurunkan rata-rata *throughput* 7,18% sekaligus menaikkan retransmisi TCP dari 1,33 menjadi 7,33 (5,5 kali lipat). Simpangan baku Skenario 1 (8,94 Mbps) dan Skenario 3 (9,76 Mbps) cukup lebar akibat fluktuasi vCPU, sampai-sampai median Skenario 2 (30,20 Mbps) tampak paling tinggi. Karena itu, bukti kongesti yang paling konsisten justru terlihat pada lonjakan retransmisi TCP. Penurunan *throughput* itu dipicu oleh dua aliran latar: h2 ke h6 di *fabric*, yang berbagi jalur s5-s1-s7 dengan h1 ke h5, serta h3 ke h4 secara *intra-Leaf* di s6 yang ikut membebani CPU VM bersama. Skenario 3 memperlihatkan pola berbeda karena *throughput* *steady-state*-nya hanya turun 4,72% (pulih 95,3%) dan masih 2,66% di atas Skenario 2, berkat jalur cadangan lewat *Spine* s2 yang juga dua *hop* dan simetris (100 Mbps, 2 ms).

*Jitter* UDP pada Gbr. 9 meningkat sedikit demi sedikit, dari 0,524 ms pada S1 menjadi 0,598 ms pada S2 (+14,13%) dan 0,631 ms pada S3 (+20,50% vs S1 dan +5,58% vs S2). Menurut klasifikasi TIPHON (batas Bagus ≤ 75 ms untuk *buffer* suara/VoIP) [3], seluruhnya masuk kategori Bagus. Namun, layanan waktu nyata tetap terhambat karena *packet loss* UDP pada Gbr. 8 tergolong Sangat Buruk (> 25%) [3]: S1 45,845%, S2 45,559% (-0,286 poin persentase), dan S3 44,032% (-1,813 vs S1; -1,527 vs S2).

Pada metrik *one-way delay* berbasis ping (Gbr. 10), seluruh 9 pengulangan mencatat 0% *packet loss* dengan peningkatan bertahap dari 9,574 ms pada S1 menjadi 14,059 ms pada S2 (+46,85%) dan 20,520 ms pada S3 (+114,33% vs S1; +45,95% vs S2). Pada S1, pengulangan *steady-state* kedua dan ketiga (8,273 dan 8,227 ms) mendekati batas propagasi deterministik TCLink (6,000 ms searah). Pada S2, antrean bersama trafik latar UDP 25 Mbps ganda memicu lonjakan RTT sesaat hingga 91,4–177,3 ms namun tetap konsisten antar-pengulangan (SD 1,490 ms, CV 10,6%). Pada S3, simpangan baku yang lebar (SD 13,100 ms) disebabkan oleh fase transien pasca-*failover* pada pengulangan pertama (35,644 ms, RTT maks 216,216 ms), sedangkan pada pengulangan kedua dan ketiga latensi kembali stabil di 13,200 dan 12,715 ms (median 13,200 ms, sedikit lebih rendah dari median S2 sebesar 13,425 ms). Ketiga skenario seluruhnya berada jauh di bawah ambang 150 ms sehingga masuk kategori Sangat Bagus menurut ETSI TIPHON [3] dan Sangat Baik menurut ITU-T G.114 [15].

Keseragaman *packet loss* (CV 4,0%–8,8%) dipicu batas pemrosesan satu VM VirtualBox (4 vCPU, 5,8 GiB RAM) yang menjalankan tujuh OVS, enam host, dan POX bersamaan. Laju terima TCP (21,90–41,20 Mbps) dan UDP (23,90–28,80 Mbps) sama-sama tertahan di 25–31 Mbps. TCP beradaptasi secara dinamis, sedangkan UDP -b 50M tetap mengirim sekitar 4.310 datagram/detik tanpa kendali kongesti sehingga kelebihannya terbuang di *socket buffer* penerima. Karena sudah jenuh, selisih tipis antar-skenario hanyalah variasi CPU, bukan perbaikan akibat putus tautan. Pembatasan beban latar 25 Mbps juga menjaga kestabilan LLDP POX.

Studi *baseline* [2] berfokus pada prediksi latensi berbasis Kafka dan LSTM tanpa uji empiris *delay*, *throughput*, *loss*, dan *jitter*. Penelitian ini melengkapi sisi kinerja *data plane*, inspeksi OpenFlow 1.0 di Wireshark, serta verifikasi *failover*. Walau simpangan baku TCP mencerminkan fluktuasi vCPU VirtualBox, satu sesi uji terpadu bersama konsistensi retransmisi menjaga perbandingan antar-skenario tetap informatif.

## V. Kesimpulan

Implementasi topologi *Leaf-Spine* 4×3 (tujuh switch OpenFlow 1.0, 12 tautan *full bipartite mesh*, dan enam host) telah berhasil dijalankan pada Mininet, OVS, serta POX. Pengujian konektivitas pingall mencatat 0% dropped (30/30 received). Perekaman Wireshark juga menangkap 2.442 dari 3.872 paket (63,1%) berupa pesan kontrol OpenFlow 1.0. Temuan tersebut diperkuat oleh keberadaan entri permanen LLDP 0x88cc (priority=65000) pada tabel *flow* switch s5 dan s1.

Pengukuran *one-way delay* berbasis ping (0% *loss* pada 9 pengulangan) menghasilkan rata-rata 9,574 ms pada Skenario 1, naik 46,85% menjadi 14,059 ms pada Skenario 2, dan 20,520 ms pada Skenario 3 akibat fase transien pengulangan pertama (namun stabil di 12,715–13,200 ms pada *steady-state*); seluruhnya tergolong Sangat Bagus menurut TIPHON [3] (< 150 ms) dan Sangat Baik menurut ITU-T G.114 [15] (≤ 150 ms). Rata-rata *throughput* TCP tercatat sebesar 31,10 Mbps pada Skenario 1 dan turun 7,18% menjadi 28,87 Mbps pada Skenario 2 dengan lonjakan retransmisi 5,5 kali. Pada Skenario 3, setelah tautan diputus dan jaringan melewati jeda konvergensi STP 30 detik serta pembaruan ARP, *Spine* cadangan s2 memulihkan *throughput* *steady-state* hingga 95,3%, yaitu 29,63 Mbps. *Jitter* UDP ketiga skenario (0,524, 0,598, dan 0,631 ms) berada dalam kategori Bagus menurut klasifikasi TIPHON [3] (≤ 75 ms). Sebaliknya, *packet loss* UDP (45,845%, 45,559%, dan 44,032%) tergolong Sangat Buruk (> 25%) karena laju kirim tetap 50 Mbps melampaui kapasitas efektif satu mesin virtual (25 hingga 31 Mbps).

Pada pengembangan lanjutan, mekanisme antrean QoS OVS HTB atau *Meter Table* dapat ditambahkan ke dalam rancangan. Migrasi ke OpenFlow 1.3, misalnya dengan Ryu atau ONOS, juga layak dicoba agar *ECMP Group Table* dapat membagi trafik ke keempat switch *Spine* secara paralel. Pengujian pada Linux *bare-metal* atau penyesuaian laju uji UDP terhadap kapasitas host yang dilengkapi pencatatan otomatis waktu konvergensi *failover* patut pula dipertimbangkan.

## Referensi

[1] N. McKeown et al., “OpenFlow: Enabling innovation in campus networks,” *ACM SIGCOMM Comput. Commun. Rev.*, vol. 38, no. 2, hlm. 69–74, Apr. 2008, doi: 10.1145/1355734.1355746.
[2] M. Sultan, D. Imbuido, K. Patel, J. MacDonald, dan K. Ratnam, “Designing knowledge plane to optimize leaf and spine data center,” *arXiv preprint arXiv:2009.08492*, Sep. 2020. [Online]. Tersedia: https://arxiv.org/pdf/2009.08492
[3] ETSI, *TIPHON Release 3; Technology Compliance Specification; Part 5: Quality of Service (QoS) measurement methodologies*, ETSI TS 101 329-5 V1.1.1, Nov. 2000.
[4] B. Pfaff et al., “The design and implementation of Open vSwitch,” dalam *Proc. 12th USENIX Symp. Networked Systems Design and Implementation (NSDI ’15)*, Oakland, CA, USA, Mei 2015, hlm. 117–130. [Online]. Tersedia: https://www.usenix.org/conference/nsdi15/technical-sessions/presentation/pfaff
[5] Open vSwitch Project, *Open vSwitch Documentation (ovs-ofctl and OpenFlow)*, 2026. [Online]. Tersedia: https://docs.openvswitch.org/ [Diakses: 21 Des. 2026].
[6] B. Lantz, B. Heller, dan N. McKeown, “A network in a laptop: Rapid prototyping for software-defined networks,” dalam *Proc. 9th ACM SIGCOMM Workshop on Hot Topics in Networks (HotNets-IX)*, Monterey, CA, USA, Okt. 2010, hlm. 1–6, doi: 10.1145/1868447.1868466.
[7] S. Kaur, J. Singh, dan N. S. Ghumman, “Network programmability using POX controller,” dalam *Proc. Int. Conf. Commun., Comput. Syst. (ICCCS)*, Ferozepur, India, 2014, hlm. 134–138.
[8] H. Schulzrinne, S. Casner, R. Frederick, dan V. Jacobson, “RTP: A Transport Protocol for Real-Time Applications,” *IETF RFC 3550*, Jul. 2003, doi: 10.17487/RFC3550.
[9] C. Jayawardena, J. Chen, A. Bhalla, dan L. Bui, “Comparative analysis of POX and Ryu SDN controllers in scalable networks,” *Int. J. Comput. Netw. Commun. (IJCNC)*, vol. 17, no. 2, hlm. 35–51, Mar. 2025, doi: 10.5121/ijcnc.2025.17203.
[10] A. D. İpek, M. Cicioğlu, dan A. Çalhan, “Enhancing video transmission with machine learning based routing in software-defined networks,” *arXiv preprint arXiv:2409.10512*, 2024. [Online]. Tersedia: https://arxiv.org/pdf/2409.10512
[11] M. S. Shahriar et al., “Prioritized multi-tenant traffic engineering for dynamic QoS provisioning in autonomous SDN-OpenFlow edge networks,” *arXiv preprint arXiv:2403.15975*, Mar. 2024. [Online]. Tersedia: https://arxiv.org/pdf/2403.15975
[12] D. Hui, W. S. Hoh, B. L. Ong, X. Zhu, dan S.-K. Yoon, “Performance evaluation of Ryu, OpenDayLight and Floodlight controllers in diverse software-defined networking topologies,” *J. Adv. Res. Design*, vol. 132, no. 1, hlm. 103–114, Mei 2025, doi: 10.37934/ard.132.1.103114.
[13] S. Fawzi dan N. M. Din, “A Mininet emulation study for SDN fat tree data center sleep mode routing algorithms,” *Edelweiss Appl. Sci. Technol.*, vol. 8, no. 6, hlm. 8956–8967, 2024, doi: 10.55214/25768484.v8i6.3921.
[14] M. D. Ramdhani, B. Sugiarto, dan A. Rukmana, “Simulasi jaringan SDN menggunakan controller RYU pada Mininet dengan 5 topologi jaringan,” *Jurnal FUSE – Teknik Elektro*, vol. 1, no. 2, hlm. 101–110, Des. 2021, doi: 10.52434/jft.v1i2.1517.
[15] ITU-T, *One-Way Transmission Time*, ITU-T Recommendation G.114, Mei 2003.

## Lampiran

### A. Pembagian Tugas Anggota

| No | Nama | NIM | Kontribusi |
| :-: | :--- | :--- | :--- |
| 1 | Gerald Habibie Tanod | 101072300099 | Perancangan pemetaan topologi Leaf-Spine 4×3 pada Mininet, verifikasi konektivitas dan tabel *flow*, penyusunan Bagian III.A dan IV.A. |
| 2 | Muhammad Aprilio Rizal Arifin | 101072300040 | Penyiapan lingkungan mesin virtual Ubuntu, konfigurasi POX OpenFlow 1.0 ber-STP, perekaman Wireshark, pengujian *failover*, dan penyusunan Bagian III.B. |
| 3 | Rezky Gilar Dharmawan | 101072300145 | Perancangan tiga skenario uji *East-West*, pelaksanaan 18 sesi pengukuran iperf3 dan 9 sesi ping (tiga pengulangan per skenario), dan penyusunan Bagian III.C. |
| 4 | Andika Dwiki Kurnia | 101072300051 | Rekapitulasi data pengukuran QoS, penyusunan Tabel III dan grafik hasil pengujian, serta analisis kinerja berbasis standar TIPHON dan ITU-T G.114 pada Bagian IV.B dan IV.C. |
| 5 | Atthaya Nur Ihsan | 101072300043 | Penyusunan diagram topologi rujukan dan rancangan, penulisan Tinjauan Pustaka Bagian II, serta verifikasi daftar Referensi bergaya IEEE. |
| 6 | Johan Tumpal Hutagaol | 101072300053 | Penyusunan Abstrak, Pendahuluan Bagian I, Kesimpulan Bagian V, Lampiran, penyuntingan akhir naskah, dan penyiapan materi presentasi. |

### B. Berkas Pendukung

Berkas pendukung: TUBES_SDN_Kel2_23-GAB-02.zip

### C. Pernyataan Penggunaan Alat Bantu AI

Kelompok ini memanfaatkan alat bantu AI (Antigravity AI) secara terbatas untuk membantu penyusunan kerangka kode konfigurasi emulasi, peninjauan kesalahan pengolahan data, serta penyuntingan kejelasan bahasa naskah berdasarkan data eksperimen yang telah diperoleh. Seluruh perancangan skenario, eksekusi simulasi Mininet dan POX OpenFlow 1.0, perekaman paket pada Wireshark, pembacaan keluaran pengukuran QoS, serta verifikasi akhir terhadap standar ETSI TS 101 329-5 (TIPHON) dan ITU-T G.114 dilaksanakan dan divalidasi langsung oleh anggota kelompok.
