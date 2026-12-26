#!/usr/bin/env python3
"""Parser log mentah ping & iperf3 (results/raw/) menjadi rekap_qos.csv & Tabel III.

Menghitung rata-rata dari minimal 3 pengulangan per skenario untuk 4 metrik QoS:
  - Delay One-Way (ms)     [ping RTT_avg / 2 pada jalur simetris Leaf-Spine 4x3]
  - Throughput TCP (Mbps)  [Persamaan (1): D / t pada sisi receiver]
  - Packet Loss UDP (%)    [Persamaan (2): (Pk - Pt) / Pk * 100% pada sisi receiver]
  - Jitter UDP (ms)        [Variasi delay antarpaket pada sisi receiver]
Lalu mengevaluasi Delay, Jitter, dan Packet Loss berdasarkan standar
ETSI TS 101 329-5 (TIPHON) serta ITU-T G.114 (Delay).

Pemakaian:
  python3 scripts/parse_qos.py
"""

import csv
import os
import re
import sys

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
RAW_DIR = os.path.join(REPO_ROOT, 'results', 'raw')
PROCESSED_DIR = os.path.join(REPO_ROOT, 'results', 'processed')
REPORT_TABEL3 = os.path.join(REPO_ROOT, 'report', 'tabel-3-qos.md')

SCENARIOS = [
    ('baseline', 'Skenario 1 — Baseline (Normal)'),
    ('bg_traffic', 'Skenario 2 — Background Traffic (East-West)'),
    ('link_failure', 'Skenario 3 — Link Failure (link s5 s1 down)'),
]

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


def to_mbps(val_str, unit):
    """Konversi satuan bitrate iperf3 menjadi Mbps."""
    val = float(val_str)
    factors = {'bits': 1e-6, 'Kbits': 1e-3, 'Mbits': 1.0, 'Gbits': 1e3}
    return val * factors[unit]


def pick_receiver_line(text, path):
    """Ambil baris ringkasan receiver; tolak log yang terputus atau hanya memuat baris sender."""
    lines = text.splitlines()
    recv = [ln for ln in lines if re.search(r'\breceiver\b', ln) and 'bits/sec' in ln]
    if not recv:
        raise ValueError(
            f'Baris ringkasan receiver tidak ditemukan (log tidak utuh atau iperf3 error) pada {path}'
        )
    return recv[-1]


def parse_tcp_log(path):
    """Ekstrak nilai Throughput TCP (Mbps) dari baris receiver satu file log iperf3 TCP."""
    with open(path, encoding='utf-8') as f:
        line = pick_receiver_line(f.read(), path)
    m = BITRATE_RE.search(line)
    if not m:
        raise ValueError(f'Gagal membaca throughput TCP pada {path}')
    return to_mbps(m.group(1), m.group(2))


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
    # Persamaan (2): Packet loss = (Pk - Pt) / Pk * 100% (clamp ke 0% bila out-of-order/dup negatif)
    loss_pct = (max(lost, 0) / total) * 100.0
    return jitter_ms, loss_pct


def parse_ping_log(path):
    """Ekstrak (rtt_avg_ms, delay_ms) dari log ping; One-Way Delay = RTT_avg / 2."""
    with open(path, encoding='utf-8') as f:
        text = f.read()
    if '100% packet loss' in text:
        raise ValueError(f'Log ping mengalami 100% packet loss pada {path}')
    m = RTT_RE.search(text)
    if not m:
        raise ValueError(f'Baris statistik RTT ping tidak ditemukan pada {path}')
    rtt_avg_ms = float(m.group(2))
    delay_ms = rtt_avg_ms / 2.0
    return rtt_avg_ms, delay_ms


def tiphon_delay_grade(delay_ms):
    """Klasifikasi One-Way Delay menurut ETSI TS 101 329-5 (TIPHON)."""
    if delay_ms < 150.0:
        return 'Sangat Bagus (< 150 ms)'
    if delay_ms <= 300.0:
        return 'Bagus (150–300 ms)'
    if delay_ms <= 450.0:
        return 'Sedang (300–450 ms)'
    return 'Buruk (> 450 ms)'


