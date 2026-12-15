---
name: mininet-topo-builder
description: Menerjemahkan topologi jaringan nyata atau jurnal ilmiah menjadi skrip Python Mininet + konfigurasi OpenFlow controller, Tabel I (Pemetaan Node), Tabel II (Lingkungan Pengujian), dan perintah verifikasi konektivitas serta flow table.
---

# Ruang Lingkup
- **Gunakan saat:** Merancang topologi SDN, menulis/memperbarui skrip Mininet, memetakan node topologi asli ke Mininet (Tabel I), mendokumentasikan spesifikasi VM/controller (Tabel II), atau menyiapkan perintah uji `pingall` dan `ovs-ofctl dump-flows`.
- **JANGAN gunakan saat:** Menjalankan/menganalisis pengujian QoS `ping`/`iperf`/`iperf3` (gunakan `qos-bench-analyzer`) atau menulis narasi panjang paper (gunakan `ieee-paper-drafter`).

# Input Gate (Wajib Ada Sebelum Eksekusi)
Jika salah satu item berikut belum diberikan pengguna, **BERHENTI dan tanyakan terlebih dahulu** sebelum menulis kode:
1. **Sumber Topologi:** Nama jaringan nyata atau sitasi jurnal/prosiding (lihat katalog kandidat di `docs/topology_recommendations.md` & `docs/topology_and_references.md`), serta konfirmasi bahwa topologi sudah didaftarkan ke dosen.
   - *Catatan pilihan aktif workspace*: **Opsi 4 — Leaf-Spine Data Center** (*Sultan et al.*, `arXiv:2009.08492`, 2020) versi **4 Spine (`s1..s4`) × 3 Leaf (`s5..s7`) = 7 switch, 12 link + 6 host (`h1..h6`)** dengan **POX Controller (`OpenFlow10`, port `6633`)** di `report/tabel-1-pemetaan.md` dan `docs/team_jobdesk_leaf_spine.md`. Tetap konfirmasi spesifikasi VM nyata sebelum mengisi Tabel II.
2. **Daftar Node & Link Asli:** Nama kota/router asli, koneksi antar-node, serta parameter link (bandwidth/delay) jika tersedia.
3. **Pilihan Controller & Versi OpenFlow:** POX (`OpenFlow10`, TCP port `6633`, modul `openflow.discovery openflow.spanning_tree --no-flood --hold-down forwarding.l2_learning` untuk topologi ber-loop), Ryu (`OpenFlow13`), ONOS, atau Floodlight.
4. **Spesifikasi Lingkungan:** OS/VM, versi Mininet, versi Open vSwitch (OVS), dan versi controller (untuk Tabel II).

# Prosedur Eksekusi Deterministik
1. **Validasi Batas Switch:**
   - Hitung jumlah switch rancangan. Jumlah switch WAJIB >= 5 (belum termasuk host).
   - Jika kurang dari 5, tolak pembuatan skrip dan ajukan opsi pemecahan node atau penambahan switch sesuai sumber topologi.
2. **Standarisasi Penamaan Node:**
   - Switch: `s1`, `s2`, ..., `sN` dengan DPID eksplisit (`0000000000000001`, dst.).
   - Host: `h1`, `h2`, ..., `hM` dengan IP statis berurutan (`10.0.0.1/24`, dst.).
   - Pastikan tidak ada perbedaan nama antara diagram rancangan (`diagrams/`) dan skrip Python.
3. **Generasi Skrip Mininet (`topology/custom_topo.py`) & Controller (`controller/`):**
   - Gunakan `mininet.topo.Topo`, `TCLink` (agar parameter `bw`, `delay`, `loss` aktif), `OVSSwitch`, dan `RemoteController` (`ip='127.0.0.1'`, `port=6653` atau `6633` sesuai controller).
   - Tetapkan parameter `TCLink` (`bw`, `delay`) secara eksplisit agar kongesti East-West dapat diamati, dan wajib aktifkan **POX Spanning Tree (`openflow.discovery` + `openflow.spanning_tree --no-flood --hold-down`)** atau controller anti-loop sejenis untuk topologi *full bipartite mesh* / ber-loop seperti Leaf-Spine 4×3.
   - Sertakan fungsi `run()` yang mengeksekusi `CLI(net)` serta blok `topos = {'custom': (lambda: CustomTopo())}` agar bisa dipanggil lewat `mn --custom`.
   - Jika memakai skrip launcher atau modul custom controller (mis. `controller/start_pox_stp.sh` atau modul di `controller/`), simpan di folder `controller/` dengan komentar alur *discovery*, *spanning tree*, *packet-in*, dan *flow rule*.
4. **Generasi Tabel I & Tabel II:**
   - Simpan draft Tabel I ke `report/tabel-1-pemetaan.md` dengan kolom baku:
     `| Node pada topologi asli | Switch/host Mininet | Keterangan |`
   - Cantumkan alasan setiap penyesuaian dan klarifikasi sumber bila ada (mis. dipertahankan, digabung, host tambahan `h1..h6`, atau klarifikasi *Fig. 1* 2-Leaf vs *Section III.A* 3-Leaf pada Leaf-Spine).
   - Simpan draft Tabel II ke `report/tabel-2-lingkungan.md` dengan kolom baku:
     `| Komponen | Spesifikasi |` (OS/VM, Mininet, Open vSwitch, Controller, Alat ukur).
5. **Generasi Perintah Verifikasi CLI:**
   - Berikan blok perintah siap salin untuk:
     a. Menyalakan controller di Terminal 1 (mis. `pox openflow.discovery openflow.spanning_tree --no-flood --hold-down forwarding.l2_learning` atau `bash controller/start_pox_stp.sh`).
     b. Menjalankan topologi Mininet di Terminal 2 (`sudo python3 topology/custom_topo.py`).
     c. Tunggu konvergensi STP (~15–30 detik hingga port *blocking/forwarding* stabil), lalu uji konektivitas di prompt `mininet>`: `pingall`.
     d. Dump flow table di Terminal 3 untuk switch Leaf & Spine: `sudo ovs-ofctl -O OpenFlow10 dump-flows s5` (ulangi untuk `s1` dan switch utama lainnya) dan simpan output ke `results/raw/flow_table.txt`.

# Guardrails (Larangan Keras)
- DILARANG membuat topologi dengan jumlah switch < 5.
- DILARANG mengarang spesifikasi VM/versi software pada Tabel II; gunakan placeholder `[CEK DI VM: mn --version]` jika pengguna belum memberi datanya.
- DILARANG mengubah topologi secara sepihak tanpa memperbarui `report/tabel-1-pemetaan.md`.

# Definition of Done (Cek Mandiri)
- [ ] File `topology/custom_topo.py` valid secara sintaks Python dan memiliki >= 5 switch.
- [ ] File skrip/konfigurasi controller tersimpan di `controller/` (mis. `controller/start_pox_stp.sh`).
- [ ] `report/tabel-1-pemetaan.md` dan `report/tabel-2-lingkungan.md` telah dibuat/diperbarui.
- [ ] Perintah verifikasi `pingall` dan `ovs-ofctl dump-flows` (output ke `results/raw/flow_table.txt`) disertakan.
- [ ] Pengguna diingatkan menyimpan gambar topologi asli (`diagrams/gbr1_asli.png`), rancangan draw.io/Visio (`diagrams/gbr2_rancangan.png`), serta screenshot `pingall` (`diagrams/pingall.png`) & `dump-flows` (`diagrams/dump_flows.png`).
- [ ] 1 baris log aktivitas ditambahkan ke `report/ai-usage-log.md`.
