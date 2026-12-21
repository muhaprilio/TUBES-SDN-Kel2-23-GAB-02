# Walkthrough Lengkap — Mode Sederhana & Aman (POX Bawaan + 3 Skenario Wajib)

Seluruh kode, skrip VM, panduan praktikum, dan dokumen pembagian tugas tim kini sudah disederhanakan ke **Mode Sederhana & Aman** yang 100% selaras dengan materi kuliah dan ketentuan rubrik Tugas Besar (mudah dijalankan di VM dan mudah dijelaskan oleh semua 6 anggota saat Q&A presentasi).

---

## 1. Perubahan & Penyederhanaan yang Diterapkan

1. **Topologi Mininet Sederhana & Dekat Modul Kelas**:
   - [custom_topo.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/topology/custom_topo.py) — Switch `s1..s4` (Spine), `s5..s7` (Leaf), dan host `h1..h6` ditulis eksplisit baris per baris (dekat dengan modul praktikum kelas, tanpa `functools.partial`), menjaga 12 fabric links (`100 Mbps, 2 ms`) + 6 access links (`100 Mbps, 1 ms`) + `protocols='OpenFlow10'`, serta dilengkapi komentar penjelasan pada blok `run()` (`net.start()`, `CLI(net)`, `net.stop()`). Tetap mendukung `sudo python3 topology/custom_topo.py` maupun `sudo mn --custom topology/custom_topo.py --topo leafspine ...`.
2. **Controller POX Bawaan Murni (Tanpa Kode Custom)**:
   - [start_pox_stp.sh](file:///c:/Users/Pongo/Documents/SDN%20TUBES/controller/start_pox_stp.sh) — Menjalankan modul bawaan POX murni: `openflow.discovery --eat-early-packets openflow.spanning_tree --no-flood --hold-down forwarding.l2_learning` pada OpenFlow 1.0 (port `6633`).
   - 3 berkas lanjutan (`pox_leafspine_stp.py`, `setup_htb_qos.sh`, `teardown_htb_qos.sh`) dipindahkan ke [`.archive/advanced_optional/`](file:///c:/Users/Pongo/Documents/SDN%20TUBES/.archive/advanced_optional/) sehingga folder `controller/` bersih dan tidak terbawa ke ZIP pengumpulan.
3. **Penguncian 3 Parameter QoS (`Throughput`, `Jitter`, `Packet Loss`) + Wireshark GUI + ETSI TIPHON**:
   - Pengukuran QoS (`iperf3` TCP = **Throughput**; `iperf3 -u` UDP = **Jitter & Packet Loss**, min. 3× run/skenario, 3 grafik 300 DPI) dievaluasi terhadap standar **ETSI TS 101 329-5 (TIPHON)** tanpa kolom Delay (`pingall` tetap dipakai di Tahap 2 khusus uji konektivitas 0% dropped).
   - **Wireshark (GUI)** & `tshark` dipakai untuk *capture* & analisis paket kontrol OpenFlow 1.0 (`results/raw/openflow_capture.pcap` & `diagrams/wireshark_openflow.png`).
   - [setup_vm_ubuntu.sh](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/setup_vm_ubuntu.sh), [tabel-2-lingkungan.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/tabel-2-lingkungan.md), [vm_execution_runbook.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/vm_execution_runbook.md), dan [qa_penjelasan_kode_dan_arsitektur.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/qa_penjelasan_kode_dan_arsitektur.md) sudah 100% sinkron.
4. **Sinkronisasi Penuh Dokumen Tim, Tracker, Aturan & Log AI**:
   - Diselaraskan ke **3 Skenario Wajib** (*S1 Baseline*, *S2 Background Traffic*, *S3 Link Failure*) & **3 Parameter QoS (`Throughput`, `Jitter`, `Packet Loss`)** pada [GEMINI.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/GEMINI.md), [README.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/README.md), [team_jobdesk_leaf_spine.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/team_jobdesk_leaf_spine.md), [team_blueprint_leaf_spine.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/team_blueprint_leaf_spine.md), [blueprint_tim_printable.html](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/blueprint_tim_printable.html), [timeline_tracker.csv](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/timeline_tracker.csv), [timeline_tracker.html](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/timeline_tracker.html), [qos-bench-analyzer/SKILL.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/.agent/skills/qos-bench-analyzer/SKILL.md), [ieee-paper-drafter/SKILL.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/.agent/skills/ieee-paper-drafter/SKILL.md), dan [ai-usage-log.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/ai-usage-log.md).

---

## 2. Hasil Verifikasi Teknis

- **Line-Ending & Encoding**: `topology/custom_topo.py` (`3.509` bytes) dan `controller/start_pox_stp.sh` (`1.962` bytes) terverifikasi `CR_Count = 0` (`LF` murni) dan `Has_BOM = False`.
- **Pengecekan Statis Python**: Keseimbangan tanda kurung dan seluruh parameter wajib (`OpenFlow10`, `port=6633`, `bw=100`, `delay='2ms'`, `delay='1ms'`, `topos`) valid.
- **Cek Konsistensi Lintas Berkas**: `0` sisa referensi ke `pox_leafspine_stp`, `setup_htb_qos`, `teardown_htb_qos`, `Skenario 2B`, `S2B`, atau `HTB QoS` pada seluruh berkas aktif proyek.
- **Validasi Tracker**: `docs/timeline_tracker.csv` (`26` baris × `9` kolom) valid dan JavaScript `docs/timeline_tracker.html` lolos `node --check` (`exit 0`).

---

## 3. Langkah Anda Sekarang di Terminal VM Ubuntu

```bash
cd TUBES-SDN-Kel2-23-GAB-02
git pull
cat docs/vm_execution_runbook.md
```

Ikuti perintah Tahap 1 → Tahap 2 → Tahap 3 di [vm_execution_runbook.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/vm_execution_runbook.md), lalu push bukti hasil (`results/raw/*` dan `diagrams/*.png`) ke GitHub untuk lanjut ke **Tahap 4** (kunci Tabel II & penulisan Bab III.A, III.B, IV.A).
