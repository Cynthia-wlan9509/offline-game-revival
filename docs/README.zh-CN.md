<div align="center">

# 🎮 停服游戏复活术 · Offline Game Revival

### 让 AI Agent 把已经停服的手游，变成一台手机就能玩完的离线纪念版。

**服务器会关，游戏不该消失。**

[English](../README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Русский](README.ru.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-8A2BE2)
![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-D97757)
![Engines](https://img.shields.io/badge/engines-Unity%20%7C%20LayaAir%20%7C%20Cocos%20%7C%20AIR%20%7C%20WebGL-2ea44f)
![License](https://img.shields.io/badge/license-MIT-blue)
[![GitHub stars](https://img.shields.io/github/stars/Cynthia-wlan9509/offline-game-revival?style=flat&logo=github&label=stars&color=f5c518)](https://github.com/Cynthia-wlan9509/offline-game-revival/stargazers)

</div>

---

每年都有大批手游停服。安装包还躺在玩家手机里，可服务器一关，登录不了、读不了档、什么都做不了——那些剧情、角色和回忆，就这样再也打不开了。

**Offline Game Revival** 是一套在真实停服游戏上反复验证过的方法论，打包成 [Agent Skill](https://docs.claude.com/en/docs/claude-code/skills)。把停服游戏的 APK 交给你的编程 Agent（Claude Code，以及其他能读 `SKILL.md` 的 Agent），它就知道怎么把它改成**独立运行的纪念版**：装上就能从头玩到尾，不联网、不 root、不依赖电脑、不靠运行时注入。

这套东西全是我自己摸索出来的。我开始时对游戏开发一窍不通，一个教程都没看过，从第一天起就是在跟 AI 许愿（Claude、DeepSeek、GPT-6 Astra），做不到我想要的样子就让它返工。所以跟别人讲的有重合、有不一样的地方，都很正常。这里的判断方法、流程和踩过的坑，都来自我在多款真实游戏上的试错。

**到目前为止：25 款已停服或即将停服的游戏**，涉及 Unity + Lua、Unity Mono / SLua / uLua、Unity IL2CPP（+ xLua / SLua）、HybridCLR、LayaAir、Cocos（JS / Lua / LuaJIT）、Adobe AIR、NeoX（Python）、Unity WebGL / H5 和原生 Kotlin + Live2D 等技术路线，类型有剧情和约会游戏、卡牌对战、宠物收集养成、修仙游戏、剧情解谜游戏、AI 角色聊天游戏等。完整清单见[在真实游戏上验证过](#-在真实游戏上验证过)。

## ✨ 包含什么

| | |
|---|---|
| 🩺 **先判断能不能救** | 写补丁之前，半天内回答三个问题：游戏规则在不在手机里、游戏本体在不在安装包里、服务器上的数据还能找回多少。剧情、养成、卡牌类大多能救；战斗结果靠服务器算的，或者进游戏后才下载本体的，大多很难。 |
| 🔍 **解包侦察** | 拆开 APK，找到真正的逻辑层（Lua / JS / C# 转译产物），摸清加密方式和资源完整性校验。 |
| ⚡ **更快判断能不能救，啃更硬的侦察**（新） | 快速回答“能不能救”：把原版 APK 装进已 root 的模拟器，断网冷启动。如果完整的登录界面能渲染出来，说明游戏本体和资源都在，挡路的只有登录层。对只有一段被加密的资源包，逐块定位加密的确切范围。规则完全在客户端的小游戏，可以在电脑上无界面运行，一次检查所有关卡。见 [`recon.md`](../skills/offline-game-revival/references/recon.md) 和 [`playtest.md`](../skills/offline-game-revival/references/playtest.md)。 |
| 🧩 **锚点断言补丁** | 唯一构建入口，每一处代码替换都断言锚点存在——上游包一变，构建**大声失败**，绝不把静默失效的补丁发出去。 |
| 🖥️ **本地假服务器** | 拦截 HTTP/JSON 网络层，用本地存档回应几百个接口；附一套"先摸清每个接口的调用方读了哪些字段，再生成安全默认值"的方法。 |
| 📦 **重打包签名** | 重算引擎缓存校验、重建资源表、对齐、签名。含逆向得到的 LayaAir 原生缓存校验算法和加载器补丁。 |
| ✅ **真机验收** | "界面能打开"≠"功能能用"。状态必须真的变化、并且冷启动后依然正确；用游戏自己的新手引导步骤做真实点击验收。 |
| 🛡️ **安全发布**（新） | 发布前，先装上一个公开版本，玩一份存档，再覆盖升级，逐个键对比存档。装到用户自己的手机上时，先备份存档，装完后逐字节比对。改包名，让纪念版能和官方应用并存安装。见 [`verify.md`](../skills/offline-game-revival/references/verify.md) 和 [`patch.md`](../skills/offline-game-revival/references/patch.md)（第 5 节）。 |
| 🎞️ **从截图录屏里抢救数据**（新） | 商店价格、卡池概率、奖励、卡牌数值这些服务端配置会随停服消失。`scripts/harvest.py` 把玩家**几十 GB 的截图和录屏**在本地压成几百 KB 的分类文字——关键帧 → 近似去重 → 本地 OCR → 按界面分组——**全程离线、0 token**，再用 `scripts/llm_structure.py` 批量交给 DeepSeek / OpenAI / 通义 / Kimi / 本地 Ollama，合并成 JSON + CSV。 |
| ⏩ **时间快进测试**（新） | `scripts/timewarp` 把假服务器放进虚拟时钟沙箱：快进几天、模拟杀进程重开、**每次调用自动对账**——回包写着"获得 50 钻石"但存档没变就报错。一秒跑完 30 天游玩，看每道门槛第几天能过。零依赖。 |
| 🤝 **任何 Agent、任何模型**（新） | 通过 `SKILL.md` + `AGENTS.md` 支持 Claude Code、Codex、Cursor、Copilot、OpenCode、Gemini CLI 等；自带 scout / worker / verifier 三种子 agent 角色，贵模型做判断、便宜模型干体力活。没有 Agent？把 `prompts/chat-playbook.md` 贴进 DeepSeek / ChatGPT，照它给的命令跑就行。 |
| 🚦 **开工 → 批次推进 → 独立终验** *（新）* | 给要连跑好几天、没人盯着的大项目：开头让你花两分钟勾一张预授权单；之后一次只推一项，卡住两轮探针或 45 分钟就记下来换下一项；最后换一个会话来验，不信开发线自己报的"全绿"——先把虚的通过降级，再遍历所有按钮、战斗赢一次输一次都对账、领奖中途强杀、虚拟时钟跑 10 天，最后清数据、清空热更目录、断网，连续冷启动两次。预授权单、交接、进度矩阵、bug 清单都有模板。 |
| 🧭 **按引擎分的路线** *（新）* | 每种架构一页：Unity IL2CPP 没有脚本层（同进程内嵌 Python 本地回环服）、Unity Mono / ET / HybridCLR（包内 C# 模拟服）、Cocos JS / Lua / LuaJIT + Protobuf（内存环回、薄壳 Activity 接管）、Unity WebGL / H5 微端（先 H5 跑通再封壳，原版 DLL 常驻做战斗计算）、Adobe AIR + AS3（在统一发送入口后面做包内 AS3 模拟服）。 |
| 🧰 **侦察和防护脚本** *（新）* | 只用 Python 标准库：一次只读侦察 APK（引擎、ABI、ZIP32 上限、加固壳、UnityFS 前缀、资源清单差集）；单设备锁和中文路径安全推送；不顺着目录链接删东西的磁盘熔断；日志裁判；不用 apktool 去掉 `INTERNET` 权限；换 APK 条目时保持音频不压缩；可选的工具钩子，拦住 `adb kill-server`、`svc wifi disable` 这类会打断别的项目模拟器的命令。 |
| 📚 **失败账本** | 约 360 KB、约 540 条真实踩坑记录：现象 → 根因 → 修法。启动竞态崩溃、被悄悄挪到屏幕外的 UI、被假回包"毒化"的复用 XHR、从没落盘的存档…… |

## 🏆 在真实游戏上验证过

这套方法提炼自 25 款已停服（或即将停服）商业手游的复活：

- **案例 A —— Unity + Lua**：完整单机纪念版，在 Android 14 真机上验收。
- **案例 B —— LayaAir 原生 + JavaScript**：本地重写 315 个服务端接口，700+ 条回归断言，主线、战斗、抽卡、宠物、约会、爬塔、活动等主要系统逐项真机点通。
- **案例 C —— Unity 微端（Mono + SLua）**：安装包里只有约四分之一的资源，其余从一位玩家的手机备份里找回；Mono 程序集半加密、带加固壳，本地服务器整个写在 Lua 里。
- **案例 D —— 原生 Kotlin + Live2D 的 AI 聊天**：核心玩法“和角色聊天”原本跑在官方服务器的大模型上。现在聊天改接玩家自己的 OpenAI 兼容接口或本地模型，用游戏原台词写的人设卡和语气样本让角色不出戏；不接模型时，角色用带原声的原台词回话。
- **案例 G —— LayaAir + 长连接 sproto 协议**：整个游戏都在安装包里，所以活儿全在服务端：包里自带协议定义（400 多个请求），各个系统在本地一个个重建，再用一个自动打通关脚本，照着游戏内的新手引导真点真按，找出下一个缺的系统。它教会的东西大部分记在失败账本里：空的默认回包会悄悄锁死功能，领取被拒会给玩家弹出看不懂的报错，假的“虚拟玩家”看着像坏了。
- **案例 H —— Unity IL2CPP 卡牌游戏，没有脚本层**：游戏进程里内嵌一个 Python 运行时当本地服务器，存档用 SQLite，另配一个网页版 GM 页面。847 个协议、18 个系统、133 个活动全部做完，另有 120 个 AI 玩家，保留“在线服”的感觉。
- **案例 I —— Unity WebGL / H5 微端**（237 KB 的 APK，修仙题材）：先做 H5，最后才封壳。游戏原版的 `Hotfix.dll` 常驻当战斗计算进程，所以整条主线（990/990）和全部 9 次天劫都能通关，没改过任何一个公式。
- **案例 J —— Unity Mono / ET Hotfix**（`code.unity3d` + `Hotfix.dll`）：包内自带 C# 服务器；回包晚一帧再发，界面就不会把自己卡死。
- **案例 K —— Unity 2021 IL2CPP + HybridCLR**：15,550 个资源包都带着 22 字节的双层文件头，那是前缀，不是加密。还要把真正的热更 DLL 和被裁剪过的 AOT 元数据 DLL 区分开。
- **案例 L —— Cocos Creator JS + Pomelo**：脚本是 XXTEA + gzip，服务器是包内的内存回环服务器。
- **案例 M —— Cocos2d-Lua**：Lua 直接从包内提供，开发时热推送只要 0.3 秒。
- **案例 N —— Cocos2d-x，两条 Lua 线程 + 原始 TCP + protobuf**：网络层在内存里回环；负的 `int32` 值和被丢掉的默认字段，两个方向都修好了。
- **案例 O —— Cocos2d-x 2.x + LuaJIT 2.1 + 4.2 GB 扩展包**：一个 APK 装不下（ZIP32 的限制），所以数据放在包外；一个很薄的新 Activity 接管启动入口，原来的 DEX 一点没动。
- **案例 P —— Unity Mono**：不用一长串补丁链，改用一棵扁平的覆盖目录树；在宿主上用 Mono.Cecil 打锚点补丁，直接在原清单里去掉 `INTERNET`。
- **案例 Q —— Unity 2018 IL2CPP + SLua 剧情解谜游戏，关服前 7 周开工**：趁官方 CDN 还在，本地 CDN 按游戏实际请求逐个文件镜像下来；改 `libil2cpp` 让客户端指向它，Python 本地服按原版主动发心跳。模拟器上实测：断网冷启 → 登录 → 开场剧情 → 建角 → 主界面 → 第一章。现在服务器已经装进安装包；服务器层的测试把 790 关逐关走了一遍，18 个特殊关在模拟器上全部打通（打的时候连的是电脑上的同一份服务器）。还在做。
- **案例 R —— Cocos2d-x + LuaJIT，数码怪兽收集养成**：包内 Lua 内存环回服，零 `INTERNET`；58 项标准功能、368 条真依赖、12,331 项 Lua 回归；彻底断网的模拟器上连续两次冷启通过。
- **案例 S —— Cocos2d-x 3.11 + LuaJIT 2.0.3，宠物收集养成**，战斗保留原版 C++：201 项清单里 138 项真机实测并重启对账；早期版本和终版都复活了。
- **案例 T —— Adobe AIR + AS3，魔物孵化与牧场**：主 SWF 伪装成 `.app` 文件；在统一发送入口截获，包内 AS3 模拟服，Local Store 原子存档，原生扩展换成本地门面；三轮真机验收。
- **案例 U —— Cocos2d-x 3.6 + LuaJIT 2.0.3，召唤收集养成**：保留原版战斗，纯 Lua 本地服；138 个模块里 50 个真机对账、82 个宿主测试闭环。
- **案例 V —— Unity 4.6 Mono + uLua**：原版 C# 战斗（13,456 个方法）一行不改；宿主 16,048 项全绿，ARM 和 x86 模拟器上打通第 1–2 章共 14 关，升级时存档迁移。
- **案例 W —— Unity 2018 IL2CPP + xLua 卡牌 RPG**：保留原界面和战斗演出，包内 Lua 模拟服 + 本地账本；554/554 条记录对账，1,264 次网络采样零外连。
- **案例 X —— Cocos Creator 3 角色扮演，战斗由服务器算，关服前 8 周开工**：先录玩家自己的号，再把服务器重写成谁都能新建角色从头玩，安装包里不带录制账号的任何数据。战斗的对拼规则拿 23 场真实战斗的 396 个动作逐个核对过。断网在模拟器上验收，没有对外发布。
- **案例 Y —— NeoX 引擎、Python 脚本的卡牌对战**（只做到离线演示，暂停中）：约 4.7 万个脚本文件还原成源码；战斗本来就在手机里算，活儿都在服务器一侧。模拟器上走通：假登录 → 主场景 → 对战和课堂 → 主线第 1 关结算并存档。同引擎还有别的游戏在运营，所以只写方法。

还有一款半天就停了：游戏本体是进游戏后才下载的，服务器一关就没了。

案例 A–D、G、Q、X、Y 写成了完整的案例研究（已脱敏），收录在 [`references/`](../skills/offline-game-revival/references)。案例 E 和 F 并入了各参考文件，案例 H–P 并入了按引擎分的路线页（`route-*.md`）、"开工 → 批次推进 → 独立终验"流程和失败账本。

## 💸 花了多少

大部分工作是用 Claude Code（订阅制）完成的。为了让大家对规模有个数，下面是本地会话记录（含子代理）里的 token 用量，按 Anthropic API 标价折算成钱——只是折算，不是实际扣费，实际付的是订阅费。

| 案例 | 有用量的天数 | token | 按 API 标价折算 |
|---|---|---|---|
| A —— Unity + Lua | 28 | 84 亿 | ≈ $2,470（约 1.8 万元） |
| B —— LayaAir 原生 + JS | 16 | 32 亿 | ≈ $910 |
| C —— Unity 微端（Mono + SLua） | 10 | 25 亿 | ≈ $690 |
| D —— 原生 Kotlin + Live2D 的 AI 聊天 | 4 | 4.1 亿 | ≈ $115 |
| 只侦察了一天就放弃的一款 | 1 | 0.6 亿 | ≈ $26 |
| 游戏复活合计（A + B + C + D，外加放弃的那款） | | 146 亿 | ≈ $4,215（约 3 万元） |

表里只算 Claude。算上下面的 Codex 阶段，总计约 168.5 亿 token，约 $4,635（约 3.3 万元）。

- 98.7% 是缓存读取：AI 每一轮都要把前面的对话重新读一遍，这部分单价很低。AI 真正写出来的只有约 3300 万 token。（这两个数按这几款游戏的 Claude 用量统计，没有按案例拆。）
- 案例 A 早期有约 10 天是在 Codex 里跑的，背后接的是 DeepSeek V4.1 Flash 和 GPT-6 Astra，一共约 22.5 亿 token，按标价约 $420（约 3,000 元）。其中 DeepSeek 约 20 亿 token，只要约 $27–54（约 190–380 元，按空闲价到高峰价）；GPT-6 Astra 约 2.6 亿 token，约 $387（约 2,750 元）。
- 天数是有用量的天数。各款都包含后来的修 bug，D 才做完几天，所以它的低价不能直接当成“做一款的价格”。
- 统计截至 2026-11-04，汇率按 1 美元 ≈ 7.1 元。

## 🚀 安装

**Claude Code（插件市场）**

```bash
/plugin marketplace add Cynthia-wlan9509/offline-game-revival
/plugin install offline-game-revival@offline-game-revival
```

**支持 Agent Skills 的 Agent**（Claude Code、OpenAI Codex、Cursor、GitHub Copilot、OpenCode、Goose……）——把目录复制进对应的 skills 目录：

```bash
git clone https://github.com/Cynthia-wlan9509/offline-game-revival
cp -r offline-game-revival/skills/offline-game-revival ~/.claude/skills/   # Claude Code
cp -r offline-game-revival/skills/offline-game-revival ~/.codex/skills/    # Codex
```

其它 Agent 会读仓库根目录的 [`AGENTS.md`](../AGENTS.md)，由它指向 skill。子 agent 角色在 [`agents/`](../agents)。

**只有聊天网页（DeepSeek / ChatGPT / Kimi）**——第一条消息贴 [`prompts/chat-playbook.md`](../prompts/chat-playbook.md)，模型就成了你的主程，你按它给的命令跑、把输出贴回去。

**要跑好几天的大项目**——三段可以直接复制的提示词（只读侦察 → 从开工到最终验收 → 中断后接着做），另外讲了怎么装进 Antigravity：[`prompts/three-stage-prompts.md`](../prompts/three-stage-prompts.md)。在好几台电脑上干活？用 [`prompts/merge-lessons.md`](../prompts/merge-lessons.md) 把每台电脑的经验合并回来。

然后直接说：*"这个游戏停服了，帮我做成离线版"*，或者 *"从这 15 GB 录屏里把商店价格和卡池概率整理出来"*。

## 🎞️ 单独使用：从录屏里抢救数据

不需要 Agent 也能用：

```bash
pip install -r skills/offline-game-revival/scripts/requirements.txt
python skills/offline-game-revival/scripts/harvest.py ./玩家录屏 ./out --limit 50   # 先试跑
python skills/offline-game-revival/scripts/harvest.py ./玩家录屏 ./out              # 全量，可中断续跑
export DEEPSEEK_API_KEY=sk-...                                                       # PowerShell：$env:DEEPSEEK_API_KEY="sk-..."
python skills/offline-game-revival/scripts/llm_structure.py ./out --limit 2           # 先结构化 2 块看质量
python skills/offline-game-revival/scripts/llm_structure.py ./out                     # 全量 → out/structured/merged.json
```

- **只留有用的帧**：画面"变了而且停稳了"才保留，跳过转场动画和拖影；长列表滚动也会定时取帧。
- **跨来源去重**：同一个界面的截图和录屏帧会合并（忽略状态栏的时间电量）。
- **本地 OCR**（RapidOCR / ONNX，纯 CPU，中日韩英），带坐标和阅读顺序。
- **输出**：`for_llm/*.txt` 分块 + 现成的提示词和 JSON 格式，见 [`media-harvest.md`](../skills/offline-game-revival/references/media-harvest.md)；`llm_structure.py` 合并所有回答并标出互相矛盾的数值。

## ⏩ 单独使用：时间快进测试

```bash
node skills/offline-game-revival/scripts/timewarp/examples/mini.test.js            # 51 项通过
BUGGY=1 node skills/offline-game-revival/scripts/timewarp/examples/mini.test.js    # 抓出 3 个埋好的 bug
```

把 `timewarp.create({ files, entry, inventory, granted })` 指向你自己的假服务器即可。值得测的时间类 bug 清单（重置时刻、签到循环、回复上限、计时、重启持久化）见 [`timewarp.md`](../skills/offline-game-revival/references/timewarp.md)。

## 🌙 夜间值班（第二个 skill）

[`skills/night-shift`](../skills/night-shift/SKILL.md) 让 agent 在你睡觉或离开几个小时的时候，自己把一份待办清单往前推。把填空模板 [`NIGHT-RUN.md`](../skills/night-shift/templates/NIGHT-RUN.md) 复制进项目，过一遍两分钟的开跑前检查，然后不给间隔地启动 `/loop`。之后 agent 自己定醒来节奏，一次只做一项，体力活交给子代理；每个「完成」都要有证据、单独提交。要问你的事先用最保守的默认值，最后交一份五段式报告。和游戏无关的项目也能用。

在 case C 上，第一晚 4 个多小时，模拟器上验证了 11 项，每项都有截图或日志和提交，派了 5 个 worker，用了一个 5 小时额度窗口的一半左右；另一晚让它在模拟器上乱点 3000 次，0 闪退。

它依赖 Claude Code 桌面版的能力（`/loop`、`ScheduleWakeup`、`request_keep_awake`、`get_usage`、`start_session`）；缺了哪个怎么退化，skill 里写了（纯命令行里没有并行会话，就改用子代理）。插件安装会一起装上；手动复制：`cp -r offline-game-revival/skills/night-shift ~/.claude/skills/`。

## 🐞 收集 bug 反馈

发布你自己做的游戏，或者在授权下分发的版本、二创、同人作品之后，bug 会不断冒出来。skill 的 [`distribution.md`](../skills/offline-game-revival/references/distribution.md) 第 7 节写了这条流水线：玩家在论坛发帖，机器人收集、归类，agent 复现、修复、起草回复，你点头之后才发出去。现成的 Discord 机器人也开源了：[hearback](https://github.com/Cynthia-wlan9509/hearback)。

## 🧭 核心理念

1. **在打包期改脚本，不在运行时注入。** 能跑通的 Frida 脚本也永远离不开注入；写进包里的改动装上就能用。
2. **单一入口 + 锚点断言。** 静默跳过会把坏包发出去。
3. **产物不是源码。** 改补丁脚本，永远不要手改输出。
4. **"能打开"不等于"能用"。** 验证状态变化、扛住重启，把"已验证"和"仅实现"分开写。

## ⚖️ 使用须知与免责声明

本仓库仅用于**学习和研究游戏软件的设计思想与原理**，以及保存官方服务已经结束的游戏。这里只有方法和作者自己写的工具。

- **这里不提供下载。** 本仓库不包含游戏资源、游戏代码、解密或签名密钥，也不包含任何安装包，不提供下载，请不要在这里索要。
- **请勿让安装包随意扩散。** 做出来的东西请仅用于你合法取得的副本，个人、非商业使用。请不要公开发布或倒卖改版安装包、游戏资源和密钥，不要架设私服牟利。
- **只用于官方服务已经结束的游戏。** 请不要用于仍在运营的游戏，不要用来作弊、绕过反作弊，或做损害其他玩家和版权方利益的事。
- **遵守你所在地的法律，后果自负。** 在中国大陆，《著作权法》和《计算机软件保护条例》保护软件著作权；未经许可复制、传播改版游戏，运营私服，制作或销售外挂，可能构成侵权，情节严重的还可能涉嫌犯罪。其他国家和地区的规定各不相同。本仓库内容不构成法律意见，也不表示任何具体用法是合法的；拿不准时，请先咨询律师。
- **与任何游戏公司无关。** 游戏名称和商标归各自权利人所有。本项目与任何游戏公司没有关联，也未获其认可。
- **不提供任何担保。** 本仓库内容按 MIT 许可证"按原样"提供。在法律允许的最大范围内，因使用本仓库内容造成的任何损失、数据丢失、账号处罚或法律后果，作者概不负责。
- **权利人请联系我们。** 如果你认为这里的内容侵犯了你的权利，请提交 Issue，我们会尽快核实处理，必要时删除。游戏如果官方回归，请支持正版。

使用本仓库的内容，即表示你已阅读并同意以上条款。

## 🤝 参与贡献

用这个 skill 复活了一款游戏？踩到了新坑？非常欢迎**新引擎案例**（Cocos、Unreal、Godot、IL2CPP……）和**失败账本新条目**。

- **反馈或提问**：开一个 [Issue](https://github.com/Cynthia-wlan9509/offline-game-revival/issues)。
- **想改内容**：Fork 仓库，改完提 Pull Request（PR）。每个 PR 都会先审再合并。
- **想一起维护**：合并过几个 PR 后，在 Issue 里说一声，可以邀请你成为协作者，直接有修改权限。

什么能放进仓库、什么不能（不放游戏资源、密钥、玩家数据），见 [CONTRIBUTING.md](../CONTRIBUTING.md)。

如果它帮你救回了一款心爱的游戏，点个 ⭐ 能让更多玩家找到它。

## 💚 感谢支持

谢谢每一位在爱发电支持过 SWLab 的朋友，大家的名字都在[感谢名单](SUPPORTERS.md)里。

## ⭐ 收藏数变化

[![Star History Chart](https://api.star-history.com/svg?repos=Cynthia-wlan9509/offline-game-revival&type=Date)](https://star-history.com/#Cynthia-wlan9509/offline-game-revival&Date)

## 📄 许可证

[MIT](../LICENSE)

<sub>关键词：时间快进测试 · 多 Agent 分工 · DeepSeek · ChatGPT · Codex · 停服游戏 · 游戏停服 · 单机化 · 离线版 · 纪念版 · 游戏保存 · 手游复活 · APK 重打包 · Lua · LayaAir · Unity · 录屏抽帧 · 截图 OCR · Claude Code skill · Agent Skills · game preservation · shut down game · offline mode</sub>
