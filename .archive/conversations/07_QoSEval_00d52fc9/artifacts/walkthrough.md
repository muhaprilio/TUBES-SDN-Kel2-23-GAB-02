# Walkthrough — Penyuntingan Prosa Akademik v3 (`/sitaka-polish` + `/swarm` 2 Worker)

## Ringkasan Eksekusi

Penyuntingan prosa akademik Bahasa Indonesia (`--preset akademik`) berbasis peta sorotan PDF GPTZero telah diselesaikan secara non-destruktif oleh dua worker `/swarm`:

1. **`prose-editor`** (`Claude Opus 5.5 (Medium)`) menyunting 15 area prosa tubuh yang disorot dari [draft-paper-final-clean.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/draft-paper-final-clean.md) menjadi [draft-paper-final-v3.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/draft-paper-final-v3.md) (`LF`-only), termasuk peleburan daftar 4 pembeda Bab I menjadi satu paragraf prosa mengalir.
2. **`builder-verifier`** (`Gemini Neon (High)`) menjalankan verifikasi `sitaka_metrics.py`, audit paritas 100% & higiene analitis (`verify_v3_parity.py`), pembangunan [Laporan_SDN_Kel2_23-GAB-02-v3.docx](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/Laporan_SDN_Kel2_23-GAB-02-v3.docx) (`--img-scale 0.92`, `--check-clean` **0 issues**), verifikasi PDF 8 halaman A4, serta pencatatan 1 baris jujur pada [ai-usage-log.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/ai-usage-log.md).

---

## Perbandingan Metrik `sitaka_metrics.py --preset akademik`

| Metrik | Baseline (`clean.md`) | Hasil (`v3.md`) | Target / Status |
| :--- | :---: | :---: | :--- |
| Jumlah kata | `3.720` | `3.816` | `3.600–3.820` (LULUS) |
| Jumlah kalimat | `190` | `199` | — |
| Rerata panjang kalimat | `19,6` | `19,2` | `14–20` (LULUS) |
| Simpangan baku (SD) | `7,3` | `7,8` | `min 6,4` (LULUS, ritme lebih variatif) |
| Kalimat `>= 28` kata | `11,6%` | `11,6%` | `maks 20%` (LULUS) |
| Koordinasi kalimat panjang | `0,82` | `0,87` | `maks 1,5` (LULUS) |
| Konektor / 100 kata | `0,08` | `0,08` | `maks 0,4` (LULUS) |
| Verba ringan / 100 kata | `0,00` | `0,00` | `maks 0,4` (LULUS) |
| Enumerasi *seperti* / 1.000 kata | `0,00` | `0,00` | `maks 1` (LULUS) |
| `merupakan` / 1.000 kata | `0,00` | `0,00` | `maks 4` (LULUS) |
| Em dash & en dash | `5` | `5` | `0` dash baru (5 bawaan verbatim template/ref/non-sorotan) |
| 11 kaidah wacana (`saya`/`bila`/dll.) | `0` | `0` | `0` (LULUS) |
| Kepadatan kata pemadat | `37,6 / 1k` | `38,5 / 1k` | Diagnostik |

---

## Peta Perubahan vs False Positive

- **15 Area Prosa Tubuh yang Disunting (`difflib`: 18 regio berubah, 59 blok identik)**:
  1. **Abstrak**: S1–S6 disunting untuk memecah deret pembuka subjek beruntun; S7–S10 utuh (`1 paragraf`, `246 kata`, `0 sitasi`).
  2. **I. Pendahuluan**: P1 S1–S2; P2 S2 & S4; P3 S5 (triplet nominalisasi dirombak); **P4 dilebur dari daftar `1–4` menjadi 1 paragraf prosa mengalir** (seluruh 4 pembeda, modul POX, `[2]`, `[3]`, 3 skenario, & topologi 4×3 utuh); P5 S5.
  3. **II. Tinjauan Pustaka**: II.A P1 S1/S3/S4 & P2 S6; II.B butir 2 & 3 (flag modul POX verbatim); II.C P1 S1–S2 & P2 S2 (persamaan `[[EQ:1..3]]` utuh); II.D P1 S1/S5, P2 S6 (triplet negatif dirombak), P3 S1, P4 S1, P6 S1–S2.
  4. **III. Perancangan dan Metodologi**: III.A P2 S1–S5 (di bawah Gbr. 2); III.B P2 S3; III.C P1 S3 & butir 1 (label bold `Skenario 1` tetap serasi dengan butir 2–3).
  5. **IV. Hasil dan Pembahasan**: IV.A P1 S1–S3 & P3 S1–S2 (perintah `ovs-ofctl -O OpenFlow10 dump-flows`, entri LLDP, dan angka `756`/`570`/`957`/`720` verbatim); IV.B P1 S1 & P2 S1–S3 (seluruh 18 angka run & retransmisi utuh); IV.C P1 S3–S5 & P2 S1.
  6. **V. Kesimpulan**: P1 S4; P2 S2–S3; P3 S1–S2.
- **9 Blok False Positive (100% Verbatim Identik)**:
  - Header (judul, penulis, NIM, `Kelompok 2 — Kelas 23-GAB-02`, afiliasi, `[email.ketua@student.telkomuniversity.ac.id]`) dan `***Kata kunci***`
  - `Tabel I`, `Tabel II`, `Tabel III` beserta `*Catatan*`
  - Seluruh `10` marker `[[IMG:...]]` dan `3` marker `[[EQ:...]]`
  - Seluruh `Referensi [1]–[14]`
  - Seluruh `Lampiran A`, `Lampiran B` (1 baris `Berkas pendukung: TUBES_SDN_Kel2_23-GAB-02.zip`), dan `Lampiran C`

---

## Validasi Paritas, XML, & Visual 8 Halaman A4

- **Audit Paritas (`verify_v3_parity.py`)**: 100% PASS — `LF`-only (`0` CR), seluruh 80 angka/literal sesi 21 Desember 2026 + 3 set retransmisi lengkap, urutan sitasi `[1]–[14]` 1:1, `0` backtick/path/skrip/GitHub/`b1`/`b2`, file sumber [draft-paper-final-clean.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/draft-paper-final-clean.md) utuh (SHA-256 `0D0CAB10A94B7C90A3FD3BF369780EF378C9813B26B4BC1F37D10DF0297BD946`).
- **Build DOCX (`--img-scale 0.92 --check-clean`)**: `AUDIT: 0 issues` (`3` `<w:sectPr>` A4 portrait `11906×16838 dxa`, `0` Gungsuh, `0` sisa markup/marker, `1.277.528` byte).
- **Verifikasi PDF via `pymupdf`**: `PAGE_COUNT: 8`, seluruh 8 halaman `595,2 × 841,8 pt` (A4), `P7_HAS_REF14: True`, `P8_HAS_LAMPIRAN_A_B_C: True`.

````carousel
![Halaman 7 — Akhir IV.C, V. Kesimpulan, dan Referensi [1]–[14] utuh](C:\Users\Pongo\.gemini\antigravity\brain\00d52fc9-02aa-43e7-9436-4e1c6db48694\page_07.png)
<!-- slide -->
![Halaman 8 — Lampiran A, B, dan C utuh 1 kolom A4](C:\Users\Pongo\.gemini\antigravity\brain\00d52fc9-02aa-43e7-9436-4e1c6db48694\page_08.png)
````
