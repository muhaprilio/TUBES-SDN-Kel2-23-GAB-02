# TABEL I — Pemetaan Node Topologi Asli ke Mininet

**Sumber Topologi Utama**: M. Sultan, D. Imbuido, K. Patel, J. MacDonald, dan K. Ratnam, *"Designing knowledge plane to optimize leaf and spine data center,"* *arXiv preprint arXiv:2009.08492*, Section III.A & IV, Sep. 2020.

## 1. Tabel Siap Salin ke Laporan (Bagian III.A)

| Node pada topologi asli | Switch/host Mininet | Keterangan |
| :--- | :--- | :--- |
| `Spine Switch 1` (`switch0`, *Fig. 3*) | `s1` | Dipertahankan sebagai *Spine-1* (`DPID: 0000000000000001`); terhubung *full-mesh* ke `s5`, `s6`, `s7` (*Root Bridge* STP aktif) |
| `Spine Switch 2` (`switch1`, *Fig. 3*) | `s2` | Dipertahankan sebagai *Spine-2* (`DPID: 0000000000000002`); terhubung *full-mesh* ke `s5`, `s6`, `s7` (jalur *failover* utama Skenario 3) |
| `Spine Switch 3` (`switch2`, *Fig. 3*) | `s3` | Dipertahankan sebagai *Spine-3* (`DPID: 0000000000000003`); terhubung *full-mesh* ke `s5`, `s6`, `s7` |
| `Spine Switch 4` (`switch3`, *Fig. 3*) | `s4` | Dipertahankan sebagai *Spine-4* (`DPID: 0000000000000004`); terhubung *full-mesh* ke `s5`, `s6`, `s7` |
| `Spine Switch 5` (`switch4`, *Fig. 3*) | `—` *(Disederhanakan)* | Tidak disertakan agar menjadi **4 Spine × 3 Leaf = 7 switch (12 link)**; selaras analisis *spine removal* Section IV *Sultan et al.* serta tetap memenuhi syarat wajib ≥ 5 switch |
| `Leaf Node 1` (`s1` *Fig. 1* / *Sec. III.A*) | `s5` | Dipertahankan sebagai *Leaf-1* (`DPID: 0000000000000005`); switch akses (*Top-of-Rack*) untuk `h1` dan `h2` |
| `Leaf Node 2` (`s2` *Fig. 1* / *Sec. III.A*) | `s6` | Dipertahankan sebagai *Leaf-2* (`DPID: 0000000000000006`); switch akses (*Top-of-Rack*) untuk `h3` dan `h4` |
| `Leaf Node 3` (*Sec. III.A*) | `s7` | Dipertahankan sebagai *Leaf-3* (`DPID: 0000000000000007`) mengacu teks *Section III.A*; switch akses untuk `h5` dan `h6` |
| — | `h1` (`10.0.0.1/24`), `h2` (`10.0.0.2/24`) | Host tambahan pada `s5` (*Leaf-1*): `h1` sebagai *Client Utama* (`h1 → h5`); `h2` sebagai pengirim *Background Traffic* (`h2 → h6`) |
| — | `h3` (`10.0.0.3/24`), `h4` (`10.0.0.4/24`) | Host tambahan pada `s6` (*Leaf-2*): pasangan pengirim dan penerima *Background Traffic* (`h3 → h4`) |
| — | `h5` (`10.0.0.5/24`), `h6` (`10.0.0.6/24`) | Host tambahan pada `s7` (*Leaf-3*): `h5` sebagai *Server Utama* (`h1 → h5`); `h6` sebagai penerima *Background Traffic* (`h2 → h6`) |

---

## 2. Catatan Klarifikasi & Spesifikasi Parameter Link (Untuk Narasi Bagian III.A)

1. **Klarifikasi Perbedaan *Fig. 1* vs *Section III.A* & Penyederhanaan Spine (*Section IV*)**:
   - Pada paper asli *Sultan et al. (2020)*, gambar arsitektur konseptual (**Fig. 1**) hanya mengilustrasikan **2 Leaf** (`s1`, `s2` di bawah `NAT 0`/`NAT 1`, ditambah switch publik `s0`) dan **5 Spine**, sedangkan teks **Section III.A** menyebutkan penggunaan **5 Spine dan 3 Leaf**, serta **Section IV** menganalisis pengurangan node Spine berlatensi rendah (`switch0` dan `switch4`, `< 6 mikrosekon`) tanpa mengganggu kesehatan jaringan. Kelompok mempertahankan `switch0` sebagai `s1` dan hanya menyederhanakan `switch4`.
   - Kelompok 2 mengadopsi **3 Leaf** (`s5`–`s7`) dari *Section III.A* dan menyederhanakan lapisan Spine menjadi **4 Spine** (`s1`–`s4`), menghasilkan **7 switch OpenFlow (`s1`–`s7`) dan 12 link *full bipartite mesh*** (tetap memenuhi syarat wajib **≥ 5 switch** belum termasuk host dan menyederhanakan verifikasi *flow table* serta *STP recovery*).
2. **Pembakuan Host & Parameter `TCLink` (Sinkron dengan `diagrams/gbr2_rancangan.png`)**:
   - **6 End-Host (`h1`–`h6`)**: Dipasang simetris **2 host per Leaf** dalam satu subnet datar (`10.0.0.0/24`, MAC berurutan `00:00:00:00:00:01`–`06`) untuk merepresentasikan trafik server-ke-server (*East-West traffic*) di dalam pusat data.
   - **12 Link Spine–Leaf (*Fabric Links*, `s5..s7 ↔ s1..s4`)**: `TCLink(bw=100, delay='2ms')` (`100 Mbps`, `2 ms`).
   - **6 Link Host–Leaf (*Access Links*, `h1..h6 ↔ s5..s7`)**: `TCLink(bw=100, delay='1ms')` (`100 Mbps`, `1 ms`).
