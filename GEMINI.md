---
description: Aturan permanen workspace Tugas Besar SDN Kelompok 2 (23-GAB-02) — pilihan topologi Leaf-Spine Opsi 4, guardrail sumber open-access & non-1:1, dan kebiasaan tooling Windows.
---

# Aturan Workspace — Tugas Besar SDN (Kelompok 2 — 23-GAB-02)

## 1. Konteks & Keputusan Arsitektur Terkunci
- **Identitas**: Kelompok 2 — Kelas `23-GAB-02` (6 anggota), Program Studi S1 Teknik Telekomunikasi, Telkom University Jakarta. Arsip pengumpulan akhir: `submission/TUBES_SDN_Kel2_23-GAB-02.zip`.
- **Topologi Terpilih (Opsi 4)**: **Leaf-Spine Data Center** berbasis *M. Sultan et al. (`arXiv:2009.08492`, 2020)* mengacu **Section III.A**: **5 Spine (`s1..s5`) × 3 Leaf (`s6..s8`) = 8 switch, 15 link** (*full bipartite mesh*) + **6 host (`h1..h6`, 2 host per Leaf)**. Wajib mendokumentasikan klarifikasi perbedaan *Fig. 1* (2 Leaf) vs *Section III.A* (3 Leaf) pada `report/tabel-1-pemetaan.md` dan Bagian III.A paper.
- **Lingkungan & Controller**: Penulisan skrip dan dokumentasi dilakukan di workspace Windows; eksekusi simulasi dijalankan di **VM Linux (VirtualBox/VMware)** memakai **Ryu Controller (`OpenFlow13`) + `simple_switch_stp_13`** (wajib STP karena *full bipartite mesh* memiliki loop Layer-2).
- **Dokumen Rujukan Workspace**: `README.md`, `docs/team_jobdesk_leaf_spine.md`, `docs/topology_and_references.md`, `docs/topology_recommendations.md`, `references/TUGAS BESAR SDN 23-GAB-02 GANJIL 2627.pptx`, dan `references/template laporan/Template Laporan Tugas Besar SDN GANJIL 2627.docx`.

## 2. Guardrail Sumber Referensi & Akurasi Ilmiah
- **Wajib Open-Access**: DILARANG merekomendasikan atau mencantumkan sumber referensi berbayar (*paywalled*) maupun di balik login.
- **Verifikasi Isi Asli (Anti-Snippet & Anti-Login-Wall)**: Jangan hanya mengandalkan ringkasan hasil pencarian web atau status `HTTP 200` (halaman login OJS dapat mengembalikan `200` dengan `<title>Login</title>`). Verifikasi isi PDF atau dataset asli terlebih dahulu sebelum menuliskan jumlah switch, jumlah link, controller, atau metrik QoS suatu paper.
- **Paper Rujukan *All-in-One***: Saat memilih atau merekomendasikan paper utama topologi SDN, utamakan satu paper yang sudah memuat topologi, emulator, dan evaluasi QoS secara utuh (tidak terpecah dari sumber terpisah).

## 3. Prinsip Non-1:1 Differentiation (Kontribusi Kelompok)
- Paper sumber (`arXiv:2009.08492`) adalah *baseline*, BUKAN untuk disalin 1:1. Pertahankan pembeda inti kelompok di kode, skenario pengujian, dan narasi paper:
  1. Migrasi controller **POX → Ryu OpenFlow 1.3 (`simple_switch_stp_13`)** beserta verifikasi `ovs-ofctl -O OpenFlow13 dump-flows`.
  2. Peningkatan dari 1 metrik prediksi *latency* menjadi **4 metrik QoS empiris lengkap** (`ping` Delay, `iperf3` TCP Throughput, `iperf3 -u` UDP Jitter & Packet Loss; minimal 3× run per skenario) yang dievaluasi terhadap **ITU-T G.114** dan **ETSI TS 101 329-5 (TIPHON)**.
  3. Skenario uji East-West terstruktur (`Baseline`, `Background Traffic` dengan opsi perbandingan *Tanpa QoS vs OVS HTB QoS Queue*, serta `Link/Spine Failure` + pengukuran *STP recovery time*).
  4. Pembakuan parameter `TCLink` (`bw`, `delay`) dan 6 host (`h1..h6`), tanpa *scope creep* menginstal pipeline Kafka / TensorFlow LSTM dari paper asli.
- Jangan menandai pendaftaran topologi selesai atau mengisi angka QoS sebelum ada konfirmasi pendaftaran dosen dan log mentah nyata di `results/raw/`.

## 4. Kebiasaan Tooling Host Windows
- Untuk membaca isi file `.pptx` atau `.docx` di host Windows, gunakan PowerShell `.NET System.IO.Compression.FileSystem` + `[xml]` (jangan mengasumsikan `python`, `pypdf`, atau `fitz` terpasang di host Windows).
- Untuk membaca file `.pdf`, gunakan tool `read_file` secara langsung.
