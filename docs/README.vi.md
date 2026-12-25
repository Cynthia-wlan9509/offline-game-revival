<div align="center">

# 🎮 Offline Game Revival

### Một agent skill AI giúp hồi sinh các game mobile đã ngừng vận hành — hoàn toàn offline, chạy trên điện thoại thật.

**Máy chủ có thể tắt, nhưng game thì không nên chết theo.**

[English](../README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Русский](README.ru.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-8A2BE2)
![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-D97757)
![Engines](https://img.shields.io/badge/engines-Unity%20%7C%20LayaAir%20%7C%20Cocos%20%7C%20AIR%20%7C%20WebGL-2ea44f)
![License](https://img.shields.io/badge/license-MIT-blue)
[![GitHub stars](https://img.shields.io/github/stars/Cynthia-wlan9509/offline-game-revival?style=flat&logo=github&label=stars&color=f5c518)](https://github.com/Cynthia-wlan9509/offline-game-revival/stargazers)

</div>

---

Mỗi năm có hàng trăm game mobile đóng cửa. File APK vẫn nằm trong điện thoại của người chơi, nhưng không có máy chủ thì không thể đăng nhập, không tải được dữ liệu lưu, không làm được gì cả. Bao nhiêu năm cốt truyện, nhân vật và kỷ niệm bỗng nằm ngoài tầm với.

**Offline Game Revival** là một cẩm nang đã được thử lửa thực tế, đóng gói thành [Agent Skill](https://docs.claude.com/en/docs/claude-code/skills). Chỉ cần trỏ agent lập trình của bạn (Claude Code và các agent khác đọc được `SKILL.md`) vào file APK của một game đã chết, nó sẽ biết cách biến game đó thành một **bản tưởng niệm chạy độc lập**: cài APK là chơi trọn game — không cần mạng, không cần root, không cần PC, không cần chèn mã lúc chạy.

Tất cả những điều này đều do tôi tự mày mò ra. Lúc bắt đầu tôi không biết gì về phát triển game và chưa từng đọc một hướng dẫn nào; ngay từ ngày đầu, tôi chỉ việc ước với AI (Claude, DeepSeek, GPT-6 Astra) và bắt nó làm lại khi kết quả chưa đúng ý. Vì vậy, có chỗ trùng hay khác với điều người khác nói đều là chuyện bình thường. Cách đánh giá, quy trình và những cái bẫy ghi ở đây đều đến từ việc tôi tự thử và sai trên nhiều game thật.

**Cho đến nay: 25 game** đã hoặc sắp bị tắt máy chủ, chạy trên Unity + Lua, Unity Mono / SLua / uLua, Unity IL2CPP (+ xLua / SLua), HybridCLR, LayaAir, Cocos (JS / Lua / LuaJIT), Adobe AIR, NeoX (Python), Unity WebGL / H5 và Kotlin native + Live2D — game cốt truyện và hẹn hò, game đấu thẻ bài, game sưu tầm quái vật, một game tiên hiệp, một game giải đố cốt truyện, một game chat với nhân vật AI và nhiều game khác. Danh sách đầy đủ nằm ở mục [Đã kiểm chứng trên game thật](#-đã-kiểm-chứng-trên-game-thật).

## ✨ Bên trong có gì

| | |
|---|---|
| 🔍 **Trinh sát (Recon)** | Giải nén APK, tìm ra tầng logic thật sự (Lua / JS / C# đã transpile), nhận diện mã hóa và các bước kiểm tra tính toàn vẹn tài nguyên. |
| ⚡ **Phân loại nhanh hơn & trinh sát sâu hơn** *(mới)* | Trả lời nhanh câu hỏi "có cứu được không?": cài APK gốc trên máy ảo đã root, ngắt mạng rồi khởi động lạnh. Nếu màn hình đăng nhập hiển thị đầy đủ, nghĩa là game và tài nguyên vẫn còn đó, chỉ có tầng đăng nhập là vướng đường. Với các asset bundle chỉ mã hóa một đoạn, hãy xác định chính xác cửa sổ được mã hóa theo từng khối. Các mini-game có toàn bộ luật chơi nằm ở client có thể chạy headless trên PC, nhờ đó kiểm tra được mọi màn chơi cùng lúc. Xem [`recon.md`](../skills/offline-game-revival/references/recon.md) và [`playtest.md`](../skills/offline-game-revival/references/playtest.md). |
| 🧩 **Vá lỗi có kiểm tra điểm neo** | Chỉ một điểm vào cho quá trình build. Mỗi lần thay thế mã đều kiểm tra điểm neo của nó — nếu gói gốc thay đổi, bản build sẽ *báo lỗi ầm ĩ* thay vì âm thầm tung ra một bản vá hỏng. |
| 🖥️ **Máy chủ giả cục bộ** | Chặn tầng HTTP/JSON và trả lời hàng trăm endpoint từ dữ liệu lưu cục bộ. Kèm phương pháp lập bản đồ xem ai gọi từng endpoint và nó đọc gì, rồi sinh ra các giá trị mặc định an toàn. |
| 📦 **Đóng gói lại & ký lại** | Tính lại checksum cache của engine, dựng lại bảng tài nguyên, zipalign, ký. Gồm thuật toán checksum cache được dịch ngược và các bản vá loader cho LayaAir native. |
| ✅ **Nghiệm thu trên thiết bị** | "Màn hình mở được" ≠ "chạy được". Trạng thái phải thực sự thay đổi và còn nguyên sau khi khởi động lại hoàn toàn. Kiểm thử theo hướng dẫn: làm theo từng bước hướng dẫn của chính game bằng những cú chạm thật. |
| 🛡️ **Phát hành an toàn** *(mới)* | Trước khi phát hành, hãy cài bản công khai trước đó, chơi một file save, nâng cấp đè lên rồi so sánh file save từng khóa một. Khi cài trên điện thoại của chính người dùng, hãy sao lưu file save trước và so sánh từng byte sau đó. Đổi tên gói để bản tưởng niệm cài song song được với app chính thức. Xem [`verify.md`](../skills/offline-game-revival/references/verify.md) và [`patch.md`](../skills/offline-game-revival/references/patch.md) (mục 5). |
| 🎞️ **Cứu dữ liệu từ ảnh chụp & video quay màn hình** *(mới)* | Các con số phía máy chủ (giá cửa hàng, tỉ lệ gacha, phần thưởng, chỉ số thẻ) sẽ mất cùng máy chủ. `scripts/harvest.py` biến **hàng chục GB ảnh chụp và video quay màn hình của người chơi** thành vài trăm KB văn bản đã phân loại — khung hình chính → loại bỏ ảnh gần trùng → OCR cục bộ → gom nhóm theo từng màn hình — **hoàn toàn offline, không tốn token**, sau đó `scripts/llm_structure.py` xử lý hàng loạt qua DeepSeek / OpenAI / Qwen / Kimi / Ollama cục bộ và gộp thành JSON + CSV. |
| ⏩ **Kiểm thử du hành thời gian** *(mới)* | `scripts/timewarp` chạy server giả của bạn trong sandbox có đồng hồ ảo: tua nhanh nhiều ngày, khởi động lại app và **kiểm toán mọi phần thưởng** — nếu phản hồi ghi "+50 gem" mà file save không đổi thì test thất bại. Mô phỏng 30 ngày chơi trong một giây và xem mỗi cột mốc mở được vào ngày thứ mấy. Không phụ thuộc thư viện nào. |
| 🤝 **Agent nào, model nào cũng được** *(mới)* | Chạy được với Claude Code, Codex, Cursor, Copilot, OpenCode, Gemini CLI… qua `SKILL.md` + `AGENTS.md`. Có sẵn các vai trò sub-agent (scout / worker / verifier) để model đắt tiền ra quyết định, còn model rẻ làm phần việc chân tay. Không có agent nào cả? Dán `prompts/chat-playbook.md` vào DeepSeek / ChatGPT rồi chạy các lệnh nó đưa ra. |
| 🚦 **Khởi động → theo lô → QA độc lập** *(mới)* | Dành cho dự án lớn chạy nhiều ngày không ai trông: đầu tiên là một phiếu tiền ủy quyền làm trong hai phút, sau đó mỗi lần chỉ làm một lô với giới hạn thời gian cứng (hai vòng thăm dò hoặc 45 phút không tiến triển → ghi lại rồi chuyển sang việc khác), và cuối cùng là một phiên riêng nghiệm thu, không tin vào "toàn xanh" của nhánh phát triển: các lượt pass lạc quan bị hạ xuống, mọi nút đều được duyệt qua, trận đấu thắng *và* thua đều đối chiếu với sổ, tắt tiến trình giữa chừng một giao dịch, chạy 10 ngày ảo, rồi dữ liệu sạch + thư mục hot-update trống + tắt mạng, khởi động nguội hai lần. Có sẵn mẫu cho phiếu ủy quyền, bàn giao, ma trận tiến độ và danh sách bug. |
| 🧭 **Lộ trình theo engine** *(mới)* | Mỗi kiến trúc một trang: Unity IL2CPP không có lớp script (server Python loopback nhúng trong cùng tiến trình), Unity Mono / ET / HybridCLR (server C# nằm trong gói), Cocos JS / Lua / LuaJIT + Protobuf (loopback trong bộ nhớ, Activity mỏng tiếp quản), Unity WebGL / client mini H5 (chạy H5 trước, bọc vỏ sau cùng, DLL gốc chạy thường trú làm worker tính trận đấu), Adobe AIR + AS3 (server AS3 trong gói, đặt sau điểm vào gửi duy nhất). |
| 🧰 **Script trinh sát & bảo vệ** *(mới)* | Chỉ dùng thư viện chuẩn của Python: trinh sát APK một lần và chỉ đọc (engine, ABI, giới hạn ZIP32, packer, tiền tố UnityFS, khác biệt manifest), khóa một thiết bị duy nhất kèm cách push an toàn cho đường dẫn không phải ASCII, cầu chì giới hạn dung lượng ổ đĩa không đi theo junction, log oracle, gỡ `INTERNET` mà không cần apktool, công cụ thay entry APK giữ nguyên âm thanh không nén, và một hook tùy chọn chặn `adb kill-server`, `svc wifi disable` cùng các lệnh khác làm hỏng trình giả lập của dự án khác. |
| 📚 **Sổ ghi lỗi** | Khoảng 360 KB và khoảng 540 mục về những cái bẫy có thật: triệu chứng → nguyên nhân gốc → cách sửa. Crash do race condition lúc khởi động, UI âm thầm trôi ra ngoài màn hình, đối tượng XHR trong pool bị phản hồi giả "đầu độc", dữ liệu lưu không bao giờ được ghi xuống đĩa… |

## 🏆 Đã kiểm chứng trên game thật

Cẩm nang này được đúc kết từ việc hồi sinh 25 game mobile thương mại đã bị tắt máy chủ (hoặc sắp bị tắt):

- **Trường hợp A — Unity + Lua**: bản tưởng niệm chơi đơn đầy đủ, đã kiểm chứng trên một điện thoại Android 14 thật.
- **Trường hợp B — LayaAir native + JavaScript**: 315 endpoint của máy chủ được cài đặt lại cục bộ, hơn 700 assertion hồi quy, và tất cả hệ thống chính (chương cốt truyện, chiến đấu, gacha, thú cưng, hẹn hò, tháp, sự kiện) đều được bấm thử trực tiếp trên thiết bị.
- **Trường hợp C — micro client Unity (Mono + SLua)**: APK chỉ chứa khoảng một phần tư tài nguyên của game; phần còn lại lấy từ bản sao lưu điện thoại của một người chơi. Assembly Mono mã hóa một nửa, một lớp packer, và một máy chủ cục bộ viết hoàn toàn bằng Lua.
- **Trường hợp D — Kotlin native + Live2D, trò chuyện với nhân vật AI**: tính năng cốt lõi, trò chuyện với nhân vật, chạy trên LLM ở máy chủ của nhà phát hành. Giờ phần trò chuyện được nối tới API tương thích OpenAI của chính người chơi hoặc một mô hình cục bộ; thẻ nhân vật và câu thoại mẫu lấy từ kịch bản gốc giữ cho nhân vật không lệch vai. Khi không có mô hình, nhân vật trả lời bằng các câu thoại gốc có lồng tiếng.
- **Trường hợp G — LayaAir + giao thức sproto kết nối dài**: toàn bộ game nằm trong APK, nên việc chính là phía máy chủ: gói cài đặt mang theo lược đồ giao thức riêng (400+ request), các hệ thống được dựng lại cục bộ từng cái một, cùng một script tự chơi làm theo hướng dẫn trong game bằng các cú chạm thật để tìm hệ thống còn thiếu tiếp theo. Phần lớn bài học nằm trong sổ ghi lỗi: phản hồi mặc định rỗng âm thầm khóa tính năng, việc từ chối nhận thưởng hiện cho người chơi một lỗi vô nghĩa, và "người chơi ảo" giả trông như bị hỏng.
- **Trường hợp H — game thẻ bài Unity IL2CPP, không có lớp script**: runtime Python nhúng ngay trong tiến trình của game đóng vai máy chủ cục bộ, lưu bằng SQLite, kèm một trang web GM. Đã xong cả 847 giao thức, 18 hệ thống và 133 sự kiện, cộng thêm 120 người chơi AI giữ cảm giác "máy chủ đang chạy".
- **Trường hợp I — micro client Unity WebGL / H5** (APK 237 KB, tiên hiệp): làm H5 trước, bọc vỏ sau cùng. `Hotfix.dll` gốc của game chạy thường trú làm worker tính chiến đấu, nên toàn bộ cốt truyện chính (990/990) và cả 9 lần độ kiếp đều qua được mà không đổi một công thức nào.
- **Trường hợp J — Unity Mono / ET Hotfix** (`code.unity3d` + `Hotfix.dll`): máy chủ C# nằm trong gói; phản hồi được trả về chậm một frame để giao diện không tự khóa mình.
- **Trường hợp K — Unity 2021 IL2CPP + HybridCLR**: toàn bộ 15,550 bundle mang một header kép 22 byte — đó là tiền tố, không phải mã hóa. DLL hot-update thật được tách khỏi các DLL metadata AOT đã bị cắt bớt.
- **Trường hợp L — Cocos Creator JS + Pomelo**: script XXTEA + gzip, máy chủ loopback trong bộ nhớ nằm ngay trong gói.
- **Trường hợp M — Cocos2d-Lua**: Lua được phục vụ từ bên trong gói, hot push trong lúc phát triển chỉ mất 0,3 giây.
- **Trường hợp N — Cocos2d-x, hai luồng Lua + TCP thô + protobuf**: tầng mạng được loopback trong bộ nhớ; giá trị `int32` âm và các trường mặc định bị bỏ qua đã được sửa cả hai chiều.
- **Trường hợp O — Cocos2d-x 2.x + LuaJIT 2.1 + gói mở rộng 4.2 GB**: quá lớn cho một APK (giới hạn ZIP32), nên dữ liệu nằm bên ngoài; một Activity mới mỏng nhẹ tiếp quản launcher mà không động đến DEX gốc.
- **Trường hợp P — Unity Mono**: một cây override phẳng thay cho chuỗi patch dài, patch neo bằng Mono.Cecil trên host, và `INTERNET` được gỡ thẳng trong manifest.
- **Trường hợp Q — Unity 2018 IL2CPP + SLua, game giải đố cốt truyện, bắt đầu bảy tuần trước khi đóng cửa**: khi CDN chính thức còn sống, một CDN cục bộ sao chép nó từng file theo yêu cầu của game; `libil2cpp` được patch để trỏ về đó, và một server cục bộ bằng Python gửi các heartbeat mà client chờ. Khởi động nguội offline → đăng nhập → cốt truyện mở đầu → tạo nhân vật → màn hình chính → chương đầu, đã kiểm chứng trên giả lập. Giờ server đã nằm trong gói cài đặt, một bài kiểm thử phía server đi qua cả 790 màn, và cả 18 màn đặc biệt đã được vượt qua trên giả lập (kết nối tới cùng server đó chạy trên PC). Vẫn đang làm.
- **Trường hợp R — Cocos2d-x + LuaJIT, sưu tầm quái vật**: server loopback Lua trong bộ nhớ, không có `INTERNET`; 58 tính năng chuẩn, 368 phụ thuộc đã truy vết, 12,331 phép kiểm tra hồi quy Lua; hai lần khởi động nguội trên giả lập bị ngắt mạng hoàn toàn đều đạt.
- **Trường hợp S — Cocos2d-x 3.11 + LuaJIT 2.0.3, sưu tầm sinh vật**: phần chiến đấu giữ nguyên C++ gốc: 201 mục trong danh sách kiểm, 138 mục được thử trên thiết bị kèm đối chiếu sau khi khởi động lại; cả bản đầu lẫn bản cuối đều được hồi sinh.
- **Trường hợp T — Adobe AIR + AS3, ấp quái vật và nông trại**: file SWF chính được ngụy trang thành file `.app`; chặn một điểm vào gửi duy nhất, server AS3 trong gói, lưu atomic trong Local Store, extension native được thay bằng stub cục bộ; ba vòng nghiệm thu trên thiết bị.
- **Trường hợp U — Cocos2d-x 3.6 + LuaJIT 2.0.3, triệu hồi và sưu tầm**: giữ nguyên phần chiến đấu gốc, server cục bộ thuần Lua; trong 138 module, 50 module được đối chiếu trên thiết bị và 82 module được chốt bằng test trên host.
- **Trường hợp V — Unity 4.6 Mono + uLua**: phần chiến đấu C# gốc (13,456 method) không bị động tới; 16,048 phép kiểm tra trên host đều xanh, chương 1–2 (14 màn) qua được trên giả lập ARM và x86, dữ liệu lưu được chuyển qua khi nâng cấp.
- **Trường hợp W — Unity 2018 IL2CPP + xLua, RPG thẻ bài**: giữ nguyên UI và hiệu ứng chiến đấu gốc, server Lua trong gói và sổ cái cục bộ; 554/554 bản ghi được đối chiếu, không có kết nối đi ra nào trong 1,264 mẫu mạng.
- **Trường hợp X — RPG Cocos Creator 3, trận đấu do server tính, bắt đầu tám tuần trước khi đóng cửa**: trước tiên ghi lại dữ liệu bằng tài khoản của chính người chơi, sau đó làm lại server để ai cũng có thể tạo nhân vật mới và chơi từ đầu; trong gói không có dữ liệu nào của tài khoản đã ghi. Quy tắc đối chiêu được đối chiếu với 396 hành động ghi lại từ 23 trận thật. Đã nghiệm thu trên giả lập khi ngắt mạng; chưa phát hành.
- **Trường hợp Y — engine NeoX với script Python, đấu thẻ bài** (chỉ có demo offline, đang tạm dừng): khoảng 47,000 file script được đưa về mã nguồn; trận đấu vốn đã chạy trên điện thoại nên phần việc nằm ở phía server. Đăng nhập giả → cảnh chính → đấu tay đôi và lớp học → màn cốt truyện đầu tiên được tính kết quả và lưu, trên giả lập. Chỉ mô tả phương pháp, vì các game khác dùng engine này vẫn đang hoạt động.

Một game nữa bị bỏ sau nửa ngày: bản thân game được tải về sau lần mở đầu tiên, và bản tải đó biến mất cùng máy chủ.

Các trường hợp A–D, G, Q, X và Y được viết thành case study đầy đủ (đã ẩn danh) trong [`references/`](../skills/offline-game-revival/references). Các trường hợp E và F được gộp vào các file tham khảo, còn các trường hợp H–P được gộp vào các trang lộ trình theo engine (`route-*.md`), quy trình khởi động / theo lô / QA và sổ ghi lỗi.

## 🚀 Cài đặt

**Claude Code (plugin marketplace)**

```bash
/plugin marketplace add Cynthia-wlan9509/offline-game-revival
/plugin install offline-game-revival@offline-game-revival
```

**Bất kỳ agent nào hỗ trợ Agent Skills** (Claude Code, OpenAI Codex, Cursor, GitHub Copilot, OpenCode, Goose…) — chép thư mục vào thư mục skills của agent đó:

```bash
git clone https://github.com/Cynthia-wlan9509/offline-game-revival
cp -r offline-game-revival/skills/offline-game-revival ~/.claude/skills/   # Claude Code
cp -r offline-game-revival/skills/offline-game-revival ~/.codex/skills/    # Codex
```

Các agent khác sẽ đọc [`AGENTS.md`](../AGENTS.md), file này chỉ dẫn chúng tới skill. Các vai trò sub-agent nằm trong [`agents/`](../agents).

**Chỉ có chat (DeepSeek / ChatGPT / Kimi bản web)** — dán [`prompts/chat-playbook.md`](../prompts/chat-playbook.md) làm tin nhắn đầu tiên. Model sẽ trở thành kỹ sư trưởng của bạn; bạn chạy các lệnh nó đưa ra rồi dán kết quả trả lại.

**Dự án lớn chạy nhiều ngày** — ba prompt để sao chép (trinh sát chỉ đọc → từ khởi động đến QA cuối → tiếp tục sau khi nghỉ), kèm cách cài đặt trong Antigravity: [`prompts/three-stage-prompts.md`](../prompts/three-stage-prompts.md). Làm việc trên nhiều máy? Gộp bài học của từng máy lại bằng [`prompts/merge-lessons.md`](../prompts/merge-lessons.md).

Sau đó chỉ cần nhờ: *"Máy chủ của game này đã đóng — hãy làm cho nó chơi được offline"* hoặc *"Trích giá cửa hàng và tỉ lệ gacha từ 15 GB video quay màn hình này."*

## 🎞️ Cứu dữ liệu từ video quay màn hình (chạy độc lập)

Công cụ thu thập này chạy được mà không cần agent:

```bash
pip install -r skills/offline-game-revival/scripts/requirements.txt
python skills/offline-game-revival/scripts/harvest.py ./player_recordings ./out --limit 50   # trial run
python skills/offline-game-revival/scripts/harvest.py ./player_recordings ./out              # full run, resumable
export DEEPSEEK_API_KEY=sk-...                                                               # hoặc OPENAI_API_KEY, DASHSCOPE_API_KEY… (PowerShell: $env:DEEPSEEK_API_KEY="sk-...")
python skills/offline-game-revival/scripts/llm_structure.py ./out --limit 2                  # cấu trúc hóa 2 đoạn để kiểm tra chất lượng
python skills/offline-game-revival/scripts/llm_structure.py ./out                            # toàn bộ → out/structured/merged.json
```

- **Chỉ giữ khung hình chính có ý nghĩa**: chỉ giữ một khung hình khi màn hình *đã thay đổi và đã ổn định* — bỏ qua hiệu ứng chuyển cảnh và nhòe chuyển động; các danh sách dài cuộn được vẫn được lấy mẫu.
- **Loại trùng giữa các nguồn**: cùng một màn hình từ ảnh chụp và từ video sẽ được gộp lại (bỏ qua thanh trạng thái).
- **OCR cục bộ** (RapidOCR / ONNX, chỉ cần CPU, hỗ trợ CJK + Latin) kèm khung bao và thứ tự đọc.
- **Đầu ra**: các đoạn `for_llm/*.txt` cùng một prompt dựng sẵn và JSON schema trong [`media-harvest.md`](../skills/offline-game-revival/references/media-harvest.md); `llm_structure.py` gộp mọi câu trả lời và đánh dấu các con số mâu thuẫn nhau.

## ⏩ Kiểm thử du hành thời gian (chạy độc lập)

```bash
node skills/offline-game-revival/scripts/timewarp/examples/mini.test.js            # 51 test đạt
BUGGY=1 node skills/offline-game-revival/scripts/timewarp/examples/mini.test.js    # bắt được 3 bug cài sẵn
```

Trỏ `timewarp.create({ files, entry, inventory, granted })` vào server giả của riêng bạn. Danh sách các lỗi liên quan đến thời gian đáng kiểm thử (giờ reset, vòng lặp điểm danh, giới hạn hồi phục, bộ đếm giờ, lưu bền sau khi khởi động lại) nằm ở [`timewarp.md`](../skills/offline-game-revival/references/timewarp.md).

## 🧭 Triết lý

1. **Vá lúc build, không vá lúc chạy.** Một script Frida "chạy được" thì phải chèn vào mãi mãi. Thay đổi đã được nướng sẵn vào gói thì cài là chạy.
2. **Một điểm vào duy nhất + kiểm tra điểm neo.** Bỏ qua âm thầm sẽ tung ra bản build hỏng.
3. **Sản phẩm đầu ra không phải mã nguồn.** Hãy sửa script vá, đừng bao giờ chỉnh tay bản đầu ra.
4. **"Mở được" không có nghĩa là "chạy được".** Hãy xác minh trạng thái thay đổi, còn nguyên sau khi khởi động lại, và ghi rõ cái gì đã kiểm chứng, cái gì mới chỉ được cài đặt.

## ⚖️ Sử dụng có trách nhiệm và miễn trừ trách nhiệm

Kho mã này dùng để **tìm hiểu cách trò chơi hoạt động** và bảo tồn những trò chơi đã chấm dứt dịch vụ chính thức. Nó chỉ chứa phương pháp và công cụ do tác giả tự viết.

- **Ở đây không cung cấp tải xuống.** Kho mã này không chứa tài nguyên trò chơi, mã nguồn trò chơi, khóa giải mã hay khóa ký, cũng không chứa gói cài đặt nào và không cung cấp tải xuống. Vui lòng đừng xin ở đây.
- **Đừng để gói cài đặt lan truyền.** Hãy chỉ dùng những gì bạn làm ra cho mục đích cá nhân, phi thương mại, trên bản sao bạn có được một cách hợp pháp. Vui lòng không công khai hay bán lại gói cài đặt đã chỉnh sửa, tài nguyên trò chơi hay khóa, và không vận hành máy chủ riêng để kiếm lợi.
- **Chỉ dùng cho trò chơi đã chấm dứt dịch vụ chính thức.** Vui lòng không dùng cho trò chơi đang vận hành, để gian lận, để vượt qua hệ thống chống gian lận, hay làm tổn hại đến người chơi khác hoặc chủ sở hữu quyền.
- **Tuân thủ pháp luật nơi bạn sống; bạn tự chịu trách nhiệm về việc sử dụng.** Tại Việt Nam, Luật Sở hữu trí tuệ bảo hộ chương trình máy tính; việc phát tán bản chỉnh sửa, vận hành máy chủ lậu hoặc bán phần mềm gian lận có thể bị xử phạt hành chính hoặc truy cứu trách nhiệm hình sự. Quy định ở các quốc gia khác có thể khác. Nội dung ở đây không phải là tư vấn pháp lý và không khẳng định bất kỳ cách sử dụng cụ thể nào là hợp pháp. Nếu không chắc chắn, hãy hỏi luật sư trước khi bắt đầu.
- **Không liên kết.** Tên trò chơi và nhãn hiệu thuộc về chủ sở hữu của chúng. Dự án này không liên kết với và không được bất kỳ công ty trò chơi nào chứng thực.
- **Không bảo đảm, không chịu trách nhiệm.** Mọi thứ được cung cấp "nguyên trạng" theo giấy phép MIT. Trong phạm vi tối đa pháp luật cho phép, tác giả không chịu trách nhiệm về bất kỳ thiệt hại, mất dữ liệu, xử phạt tài khoản hay hậu quả pháp lý nào phát sinh từ việc sử dụng.
- **Gửi chủ sở hữu quyền:** nếu bạn cho rằng nội dung nào ở đây xâm phạm quyền của bạn, hãy mở một issue; chúng tôi sẽ nhanh chóng xem xét và gỡ bỏ nếu cần. Nếu trò chơi quay lại chính thức, hãy ủng hộ phiên bản chính thức.

Khi sử dụng nội dung của kho mã này, bạn đồng ý với các điều trên.

## 🤝 Đóng góp

Bạn đã hồi sinh một game bằng skill này? Gặp phải một cái bẫy mới? Rất hoan nghênh các issue và PR với **case study cho engine mới** (Cocos, Unreal, Godot, IL2CPP…) và **mục mới cho sổ ghi lỗi**.

Nếu dự án này đã cứu một tựa game bạn yêu thích, một ⭐ sẽ giúp những người chơi khác tìm thấy nó.

Cách tham gia (issue, pull request, trở thành người cùng duy trì): xem [CONTRIBUTING.md](../CONTRIBUTING.md).

## 💚 Người ủng hộ

Cảm ơn tất cả những ai đã ủng hộ SWLab trên Afdian (爱发电). Tên của các bạn có trong [trang cảm ơn](SUPPORTERS.md).

## ⭐ Lịch sử sao

[![Star History Chart](https://api.star-history.com/svg?repos=Cynthia-wlan9509/offline-game-revival&type=Date)](https://star-history.com/#Cynthia-wlan9509/offline-game-revival&Date)

## 📄 Giấy phép

[MIT](../LICENSE)

<sub>Keywords: game preservation · time travel testing · multi-agent · DeepSeek · ChatGPT · Codex · shut down game · server shutdown · offline mode · APK repack · Lua · LayaAir · Unity · Cocos · IL2CPP · HybridCLR · Adobe AIR · WebGL · reverse engineering for preservation · screen recording OCR · keyframe extraction · Claude Code skill · agent skills · kiểm thử du hành thời gian · đa agent · nhiều AI agent · game ngừng hoạt động · đóng máy chủ · chơi offline · bảo tồn game · game mobile không cần server · hồi sinh game</sub>
