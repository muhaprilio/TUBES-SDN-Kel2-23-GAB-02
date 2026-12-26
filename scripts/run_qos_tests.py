#!/usr/bin/env python3
"""Otomasi pengujian QoS terpadu (Delay, TCP, UDP, atau All) untuk Leaf-Spine 4x3 + POX STP.

Mendukung pengambilan 4 metrik QoS secara terpisah maupun sekaligus pada 3 skenario wajib:
  - delay : ping -c 20 -i 0.2 (One-Way Delay = RTT_avg / 2) -> results/raw/<sc>_ping_run{1..3}.txt
  - tcp   : iperf3 TCP (Throughput)                         -> results/raw/<sc>_iperf_tcp_run{1..3}.txt
  - udp   : iperf3 -u UDP (Jitter & Packet Loss)            -> results/raw/<sc>_iperf_udp_run{1..3}.txt
  - all   : seluruh metrik (delay + tcp + udp) berurutan

Skenario uji:
  1. baseline     : h1 -> h5 (10.0.0.1 -> 10.0.0.5) tanpa beban latar
  2. bg_traffic   : h1 -> h5 bersamaan background traffic paralel h2 -> h6 & h3 -> h4 (-b 25M)
  3. link_failure : link s5 s1 down, tunggu failover STP + flush ARP, lalu uji h1 -> h5

Prasyarat:
  Terminal 1 harus sudah menjalankan POX Controller:
    sudo bash controller/start_pox_stp.sh

Contoh pemakaian:
  sudo python3 scripts/run_qos_tests.py --metric delay
  sudo python3 scripts/run_qos_tests.py --metric tcp --scenario baseline
  sudo python3 scripts/run_qos_tests.py --metric udp
  sudo python3 scripts/run_qos_tests.py --metric all --runs 3 --duration 15 --udp-bw 50M --bg-bw 25M
"""

import argparse
import math
import os
import re
import socket
import subprocess
import sys
import time

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

RAW_DIR = os.path.join(REPO_ROOT, 'results', 'raw')
SCENARIO_ORDER = ['baseline', 'bg_traffic', 'link_failure']
METRIC_MODES = {
    'delay': ('ping',),
    'tcp': ('tcp',),
    'udp': ('udp',),
    'all': ('ping', 'tcp', 'udp'),
}

BITRATE_RE = re.compile(r'(\d+(?:\.\d+)?)\s+(bits|Kbits|Mbits|Gbits)/sec')
UDP_STATS_RE = re.compile(
    r'(\d+(?:\.\d+)?)\s+ms\s+(-?\d+)/(\d+)\s+\(([-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?|nan)%\)',
    re.IGNORECASE,
)
RTT_RE = re.compile(
    r'(?:rtt|round-trip)\s+min/avg/max/(?:mdev|stddev)\s*=\s*'
    r'([0-9.]+)/([0-9.]+)/([0-9.]+)/([0-9.]+)\s*ms',
    re.IGNORECASE,
)


def fix_ownership(path):
    """Kembalikan kepemilikan file/direktori ke user sudo pemanggil agar aman untuk git."""
    sudo_uid = os.environ.get('SUDO_UID')
    sudo_gid = os.environ.get('SUDO_GID')
    if sudo_uid is not None and sudo_gid is not None:
        os.chown(path, int(sudo_uid), int(sudo_gid))
    if os.path.isdir(path):
        os.chmod(path, 0o755)
    else:
        os.chmod(path, 0o644)


