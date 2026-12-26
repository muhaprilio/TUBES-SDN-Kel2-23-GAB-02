# Panduan Eksekusi VM Ubuntu (*Step-by-Step Runbook*) — Tahap 1 s.d. Tahap 3

Panduan ini disusun khusus untuk porsi **Anggota 1 + Anggota 2** (**Kelompok 2 — 23-GAB-02**) menggunakan **Mode Sederhana** (**POX bawaan murni + 3 Skenario Wajib**). Seluruh file dan skrip sudah terpasang di GitHub, jadi di dalam **VM Ubuntu** Anda cukup melakukan **1 kali `git pull`** lalu mengikuti langkah di bawah secara berurutan.

> **Strategi Eksekusi yang Disarankan**:
> - **Tahap 1 (Setup VM)**: Gunakan **skrip** (`sudo bash scripts/setup_vm_ubuntu.sh`) agar instalasi Mininet, OVS, Wireshark, dan Python 3.9 terisolasi untuk POX berjalan mulus tanpa error manual.
> - **Tahap 2 & Tahap 3 (Simulasi & Bukti)**: Setiap langkah menyediakan **Metode Utama (Recommended — Manual Terminal + Wireshark GUI)** agar alur mudah dipahami, perintah asli terlihat langsung pada screenshot laporan/PPT, dan mudah dijelaskan saat Q&A. **Alternatif Cepat (Via Skrip)** tetap dipertahankan di setiap langkah bila ingin otomatisasi log sekaligus.
> - **Aturan `sudo` vs `git`**: Seluruh perintah setup, POX, Mininet, OVS, dan Wireshark langsung memakai **`sudo`** agar tidak perlu mengubah privilege/grup user VM; sebaliknya, seluruh perintah **`git` (`git pull`, `git add`, `git commit`, `git push`) WAJIB dijalankan TANPA `sudo`** agar kredensial GitHub & ownership repository tidak terkena error `dubious ownership`.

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

## Tahap 1 — Setup VM & Pengambilan Data Tabel II *(Recommended: Via Skrip)*

Jalankan satu kali di terminal VM:
```bash
sudo bash scripts/setup_vm_ubuntu.sh
cat results/raw/vm_env_info.txt
```
- **Target Sukses**: Muncul pesan hijau `[OK] Seluruh komponen Mininet, OVS, POX (OpenFlow 1.0 STP), iperf3, Wireshark (GUI), dan tshark siap digunakan!` serta file `results/raw/vm_env_info.txt` terisi penuh.
- **Catatan Wireshark GUI**: Di Tahap 2 nanti Anda bisa langsung membuka Wireshark dengan `sudo wireshark &` tanpa perlu *logout–login* atau mengatur hak grup `wireshark` secara manual.
- **Screenshot Tahap 1 (Opsional — untuk Slide)**: `diagrams/vm_env_check.png` (bagian output `[PASS]` & `[OK]`).

---

## Tahap 2 — Menjalankan POX STP, Topologi 4×3, `pingall`, Wireshark & `dump-flows`

Siapkan **3 tab/jendela terminal** di dalam folder `TUBES-SDN-Kel2-23-GAB-02` (dan **Wireshark GUI** untuk perekaman paket OpenFlow):

### 1. Terminal 1 — Nyalakan POX Controller Bawaan (Anti-Loop STP)

**Metode Utama (Recommended — Manual Terminal):**
```bash
sudo env PYTHONPATH=controller pox log.level --INFO \
  openflow.discovery --eat-early-packets \
  pox_stp_fix \
  openflow.spanning_tree --no-flood --hold-down \
  forwarding.l2_learning
```
*(Modul `pox_stp_fix` hanya ~15 baris untuk memperbaiki bug urutan `_delete_links()` di POX `halosaur` agar failover STP Skenario 3 berjalan deterministik.)*

**Alternatif Cepat (Via Skrip):**
```bash
sudo bash controller/start_pox_stp.sh
```

Biarkan Terminal 1 tetap menyala sepanjang pengujian.

### 2. Terminal 2 — Jalankan Topologi Mininet Leaf-Spine 4×3

**Metode Utama (Recommended — Manual Terminal):**
```bash
sudo python3 topology/custom_topo.py
```

**Alternatif Gaya Praktikum Kelas (`mn --custom`):**
```bash
sudo mn --custom topology/custom_topo.py --topo leafspine --switch ovsk,protocols=OpenFlow10 --link tc --controller=remote,ip=127.0.0.1,port=6633
```

