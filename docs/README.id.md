<div align="center">

# 🎮 Offline Game Revival

### Skill agen AI yang menghidupkan kembali game mobile yang servernya sudah ditutup — sepenuhnya offline, di ponsel sungguhan.

**Server boleh mati, tapi game jangan ikut mati.**

[English](../README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Русский](README.ru.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-8A2BE2)
![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-D97757)
![Engines](https://img.shields.io/badge/engines-Unity%20%7C%20LayaAir%20%7C%20Cocos%20%7C%20AIR%20%7C%20WebGL-2ea44f)
![License](https://img.shields.io/badge/license-MIT-blue)
[![GitHub stars](https://img.shields.io/github/stars/Cynthia-wlan9509/offline-game-revival?style=flat&logo=github&label=stars&color=f5c518)](https://github.com/Cynthia-wlan9509/offline-game-revival/stargazers)

</div>

---

Setiap tahun, ratusan game mobile ditutup. APK-nya masih ada di ponsel para pemain, tetapi tanpa server ia tidak bisa login, tidak bisa memuat save, tidak bisa apa-apa. Bertahun-tahun cerita, karakter, dan kenangan pun tak lagi terjangkau.

**Offline Game Revival** adalah panduan yang sudah teruji di lapangan, dikemas sebagai [Agent Skill](https://docs.claude.com/en/docs/claude-code/skills). Arahkan agen coding Anda (Claude Code dan agen lain yang membaca `SKILL.md`) ke APK sebuah game yang sudah mati, dan ia tahu cara mengubahnya menjadi **edisi kenangan yang berdiri sendiri**: pasang APK, mainkan seluruh game — tanpa jaringan, tanpa root, tanpa PC, tanpa injeksi saat runtime.

Semua ini saya temukan sendiri. Awalnya saya sama sekali tidak paham pengembangan game dan tidak pernah membaca satu tutorial pun; sejak hari pertama saya hanya meminta ke AI (Claude, DeepSeek, GPT-6 Astra) dan menyuruhnya mengulang kalau hasilnya belum sesuai keinginan saya. Jadi wajar saja kalau ada bagian yang sama atau berbeda dengan penjelasan orang lain. Cara menilai, alur kerja, dan jebakan yang ditulis di sini semuanya berasal dari coba-coba saya sendiri pada beberapa game sungguhan.

**Sampai sekarang: 25 game**, yang servernya sudah atau akan segera ditutup, di atas Unity + Lua, Unity Mono / SLua / uLua, Unity IL2CPP (+ xLua / SLua), HybridCLR, LayaAir, Cocos (JS / Lua / LuaJIT), Adobe AIR, NeoX (Python), Unity WebGL / H5, dan Kotlin native + Live2D — game cerita dan kencan, game kartu, game koleksi monster, satu game xianxia, satu game teka-teki cerita, satu game chat dengan karakter AI, dan lainnya. Daftar lengkapnya ada di [Terbukti pada game sungguhan](#-terbukti-pada-game-sungguhan).

## ✨ Isinya

| | |
|---|---|
| 🔍 **Recon** | Membongkar APK, menemukan lapisan logika yang sebenarnya (Lua / JS / C# hasil transpile), serta mengidentifikasi enkripsi dan pemeriksaan integritas resource. |
| ⚡ **Triase lebih cepat & recon yang lebih tangguh** *(baru)* | Jawab "bisakah diselamatkan?" dengan cepat: pasang APK asli di emulator yang sudah di-root, putuskan jaringan, lalu cold start. Jika layar login tampil utuh, berarti game dan asetnya ada dan hanya lapisan login yang menghalangi. Untuk asset bundle yang hanya satu bagiannya dienkripsi, tentukan jendela enkripsi yang tepat blok demi blok. Mini-game yang aturannya sepenuhnya ada di klien dijalankan headless di PC, sehingga setiap level bisa diperiksa sekaligus. Lihat [`recon.md`](../skills/offline-game-revival/references/recon.md) dan [`playtest.md`](../skills/offline-game-revival/references/playtest.md). |
| 🧩 **Patching dengan anchor yang diverifikasi** | Satu titik masuk build. Setiap penggantian kode memverifikasi anchor-nya — jika paket aslinya berubah, build akan *gagal dengan keras* alih-alih diam-diam merilis patch yang rusak. |
| 🖥️ **Server palsu lokal** | Mencegat lapisan HTTP/JSON dan menjawab ratusan endpoint dari save lokal. Dilengkapi metodologi untuk memetakan siapa pemanggil tiap endpoint dan apa yang dibacanya, lalu menghasilkan nilai default yang aman. |
| 📦 **Repack & tanda tangan ulang** | Menghitung ulang checksum cache engine, membangun ulang tabel resource, zipalign, lalu menandatangani. Termasuk algoritma checksum cache hasil reverse engineering dan patch loader untuk LayaAir native. |
| ✅ **Akseptansi di perangkat** | "Layar bisa terbuka" ≠ "berfungsi". State harus benar-benar berubah dan bertahan setelah cold restart. Pengujian berbasis tutorial: ikuti langkah panduan bawaan game dengan ketukan sungguhan. |
| 🛡️ **Rilis yang aman** *(baru)* | Sebelum merilis, pasang build publik sebelumnya, mainkan sebuah save, upgrade di atasnya, lalu bandingkan save kunci demi kunci. Saat memasang di ponsel milik pengguna sendiri, cadangkan save terlebih dahulu dan bandingkan byte demi byte sesudahnya. Ganti nama paket agar edisi kenangan terpasang berdampingan dengan aplikasi resminya. Lihat [`verify.md`](../skills/offline-game-revival/references/verify.md) dan [`patch.md`](../skills/offline-game-revival/references/patch.md) (bagian 5). |
| 🎞️ **Penyelamatan data dari screenshot & rekaman layar** *(baru)* | Angka di sisi server (harga toko, rate gacha, hadiah, stat kartu) ikut hilang bersama server. `scripts/harvest.py` mengubah **puluhan GB screenshot dan rekaman layar pemain** menjadi beberapa ratus KB teks yang sudah dikategorikan — keyframe → penghapusan gambar yang nyaris kembar → OCR lokal → pengelompokan per layar — **sepenuhnya offline, nol token** — lalu `scripts/llm_structure.py` memprosesnya secara batch lewat DeepSeek / OpenAI / Qwen / Kimi / Ollama lokal dan menggabungkannya menjadi JSON + CSV. |
| ⏩ **Uji perjalanan waktu** *(baru)* | `scripts/timewarp` menjalankan server palsu Anda di sandbox dengan jam virtual: percepat beberapa hari, restart aplikasi, dan **audit setiap hadiah** — jika respons bilang "+50 gem" tetapi save tidak berubah, tes gagal. Simulasikan 30 hari bermain dalam satu detik dan lihat di hari ke berapa tiap gerbang bisa dilewati. Nol dependensi. |
| 🤝 **Agen apa pun, model apa pun** *(baru)* | Bekerja dengan Claude Code, Codex, Cursor, Copilot, OpenCode, Gemini CLI… lewat `SKILL.md` + `AGENTS.md`. Dilengkapi peran sub-agen (scout / worker / verifier) agar model mahal yang mengambil keputusan dan model murah yang mengerjakan pekerjaan kasarnya. Tidak punya agen sama sekali? Tempel `prompts/chat-playbook.md` ke DeepSeek / ChatGPT lalu jalankan perintah yang diberikannya. |
| 🚦 **Kickoff → batch → QA independen** *(baru)* | Untuk proyek besar yang berjalan berhari-hari tanpa diawasi: lembar pra-otorisasi dua menit di awal, lalu satu batch dalam satu waktu dengan batas waktu ketat (dua putaran probe atau 45 menit tanpa kemajuan → catat lalu lanjut), dan pemeriksaan akhir oleh sesi terpisah yang tidak percaya pada "semua hijau" dari jalur pengembangan: hasil lulus yang terlalu optimistis diturunkan, setiap tombol ditelusuri, pertempuran dimenangkan *dan* dikalahkan lalu dicocokkan dengan catatan, proses dimatikan paksa di tengah transaksi, 10 hari virtual, lalu data bersih + folder hot-update kosong + jaringan mati, boot dingin dua kali. Template untuk lembar pra-otorisasi, serah terima, matriks progres, dan daftar bug sudah disertakan. |
| 🧭 **Jalur per engine** *(baru)* | Satu halaman per arsitektur: Unity IL2CPP tanpa lapisan skrip (server Python loopback tertanam di proses yang sama), Unity Mono / ET / HybridCLR (server C# di dalam paket), Cocos JS / Lua / LuaJIT + Protobuf (loopback di memori, Activity tipis yang mengambil alih), Unity WebGL / klien mikro H5 (H5 dulu, bungkus terakhir, DLL asli sebagai worker pertempuran yang terus berjalan), Adobe AIR + AS3 (server AS3 di dalam paket, di balik satu-satunya pintu masuk pengiriman). |
| 🧰 **Skrip recon & pengaman** *(baru)* | Hanya memakai pustaka standar Python: recon APK sekali jalan yang hanya membaca (engine, ABI, batas ZIP32, packer, prefiks UnityFS, selisih manifest), kunci satu perangkat dengan push aman untuk path non-ASCII, sekring anggaran disk yang tidak mengikuti junction, log oracle, penghapusan `INTERNET` tanpa apktool, pengganti entri APK yang menjaga audio tetap tidak terkompresi, dan hook opsional yang memblokir `adb kill-server`, `svc wifi disable`, serta perintah lain yang merusak emulator proyek lain. |
| 📚 **Catatan kegagalan** | Sekitar 360 KB dan sekitar 540 entri jebakan nyata: gejala → akar masalah → solusi. Crash akibat race saat startup, UI yang diam-diam bergeser ke luar layar, objek XHR dari pool yang "teracuni" respons palsu, save yang tidak pernah tertulis ke disk… |

## 🏆 Terbukti pada game sungguhan

Panduan ini disarikan dari proses menghidupkan kembali 25 game mobile komersial yang servernya ditutup (atau akan segera ditutup):

- **Kasus A — Unity + Lua**: build kenangan single-player yang lengkap, diverifikasi di ponsel Android 14 fisik.
- **Kasus B — LayaAir native + JavaScript**: 315 endpoint server diimplementasikan ulang secara lokal, 700+ assertion regresi, dan semua sistem utama (bab cerita, pertarungan, gacha, pet, dating, tower, event) dicoba satu per satu langsung di perangkat.
- **Kasus C — micro client Unity (Mono + SLua)**: APK-nya hanya berisi sekitar seperempat resource game; sisanya didapat dari backup ponsel seorang pemain. Assembly Mono yang setengah terenkripsi, packer, dan server lokal yang seluruhnya ditulis dalam Lua.
- **Kasus D — Kotlin native + Live2D, chat karakter AI**: fitur utamanya, mengobrol dengan karakter, berjalan di LLM pada server penerbit. Sekarang chat diarahkan ke API kompatibel OpenAI milik pemain sendiri atau ke model lokal; kartu karakter dan contoh dialog dari naskah asli game menjaga karakter tetap sesuai perannya. Tanpa model, karakter membalas dengan dialog asli bersuara.
- **Kasus G — LayaAir + protokol sproto koneksi panjang**: seluruh game ada di dalam APK, jadi pekerjaannya ada di sisi server: paketnya membawa skema protokolnya sendiri (400+ request), sistem-sistemnya dibangun ulang secara lokal satu per satu, dengan skrip auto-play yang mengikuti panduan di dalam game lewat ketukan sungguhan untuk menemukan sistem berikutnya yang belum ada. Sebagian besar pelajarannya ada di catatan kegagalan: balasan default kosong yang diam-diam mengunci fitur, penolakan klaim yang menampilkan error tak bermakna kepada pemain, dan "pemain virtual" palsu yang terlihat rusak.
- **Kasus H — game kartu Unity IL2CPP, tanpa lapisan skrip**: runtime Python yang ditanam di proses game itu sendiri berfungsi sebagai server lokal, dengan save SQLite dan halaman web GM. Seluruh 847 protokol, 18 sistem, dan 133 event selesai, ditambah 120 pemain AI yang menjaga kesan "server hidup".
- **Kasus I — micro client Unity WebGL / H5** (APK 237 KB, xianxia): H5 dulu, pembungkus paling akhir. `Hotfix.dll` asli game berjalan sebagai worker pertempuran yang menetap, sehingga seluruh alur utama (990/990) dan 9 tribulasi bisa dituntaskan tanpa mengubah satu rumus pun.
- **Kasus J — Unity Mono / ET Hotfix** (`code.unity3d` + `Hotfix.dll`): server C# di dalam paket; balasan dikirim satu frame kemudian supaya UI tidak mengunci dirinya sendiri.
- **Kasus K — Unity 2021 IL2CPP + HybridCLR**: semua 15,550 bundle membawa header ganda 22 byte — itu prefiks, bukan enkripsi. DLL hot-update yang asli dibedakan dari DLL metadata AOT yang sudah dipangkas.
- **Kasus L — Cocos Creator JS + Pomelo**: skrip XXTEA + gzip, server loopback di memori di dalam paket.
- **Kasus M — Cocos2d-Lua**: Lua dilayani dari dalam paket, dengan hot push 0,3 detik selama pengembangan.
- **Kasus N — Cocos2d-x, dua thread Lua + TCP mentah + protobuf**: lapisan jaringan di-loopback di memori; nilai `int32` negatif dan field default yang hilang diperbaiki di kedua arah.
- **Kasus O — Cocos2d-x 2.x + LuaJIT 2.1 + paket ekspansi 4.2 GB**: terlalu besar untuk satu APK (batas ZIP32), jadi datanya disimpan di luar; Activity baru yang tipis mengambil alih launcher tanpa menyentuh DEX asli.
- **Kasus P — Unity Mono**: pohon override yang datar, bukan rantai patch panjang, patch jangkar Mono.Cecil pada host, dan `INTERNET` dihapus langsung dari manifest.
- **Kasus Q — Unity 2018 IL2CPP + SLua, game teka-teki cerita, dikerjakan tujuh minggu sebelum penutupan**: selagi CDN resmi masih hidup, sebuah CDN lokal menyalinnya file demi file sesuai permintaan game; `libil2cpp` di-patch agar menunjuk ke sana, dan server lokal Python mengirim heartbeat yang ditunggu klien. Cold start offline → login → cerita pembuka → pembuatan karakter → layar utama → bab pertama, diverifikasi di emulator. Sekarang server berjalan di dalam paket, sebuah tes sisi server menelusuri seluruh 790 level, dan ke-18 level khusus sudah diselesaikan di emulator (terhubung ke server yang sama di PC). Masih berjalan.
- **Kasus R — Cocos2d-x + LuaJIT, koleksi monster**: server loopback Lua di memori, nol `INTERNET`; 58 fitur standar, 368 dependensi yang dilacak, 12,331 pemeriksaan regresi Lua; dua kali cold start di emulator yang jaringannya diputus total lolos.
- **Kasus S — Cocos2d-x 3.11 + LuaJIT 2.0.3, koleksi makhluk**: pertempuran dibiarkan di C++ aslinya: 201 butir daftar periksa, 138 diuji di perangkat dengan rekonsiliasi setelah restart; versi awal dan versi akhir sama-sama dihidupkan kembali.
- **Kasus T — Adobe AIR + AS3, penetasan monster dan peternakan**: SWF utama disamarkan sebagai file `.app`; satu pintu masuk pengiriman dicegat, server AS3 di dalam paket, save atomik di Local Store, ekstensi native diganti stub lokal; tiga putaran akseptasi di perangkat.
- **Kasus U — Cocos2d-x 3.6 + LuaJIT 2.0.3, summon dan koleksi**: pertempuran asli dipertahankan, dengan server lokal Lua murni; dari 138 modul, 50 direkonsiliasi di perangkat dan 82 dituntaskan lewat tes di host.
- **Kasus V — Unity 4.6 Mono + uLua**: pertempuran C# asli (13,456 metode) tidak disentuh; 16,048 pemeriksaan di host hijau, bab 1–2 (14 stage) tamat di emulator ARM dan x86, save dimigrasikan saat upgrade.
- **Kasus W — Unity 2018 IL2CPP + xLua, RPG kartu**: UI dan efek pertempuran asli dipertahankan, dengan server Lua di dalam paket dan buku besar lokal; 554/554 rekaman direkonsiliasi, nol koneksi keluar dalam 1,264 sampel jaringan.
- **Kasus X — RPG Cocos Creator 3 dengan pertarungan yang dihitung server, dikerjakan delapan minggu sebelum penutupan**: akun milik pemain sendiri direkam dulu, lalu server dibuat ulang agar siapa pun bisa membuat karakter baru dan bermain dari awal, tanpa jejak akun yang direkam di dalam paket. Aturan adu serangan dicocokkan dengan 396 aksi rekaman dari 23 pertarungan nyata. Lolos uji di emulator tanpa jaringan; tidak dirilis.
- **Kasus Y — engine NeoX dengan skrip Python, pertarungan kartu** (hanya demo offline, dijeda): sekitar 47,000 file skrip dikembalikan menjadi kode sumber; pertarungannya memang sudah berjalan di ponsel, jadi pekerjaannya ada di sisi server. Login palsu → adegan utama → duel dan kelas → level cerita pertama diselesaikan dan tersimpan, di emulator. Hanya metodenya yang ditulis, karena game lain dengan engine ini masih beroperasi.

Satu game lagi dihentikan setelah setengah hari: game intinya baru diunduh setelah pertama kali dibuka, dan unduhan itu ikut hilang bersama servernya.

Kasus A–D, G, Q, X, dan Y ditulis sebagai studi kasus lengkap (sudah dianonimkan) di [`references/`](../skills/offline-game-revival/references). Kasus E dan F dilebur ke dalam file referensi, sedangkan kasus H–P masuk ke halaman jalur per engine (`route-*.md`), alur kickoff / batch / QA, dan catatan kegagalan.

## 🚀 Instalasi

**Claude Code (plugin marketplace)**

```bash
/plugin marketplace add Cynthia-wlan9509/offline-game-revival
/plugin install offline-game-revival@offline-game-revival
```

**Agen apa pun yang mendukung Agent Skills** (Claude Code, OpenAI Codex, Cursor, GitHub Copilot, OpenCode, Goose…) — salin foldernya ke direktori skills agen tersebut:

```bash
git clone https://github.com/Cynthia-wlan9509/offline-game-revival
cp -r offline-game-revival/skills/offline-game-revival ~/.claude/skills/   # Claude Code
cp -r offline-game-revival/skills/offline-game-revival ~/.codex/skills/    # Codex
```

Agen lain membaca [`AGENTS.md`](../AGENTS.md), yang mengarahkan mereka ke skill ini. Peran sub-agen ada di [`agents/`](../agents).

**Hanya chat (DeepSeek / ChatGPT / Kimi versi web)** — tempel [`prompts/chat-playbook.md`](../prompts/chat-playbook.md) sebagai pesan pertama. Modelnya menjadi lead engineer Anda; Anda menjalankan perintah yang diberikannya lalu menempelkan kembali outputnya.

**Proyek besar yang berjalan berhari-hari** — tiga prompt siap salin (pengintaian baca-saja → dari kickoff sampai QA akhir → lanjut setelah jeda), plus cara memasangnya di Antigravity: [`prompts/three-stage-prompts.md`](../prompts/three-stage-prompts.md). Bekerja di beberapa PC? Gabungkan pelajaran dari tiap PC dengan [`prompts/merge-lessons.md`](../prompts/merge-lessons.md).

Setelah itu tinggal minta: *"Server game ini sudah ditutup — buat agar bisa dimainkan offline"* atau *"Ekstrak harga toko dan rate gacha dari 15 GB rekaman layar ini."*

## 🎞️ Selamatkan data dari rekaman layar (mandiri)

Harvester ini berjalan tanpa agen apa pun:

```bash
pip install -r skills/offline-game-revival/scripts/requirements.txt
python skills/offline-game-revival/scripts/harvest.py ./player_recordings ./out --limit 50   # trial run
python skills/offline-game-revival/scripts/harvest.py ./player_recordings ./out              # full run, resumable
export DEEPSEEK_API_KEY=sk-...                                                               # atau OPENAI_API_KEY, DASHSCOPE_API_KEY… (PowerShell: $env:DEEPSEEK_API_KEY="sk-...")
python skills/offline-game-revival/scripts/llm_structure.py ./out --limit 2                  # strukturkan 2 potongan, cek kualitasnya
python skills/offline-game-revival/scripts/llm_structure.py ./out                            # semuanya → out/structured/merged.json
```

- **Keyframe yang benar-benar penting**: sebuah frame hanya disimpan jika layar *berubah lalu stabil* — animasi transisi dan motion blur dilewati; daftar panjang yang di-scroll tetap disampel.
- **Deduplikasi lintas sumber**: layar yang sama dari screenshot dan rekaman digabung (status bar diabaikan).
- **OCR lokal** (RapidOCR / ONNX, hanya CPU, CJK + Latin) lengkap dengan bounding box dan urutan baca.
- **Output**: potongan `for_llm/*.txt` plus prompt siap pakai dan skema JSON di [`media-harvest.md`](../skills/offline-game-revival/references/media-harvest.md); `llm_structure.py` menggabungkan semua jawaban dan menandai angka yang saling bertentangan.

## ⏩ Uji perjalanan waktu (mandiri)

```bash
node skills/offline-game-revival/scripts/timewarp/examples/mini.test.js            # 51 lolos
BUGGY=1 node skills/offline-game-revival/scripts/timewarp/examples/mini.test.js    # menangkap 3 bug yang sengaja ditanam
```

Arahkan `timewarp.create({ files, entry, inventory, granted })` ke server palsu Anda sendiri. Daftar periksa bug waktu yang layak diuji (jam reset, loop login harian, batas regenerasi, timer, persistensi setelah restart) ada di [`timewarp.md`](../skills/offline-game-revival/references/timewarp.md).

## 🧭 Filosofi

1. **Patch saat build, bukan saat runtime.** Skrip Frida yang "berfungsi" tetap harus diinjeksikan selamanya. Perubahan yang sudah dipanggang ke dalam paket tinggal dipasang dan langsung jalan.
2. **Satu titik masuk + assertion anchor.** Penggantian yang dilewati diam-diam menghasilkan build rusak.
3. **Artefak bukan source code.** Perbaiki skrip patch-nya, jangan pernah mengedit output secara manual.
4. **"Bisa dibuka" bukan berarti "berfungsi".** Verifikasi perubahan state, pastikan bertahan setelah restart, dan catat mana yang sudah diverifikasi dan mana yang baru sekadar diimplementasikan.

## ⚖️ Penggunaan yang bertanggung jawab dan penafian

Repositori ini dibuat untuk **mempelajari cara kerja game** dan melestarikan game yang layanan resminya sudah berakhir. Isinya hanya metode dan alat buatan penulis sendiri.

- **Tidak ada unduhan di sini.** Repositori ini tidak berisi aset game, kode game, kunci dekripsi atau kunci tanda tangan, maupun paket instalasi apa pun, dan tidak menyediakan unduhan. Mohon jangan memintanya di sini.
- **Jangan biarkan paket instalasi tersebar.** Gunakan apa yang kamu buat hanya untuk keperluan pribadi dan non-komersial, pada salinan yang kamu peroleh secara sah. Mohon jangan memublikasikan atau menjual kembali paket instalasi yang dimodifikasi, aset game, atau kunci, dan jangan menjalankan server pribadi untuk mencari untung.
- **Hanya untuk game yang layanan resminya sudah berakhir.** Mohon jangan gunakan untuk game yang masih berjalan, untuk curang, untuk mengakali anti-cheat, atau dengan cara yang merugikan pemain lain atau pemegang hak.
- **Patuhi hukum di tempatmu; kamu bertanggung jawab atas penggunaanmu sendiri.** Di Indonesia, Undang-Undang Hak Cipta (UU No. 28 Tahun 2014) melindungi program komputer; menyebarkan versi modifikasi, menjalankan server pribadi, atau menjual cheat dapat dikenai sanksi perdata maupun pidana. Aturan di negara lain bisa berbeda. Tidak ada isi di sini yang merupakan nasihat hukum atau menyatakan bahwa suatu penggunaan tertentu sah. Jika ragu, konsultasikan dengan pengacara sebelum mulai.
- **Tidak berafiliasi.** Nama game dan merek dagang adalah milik pemiliknya masing-masing. Proyek ini tidak berafiliasi dengan dan tidak didukung oleh perusahaan game mana pun.
- **Tanpa jaminan, tanpa tanggung jawab.** Semua disediakan "sebagaimana adanya" di bawah lisensi MIT. Sejauh diizinkan oleh hukum, penulis tidak bertanggung jawab atas kerusakan, kehilangan data, sanksi akun, atau akibat hukum apa pun yang timbul dari penggunaannya.
- **Untuk pemegang hak:** jika kamu merasa ada isi di sini yang melanggar hakmu, buka issue; kami akan segera memeriksanya dan menghapusnya bila perlu. Jika sebuah game kembali secara resmi, dukunglah versi resminya.

Dengan menggunakan isi repositori ini, kamu menyetujui hal-hal di atas.

## 🤝 Berkontribusi

Sudah menghidupkan kembali sebuah game dengan skill ini? Menemukan jebakan baru? Issue dan PR berisi **studi kasus engine baru** (Cocos, Unreal, Godot, IL2CPP…) dan **entri baru untuk catatan kegagalan** sangat kami sambut.

Kalau proyek ini berhasil menyelamatkan game yang Anda cintai, sebuah ⭐ akan membantu pemain lain menemukannya.

Cara ikut berkontribusi (issue, pull request, menjadi maintainer): lihat [CONTRIBUTING.md](../CONTRIBUTING.md).

## 💚 Pendukung

Terima kasih untuk semua yang telah mendukung SWLab di Afdian (爱发电). Nama-namanya ada di [halaman pendukung](SUPPORTERS.md).

## ⭐ Riwayat bintang

[![Star History Chart](https://api.star-history.com/svg?repos=Cynthia-wlan9509/offline-game-revival&type=Date)](https://star-history.com/#Cynthia-wlan9509/offline-game-revival&Date)

## 📄 Lisensi

[MIT](../LICENSE)

<sub>Keywords: game preservation · time travel testing · multi-agent · DeepSeek · ChatGPT · Codex · shut down game · server shutdown · offline mode · APK repack · Lua · LayaAir · Unity · Cocos · IL2CPP · HybridCLR · Adobe AIR · WebGL · reverse engineering for preservation · screen recording OCR · keyframe extraction · Claude Code skill · agent skills · uji perjalanan waktu · multi-agen · banyak agen AI · game server ditutup · game offline · game mobile mati · pelestarian game · main game tanpa server · game tutup server</sub>
