# Tugas Besar Software Defined Network (SDN)

Workspace ini disiapkan sebagai pusat kerja kelompok untuk merancang, mengemulasikan, menguji QoS, dan mendokumentasikan **Tugas Besar Software Defined Network (SDN)** sesuai ketentuan pada `references/TUGAS BESAR SDN 23-GAB-02 GANJIL 2627.pptx` dan `references/template laporan/Template Laporan Tugas Besar SDN GANJIL 2627.docx`.

> **Pilihan Aktif Kelompok 2 (`23-GAB-02`)**: **Opsi 4 — Leaf-Spine Data Center (`Sultan et al., 2020`, `arXiv:2009.08492`)** — **4 Spine (`s1..s4`) × 3 Leaf (`s5..s7`) = 7 Switch, 12 Link, 6 Host (`h1..h6`)** dengan **POX Controller (`OpenFlow10`, port `6633`)**. Lihat pembagian tugas 6 anggota di [`docs/team_jobdesk_leaf_spine.md`](./docs/team_jobdesk_leaf_spine.md).

---

## 1. Struktur Workspace

```text
SDN TUBES/
├── references/                 # PPT instruksi dosen & template laporan DOCX
├── docs/                       # Katalog 10 rekomendasi topologi open-access & daftar referensi IEEE
├── topology/                   # Skrip topologi Mininet (.py)
├── controller/                 # Skrip/konfigurasi POX OpenFlow Controller (.py / .sh)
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
   - Diimplementasikan di **Mininet** dengan **OpenFlow Controller** (**POX Controller**, OpenFlow 1.0, port `6633`, modul `openflow.discovery + openflow.spanning_tree + forwarding.l2_learning`) yang sama persis dengan rancangan.
   - Uji konektivitas penuh menggunakan `pingall`.
   - Tampilkan isi flow table menggunakan `ovs-ofctl dump-flows <switch>`.
3. **Pengukuran Parameter QoS**
   - Host berperan sebagai **server** dan **client**.
   - **Delay (*One-Way* = `RTT_avg / 2`)**: diukur dengan **`ping`** (`ping -c 20 -i 0.2`), sedangkan **Throughput (TCP)**, **Jitter (UDP)**, dan **Packet Loss (UDP)** diukur dengan **`iperf3`** (`iperf3` TCP dan `iperf3 -u` UDP) melalui skrip terpadu `scripts/run_qos_tests.py` (`--metric delay|tcp|udp|all`) atau manual di `mininet>`, dilengkapi analisis paket kontrol OpenFlow 1.0 menggunakan **Wireshark** (`pingall` digunakan untuk uji konektivitas `0% dropped`).
   - Setiap skenario diulang **minimal 3 kali**, lalu dihitung nilai **rata-ratanya**.
   - Disajikan dalam bentuk **tabel, 4 grafik 300 DPI (Delay, Throughput, Packet Loss, Jitter), dan analisis** berbasis standar **ITU-T G.114** dan **ETSI TS 101 329-5 (TIPHON)**.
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
Simulasi dijalankan di VM Linux (Ubuntu 20.04 / 22.04 / 24.04 LTS). Jalankan skrip setup otomatis di repo untuk memasang Mininet, OVS, `iperf3`, **Wireshark (GUI)**, `tshark` (CLI), dan **POX Controller** (`noxrepo/pox` Python 3.9 venv di `/opt/pox-venv` + wrapper `/usr/local/bin/pox`):
```bash
sudo bash scripts/setup_vm_ubuntu.sh
```
Verifikasi instalasi di VM:
```bash
mn --version
ovs-vsctl --version
/opt/pox-venv/bin/python --version
iperf3 --version
wireshark --version
cat results/raw/vm_env_info.txt
```

### Fase 3 — Implementasi & Pengujian QoS
- [x] Buat skrip topologi Mininet di `topology/` sesuai Tabel Pemetaan Node (`topology/custom_topo.py`).
- [x] Jalankan POX Controller (`controller/`) dengan dukungan OpenFlow 1.0 + Spanning Tree (`sudo pox log.level --INFO openflow.discovery --eat-early-packets openflow.spanning_tree --no-flood --hold-down forwarding.l2_learning`).
- [x] Jalankan `pingall` dan simpan screenshot ke `diagrams/` (`diagrams/pingall.png`, `results/raw/pingall_verify.txt`).
- [x] Jalankan `sudo ovs-ofctl -O OpenFlow10 dump-flows s5` (dan `s1`) lalu simpan hasil/screenshot ke `diagrams/` (`diagrams/dump_flows.png`).
- [x] Jalankan pengukuran QoS `iperf3` untuk Skenario 1, 2 (`-b 25M`), dan 3 (masing-masing **3× pengulangan**), simpan log mentah ke `results/raw/` (18 log `iperf3` + `openflow_capture.pcapng` + 19 screenshot di `diagrams/qos/`).
- [ ] Jalankan pengukuran **Delay (`ping`)** untuk Skenario 1, 2 (`-b 25M`), dan 3 via `sudo python3 scripts/run_qos_tests.py --metric delay` (atau manual `mininet>` Tahap 3C), simpan 9 log `*_ping_run1..3.txt` ke `results/raw/`.
- [x] Hitung rata-rata dan buat grafik per parameter QoS ke `results/processed/` (`rekap_qos.csv`, `report/tabel-3-qos.md`, & grafik 300 DPI; jalankan ulang `parse_qos.py` & `plot_qos.py` setelah 9 log `ping` masuk untuk menghasilkan `grafik_delay.png`).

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
  - [ ] Data mentah `ping` (Delay), `iperf3` (TCP/UDP), dan packet capture Wireshark (`results/raw/*`)
  - [ ] Diagram & screenshot `pingall` / `ovs-ofctl dump-flows` (`diagrams/*`)
