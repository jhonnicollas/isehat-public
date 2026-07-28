# iSehat — Pendamping Kesehatan Keluarga Berbasis AI

<p align="right">
  <a href="README.en.md">English</a>
</p>

<p align="center">
  <img src="assets/brand/Logo.png" alt="Logo iSehat" width="180">
  &nbsp;&nbsp;
  <img src="assets/brand/ProfilePicture.png" alt="Ikon Aplikasi iSehat" width="96">
</p>

<p align="center">
  <strong>Data kesehatan keluarga, akhirnya tersusun rapi.</strong><br>
  Catat vital, pantau tren, dan hasilkan laporan siap dokter — dengan bantuan AI dan pengaman medis yang deterministik.
</p>

<p align="center">
  <a href="https://isehat.biz.id"><img src="https://img.shields.io/badge/Website-isehat.biz.id-blue" alt="Website"></a>
  <a href="https://app.isehat.biz.id"><img src="https://img.shields.io/badge/Live%20App-app.isehat.biz.id-success" alt="Live App"></a>
  <img src="https://img.shields.io/badge/Status-Private%20Beta-orange" alt="Private Beta">
  <img src="https://img.shields.io/badge/Built%20on-Cloudflare-F38020" alt="Cloudflare">
</p>

<p align="center">
  <a href="LICENSE.md"><img src="https://img.shields.io/badge/License-Custom-lightgrey" alt="Lisensi"></a>
  <a href="CODE_OF_CONDUCT.md"><img src="https://img.shields.io/badge/Code%20of%20Conduct-View-blueviolet" alt="Code of Conduct"></a>
</p>

---

## Ringkasan Eksekutif

iSehat adalah **platform manajemen kesehatan keluarga** yang mengubah catatan kesehatan rumah tangga yang tersebar menjadi data terstruktur dan mudah dibagikan.

- **Masalah**: Keluarga mencatat tekanan darah, gula darah, obat, dan gejala di berbagai catatan, spreadsheet, dan aplikasi perangkat — sehingga sulit melihat tren atau berbagi riwayat akurat dengan dokter.
- **Solusi**: Satu PWA bilingual (ID/EN) yang mencatat vital, menggunakan AI untuk membaca foto alat kesehatan, menerapkan aturan severity deterministik, dan menghasilkan laporan siap dokter.
- **Go-to-market**: Aplikasi konsumen freemium + penghubung keluarga/caregiver + modul B2B masa depan untuk klinik dan asuransi.
- **Teknologi**: Cloudflare-first (Workers, D1, R2, Queues, Pages), React SPA, situs publik Astro, integrasi WhatsApp/Telegram.

---

## Produk Live

| Resource | URL |
|---|---|
|  Website publik | https://isehat.biz.id |
| 📱 Aplikasi web | https://app.isehat.biz.id |
| 🤖 Bot Telegram | https://t.me/iSehatApp_bot |
| 📸 Semua screenshot | [Screenshot Manifest](docs/16_SCREENSHOT_MANIFEST.md) |

---

## Produk dalam Aksi

Screenshot berikut diambil langsung dari aplikasi live menggunakan akun demo dengan data fiktif.

### Pengalaman Utama

<p align="center">
  <img src="assets/screenshots/app-screenshots/02-dashboard-today.png" width="30%" alt="Dashboard">
  <img src="assets/screenshots/app-screenshots/06-measurements-new.png" width="30%" alt="Pengukuran Baru">
  <img src="assets/screenshots/app-screenshots/12-symptoms.png" width="30%" alt="Log Gejala">
</p>

<p align="center">
  <em>Dashboard, Pengukuran Baru, dan Log Gejala — alur kesehatan harian.</em>
</p>

### AI & Laporan

<p align="center">
  <img src="assets/screenshots/app-screenshots/22-ai-clinical.png" width="30%" alt="AI Clinical Copilot">
  <img src="assets/screenshots/app-screenshots/11-report-doctor.png" width="30%" alt="Laporan Dokter">
  <img src="assets/screenshots/app-screenshots/25-caregiver.png" width="30%" alt="Dashboard Caregiver">
