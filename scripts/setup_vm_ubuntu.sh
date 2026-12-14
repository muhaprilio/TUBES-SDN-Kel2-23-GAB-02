#!/usr/bin/env bash
# ==============================================================================
# Setup Otomatis Lingkungan VM Ubuntu (20.04 / 22.04 / 24.04 LTS)
# Tugas Besar SDN — Kelompok 2 (23-GAB-02) | Topologi Opsi 4: Leaf-Spine 5x3
#
# Fitur:
# 1. Instalasi Mininet, Open vSwitch, iperf3, tshark (non-interaktif)
# 2. Instalasi Ryu Controller v4.34 di lingkungan Python 3.9 terisolasi
#    (/opt/ryu-venv) agar bebas error eventlet/setuptools/tinyrpc di Ubuntu 22.04/24.04
# 3. Smoke-test seluruh komponen termasuk modul ryu.app.simple_switch_stp_13
# 4. Ekspor otomatis spesifikasi nyata VM ke results/raw/vm_env_info.txt (untuk Tabel II)
# ==============================================================================

set -euo pipefail

GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
ENV_OUT_FILE="${REPO_ROOT}/results/raw/vm_env_info.txt"

echo -e "${BLUE}======================================================================${NC}"
echo -e "${BLUE} [Tahap 1] Setup VM Ubuntu — Tugas Besar SDN Kelompok 2 (23-GAB-02)   ${NC}"
echo -e "${BLUE}======================================================================${NC}"

# ------------------------------------------------------------------------------
# 1. Instalasi Paket Sistem (Mininet, Open vSwitch, iperf3, tshark)
# ------------------------------------------------------------------------------
echo -e "\n${YELLOW}[1/4] Memperbarui indeks apt & menginstal paket jaringan inti...${NC}"
sudo apt-get update -y

# Preseed tshark/wireshark agar tidak muncul dialog interaktif di tengah instalasi
echo "wireshark-common wireshark-common/install-setuid boolean true" | sudo debconf-set-selections

sudo DEBIAN_FRONTEND=noninteractive apt-get install -y \
    mininet \
    openvswitch-switch \
    iperf3 \
    tshark \
    iputils-ping \
    net-tools \
    iproute2 \
    curl \
    git \
    ca-certificates

echo -e "${YELLOW}      Mengaktifkan service openvswitch-switch...${NC}"
sudo systemctl enable --now openvswitch-switch

# ------------------------------------------------------------------------------
# 2. Instalasi Ryu Controller v4.34 pada Python 3.9 Terisolasi (/opt/ryu-venv)
# ------------------------------------------------------------------------------
echo -e "\n${YELLOW}[2/4] Menyiapkan lingkungan Python 3.9 terisolasi untuk Ryu Controller...${NC}"

if ! command -v uv >/dev/null 2>&1 && [ ! -x "${HOME}/.local/bin/uv" ]; then
    echo "      Mengunduh manajer Python ringan (uv)..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
fi

UV_BIN="$(command -v uv || echo "${HOME}/.local/bin/uv")"
if [ ! -x "${UV_BIN}" ] && [ -x "${HOME}/.cargo/bin/uv" ]; then
    UV_BIN="${HOME}/.cargo/bin/uv"
fi

sudo mkdir -p /opt/uv-python
sudo env UV_PYTHON_INSTALL_DIR=/opt/uv-python "${UV_BIN}" python install 3.9

if [ ! -x "/opt/ryu-venv/bin/python" ]; then
    sudo env UV_PYTHON_INSTALL_DIR=/opt/uv-python "${UV_BIN}" venv --python 3.9 --seed /opt/ryu-venv
fi

echo "      Menginstal paket kompatibilitas terkunci untuk Ryu 4.34..."
sudo /opt/ryu-venv/bin/pip install --upgrade \
    "pip<24.1" \
    "setuptools==57.5.0" \
    "wheel==0.37.1"

sudo /opt/ryu-venv/bin/pip install --no-build-isolation \
    "six==1.16.0" \
    "greenlet>=1.1.0,<2.0.0" \
    "dnspython==1.16.0" \
    "eventlet==0.30.2" \
    "msgpack==1.0.5" \
    "netaddr==0.8.0" \
    "oslo.config==8.8.0" \
    "ovs==2.17.9" \
    "routes==2.5.1" \
    "tinyrpc==1.0.4" \
    "webob==1.8.7" \
    "ryu==4.34"

sudo chmod -R a+rX /opt/uv-python /opt/ryu-venv
sudo ln -sf /opt/ryu-venv/bin/ryu-manager /usr/local/bin/ryu-manager
sudo ln -sf /opt/ryu-venv/bin/ryu /usr/local/bin/ryu

# ------------------------------------------------------------------------------
# 3. Smoke-Test Seluruh Komponen & Modul STP OpenFlow 1.3
# ------------------------------------------------------------------------------
echo -e "\n${YELLOW}[3/4] Menjalankan verifikasi (smoke-test) komponen SDN...${NC}"