**PENTING**: Setelah prompt `mininet>` muncul, **tunggu 15–20 detik** sampai di Terminal 1 log `SpanningTree` selesai membentuk pohon bebas loop.

### 3. Wireshark GUI + Terminal 2 — Rekam Paket OpenFlow 1.0 & Tes `pingall`

> **Catatan**: Jika Anda sudah merekam langsung memakai **Wireshark GUI**, langkah skrip `capture_stage2_evidence.sh pcap` di bawah **tidak perlu dijalankan lagi** karena fungsinya sama-sama merekam interface `lo` port `6633`.

#### Metode Utama (Recommended — Wireshark GUI Langsung)
1. Buka **Wireshark GUI** dari **Terminal 3** dengan `sudo`:
   ```bash
   sudo wireshark &
   ```
   *(Jika muncul pop-up peringatan **"Running as user root..."**, langsung klik **OK** — ini normal untuk lingkungan lab VM).*
2. Pilih interface **`Loopback: lo`**, lalu klik ikon sirip hiu biru (**Start capturing packets**).
3. Segera kembali ke **Terminal 2 (`mininet>`)** dan jalankan uji konektivitas menyeluruh:
   ```text
   mininet> pingall
   ```
   **Target Sukses**: `*** Results: 0% dropped (30/30 received)`.
4. Setelah `pingall` selesai, klik tombol kotak merah (**Stop**) di Wireshark.
5. Ketik **Display Filter** di kolom atas Wireshark:
   ```text
   openflow_v1
   ```
   *(atau `tcp.port == 6633` jika ingin melihat handshake TCP + OpenFlow sekaligus)*. Pastikan terlihat pesan kontrol `OFPT_PACKET_IN`, `OFPT_FLOW_MOD`, dan `OFPT_PACKET_OUT` pada `127.0.0.1:6633`.
6. Simpan hasil capture lewat menu **File → Save As** ke `results/raw/openflow_capture.pcap`.

#### Alternatif Cepat (Via Skrip `tshark` di Terminal 3)
1. Di **Terminal 3**, mulai perekaman kanal kontrol POX (`tcp port 6633`, durasi 25 detik):
   ```bash
   sudo bash scripts/capture_stage2_evidence.sh pcap
   ```
2. Begitu muncul `Capturing on 'lo'`, jalankan `pingall` di **Terminal 2 (`mininet>`)**.
3. Setelah selesai, buka file hasil capture di Wireshark GUI untuk inspeksi & screenshot:
   ```bash
   sudo wireshark results/raw/openflow_capture.pcap &
   ```

#### Daftar Screenshot Langkah 2.3
- **SCREENSHOT WAJIB #1 → `diagrams/pingall.png`**: Ambil screenshot **Terminal 2** yang memperlihatkan banner `=== Leaf-Spine 4x3 Aktif ===` + hasil `mininet> pingall` (`0% dropped`).
- **Screenshot Disarankan #1 → `diagrams/pox_stp_status.png`**: Ambil screenshot **Terminal 1** yang memperlihatkan log POX (`openflow.discovery` / `openflow.spanning_tree` memblokir port loop).
- **Screenshot Disarankan #2 → `diagrams/wireshark_openflow.png`**: Ambil screenshot **Wireshark GUI** dengan filter `openflow_v1` yang menampilkan pesan `OFPT_PACKET_IN`, `OFPT_FLOW_MOD`, dan `OFPT_PACKET_OUT`.

### 4. Terminal 3 — Verifikasi & Rekam `ovs-ofctl dump-flows` *(Tetap Wajib Meski Ada Wireshark)*

> **Kenapa tetap wajib meskipun sudah ada Wireshark?**  
> Wireshark hanya merekam *paket yang lewat di kabel/loopback*, sedangkan `ovs-ofctl dump-flows` menampilkan **isi tabel flow aktual yang terpasang di memori switch Open vSwitch** (`in_port`, `dl_dst`, `actions=output:...`, `n_packets`). Bukti ini juga diwajibkan oleh PPT Dosen Slide 4 dan Template Laporan Bab IV.A.

Masih dengan Mininet berjalan di Terminal 2, pilih salah satu cara di **Terminal 3**:

