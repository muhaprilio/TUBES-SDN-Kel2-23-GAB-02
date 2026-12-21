# Rencana Implementasi Paket Lengkap Tahap 2 & Tahap 3 (Siap Push ke GitHub)

## Tujuan (*Goal Description*)

Sesuai permintaan Anda agar seluruh berkas eksekusi (**Tahap 1 + Tahap 2 + Tahap 3**) sudah tersedia di GitHub sekaligus sehingga di **VM Ubuntu** Anda cukup melakukan **satu kali `git pull`** dan tinggal mengikuti urutan perintah terminal langkah demi langkah (termasuk titik pasti kapan harus *screenshot* dan *capture*), rencana ini menyiapkan seluruh kode dan skrip porsi **Anggota 1 + Anggota 2**:

```mermaid
flowchart LR
    PULL["VM Ubuntu: git pull<br/>(Sekali Saja)"]
    S1["Tahap 1 (Sudah di GitHub)<br/>bash scripts/setup_vm_ubuntu.sh"]
    S2["Tahap 2 (Disiapkan Sekarang)<br/>start_pox_stp.sh + custom_topo.py<br/>pingall, dump-flows & tshark pcap"]
    S3["Tahap 3 (Disiapkan Sekarang)<br/>setup_htb_qos.sh (S2B) &<br/>verify_stage3_failover.sh (S3)"]
    S4["Tahap 4 (Setelah Log VM Masuk)<br/>Kunci Tabel II + Tulis<br/>Bab III.A, III.B & IV.A"]

    PULL --> S1 --> S2 --> S3 --> S4
```

---

## Keputusan Teknis Penting (Anti-Bug di VM Ubuntu)

> [!IMPORTANT]
> 1. **Penomoran Port Deterministik di `topology/custom_topo.py`**:
>    Setiap link Spine–Leaf dan Leaf–Host dipasang dengan `port1` & `port2` eksplisit agar port OVS selalu identik di semua VM:
>    - Leaf `s5`, `s6`, `s7`: `eth1..eth4` → `s1..s4` (Spine); `eth5`, `eth6` → 2 host lokal.
>    - Spine `s1..s4`: `eth1..eth3` → `s5`, `s6`, `s7` (Leaf).
>    - Karena `s1` (`DPID 1`) secara deterministik selalu menjadi *Root Bridge* POX STP, jalur aktif `h1 → h5` dan `h2 → h6` selalu melewati **`s5-eth1 → s1-eth3 → s7-eth1`**.
> 2. **Pencegahan *Stale Flow* Saat Link Failure (`controller/pox_leafspine_stp.py`)**:
>    Di POX `forwarding.l2_learning`, flow unicast standar memiliki `idle_timeout=10s` dan `hard_timeout=30s`. Tanpa *flush*, saat `link s5 s1 down`, `ping -i 0.2` dapat tersendat hingga 30 detik. Modul ringan `controller/pox_leafspine_stp.py` mendengarkan event `LinkEvent(removed=True)` / `PortStatus` untuk langsung membersihkan *stale flow* IPv4/ARP (tanpa menyentuh LLDP discovery `0x88cc`), sehingga *STP failover* pulih cepat dan bersih!
> 3. **OVS HTB QoS pada OpenFlow 1.0 (`enqueue`)**:
>    Pada Skenario 2B, `controller/setup_htb_qos.sh` memasang antrean `linux-htb` (`max-rate=100 Mbps`) di port bottleneck aktif (`s5-eth1`, `s1-eth3`, `s7-eth1`, `s1-eth1`) dengan aturan OpenFlow 1.0 `priority=50000` (di atas default `l2_learning` `32768`, hanya mencocokkan IPv4 agar ARP/LLDP/STP tidak terganggu):
>    - **Queue 1 (Prioritas — `h1 ↔ h5`)**: `min-rate=75 Mbps`, `max-rate=100 Mbps`.
>    - **Queue 2 (Background — `h2 ↔ h6`)**: `min-rate=10 Mbps`, `max-rate=25 Mbps`.
> 4. **Anti-Fabrikasi Tahap 4**:
>    Naskah final **Tabel II, Bab III.B, dan Bab IV.A** baru diisi angka dan analisis *flow table* **setelah** Anda menjalankan Tahap 1–3 di VM dan mengirim/push log nyata (`vm_env_info.txt`, `flow_table.txt`, `htb_qos_status.txt`).

