# Audit Bug & Rencana Perbaikan Skrip Pengujian, Parsing, dan Visualisasi QoS

## Goal Description

Dokumen ini merangkum hasil audit menyeluruh (*line-by-line static & runtime-interaction audit*) terhadap seluruh skrip QoS Kelompok 2 (`23-GAB-02`):
1. [run_qos_tests.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/run_qos_tests.py) — Otomasi pengambilan data mentah `ping` & `iperf3` (TCP/UDP) pada Mininet + POX STP.
2. [parse_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/parse_qos.py) — Ekstraksi log mentah `results/raw/` menjadi `results/processed/rekap_qos.csv` dan `report/tabel-3-qos.md`.
3. [plot_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/plot_qos.py) — Generator grafik batang 300 DPI (`grafik_throughput.png`, `grafik_packet_loss.png`, `grafik_jitter.png`).
4. Integrasi pendukung di [setup_vm_ubuntu.sh](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/setup_vm_ubuntu.sh) dan [vm_execution_runbook.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/vm_execution_runbook.md).

Hasil pemeriksaan menemukan **4 Bug Kritis (*Showstopper / Silent Data Corruption*)**, **4 Potensi Bug Menengah (*Edge-Case / Race Condition*)**, dan **2 Bug Visualisasi & Lingkungan VM** yang perlu diperbaiki sebelum pengambilan data penuh Tahap 3B & Tahap 4 di VM Ubuntu.

### Ringkasan Matriks Temuan Audit