MN_VER="$(mn --version 2>&1 | head -n 1 | tr -d '\r')"
OVS_VER="$(ovs-vsctl --version 2>&1 | head -n 1 | tr -d '\r')"
RYU_VER="$(ryu-manager --version 2>&1 | head -n 1 | tr -d '\r')"
PY_RYU_VER="$(/opt/ryu-venv/bin/python --version 2>&1 | tr -d '\r')"
IPERF_VER="$(iperf3 --version 2>&1 | head -n 1 | tr -d '\r')"
TSHARK_VER="$(tshark --version 2>&1 | head -n 1 | tr -d '\r')"
PING_VER="$(ping -V 2>&1 | head -n 1 | tr -d '\r')"

/opt/ryu-venv/bin/python -c "
import ryu.app.simple_switch_stp_13
import ryu.ofproto.ofproto_v1_3
print('      [PASS] Modul ryu.app.simple_switch_stp_13 & OpenFlow 1.3 berhasil dimuat.')
"

echo "      [PASS] Mininet      : ${MN_VER}"
echo "      [PASS] Open vSwitch : ${OVS_VER}"
echo "      [PASS] Ryu Manager  : ${RYU_VER} (${PY_RYU_VER})"
echo "      [PASS] iperf3       : ${IPERF_VER}"
echo "      [PASS] tshark       : ${TSHARK_VER}"

# ------------------------------------------------------------------------------
# 4. Ekspor Spesifikasi Nyata VM untuk Tabel II (results/raw/vm_env_info.txt)
# ------------------------------------------------------------------------------
echo -e "\n${YELLOW}[4/4] Menyimpan spesifikasi lingkungan pengujian untuk Tabel II...${NC}"

OS_PRETTY="$(. /etc/os-release && echo "${PRETTY_NAME}")"
KERNEL_VER="$(uname -sr)"
ARCH_VER="$(uname -m)"
VCPU_CNT="$(nproc)"
RAM_TOTAL="$(free -h | awk '/^Mem:/ {print $2}')"

VIRT_TYPE="Virtual Machine"
if command -v systemd-detect-virt >/dev/null 2>&1; then
    DETECTED_VIRT="$(systemd-detect-virt || true)"
    case "${DETECTED_VIRT}" in
        oracle) VIRT_TYPE="Oracle VirtualBox" ;;
        vmware) VIRT_TYPE="VMware Workstation / Player" ;;
        kvm|qemu) VIRT_TYPE="KVM / QEMU" ;;
        microsoft) VIRT_TYPE="Hyper-V / WSL2" ;;
        none) VIRT_TYPE="Native Linux Host" ;;
        *) VIRT_TYPE="VM (${DETECTED_VIRT})" ;;
    esac
fi

mkdir -p "$(dirname "${ENV_OUT_FILE}")"

cat <<EOF > "${ENV_OUT_FILE}"
# Spesifikasi Nyata Lingkungan VM Pengujian (Otomatis Terekan)
# Waktu Pengambilan : $(date -Iseconds)

## A. Output Mentah Versi Perangkat Lunak
- OS             : ${OS_PRETTY} (${ARCH_VER})
- Kernel         : ${KERNEL_VER}
- Hypervisor     : ${VIRT_TYPE} (${VCPU_CNT} vCPU, ${RAM_TOTAL} RAM)
- Mininet        : ${MN_VER}
- Open vSwitch   : ${OVS_VER}
- Ryu Controller : ${RYU_VER} (${PY_RYU_VER}, OpenFlow 1.3 + simple_switch_stp_13)
- ping           : ${PING_VER}
- iperf3         : ${IPERF_VER}
- tshark         : ${TSHARK_VER}

## B. Draf Siap Salin untuk TABEL II (report/tabel-2-lingkungan.md)
| Komponen | Spesifikasi |
| :--- | :--- |
| Sistem operasi / VM | ${OS_PRETTY} (${KERNEL_VER}, ${ARCH_VER}) pada ${VIRT_TYPE} (${VCPU_CNT} vCPU, RAM ${RAM_TOTAL}) |
| Mininet | Mininet ${MN_VER} |
| Open vSwitch | ${OVS_VER} (Protokol OpenFlow 1.3) |
| Controller | Ryu SDN Framework (${RYU_VER}, ${PY_RYU_VER}) — aplikasi \`ryu.app.simple_switch_stp_13\` |
| Alat ukur | \`ping\` (${PING_VER}), \`${IPERF_VER}\`, \`${TSHARK_VER}\` (Wireshark CLI) |
EOF

echo -e "${GREEN}======================================================================${NC}"
echo -e "${GREEN} [OK] Seluruh komponen Mininet, OVS, Ryu (OpenFlow 1.3 STP), iperf3,  ${NC}"
echo -e "${GREEN}      dan tshark siap digunakan!                                      ${NC}"
echo -e "${GREEN}======================================================================${NC}"
echo -e "File data Tabel II tersimpan di: ${BLUE}${ENV_OUT_FILE}${NC}"
echo -e "Salin isi file tersebut ke chat atau jalankan git add/commit/push dari VM"
echo -e "agar Tabel II terkunci dan kita lanjut ke Tahap 2 (custom_topo.py)."
