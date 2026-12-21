# TABEL II — Spesifikasi Lingkungan Pengujian

> **Status Verifikasi**: **100% Terverifikasi** — seluruh spesifikasi di bawah ini telah dikonfirmasi langsung dari tangkapan layar terminal VM Ubuntu (`diagrams/vm_env_check.png`, `2026-12-18 19:29` dan `diagrams/vm_env_specs.png`, `2026-12-21 09:41`).

## 1. Tabel Siap Salin ke Laporan (Bagian III.B)

| Komponen | Spesifikasi |
| :--- | :--- |
| Sistem operasi / VM | Ubuntu 20.04 LTS (`Linux 5.15.0-139-generic`, `x86_64`) pada VirtualBox `7.2.20` (`4 vCPU`, `5,8 GiB` / `6 GiB` RAM) |
| Mininet | Mininet `2.3.1b4` |
| Open vSwitch | Open vSwitch `2.13.8-0ubuntu1.4` (Protokol OpenFlow 1.0) |
| Controller | POX SDN Controller `0.8.0 (halosaur)` (Python 3.9 venv `/opt/pox-venv`, TCP port `6633`) — modul `openflow.discovery --eat-early-packets`, `openflow.spanning_tree --no-flood --hold-down`, dan `forwarding.l2_learning` |
| Alat ukur | `iputils-ping` (`3:20190709-3ubuntu1`), `iperf3` `3.7 (cJSON 1.5.2)`, Wireshark `3.2.3-1` (GUI) & `tshark 3.2.3-1` (CLI) |

---

## 2. Bukti Verifikasi Lingkungan

- `diagrams/vm_env_check.png` (`2026-12-18 19:29`): versi `ovs-vsctl`, `wireshark`, `tshark`, `iputils-ping`, serta *startup* `POX 0.8.0 (halosaur) is up` pada `/opt/pox-venv` (Python 3.9).
- `diagrams/vm_env_specs.png` (`2026-12-21 09:41`): output aktual perintah `uname -sr && nproc && free -h | grep Mem && mn --version && iperf3 --version | head -n 1` (`Linux 5.15.0-139-generic`, `4` vCPU, `5,8Gi` RAM, `2.3.1b4`, `iperf 3.7 (cJSON 1.5.2)`).
