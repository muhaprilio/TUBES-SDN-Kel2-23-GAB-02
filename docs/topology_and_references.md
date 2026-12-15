# Rekomendasi Topologi Open-Access & Daftar Referensi Awal

Dokumen ini disusun untuk membantu kelompok memilih **topologi jaringan (minimal 5 switch, belum termasuk host)** dari sumber yang **open-access / bebas paywall** dan dapat diunduh langsung, sekaligus menyiapkan daftar referensi awal format **IEEE** (ketentuan minimal: **10 referensi**, dengan minimal **5 artikel jurnal/prosiding**).

> **Status Pendaftaran & Pilihan (Kelompok 2 — 23-GAB-02)**: Topologi **Opsi 4 — Leaf-Spine Data Center (`Sultan et al., 2020`, `arXiv:2009.08492`)** sudah didaftarkan kepada dosen dan dibakukan pada konfigurasi **4 Spine (`s1..s4`) × 3 Leaf (`s5..s7`) = 7 switch, 12 link + 6 host (`h1..h6`)** dengan **POX Controller (`OpenFlow10`, port `6633`)**. Lihat pembagian jobdesk 6 anggota serta timeline sprint mingguan di [`docs/team_jobdesk_leaf_spine.md`](./team_jobdesk_leaf_spine.md) dan katalog lengkap di [`docs/topology_recommendations.md`](./topology_recommendations.md).

---

## 1. Kandidat Rekomendasi Topologi (Bebas Paywall & Bisa Diunduh)

### Opsi A — Abilene Network (Rekomendasi Utama)
- **Sumber**: *The Internet Topology Zoo* & *SNDlib* (Jaringan backbone riset Amerika Serikat).
- **Ukuran**: **11 switch** (router node), **14 link** (memiliki jalur redundan/loop).
- **Akses Open-Access (Unduh Langsung)**:
  - File GraphML: `https://raw.githubusercontent.com/sk2/topologyzoo/master/sources/Abilene.graphml`
  - File SVG / JSON / GML (`topohub`): `https://raw.githubusercontent.com/piotrjurkiewicz/topohub/master/data/topozoo/Abilene.svg` (atau `.json` / `.gml`)
  - Dataset SNDlib: `https://sndlib.put.poznan.pl/`
  - Paper Open-Access pendukung (SNDlib di Mininet): `https://arxiv.org/pdf/1909.08074`
- **Kelebihan untuk Tugas Besar**:
  - Memenuhi syarat minimal 5 switch dengan selisih aman (11 switch).
  - Memiliki jalur redundan sehingga sangat cocok untuk **Skenario 3 (Link Failure)** menggunakan Ryu `simple_switch_stp_13` atau shortest-path routing.
  - Banyak dirujuk di paper SDN sehingga mudah mencari pembanding untuk Bagian II.D (*Penelitian Terkait*).

### Opsi B — NSFNET Topology
- **Sumber**: Jaringan backbone *National Science Foundation Network* (NSFNET).
- **Ukuran**: **14 switch**, **21 link**.
- **Akses Open-Access (Unduh Langsung)**:
  - Paper Open-Access pendukung (menggunakan NSFNET + Mininet + OpenFlow + `iperf3`): `https://arxiv.org/pdf/2409.10512`
- **Kelebihan untuk Tugas Besar**:
  - Topologi paling klasik dan standar dalam pengujian QoS pada jaringan SDN.
  - Sudah memiliki pembanding langsung pada paper open-access `arXiv:2409.10512` (parameter RTT, Throughput, Packet Loss).

### Opsi C — Topologi Ringkas dari Internet Topology Zoo (6–10 Switch)
- **Sumber**: Arsip terbuka *Internet Topology Zoo* (`https://github.com/sk2/topologyzoo`) atau repositori/paket `topohub` (`https://github.com/piotrjurkiewicz/topohub` / `pip install topohub`).
- **Contoh**: Memilih jaringan berukuran ringkas (mis. *Netrail* 7 switch / 10 link) dari repositori terbuka tersebut atau menyederhanakan/menggabungkan beberapa node kota (wajib dicatat di **Tabel I Pemetaan Node**).
- **Kelebihan untuk Tugas Besar**:
  - Sangat ringan dijalankan di VM Linux dengan RAM terbatas (2–4 GB).
  - Tetap memenuhi syarat **≥ 5 switch** dan memiliki sumber literatur yang jelas.

