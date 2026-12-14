# Implementation Plan: Persiapan Workspace Tugas Besar SDN

## Goal Description
Menyiapkan struktur workspace yang rapi, terdokumentasi, dan selaras dengan seluruh ketentuan pada [TUGAS BESAR SDN 23-GAB-02 GANJIL 2627.pptx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/references/TUGAS%20BESAR%20SDN%2023-GAB-02%20GANJIL%202627.pptx) serta [Template Laporan Tugas Besar SDN GANJIL 2627.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/references/template%20laporan/Template%20Laporan%20Tugas%20Besar%20SDN%20GANJIL%202627.docx).

Sesuai kesepakatan pada sesi diskusi, tahap ini **hanya berfokus pada persiapan workspace, panduan kerja, rekomendasi topologi, dan daftar referensi awal** — belum masuk ke penulisan kode simulasi Mininet/controller maupun pengujian.

---

## User Review Required

> [!IMPORTANT]
> **Keputusan Arsitektur & Lingkungan Kerja**
> - **Lingkungan Simulasi**: Skrip dan dokumentasi disiapkan di workspace Windows ini agar siap dijalankan pada **VM Linux (VirtualBox/VMware dengan Ubuntu/Mininet VM)**.
> - **OpenFlow Controller**: Direkomendasikan menggunakan **Ryu Controller (OpenFlow 1.3)** karena ringan di VM, berbasis Python, memiliki modul bawaan untuk topologi dengan jalur redundan (`simple_switch_stp_13`), serta paling banyak dirujuk pada literatur ilmiah SDN.
> - **Skenario Pengujian QoS** (disesuaikan dengan ketentuan PPT & Template DOCX):
>   1. **Skenario 1 (Baseline / Normal)**: 1 host client ke 1 host server tanpa beban tambahan.
>   2. **Skenario 2 (Background Traffic / Multi-Client)**: Penambahan client atau beban trafik latar untuk menguji degradasi QoS.
>   3. **Skenario 3 (Link Failure)**: Pemutusan salah satu link aktif pada topologi redundan untuk mengamati konvergensi dan dampak QoS.
>   *(Setiap skenario wajib diulang minimal **3 kali**, kemudian dirata-rata untuk parameter Delay, Throughput, Packet Loss, dan Jitter).*

---

## Proposed Changes

### 1. Struktur Direktori Workspace

