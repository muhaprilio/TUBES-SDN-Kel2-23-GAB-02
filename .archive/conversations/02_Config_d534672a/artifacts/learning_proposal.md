# Learning Proposal: Persiapan Tugas Besar SDN

Usulan ini merangkum pola kerja, koreksi pengguna, dan keputusan arsitektur yang perlu disimpan secara permanen dari percakapan [Persiapan Tugas Besar SDN](conversation://86d14273-fc12-4492-ac5a-e31234e3ca70) ke dalam konfigurasi workspace `c:\Users\Pongo\Documents\SDN TUBES`.

> [!IMPORTANT]
> Belum ada file konfigurasi workspace (`GEMINI.md` atau `.agent/skills/*/SKILL.md`) yang diubah pada tahap ini. Perubahan baru akan diterapkan setelah Anda meninjau dan menyetujui proposal ini.

---

## 1. Ringkasan Temuan dari Percakapan

Dari analisis percakapan [Persiapan Tugas Besar SDN](conversation://86d14273-fc12-4492-ac5a-e31234e3ca70), ditemukan **4 perilaku & batasan penting** yang sebelumnya belum terekam dalam rule atau skill workspace:

1. **Koreksi Sumber Open-Access & Verifikasi Isi PDF Asli**
   - Pengguna secara eksplisit melarang sumber berbayar (*paywalled*) agar seluruh referensi bisa diakses dan diunduh langsung.
   - Pada proses verifikasi, sejumlah tautan sempat gagal (`404`, `403`), sementara beberapa halaman login OJS mengembalikan `HTTP 200` dengan `<title>Login</title>`. Selain itu, ringkasan hasil pencarian web sempat meleset dari isi PDF asli (mis. *Tahir et al., 2022* ternyata di Mininet hanya memakai 1 OVS switch + Throughput TCP; *Sultan et al., 2020* `Fig. 1` menggambar 2 Leaf sedangkan `Section III.A` menyebut 5 Spine × 3 Leaf = 8 switch; `Netrail.graphml` memiliki 10 link bukan 8 link).
   - **Akar masalah**: Status HTTP atau cuplikan search tidak cukup untuk memvalidasi paper ilmiah; isi PDF/dataset asli harus diverifikasi langsung.

2. **Koreksi Prinsip Referensi *All-in-One* & Non-1:1 Differentiation**
   - Pengguna mengoreksi agar paper rujukan bersifat *all-in-one* (dalam satu paper sudah membahas topologi, emulator, dan QoS, bukan dipecah dari sumber terpisah), sekaligus menegaskan bahwa paper referensi **bukan untuk disalin 1:1** — kelompok harus menambahkan pembeda nyata (minimal 3 peningkatan di QoS/controller/skenario/standar) sebagai kontribusi utama.

3. **Keputusan Arsitektur Terkunci (Opsi 4 — Leaf-Spine)**
   - **Kelompok 2 — Kelas `23-GAB-02` (6 anggota)** memilih **Opsi 4 — Leaf-Spine Data Center** (*M. Sultan et al., 2020*, `arXiv:2009.08492`) mengacu **Section III.A**: **5 Spine (`s1..s5`) × 3 Leaf (`s6..s8`) = 8 switch, 15 link** (*full bipartite mesh*) + **6 host (`h1..h6`, 2 host per Leaf)**.
   - Simulasi dijalankan di **VM Linux (VirtualBox/VMware)** memakai **Ryu Controller (`OpenFlow13`) + `simple_switch_stp_13`** (wajib STP karena *full bipartite mesh* ber-loop Layer-2), dengan paket pembeda:
     - Migrasi controller **POX → Ryu OpenFlow 1.3 (`simple_switch_stp_13`)** + bukti `ovs-ofctl dump-flows`.
     - Peningkatan dari 1 metrik prediksi *latency* → **4 metrik QoS empiris lengkap** (`ping` Delay, `iperf3` TCP Throughput, `iperf3 -u` UDP Jitter & Packet Loss; minimal 3× run) dievaluasi terhadap **ITU-T G.114** dan **ETSI TS 101 329-5 (TIPHON)**.
     - Skenario uji East-West terstruktur (`Baseline`, `Background Traffic` dengan opsi perbandingan *Tanpa QoS vs OVS HTB QoS Queue*, serta `Link/Spine Failure` + pengukuran *STP recovery time*).
     - Pembakuan parameter `TCLink` (`bw`, `delay`) & 6 host (`h1..h6`), tanpa *scope creep* menginstal pipeline Kafka / TensorFlow LSTM dari paper asli.

4. **Kebiasaan Tooling Host Windows**
   - Pada host Windows workspace ini, `python`, `pypdf`, dan `fitz` tidak selalu tersedia. Pembacaan `.pptx` dan `.docx` berhasil secara deterministik menggunakan PowerShell `.NET System.IO.Compression.FileSystem` + `[xml]`, sedangkan pembacaan `.pdf` dilakukan langsung dengan tool `read_file`.

---

## 2. Klasifikasi & Kepatuhan Skema (`agy-customizations`)

Mengacu pada [agy-customizations](file:///C:/Users/Pongo/.gemini/antigravity/builtin/skills/agy-customizations/SKILL.md) dan panduan [rules.md](file:///C:/Users/Pongo/.gemini/antigravity/builtin/skills/agy-customizations/docs/rules.md) serta [skills.md](file:///C:/Users/Pongo/.gemini/antigravity/builtin/skills/agy-customizations/docs/skills.md):

| Target File | Aksi | Jenis | Alasan Klasifikasi | Kepatuhan Batas Ukuran |
| :--- | :--- | :--- | :--- | :--- |
| [GEMINI.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/GEMINI.md) | **CREATE** | Workspace Rule (`always_on`) | Aturan lintas-percakapan: identitas kelompok, pilihan topologi Leaf-Spine Opsi 4 terkunci, guardrail open-access & non-1:1, serta kebiasaan tooling Windows | ~2,5 KB (jauh di bawah batas 24 KB per file & anggaran global 20.000 token) |
| [mininet-topo-builder/SKILL.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/.agent/skills/mininet-topo-builder/SKILL.md) | **UPDATE** | Skill | Menambahkan acuan default Opsi 4 Leaf-Spine (8 switch, 15 link, 6 host), kewajiban STP (`simple_switch_stp_13`) + jeda konvergensi untuk topologi ber-loop, `TCLink` eksplisit, dan klarifikasi `Fig. 1` vs `Section III.A` di Tabel I | ~65 baris (ringkas, *progressive disclosure*) |
| [qos-bench-analyzer/SKILL.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/.agent/skills/qos-bench-analyzer/SKILL.md) | **UPDATE** | Skill | Mendukung skenario diferensiasi (3 skenario standar maupun 4 skenario 2A Tanpa QoS vs 2B OVS HTB QoS Queue), log *STP recovery time* (`ping -i 0.2`), serta perbandingan 2A vs 2B + ITU-T/TIPHON di Bagian IV.C | ~68 baris (ringkas, *progressive disclosure*) |
| [ieee-paper-drafter/SKILL.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/.agent/skills/ieee-paper-drafter/SKILL.md) | **UPDATE** | Skill | Menambahkan guardrail verifikasi isi PDF open-access (anti-snippet/login-wall), kewajiban menonjolkan pembeda non-1:1 vs paper referensi (`arXiv:2009.08492`) di Bagian I/II.D/III.A/IV.C, dan rujukan `docs/team_jobdesk_leaf_spine.md` untuk Lampiran A | ~68 baris (ringkas, *progressive disclosure*) |

*(Catatan: [submission-auditor/SKILL.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/.agent/skills/submission-auditor/SKILL.md) tidak perlu diubah karena ke-5 gerbang auditnya sudah sesuai dengan struktur workspace.)*

---

## 3. Rancangan Teks & Diff Persis yang Diusulkan

### 3.1 `[NEW]` `GEMINI.md`

```markdown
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
```

---

### 3.2 `[MODIFY]` `.agent/skills/mininet-topo-builder/SKILL.md`

```diff
--- a/.agent/skills/mininet-topo-builder/SKILL.md
+++ b/.agent/skills/mininet-topo-builder/SKILL.md
@@ -10,10 +10,11 @@
 # Input Gate (Wajib Ada Sebelum Eksekusi)
 Jika salah satu item berikut belum diberikan pengguna, **BERHENTI dan tanyakan terlebih dahulu** sebelum menulis kode:
 1. **Sumber Topologi:** Nama jaringan nyata atau sitasi jurnal/prosiding (lihat katalog kandidat di `docs/topology_recommendations.md` & `docs/topology_and_references.md`), serta konfirmasi bahwa topologi sudah didaftarkan ke dosen.
+   - *Catatan pilihan aktif workspace*: **Opsi 4 — Leaf-Spine Data Center** (*Sultan et al.*, `arXiv:2009.08492`, 2020) dengan draf pemetaan awal di `docs/topology_and_references.md` (Bagian 2) dan `docs/team_jobdesk_leaf_spine.md`. Tetap konfirmasi status pendaftaran ke dosen dan spesifikasi VM sebelum menghasilkan kode final.
 2. **Daftar Node & Link Asli:** Nama kota/router asli, koneksi antar-node, serta parameter link (bandwidth/delay) jika tersedia.
 3. **Pilihan Controller & Versi OpenFlow:** Misal Ryu (direkomendasikan di workspace, gunakan `simple_switch_stp_13` jika topologi memiliki loop/jalur redundan), POX, ONOS, atau Floodlight (default OpenFlow: `OpenFlow13` jika tidak disebutkan).
 4. **Spesifikasi Lingkungan:** OS/VM, versi Mininet, versi Open vSwitch (OVS), dan versi controller (untuk Tabel II).
 
 # Prosedur Eksekusi Deterministik
 1. **Validasi Batas Switch:**
    - Hitung jumlah switch rancangan. Jumlah switch WAJIB >= 5 (belum termasuk host).
@@ -24,18 +25,21 @@
    - Pastikan tidak ada perbedaan nama antara diagram rancangan (`diagrams/`) dan skrip Python.
 3. **Generasi Skrip Mininet (`topology/custom_topo.py`) & Controller (`controller/`):**
    - Gunakan `mininet.topo.Topo`, `TCLink` (agar parameter `bw`, `delay`, `loss` aktif), `OVSSwitch`, dan `RemoteController` (`ip='127.0.0.1'`, `port=6653` atau `6633` sesuai controller).
+   - Tetapkan parameter `TCLink` (`bw`, `delay`) secara eksplisit agar kongesti East-West dapat diamati, dan wajib gunakan Ryu `simple_switch_stp_13` (atau controller custom anti-loop) untuk topologi *full bipartite mesh* / ber-loop seperti Leaf-Spine 5×3.
    - Sertakan fungsi `run()` yang mengeksekusi `CLI(net)` serta blok `topos = {'custom': (lambda: CustomTopo())}` agar bisa dipanggil lewat `mn --custom`.
    - Jika memakai controller custom (mis. skrip Ryu di `controller/ryu_controller.py`), tuliskan file controller terpisah di folder `controller/` dengan komentar alur packet-in dan pemasangan flow rule.
 4. **Generasi Tabel I & Tabel II:**
    - Simpan draft Tabel I ke `report/tabel-1-pemetaan.md` dengan kolom baku:
      `| Node pada topologi asli | Switch/host Mininet | Keterangan |`
-   - Cantumkan alasan setiap penyesuaian (mis. dipertahankan, digabung, atau host tambahan).
+   - Cantumkan alasan setiap penyesuaian dan klarifikasi sumber bila ada (mis. dipertahankan, digabung, host tambahan `h1..h6`, atau klarifikasi *Fig. 1* 2-Leaf vs *Section III.A* 3-Leaf pada Leaf-Spine).
    - Simpan draft Tabel II ke `report/tabel-2-lingkungan.md` dengan kolom baku:
      `| Komponen | Spesifikasi |` (OS/VM, Mininet, Open vSwitch, Controller, Alat ukur).
 5. **Generasi Perintah Verifikasi CLI:**
    - Berikan blok perintah siap salin untuk:
      a. Menyalakan controller di Terminal 1 (mis. `ryu-manager controller/ryu_controller.py` atau `ryu-manager ryu.app.simple_switch_stp_13`).
      b. Menjalankan topologi Mininet di Terminal 2 (`sudo python3 topology/custom_topo.py`).
-     c. Uji konektivitas di prompt `mininet>`: `pingall`.
+     c. Tunggu konvergensi STP (~30–45 detik atau cek status port OVS) jika memakai `simple_switch_stp_13`, lalu uji konektivitas di prompt `mininet>`: `pingall`.
      d. Dump flow table di Terminal 3 untuk setiap switch: `sudo ovs-ofctl -O OpenFlow13 dump-flows s1` (ulangi untuk semua switch utama) dan simpan output ke `results/raw/flow_table.txt`.
```

---

### 3.3 `[MODIFY]` `.agent/skills/qos-bench-analyzer/SKILL.md`

```diff
--- a/.agent/skills/qos-bench-analyzer/SKILL.md
+++ b/.agent/skills/qos-bench-analyzer/SKILL.md
@@ -10,7 +10,7 @@
 # Input Gate (Wajib Ada Sebelum Eksekusi)
 Tentukan mode kerja terlebih dahulu:
-- **Mode A (Persiapan & Skrip Uji):** Wajib tahu daftar skenario (default workspace: Skenario 1 Baseline/Normal, Skenario 2 Background Traffic/Multi-Client, Skenario 3 Link Failure), host Server & Client, durasi uji (detik), dan target bandwidth UDP untuk uji jitter & packet loss.
+- **Mode A (Persiapan & Skrip Uji):** Wajib tahu daftar skenario (mendukung 3 skenario standar maupun 4 skenario diferensiasi: Skenario 1 Baseline/Normal, Skenario 2A Background Traffic Tanpa QoS, Skenario 2B Background Traffic + OVS HTB QoS Queue [opsional], dan Skenario 3 Link/Spine Failure + pengukuran *STP recovery time*), host Server & Client, durasi uji (detik), dan target bandwidth UDP untuk uji jitter & packet loss.
 - **Mode B (Parsing, Grafik & Analisis):** Wajib ada file log mentah di folder `results/raw/` minimal 3 pengulangan (`run1`, `run2`, `run3`) per skenario. **Jika file belum ada, BERHENTI dan minta pengguna menjalankan Mode A terlebih dahulu.**
 
 # Prosedur Eksekusi Deterministik
@@ -19,6 +19,7 @@
 1. Buat skrip pengujian di `scripts/run_qos_tests.py` (atau `.sh`) dengan konvensi penamaan log baku di `results/raw/`:
    - `results/raw/<skenario>_ping_run<1|2|3>.txt`
    - `results/raw/<skenario>_iperf_tcp_run<1|2|3>.txt` (untuk Throughput)
    - `results/raw/<skenario>_iperf_udp_run<1|2|3>.txt` (untuk Jitter & Packet Loss)
+   - `results/raw/<skenario>_recovery_ping_run<1|2|3>.txt` (opsional, untuk mencatat *STP recovery time* via `ping -i 0.2` saat link/spine failure)
 2. Pastikan setiap skenario dijalankan **minimal 3 kali pengulangan** dengan jeda cooldown 3–5 detik antar-run agar buffer bersih.
 3. Dokumentasikan perintah persis, durasi, jumlah paket `ping` (mis. `-c 30` atau `-c 50`), dan peran server/client untuk bahan Bagian III.C.
@@ -42,8 +43,9 @@
    - Spesifikasi wajib: resolusi `300 DPI`, label sumbu berbahasa Indonesia lengkap dengan satuan, nilai angka ditampilkan di atas setiap batang, simpan ke `results/processed/grafik_<parameter>.png`.
 5. **Penyusunan Poin Analisis (Bagian IV.C):**
    - Bandingkan performa antarskenario secara kuantitatif (persentase naik/turun).
+   - Jika Skenario 2A (Tanpa QoS) dan 2B (OVS HTB QoS Queue) dijalankan, soroti perbandingan efektivitas antrean QoS serta dampak *STP recovery time* pada Skenario 3.
    - Kaitkan angka dengan karakteristik topologi (jumlah hop, bottleneck link, mekanisme instalasi flow rule OpenFlow).
-   - Bandingkan hasil dengan ambang batas standar QoS (mis. ITU-T G.114 atau ETSI TS 101 329-5 TIPHON; cek daftar referensi di `docs/topology_and_references.md`) dan tandai sumber standar dengan `[PERLU VERIFIKASI REFERENSI]` jika belum ada di daftar pustaka.
+   - Petakan dan bandingkan hasil dengan kategori standar **ITU-T G.114** dan **ETSI TS 101 329-5 (TIPHON)** (sudah tersedia di `docs/topology_and_references.md`), dan tandai sumber standar lain dengan `[PERLU VERIFIKASI REFERENSI]` jika belum ada di daftar pustaka.
```

---

### 3.4 `[MODIFY]` `.agent/skills/ieee-paper-drafter/SKILL.md`

```diff
--- a/.agent/skills/ieee-paper-drafter/SKILL.md
+++ b/.agent/skills/ieee-paper-drafter/SKILL.md
@@ -22,22 +22,23 @@
    - Abstrak: **150–250 kata**, tepat **1 paragraf**. Wajib memuat: latar belakang singkat, topologi & sumbernya, metode (Mininet, controller, skenario), angka hasil utama QoS, dan kesimpulan.
    - Kata kunci: **4–6 frasa** dipisahkan koma.
 3. **Bagian I. Pendahuluan:**
-   - Latar belakang (dengan sitasi `[1]`, `[2]`), rumusan masalah, tujuan pengujian, kontribusi kelompok, dan susunan paper ("Bagian II membahas..., Bagian III...").
+   - Latar belakang (dengan sitasi `[1]`, `[2]`), rumusan masalah, tujuan pengujian, kontribusi pembeda kelompok terhadap paper referensi *baseline* (prinsip non-1:1), dan susunan paper ("Bagian II membahas..., Bagian III...").
 4. **Bagian II. Tinjauan Pustaka:**
    - `A. Software Defined Network dan OpenFlow` (pemisahan control/data plane, controller, OpenFlow).
    - `B. Mininet dan Controller` (Mininet sebagai emulator + controller yang dipakai).
    - `C. Parameter QoS`: cantumkan persamaan bernomor `(1)`, `(2)`, `(3)` beserta definisi variabel dan jitter; rujuk di teks sebagai `persamaan (1)` dst.
-   - `D. Penelitian Terkait`: ringkas 3–5 penelitian sejenis (topologi, controller, parameter, hasil; lihat katalog di `docs/topology_and_references.md`) lalu jelaskan celah/perbedaan dengan pekerjaan Kelompok 2.
+   - `D. Penelitian Terkait`: ringkas 3–5 penelitian sejenis (topologi, controller, parameter, hasil; lihat katalog di `docs/topology_and_references.md`) lalu jelaskan celah/perbedaan konkret Kelompok 2 terhadap paper referensi utama (mis. migrasi POX → Ryu OF1.3 STP, 4 metrik QoS empiris + TIPHON, OVS HTB/Failover, pendekatan deterministik ringan tanpa Kafka/LSTM).
 5. **Bagian III. Perancangan dan Metodologi:**
-   - `A. Sumber dan Rancangan Topologi`: sumber `[n]`, alasan pemilihan, rujukan `Gbr. 1` (asli di `diagrams/gbr1_asli.png`), `Gbr. 2` (rancangan di `diagrams/gbr2_rancangan.png`), dan `Tabel I` (`report/tabel-1-pemetaan.md`).
+   - `A. Sumber dan Rancangan Topologi`: sumber `[n]`, alasan pemilihan, klarifikasi penyesuaian dari sumber asli (mis. *Fig. 1* 2-Leaf vs *Section III.A* 3-Leaf + 6 host & parameter `TCLink`), rujukan `Gbr. 1` (asli di `diagrams/gbr1_asli.png`), `Gbr. 2` (rancangan di `diagrams/gbr2_rancangan.png`), dan `Tabel I` (`report/tabel-1-pemetaan.md`).
    - `B. Lingkungan Pengujian`: rujukan `Tabel II` (`report/tabel-2-lingkungan.md`).
    - `C. Skenario Pengujian`: host server/client, perintah, durasi, minimal 3x pengulangan, variasi skenario.
 6. **Bagian IV. Hasil dan Pembahasan:**
    - `A. Pengujian Konektivitas dan Flow Table`: penjelasan isi screenshot `pingall` (`diagrams/pingall.png`) dan `ovs-ofctl dump-flows` (`diagrams/dump_flows.png`).
    - `B. Hasil Pengukuran QoS`: rujukan `Tabel III` (`report/tabel-3-qos.md`) dan grafik per parameter (`results/processed/grafik_<parameter>.png`).
-   - `C. Analisis`: perbandingan antarskenario, kaitan dengan topologi, perbandingan dengan standar QoS.
+   - `C. Analisis`: perbandingan antarskenario, kaitan dengan topologi, perbandingan dengan standar QoS (ITU-T G.114 / ETSI TIPHON), serta perbandingan terhadap temuan paper *baseline*.
 7. **Bagian V. Kesimpulan:**
    - Jawab langsung tujuan di Bagian I disertai angka hasil utama, tutup dengan saran pengembangan konkret.
 8. **Referensi (Gaya IEEE):**
    - Urut sesuai kemunculan di teks (`[1]`, `[2]`, ...).
    - Minimal **10 referensi**, dengan minimal **5 artikel jurnal/prosiding** (termasuk sumber topologi; rujuk daftar terverifikasi pada `docs/topology_and_references.md`).
 9. **Lampiran:**
-   - `A. Pembagian Tugas Anggota` (tabel 6 anggota Kelompok 2).
+   - `A. Pembagian Tugas Anggota` (tabel 6 anggota Kelompok 2; lihat draf peran pada `docs/team_jobdesk_leaf_spine.md`).
    - `B. Berkas Pendukung` (`TUBES_SDN_Kel2_23-GAB-02.zip` di folder `submission/`).
    - `C. Pernyataan Penggunaan Alat Bantu AI` (dirangkum dari `report/ai-usage-log.md`).
 
 # Guardrails (Larangan Keras)
 - DILARANG memasukkan sitasi, gambar, atau singkatan yang belum dijelaskan di dalam Abstrak.
-- DILARANG mengarang judul paper, nama penulis, tahun, atau DOI. Jika referensi belum diverifikasi pengguna, tulis `[PERLU VERIFIKASI REFERENSI: topik X]`.
+- DILARANG mengarang judul paper, nama penulis, tahun, atau DOI, serta DILARANG memakai sumber berbayar (*paywalled*) atau menyalin klaim jumlah switch/metrik dari snippet pencarian tanpa mengecek isi PDF asli. Jika referensi belum diverifikasi pengguna, tulis `[PERLU VERIFIKASI REFERENSI: topik X]`.
 - DILARANG membuat narasi terlalu panjang hingga melewati target **6–8 halaman** (jaga total draf teks di kisaran 3.000–4.500 kata).
 - DILARANG membiarkan gambar, tabel, atau persamaan tidak dirujuk di dalam paragraf.
```

---

## 4. Pertanyaan Konfirmasi Sebelum Eksekusi

1. Apakah seluruh 4 perubahan di atas (1 rule baru [GEMINI.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/GEMINI.md) + pembaruan 3 skill) sudah sesuai dan disetujui untuk diterapkan?
2. Untuk **Skenario 2B (OVS HTB QoS Queue)**, apakah ingin dicantumkan sebagai **skenario default aktif** (4 baris di Tabel III: *Baseline*, *BG Tanpa QoS*, *BG + OVS HTB*, *Link/Spine Failure*) atau tetap berstatus **opsional** di `GEMINI.md` dan `qos-bench-analyzer`?
