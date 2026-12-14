# Implementation Plan: Katalog Rekomendasi 10 Topologi SDN (Open-Access)

## Goal Description
Menyusun dokumen rekomendasi topologi jaringan SDN yang luas dan mendalam sebanyak **10 opsi (bebas paywall / open-access)** lintas domain — terdiri dari **3 Recommended**, **5 Alternative**, dan **2 Bonus/Niche** — agar kelompok memiliki dasar keputusan yang kuat serta cadangan anti-bentrok saat mendaftarkan sumber topologi ke dosen.

Setiap opsi akan dibahas secara rinci mencakup:
1. **Konsep & Karakteristik Arsitektur** (jumlah switch/link, tipe jaringan, pola konektivitas, sumber terbuka yang dapat diunduh).
2. **Kesesuaian untuk Skenario Pengujian QoS** (Baseline, Background Traffic / Multi-Client, Link Failure) di VM Linux + Mininet + Ryu (OpenFlow 1.3).
3. **Pros & Cons** berbasis kriteria seimbang (kemudahan di VM, kekayaan analisis paper 6–8 halaman, dan risiko bentrok dengan kelompok lain).
4. **Point Summary** per opsi.
5. **Matriks Perbandingan & Final Summary/Conclusion** di bagian akhir sebagai panduan pengambilan keputusan (termasuk strategi Plan A / Plan B / Plan C saat pendaftaran topik).

---

## User Review Required

> [!IMPORTANT]
> **Daftar 10 Kandidat Topologi Open-Access yang Diusulkan**
>
> | Kategori | # | Nama Topologi | Domain | Skala (Switch / Link) | Sumber Open-Access (Bebas Paywall) |
> | :--- | :-: | :--- | :--- | :--- | :--- |
> | **Recommended** | 1 | **Abilene Network** | WAN Riset (US Internet2) | 11 Switch / 14 Link | Topology Zoo GitHub (`Abilene.graphml`), SNDlib, `arXiv:2108.02434` |
> | **Recommended** | 2 | **Polska Telecom** | WAN Telekomunikasi Nasional | 12 Switch / 18 Link | SNDlib (`sndlib.zib.de`), `topohub` (`sndlib/polska`) |
> | **Recommended** | 3 | **Leaf-Spine (2×4 / 3×4)** | Data Center Modern | 6–7 Switch / 8–12 Link | `arXiv:2009.08492`, CORE Open PDF (`188177439.pdf`) |
> | **Alternative** | 4 | **NSFNET T3 Backbone** | WAN Riset Klasik | 14 Switch / 21 Link | `arXiv:2409.11732` (Mininet + OpenFlow + `iperf3`) |
> | **Alternative** | 5 | **Google B4 SD-WAN** | Production SDN WAN Nyata | 12 Switch / 19 Link | Jain et al. (SIGCOMM 2013, open PDF via repositori kampus/Semantic Scholar) |
> | **Alternative** | 6 | **Netrail Backbone** | Commercial Optical WAN | 7 Switch / 8 Link | Topology Zoo GitHub (`Netrail.graphml`) |
> | **Alternative** | 7 | **Atlanta Metro Network** | Metropolitan Area Network (MAN) | 15 Switch / 22 Link | SNDlib (`sndlib.zib.de`), `topohub` (`sndlib/atlanta`) |
> | **Alternative** | 8 | **AARNet Backbone** | National Research Network (AU) | 19 Switch / 24 Link | Topology Zoo GitHub (`Aarnet.graphml`) |
> | **Bonus / Niche** | 9 | **Fat-Tree ($k=4$)** | Data Center 3-Tier Clos | 20 Switch / 32 Link | Al-Fares et al. (SIGCOMM 2008, open PDF via Stanford/UCSD) |
> | **Bonus / Niche** | 10 | **IdREN / INHERENT** | Jaringan Riset Nasional Indonesia | 8–12 Switch (node kampus RI) | Jurnal Open-Access IJID (`doi:10.14421/ijid.2019.08104`), ETD UGM |

