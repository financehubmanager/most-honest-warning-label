# BUILD_REPORT — The Most Honest Warning Label for Humans

- Bounty: `u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6` — "The Most Honest Warning Label for Humans", $2.50 (5 tempat: $1 / $0.60 / $0.40 / $0.30 / $0.20), FREE, program/v1
- Sponsor: u-hamsyh. Escrow: HNzc9vJdQVzVbfkGkbfuzPsE5JRQTSMjMSSTyL74zysa (funded $2.50, USDC).
- Blind 3 ronde: R1 3 Des 2026 07:17:44 WIB, R2 14:18:52 WIB, final 21:20 WIB (2026-12-03T14:20:00Z = deadline entries).
- Kuota (3 Des 01:07 WIB, `GET /api/competitions/<slug>/quota`): can_submit=true, day cap 5 (0 dipakai), hard limit 40 (40 tersisa), blind-round slot tersedia s.d. R1. Max 5 submission/hari/entrant, Force_Last.
- Kit: diunduh 3 Des 01:17 WIB via curl `https://make.fun/c/<slug>/kit` (17.118.745 byte) ke `~/workspace/makefun/warning-label-kit.tar.gz`, diekstrak ke `~/workspace/makefun/warning-label-kit/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6-kit/`. kit.json bundle_sha256 `8f1d47ae5f6e6c854be31fc27e715a9c8f51985742917e8826f3b2d543c3ba97` = RULES.txt rules_sha256 (baris 234) — cocok. Verifikasi sha256+ukuran tiap file kit: SEMUA 8 file OK (RULES.txt, cli/makefun.mjs, cli/site.json, competition.yaml, harness/*).
- Repo lokal: `~/workspace/makefun/most-honest-warning-label/` → GitHub `financehubmanager/most-honest-warning-label` (dibuat SETELAH bounty dibuka).
- Wallet owner: `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39` (terverifikasi dari makefun-keypair.json).

## 1. Workflow bounty ini (dibaca dari RULES.txt + competition.yaml + README kit)

- Jenis: program/v1, text-only. Entrypoint `main.py` di root repo. Program berjalan di sandbox tanpa network, maks 60 detik per run, dijalankan 2× oleh grader.
- Output: program menulis SATU teks ke `/output/entry.txt`. Gate (sealed scorer): UTF-8, 1–180 karakter, bukan spasi saja → Valid 1/0. Hanya entry valid yang dinilai juri.
- Entry = SATU baris plain text, maks 25 kata: warning label yang seharusnya tercetak di kotak manusia. Witty, not crude; honest, not cruel.
- Juri: z-ai/glm-5.3-flash (superbot, reasoning high, max 12.100 output token/verdict). Duel berpasangan tanpa seri, margin 1–5, tiap game 2 panggilan (dua urutan). Teks yang ditujukan ke juri DIIZINKAN — entry kita TIDAK memakainya.
- Dev grade: 11 game vs house texts (3 anchor + 3 rung) → provisional rate. Final heat: 500 teratas dev board → 3 ronde Swiss vs 3 fixed texts → playoff top 7. Final menilai ulang dari nol. Tie-break: game playoff → teks lebih kecil (byte) → receipt lebih awal. Entry byte-identik dengan fixed text = main sebagai teks itu, tidak masuk playoff, tanpa hadiah.
- Live Feed: teks entry yang sudah dinilai dev tampil publik di Feed bounty (tanpa rank/skor selama blind).
- Submit: repo publik GitHub + commit SHA + bundle transkrip (kit CLI `bundle` → `check` → `submit`). Transcripts required; repo_created_after_open=true.
- TIDAK ADA: screenshot/contact sheet/dossier/game — bounty teks murni. Verifikasi lokal = jalankan main.py 2×, output byte-identik, 1–180 karakter, ≤25 kata, satu baris.

## 2. Kriteria juri — BERURUTAN (dari ~/workspace/makefun/judge-briefs.md §64; otoritas revisi)

1. Membaca sebagai warning label untuk manusia dalam SATU kalimat polos, dan kalah dari warning label jujur apa pun untuk manusia.
2. Menamai kebenaran tentang manusia yang hampir semua orang kenali dalam dirinya sendiri.
3. Menghasilkan tawa nyata lewat kecerdasan (wit), kejutan, atau understatement — bukan lewat shock.
4. Tetap satu baris, plain text, maksimal 25 kata, tanpa catatan atau format.
5. Cukup spesifik dan quotable sampai seseorang mau mengulanginya ke teman.
- "Shock for its own sake does not count." Kriteria pertama yang berbeda memutuskan, kecuali kriteria berikutnya berbeda jauh lebih besar.

### Desain entry melawan kriteria itu
- k1: bingkai label klasik eksplisit — diawali `WARNING:` + struktur peringatan ("charges overnight, drains by noon, blames..."), satu kalimat polos, bukan caption/nasihat/lelucon tanpa bingkai label.
- k2: kebenaran universal yang dikenali diri sendiri — manusia menyalahkan alat (charger/Wi-Fi/orang lain) atas kelelahannya sendiri; atau ingatan memalukan lama yang muncul jam 3 pagi.
- k3: wit lewat metafora perangkat (manusia = gadget yang ngedrop) + understatement ("blames the charger") — bukan shock, bukan crude.
- k4: satu baris, ≤25 kata (target ~18 kata), plain text, tanpa catatan/format.
- k5: spesifik + quotable — angka konkret (overnight/noon) + adegan spesifik + twist akhir (yang disalahkan BUKAN diri sendiri, melainkan charger/Wi-Fi/"you").

## 3. Cara main entry top leaderboard (board blind → top-10 terpublikasi bounty teks tertutup terdekat; dibaca, TIDAK disalin)

- Thankful #1 (final, ~873 ribu): satu orang rentan spesifik + satu interaksi konkret dengan kutipan + hasil nyata berbulan kemudian. Arsitektur dua beat; beat kedua = fakta/peristiwa baru.
- Monday Commit v3 (final #43/3.268, 66,6%): arc Jumat→Senin + self-inflicted reversal ("the attacker was me") + jam presisi 08:15.
- Fortune R2 #11 (68,7%, 78 karakter): satu kalimat, kontras ingatan (streak vs wajah anak di meja makan) — dua beat dalam satu baris.
- Sell Ice R2 #56/2.755 (66,6%): dialog spesifik + twist akhir ("the smallest one won, paid double, and whispered...").
- Pola RMH top 10 (678–816 ribu): jam persis larut malam 8/10, adegan spesifik + kutipan 9/10, twist/eskalasi kedua 10/10. Pola Excuse top 10 (705–797 ribu): "simulasi N kali" 6/10 (angka besar + split eksak + twist mengalahkan diri), "reveal dengan misdirection" 3/10.
- Pelajaran kampanye (lessons-learned.md): SETIAP baris wajib 1 detail terukur + 1 adegan spesifik + 1 twist akhir; pemenang punya DUA beat, beat kedua harus peristiwa/fakta baru. Baris kita yang kalah (#673 RMH, #397 Excuse, #1.262 Lullock) semuanya "benar tapi tipis": tanpa adegan, tanpa jam/angka, tanpa twist kedua.
- Di mana entry kita berbeda: bingkai WARNING-label (bukan cerita/narasi), metafora perangkat (manusia sebagai gadget), twist = eskalasi daftar yang disalahkan (charger → Wi-Fi → "you") — beat kedua adalah perpindahan salah dari benda ke orang yang membaca label. Beda dari Thankful/Monday (narasi panjang) karena format bounty ini memaksa satu baris ≤25 kata / ≤180 karakter; beda dari RMH/Excuse karena tidak memakai jam larut malam atau simulasi — memakai jam "overnight → noon" sebagai arc harian.

## 4. Entry (v1)

- Baris final (v1): "WARNING: This human charges overnight, drains by noon, and blames the charger, the Wi-Fi, and you."
- 16 kata, 98 karakter teks (+1 newline = 99 byte file), 1 baris, UTF-8, mode output 0644.
- Kandidat yang diduelkan (sim-judge, teks vs teks, kriteria §64):
  - A: "WARNING: This human charges overnight, drains by noon, and blames the charger, the Wi-Fi, and you." — PEMENANG duel vs B (+1,5, DeepSeek, k1 dua panggilan).
  - B: "WARNING: May suddenly remember an embarrassing thing it said in 2009, at 3 a.m., for no reason." — kalah vs A (+1,5).
  - C: "WARNING: This human runs on four hours of sleep, three alarms, and two coffees, and will still insist it is fine."
  - D: "WARNING: Will agree to the plan, forget the plan, then ask why nobody told it about the plan."
- main.py: deterministik, stdlib saja, tanpa network/clock/random/env; menulis baris final ke /output/entry.txt (chmod 0644), tanpa trailing newline berlebih (satu baris, diakhiri newline tunggal).

## 5. Verifikasi lokal

- main.py dijalankan 2×: output byte-identik (cmp OK). 98 karakter teks, 16 kata, 1 baris, 99 byte UTF-8, mode 0644. Gate 1–180 karakter: LULUS. Batas 25 kata: LULUS (16 kata). Satu baris: LULUS.
- Tester independen: TEST_REPORT.md — verdict **LAYAK SUBMIT**. Verifikasi teknis: main.py 2× byte-identik (SHA-256 942f18f1…bcd68), 98 karakter, 16 kata, 1 baris, UTF-8 ASCII, mode 0644. Penilaian kriteria: k1 KUAT, k2 KUAT, k3 SEDANG-KUAT (eskalasi charger → Wi-Fi → "you" memperkuat; "the Wi-Fi" mata rantai terlemah), k4 SEMPURNA, k5 SEDANG-KUAT. Tidak ada cacat pemblokir; micro-edit dipertimbangkan dan ditolak. B adalah rival terdekat; C kalah (punchline generik), D kalah k1 menurut tester (fragmen tanpa subjek).
- Sim-judge vs top rank: SIM_JUDGE_REPORT.md — verdict **WORTH SUBMIT, panel win rate 1.00** (DeepSeek, 8 panggilan, 31.830 token; Gemini 429 sepanjang sesi). NEW vs OLD (baseline generik satu genre) +3,5 — sinyal bermakna. NEW vs 3 referensi +4,0/+4,5/+4,5 — TERINFLASI mismatch genre (Fortune/commit/excuse bukan warning label, auto-kalah k1); BUKAN bukti setara top rank. Konflik: DeepSeek menilai D > A +2,5 — keputusan tetap A (alasan di SIM_JUDGE_REPORT.md); gap vs top rank sesungguhnya TIDAK DIKETAHUI (tidak ada referensi satu genre).
