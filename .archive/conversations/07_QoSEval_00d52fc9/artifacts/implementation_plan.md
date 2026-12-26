# Implementation Plan — Penyuntingan Prosa Akademik (`/sitaka-polish`) Berbasis Peta Sorotan GPTZero via `/swarm` 2 Worker

## Goal Description

Menyunting kualitas prosa akademik Bahasa Indonesia (`--preset akademik`) secara terarah pada bagian prosa tubuh [draft-paper-final-clean.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/draft-paper-final-clean.md) yang disorot kuning/oranye pada laporan pemeriksaan GPTZero lampiran, agar alur kalimatnya lebih lugas, variatif, dan alami layaknya mahasiswa teknik yang menguasai eksperimennya sendiri.

- **Prinsip editorial**: Murni penyuntingan kualitas prosa sesuai aturan `/sitaka-polish` (penghilangan pola *textbook opener*, deret pembuka subjek beruntun `S-S-S`, triplet mekanis `D3`, dan kepadatan telegrafis) — **bukan** *detector gaming*, **tanpa** menyisipkan *typo* palsu, dan dengan **paritas 100%** atas seluruh fakta, angka empiris sesi 21 Desember 2026, sitasi `[1]–[14]`, marker gambar/persamaan, serta tata letak IEEE 8 halaman A4.
- **Keluaran non-destruktif**:
  - [draft-paper-final-v3.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/draft-paper-final-v3.md) (`LF`-only)
  - [Laporan_SDN_Kel2_23-GAB-02-v3.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Laporan_SDN_Kel2_23-GAB-02-v3.docx) (tepat 8 halaman A4; `Referensi [14]` berakhir di halaman 7, `LAMPIRAN A–C` utuh di halaman 8)
  - Pembaruan 1 baris jujur pada [ai-usage-log.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/ai-usage-log.md)

---

## User Review Required

> [!IMPORTANT]
> **Keputusan Terkunci dari `/grill-me`:**
> 1. **Batas penyuntingan non-sorotan**: Ketat hanya pada **±36 kalimat prosa tubuh yang disorot** (15 area), dengan toleransi perapihan kecil kata sambung awal kalimat tetangga bila transisinya patah — **tanpa** mengubah isi kalimat putih/hijau.
> 2. **Bab I daftar 4 pembeda utama**: Dilebur dari daftar bernomor `1–4` menjadi **satu paragraf prosa mengalir** agar pola enumerasi nominalisasi seragam (`D3`/`D6`) hilang, sambil mempertahankan 100% substansi empat kontribusi Non-1:1 serta sitasi `[2]` dan `[3]`.
> 3. **Model & verifikasi `builder-verifier`**: Dipin ke **`Gemini Neon (High)`** disertai cek jumlah halaman/teks per halaman via `pymupdf` **dan** inspeksi visual PNG halaman 7–8 (memastikan `Referensi [14]` berakhir di halaman 7 dan `LAMPIRAN A–C` utuh di halaman 8).
> 4. **Arsitektur `/swarm`**: Tepat **2 worker** (`prose-editor` pada `Claude Opus 5.5 (Medium)` dan `builder-verifier` pada `Gemini Neon (High)`), tanpa memecah per bab dan tanpa worker tambahan.

> [!NOTE]
> Sebelum men-spawn `prose-editor`, koordinator akan memeriksa ketersediaan dan kuota model `Claude Opus 5.5 (Medium)` melalui `swarm{action:"models", all:true}` agar nama model yang dipin valid. Jika terjadi kendala nama/kuota model pada saat eksekusi, koordinator akan melapor kepada Anda terlebih dahulu sebelum mengganti model.

---

## Baseline Diagnostics & GPTZero Highlight Map

### 1. Baseline `sitaka_metrics.py --preset akademik` (`report/draft-paper-final-clean.md`)