**Metode Utama (Recommended — Manual Terminal):**
```bash
sudo ovs-ofctl -O OpenFlow10 dump-flows s5
sudo ovs-ofctl -O OpenFlow10 dump-flows s1
```
*(Opsional — untuk sekaligus menyimpan seluruh flow table `s1..s7` ke arsip data mentah `results/raw/flow_table.txt` untuk Lampiran & Tahap 4:)*
```bash
mkdir -p results/raw
for sw in s1 s2 s3 s4 s5 s6 s7; do
  echo "=== dump-flows $sw ==="
  sudo ovs-ofctl -O OpenFlow10 dump-flows "$sw"
done | tee results/raw/flow_table.txt
```

**Alternatif Cepat (Via Skrip):**
```bash
sudo bash scripts/capture_stage2_evidence.sh flows
```
*(Otomatis menyimpan tabel port & flow `s1..s7` ke `results/raw/flow_table.txt` dan menampilkan ringkasan `s5` serta `s1` di layar).*

- **SCREENSHOT WAJIB #2 → `diagrams/dump_flows.png`**: Ambil screenshot **Terminal 3** yang menampilkan perintah dan output `sudo ovs-ofctl -O OpenFlow10 dump-flows s5` serta `s1` (lengkap dengan `in_port`, `dl_dst`, `actions=output:...`, `n_packets`).

---

## Tahap 3 — Verifikasi Mekanisme Link Failure `link s5 s1 down` (Skenario 3)

Sebelum Anggota 3 mengambil data penuh 3× run (`iperf3` TCP untuk **Throughput**, `iperf3 -u` UDP untuk **Jitter & Packet Loss**) pada **Skenario 1 (Baseline)**, **Skenario 2 (Background Traffic)**, dan **Skenario 3 (Link Failure)**, pastikan mekanisme putus link `s5–s1` bekerja dengan baik:

1. Pastikan di Terminal 2 `pingall` sudah `0% dropped`.
2. Di **Terminal 2 (`mininet>`)**, putus link aktif `s5–s1`:
   ```text
   mininet> link s5 s1 down
   ```
3. **Catatan Alami POX Bawaan**: Karena memakai modul bawaan `forwarding.l2_learning`, *flow entry* lama memiliki *timeout* alami hingga **30 detik** (`hard_timeout=30`) dan tabel MAC (`macToPort`) diperbarui saat switch menerima *Broadcast ARP* dari jalur baru. Tunggu **32–35 detik**, bersihkan cache ARP host agar memicu *Broadcast ARP* lewat jalur Spine cadangan (`s2`), lalu pastikan jalur `h1 → h5` pulih dengan `ping` & `iperf3` di Terminal 2:
   ```text
   mininet> h1 ip neigh flush all
   mininet> h5 ip neigh flush all
   mininet> h1 ping -c 3 10.0.0.5
   mininet> h5 iperf3 -s -D
   mininet> h1 iperf3 -c 10.0.0.5 -t 10
   ```
4. **Cek Status Port `LINK_DOWN` & Jalur Cadangan `s2` di Terminal 3 *(Opsional, Sangat Disarankan)***:  
   *(Wireshark hanya menampilkan pesan `OFPT_PORT_STATUS`/`OFPT_FLOW_MOD`; perintah OVS di bawah membuktikan langsung status fisik `s5-eth1 LINK_DOWN` dan flow baru yang terpasang di `s2`.)*

   **Metode Utama (Recommended — Manual Terminal):**
   ```bash
   sudo ovs-ofctl -O OpenFlow10 show s5
   sudo ovs-ofctl -O OpenFlow10 dump-flows s2
   ```
   *(Opsional jika ingin sekalian menyimpan ke `results/raw/stp_failover_verify.txt`: tambahkan `| tee results/raw/stp_failover_verify.txt` atau gunakan alternatif skrip di bawah.)*

   **Alternatif Cepat (Via Skrip):**
   ```bash
   sudo bash scripts/verify_stage3_failover.sh
   ```

5. **Screenshot Disarankan #3 → `diagrams/stp_failover.png`**: Ambil screenshot **Terminal 2** (`link s5 s1 down` + hasil tes `iperf3` jalur cadangan) bersama output `show s5` / `dump-flows s2` di Terminal 3.

*(Jika verifikasi failover selesai, ketik `exit` di Terminal 2 sebelum menjalankan skrip uji QoS otomatis di bawah agar tidak bentrok dengan Mininet yang masih berjalan).*

---

