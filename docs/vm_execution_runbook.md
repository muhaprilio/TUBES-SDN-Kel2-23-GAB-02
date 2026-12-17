# Panduan Eksekusi VM Ubuntu (*Step-by-Step Runbook*) — Tahap 1 s.d. Tahap 3

Panduan ini disusun khusus untuk porsi **Anggota 1 + Anggota 2** (**Kelompok 2 — 23-GAB-02**) menggunakan **Mode Sederhana** (**POX bawaan murni + 3 Skenario Wajib**). Seluruh skrip sudah terpasang di GitHub, jadi di dalam **VM Ubuntu** Anda cukup melakukan **1 kali `git pull`** lalu mengikuti perintah di bawah secara berurutan.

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

### 1. Terminal 1 — Nyalakan POX Controller Bawaan (Anti-Loop STP)
```bash
bash controller/start_pox_stp.sh
```
*(Atau boleh juga langsung menjalankan: `pox log.level --INFO openflow.discovery --eat-early-packets openflow.spanning_tree --no-flood --hold-down forwarding.l2_learning`).*  
Biarkan Terminal 1 tetap menyala sepanjang pengujian.

### 2. Terminal 2 — Jalankan Topologi Mininet Leaf-Spine 4×3
```bash
sudo python3 topology/custom_topo.py
```
*(Alternatif gaya perintah praktikum kelas: `sudo mn --custom topology/custom_topo.py --topo leafspine --switch ovsk,protocols=OpenFlow10 --link tc --controller=remote,ip=127.0.0.1,port=6633`).*

**PENTING**: Setelah prompt `mininet>` muncul, **tunggu 15–20 detik** sampai di Terminal 1 log `SpanningTree` selesai membentuk pohon bebas loop.

### 3. Terminal 3 + Terminal 2 — Rekam Packet Capture OpenFlow (Wireshark / `tshark`) & Tes `pingall`
Anda dapat merekam paket OpenFlow 1.0 lewat skrip `tshark` di bawah lalu membukanya di **Wireshark GUI** (atau langsung *live capture* di Wireshark GUI pada interface **`lo` (Loopback)** dengan filter `tcp.port == 6633` / `openflow_v1`):

1. Di **Terminal 3**, mulai perekaman kanal kontrol POX (`tcp port 6633`, durasi 25 detik):
   ```bash
   bash scripts/capture_stage2_evidence.sh pcap
   ```
2. Begitu di Terminal 3 muncul tulisan `Capturing on 'lo'`, langsung ketik di **Terminal 2** (`mininet>`):
   ```text
   mininet> pingall
   ```
3. **Target Sukses**: `*** Results: 0% dropped (30/30 received)`.
4. **SCREENSHOT WAJIB #1 → `diagrams/pingall.png`**: Ambil screenshot **Terminal 2** yang memperlihatkan `=== Leaf-Spine 4x3 Aktif ===` + hasil `mininet> pingall` (`0% dropped`).
5. **Screenshot Disarankan #1 → `diagrams/pox_stp_status.png`**: Ambil screenshot **Terminal 1** yang memperlihatkan log POX (`openflow.discovery` / `openflow.spanning_tree` memblokir port loop).
6. **Analisis & Screenshot di Wireshark GUI → `diagrams/wireshark_openflow.png` *(Disarankan)***:
   Buka file hasil capture langsung di **Wireshark GUI**:
   ```bash
   wireshark results/raw/openflow_capture.pcap &
   ```
   Masukkan **Display Filter** `openflow_v1` (atau `tcp.port == 6633`), lalu pastikan terlihat pesan kontrol `OFPT_PACKET_IN`, `OFPT_FLOW_MOD`, dan `OFPT_PACKET_OUT` dari POX Controller (`127.0.0.1:6633`).

