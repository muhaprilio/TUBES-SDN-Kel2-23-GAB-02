#!/usr/bin/env bash
# ==============================================================================
# Launcher POX SDN Controller Bawaan (OpenFlow 1.0 + Anti-Loop STP)
# Kelompok 2 (23-GAB-02) — Topologi Leaf-Spine 4x3 (s1..s7)
# Jalankan di Terminal 1 sebelum menjalankan topology/custom_topo.py di Terminal 2
# ==============================================================================

set -euo pipefail

GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

if ! command -v pox >/dev/null 2>&1; then
    echo -e "${RED}[ERROR] Perintah 'pox' tidak ditemukan di /usr/local/bin/pox.${NC}"
    echo -e "Jalankan Tahap 1 terlebih dahulu: ${YELLOW}sudo bash scripts/setup_vm_ubuntu.sh${NC}"
    exit 1
fi

if command -v ss >/dev/null 2>&1; then
    if ss -tln 2>/dev/null | grep -q ":6633 "; then
        echo -e "${YELLOW}[PERINGATAN] Port 6633 terlihat sudah digunakan proses lain.${NC}"
        echo -e "Jika POX gagal start, hentikan proses lama dengan: ${YELLOW}sudo pkill -f pox.py${NC}"
    fi
fi

echo -e "${BLUE}======================================================================${NC}"
echo -e "${BLUE} [Terminal 1] POX SDN Controller Bawaan — OpenFlow 1.0 (Port 6633)    ${NC}"
echo -e "${BLUE}======================================================================${NC}"
echo -e " Modul aktif : ${GREEN}openflow.discovery --eat-early-packets${NC}"
echo -e "               ${GREEN}pox_stp_fix (fix urutan _delete_links POX halosaur)${NC}"
echo -e "               ${GREEN}openflow.spanning_tree --no-flood --hold-down${NC}"
echo -e "               ${GREEN}forwarding.l2_learning${NC}"
echo -e " Biarkan terminal ini tetap terbuka selama simulasi Mininet berjalan."
echo -e " Tekan ${YELLOW}Ctrl+C${NC} untuk menghentikan controller setelah selesai."
echo -e "${BLUE}======================================================================${NC}\n"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
POX_BIN="$(command -v pox)"

exec sudo env PYTHONPATH="${SCRIPT_DIR}${PYTHONPATH:+:${PYTHONPATH}}" "${POX_BIN}" \
    log.level --INFO \
    openflow.discovery --eat-early-packets \
    pox_stp_fix \
    openflow.spanning_tree --no-flood --hold-down \
    forwarding.l2_learning