| Metrik | Baseline | Target (`akademik`) | Status |
| :--- | :---: | :---: | :--- |
| Jumlah kata / kalimat | `3.720` / `190` | — | Acuan |
| Rerata panjang kalimat | `19,6` | `14–20` | LULUS (dekat batas atas) |
| Simpangan baku panjang kalimat | `7,3` | `min 6,4` | LULUS |
| Kalimat `>= 28` kata (%) | `11,6%` | `maks 20%` | LULUS |
| Koordinasi pada kalimat panjang | `0,82` | `maks 1,5` | LULUS |
| Konektor per 100 kata | `0,08` | `maks 0,4` | LULUS |
| Verba ringan per 100 kata | `0,00` | `maks 0,4` | LULUS |
| Enumerasi *seperti* per 1.000 kata | `0,00` | `maks 1` | LULUS |
| `merupakan` per 1.000 kata | `0,00` | `maks 4` | LULUS |
| Em dash & en dash | `5` | `maks 0` | 4 wajib template/ref (`Kelompok 2 —`, `Abstrak—`, `Kata kunci—`, `Jurnal FUSE –`); 1 en dash di IV.A P4 (`s5–s1`, non-sorotan) |
| Triplet (diagnostik) | `30` (`8,06/1k`) | Tanpa ambang | Padat — pecah triplet mekanis pada kalimat sorotan |
| Kepadatan kata pemadat (diagnostik) | `37,6 / 1.000` | Korpus `73–139` | Terlalu mampat — longgarkan secara wajar pada kalimat sorotan |
| Deret pembuka sejenis terpanjang | `8` (`SSSSSSSST`) | Tanpa ambang | Variasikan pola pembuka kalimat sorotan (mis. `Abstrak` `SSSSSS`) |

### 2. Pemetaan 15 Area Prosa Tubuh yang Disorot (Target `prose-editor`)