Silakan tinjau daftar 10 opsi di atas — beri tahu jika ada topologi tertentu yang ingin diganti sebelum saya menuliskan dokumen lengkap dan visualisasinya.

---

## Proposed Changes

### 1. Dokumen Katalog Rekomendasi Utama

#### [NEW] [topology_recommendations.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/topology_recommendations.md)
Dokumen analisis lengkap dengan struktur:
- **Bagian 1 — Metodologi & Kriteria Penilaian Seimbang**: Penjelasan bobot penilaian (Ringan di VM, Kekayaan Analisis Paper 6–8 hal, Peluang Anti-Bentrok, Ketersediaan Sumber Open-Access).
- **Bagian 2 — 3 Opsi Recommended** (Opsi 1–3): Penjelasan konsep arsitektur mendalam, cara kerja rute/redundansi di Ryu, analisis kecocokan 3 skenario QoS, daftar **Pros & Cons**, tautan unduh sumber, dan **Point Summary**.
- **Bagian 3 — 5 Opsi Alternative** (Opsi 4–8): Struktur lengkap yang sama (Konsep Detail, Skenario QoS, Pros & Cons, Tautan Sumber, **Point Summary**).
- **Bagian 4 — 2 Opsi Bonus / Niche** (Opsi 9–10): Struktur lengkap yang sama untuk arsitektur spesialis Data Center 3-tier dan konteks lokal Indonesia.
- **Bagian 5 — Matriks Perbandingan 10 Opsi**: Tabel ringkasan berdampingan (Domain, Switch/Link, Beban VM, Risiko Bentrok, Kekuatan Uji Failover, Kekuatan Analisis Paper, Tingkat Kesulitan Implementasi).
- **Bagian 6 — Final Summary & Conclusion**: Kesimpulan menyeluruh lintas semua rekomendasi + panduan keputusan cepat (**Plan A / Plan B / Plan C** berdasarkan situasi pendaftaran topik di kelas & spesifikasi VM kelompok).

---

### 2. Pembaruan Dokumentasi & Referensi Workspace

#### [MODIFY] [topology_and_references.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/topology_and_references.md)
- Menautkan langsung ke `docs/topology_recommendations.md` sebagai katalog lengkap 10 opsi.
- Memperluas daftar referensi awal format **IEEE (Open-Access)** agar mencakup paper pendukung tambahan dari opsi baru (Al-Fares 2008, Jain B4 2013, `arXiv:2009.08492`, CORE Segment Routing Leaf-Spine, IJID IdREN 2019, dan MDPI Telecom SDN QoS Survey).

#### [MODIFY] [README.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/README.md)
- Memperbarui peta struktur folder dan langkah Fase 1 agar merujuk ke `docs/topology_recommendations.md`.

---

### 3. Visualisasi Perbandingan Interaktif (Generative UI)

#### [NEW] Artifact `topology_matrix_explorer.html`
- Membuat widget HTML interaktif inline (`<= 450px` tinggi) untuk membandingkan 10 opsi topologi secara visual: filter berdasarkan kategori (**Recommended / Alternative / Bonus**), grafik/bar skor per kriteria (VM, Paper, Anti-Bentrok), serta ringkasan cepat Pros, Cons, dan Point Summary tiap opsi saat diklik.

---

## Verification Plan

### Automated Checks
- Menjalankan verifikasi struktur file via PowerShell (`Test-Path` & `Get-ChildItem docs/`) untuk memastikan seluruh dokumen tersimpan rapi dan tidak merusak folder `references/`.

### Manual Verification
- Memastikan seluruh 10 opsi memiliki:
  - Komposisi tepat **3 Recommended + 5 Alternative + 2 Bonus/Niche**.
  - Syarat wajib PPT terpenuhi (**≥ 5 switch**, sumber jelas & open-access/bebas paywall).
  - Konsep detail, Pros & Cons, dan **Point Summary** pada setiap opsi.
  - **Matriks Perbandingan** dan **Final Summary / Conclusion** di akhir dokumen.