def check_preflight(pox_host='127.0.0.1', pox_port=6633):
    """Validasi hak akses root, ketersediaan POX port 6633, dan kebersihan OVS sebelum start."""
    if hasattr(os, 'geteuid') and os.geteuid() != 0:
        raise PermissionError(
            'Skrip Mininet wajib dijalankan dengan sudo: '
            'sudo python3 scripts/run_qos_tests.py --metric delay'
        )

    try:
        with socket.create_connection((pox_host, pox_port), timeout=2.0):
            pass
    except OSError as exc:
        raise RuntimeError(
            f'POX Controller belum terdeteksi di {pox_host}:{pox_port} ({exc}). '
            'Pastikan Terminal 1 sudah menjalankan `sudo bash controller/start_pox_stp.sh`.'
        ) from exc

    ovs_check = subprocess.run(
        ['ovs-vsctl', 'br-exists', 's1'],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    )
    if ovs_check.returncode == 0:
        raise RuntimeError(
            "Bridge OVS 's1' masih aktif dari sesi Mininet sebelumnya. "
            'Ketik `exit` di terminal Mininet lain lalu jalankan `sudo mn -c` terlebih dahulu.'
        )


def has_verified_pingall(path):
    """Periksa apakah file pingall_verify.txt terverifikasi (PASS) sudah ada sebelumnya."""
    if not os.path.isfile(path):
        return False
    try:
        with open(path, encoding='utf-8') as f:
            return 'PASS' in f.read()
    except OSError:
        return False


def wait_for_connectivity(net, max_attempts=5, wait_sec=5, overwrite_existing=False):
    """Tunggu POX STP konvergen, verifikasi pingAll 0% drop, dan simpan pingall_verify.txt jika belum ada."""
    log_lines = [
        '# Kelompok 2 (23-GAB-02) - Verifikasi Konektivitas pingAll (POX STP)',
        f'# Timestamp : {time.strftime("%Y-%m-%dT%H:%M:%S%z")}',
        '',
    ]
    out_path = os.path.join(RAW_DIR, 'pingall_verify.txt')
    for attempt in range(1, max_attempts + 1):
        loss = net.pingAll(timeout='2')
        log_lines.append(f'Attempt {attempt}/{max_attempts}: pingAll dropped = {loss:.1f}%')
        if loss == 0.0:
            if overwrite_existing or not has_verified_pingall(out_path):
                with open(out_path, 'w', encoding='utf-8') as f:
                    f.write('\n'.join(log_lines) + '\nStatus: PASS (0.0% dropped)\n')
                fix_ownership(out_path)
                print(
                    f'[OK] Konektivitas 100% tercapai pada percobaan ke-{attempt} '
                    f'-> {os.path.relpath(out_path, REPO_ROOT)}'
                )
            else:
                print(
                    f'[OK] Konektivitas 100% tercapai pada percobaan ke-{attempt} '
                    '(pingall_verify.txt terverifikasi sebelumnya dipertahankan).'
                )
            return True
        print(
            f'[WAIT] pingAll masih {loss:.1f}% drop '
            f'(percobaan {attempt}/{max_attempts}), menunggu {wait_sec}s...'
        )
        time.sleep(wait_sec)
    raise RuntimeError(
        'POX STP belum konvergen penuh (pingAll masih drop). '
        'Pastikan Terminal 1 menjalankan `sudo bash controller/start_pox_stp.sh`.'
    )


def is_port_listening(host, port):
    """Periksa apakah port TCP iperf3 sudah LISTEN pada network namespace host."""
    out = host.cmd(
        f'if command -v ss >/dev/null 2>&1; then '
        f'ss -tln 2>/dev/null | grep -E ":{port}\\b" || true; '
        f'else echo LISTEN; fi'
    )
    return bool(out.strip())