## Tahap 3B — Pengambilan Data Mentah QoS (4 Metrik × 3 Skenario × Min. 3× Run)

Pastikan **Terminal 1 tetap menjalankan POX (`sudo bash controller/start_pox_stp.sh`)**, sedangkan Terminal 2 sebelumnya sudah di-`exit` (bila perlu bersihkan sisa switch: `sudo mn -c`).

### 1. Metode Otomatis Terpadu (`scripts/run_qos_tests.py`) — Bisa Per Metrik atau Semua Sekaligus
Skrip terpadu `scripts/run_qos_tests.py` mendukung pengambilan data **per metrik** (tanpa menimpa log metrik lain yang sudah ada) maupun **semuanya sekaligus**, serta mendukung filter `--scenario`:

```bash
# A. Ambil KHUSUS Delay (ping) untuk Skenario 1, 2, 3 (~2–3 menit, tidak menimpa 18 log iperf3 lama):
sudo python3 scripts/run_qos_tests.py --metric delay

# B. Ambil KHUSUS Throughput TCP (iperf3):
sudo python3 scripts/run_qos_tests.py --metric tcp

# C. Ambil KHUSUS Jitter & Packet Loss UDP (iperf3 -u -b 50M):
sudo python3 scripts/run_qos_tests.py --metric udp

# D. Ambil SEMUA 4 Metrik sekaligus (Delay + TCP + UDP × 3 Skenario × 3 Run):
sudo python3 scripts/run_qos_tests.py --metric all --runs 3 --duration 15 --udp-bw 50M --bg-bw 25M

# E. Contoh jalankan 1 skenario saja (baseline | bg_traffic | link_failure):
sudo python3 scripts/run_qos_tests.py --metric delay --scenario bg_traffic
```

- **Keamanan File & Output Layar**:
  - Setiap run mencetak ringkasan hasil (`RTT_avg`, `One-Way Delay = RTT/2`, atau baris `receiver` `iperf3`) langsung di layar agar siap di-screenshot.
  - Skrip otomatis mengembalikan kepemilikan file (`chown` ke user pemanggil, mode `0644`) dan tidak menimpa `results/raw/pingall_verify.txt` yang sudah berstatus `PASS` saat menjalankan mode per-metrik.
  - Pada Skenario 2 (`bg_traffic`), beban latar default adalah **`--bg-bw 25M`** per aliran (`h2 → h6` & `h3 → h4`, total `50 Mbps`) agar aman dari *LLDP timeout* POX.

### 2. Metode Manual Lengkap di `mininet>` — `iperf3` (3 Skenario × 3 Run dengan `| tee`)
Saat menjalankan `sudo python3 topology/custom_topo.py` (pastikan POX di Terminal 1 aktif dan `pingall` sudah `0% dropped`), setiap perintah di bawah dapat memakai `| tee results/raw/...` supaya outputnya **tetap tampil di layar** (bisa di-screenshot) **sekaligus tersimpan otomatis** dengan format nama file yang langsung bisa dibaca `scripts/parse_qos.py` & `scripts/plot_qos.py` (`{baseline,bg_traffic,link_failure}_iperf_{tcp,udp}_run{1..3}.txt`).

#### Persiapan Awal di `mininet>` (Sekali Saja)
```text
mininet> h1 mkdir -p results/raw
mininet> h5 iperf3 -s -D
mininet> h6 iperf3 -s -D
mininet> h4 iperf3 -s -D
```

#### Skenario 1 — Baseline (`h1 → h5`, Tanpa Beban Latar)
Ulangi **3 kali** (`run1` → `run2` → `run3`):
```text
# Run 1 — TCP (Throughput) & UDP (Jitter + Packet Loss)
mininet> h1 iperf3 -c 10.0.0.5 -t 15 | tee results/raw/baseline_iperf_tcp_run1.txt
mininet> h1 iperf3 -c 10.0.0.5 -u -b 50M -t 15 | tee results/raw/baseline_iperf_udp_run1.txt

# Run 2
mininet> h1 iperf3 -c 10.0.0.5 -t 15 | tee results/raw/baseline_iperf_tcp_run2.txt
mininet> h1 iperf3 -c 10.0.0.5 -u -b 50M -t 15 | tee results/raw/baseline_iperf_udp_run2.txt

# Run 3
mininet> h1 iperf3 -c 10.0.0.5 -t 15 | tee results/raw/baseline_iperf_tcp_run3.txt
mininet> h1 iperf3 -c 10.0.0.5 -u -b 50M -t 15 | tee results/raw/baseline_iperf_udp_run3.txt
```

