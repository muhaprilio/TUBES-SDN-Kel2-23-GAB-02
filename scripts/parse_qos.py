#!/usr/bin/env python3
"""Parser log mentah iperf3 (results/raw/) menjadi rekap_qos.csv & Tabel III.

Menghitung rata-rata dari minimal 3 pengulangan per skenario untuk 3 metrik QoS:
  - Throughput TCP (Mbps)  [Persamaan (1): D / t pada sisi receiver]
  - Packet Loss UDP (%)    [Persamaan (2): (Pk - Pt) / Pk * 100% pada sisi receiver]
  - Jitter UDP (ms)        [Variasi delay antarpaket pada sisi receiver]
Lalu mengevaluasi Jitter dan Packet Loss berdasarkan standar ETSI TS 101 329-5 (TIPHON).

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

            summary_rows.append({
                'skenario_kode': sc_key,
                'skenario': sc_label,
                'throughput_mbps': f'{avg_tput:.2f}',
                'packet_loss_pct': f'{avg_loss:.3f}',
                'jitter_ms': f'{avg_jitter:.3f}',
                'kategori_loss_tiphon': tiphon_loss_grade(avg_loss),
                'kategori_jitter_tiphon': tiphon_jitter_grade(avg_jitter),
                'jumlah_run': len(tputs),
            })

            run_detail = '; '.join(
                f'Run {idx}: Tput={tp:.2f} Mbps, Loss={ls:.3f}%, Jitter={jt:.3f} ms'
                for (idx, _), tp, (jt, ls) in zip(tcp_runs, tputs, udp_vals)
            )
            audit_notes.append(f'- **{sc_label}**: {run_detail}')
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
        '| Skenario | Throughput (Mbps) | Packet loss (%) | Jitter (ms) | Kategori TIPHON (Loss / Jitter) |',
        '| :--- | :---: | :---: | :---: | :--- |',
    ]
    for r in summary_rows:
        md_lines.append(
            f"| {r['skenario']} | {r['throughput_mbps']} | {r['packet_loss_pct']} | {r['jitter_ms']} | {r['kategori_loss_tiphon']} / {r['kategori_jitter_tiphon']} |"
        )
    md_lines.extend(['', '## Ringkasan Audit Per-Run (`results/raw/`)', ''] + audit_notes)

    has_pingall, ping_counts, total_ping, invalid_pings = summarize_ping_archives(RAW_DIR)
    ping_detail = ', '.join(f'{k}={v} file valid' for k, v in ping_counts.items())
    md_lines.extend([
        '',
        '## Status Arsip Data Mentah `ping` (Pendukung Slide 5 — Non-Tabel III)',
        '',
        f"- `results/raw/pingall_verify.txt`: {'Tersedia (PASS)' if has_pingall else 'Belum ditemukan / belum PASS'}",
        f'- Arsip `<skenario>_ping_run*.txt`: {total_ping} file valid ({ping_detail})',
    ])
    if invalid_pings:
        md_lines.append(f"- Peringatan file arsip `ping` tidak utuh / 100% loss: `{', '.join(invalid_pings)}`")

    with open(REPORT_TABEL3, 'w', encoding='utf-8') as f:
        f.write('\n'.join(md_lines) + '\n')

    print(f'[OK] Rekap CSV tersimpan di: {os.path.relpath(csv_path, REPO_ROOT)}')
    print(f'[OK] Tabel III tersimpan di: {os.path.relpath(REPORT_TABEL3, REPO_ROOT)}')
    print(
        f"[INFO] Arsip ping (non-blocking): pingall_verify={'OK' if has_pingall else 'TIDAK ADA'}, "
        f'log per-skenario={total_ping} file valid ({ping_detail})'
    )
    if invalid_pings:
        print(f"[WARN] Ditemukan file arsip ping tidak valid: {', '.join(invalid_pings)}", file=sys.stderr)


if __name__ == '__main__':
    main()