### 4. Terminal 3 — Rekam & Tampilkan `ovs-ofctl dump-flows`
Masih dengan Mininet berjalan di Terminal 2, jalankan di **Terminal 3**:
```bash
bash scripts/capture_stage2_evidence.sh flows
```
- **Output Otomatis**: Seluruh tabel port & flow `s1..s7` tersimpan di `results/raw/flow_table.txt`.
- **SCREENSHOT WAJIB #2 → `diagrams/dump_flows.png`**: Ambil screenshot **Terminal 3** yang menampilkan output `dump-flows s5` dan `dump-flows s1` (lengkap dengan `in_port`, `dl_dst`, `actions=output:...`, `n_packets`).

---

## Tahap 3 — Verifikasi Mekanisme Link Failure `link s5 s1 down` (Skenario 3)

Sebelum Anggota 3 mengambil data penuh 3× run untuk **Skenario 1 (Baseline)**, **Skenario 2 (Background Traffic)**, dan **Skenario 3 (Link Failure)**, pastikan mekanisme putus link `s5–s1` bekerja dengan baik:

1. Pastikan di Terminal 2 `pingall` sudah `0% dropped`.
2. Di **Terminal 2 (`mininet>`)**, jalankan ping cepat berinterval 0,2 detik di latar, lalu putus link aktif `s5–s1`:
   ```text
   mininet> h1 ping -i 0.2 -c 100 10.0.0.5 > /tmp/s3_recovery_check.txt &
   mininet> link s5 s1 down
   ```
3. **Catatan Alami POX Bawaan**: Karena memakai modul bawaan `forwarding.l2_learning`, *flow entry* lama memiliki *timeout* alami sekitar **10–30 detik** sebelum *failover* ke Spine cadangan (`s2`) aktif penuh. Tunggu **25–35 detik**, lalu cek hasil pemulihan ping di Terminal 2:
   ```text
   mininet> sh tail -n 25 /tmp/s3_recovery_check.txt
   ```
   *(Waktu jeda berhentinya balasan `icmp_seq` hingga nyambung kembali itulah nilai **STP recovery time** yang dicatat pada Skenario 3!)*
4. Di **Terminal 3**, rekam bukti port `LINK_DOWN` dan perpindahan jalur ke `s2`:
   ```bash
   bash scripts/verify_stage3_failover.sh
   ```
5. **Screenshot Disarankan #2 → `diagrams/stp_failover.png`**: Ambil screenshot berdampingan **Terminal 2** (`link s5 s1 down` + output `tail /tmp/s3_recovery_check.txt`) bersama hasil `verify_stage3_failover.sh`.

*(Jika pengujian selesai, ketik `exit` di Terminal 2 dan tekan `Ctrl+C` di Terminal 1).*

---

## Langkah Akhir — Push Hasil Bukti dari VM ke GitHub (Untuk Masuk Tahap 4)

Setelah seluruh file bukti di VM selesai diambil:
1. Pastikan file screenshot yang Anda simpan di folder `diagrams/` sudah bernama:
   - `diagrams/pingall.png` *(wajib)*
   - `diagrams/dump_flows.png` *(wajib)*
   - *(opsional/disarankan)* `diagrams/vm_env_check.png`, `diagrams/pox_stp_status.png`, `diagrams/wireshark_openflow.png`, `diagrams/stp_failover.png`
2. Pastikan file data mentah di `results/raw/` sudah ada:
   - `results/raw/vm_env_info.txt`
   - `results/raw/flow_table.txt`
   - `results/raw/openflow_capture.pcap`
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

---

## Rujukan Penjelasan Teknis (Presentasi & Q&A)

Untuk alasan lengkap kenapa kode `topology/custom_topo.py` dan `controller/start_pox_stp.sh` disusun demikian dibandingkan modul praktikum kelas (serta jawaban cepat Q&A soal router, Southbound API, dan perbedaan dengan paper referensi *Sultan et al., 2020*), lihat [`docs/qa_penjelasan_kode_dan_arsitektur.md`](./qa_penjelasan_kode_dan_arsitektur.md).
