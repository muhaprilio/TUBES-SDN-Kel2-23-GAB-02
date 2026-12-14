# Walkthrough: Persiapan Workspace Tugas Besar SDN

## Perubahan yang Dilakukan
1. **Struktur Direktori Workspace** dibuat di `c:\Users\Pongo\Documents\SDN TUBES\`:
   - `docs/`, `topology/`, `controller/`, `scripts/`, `results/raw/`, `results/processed/`, `diagrams/`, `report/`, `slides/`, dan `submission/` beserta `.gitkeep` pada folder kerja kosong.
   - Folder `references/` (PPT instruksi dan template DOCX) tetap utuh tanpa perubahan.
2. **[README.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/README.md)** dibuat berisi:
   - Ringkasan seluruh ketentuan wajib dari PPT dan template laporan DOCX.
   - Alur kerja bertahap (Fase 1–5) dan panduan setup VM Linux (Mininet, Open vSwitch, Ryu, `iperf3`, `tshark`).
   - Checklist pengumpulan akhir (`TUBES_SDN_Kel<nomor>_<kode kelas>.zip`).
3. **[topology_and_references.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/topology_and_references.md)** dibuat berisi:
   - 3 kandidat topologi **open-access / bebas paywall** (Abilene Network, NSFNET, dan topologi ringkas dari *Internet Topology Zoo*) lengkap dengan tautan unduh langsung.
   - Template **Tabel I Pemetaan Node** (siap diisi setelah memilih topologi).
   - Daftar 10 referensi awal format **IEEE** yang bersifat terbuka/open-access (termasuk PDF arXiv, dataset Topology Zoo & SNDlib, dokumentasi Ryu & OVS, serta standar ITU-T G.114 dan ETSI TIPHON).

## Verifikasi
- Diverifikasi dengan `Get-ChildItem -Recurse -Force` bahwa seluruh direktori, `.gitkeep`, [README.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/README.md), dan [topology_and_references.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/topology_and_references.md) telah terbuat dengan benar.

---

## Pembaruan: Katalog 10 Opsi Paper Sumber All-in-One + Visualisasi Topologi

### Perubahan yang Dilakukan
1. **[topology_recommendations.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/topology_recommendations.md)** disusun ulang untuk **10 opsi paper sumber all-in-one open-access** (masing-masing membahas topologi, emulator Mininet/GNS3, controller, dan pengukuran QoS dalam satu paper utama):
   - **3 Recommended**: NSFNET 14S/21L (İpek et al., 2024 — `arXiv:2409.10512`), 5 Topologi Ryu 10S Ring/Tree (Ramdhani et al., 2021 — *J. FUSE*), Diverse Topologies Tree `(3,3)` 13S / Linear 9S (Hui et al., 2025 — *JARD*).
   - **5 Alternative**: Leaf-Spine 8S/15L (Sultan et al., 2020 — `arXiv:2009.08492`), Scalable Topologies D 6S / E 7S (Jayawardena et al., 2025 — `arXiv:2504.12770`), Denah Jaringan SMKN 3 Bangkalan 1 OVS → ekspansi ≥6S + HTB (Tahir et al., 2022 — *Edutic*), Topologi Tree `tree,4,2` 15S/16H (Eka Pratama & Bakkara, 2021 — *Sisfokom*), Multi-Tenant Edge-Cloud 7S/10L (Shahriar et al., 2024 — `arXiv:2403.15975`).
   - **2 Bonus / Niche**: Fat-Tree $k=4$ 20S/32L (Fawzi & Din, 2024 — *Edelweiss*), IdREN Kampus Indonesia 5–8S (Lahusen et al., 2019 — *IJID*).
   - Dilengkapi **Matriks Perbandingan 10 Opsi** dan **Final Summary & Conclusion** (strategi pendaftaran Plan A / Plan B / Plan C).
2. **[topology_and_references.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/topology_and_references.md)** memuat **17 referensi awal format IEEE open-access** serta **Bagian 4 (Katalog 12 Jurnal Referensi QoS Lengkap)** yang sudah disinkronkan dengan skala switch dan metrik QoS aktual dari masing-masing PDF.
3. **[topology_matrix_explorer.html](file:///C:/Users/Pongo/.gemini/antigravity/brain/86d14273-fc12-4492-ac5a-e31234e3ca70/topology_matrix_explorer.html)** dan **[all_10_topologies_visual.html](file:///C:/Users/Pongo/.gemini/antigravity/brain/86d14273-fc12-4492-ac5a-e31234e3ca70/all_10_topologies_visual.html)** disinkronkan untuk seluruh 10 opsi all-in-one, dilengkapi mode **Detail Topologi**, **Grid Semua (10)**, dan toggle **Simulasi Link Putus** (link putus + rute pemulihan alternatif).

### Verifikasi Pembaruan
- Diverifikasi melalui pengecekan file dan inspeksi PDF langsung pada seluruh paper sumber open-access sehingga jumlah switch, jumlah link, controller asli, dan metrik QoS yang tercatat akurat.
