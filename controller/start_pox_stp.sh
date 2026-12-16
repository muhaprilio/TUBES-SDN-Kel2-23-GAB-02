#!/usr/bin/env bash
# ==============================================================================
# Launcher POX SDN Controller (OpenFlow 1.0 + Anti-Loop STP + Auto-Flush Failover)
# Kelompok 2 (23-GAB-02) — Topologi Leaf-Spine 4x3 (s1..s7)
# Jalankan di Terminal 1 sebelum menjalankan topology/custom_topo.py di Terminal 2
# ==============================================================================

set -euo pipefail

GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"

if ! command -v pox >/dev/null 2>&1; then
    echo -e "${RED}[ERROR] Perintah 'pox' tidak ditemukan di /usr/local/bin/pox.${NC}"
    echo -e "Jalankan Tahap 1 terlebih dahulu: ${YELLOW}bash scripts/setup_vm_ubuntu.sh${NC}"
    exit 1
fi

if command -v ss >/dev/null 2>&1; then
    if ss -tln 2>/dev/null | grep -q ":6633 "; then
        echo -e "${YELLOW}[PERINGATAN] Port 6633 terlihat sudah digunakan proses lain.${NC}"
        echo -e "Jika POX gagal start, hentikan proses lama dengan: ${YELLOW}sudo pkill -f pox.py${NC}"
    fi
fi

echo -e "${BLUE}======================================================================${NC}"
echo -e "${BLUE} [Terminal 1] POX SDN Controller — OpenFlow 1.0 (Port 6633) + STP     ${NC}"
echo -e "${BLUE}======================================================================${NC}"
echo -e " Modul aktif : ${GREEN}openflow.discovery --eat-early-packets${NC}"
echo -e "               ${GREEN}openflow.spanning_tree --no-flood --hold-down${NC}"
echo -e "               ${GREEN}forwarding.l2_learning${NC}"
echo -e "               ${GREEN}pox_leafspine_stp${NC} (auto-flush failover Skenario 3)"
echo -e " Biarkan terminal ini tetap terbuka selama simulasi Mininet berjalan."
echo -e " Tekan ${YELLOW}Ctrl+C${NC} untuk menghentikan controller setelah selesai."
echo -e "${BLUE}======================================================================${NC}\n"

export PYTHONPATH="${REPO_ROOT}/controller:${PYTHONPATH:-}"

exec pox \
    log.level --INFO \
    openflow.discovery --eat-early-packets \
    openflow.spanning_tree --no-flood --hold-down \
    forwarding.l2_learning \
    pox_leafspine_stp
