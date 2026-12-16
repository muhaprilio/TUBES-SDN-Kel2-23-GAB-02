# Panduan Eksekusi VM Ubuntu (*Step-by-Step Runbook*) — Tahap 1 s.d. Tahap 3

Panduan ini disusun khusus untuk porsi **Anggota 1 + Anggota 2** (**Kelompok 2 — 23-GAB-02**). Seluruh skrip sudah terpasang di GitHub, jadi di dalam **VM Ubuntu** Anda cukup melakukan **1 kali `git pull`** lalu mengikuti perintah di bawah secara berurutan.

> **Tips Screenshot Terminal**: Perbesar font terminal VM (`13–14 pt`), gunakan jendela yang rapi tanpa terpotong horizontal, dan simpan file `.png` ke folder `diagrams/`.

---

## Langkah 0 — Sinkronisasi Repository di VM Ubuntu

Buka terminal di dalam VM Ubuntu, lalu jalankan:
```bash
# Jika sudah pernah clone repo:
cd TUBES-SDN-Kel2-23-GAB-02
git pull

# (Jika belum pernah clone, jalankan dua baris ini sebagai gantinya:)
# git clone https://github.com/muhaprilio/TUBES-SDN-Kel2-23-GAB-02.git
# cd TUBES-SDN-Kel2-23-GAB-02
```

---

## Tahap 1 — Setup VM & Pengambilan Data Tabel II

Jalankan satu kali di terminal VM:
```bash
bash scripts/setup_vm_ubuntu.sh
cat results/raw/vm_env_info.txt
```
- **Target Sukses**: Muncul pesan hijau `[OK] Seluruh komponen Mininet, OVS, POX (OpenFlow 1.0 STP), iperf3, dan tshark siap digunakan!` serta file `results/raw/vm_env_info.txt` terisi penuh.
- **Screenshot Tahap 1 (Opsional — untuk Slide)**: `diagrams/vm_env_check.png` (bagian output `[PASS]` & `[OK]`).

---

## Tahap 2 — Menjalankan POX STP, Topologi 4×3, `pingall`, `dump-flows` & Capture

Siapkan **3 tab/jendela terminal** di dalam folder `TUBES-SDN-Kel2-23-GAB-02`:

### 1. Terminal 1 — Nyalakan POX Controller (Anti-Loop STP)
```bash
bash controller/start_pox_stp.sh
```
Biarkan Terminal 1 tetap menyala sepanjang pengujian.

### 2. Terminal 2 — Jalankan Topologi Mininet Leaf-Spine 4×3
```bash
sudo python3 topology/custom_topo.py
```
**PENTING**: Setelah prompt `mininet>` muncul, **tunggu 15–20 detik** sampai di Terminal 1 log `SpanningTree` selesai membentuk pohon bebas loop (baris `[CONNECT] Switch s1..s7` sudah lengkap).

### 3. Terminal 3 + Terminal 2 — Rekam Packet Capture OpenFlow (`tshark`) & Tes `pingall`
1. Di **Terminal 3**, mulai perekaman kanal kontrol POX (`tcp port 6633`, durasi 25 detik):
   ```bash
   bash scripts/capture_stage2_evidence.sh pcap
   ```
2. Begitu di Terminal 3 muncul tulisan `Capturing on 'lo'`, langsung ketik di **Terminal 2** (`mininet>`):
   ```text
   mininet> pingall
   ```
3. **Target Sukses**: `*** Results: 0% dropped (30/30 received)`.
4. **SCREENSHOT WAJIB #1 → `diagrams/pingall.png`**: Ambil screenshot **Terminal 2** yang memperlihatkan banner `Leaf-Spine 4x3` + hasil `mininet> pingall` (`0% dropped`).
5. **Screenshot Disarankan #1 → `diagrams/pox_stp_status.png`**: Ambil screenshot **Terminal 1** yang memperlihatkan log POX (`[CONNECT] Switch s1..s7` & status port STP).

### 4. Terminal 3 — Rekam & Tampilkan `ovs-ofctl dump-flows`
Masih dengan Mininet berjalan di Terminal 2, jalankan di **Terminal 3**:
```bash
bash scripts/capture_stage2_evidence.sh flows
```
- **Output Otomatis**: Seluruh tabel port & flow `s1..s7` tersimpan di `results/raw/flow_table.txt`.
- **SCREENSHOT WAJIB #2 → `diagrams/dump_flows.png`**: Ambil screenshot **Terminal 3** yang menampilkan output `dump-flows s5` dan `dump-flows s1` (lengkap dengan `in_port`, `dl_dst`, `actions=output:...`, `n_packets`).

---

## Tahap 3 — Uji OVS HTB QoS (Skenario 2B) & Link Failure `s5–s1` (Skenario 3)

### A. Menguji Skenario 2B (OVS HTB QoS `enqueue`)
Dengan POX (Terminal 1) dan Mininet (Terminal 2) masih aktif:
1. Di **Terminal 3**, pasang antrean HTB QoS + flow `enqueue`:
   ```bash
   bash controller/setup_htb_qos.sh
   ```
