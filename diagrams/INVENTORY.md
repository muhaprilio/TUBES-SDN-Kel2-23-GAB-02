# Manifest Audit Bukti Screenshot, Arsip, & Dataset — Kelompok 2 (23-GAB-02)

Dokumen ini mendokumentasikan penataan akhir seluruh bukti tangkapan layar (`.png`), *packet capture* Wireshark (`.pcapng`), arsip historis (`.archive/`), serta log mentah resmi `iperf3` (`2026-12-21`) dan `ping` (`2026-12-26`) di `results/raw/`.

---

## 1. Ringkasan Berkas Aktif & Arsip

| Kategori | Jumlah | Lokasi | Keterangan |
| :--- | :---: | :--- | :--- |
| Diagram rancangan & pembanding resmi | **4** | `diagrams/gbr2_rancangan.{png,drawio}`, `gbr1_asli.png`, `gbr6a_s3_recovery.png` | Topologi Leaf-Spine 4×3, diagram referensi paper asli, & diagram pemulihan failover S3 |
| Screenshot utama Tahap 1–3 | **8** | `diagrams/*.png` | `vm_env_check`, `vm_env_specs`, `pingall`, `pox_stp_status`, `wireshark_openflow`, `dump_flows`, `stp_failover`, `stp_failover_ovs` (total **11 PNG** di `diagrams/` termasuk `gbr1_asli.png`, `gbr2_rancangan.png`, `gbr6a_s3_recovery.png`) |
| Screenshot resmi Tahap 3B QoS (`2026-12-21` + `2026-12-26`) | **21** | `diagrams/qos/*.png` | 18 run unik `iperf3` TCP/UDP + 1 bukti pemulihan `pingall`/`ping` S3 (`2026-12-21`) + **2 screenshot uji `ping`-delay via skrip (`2026-12-26`)** |
| Log mentah `iperf3` verbatim | **18** | `results/raw/*_iperf_*.txt` | Format `LF`, direkonstruksi verbatim 100% dari 18 screenshot `diagrams/qos/` (`2026-12-21`) |
| Log mentah `ping` (Delay One-Way) | **9** | `results/raw/*_ping_run*.txt` | `baseline`, `bg_traffic`, `link_failure` × Run 1–3 via `scripts/run_qos_tests.py --metric delay` (`2026-12-26`) |
| Bukti pendukung di `results/raw/` | **2** | `results/raw/` | `openflow_capture.pcapng` (597.448 byte) & `pingall_verify.txt` (`PASS`) |
| Arsip historis & backup | — | `.archive/` | Dikecualikan dari `submission/TUBES_SDN_Kel2_23-GAB-02.zip` |

---

## 2. Daftar Lengkap 8 Screenshot Utama Tahap 1–3 (`diagrams/`)

| No | File Tujuan (`diagrams/`) | Tanggal & Jam | Tahap Panduan (`vm_execution_runbook.md`) | Sumber Asli |
| :-: | :--- | :---: | :--- | :--- |
| 1 | `diagrams/vm_env_check.png` | `2026-12-18 19:29` | Tahap 1 (versi `ovs-vsctl`, `wireshark`, `tshark`, `iputils-ping`, POX `/opt/pox-venv`) & Tahap 2.1 (`POX 0.8.0 (halosaur) is up`) | `.archive/raw_screenshots/capture ss beserta data log.rar` |
| 2 | `diagrams/vm_env_specs.png` | `2026-12-21 09:41` | Tahap 1 pelengkap **Tabel II 100%**: `Linux 5.15.0-139-generic`, `4` vCPU, `5,8Gi` RAM, `Mininet 2.3.1b4`, `iperf 3.7 (cJSON 1.5.2)` | `uname.png` dari `skenario_test_2026-12-21.rar` |
| 3 | `diagrams/pingall.png` | `2026-12-18 19:44` | **Tahap 2.3 WAJIB #1** — `custom_topo.py` (`7 Switch, 12 Link, 6 Host`) + `mininet> pingall` (`0% dropped`, `30/30 received`) | `.archive/raw_screenshots/capture ss beserta data log.rar` |
| 4 | `diagrams/pox_stp_status.png` | `2026-12-18 19:44` | Tahap 2.3 Disarankan #1 — Log Terminal 1 POX (`openflow.discovery` & `openflow.spanning_tree`) | `.archive/raw_screenshots/capture ss beserta data log.rar` |
| 5 | `diagrams/wireshark_openflow.png` | `2026-12-18 19:33` | Tahap 2.3 Disarankan #2 — Wireshark GUI filter `openflow_v1` (`2442/3872` paket `63.1%`) | `.archive/raw_screenshots/capture ss beserta data log.rar` |
| 6 | `diagrams/dump_flows.png` | `2026-12-18 19:46` | **Tahap 2.4 WAJIB #2** — `sudo ovs-ofctl -O OpenFlow10 dump-flows s5` & `s1` (entri permanen LLDP `priority=65000, dl_type=0x88cc`) | `.archive/raw_screenshots/capture ss beserta data log.rar` |
| 7 | `diagrams/stp_failover.png` | `2026-12-18 20:18` | Tahap 3 Disarankan #3 (Terminal 2) — `link s5 s1 down` + uji `iperf3` jalur cadangan | `.archive/raw_screenshots/capture ss beserta data log.rar` |
| 8 | `diagrams/stp_failover_ovs.png` | `2026-12-18 20:21` | Tahap 3 Disarankan #3 (Terminal 3) — `ovs-ofctl -O OpenFlow10 show s5` (`s5-eth1 PORT_DOWN/LINK_DOWN`, `s5-eth3/4 NO_FLOOD`) + `dump-flows s2` | `.archive/raw_screenshots/capture ss beserta data log.rar` |

