#!/usr/bin/env python3
"""Topologi Mininet Leaf-Spine 4 Spine x 3 Leaf (7 Switch, 12 Link, 6 Host).

Sumber topologi: M. Sultan et al. (2020), arXiv:2009.08492 (Section III.A & IV)
Kelompok 2 (23-GAB-02) | POX Controller (OpenFlow 1.0, port 6633)

Cara menjalankan (pilih salah satu):
  1) Langsung dengan Python:
     sudo python3 topology/custom_topo.py
  2) Gaya perintah praktikum kelas:
     sudo mn --custom topology/custom_topo.py --topo leafspine \
         --switch ovsk,protocols=OpenFlow10 --link tc \
         --controller=remote,ip=127.0.0.1,port=6633
"""

from mininet.cli import CLI
from mininet.link import TCLink
from mininet.log import setLogLevel
from mininet.net import Mininet
from mininet.node import OVSSwitch, RemoteController
from mininet.topo import Topo


class LeafSpineTopo(Topo):
    """Topologi Leaf-Spine: 4 Spine (s1-s4), 3 Leaf (s5-s7), 6 Host (h1-h6)."""

    def build(self):
        # 1. Tambah 4 Switch Spine (OpenFlow 1.0)
        s1 = self.addSwitch('s1', dpid='0000000000000001', protocols='OpenFlow10')
        s2 = self.addSwitch('s2', dpid='0000000000000002', protocols='OpenFlow10')
        s3 = self.addSwitch('s3', dpid='0000000000000003', protocols='OpenFlow10')
        s4 = self.addSwitch('s4', dpid='0000000000000004', protocols='OpenFlow10')

        # 2. Tambah 3 Switch Leaf (OpenFlow 1.0)
        s5 = self.addSwitch('s5', dpid='0000000000000005', protocols='OpenFlow10')
        s6 = self.addSwitch('s6', dpid='0000000000000006', protocols='OpenFlow10')
        s7 = self.addSwitch('s7', dpid='0000000000000007', protocols='OpenFlow10')

        # 3. Tambah 6 Host (2 Host per Leaf, satu subnet 10.0.0.0/24)
        h1 = self.addHost('h1', ip='10.0.0.1/24', mac='00:00:00:00:00:01')
        h2 = self.addHost('h2', ip='10.0.0.2/24', mac='00:00:00:00:00:02')
        h3 = self.addHost('h3', ip='10.0.0.3/24', mac='00:00:00:00:00:03')
        h4 = self.addHost('h4', ip='10.0.0.4/24', mac='00:00:00:00:00:04')
        h5 = self.addHost('h5', ip='10.0.0.5/24', mac='00:00:00:00:00:05')
        h6 = self.addHost('h6', ip='10.0.0.6/24', mac='00:00:00:00:00:06')

        # 4. Hubungkan 12 Link Full-Mesh Spine <-> Leaf (100 Mbps, delay 2 ms)
        spines = [s1, s2, s3, s4]
        leaves = [s5, s6, s7]
        for leaf in leaves:
            for spine in spines:
                self.addLink(leaf, spine, bw=100, delay='2ms')

        # 5. Hubungkan 6 Link Access Leaf <-> Host (100 Mbps, delay 1 ms)
        self.addLink(s5, h1, bw=100, delay='1ms')
        self.addLink(s5, h2, bw=100, delay='1ms')
        self.addLink(s6, h3, bw=100, delay='1ms')
        self.addLink(s6, h4, bw=100, delay='1ms')
        self.addLink(s7, h5, bw=100, delay='1ms')
        self.addLink(s7, h6, bw=100, delay='1ms')


def run():
    """Jalankan topologi Mininet terhubung ke POX Controller (127.0.0.1:6633)."""
    topo = LeafSpineTopo()
    net = Mininet(
        topo=topo,
        controller=lambda name: RemoteController(name, ip='127.0.0.1', port=6633),
        switch=OVSSwitch,
        link=TCLink,
    )

    net.start()  # Menyalakan 7 switch, 6 host, 18 link, dan menyambungkan switch ke POX
    # Pesan pengingat di layar terminal (tidak mengubah perilaku jaringan)
    print('\n=== Leaf-Spine 4x3 Aktif (7 Switch, 12 Link, 6 Host) ===')
    print('Tunggu 15-20 detik hingga POX Spanning Tree stabil, lalu ketik: pingall')
    print('Uji Skenario 3 (Link Failure): link s5 s1 down\n')
    try:
        CLI(net)  # Membuka prompt interaktif mininet> (pingall, iperf3, link down, dll.)
    finally:
        net.stop()  # Otomatis mematikan & membersihkan switch/interface saat exit atau Ctrl+C


topos = {
    'leafspine': (lambda: LeafSpineTopo()),
    'custom': (lambda: LeafSpineTopo()),
}


if __name__ == '__main__':
    setLogLevel('info')
    run()
