# Arsip Percakapan & Konteks Workspace — Tugas Besar SDN (Kelompok 2 — 23-GAB-02)

Folder ini menyimpan riwayat pembahasan, keputusan arsitektur, rencana, artefak visual, serta transkrip dari seluruh **7 percakapan** di workspace `SDN TUBES` agar konteks pekerjaan tetap utuh saat dibuka atau dilanjutkan secara remote.

---

## 1. Ringkasan Konteks Proyek Terkunci (Per `2026-12-26`)
- **Identitas**: Kelompok 2 — Kelas `23-GAB-02` (6 anggota), Prodi S1 Teknik Telekomunikasi, Telkom University Jakarta.
- **Topologi Terpilih (Opsi 4)**: **Leaf-Spine Data Center** (*M. Sultan et al., 2020*, `arXiv:2009.08492`) mengacu **Section III.A & IV** yang dibakukan menjadi **4 Spine (`s1..s4`) × 3 Leaf (`s5..s7`) = 7 switch, 12 link** (*full bipartite mesh*) + **6 host (`h1..h6`, 2 host per Leaf)**.
  - *Klarifikasi sumber*: *Fig. 1* paper asli (2 Leaf) vs *Section III.A* (3 Leaf) dan penyederhanaan 1 Spine (`switch4`, Sec. IV) dicatat eksplisit pada `report/tabel-1-pemetaan.md` dan Bagian III.A paper.
- **Controller & Simulator**: **Mininet 2.3.1b4 + POX Controller (`OpenFlow10`, port `6633`)** dengan modul `openflow.discovery`, `openflow.spanning_tree --no-flood --hold-down`, `forwarding.l2_learning`, serta modul portabel `controller/pox_stp_fix.py` di VM Linux (`Ubuntu 20.04 LTS`, `Linux 5.15.0-139-generic`, `4 vCPU`, `5,8 GiB RAM`).
- **Diferensiasi Non-1:1**:
  1. **POX OpenFlow 1.0 Deterministik + STP Anti-Loop** beserta verifikasi `ovs-ofctl -O OpenFlow10 dump-flows`, tanpa *overhead* pipeline Kafka / TensorFlow LSTM.
  2. Peningkatan dari 1 metrik prediksi *latency* → **4 metrik QoS empiris terukur** (`ping` **Delay One-Way** = `RTT_avg / 2`, `iperf3` TCP **Throughput**, `iperf3 -u` UDP **Jitter & Packet Loss**; minimal 3× run per skenario) yang dievaluasi terhadap standar **ITU-T G.114** & **ETSI TS 101 329-5 (TIPHON)**, dilengkapi analisis paket OpenFlow 1.0 di **Wireshark**.
  3. **3 Skenario Wajib East-West**: `Baseline`, `Background Traffic` (`h2→h6`, `h3→h4` @ `25M`), serta `Link Failure` (`link s5 s1 down` + uji QoS pasca-failover).
  4. **Hasil Resmi 4 Metrik QoS (`iperf3` 1-sesi `2026-12-21` + `ping`-delay `2026-12-26`)** (lihat `report/tabel-3-qos.md`, `report/analisis-delay-ping.md`, & `report/analisis-qos-bab4.md`):
     - **S1 Baseline**: Delay One-Way **`9.574 ms`** (`0% loss`), Throughput TCP **`31.10 Mbps`**, Packet Loss UDP **`45.845%`**, Jitter UDP **`0.524 ms`**
     - **S2 Background Traffic**: Delay One-Way **`14.059 ms`** (`0% loss`), Throughput TCP **`28.87 Mbps`**, Packet Loss UDP **`45.559%`**, Jitter UDP **`0.598 ms`**
     - **S3 Link Failure (`link s5 s1 down`)**: Delay One-Way **`20.520 ms`** (steady-state R2–R3 `12.715–13.200 ms`, `0% loss`), Throughput TCP **`29.63 Mbps`**, Packet Loss UDP **`44.032%`**, Jitter UDP **`0.631 ms`**
- **Naskah Laporan Akhir (v4)**: `report/Laporan_SDN_Kel2_23-GAB-02.docx` (dibangun dari `report/draft-paper-final-v4.md` via `scripts/build_paper_docx.py`, 0 *audit issues*).

---

## 2. Daftar 7 Percakapan Terarsip