---

## Proposed Changes (Paket Lengkap Tahap 2, Tahap 3 & Runbook VM)

### 1. Tahap 2 — Topologi Mininet, POX STP Controller & Skrip Bukti Konektivitas

#### [NEW] topology/custom_topo.py
Skrip Mininet **Leaf-Spine 4 Spine × 3 Leaf (7 Switch, 12 Link, 6 Host)** sinkron 100% dengan [tabel-1-pemetaan.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/tabel-1-pemetaan.md) dan [gbr2_rancangan.png](file:///c:/Users/Pongo/Documents/SDN%20TUBES/diagrams/gbr2_rancangan.png):
- `OVSSwitch` dengan `protocols='OpenFlow10'` dan `failMode='secure'` (mencegah *broadcast storm* saat startup sebelum POX terhubung).
- `RemoteController('c0', ip='127.0.0.1', port=6633)`.
- 4 Spine (`s1..s4`, DPID `0000000000000001..4`), 3 Leaf (`s5..s7`, DPID `0000000000000005..7`), 6 Host (`h1..h6`, IP `10.0.0.1/24..6/24`, MAC `00:00:00:00:00:01..06`).
- 12 Fabric Links `TCLink(bw=100, delay='2ms')` + 6 Access Links `TCLink(bw=100, delay='1ms')` dengan nomor port eksplisit.
- Mencetak panduan singkat di layar tepat sebelum masuk prompt `mininet>` serta mengekspor `topos = {'leafspine': ..., 'custom': ...}`.

#### [NEW] controller/pox_leafspine_stp.py
Modul ekstensi POX ringan (~65 baris, terdokumentasi penuh untuk bahan Bab III.B & Q&A dosen):
- Mencatat switch `s1..s7` yang terhubung ke controller POX.
- Mendengarkan `openflow_discovery` (`LinkEvent`) & `PortStatus` untuk melakukan *auto-flush* entri IPv4/ARP usang saat link putus (`link s5 s1 down`) tanpa menghapus aturan LLDP `0x88cc`.

#### [NEW] controller/start_pox_stp.sh
Skrip *launcher* siap jalan di **Terminal 1** (LF murni, mode `+x`):
- Mengecek keberadaan `/usr/local/bin/pox` dan port `6633`.
- Menjalankan:
  ```bash
  PYTHONPATH="${REPO_ROOT}/controller:${PYTHONPATH:-}" exec pox \
      log.level --INFO \
      openflow.discovery --eat-early-packets \
      openflow.spanning_tree --no-flood --hold-down \
      forwarding.l2_learning \
      pox_leafspine_stp
  ```

#### [NEW] scripts/capture_stage2_evidence.sh
Skrip otomatisasi bukti **Tahap 2** untuk **Terminal 3** (LF murni, mode `+x`):
- Mode `pcap` (`bash scripts/capture_stage2_evidence.sh pcap`): Menjalankan `sudo tshark -i lo -f "tcp port 6633" -a duration:25 -w results/raw/openflow_capture.pcap` saat Anda menjalankan `pingall`, lalu menampilkan ringkasan paket OpenFlow (`OFPT_PACKET_IN`, `OFPT_FLOW_MOD`, dll.).
- Mode `flows` (`bash scripts/capture_stage2_evidence.sh flows`): Menyimpan `ovs-vsctl show` dan `sudo ovs-ofctl -O OpenFlow10 dump-flows` untuk seluruh `s1..s7` ke `results/raw/flow_table.txt`, lalu menampilkan ringkasan bersih `s5` (Leaf-1) & `s1` (Spine-1) di layar siap untuk **screenshot `diagrams/dump_flows.png`**.

---

### 2. Tahap 3 — Konfigurasi OVS HTB QoS (Skenario 2B) & Verifikasi Link Failure (Skenario 3)

#### [NEW] controller/setup_htb_qos.sh
Skrip konfigurasi antrean **OVS `linux-htb`** + aturan OpenFlow 1.0 `enqueue` untuk **Skenario 2B** (LF murni, mode `+x`):
- Memasang QoS HTB (`max-rate=100000000`) & 3 Queue (`q0` default, `q1` prioritas 75–100 Mbps, `q2` background 10–25 Mbps) pada `s5-eth1`, `s1-eth3`, `s7-eth1`, `s1-eth1`.
- Memasang aturan `ovs-ofctl -O OpenFlow10 add-flow` (`priority=50000`) untuk mengarahkan `10.0.0.1 ↔ 10.0.0.5` ke `Queue 1` dan `10.0.0.2 ↔ 10.0.0.6` ke `Queue 2`.
- Menyimpan bukti konfigurasi (`list qos`, `list queue`, `dump-flows s5` & `s1`) ke `results/raw/htb_qos_status.txt` dan menampilkan ringkasannya siap untuk **screenshot `diagrams/ovs_htb_qos.png`**.

#### [NEW] controller/teardown_htb_qos.sh
Skrip pembersihan antrean OVS HTB & aturan `enqueue` `priority=50000` (LF murni, mode `+x`) untuk mengembalikan jaringan ke kondisi tanpa QoS secara bersih sebelum masuk ke Skenario 3.

#### [NEW] scripts/verify_stage3_failover.sh
Skrip bantu verifikasi **Skenario 3 (`link s5 s1 down`)** di **Terminal 3** (LF murni, mode `+x`):
- Merekam status port OVS (`s5`, `s1`, `s2`) dan *flow table* pasca-pemutusan link ke `results/raw/stp_failover_verify.txt` guna membuktikan trafik berhasil berpindah ke jalur Spine cadangan (`s2`).

---

### 3. Panduan Eksekusi Step-by-Step di VM & Log AI

#### [NEW] docs/vm_execution_runbook.md
Buku panduan praktis (*copy-paste runbook*) untuk Anda jalankan langsung dari **Tahap 1 → Tahap 2 → Tahap 3** di VM Ubuntu (pengaturan Terminal 1, Terminal 2, Terminal 3, jeda waktu konvergensi STP, tanda penanda tepat **kapan harus ambil screenshot**, serta perintah `git push` balik hasil log ke GitHub).

#### [MODIFY] report/ai-usage-log.md
Menambahkan 1 baris pencatatan aktivitas pembuatan skrip Tahap 2, Tahap 3, dan Runbook VM untuk bahan **Lampiran C**.

---

## Verification Plan

### 1. Automated Verification di Host Windows (Sebelum Push ke GitHub)
- Memastikan seluruh skrip `.sh` dan `.py` baru bebas karakter `CR` (`0x0D`) dan bebas `UTF-8 BOM` (`CR_Count=0, Has_BOM=False`).
- Memeriksa sintaks Python `topology/custom_topo.py` dan `controller/pox_leafspine_stp.py` (jika `python` tersedia di Windows; atau validasi struktur AST/regex + pengecekan kelengkapan `dpid`, `protocols='OpenFlow10'`, port `6633`, 7 switch, 12 link fabric, 6 link access).
- Memastikan seluruh berkas `.sh` memiliki mode executable `100755` (`git update-index --chmod=+x`), lalu commit & push bersih ke `origin/main`.

### 2. Manual Verification di VM Ubuntu (Oleh Anda — Cukup 1× `git pull`)
Setelah di-push, Anda cukup menjalankan `git pull` sekali di VM Ubuntu, lalu mengikuti panduan urut pada `docs/vm_execution_runbook.md`:
1. **Tahap 1**: `bash scripts/setup_vm_ubuntu.sh` → verifikasi `[OK]` & `results/raw/vm_env_info.txt`.
2. **Tahap 2**: Terminal 1 (`bash controller/start_pox_stp.sh`), Terminal 2 (`sudo python3 topology/custom_topo.py` → tunggu 20 detik → `pingall` 0% dropped), Terminal 3 (`capture_stage2_evidence.sh pcap` & `flows`) → ambil **2 screenshot wajib** (`pingall.png`, `dump_flows.png`).
3. **Tahap 3**: Uji `controller/setup_htb_qos.sh` → tes cepat `iperf3` → `teardown_htb_qos.sh`, lalu uji `link s5 s1 down` + `verify_stage3_failover.sh`.
4. **Push hasil log & screenshot dari VM** → kita langsung masuk **Tahap 4** (kunci Tabel II & susun naskah Bab III.A, III.B, IV.A berbasis data nyata).