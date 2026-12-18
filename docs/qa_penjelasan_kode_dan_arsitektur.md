# Panduan Penjelasan Kode & Arsitektur (Persiapan Presentasi & Tanya Jawab)

Dokumen ini merangkum alasan teknis di balik kode proyek Kelompok 2 (`23-GAB-02`) yang memakai **Mode Sederhana (POX Bawaan + 3 Skenario Wajib)** dibandingkan modul praktikum kelas maupun paper referensi, agar seluruh 6 anggota tim dapat menjelaskan dengan percaya diri saat presentasi (15 menit) dan sesi tanya jawab (5 menit).

---

## 1. Kenapa Kode Mininet (`topology/custom_topo.py`) Sedikit Berbeda dengan Modul Praktikum?

Pada materi kelas (`references/Pengenalan Mininet-40275.pdf` hal. 20–23 dan `references/MATERI DAN TUGAS SDN-07.docx`), contoh topologi ditulis untuk 3–4 switch linear/single dengan `def __init__(self)`. Pada `topology/custom_topo.py`, struktur dibuat semirip mungkin dengan gaya kelas sambil menambahkan poin penting berikut:

| Bagian | Modul Praktikum Kelas | Kode Proyek (`topology/custom_topo.py`) | Alasan Teknis (Untuk Dijelaskan ke Dosen) |
| :--- | :--- | :--- | :--- |
| **Metode Class `Topo`** | `def __init__(self): Topo.__init__(self)` | `def build(self):` | `build()` adalah API resmi Mininet modern (Python 3), sementara deklarasi node (`s1..s7`, `h1..h6`) dan access link tetap ditulis baris per baris agar mudah dibaca seperti di modul kelas. |
| **Loop 12 Link Mesh** | `addLink(s1, s2)` satu per satu | Loop `for leaf in leaves: for spine in spines:` | Menghindari *typo* saat memasang 12 link *full bipartite mesh* antar 4 Spine dan 3 Leaf. |
| **DPID & Protokol** | Tanpa DPID eksplisit | `dpid='0000000000000001..7'`, `protocols='OpenFlow10'` | Memastikan nomor switch `s1..s7` tetap konsisten dan switch langsung memakai OpenFlow 1.0 sesuai POX. |
| **Parameter Link (`TCLink`)** | Contoh `bw` & `delay` bervariasi | Dibakukan: Fabric Spine–Leaf `100 Mbps, 2 ms`; Access Leaf–Host `100 Mbps, 1 ms` | Memberi *baseline* kapasitas dan latensi yang seragam untuk membandingkan Skenario 1, 2, dan 3. |
| **Cara Eksekusi (`run()`)** | `sudo mn --custom ... --topo ...` | Ditambah fungsi `run()` (`net.start()`, `CLI(net)`, `net.stop()`) agar bisa `sudo python3 topology/custom_topo.py` | **Tetap kompatibel 100% dengan cara praktikum** karena dictionary `topos = {'leafspine': ...}` tetap disediakan; `run()` hanya menyalakan jaringan, membuka prompt `mininet>`, dan otomatis membersihkannya saat `exit`. |

**Bukti kompatibilitas dengan gaya modul praktikum** (jika ingin dijalankan manual):
```bash
sudo mn --custom topology/custom_topo.py --topo leafspine --switch ovsk,protocols=OpenFlow10 --link tc --controller=remote,ip=127.0.0.1,port=6633
```

---

## 2. Kenapa Perintah POX Menambahkan `discovery` & `spanning_tree`?

Di materi praktikum (`Pengenalan Mininet-40275.pdf` hal. 12 & `SDN-PERTEMUAN 08.pdf` hal. 24), controller cukup dijalankan dengan:
```bash
sudo ./pox.py forwarding.l2_learning
```
Sedangkan di proyek (`controller/start_pox_stp.sh`), dijalankan dengan **modul bawaan POX murni** (tanpa kode Python *custom* tambahan):
```bash
sudo pox log.level --INFO \
    openflow.discovery --eat-early-packets \
    openflow.spanning_tree --no-flood --hold-down \
    forwarding.l2_learning
```