#### Skenario 2 — Background Traffic East-West (`h1 → h5` + Paralel `h2 → h6` & `h3 → h4`)
Karena beban latar (`h2` & `h3`) berdurasi `18` detik, jalankan ulang pasangan `h2` & `h3` sebelum **setiap** tes TCP maupun UDP (tunggu ~4 detik setelah satu tes selesai sebelum lanjut ke blok berikutnya). Beban latar dibakukan **`-b 25M` per aliran (`25M × 2 = 50 Mbps`)** agar link `100 Mbps` tetap terbebani tanpa membuang paket kontrol LLDP milik POX `openflow.discovery` (*timeout* 5 detik). Output `h2`/`h3` diarahkan ke `/dev/null` agar tampilan hasil `h1` tetap bersih saat di-screenshot:
```text
# --- Run 1 (TCP) ---
mininet> h2 iperf3 -c 10.0.0.6 -u -b 25M -t 18 >/dev/null 2>&1 &
mininet> h3 iperf3 -c 10.0.0.4 -u -b 25M -t 18 >/dev/null 2>&1 &
mininet> h1 iperf3 -c 10.0.0.5 -t 15 | tee results/raw/bg_traffic_iperf_tcp_run1.txt

# (Tunggu ~4 detik, lalu Run 1 UDP)
mininet> h2 iperf3 -c 10.0.0.6 -u -b 25M -t 18 >/dev/null 2>&1 &
mininet> h3 iperf3 -c 10.0.0.4 -u -b 25M -t 18 >/dev/null 2>&1 &
mininet> h1 iperf3 -c 10.0.0.5 -u -b 50M -t 15 | tee results/raw/bg_traffic_iperf_udp_run1.txt

# --- Run 2 (TCP) ---
mininet> h2 iperf3 -c 10.0.0.6 -u -b 25M -t 18 >/dev/null 2>&1 &
mininet> h3 iperf3 -c 10.0.0.4 -u -b 25M -t 18 >/dev/null 2>&1 &
mininet> h1 iperf3 -c 10.0.0.5 -t 15 | tee results/raw/bg_traffic_iperf_tcp_run2.txt

# (Tunggu ~4 detik, lalu Run 2 UDP)
mininet> h2 iperf3 -c 10.0.0.6 -u -b 25M -t 18 >/dev/null 2>&1 &
mininet> h3 iperf3 -c 10.0.0.4 -u -b 25M -t 18 >/dev/null 2>&1 &
mininet> h1 iperf3 -c 10.0.0.5 -u -b 50M -t 15 | tee results/raw/bg_traffic_iperf_udp_run2.txt

# --- Run 3 (TCP) ---
mininet> h2 iperf3 -c 10.0.0.6 -u -b 25M -t 18 >/dev/null 2>&1 &
mininet> h3 iperf3 -c 10.0.0.4 -u -b 25M -t 18 >/dev/null 2>&1 &
mininet> h1 iperf3 -c 10.0.0.5 -t 15 | tee results/raw/bg_traffic_iperf_tcp_run3.txt

# (Tunggu ~4 detik, lalu Run 3 UDP)
mininet> h2 iperf3 -c 10.0.0.6 -u -b 25M -t 18 >/dev/null 2>&1 &
mininet> h3 iperf3 -c 10.0.0.4 -u -b 25M -t 18 >/dev/null 2>&1 &
mininet> h1 iperf3 -c 10.0.0.5 -u -b 50M -t 15 | tee results/raw/bg_traffic_iperf_udp_run3.txt
```

