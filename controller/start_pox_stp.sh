#!/usr/bin/env bash
# ==============================================================================
# Launcher POX Controller (OpenFlow 1.0, TCP Port 6633) + Anti-Loop STP
# Tugas Besar SDN — Kelompok 2 (23-GAB-02) | Leaf-Spine 4 Spine x 3 Leaf
#
# Modul POX yang diaktifkan:
# - log.level --INFO          : Output log bersih (tanpa spam LLDP debug)
# - openflow.of_01 --port=6633: Listener OpenFlow 1.0 pada TCP port 6633
# - openflow.discovery        : Deteksi link antar-switch via LLDP
# - openflow.spanning_tree    : Memutus loop Layer-2 (--no-flood --hold-down)
# - forwarding.l2_learning    : Instalasi flow rule L2 (match dl_dst -> output)
# ==============================================================================

set -euo pipefail

BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${BLUE}======================================================================${NC}"
echo -e "${BLUE} [Terminal 1] POX SDN Controller — OpenFlow 1.0 (TCP Port 6633)       ${NC}"
echo -e "${BLUE} Modul: discovery + spanning_tree (--no-flood --hold-down) + l2_learning ${NC}"
echo -e "${BLUE}======================================================================${NC}"

POX_CMD=""
if command -v pox >/dev/null 2>&1; then
    POX_CMD="pox"
elif [ -x "/opt/pox-venv/bin/python" ] && [ -f "/opt/pox/pox.py" ]; then
    POX_CMD="/opt/pox-venv/bin/python /opt/pox/pox.py"
elif [ -f "/opt/pox/pox.py" ]; then
    POX_CMD="python3 /opt/pox/pox.py"
else
    echo -e "${RED}[ERROR] POX Controller belum terpasang (/usr/local/bin/pox atau /opt/pox).${NC}"
    echo -e "${YELLOW}Jalankan Tahap 1 terlebih dahulu: bash scripts/setup_vm_ubuntu.sh${NC}"
    exit 1
fi

echo -e "${YELLOW}Controller aktif. Biarkan terminal ini terbuka selama simulasi berjalan.${NC}"
echo -e "${YELLOW}Lanjut ke Terminal 2 dan jalankan: sudo python3 topology/custom_topo.py${NC}\n"

# shellcheck disable=SC2086
exec ${POX_CMD} log.level --INFO \
    openflow.of_01 --port=6633 \
    openflow.discovery \
    openflow.spanning_tree --no-flood --hold-down \
    forwarding.l2_learning
