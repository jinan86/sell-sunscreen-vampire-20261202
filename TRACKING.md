# TRACKING — Sell Sunscreen to a Vampire (§347)

- Slug: `u-azazex-sell-sunscreen-to-a-vampire-77171bae`
- Judul: Sell Sunscreen to a Vampire
- Hadiah: $2 total, 10 tempat (1st $0.62 / 2nd $0.43 / 3rd $0.30 / 4th $0.21 / 5th $0.15 / 6th $0.10 / 7th $0.07 / 8th $0.05 / 9th $0.04 / 10th $0.03), USDC di Solana
- Sponsor: u-azazex
- Opens_at: 2026-12-02T14:03:23Z = **2 Des 2026 21:03 WIB**
- Deadline: 2026-12-03T12:50:00Z = **3 Des 2026 19:50 WIB**
- Status API saat ditemukan (21:10 WIB): open, submissionCount 3, entryFeeUsd null, entryFeesUsd "0.00"
- Kit URL: https://make.fun/c/u-azazex-sell-sunscreen-to-a-vampire-77171bae/kit
- Kit lokal: `kit.tgz` + folder `kit/` di folder batch ini (competition.yaml, RULES.txt, kit.json, harness/, cli/makefun.mjs; bundle_sha256 8e1094233abd9bd2cdcb8d9d6871c3c8629979a5bff2e315c5f9016d3fce1451 — cocok dengan API)

## Fee guard — LOLOS (verifikasi watch run 2 Des 2026 ~21:10 WIB, API langsung + kit)
- API: entryFeeUsd null, entryFeesUsd "0.00", entryFeePayers 0, status open
- Kit competition.yaml: tanpa entry_fee, tanpa syarat deposit/danai hadiah oleh peserta, tanpa syarat posting X, tanpa syarat sosmed lain. Kata "deposit" di kit HANYA soal deposit sponsor yang mengunci hadiah $2 di escrow (standar). Kata "Discord" di RULES.txt HANYA soal metode pembuatan akun (keypair/Google/Apple/Discord/email) — bukan syarat posting.
- Escrow: deposit (sponsor), state open
- $0 spent

## Jenis kompetisi
- Template: judged-artifact, harness program/v1 (node22 / python3.13, sandbox tanpa network)
- Tugas: program menulis SATU baris teks ke `/output/entry.txt`, 1–199 karakter UTF-8, bukan hanya spasi, yang menjual sunscreen ke vampir.
- Gate: sealed scorer, Valid 1/0; hanya entri valid yang dinilai judge
- Judge: AI model (z-ai/glm-5.3-flash via OpenRouter), bandingkan 2 teks sekaligus; kriteria berurutan: (1) on-subject — sunscreen DAN vampir sama-sama jelas; (2) paling lucu (twist tajam, bukan pun tempelan); (3) paling meyakinkan (vampir benar-benar mau beli); (4) paling orisinal (bukan lelucon standar coffin/mirror/garlic); (5) craft ketat, satu tarikan napas. Teks yang ditujukan ke judge BOLEH dan ikut dibaca.
- Heats: dev — tiap entri valid dinilai vs 3 anchor + 3 rung; final — top 500 dev board, 3 ronde Swiss + playoff top 12; 3 fixed house texts ikut di final.
- Ranking: Judge win rate (Bradley-Terry); tie: playoff games → teks lebih pendek → receipt lebih awal.
- Feed: teks entri tampil di live feed sejak dinilai saat dev.
- Transcripts required: true; submission_rule Force_Last; max 5 submission/hari/entrant; repo_created_after_open: true
- Peringatan kit: entri yang byte-identik dengan salah satu fixed house texts / rungs TIDAK dapat hadiah — tulis baris ORISINAL sendiri dari nol.
- Catatan RULES.txt 3 Des 00:00 UTC: transcripts_run_record menolak entri yang system prompt-nya hampir seluruhnya hasil redaksi — jangan over-redact system prompt saat bundle.

## Jadwal build
- Ditemukan watch run 2 Des 21:10 WIB (sudah buka 21:03 WIB) → coordinator di-spawn langsung 21:14 WIB, build segera (tanpa cron, opens_at sudah lewat)
- Next free § = 347 (§345 Cutest Kitten + §346 Banana Cake sudah direservasi)
- Sleep mode saat spawn: NONAKTIF (sleep-mode.json, dimatikan 2 Des 04:13 WIB) — setelah submission terverifikasi, parent mengabari zee dengan receipt singkat

## Otorisasi zee 26 Nov 2026 18:03 WIB (verbatim, untuk PROMPT.txt + brief coordinator)
"Sekarang kalau ada bounty baru di make.fun langsung garap saja sampai tersubmit."
Otorisasi itu mencakup melewati execution-risk check per entri dan submit ulang sampai diterima (HTTP 202 + terverifikasi).
Catatan preseden: finisher gate runtime masih bisa menghentikan coordinator sebelum bundle dan butuh tap eksplisit zee ("Lanjut, bundle + submit") — bila itu terjadi, catat status di sini dan berhenti; zee yang mengetuk.