#### Skenario 3 — Link Failure (`link s5 s1 down`, Jalur Cadangan via `s2`)
1. Putus link `s5–s1`, tunggu **~32 detik** hingga *timeout* flow lama POX & konvergensi STP stabil, bersihkan cache ARP, lalu pancing jalur baru dengan 4 `ping`:
```text
mininet> link s5 s1 down
# (Tunggu ~32 detik agar timeout flow lama & STP failover stabil)
mininet> h1 ip neigh flush all
mininet> h5 ip neigh flush all
mininet> h1 ping -c 4 10.0.0.5
```
2. Setelah ping balasan masuk (`0% packet loss`), jalankan **3× run** TCP + UDP:
```text
# Run 1
mininet> h1 iperf3 -c 10.0.0.5 -t 15 | tee results/raw/link_failure_iperf_tcp_run1.txt
mininet> h1 iperf3 -c 10.0.0.5 -u -b 50M -t 15 | tee results/raw/link_failure_iperf_udp_run1.txt

# Run 2
mininet> h1 iperf3 -c 10.0.0.5 -t 15 | tee results/raw/link_failure_iperf_tcp_run2.txt
mininet> h1 iperf3 -c 10.0.0.5 -u -b 50M -t 15 | tee results/raw/link_failure_iperf_udp_run2.txt

# Run 3
mininet> h1 iperf3 -c 10.0.0.5 -t 15 | tee results/raw/link_failure_iperf_tcp_run3.txt
mininet> h1 iperf3 -c 10.0.0.5 -u -b 50M -t 15 | tee results/raw/link_failure_iperf_udp_run3.txt
```

*(Setelah ke-18 file `iperf3` terkumpul, Anda bisa lanjut ke Tahap 3C di bawah jika ingin mengambil Delay secara manual di sesi yang sama, atau keluar dari Mininet dengan `mininet> exit` dan hentikan POX dengan `Ctrl+C` di Terminal 1 sebelum masuk ke Tahap 4).*

---

## Tahap 3C — Pengambilan Data Delay Manual di `mininet>` (`ping`, 3 Skenario × 3 Run)

> **Tips Cepat**: Jika ingin cara otomatis tanpa mengetik satu per satu (dan tanpa mengulang 18 tes `iperf3`), cukup jalankan **1 perintah** dari Tahap 3B di atas: `sudo python3 scripts/run_qos_tests.py --metric delay`. Gunakan blok manual di bawah hanya jika Anda ingin menjalankan `ping` langsung dari prompt `mininet>`.

Parameter baku: `h1 LC_ALL=C ping -c 20 -i 0.2 10.0.0.5` (20 paket ICMP, interval `0,2 s` ≈ `4 s` per run → 60 sampel/skenario; prefiks `LC_ALL=C` mencegah error `ping: bad timing interval: 0.2` pada VM Ubuntu berbahasa Indonesia). Format nama file `results/raw/{baseline,bg_traffic,link_failure}_ping_run{1..3}.txt` langsung dibaca oleh `scripts/parse_qos.py` (`One-Way Delay = RTT_avg / 2`).

#### Persiapan Awal di `mininet>` (Sekali Saja)
Pastikan POX di Terminal 1 aktif dan `mininet> pingall` sudah `0% dropped`:
```text
mininet> h1 mkdir -p results/raw
mininet> h6 iperf3 -s -D
mininet> h4 iperf3 -s -D
```

#### Skenario 1 — Baseline Delay (`h1 → h5`, Tanpa Beban Latar)
```text
mininet> h1 LC_ALL=C ping -c 20 -i 0.2 10.0.0.5 | tee results/raw/baseline_ping_run1.txt
mininet> h1 LC_ALL=C ping -c 20 -i 0.2 10.0.0.5 | tee results/raw/baseline_ping_run2.txt
mininet> h1 LC_ALL=C ping -c 20 -i 0.2 10.0.0.5 | tee results/raw/baseline_ping_run3.txt
```

#### Skenario 2 — Background Traffic Delay (`h1 → h5` + Paralel `h2 → h6` & `h3 → h4` `-b 25M`)
Jalankan ulang pasangan `h2` & `h3` sebelum setiap run `ping` (tunggu ~5 detik antar-run agar beban latar 12 detik selesai tuntas):
```text
# Run 1
mininet> h2 iperf3 -c 10.0.0.6 -u -b 25M -t 12 >/dev/null 2>&1 &
mininet> h3 iperf3 -c 10.0.0.4 -u -b 25M -t 12 >/dev/null 2>&1 &
mininet> h1 LC_ALL=C ping -c 20 -i 0.2 10.0.0.5 | tee results/raw/bg_traffic_ping_run1.txt

# (Tunggu ~5 detik, lalu Run 2)
mininet> h2 iperf3 -c 10.0.0.6 -u -b 25M -t 12 >/dev/null 2>&1 &
mininet> h3 iperf3 -c 10.0.0.4 -u -b 25M -t 12 >/dev/null 2>&1 &
mininet> h1 LC_ALL=C ping -c 20 -i 0.2 10.0.0.5 | tee results/raw/bg_traffic_ping_run2.txt

# (Tunggu ~5 detik, lalu Run 3)
mininet> h2 iperf3 -c 10.0.0.6 -u -b 25M -t 12 >/dev/null 2>&1 &
mininet> h3 iperf3 -c 10.0.0.4 -u -b 25M -t 12 >/dev/null 2>&1 &
mininet> h1 LC_ALL=C ping -c 20 -i 0.2 10.0.0.5 | tee results/raw/bg_traffic_ping_run3.txt
```