---

## 2. Draf Tabel Pemetaan Node Terpilih (Tabel I pada Laporan — Opsi 4: Leaf-Spine 4×3)

Mengacu pada **Section III.A & IV** *Sultan et al. (`arXiv:2009.08492`, 2020)* (diadopsi **4 Spine + 3 Leaf = 7 switch, 12 link**; catatan: *Fig. 1* paper asli hanya menampilkan 2 Leaf, *Section III.A* memakai 5 Spine & 3 Leaf, dan *Section IV* membahas pengurangan Spine berlatensi rendah). Rincian lengkap tersimpan di `report/tabel-1-pemetaan.md`:

| Node pada Topologi Asli (*Sultan et al., 2020*) | Switch / Host Mininet | Keterangan |
| :--- | :--- | :--- |
| `Spine Switch 1` (*switch0*) | `s1` | Dipertahankan sebagai *Spine-1* (terhubung ke `s5`, `s6`, `s7`) |
| `Spine Switch 2` (*switch1*) | `s2` | Dipertahankan sebagai *Spine-2* (terhubung ke `s5`, `s6`, `s7`) |
| `Spine Switch 3` (*switch2*) | `s3` | Dipertahankan sebagai *Spine-3* (terhubung ke `s5`, `s6`, `s7`) |
| `Spine Switch 4` (*switch3*) | `s4` | Dipertahankan sebagai *Spine-4* (terhubung ke `s5`, `s6`, `s7`) |
| `Spine Switch 5` (*switch4*) | `—` *(Disederhanakan)* | Disederhanakan menjadi 4 Spine × 3 Leaf = 7 switch (12 link), selaras analisis *spine removal* Sec. IV & tetap ≥ 5 switch |
| `Leaf Node 1` (Sec. III.A) | `s5` | Dipertahankan sebagai *Leaf-1* |
| `Leaf Node 2` (Sec. III.A) | `s6` | Dipertahankan sebagai *Leaf-2* |
| `Leaf Node 3` (Sec. III.A) | `s7` | Dipertahankan sebagai *Leaf-3* (menjaga konsistensi Sec. III.A 3-Leaf) |
| `—` | `h1, h2` (`s5`); `h3, h4` (`s6`); `h5, h6` (`s7`) | Host tambahan (2 host per Leaf) untuk server/client pengujian QoS East-West & *background traffic* |

---

## 3. Daftar Referensi Awal Format IEEE (Open-Access / Non-Paywalled)

Berikut daftar referensi awal yang dapat langsung dicek, diunduh, dan dikutip sesuai urutan kemunculannya di naskah paper (silakan sesuaikan nomor `[1]..[10]` mengikuti urutan sitasi pada teks):

