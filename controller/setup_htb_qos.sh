#!/usr/bin/env bash
# ==============================================================================
# Konfigurasi OVS HTB QoS Queue + OpenFlow 1.0 Enqueue (Skenario 2B)
# Kelompok 2 (23-GAB-02) — Leaf-Spine 4x3 + POX OpenFlow 1.0
#
# Jalur aktif STP (s1 Root Bridge):
#   h1/h2 (s5) -> s5-eth1 -> s1-eth1 (Spine-1) -> s1-eth3 -> s7-eth1 -> h5/h6 (s7)
# Pembagian Antrean HTB (Kapasitas Link 100 Mbps):
#   - Queue 0 (Default/Control): min 10 Mbps, max 100 Mbps
#   - Queue 1 (Prioritas h1<->h5): min 75 Mbps, max 100 Mbps
#   - Queue 2 (Background h2<->h6): min 10 Mbps, max 25 Mbps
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
HTB_LOG="${RAW_DIR}/htb_qos_status.txt"

mkdir -p "${RAW_DIR}"

for sw in s5 s1 s7; do
    if ! sudo ovs-vsctl br-exists "${sw}" 2>/dev/null; then
        echo -e "${RED}[ERROR] Bridge OVS '${sw}' belum aktif. Pastikan custom_topo.py berjalan di Terminal 2.${NC}"
        exit 1
    fi
done

echo -e "${BLUE}======================================================================${NC}"
echo -e "${BLUE} [Tahap 3 - Skenario 2B] Memasang OVS HTB QoS & OpenFlow 1.0 Enqueue  ${NC}"
echo -e "${BLUE}======================================================================${NC}"

TARGET_PORTS=(s5-eth1 s1-eth3 s7-eth1 s1-eth1)

echo -e "${YELLOW}[1/3] Membersihkan antrean QoS lama (jika ada) & memasang linux-htb...${NC}"
for port in "${TARGET_PORTS[@]}"; do
    sudo ovs-vsctl clear port "${port}" qos 2>/dev/null || true
done
sudo ovs-vsctl -- --all destroy qos -- --all destroy queue 2>/dev/null || true

for port in "${TARGET_PORTS[@]}"; do
    sudo ovs-vsctl -- set port "${port}" qos=@newqos \
        -- --id=@newqos create qos type=linux-htb other-config:max-rate=100000000 \
        queues:0=@q0 queues:1=@q1 queues:2=@q2 \
        -- --id=@q0 create queue other-config:min-rate=10000000 other-config:max-rate=100000000 \
        -- --id=@q1 create queue other-config:min-rate=75000000 other-config:max-rate=100000000 \
        -- --id=@q2 create queue other-config:min-rate=10000000 other-config:max-rate=25000000 >/dev/null
    echo "      [OK] HTB QoS aktif pada port ${port} (q1=75-100 Mbps, q2=10-25 Mbps)"
done

echo -e "${YELLOW}[2/3] Memasang flow rule OpenFlow 1.0 enqueue (priority=50000)...${NC}"
# Hapus dulu rule priority=50000 lama agar idempotent
for sw in s5 s1 s7; do
    sudo ovs-ofctl -O OpenFlow10 del-flows "${sw}" "ip,nw_src=10.0.0.1,nw_dst=10.0.0.5" 2>/dev/null || true
    sudo ovs-ofctl -O OpenFlow10 del-flows "${sw}" "ip,nw_src=10.0.0.5,nw_dst=10.0.0.1" 2>/dev/null || true
    sudo ovs-ofctl -O OpenFlow10 del-flows "${sw}" "ip,nw_src=10.0.0.2,nw_dst=10.0.0.6" 2>/dev/null || true
    sudo ovs-ofctl -O OpenFlow10 del-flows "${sw}" "ip,nw_src=10.0.0.6,nw_dst=10.0.0.2" 2>/dev/null || true
done

