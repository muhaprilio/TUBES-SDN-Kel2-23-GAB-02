# Tugas Besar Software Defined Network (SDN)

Workspace ini disiapkan sebagai pusat kerja kelompok untuk merancang, mengemulasikan, menguji QoS, dan mendokumentasikan **Tugas Besar Software Defined Network (SDN)** sesuai ketentuan pada `references/TUGAS BESAR SDN 23-GAB-02 GANJIL 2627.pptx` dan `references/template laporan/Template Laporan Tugas Besar SDN GANJIL 2627.docx`.

> **Pilihan Aktif Kelompok 2 (`23-GAB-02`)**: **Opsi 4 — Leaf-Spine Data Center (`Sultan et al., 2020`, `arXiv:2009.08492`)** — 5 Spine × 3 Leaf = 8 Switch, 15 Link. Lihat pembagian tugas 6 anggota di [`docs/team_jobdesk_leaf_spine.md`](./docs/team_jobdesk_leaf_spine.md).

---

## 1. Struktur Workspace

```text
SDN TUBES/
├── references/                 # PPT instruksi dosen & template laporan DOCX
├── docs/                       # Katalog 10 rekomendasi topologi open-access & daftar referensi IEEE
├── topology/                   # Skrip topologi Mininet (.py)
├── controller/                 # Skrip/konfigurasi Ryu OpenFlow Controller (.py)
├── scripts/                    # Skrip otomatisasi uji ping, iperf3, dump-flows, & olah grafik
├── results/
│   ├── raw/                    # Data mentah hasil ping, iperf3, & packet capture (.txt/.json/.pcap)
│   └── processed/              # Tabel rekap rata-rata (.csv/.xlsx) & grafik QoS (.png)
├── diagrams/                   # Gambar topologi asli, desain draw.io/Visio, screenshot pingall & dump-flows
├── report/                     # Draft & final paper konferensi IEEE (6–8 halaman)
├── slides/                     # Slide presentasi kelompok (15 menit + 5 menit tanya jawab)
└── submission/                 # Paket arsip akhir: TUBES_SDN_Kel<nomor>_<kode kelas>.zip
```

---

## 2. Ketentuan Wajib Tugas Besar

1. **Topologi Jaringan**
   - Bersumber jelas dari jurnal ilmiah atau jaringan nyata (lihat `docs/topology_and_references.md`).
   - **Wajib didaftarkan ke dosen** terlebih dahulu agar tidak bentrok dengan kelompok lain (siapa cepat mendaftar, dia yang berhak).
   - Minimal **5 switch** (belum termasuk host).
   - Digambar ulang di **Visio / draw.io / MS Word** dan disertai **Tabel Pemetaan Node** (Tabel I pada template laporan).
2. **Simulasi Mininet & Controller OpenFlow**
   - Diimplementasikan di **Mininet** dengan **OpenFlow Controller** (direkomendasikan **Ryu Controller**, OpenFlow 1.3) yang sama persis dengan rancangan.
   - Uji konektivitas penuh menggunakan `pingall`.
   - Tampilkan isi flow table menggunakan `ovs-ofctl dump-flows <switch>`.
3. **Pengukuran Parameter QoS**
   - Host berperan sebagai **server** dan **client**.
   - **Delay**: diukur dengan `ping`.
   - **Throughput, Jitter, Packet Loss**: diukur dengan `iperf` / `iperf3`.
   - Setiap skenario diulang **minimal 3 kali**, lalu dihitung nilai **rata-ratanya**.
   - Disajikan dalam bentuk **tabel, grafik, dan analisis** (dibandingkan dengan standar QoS seperti **ITU-T** atau **ETSI TIPHON**).
4. **Skenario Pengujian yang Direncanakan**
   - **Skenario 1 (Baseline / Normal)**: 1 client – 1 server tanpa beban tambahan.
   - **Skenario 2 (Background Traffic / Multi-Client)**: Penambahan client atau beban trafik latar untuk menguji dampak kepadatan trafik terhadap QoS.
   - **Skenario 3 (Link Failure)**: Pemutusan salah satu link aktif pada topologi redundan untuk mengamati konvergensi dan dampaknya terhadap QoS.