1. **N. McKeown et al.**, “OpenFlow: Enabling innovation in campus networks,” *ACM SIGCOMM Comput. Commun. Rev.*, vol. 38, no. 2, hlm. 69–74, Apr. 2008. *(Tersedia bebas melalui arsip OpenFlow Stanford / ACM OpenTOC)*.
2. **B. Lantz, B. Heller, dan N. McKeown**, “A network in a laptop: Rapid prototyping for software-defined networks,” dalam *Proc. 9th ACM SIGCOMM Workshop on Hot Topics in Networks (HotNets-IX)*, Monterey, CA, USA, Okt. 2010, hlm. 1–6. *(Tersedia bebas di situs resmi Mininet / Stanford)*.
3. **S. Knight, H. X. Nguyen, N. Falkner, R. Bowden, dan M. Roughan**, “The Internet Topology Zoo,” *IEEE J. Sel. Areas Commun.*, vol. 29, no. 9, hlm. 1765–1775, Okt. 2011. *(Dataset terbuka: `https://github.com/sk2/topologyzoo` & `https://github.com/piotrjurkiewicz/topohub`)*.
4. **S. Orlowski, R. Wessäly, M. Pióro, dan A. Tomaszewski**, “SNDlib 1.0—Survivable network design library,” *Networks*, vol. 55, no. 3, hlm. 276–286, 2010. *(Dataset terbuka: `https://sndlib.put.poznan.pl/`)*.
5. **A. D. İpek, M. Cicioğlu, dan A. Çalhan**, “Enhancing video transmission with machine learning based routing in software-defined networks,” *arXiv preprint arXiv:2409.10512*, 2024. [Online]. Tersedia: `https://arxiv.org/pdf/2409.10512` *(Open-Access PDF: NSFNET 14-switch, Mininet, OpenFlow, iperf3)*.
6. **B. G. Assefa dan Ö. Özkasap**, “MER-SDN: Machine learning framework for traffic aware energy efficient routing in SDN,” *arXiv preprint arXiv:1909.08074*, 2019. [Online]. Tersedia: `https://arxiv.org/pdf/1909.08074` *(Open-Access PDF: SNDlib topologies pada Mininet)*.
7. **Ryu SDN Framework Community**, *Ryu SDN Framework Documentation (OpenFlow 1.3)*, 2023. [Online]. Tersedia: `https://ryu.readthedocs.io/` *(Dokumentasi resmi open-access)*.
8. **M. McCauley / NOXRepo**, *POX SDN Controller Documentation & Source Repository*, 2023. [Online]. Tersedia: `https://github.com/noxrepo/pox` *(Dokumentasi & kode sumber resmi open-access untuk controller POX OpenFlow 1.0)*.
8. **Open vSwitch Project**, *Open vSwitch Documentation (`ovs-ofctl` & OpenFlow)*, 2024. [Online]. Tersedia: `https://docs.openvswitch.org/` *(Dokumentasi resmi open-access)*.
9. **ITU-T Recommendation G.114**, *One-way transmission time*, International Telecommunication Union, Geneva, 2003. *(Standar acuan analisis batas delay QoS)*.
10. **ETSI TS 101 329-5 (TIPHON)**, *Telecommunications and Internet Protocol Harmonization Over Networks (TIPHON); Quality of Service (QoS) measurement methodologies*, European Telecommunications Standards Institute, 2000. *(Standar acuan kategori nilai Delay, Jitter, Packet Loss, dan Throughput pada Bagian IV.C)*.
11. **M. Al-Fares, A. Loukissas, dan A. Vahdat**, “A scalable, commodity data center network architecture,” dalam *Proc. ACM SIGCOMM*, Seattle, WA, USA, Agu. 2008, hlm. 63–74. *(Referensi Opsi Fat-Tree $k=4$, tersedia bebas melalui arsip kuliah Stanford/UCSD)*.
12. **S. Jain et al.**, “B4: Experience with a globally-deployed software defined WAN,” dalam *Proc. ACM SIGCOMM*, Hong Kong, China, Agu. 2013, hlm. 3–14. [Online]. Tersedia: `https://people.eecs.berkeley.edu/~sylvia/cs268-2014/papers/b4-sigcomm13.pdf` *(Open-Access PDF — referensi Opsi Google B4)*.
13. **M. Sultan, D. Imbuido, K. Patel, J. MacDonald, dan K. Ratnam**, “Designing knowledge plane to optimize leaf and spine data center,” *arXiv preprint arXiv:2009.08492*, 2020. [Online]. Tersedia: `https://arxiv.org/pdf/2009.08492` *(Open-Access PDF — referensi Opsi Leaf-Spine di Mininet)*.
14. **M. S. Shahriar et al.**, “Prioritized multi-tenant traffic engineering for dynamic QoS provisioning in autonomous SDN-OpenFlow edge networks,” *arXiv preprint arXiv:2403.15975*, 2024. [Online]. Tersedia: `https://arxiv.org/pdf/2403.15975` *(Open-Access PDF — dynamic QoS OpenFlow di Mininet)*.
15. **C. Jayawardena, J. Chen, A. Bhalla, dan L. Bu**, “Comparative analysis of POX and RYU SDN controllers in scalable networks,” *arXiv preprint arXiv:2504.12770*, 2025. [Online]. Tersedia: `https://arxiv.org/pdf/2504.12770` *(Open-Access PDF — perbandingan controller Ryu & POX dengan metrik Delay, Throughput, Jitter)*.
16. **T. Semong et al.**, “Intelligent load balancing techniques in software defined networks: A survey,” *Electronics*, vol. 9, no. 7, art. 1091, Jul. 2020. [Online]. Tersedia: `https://www.mdpi.com/2079-9292/9/7/1091` *(Open-Access MDPI Journal — sangat cocok untuk Bagian II.D Penelitian Terkait)*.
17. **I. W. Lahusen, W. Widyawan, dan S. S. Kusumawardani**, “Topology analysis of iBGP confederation case: IdREN,” *Int. J. Informatics for Development (IJID)*, vol. 8, no. 1, hlm. 20–27, 2019, doi: `10.14421/ijid.2019.08104`. [Online]. Tersedia: `https://ejournal.uin-suka.ac.id/saintek/ijid/issue/view/154` *(Open-Access Journal Indonesia — referensi Opsi IdREN/INHERENT)*.

