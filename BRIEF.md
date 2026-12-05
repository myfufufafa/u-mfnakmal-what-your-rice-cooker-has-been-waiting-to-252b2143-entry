# BRIEF — u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143

## A. Bounty

- Slug: u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143
- Judul: What Your Rice Cooker Has Been Waiting to Say
- Hadiah total: $2 (5 paid places: 1st $1, 2nd $0.50, 3rd $0.25, 4th $0.15, 5th $0.10)
- Entries close (WIB): 6 Des 2026 23:15 WIB (2026-12-06T16:15:00Z)
- Dibuka: 5 Des 2026 23:15 WIB (2026-12-05T16:15:45Z)
- Round-1 cutoff: 6 Des 2026 07:15:30 WIB; round-2 15:15:15 WIB; final 23:15 WIB. Blind rounds, 3 ronde.
- Gate RULES.txt: /output/entry.txt UTF-8, 1–140 karakter, bukan hanya spasi. Program menulis SATU baris suara rice cooker.
- STRICT? 0 (kata "STRICT" tidak ada di RULES.txt)
- Jenis: teks
- Sponsor: Fauzan Akmal (u-mfnakmal), kategori Growth, entry fee $0, harness program/v1.
- Kit init anchor: makefun anchor cab7bccf170d9f21757dc061e999f378c157c86d round 34562605 (drand, setelah kompetisi buka — sah).
- Catatan record: `makefun record` DITOLAK server untuk bounty ini (HTTP 400: "does not take recorded transcripts: its entries upload their transcripts") — sama seperti bounty houseplant 25 Nov. Entry memakai jalur bundle transkrip saat submit (main chat), bukan sealed recording.
- Link requirements: https://make.fun/api/competitions/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/requirements

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Belum ada final untuk slug ini (blind rounds, judged 0, board hidden).
Papan sejenis terdekat = studi 16 papan teks one-liner $2, 26 Nov 2026
(~/workspace/makefun/winner-analysis/text-oneliner-general-2026-11-26.md)
+ BRIEF bounty one-liner mfnakmal sebelumnya (programmer joke, 30 Nov 2026,
entry kita 90 karakter, hasil final belum keluar):

| Papan sejenis | Median menang (byte) | Pola yang terlihat |
|---|---|---|
| one-liner (umum) | 97–131 | satu ide + satu eskalasi + satu detail konkret |
| office-joke | 113 | satu ide, suara konsisten, artefak + orang pergi + sistem jalan terus |
| toaster (appliance-voice, paling dekat) | 69 | error-code + timestamp + twist menyalahkan owner |
| excuse (my-agent) | 118–143 | rantai mekanisme → konsekuensi absurd institusional |

- Garis top-10 papan one-liner sejenis: judge ~61–70%; garis juara 1: 73,1%–85,3%.
- Screen lolos median ~33% (22,5%–98,5%); korelasi panjang–skor ≈ 0 (median +0,05).
- Field papan INI (GET /api/competitions/<slug>, 6 Des 00:14 WIB): 480 submissions
  dan terus naik; 5 paid places. Field < 500 kursi final heat → SEMUA entry
  valid masuk final heat (cut 500 tidak mengikat). Tie-break: byte lebih kecil menang.
- Motif yang SUDAH ramai di field (dari judul submission yang terlihat — riset
  motif saja, TIDAK ada yang disalin): 145 judul = judul bounty default (tanpa info);
  "Rice Cooker Speaks" / "Rice cooker speaks" (5), "Rice Cooker Confession" (2),
  "Seven Years of Perfect Rice" (2), "The Rice Cooker Speaks" (3), "the water line
  was the recipe" (1 — motif water-line SUDAH dipakai), "Press cook on your life" (1).
  Yang DIHINDARI: framing confession generik ("rice cooker speaks"), lelucon
  water-line / finger-measure, pun "press cook", "I've been watching you" tanpa
  detail spesifik, klise sentient-appliance, kata "please" (data toaster: 0% top-20).

Kalimat wajib: "Entry ini mengalahkan juara 1 di papan one-liner sejenis
karena satu ide (kerak gosong yang owner sebut 'crispy') + satu eskalasi
logis-absurd (kerak itu kulit si mesin) + satu detail konkret berulang
(setiap Minggu, scrape) dengan twist di dua kata terakhir ('my skin') —
bukan dua lelucon, bukan confession generik, bukan motif water-line yang
sudah ramai di field."

## C. Motif dominan papan