5. **Luaran & Tenggat**
   - **Laporan**: Paper konferensi format IEEE, **6–8 halaman**, minimal **10 referensi** (minimal **5 artikel jurnal/prosiding**).
   - **Presentasi**: **15 menit** pemaparan + **5 menit** tanya jawab di kelas (maksimal **Minggu 15–16**, seluruh anggota siap ditanya).
   - **Pengumpulan**: Laporan & berkas pendukung dikumpulkan **paling lambat 1 hari sebelum jadwal presentasi kelompok** dalam format `TUBES_SDN_Kel<nomor>_<kode kelas>.zip`.

---

## 3. Alur Kerja Bertahap

### Fase 1 — Pemilihan & Pendaftaran Topologi
- [x] Tentukan nomor kelompok, kode kelas, dan daftar anggota (Kelompok 2 — Kelas `23-GAB-02`, 6 anggota).
- [x] Pilih 1 kandidat topologi dari `docs/topology_recommendations.md` (**Opsi 4 — Leaf-Spine Data Center**, `arXiv:2009.08492`) beserta referensi IEEE di `docs/topology_and_references.md`.
- [x] Daftarkan judul dan sumber topologi ke dosen sebelum mulai ngoding *(selesai)*.
- [ ] Simpan gambar topologi asli (`diagrams/gbr1_asli.png`) di `diagrams/` dan finalisasi diagram rancangan kelompok (`diagrams/gbr2_rancangan.png` / `.drawio` sudah tersedia).

### Fase 2 — Persiapan VM Linux (VirtualBox / VMware)
Simulasi dijalankan di VM Linux (Ubuntu / Mininet VM). Pastikan paket berikut terpasang di VM:
```bash
sudo apt update
sudo apt install -y mininet openvswitch-switch iperf3 python3-pip tshark
pip3 install ryu
```
Verifikasi instalasi di VM:
```bash
mn --version
ovs-vsctl --version
ryu-manager --version
iperf3 --version
```

### Fase 3 — Implementasi & Pengujian QoS
- [ ] Buat skrip topologi Mininet di `topology/` sesuai Tabel Pemetaan Node.
- [ ] Jalankan Ryu Controller (`controller/`) dengan dukungan OpenFlow 1.3 (mis. `simple_switch_stp_13` jika topologi memiliki loop/jalur redundan).
- [ ] Jalankan `pingall` dan simpan screenshot ke `diagrams/`.
- [ ] Jalankan `sudo ovs-ofctl -O OpenFlow13 dump-flows s1` (dan switch relevan lainnya) lalu simpan hasil/screenshot ke `diagrams/`.
- [ ] Jalankan pengukuran QoS untuk Skenario 1, 2, dan 3 (masing-masing **min. 3 kali pengulangan**), simpan log mentah ke `results/raw/`.
- [ ] Hitung rata-rata dan buat grafik per parameter QoS ke `results/processed/`.

### Fase 4 — Penulisan Paper Konferensi (6–8 Halaman)
- [ ] Gunakan `references/template laporan/Template Laporan Tugas Besar SDN GANJIL 2627.docx`.
- [ ] Lengkapi seluruh bagian: Abstrak (150–250 kata), Pendahuluan, Tinjauan Pustaka (persamaan bernomor), Perancangan & Metodologi (Gbr. 1, Gbr. 2, Tabel I, Tabel II), Hasil & Pembahasan (screenshot `pingall`, `dump-flows`, Tabel III, grafik, analisis ITU-T/ETSI TIPHON), Kesimpulan, Referensi IEEE (≥ 10), dan Lampiran (Pembagian Tugas Anggota, Nama Berkas ZIP, Pernyataan Penggunaan Alat Bantu AI).

### Fase 5 — Presentasi & Pengumpulan
- [ ] Siapkan slide presentasi 15 menit di `slides/`.
- [ ] Kemas berkas pendukung (skrip topologi, skrip controller, data mentah `ping`, `iperf`, capture) ke `submission/TUBES_SDN_Kel<nomor>_<kode kelas>.zip`.

---

## 4. Checklist Pengumpulan Akhir (`submission/`)

- [ ] Paper final PDF/DOCX (6–8 halaman, format IEEE sesuai template).
- [ ] Slide presentasi (15 menit).
- [ ] Arsip `TUBES_SDN_Kel<nomor>_<kode kelas>.zip` berisi:
  - [ ] Skrip topologi Mininet (`topology/*.py`)
  - [ ] Skrip/konfigurasi controller (`controller/*.py`)
  - [ ] Data mentah `ping`, `iperf`/`iperf3`, dan packet capture (`results/raw/*`)
  - [ ] Diagram & screenshot `pingall` / `ovs-ofctl dump-flows` (`diagrams/*`)