> **Catatan Verifikasi Sitasi**: Seluruh tautan PDF/dataset di atas sudah diverifikasi bebas paywall. Sebelum submit paper final, cek ulang format nomor urut sitasi sesuai kemunculannya di teks paper kelompok.

---

## 4. Katalog Jurnal Referensi Open-Access Lengkap dengan Pengukuran QoS (Setara Contoh INFOTECH 2025)

Bagian ini khusus merangkum **jurnal/paper open-access yang sudah memuat pengujian QoS lengkap** (*Delay, Throughput, Jitter, Packet Loss* menggunakan Mininet + OpenFlow Controller + `iperf`/`iperf3`/`ping`), sehingga sangat kuat dijadikan:
- Sumber ide topologi & metodologi eksperimen (Bagian III),
- Bahan **Penelitian Terkait** (Bagian II.D), dan
- Tabel pembanding angka hasil QoS (Bagian IV.C).

| No | Penulis & Tahun | Topologi & Skala | Controller & Tool | Parameter QoS yang Diukur | Akses Open-Access (Terverifikasi Aktif) |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **1** | **İpek, Cicioğlu, & Çalhan (2024)** | **NSFNET** (14 switch, 21 link, 3 rute: 3/4/5 hop) | Floodlight, Mininet, `iperf3`, `ping` | RTT (Delay), Throughput, Packet Loss, BW Util | `https://arxiv.org/pdf/2409.10512` |
| **2** | **Hui et al. (2025)** | **Diverse Topologies** (Single 1S, Linear 9S, Tree `(3,3)` 13S; 27 host) | **Ryu**, OpenDaylight, Floodlight, Mininet | RTT/Delay, Throughput (TCP/UDP), Jitter, PDR | `https://doi.org/10.37934/ard.132.1.103114` |
| **3** | **Ramdhani, Sugiarto, & Rukmana (2021)** | **5 Topologi SDN** (Ring/Tree/Star/Linear 10S, Fullmesh 4S; 20 host) | **Ryu Controller**, Mininet (`iperf`, `ping`) | Delay, Jitter, Throughput, Packet Loss (TCP & UDP) | `https://doi.org/10.52434/jft.v1i2.1517` |
| **4** | **Fawzi & Din (2024)** | **Fat-Tree Data Center** ($k=4$: 20 switch, 32 link, 16 host) | **ONOS** (OpenFlow), Mininet (`iperf`) | Throughput, Latency (Delay), Bandwidth Utilization | `https://doi.org/10.55214/25768484.v8i6.3921` |
| **5** | **Jayawardena et al. (2025)** | **Scalable SDN Topologies** (Topo D 6S, Topo E 7S, 8 host) | **Ryu** vs POX, Mininet (`iperf`, `ping`) | Throughput, RTT/Delay, Jitter | `https://arxiv.org/pdf/2504.12770` |
| **6** | **Tahir, Sugara, & Harsiwi (2022)** | **Jaringan Nyata SMKN 3 Bangkalan** (1 OVS asli → ekspansi ≥ 6 switch) | OpenDaylight + HTB, Mininet (`iperf`) | Throughput TCP (HTB); perlu tambah Delay, Jitter, Loss | `https://doi.org/10.21107/edutic.v9i1.17094` |
| **7** | **Eka Pratama & Bakkara (2021)** | **Topologi Tree (`tree,4,2`)** (15 switch `s1..s15`, 16 host) | OpenDaylight, Mininet (`iperf3`) | Jitter, Packet Loss, Bandwidth, Throughput (perlu tambah Delay) | `https://doi.org/10.32736/sisfokom.v10i2.1141` |
| **8** | **Lahusen, Widyawan, & Kusumawardani (2019)** | **IdREN Indonesia** (UI, ITB, UGM, ITS, UB) | GNS3 / `iperf3` (30 iterasi) | Delay, Throughput, Jitter, Packet Loss | `https://doi.org/10.14421/ijid.2019.08104` |
| **9** | **Kaczmarek & Litka (2024)** | **Multi-Switch SDN Testbed** | OpenFlow Controllers (*IEEE Access*) | Delay, Jitter, Packet Loss, Throughput | `https://doi.org/10.1109/ACCESS.2024.3352433` |
| **10** | **Aouad et al. (2024)** | **SDN Topologies & Controller Placement** | OpenFlow / SDN Survey (*IJEECS*) | Delay, Throughput, Jitter, Packet Loss | `https://doi.org/10.11591/ijeecs.v33.i2.pp951-959` |
| **11** | **Shahriar et al. (2024)** | **SDN-OpenFlow Edge Topology** (7 switch, 10 link) | OpenDaylight, Mininet, `iperf3` | Dynamic QoS: Throughput, Delay, Packet Loss | `https://arxiv.org/pdf/2403.15975` |
| **12** | **Sultan et al. (2020)** | **Leaf-Spine Data Center** (5 Spine × 3 Leaf = 8S, 15L) | POX / OpenFlow, Mininet | Latency (Delay), Throughput | `https://arxiv.org/pdf/2009.08492` |