def itut_delay_grade(delay_ms):
    """Klasifikasi One-Way Delay menurut ITU-T G.114."""
    if delay_ms <= 150.0:
        return 'Sangat Baik (≤ 150 ms)'
    if delay_ms <= 400.0:
        return 'Dapat Diterima (≤ 400 ms)'
    return 'Tidak Dapat Diterima (> 400 ms)'


def tiphon_jitter_grade(jitter_ms):
    """Klasifikasi Jitter menurut ETSI TS 101 329-5 (TIPHON)."""
    if jitter_ms <= 0.0:
        return 'Sangat Bagus (0 ms)'
    if jitter_ms <= 75.0:
        return 'Bagus (≤ 75 ms)'
    if jitter_ms <= 125.0:
        return 'Sedang (≤ 125 ms)'
    if jitter_ms <= 225.0:
        return 'Buruk (≤ 225 ms)'
    return 'Sangat Buruk (> 225 ms)'


def tiphon_loss_grade(loss_pct):
    """Klasifikasi Packet Loss menurut ETSI TS 101 329-5 (TIPHON)."""
    if loss_pct <= 0.0:
        return 'Sangat Bagus (0%)'
    if loss_pct <= 3.0:
        return 'Bagus (≤ 3%)'
    if loss_pct <= 15.0:
        return 'Sedang (≤ 15%)'
    if loss_pct <= 25.0:
        return 'Buruk (≤ 25%)'
    return 'Sangat Buruk (> 25%)'


def discover_runs(scenario, mode, raw_dir=None):
    """Temukan file log terurut (run1..runN) dan pastikan minimal 3 file ada."""
    target_dir = RAW_DIR if raw_dir is None else raw_dir
    pattern = re.compile(rf'^{re.escape(scenario)}_iperf_{mode}_run(\d+)\.txt$')
    found = []
    if os.path.isdir(target_dir):
        for fname in os.listdir(target_dir):
            m = pattern.match(fname)
            if m:
                found.append((int(m.group(1)), os.path.join(target_dir, fname)))
    found.sort(key=lambda item: item[0])
    if len(found) < 3:
        raise FileNotFoundError(
            f'Log {scenario} ({mode}) di results/raw/ baru ditemukan {len(found)} file; minimal 3 run wajib tersedia.'
        )
    return found


def discover_ping_runs(scenario, raw_dir=None):
    """Temukan file log ping terurut (run1..runN); non-blocking jika belum lengkap (< 3 run)."""
    target_dir = RAW_DIR if raw_dir is None else raw_dir
    pattern = re.compile(rf'^{re.escape(scenario)}_ping_run(\d+)\.txt$')
    found = []
    if os.path.isdir(target_dir):
        for fname in os.listdir(target_dir):
            m = pattern.match(fname)
            if m:
                found.append((int(m.group(1)), os.path.join(target_dir, fname)))
    found.sort(key=lambda item: item[0])
    return found


def is_valid_ping_log(path):
    """Periksa apakah file arsip ping utuh dan tidak mengalami 100% packet loss."""
    try:
        with open(path, encoding='utf-8') as f:
            content = f.read()
    except OSError:
        return False
    return 'packets transmitted' in content and '100% packet loss' not in content


def summarize_ping_archives(raw_dir=None):
    """Periksa ketersediaan dan keutuhan arsip log mentah ping untuk audit Slide 5."""
    target_dir = RAW_DIR if raw_dir is None else raw_dir
    pingall_path = os.path.join(target_dir, 'pingall_verify.txt')
    has_pingall = False
    if os.path.isfile(pingall_path):
        try:
            with open(pingall_path, encoding='utf-8') as f:
                has_pingall = 'PASS' in f.read()
        except OSError:
            has_pingall = False

    per_scenario = {}
    total_valid = 0
    invalid_files = []
    for sc_key, _ in SCENARIOS:
        pat = re.compile(rf'^{re.escape(sc_key)}_ping_run(\d+)\.txt$')
        valid_cnt = 0
        if os.path.isdir(target_dir):
            for fn in sorted(os.listdir(target_dir)):
                if pat.match(fn):
                    full_path = os.path.join(target_dir, fn)
                    if is_valid_ping_log(full_path):
                        valid_cnt += 1
                    else:
                        invalid_files.append(fn)
        per_scenario[sc_key] = valid_cnt
        total_valid += valid_cnt
    return has_pingall, per_scenario, total_valid, invalid_files


