#!/usr/bin/env bash
# ==============================================================================
# Setup Otomatis Lingkungan VM Ubuntu (20.04 / 22.04 / 24.04 LTS)
# Tugas Besar SDN — Kelompok 2 (23-GAB-02) | Topologi Leaf-Spine 4x3 + POX (OpenFlow 1.0)
#
# Fitur:
# 1. Instalasi Mininet, Open vSwitch, iperf3, Wireshark (GUI) & tshark (CLI)
# 2. Instalasi POX Controller (noxrepo/pox, branch Python 3 halosaur/gar) di
#    lingkungan Python 3.9 terisolasi (/opt/pox-venv) agar bebas error kompatibilitas
#    Python 3.12 pada Ubuntu 24.04 LTS, lengkap dengan wrapper global /usr/local/bin/pox
# 3. Smoke-test seluruh komponen termasuk modul POX (discovery, spanning_tree, l2_learning) & Wireshark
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
echo -e "${BLUE} [Tahap 1] Setup VM Ubuntu — Kelompok 2 (23-GAB-02) | POX + Leaf-Spine 4x3 ${NC}"
echo -e "${BLUE}======================================================================${NC}"

# ------------------------------------------------------------------------------
# 1. Instalasi Paket Sistem (Mininet, Open vSwitch, iperf3, Wireshark & tshark)
# ------------------------------------------------------------------------------
echo -e "\n${YELLOW}[1/4] Memperbarui indeks apt & menginstal paket jaringan inti...${NC}"
sudo apt-get update -y

# Preseed tshark/wireshark agar tidak muncul dialog interaktif di tengah instalasi
echo "wireshark-common wireshark-common/install-setuid boolean true" | sudo debconf-set-selections

sudo DEBIAN_FRONTEND=noninteractive apt-get install -y \
    mininet \
    openvswitch-switch \
    iperf3 \
    python3-matplotlib \
    wireshark \
    tshark \
    iputils-ping \
    net-tools \
    iproute2 \
    curl \
    git \
    ca-certificates

TARGET_USER="${SUDO_USER:-${USER}}"
if [ -n "${TARGET_USER}" ] && [ "${TARGET_USER}" != "root" ]; then
    sudo usermod -aG wireshark "${TARGET_USER}" 2>/dev/null || true
fi

echo -e "${YELLOW}      Mengaktifkan service openvswitch-switch...${NC}"
sudo systemctl enable --now openvswitch-switch

# ------------------------------------------------------------------------------
# 2. Instalasi POX Controller (/opt/pox) dengan Python 3.9 Terisolasi (/opt/pox-venv)
# ------------------------------------------------------------------------------
echo -e "\n${YELLOW}[2/4] Menyiapkan POX Controller (/opt/pox) & Python 3.9 terisolasi (/opt/pox-venv)...${NC}"

if ! command -v uv >/dev/null 2>&1 && [ ! -x "${HOME}/.local/bin/uv" ] && [ ! -x "${HOME}/.cargo/bin/uv" ]; then
    echo "      Mengunduh manajer Python ringan (uv)..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
fi

UV_BIN="$(command -v uv || echo "${HOME}/.local/bin/uv")"
if [ ! -x "${UV_BIN}" ] && [ -x "${HOME}/.cargo/bin/uv" ]; then
    UV_BIN="${HOME}/.cargo/bin/uv"
fi

sudo mkdir -p /opt/uv-python
sudo env UV_PYTHON_INSTALL_DIR=/opt/uv-python "${UV_BIN}" python install 3.9

if [ ! -x "/opt/pox-venv/bin/python" ]; then
    sudo env UV_PYTHON_INSTALL_DIR=/opt/uv-python "${UV_BIN}" venv --python 3.9 /opt/pox-venv
fi

echo "      Mengkloning / memperbarui repositori noxrepo/pox ke /opt/pox..."
if [ ! -d "/opt/pox/.git" ]; then
    sudo git clone https://github.com/noxrepo/pox.git /opt/pox
else
    sudo git -C /opt/pox fetch --all --prune
fi

if sudo git -C /opt/pox rev-parse --verify origin/halosaur >/dev/null 2>&1; then
    sudo git -C /opt/pox checkout -B halosaur origin/halosaur
elif sudo git -C /opt/pox rev-parse --verify origin/gar >/dev/null 2>&1; then
    sudo git -C /opt/pox checkout -B gar origin/gar
fi

sudo chmod -R a+rX /opt/uv-python /opt/pox-venv /opt/pox

sudo tee /usr/local/bin/pox >/dev/null <<'WRAPPER'
#!/usr/bin/env bash
exec /opt/pox-venv/bin/python /opt/pox/pox.py "$@"
WRAPPER
sudo chmod +x /usr/local/bin/pox

# ------------------------------------------------------------------------------
# 3. Smoke-Test Seluruh Komponen & Modul POX STP OpenFlow 1.0
# ------------------------------------------------------------------------------
echo -e "\n${YELLOW}[3/4] Menjalankan verifikasi (smoke-test) komponen SDN...${NC}"

