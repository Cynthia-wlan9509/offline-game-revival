<div align="center">

# 🎮 Offline Game Revival

### An AI agent skill that brings shut-down mobile games back to life — fully offline, on a real phone.

**When the servers die, the game shouldn't.**

[English](README.md) · [简体中文](docs/README.zh-CN.md) · [繁體中文](docs/README.zh-TW.md) · [日本語](docs/README.ja.md) · [한국어](docs/README.ko.md) · [Español](docs/README.es.md) · [Português](docs/README.pt-BR.md) · [Français](docs/README.fr.md) · [Deutsch](docs/README.de.md) · [Русский](docs/README.ru.md) · [Tiếng Việt](docs/README.vi.md) · [Bahasa Indonesia](docs/README.id.md)

![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-8A2BE2)
![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-D97757)
![Engines](https://img.shields.io/badge/engines-Unity%20%7C%20LayaAir%20%7C%20Cocos%20%7C%20AIR%20%7C%20WebGL-2ea44f)
![License](https://img.shields.io/badge/license-MIT-blue)
[![GitHub stars](https://img.shields.io/github/stars/Cynthia-wlan9509/offline-game-revival?style=flat&logo=github&label=stars&color=f5c518)](https://github.com/Cynthia-wlan9509/offline-game-revival/stargazers)

</div>

---

Every year, hundreds of mobile games shut down. The APK still sits on players' phones — but without the server it can't log in, can't load a save, can't do anything. Years of stories, characters and memories become unreachable.

**Offline Game Revival** is a battle-tested playbook packaged as an [Agent Skill](https://docs.claude.com/en/docs/claude-code/skills). Point your coding agent (Claude Code and other agents that read `SKILL.md`) at a dead game's APK, and it knows how to turn it into a **standalone memorial edition**: install the APK, play the whole game, no network, no root, no PC, no runtime injection.

Everything here is something I figured out on my own. I started out knowing nothing about game development and have never read a single tutorial; from day one I was just making wishes to AI (Claude, DeepSeek, GPT-6 Astra) and sending the work back whenever it wasn't what I wanted. So if parts of this overlap with or differ from what others say, that's perfectly normal. The judgment calls, the workflow and the pitfalls here all come from my own trial and error on multiple real games.

**So far: 25 games**, shut down or about to shut down, across Unity + Lua, Unity Mono / SLua / uLua, Unity IL2CPP (+ xLua / SLua), HybridCLR, LayaAir, Cocos (JS / Lua / LuaJIT), Adobe AIR, NeoX (Python), Unity WebGL / H5 and native Kotlin + Live2D — story and dating games, card battlers, monster-collecting games, a xianxia game, a story-puzzle game, an AI character-chat game and more. The full list is under [Proven on real games](#-proven-on-real-games).

## ✨ What's inside

| | |
|---|---|
| 🩺 **Can it be saved?** | Before any patch, answer three questions within half a day: are the game's rules on the phone, is the game itself inside the APK, and how much server-side data can be recovered. Story, idle and card games usually can be saved; games whose battles are computed on the server, or that download the game itself after first launch, usually can't. |
| 🔍 **Recon** | Unpack the APK, find the real logic layer (Lua / JS / C# transpiled), identify encryption and resource-integrity checks. |
| ⚡ **Faster triage & tougher recon** *(new)* | Answer "can it be saved?" fast: install the original APK on a rooted emulator, cut the network and cold-start. If the full login screen renders, the game and its assets are there and only the login layer is in the way. For asset bundles where only one stretch is encrypted, pin down the exact encrypted window block by block. Mini-games whose rules live entirely in the client run headless on a PC, so every level can be checked at once. See [`recon.md`](skills/offline-game-revival/references/recon.md) and [`playtest.md`](skills/offline-game-revival/references/playtest.md). |
| 🧩 **Anchor-asserted patching** | One build entry point. Every code replacement asserts its anchor — if the upstream package changes, the build *fails loudly* instead of shipping a silently broken patch. |
| 🖥️ **Local fake server** | Intercept the HTTP/JSON layer and answer hundreds of endpoints from a local save. A methodology for mapping every endpoint's caller and what it reads, then generating safe defaults. |
| 📦 **Repack & re-sign** | Recompute engine cache checksums, rebuild resource tables, zipalign, sign. Includes a reverse-engineered cache-checksum algorithm and loader patches for LayaAir native. |
| ✅ **On-device acceptance** | "The screen opens" ≠ "it works". State must actually change and survive a cold restart. Tutorial-driven testing: follow the game's own guide steps with real taps. |
| 🛡️ **Safe releases** *(new)* | Before shipping, install the previous public build, play a save, upgrade over it and diff the save key by key. When installing on the user's own phone, back up the save first and compare it byte for byte afterwards. Rename the package so the memorial edition installs side by side with the official app. See [`verify.md`](skills/offline-game-revival/references/verify.md) and [`patch.md`](skills/offline-game-revival/references/patch.md) (section 5). |
| 🎞️ **Data rescue from screenshots & recordings** *(new)* | Server-side numbers (shop prices, gacha rates, rewards, card stats) die with the server. `scripts/harvest.py` turns **tens of GB of player screenshots and screen recordings** into a few hundred KB of categorized text — keyframes → near-duplicate removal → local OCR → per-screen grouping — **fully offline, zero tokens**, then `scripts/llm_structure.py` batches it through DeepSeek / OpenAI / Qwen / Kimi / local Ollama into merged JSON + CSV. |
| ⏩ **Time-travel tests** *(new)* | `scripts/timewarp` runs your fake server in a sandbox with a virtual clock: fast-forward days, restart the app, and **audit every reward** — if a response says "+50 gems" but the save didn't change, it fails. Simulate 30 days of play in a second and see on which day each gate becomes reachable. Zero dependencies. |
| 🤝 **Any agent, any model** *(new)* | Works with Claude Code, Codex, Cursor, Copilot, OpenCode, Gemini CLI… via `SKILL.md` + `AGENTS.md`. Ships scout / worker / verifier sub-agent roles so an expensive model makes the calls and cheap ones do the legwork. No agent at all? Paste `prompts/chat-playbook.md` into DeepSeek / ChatGPT and run the commands it gives you. |
| 🚦 **Kickoff → batches → independent QA** *(new)* | For big projects that run unattended for days: a two-minute pre-authorization sheet up front, then one batch at a time with hard timeboxes (two probe rounds or 45 minutes without progress → log it and move on), and a final check run by a separate session that doesn't trust the dev line's "all green": optimistic passes downgraded, every button crawled, battles won *and* lost against the ledger, kill mid-transaction, 10 virtual days, then clean data + empty hot-update folder + network off, cold boot twice. Templates for the sheet, handoff, progress matrix and bug list included. |
| 🧭 **Engine routes** *(new)* | One page per architecture: Unity IL2CPP with no script layer (embedded Python loopback server in the same process), Unity Mono / ET / HybridCLR (in-package C# server), Cocos JS / Lua / LuaJIT + Protobuf (in-memory loopback, thin-shell Activity takeover), Unity WebGL / H5 micro clients (H5 first, wrap last, original DLL as a resident battle worker), Adobe AIR + AS3 (in-package AS3 server behind the single send entry point). |
| 🧰 **Recon & guard scripts** *(new)* | Standard-library-only Python: one-shot read-only APK recon (engine, ABI, ZIP32 limits, packers, UnityFS prefixes, manifest diff), a single-device lock with safe pushes for non-ASCII paths, a disk-budget fuse that refuses to follow junctions, a log oracle, zero-apktool `INTERNET` removal, an APK entry replacer that keeps stored audio stored, and an opt-in hook that blocks `adb kill-server`, `svc wifi disable` and other commands that break other projects' emulators. |
| 📚 **Failure ledger** | About 360 KB and some 540 entries of real pitfalls: symptom → root cause → fix. Crashes from start-up races, UI that silently moved off-screen, pooled XHR objects "poisoned" by fake responses, saves that never hit disk… |

## 🏆 Proven on real games

The playbook was distilled from reviving 25 commercial mobile games whose servers shut down (or were about to):

- **Case A — Unity + Lua**: full single-player memorial build, verified on a physical Android 14 phone.
- **Case B — LayaAir native + JavaScript**: 315 server endpoints reimplemented locally, 700+ regression assertions, all major systems (story chapters, battles, gacha, pets, dating, tower, events) clicked through on a device.
- **Case C — Unity micro client (Mono + SLua)**: the APK held only about a quarter of the game's resources; the rest came from a player's phone backup. Half-encrypted Mono assemblies, a packer shell, and a local server written entirely in Lua.
- **Case D — native Kotlin + Live2D, AI character chat**: the core feature, chatting with the characters, ran on the publisher's server-side LLM. Chat now goes to the player's own OpenAI-compatible API or a local model, kept in character by cards and sample lines taken from the game's own script; with no model set up, characters reply with their original voiced lines.
- **Case G — LayaAir + long-connection sproto protocol**: the whole game was in the APK, so the work was the server side: the package shipped its own protocol schema (400+ requests), the systems were rebuilt locally one by one, with an auto-play script that follows the in-game guides with real taps to find the next missing system. Most of what it taught is in the failure ledger: empty default replies that silently lock features, claim refusals that show players a meaningless error, and fake "virtual players" that look broken.
- **Case H — Unity IL2CPP card game, no script layer**: a Python runtime embedded in the game's own process serves as the local server, with SQLite saves and a web GM page. All 847 protocols, 18 systems and 133 events done, plus 120 AI players that keep the "live server" feel.
- **Case I — Unity WebGL / H5 micro client** (a 237 KB APK, xianxia): H5 first, wrapped last. The game's original `Hotfix.dll` runs as a resident battle worker, so the whole main story (990/990) and all 9 tribulations clear without changing a single formula.
- **Case J — Unity Mono / ET Hotfix** (`code.unity3d` + `Hotfix.dll`): an in-package C# server; replies come back one frame later so the UI can't deadlock itself.
- **Case K — Unity 2021 IL2CPP + HybridCLR**: all 15,550 bundles carried a 22-byte double header — a prefix, not encryption. Real hot-update DLLs told apart from stripped AOT metadata DLLs.
- **Case L — Cocos Creator JS + Pomelo**: XXTEA + gzip scripts, an in-memory loopback server inside the package.
- **Case M — Cocos2d-Lua**: Lua served from inside the package, 0.3-second hot pushes during development.
- **Case N — Cocos2d-x, two Lua threads + raw TCP + protobuf**: the network layer looped back in memory; negative `int32` values and dropped default fields fixed in both directions.
- **Case O — Cocos2d-x 2.x + LuaJIT 2.1 + a 4.2 GB expansion pack**: too big for one APK (ZIP32 limits), so the data lives outside it; a thin new Activity takes over the launcher without touching the original DEX.
- **Case P — Unity Mono**: a flat override tree instead of a long patch chain, Mono.Cecil anchor patches on the host, `INTERNET` removed from the manifest in place.
- **Case Q — Unity 2018 IL2CPP + SLua story-puzzle game, started seven weeks before shutdown**: while the official CDN was still up, a local CDN mirrored it file by file as the game asked; `libil2cpp` was patched to point at it, and a Python local server sends the heartbeats the client waits for. Offline cold start → login → opening story → character creation → main screen → first chapter, verified on an emulator. The server now runs inside the package, a server-side test walks all 790 levels, and all 18 special stages have been cleared on an emulator (against the same server running on a PC). Still in progress.
- **Case R — Cocos2d-x + LuaJIT, monster collecting**: an in-memory Lua loopback server, zero `INTERNET`; 58 standard features, 368 traced dependencies, 12,331 Lua regression checks; two cold starts on a fully cut-off emulator passed.
- **Case S — Cocos2d-x 3.11 + LuaJIT 2.0.3, creature collecting**, battles left in the original C++: 201 checklist items, 138 tested on a device with restart reconciliation; an early version and the final version both revived.
- **Case T — Adobe AIR + AS3, monster hatching and ranch**: the main SWF was disguised as a `.app` file; one send entry point intercepted, an in-package AS3 server, atomic saves in the Local Store, native extensions replaced with local stubs; three rounds of device acceptance.
- **Case U — Cocos2d-x 3.6 + LuaJIT 2.0.3, summon-and-collect**: original battles kept, a pure-Lua local server; of 138 modules, 50 reconciled on a device and 82 closed in host tests.
- **Case V — Unity 4.6 Mono + uLua**: the original C# battle (13,456 methods) left untouched; 16,048 host checks green, chapters 1–2 (14 stages) cleared on ARM and x86 emulators, saves migrated across an upgrade.
- **Case W — Unity 2018 IL2CPP + xLua card RPG**: original UI and battle effects kept, an in-package Lua server and local ledger; 554/554 records reconciled, zero outbound connections in 1,264 network samples.
- **Case X — Cocos Creator 3 RPG with server-side battles, started eight weeks before shutdown**: recorded the player's own account first, then rebuilt the server so that anyone can create a new character and play from the start, with no trace of the recorded account in the package. The clash rules of the battle system were checked against 396 recorded actions from 23 real fights. Accepted on an emulator with the network cut; not released.
- **Case Y — NeoX engine with Python scripts, card battler** (offline demo only, paused): about 47,000 script files read back into source; the battles already run on the phone, so the work is the server side. Fake login → main scene → duels and classes → first main-story stage settled and saved, on an emulator. The write-up covers the method only, because other games on this engine are still live.

One more game was dropped after half a day: the game itself was downloaded after first launch, and that download died with the server.

Cases A–D, G, Q, X and Y are written up as full case studies (anonymized) in [`references/`](skills/offline-game-revival/references). Cases E and F are folded into the reference files, and cases H–P into the engine-route pages (`route-*.md`), the kickoff / batch / QA workflow and the failure ledger.

## 💸 What it cost

Most of the work was done with Claude Code on a subscription. To give a sense of scale, here is the token usage from the local session logs (sub-agents included), converted at Anthropic's public API prices. That is a conversion, not what was actually billed.

| Case | Active days | Tokens | At API list price |
|---|---|---|---|
| A — Unity + Lua | 28 | 8.43 B | ≈ $2,470 |
| B — LayaAir native + JS | 16 | 3.21 B | ≈ $910 |
| C — Unity micro client (Mono + SLua) | 10 | 2.48 B | ≈ $690 |
| D — native Kotlin + Live2D, AI character chat | 4 | 0.41 B | ≈ $115 |
| The game dropped after recon | 1 | 0.06 B | ≈ $26 |
| All game-revival work (A + B + C + D, plus the dropped game) | | 14.6 B | ≈ $4,215 |

The table counts Claude only. With the Codex phase below added, the total is about 16.85 B tokens, ≈ $4,635.

- 98.7% of the tokens are cache reads: every turn, the model re-reads the conversation so far, and that is billed at a small fraction of the normal input price. The text the model actually wrote is only about 33 M tokens. (Both figures are measured over the Claude usage on these games, not per case.)
- Case A started with about 10 days in Codex, backed by DeepSeek V4.1 Flash and GPT-6 Astra: about 2.25 B tokens, ≈ $420 at list price. DeepSeek took about 2.0 B tokens for only ≈ $27–54 (off-peak to peak price); GPT-6 Astra took about 0.26 B tokens for ≈ $387.
- Active days are days with any usage. Every case includes the bug fixing that came later, and D was finished only days ago, so its low price can't be read as what one game costs.
- Counted up to 2026-11-04.

## 🚀 Install

**Claude Code (plugin marketplace)**

```bash
/plugin marketplace add Cynthia-wlan9509/offline-game-revival
/plugin install offline-game-revival@offline-game-revival
```

**Any agent that supports Agent Skills** (Claude Code, OpenAI Codex, Cursor, GitHub Copilot, OpenCode, Goose…) — copy the folder into that agent's skills directory:

```bash
git clone https://github.com/Cynthia-wlan9509/offline-game-revival
cp -r offline-game-revival/skills/offline-game-revival ~/.claude/skills/   # Claude Code
cp -r offline-game-revival/skills/offline-game-revival ~/.codex/skills/    # Codex
```

Other agents read [`AGENTS.md`](AGENTS.md), which points them to the skill. Sub-agent roles are in [`agents/`](agents).

**Chat only (DeepSeek / ChatGPT / Kimi web)** — paste [`prompts/chat-playbook.md`](prompts/chat-playbook.md) as your first message. The model becomes your lead engineer; you run the commands it gives you and paste back the output.

**Big projects that run for days** — three copy-paste prompts (read-only recon → kickoff to final QA → resume after a break), plus how to install in Antigravity: [`prompts/three-stage-prompts.md`](prompts/three-stage-prompts.md). Working on several PCs? Bring each one's lessons back with [`prompts/merge-lessons.md`](prompts/merge-lessons.md).

Then just ask: *"This game's servers shut down — make it playable offline"* or *"Extract the shop prices and gacha rates from these 15 GB of screen recordings."*

## 🎞️ Rescue data from screen recordings (standalone)

The harvester works without any agent:

```bash
pip install -r skills/offline-game-revival/scripts/requirements.txt
python skills/offline-game-revival/scripts/harvest.py ./player_recordings ./out --limit 50   # trial run
python skills/offline-game-revival/scripts/harvest.py ./player_recordings ./out              # full run, resumable
export DEEPSEEK_API_KEY=sk-...                                                                   # or OPENAI_API_KEY, DASHSCOPE_API_KEY…
python skills/offline-game-revival/scripts/llm_structure.py ./out --limit 2                       # structure 2 chunks, check quality
python skills/offline-game-revival/scripts/llm_structure.py ./out                                 # everything → out/structured/merged.json
```

- **Keyframes that matter**: keeps a frame only when the screen *changed and settled* — skips transition animations and motion blur; long scrolling lists still get sampled.
- **Cross-source dedupe**: the same screen from a screenshot and from a recording is merged (status bar ignored).
- **Local OCR** (RapidOCR / ONNX, CPU-only, CJK + Latin) with boxes and reading order.
- **Output**: `for_llm/*.txt` chunks + a ready-made prompt and JSON schema in [`media-harvest.md`](skills/offline-game-revival/references/media-harvest.md); `llm_structure.py` merges all answers and flags conflicting numbers.

## ⏩ Time-travel tests (standalone)

```bash
node skills/offline-game-revival/scripts/timewarp/examples/mini.test.js            # 51 passed
BUGGY=1 node skills/offline-game-revival/scripts/timewarp/examples/mini.test.js    # catches 3 planted bugs
```

Point `timewarp.create({ files, entry, inventory, granted })` at your own fake server. Checklist of the time bugs worth testing (reset hour, sign-in loops, regen caps, timers, restart persistence): [`timewarp.md`](skills/offline-game-revival/references/timewarp.md).

## 🌙 Night shift (second skill)

[`skills/night-shift`](skills/night-shift/SKILL.md) lets the agent keep working through a to-do list while you sleep or are away for a few hours. Copy the fill-in [`NIGHT-RUN.md`](skills/night-shift/templates/NIGHT-RUN.md) into your project, run the two-minute checklist, then start `/loop` with no interval. The agent paces its own wake-ups and works one item at a time, handing legwork to sub-agents. Every "done" needs evidence and gets its own commit. Anything it would have to ask you about gets the most conservative default, and it finishes with a five-part report. Nothing in it is game-specific.

In case C, the first night ran a little over 4 hours and verified 11 items on an emulator, each with a screenshot or log and a commit, dispatching 5 workers and using about half of one 5-hour usage window; another night it random-tapped the game 3,000 times on the emulator with zero crashes.

It relies on Claude Code desktop features (`/loop`, `ScheduleWakeup`, `request_keep_awake`, `get_usage`, `start_session`); the skill says how to fall back when one is missing (in the plain CLI: sub-agents instead of parallel sessions). The plugin install includes it; to copy it by hand: `cp -r offline-game-revival/skills/night-shift ~/.claude/skills/`.

## 🐞 Collecting bug reports

When you ship a game you made yourself, or a build, fan work or doujin project you have permission to distribute, bug reports keep coming. The skill's [`distribution.md`](skills/offline-game-revival/references/distribution.md) (section 7) describes the loop: players post in a forum, a bot collects and sorts the posts, the agent reproduces and fixes each bug and drafts the reply, and nothing is posted until you approve it. A ready-made Discord bot for this is open source: [hearback](https://github.com/Cynthia-wlan9509/hearback).

## 🧭 Philosophy

1. **Patch at build time, not at runtime.** A Frida script that "works" still needs to be injected forever. Changes baked into the package install and just work.
2. **Single entry point + anchor assertions.** Silent skips ship broken builds.
3. **Artifacts are not source.** Fix the patch script, never hand-edit the output.
4. **"It opens" is not "it works."** Verify state changes, survive restarts, write down what's verified vs. merely implemented.

## ⚖️ Responsible use & disclaimer

This repository exists to **study how games work** and to preserve games whose official service has ended. It contains only methods and the author's own tools.

- **No downloads here.** This repository contains no game assets, no game code, no decryption or signing keys and no installation packages, and it offers nothing for download. Please don't ask for them here.
- **Don't let builds spread.** Keep what you make for personal, non-commercial use, on a copy you obtained lawfully. Please don't publish or resell modified installation packages, game assets or keys, and don't run private servers for profit.
- **Only for games whose official service has ended.** Please don't use it on live games, for cheating, to get around anti-cheat, or in ways that harm other players or the rights holder.
- **Follow the law where you live; you are responsible for your own use.** Copyright and anti-circumvention laws differ by country. In the United States, for example, the DMCA (17 U.S.C. §1201) prohibits circumventing technical protection measures except under narrow exemptions, and in the EU decompiling software is allowed only in limited cases. Nothing here is legal advice, and nothing here says that any particular use is legal. If in doubt, ask a lawyer before you start.
- **No affiliation.** Game names and trademarks belong to their owners. This project is not affiliated with or endorsed by any game company.
- **No warranty, no liability.** Everything here is provided "as is" under the MIT License. To the maximum extent permitted by law, the author is not liable for any damage, data loss, account action or legal consequence that comes from using it.
- **Rights holders:** if you believe anything here infringes your rights, please open an issue; we will look into it promptly and remove it if needed. If a game comes back officially, please support the official version.

By using the contents of this repository you agree to the above.

## 🤝 Contributing

Revived a game with this skill? Hit a new pitfall? **New engine case studies** (Cocos, Unreal, Godot, IL2CPP…) and **new entries for the failure ledger** are very welcome.

- **Report or ask**: open an [issue](https://github.com/Cynthia-wlan9509/offline-game-revival/issues).
- **Change something**: fork the repo, edit, and open a pull request. Every PR is reviewed before it is merged.
- **Help maintain it**: after a few merged PRs, ask in an issue and you can be invited as a collaborator with write access.

What may and may not go into the repo (no game assets, no keys, no player data) is in [CONTRIBUTING.md](CONTRIBUTING.md).

If this saved a game you loved, a ⭐ helps other players find it.

## 💚 Supporters

Thank you to everyone who has supported SWLab on Afdian (爱发电). Your names are on the [supporters page](docs/SUPPORTERS.md).

## ⭐ Star history

[![Star History Chart](https://api.star-history.com/svg?repos=Cynthia-wlan9509/offline-game-revival&type=Date)](https://star-history.com/#Cynthia-wlan9509/offline-game-revival&Date)

## 📄 License

[MIT](LICENSE)

<sub>Keywords: game preservation · time travel testing · multi-agent · DeepSeek · ChatGPT · Codex · shut down game · server shutdown · offline mode · APK repack · Lua · LayaAir · Unity · Cocos · IL2CPP · HybridCLR · Adobe AIR · WebGL · reverse engineering for preservation · screen recording OCR · keyframe extraction · Claude Code skill · agent skills · 停服游戏 · 单机化 · 离线版 · 游戏保存 · 録画OCR · サービス終了 · 서비스 종료</sub>
