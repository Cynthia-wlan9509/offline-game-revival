# 案例 Q：关服前 7 周开工的 Unity IL2CPP + SLua 剧情解谜手游

还没关服就开始做的一例：游戏已经关了注册和充值，公告写着几周后关登录。手上的材料只有一份玩家的小米手机备份（终版客户端 + 部分热更资源）。

## 摸底

- 引擎：Unity 2018.4 IL2CPP + SLua。Lua 源码一部分在 Resources 里（每个 TextAsset 一个文件，路径表在 `globalgamemanagers` 的 ResourceManager），一部分在热更目录 `files/Update/ResData/Lua/`。
- 加密：Lua 和配置表按 4 字节密钥循环异或，最后 1 字节是明文。猜想用 20 个样本编译验证（见 pitfalls/recon-unpack.md）。
- 热更加载：`persistentDataPath/Update/ResData/Lua/<路径>.txt` 存在就读，不校验 md5。开发期热推直接写这里，同时改 `update.info` 保持一致。
- 协议：TCP，大端包头 `int32 长度（含 12 字节头）| int16 消息号 | int16 序号 | int32 crc`，protobuf 消息体按会话号异或（少数几条不加密），客户端不校验 crc。proto 描述符在资源包里能直接导出，消息号来自 C# 的枚举。
- 备份格式和解法同案例 C（MIUI 头 + Android Backup v5 + tar，流式解，不落中间文件）。

## 做法

1. 改 `libil2cpp.so` 里取 CDN 地址的函数，让默认分支返回 `http://127.0.0.1:<端口>`。改之前先查 InjectFix 热补丁有没有把目标函数换掉（见 pitfalls/patch-build.md）。
2. 本地 CDN：覆盖层（自己写的服务器列表、公告）+ 官方镜像。关服前开 `--mirror`，缺的文件现拉现存。
3. Python 本地游戏服：按 proto 描述符编解码，主动发心跳，登录收尾的推送顺序照原版走完。
4. Lua 补丁：登录面板去掉 SDK 登录、固定本地账号、打开即自动登录。全部写在带断言的生成脚本里，秒级热推。
5. 模拟停服：按应用 UID 用 iptables 拒绝除回环外的出站，`adb reverse` 把游戏服和 CDN 端口接回电脑。

## 做到哪

[实测] 断网冷启 → 本地 CDN 版本检查 → 登录 → 开场剧情 → 建角 → 主界面 → 调查事件 → 引子章节剧情。录了一段 3 分半的无声演示（Android 9 的 `screenrecord` 不录音）。

还没做：后续章节的协议、登录时下发的几百个配置字段的真值、把服务器嵌进 APK（走 `route-unity-il2cpp-python.md` 或 Lua 内存环回）、去掉渠道 SDK 和 `INTERNET`、32 位 ABI。

## 这例教会的

- **关服前的每一天都值钱**：先把能公开拿到的资源（CDN）攒下来，真服回包只能用玩家自己的账号录，开工第一周就要和用户商量。
- **"点了没反应"先查补丁有没有加载**，别在界面上连改三版。
- **心跳谁先发要看原版**，不是所有游戏都是客户端先发。
