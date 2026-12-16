#!/usr/bin/env bash
# ==============================================================================
# Skrip Pengumpul Bukti Wajib Tahap 2 (Status OVS, OpenFlow Capture, Flow Table)
# Tugas Besar SDN — Kelompok 2 (23-GAB-02) | Leaf-Spine 4x3 + POX OpenFlow 1.0
#
# Pemakaian di Terminal 3 (saat POX di Terminal 1 & Mininet di Terminal 2 aktif):
#   bash scripts/capture_stage2_evidence.sh status       # Cek koneksi 7 switch ke POX
#   bash scripts/capture_stage2_evidence.sh pcap [detik] # Rekam OpenFlow port 6633
#   bash scripts/capture_stage2_evidence.sh flows        # Simpan & tampilkan dump-flows
# ==============================================================================

set -euo pipefail

BLUE='\033[0;34m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
RAW_DIR="${REPO_ROOT}/results/raw"
FLOW_OUT="${RAW_DIR}/flow_table.txt"
PCAP_OUT="${RAW_DIR}/openflow_capture.pcap"

mkdir -p "${RAW_DIR}"

usage() {
    echo "Pemakaian: bash scripts/capture_stage2_evidence.sh <status|pcap|flows> [durasi_detik]"
    echo "  status        : Cek status koneksi OVS s1..s7 ke POX (tcp:127.0.0.1:6633)"
    echo "  pcap [detik]  : Tangkap trafik OpenFlow 1.0 port 6633 ke results/raw/openflow_capture.pcap (default: 25 dtk)"
    echo "  flows         : Dump flow table s1..s7 ke results/raw/flow_table.txt & tampilkan s5 + s1 untuk screenshot"
}

check_switches_up() {
    if ! sudo ovs-vsctl list-br | grep -q '^s5$'; then
        echo -e "${RED}[ERROR] Bridge Mininet (s1..s7) belum aktif.${NC}"
        echo -e "${YELLOW}Pastikan Terminal 2 sudah menjalankan: sudo python3 topology/custom_topo.py${NC}"
        exit 1
    fi
}

cmd_status() {
    check_switches_up
    echo -e "${BLUE}=== Status Koneksi Open vSwitch (s1..s7) ke POX Controller ===${NC}"
    sudo ovs-vsctl show | grep -E "Bridge|Controller|is_connected|fail_mode"
}

cmd_pcap() {
    local duration="${1:-25}"
    check_switches_up
    echo -e "${BLUE}======================================================================${NC}"
    echo -e "${BLUE} [Terminal 3] Merekam Southbound OpenFlow 1.0 (TCP Port 6633)         ${NC}"
    echo -e "${BLUE} Durasi: ${duration} detik -> ${PCAP_OUT}${NC}"
    echo -e "${BLUE}======================================================================${NC}"
    echo -e "${YELLOW}SEGERA pindah ke Terminal 2 (mininet>) dan jalankan 'pingall' sekarang!${NC}\n"

    sudo tshark -i lo -f "tcp port 6633" -a "duration:${duration}" -w "${PCAP_OUT}"
    sudo chmod a+r "${PCAP_OUT}"

    local pkt_count
    pkt_count="$(tshark -r "${PCAP_OUT}" 2>/dev/null | wc -l | tr -d ' ')"
    echo -e "\n${GREEN}[OK] Capture selesai! Tersimpan ${pkt_count} paket di ${PCAP_OUT}${NC}"
    echo -e "${BLUE}--- Pratinjau 15 paket pertama ---${NC}"
    tshark -r "${PCAP_OUT}" 2>/dev/null | head -n 15 || true
}

cmd_flows() {
    check_switches_up
    echo -e "${BLUE}Mengambil snapshot OVS & OpenFlow 1.0 flow table seluruh 7 switch (s1..s7)...${NC}"

    {
        echo "# OpenFlow 1.0 Flow Table Snapshot — Leaf-Spine 4x3 (POX Controller)"
        echo "# Waktu Pengambilan: $(date -Iseconds)"
        echo ""
        echo "=== OVS-VSCTL SHOW ==="
        sudo ovs-vsctl show
        for sw in s1 s2 s3 s4 s5 s6 s7; do
            echo ""
            echo "=== DUMP-FLOWS ${sw} (OpenFlow10) ==="
            sudo ovs-ofctl -O OpenFlow10 dump-flows "${sw}"
        done
    } > "${FLOW_OUT}"

    echo -e "${GREEN}[OK] Seluruh flow table tersimpan ke: ${FLOW_OUT}${NC}\n"
    echo -e "${YELLOW}=== TAMPILAN SIAP SCREENSHOT (diagrams/dump_flows.png) ===${NC}"
    echo -e "${BLUE}$ sudo ovs-ofctl -O OpenFlow10 dump-flows s5   # Leaf-1 (h1, h2)${NC}"
    sudo ovs-ofctl -O OpenFlow10 dump-flows s5
    echo ""
    echo -e "${BLUE}$ sudo ovs-ofctl -O OpenFlow10 dump-flows s1   # Spine-1 (Root Bridge STP)${NC}"
    sudo ovs-ofctl -O OpenFlow10 dump-flows s1
}

SUBCMD="${1:-}"
case "${SUBCMD}" in
    status) cmd_status ;;
    pcap)   cmd_pcap "${2:-25}" ;;
    flows)  cmd_flows ;;
    *)
        usage
        exit 1
        ;;
esac