Menyiapkan struktur folder berikut di `c:\Users\Pongo\Documents\SDN TUBES\`:

```text
SDN TUBES/
├── references/                 # [EXISTING] PPT instruksi & template laporan DOCX
├── docs/                       # Rekomendasi topologi, referensi IEEE, catatan pendaftaran judul
├── topology/                   # Skrip topologi Mininet (.py)
├── controller/                 # Aplikasi/konfigurasi Ryu Controller (.py)
├── scripts/                    # Skrip otomatisasi uji ping, iperf3, dump-flows, & olah grafik
├── results/
│   ├── raw/                    # Data mentah hasil ping, iperf3, dan packet capture (.txt/.json/.pcap)
│   └── processed/              # Tabel rekap rata-rata (.csv/.xlsx) dan grafik QoS (.png)
├── diagrams/                   # Gambar topologi asli, desain draw.io/Visio, screenshot pingall & dump-flows
├── report/                     # Draft & final paper konferensi IEEE (6–8 halaman)
├── slides/                     # Slide presentasi kelompok (15 menit + 5 menit tanya jawab)
└── submission/                 # Paket arsip akhir: TUBES_SDN_Kel<nomor>_<kode kelas>.zip
```

---

### 2. Dokumen Panduan & Referensi Awal

#### [NEW] [README.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/README.md)
Berisi panduan operasional lengkap bagi seluruh anggota kelompok:
- Ringkasan aturan wajib dari PPT & template laporan (min. 5 switch, `pingall`, `ovs-ofctl dump-flows`, QoS min. 3x pengulangan, paper 6–8 halaman, presentasi 15+5 menit).
- Alur kerja bertahap (Fase 1: Pendaftaran Topologi ke Dosen → Fase 2: Setup VM Mininet + Ryu → Fase 3: Implementasi & Pengujian QoS → Fase 4: Penulisan Paper IEEE → Fase 5: Presentasi & Pengumpulan ZIP).
- Panduan singkat persiapan environment VM Linux (Ubuntu, Mininet, Open vSwitch, Ryu, `iperf3`, `wireshark`/`tshark`).
- Checklist kesiapan pengumpulan berkas (`TUBES_SDN_Kel<nomor>_<kode kelas>.zip`) dan pembagian tugas anggota untuk lampiran.

#### [NEW] [topology_and_references.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/topology_and_references.md)
Berisi:
- **3 Kandidat Rekomendasi Topologi Open-Access (Bebas Paywall & Bisa Diunduh Langsung)** — semua memenuhi syarat **≥ 5 switch** dan memiliki sumber ilmiah + file dataset terbuka untuk didaftarkan ke dosen:
  1. **Abilene Network** (11 node switch, 14 link): File topologi `.graphml` / `.gml` tersedia bebas di mirror resmi *Internet Topology Zoo* (`github.com/sk2/topzoowebsite`) dan *SNDlib* (`sndlib.zib.de`), serta dibahas pada paper open-access `arXiv:2108.02434` (PDF gratis).
  2. **NSFNET Topology** (14 node switch, 21 link): Topologi riset SDN klasik yang dibahas lengkap beserta pengujian Mininet + OpenFlow + `iperf3` pada paper open-access `arXiv:2409.11732` (PDF gratis).
  3. **Topologi Ringkas 6–8 Switch dari Internet Topology Zoo** (mis. sub-topologi dari dataset terbuka `sk2/topzoowebsite` atau jaringan kampus/ISP open-access): lebih ringan dijalankan di VM dengan spesifikasi terbatas namun tetap memenuhi syarat minimal 5 switch dan skenario redundansi.
- **Template Tabel Pemetaan Node** (sesuai Tabel I pada template DOCX) yang siap diisi setelah kelompok memilih salah satu kandidat.
- **Daftar Referensi Awal Format IEEE (Semua Open-Access / Non-Paywalled)** (minimal 10 referensi, minimal 5 artikel jurnal/prosiding/preprint terbuka — lengkap dengan tautan unduh langsung ke PDF/dataset terbuka seperti arXiv, ACM/Stanford open PDFs, Topology Zoo mirror, SNDlib, dan standar QoS ITU-T / ETSI TIPHON untuk analisis pada Bagian IV.C).

#### [NEW] Placeholder `.gitkeep` pada folder kosong
Menambahkan `.gitkeep` pada `topology/`, `controller/`, `scripts/`, `results/raw/`, `results/processed/`, `diagrams/`, `report/`, `slides/`, dan `submission/` agar seluruh struktur direktori siap pakai.

---

## Verification Plan

### Automated Checks
- Menjalankan perintah PowerShell (`Get-ChildItem -Recurse`) untuk memastikan seluruh folder dan file dokumentasi terbuat sesuai struktur yang direncanakan tanpa mengubah isi folder `references/`.

### Manual Verification
- Memeriksa ulang isi `README.md` dan `docs/topology_and_references.md` terhadap seluruh poin pada PPT dan template DOCX:
  - Syarat topologi (≥ 5 switch, sumber jelas, pemetaan node).
  - Syarat simulasi (`pingall`, `ovs-ofctl dump-flows`).
  - Syarat QoS (Delay, Throughput, Packet Loss, Jitter; min. 3x pengulangan).
  - Syarat luaran (paper 6–8 halaman, min. 10 referensi / 5 jurnal-prosiding, format nama `.zip`).