2. **Screenshot Disarankan #2 → `diagrams/ovs_htb_qos.png`**: Ambil screenshot **Terminal 3** yang memperlihatkan daftar `queue` HTB dan rule `enqueue:1:1` / `enqueue:1:2` pada `s5` & `s1`. *(Bukti teks otomatis tersimpan di `results/raw/htb_qos_status.txt`).*
3. *(Tes cepat opsional membuktikan HTB bekerja)* Di **Terminal 2 (`mininet>`)**:
   ```text
   mininet> h5 iperf3 -s -D
   mininet> h6 iperf3 -s -D
   mininet> h2 iperf3 -c 10.0.0.6 -t 10 &
   mininet> h1 iperf3 -c 10.0.0.5 -t 10
   ```
   Perhatikan bahwa aliran prioritas `h1 → h5` mendapat mayoritas bandwidth (~75+ Mbps) sementara `h2 → h6` dibatasi ke ~20–25 Mbps.
4. Setelah tes selesai, bersihkan aturan HTB QoS dari **Terminal 3** dan *restart* Mininet agar *netem delay* kembali bersih:
   ```bash
   bash controller/teardown_htb_qos.sh
   ```
   Lalu di **Terminal 2**: ketik `exit`, bersihkan jika perlu (`sudo mn -c`), dan jalankan ulang `sudo python3 topology/custom_topo.py` (tunggu 15–20 detik + `pingall` 0% dropped).

### B. Menguji Skenario 3 (`link s5 s1 down` & *STP Failover*)
1. Pastikan di Terminal 2 `pingall` sudah `0% dropped`.
2. Di **Terminal 2 (`mininet>`)**, jalankan ping cepat berinterval 0,2 detik di latar, lalu putus link aktif `s5–s1` setelah ~3 detik:
   ```text
   mininet> h1 ping -i 0.2 -c 60 10.0.0.5 > /tmp/s3_recovery_check.txt &
   mininet> link s5 s1 down
   ```
3. Tunggu ~10–15 detik, lalu cek hasil pemulihan ping di Terminal 2:
   ```text
   mininet> sh tail -n 20 /tmp/s3_recovery_check.txt
   ```
4. Di **Terminal 3**, rekam bukti port `LINK_DOWN` dan perpindahan jalur ke `s2`:
   ```bash
   bash scripts/verify_stage3_failover.sh
   ```
5. **Screenshot Disarankan #3 → `diagrams/stp_failover.png`**: Ambil screenshot berdampingan **Terminal 2** (`link s5 s1 down` + output `tail /tmp/s3_recovery_check.txt`) atau **Terminal 1** (log `[FAILOVER] Membersihkan stale flow IPv4/ARP`) bersama hasil `verify_stage3_failover.sh`.

*(Jika pengujian selesai, ketik `exit` di Terminal 2 dan tekan `Ctrl+C` di Terminal 1).*

---

## Langkah Akhir — Push Hasil Bukti dari VM ke GitHub (Untuk Masuk Tahap 4)

Setelah seluruh file bukti di VM selesai diambil:
1. Pastikan file screenshot yang Anda simpan di folder `diagrams/` sudah bernama:
   - `diagrams/pingall.png` *(wajib)*
   - `diagrams/dump_flows.png` *(wajib)*
   - *(opsional/disarankan)* `diagrams/vm_env_check.png`, `diagrams/pox_stp_status.png`, `diagrams/ovs_htb_qos.png`, `diagrams/stp_failover.png`
2. Pastikan file data mentah di `results/raw/` sudah ada:
   - `results/raw/vm_env_info.txt`
   - `results/raw/flow_table.txt`
   - `results/raw/openflow_capture.pcap`
   - `results/raw/htb_qos_status.txt`
   - `results/raw/stp_failover_verify.txt`
3. Push kembali ke GitHub dari terminal VM:
   ```bash
   git add results/raw/* diagrams/*.png
   git commit -m "data(vm): upload Tahap 1-3 logs, pcap, flow table & screenshots"
   git push origin HEAD
   ```
4. Kabari di chat begitu selesai push — saya akan langsung melakukan `git pull` ke Windows, mengunci **Tabel II**, dan menyusun **Tahap 4** (naskah final **Bab III.A, III.B, dan IV.A**).

---

## Troubleshooting Cepat

| Masalah di VM | Penyebab | Solusi Cepat |
| :--- | :--- | :--- |
| `RTNETLINK answers: File exists` atau switch sisa sesi lama saat start Mininet | Sesi Mininet sebelumnya tertutup paksa | Jalankan `sudo mn -c` lalu jalankan ulang `sudo python3 topology/custom_topo.py` |
| `pingall` masih ada *drop* pada percobaan pertama | POX STP belum selesai konvergen | Tunggu 15–20 detik setelah `net.start()`, lalu ulangi `mininet> pingall` |
| `Address already in use` di Terminal 1 (`6633`) | Proses POX/controller lama masih hidup | Jalankan `sudo pkill -f pox.py` lalu jalankan ulang `bash controller/start_pox_stp.sh` |
| `Permission denied` saat `tshark` / `ovs-ofctl` | Tidak memakai `sudo` | Skrip sudah menyertakan `sudo`; masukkan password user VM saat diminta |
