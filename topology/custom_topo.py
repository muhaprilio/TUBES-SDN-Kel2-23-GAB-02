#!/usr/bin/env python3
"""Topologi Mininet Leaf-Spine 4 Spine x 3 Leaf (7 Switch, 12 Link, 6 Host).

Mengacu pada M. Sultan et al. (2020), arXiv:2009.08492 (Section III.A & IV)
dengan penyesuaian terstandar Kelompok 2 (23-GAB-02):
- Spine Layer : s1..s4 (DPID 0000000000000001..0000000000000004)
- Leaf Layer  : s5..s7 (DPID 0000000000000005..0000000000000007)
- Fabric Links: 12 link full bipartite mesh (bw=100 Mbps, delay=2 ms)
- Access Links: 6 link host-leaf, 2 host per Leaf (bw=100 Mbps, delay=1 ms)
- Controller  : RemoteController POX (OpenFlow 1.0, 127.0.0.1:6633)

Penomoran port dibuat deterministik:
- Leaf s5..s7: eth1..eth4 -> s1..s4 (Spine); eth5..eth6 -> host lokal
- Spine s1..s4: eth1..eth3 -> s5..s7 (Leaf-1..Leaf-3)
"""

from functools import partial
from mininet.cli import CLI
from mininet.link import TCLink
from mininet.log import setLogLevel
from mininet.net import Mininet
from mininet.node import OVSSwitch, RemoteController
from mininet.topo import Topo


class LeafSpine4x3Topo(Topo):
    """Topologi Leaf-Spine 4 Spine x 3 Leaf + 6 Host East-West."""

    def build(self):
        # 1. Buat 4 Spine switches (s1..s4) dengan DPID eksplisit
        spines = []
        for idx in range(1, 5):
            sw = self.addSwitch(f"s{idx}", dpid=f"{idx:016x}")
            spines.append(sw)

        # 2. Buat 3 Leaf switches (s5..s7) dengan DPID eksplisit
        leaves = []
        for offset in range(3):
            sw_num = 5 + offset
            sw = self.addSwitch(f"s{sw_num}", dpid=f"{sw_num:016x}")
            leaves.append(sw)

        # 3. Hubungkan 12 link full bipartite mesh (setiap Leaf ke 4 Spine)
        #    Leaf eth{spine_idx} <-> Spine eth{leaf_idx}
        for leaf_idx, leaf in enumerate(leaves, start=1):
            for spine_idx, spine in enumerate(spines, start=1):
                self.addLink(
                    leaf,
                    spine,
                    port1=spine_idx,
                    port2=leaf_idx,
                    bw=100,
                    delay="2ms",
                )

        # 4. Buat 6 host East-West (2 host per Leaf) dengan IP/MAC statis
        #    Leaf eth5 -> host pertama, Leaf eth6 -> host kedua
        for leaf_idx, leaf in enumerate(leaves):
            for slot in range(2):
                host_num = leaf_idx * 2 + slot + 1
                host = self.addHost(
                    f"h{host_num}",
                    ip=f"10.0.0.{host_num}/24",
                    mac=f"00:00:00:00:00:{host_num:02x}",
                )
                self.addLink(
                    leaf,
                    host,
                    port1=5 + slot,
                    port2=1,
                    bw=100,
                    delay="1ms",
                )


def _print_banner():
    print("\n" + "=" * 72)
    print(" Topologi Leaf-Spine 4x3 Aktif — Kelompok 2 (23-GAB-02) | POX OF1.0")
    print("=" * 72)
    print(" Switch Spine (4) : s1, s2, s3, s4   (DPID ...0001 s.d. ...0004)")
    print(" Switch Leaf  (3) : s5, s6, s7       (DPID ...0005 s.d. ...0007)")
    print(" Host (6)         : h1,h2@s5 | h3,h4@s6 | h5,h6@s7 (10.0.0.1-6/24)")
    print(" Jalur STP Aktif  : s5-eth1 -> s1-eth3 -> s7-eth1 (s1 Root Bridge)")
    print("-" * 72)
    print(" [PENTING] Tunggu 15-20 detik agar POX Spanning Tree selesai konvergen,")
    print("           lalu ketik: mininet> pingall")
    print(" Skenario 3 (Putus Link Aktif): mininet> link s5 s1 down")
    print("=" * 72 + "\n")


def run():
    """Jalankan topologi Mininet terhubung ke POX Controller (port 6633)."""
    topo = LeafSpine4x3Topo()
    switch_cls = partial(OVSSwitch, protocols="OpenFlow10", failMode="secure")
    controller = RemoteController("c0", ip="127.0.0.1", port=6633)

    net = Mininet(
        topo=topo,
        controller=controller,
        switch=switch_cls,
        link=TCLink,
        autoSetMacs=False,
    )

    net.start()
    _print_banner()
    try:
        CLI(net)
    finally:
        net.stop()


topos = {
    "leafspine": (lambda: LeafSpine4x3Topo()),
    "custom": (lambda: LeafSpine4x3Topo()),
}


if __name__ == "__main__":
    setLogLevel("info")
    run()
