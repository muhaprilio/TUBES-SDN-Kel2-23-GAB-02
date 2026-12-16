#!/usr/bin/env bash
# ==============================================================================
# Pembersihan OVS HTB QoS Queue & OpenFlow 1.0 Enqueue Rules
# Kelompok 2 (23-GAB-02) — Mengembalikan jaringan ke kondisi Tanpa QoS
# ==============================================================================

set -euo pipefail

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo -e "${YELLOW}[1/2] Menghapus aturan flow enqueue (priority=50000) di s5, s1, s7...${NC}"
for sw in s5 s1 s7; do
    if sudo ovs-vsctl br-exists "${sw}" 2>/dev/null; then
        sudo ovs-ofctl -O OpenFlow10 del-flows "${sw}" "ip,nw_src=10.0.0.1,nw_dst=10.0.0.5" 2>/dev/null || true
        sudo ovs-ofctl -O OpenFlow10 del-flows "${sw}" "ip,nw_src=10.0.0.5,nw_dst=10.0.0.1" 2>/dev/null || true
        sudo ovs-ofctl -O OpenFlow10 del-flows "${sw}" "ip,nw_src=10.0.0.2,nw_dst=10.0.0.6" 2>/dev/null || true
        sudo ovs-ofctl -O OpenFlow10 del-flows "${sw}" "ip,nw_src=10.0.0.6,nw_dst=10.0.0.2" 2>/dev/null || true
    fi
done

echo -e "${YELLOW}[2/2] Melepas QoS dari port & menghancurkan record QoS/Queue OVS...${NC}"
for port in s5-eth1 s1-eth3 s7-eth1 s1-eth1; do
    sudo ovs-vsctl clear port "${port}" qos 2>/dev/null || true
done
sudo ovs-vsctl -- --all destroy qos -- --all destroy queue 2>/dev/null || true

echo -e "${GREEN}[OK] Aturan OVS HTB QoS telah dibersihkan.${NC}"
echo -e "Catatan: Untuk mengembalikan parameter netem TCLink Mininet secara murni"
echo -e "         sebelum Skenario 3, restart Mininet di Terminal 2 (exit -> sudo python3 topology/custom_topo.py)."
