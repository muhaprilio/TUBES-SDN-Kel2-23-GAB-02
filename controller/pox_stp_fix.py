"""Hotfix ringan untuk bug urutan _delete_links() pada POX halosaur.

Pada POX halosaur bawaan (/opt/pox/pox/openflow/discovery.py baris 470-473),
_delete_links() memicu LinkEvent(removed=True) SEBELUM menghapus link mati dari
self.adjacency, sehingga openflow.spanning_tree menghitung pohon lama yang sama
(0 ports changed) saat link s5-s1 diputus.

Modul ini menukar urutan keduanya (hapus dari adjacency dulu, baru kirim LinkEvent)
agar failover Spanning Tree berjalan deterministik tanpa memodifikasi /opt/pox.
"""

from pox.core import core
from pox.openflow.discovery import LinkEvent

log = core.getLogger()


def launch():
    def _apply_patch():
        disc = core.openflow_discovery

        def _fixed_delete_links(links):
            for link in links:
                disc.adjacency.pop(link, None)
            for link in links:
                disc.raiseEventNoErrors(LinkEvent, False, link)

        disc._delete_links = _fixed_delete_links
        log.info('Hotfix aktif: openflow.discovery._delete_links (pop adjacency sebelum LinkEvent)')

    core.call_when_ready(_apply_patch, 'openflow_discovery')