# Arah maju (h1->h5 prioritas q1, h2->h6 background q2): s5(eth1=port1) -> s1(eth3=port3) -> s7(eth6=port6)
sudo ovs-ofctl -O OpenFlow10 add-flow s5 "priority=50000,idle_timeout=0,hard_timeout=0,ip,nw_src=10.0.0.1,nw_dst=10.0.0.5,actions=enqueue:1:1"
sudo ovs-ofctl -O OpenFlow10 add-flow s5 "priority=50000,idle_timeout=0,hard_timeout=0,ip,nw_src=10.0.0.2,nw_dst=10.0.0.6,actions=enqueue:1:2"

sudo ovs-ofctl -O OpenFlow10 add-flow s1 "priority=50000,idle_timeout=0,hard_timeout=0,ip,nw_src=10.0.0.1,nw_dst=10.0.0.5,actions=enqueue:3:1"
sudo ovs-ofctl -O OpenFlow10 add-flow s1 "priority=50000,idle_timeout=0,hard_timeout=0,ip,nw_src=10.0.0.2,nw_dst=10.0.0.6,actions=enqueue:3:2"

# Arah balik (h5->h1 prioritas q1, h6->h2 background q2): s7(eth1=port1) -> s1(eth1=port1) -> s5(eth5/eth6)
sudo ovs-ofctl -O OpenFlow10 add-flow s7 "priority=50000,idle_timeout=0,hard_timeout=0,ip,nw_src=10.0.0.5,nw_dst=10.0.0.1,actions=enqueue:1:1"
sudo ovs-ofctl -O OpenFlow10 add-flow s7 "priority=50000,idle_timeout=0,hard_timeout=0,ip,nw_src=10.0.0.6,nw_dst=10.0.0.2,actions=enqueue:1:2"

sudo ovs-ofctl -O OpenFlow10 add-flow s1 "priority=50000,idle_timeout=0,hard_timeout=0,ip,nw_src=10.0.0.5,nw_dst=10.0.0.1,actions=enqueue:1:1"
sudo ovs-ofctl -O OpenFlow10 add-flow s1 "priority=50000,idle_timeout=0,hard_timeout=0,ip,nw_src=10.0.0.6,nw_dst=10.0.0.2,actions=enqueue:1:2"

echo -e "${YELLOW}[3/3] Menyimpan bukti konfigurasi ke results/raw/htb_qos_status.txt...${NC}"
{
    echo "# Bukti Konfigurasi OVS HTB QoS (Skenario 2B) — Kelompok 2 (23-GAB-02)"
    echo "# Waktu Pengambilan : $(date -Iseconds)"
    echo ""
    echo "=== OVS LIST QOS ==="
    sudo ovs-vsctl list qos
    echo ""
    echo "=== OVS LIST QUEUE ==="
    sudo ovs-vsctl list queue
    echo ""
    for sw in s5 s1 s7; do
        echo "=== FLOW TABLE ${sw} (OpenFlow 1.0) ==="
        sudo ovs-ofctl -O OpenFlow10 dump-flows "${sw}"
        echo ""
    done
} > "${HTB_LOG}"

echo -e "\n${GREEN}[OK] OVS HTB QoS Queue (Skenario 2B) aktif & tersimpan di: ${HTB_LOG}${NC}"
echo -e "${BLUE}--- Ringkasan Untuk Screenshot (diagrams/ovs_htb_qos.png) ---${NC}"
sudo ovs-vsctl list queue | grep -E "_uuid|other_config"
echo ""
sudo ovs-ofctl -O OpenFlow10 dump-flows s5 | grep "enqueue"
sudo ovs-ofctl -O OpenFlow10 dump-flows s1 | grep "enqueue"
echo -e "${BLUE}======================================================================${NC}"
echo -e "Saat selesai uji Skenario 2B, bersihkan dengan: ${YELLOW}bash controller/teardown_htb_qos.sh${NC}"