### Sitasi Siap Pakai (Format IEEE) untuk Jurnal QoS Tambahan
- **D. Hui, W. S. Hoh, B. L. Ong, X. Zhu, dan S.-K. Yoon**, “Performance evaluation of Ryu, OpenDayLight and Floodlight controllers in diverse software-defined networking topologies,” *J. Adv. Res. Design*, vol. 132, no. 1, hlm. 103–114, Sep. 2025, doi: `10.37934/ard.132.1.103114`.
- **M. D. Ramdhani, B. Sugiarto, dan A. Rukmana**, “Simulasi jaringan SDN menggunakan controller RYU pada Mininet dengan 5 topologi jaringan,” *Jurnal FUSE – Teknik Elektro*, vol. 1, no. 2, hlm. 101–110, 2021, doi: `10.52434/jft.v1i2.1517`.
- **S. Fawzi dan N. M. Din**, “A Mininet emulation study for SDN fat tree data center sleep mode routing algorithms,” *Edelweiss Appl. Sci. Technol.*, vol. 8, no. 6, hlm. 8956–8967, 2024, doi: `10.55214/25768484.v8i6.3921`.
- **M. Tahir, S. H. Sugara, dan N. E. Harsiwi**, “Implementasi Quality of Service pada manajemen jaringan di SMKN Negeri 3 Bangkalan menggunakan teknologi OpenDaylight controller menggunakan metode HTB,” *Jurnal Ilmiah Edutic*, vol. 9, no. 1, hlm. 63–76, Nov. 2022, doi: `10.21107/edutic.v9i1.17094`.
- **I. P. Eka Pratama dan K. C. Bakkara**, “Pengujian QoS pada implementasi SDN berbasis Mininet dan OpenDaylight menggunakan topologi tree,” *Jurnal Sisfokom*, vol. 10, no. 2, hlm. 170–175, Jul. 2021, doi: `10.32736/sisfokom.v10i2.1141`.
- **S. Kaczmarek dan J. A. Litka**, “Impact of SDN controller's performance on Quality of Service,” *IEEE Access*, vol. 12, hlm. 8262–8282, 2024, doi: `10.1109/ACCESS.2024.3352433`.
- **S. Aouad, I. E. Meghrouni, Y. Sabri, A. Hilmani, dan A. Maizate**, “Quality of services in software defined networking: Challenges and controller placement problems,” *Indones. J. Electr. Eng. Comput. Sci. (IJEECS)*, vol. 33, no. 2, hlm. 951–959, Feb. 2024, doi: `10.11591/ijeecs.v33.i2.pp951-959`.