| # | Bagian | Tingkat Sorotan | Cakupan Kalimat & Fokus Penyuntingan |
| :-: | :--- | :--- | :--- |
| 1 | **Abstrak** (L9) | Oranye pekat (S1) + Kuning/oranye (S2–S6) | 6 kalimat awal (`SSSSSS` beruntun); pecah bukaan makro AI (`Pertumbuhan trafik... menuntut...`), variasikan subjek/keterangan, pertahankan 1 paragraf, `150–250` kata, `0` sitasi, seluruh angka & istilah utuh. S7–S10 (putih) dibiarkan. |
| 2 | **I. Pendahuluan — P1** (L15) | Oranye pekat (S1) + Kuning/oranye (S2) | Ubah pembuka makro `Pertumbuhan layanan komputasi awan...` & S2 (`Pada jaringan tradisional...`) agar langsung masuk persoalan konkret; S3–S5 (putih/hijau) dipertahankan. |
| 3 | **I. Pendahuluan — P2** (L17) | Kuning/oranye (S2) + Kuning muda (S4) | Longgarkan kalimat kondisional S2 (`Apabila tidak dikendalikan...`) dan pecah triplet mekanis S4 (`throughput, jitter, dan packet loss`) tanpa mengubah S1 & S3. |
| 4 | **I. Pendahuluan — P3** (L19) | Oranye pekat (S5) | Ubah S5 (`Verifikasi control plane dilengkapi pula dengan uji..., pembacaan..., dan perekaman...`) agar tidak berupa triplet nominalisasi paralel; S1–S4 (putih) dipertahankan. |
| 5 | **I. Pendahuluan — P4** (L21–25) | Kuning muda (pengantar + butir 1–4) | **Lebur daftar bernomor 1–4 menjadi 1 paragraf prosa mengalir** (keputusan `/grill-me`), hilangkan nominalisasi seragam (`Penerapan...`, `Evaluasi...`, `Perancangan...`, `Pembakuan...`), pertahankan seluruh modul POX, `[2]`, `[3]`, 3 skenario, dan topologi 4×3 (7 switch, 12 tautan, 6 host). |
| 6 | **I. Pendahuluan — P5** (L27) | Kuning muda (S5) | Ringankan penutup *boilerplate* (`Terakhir, Bagian V merangkum...`); S1–S4 (putih) dipertahankan. |
| 7 | **II.A — P1 & P2** (L33–35) | Oranye sedang (P1 S3) + Kuning muda (P1 S1, S4; P2 S6) | Ubah pola `mempermudah X sekaligus menjaga Y`, ringankan definisi P1 S1 & S4 serta ekor utilitas P2 S6 (`OVS juga menyediakan...`); pertahankan `[1]` dan `[5]`. |
| 8 | **II.B — Butir 2 & 3** (L42–43) | Kuning/oranye sedang | Variasikan prosa penjelas butir 2 & 3 agar tidak meniru pola seragam `, yang [verba]... supaya/agar...` pada ketiga butir. Flag/nama modul (`openflow.spanning_tree --no-flood --hold-down`, `NO_FLOOD`, `forwarding.l2_learning`, `hard_timeout=30`) **wajib verbatim**. |
| 9 | **II.C — P1 & P2** (L47, L51) | Kuning/oranye (P1 S1) + Kuning muda (P1 S2, P2 S2) | Hilangkan keseragaman `... sesuai persamaan (1)` / `... sesuai persamaan (2)` dan triplet pembuka; persamaan `[[EQ:1..3]]` dan paragraf lain (putih) **tidak disentuh**. |
| 10 | **II.D — P1, P2, P3, P4, P6** (L63–73) | Oranye pekat (P2 S6) + Kuning/oranye (P1 S5, P6 S1) + Kuning muda (P1 S1, P3 S1, P4 S1, P6 S2) | Rombak triplet negatif P2 S6 (`belum..., belum..., dan tidak...`), variasi pembuka P1/P3/P4 agar tidak formulaik, dan ubah penutup sintesis P6 S1–S2 (`Merangkum kelima rujukan itu...`) menjadi transisi organik menuju studi ini. Pertahankan 100% angka & sitasi `[2], [9], [10], [11]` serta biarkan P5 & P6 S3 (putih/hijau). |
| 11 | **III.A — P2** (L85) | Kuning/oranye sedang (S3) + Kuning muda (S1–S2, S4–S5) | Variasikan urutan buku teks pasca-Gbr. 2 (5 kalimat seragam `Hasil adaptasi...`, `Topologi rancangan...`, `Penggunaan tujuh switch...`, `Pada implementasi...`, `Setiap switch juga diberi...`); pertahankan seluruh angka (4 Spine, 3 Leaf, 7 switch, 12 tautan, 6 host, `10.0.0.0/24`, `100 Mbps`, `2 ms`, `1 ms`, DPID `0000000000000001`–`0000000000000007`) & biarkan S6 (`Pemetaan node... Tabel I.`). |
| 12 | **III.B — P2** (L119) & **III.C — P1 & Butir 1** (L123, L127) | Oranye pekat (III.C Butir 1) + Kuning muda (III.B P2 S3; III.C P1 S3) | Segarkan penutup III.B P2 S3 (`Dengan begitu...`), perhalus III.C P1 S3 (`Dalam rangkaian ini, pingall dipakai khusus...`), dan tulis ulang III.C Butir 1 (`Skenario 1 (Kondisi Normal / Baseline)...`) agar lebih natural dengan tetap mempertahankan `h1`, `h5`, `s5-s1-s7`. |
| 13 | **IV.A — P1 & P3** (L135, L143) | Oranye pekat (P3 S1) + Kuning/oranye (P1 S3, P3 S2) + Kuning muda (P1 S1–S2) | Ganti bukaan *textbook* P1 S1 (`Integrasi antara... telah diverifikasi melalui empat bukti empiris yang saling melengkapi`) & P1 S2–S3; pada P3 S1–S2, ubah hanya prosa pengantar/perbandingan tanggal sambil menjaga perintah `ovs-ofctl -O OpenFlow10 dump-flows`, entri LLDP (`priority=65000, dl_dst=01:23:20:00:00:01, dl_type=0x88cc, actions=CONTROLLER:65535`), dan angka `756`/`570`/`957`/`720` **100% verbatim**. P2 & P4 (putih) tidak disentuh. |
| 14 | **IV.B — P1 & P2** (L156, L168) & **IV.C — P1 & P2** (L178, L180) | Oranye sedang-pekat (IV.B P1 S1) + Kuning/oranye (IV.C P1 S3) + Kuning muda (IV.B P2 S1–S3; IV.C P1 S4–S5, P2 S1) | Longgarkan IV.B P1 S1 (`Sebanyak 18 sesi...`) & P2 S1–S3 (tetap jaga seluruh angka 18 run S1 & tanpa pangkas *outlier*); perhalus alur sebab-akibat IV.C P1 S3–S5 (`simpangan baku 8,94/9,76`, `median 30,20`, `h2 ke h6`, `h3 ke h4`, `4,72%`, `95,3%`, `2,66%`, `s2`) dan IV.C P2 S1 (`jitter` `0,524/0,598/0,631`, `+14,13%`, `+20,50%`, `+5,58%`). Biarkan IV.B P2 S4–S6, IV.C P2 S2–S3, P3, & P4 (putih/hijau). |
| 15 | **V. Kesimpulan — P1, P2, P3** (L188–192) | Oranye sedang-pekat (P2 S2) + Kuning/oranye (P2 S3) + Kuning muda (P1 S4, P3 S1–S2) | Segarkan P1 S4 (`Hasil itu sejalan...`), P2 S2–S3 (pemulihan S3 `95,3%`, `29,63 Mbps`, jeda `30 detik` + pembaruan ARP, serta klasifikasi TIPHON `[3]` jitter `0,524`, `0,598`, `0,631 ms`, `≤ 75 ms`), dan P3 S1–S2 (saran HTB/Meter Table & OpenFlow 1.3 ECMP); biarkan P1 S1–S3, P2 S1 & S4, serta P3 S3 (putih). |

