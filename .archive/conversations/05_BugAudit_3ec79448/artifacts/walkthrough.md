# Walkthrough — Audit & Perbaikan Bug Skrip QoS

## Ringkasan Perubahan yang Dilakukan

Seluruh **10 bug dan potensi bug** yang teridentifikasi pada rencana audit telah diperbaiki tanpa mengubah keputusan arsitektur terkunci Kelompok 2 (`23-GAB-02`):

1. **[run_qos_tests.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/run_qos_tests.py)**
   - **Isolasi Server `iperf3` pada Shared PID Namespace (B1)**: Menghapus `host.cmd('pkill -9 iperf3')` berantai di dalam loop per-host yang sebelumnya mematikan server `h5:5201` dan `h6:5202`. Kini setiap server (`h5:5201`, `h6:5202`, `h4:5203`) dikelola melalui objek `Popen` (`start_or_heal_servers()`), diverifikasi status `LISTEN`-nya per host (`ss -tln`), dan otomatis di-*heal* sebelum tiap sub-run.
   - **Pencegahan Blackhole Flow Skenario 3 `link s5 s1 down` (B2)**: Menunggu `32` detik (> `hard_timeout=30` POX `l2_learning`), menjalankan `ip neigh flush all` di seluruh host `h1..h6` agar paket pertama pasca-failover berupa *Broadcast ARP* yang memperbarui `macToPort` pada pohon STP baru, serta memverifikasi konektivitas `0% packet loss` lewat `wait_for_pair_recovery()` sebelum `Run 1` dimulai.
   - **Clean Exit pada Background Traffic Skenario 2 (B3)**: Menjalankan `h2.popen` dan `h3.popen` tanpa `shell=True` dengan `stdout/stderr=DEVNULL`, memastikan proses aktif setelah `1.5s`, dan menunggu selesai alami via `proc.wait(timeout=8)` (`TEST_END`) agar server `iperf3 -s` pada `h6` & `h4` tidak mati akibat batas 5 kali disconnect mendadak (`consecutive_errors >= 5`).
   - **Validasi Output, Retry Otomatis, & Pre-Flight Check (B4, B7, B8)**: Memvalidasi keberadaan baris `receiver` sebelum menulis file ke `results/raw/` (dengan hingga 3× retry otomatis bila server sempat sibuk), mengoptimalkan `wait_for_connectivity()` (`timeout='2'`, `max_attempts=5`, `wait_sec=5`), memindahkan import Mininet menjadi *lazy import*, serta mengecek akses `sudo`, soket POX `127.0.0.1:6633`, sisa bridge OVS `s1`, dan permission direktori (`0o755` vs `0o644`).

2. **[parse_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/parse_qos.py)**
   - **Wajib Baris `receiver` (B4)**: Menghapus *fallback* diam-diam ke baris `sender` atau baris interval terakhir bila tes `iperf3` gagal di tengah jalan (`pick_receiver_line()`).
   - **Regex UDP Tahan Edge-Case & Rumus Eksak Persamaan (2) (B5)**: Memperbarui `UDP_STATS_RE` untuk mendukung *negative/out-of-order loss* (`-1/64744`, `-0%`) serta notasi ilmiah `%g` (`8e-05%`), lalu menghitung `loss_pct = (max(lost, 0) / total) * 100.0` langsung dari jumlah datagram sesuai **Persamaan (2)** template laporan.
   - **Sinkronisasi Indeks Run & Validasi Isi Arsip `ping` (B6)**: Memastikan nomor run TCP dan UDP identik (`tcp_indices == udp_indices`) dan memeriksa keutuhan isi file `pingall_verify.txt` serta `*_ping_run*.txt` (mendeteksi bila ada log kosong atau `100% packet loss`).

