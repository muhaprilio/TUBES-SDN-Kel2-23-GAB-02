# Panduan Eksekusi VM Ubuntu (*Step-by-Step Runbook*) — Tahap 1 s.d. Tahap 3

Panduan ini disusun khusus untuk porsi **Anggota 1 + Anggota 2** (**Kelompok 2 — 23-GAB-02**) menggunakan **Mode Sederhana** (**POX bawaan murni + 3 Skenario Wajib**). Seluruh file dan skrip sudah terpasang di GitHub, jadi di dalam **VM Ubuntu** Anda cukup melakukan **1 kali `git pull`** lalu mengikuti langkah di bawah secara berurutan.

> **Strategi Eksekusi yang Disarankan**:
> - **Tahap 1 (Setup VM)**: Gunakan **skrip** (`bash scripts/setup_vm_ubuntu.sh`) agar instalasi Mininet, OVS, Wireshark, dan Python 3.9 terisolasi untuk POX berjalan mulus tanpa error manual.
> - **Tahap 2 & Tahap 3 (Simulasi & Bukti)**: Setiap langkah menyediakan **Metode Utama (Recommended — Manual Terminal + Wireshark GUI)** agar alur mudah dipahami, perintah asli terlihat langsung pada screenshot laporan/PPT, dan mudah dijelaskan saat Q&A. **Alternatif Cepat (Via Skrip)** tetap dipertahankan di setiap langkah bila ingin otomatisasi log sekaligus.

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
bash scripts/setup_vm_ubuntu.sh
cat results/raw/vm_env_info.txt
```
- **Target Sukses**: Muncul pesan hijau `[OK] Seluruh komponen Mininet, OVS, POX (OpenFlow 1.0 STP), iperf3, dan tshark siap digunakan!` serta file `results/raw/vm_env_info.txt` terisi penuh.
- **Catatan Wireshark GUI**: Skrip otomatis menambahkan user VM ke grup `wireshark`. Jika saat membuka Wireshark nanti interface `lo` belum muncul, lakukan *logout–login* VM satu kali atau jalankan dengan `sudo wireshark &`.
- **Screenshot Tahap 1 (Opsional — untuk Slide)**: `diagrams/vm_env_check.png` (bagian output `[PASS]` & `[OK]`).

---

## Tahap 2 — Menjalankan POX STP, Topologi 4×3, `pingall`, Wireshark & `dump-flows`

Siapkan **3 tab/jendela terminal** di dalam folder `TUBES-SDN-Kel2-23-GAB-02` (dan **Wireshark GUI** untuk perekaman paket OpenFlow):

### 1. Terminal 1 — Nyalakan POX Controller Bawaan (Anti-Loop STP)

**Metode Utama (Recommended — Manual Terminal):**
```bash
pox log.level --INFO \
  openflow.discovery --eat-early-packets \
  openflow.spanning_tree --no-flood --hold-down \
  forwarding.l2_learning
```

**Alternatif Cepat (Via Skrip):**
```bash
bash controller/start_pox_stp.sh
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
1. Buka **Wireshark GUI** (dari menu aplikasi Ubuntu atau ketik `wireshark &` di Terminal 3; gunakan `sudo wireshark &` bila interface belum terlihat).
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
   bash scripts/capture_stage2_evidence.sh pcap
   ```
2. Begitu muncul `Capturing on 'lo'`, jalankan `pingall` di **Terminal 2 (`mininet>`)**.
3. Setelah selesai, buka file hasil capture di Wireshark GUI untuk inspeksi & screenshot:
   ```bash
   wireshark results/raw/openflow_capture.pcap &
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
bash scripts/capture_stage2_evidence.sh flows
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
3. **Catatan Alami POX Bawaan**: Karena memakai modul bawaan `forwarding.l2_learning`, *flow entry* lama memiliki *timeout* alami sekitar **10–30 detik** sebelum *failover* ke Spine cadangan (`s2`) aktif penuh. Tunggu **20–30 detik**, lalu pastikan jalur cadangan `h1 → h5` sudah pulih dengan tes cepat `iperf3` di Terminal 2:
   ```text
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
   bash scripts/verify_stage3_failover.sh
   ```

5. **Screenshot Disarankan #3 → `diagrams/stp_failover.png`**: Ambil screenshot **Terminal 2** (`link s5 s1 down` + hasil tes `iperf3` jalur cadangan) bersama output `show s5` / `dump-flows s2` di Terminal 3.

*(Jika pengujian selesai, ketik `exit` di Terminal 2 dan tekan `Ctrl+C` di Terminal 1).*

---

## Langkah Akhir — Push Hasil Bukti dari VM ke GitHub (Untuk Masuk Tahap 4)

Setelah seluruh file bukti di VM selesai diambil:
1. Pastikan file screenshot yang Anda simpan di folder `diagrams/` sudah bernama:
   - `diagrams/pingall.png` *(wajib)*
   - `diagrams/dump_flows.png` *(wajib)*
   - *(opsional/disarankan)* `diagrams/vm_env_check.png`, `diagrams/pox_stp_status.png`, `diagrams/wireshark_openflow.png`, `diagrams/stp_failover.png`
2. Pastikan file data mentah di `results/raw/` sudah ada:
   - `results/raw/vm_env_info.txt` *(wajib — untuk Tabel II)*
   - `results/raw/flow_table.txt` *(disarankan — untuk Lampiran & analisis Bab IV.A)*
   - `results/raw/openflow_capture.pcap` *(hasil Wireshark GUI / `tshark`)*
   - `results/raw/stp_failover_verify.txt` *(opsional — jika disimpan pada Tahap 3)*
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
| `Address already in use` di Terminal 1 (`6633`) | Proses POX/controller lama masih hidup | Jalankan `sudo pkill -f pox.py` lalu jalankan ulang POX di Terminal 1 |
| Interface `lo` tidak muncul / `Permission denied` di Wireshark GUI | Sesi login belum memuat grup `wireshark` | Lakukan *logout–login* VM atau jalankan sementara dengan `sudo wireshark &` |
| `Permission denied` saat `tshark` / `ovs-ofctl` | Tidak memakai `sudo` | Tambahkan `sudo` di depan perintah (`sudo ovs-ofctl ...`) atau jalankan lewat skrip helper |

---

## Rujukan Penjelasan Teknis (Presentasi & Q&A)

Untuk alasan lengkap kenapa kode `topology/custom_topo.py` dan `controller/start_pox_stp.sh` disusun demikian dibandingkan modul praktikum kelas (serta jawaban cepat Q&A soal router, Southbound API, dan perbedaan dengan paper referensi *Sultan et al., 2020*), lihat [`docs/qa_penjelasan_kode_dan_arsitektur.md`](./qa_penjelasan_kode_dan_arsitektur.md).
