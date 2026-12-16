# Log Penggunaan Alat Bantu AI

Log ini digunakan untuk mencatat aktivitas bantuan AI secara otomatis pada setiap tahap pengerjaan Tugas Besar SDN sebagai bahan **Lampiran C — Pernyataan Penggunaan Alat Bantu AI** pada laporan akhir.

| Tanggal | Skill / Tahap | Alat Bantu AI | Aktivitas & Kontribusi | Verifikasi Anggota |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-14 | `mininet-topo-builder` (Tahap 1 — A1 & A2) | Antigravity AI | Menyusun `.gitattributes` (LF), skrip otomasi setup VM Ubuntu `scripts/setup_vm_ubuntu.sh` (Mininet, OVS, iperf3, tshark, & Ryu 4.34 Python 3.9 venv + ekspor `vm_env_info.txt`), `report/tabel-1-pemetaan.md` (5 Spine × 3 Leaf + 6 Host), serta kerangka `report/tabel-2-lingkungan.md`. | Diverifikasi oleh Anggota 1 & 2 pada VM Ubuntu |
| 2026-12-15 | `mininet-topo-builder` (Revisi Tahap 1 — A1 & A2) | Antigravity AI | Mengalihkan controller ke POX (`noxrepo/pox` OpenFlow 1.0 port 6633 + STP `openflow.discovery`/`spanning_tree`/`l2_learning`) pada `scripts/setup_vm_ubuntu.sh` (Python 3.9 venv `/opt/pox-venv`), menyinkronkan topologi 4 Spine × 3 Leaf (`s1..s7`, 12 link) pada `report/tabel-1-pemetaan.md`, `report/tabel-2-lingkungan.md`, `diagrams/gbr2_rancangan.drawio`/`.png`, aturan `GEMINI.md`, `README.md`, dan seluruh dokumen tim/tracker. | Diverifikasi oleh Anggota 1 & 2 |
| 2026-12-16 | `mininet-topo-builder` (Tahap 2 — A1 & A2) | Antigravity AI | Menyusun skrip topologi Mininet Leaf-Spine 4×3 (`topology/custom_topo.py`: 7 switch DPID 1..7, 12 link 100 Mbps/2 ms, 6 host h1..h6 100 Mbps/1 ms, OpenFlow10), launcher POX STP (`controller/start_pox_stp.sh`), serta skrip pengumpul bukti wajib (`scripts/capture_stage2_evidence.sh` untuk status OVS, `tshark` pcap port 6633, & `ovs-ofctl -O OpenFlow10 dump-flows`). | Menunggu eksekusi di VM Ubuntu |