---

## 3. Pemetaan 19 Screenshot Aktif Tahap 3B QoS — Dataset 1-Sesi `2026-12-21` (`diagrams/qos/`)

Seluruh **19 file** di `diagrams/qos/` berasal dari satu sesi VM bersih (`2026-12-21 09:09–09:40`), unik satu-per-satu, tanpa *crash*, tanpa *stall*, dan seluruh 3 run Skenario 2 dipastikan memiliki *background traffic* aktif (`h2 → h6` & `h3 → h4`, UDP `-b 25M -t 20`).

| No | File Asli / Sumber | Timestamp | Path Tujuan (`diagrams/qos/`) | File Log Verbatim (`results/raw/`) | Ringkasan Output Receiver |
| :-: | :--- | :---: | :--- | :--- | :--- |
| 1 | `s1r1VirtualBox_mininet-ubuntu 20.04_21_12_2026_09_09_55.png` | `09:09` | `s1_baseline_tcp_run1.png` | `baseline_iperf_tcp_run1.txt` | `pingall 0% (30/30)` + S1 TCP R1: `27.9 Mbits/sec` (`0 Retr`, port `42420`) |
| 2 | `s1r1VirtualBox_mininet-ubuntu 20.04_21_12_2026_09_10_20.png` | `09:10` | `s1_baseline_udp_run1.png` | `baseline_iperf_udp_run1.txt` | S1 UDP R1: `0.592 ms`, `29325/64739 (45%)`, recv `26.4 Mbits/sec` (port `43514`) |
| 3 | `s1r2VirtualBox_mininet-ubuntu 20.04_21_12_2026_09_11_05.png` | `09:11` | `s1_baseline_tcp_run2.png` | `baseline_iperf_tcp_run2.txt` | S1 TCP R2: `41.2 Mbits/sec` (`0 Retr`, port `39800`) |
| 4 | `s1r2VirtualBox_mininet-ubuntu 20.04_21_12_2026_09_11_13.png` | `09:11` | `s1_baseline_udp_run2.png` | `baseline_iperf_udp_run2.txt` | S1 UDP R2: `0.477 ms`, `28722/64740 (44%)`, recv `26.8 Mbits/sec` (port `37215`) |
| 5 | `s1r3VirtualBox_mininet-ubuntu 20.04_21_12_2026_09_11_44.png` | `09:11` | `s1_baseline_tcp_run3.png` | `baseline_iperf_tcp_run3.txt` | S1 TCP R3: `24.2 Mbits/sec` (`4 Retr`, port `51284`) |
| 6 | `s1r3VirtualBox_mininet-ubuntu 20.04_21_12_2026_09_12_08.png` | `09:12` | `s1_baseline_udp_run3.png` | `baseline_iperf_udp_run3.txt` | S1 UDP R3: `0.502 ms`, `30918/64585 (48%)`, recv `25.1 Mbits/sec` (port `47935`) |
| 7 | `s2r1VirtualBox_mininet-ubuntu 20.04_21_12_2026_09_13_18.png` | `09:13` | `s2_bg_traffic_tcp_run1.png` | `bg_traffic_iperf_tcp_run1.txt` | S2 TCP R1 (`25M×2`): `30.9 Mbits/sec` (`8 Retr`, port `34990`) |
| 8 | `s2e1VirtualBox_mininet-ubuntu 20.04_21_12_2026_09_17_22.png` | `09:17` | `s2_bg_traffic_udp_run1.png` | `bg_traffic_iperf_udp_run1.txt` | S2 UDP R1 (`25M×2`): `0.572 ms`, `28697/64715 (44%)`, recv `26.9 Mbits/sec` (port `54175`) |
| 9 | `s2r2VirtualBox_mininet-ubuntu 20.04_21_12_2026_09_17_40.png` | `09:17` | `s2_bg_traffic_tcp_run2.png` | `bg_traffic_iperf_tcp_run2.txt` | S2 TCP R2 (`25M×2`): `30.2 Mbits/sec` (`3 Retr`, port `36100`) |
| 10 | `s2r2VirtualBox_mininet-ubuntu 20.04_21_12_2026_09_18_35.png` | `09:18` | `s2_bg_traffic_udp_run2.png` | `bg_traffic_iperf_udp_run2.txt` | S2 UDP R2 (`25M×2`): `0.709 ms`, `27650/64732 (43%)`, recv `26.8 Mbits/sec` (port `39854`) |
| 11 | `s2r3VirtualBox_mininet-ubuntu 20.04_21_12_2026_09_20_19.png` | `09:20` | `s2_bg_traffic_tcp_run3.png` | `bg_traffic_iperf_tcp_run3.txt` | S2 TCP R3 (`25M×2`): `25.5 Mbits/sec` (`11 Retr`, port `39642`) |
| 12 | `s2r3VirtualBox_mininet-ubuntu 20.04_21_12_2026_09_25_27.png` | `09:25` | `s2_bg_traffic_udp_run3.png` | `bg_traffic_iperf_udp_run3.txt` | S2 UDP R3 (`25M×2`): `0.512 ms`, `32118/64729 (50%)`, recv `23.9 Mbits/sec` (port `33693`) |
| 13 | `s3VirtualBox_mininet-ubuntu 20.04_21_12_2026_09_28_08.png` | `09:28` | `s3_link_failure_ping_recovery.png` | — *(bukti visual)* | `pingall 0% (30/30)` + `link s5 s1 down` + `ip neigh flush all` + `ping -c 4 10.0.0.5` `0% loss` (`avg 56.029 ms`) |
| 14 | `s3r1VirtualBox_mininet-ubuntu 20.04_21_12_2026_09_34_31.png` | `09:34` | `s3_link_failure_tcp_run1.png` | `link_failure_iperf_tcp_run1.txt` | S3 TCP R1: `26.4 Mbits/sec` (`0 Retr`, port `54614`) |
| 15 | `s3r1VirtualBox_mininet-ubuntu 20.04_21_12_2026_09_34_46.png` | `09:34` | `s3_link_failure_udp_run1.png` | `link_failure_iperf_udp_run1.txt` | S3 UDP R1: `0.751 ms`, `25881/64688 (40%)`, recv `28.8 Mbits/sec` (port `48221`) |
| 16 | `s3r2VirtualBox_mininet-ubuntu 20.04_21_12_2026_09_36_14.png` | `09:36` | `s3_link_failure_tcp_run2.png` | `link_failure_iperf_tcp_run2.txt` | S3 TCP R2: `40.6 Mbits/sec` (`4 Retr`, port `37138`) |
| 17 | `s3r2_udp_2026-12-21_09_36.png` *(foto asli susulan user)* | `09:36` | `s3_link_failure_udp_run2.png` | `link_failure_iperf_udp_run2.txt` | S3 UDP R2: `0.609 ms`, `28670/64696 (44%)`, recv `26.8 Mbits/sec` (port `47738`) — **menggantikan `s3r2...09_37_48.png` yang ter-scroll** |
| 18 | `s3r3VirtualBox_mininet-ubuntu 20.04_21_12_2026_09_40_31.png` | `09:40` | `s3_link_failure_tcp_run3.png` | `link_failure_iperf_tcp_run3.txt` | S3 TCP R3: `21.9 Mbits/sec` (`2 Retr`, port `57018`) |
| 19 | `s3r3VirtualBox_mininet-ubuntu 20.04_21_12_2026_09_40_58.png` | `09:40` | `s3_link_failure_udp_run3.png` | `link_failure_iperf_udp_run3.txt` | S3 UDP R3: `0.533 ms`, `30928/64741 (48%)`, recv `25.4 Mbits/sec` (port `39859`) |

