<div align="center">

# 🎮 Offline Game Revival

### Uma skill de agente de IA que traz de volta à vida jogos mobile desativados — totalmente offline, em um celular de verdade.

**Quando os servidores morrem, o jogo não precisa morrer.**

[English](../README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Русский](README.ru.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-8A2BE2)
![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-D97757)
![Engines](https://img.shields.io/badge/engines-Unity%20%7C%20LayaAir%20%7C%20Cocos%20%7C%20AIR%20%7C%20WebGL-2ea44f)
![License](https://img.shields.io/badge/license-MIT-blue)
[![GitHub stars](https://img.shields.io/github/stars/Cynthia-wlan9509/offline-game-revival?style=flat&logo=github&label=stars&color=f5c518)](https://github.com/Cynthia-wlan9509/offline-game-revival/stargazers)

</div>

---

Todo ano, centenas de jogos mobile são desativados. O APK continua no celular dos jogadores, mas sem o servidor ele não consegue fazer login, carregar um save, nada. Anos de histórias, personagens e memórias ficam fora de alcance.

**Offline Game Revival** é um manual testado em campo, empacotado como uma [Agent Skill](https://docs.claude.com/en/docs/claude-code/skills). Aponte seu agente de programação (Claude Code e outros agentes que leem `SKILL.md`) para o APK de um jogo morto e ele sabe como transformá-lo em uma **edição memorial independente**: instale o APK e jogue o jogo inteiro, sem rede, sem root, sem PC, sem injeção em tempo de execução.

Tudo isto fui descobrindo por conta própria. Comecei sem saber nada de desenvolvimento de jogos e não li um único tutorial: desde o primeiro dia fiquei fazendo pedidos à IA (Claude, DeepSeek, GPT-6 Astra) e mandando refazer quando o resultado não era o que eu queria. Por isso é normal que algumas coisas coincidam com o que outras pessoas dizem e outras não. Os critérios de decisão, o fluxo de trabalho e as armadilhas registradas aqui vêm das minhas próprias tentativas e erros em vários jogos reais.

**Até agora: 25 jogos**, com servidores desligados ou prestes a ser desligados, em Unity + Lua, Unity Mono / SLua / uLua, Unity IL2CPP (+ xLua / SLua), HybridCLR, LayaAir, Cocos (JS / Lua / LuaJIT), Adobe AIR, NeoX (Python), Unity WebGL / H5 e Kotlin nativo + Live2D — jogos de história e de namoro, jogos de cartas, jogos de colecionar monstros, um jogo de xianxia, um jogo de quebra-cabeça com história, um jogo de chat com personagens de IA e mais. A lista completa está em [Provado em jogos reais](#-provado-em-jogos-reais).

## ✨ O que tem aqui

| | |
|---|---|
| 🔍 **Reconhecimento** | Desempacota o APK, encontra a camada de lógica de verdade (Lua / JS / C# transpilado) e identifica criptografia e verificações de integridade de recursos. |
| ⚡ **Triagem mais rápida e reconhecimento mais robusto** *(novo)* | Responda rápido à pergunta "dá para salvar?": instale o APK original em um emulador com root, corte a rede e faça uma inicialização a frio. Se a tela de login aparecer completa, o jogo e seus recursos estão ali e só a camada de login atrapalha. Para asset bundles em que só um trecho é criptografado, delimite a janela criptografada exata bloco a bloco. Minijogos cujas regras ficam inteiramente no cliente rodam sem interface em um PC, e assim todas as fases podem ser verificadas de uma vez. Veja [`recon.md`](../skills/offline-game-revival/references/recon.md) e [`playtest.md`](../skills/offline-game-revival/references/playtest.md). |
| 🧩 **Patch com âncoras verificadas** | Um único ponto de entrada de build. Cada substituição de código verifica sua âncora — se o pacote original mudar, o build *falha com estardalhaço* em vez de entregar um patch quebrado em silêncio. |
| 🖥️ **Servidor falso local** | Intercepta a camada HTTP/JSON e responde centenas de endpoints a partir de um save local. Inclui uma metodologia para mapear quem chama cada endpoint e o que ele lê, e então gerar valores padrão seguros. |
| 📦 **Reempacotamento e assinatura** | Recalcula os checksums do cache da engine, reconstrói as tabelas de recursos, faz zipalign e assina. Inclui um algoritmo de checksum de cache obtido por engenharia reversa e patches de loader para LayaAir native. |
| ✅ **Aceitação no aparelho** | "A tela abre" ≠ "funciona". O estado precisa mudar de verdade e sobreviver a uma reinicialização a frio. Teste guiado pelo tutorial: siga os passos do próprio guia do jogo com toques reais. |
| 🛡️ **Lançamentos seguros** *(novo)* | Antes de publicar, instale a versão pública anterior, jogue e gere um save, atualize por cima e compare o save chave por chave. Ao instalar no celular do próprio usuário, faça backup do save antes e compare byte a byte depois. Renomeie o pacote para que a edição memorial seja instalada lado a lado com o app oficial. Veja [`verify.md`](../skills/offline-game-revival/references/verify.md) e [`patch.md`](../skills/offline-game-revival/references/patch.md) (seção 5). |
| 🎞️ **Resgate de dados de screenshots e gravações** *(novo)* | Os números do lado do servidor (preços da loja, taxas de gacha, recompensas, status de cartas) morrem junto com o servidor. O `scripts/harvest.py` transforma **dezenas de GB de screenshots e gravações de tela de jogadores** em algumas centenas de KB de texto categorizado — quadros-chave → remoção de quase duplicatas → OCR local → agrupamento por tela — **totalmente offline, zero tokens** — e então o `scripts/llm_structure.py` processa tudo em lotes com DeepSeek / OpenAI / Qwen / Kimi / Ollama local e gera JSON + CSV consolidados. |
| ⏩ **Testes de viagem no tempo** *(novo)* | O `scripts/timewarp` roda seu servidor falso em um sandbox com relógio virtual: avance dias, reinicie o app e **audite cada recompensa** — se a resposta diz "+50 gemas" mas o save não mudou, o teste falha. Simule 30 dias de jogo em um segundo e veja em que dia cada barreira se torna alcançável. Zero dependências. |
| 🤝 **Qualquer agente, qualquer modelo** *(novo)* | Funciona com Claude Code, Codex, Cursor, Copilot, OpenCode, Gemini CLI… via `SKILL.md` + `AGENTS.md`. Traz papéis de subagente (scout / worker / verifier) para que um modelo caro tome as decisões e os baratos façam o trabalho braçal. Sem agente nenhum? Cole o `prompts/chat-playbook.md` no DeepSeek / ChatGPT e execute os comandos que ele passar. |
| 🚦 **Kickoff → lotes → QA independente** *(novo)* | Para projetos grandes que rodam vários dias sem supervisão: uma folha de pré-autorização de dois minutos no começo, depois um lote por vez com limites de tempo rígidos (duas rodadas de sondagem ou 45 minutos sem progresso → registra e segue) e, no fim, uma conferência feita por outra sessão que não confia no "tudo verde" da linha de desenvolvimento: aprovações otimistas são rebaixadas, cada botão é percorrido, as batalhas são vencidas *e* perdidas e conferidas com o registro, o processo é encerrado no meio de uma transação, 10 dias virtuais e, por fim, dados limpos + pasta de atualização a quente vazia + rede desligada, com duas inicializações a frio. Há modelos para a folha, a passagem de bastão, a matriz de progresso e a lista de bugs. |
| 🧭 **Rotas por engine** *(novo)* | Uma página por arquitetura: Unity IL2CPP sem camada de script (servidor Python de loopback embutido no mesmo processo), Unity Mono / ET / HybridCLR (servidor C# dentro do pacote), Cocos JS / Lua / LuaJIT + Protobuf (loopback em memória, Activity enxuta que assume o controle), Unity WebGL / microclientes H5 (primeiro o H5, o invólucro por último, a DLL original como worker residente de batalha), Adobe AIR + AS3 (servidor AS3 dentro do pacote, atrás do único ponto de entrada de envio). |
| 🧰 **Scripts de reconhecimento e proteção** *(novo)* | Só a biblioteca padrão do Python: reconhecimento de APK de uma vez e somente leitura (engine, ABI, limites do ZIP32, empacotadores, prefixos do UnityFS, diferenças de manifesto), trava de um único dispositivo com envio seguro para caminhos não ASCII, um fusível de orçamento de disco que não segue junctions, um oráculo de logs, remoção do `INTERNET` sem apktool, um substituidor de entradas do APK que mantém o áudio sem compressão e um hook opcional que bloqueia `adb kill-server`, `svc wifi disable` e outros comandos que quebram os emuladores de outros projetos. |
| 📚 **Registro de falhas** | Cerca de 360 KB e cerca de 540 entradas de armadilhas reais: sintoma → causa raiz → correção. Crashes por condição de corrida na inicialização, UI que saiu da tela sem avisar, objetos XHR de pool "envenenados" por respostas falsas, saves que nunca chegavam ao disco… |

## 🏆 Provado em jogos reais

O manual foi destilado da ressurreição de 25 jogos mobile comerciais cujos servidores foram desligados (ou estavam prestes a ser):

- **Caso A — Unity + Lua**: build memorial single-player completo, verificado em um celular Android 14 físico.
- **Caso B — LayaAir native + JavaScript**: 315 endpoints de servidor reimplementados localmente, mais de 700 asserções de regressão e todos os sistemas principais (capítulos da história, batalhas, gacha, pets, namoro, torre, eventos) testados na mão em um aparelho.
- **Caso C — micro client Unity (Mono + SLua)**: o APK trazia só cerca de um quarto dos recursos do jogo; o resto veio do backup do celular de um jogador. Assemblies Mono meio criptografados, um packer e um servidor local escrito inteiramente em Lua.
- **Caso D — Kotlin nativo + Live2D, chat com personagens de IA**: o recurso principal, conversar com os personagens, rodava num LLM no servidor da publicadora. Agora o chat vai para a API compatível com OpenAI do próprio jogador ou para um modelo local, e fichas de personagem e falas de exemplo tiradas do roteiro original mantêm cada personagem no papel. Sem modelo, os personagens respondem com as falas originais dubladas.
- **Caso G — LayaAir + protocolo sproto de conexão longa**: o jogo inteiro estava no APK, então o trabalho foi no servidor: o pacote trazia seu próprio esquema de protocolo (mais de 400 requisições), os sistemas foram reconstruídos localmente um a um, com um script de jogo automático que segue os guias do jogo com toques reais para achar o próximo sistema que falta. Quase tudo o que ele ensinou está no registro de falhas: respostas padrão vazias que travam recursos em silêncio, recusas de resgate que mostram aos jogadores um erro sem sentido e "jogadores virtuais" falsos que parecem quebrados.
- **Caso H — jogo de cartas Unity IL2CPP, sem camada de script**: um runtime Python embutido no próprio processo do jogo faz o papel de servidor local, com saves em SQLite e uma página web de GM. Os 847 protocolos, 18 sistemas e 133 eventos estão prontos, mais 120 jogadores de IA que mantêm a sensação de "servidor no ar".
- **Caso I — microcliente Unity WebGL / H5** (um APK de 237 KB, xianxia): primeiro o H5, o empacotamento por último. A `Hotfix.dll` original do jogo roda como worker de batalha residente, então toda a história principal (990/990) e as 9 tribulações são concluídas sem mudar uma única fórmula.
- **Caso J — Unity Mono / ET Hotfix** (`code.unity3d` + `Hotfix.dll`): um servidor em C# dentro do pacote; as respostas voltam um frame depois para a interface não travar sozinha.
- **Caso K — Unity 2021 IL2CPP + HybridCLR**: todos os 15,550 bundles tinham um cabeçalho duplo de 22 bytes — um prefixo, não criptografia. As DLLs de hot update de verdade foram separadas das DLLs de metadados AOT cortadas.
- **Caso L — Cocos Creator JS + Pomelo**: scripts XXTEA + gzip e um servidor de loopback em memória dentro do pacote.
- **Caso M — Cocos2d-Lua**: Lua servido de dentro do pacote, com hot push de 0,3 segundo durante o desenvolvimento.
- **Caso N — Cocos2d-x, duas threads Lua + TCP puro + protobuf**: a camada de rede em loopback na memória; valores `int32` negativos e campos padrão omitidos corrigidos nos dois sentidos.
- **Caso O — Cocos2d-x 2.x + LuaJIT 2.1 + um pacote de expansão de 4.2 GB**: grande demais para um único APK (limites do ZIP32), então os dados ficam fora dele; uma Activity nova e enxuta assume o launcher sem mexer no DEX original.
- **Caso P — Unity Mono**: uma árvore de override plana em vez de uma longa cadeia de patches, patches de âncora com Mono.Cecil no host e `INTERNET` removido do manifest no próprio lugar.
- **Caso Q — Unity 2018 IL2CPP + SLua, jogo de quebra-cabeça com história, começado sete semanas antes do encerramento**: enquanto o CDN oficial ainda estava no ar, um CDN local o espelhou arquivo por arquivo conforme o jogo pedia; o `libil2cpp` foi patchado para apontar para ele, e um servidor local em Python envia os heartbeats que o cliente espera. Cold start offline → login → história de abertura → criação de personagem → tela principal → primeiro capítulo, verificado em um emulador. Agora o servidor roda dentro do pacote, um teste no lado do servidor percorre as 790 fases e as 18 fases especiais foram concluídas em um emulador (conectado ao mesmo servidor em um PC). Ainda em andamento.
- **Caso R — Cocos2d-x + LuaJIT, coleção de monstros**: um servidor de loopback em Lua na memória, zero `INTERNET`; 58 funcionalidades padrão, 368 dependências rastreadas, 12,331 verificações de regressão em Lua; dois cold starts em um emulador totalmente isolado da rede passaram.
- **Caso S — Cocos2d-x 3.11 + LuaJIT 2.0.3, coleção de criaturas**: com as batalhas mantidas no C++ original: 201 itens da lista, 138 testados em um dispositivo com reconciliação após reinício; uma versão inicial e a versão final foram ressuscitadas.
- **Caso T — Adobe AIR + AS3, chocar monstros e rancho**: o SWF principal foi disfarçado de arquivo `.app`; um único ponto de entrada de envio interceptado, um servidor AS3 dentro do pacote, saves atômicos no Local Store, extensões nativas trocadas por stubs locais; três rodadas de aceitação em dispositivo.
- **Caso U — Cocos2d-x 3.6 + LuaJIT 2.0.3, invocar e colecionar**: batalhas originais mantidas, um servidor local em Lua puro; de 138 módulos, 50 reconciliados em um dispositivo e 82 fechados em testes no host.
- **Caso V — Unity 4.6 Mono + uLua**: a batalha original em C# (13,456 métodos) ficou intocada; 16,048 verificações no host verdes, capítulos 1–2 (14 fases) concluídos em emuladores ARM e x86, saves migrados ao atualizar.
- **Caso W — Unity 2018 IL2CPP + xLua, RPG de cartas**: UI e efeitos de batalha originais mantidos, um servidor Lua dentro do pacote e um livro-razão local; 554/554 registros reconciliados, zero conexões de saída em 1,264 amostras de rede.
- **Caso X — RPG em Cocos Creator 3 com batalhas calculadas no servidor, começado oito semanas antes do encerramento**: primeiro foi gravada a conta do próprio jogador; depois o servidor foi refeito para que qualquer pessoa possa criar um personagem novo e jogar desde o começo, sem nenhum vestígio da conta gravada no pacote. As regras de choque do combate foram conferidas com 396 ações gravadas de 23 lutas reais. Validado em um emulador sem rede; não publicado.
- **Caso Y — engine NeoX com scripts em Python, batalha de cartas** (só demo offline, pausado): cerca de 47,000 arquivos de script convertidos de volta em código-fonte; as batalhas já rodam no celular, então o trabalho está no lado do servidor. Login falso → cena principal → duelos e aulas → primeira fase da história concluída e salva, em um emulador. Só o método é descrito, porque outros jogos dessa engine continuam no ar.

Mais um jogo foi abandonado depois de meio dia: o jogo em si era baixado após a primeira abertura, e esse download morreu junto com o servidor.

Os casos A–D, G, Q, X e Y estão escritos como estudos de caso completos (anonimizados) em [`references/`](../skills/offline-game-revival/references). Os casos E e F foram incorporados aos arquivos de referência, e os casos H–P, às páginas de rotas por engine (`route-*.md`), ao fluxo kickoff / lotes / QA e ao registro de falhas.

## 🚀 Instalação

**Claude Code (marketplace de plugins)**

```bash
/plugin marketplace add Cynthia-wlan9509/offline-game-revival
/plugin install offline-game-revival@offline-game-revival
```

**Qualquer agente que suporte Agent Skills** (Claude Code, OpenAI Codex, Cursor, GitHub Copilot, OpenCode, Goose…) — copie a pasta para o diretório de skills desse agente:

```bash
git clone https://github.com/Cynthia-wlan9509/offline-game-revival
cp -r offline-game-revival/skills/offline-game-revival ~/.claude/skills/   # Claude Code
cp -r offline-game-revival/skills/offline-game-revival ~/.codex/skills/    # Codex
```

Os demais agentes leem o [`AGENTS.md`](../AGENTS.md), que os direciona para a skill. Os papéis de subagente estão em [`agents/`](../agents).

**Só chat (DeepSeek / ChatGPT / Kimi web)** — cole o [`prompts/chat-playbook.md`](../prompts/chat-playbook.md) como primeira mensagem. O modelo vira seu engenheiro-chefe; você executa os comandos que ele passar e cola a saída de volta.

**Projetos grandes que rodam por dias** — três prompts para copiar e colar (reconhecimento somente leitura → do kickoff à QA final → retomada depois de uma pausa), além de como instalar no Antigravity: [`prompts/three-stage-prompts.md`](../prompts/three-stage-prompts.md). Trabalha em vários PCs? Traga de volta as lições de cada um com [`prompts/merge-lessons.md`](../prompts/merge-lessons.md).

Depois é só pedir: *"Os servidores desse jogo foram desligados — deixe ele jogável offline"* ou *"Extraia os preços da loja e as taxas de gacha desses 15 GB de gravações de tela."*

## 🎞️ Resgate dados de gravações de tela (independente)

O extrator funciona sem nenhum agente:

```bash
pip install -r skills/offline-game-revival/scripts/requirements.txt
python skills/offline-game-revival/scripts/harvest.py ./player_recordings ./out --limit 50   # trial run
python skills/offline-game-revival/scripts/harvest.py ./player_recordings ./out              # full run, resumable
export DEEPSEEK_API_KEY=sk-...                                                               # ou OPENAI_API_KEY, DASHSCOPE_API_KEY… (PowerShell: $env:DEEPSEEK_API_KEY="sk-...")
python skills/offline-game-revival/scripts/llm_structure.py ./out --limit 2                  # estrutura 2 blocos para checar a qualidade
python skills/offline-game-revival/scripts/llm_structure.py ./out                            # tudo → out/structured/merged.json
```

- **Quadros-chave que importam**: só guarda um quadro quando a tela *mudou e se estabilizou* — pula animações de transição e motion blur; listas longas com rolagem continuam sendo amostradas.
- **Deduplicação entre fontes**: a mesma tela vinda de um screenshot e de uma gravação é unificada (a barra de status é ignorada).
- **OCR local** (RapidOCR / ONNX, só CPU, CJK + latino) com caixas delimitadoras e ordem de leitura.
- **Saída**: blocos `for_llm/*.txt` mais um prompt pronto e um schema JSON em [`media-harvest.md`](../skills/offline-game-revival/references/media-harvest.md); o `llm_structure.py` consolida todas as respostas e sinaliza números conflitantes.

## ⏩ Testes de viagem no tempo (independente)

```bash
node skills/offline-game-revival/scripts/timewarp/examples/mini.test.js            # 51 passaram
BUGGY=1 node skills/offline-game-revival/scripts/timewarp/examples/mini.test.js    # pega 3 bugs plantados
```

Aponte `timewarp.create({ files, entry, inventory, granted })` para o seu próprio servidor falso. A lista de bugs de tempo que valem ser testados (horário de reset, loops de login diário, limites de regeneração, timers, persistência após reiniciar) está em [`timewarp.md`](../skills/offline-game-revival/references/timewarp.md).

## 🧭 Filosofia

1. **Aplique o patch em tempo de build, não em tempo de execução.** Um script Frida que "funciona" precisa ser injetado para sempre. Mudanças embutidas no pacote são instaladas e simplesmente funcionam.
2. **Ponto de entrada único + asserções de âncora.** Substituições ignoradas em silêncio geram builds quebrados.
3. **Artefatos não são código-fonte.** Corrija o script de patch; nunca edite a saída na mão.
4. **"Abre" não é "funciona".** Verifique as mudanças de estado, que elas sobrevivam a reinicializações, e registre o que foi verificado e o que foi apenas implementado.

## ⚖️ Uso responsável e isenção de responsabilidade

Este repositório existe para **estudar como os jogos funcionam** e para preservar jogos cujo serviço oficial terminou. Ele contém apenas métodos e ferramentas do próprio autor.

- **Aqui não há downloads.** Este repositório não contém recursos de jogos, código de jogos, chaves de descriptografia ou de assinatura nem pacotes de instalação, e não oferece downloads. Por favor, não peça aqui.
- **Não deixe os pacotes se espalharem.** Use o que você fizer apenas de forma pessoal e não comercial, em uma cópia obtida legalmente. Por favor, não publique nem revenda pacotes de instalação modificados, recursos de jogos ou chaves, e não rode servidores privados com fins lucrativos.
- **Somente para jogos cujo serviço oficial terminou.** Por favor, não use em jogos ativos, para trapacear, para contornar sistemas antitrapaça ou de forma que prejudique outros jogadores ou o titular dos direitos.
- **Siga a lei do seu país; você é responsável pelo seu próprio uso.** No Brasil, a Lei de Software (Lei 9.609/1998) e a Lei de Direitos Autorais (Lei 9.610/1998) protegem programas de computador; distribuir versões modificadas, operar servidores piratas ou vender trapaças pode gerar responsabilidade civil e criminal. Em outros países as regras variam. Nada aqui é aconselhamento jurídico nem afirma que algum uso específico seja legal. Na dúvida, consulte um advogado antes de começar.
- **Sem afiliação.** Nomes de jogos e marcas pertencem aos seus titulares. Este projeto não é afiliado a nenhuma empresa de jogos nem endossado por ela.
- **Sem garantia nem responsabilidade.** Tudo é fornecido "no estado em que se encontra", sob a licença MIT. Na máxima extensão permitida por lei, o autor não se responsabiliza por nenhum dano, perda de dados, punição de conta ou consequência legal decorrente do uso.
- **Titulares de direitos:** se você acredita que algo aqui viola seus direitos, abra uma issue; vamos analisar rapidamente e remover se necessário. Se um jogo voltar oficialmente, apoie a versão oficial.

Ao usar o conteúdo deste repositório, você concorda com o que está acima.

## 🤝 Contribuindo

Reviveu um jogo com esta skill? Caiu em uma armadilha nova? Issues e PRs com **novos estudos de caso de engines** (Cocos, Unreal, Godot, IL2CPP…) e **novas entradas para o registro de falhas** são muito bem-vindos.

Se isto salvou um jogo que você amava, uma ⭐ ajuda outros jogadores a encontrá-lo.

Como participar (issues, pull requests, tornar-se mantenedor): veja [CONTRIBUTING.md](../CONTRIBUTING.md).

## 💚 Apoiadores

Obrigado a todas as pessoas que apoiaram o SWLab no Afdian (爱发电). Os nomes estão na [página de apoiadores](SUPPORTERS.md).

## ⭐ Histórico de estrelas

[![Star History Chart](https://api.star-history.com/svg?repos=Cynthia-wlan9509/offline-game-revival&type=Date)](https://star-history.com/#Cynthia-wlan9509/offline-game-revival&Date)

## 📄 Licença

[MIT](../LICENSE)

<sub>Keywords: game preservation · time travel testing · multi-agent · DeepSeek · ChatGPT · Codex · shut down game · server shutdown · offline mode · APK repack · Lua · LayaAir · Unity · Cocos · IL2CPP · HybridCLR · Adobe AIR · WebGL · reverse engineering for preservation · screen recording OCR · keyframe extraction · Claude Code skill · agent skills · testes de viagem no tempo · multiagente · múltiplos agentes de IA · jogo desativado · servidor encerrado · jogar offline · preservação de jogos · jogo mobile sem servidor · fim dos servidores</sub>
