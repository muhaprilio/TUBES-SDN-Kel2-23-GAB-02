#!/usr/bin/env bash
# ==============================================================================
# Skrip Pengambilan Bukti Tahap 2 (Packet Capture OpenFlow 1.0 & Dump Flow Table)
# Kelompok 2 (23-GAB-02) — Jalankan di Terminal 3 saat Mininet + POX sedang aktif
#
# Pemakaian:
#   sudo bash scripts/capture_stage2_evidence.sh pcap   -> Rekam tshark tcp port 6633
#   sudo bash scripts/capture_stage2_evidence.sh flows  -> Simpan flow table s1..s7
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
PCAP_FILE="${RAW_DIR}/openflow_capture.pcap"
FLOW_FILE="${RAW_DIR}/flow_table.txt"

mkdir -p "${RAW_DIR}"

usage() {
    echo "Pemakaian:"
    echo "  sudo bash scripts/capture_stage2_evidence.sh pcap   # Rekam OpenFlow 1.0 (port 6633) selama 25 detik"
    echo "  sudo bash scripts/capture_stage2_evidence.sh flows  # Simpan & tampilkan dump-flows untuk screenshot"
}

MODE="${1:-}"
if [ -z "${MODE}" ]; then
    usage
    exit 1
fi

case "${MODE}" in
    pcap)
        echo -e "${BLUE}======================================================================${NC}"
        echo -e "${BLUE} [Tahap 2 - Capture] Merekam Southbound OpenFlow 1.0 (tcp port 6633)  ${NC}"
        echo -e "${BLUE}======================================================================${NC}"
        echo -e "${YELLOW}>>> LANGKAH ANDA: Begitu muncul 'Capturing on lo', segera ketik${NC}"
        echo -e "${YELLOW}>>> 'pingall' di Terminal 2 (Mininet) dalam 25 detik ke depan!${NC}\n"

        sudo tshark -i lo -f "tcp port 6633" -a duration:25 -w "${PCAP_FILE}"
        sudo chmod 644 "${PCAP_FILE}"
        TARGET_USER="${SUDO_USER:-${USER}}"
        if [ -n "${TARGET_USER}" ] && [ "${TARGET_USER}" != "root" ]; then
            sudo chown "${TARGET_USER}:${TARGET_USER}" "${RAW_DIR}" "${PCAP_FILE}"
        fi

        echo -e "\n${GREEN}[OK] Packet capture tersimpan di: ${PCAP_FILE}${NC}"
        echo -e "${BLUE}--- Ringkasan Paket OpenFlow 1.0 (20 paket pertama) ---${NC}"
        sudo tshark -r "${PCAP_FILE}" -Y "openflow_v1" 2>/dev/null | head -n 20 || true
        TOTAL_PKT="$(sudo tshark -r "${PCAP_FILE}" 2>/dev/null | wc -l | tr -d ' ')"
        echo -e "${GREEN}Total paket terekam pada port 6633: ${TOTAL_PKT} paket.${NC}"
        ;;

    flows)
        if ! sudo ovs-vsctl br-exists s5 2>/dev/null; then
            echo -e "${RED}[ERROR] Bridge OVS 's5' belum ditemukan. Pastikan custom_topo.py sedang berjalan di Terminal 2.${NC}"
            exit 1
        fi

        {
            echo "# Bukti Flow Table & Status Open vSwitch — Kelompok 2 (23-GAB-02)"
            echo "# Waktu Pengambilan : $(date -Iseconds)"
            echo "# Protokol          : OpenFlow 1.0 (POX Controller port 6633)"
            echo ""
            echo "======================================================================"
            echo "1. OVS BRIDGE & CONTROLLER STATUS (ovs-vsctl show)"
            echo "======================================================================"
            sudo ovs-vsctl show
            echo ""
            for sw in s1 s2 s3 s4 s5 s6 s7; do
                echo "======================================================================"
                echo "SWITCH ${sw} — PORT STATUS (ovs-ofctl -O OpenFlow10 show ${sw})"
                echo "======================================================================"
                sudo ovs-ofctl -O OpenFlow10 show "${sw}"
                echo ""
                echo "SWITCH ${sw} — FLOW TABLE (ovs-ofctl -O OpenFlow10 dump-flows ${sw})"
                echo "----------------------------------------------------------------------"
                sudo ovs-ofctl -O OpenFlow10 dump-flows "${sw}"
                echo ""
            done
        } > "${FLOW_FILE}"
        sudo chmod 644 "${FLOW_FILE}"
        TARGET_USER="${SUDO_USER:-${USER}}"
        if [ -n "${TARGET_USER}" ] && [ "${TARGET_USER}" != "root" ]; then
            sudo chown "${TARGET_USER}:${TARGET_USER}" "${RAW_DIR}" "${FLOW_FILE}"
        fi

        echo -e "${GREEN}[OK] Seluruh status port & flow table s1..s7 tersimpan di: ${FLOW_FILE}${NC}\n"
        echo -e "${BLUE}======================================================================${NC}"
        echo -e "${BLUE} RINGKASAN UNTUK SCREENSHOT WAJIB (diagrams/dump_flows.png)          ${NC}"
        echo -e "${BLUE}======================================================================${NC}"
        echo -e "${YELLOW}$ sudo ovs-ofctl -O OpenFlow10 dump-flows s5   # Leaf-1 (h1, h2)${NC}"
        sudo ovs-ofctl -O OpenFlow10 dump-flows s5
        echo ""
        echo -e "${YELLOW}$ sudo ovs-ofctl -O OpenFlow10 dump-flows s1   # Spine-1 (Root Bridge STP)${NC}"
        sudo ovs-ofctl -O OpenFlow10 dump-flows s1
        echo -e "${BLUE}======================================================================${NC}"
        echo -e "${GREEN}Silakan screenshot bagian di atas (s5 & s1) -> simpan ke diagrams/dump_flows.png${NC}"
        ;;

    *)
        usage
        exit 1
        ;;
esac