def start_or_heal_servers(server_specs, active_servers):
    """Pastikan setiap server iperf3 pada (host, port) aktif tanpa pkill global berantai."""
    if not server_specs:
        return
    restarted = False
    for host, port in server_specs:
        key = (host.name, port)
        proc = active_servers.get(key)
        if proc is None or proc.poll() is not None or not is_port_listening(host, port):
            if proc is not None and proc.poll() is None:
                proc.terminate()
                try:
                    proc.wait(timeout=2)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    proc.wait()
            proc = host.popen(
                ['iperf3', '-s', '-p', str(port)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            active_servers[key] = proc
            restarted = True

    if restarted:
        time.sleep(0.6)
        for host, port in server_specs:
            proc = active_servers[(host.name, port)]
            if proc.poll() is not None or not is_port_listening(host, port):
                raise RuntimeError(
                    f'Gagal menyalakan daemon server iperf3 pada {host.name} port {port}.'
                )


def stop_all_iperf(active_servers):
    """Hentikan seluruh proses server iperf3 yang dikelola beserta sisa proses iperf3."""
    for proc in list(active_servers.values()):
        if proc is not None and proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=2)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
    active_servers.clear()
    subprocess.run(
        ['pkill', '-9', '-x', 'iperf3'],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    )


def wait_for_pair_recovery(all_hosts, src_host, dst_host, dst_ip, src_ip='10.0.0.1', max_attempts=6, wait_sec=6):
    """Flush ARP + warm-up dua arah (h1<->h5) agar macToPort POX diperbarui, lalu verifikasi ping 0% loss."""
    for attempt in range(1, max_attempts + 1):
        for host in all_hosts:
            host.cmd('ip neigh flush all >/dev/null 2>&1 || true')
        # Warm-up dua arah agar Broadcast ARP memperbarui macToPort pada seluruh switch jalur cadangan
        src_host.cmd(f'LC_ALL=C ping -c 2 -W 2 {dst_ip} >/dev/null 2>&1 || true')
        dst_host.cmd(f'LC_ALL=C ping -c 2 -W 2 {src_ip} >/dev/null 2>&1 || true')
        time.sleep(1)

        # Verifikasi bersih TANPA flush ARP ulang agar paket pertama tidak terbuang saat resolusi ARP
        out = src_host.cmd(f'LC_ALL=C ping -c 3 -W 2 {dst_ip}')
        if ' 0% packet loss' in out:
            print(
                f'[OK] Jalur failover {src_host.name} -> {dst_ip} pulih 0% loss '
                f'(percobaan {attempt}/{max_attempts}).'
            )
            return True
        summary = next((ln.strip() for ln in out.splitlines() if 'packets transmitted' in ln), out.strip())
        print(
            f'[WAIT] Failover {src_host.name} -> {dst_ip} belum pulih penuh '
            f'(percobaan {attempt}/{max_attempts}: {summary}), menunggu {wait_sec}s...'
        )
        time.sleep(wait_sec)
    raise RuntimeError(
        f'Failover STP {src_host.name} -> {dst_ip} gagal pulih setelah link s5 s1 down.'
    )


def is_valid_iperf_output(output, mode):
    """Pastikan log iperf3 memiliki baris ringkasan receiver yang utuh dan valid."""
    recv_lines = [
        ln for ln in output.splitlines()
        if re.search(r'\breceiver\b', ln) and 'bits/sec' in ln
    ]
    if not recv_lines:
        return False
    last_recv = recv_lines[-1]
    if not BITRATE_RE.search(last_recv):
        return False
    if mode == 'udp':
        m = UDP_STATS_RE.search(last_recv)
        if not m or int(m.group(3)) <= 0:
            return False
    return True


def print_ping_summary(output):
    """Cetak ringkasan ping & One-Way Delay (RTT_avg / 2) di layar agar mudah di-screenshot."""
    for ln in output.splitlines():
        if 'packets transmitted' in ln or RTT_RE.search(ln):
            print(f'      {ln.strip()}')
    m = RTT_RE.search(output)
    if m:
        rtt_avg = float(m.group(2))
        print(f'      => RTT_avg = {rtt_avg:.3f} ms | One-Way Delay (RTT/2) = {rtt_avg / 2.0:.3f} ms')


def print_iperf_summary(output):
    """Cetak baris ringkasan receiver iperf3 di layar agar mudah di-screenshot."""
    recv_lines = [
        ln.strip() for ln in output.splitlines()
        if re.search(r'\breceiver\b', ln) and 'bits/sec' in ln
    ]
    if recv_lines:
        print(f'      {recv_lines[-1]}')


def run_single_ping(h1, srv_ip, count, interval, out_path, max_retries=2):
    """Jalankan satu kali ping (h1 -> srv_ip), validasi statistik RTT, dan simpan log mentah."""
    cmd = f'LC_ALL=C ping -c {count} -i {interval} -W 1 {srv_ip}'
    output = ''
    for attempt in range(1, max_retries + 1):
        output = h1.cmd(cmd)
        if 'packets transmitted' in output and '100% packet loss' not in output and RTT_RE.search(output):
            break
        if attempt < max_retries:
            print(f'    [WARN] ping tidak utuh / 100% loss pada percobaan {attempt}/{max_retries}, mengulang...')
            time.sleep(2)
    else:
        raise RuntimeError(
            f'Pengujian ping {h1.name} -> {srv_ip} gagal menghasilkan statistik RTT valid:\n{output.strip()}'
        )

    header = (
        '# Kelompok 2 (23-GAB-02) - Raw ping Delay Log\n'
        f'# Timestamp : {time.strftime("%Y-%m-%dT%H:%M:%S%z")}\n'
        f'# File      : {os.path.basename(out_path)}\n'
        f'# Command   : {cmd}\n\n'
    )
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(header + output)
    fix_ownership(out_path)
    print_ping_summary(output)
    print(f'    [SAVED] {os.path.relpath(out_path, REPO_ROOT)}')


def run_single_iperf(h1, srv_ip, mode, duration, udp_bw, out_path, heal_cb=None, max_retries=3):
    """Jalankan satu kali iperf3 TCP/UDP, validasi baris receiver, dan simpan log mentah."""
    if mode == 'tcp':
        cmd = f'iperf3 -c {srv_ip} -p 5201 -t {duration}'
    else:
        cmd = f'iperf3 -c {srv_ip} -p 5201 -u -b {udp_bw} -t {duration}'

    output = ''
    for attempt in range(1, max_retries + 1):
        if heal_cb is not None:
            heal_cb()
        output = h1.cmd(cmd)
        if is_valid_iperf_output(output, mode):
            break
        if attempt < max_retries:
            print(
                f'    [WARN] Output iperf3 {mode.upper()} belum utuh / server sibuk '
                f'(percobaan {attempt}/{max_retries}), menunggu 2s lalu mengulang...'
            )
            time.sleep(2)
    else:
        raise RuntimeError(
            f'iperf3 {mode.upper()} ({cmd}) gagal menghasilkan ringkasan receiver valid '
            f'setelah {max_retries} percobaan:\n{output.strip()}'
        )

    header = (
        f'# Kelompok 2 (23-GAB-02) - Raw iperf3 {mode.upper()} Log\n'
        f'# Timestamp : {time.strftime("%Y-%m-%dT%H:%M:%S%z")}\n'
        f'# File      : {os.path.basename(out_path)}\n'
        f'# Command   : {cmd}\n\n'
    )
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(header + output)
    fix_ownership(out_path)
    print_iperf_summary(output)
    print(f'    [SAVED] {os.path.relpath(out_path, REPO_ROOT)}')


def wait_or_stop_bg(bg_procs, graceful_timeout=8, force_stop=False):
    """Tunggu iperf3 background selesai alami (TEST_END) agar daemon server tidak mati."""
    for _, _, _, proc in bg_procs:
        if proc.poll() is not None:
            continue
        if not force_stop:
            try:
                proc.wait(timeout=graceful_timeout)
                continue
            except subprocess.TimeoutExpired:
                pass
        proc.terminate()
        try:
            proc.wait(timeout=2)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()


def required_servers(h4, h5, h6, scenario, modes):
    """Tentukan daemon server iperf3 minimal yang dibutuhkan untuk kombinasi skenario & metrik."""
    specs = []
    if 'tcp' in modes or 'udp' in modes:
        specs.append((h5, 5201))
    if scenario == 'bg_traffic':
        specs.extend([(h6, 5202), (h4, 5203)])
    return specs


def execute_scenario(net, scenario, modes, runs, duration, udp_bw, bg_bw, cooldown, ping_count, ping_interval):
    """Jalankan satu skenario QoS untuk daftar `modes` terpilih sebanyak `runs` kali."""
    all_hosts = [net.get(f'h{i}') for i in range(1, 7)]
    h1, h2, h3, h4, h5, h6 = all_hosts
    srv_ip = '10.0.0.5'
    server_specs = required_servers(h4, h5, h6, scenario, modes)
    active_servers = {}

    modes_label = '+'.join(m.upper() for m in modes)
    print(
        f'\n=== Menjalankan Skenario: {scenario.upper()} '
        f'[{modes_label}] ({runs}x run, -t {duration}s, ping -c {ping_count} -i {ping_interval}) ==='
    )
    if scenario == 'link_failure':
        print('[ACTION] Memutus link aktif s5 <-> s1 (link s5 s1 down)...')
        net.configLinkStatus('s5', 's1', 'down')
        print('[WAIT] Menunggu 32 detik agar hard_timeout flow lama (30s) habis & STP POX stabil...')
        time.sleep(32)
        wait_for_pair_recovery(all_hosts, h1, h5, srv_ip, src_ip='10.0.0.1')

    if server_specs:
        subprocess.run(
            ['pkill', '-9', '-x', 'iperf3'],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        )

    try:
        start_or_heal_servers(server_specs, active_servers)

        for run_idx in range(1, runs + 1):
            for mode in modes:
                start_or_heal_servers(server_specs, active_servers)

                if mode == 'ping':
                    out_file = os.path.join(RAW_DIR, f'{scenario}_ping_run{run_idx}.txt')
                    ping_span = max((ping_count - 1) * ping_interval, 0.0)
                    bg_dur = max(int(math.ceil(1.5 + ping_span + 3.0)), 8)
                else:
                    out_file = os.path.join(RAW_DIR, f'{scenario}_iperf_{mode}_run{run_idx}.txt')
                    bg_dur = duration + 3

                bg_procs = []
                failed = False
                try:
                    if scenario == 'bg_traffic':
                        for bg_host, dst_ip, dst_port in ((h2, '10.0.0.6', 5202), (h3, '10.0.0.4', 5203)):
                            proc = bg_host.popen(
                                [
                                    'iperf3', '-c', dst_ip, '-p', str(dst_port),
                                    '-u', '-b', str(bg_bw), '-t', str(bg_dur),
                                ],
                                stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL,
                            )
                            bg_procs.append((bg_host.name, dst_ip, dst_port, proc))
                        time.sleep(1.5)
                        for host_name, dst_ip, dst_port, proc in bg_procs:
                            if proc.poll() is not None:
                                raise RuntimeError(
                                    f'Background traffic {host_name} -> {dst_ip}:{dst_port} '
                                    f'berhenti prematur (exit={proc.returncode}).'
                                )

                    print(f'  -> Run {run_idx}/{runs} [{mode.upper()}] ...')
                    if mode == 'ping':
                        run_single_ping(h1, srv_ip, ping_count, ping_interval, out_file)
                    else:
                        run_single_iperf(
                            h1,
                            srv_ip,
                            mode,
                            duration,
                            udp_bw,
                            out_file,
                            heal_cb=lambda: start_or_heal_servers(server_specs, active_servers),
                        )
                except Exception:
                    failed = True
                    raise
                finally:
                    wait_or_stop_bg(bg_procs, graceful_timeout=10, force_stop=failed)

                time.sleep(cooldown)
    finally:
        if server_specs:
            stop_all_iperf(active_servers)


def validate_args(args):
    """Validasi batas nilai seluruh argumen CLI sebelum memulai simulasi."""
    if args.runs < 3:
        raise ValueError('Ketentuan tugas mewajibkan minimal 3 kali pengulangan (--runs >= 3).')
    if args.duration <= 0:
        raise ValueError('Durasi uji iperf3 harus lebih besar dari 0 detik (--duration > 0).')
    if args.cooldown < 0:
        raise ValueError('Jeda cooldown tidak boleh negatif (--cooldown >= 0).')
    if args.ping_count <= 0:
        raise ValueError('Jumlah paket ping harus lebih besar dari 0 (--ping-count > 0).')
    if args.ping_interval <= 0:
        raise ValueError('Interval paket ping harus lebih besar dari 0 detik (--ping-interval > 0).')


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description='Otomasi uji QoS terpadu (Delay, TCP, UDP, atau All) Leaf-Spine 4x3 (Kelompok 2).'
    )
    parser.add_argument(
        '--metric',
        choices=list(METRIC_MODES.keys()),
        default='all',
        help='Pilih metrik uji: delay (ping), tcp (throughput), udp (jitter+loss), atau all (default: all)',
    )
    parser.add_argument(
        '--scenario',
        choices=SCENARIO_ORDER + ['all'],
        default='all',
        help='Pilih satu skenario atau all (default: all)',
    )
    parser.add_argument('--runs', type=int, default=3, help='Jumlah pengulangan per skenario (min. 3)')
    parser.add_argument('--duration', type=int, default=15, help='Durasi tiap uji iperf3 dalam detik (default: 15)')
    parser.add_argument('--udp-bw', default='50M', help='Target bitrate iperf3 UDP uji utama (default: 50M)')
    parser.add_argument(
        '--bg-bw',
        default='25M',
        help='Target bitrate background traffic Skenario 2 per aliran (default: 25M agar LLDP POX tidak drop)',
    )
    parser.add_argument('--cooldown', type=int, default=4, help='Jeda antar-run dalam detik (default: 4)')
    parser.add_argument('--ping-count', type=int, default=20, help='Jumlah paket ping per run (default: 20)')
    parser.add_argument(
        '--ping-interval',
        type=float,
        default=0.2,
        help='Interval antar-paket ping dalam detik (default: 0.2)',
    )
    args = parser.parse_args(argv)
    validate_args(args)
    return args


