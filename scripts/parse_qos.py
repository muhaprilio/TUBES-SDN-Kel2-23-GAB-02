#!/usr/bin/env python3
"""Parser log mentah iperf3 (results/raw/) menjadi rekap_qos.csv & Tabel III.

Menghitung rata-rata dari minimal 3 pengulangan per skenario untuk 3 metrik QoS:
  - Throughput TCP (Mbps)
  - Packet Loss UDP (%)
  - Jitter UDP (ms)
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
UDP_STATS_RE = re.compile(r'(\d+(?:\.\d+)?)\s+ms\s+(\d+)/(\d+)\s+\((\d+(?:\.\d+)?)%\)')


def to_mbps(val_str, unit):
    """Konversi satuan bitrate iperf3 menjadi Mbps."""
    val = float(val_str)
    factors = {'bits': 1e-6, 'Kbits': 1e-3, 'Mbits': 1.0, 'Gbits': 1e3}
    return val * factors[unit]


def pick_summary_lines(text):
    """Ambil baris ringkasan receiver (atau baris data terakhir bila receiver tidak ada)."""
    lines = text.splitlines()
    recv = [ln for ln in lines if 'receiver' in ln and 'bits/sec' in ln]
    if recv:
        return recv[-1]
    data_lines = [ln for ln in lines if 'bits/sec' in ln]
    return data_lines[-1] if data_lines else ''


def parse_tcp_log(path):
    """Ekstrak nilai Throughput TCP (Mbps) dari satu file log iperf3 TCP."""
    with open(path, encoding='utf-8') as f:
        line = pick_summary_lines(f.read())
    m = BITRATE_RE.search(line)
    if not m:
        raise ValueError(f'Gagal membaca throughput TCP pada {path}')
    return to_mbps(m.group(1), m.group(2))


def parse_udp_log(path):
    """Ekstrak (jitter_ms, loss_pct) dari satu file log iperf3 UDP."""
    with open(path, encoding='utf-8') as f:
        text = f.read()
    line = pick_summary_lines(text)
    m = UDP_STATS_RE.search(line)
    if not m:
        matches = UDP_STATS_RE.findall(text)
        if not matches:
            raise ValueError(f'Gagal membaca jitter & packet loss UDP pada {path}')
        last = matches[-1]
        return float(last[0]), float(last[3])
    return float(m.group(1)), float(m.group(4))


def tiphon_jitter_grade(jitter_ms):
    """Klasifikasi Jitter menurut ETSI TS 101 329-5 (TIPHON)."""
    if jitter_ms == 0:
        return 'Sangat Bagus (0 ms)'
    if jitter_ms <= 75:
        return 'Bagus (≤ 75 ms)'
    if jitter_ms <= 125:
        return 'Sedang (≤ 125 ms)'
    if jitter_ms <= 225:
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


def discover_runs(scenario, mode):
    """Temukan file log terurut (run1..runN) dan pastikan minimal 3 file ada."""
    pattern = re.compile(rf'^{re.escape(scenario)}_iperf_{mode}_run(\d+)\.txt$')
    found = []
    if os.path.isdir(RAW_DIR):
        for fname in os.listdir(RAW_DIR):
            m = pattern.match(fname)
            if m:
                found.append((int(m.group(1)), os.path.join(RAW_DIR, fname)))
    found.sort(key=lambda item: item[0])
    if len(found) < 3:
        raise FileNotFoundError(
            f'Log {scenario} ({mode}) di results/raw/ baru ditemukan {len(found)} file; minimal 3 run wajib tersedia.'
        )
    return found


def summarize_ping_archives(raw_dir=RAW_DIR):
    """Periksa ketersediaan arsip log mentah ping secara non-blocking untuk audit Slide 5."""
    has_pingall = os.path.isfile(os.path.join(raw_dir, 'pingall_verify.txt'))
    per_scenario = {}
    total_ping = 0
    for sc_key, _ in SCENARIOS:
        pat = re.compile(rf'^{re.escape(sc_key)}_ping_run(\d+)\.txt$')
        cnt = 0
        if os.path.isdir(raw_dir):
            cnt = sum(1 for fn in os.listdir(raw_dir) if pat.match(fn))
        per_scenario[sc_key] = cnt
        total_ping += cnt
    return has_pingall, per_scenario, total_ping


def main():
    os.makedirs(PROCESSED_DIR, exist_ok=True)
    os.makedirs(os.path.dirname(REPORT_TABEL3), exist_ok=True)

    summary_rows = []
    audit_notes = []

    try:
        for sc_key, sc_label in SCENARIOS:
            tcp_runs = discover_runs(sc_key, 'tcp')
            udp_runs = discover_runs(sc_key, 'udp')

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
                'jumlah_run': min(len(tputs), len(losses)),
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

    has_pingall, ping_counts, total_ping = summarize_ping_archives(RAW_DIR)
    ping_detail = ', '.join(f'{k}={v} file' for k, v in ping_counts.items())
    md_lines.extend([
        '',
        '## Status Arsip Data Mentah `ping` (Pendukung Slide 5 — Non-Tabel III)',
        '',
        f"- `results/raw/pingall_verify.txt`: {'Tersedia' if has_pingall else 'Belum ditemukan'}",
        f'- Arsip `<skenario>_ping_run*.txt`: {total_ping} file ({ping_detail})',
    ])

    with open(REPORT_TABEL3, 'w', encoding='utf-8') as f:
        f.write('\n'.join(md_lines) + '\n')

    print(f'[OK] Rekap CSV tersimpan di: {os.path.relpath(csv_path, REPO_ROOT)}')
    print(f'[OK] Tabel III tersimpan di: {os.path.relpath(REPORT_TABEL3, REPO_ROOT)}')
    print(f"[INFO] Arsip ping (non-blocking): pingall_verify={'OK' if has_pingall else 'TIDAK ADA'}, log per-skenario={total_ping} file ({ping_detail})")


if __name__ == '__main__':
    main()