def main():
    os.makedirs(PROCESSED_DIR, exist_ok=True)
    os.makedirs(os.path.dirname(REPORT_TABEL3), exist_ok=True)

    summary_rows = []
    audit_notes = []
    missing_ping = []

    try:
        for sc_key, sc_label in SCENARIOS:
            tcp_runs = discover_runs(sc_key, 'tcp')
            udp_runs = discover_runs(sc_key, 'udp')

            tcp_indices = [idx for idx, _ in tcp_runs]
            udp_indices = [idx for idx, _ in udp_runs]
            if tcp_indices != udp_indices:
                raise ValueError(
                    f'Indeks run TCP {tcp_indices} dan UDP {udp_indices} pada skenario '
                    f"'{sc_key}' tidak sinkron. Pastikan pasangan run TCP dan UDP lengkap."
                )

            tputs = [parse_tcp_log(p) for _, p in tcp_runs]
            udp_vals = [parse_udp_log(p) for _, p in udp_runs]
            jitters = [v[0] for v in udp_vals]
            losses = [v[1] for v in udp_vals]

            avg_tput = sum(tputs) / len(tputs)
            avg_loss = sum(losses) / len(losses)
            avg_jitter = sum(jitters) / len(jitters)

            ping_runs = discover_ping_runs(sc_key)
            if len(ping_runs) >= 3:
                ping_vals = [parse_ping_log(p) for _, p in ping_runs]
                avg_rtt = sum(v[0] for v in ping_vals) / len(ping_vals)
                avg_delay = sum(v[1] for v in ping_vals) / len(ping_vals)
                delay_str = f'{avg_delay:.3f}'
                rtt_str = f'{avg_rtt:.3f}'
                delay_tiphon = tiphon_delay_grade(avg_delay)
                delay_itut = itut_delay_grade(avg_delay)
                ping_detail = '; '.join(
                    f'Run {idx}: Delay={dl:.3f} ms (RTT={rt:.3f} ms)'
                    for (idx, _), (rt, dl) in zip(ping_runs, ping_vals)
                )
            else:
                delay_str = ''
                rtt_str = ''
                delay_tiphon = ''
                delay_itut = ''
                ping_detail = f'Belum lengkap ({len(ping_runs)}/3 file ping)'
                missing_ping.append((sc_key, len(ping_runs)))

            summary_rows.append({
                'skenario_kode': sc_key,
                'skenario': sc_label,
                'delay_ms': delay_str,
                'rtt_avg_ms': rtt_str,
                'throughput_mbps': f'{avg_tput:.2f}',
                'packet_loss_pct': f'{avg_loss:.3f}',
                'jitter_ms': f'{avg_jitter:.3f}',
                'kategori_delay_tiphon': delay_tiphon,
                'kategori_delay_itut': delay_itut,
                'kategori_loss_tiphon': tiphon_loss_grade(avg_loss),
                'kategori_jitter_tiphon': tiphon_jitter_grade(avg_jitter),
                'jumlah_run': len(tputs),
            })

            run_detail = '; '.join(
                f'Run {idx}: Tput={tp:.2f} Mbps, Loss={ls:.3f}%, Jitter={jt:.3f} ms'
                for (idx, _), tp, (jt, ls) in zip(tcp_runs, tputs, udp_vals)
            )
            audit_notes.append(f'- **{sc_label}**: {run_detail} | **Ping**: {ping_detail}')
    except (FileNotFoundError, ValueError) as exc:
        print(f'[STOP] {exc}', file=sys.stderr)
        sys.exit(1)

    csv_path = os.path.join(PROCESSED_DIR, 'rekap_qos.csv')
    with open(csv_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(summary_rows[0].keys()))
        writer.writeheader()
        writer.writerows(summary_rows)

    md_lines = [
        '# TABEL III — Rata-Rata Hasil Pengukuran QoS',
        '',
        'Dihitung otomatis oleh `scripts/parse_qos.py` langsung dari log mentah di `results/raw/`.',
        '',
        '> **Catatan Delay**: Kolom `Delay (ms)` menggunakan *One-Way Delay* (`RTT_avg / 2`) pada jalur simetris Leaf-Spine 4×3 agar sejalan dengan ambang standar **ETSI TS 101 329-5 (TIPHON)** dan **ITU-T G.114**. Nilai `rtt_avg_ms` tercatat lengkap di `results/processed/rekap_qos.csv` dan rincian audit per-run di bawah.',
        '',
        '| Skenario | Delay (ms) | Throughput (Mbps) | Packet loss (%) | Jitter (ms) | Kategori TIPHON (Delay / Loss / Jitter) | Kategori ITU-T G.114 (Delay) |',
        '| :--- | :---: | :---: | :---: | :---: | :--- | :--- |',
    ]
    for r in summary_rows:
        d_cell = r['delay_ms'] if r['delay_ms'] else '-'
        d_tiphon = r['kategori_delay_tiphon'] if r['kategori_delay_tiphon'] else '-'
        d_itut = r['kategori_delay_itut'] if r['kategori_delay_itut'] else '-'
        md_lines.append(
            f"| {r['skenario']} | {d_cell} | {r['throughput_mbps']} | {r['packet_loss_pct']} | {r['jitter_ms']} "
            f"| {d_tiphon} / {r['kategori_loss_tiphon']} / {r['kategori_jitter_tiphon']} | {d_itut} |"
        )
    md_lines.extend(['', '## Ringkasan Audit Per-Run (`results/raw/`)', ''] + audit_notes)

    has_pingall, ping_counts, total_ping, invalid_pings = summarize_ping_archives(RAW_DIR)
    ping_detail = ', '.join(f'{k}={v} file valid' for k, v in ping_counts.items())
    md_lines.extend([
        '',
        '## Status Log Data Mentah `ping` (`results/raw/*_ping_run*.txt`)',
        '',
        f"- `results/raw/pingall_verify.txt`: {'Tersedia (PASS)' if has_pingall else 'Belum ditemukan / belum PASS'}",
        f'- Log `<skenario>_ping_run*.txt`: {total_ping} file valid ({ping_detail})',
    ])
    if invalid_pings:
        md_lines.append(f"- Peringatan file `ping` tidak utuh / 100% loss: `{', '.join(invalid_pings)}`")

    with open(REPORT_TABEL3, 'w', encoding='utf-8') as f:
        f.write('\n'.join(md_lines) + '\n')

    print(f'[OK] Rekap CSV tersimpan di: {os.path.relpath(csv_path, REPO_ROOT)}')
    print(f'[OK] Tabel III tersimpan di: {os.path.relpath(REPORT_TABEL3, REPO_ROOT)}')
    print(
        f"[INFO] Log ping: pingall_verify={'OK' if has_pingall else 'TIDAK ADA'}, "
        f'log per-skenario={total_ping} file valid ({ping_detail})'
    )
    if missing_ping:
        miss_txt = ', '.join(f'{sc}={cnt}/3' for sc, cnt in missing_ping)
        print(
            f'[INFO] Data Delay belum lengkap ({miss_txt}). '
            'Jalankan di VM: sudo python3 scripts/run_qos_tests.py --metric delay'
        )
    if invalid_pings:
        print(f"[WARN] Ditemukan file ping tidak valid: {', '.join(invalid_pings)}", file=sys.stderr)


if __name__ == '__main__':
    main()