#### Skenario 3 — Link Failure Delay (`link s5 s1 down`, Jalur Cadangan via `s2`)
1. Putus link `s5–s1`, tunggu **~32 detik**, bersihkan cache ARP, dan pastikan `ping -c 4` sudah `0% packet loss`:
```text
mininet> link s5 s1 down
# (Tunggu ~32 detik agar timeout flow lama & STP failover stabil)
mininet> h1 ip neigh flush all
mininet> h5 ip neigh flush all
mininet> h1 LC_ALL=C ping -c 4 10.0.0.5
```
2. Setelah balasan masuk `0% packet loss`, jalankan **3× run** `ping`:
```text
mininet> h1 LC_ALL=C ping -c 20 -i 0.2 10.0.0.5 | tee results/raw/link_failure_ping_run1.txt
mininet> h1 LC_ALL=C ping -c 20 -i 0.2 10.0.0.5 | tee results/raw/link_failure_ping_run2.txt
mininet> h1 LC_ALL=C ping -c 20 -i 0.2 10.0.0.5 | tee results/raw/link_failure_ping_run3.txt
```

*(Setelah ke-9 file `ping` terkumpul, keluar dari Mininet dengan `mininet> exit` dan hentikan POX dengan `Ctrl+C` di Terminal 1 sebelum melanjutkan ke Tahap 4).*

---

## Tahap 4 — Olah Data Rata-Rata (`Tabel III`) & 4 Grafik 300 DPI

Setelah seluruh 18 file log `iperf3` dan 9 file log `ping` di `results/raw/` terkumpul:
```bash
sudo chown -R "$USER:$USER" results/
python3 scripts/parse_qos.py
python3 scripts/plot_qos.py
```
- **Output yang dihasilkan** *(4 metrik QoS lengkap: Delay, Throughput, Packet Loss, Jitter)*:
  - `results/processed/rekap_qos.csv` (memuat `delay_ms`, `rtt_avg_ms`, `throughput_mbps`, `packet_loss_pct`, `jitter_ms`, serta klasifikasi **ETSI TIPHON** & **ITU-T G.114**)
  - `report/tabel-3-qos.md` (rata-rata Delay One-Way, Throughput TCP, Packet Loss UDP, Jitter UDP + klasifikasi **ETSI TIPHON** & **ITU-T G.114**)
  - `results/processed/grafik_delay.png`, `grafik_throughput.png`, `grafik_packet_loss.png`, `grafik_jitter.png` (4 grafik 300 DPI; `grafik_delay.png` otomatis dibuat bila 9 log `*_ping_run1..3.txt` sudah tersedia)

---

## Langkah Akhir — Push Hasil Bukti dari VM ke GitHub (Untuk Tahap Penulisan Paper)

Setelah seluruh file bukti di VM selesai diambil:
1. Pastikan file screenshot yang Anda simpan di folder `diagrams/` sudah bernama:
   - `diagrams/pingall.png` *(wajib)*
   - `diagrams/dump_flows.png` *(wajib)*
   - *(opsional/disarankan)* `diagrams/vm_env_check.png`, `diagrams/pox_stp_status.png`, `diagrams/wireshark_openflow.png`, `diagrams/stp_failover.png`, `diagrams/stp_failover_ovs.png`, serta `diagrams/qos/*.png` (19 screenshot Tahap 3B)
