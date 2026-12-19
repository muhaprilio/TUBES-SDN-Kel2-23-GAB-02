#!/usr/bin/env python3
"""Generator 3 grafik batang QoS (300 DPI) dari results/processed/rekap_qos.csv.

Menghasilkan:
  - results/processed/grafik_throughput.png
  - results/processed/grafik_packet_loss.png
  - results/processed/grafik_jitter.png

Pemakaian:
  python3 scripts/plot_qos.py
"""

import csv
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CSV_PATH = os.path.join(REPO_ROOT, 'results', 'processed', 'rekap_qos.csv')
OUT_DIR = os.path.join(REPO_ROOT, 'results', 'processed')

CHARTS = [
    ('throughput_mbps', 'Throughput TCP Rata-Rata per Skenario', 'Throughput (Mbps)', '#2563eb', 'grafik_throughput.png', '{:.2f}'),
    ('packet_loss_pct', 'Packet Loss UDP Rata-Rata per Skenario', 'Packet Loss (%)', '#dc2626', 'grafik_packet_loss.png', '{:.3f}'),
    ('jitter_ms', 'Jitter UDP Rata-Rata per Skenario', 'Jitter (ms)', '#d97706', 'grafik_jitter.png', '{:.3f}'),
]

SHORT_LABELS = {
    'baseline': 'Skenario 1\nBaseline',
    'bg_traffic': 'Skenario 2\nBackground Traffic',
    'link_failure': 'Skenario 3\nLink Failure',
}


def plot_metric(labels, values, title, ylabel, color, out_file, fmt):
    """Buat satu grafik batang resolusi 300 DPI dengan nilai di atas setiap batang."""
    fig, ax = plt.subplots(figsize=(7.5, 4.5), dpi=300)
    bars = ax.bar(labels, values, width=0.52, color=color, edgecolor='#1e293b', linewidth=1.0)
    ax.set_title(title, fontsize=12, fontweight='bold', pad=12)
    ax.set_ylabel(ylabel, fontsize=10, fontweight='bold')
    ax.grid(axis='y', linestyle='--', alpha=0.4)
    ax.set_axisbelow(True)

    max_val = max(values) if values else 1.0
    ax.set_ylim(0, max(max_val * 1.18, 0.1))

    for bar, val in zip(bars, values):
        ax.text(
            bar.get_x() + bar.get_width() / 2.0,
            bar.get_height() + (ax.get_ylim()[1] * 0.02),
            fmt.format(val),
            ha='center',
            va='bottom',
            fontsize=10,
            fontweight='bold',
        )

    plt.tight_layout()
    plt.savefig(out_file, dpi=300)
    plt.close(fig)


def main():
    if not os.path.isfile(CSV_PATH):
        print('[STOP] File results/processed/rekap_qos.csv belum ada. Jalankan scripts/parse_qos.py terlebih dahulu.', file=sys.stderr)
        sys.exit(1)

    with open(CSV_PATH, encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))

    if not rows:
        print('[STOP] rekap_qos.csv kosong.', file=sys.stderr)
        sys.exit(1)

    labels = [SHORT_LABELS.get(r['skenario_kode'], r['skenario']) for r in rows]
    for col, title, ylabel, color, fname, fmt in CHARTS:
        vals = [float(r[col]) for r in rows]
        out_path = os.path.join(OUT_DIR, fname)
        plot_metric(labels, vals, title, ylabel, color, out_path, fmt)
        print(f'[OK] Grafik 300 DPI tersimpan di: {os.path.relpath(out_path, REPO_ROOT)}')


if __name__ == '__main__':
    main()
