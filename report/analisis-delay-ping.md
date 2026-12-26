# Analisis Khusus Pengukuran Delay (`ping`) — Skenario 1, 2, & 3

> **Identitas Dokumen**: Analisis mendalam khusus parameter **Delay (*One-Way Delay* = `RTT_avg / 2`)** untuk Tugas Besar SDN Kelompok 2 (`23-GAB-02`), melengkapi 3 metrik `iperf3` (*Throughput* TCP, *Packet Loss* UDP, *Jitter* UDP) tanpa mengubah hasil pengujian `iperf3` sebelumnya.  
> **Sumber Data Terverifikasi**: 9 berkas log mentah `results/raw/{baseline,bg_traffic,link_failure}_ping_run{1..3}.txt` (`LC_ALL=C ping -c 20 -i 0.2 -W 1 10.0.0.5`, sesi `2026-12-26`), rekap otomatis `scripts/parse_qos.py` ([rekap_qos.csv](../results/processed/rekap_qos.csv) & [tabel-3-qos.md](./tabel-3-qos.md)), serta grafik 300 DPI [grafik_delay.png](../results/processed/grafik_delay.png).

---

## 1. Metodologi & Batas Propagasi Teoritis

Pengukuran *delay* dilakukan pada aliran *East-West* utama **`h1 (10.0.0.1) → h5 (10.0.0.5)`** sebanyak **3× pengulangan per skenario**, masing-masing mengirimkan **20 paket ICMP Echo Request** (`-c 20`) dengan interval **0,2 detik** (`-i 0.2`) dan batas waktu **1 detik** (`-W 1`). Seluruh 9 *run* (total **180 paket ICMP**) tercatat **`0% packet loss` (20/20 diterima)**.

Karena topologi **Leaf-Spine 4×3** bersifat simetris antara jalur berangkat dan pulang (`h1 ↔ s5 ↔ Spine ↔ s7 ↔ h5`), nilai *One-Way Delay* dihitung sebagai:

$$\text{Delay (One-Way)} = \frac{\text{RTT}_{\text{avg}}}{2}$$

Sebagai acuan pembanding (*theoretical propagation floor*), setiap lintasan lintas-*Leaf* melewati 2 tautan akses (`1 ms` × 2) dan 2 tautan *fabric* (`2 ms` × 2), sehingga **batas bawah propagasi deterministik `TCLink`** adalah **`6,000 ms` searah** (**`12,000 ms` RTT**). Selisih antara nilai terukur dan `6,000 ms` merepresentasikan *processing/queuing delay* di *kernel* Open vSwitch, antrean `TCLink`, penjadwalan vCPU VirtualBox, serta interaksi *control plane* POX.

---

## 2. Bedah Mikro 9 *Run* Pengukuran `ping` (`results/raw/*_ping_run*.txt`)

### 2.1 Rincian Per-Run (`RTT min/avg/max/mdev` & *One-Way Delay*)