### 3. Daftar False Positive (DIABAIKAN 100% — Tidak Boleh Diubah)

- Blok judul, daftar penulis & NIM, `Kelompok 2 — Kelas 23-GAB-02`, afiliasi, `[email.ketua@student.telkomuniversity.ac.id]`, dan baris `***Kata kunci***—...`
- Seluruh isi `Tabel I`, `Tabel II`, `Tabel III` (beserta catatan di bawah Tabel III)
- Seluruh 3 marker persamaan `[[EQ:1|...]]`–`[[EQ:3|...]]` dan 10 marker gambar `[[IMG:...]]` (beserta teks *caption*-nya)
- Seluruh perintah CLI, flag modul POX, dan *field* OpenFlow standar (`ovs-ofctl -O OpenFlow10 dump-flows`, `priority=65000`, `dl_dst=01:23:20:00:00:01`, `dl_type=0x88cc`, `actions=CONTROLLER:65535`, `openflow.spanning_tree --no-flood --hold-down`, `forwarding.l2_learning`, `hard_timeout=30`, `iperf3`, `pingall`, `ip neigh flush all`, `link s5 s1 down`)
- Seluruh daftar `Referensi [1]–[14]` (termasuk `[6]`, `[9]`, `[12]` yang disorot GPTZero)
- Seluruh `Lampiran A` (tabel pembagian tugas + NIM + kontribusi baris 1–6), `Lampiran B` (`Berkas pendukung: TUBES_SDN_Kel2_23-GAB-02.zip` tepat 1 baris persis template), dan `Lampiran C` (sudah putih/bersih di GPTZero)

---

## Proposed Changes

### Eksekusi `/swarm` Ramping (Tepat 2 Worker Sekuensial-Koordinatif)

```mermaid
flowchart LR
    C["Coordinator (Gemini Neon High)"] -->|"1. Brief lengkap + peta 15 area"| W1["prose-editor (Claude Opus 5.5 Medium)"]
    W1 -->|"2. Tulis draft-paper-final-v3.md (LF) + post [done]"| W2["builder-verifier (Gemini Neon High)"]
    W2 -->|"3. Metrik + Paritas + Build DOCX + PDF 8 hal + PNG hal 7-8 + Log AI"| C
    W2 -.->|"Bila ada gagal paritas/higiene/halaman"| W1
```