</p>

<p align="center">
  <em>AI Clinical Copilot, Laporan Siap Dokter, dan Dashboard Caregiver.</em>
</p>

### Website Publik

<p align="center">
  <img src="assets/screenshots/site-landing-id.png" width="80%" alt="Landing Page iSehat">
</p>

<p align="center">
  <em>Landing page di <a href="https://isehat.biz.id">isehat.biz.id</a>.</em>
</p>

Lihat katalog screenshot lengkap di [`docs/16_SCREENSHOT_MANIFEST.md`](docs/16_SCREENSHOT_MANIFEST.md).

---

## Apa yang Dilakukan iSehat

- **Pencatatan kesehatan harian** — tekanan darah, gula darah, SpO2, suhu, berat badan, BMI, asam urat, kolesterol, dan banyak lagi.
- **Pembacaan alat berbasis AI** — fotograf alat kesehatan rumah; AI mengekstrak nilai, tetapi pengguna harus memverifikasi sebelum menyimpan.
- **Interpretasi rule-first** — aturan severity deterministik dari mesin aturan medis selalu mengesampingkan narasi AI.
- **Tren & dashboard** — tampilan harian, mingguan, bulanan, plus Daily Health Hub.
- **Laporan siap dokter** — laporan terstruktur dan siap PDF untuk kunjungan medis.
- **Penghubung keluarga & caregiver** — bagikan dashboard dengan persetujuan eksplisit dan kontak darurat.
- **Pelacak gaya hidup** — hidrasi, puasa, obat, dan siklus menstruasi.
- **AI Clinical Copilot** — pemeriksa gejala dan panduan pertolongan pertama dengan 13-detector safety runtime.
- **Akses multi-channel** — bot Telegram (live) dan integrasi WhatsApp (dalam pengembangan).
- **PWA yang dapat diinstal** — berfungsi offline sebagai aplikasi terpasang.

---

## Mengapa iSehat Menang

1. **AI safety-first**: mesin aturan medis deterministik memblokir output AI yang tidak aman. Tidak mendiagnosis, tidak mengubah resep.
2. **Efek jaringan keluarga**: Menghubungkan anggota keluarga dan caregiver meningkatkan retensi dan kelengkapan data.
3. **Output ramah dokter**: Laporan terstruktur untuk konsumsi klinis, bukan sekadar dashboard konsumen.
4. **Platform edge-native**: Dibangun di Cloudflare untuk pengiriman global latensi rendah dengan biaya terkontrol.
5. **Bilingual dari hari pertama**: Dukungan bahasa Indonesia dan Inggris untuk Indonesia dan ekspansi regional.

---

## Arsitektur Sekilas

iSehat dibangun sebagai **sembilan komponen independen** di atas stack Cloudflare-first:

![Arsitektur iSehat](assets/diagrams/system-architecture.png)

Lihat [Arsitektur Sistem](docs/06_SYSTEM_ARCHITECTURE.md) dan [Infrastruktur Cloudflare](docs/11_CLOUDFLARE_INFRASTRUCTURE.md) untuk detail lebih lanjut.

---

## Prinsip Keamanan Medis & Privasi

iSehat **bukan** pengganti dokter dan **tidak** memberikan diagnosis atau resep.

- **AI-assisted, bukan AI-diagnosis**: setiap nilai yang diekstrak AI harus dikonfirmasi manual.
- **Rule-first**: aturan severity deterministik mengambil alih atas output AI mana pun.
- **13-detector safety runtime**: setiap output medis AI diperiksa sebelum ditampilkan.
- **3 mode operasi**: standar, proaktif, dan super-aktif (dikontrol admin).
- **Berbagi berbasis persetujuan**: akses caregiver memerlukan persetujuan eksplisit pengguna.
- **Minimisasi data**: hanya data yang diperlukan yang dikumpulkan dan disimpan.

Lihat [AI Safety Model](docs/10_AI_SAFETY.md) dan [Security Model](docs/09_SECURITY_MODEL.md).

---

## Status Produk & Roadmap