| Skenario | Run | Paket Diterima | `RTT min` (ms) | `RTT avg` (ms) | `RTT max` (ms) | `RTT mdev` (ms) | **One-Way Delay (ms)** | Catatan Mikro Per-Paket (`icmp_seq`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **S1 — Baseline** | R1 | 20/20 (0%) | 14.083 | 24.446 | 54.905 | 9.213 | **12.223** | Fluktuasi CPU awal (`max 54,9 ms`); tetap jauh di bawah ambang 150 ms. |
| **S1 — Baseline** | R2 | 20/20 (0%) | 14.306 | 16.546 | 20.196 | 1.417 | **8.273** | Sangat stabil (`mdev 1,417 ms`), hanya ~2,27 ms di atas *propagation floor* 6 ms. |
| **S1 — Baseline** | R3 | 20/20 (0%) | 14.060 | 16.454 | 18.782 | 1.065 | **8.227** | Paling stabil (`mdev 1,065 ms`); konsisten identik dengan R2. |
| **S2 — Background** | R1 | 20/20 (0%) | 13.229 | 26.849 | 102.875 | 18.775 | **13.425** | Antrean paket mulai tertekan trafik latar UDP `25M × 2` (`max 102,9 ms`). |
| **S2 — Background** | R2 | 20/20 (0%) | 14.806 | 31.523 | 177.304 | 36.679 | **15.761** | *Queuing spike* pada `seq=4 (87,0 ms)` & `seq=9 (177 ms)` akibat *burst* UDP `h2 → h6`. |
| **S2 — Background** | R3 | 20/20 (0%) | 14.328 | 25.985 | 91.407 | 17.336 | **12.992** | Pola konsisten dengan R1 (`max 91,4 ms`, `mdev 17,336 ms`). |
| **S3 — Link Failure** | R1 | 20/20 (0%) | 25.156 | 71.287 | 216.216 | 50.170 | **35.644** | Fase transien pasca-*failover* `s5–s1` (`seq=9: 216 ms`, `seq=11: 127 ms`, `seq=14: 184 ms`). |
| **S3 — Link Failure** | R2 | 20/20 (0%) | 23.621 | 26.400 | 30.233 | 1.775 | **13.200** | *Steady-state* stabil di Spine cadangan `s2` (`mdev 1,775 ms`). |
| **S3 — Link Failure** | R3 | 20/20 (0%) | 22.927 | 25.430 | 29.721 | 1.656 | **12.715** | *Steady-state* stabil & konsisten dengan R2 (`mdev 1,656 ms`). |

### 2.2 Statistik Deskriptif Agregat & Pemetaan Standar Internasional

| Skenario | Mean Delay (ms) | Median Delay (ms) | SD (ms) | CV (%) | Mean RTT (ms) | Delta vs S1 | Kategori **ETSI TIPHON** | Kategori **ITU-T G.114** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **S1 — Baseline** | **9.574** | 8.273 | 2.294 | 24.0% | 19.149 | *Baseline* | **Sangat Bagus (`< 150 ms`)** | **Sangat Baik (`≤ 150 ms`)** |
| **S2 — Background** | **14.059** | 13.425 | 1.490 | 10.6% | 28.119 | **`+46,85%`** | **Sangat Bagus (`< 150 ms`)** | **Sangat Baik (`≤ 150 ms`)** |
| **S3 — Link Failure** | **20.520** | 13.200 | 13.100 | 63.8% | 41.039 | **`+114,33%`** *(vs S2: `+45,95%`)* | **Sangat Bagus (`< 150 ms`)** | **Sangat Baik (`≤ 150 ms`)** |

---

## 3. Analisis Komparatif & Interpretasi Teknis

1. **Skenario 1 (*Baseline*) — Dekat dengan Batas Propagasi `TCLink`**:
   - Rata-rata *One-Way Delay* **`9,574 ms`** (median `8,273 ms`, dengan R2–R3 di `8,227–8,273 ms`) hanya berselisih **`~2,2–3,6 ms`** di atas batas bawah propagasi `TCLink` (`6,000 ms`). Hal ini mengonfirmasi bahwa *datapath* OpenFlow 1.0 pada OVS meneruskan paket ICMP secara cepat tanpa antrean berlebih ketika jalur `s5–s1–s7` bersih.
2. **Skenario 2 (*Background Traffic*) — Efek *Queuing Delay* yang Konsisten**:
   - Kehadiran dua aliran latar UDP `25 Mbps` (`h2 → h6` berbagi jalur fisik `s5–s1–s7` dan `h3 → h4` membebani *kernel* OVS di `s6`) menaikkan rata-rata *delay* sebesar **`+46,85%`** (dari `9,574 ms` menjadi **`14,059 ms`**).
   - Meskipun *RTT minimum* tetap berada di `13,2–14,8 ms` (sama dengan S1), *RTT maksimum* melonjak ke **`91,4–177,3 ms`** (`mdev 17,3–36,7 ms`) karena paket ICMP sesekali mengantre di belakang *burst* datagram UDP pada buffer antarmuka `s5–s1–s7`.
   - Menariknya, koefisien variasi antar-*run* S2 justru paling rapat (**`CV 10,6%`**, `SD 1,490 ms`), menandakan tekanan antrean bersifat konsisten di ketiga pengulangan.
3. **Skenario 3 (*Link Failure*) — Kontras Fase Transien (R1) vs *Steady-State* (R2–R3)**:
   - Secara agregat, S3 mencatat rata-rata tertinggi (**`20,520 ms`**, naik **`+114,33%`** terhadap S1 dan **`+45,95%`** terhadap S2) dengan simpangan baku lebar (`SD 13,100 ms`, `CV 63,8%`).
   - Bedah mikro menunjukkan bahwa lonjakan tersebut **terkonsentrasi pada Run 1** (`35,644 ms`, `RTT max 216,216 ms`, `mdev 50,170 ms`) ketika jaringan baru saja keluar dari fase pemulihan *failover* `link s5 s1 down` dan masih mengalami aktivitas penjadwalan/penerusan awal pada jalur cadangan `s2`.
   - Begitu memasuki fase *steady-state* pada **Run 2 (`13,200 ms`)** dan **Run 3 (`12,715 ms`)**, *delay* turun drastis dan sangat stabil (`mdev 1,66–1,78 ms`), bahkan **median S3 (`13,200 ms`) sedikit lebih rendah daripada median S2 (`13,425 ms`)**. Hal ini sejalan sepenuhnya dengan temuan *Throughput* TCP S3 yang pulih `95,3%` pada jalur cadangan simetris `s2`.
4. **Kepatuhan Standar ETSI TS 101 329-5 (TIPHON) & ITU-T G.114**:
   - Seluruh skenario (`9,574 ms`, `14,059 ms`, dan `20,520 ms`) berada **7× hingga 15× lebih rendah** dari batas atas **150 ms**, sehingga semuanya memenuhi kategori **Sangat Bagus (< 150 ms)** menurut **ETSI TIPHON** dan **Sangat Baik (≤ 150 ms)** menurut **ITU-T G.114** (layak bagi layanan interaktif *real-time* dari sisi latensi).

---

## 4. Paragraf Akademik Siap Tempel (Bab IV & Bab V)

### Untuk Subbab IV.B / IV.C (Analisis Delay)
> Pengukuran *One-Way Delay* (`RTT_avg / 2`) menggunakan `ping -c 20 -i 0.2` pada aliran *East-West* `h1 → h5` (seluruh 9 pengulangan mencatat `0% packet loss`) memperlihatkan peningkatan bertahap dari **`9,574 ms`** pada Skenario 1 (*Baseline*) menjadi **`14,059 ms`** pada Skenario 2 (*Background Traffic*, naik **`46,85%`**) dan **`20,520 ms`** pada Skenario 3 (*Link Failure*, naik **`114,33%`** terhadap S1). Pada Skenario 1, *delay* *steady-state* Run 2–3 (`8,273` dan `8,227 ms`) mendekati batas bawah propagasi `TCLink` (`6,000 ms` searah). Pada Skenario 2, persaingan antrean dengan aliran latar UDP `h2 → h6` (`25 Mbps`) memicu lonjakan sesaat *RTT* hingga `91,4–177,3 ms` dengan variasi antar-*run* yang konsisten (`SD 1,490 ms`). Pada Skenario 3, simpangan baku yang lebar (`SD 13,100 ms`) berasal dari fase transien pasca-*failover* pada Run 1 (`35,644 ms`, *RTT* maks `216,216 ms`), sedangkan pada fase *steady-state* Run 2–3 (`13,200` dan `12,715 ms`, median `13,200 ms`) latensi kembali stabil di jalur *Spine* cadangan `s2`. Berdasarkan standar **ETSI TS 101 329-5 (TIPHON)** dan **ITU-T G.114**, ketiga skenario seluruhnya berada jauh di bawah ambang `150 ms` sehingga masuk kategori **Sangat Bagus / Sangat Baik**.

### Untuk Bab V (Kesimpulan — Tambahan Butir Delay)
> Pengukuran *One-Way Delay* berbasis `ping` (`0% loss` pada seluruh 9 pengulangan) mencatat rata-rata **`9,574 ms`** (S1), **`14,059 ms`** (S2, `+46,85%`), dan **`20,520 ms`** (S3, `+114,33%` akibat fase transien Run 1, namun stabil di `12,715–13,200 ms` pada *steady-state* Run 2–3). Seluruh nilai *delay* tersebut masuk kategori **Sangat Bagus (< 150 ms)** menurut ETSI TIPHON dan **Sangat Baik (≤ 150 ms)** menurut ITU-T G.114.