| ID | Tingkat | Lokasi File | Ringkasan Bug / Potensi Bug | Dampak Saat Dijalankan di VM |
| :-: | :---: | :--- | :--- | :--- |
| **B1** | **KRITIS** | [run_qos_tests.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/run_qos_tests.py#L71-L76) | `pkill -9 iperf3` dipanggil di dalam loop per-host (`h5`, `h6`, `h4`) pada *shared PID namespace* Mininet | Iterasi `h6` dan `h4` mematikan daemon `iperf3 -s` milik `h5` (`:5201`, server uji utama!) dan `h6` (`:5202`). Seluruh 18 pengujian `h1 -> h5` akan gagal `Connection refused`. |
| **B2** | **KRITIS** | [run_qos_tests.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/run_qos_tests.py#L126-L132) | Stale `macToPort` pada POX `forwarding.l2_learning` + ARP cache Linux (`60s` > `sleep(30)`) pasca `link s5 s1 down` | `h1` mengirim paket *unicast* (bukan *Broadcast ARP*), sehingga POX memasang **flow rule blackhole baru** (`output:1` ke link mati `s5-eth1`) selama 10–30 detik pada awal Skenario 3. |
| **B3** | **KRITIS** | [run_qos_tests.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/run_qos_tests.py#L145-L158) | `proc.terminate()` memutus paksa klien `iperf3 -c` *background traffic* sebelum `-t bg_dur` selesai + `popen(..., shell=True)` & pipe `stdout/stderr` tak ditutup | Daemon `iperf3 -s` memiliki batas `consecutive_errors >= 5` pada disconnect mendadak: setelah Run 2 TCP (iterasi ke-5), server `h6` & `h4` mati permanen sehingga Run 2 UDP & seluruh Run 3 berjalan **tanpa beban latar**. |
| **B4** | **KRITIS** | [parse_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/parse_qos.py#L41-L73) | `pick_summary_lines()` *fallback* ke baris `sender` / baris interval terakhir bila baris `receiver` hilang + `run_single_iperf()` tidak memvalidasi error | Jika `iperf3` putus di tengah jalan, log UDP `sender` (`0.000 ms 0/N (0%) sender`) terbaca palsu sebagai **Jitter 0 ms & Loss 0% ("Sangat Bagus")**, dan `run_single_iperf` tetap mencetak `[SAVED]`. |
| **B5** | **MENENGAH** | [parse_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/parse_qos.py#L31) | `UDP_STATS_RE` gagal mem-parse loss negatif (`-0%`, `-1/64744`), notasi ilmiah `%g` (`9.5e-05%`), dan memakai pembulatan 2 angka penting `iperf3` alih-alih Persamaan (2) `lost/total * 100%` | `parse_qos.py` crash `ValueError` saat ada *out-of-order datagram* (`-0%`) atau loss sangat kecil, serta presisi 3 desimal meleset dari rumus `(Pk - Pt) / Pk * 100%`. |
| **B6** | **MENENGAH** | [parse_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/parse_qos.py#L143-L169) | `zip(tcp_runs, tputs, udp_vals)` tidak memvalidasi kesamaan indeks nomor run antara TCP dan UDP + validasi isi arsip `ping` hanya menghitung nama file | Bila nomor run timpang (mis. `run1,2,4`), catatan audit memasangkan run yang salah tanpa peringatan; file arsip `ping` kosong/100% loss tetap terhitung valid. |
| **B7** | **MENENGAH** | [run_qos_tests.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/run_qos_tests.py#L49-L68) | `wait_for_connectivity()` memakai `timeout='1'` dan `wait_sec=10` (sama persis dengan `idle_timeout=10s` POX `l2_learning`) | Pada VM 1–2 vCPU, ARP + ~20 *PacketIn* di percobaan pertama rawan timeout > 1s, lalu `sleep(10)` menghapus kembali seluruh flow sebelum percobaan kedua. |
| **B8** | **MENENGAH** | [run_qos_tests.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/run_qos_tests.py#L164-L208) | Belum ada *pre-flight check* (`sudo`/root, koneksi TCP port `6633` POX, sisa bridge OVS lama, batas nilai CLI, dan `chown 0o755` direktori `results/raw`) + top-level `import mininet` | Bila lupa menyalakan POX di Terminal 1, pengguna menunggu sia-sia ~70 detik sebelum tahu port `6633` mati; `--help` crash di non-Mininet host. |
| **B9** | **MENENGAH** | [plot_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/plot_qos.py#L17-L19) & [setup_vm_ubuntu.sh](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/setup_vm_ubuntu.sh#L40-L51) | Paket `python3-matplotlib` belum diinstal oleh `setup_vm_ubuntu.sh` dan `plot_qos.py` tidak menangkap `ModuleNotFoundError` | Saat menjalankan Tahap 4 (`python3 scripts/plot_qos.py`) di VM Ubuntu baru, skrip langsung gagal `ModuleNotFoundError: No module named 'matplotlib'`. |
| **B10** | **RENDAH** | [plot_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/plot_qos.py#L40-L63) | Batas minimum sumbu-Y `max(max_val * 1.18, 0.1)` menekan grafik Jitter skala mikro (`0.005–0.030 ms`) menjadi sangat pendek + belum ada label sumbu-X Bahasa Indonesia | Batang grafik Jitter tampak rata di dasar sumbu dan belum sepenuhnya memenuhi spesifikasi *"label sumbu berbahasa Indonesia"* di kedua sumbu. |

### Visualisasi Mekanisme 2 Bug Kritis Runtime (B1 & B2)

```mermaid
sequenceDiagram
    participant Script as "run_qos_tests.py"
    participant H1 as "h1 (10.0.0.1)"
    participant S5 as "OVS s5 (Leaf-1)"
    participant POX as "POX (l2_learning + STP)"
    participant H5 as "h5 (10.0.0.5)"

    Note over Script,H5: "BUG B1: Shared PID Namespace pada ensure_iperf_servers()"
    Script->>H5: "pkill -9 iperf3 && iperf3 -s -D -p 5201"
    Note right of H5: "Server :5201 aktif"
    Script->>Script: "Iterasi h6 menjalankan pkill -9 iperf3"
    Note right of H5: "Server h5:5201 MATI terbunuh pkill global!"

    Note over Script,H5: "BUG B2: Blackhole Flow Skenario 3 (link s5 s1 down)"
    Script->>S5: "configLinkStatus(s5, s1, down) + sleep(30)"
    Note over POX: "STP pindah ke s5-eth2 (s2), TAPI s5.macToPort[h5] masih = 1!"
    Note over H1: "ARP cache Linux (60s) masih hangat -> kirim UNICAST ICMP"
    H1->>S5: "Unicast ICMP (dst=00:00:00:00:00:05)"
    S5->>POX: "OFPT_PACKET_IN (in_port=5)"
    POX->>S5: "OFPT_FLOW_MOD (actions=output:1 -> LINK MATI!)"
    Note over H1,S5: "Blackhole aktif sampai ARP broadcast / hard_timeout 30s!"
```

---

## User Review Required

> [!CAUTION]
> **Dampak Bug B1, B2, dan B3 pada Pengambilan Data VM**: Ketiga bug runtime di [run_qos_tests.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/run_qos_tests.py) wajib diperbaiki terlebih dahulu **sebelum** menjalankan `sudo python3 scripts/run_qos_tests.py` di VM Ubuntu agar Anda tidak membuang waktu ~15–20 menit untuk menghasilkan file log yang gagal `Connection refused` atau kehilangan beban latar di Run 3.

Perubahan yang diusulkan **tidak mengubah** keputusan arsitektur terkunci Kelompok 2 (tetap 4 Spine × 3 Leaf, POX OpenFlow 1.0 bawaan murni tanpa modul POX kustom, 3 metrik QoS `iperf3` tanpa kolom Delay di Tabel III, dan tetap 3 skenario wajib `baseline`, `bg_traffic`, `link_failure`).

---

## Open Questions

> [!IMPORTANT]
> Mohon konfirmasi 2 hal singkat berikut sebelum saya mengeksekusi perbaikan kode:
> 1. **Cakupan File Pendukung VM**: Selain memperbaiki 3 skrip di `scripts/` ([run_qos_tests.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/run_qos_tests.py), [parse_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/parse_qos.py), [plot_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/plot_qos.py)), apakah Anda setuju saya sekalian menambahkan `python3-matplotlib` pada [setup_vm_ubuntu.sh](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/setup_vm_ubuntu.sh) dan menyelaraskan langkah manual failover/background di [vm_execution_runbook.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/vm_execution_runbook.md)?
> 2. **Presisi Persamaan (2) Packet Loss di [parse_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/parse_qos.py)**: Apakah Anda setuju nilai *Packet Loss (%)* dihitung langsung dari rasio eksak datagram `max(lost, 0) / total * 100%` sesuai **Persamaan (2)** template laporan (`(Pk - Pt) / Pk * 100%`) dibandingkan mengambil angka dalam kurung `iperf3` yang sudah dibulatkan 2 angka penting oleh format `%g` C?

---

## Proposed Changes

### Komponen 1 — Skrip Otomasi Pengujian Mininet (`scripts/run_qos_tests.py`)

#### [MODIFY] [run_qos_tests.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/run_qos_tests.py)

1. **Lazy Import Mininet & Validasi Argumen + Pre-Flight Check (Perbaikan B8)**:
   - Pindahkan `from mininet...` dan `from topology.custom_topo import LeafSpineTopo` ke dalam fungsi runtime setelah `parse_args()` agar `--help` dan uji validasi CLI berjalan di lingkungan mana pun.
   - Validasi `--runs >= 3`, `--duration > 0`, `--cooldown >= 0`, `--ping-count > 0`, dan `--ping-interval > 0`.
   - Tambahkan pengecekan `os.geteuid() == 0`, pengecekan soket TCP `127.0.0.1:6633` sebelum `net.start()` (gagal cepat < 1 detik bila POX belum dinyalakan di Terminal 1), pengecekan sisa bridge OVS lama (`s1`), serta perbaikan `fix_ownership` yang membedakan permission direktori (`0o755`) vs file (`0o644`).
2. **Isolasi Manajemen Proses `iperf3 -s` Tanpa `pkill` Berantai di Shared PID Namespace (Perbaikan B1)**:
   - Hentikan sisa `iperf3` lama **satu kali saja** sebelum memulai daftar server, lalu kelola setiap server (`h5:5201`, `h6:5202`, `h4:5203`) menggunakan objek `host.popen(['iperf3', '-s', '-p', str(port)], stdout=DEVNULL, stderr=DEVNULL)` yang dipantau PID-nya dan diverifikasi status *listening*-nya per host (`ss -tln`), serta otomatis di-*restart* bila mati sebelum tiap sub-run.
3. **Flush ARP + Verifikasi Recovery Aktual Pasca `link s5 s1 down` (Perbaikan B2)**:
   - Pada `scenario == 'link_failure'`, setelah `net.configLinkStatus('s5', 's1', 'down')` dan tunggu `32` detik (> `hard_timeout=30` POX `l2_learning`), jalankan `ip neigh flush all` di seluruh host `h1..h6` agar paket pertama `h1 -> h5` berupa **Broadcast ARP** yang memperbarui `macToPort` di seluruh switch sepanjang pohon STP baru (`s5 -> s2 -> s6 -> s1 -> s7`) tanpa memicu *blackhole flow*.
   - Ganti `h1.cmd('ping -c 4 ...')` yang tak diperiksa dengan fungsi `wait_for_pair_recovery(hosts, h1, srv_ip)` yang memverifikasi `0% packet loss` (dengan retry + re-flush ARP bila hold-down STP butuh beberapa detik tambahan).
4. **Penanganan Clean Exit pada Background Traffic `bg_traffic` (Perbaikan B3)**:
   - Jalankan `h2.popen` dan `h3.popen` **tanpa `shell=True`** (list argumen langsung `['iperf3', '-c', ...]`) dengan `stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL`.
   - Verifikasi setelah `time.sleep(1.5)` bahwa kedua proses *background* benar-benar aktif (`proc.poll() is None`).
   - Sesuaikan `bg_dur` (`math.ceil(ping_count * ping_interval) + 3` untuk `ping`, `duration + 3` untuk `tcp`/`udp`) dan gunakan `proc.wait(timeout=10)` agar klien *background* selesai alami lewat `TEST_END` (tidak memicu `consecutive_errors >= 5` yang mematikan daemon `iperf3 -s`), dengan fallback `terminate()`/`kill()` hanya jika `TimeoutExpired`.
5. **Validasi Output & Auto-Retry pada `run_single_iperf` & `wait_for_connectivity` (Perbaikan B4 & B7)**:
   - Di `wait_for_connectivity()`, gunakan `timeout='2'`, `max_attempts=5`, `wait_sec=5` (< `idle_timeout=10` POX).
   - Di `run_single_iperf()`, periksa bahwa output memiliki baris ringkasan `receiver` yang valid dan bebas dari kegagalan koneksi/busy; lakukan hingga 3 percobaan ulang otomatis (dengan health-check server `h5:5201`) sebelum gagal dengan pesan jelas.
   - Di `run_single_ping()`, tambahkan `-W 1` agar deterministik dan tampilkan peringatan bila terdapat kehilangan paket ekstrem.

```python
# Cuplikan inti perbaikan Skenario 3 (B2) & manajemen server iperf3 (B1) di scripts/run_qos_tests.py:
def start_or_heal_servers(server_specs, active_servers):
    """Pastikan setiap daemon iperf3 server pada (host, port) hidup tanpa saling membunuh."""
    for host, port in server_specs:
        proc = active_servers.get((host.name, port))
        if proc is None or proc.poll() is not None:
            proc = host.popen(
                ['iperf3', '-s', '-p', str(port)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            active_servers[(host.name, port)] = proc
    time.sleep(0.5)


def wait_for_pair_recovery(all_hosts, src_host, dst_ip, max_attempts=6, wait_sec=5):
    """Flush ARP agar memicu Broadcast ARP di pohon STP baru, lalu pastikan ping 0% loss."""
    for attempt in range(1, max_attempts + 1):
        for h in all_hosts:
            h.cmd('ip neigh flush all >/dev/null 2>&1 || true')
        out = src_host.cmd(f'ping -c 3 -W 1 {dst_ip}')
        if ' 0% packet loss' in out:
            print(f'[OK] Jalur failover {src_host.name} -> {dst_ip} pulih (percobaan {attempt}/{max_attempts}).')
            return
        print(f'[WAIT] Failover belum pulih penuh (percobaan {attempt}/{max_attempts}), tunggu {wait_sec}s...')
        time.sleep(wait_sec)
    raise RuntimeError(f'Failover STP {src_host.name} -> {dst_ip} gagal pulih setelah link s5 s1 down.')
```

---

### Komponen 2 — Parser Log Mentah & Generator Tabel III (`scripts/parse_qos.py`)

#### [MODIFY] [parse_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/parse_qos.py)

1. **Wajib Baris `receiver` & Tolak Log `iperf3` yang Terputus/Error (Perbaikan B4)**:
   - Ganti `pick_summary_lines()` menjadi `pick_receiver_line(text, path)` yang secara eksplisit mengambil baris ringkasan `receiver` (`'receiver' in ln and 'bits/sec' in ln`). Bila baris `receiver` tidak ditemukan (mis. tes putus di tengah jalan atau hanya ada baris `sender`), langsung lempar `ValueError` yang menyebut nama file log bermasalah.
2. **Regex UDP Tahan Format `%g` / Loss Negatif & Perhitungan Eksak Persamaan (2) (Perbaikan B5)**:
   - Perbarui `UDP_STATS_RE` menjadi:
     `re.compile(r'(\d+(?:\.\d+)?)\s+ms\s+(-?\d+)/(\d+)\s+\(([-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?|nan)%\)', re.IGNORECASE)`
   - Validasi `total > 0` dan hitung `loss_pct = (max(lost, 0) / total) * 100.0` sesuai **Persamaan (2)** (`(Pk - Pt) / Pk * 100%`).
3. **Validasi Sinkronisasi Indeks Run TCP vs UDP & Validasi Isi Arsip `ping` (Perbaikan B6)**:
   - Pastikan daftar nomor run TCP dan UDP identik (`tcp_indices == udp_indices`), sehingga rata-rata dan rincian audit per-run selalu berpasangan 1- lawan -1.
   - Perbarui `summarize_ping_archives()` agar turut mengecek apakah file `*_ping_run*.txt` valid (memuat `packets transmitted` dan tidak `100% packet loss`), serta gunakan `if jitter_ms <= 0.0:` pada `tiphon_jitter_grade()`.

```python
# Cuplikan perbaikan ekstraksi UDP di scripts/parse_qos.py:
UDP_STATS_RE = re.compile(
    r'(\d+(?:\.\d+)?)\s+ms\s+(-?\d+)/(\d+)\s+\(([-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?|nan)%\)',
    re.IGNORECASE,
)

def pick_receiver_line(text, path):
    """Ambil baris ringkasan receiver; tolak log yang terputus atau hanya berisi sender."""
    lines = text.splitlines()
    recv = [ln for ln in lines if re.search(r'\breceiver\b', ln) and 'bits/sec' in ln]
    if not recv:
        raise ValueError(f'Baris ringkasan receiver tidak ditemukan (log tidak utuh/error) pada {path}')
    return recv[-1]

def parse_udp_log(path):
    """Ekstrak (jitter_ms, loss_pct) dari baris receiver iperf3 UDP sesuai Persamaan (2)."""
    with open(path, encoding='utf-8') as f:
        line = pick_receiver_line(f.read(), path)
    m = UDP_STATS_RE.search(line)
    if not m:
        raise ValueError(f'Gagal membaca jitter & packet loss UDP pada {path}')
    jitter_ms = float(m.group(1))
    lost = int(m.group(2))
    total = int(m.group(3))
    if total <= 0:
        raise ValueError(f'Total datagram UDP bernilai 0 pada {path}')
    loss_pct = (max(lost, 0) / total) * 100.0
    return jitter_ms, loss_pct
```

---

### Komponen 3 — Visualisasi Grafik 300 DPI & Setup Pendukung VM (`scripts/plot_qos.py`, `scripts/setup_vm_ubuntu.sh`, `docs/vm_execution_runbook.md`)

#### [MODIFY] [plot_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/plot_qos.py)

- Tangkap `ModuleNotFoundError` saat mengimpor `matplotlib` dengan pesan instruksi instalasi `sudo apt-get install -y python3-matplotlib` (Perbaikan B9).
- Perbaiki penskalaan sumbu-Y: gunakan `ax.set_ylim(0, max_val * 1.22)` bila `max_val > 0`, dan gunakan fallback `(0, 1.0)` **hanya** saat seluruh nilai bernilai `0` (`max_val <= 0`), sehingga grafik Jitter berorde `0.010 ms` tetap proporsional dan terbaca jelas (Perbaikan B10).
- Tambahkan `ax.set_xlabel('Skenario Pengujian', fontsize=10, fontweight='bold', labelpad=8)`, `os.makedirs(OUT_DIR, exist_ok=True)`, dan validasi kolom CSV sebelum plotting.

#### [MODIFY] [setup_vm_ubuntu.sh](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/setup_vm_ubuntu.sh)

- Tambahkan `python3-matplotlib` ke daftar `apt-get install -y` serta 1 baris smoke-test `python3 -c "import matplotlib"` pada Tahap `[3/4]` agar pembuatan grafik Tahap 4 siap pakai di VM Ubuntu baru.

#### [MODIFY] [vm_execution_runbook.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/vm_execution_runbook.md)

- Pada panduan perintah manual `mininet>` untuk Skenario 3 (Tahap 3 & Tahap 3B.2), tambahkan `mininet> h1 ip neigh flush all` (dan `h5 ip neigh flush all`) setelah jeda 30 detik pasca `link s5 s1 down` agar uji manual di terminal tidak terkena jebakan *blackhole* ARP yang sama dengan B2.
- Pada contoh *background traffic* manual `mininet>`, tambahkan pengalihan `>/dev/null 2>&1 &` agar output periodik `iperf3` tidak menumpuk di buffer PTY host `h2` dan `h3`.

---

## Verification Plan

### Automated Tests (Host Windows — Tanpa Menyentuh `results/raw/` Asli)

Setelah rencana disetujui dan perubahan diterapkan:
1. **Pemeriksaan Sintaks & CLI (`py_compile` & `--help`)**:
   ```powershell
   python -m py_compile scripts/run_qos_tests.py scripts/parse_qos.py scripts/plot_qos.py
   python scripts/run_qos_tests.py --help
   ```
2. **Unit Test Komprehensif pada Direktori Scratch Sementara (`<ArtifactDir>/scratch/test_qos_suite.py`)**:
   - Menguji `parse_qos.py` (dengan monkeypatch `RAW_DIR`/`PROCESSED_DIR`/`REPORT_TABEL3` ke folder sementara di `scratch/`, **sama sekali tidak menulis data dummy ke `results/raw/`** sesuai guardrail workspace):
     - Kasus normal 3 skenario × 3 run (`Mbits/sec`, `Kbits/sec`, `Gbits/sec`).
     - Kasus *edge-case* UDP `iperf3`: loss negatif/out-of-order (`-1/64744 (-0.0015%)`, `0/64744 (-0%)`), notasi ilmiah `%g` (`1/1200000 (8.3e-05%)`), dan verifikasi akurasi 3 desimal Persamaan (2) `lost / total * 100%`.
     - Kasus penolakan log rusak: log hanya berisi baris `sender` (tanpa `receiver`), log berisi `iperf3: error - unable to connect`, `total == 0`, serta ketidaksinkronan nomor run (`tcp` run 1,2,3 vs `udp` run 1,2,4) wajib melempar `ValueError`.
   - Menguji `plot_qos.py` (jika `matplotlib` tersedia di Python host) atau logika kalkulasi `ylim` & validasi CSV untuk nilai Jitter mikro (`0.008 ms`) maupun Packet Loss nol (`0.000%`).
   - Menguji fungsi validasi CLI & helper `run_qos_tests.py` melalui mocking objek host Mininet (memastikan `start_or_heal_servers` tidak memanggil `pkill` berantai yang mematikan server host lain, serta `wait_for_pair_recovery` memanggil `ip neigh flush all`).
3. **Verifikasi Line-Ending Unix (`LF`) & Bash Syntax**:
   - Memeriksa byte seluruh file `.py` dan `.sh` di workspace menggunakan PowerShell untuk memastikan `HasCRLF == False` (100% `LF` sesuai `.gitattributes`).

### Manual Verification (Di Dalam VM Ubuntu Saat Pengambilan Data)

1. Jalankan `git pull` di VM Ubuntu (dan `sudo apt-get install -y python3-matplotlib` bila Tahap 1 sudah pernah dijalankan sebelumnya).
2. Nyalakan POX di Terminal 1 (`sudo bash controller/start_pox_stp.sh`), lalu di Terminal 2 jalankan:
   ```bash
   sudo python3 scripts/run_qos_tests.py --runs 3 --duration 15 --udp-bw 50M --bg-bw 70M
   ```
   Pastikan:
   - Ketiga server `iperf3` (`h5:5201`, `h6:5202`, `h4:5203`) tetap hidup hingga seluruh 3 skenario selesai.
   - Pada Skenario 2 (`bg_traffic`), throughput TCP turun terukur (sekitar ~30–40 Mbps dibanding ~94 Mbps di Baseline) di **ketiga** run (`run1`, `run2`, `run3`).
   - Pada Skenario 3 (`link_failure`), muncul pesan `[OK] Jalur failover h1 -> 10.0.0.5 pulih` sebelum `Run 1 [PING]` dimulai, dan tidak ada *blackhole* 0 Mbps pada `link_failure_iperf_tcp_run1.txt`.
3. Jalankan `python3 scripts/parse_qos.py` dan `python3 scripts/plot_qos.py`, lalu periksa `report/tabel-3-qos.md` serta ketiga grafik PNG 300 DPI di `results/processed/`.