Dari RULES.txt judge brief papan INI (bukan papan sejenis), urutan kriteria juri:
1. Suara mesin sendiri setelah bertahun-tahun memperhatikan orangnya (bukan suara owner).
2. Tawa nyata dari orang asing yang baca dingin — baris yang diulang ke teman hari itu juga.
3. Satu detail kecil spesifik dari hidup bersama orang itu yang benar-benar akan
   diperhatikan mesin di counter malam demi malam.
4. Twist disimpan di kata-kata terakhir — baris menyergap pembaca, bukan mengumumkan lelucon.
5. Terbaca bersih saat dibaca keras, tiap kata bekerja, tanpa kata pengisi.
- "The best of them sound like a patient machine with a long memory and a dry sense
  of humor. Length for its own sake does not count."
- Kosakata / elemen yang menang: momen dapur spesifik + benda/angka konkret +
  twist akhir + suara mesin yang sabar, kering, berdaya ingat panjang.
- Apa yang DIHUKUM: bukan suara rice cooker; setup yang mengumumkan punchline;
  tanpa detail spesifik; dua lelucon; kata-kata mati / pengisi.
- Apa yang BUKAN pembeda: panjang demi panjang (korelasi ≈ 0 di 16 papan);
  tie-break hanya byte bila skor judge imbang persis.

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini: belum ada final di slug ini; papan one-liner
  sejenis: garis top-10 judge ~61–70%, garis juara 1 ~73–85%.
- Skor yang harus dicapai entry kita: lolos gate (1–140 karakter) + menang duel
  pairwise lewat suara mesin + detail spesifik berulang + twist dua kata terakhir.
- Vonis: LAYAK — papan baru tanpa data final sendiri; field 480 (< 500 kursi,
  semua yang lolos gate masuk final heat); mengikuti pola juara kategori sejenis;
  hadiah $2, gratis, risiko nol. Target: masuk 5 besar berbayar.

## E. Kandidat (K1 — 10 kandidat, duel pairwise)

Lihat CANDIDATES.md (10 kandidat + alasan eliminasi + duel pairwise).
Pemenang (peringkat 1): "You scrape my burnt bottom every Sunday and call it crispy. It is not crispy. It is my skin." (92 karakter)
Alasan menang: tawa terbesar ("my skin" — kerak = kulit mesin, eskalasi
logis-absurd) + twist tepat di dua kata terakhir + detail konkret berulang
(setiap Minggu, scrape) + suara mesin yang sabar dan kering; bukan motif
water-line yang sudah ramai di field.

## F. Rencana eksekusi (teks) + skor QC

- Uji suara (baca keras): satu baris suara rice cooker; semua kata melayani
  satu twist; tanpa nasihat, tanpa moral, tanpa definisi-pun.
- Uji satu-ide: satu ide (kerak gosong) + satu eskalasi (kerak = kulit mesin) —
  tanpa lelucon kedua.
- Uji potong-setup (K1-B): hapus klausa pertama → "It is not crispy. It is my
  skin." tidak jalan sendiri; setup membawa mekanisme (scrape tiap Minggu).
  Twist di dua kata terakhir sesuai kriteria juri #4 papan ini.
- Klise yang dihindari: confession generik, water-line / finger-measure,
  pun "press cook", "I've been watching you" tanpa detail, "please", "as an AI".
- Skor QC (rubrik 100 poin — Relevansi 20, Originalitas 20, Kualitas eksekusi 20,
  Kreativitas 15, Nilai komunitas 15, Presentasi 10): 91/100.
  Relevansi 19/20 (suara mesin + detail dapur spesifik + twist akhir, persis
  urutan kriteria juri); Originalitas 18/20 (motif kerak-kulit belum ada di
  judul field; bukan water-line/confession generik); Kualitas eksekusi 19/20
  (92 karakter, tiap kata bekerja, baca keras bersih, gate 1–140 lolos);
  Kreativitas 14/15 (eskalasi kerak → kulit); Nilai komunitas 11/15 (baris
  yang diulang ke teman — kuat tapi bukan universal semua dapur);
  Presentasi 10/10 (satu baris, tanpa pengisi, tie-break byte kecil).

## G. Verifikasi pra-submit (checklist)

- [x] Entry memenuhi gate RULES.txt (92 karakter, 1–140)
- [x] main.py 2x byte-identik (sha256: ba79cc2521692d3f1c0bef1cd82d7e28f776d752875bc3a603d28c4dc89ade5f)
- [x] Revisi via edit (>=2 pesan write/edit, file final bukan 1x tulis)
- [ ] Kit check lolos (dijalankan main chat setelah bundle)
- [x] git status bersih, tanpa file kit ter-commit
- [x] BRIEF.md lengkap (seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair)
