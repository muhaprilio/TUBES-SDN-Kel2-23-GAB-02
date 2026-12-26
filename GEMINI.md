---
description: Aturan permanen workspace Tugas Besar SDN Kelompok 2 (23-GAB-02) — pilihan topologi Leaf-Spine Opsi 4, guardrail sumber open-access & non-1:1, dan kebiasaan tooling Windows.
---

# Aturan Workspace — Tugas Besar SDN (Kelompok 2 — 23-GAB-02)

## 1. Konteks & Keputusan Arsitektur Terkunci
- **Identitas**: Kelompok 2 — Kelas `23-GAB-02` (6 anggota), Program Studi S1 Teknik Telekomunikasi, Telkom University Jakarta. Arsip pengumpulan akhir: `submission/TUBES_SDN_Kel2_23-GAB-02.zip`.
- **Topologi Terpilih (Opsi 4)**: **Leaf-Spine Data Center** berbasis *M. Sultan et al. (`arXiv:2009.08492`, 2020)* mengacu **Section III.A & IV** (disesuaikan menjadi **4 Spine `s1..s4` × 3 Leaf `s5..s7` = 7 switch, 12 link** *full bipartite mesh* + **6 host `h1..h6`, 2 host per Leaf**). Wajib mendokumentasikan klarifikasi perbedaan *Fig. 1* (2 Leaf) vs *Section III.A* (3 Leaf) dan penyederhanaan 1 Spine (`switch4`, Sec. IV) pada `report/tabel-1-pemetaan.md` dan Bagian III.A paper.
- **Lingkungan & Controller**: Penulisan skrip dan dokumentasi dilakukan di workspace Windows; eksekusi simulasi dijalankan di **VM Linux (VirtualBox/VMware)** memakai **POX Controller (`OpenFlow10`, port `6633`)** dengan modul `openflow.discovery`, `openflow.spanning_tree --no-flood --hold-down`, dan `forwarding.l2_learning` (wajib STP karena *full bipartite mesh* memiliki loop Layer-2).
- **Dokumen Rujukan Workspace**: `README.md`, `docs/team_jobdesk_leaf_spine.md`, `docs/topology_and_references.md`, `docs/topology_recommendations.md`, `references/TUGAS BESAR SDN 23-GAB-02 GANJIL 2627.pptx`, dan `references/template laporan/Template Laporan Tugas Besar SDN GANJIL 2627.docx`.

## 2. Guardrail Sumber Referensi & Akurasi Ilmiah
- **Wajib Open-Access**: DILARANG merekomendasikan atau mencantumkan sumber referensi berbayar (*paywalled*) maupun di balik login.
- **Verifikasi Isi Asli (Anti-Snippet & Anti-Login-Wall)**: Jangan hanya mengandalkan ringkasan hasil pencarian web atau status `HTTP 200` (halaman login OJS dapat mengembalikan `200` dengan `<title>Login</title>`). Verifikasi isi PDF atau dataset asli terlebih dahulu sebelum menuliskan jumlah switch, jumlah link, controller, atau metrik QoS suatu paper.
- **Paper Rujukan *All-in-One***: Saat memilih atau merekomendasikan paper utama topologi SDN, utamakan satu paper yang sudah memuat topologi, emulator, dan evaluasi QoS secara utuh (tidak terpecah dari sumber terpisah).

## 3. Prinsip Non-1:1 Differentiation (Kontribusi Kelompok)
- Paper sumber (`arXiv:2009.08492`) adalah *baseline*, BUKAN untuk disalin 1:1. Pertahankan pembeda inti kelompok di kode, skenario pengujian, dan narasi paper:
  1. **POX OpenFlow 1.0 Deterministik + STP Anti-Loop** (`openflow.discovery`, `openflow.spanning_tree --no-flood --hold-down`, `forwarding.l2_learning`) beserta verifikasi `ovs-ofctl -O OpenFlow10 dump-flows`, tanpa *overhead* pipeline Kafka / TensorFlow LSTM dari paper asli.
  2. Peningkatan dari 1 metrik prediksi *latency* menjadi **4 metrik QoS empiris terukur** (`ping` **Delay** *One-Way* = `RTT_avg / 2`, `iperf3` TCP **Throughput**, `iperf3 -u` UDP **Jitter & Packet Loss**; minimal 3× run per skenario melalui `scripts/run_qos_tests.py` atau manual `mininet>`) yang dievaluasi terhadap standar **ITU-T G.114** & **ETSI TS 101 329-5 (TIPHON)**, dilengkapi analisis paket OpenFlow 1.0 di **Wireshark** (`pingall` tetap dipakai untuk verifikasi konektivitas `0% dropped`).
  3. Skenario uji East-West terstruktur (**3 Skenario Wajib**: `Baseline`, `Background Traffic` paralel East-West, serta `Link/Spine Failure` `link s5 s1 down` + uji QoS pasca-failover).
  4. Pembakuan topologi **4 Spine × 3 Leaf (7 switch, 12 link)**, parameter `TCLink` (`100 Mbps, 2 ms` fabric; `100 Mbps, 1 ms` access), dan 6 host (`h1..h6`) untuk pengujian East-West.
- Jangan menandai pendaftaran topologi selesai atau mengisi angka QoS sebelum ada konfirmasi pendaftaran dosen dan log mentah nyata di `results/raw/`.

## 4. Kebiasaan Tooling Host Windows
- Untuk membaca isi file `.pptx` atau `.docx` di host Windows, gunakan PowerShell `.NET System.IO.Compression.FileSystem` + `[xml]` (jangan mengasumsikan `python`, `pypdf`, atau `fitz` terpasang di host Windows).
- Untuk membaca file `.pdf`, gunakan tool `read_file` secara langsung.
