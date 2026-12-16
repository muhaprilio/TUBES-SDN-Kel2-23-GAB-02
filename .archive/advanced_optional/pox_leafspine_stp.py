"""Ekstensi POX Controller untuk Leaf-Spine 4x3 (OpenFlow 1.0 + STP Failover).

Modul ini melengkapi pipeline standar POX:
  openflow.discovery -> openflow.spanning_tree --no-flood --hold-down
  -> forwarding.l2_learning -> pox_leafspine_stp

Fungsi utama:
1. Mencatat koneksi OpenFlow 1.0 seluruh switch s1..s7 secara informatif.
2. Melakukan auto-flush entri flow IPv4 (0x0800) & ARP (0x0806) serta tabel
   MAC learning saat terjadi pemutusan link (LinkEvent removed / PortStatus
   OFPPS_LINK_DOWN), tanpa menghapus aturan LLDP (0x88cc) milik discovery.
   Hal ini mencegah stale flow hingga hard_timeout 30 detik pada Skenario 3.
"""

import time
from pox.core import core
import pox.openflow.libopenflow_01 as of
from pox.lib.util import dpid_to_str

log = core.getLogger()


class LeafSpineSTPFailoverHelper(object):
    """Helper pemantau koneksi switch dan pembersih stale flow saat failover."""

    def __init__(self, debounce_sec=0.5):
        self._debounce_sec = debounce_sec
        self._last_flush_ts = 0.0
        core.openflow.addListeners(self)
        if core.hasComponent("openflow_discovery"):
            core.openflow_discovery.addListeners(self)
            log.info("[READY] LeafSpineSTPFailoverHelper memantau discovery & openflow.")
        else:
            log.warning("[WARN] openflow_discovery belum aktif; hanya memantau PortStatus.")

    def _handle_ConnectionUp(self, event):
        sw_label = "s%d" % event.dpid if event.dpid <= 16 else dpid_to_str(event.dpid)
        log.info(
            "[CONNECT] Switch %s (DPID=%s) terhubung ke POX OpenFlow 1.0",
            sw_label,
            dpid_to_str(event.dpid),
        )

    def _handle_LinkEvent(self, event):
        if getattr(event, "removed", False):
            link = event.link
            log.warning(
                "[FAILOVER] LinkEvent DOWN: s%d:%d <-> s%d:%d",
                link.dpid1,
                link.port1,
                link.dpid2,
                link.port2,
            )
            self._flush_stale_forwarding("LinkEvent")

    def _handle_PortStatus(self, event):
        desc = getattr(event.ofp, "desc", None)
        if desc is None:
            return
        if desc.state & of.OFPPS_LINK_DOWN:
            log.warning(
                "[FAILOVER] PortStatus LINK_DOWN pada s%d port %d",
                event.dpid,
                desc.port_no,
            )
            self._flush_stale_forwarding("PortStatus")

    def _flush_stale_forwarding(self, reason):
        now = time.time()
        if (now - self._last_flush_ts) < self._debounce_sec:
            return
        self._last_flush_ts = now

        log.info(
            "[FAILOVER:%s] Membersihkan stale flow IPv4/ARP & MAC table untuk reconvergence STP...",
            reason,
        )

        # Bersihkan tabel macToPort pada modul l2_learning per switch (jika ada)
        for conn in list(core.openflow.connections.values()):
            try:
                handlers = getattr(conn, "_eventMixin_handlers", {})
                for listener_list in handlers.values():
                    for cb in listener_list:
                        inst = getattr(cb, "__self__", None)
                        if inst is not None and isinstance(getattr(inst, "macToPort", None), dict):
                            inst.macToPort.clear()
            except Exception:
                pass

            # Hapus hanya flow IPv4 (0x0800) dan ARP (0x0806) agar rule LLDP (0x88cc) aman
            for dl_type in (0x0800, 0x0806):
                fm = of.ofp_flow_mod(
                    command=of.OFPFC_DELETE,
                    match=of.ofp_match(dl_type=dl_type),
                )
                conn.send(fm)


def launch():
    """Titik masuk modul POX saat dipanggil lewat pox.py."""
    core.registerNew(LeafSpineSTPFailoverHelper)
