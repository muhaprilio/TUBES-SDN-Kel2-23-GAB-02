# TABEL II — Spesifikasi Lingkungan Pengujian

> **Catatan Pengisian Aktual (Guardrail Anti-Fabrikasi)**:
> Nilai bertanda `[CEK DI VM: ...]` di bawah ini **wajib diganti dengan output nyata** dari file `results/raw/vm_env_info.txt` yang otomatis dihasilkan setelah Anda menjalankan `bash scripts/setup_vm_ubuntu.sh` di dalam VM Ubuntu.

## 1. Tabel Siap Salin ke Laporan (Bagian III.B)

| Komponen | Spesifikasi |
| :--- | :--- |
| Sistem operasi / VM | `[CEK DI VM: Ubuntu 22.04/24.04 LTS (uname -sr, x86_64) pada VirtualBox/VMware, vCPU & RAM]` |
| Mininet | `[CEK DI VM: mn --version]` |
| Open vSwitch | `[CEK DI VM: ovs-vsctl --version]` (Protokol OpenFlow 1.0) |
| Controller | POX SDN Controller (`[CEK DI VM: branch & commit /opt/pox]`, Python 3.9 venv, TCP port `6633`) — modul `openflow.discovery`, `openflow.spanning_tree` (`--no-flood --hold-down`), dan `forwarding.l2_learning` |
| Alat ukur | `ping` (`[CEK DI VM: ping -V]`), `iperf3` (`[CEK DI VM: iperf3 --version]`), Wireshark (`[CEK DI VM: wireshark --version]`) & `tshark` |

---

## 2. Cara Mengisi Otomatis dari VM Ubuntu

1. Di dalam terminal VM Ubuntu, jalankan:
   ```bash
   bash scripts/setup_vm_ubuntu.sh
   cat results/raw/vm_env_info.txt
   ```
2. Salin bagian **`B. Draf Siap Salin untuk TABEL II`** dari `results/raw/vm_env_info.txt` untuk menggantikan tabel di atas (atau kirim teksnya ke chat agar diperbarui otomatis).