#### [NEW] [draft-paper-final-v3.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/draft-paper-final-v3.md)
- **Pemilik**: Worker `prose-editor` (model: `Claude Opus 5.5 (Medium)`).
- **Tugas**:
  1. Membaca `C:\Users\Pongo\.gemini\config\skills\sitaka-polish\SKILL.md`, `references/en_style_rules.md`, `references/id_style_rules.md`, dan [draft-paper-final-clean.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/draft-paper-final-clean.md).
  2. Menyunting **seluruh 15 area sorotan (±36 kalimat)** dalam satu sapuan koheren agar gaya bahasa dan istilah konsisten antarbab, melebur daftar 4 pembeda Bab I menjadi 1 paragraf prosa mengalir, serta hanya melakukan perapihan minimal kata sambung awal kalimat tetangga bila transisinya patah.
  3. Menulis hasil ke [draft-paper-final-v3.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/draft-paper-final-v3.md) dengan **line ending `LF`-only** tanpa menyentuh `draft-paper-final-clean.md` atau file lain.
  4. Melakukan pengecekan mandiri awal menggunakan `sitaka_metrics.py --preset akademik` (dengan `C:\Users\Pongo\AppData\Local\Python\bin\python3.14.exe`) untuk memastikan semua ambang metrik lulus, Abstrak 1 paragraf `150–250` kata `0` sitasi, dan panjang naskah total terjaga ketat (target kisaran `3.620–3.820` kata agar ramah tata letak 8 halaman A4).
  5. Memposting `[done]` ke `@builder-verifier` (dan ringkasan perubahan kalimat yang diubah vs diabaikan) agar pipeline langsung berlanjut.

---

#### [NEW] [Laporan_SDN_Kel2_23-GAB-02-v3.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Laporan_SDN_Kel2_23-GAB-02-v3.docx) & [MODIFY] [ai-usage-log.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/ai-usage-log.md)
- **Pemilik**: Worker `builder-verifier` (model: `Gemini Neon (High)`).
- **Tugas** (setelah menerima `[done]` dari `prose-editor`):
  1. Menjalankan `sitaka_metrics.py report/draft-paper-final-v3.md --preset akademik` dan membandingkannya *before/after* terhadap baseline `draft-paper-final-clean.md`.
  2. Menjalankan skrip verifikasi paritas & higiene otomatis 100% terhadap [draft-paper-final-clean.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/draft-paper-final-clean.md):
     - Seluruh angka empiris sesi 21 Desember 2026 (`31,10`, `28,87`, `29,63`, `45,845%`, `45,559%`, `44,032%`, `0,524`, `0,598`, `0,631`, seluruh 18 run + retransmisi, `30/30`, `2.442`/`3.872`/`63,1%`, `756`/`570`/`957`/`720`, `56,029 ms` + `32,602/56,029/68,414/14,305`, `4.310`, `-0,286`/`-1,813`/`-1,527`, `±1 SD`, dll.)
     - 10 marker `[[IMG:...]]`, 3 marker `[[EQ:...]]`, dan urutan sitasi `[1]–[14]` 1:1
     - Verbatim check untuk header, Tabel I–III, Referensi `[1]–[14]`, Lampiran A–C (Lampiran B 1 baris persis template)
     - `Abstrak`: tepat 1 paragraf, `150–250` kata, `0` sitasi
     - Higiene murni analitis: `0` backtick, `0` file path/nama skrip/folder/GitHub, `0` label `b1`/`b2`, `0` `\r\n` (`LF`-only)
  3. Membangun [Laporan_SDN_Kel2_23-GAB-02-v3.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Laporan_SDN_Kel2_23-GAB-02-v3.docx) menggunakan [build_paper_docx.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/build_paper_docx.py) dengan `--check-clean` (mulai dari `--img-scale 0.92`, sesuaikan halus bila perlu agar tepat **8 halaman A4** dengan `Referensi [14]` berakhir di halaman 7 dan `LAMPIRAN A–C` utuh di halaman 8).
  4. Mengekspor PDF sementara ke direktori artifact (`C:\Users\Pongo\.gemini\antigravity\brain\00d52fc9-02aa-43e7-9436-4e1c6db48694\scratch\Laporan_SDN_Kel2_23-GAB-02-v3.pdf`) lewat Microsoft Word COM (`SaveAs2([ref]$pdf, [ref]17)`), memverifikasi jumlah halaman & batas teks halaman 7 vs halaman 8 via `pymupdf`, serta merender `scratch/page_07.png` dan `scratch/page_08.png` untuk inspeksi visual langsung via `read_file`.
  5. Jika ditemukan pelanggaran paritas/higiene, laporkan spesifik ke `@prose-editor` untuk perbaikan tanpa menyunting `draft-paper-final-v3.md` sendiri.
  6. Setelah seluruh gerbang audit **PASS**, tambahkan 1 baris jujur ke [ai-usage-log.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/ai-usage-log.md) (`LF`-only) dan laporkan `[done]` ke `@coordinator`.

