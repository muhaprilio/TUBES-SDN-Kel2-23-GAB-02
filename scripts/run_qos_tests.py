#!/usr/bin/env python3
"""Otomasi pengujian QoS (3 Skenario x min. 3x run) untuk Leaf-Spine 4x3 + POX STP.

Mengukur 3 metrik QoS utama (iperf3 TCP Throughput, iperf3 -u UDP Jitter & Packet Loss)
serta menyimpan arsip data mentah ping (pingall_verify.txt & 3x run ping per skenario)
untuk kelengkapan berkas pendukung Slide 5 pada 3 skenario wajib:
  1. baseline     : h1 -> h5 (10.0.0.1 -> 10.0.0.5) tanpa beban latar
  2. bg_traffic   : h1 -> h5 bersamaan background traffic paralel h2 -> h6 & h3 -> h4
  3. link_failure : link s5 s1 down, tunggu failover STP, lalu uji h1 -> h5

Prasyarat:
  Terminal 1 harus sudah menjalankan POX Controller:
    sudo bash controller/start_pox_stp.sh

Pemakaian:
  sudo python3 scripts/run_qos_tests.py
  sudo python3 scripts/run_qos_tests.py --runs 3 --duration 15 --udp-bw 50M --bg-bw 70M
"""

import argparse
import os
import sys
import time

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

from mininet.link import TCLink
from mininet.log import setLogLevel
from mininet.net import Mininet
from mininet.node import OVSSwitch, RemoteController

from topology.custom_topo import LeafSpineTopo

RAW_DIR = os.path.join(REPO_ROOT, 'results', 'raw')
SCENARIO_ORDER = ['baseline', 'bg_traffic', 'link_failure']


def fix_ownership(path):
    """Kembalikan kepemilikan file ke user sudo pemanggil agar aman untuk git."""
    sudo_uid = os.environ.get('SUDO_UID')
    sudo_gid = os.environ.get('SUDO_GID')
    if sudo_uid and sudo_gid:
        os.chown(path, int(sudo_uid), int(sudo_gid))
    os.chmod(path, 0o644)


def wait_for_connectivity(net, max_attempts=3, wait_sec=10):
    """Tunggu POX STP konvergen, verifikasi pingAll, dan simpan bukti pingall_verify.txt."""
    log_lines = [
        '# Kelompok 2 (23-GAB-02) - Verifikasi Konektivitas pingAll (POX STP)',
        f'# Timestamp : {time.strftime("%Y-%m-%dT%H:%M:%S%z")}',
        '',
    ]
    for attempt in range(1, max_attempts + 1):
        loss = net.pingAll(timeout='1')
        log_lines.append(f'Attempt {attempt}/{max_attempts}: pingAll dropped = {loss:.1f}%')
        if loss == 0.0:
            out_path = os.path.join(RAW_DIR, 'pingall_verify.txt')
            with open(out_path, 'w', encoding='utf-8') as f:
                f.write('\n'.join(log_lines) + '\nStatus: PASS (0.0% dropped)\n')
            fix_ownership(out_path)
            print(f'[OK] Konektivitas 100% tercapai pada percobaan ke-{attempt} -> {os.path.relpath(out_path, REPO_ROOT)}')
            return True
        print(f'[WAIT] pingAll masih {loss:.1f}% drop (percobaan {attempt}/{max_attempts}), menunggu {wait_sec}s...')
        time.sleep(wait_sec)
    raise RuntimeError('POX STP belum konvergen penuh (pingAll masih drop). Pastikan Terminal 1 menjalankan controller/start_pox_stp.sh.')


def ensure_iperf_servers(hosts):
    """Jalankan daemon iperf3 server pada host penerima yang dibutuhkan."""
    for host, port in hosts:
        host.cmd('pkill -9 iperf3 >/dev/null 2>&1 || true')
        host.cmd(f'iperf3 -s -D -p {port}')
    time.sleep(1)


def cleanup_iperf(hosts):
    """Bersihkan seluruh proses iperf3 yang tersisa pada daftar host."""
    for host in hosts:
        host.cmd('pkill -9 iperf3 >/dev/null 2>&1 || true')


def run_single_ping(h1, srv_ip, count, interval, out_path):
    """Jalankan satu kali ping (h1 -> srv_ip) dan simpan sebagai arsip data mentah."""
    cmd = f'ping -c {count} -i {interval} {srv_ip}'
    header = (
        '# Kelompok 2 (23-GAB-02) - Raw ping Archive Log (Pendukung Slide 5)\n'
        f'# Timestamp : {time.strftime("%Y-%m-%dT%H:%M:%S%z")}\n'
        f'# File      : {os.path.basename(out_path)}\n'
        f'# Command   : {cmd}\n\n'
    )
    output = h1.cmd(cmd)
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(header + output)
    fix_ownership(out_path)
    print(f'    [SAVED] {os.path.relpath(out_path, REPO_ROOT)}')


def run_single_iperf(h1, srv_ip, mode, duration, udp_bw, out_path):
    """Jalankan satu kali iperf3 TCP atau UDP (h1 -> srv_ip) dan simpan log mentah."""
    header = (
        f'# Kelompok 2 (23-GAB-02) - Raw iperf3 {mode.upper()} Log\n'
        f'# Timestamp : {time.strftime("%Y-%m-%dT%H:%M:%S%z")}\n'
        f'# File      : {os.path.basename(out_path)}\n'
    )
    if mode == 'tcp':
        cmd = f'iperf3 -c {srv_ip} -p 5201 -t {duration}'
    else:
        cmd = f'iperf3 -c {srv_ip} -p 5201 -u -b {udp_bw} -t {duration}'

    output = h1.cmd(cmd)
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(header + f'# Command   : {cmd}\n\n' + output)
    fix_ownership(out_path)
    print(f'    [SAVED] {os.path.relpath(out_path, REPO_ROOT)}')


