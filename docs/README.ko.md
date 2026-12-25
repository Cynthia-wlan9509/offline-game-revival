<div align="center">

# 🎮 Offline Game Revival

### 서비스가 종료된 모바일 게임을 실제 스마트폰에서 완전한 오프라인으로 되살리는 AI 에이전트 스킬.

**서버는 사라져도, 게임은 사라지지 않는다.**

[English](../README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Русский](README.ru.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-8A2BE2)
![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-D97757)
![Engines](https://img.shields.io/badge/engines-Unity%20%7C%20LayaAir%20%7C%20Cocos%20%7C%20AIR%20%7C%20WebGL-2ea44f)
![License](https://img.shields.io/badge/license-MIT-blue)
[![GitHub stars](https://img.shields.io/github/stars/Cynthia-wlan9509/offline-game-revival?style=flat&logo=github&label=stars&color=f5c518)](https://github.com/Cynthia-wlan9509/offline-game-revival/stargazers)

</div>

---

매년 수백 개의 모바일 게임이 서비스를 종료합니다. APK는 여전히 플레이어의 폰에 남아 있지만, 서버가 없으면 로그인도, 세이브 불러오기도, 아무것도 할 수 없습니다. 수년간 쌓인 이야기와 캐릭터, 추억에 더는 닿을 수 없게 됩니다.

**Offline Game Revival**은 실전에서 검증된 노하우를 [Agent Skill](https://docs.claude.com/en/docs/claude-code/skills)로 묶은 플레이북입니다. 코딩 에이전트(Claude Code 및 `SKILL.md`를 읽는 다른 에이전트)에게 서비스가 종료된 게임의 APK를 건네기만 하면, 에이전트가 이를 **독립 실행형 추억 에디션**으로 바꾸는 방법을 알고 있습니다. APK를 설치하면 게임을 끝까지 즐길 수 있습니다. 네트워크도, 루팅도, PC도, 런타임 인젝션도 필요 없습니다.

이 모든 것은 제가 혼자 더듬어 가며 알아낸 것입니다. 시작할 때는 게임 개발을 전혀 몰랐고 튜토리얼도 하나 보지 않았습니다. 첫날부터 AI(Claude, DeepSeek, GPT-6 Astra)에게 소원을 빌었고, 원하는 대로 안 되면 다시 시켰습니다. 그래서 다른 사람들의 이야기와 겹치거나 다른 부분이 있어도 아주 자연스러운 일입니다. 여기 담긴 판단 방법, 작업 순서, 겪은 함정은 모두 제가 여러 실제 게임에서 시행착오를 거치며 얻은 것입니다.

**지금까지 서버가 종료되었거나 종료를 앞둔 게임 25편**을 다뤘습니다. Unity + Lua, Unity Mono / SLua / uLua, Unity IL2CPP(+ xLua / SLua), HybridCLR, LayaAir, Cocos(JS / Lua / LuaJIT), Adobe AIR, NeoX(Python), Unity WebGL / H5, 네이티브 Kotlin + Live2D까지 엔진이 다양하고, 스토리·연애 게임, 카드 배틀, 몬스터 수집 게임, 선협 게임, 스토리 퍼즐 게임, AI 캐릭터 채팅 게임 등이 있습니다. 전체 목록은 [실제 게임으로 검증](#-실제-게임으로-검증)에 있습니다.

## ✨ 구성

| | |
|---|---|
| 🔍 **정찰(Recon)** | APK를 풀고 진짜 로직 계층(Lua / JS / 트랜스파일된 C#)을 찾아내며, 암호화와 리소스 무결성 검사를 파악합니다. |
| ⚡ **더 빠른 선별 & 더 강력한 정찰** *(신규)* | "살릴 수 있을까?"에 빠르게 답합니다. 루팅된 에뮬레이터에 원본 APK를 설치하고, 네트워크를 끊은 채 콜드 스타트합니다. 로그인 화면이 완전히 그려지면 게임과 리소스는 그대로 있고 로그인 계층만 가로막고 있는 것입니다. 리소스 번들의 한 구간만 암호화된 경우에는 암호화된 구간을 블록 단위로 정확히 짚어 냅니다. 규칙이 전부 클라이언트에 있는 미니게임은 PC에서 헤드리스로 실행해 모든 레벨을 한꺼번에 검증할 수 있습니다. [`recon.md`](../skills/offline-game-revival/references/recon.md)와 [`playtest.md`](../skills/offline-game-revival/references/playtest.md)를 참고하세요. |
| 🧩 **앵커 검증 패치** | 빌드 진입점은 단 하나. 모든 코드 치환이 자신의 앵커를 검증하므로, 원본 패키지가 바뀌면 조용히 깨진 패치를 내보내는 대신 빌드가 *요란하게 실패*합니다. |
| 🖥️ **로컬 가짜 서버** | HTTP/JSON 계층을 가로채 수백 개의 엔드포인트에 로컬 세이브 데이터로 응답합니다. 모든 엔드포인트의 호출처와 읽는 값을 파악해 안전한 기본값을 생성하는 방법론을 담았습니다. |
| 📦 **리패키징 & 재서명** | 엔진 캐시 체크섬 재계산, 리소스 테이블 재구성, zipalign, 서명까지. 리버스 엔지니어링으로 밝혀낸 캐시 체크섬 알고리즘과 LayaAir native용 로더 패치도 포함되어 있습니다. |
| ✅ **실기기 검수** | "화면이 열린다"와 "동작한다"는 다릅니다. 상태가 실제로 바뀌고 콜드 리스타트 후에도 유지되어야 합니다. 튜토리얼 기반 테스트로, 게임 자체의 가이드 단계를 실제 탭으로 그대로 따라갑니다. |
| 🛡️ **안전한 릴리스** *(신규)* | 배포 전에 이전 공개 빌드를 설치하고, 세이브를 하나 만들어 플레이한 뒤 그 위에 업그레이드하여 세이브를 키 단위로 비교합니다. 사용자 본인의 폰에 설치할 때는 먼저 세이브를 백업하고, 설치 후 바이트 단위로 비교합니다. 패키지 이름을 바꿔 추억 에디션이 공식 앱과 나란히 설치되도록 합니다. [`verify.md`](../skills/offline-game-revival/references/verify.md)와 [`patch.md`](../skills/offline-game-revival/references/patch.md)(5절)를 참고하세요. |
| 🎞️ **스크린샷·녹화 영상에서 데이터 구출** *(신규)* | 상점 가격, 가챠 확률, 보상, 카드 능력치 같은 서버 측 수치는 서버와 함께 사라집니다. `scripts/harvest.py`는 **수십 GB의 플레이어 스크린샷과 화면 녹화**를 분류된 수백 KB의 텍스트로 바꿔 줍니다. 키프레임 추출 → 유사 중복 제거 → 로컬 OCR → 화면별 그룹화 순으로 진행되며, **완전 오프라인에 토큰 소모 0**입니다. 이후 `scripts/llm_structure.py`가 DeepSeek / OpenAI / Qwen / Kimi / 로컬 Ollama로 일괄 처리해 하나로 병합된 JSON + CSV를 만들어 줍니다. |
| ⏩ **타임트래블 테스트** *(신규)* | `scripts/timewarp`는 가짜 서버를 가상 시계가 있는 샌드박스에서 실행합니다. 며칠씩 빨리 감기하고, 앱을 재시작하고, **모든 보상을 감사**합니다. 응답에는 "보석 +50"이라고 되어 있는데 세이브가 그대로라면 실패로 처리됩니다. 30일치 플레이를 1초 만에 시뮬레이션해서 각 관문이 며칠째에 열리는지 확인할 수 있습니다. 의존성 없음. |
| 🤝 **어떤 에이전트든, 어떤 모델이든** *(신규)* | `SKILL.md` + `AGENTS.md`로 Claude Code, Codex, Cursor, Copilot, OpenCode, Gemini CLI 등에서 동작합니다. scout / worker / verifier 서브 에이전트 역할이 포함되어 있어, 비싼 모델은 판단을 맡고 저렴한 모델은 잡무를 처리합니다. 에이전트가 아예 없나요? `prompts/chat-playbook.md`를 DeepSeek / ChatGPT에 붙여 넣고, 모델이 알려 주는 명령을 실행하면 됩니다. |
| 🚦 **착수 → 배치 → 독립 QA** *(신규)* | 며칠씩 사람 없이 돌아가는 큰 프로젝트용입니다. 처음에 2분이면 끝나는 사전 승인 시트를 받고, 이후에는 한 번에 한 배치씩 엄격한 시간 제한(탐색 2라운드 또는 진전 없이 45분 → 기록하고 다음으로)으로 진행하며, 마지막에는 별도 세션이 검수합니다. 이 세션은 개발 쪽의 "전부 통과"를 믿지 않습니다. 낙관적인 통과는 강등하고, 모든 버튼을 순회하고, 전투는 이기는 경우와 지는 경우 모두 대장과 대조하고, 트랜잭션 도중 프로세스를 강제 종료하고, 가상 시간으로 10일을 돌린 뒤, 데이터를 지우고 핫 업데이트 폴더를 비우고 네트워크를 끈 상태에서 콜드 부팅을 두 번 합니다. 사전 승인 시트, 인수인계, 진행 매트릭스, 버그 목록 템플릿이 들어 있습니다. |
| 🧭 **엔진별 경로** *(신규)* | 아키텍처마다 한 페이지씩입니다. 스크립트 계층이 없는 Unity IL2CPP(같은 프로세스에 내장한 Python 루프백 서버), Unity Mono / ET / HybridCLR(패키지 안의 C# 서버), Cocos JS / Lua / LuaJIT + Protobuf(메모리 내 루프백, 얇은 Activity가 넘겨받음), Unity WebGL / H5 마이크로 클라이언트(H5부터 돌리고 래핑은 마지막, 원본 DLL은 전투 계산용 상주 워커), Adobe AIR + AS3(단일 전송 진입점 뒤에 둔 패키지 안의 AS3 서버). |
| 🧰 **정찰·보호 스크립트** *(신규)* | Python 표준 라이브러리만 씁니다. 읽기 전용 APK 일괄 정찰(엔진, ABI, ZIP32 한계, 패커, UnityFS 접두어, 매니페스트 차이), 단일 기기 잠금과 비ASCII 경로용 안전 푸시, 정션을 따라가지 않는 디스크 용량 퓨즈, 로그 판정기, apktool 없이 `INTERNET` 제거, 저장(무압축) 상태의 오디오를 그대로 유지하는 APK 항목 교체기, 그리고 다른 프로젝트의 에뮬레이터를 망가뜨리는 `adb kill-server`, `svc wifi disable` 같은 명령을 막는 선택형 훅. |
| 📚 **실패 대장** | 실제로 겪은 함정 약 360 KB, 약 540개 항목: 증상 → 근본 원인 → 해결 순서로 정리했습니다. 시작 시점 레이스로 인한 크래시, 조용히 화면 밖으로 밀려난 UI, 가짜 응답에 "오염"된 풀링 XHR 객체, 디스크에 쓰이지 않던 세이브…… |

## 🏆 실제 게임으로 검증

이 플레이북은 서버가 종료되었거나 종료를 앞둔 상용 모바일 게임 25편을 되살리며 정리한 것입니다.

- **사례 A — Unity + Lua**: 완전한 싱글플레이 추억 빌드. 실제 Android 14 기기에서 검증.
- **사례 B — LayaAir native + JavaScript**: 서버 엔드포인트 315개를 로컬에서 재구현하고, 700개 이상의 회귀 어설션을 작성했습니다. 주요 시스템(스토리 챕터, 전투, 가챠, 펫, 데이트, 타워, 이벤트)을 모두 기기에서 직접 눌러 확인했습니다.
- **사례 C — Unity 마이크로 클라이언트(Mono + SLua)**: APK에는 리소스의 약 4분의 1만 들어 있어 나머지는 한 플레이어의 휴대폰 백업에서 복구. 반쯤 암호화된 Mono 어셈블리와 패커를 처리하고, 로컬 서버는 전부 Lua로 구현.
- **사례 D — 네이티브 Kotlin + Live2D AI 채팅**: 핵심 기능인 캐릭터와의 채팅은 운영사 서버의 대형 언어 모델에 의존. 이제 플레이어 자신의 OpenAI 호환 API나 로컬 모델에 연결하고, 게임 원본 대사로 만든 캐릭터 카드와 말투 샘플로 캐릭터 붕괴를 막음. 모델이 없으면 원본 음성 대사로 대답.
- **사례 G — LayaAir + 장기 연결 sproto 프로토콜**: 게임 전체가 APK 안에 있어서 작업은 서버 쪽. 패키지에 자체 프로토콜 스키마(요청 400개 이상)가 들어 있었고, 시스템을 로컬에서 하나씩 다시 구축. 게임 내 가이드를 실제 탭으로 따라가는 자동 플레이 스크립트로 다음에 빠진 시스템을 찾음. 얻은 교훈 대부분은 실패 대장에 있음: 빈 기본 응답이 기능을 조용히 잠그고, 수령 거부가 플레이어에게 의미 없는 오류를 보여 주고, 가짜 "가상 플레이어"가 고장 난 것처럼 보임.
- **사례 H — Unity IL2CPP 카드 게임, 스크립트 계층 없음**: 게임 자체 프로세스 안에 내장한 Python 런타임이 로컬 서버 역할을 하고, 저장은 SQLite, 웹 GM 페이지도 있습니다. 프로토콜 847개, 시스템 18개, 이벤트 133개를 모두 끝냈고, "라이브 서버" 느낌을 유지하는 AI 플레이어도 120명 넣었습니다.
- **사례 I — Unity WebGL / H5 마이크로 클라이언트**(237 KB APK, 선협): H5를 먼저 만들고 래핑은 마지막에 했습니다. 게임 원본 `Hotfix.dll`을 전투 계산 워커로 상주시켜서, 공식 하나 바꾸지 않고 메인 스토리 전체(990/990)와 천겁 9회를 모두 클리어합니다.
- **사례 J — Unity Mono / ET Hotfix**(`code.unity3d` + `Hotfix.dll`): 패키지 안에 C# 서버를 두고, 응답을 한 프레임 늦게 돌려줘서 UI가 스스로 교착 상태에 빠지지 않게 했습니다.
- **사례 K — Unity 2021 IL2CPP + HybridCLR**: 15,550개 번들 전부에 22바이트짜리 이중 헤더가 붙어 있었는데, 암호화가 아니라 접두사였습니다. 진짜 핫 업데이트 DLL과 잘려 나간 AOT 메타데이터 DLL도 구분했습니다.
- **사례 L — Cocos Creator JS + Pomelo**: XXTEA + gzip 스크립트, 패키지 안의 메모리 내 루프백 서버.
- **사례 M — Cocos2d-Lua**: 패키지 안에서 Lua를 직접 제공하고, 개발 중 핫 푸시는 0.3초.
- **사례 N — Cocos2d-x, Lua 스레드 2개 + 원시 TCP + protobuf**: 네트워크 계층을 메모리에서 루프백으로 처리. 음수 `int32` 값과 누락되는 기본 필드를 양방향 모두 고쳤습니다.
- **사례 O — Cocos2d-x 2.x + LuaJIT 2.1 + 4.2 GB 확장 팩**: APK 하나에 담기엔 너무 커서(ZIP32 한계) 데이터는 APK 밖에 두고, 얇은 새 Activity가 런처를 넘겨받습니다. 원본 DEX는 건드리지 않았습니다.
- **사례 P — Unity Mono**: 긴 패치 체인 대신 평평한 오버라이드 트리를 쓰고, 호스트에는 Mono.Cecil 앵커 패치를 적용했으며, 매니페스트에서 `INTERNET`을 그 자리에서 제거했습니다.
- **사례 Q — Unity 2018 IL2CPP + SLua 스토리 퍼즐 게임, 서비스 종료 7주 전에 착수**: 공식 CDN이 아직 살아 있는 동안, 게임이 요청하는 대로 파일 단위로 미러링하는 로컬 CDN을 만들었습니다. `libil2cpp`를 패치해 그쪽을 보게 했고, 클라이언트가 기다리는 하트비트는 Python 로컬 서버가 보냅니다. 오프라인 콜드 스타트 → 로그인 → 오프닝 스토리 → 캐릭터 생성 → 메인 화면 → 첫 챕터까지 에뮬레이터에서 확인했습니다. 이제 서버가 패키지 안에서 돌아가고, 서버 쪽 테스트가 790개 스테이지를 모두 훑었으며, 특수 스테이지 18개도 에뮬레이터에서 모두 클리어했습니다(PC에서 돌린 같은 서버에 연결). 아직 진행 중입니다.
- **사례 R — Cocos2d-x + LuaJIT, 몬스터 수집**: 메모리 내 Lua 루프백 서버, `INTERNET` 없음. 표준 기능 58개, 추적한 의존성 368개, Lua 회귀 검사 12,331건. 네트워크를 완전히 끊은 에뮬레이터에서 콜드 스타트 두 번 통과.
- **사례 S — Cocos2d-x 3.11 + LuaJIT 2.0.3, 크리처 수집**: 전투는 원래의 C++ 그대로 두었습니다. 체크리스트 201개 항목 중 138개를 실기기에서 테스트하고 재시작 후 대조까지 했으며, 초기 버전과 최종 버전을 모두 되살렸습니다.
- **사례 T — Adobe AIR + AS3, 몬스터 부화와 목장**: 메인 SWF를 `.app` 파일로 위장했고, 전송 진입점 한 곳을 가로채 패키지 안의 AS3 서버를 두었으며, Local Store에 원자적으로 저장하고, 네이티브 확장은 로컬 스텁으로 교체했습니다. 실기기 인수 검사를 세 차례 했습니다.
- **사례 U — Cocos2d-x 3.6 + LuaJIT 2.0.3, 소환·수집**: 원래의 전투를 유지하고 순수 Lua 로컬 서버를 두었습니다. 138개 모듈 중 50개는 실기기에서 대조했고 82개는 호스트 테스트로 마무리했습니다.
- **사례 V — Unity 4.6 Mono + uLua**: 원본 C# 전투(메서드 13,456개)는 손대지 않았습니다. 호스트 검사 16,048건이 모두 통과했고, 1~2장(14개 스테이지)을 ARM과 x86 에뮬레이터에서 클리어했으며, 업그레이드를 거쳐도 세이브가 이전됩니다.
- **사례 W — Unity 2018 IL2CPP + xLua 카드 RPG**: 원래의 UI와 전투 연출을 유지하고, 패키지 안의 Lua 서버와 로컬 대장을 두었습니다. 기록 554/554건을 대조했고, 네트워크 샘플 1,264건에서 외부 연결은 0건이었습니다.
- **사례 X — Cocos Creator 3 RPG, 전투는 서버 계산, 서비스 종료 8주 전에 착수**: 먼저 플레이어 본인 계정으로 통신을 기록한 뒤, 누구나 새 캐릭터를 만들어 처음부터 플레이할 수 있도록 서버를 다시 만들었습니다. 기록한 계정의 데이터는 패키지에 넣지 않았습니다. 전투의 맞부딪침 규칙은 실제 전투 23판, 396개 동작의 기록과 대조했습니다. 네트워크를 끊은 에뮬레이터에서 검수했으며, 공개하지 않았습니다.
- **사례 Y — NeoX 엔진 + Python 스크립트 카드 배틀**(오프라인 데모까지만, 중단 상태): 스크립트 약 47,000개를 소스로 복원했습니다. 전투는 원래 휴대폰에서 돌아가므로 할 일은 서버 쪽입니다. 에뮬레이터에서 가짜 로그인 → 메인 장면 → 대전과 수업 → 메인 스토리 첫 스테이지 정산과 저장까지 확인했습니다. 같은 엔진의 다른 게임이 아직 서비스 중이라 방법만 적었습니다.

또 다른 게임 하나는 반나절 만에 포기했습니다. 게임 본체를 첫 실행 후 내려받는 방식이었는데, 그 다운로드가 서버와 함께 사라졌기 때문입니다.

사례 A–D, G, Q, X, Y는 완전한 사례 연구(익명화됨)로 정리해 [`references/`](../skills/offline-game-revival/references)에 두었습니다. 사례 E와 F는 레퍼런스 파일에, 사례 H–P는 엔진별 경로 페이지(`route-*.md`)와 착수 / 배치 / QA 흐름, 실패 대장에 녹여 넣었습니다.

## 🚀 설치

**Claude Code (플러그인 마켓플레이스)**

```bash
/plugin marketplace add Cynthia-wlan9509/offline-game-revival
/plugin install offline-game-revival@offline-game-revival
```

**Agent Skills를 지원하는 모든 에이전트**(Claude Code, OpenAI Codex, Cursor, GitHub Copilot, OpenCode, Goose…) — 폴더를 해당 에이전트의 skills 디렉터리로 복사하세요:

```bash
git clone https://github.com/Cynthia-wlan9509/offline-game-revival
cp -r offline-game-revival/skills/offline-game-revival ~/.claude/skills/   # Claude Code
cp -r offline-game-revival/skills/offline-game-revival ~/.codex/skills/    # Codex
```

그 밖의 에이전트는 [`AGENTS.md`](../AGENTS.md)를 읽고, 이 파일이 스킬로 안내합니다. 서브 에이전트 역할은 [`agents/`](../agents)에 있습니다.

**채팅만 가능한 경우 (DeepSeek / ChatGPT / Kimi 웹)** — 첫 메시지로 [`prompts/chat-playbook.md`](../prompts/chat-playbook.md)를 붙여 넣으세요. 모델이 총괄 엔지니어가 되고, 사용자는 모델이 알려 주는 명령을 실행한 뒤 출력을 다시 붙여 넣으면 됩니다.

**며칠씩 이어지는 큰 프로젝트** — 복사해서 쓰는 프롬프트 세 개(읽기 전용 조사 → 착수부터 최종 QA까지 → 중단 후 재개)와 Antigravity에 설치하는 방법: [`prompts/three-stage-prompts.md`](../prompts/three-stage-prompts.md). PC 여러 대에서 작업한다면 [`prompts/merge-lessons.md`](../prompts/merge-lessons.md)로 각 PC에서 얻은 교훈을 한데 모을 수 있습니다.

그다음엔 그냥 말하면 됩니다. *"이 게임 서버가 종료됐어. 오프라인으로 플레이할 수 있게 만들어 줘"* 또는 *"15 GB짜리 화면 녹화에서 상점 가격이랑 가챠 확률을 뽑아 줘."*

## 🎞️ 화면 녹화에서 데이터 구출하기 (단독 실행)

이 수집기는 에이전트 없이도 동작합니다.

```bash
pip install -r skills/offline-game-revival/scripts/requirements.txt
python skills/offline-game-revival/scripts/harvest.py ./player_recordings ./out --limit 50   # trial run
python skills/offline-game-revival/scripts/harvest.py ./player_recordings ./out              # full run, resumable
export DEEPSEEK_API_KEY=sk-...                                                               # 또는 OPENAI_API_KEY, DASHSCOPE_API_KEY… (PowerShell: $env:DEEPSEEK_API_KEY="sk-...")
python skills/offline-game-revival/scripts/llm_structure.py ./out --limit 2                  # 2개 청크만 구조화해서 품질 확인
python skills/offline-game-revival/scripts/llm_structure.py ./out                            # 전체 → out/structured/merged.json
```

- **의미 있는 키프레임만**: 화면이 *바뀐 뒤 안정되었을 때*만 프레임을 남기고, 전환 애니메이션과 모션 블러는 건너뜁니다. 길게 스크롤되는 목록도 빠짐없이 샘플링합니다.
- **소스 간 중복 제거**: 스크린샷과 녹화 영상에 같은 화면이 있으면 하나로 합칩니다(상태 표시줄은 무시).
- **로컬 OCR**(RapidOCR / ONNX, CPU 전용, CJK + 라틴 문자 지원): 바운딩 박스와 읽기 순서를 함께 제공합니다.
- **출력**: `for_llm/*.txt` 청크와, 바로 쓸 수 있는 프롬프트 및 JSON 스키마([`media-harvest.md`](../skills/offline-game-revival/references/media-harvest.md) 참고); `llm_structure.py`가 모든 응답을 병합하고 서로 충돌하는 수치를 표시합니다.

## ⏩ 타임트래블 테스트 (단독 실행)

```bash
node skills/offline-game-revival/scripts/timewarp/examples/mini.test.js            # 51개 통과
BUGGY=1 node skills/offline-game-revival/scripts/timewarp/examples/mini.test.js    # 심어 둔 버그 3개를 잡아냄
```

`timewarp.create({ files, entry, inventory, granted })`를 직접 만든 가짜 서버에 연결하세요. 테스트해 볼 만한 시간 관련 버그 체크리스트(리셋 시각, 출석 루프, 회복 상한, 타이머, 재시작 후 지속성)는 [`timewarp.md`](../skills/offline-game-revival/references/timewarp.md)에 있습니다.

## 🧭 철학

1. **런타임이 아니라 빌드 시점에 패치한다.** "동작하는" Frida 스크립트도 영원히 주입해야 합니다. 패키지에 구워 넣은 변경은 설치만 하면 그냥 동작합니다.
2. **단일 진입점 + 앵커 검증.** 조용히 건너뛴 치환은 깨진 빌드를 배포하게 만듭니다.
3. **산출물은 소스가 아니다.** 고쳐야 할 것은 패치 스크립트이지, 출력물을 손으로 편집해서는 안 됩니다.
4. **"열린다"는 "동작한다"가 아니다.** 상태 변화와 재시작 후 유지 여부를 검증하고, 검증된 것과 구현만 된 것을 구분해 기록하세요.

## ⚖️ 이용 시 주의사항 및 면책 조항

이 저장소는 **게임의 작동 원리를 배우고 연구하는 것**, 그리고 공식 서비스가 끝난 게임을 보존하는 것을 목적으로 합니다. 여기에는 방법과 작성자가 직접 만든 도구만 있습니다.

- **여기서는 다운로드를 제공하지 않습니다.** 이 저장소에는 게임 리소스, 게임 코드, 복호화 키나 서명 키, 설치 파일이 없으며 다운로드도 제공하지 않습니다. 여기서 요청하지 말아 주세요.
- **설치 파일이 퍼지지 않게 해 주세요.** 만든 결과물은 본인이 정당하게 얻은 사본에 한해 개인적·비상업적으로만 사용해 주세요. 수정된 설치 파일, 게임 리소스, 키를 공개하거나 되팔지 말고, 영리 목적으로 사설 서버를 운영하지 마세요.
- **공식 서비스가 종료된 게임에만 사용하세요.** 운영 중인 게임, 핵·치트, 안티치트 우회, 다른 플레이어나 권리자의 이익을 해치는 용도로는 사용하지 마세요.
- **거주 지역의 법을 지키고, 사용에 대한 책임은 본인에게 있습니다.** 한국에서는 저작권법이 컴퓨터프로그램저작물을 보호하고 기술적 보호조치의 무력화를 금지하며, 게임산업진흥에 관한 법률은 승인받지 않은 게임물 제공(사설 서버)과 불법 프로그램의 제작·배포를 금지하고 있습니다. 나라와 지역마다 규정이 다릅니다. 이 저장소의 내용은 법률 자문이 아니며, 특정한 사용이 합법이라는 뜻도 아닙니다. 확실하지 않다면 시작하기 전에 변호사와 상담하세요.
- **어떤 게임 회사와도 관련이 없습니다.** 게임 이름과 상표는 각 권리자의 소유입니다. 이 프로젝트는 어떤 게임 회사와도 제휴하거나 승인받지 않았습니다.
- **보증 및 책임 없음.** 이 저장소의 내용은 MIT 라이선스에 따라 "있는 그대로" 제공됩니다. 법이 허용하는 최대 범위에서, 사용으로 인해 발생하는 어떠한 손해, 데이터 손실, 계정 제재, 법적 결과에 대해서도 작성자는 책임지지 않습니다.
- **권리자분들께.** 이 저장소의 내용이 권리를 침해한다고 생각되면 Issue로 알려 주세요. 신속히 확인하고 필요하면 삭제하겠습니다. 게임이 공식적으로 돌아온다면 공식 버전을 응원해 주세요.

이 저장소의 내용을 이용하면 위 내용에 동의한 것으로 봅니다.

## 🤝 기여하기

이 스킬로 게임을 되살렸나요? 새로운 함정에 빠졌나요? **새로운 엔진 사례 연구**(Cocos, Unreal, Godot, IL2CPP 등)와 **실패 대장의 새 항목**을 담은 Issue와 PR을 언제든 환영합니다.

아끼던 게임을 이 프로젝트로 지켜냈다면 ⭐ 하나가 다른 플레이어들이 이곳을 찾는 데 큰 도움이 됩니다.

참여 방법(이슈, 풀 리퀘스트, 공동 관리자 되기)은 [CONTRIBUTING.md](../CONTRIBUTING.md)를 참고하세요.

## 💚 후원자

아이파뎬(爱发电, Afdian)에서 SWLab을 후원해 주신 모든 분께 감사드립니다. 이름은 [후원자 명단](SUPPORTERS.md)에 있습니다.

## ⭐ 스타 추이

[![Star History Chart](https://api.star-history.com/svg?repos=Cynthia-wlan9509/offline-game-revival&type=Date)](https://star-history.com/#Cynthia-wlan9509/offline-game-revival&Date)

## 📄 라이선스

[MIT](../LICENSE)

<sub>Keywords: game preservation · time travel testing · multi-agent · DeepSeek · ChatGPT · Codex · shut down game · server shutdown · offline mode · APK repack · Lua · LayaAir · Unity · Cocos · IL2CPP · HybridCLR · Adobe AIR · WebGL · reverse engineering for preservation · screen recording OCR · keyframe extraction · Claude Code skill · agent skills · 타임트래블 테스트 · 멀티 에이전트 · 시간 여행 테스트 · 서비스 종료 · 서비스 종료 게임 · 오프라인화 · 게임 보존 · 모바일 게임 복구 · 화면 녹화 OCR</sub>