---

## Verification Plan

### Automated Tests (dijalankan oleh `builder-verifier` memakai `C:\Users\Pongo\AppData\Local\Python\bin\python3.14.exe`)

1. **Diagnostik Prosa (`/sitaka-polish`)**:
   ```powershell
   C:\Users\Pongo\AppData\Local\Python\bin\python3.14.exe "C:\Users\Pongo\.gemini\config\skills\sitaka-polish\scripts\sitaka_metrics.py" "report/draft-paper-final-v3.md" --preset akademik
   ```
2. **Audit Paritas, Higiene, & Line Ending (`LF`-only)**:
   Menjalankan skrip cek Python di `scratch/verify_v3_parity.py` yang memvalidasi:
   - `0` karakter `\r` pada `draft-paper-final-v3.md` dan `ai-usage-log.md`
   - `0` backtick, `0` pola path/skrip/GitHub, `0` label `b1`/`b2`
   - Jumlah dan isi eksak `10` `[[IMG:...]]`, `3` `[[EQ:...]]`, urutan sitasi `[1]–[14]` 1:1
   - Paritas 100% seluruh angka empiris wajib sesi 21 Desember 2026
   - Kesamaan verbatim Header, Tabel I–III, Referensi `[1]–[14]`, Lampiran A–C
   - `Abstrak`: 1 paragraf, `150–250` kata, `0` sitasi
   - File sumber (`draft-paper-final-clean.md`), template, dan draf lama tidak berubah (`git status` / mtime/hash check, tanpa `git commit`/`git push`)
3. **Build & Audit XML DOCX**:
   ```powershell
   C:\Users\Pongo\AppData\Local\Python\bin\python3.14.exe "scripts/build_paper_docx.py" --input "report/draft-paper-final-v3.md" --output "report/Laporan_SDN_Kel2_23-GAB-02-v3.docx" --img-scale 0.92 --check-clean
   ```
4. **Ekspor PDF Word COM & Cek 8 Halaman A4 + Render PNG Halaman 7–8**:
   - PowerShell Word COM `SaveAs2([ref]$pdf, [ref]17)` ke `C:\Users\Pongo\.gemini\antigravity\brain\00d52fc9-02aa-43e7-9436-4e1c6db48694\scratch\Laporan_SDN_Kel2_23-GAB-02-v3.pdf` (dijalankan terpisah dengan `BypassSandbox: true` jika Word COM memerlukan akses di luar sandbox).
   - `pymupdf` (`fitz`) memeriksa: `len(doc) == 8`, halaman 7 memuat akhir `[14]`, halaman 8 memuat `LAMPIRAN`, `A. Pembagian Tugas Anggota`, `B. Berkas Pendukung`, dan `C. Pernyataan Penggunaan Alat Bantu AI`, serta merender `scratch/page_07.png` & `scratch/page_08.png`.

### Manual Verification
- `builder-verifier` menginspeksi langsung `scratch/page_07.png` dan `scratch/page_08.png` via `read_file` untuk memastikan tata letak 2-kolom halaman 7 dan 1-kolom Lampiran halaman 8 rapi tanpa pemotongan.
- Setelah selesai, pengguna dapat membuka [Laporan_SDN_Kel2_23-GAB-02-v3.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Laporan_SDN_Kel2_23-GAB-02-v3.docx) di Microsoft Word dan meninjau daftar kalimat yang diubah vs diabaikan.