**Penjelasan singkat untuk dosen:**
1. Topologi di modul praktikum (`single`, `linear`, `tree`) **tidak memiliki loop Layer-2**, sehingga `forwarding.l2_learning` saja cukup.
2. Topologi **Leaf-Spine 4×3** membentuk ***full bipartite mesh*** (12 link saling terhubung, banyak loop). Jika hanya memakai `forwarding.l2_learning`, paket broadcast ARP pertama saat `pingall` akan berputar tanpa henti (**broadcast storm**) hingga jaringan macet.
3. Dengan menambahkan modul bawaan `openflow.discovery` (mendeteksi link antar-switch via LLDP) dan `openflow.spanning_tree --no-flood --hold-down` (memblokir port redundan sementara hingga pohon bebas loop terbentuk), jaringan berjalan stabil dan otomatis membuka jalur Spine cadangan saat Skenario 3 (*Link Failure* `link s5 s1 down`).
4. Skrip `controller/start_pox_stp.sh` hanyalah pembungkus (*shortcut*) supaya tidak perlu mengetik 4 argumen panjang POX berulang kali di Terminal 1.

---

## 3. Pertanyaan Konseptual yang Sering Ditanyakan Dosen (Q&A Cepat)

### A. Mengapa topologi ini tidak memakai router?
- **Prinsip SDN**: Fungsi pengambilan keputusan jalur (*control plane*) yang biasanya ada di router dipusatkan pada **POX SDN Controller**, sedangkan *data plane* cukup menggunakan **OpenFlow Switch (OVS)** (`s1`–`s7`) yang meneruskan paket berdasarkan *flow table*.
- **Satu Subnet (*East-West Traffic*)**: Seluruh host (`h1`–`h6`) berada pada subnet yang sama (`10.0.0.0/24`), sehingga komunikasi antar-server cukup ditangani pada Layer-2 OpenFlow switching.
- **Jika ditanya soal data center nyata (ECMP/BGP)**: Jawab bahwa di data center produksi memang lazim dipakai *Layer-3 switch* dengan ECMP agar semua link aktif paralel; namun pada ruang lingkup Tugas Besar SDN ini digunakan pendekatan **OpenFlow terpusat + STP** untuk mengevaluasi mekanisme *flow table*, QoS, dan *failover* secara ringan dan terukur.

### B. Apakah controller terhubung ke semua switch (Spine & Leaf), dan apakah terhubung ke host?
- **Ya ke semua 7 switch (`s1`–`s7`)**, baik 4 Spine maupun 3 Leaf, karena seluruh switch OpenFlow membutuhkan aturan `FlowMod` dan pengelolaan port STP dari POX (`tcp:127.0.0.1:6633`).
- **Tidak terhubung langsung ke host (`h1`–`h6`)**. Host adalah *end-device* non-OpenFlow yang hanya terhubung ke Leaf switch lokalnya (`s5`–`s7`). Controller mengetahui keberadaan host secara tidak langsung lewat pesan **`Packet-In`** dari Leaf switch.

### C. Apa perbedaan rancangan Kelompok 2 dengan paper referensi (*Sultan et al., 2020*, `arXiv:2009.08492`)?
1. **Skala Switch & Klarifikasi Paper**: *Fig. 1* paper asli hanya menampilkan 2 Leaf, sedangkan *Section III.A* memakai 5 Spine × 3 Leaf (8 switch). Kelompok mengadopsi struktur **3 Leaf** dari Section III.A dan menyederhanakan Spine menjadi **4 Spine × 3 Leaf = 7 switch, 12 link** (tetap di atas syarat minimal 5 switch dan menjaga variasi trafik antar-3 Leaf).
2. **Tanpa *Overhead* Kafka / TensorFlow LSTM**: Paper asli memasang *Knowledge Plane* (Kafka + LSTM) untuk prediksi latensi; kelompok memfokuskan POX OpenFlow 1.0 + STP bawaan deterministik beserta verifikasi `ovs-ofctl -O OpenFlow10 dump-flows`.
3. **3 Metrik QoS Empiris + Standar ETSI TIPHON + Wireshark**: Paper asli berfokus pada prediksi *latency*; kelompok mengukur langsung **Throughput TCP (`iperf3`)**, serta **Jitter & Packet Loss UDP (`iperf3 -u`)** (min. 3× run/skenario) dan mengevaluasinya terhadap standar **ETSI TS 101 329-5 (TIPHON)**, dilengkapi analisis paket kontrol OpenFlow 1.0 di **Wireshark**.
4. **3 Skenario Uji Terstruktur**: *Baseline* (`h1 → h5`), *Background Traffic East-West* (`h1 → h5` bersamaan `h2 → h6` & `h3 → h4`), serta *Link Failure* (`link s5 s1 down` + pengujian QoS pasca-failover ke jalur Spine cadangan).