3. **[plot_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/plot_qos.py), [setup_vm_ubuntu.sh](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/setup_vm_ubuntu.sh), & [vm_execution_runbook.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/vm_execution_runbook.md)**
   - **Dukungan `python3-matplotlib` (B9)**: Menambahkan `python3-matplotlib` beserta *smoke-test* ke [setup_vm_ubuntu.sh](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/setup_vm_ubuntu.sh) serta penanganan pesan error ramah pada `load_pyplot()` di [plot_qos.py](file:///c:/Users/Pongo/Documents/SDN%20TUBES/scripts/plot_qos.py).
   - **Skala Proporsional Jitter Mikro & Label Sumbu Indonesia (B10)**: Memperbaiki `compute_ylim()` menjadi `(0.0, max_val * 1.22)` saat `max_val > 0` (dan `(0.0, 1.0)` hanya bila semua nilai `0`), menambahkan label sumbu-X `Skenario Pengujian`, serta memvalidasi kolom CSV.
   - **Sinkronisasi Panduan Manual & Log AI**: Menambahkan langkah `ip neigh flush all` pasca `link s5 s1 down` dan pengalihan `>/dev/null 2>&1 &` pada panduan manual [vm_execution_runbook.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/docs/vm_execution_runbook.md), serta mencatat aktivitas di [ai-usage-log.md](file:///c:/Users/Pongo/Documents/SDN%20TUBES/report/ai-usage-log.md).

---

## Apa yang Diuji & Hasil Validasi

> [!TIP]
> Seluruh pengujian unit dijalankan menggunakan direktori sementara terisolasi (`tempfile.TemporaryDirectory`), sehingga folder `results/raw/`, `results/processed/`, dan `report/` tetap bersih dari data *dummy* sesuai *guardrail* workspace.

| Pemeriksaan | Perintah / Cakupan Uji | Hasil |
| :--- | :--- | :---: |
| **Kompilasi Sintaks Python** | `python -m py_compile scripts/run_qos_tests.py scripts/parse_qos.py scripts/plot_qos.py` | **PASS** |
| **Lazy Import & CLI `--help`** | `python scripts/run_qos_tests.py --help` (tanpa paket `mininet` di host Windows) | **PASS** |
| **Unit Test B1 (Shared PID Namespace)** | Simulasi 3 host (`h5`, `h6`, `h4`) berbagi tabel proses global + uji *self-healing* saat `h5:5201` mati | **PASS** |
| **Unit Test B2 (Failover ARP Flush)** | Simulasi ping gagal 100% sebelum `ip neigh flush all` dan pulih `0% loss` setelah flush | **PASS** |
| **Unit Test B3 (Clean Exit Background)** | Verifikasi `proc.wait()` dipanggil tanpa `SIGTERM` dini; `terminate()` hanya saat timeout | **PASS** |
| **Unit Test B4 (Tolak Log Sender/Error & Auto-Retry)** | Penolakan `ValueError` atas log UDP `sender`-only / TCP putus, serta keberhasilan retry otomatis saat `server is busy` | **PASS** |
| **Unit Test B5 (Regex UDP & Persamaan 2)** | Parsing `-1/64744 (-0.0015%)`, `(-0%)`, `(8e-05%)`, dan presisi `1124/89286 -> 1.258876%` | **PASS** |
| **Unit Test B6 (End-to-End Parse & Sync Run)** | Ekspor `rekap_qos.csv` + `tabel-3-qos.md`, deteksi arsip `ping` 100% loss, & penolakan run TCP/UDP tak sinkron | **PASS** |
| **Unit Test B8–B10 (Validasi CLI, `matplotlib`, & `ylim`)** | Penolakan `--runs 2` / `--duration 0`, penanganan ketiadaan `matplotlib`, & skala `ylim` Jitter `0.035 ms` | **PASS** |
| **Audit Line-Ending Unix (`LF`)** | Pemeriksaan byte `CR (0x0D)` pada seluruh `.py` & `.sh` di `scripts/`, `controller/`, dan `topology/` | **PASS (`HasCRLF = False`)** |

---

## Langkah Berikutnya di VM Ubuntu

Saat siap menjalankan pengambilan data penuh Tahap 3B & Tahap 4 di VM Ubuntu:
1. Jalankan `git pull` di VM Ubuntu (jika Tahap 1 sudah pernah dijalankan sebelumnya, jalankan sekali `sudo apt-get install -y python3-matplotlib`).
2. Pastikan POX aktif di Terminal 1 (`sudo bash controller/start_pox_stp.sh`), lalu jalankan `sudo python3 scripts/run_qos_tests.py` di Terminal 2 diikuti `python3 scripts/parse_qos.py` dan `python3 scripts/plot_qos.py`.
