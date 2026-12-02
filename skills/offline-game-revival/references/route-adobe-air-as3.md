# 引擎路线：Adobe AIR + AS3，包内 AS3 模拟服

适用：安卓包里是 Adobe AIR 运行时，游戏逻辑在 SWF 里（案例 T，2026-11）。海量明文剧情 JSON 容易让人误判成"脚本游戏"，先按下面认引擎。

## 1. 认出是 AIR

- 包名常以 `air.` 开头；`lib/<abi>/libCore.so` 是 AIR 运行时。
- `assets/` 里一个小 SWF 是启动壳，另一个后缀可能是 `.app` 的大文件其实是**未压缩的 SWF**，主逻辑在里面。用文件头 `FWS` / `CWS` / `ZWS` 认，别看后缀。
- 原生能力（支付、渠道、推送）走 ANE 扩展，每个扩展自带一个 `library.swf`。

## 2. 解和改

- 用 FFDec 导出 AS3 源码。补丁写成独立的 `.as` 文件，由构建脚本用 `ffdec -air -importScript` 重编进两个 SWF，不手改反编译结果。
- 反编译文本不等于原逻辑：三元式、`try/catch/finally` 可能被还原错，**以 P-code 为准**。改完要审 AVM2 的控制流、栈和作用域，FFDec 重编 `try/finally` 出过 `VerifyError #1030/#1031`，电脑上的模拟测试测不出来，只有真机报。
- **新增的类必须真正编进 ABC**：只替换已有脚本时，新类不会进定义表，字符串搜得到也没用。缺 `import` 会在运行时报 `ReferenceError #1065`；毫秒时间戳用 `Number`，别用 `uint`（会溢出）。

## 3. 本地服放哪、怎么接

- 原版网络集中在一个发送入口（例如 `NetCenter.send`），HTTP + JSON + AES-ECB，全游戏一百多处调用都经过它。**在这个入口截获**，改走包内的 AS3 模拟模块，包里零 Socket、零 `INTERNET`。
- 写接口照原回包字段回，查不到规则的显式拒绝，别默认成功（`red-lines.md`）。

## 4. 存档

- 写在 AIR 的 Local Store：主档 + `tmp` + `.bak` 三件套。读档顺序：半截的 `tmp` 丢弃回主档；完整的 `tmp` 比 revision 取新的；主档坏了从 `.bak` 恢复。强杀测试要覆盖"写 tmp 写到一半"。

## 5. ANE 扩展

- 原生 SDK 换成包内的本地门面扩展，保留原扩展 ID 和函数名，原客户端仍会调的生命周期函数（初始化、登录回调）照常返回。
- 动态加载的 SWF 直接 `new ExtensionContext` 会报 `#2113`，要用扩展自己包装好的那层；四个扩展要一起换，别漏一个。
- ANE 的通信封装在扩展自己的 `library.swf` 里，改它而不是改主 SWF。

## 6. 构建与覆盖安装

- 构建脚本出包后 `apksigner verify` 看 v1/v2/v3，删掉中间的 unsigned / aligned / idsig，`dist/` 只留最终 APK；正式包检查 `INTERNET` 为 0、没有开发字符串。
- **覆盖安装后仍跑旧脚本**：AIR 把 SWF 解到 `cache/app/<id>/assets`，版本号不变时不会重新解。开发期只清这个包的解压缓存（保留 Local Store），然后核对实际在跑的 SWF 的哈希；正式包每次发版换一个构建号。

## 7. 已知局限

- 部分模拟器内核不支持 `iptables -m owner`，按 UID 断网做不了，可以改用 `ip rule ... uidrange ... unreachable`（见 `pitfalls/device-emulator.md`），或者老老实实关模拟器网络做真断网验收。

相关坑：`pitfalls/patch-build.md`（AS3 import、ABC 定义、AVM2 控制流、ANE）、`pitfalls/device-emulator.md`（AIR 覆盖安装缓存）、`pitfalls/recon-unpack.md`（明文 JSON 误导引擎判断）。
