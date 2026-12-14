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
   - *Catatan pilihan aktif workspace*: **Opsi 4 — Leaf-Spine Data Center** (*Sultan et al.*, `arXiv:2009.08492`, 2020) dengan draf pemetaan awal di `docs/topology_and_references.md` (Bagian 2) dan `docs/team_jobdesk_leaf_spine.md`. Tetap konfirmasi status pendaftaran ke dosen dan spesifikasi VM sebelum menghasilkan kode final.
2. **Daftar Node & Link Asli:** Nama kota/router asli, koneksi antar-node, serta parameter link (bandwidth/delay) jika tersedia.
3. **Pilihan Controller & Versi OpenFlow:** Misal Ryu (direkomendasikan di workspace, gunakan `simple_switch_stp_13` jika topologi memiliki loop/jalur redundan), POX, ONOS, atau Floodlight (default OpenFlow: `OpenFlow13` jika tidak disebutkan).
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
   - Tetapkan parameter `TCLink` (`bw`, `delay`) secara eksplisit agar kongesti East-West dapat diamati, dan wajib gunakan Ryu `simple_switch_stp_13` (atau controller custom anti-loop) untuk topologi *full bipartite mesh* / ber-loop seperti Leaf-Spine 5×3.
   - Sertakan fungsi `run()` yang mengeksekusi `CLI(net)` serta blok `topos = {'custom': (lambda: CustomTopo())}` agar bisa dipanggil lewat `mn --custom`.
   - Jika memakai controller custom (mis. skrip Ryu di `controller/ryu_controller.py`), tuliskan file controller terpisah di folder `controller/` dengan komentar alur packet-in dan pemasangan flow rule.
4. **Generasi Tabel I & Tabel II:**
   - Simpan draft Tabel I ke `report/tabel-1-pemetaan.md` dengan kolom baku:
     `| Node pada topologi asli | Switch/host Mininet | Keterangan |`
   - Cantumkan alasan setiap penyesuaian dan klarifikasi sumber bila ada (mis. dipertahankan, digabung, host tambahan `h1..h6`, atau klarifikasi *Fig. 1* 2-Leaf vs *Section III.A* 3-Leaf pada Leaf-Spine).
   - Simpan draft Tabel II ke `report/tabel-2-lingkungan.md` dengan kolom baku:
     `| Komponen | Spesifikasi |` (OS/VM, Mininet, Open vSwitch, Controller, Alat ukur).
5. **Generasi Perintah Verifikasi CLI:**
   - Berikan blok perintah siap salin untuk:
     a. Menyalakan controller di Terminal 1 (mis. `ryu-manager controller/ryu_controller.py` atau `ryu-manager ryu.app.simple_switch_stp_13`).
     b. Menjalankan topologi Mininet di Terminal 2 (`sudo python3 topology/custom_topo.py`).
     c. Tunggu konvergensi STP (~30–45 detik atau cek status port OVS) jika memakai `simple_switch_stp_13`, lalu uji konektivitas di prompt `mininet>`: `pingall`.
     d. Dump flow table di Terminal 3 untuk setiap switch: `sudo ovs-ofctl -O OpenFlow13 dump-flows s1` (ulangi untuk semua switch utama) dan simpan output ke `results/raw/flow_table.txt`.

# Guardrails (Larangan Keras)
- DILARANG membuat topologi dengan jumlah switch < 5.
- DILARANG mengarang spesifikasi VM/versi software pada Tabel II; gunakan placeholder `[CEK DI VM: mn --version]` jika pengguna belum memberi datanya.
- DILARANG mengubah topologi secara sepihak tanpa memperbarui `report/tabel-1-pemetaan.md`.

# Definition of Done (Cek Mandiri)
- [ ] File `topology/custom_topo.py` valid secara sintaks Python dan memiliki >= 5 switch.
- [ ] File controller (jika custom) tersimpan di `controller/` (mis. `controller/ryu_controller.py`).
- [ ] `report/tabel-1-pemetaan.md` dan `report/tabel-2-lingkungan.md` telah dibuat/diperbarui.
- [ ] Perintah verifikasi `pingall` dan `ovs-ofctl dump-flows` (output ke `results/raw/flow_table.txt`) disertakan.
- [ ] Pengguna diingatkan menyimpan gambar topologi asli (`diagrams/gbr1_asli.png`), rancangan draw.io/Visio (`diagrams/gbr2_rancangan.png`), serta screenshot `pingall` (`diagrams/pingall.png`) & `dump-flows` (`diagrams/dump_flows.png`).
- [ ] 1 baris log aktivitas ditambahkan ke `report/ai-usage-log.md`.
