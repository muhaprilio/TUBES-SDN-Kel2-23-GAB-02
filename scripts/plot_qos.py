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

REQUIRED_COLUMNS = {'skenario', 'throughput_mbps', 'packet_loss_pct', 'jitter_ms'}


def load_pyplot():
    """Muat matplotlib backend Agg dengan pesan error informatif bila belum terpasang."""
    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        return plt
    except ModuleNotFoundError:
        print(
            "[STOP] Paket Python 'matplotlib' belum terpasang di lingkungan ini.\n"
            '       Jalankan di VM Ubuntu: sudo apt-get install -y python3-matplotlib',
            file=sys.stderr,
        )
        sys.exit(1)


def compute_ylim(values):
    """Hitung batas sumbu-Y secara proporsional tanpa menekan nilai Jitter skala mikro."""
    max_val = max(values) if values else 0.0
    if max_val <= 0.0:
        return 0.0, 1.0
    return 0.0, max_val * 1.22


def validate_rows(rows):
    """Pastikan isi CSV tidak kosong dan memiliki seluruh kolom numerik QoS yang dibutuhkan."""
    if not rows:
        raise ValueError('rekap_qos.csv kosong.')
    present = set(rows[0].keys())
    missing = REQUIRED_COLUMNS - present
    if missing:
        raise ValueError(f"Kolom wajib tidak ditemukan pada rekap_qos.csv: {', '.join(sorted(missing))}")
    for idx, row in enumerate(rows, start=1):
        for col, _, _, _, _, _ in CHARTS:
            try:
                val = float(row[col])
            except (TypeError, ValueError) as exc:
                raise ValueError(f"Nilai tidak valid pada baris {idx} kolom '{col}': {row.get(col)!r}") from exc
            if val < 0:
                raise ValueError(f"Nilai negatif tidak valid pada baris {idx} kolom '{col}': {val}")


def plot_metric(plt, labels, values, title, ylabel, color, out_file, fmt):
    """Buat satu grafik batang resolusi 300 DPI dengan label sumbu Indonesia & nilai batang."""
    fig, ax = plt.subplots(figsize=(7.5, 4.5), dpi=300)
    bars = ax.bar(labels, values, width=0.52, color=color, edgecolor='#1e293b', linewidth=1.0)
    ax.set_title(title, fontsize=12, fontweight='bold', pad=12)
    ax.set_xlabel('Skenario Pengujian', fontsize=10, fontweight='bold', labelpad=8)
    ax.set_ylabel(ylabel, fontsize=10, fontweight='bold')
    ax.grid(axis='y', linestyle='--', alpha=0.4)
    ax.set_axisbelow(True)

    ylim_low, ylim_high = compute_ylim(values)
    ax.set_ylim(ylim_low, ylim_high)

    for bar, val in zip(bars, values):
        ax.text(
            bar.get_x() + bar.get_width() / 2.0,
            bar.get_height() + (ylim_high * 0.02),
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
        print(
            '[STOP] File results/processed/rekap_qos.csv belum ada. '
            'Jalankan scripts/parse_qos.py terlebih dahulu.',
            file=sys.stderr,
        )
        sys.exit(1)

    with open(CSV_PATH, encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))

    try:
        validate_rows(rows)
    except ValueError as exc:
        print(f'[STOP] {exc}', file=sys.stderr)
        sys.exit(1)

    plt = load_pyplot()
    os.makedirs(OUT_DIR, exist_ok=True)

    labels = [SHORT_LABELS.get(r.get('skenario_kode', ''), r['skenario']) for r in rows]
    for col, title, ylabel, color, fname, fmt in CHARTS:
        vals = [float(r[col]) for r in rows]
        out_path = os.path.join(OUT_DIR, fname)
        plot_metric(plt, labels, vals, title, ylabel, color, out_path, fmt)
        print(f'[OK] Grafik 300 DPI tersimpan di: {os.path.relpath(out_path, REPO_ROOT)}')


if __name__ == '__main__':
    main()
