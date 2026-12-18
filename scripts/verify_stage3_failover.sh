#!/usr/bin/env bash
# ==============================================================================
# Skrip Verifikasi Skenario 3 — Link Failure (link s5 s1 down) & STP Failover
# Kelompok 2 (23-GAB-02) — Jalankan di Terminal 3 sesaat setelah 'link s5 s1 down'
# Pemakaian: sudo bash scripts/verify_stage3_failover.sh
# ==============================================================================

set -euo pipefail

GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
RAW_DIR="${REPO_ROOT}/results/raw"
FAILOVER_LOG="${RAW_DIR}/stp_failover_verify.txt"

mkdir -p "${RAW_DIR}"

if ! sudo ovs-vsctl br-exists s5 2>/dev/null; then
    echo -e "${RED}[ERROR] Bridge OVS 's5' belum ditemukan. Pastikan custom_topo.py berjalan di Terminal 2.${NC}"
    exit 1
fi

{
    echo "# Bukti Verifikasi Failover STP Skenario 3 (link s5 s1 down)"
    echo "# Waktu Pengambilan : $(date -Iseconds)"
    echo ""
    for sw in s5 s1 s2 s7; do
        echo "======================================================================"
        echo "PORT STATUS ${sw} (ovs-ofctl -O OpenFlow10 show ${sw})"
        echo "======================================================================"
        sudo ovs-ofctl -O OpenFlow10 show "${sw}"
        echo ""
        echo "FLOW TABLE ${sw} (ovs-ofctl -O OpenFlow10 dump-flows ${sw})"
        echo "----------------------------------------------------------------------"
        sudo ovs-ofctl -O OpenFlow10 dump-flows "${sw}"
        echo ""
    done
} > "${FAILOVER_LOG}"
sudo chmod 644 "${FAILOVER_LOG}"
TARGET_USER="${SUDO_USER:-${USER}}"
if [ -n "${TARGET_USER}" ] && [ "${TARGET_USER}" != "root" ]; then
    sudo chown "${TARGET_USER}:${TARGET_USER}" "${RAW_DIR}" "${FAILOVER_LOG}"
fi

echo -e "${BLUE}======================================================================${NC}"
echo -e "${BLUE} [Tahap 3 - Verifikasi Skenario 3] Status Port & Failover Jalur Spine ${NC}"
echo -e "${BLUE}======================================================================${NC}"
echo -e "${YELLOW}--- Status Port s5 (Leaf-1): cek s5-eth1 LINK_DOWN ---${NC}"
sudo ovs-ofctl -O OpenFlow10 show s5 | grep -E "s5-eth|state:|config:" || true
echo ""
echo -e "${YELLOW}--- Flow Table s5 & s2 (jalur Spine cadangan setelah failover) ---${NC}"
sudo ovs-ofctl -O OpenFlow10 dump-flows s5
echo "---"
sudo ovs-ofctl -O OpenFlow10 dump-flows s2
echo -e "${BLUE}======================================================================${NC}"
echo -e "${GREEN}[OK] Log verifikasi Skenario 3 tersimpan di: ${FAILOVER_LOG}${NC}"
