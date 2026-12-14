# TABEL I — Pemetaan Node Topologi Asli ke Mininet

**Sumber Topologi Utama**: M. Sultan, D. Imbuido, K. Patel, J. MacDonald, dan K. Ratnam, *"Designing knowledge plane to optimize leaf and spine data center,"* *arXiv preprint arXiv:2009.08492*, Section III.A, Sep. 2020.

## 1. Tabel Siap Salin ke Laporan (Bagian III.A)

| Node pada topologi asli | Switch/host Mininet | Keterangan |
| :--- | :--- | :--- |
| `Spine Switch 1` (`switch0`, *Fig. 3*) | `s1` | Dipertahankan sebagai *Spine-1* (`DPID: 0000000000000001`); terhubung *full-mesh* ke `s6`, `s7`, `s8` (*Root Bridge* STP aktif) |
| `Spine Switch 2` (`switch1`, *Fig. 3*) | `s2` | Dipertahankan sebagai *Spine-2* (`DPID: 0000000000000002`); terhubung *full-mesh* ke `s6`, `s7`, `s8` (jalur *failover* utama Skenario 3) |
| `Spine Switch 3` (`switch2`, *Fig. 3*) | `s3` | Dipertahankan sebagai *Spine-3* (`DPID: 0000000000000003`); terhubung *full-mesh* ke `s6`, `s7`, `s8` |
| `Spine Switch 4` (`switch3`, *Fig. 3*) | `s4` | Dipertahankan sebagai *Spine-4* (`DPID: 0000000000000004`); terhubung *full-mesh* ke `s6`, `s7`, `s8` |
| `Spine Switch 5` (`switch4`, *Fig. 3*) | `s5` | Dipertahankan sebagai *Spine-5* (`DPID: 0000000000000005`); terhubung *full-mesh* ke `s6`, `s7`, `s8` |
| `Leaf Node 1` (`b1` *Fig. 1* / *Sec. III.A*) | `s6` | Dipertahankan sebagai *Leaf-1* (`DPID: 0000000000000006`); switch akses (*Top-of-Rack*) untuk `h1` dan `h2` |
| `Leaf Node 2` (`b2` *Fig. 1* / *Sec. III.A*) | `s7` | Dipertahankan sebagai *Leaf-2* (`DPID: 0000000000000007`); switch akses (*Top-of-Rack*) untuk `h3` dan `h4` |
| `Leaf Node 3` (*Sec. III.A*) | `s8` | Dipertahankan sebagai *Leaf-3* (`DPID: 0000000000000008`) mengacu teks *Section III.A* (5 Spine × 3 Leaf = 8 switch); switch akses untuk `h5` dan `h6` |
| — | `h1` (`10.0.0.1/24`), `h2` (`10.0.0.2/24`) | Host tambahan pada `s6` (*Leaf-1*): `h1` sebagai *Client Utama* (`h1 → h5`); `h2` sebagai pengirim *Background Traffic* (`h2 → h6`) |
| — | `h3` (`10.0.0.3/24`), `h4` (`10.0.0.4/24`) | Host tambahan pada `s7` (*Leaf-2*): pasangan pengirim dan penerima *Background Traffic* (`h3 → h4`) |
| — | `h5` (`10.0.0.5/24`), `h6` (`10.0.0.6/24`) | Host tambahan pada `s8` (*Leaf-3*): `h5` sebagai *Server Utama* (`h1 → h5`); `h6` sebagai penerima *Background Traffic* (`h2 → h6`) |

---

## 2. Catatan Klarifikasi & Spesifikasi Parameter Link (Untuk Narasi Bagian III.A)

1. **Klarifikasi Perbedaan *Fig. 1* vs *Section III.A* pada Paper Sumber**:
   - Pada paper asli *Sultan et al. (2020)*, gambar arsitektur konseptual (**Fig. 1**) hanya mengilustrasikan **2 Leaf** (`b1`, `b2`) dan **5 Spine**, sedangkan uraian implementasi eksperimen Mininet pada **Section III.A** menyebutkan secara eksplisit penggunaan **5 Spine dan 3 Leaf** (*"We created a leaf and spine network segment with five spine and three leaf nodes using Mininet"*) dengan label Spine `switch0` s.d. `switch4` pada **Fig. 3**.
   - Kelompok 2 mengadopsi secara konsisten spesifikasi **Section III.A (5 Spine × 3 Leaf = 8 switch OpenFlow, belum termasuk host)** sehingga membentuk **15 link *full bipartite mesh*** antar-switch dan memenuhi syarat wajib tugas besar (**≥ 5 switch**).
2. **Pembakuan Host & Parameter `TCLink` (Sinkron dengan `diagrams/gbr2_rancangan.png`)**:
   - **6 End-Host (`h1`–`h6`)**: Dipasang simetris **2 host per Leaf** dalam satu subnet datar (`10.0.0.0/24`, MAC berurutan `00:00:00:00:00:01`–`06`) untuk merepresentasikan trafik server-ke-server (*East-West traffic*) di dalam pusat data.
   - **15 Link Spine–Leaf (*Fabric Links*, `s6..s8 ↔ s1..s5`)**: `TCLink(bw=100, delay='2ms')` (`100 Mbps`, `2 ms`).
   - **6 Link Host–Leaf (*Access Links*, `h1..h6 ↔ s6..s8`)**: `TCLink(bw=100, delay='1ms')` (`100 Mbps`, `1 ms`).