---

## 3B. Bukti Pengujian Ping-Delay (`2026-12-26`) via `scripts/run_qos_tests.py --metric delay`

Pengujian **Delay One-Way (`RTT_avg / 2`)** menggunakan `ping -c 20 -i 0.2 -W 1` (`0% loss` pada seluruh 9 run) dijalankan secara otomatis melalui skrip `scripts/run_qos_tests.py --metric delay` di VM Ubuntu.

| No | Path Tujuan (`diagrams/qos/`) | Timestamp | Perintah / Skenario | File Log (`results/raw/`) | Ringkasan Output Terukur |
| :-: | :--- | :---: | :--- | :--- | :--- |
| 20 | `s1_s2_ping_delay_runs.png` | `2026-12-26 10:27` | `sudo python3 scripts/run_qos_tests.py --metric delay` (S1 & S2) | `baseline_ping_run1..3.txt`, `bg_traffic_ping_run1..3.txt` | S1 Baseline R1–R3: `12.223 / 8.273 / 8.227 ms` (mean **`9.574 ms`**, `0% loss`); S2 BG_Traffic R1–R3: `13.425 / 15.761 / 12.992 ms` (mean **`14.059 ms`**, `0% loss`) |
| 21 | `s3_link_failure_ping_delay_runs.png` | `2026-12-26 10:28` | `sudo python3 scripts/run_qos_tests.py --metric delay --scenario link_failure` + `parse_qos.py` & `plot_qos.py` | `link_failure_ping_run1..3.txt` | S3 Link_Failure R1–R3: `35.644 / 13.200 / 12.715 ms` (mean **`20.520 ms`**, `0% loss`, failover pulih percobaan `1/6`) + generasi CSV, Tabel III, & 4 grafik 300 DPI |

