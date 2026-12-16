#!/usr/bin/env python3
"""Topologi Mininet Leaf-Spine Data Center (4 Spine x 3 Leaf = 7 Switch, 12 Link, 6 Host).

Tugas Besar SDN — Kelompok 2 (Kelas 23-GAB-02), Telkom University Jakarta.
Acuan Sumber: M. Sultan et al. (2020), arXiv:2009.08492 (Sec. III.A & Sec. IV).

Pemetaan Node (Sinkron dengan report/tabel-1-pemetaan.md & diagrams/gbr2_rancangan.png):
- Spine Switches (4): s1..s4 (DPID 0000000000000001..0000000000000004)
- Leaf Switches  (3): s5..s7 (DPID 0000000000000005..0000000000000007)
- Fabric Links  (12): Full bipartite mesh setiap Leaf ke 4 Spine (100 Mbps, 2 ms)
- Access Links   (6): 2 host per Leaf (100 Mbps, 1 ms):
    * s5 (Leaf-1): h1 (10.0.0.1/24, port 5), h2 (10.0.0.2/24, port 6)
    * s6 (Leaf-2): h3 (10.0.0.3/24, port 5), h4 (10.0.0.4/24, port 6)
    * s7 (Leaf-3): h5 (10.0.0.5/24, port 5), h6 (10.0.0.6/24, port 6)

Port Mapping Deterministik (memudahkan konfigurasi HTB QoS & Link Failure):
- Pada tiap Leaf (s5..s7): port 1->s1, port 2->s2, port 3->s3, port 4->s4, port 5->host_a, port 6->host_b
- Pada tiap Spine (s1..s4): port 1->s5, port 2->s6, port 3->s7
"""

import argparse
from functools import partial

from mininet.cli import CLI
from mininet.link import TCLink
from mininet.log import info, setLogLevel
from mininet.net import Mininet
from mininet.node import OVSSwitch, RemoteController
from mininet.topo import Topo

FABRIC_BW = 100
FABRIC_DELAY = '2ms'
ACCESS_BW = 100
ACCESS_DELAY = '1ms'


class LeafSpineTopo(Topo):
    """Topologi full bipartite mesh 4 Spine x 3 Leaf dengan 6 end-host East-West."""

    def build(self):
        spines = []
        for spine_idx in range(1, 5):
            sw = self.addSwitch(
                f's{spine_idx}',
                dpid=f'{spine_idx:016x}',
                protocols='OpenFlow10',
            )
            spines.append((spine_idx, sw))

        leaves = []
        for leaf_offset in range(1, 4):
            sw_num = 4 + leaf_offset
            sw = self.addSwitch(
                f's{sw_num}',
                dpid=f'{sw_num:016x}',
                protocols='OpenFlow10',
            )
            leaves.append((leaf_offset, sw))

        # 12 link full bipartite mesh: tiap Leaf (s5..s7) terhubung ke semua Spine (s1..s4)
        for leaf_offset, leaf_sw in leaves:
            for spine_idx, spine_sw in spines:
                self.addLink(
                    leaf_sw,
                    spine_sw,
                    port1=spine_idx,
                    port2=leaf_offset,
                    cls=TCLink,
                    bw=FABRIC_BW,
                    delay=FABRIC_DELAY,
                )

        # 6 end-host (2 host per Leaf) pada port 5 dan port 6 tiap Leaf
        host_specs = [
            ('h1', '10.0.0.1/24', '00:00:00:00:00:01', 's5', 5),
            ('h2', '10.0.0.2/24', '00:00:00:00:00:02', 's5', 6),
            ('h3', '10.0.0.3/24', '00:00:00:00:00:03', 's6', 5),
            ('h4', '10.0.0.4/24', '00:00:00:00:00:04', 's6', 6),
            ('h5', '10.0.0.5/24', '00:00:00:00:00:05', 's7', 5),
            ('h6', '10.0.0.6/24', '00:00:00:00:00:06', 's7', 6),
        ]
        for host_name, ip_addr, mac_addr, leaf_name, leaf_port in host_specs:
            host = self.addHost(host_name, ip=ip_addr, mac=mac_addr)
            self.addLink(
                host,
                leaf_name,
                port1=0,
                port2=leaf_port,
                cls=TCLink,
                bw=ACCESS_BW,
                delay=ACCESS_DELAY,
            )


topos = {
    'leafspine': (lambda: LeafSpineTopo()),
    'custom': (lambda: LeafSpineTopo()),
}


def disable_host_ipv6(net):
    """Matikan IPv6 di seluruh host agar flow table & pcap bebas paket ICMPv6 latar."""
    for host in net.hosts:
        host.cmd('sysctl -w net.ipv6.conf.all.disable_ipv6=1 >/dev/null 2>&1')
        host.cmd('sysctl -w net.ipv6.conf.default.disable_ipv6=1 >/dev/null 2>&1')


def print_topology_banner(ctrl_ip, ctrl_port):
    """Tampilkan ringkasan node dan panduan cepat sebelum masuk ke Mininet CLI."""
    info('\n' + '=' * 72 + '\n')
    info(' Leaf-Spine Data Center SDN (4 Spine x 3 Leaf = 7 Switch, 12 Link, 6 Host)\n')
    info('=' * 72 + '\n')
    info(f' Controller POX : OpenFlow 1.0 @ {ctrl_ip}:{ctrl_port}\n')
    info(' Spine (4)      : s1..s4 (DPID 0000...0001..0004)\n')
    info(' Leaf  (3)      : s5 (h1,h2), s6 (h3,h4), s7 (h5,h6)\n')
    info(f' Fabric Links   : 12 link full-mesh ({FABRIC_BW} Mbps, {FABRIC_DELAY})\n')
    info(f' Access Links   : 6 link host-leaf ({ACCESS_BW} Mbps, {ACCESS_DELAY})\n')
    info(' Port Leaf s5   : eth1->s1, eth2->s2, eth3->s3, eth4->s4, eth5->h1, eth6->h2\n')
    info('-' * 72 + '\n')
    info(' [PENTING] Tunggu ~15 detik hingga log POX STP stabil (port FORWARD/BLOCK),\n')
    info('           lalu ketik: pingall\n')
    info('=' * 72 + '\n\n')


def run(ctrl_ip='127.0.0.1', ctrl_port=6633):
    """Jalankan emulasi Mininet Leaf-Spine 4x3 dan buka Mininet CLI."""
    topo = LeafSpineTopo()
    net = Mininet(
        topo=topo,
        controller=lambda name: RemoteController(name, ip=ctrl_ip, port=ctrl_port),
        switch=partial(OVSSwitch, protocols='OpenFlow10', failMode='secure'),
        link=TCLink,
        autoSetMacs=False,
    )

    try:
        net.start()
        disable_host_ipv6(net)
        print_topology_banner(ctrl_ip, ctrl_port)
        CLI(net)
    finally:
        net.stop()


def parse_args():
    parser = argparse.ArgumentParser(
        description='Mininet Leaf-Spine 4x3 Topology untuk POX Controller (OpenFlow 1.0).'
    )
    parser.add_argument(
        '--controller-ip',
        default='127.0.0.1',
        help='IP POX Controller (default: 127.0.0.1)',
    )
    parser.add_argument(
        '--controller-port',
        type=int,
        default=6633,
        help='Port TCP OpenFlow 1.0 POX Controller (default: 6633)',
    )
    return parser.parse_args()


if __name__ == '__main__':
    setLogLevel('info')
    args = parse_args()
    run(ctrl_ip=args.controller_ip, ctrl_port=args.controller_port)