MN_VER="$(mn --version 2>&1 | head -n 1 | tr -d '\r')"
OVS_VER="$(ovs-vsctl --version 2>&1 | head -n 1 | tr -d '\r')"
PY_POX_VER="$(/opt/pox-venv/bin/python --version 2>&1 | tr -d '\r')"
POX_BRANCH="$(git -C /opt/pox rev-parse --abbrev-ref HEAD 2>&1 | tr -d '\r')"
POX_COMMIT="$(git -C /opt/pox rev-parse --short HEAD 2>&1 | tr -d '\r')"
IPERF_VER="$(iperf3 --version 2>&1 | head -n 1 | tr -d '\r')"
MPL_VER="$(python3 -c 'import matplotlib; print(matplotlib.__version__)' 2>&1 | head -n 1 | tr -d '\r')"
WIRESHARK_VER="$(wireshark --version 2>&1 | head -n 1 | tr -d '\r')"
TSHARK_VER="$(tshark --version 2>&1 | head -n 1 | tr -d '\r')"
PING_VER="$(ping -V 2>&1 | head -n 1 | tr -d '\r')"

/opt/pox-venv/bin/python -c "
import sys
sys.path.insert(0, '/opt/pox')
import pox.openflow.discovery
import pox.openflow.spanning_tree
import pox.forwarding.l2_learning
print('      [PASS] Modul POX (discovery, spanning_tree, l2_learning) berhasil dimuat.')
"

echo "      [PASS] Mininet        : ${MN_VER}"
echo "      [PASS] Open vSwitch   : ${OVS_VER}"
echo "      [PASS] POX Controller : branch ${POX_BRANCH} (${POX_COMMIT}), ${PY_POX_VER}"
echo "      [PASS] iperf3         : ${IPERF_VER}"
echo "      [PASS] matplotlib     : python3-matplotlib ${MPL_VER}"
echo "      [PASS] Wireshark      : ${WIRESHARK_VER}"
echo "      [PASS] tshark         : ${TSHARK_VER}"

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
# Spesifikasi Nyata Lingkungan VM Pengujian (Otomatis Terekam)
# Waktu Pengambilan : $(date -Iseconds)

## A. Output Mentah Versi Perangkat Lunak
- OS             : ${OS_PRETTY} (${ARCH_VER})
- Kernel         : ${KERNEL_VER}
- Hypervisor     : ${VIRT_TYPE} (${VCPU_CNT} vCPU, ${RAM_TOTAL} RAM)
- Mininet        : ${MN_VER}
- Open vSwitch   : ${OVS_VER}
- POX Controller : branch ${POX_BRANCH} @ ${POX_COMMIT} (${PY_POX_VER}, OpenFlow 1.0 port 6633)
- Modul POX      : openflow.discovery, openflow.spanning_tree (--no-flood --hold-down), forwarding.l2_learning
- ping           : ${PING_VER}
- iperf3         : ${IPERF_VER}
- Wireshark      : ${WIRESHARK_VER}
- tshark         : ${TSHARK_VER}

## B. Draf Siap Salin untuk TABEL II (report/tabel-2-lingkungan.md)
| Komponen | Spesifikasi |
| :--- | :--- |
| Sistem operasi / VM | ${OS_PRETTY} (${KERNEL_VER}, ${ARCH_VER}) pada ${VIRT_TYPE} (${VCPU_CNT} vCPU, RAM ${RAM_TOTAL}) |
| Mininet | Mininet ${MN_VER} |
| Open vSwitch | ${OVS_VER} (Protokol OpenFlow 1.0) |
| Controller | POX SDN Controller (branch \`${POX_BRANCH}\` @ \`${POX_COMMIT}\`, ${PY_POX_VER}, TCP port \`6633\`) — modul \`openflow.discovery\`, \`openflow.spanning_tree\` (\`--no-flood --hold-down\`), dan \`forwarding.l2_learning\` |
| Alat ukur | \`ping\` (${PING_VER}), \`${IPERF_VER}\`, \`${WIRESHARK_VER}\` (GUI) & \`${TSHARK_VER}\` (CLI) |
EOF

chmod 644 "${ENV_OUT_FILE}"
if [ -n "${SUDO_USER:-}" ] && [ "${SUDO_USER}" != "root" ]; then
    chown -R "${SUDO_USER}:${SUDO_USER}" "$(dirname "${ENV_OUT_FILE}")"
fi

echo -e "${GREEN}======================================================================${NC}"
echo -e "${GREEN} [OK] Seluruh komponen Mininet, OVS, POX (OpenFlow 1.0 STP), iperf3,  ${NC}"
echo -e "${GREEN}      Wireshark (GUI), dan tshark siap digunakan!                     ${NC}"
echo -e "${GREEN}======================================================================${NC}"
echo -e "Catatan Wireshark GUI: langsung jalankan dengan:"
echo -e "  ${YELLOW}sudo wireshark &${NC} (atau buka file hasil capture: ${YELLOW}sudo wireshark results/raw/openflow_capture.pcap &${NC})."
echo -e "Contoh menjalankan POX STP untuk Tahap 2:"
echo -e "  ${YELLOW}sudo pox log.level --INFO openflow.discovery --eat-early-packets openflow.spanning_tree --no-flood --hold-down forwarding.l2_learning${NC}"
echo -e "File data Tabel II tersimpan di: ${BLUE}${ENV_OUT_FILE}${NC}"
echo -e "Salin isi file tersebut ke chat atau jalankan git add/commit/push dari VM"
echo -e "agar Tabel II terkunci dan kita lanjut ke Tahap 2 (custom_topo.py)."