---

## 4. Arsip Historis, Substitusi `s3r2`, & File Lama/Duplikat (`.archive/`)

| Lokasi Arsip | Isi / File | Alasan Pengarsipan / Catatan Audit |
| :--- | :--- | :--- |
| `.archive/raw_screenshots/capture ss beserta data log.rar` | 51 screenshot (17–20 Des 2026) | Arsip historis awal (7 terpilih Tahap 1–3, 19 lama digantikan 21 Des, 25 duplikat/retry) |
| `.archive/raw_screenshots/skenario_test_2026-12-21.rar` | 21 screenshot (21 Des 2026) | Arsip sumber dataset 1-sesi resmi (19 dipakai: `uname.png` + 18 QoS/S3; **2 dikecualikan di bawah**) |
| ↳ *dikecualikan*: `s3r2VirtualBox_mininet-ubuntu 20.04_21_12_2026_09_37_48.png` | Screenshot ter-scroll ke atas | Menampilkan duplikat S3 Run 1 UDP (`port 48221`), **digantikan** foto asli susulan S3 Run 2 UDP (`09:36`, `port 47738`) |
| ↳ *dikecualikan*: `ofctls2VirtualBox_mininet-ubuntu 20.04_21_12_2026_09_26_50.png` | Duplikat `dump-flows s5` & `s1` | Sudah termuat pada bagian atas `diagrams/vm_env_specs.png` (`uname.png`) dan setara dengan `diagrams/dump_flows.png` |
| `.archive/raw_screenshots/s3r2_udp_2026-12-21_09_36.png` | Foto asli S3 Run 2 UDP (`port 47738`) | Backup permanen foto unggahan user karena file asli sempat terhapus sebelum pembuatan `.rar` |
| `.archive/raw_screenshots/dataset_2026-12-20_backup/` | 18 log `*_iperf_*.txt` + `s3_link_failure_ping_recovery_2026-12-20.png` | Backup historis dataset lama (`2026-12-20`) sebelum diganti penuh dengan dataset 1-sesi `2026-12-21` |
| `.archive/legacy_diagrams/` | `perkiraan_topologi_leaf_spine.svg`, `topologi_leaf_spine_rancangan.png` | Diagram usang (versi awal 5×3 Ryu) & duplikat identik `diagrams/gbr2_rancangan.png` |
| `.archive/advanced_optional/run_qos_tests.py` | Skrip otomasi QoS lama | Diarsipkan untuk sesi `iperf3` manual `2026-12-21`; versi baru yang telah diperbaiki (`scripts/run_qos_tests.py`) kemudian digunakan kembali khusus untuk pengujian otomatis `--metric delay` (`2026-12-26`), sementara data `iperf3` TCP/UDP tetap memakai dataset 1-sesi `2026-12-21` |