def execute_scenario(net, scenario, runs, duration, udp_bw, bg_bw, cooldown, ping_count, ping_interval):
    """Jalankan satu skenario QoS lengkap (arsip ping + iperf3 TCP & UDP) sebanyak `runs` kali."""
    h1, h2, h3, h4, h5, h6 = (net.get(f'h{i}') for i in range(1, 7))
    srv_ip = '10.0.0.5'

    print(f'\n=== Menjalankan Skenario: {scenario.upper()} ({runs}x run, -t {duration}s, ping -c {ping_count} -i {ping_interval}) ===')
    if scenario == 'link_failure':
        print('[ACTION] Memutus link aktif s5 <-> s1 (link s5 s1 down)...')
        net.configLinkStatus('s5', 's1', 'down')
        print('[WAIT] Menunggu 30 detik agar idle timeout flow lama & failover STP POX stabil...')
        time.sleep(30)
        h1.cmd(f'ping -c 4 -W 1 {srv_ip}')

    ensure_iperf_servers([(h5, 5201), (h6, 5202), (h4, 5203)])

    for run_idx in range(1, runs + 1):
        for mode in ('ping', 'tcp', 'udp'):
            if mode == 'ping':
                out_file = os.path.join(RAW_DIR, f'{scenario}_ping_run{run_idx}.txt')
                bg_dur = max(int(ping_count * ping_interval) + 4, 8)
            else:
                out_file = os.path.join(RAW_DIR, f'{scenario}_iperf_{mode}_run{run_idx}.txt')
                bg_dur = duration + 3

            bg_procs = []
            if scenario == 'bg_traffic':
                bg_procs.append(h2.popen(f'iperf3 -c 10.0.0.6 -p 5202 -u -b {bg_bw} -t {bg_dur}', shell=True))
                bg_procs.append(h3.popen(f'iperf3 -c 10.0.0.4 -p 5203 -u -b {bg_bw} -t {bg_dur}', shell=True))
                time.sleep(1.5)

            print(f'  -> Run {run_idx}/{runs} [{mode.upper()}] ...')
            if mode == 'ping':
                run_single_ping(h1, srv_ip, ping_count, ping_interval, out_file)
            else:
                run_single_iperf(h1, srv_ip, mode, duration, udp_bw, out_file)

            for proc in bg_procs:
                proc.terminate()
                proc.wait()
            time.sleep(cooldown)

    cleanup_iperf([h1, h2, h3, h4, h5, h6])


def parse_args():
    parser = argparse.ArgumentParser(description='Otomasi uji QoS iperf3 + arsip ping Leaf-Spine 4x3 (Kelompok 2).')
    parser.add_argument('--scenario', choices=SCENARIO_ORDER + ['all'], default='all', help='Pilih satu skenario atau all')
    parser.add_argument('--runs', type=int, default=3, help='Jumlah pengulangan per skenario (min. 3)')
    parser.add_argument('--duration', type=int, default=15, help='Durasi tiap uji iperf3 dalam detik')
    parser.add_argument('--udp-bw', default='50M', help='Target bitrate iperf3 UDP uji utama (mis. 50M)')
    parser.add_argument('--bg-bw', default='70M', help='Target bitrate background traffic Skenario 2 (mis. 70M)')
    parser.add_argument('--cooldown', type=int, default=4, help='Jeda antar-run dalam detik')
    parser.add_argument('--ping-count', type=int, default=20, help='Jumlah paket arsip ping per run (default: 20)')
    parser.add_argument('--ping-interval', type=float, default=0.2, help='Interval antar-paket ping dalam detik (default: 0.2)')
    return parser.parse_args()


def main():
    args = parse_args()
    if args.runs < 3:
        raise ValueError('Ketentuan tugas mewajibkan minimal 3 kali pengulangan (--runs >= 3).')

    os.makedirs(RAW_DIR, exist_ok=True)
    setLogLevel('warning')

    net = Mininet(
        topo=LeafSpineTopo(),
        controller=lambda name: RemoteController(name, ip='127.0.0.1', port=6633),
        switch=OVSSwitch,
        link=TCLink,
    )

    targets = SCENARIO_ORDER if args.scenario == 'all' else [args.scenario]
    try:
        net.start()
        print('[WAIT] Menunggu 20 detik inisialisasi POX Spanning Tree...')
        time.sleep(20)
        wait_for_connectivity(net)

        for sc in targets:
            execute_scenario(
                net, sc, args.runs, args.duration, args.udp_bw, args.bg_bw,
                args.cooldown, args.ping_count, args.ping_interval,
            )

        print('\n[SELESAI] Seluruh log mentah (pingall_verify + arsip ping + iperf3 TCP/UDP) tersimpan di results/raw/.')
        print('Langkah berikut: jalankan `python3 scripts/parse_qos.py` dan `python3 scripts/plot_qos.py`.')
    finally:
        net.stop()


if __name__ == '__main__':
    main()
