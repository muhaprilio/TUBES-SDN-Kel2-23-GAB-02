# Arsip Percakapan & Konteks Workspace — Tugas Besar SDN (Kelompok 2 — 23-GAB-02)

Folder ini menyimpan seluruh riwayat pembahasan, keputusan arsitektur, rencana, artefak visual, serta transkrip dari semua percakapan di workspace `SDN TUBES` agar konteks pekerjaan tetap terjaga saat dibuka atau dilanjutkan secara remote (mis. dari perangkat lain atau VM Linux).

---

## 1. Ringkasan Konteks Proyek Terkunci
- **Identitas**: Kelompok 2 — Kelas `23-GAB-02` (6 anggota), Prodi S1 Teknik Telekomunikasi, Telkom University Jakarta.
- **Topologi Terpilih (Opsi 4)**: **Leaf-Spine Data Center** (*M. Sultan et al., 2020*, `arXiv:2009.08492`) mengacu **Section III.A**: **5 Spine (`s1..s5`) × 3 Leaf (`s6..s8`) = 8 switch, 15 link** (*full bipartite mesh*) + **6 host (`h1..h6`, 2 host per Leaf)**.
  - *Klarifikasi sumber*: *Fig. 1* paper asli hanya menggambar 2 Leaf, sedangkan teks *Section III.A* memakai 5 Spine × 3 Leaf — wajib dicatat pada `report/tabel-1-pemetaan.md` dan Bagian III.A paper.
- **Controller & Simulator**: **Mininet + Ryu Controller (`OpenFlow13`) + `simple_switch_stp_13`** di VM Linux (wajib STP karena *full bipartite mesh* memiliki loop Layer-2).
- **Diferensiasi Non-1:1**:
  1. Migrasi **POX → Ryu OpenFlow 1.3 (`simple_switch_stp_13`)** + bukti `ovs-ofctl -O OpenFlow13 dump-flows`.
  2. Peningkatan dari 1 metrik prediksi *latency* → **4 metrik QoS empiris** (`ping` Delay, `iperf3` TCP Throughput, `iperf3 -u` UDP Jitter & Packet Loss; minimal 3× run per skenario) dievaluasi terhadap **ITU-T G.114** dan **ETSI TS 101 329-5 (TIPHON)**.
  3. Skenario East-West terstruktur (`Baseline`, `Background Traffic` dengan opsi *Tanpa QoS vs OVS HTB QoS Queue*, dan `Link/Spine Failure` + *STP recovery time*).
  4. Pembakuan `TCLink` (`bw`, `delay`) & 6 host (`h1..h6`) tanpa *scope creep* pipeline Kafka / TensorFlow LSTM.

---

## 2. Daftar Percakapan Terarsip

| No | Folder Arsip | Conversation ID | Topik Utama | Ringkasan Chat | Transkrip Mentah | Artefak / Skrip |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | `01_Preparation_86d14273/` | `86d14273-fc12-4492-ac5a-e31234e3ca70` | **Preparation** — Analisis PPT & template DOCX, setup struktur workspace, riset 10 opsi all-in-one open-access, pemilihan Opsi 4 Leaf-Spine, pembagian jobdesk 6 anggota, dan strategi diferensiasi non-1:1 | [chat_readable.md](./01_Preparation_86d14273/chat_readable.md) | [transcript.jsonl](./01_Preparation_86d14273/transcript.jsonl) | [artifacts/](./01_Preparation_86d14273/artifacts/) |
| **2** | `02_Config_d534672a/` | `d534672a-6f81-4a9b-931c-89883a67bd19` | **Config** — Adaptasi 4 workspace skills (`.agent/skills/*/SKILL.md`), `/learn` pembuatan rule permanen `GEMINI.md` & pembaruan skill, serta arsip & push ke GitHub | [chat_readable.md](./02_Config_d534672a/chat_readable.md) | [transcript.jsonl](./02_Config_d534672a/transcript.jsonl) | [artifacts/](./02_Config_d534672a/artifacts/) |
| **3** | `03_Topologi_cd1a0d20/` | `cd1a0d20-4dc3-4426-af56-5d1035ee913a` | **Topologi** — Pembuatan diagram struktur Leaf-Spine (Mermaid, SVG, HTML, PNG `gbr2_rancangan.png`) dan penjelasan alasan pemakaian OpenFlow Switch vs Router | [chat_readable.md](./03_Topologi_cd1a0d20/chat_readable.md) | [transcript.jsonl](./03_Topologi_cd1a0d20/transcript.jsonl) | [artifacts/](./03_Topologi_cd1a0d20/artifacts/) & [scripts/](./03_Topologi_cd1a0d20/scripts/) |

---

## 3. Paper Referensi Open-Access Tersimpan
Seluruh 12 file PDF open-access yang sempat diunduh dan diverifikasi pada sesi *Preparation* juga ikut diarsipkan di:
- [`../../references/papers/`](../../references/papers/) (termasuk `arxiv-2009-08492.pdf` untuk Opsi 4 Leaf-Spine beserta 11 PDF referensi pembanding lainnya).

---

## 4. Cara Melanjutkan Pekerjaan Secara Remote (Laptop / VM Linux)
1. Clone repository private:
   ```bash
   git clone https://github.com/muhaprilio/TUBES-SDN-Kel2-23-GAB-02.git
   cd TUBES-SDN-Kel2-23-GAB-02
   ```
2. Baca dokumen acuan utama sebelum mulai ngoding/pengujian:
   - [`../../GEMINI.md`](../../GEMINI.md) — Aturan permanen workspace & guardrail
   - [`../../README.md`](../../README.md) — Alur kerja Fase 1–5 & setup paket VM Linux
   - [`../../docs/team_jobdesk_leaf_spine.md`](../../docs/team_jobdesk_leaf_spine.md) & [`../../docs/team_blueprint_leaf_spine.md`](../../docs/team_blueprint_leaf_spine.md) — Pembagian tugas 6 anggota & blueprint teknis
   - File `chat_readable.md` di atas bila ingin melihat konteks diskusi sebelumnya secara lengkap.
3. **Catatan Pengumpulan Dosen**: Folder `.archive/` dan `.gitignore` hanya untuk arsip Git/remote dan **tidak disertakan** ke dalam arsip pengumpulan `submission/TUBES_SDN_Kel2_23-GAB-02.zip`.