def main():
    args = parse_args()
    check_preflight()

    from mininet.link import TCLink
    from mininet.log import setLogLevel
    from mininet.net import Mininet
    from mininet.node import OVSSwitch, RemoteController
    from topology.custom_topo import LeafSpineTopo

    results_root = os.path.dirname(RAW_DIR)
    os.makedirs(RAW_DIR, exist_ok=True)
    fix_ownership(results_root)
    fix_ownership(RAW_DIR)
    setLogLevel('warning')

    net = Mininet(
        topo=LeafSpineTopo(),
        controller=lambda name: RemoteController(name, ip='127.0.0.1', port=6633),
        switch=OVSSwitch,
        link=TCLink,
    )

    targets = SCENARIO_ORDER if args.scenario == 'all' else [args.scenario]
    modes = METRIC_MODES[args.metric]
    try:
        net.start()
        print('[WAIT] Menunggu 20 detik inisialisasi POX Spanning Tree...')
        time.sleep(20)
        wait_for_connectivity(net, overwrite_existing=(args.metric == 'all'))

        for sc in targets:
            execute_scenario(
                net, sc, modes, args.runs, args.duration, args.udp_bw, args.bg_bw,
                args.cooldown, args.ping_count, args.ping_interval,
            )

        print(f'\n[SELESAI] Pengujian mode --metric {args.metric} selesai dan tersimpan di results/raw/.')
        print('Langkah berikut: jalankan `python3 scripts/parse_qos.py` dan `python3 scripts/plot_qos.py`.')
    finally:
        net.stop()


if __name__ == '__main__':
    main()