2. Pastikan file data mentah di `results/raw/` sudah ada:
   - `results/raw/vm_env_info.txt` *(opsional bila versi VM sudah diverifikasi ke `report/tabel-2-lingkungan.md`)*
   - `results/raw/flow_table.txt` *(disarankan — untuk Lampiran & analisis Bab IV.A)*
   - `results/raw/openflow_capture.pcapng` *(hasil Wireshark GUI; atau `.pcap` bila via `tshark`)*
   - `results/raw/stp_failover_verify.txt` *(opsional — jika disimpan pada Tahap 3)*
   - `results/raw/pingall_verify.txt` & `baseline_ping_run1..3.txt`, `bg_traffic_ping_run1..3.txt`, `link_failure_ping_run1..3.txt` *(1 bukti `pingall` + 9 log Delay `ping` dari Tahap 3B/3C)*
   - `results/raw/baseline_iperf_{tcp,udp}_run1..3.txt`, `bg_traffic_iperf_{tcp,udp}_run1..3.txt`, `link_failure_iperf_{tcp,udp}_run1..3.txt` *(18 log `iperf3` utama dari Tahap 3B)*
   - `results/processed/rekap_qos.csv` & 4 grafik (`grafik_delay.png`, `grafik_throughput.png`, `grafik_packet_loss.png`, `grafik_jitter.png`), serta `report/tabel-3-qos.md` *(dari Tahap 4)*
3. Push kembali ke GitHub dari terminal VM:
   ```bash
   # Pastikan seluruh file capture/log yang dibuat lewat sudo bisa dibaca & di-commit user biasa:
   sudo chown -R "$USER:$USER" results/ diagrams/ report/
   sudo chmod -R a+rX results/ diagrams/ report/

   # Jalankan perintah git TANPA sudo (agar kredensial GitHub & ownership repo aman):
   git add results/raw/* results/processed/* diagrams/*.png report/tabel-3-qos.md
   git commit -m "data(vm): upload Tahap 1-4 logs, pcap, flow table, charts & screenshots"
   git push origin HEAD
   ```
4. Kabari di chat begitu selesai push — saya akan langsung melakukan `git pull` ke Windows, mengunci **Tabel II**, dan menyusun **Tahap 4** (naskah final **Bab III.A, III.B, dan IV.A**).

---

## Troubleshooting Cepat

| Masalah di VM | Penyebab | Solusi Cepat |
| :--- | :--- | :--- |
| `RTNETLINK answers: File exists` atau switch sisa sesi lama saat start Mininet | Sesi Mininet sebelumnya tertutup paksa | Jalankan `sudo mn -c` lalu jalankan ulang `sudo python3 topology/custom_topo.py` |
| `pingall` masih ada *drop* pada percobaan pertama | POX STP belum selesai konvergen | Tunggu 15–20 detik setelah `net.start()`, lalu ulangi `mininet> pingall` |
| `Address already in use` di Terminal 1 (`6633`) | Proses POX/controller lama masih hidup | Jalankan `sudo pkill -f pox.py` lalu jalankan ulang POX di Terminal 1 |
| Pop-up *"Running as user root..."* saat membuka Wireshark | Wireshark dijalankan memakai `sudo` | Normal di lingkungan lab VM — cukup klik **OK** untuk melanjutkan |
| `cannot open display` / GUI Wireshark tidak muncul saat `sudo wireshark &` | Sesi desktop Ubuntu Wayland memblokir akses GUI untuk `root` | Jalankan `sudo -E wireshark &` atau ketik `xhost +si:localuser:root` sekali lalu `sudo wireshark &` |
| `Permission denied` saat `tshark` / `ovs-ofctl` / `pox` / skrip | Perintah belum memakai `sudo` | Tambahkan `sudo` di depan perintah (misal `sudo ovs-ofctl ...` atau `sudo bash scripts/...`) |
| `Permission denied` atau `detected dubious ownership` saat `git add` / `git push` | File dibuat oleh `root` lewat `sudo` atau `git` dijalankan dengan `sudo` | Jalankan `sudo chown -R "$USER:$USER" results/ diagrams/`, lalu jalankan `git` **tanpa `sudo`** |
| `No module named 'matplotlib'` saat menjalankan `plot_qos.py` | VM disiapkan sebelum `python3-matplotlib` ditambahkan ke skrip setup | Jalankan `sudo apt-get install -y python3-matplotlib` lalu ulangi `python3 scripts/plot_qos.py` |

---

## Rujukan Penjelasan Teknis (Presentasi & Q&A)

Untuk alasan lengkap kenapa kode `topology/custom_topo.py` dan `controller/start_pox_stp.sh` disusun demikian dibandingkan modul praktikum kelas (serta jawaban cepat Q&A soal router, Southbound API, dan perbedaan dengan paper referensi *Sultan et al., 2020*), lihat [`docs/qa_penjelasan_kode_dan_arsitektur.md`](./qa_penjelasan_kode_dan_arsitektur.md).