| No | Folder Arsip | Conversation ID | Topik Utama | Ringkasan Chat | Transkrip Mentah | Artefak / Skrip |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | `01_Preparation_86d14273/` | `86d14273-fc12-4492-ac5a-e31234e3ca70` | **Preparation&brainstorm** — Analisis PPT & template DOCX, setup workspace, riset 10 opsi all-in-one open-access, pemilihan Opsi 4 Leaf-Spine, jobdesk 6 anggota, & strategi QoS | [chat_readable.md](./01_Preparation_86d14273/chat_readable.md) | [transcript.jsonl](./01_Preparation_86d14273/transcript.jsonl) | [artifacts/](./01_Preparation_86d14273/artifacts/) |
| **2** | `02_Config_d534672a/` | `d534672a-6f81-4a9b-931c-89883a67bd19` | **Config** — Adaptasi 4 workspace skills, `/learn` pembuatan `GEMINI.md`, setup GitHub awal, serta sinkronisasi GitHub & Google Drive (`2026-12-21` & `2026-12-26`) | [chat_readable.md](./02_Config_d534672a/chat_readable.md) | [transcript.jsonl](./02_Config_d534672a/transcript.jsonl) | [artifacts/](./02_Config_d534672a/artifacts/) |
| **3** | `03_Topologi_cd1a0d20/` | `cd1a0d20-4dc3-4426-af56-5d1035ee913a` | **Topologi&Analysis** — Diagram Leaf-Spine 4×3, integrasi dataset `2026-12-21` & ping-delay `2026-12-26`, Tabel II/III, 4 grafik 300 DPI lokal, Bab IV, & finalisasi v4 DOCX | [chat_readable.md](./03_Topologi_cd1a0d20/chat_readable.md) | [transcript.jsonl](./03_Topologi_cd1a0d20/transcript.jsonl) | [artifacts/](./03_Topologi_cd1a0d20/artifacts/) & [scripts/](./03_Topologi_cd1a0d20/scripts/) |
| **4** | `04_TaskBesar_09749dc2/` | `09749dc2-469d-4a84-86ad-4ce48976d910` | **Task Besar Step-by-Step Planning** — Setup VM Ubuntu, `custom_topo.py`, POX STP & `pox_stp_fix.py`, runbook eksekusi VM, `run_qos_tests.py`, `parse_qos.py`, & `plot_qos.py` | [chat_readable.md](./04_TaskBesar_09749dc2/chat_readable.md) | [transcript.jsonl](./04_TaskBesar_09749dc2/transcript.jsonl) | [artifacts/](./04_TaskBesar_09749dc2/artifacts/) |
| **5** | `05_BugAudit_3ec79448/` | `3ec79448-19e1-4789-8e2d-981418088fc2` | **Pemeriksaan Bug Script Qos** — Audit & perbaikan 10 bug/potensi bug pada `run_qos_tests.py`, `parse_qos.py`, `plot_qos.py`, dan `setup_vm_ubuntu.sh` | [chat_readable.md](./05_BugAudit_3ec79448/chat_readable.md) | [transcript.jsonl](./05_BugAudit_3ec79448/transcript.jsonl) | [artifacts/](./05_BugAudit_3ec79448/artifacts/) |
| **6** | `06_Final_de81d9f6/` | `de81d9f6-4538-46c5-aef8-027236943889` | **Final** — Penataan screenshot, audit koherensi riset, evaluasi kesiapan submit, & iterasi draf laporan *(digantikan final v4 + dataset ping-delay `2026-12-26`)* | [chat_readable.md](./06_Final_de81d9f6/chat_readable.md) | [transcript.jsonl](./06_Final_de81d9f6/transcript.jsonl) | [artifacts/](./06_Final_de81d9f6/artifacts/) |
| **7** | `07_QoSEval_00d52fc9/` | `00d52fc9-02aa-43e7-9436-4e1c6db48694` | **SDN Leaf-Spine QoS Evaluation** — Evaluasi hasil QoS & finalisasi naskah laporan akhir | [chat_readable.md](./07_QoSEval_00d52fc9/chat_readable.md) | [transcript.jsonl](./07_QoSEval_00d52fc9/transcript.jsonl) | [artifacts/](./07_QoSEval_00d52fc9/artifacts/) |

---

## 3. Paper Referensi Open-Access Tersimpan
Seluruh 12 file PDF open-access tersimpan di [`../../references/papers/`](../../references/papers/) (termasuk `arxiv-2009-08492.pdf` untuk Opsi 4 Leaf-Spine).

---

## 4. Cara Melanjutkan Pekerjaan Secara Remote
1. Clone atau pull repository private:
   ```bash
   git clone https://github.com/muhaprilio/TUBES-SDN-Kel2-23-GAB-02.git
   cd TUBES-SDN-Kel2-23-GAB-02
   ```
2. Baca dokumen acuan utama:
   - [`../../GEMINI.md`](../../GEMINI.md) — Aturan permanen workspace & guardrail
   - [`../../README.md`](../../README.md) — Ringkasan struktur & alur kerja Fase 1–5
   - [`../../report/Laporan_SDN_Kel2_23-GAB-02.docx`](../../report/Laporan_SDN_Kel2_23-GAB-02.docx) & [`../../report/draft-paper-final-v4.md`](../../report/draft-paper-final-v4.md) — Laporan akhir v4
   - [`../../report/tabel-3-qos.md`](../../report/tabel-3-qos.md), [`../../report/analisis-delay-ping.md`](../../report/analisis-delay-ping.md), & [`../../report/analisis-qos-bab4.md`](../../report/analisis-qos-bab4.md) — Hasil & analisis QoS 4 metrik resmi
   - [`../../diagrams/INVENTORY.md`](../../diagrams/INVENTORY.md) — Manifest lengkap seluruh screenshot bukti (termasuk 2 screenshot ping-delay `2026-12-26`)
3. **Catatan Pengumpulan Dosen & Backup Lokal**:
   - Backup arsip `.rar`, dataset `2026-12-20` (`.archive/raw_screenshots/`), diagram usang 5×3 (`.archive/legacy_diagrams/`), serta draf lama & `results/backup_results/` (`.archive/legacy_drafts/`) disimpan **lokal saja** (dikecualikan oleh `.gitignore`).
   - Folder `.archive/`, `.agent/`, dan `.gitignore` **tidak disertakan** dalam arsip pengumpulan `submission/TUBES_SDN_Kel2_23-GAB-02.zip` maupun unggahan folder tim Google Drive.
