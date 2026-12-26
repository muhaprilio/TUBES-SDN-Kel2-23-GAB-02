#!/usr/bin/env python3
"""Generator hingga 4 grafik batang QoS (300 DPI) dari results/processed/rekap_qos.csv.

Menghasilkan:
  - results/processed/grafik_delay.png       (otomatis bila data delay_ms tersedia)
  - results/processed/grafik_throughput.png
  - results/processed/grafik_packet_loss.png
  - results/processed/grafik_jitter.png

Pemakaian:
  python3 scripts/plot_qos.py
"""

import csv
import os
import re
import statistics
import sys

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
RAW_DIR = os.path.join(REPO_ROOT, 'results', 'raw')
CSV_PATH = os.path.join(REPO_ROOT, 'results', 'processed', 'rekap_qos.csv')
OUT_DIR = os.path.join(REPO_ROOT, 'results', 'processed')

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

DELAY_CHART = (
    'delay_ms',
    'Delay (One-Way) Rata-Rata per Skenario (±1 SD)',
    'Delay (ms)',
    '#059669',
    'grafik_delay.png',
    '{:.3f}',
)

CHARTS = [
    ('throughput_mbps', 'Throughput TCP Rata-Rata per Skenario (±1 SD)', 'Throughput (Mbps)', '#2563eb', 'grafik_throughput.png', '{:.2f}'),
    ('packet_loss_pct', 'Packet Loss UDP Rata-Rata per Skenario (±1 SD)', 'Packet Loss (%)', '#dc2626', 'grafik_packet_loss.png', '{:.3f}'),
    ('jitter_ms', 'Jitter UDP Rata-Rata per Skenario (±1 SD)', 'Jitter (ms)', '#d97706', 'grafik_jitter.png', '{:.3f}'),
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


def fmt_id(val, fmt):
    """Format angka dengan pemisah desimal koma ala Indonesia."""
    return fmt.format(val).replace('.', ',')


def _pick_receiver_line(text):
    lines = text.splitlines()
    recv = [ln for ln in lines if re.search(r'\breceiver\b', ln) and 'bits/sec' in ln]
    return recv[-1] if recv else None


def compute_raw_sds(scenario_codes):
    """Hitung simpangan baku sampel (ddof=1) per metrik langsung dari log mentah results/raw/."""
    all_cols = [DELAY_CHART[0]] + [col for col, *_ in CHARTS]
    sds = {col: [] for col in all_cols}
    factors = {'bits': 1e-6, 'Kbits': 1e-3, 'Mbits': 1.0, 'Gbits': 1e3}
    for code in scenario_codes:
        delay_vals, tcp_vals, loss_vals, jit_vals = [], [], [], []
        if os.path.isdir(RAW_DIR) and code:
            for fname in sorted(os.listdir(RAW_DIR)):
                if re.match(rf'^{re.escape(code)}_ping_run\d+\.txt$', fname):
                    with open(os.path.join(RAW_DIR, fname), encoding='utf-8') as f:
                        txt = f.read()
                    if '100% packet loss' not in txt:
                        m = RTT_RE.search(txt)
                        if m:
                            delay_vals.append(float(m.group(2)) / 2.0)
                elif re.match(rf'^{re.escape(code)}_iperf_tcp_run\d+\.txt$', fname):
                    with open(os.path.join(RAW_DIR, fname), encoding='utf-8') as f:
                        line = _pick_receiver_line(f.read())
                    if line:
                        m = BITRATE_RE.search(line)
                        if m:
                            tcp_vals.append(float(m.group(1)) * factors[m.group(2)])
                elif re.match(rf'^{re.escape(code)}_iperf_udp_run\d+\.txt$', fname):
                    with open(os.path.join(RAW_DIR, fname), encoding='utf-8') as f:
                        line = _pick_receiver_line(f.read())
                    if line:
                        m = UDP_STATS_RE.search(line)
                        if m and int(m.group(3)) > 0:
                            jit_vals.append(float(m.group(1)))
                            lost = max(int(m.group(2)), 0)
                            loss_vals.append((lost / int(m.group(3))) * 100.0)
        sds['delay_ms'].append(statistics.stdev(delay_vals) if len(delay_vals) >= 2 else 0.0)
        sds['throughput_mbps'].append(statistics.stdev(tcp_vals) if len(tcp_vals) >= 2 else 0.0)
        sds['packet_loss_pct'].append(statistics.stdev(loss_vals) if len(loss_vals) >= 2 else 0.0)
        sds['jitter_ms'].append(statistics.stdev(jit_vals) if len(jit_vals) >= 2 else 0.0)
    return sds


def has_delay_data(rows):
    """Periksa apakah seluruh baris pada rekap_qos.csv memiliki nilai delay_ms numerik valid."""
    if not rows or 'delay_ms' not in rows[0]:
        return False
    for row in rows:
        raw = (row.get('delay_ms') or '').strip()
        if not raw:
            return False
        try:
            val = float(raw)
        except ValueError:
            return False
        if val < 0:
            return False
    return True


def compute_ylim(values, sds=None):
    """Hitung batas sumbu-Y secara proporsional termasuk error bar ±1 SD."""
    if not values:
        return 0.0, 1.0
    if sds and len(sds) == len(values):
        max_val = max(v + s for v, s in zip(values, sds))
    else:
        max_val = max(values)
    if max_val <= 0.0:
        return 0.0, 1.0
    return 0.0, max_val * 1.24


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


def plot_metric(plt, labels, values, sds, title, ylabel, color, out_file, fmt):
    """Buat satu grafik batang resolusi 300 DPI dengan error bar ±1 SD & koma desimal ID."""
    from matplotlib.ticker import FuncFormatter

    fig, ax = plt.subplots(figsize=(7.5, 4.5), dpi=300)
    has_err = sds is not None and any(s > 0.0 for s in sds)
    bars = ax.bar(
        labels,
        values,
        width=0.52,
        color=color,
        edgecolor='#1e293b',
        linewidth=1.0,
        yerr=sds if has_err else None,
        capsize=5 if has_err else 0,
        error_kw={'ecolor': '#0f172a', 'elinewidth': 1.2, 'capthick': 1.2},
    )
    ax.set_title(title, fontsize=12, fontweight='bold', pad=12)
    ax.set_xlabel('Skenario Pengujian', fontsize=10, fontweight='bold', labelpad=8)
    ax.set_ylabel(ylabel, fontsize=10, fontweight='bold')
    ax.grid(axis='y', linestyle='--', alpha=0.4)
    ax.set_axisbelow(True)

    ylim_low, ylim_high = compute_ylim(values, sds)
    ax.set_ylim(ylim_low, ylim_high)

    def _tick_comma(x, _pos):
        if abs(x - round(x)) < 1e-9:
            return str(int(round(x)))
        return f'{x:.3f}'.rstrip('0').rstrip('.').replace('.', ',')

    ax.yaxis.set_major_formatter(FuncFormatter(_tick_comma))

    for idx, (bar, val) in enumerate(zip(bars, values)):
        err = sds[idx] if has_err else 0.0
        top_y = bar.get_height() + err + (ylim_high * 0.025)
        lbl_txt = f'{fmt_id(val, fmt)}'
        if has_err:
            lbl_txt += f'\n(±{fmt_id(err, fmt)})'
        ax.text(
            bar.get_x() + bar.get_width() / 2.0,
            top_y,
            lbl_txt,
            ha='center',
            va='bottom',
            fontsize=9.5 if has_err else 10,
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

    scenario_codes = [r.get('skenario_kode', '') for r in rows]
    labels = [SHORT_LABELS.get(code, r['skenario']) for code, r in zip(scenario_codes, rows)]
    raw_sds = compute_raw_sds(scenario_codes)

    charts_to_plot = list(CHARTS)
    if has_delay_data(rows):
        charts_to_plot.insert(0, DELAY_CHART)
    else:
        print(
            '[INFO] Melewati grafik_delay.png (data delay_ms belum tersedia di rekap_qos.csv; '
            'jalankan di VM: sudo python3 scripts/run_qos_tests.py --metric delay).'
        )

    for col, title, ylabel, color, fname, fmt in charts_to_plot:
        vals = [float(r[col]) for r in rows]
        sds = raw_sds.get(col)
        out_path = os.path.join(OUT_DIR, fname)
        plot_metric(plt, labels, vals, sds, title, ylabel, color, out_path, fmt)
        print(f'[OK] Grafik 300 DPI tersimpan di: {os.path.relpath(out_path, REPO_ROOT)}')


if __name__ == '__main__':
    main()