| Fase | Status |
|---|---|
| Core health logging (Sprint 1–4) | Live / Private Beta |
| Foundation, RBAC, billing (Sprint 5) | Private Beta |
| AI infrastructure, cycle, hydration (Sprint 5A–5E) | Private Beta |
| AI Clinical Copilot (Sprint 6) | Dalam Pengembangan Aktif |
| WhatsApp AI companion (Sprint 6G) | Dalam Pengembangan Aktif |
| Hardening + release gate (Sprint 6I) | Direncanakan |

Detail lengkap: [Roadmap and Status](docs/14_ROADMAP_AND_STATUS.md).

---

## Peta Dokumentasi

| Dokumen | Tujuan |
|---|---|---|
| [Documentation Index](docs/00_DOCUMENTATION_INDEX.md) | Pusat navigasi dokumen |
| [Product Vision](docs/01_PRODUCT_VISION.md) | Visi, misi, value proposition |
| [Public PRD](docs/02_PUBLIC_PRD.md) | Kebutuhan produk |
| [Public SRS](docs/03_PUBLIC_SRS.md) | Kebutuhan perangkat lunak |
| [Feature Catalog](docs/05_FEATURE_CATALOG_AND_STATUS.md) | Matriks status fitur |
| [System Architecture](docs/06_SYSTEM_ARCHITECTURE.md) | Diagram arsitektur |
| [Technology Stack](docs/07_TECHNOLOGY_STACK.md) | Stack teknologi per komponen |
| [AI Safety Model](docs/10_AI_SAFETY.md) | 13-detector safety runtime |
| [Cloudflare Infrastructure](docs/11_CLOUDFLARE_INFRASTRUCTURE.md) | Penggunaan 14+ layanan Cloudflare |
| [Test Strategy](docs/13_TEST_STRATEGY.md) | Test pyramid, 283 safety tests |
| [Roadmap and Status](docs/14_ROADMAP_AND_STATUS.md) | Fase rilis |
| [Screenshot Manifest](docs/16_SCREENSHOT_MANIFEST.md) | Semua screenshot produk |
| [Reviewer Guide](docs/17_REVIEWER_GUIDE.md) | Panduan cepat 5–10 menit |

---

## Ringkasan Komponen

- [Public Website](docs/components/site/README.md) — marketing, SEO, konversi (Astro SSG)
- [Core Web App](docs/components/web/README.md) — React SPA + PWA untuk pengguna akhir
- [Content Engine](docs/components/content/README.md) — alat editorial/admin internal

Dokumentasi source-code detail (PRD, kontrak API, arsitektur) disimpan di repositori privat dan dapat diberikan kepada reviewer kualifikasi di bawah NDA.

---

## Kontak Founder & Bisnis

- **Email bisnis**: ceo@isehat.biz.id
- **Website**: https://isehat.biz.id
- **Aplikasi**: https://app.isehat.biz.id
- **Instagram**: https://www.instagram.com/isehatapp/
- **Bot Telegram**: https://t.me/iSehatApp_bot

---

## Batasan Repositori Publik

Repositori ini adalah **repositori dokumentasi publik**. Bukan repositori perangkat lunak open-source.

- **Tidak ada source code** — source code produksi untuk sembilan komponen tetap privat.
- **Tidak ada konfigurasi infrastruktur** — tidak ada config worker, binding names, atau internal ID.
- **Tidak ada skema database** — tidak ada nama tabel, migrasi, atau SQL.
- **Tidak ada implementasi API** — tidak ada endpoint paths, format request/response, atau route internal.
- **Tidak ada secrets** — tidak ada API keys, tokens, atau credentials.
- **Tidak ada data user** — tidak ada personal health information.

Lihat [Public/Private Boundary](docs/19_PUBLIC_PRIVATE_BOUNDARY.md) untuk daftar lengkap.

---

## Lisensi

Repositori ini dilisensikan di bawah custom documentation notice. Lihat [LICENSE.md](LICENSE.md) dan [NOTICE.md](NOTICE.md) untuk detail. Source code, merek, desain, dan implementasi iSehat tetap proprietary dan tidak dilisensikan untuk reproduksi atau penggunaan tanpa izin tertulis.
