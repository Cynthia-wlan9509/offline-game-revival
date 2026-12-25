<div align="center">

# 🎮 Offline Game Revival

### 讓停服手遊重獲新生的 AI Agent 技能——完全離線，直接在真機上執行。

**伺服器可以關，遊戲不該死。**

[English](../README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Русский](README.ru.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-8A2BE2)
![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-D97757)
![Engines](https://img.shields.io/badge/engines-Unity%20%7C%20LayaAir%20%7C%20Cocos%20%7C%20AIR%20%7C%20WebGL-2ea44f)
![License](https://img.shields.io/badge/license-MIT-blue)
[![GitHub stars](https://img.shields.io/github/stars/Cynthia-wlan9509/offline-game-revival?style=flat&logo=github&label=stars&color=f5c518)](https://github.com/Cynthia-wlan9509/offline-game-revival/stargazers)

</div>

---

每年都有數以百計的手機遊戲宣布停止營運。APK 還留在玩家的手機裡，但少了伺服器，就無法登入、讀不到存檔，什麼也做不了。多年來的故事、角色與回憶，從此再也碰不到。

**Offline Game Revival** 是一份身經百戰的實戰手冊，並封裝成 [Agent Skill](https://docs.claude.com/en/docs/claude-code/skills)。只要讓你的程式開發 Agent（Claude Code，以及其他會讀取 `SKILL.md` 的 Agent）去處理一款已停服遊戲的 APK，它就知道怎麼把它變成**獨立運作的紀念版**：裝上 APK 就能玩完整款遊戲，不用網路、不用 root、不用電腦，也不需要執行期注入。

這套東西全是我自己摸索出來的。我開始時對遊戲開發一竅不通，一個教學都沒看過，從第一天起就是在跟 AI 許願（Claude、DeepSeek、GPT-6 Astra），做不到我想要的樣子就讓它返工。所以跟別人講的有重合、有不一樣的地方，都很正常。這裡的判斷方法、流程和踩過的坑，都來自我在多款真實遊戲上的試錯。

**目前累計：25 款已停服或即將停服的遊戲**，涵蓋 Unity + Lua、Unity Mono / SLua / uLua、Unity IL2CPP（+ xLua / SLua）、HybridCLR、LayaAir、Cocos（JS / Lua / LuaJIT）、Adobe AIR、NeoX（Python）、Unity WebGL / H5，以及原生 Kotlin + Live2D——有劇情和約會遊戲、卡牌對戰、怪獸／寵物收集養成、修仙遊戲、劇情解謎遊戲、AI 角色聊天遊戲等。完整清單見[經過真實遊戲驗證](#-經過真實遊戲驗證)。

## ✨ 內容總覽

| | |
|---|---|
| 🔍 **偵察分析** | 解開 APK、找出真正的邏輯層（Lua / JS / 轉譯後的 C#），辨識加密與資源完整性檢查。 |
| ⚡ **更快判斷能不能救，啃更硬的偵察** *(新)* | 快速回答「救得回來嗎？」：把原版 APK 裝進已 root 的模擬器，斷網後冷啟動。如果完整的登入畫面能顯示出來，代表遊戲本體和資源都在，擋路的只有登入層。對於只有其中一段被加密的資源包，逐區塊確定加密視窗的確切範圍。規則完全寫在客戶端的小遊戲，可以在電腦上無介面執行，一次檢查所有關卡。詳見 [`recon.md`](../skills/offline-game-revival/references/recon.md) 和 [`playtest.md`](../skills/offline-game-revival/references/playtest.md)。 |
| 🧩 **錨點斷言式修補** | 只有單一建置入口。每一處程式碼替換都會斷言自己的錨點——上游封包一旦變動，建置會*直接大聲失敗*，而不是悄悄產出一個壞掉的修補。 |
| 🖥️ **本機假伺服器** | 攔截 HTTP/JSON 層，以本機存檔回應數以百計的 API 端點。內含一套方法：逐一釐清每個端點由誰呼叫、讀了什麼，再產生安全的預設回應。 |
| 📦 **重新封裝與簽章** | 重新計算引擎快取的校驗碼、重建資源表、zipalign、簽章。內含逆向還原出的快取校驗碼演算法，以及針對 LayaAir native 的載入器修補。 |
| ✅ **真機驗收** | 「畫面開得起來」不等於「真的能玩」。狀態必須真的改變，而且冷啟動後依然保留。以教學引導驅動測試：照著遊戲自己的新手引導步驟，用真實點擊一步步走完。 |
| 🛡️ **安全發佈** *(新)* | 發佈前，先安裝上一個公開版本、玩出一份存檔，再直接覆蓋升級，並逐個鍵比對存檔。裝到使用者自己的手機上時，先備份存檔，事後逐位元組比對。更改套件名稱，讓紀念版能和官方 App 並存安裝。詳見 [`verify.md`](../skills/offline-game-revival/references/verify.md) 和 [`patch.md`](../skills/offline-game-revival/references/patch.md)（第 5 節）。 |
| 🎞️ **從截圖與錄影搶救資料** *(新)* | 伺服器端的數值（商店價格、抽卡機率、獎勵、卡牌數據）會隨伺服器一起消失。`scripts/harvest.py` 能把**數十 GB 的玩家截圖與螢幕錄影**，濃縮成幾百 KB 分好類的文字——關鍵影格 → 去除近似重複 → 本機 OCR → 依畫面分組——**全程離線、零 token**，再用 `scripts/llm_structure.py` 批次交給 DeepSeek / OpenAI / 通義 / Kimi / 本機 Ollama，合併成 JSON + CSV。 |
| ⏩ **時間快轉測試** *(新)* | `scripts/timewarp` 把你的假伺服器放進虛擬時鐘沙盒：快轉好幾天、模擬重啟 App，並**逐筆稽核每一項獎勵**——回應寫著「獲得 50 鑽石」但存檔沒變，就判定失敗。一秒鐘模擬 30 天的遊玩，看每道關卡門檻在第幾天才解得開。零相依套件。 |
| 🤝 **任何 Agent、任何模型** *(新)* | 透過 `SKILL.md` + `AGENTS.md`，支援 Claude Code、Codex、Cursor、Copilot、OpenCode、Gemini CLI 等。內附 scout / worker / verifier 三種子 Agent 角色，讓昂貴的模型負責決策、便宜的模型負責跑腿。完全沒有 Agent？把 `prompts/chat-playbook.md` 貼進 DeepSeek / ChatGPT，照它給的指令執行就行。 |
| 🚦 **開工 → 批次推進 → 獨立終驗** *(新)* | 給要連跑好幾天、沒人盯著的大型專案：開頭讓你花兩分鐘勾一張預先授權單；之後一次只推一項，卡住兩輪探針或 45 分鐘就記下來換下一項；最後換一個工作階段來驗，不信開發線自己報的「全綠」——先把虛的通過降級，再走遍所有按鈕、戰鬥贏一次輸一次都對帳、領獎中途強殺、虛擬時鐘跑 10 天，最後清資料、清空熱更新目錄、斷網，連續冷啟動兩次。預先授權單、交接、進度矩陣、bug 清單都有範本。 |
| 🧭 **依引擎分的路線** *(新)* | 每種架構一頁：Unity IL2CPP 沒有腳本層（同行程內嵌 Python 本機回環伺服器）、Unity Mono / ET / HybridCLR（套件內 C# 模擬伺服器）、Cocos JS / Lua / LuaJIT + Protobuf（記憶體內回環、薄殼 Activity 接管）、Unity WebGL / H5 微端（先讓 H5 跑通再封殼，原版 DLL 常駐做戰鬥計算）、Adobe AIR + AS3（在統一發送入口後面做套件內 AS3 模擬伺服器）。 |
| 🧰 **偵察與防護腳本** *(新)* | 只用 Python 標準函式庫：一次唯讀偵察 APK（引擎、ABI、ZIP32 上限、加固殼、UnityFS 前綴、資源清單差集）；單裝置鎖和中文路徑安全推送；不順著目錄連結刪東西的磁碟熔斷；日誌裁判；不用 apktool 移除 `INTERNET` 權限；替換 APK 項目時保持音訊不壓縮；可選的工具鉤子，攔住 `adb kill-server`、`svc wifi disable` 這類會打斷其他專案模擬器的指令。 |
| 📚 **失敗紀錄簿** | 約 360 KB、約 540 條真實踩坑紀錄：症狀 → 根本原因 → 解法。包括啟動競態造成的崩潰、UI 悄悄跑到畫面外、被假回應「毒化」的池化 XHR 物件、永遠寫不進磁碟的存檔…… |

## 🏆 經過真實遊戲驗證

這套實戰手冊，提煉自 25 款已停服（或即將停服）的商業手遊的復活過程：

- **案例 A——Unity + Lua**：完整的單機紀念版，已在實體 Android 14 手機上驗證。
- **案例 B——LayaAir native + JavaScript**：在本機重新實作 315 個伺服器端點、700 多條回歸斷言，所有主要系統（劇情章節、戰鬥、抽卡、寵物、約會、爬塔、活動）都在實機上逐一點過。
- **案例 C——Unity 微端（Mono + SLua）**：安裝包裡只有約四分之一的資源，其餘從一位玩家的手機備份裡找回；Mono 組件半加密、帶加固殼，本機伺服器整個寫在 Lua 裡。
- **案例 D——原生 Kotlin + Live2D 的 AI 聊天**：核心玩法「和角色聊天」原本跑在官方伺服器的大型語言模型上。現在聊天改接玩家自己的 OpenAI 相容介面或本機模型，用遊戲原台詞寫的角色卡和語氣範例讓角色不出戲；沒接模型時，角色用帶原聲的原台詞回話。
- **案例 G——LayaAir + 長連線 sproto 協定**：整個遊戲都在安裝包裡，所以工作全在伺服器端：包裡自帶協定定義（400 多個請求），各個系統在本機一個個重建，再用一支自動打通關腳本，照著遊戲內的新手引導真點真按，找出下一個缺的系統。它教會的東西大部分記在失敗紀錄簿裡：空的預設回包會悄悄鎖死功能，領取被拒會給玩家彈出看不懂的錯誤，假的「虛擬玩家」看起來像壞了。
- **案例 H——Unity IL2CPP 卡牌遊戲，沒有腳本層**：遊戲行程內嵌一個 Python 執行環境當本機伺服器，存檔用 SQLite，另配一個網頁版 GM 頁面。847 個協定、18 個系統、133 個活動全部做完，另有 120 個 AI 玩家，保留「線上伺服器」的感覺。
- **案例 I——Unity WebGL / H5 微端**（237 KB 的 APK，修仙題材）：先做 H5，最後才封殼。遊戲原版的 `Hotfix.dll` 常駐當戰鬥運算程序，所以整條主線（990/990）和全部 9 次天劫都能通關，沒改過任何一個公式。
- **案例 J——Unity Mono / ET Hotfix**（`code.unity3d` + `Hotfix.dll`）：包內自帶 C# 伺服器；回包晚一個影格再送，介面就不會把自己卡死。
- **案例 K——Unity 2021 IL2CPP + HybridCLR**：15,550 個資源包都帶著 22 位元組的雙層檔頭，那是前綴，不是加密。還要把真正的熱更新 DLL 和被裁剪過的 AOT 中繼資料 DLL 區分開。
- **案例 L——Cocos Creator JS + Pomelo**：腳本是 XXTEA + gzip，伺服器是包內的記憶體迴路伺服器。
- **案例 M——Cocos2d-Lua**：Lua 直接從包內提供，開發時熱推送只要 0.3 秒。
- **案例 N——Cocos2d-x，兩條 Lua 執行緒 + 原始 TCP + protobuf**：網路層在記憶體裡迴路；負的 `int32` 值和被丟掉的預設欄位，兩個方向都修好了。
- **案例 O——Cocos2d-x 2.x + LuaJIT 2.1 + 4.2 GB 擴充包**：一個 APK 裝不下（ZIP32 的限制），所以資料放在包外；一個很薄的新 Activity 接管啟動入口，原本的 DEX 一點沒動。
- **案例 P——Unity Mono**：不用一長串補丁鏈，改用一棵扁平的覆蓋目錄樹；在宿主上用 Mono.Cecil 打錨點補丁，直接在原清單裡拿掉 `INTERNET`。
- **案例 Q——Unity 2018 IL2CPP + SLua 劇情解謎遊戲，關服前 7 週開工**：趁官方 CDN 還在，本機 CDN 按遊戲實際請求逐個檔案鏡像下來；改 `libil2cpp` 讓用戶端指向它，Python 本機伺服器照原版主動發心跳。模擬器上實測：斷網冷啟 → 登入 → 開場劇情 → 建角 → 主畫面 → 第一章。現在伺服器已經裝進安裝包；伺服器層的測試把 790 關逐關走了一遍，18 個特殊關在模擬器上全部打通（打的時候連的是電腦上的同一份伺服器）。還在做。
- **案例 R——Cocos2d-x + LuaJIT，怪獸收集養成**：套件內 Lua 記憶體回環伺服器，零 `INTERNET`；58 項標準功能、368 條追蹤到的依賴、12,331 項 Lua 回歸檢查；徹底斷網的模擬器上連續兩次冷啟通過。
- **案例 S——Cocos2d-x 3.11 + LuaJIT 2.0.3，生物收集養成**：戰鬥保留原版 C++：201 項清單裡 138 項真機實測並重啟對帳；早期版本和終版都復活了。
- **案例 T——Adobe AIR + AS3，魔物孵化與牧場**：主 SWF 偽裝成 `.app` 檔案；在統一發送入口攔截，套件內 AS3 模擬伺服器，Local Store 原子存檔，原生擴充換成本機門面；三輪真機驗收。
- **案例 U——Cocos2d-x 3.6 + LuaJIT 2.0.3，召喚收集養成**：保留原版戰鬥，純 Lua 本機伺服器；138 個模組裡 50 個真機對帳、82 個宿主測試閉環。
- **案例 V——Unity 4.6 Mono + uLua**：原版 C# 戰鬥（13,456 個方法）一行不改；宿主 16,048 項全綠，ARM 和 x86 模擬器上打通第 1–2 章共 14 關，升級時存檔遷移。
- **案例 W——Unity 2018 IL2CPP + xLua 卡牌 RPG**：保留原介面和戰鬥演出，套件內 Lua 模擬伺服器 + 本機帳本；554/554 條紀錄對帳，1,264 次網路取樣零外連。
- **案例 X——Cocos Creator 3 角色扮演，戰鬥由伺服器計算，關服前 8 週開工**：先錄玩家自己的帳號，再把伺服器重寫成誰都能新建角色從頭玩，安裝包裡不帶錄製帳號的任何資料。戰鬥的對拼規則拿 23 場真實戰鬥的 396 個動作逐一核對過。斷網在模擬器上驗收，沒有對外發布。
- **案例 Y——NeoX 引擎、Python 腳本的卡牌對戰**（只做到離線演示，暫停中）：約 4.7 萬個腳本檔還原成原始碼；戰鬥本來就在手機裡計算，工作都在伺服器一側。模擬器上走通：假登入 → 主場景 → 對戰和課堂 → 主線第 1 關結算並存檔。同引擎還有別的遊戲在營運，所以只寫方法。

還有一款半天就停了：遊戲本體是進遊戲後才下載的，伺服器一關就沒了。

案例 A–D、G、Q、X、Y 寫成了完整的案例研究（已匿名處理），收錄在 [`references/`](../skills/offline-game-revival/references)。案例 E 和 F 併入了各份參考文件，案例 H–P 併入了按引擎分的路線頁（`route-*.md`）、「開工 → 批次推進 → 獨立終驗」流程和失敗紀錄簿。

## 🚀 安裝

**Claude Code（外掛市集）**

```bash
/plugin marketplace add Cynthia-wlan9509/offline-game-revival
/plugin install offline-game-revival@offline-game-revival
```

**任何支援 Agent Skills 的 Agent**（Claude Code、OpenAI Codex、Cursor、GitHub Copilot、OpenCode、Goose……）——把資料夾複製到該 Agent 的 skills 目錄即可：

```bash
git clone https://github.com/Cynthia-wlan9509/offline-game-revival
cp -r offline-game-revival/skills/offline-game-revival ~/.claude/skills/   # Claude Code
cp -r offline-game-revival/skills/offline-game-revival ~/.codex/skills/    # Codex
```

其他 Agent 會讀取 [`AGENTS.md`](../AGENTS.md)，由它指向這個技能。子 Agent 角色放在 [`agents/`](../agents)。

**只有聊天網頁（DeepSeek / ChatGPT / Kimi）**——第一則訊息貼上 [`prompts/chat-playbook.md`](../prompts/chat-playbook.md)，模型就會成為你的主工程師；你照它給的指令執行，再把輸出貼回去。

**要連跑好幾天的大專案**——三段可以直接複製的提示詞（唯讀偵察 → 從開工到最終驗收 → 中斷後接著做），另外說明怎麼安裝到 Antigravity：[`prompts/three-stage-prompts.md`](../prompts/three-stage-prompts.md)。在好幾台電腦上作業？用 [`prompts/merge-lessons.md`](../prompts/merge-lessons.md) 把每一台的心得合併回來。

接著直接開口：*「這款遊戲的伺服器關了——幫我做成可以離線玩的版本」*，或是 *「從這 15 GB 的螢幕錄影裡，把商店價格和抽卡機率整理出來。」*

## 🎞️ 從螢幕錄影搶救資料（獨立使用）

這個擷取工具不需要任何 Agent 就能運作：

```bash
pip install -r skills/offline-game-revival/scripts/requirements.txt
python skills/offline-game-revival/scripts/harvest.py ./player_recordings ./out --limit 50   # trial run
python skills/offline-game-revival/scripts/harvest.py ./player_recordings ./out              # full run, resumable
export DEEPSEEK_API_KEY=sk-...                                                               # 或 OPENAI_API_KEY、DASHSCOPE_API_KEY…（PowerShell：$env:DEEPSEEK_API_KEY="sk-..."）
python skills/offline-game-revival/scripts/llm_structure.py ./out --limit 2                  # 先結構化 2 塊，檢查品質
python skills/offline-game-revival/scripts/llm_structure.py ./out                            # 全量 → out/structured/merged.json
```

- **只留下有意義的關鍵影格**：只有當畫面*發生變化並且穩定下來*時才保留影格——跳過轉場動畫與動態模糊；很長的捲動清單仍會被取樣。
- **跨來源去重**：同一個畫面無論來自截圖或錄影，都會合併（忽略狀態列）。
- **本機 OCR**（RapidOCR / ONNX，僅需 CPU，支援中日韓與拉丁字母），並附帶文字框位置與閱讀順序。
- **輸出內容**：`for_llm/*.txt` 分塊文字，外加一份現成的提示詞與 JSON schema，見 [`media-harvest.md`](../skills/offline-game-revival/references/media-harvest.md)；`llm_structure.py` 會合併所有回答，並標出互相矛盾的數值。

## ⏩ 時間快轉測試（獨立使用）

```bash
node skills/offline-game-revival/scripts/timewarp/examples/mini.test.js            # 51 項通過
BUGGY=1 node skills/offline-game-revival/scripts/timewarp/examples/mini.test.js    # 抓出 3 個預先埋好的 bug
```

把 `timewarp.create({ files, entry, inventory, granted })` 指向你自己的假伺服器即可。值得測試的時間類 bug 清單（重置時刻、簽到迴圈、恢復上限、計時器、重啟後的持久化）見 [`timewarp.md`](../skills/offline-game-revival/references/timewarp.md)。

## 🧭 設計理念

1. **在建置階段修補，而不是在執行期。** 一支「能用」的 Frida 腳本，得永遠靠注入才能運作；直接寫進安裝包的改動，裝了就能用。
2. **單一入口 + 錨點斷言。** 靜默略過的替換，只會產出壞掉的版本。
3. **產物不是原始碼。** 要修就修修補腳本，絕不手動改輸出檔。
4. **「打得開」不等於「能運作」。** 要驗證狀態確實改變、重啟後依然存在，並寫清楚哪些已驗證、哪些只是寫完了。

## ⚖️ 使用須知與免責聲明

本倉庫僅供**學習與研究遊戲軟體的設計思想與原理**，以及保存官方服務已經結束的遊戲。這裡只有方法和作者自己寫的工具。

- **這裡不提供下載。** 本倉庫不含遊戲資源、遊戲程式碼、解密或簽章金鑰，也不含任何安裝包，不提供下載，請不要在這裡索取。
- **請勿讓安裝包隨意擴散。** 做出來的東西請僅用於你合法取得的副本，個人、非商業使用。請不要公開發布或轉賣改版安裝包、遊戲資源與金鑰，不要架設私服牟利。
- **只用於官方服務已經結束的遊戲。** 請不要用於仍在營運的遊戲，不要用來作弊、規避反作弊，或做損害其他玩家與權利人利益的事。
- **遵守你所在地的法律，後果自負。** 在台灣，《著作權法》保護電腦程式著作，並禁止破解、破壞或規避防盜拷措施；未經授權散布改版遊戲、架設私服、製作或販售外掛，可能涉及民事與刑事責任。其他國家與地區的規定各不相同。本倉庫內容不構成法律意見，也不代表任何特定用法是合法的；如有疑問，請先諮詢律師。
- **與任何遊戲公司無關。** 遊戲名稱與商標歸各自權利人所有。本專案與任何遊戲公司無關，也未獲其認可。
- **不提供任何擔保。** 本倉庫內容依 MIT 授權「按現狀」提供。在法律允許的最大範圍內，因使用本倉庫內容造成的任何損失、資料遺失、帳號處分或法律後果，作者概不負責。
- **權利人請與我們聯繫。** 如果你認為這裡的內容侵害了你的權利，請提交 Issue，我們會盡快查核處理，必要時移除。遊戲若官方回歸，請支持正版。

使用本倉庫的內容，即表示你已閱讀並同意以上條款。

## 🤝 參與貢獻

用這個技能復活過一款遊戲嗎？踩到新的坑了嗎？非常歡迎透過 Issue 和 PR 提交**新引擎的案例研究**（Cocos、Unreal、Godot、IL2CPP……）以及**失敗紀錄簿的新條目**。

如果它救回了一款你深愛的遊戲，點個 ⭐ 能幫助更多玩家找到它。

怎麼參與（提 Issue、提 PR、成為共同維護者）：見 [CONTRIBUTING.md](../CONTRIBUTING.md)。

## 💚 感謝支持

謝謝每一位在愛發電支持過 SWLab 的朋友，大家的名字都在[感謝名單](SUPPORTERS.md)裡。

## ⭐ 收藏數變化

[![Star History Chart](https://api.star-history.com/svg?repos=Cynthia-wlan9509/offline-game-revival&type=Date)](https://star-history.com/#Cynthia-wlan9509/offline-game-revival&Date)

## 📄 授權

[MIT](../LICENSE)

<sub>Keywords: game preservation · time travel testing · multi-agent · DeepSeek · ChatGPT · Codex · shut down game · server shutdown · offline mode · APK repack · Lua · LayaAir · Unity · Cocos · IL2CPP · HybridCLR · Adobe AIR · WebGL · reverse engineering for preservation · screen recording OCR · keyframe extraction · Claude Code skill · agent skills · 時間快轉測試 · 多 Agent 協作 · 多模型協作 · 停服遊戲 · 遊戲停運 · 單機化 · 離線版 · 遊戲保存 · 螢幕錄影 OCR</sub>
