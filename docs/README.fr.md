<div align="center">

# 🎮 Offline Game Revival

### Une skill d'agent IA qui ressuscite les jeux mobiles dont les serveurs ont fermé — 100 % hors ligne, sur un vrai téléphone.

**Quand les serveurs s'éteignent, le jeu ne devrait pas s'éteindre avec eux.**

[English](../README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Русский](README.ru.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-8A2BE2)
![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-D97757)
![Engines](https://img.shields.io/badge/engines-Unity%20%7C%20LayaAir%20%7C%20Cocos%20%7C%20AIR%20%7C%20WebGL-2ea44f)
![License](https://img.shields.io/badge/license-MIT-blue)
[![GitHub stars](https://img.shields.io/github/stars/Cynthia-wlan9509/offline-game-revival?style=flat&logo=github&label=stars&color=f5c518)](https://github.com/Cynthia-wlan9509/offline-game-revival/stargazers)

</div>

---

Chaque année, des centaines de jeux mobiles ferment leurs portes. L'APK reste sur le téléphone des joueurs, mais sans serveur, impossible de se connecter, de charger une sauvegarde, de faire quoi que ce soit. Des années d'histoires, de personnages et de souvenirs deviennent inaccessibles.

**Offline Game Revival** est un guide éprouvé sur le terrain, empaqueté sous forme d'[Agent Skill](https://docs.claude.com/en/docs/claude-code/skills). Pointez votre agent de code (Claude Code et les autres agents qui lisent `SKILL.md`) vers l'APK d'un jeu mort, et il saura le transformer en **édition commémorative autonome** : vous installez l'APK, vous jouez au jeu en entier, sans réseau, sans root, sans PC, sans injection à l'exécution.

Tout ceci, je l'ai découvert par moi-même. Au départ, je ne connaissais rien au développement de jeux et je n'ai lu aucun tutoriel : dès le premier jour, j'ai fait des vœux à l'IA (Claude, DeepSeek, GPT-6 Astra) et je lui ai fait refaire le travail quand le résultat n'était pas celui que je voulais. Il est donc normal que certaines choses recoupent ce que disent d'autres personnes, et que d'autres en diffèrent. Les critères de décision, la méthode et les pièges décrits ici viennent tous de mes propres essais et erreurs sur plusieurs vrais jeux.

**À ce jour : 25 jeux**, dont les serveurs ont fermé ou sont sur le point de fermer, sur Unity + Lua, Unity Mono / SLua / uLua, Unity IL2CPP (+ xLua / SLua), HybridCLR, LayaAir, Cocos (JS / Lua / LuaJIT), Adobe AIR, NeoX (Python), Unity WebGL / H5 et Kotlin natif + Live2D : jeux d'histoire et de rencontres, jeux de cartes, jeux de collection de monstres, un jeu xianxia, un jeu d'énigmes narratif, un jeu de discussion avec des personnages IA, et d'autres. La liste complète se trouve dans [Éprouvé sur de vrais jeux](#-éprouvé-sur-de-vrais-jeux).

## ✨ Au programme

| | |
|---|---|
| 🔍 **Reconnaissance** | Décompresse l'APK, repère la vraie couche de logique (Lua / JS / C# transpilé), identifie le chiffrement et les contrôles d'intégrité des ressources. |
| 🩺 **Peut-il être sauvé ?** | Avant tout patch, répondez à trois questions en une demi-journée : les règles du jeu sont-elles sur le téléphone, le jeu lui-même est-il dans l'APK, et quelle quantité de données côté serveur peut être récupérée. Les jeux d'histoire, idle et de cartes peuvent généralement être sauvés ; ceux dont les combats sont calculés côté serveur, ou qui téléchargent le jeu lui-même après le premier lancement, ne le peuvent généralement pas. |
| ⚡ **Triage plus rapide et reconnaissance renforcée** *(nouveau)* | Répondez vite à « peut-il être sauvé ? » : installez l'APK d'origine sur un émulateur rooté, coupez le réseau et lancez à froid. Si l'écran de connexion complet s'affiche, le jeu et ses ressources sont bien là et seule la couche de connexion gêne. Pour les bundles de ressources dont une seule portion est chiffrée, repérez la fenêtre chiffrée exacte bloc par bloc. Les mini-jeux dont les règles résident entièrement dans le client s'exécutent sans interface sur un PC, ce qui permet de vérifier tous les niveaux d'un coup. Voir [`recon.md`](../skills/offline-game-revival/references/recon.md) et [`playtest.md`](../skills/offline-game-revival/references/playtest.md). |
| 🧩 **Patchs à ancres vérifiées** | Un seul point d'entrée de build. Chaque remplacement de code vérifie son ancre : si le paquet d'origine change, le build *échoue bruyamment* au lieu de livrer en silence un patch cassé. |
| 🖥️ **Faux serveur local** | Intercepte la couche HTTP/JSON et répond à des centaines d'endpoints à partir d'une sauvegarde locale. Une méthode pour cartographier qui appelle chaque endpoint et ce qu'il lit, puis générer des valeurs par défaut sûres. |
| 📦 **Repackaging et re-signature** | Recalcule les checksums du cache du moteur, reconstruit les tables de ressources, applique zipalign et signe. Inclut un algorithme de checksum de cache obtenu par rétro-ingénierie et des patchs de chargeur pour LayaAir native. |
| ✅ **Recette sur appareil** | « L'écran s'affiche » ≠ « ça marche ». L'état doit réellement changer et survivre à un redémarrage à froid. Tests guidés par le tutoriel : suivez les étapes du guide du jeu lui-même, avec de vrais appuis sur l'écran. |
| 🛡️ **Versions sûres** *(nouveau)* | Avant de publier, installez la version publique précédente, jouez une sauvegarde, mettez à jour par-dessus et comparez la sauvegarde clé par clé. En cas d'installation sur le téléphone de l'utilisateur, sauvegardez d'abord la sauvegarde et comparez-la octet par octet ensuite. Renommez le paquet pour que l'édition commémorative s'installe côte à côte avec l'app officielle. Voir [`verify.md`](../skills/offline-game-revival/references/verify.md) et [`patch.md`](../skills/offline-game-revival/references/patch.md) (section 5). |
| 🎞️ **Sauvetage de données depuis des captures et des enregistrements** *(nouveau)* | Les chiffres côté serveur (prix de la boutique, taux de gacha, récompenses, stats des cartes) disparaissent avec le serveur. `scripts/harvest.py` transforme **des dizaines de Go de captures d'écran et d'enregistrements de joueurs** en quelques centaines de Ko de texte classé : images clés → suppression des quasi-doublons → OCR local → regroupement par écran, **entièrement hors ligne, zéro token** — puis `scripts/llm_structure.py` le fait traiter par lots par DeepSeek / OpenAI / Qwen / Kimi / Ollama en local, et fusionne le tout en JSON + CSV. |
| ⏩ **Tests de voyage dans le temps** *(nouveau)* | `scripts/timewarp` exécute votre faux serveur dans un bac à sable à horloge virtuelle : avancez de plusieurs jours, redémarrez l'app et **auditez chaque récompense** — si une réponse annonce « +50 gemmes » mais que la sauvegarde n'a pas bougé, le test échoue. Simulez 30 jours de jeu en une seconde et voyez à quel jour chaque palier devient accessible. Zéro dépendance. |
| 🤝 **N'importe quel agent, n'importe quel modèle** *(nouveau)* | Fonctionne avec Claude Code, Codex, Cursor, Copilot, OpenCode, Gemini CLI… via `SKILL.md` + `AGENTS.md`. Fournit des rôles de sous-agents (scout / worker / verifier) pour qu'un modèle coûteux prenne les décisions pendant que les modèles bon marché font le gros du travail. Pas d'agent du tout ? Collez `prompts/chat-playbook.md` dans DeepSeek / ChatGPT et exécutez les commandes qu'il vous donne. |
| 🚦 **Lancement → lots → QA indépendante** *(nouveau)* | Pour les gros projets qui tournent plusieurs jours sans surveillance : une fiche de pré-autorisation de deux minutes au départ, puis un lot à la fois avec des limites de temps strictes (deux tours de sondage ou 45 minutes sans progrès → on note et on passe au suivant), et une recette finale menée par une session distincte qui ne fait pas confiance au « tout est vert » de la ligne de développement : les réussites optimistes sont rétrogradées, chaque bouton est parcouru, les combats sont gagnés *et* perdus puis comparés au registre, le processus est tué en pleine transaction, 10 jours virtuels, puis données vierges + dossier de mise à jour à chaud vide + réseau coupé, avec deux démarrages à froid. Des modèles sont fournis pour la fiche, le passage de relais, la matrice d'avancement et la liste des bugs. |
| 🧭 **Routes par moteur** *(nouveau)* | Une page par architecture : Unity IL2CPP sans couche de script (serveur Python en boucle locale intégré au même processus), Unity Mono / ET / HybridCLR (serveur C# dans le paquet), Cocos JS / Lua / LuaJIT + Protobuf (boucle locale en mémoire, Activity minimale qui prend la main), Unity WebGL / micro-clients H5 (d'abord H5, l'enveloppe en dernier, la DLL d'origine comme processus résident de combat), Adobe AIR + AS3 (serveur AS3 dans le paquet, derrière l'unique point d'entrée d'envoi). |
| 🧰 **Scripts de reconnaissance et de garde-fou** *(nouveau)* | Uniquement la bibliothèque standard de Python : reconnaissance d'APK en un passage et en lecture seule (moteur, ABI, limites ZIP32, packers, préfixes UnityFS, différences de manifeste), verrou à un seul appareil avec envoi sûr pour les chemins non ASCII, fusible de budget disque qui ne suit pas les junctions, oracle de logs, suppression de `INTERNET` sans apktool, remplaçant d'entrées d'APK qui garde l'audio non compressé, et un hook optionnel qui bloque `adb kill-server`, `svc wifi disable` et d'autres commandes qui cassent les émulateurs des autres projets. |
| 📚 **Registre des échecs** | Environ 360 Ko et quelque 540 entrées de pièges bien réels : symptôme → cause racine → correctif. Plantages dus à des courses au démarrage, interface qui sort de l'écran sans prévenir, objets XHR du pool « empoisonnés » par de fausses réponses, sauvegardes qui n'atteignent jamais le disque… |

## 🏆 Éprouvé sur de vrais jeux

Ce guide est né de la résurrection de 25 jeux mobiles commerciaux dont les serveurs ont fermé (ou allaient fermer) :

- **Cas A — Unity + Lua** : édition commémorative solo complète, vérifiée sur un téléphone Android 14 physique.
- **Cas B — LayaAir native + JavaScript** : 315 endpoints serveur réimplémentés en local, plus de 700 assertions de non-régression, et tous les grands systèmes (chapitres d'histoire, combats, gacha, familiers, rendez-vous, tour, événements) parcourus à la main sur un appareil.
- **Cas C — micro-client Unity (Mono + SLua)** : l'APK ne contenait qu'environ un quart des ressources du jeu ; le reste a été récupéré dans la sauvegarde du téléphone d'un joueur. Assemblies Mono à moitié chiffrées, un packer, et un serveur local écrit entièrement en Lua.
- **Cas D — Kotlin natif + Live2D, chat avec des personnages IA** : la fonction centrale, discuter avec les personnages, reposait sur un LLM côté serveur de l'éditeur. Le chat passe désormais par l'API compatible OpenAI du joueur ou par un modèle local ; des fiches de personnage et des répliques d'exemple tirées du script original gardent chaque personnage dans son rôle. Sans modèle, les personnages répondent avec leurs répliques doublées d'origine.
- **Cas G — LayaAir + protocole sproto à connexion longue** : le jeu entier était dans l'APK, le travail était donc côté serveur : le paquet embarquait son propre schéma de protocole (plus de 400 requêtes), les systèmes ont été reconstruits en local un par un, avec un script de jeu automatique qui suit les guides du jeu par de vrais appuis pour trouver le prochain système manquant. L'essentiel de ce qu'il a appris figure dans le registre des échecs : des réponses vides par défaut qui verrouillent des fonctions en silence, des refus de récupération de récompense qui affichent aux joueurs une erreur sans sens, et de faux « joueurs virtuels » qui ont l'air cassés.
- **Cas H — jeu de cartes Unity IL2CPP, sans couche de script** : un runtime Python embarqué dans le processus même du jeu sert de serveur local, avec des sauvegardes SQLite et une page web de GM. Les 847 protocoles, 18 systèmes et 133 événements sont faits, plus 120 joueurs IA qui gardent l'impression d'un « serveur en ligne ».
- **Cas I — micro-client Unity WebGL / H5** (un APK de 237 KB, xianxia) : d'abord le H5, l'habillage en dernier. La `Hotfix.dll` d'origine tourne comme worker de combat résident : toute l'histoire principale (990/990) et les 9 tribulations se terminent sans changer une seule formule.
- **Cas J — Unity Mono / ET Hotfix** (`code.unity3d` + `Hotfix.dll`) : un serveur C# dans le paquet ; les réponses reviennent une image plus tard pour que l'interface ne se bloque pas toute seule.
- **Cas K — Unity 2021 IL2CPP + HybridCLR** : les 15,550 bundles portaient un double en-tête de 22 octets : un préfixe, pas un chiffrement. Les vraies DLL de mise à jour à chaud ont été distinguées des DLL de métadonnées AOT allégées.
- **Cas L — Cocos Creator JS + Pomelo** : scripts XXTEA + gzip, serveur de bouclage en mémoire dans le paquet.
- **Cas M — Cocos2d-Lua** : Lua servi depuis l'intérieur du paquet, avec des envois à chaud en 0,3 seconde pendant le développement.
- **Cas N — Cocos2d-x, deux threads Lua + TCP brut + protobuf** : couche réseau bouclée en mémoire ; valeurs `int32` négatives et champs par défaut omis corrigés dans les deux sens.
- **Cas O — Cocos2d-x 2.x + LuaJIT 2.1 + un pack d'extension de 4.2 GB** : trop gros pour un seul APK (limites ZIP32), donc les données vivent à l'extérieur ; une nouvelle Activity légère reprend le lanceur sans toucher au DEX d'origine.
- **Cas P — Unity Mono** : un arbre de remplacement à plat plutôt qu'une longue chaîne de patchs, des patchs d'ancrage Mono.Cecil sur l'hôte, et `INTERNET` retiré du manifeste sur place.
- **Cas Q — Unity 2018 IL2CPP + SLua, jeu d'énigmes narratif, démarré sept semaines avant la fermeture** : tant que le CDN officiel était encore en ligne, un CDN local l'a copié fichier par fichier au fil des demandes du jeu ; `libil2cpp` a été patché pour pointer vers lui, et un serveur local en Python envoie les battements de cœur qu'attend le client. Démarrage à froid hors ligne → connexion → histoire d'ouverture → création du personnage → écran principal → premier chapitre, vérifié sur émulateur. Le serveur est désormais intégré au paquet, un test côté serveur parcourt les 790 niveaux et les 18 niveaux spéciaux ont été terminés sur émulateur (connecté au même serveur sur un PC). Toujours en cours.
- **Cas R — Cocos2d-x + LuaJIT, collection de monstres** : un serveur Lua en boucle locale en mémoire, zéro `INTERNET` ; 58 fonctionnalités standard, 368 dépendances tracées, 12,331 vérifications de régression Lua ; deux démarrages à froid sur un émulateur totalement coupé du réseau réussis.
- **Cas S — Cocos2d-x 3.11 + LuaJIT 2.0.3, collection de créatures** : combats laissés dans le C++ d'origine : 201 points de la liste, 138 testés sur un appareil avec rapprochement après redémarrage ; une version précoce et la version finale ont toutes deux été ressuscitées.
- **Cas T — Adobe AIR + AS3, éclosion de monstres et ranch** : le SWF principal a été déguisé en fichier `.app` ; un unique point d'entrée d'envoi intercepté, un serveur AS3 dans le paquet, des sauvegardes atomiques dans le Local Store, des extensions natives remplacées par des stubs locaux ; trois séries de recette sur appareil.
- **Cas U — Cocos2d-x 3.6 + LuaJIT 2.0.3, invocation et collection** : combats d'origine conservés, serveur local en Lua pur ; sur 138 modules, 50 rapprochés sur un appareil et 82 bouclés en tests sur l'hôte.
- **Cas V — Unity 4.6 Mono + uLua** : le combat C# d'origine (13,456 méthodes) est resté intact ; 16,048 vérifications sur l'hôte au vert, chapitres 1–2 (14 niveaux) terminés sur émulateurs ARM et x86, sauvegardes migrées lors d'une mise à jour.
- **Cas W — Unity 2018 IL2CPP + xLua, RPG de cartes** : interface et effets de combat d'origine conservés, serveur Lua dans le paquet et registre local ; 554/554 enregistrements rapprochés, zéro connexion sortante sur 1,264 échantillons réseau.
- **Cas X — RPG sous Cocos Creator 3 avec combats calculés par le serveur, démarré huit semaines avant la fermeture** : le compte du joueur a d'abord été enregistré, puis le serveur a été refait pour que n'importe qui puisse créer un nouveau personnage et jouer depuis le début, sans aucune trace du compte enregistré dans le paquet. Les règles d'affrontement ont été vérifiées sur 396 actions enregistrées lors de 23 vrais combats. Validé sur émulateur, réseau coupé ; non publié.
- **Cas Y — moteur NeoX avec scripts Python, combat de cartes** (démo hors ligne seulement, en pause) : environ 47,000 fichiers de script ramenés à du code source ; les combats tournent déjà sur le téléphone, le travail se trouve donc côté serveur. Fausse connexion → scène principale → duels et cours → premier niveau de l'histoire validé et sauvegardé, sur émulateur. Seule la méthode est décrite, car d'autres jeux utilisant ce moteur sont encore en service.

Un autre jeu a été abandonné au bout d'une demi-journée : le jeu lui-même se téléchargeait après le premier lancement, et ce téléchargement a disparu avec le serveur.

Les cas A–D, G, Q, X et Y sont rédigés en études de cas complètes (anonymisées) dans [`references/`](../skills/offline-game-revival/references). Les cas E et F sont intégrés aux fichiers de référence, et les cas H–P aux pages de routes par moteur (`route-*.md`), au flux lancement / lots / QA et au registre des échecs.

## 🚀 Installation

**Claude Code (marketplace de plugins)**

```bash
/plugin marketplace add Cynthia-wlan9509/offline-game-revival
/plugin install offline-game-revival@offline-game-revival
```

**Tout agent compatible avec Agent Skills** (Claude Code, OpenAI Codex, Cursor, GitHub Copilot, OpenCode, Goose…) : copiez le dossier dans le répertoire de skills de cet agent :

```bash
git clone https://github.com/Cynthia-wlan9509/offline-game-revival
cp -r offline-game-revival/skills/offline-game-revival ~/.claude/skills/   # Claude Code
cp -r offline-game-revival/skills/offline-game-revival ~/.codex/skills/    # Codex
```

Les autres agents lisent [`AGENTS.md`](../AGENTS.md), qui les oriente vers le skill. Les rôles de sous-agents se trouvent dans [`agents/`](../agents).

**Chat uniquement (DeepSeek / ChatGPT / Kimi web)** : collez [`prompts/chat-playbook.md`](../prompts/chat-playbook.md) comme premier message. Le modèle devient votre ingénieur en chef ; vous exécutez les commandes qu'il vous donne et lui recollez la sortie.

**Gros projets qui durent des jours** : trois prompts à copier-coller (reconnaissance en lecture seule → du lancement à la QA finale → reprise après une pause), plus l'installation dans Antigravity : [`prompts/three-stage-prompts.md`](../prompts/three-stage-prompts.md). Vous travaillez sur plusieurs PC ? Rapatriez les enseignements de chacun avec [`prompts/merge-lessons.md`](../prompts/merge-lessons.md).

Il ne reste qu'à demander : *« Les serveurs de ce jeu ont fermé — rends-le jouable hors ligne »* ou *« Extrais les prix de la boutique et les taux de gacha de ces 15 Go d'enregistrements d'écran. »*

## 🎞️ Sauver des données depuis des enregistrements d'écran (autonome)

L'extracteur fonctionne sans aucun agent :

```bash
pip install -r skills/offline-game-revival/scripts/requirements.txt
python skills/offline-game-revival/scripts/harvest.py ./player_recordings ./out --limit 50   # trial run
python skills/offline-game-revival/scripts/harvest.py ./player_recordings ./out              # full run, resumable
export DEEPSEEK_API_KEY=sk-...                                                               # ou OPENAI_API_KEY, DASHSCOPE_API_KEY… (PowerShell : $env:DEEPSEEK_API_KEY="sk-...")
python skills/offline-game-revival/scripts/llm_structure.py ./out --limit 2                  # structure 2 fragments pour vérifier la qualité
python skills/offline-game-revival/scripts/llm_structure.py ./out                            # tout → out/structured/merged.json
```

- **Des images clés qui comptent** : une image n'est conservée que si l'écran a *changé puis s'est stabilisé* ; les animations de transition et le flou de mouvement sont ignorés, et les longues listes défilantes restent échantillonnées.
- **Dédoublonnage entre sources** : un même écran issu d'une capture et d'un enregistrement est fusionné (barre d'état ignorée).
- **OCR local** (RapidOCR / ONNX, CPU uniquement, CJK + latin) avec boîtes englobantes et ordre de lecture.
- **Sortie** : des fragments `for_llm/*.txt`, plus un prompt prêt à l'emploi et un schéma JSON dans [`media-harvest.md`](../skills/offline-game-revival/references/media-harvest.md) ; `llm_structure.py` fusionne toutes les réponses et signale les valeurs contradictoires.

## ⏩ Tests de voyage dans le temps (autonome)

```bash
node skills/offline-game-revival/scripts/timewarp/examples/mini.test.js            # 51 réussis
BUGGY=1 node skills/offline-game-revival/scripts/timewarp/examples/mini.test.js    # détecte 3 bugs plantés
```

Pointez `timewarp.create({ files, entry, inventory, granted })` vers votre propre faux serveur. La liste des bugs temporels qui valent la peine d'être testés (heure de réinitialisation, boucles de connexion quotidienne, plafonds de régénération, minuteurs, persistance après redémarrage) est dans [`timewarp.md`](../skills/offline-game-revival/references/timewarp.md).

## 🧭 Philosophie

1. **Patcher à la compilation, pas à l'exécution.** Un script Frida qui « marche » doit être injecté pour toujours. Des modifications intégrées au paquet s'installent et fonctionnent, tout simplement.
2. **Point d'entrée unique + assertions d'ancre.** Les remplacements ignorés en silence produisent des builds cassés.
3. **Les artefacts ne sont pas des sources.** Corrigez le script de patch, ne retouchez jamais la sortie à la main.
4. **« Ça s'ouvre » ne veut pas dire « ça marche ».** Vérifiez les changements d'état, leur survie aux redémarrages, et notez ce qui est vérifié et ce qui est seulement implémenté.

## ⚖️ Usage responsable et clause de non-responsabilité

Ce dépôt sert à **étudier le fonctionnement des jeux** et à préserver des jeux dont le service officiel a pris fin. Il ne contient que des méthodes et les outils de l'auteur.

- **Aucun téléchargement ici.** Ce dépôt ne contient ni ressources de jeu, ni code de jeu, ni clés de déchiffrement ou de signature, ni paquets d'installation, et ne propose aucun téléchargement. Merci de ne pas en demander ici.
- **Ne laissez pas les paquets se répandre.** Réservez ce que vous réalisez à un usage personnel et non commercial, sur une copie obtenue légalement. Merci de ne pas publier ni revendre de paquets d'installation modifiés, de ressources de jeu ou de clés, et de ne pas exploiter de serveur privé dans un but lucratif.
- **Uniquement pour des jeux dont le service officiel a pris fin.** Merci de ne pas l'utiliser sur un jeu encore exploité, pour tricher, pour contourner un anti-triche, ni d'une manière qui nuit à d'autres joueurs ou au titulaire des droits.
- **Respectez la loi de votre pays ; vous êtes responsable de votre usage.** En France, le Code de la propriété intellectuelle n'autorise la décompilation d'un logiciel que dans des cas très limités, et contourner une mesure technique de protection peut être interdit ; les règles varient selon les pays. Rien ici ne constitue un conseil juridique ni n'affirme qu'un usage particulier est légal. En cas de doute, consultez un avocat avant de commencer.
- **Aucune affiliation.** Les noms de jeux et les marques appartiennent à leurs titulaires. Ce projet n'est affilié à aucun éditeur de jeux et n'est approuvé par aucun.
- **Aucune garantie, aucune responsabilité.** Tout est fourni « en l'état » sous licence MIT. Dans toute la mesure permise par la loi, l'auteur décline toute responsabilité pour tout dommage, perte de données, sanction de compte ou conséquence juridique liés à son utilisation.
- **Titulaires de droits :** si vous estimez qu'un contenu de ce dépôt porte atteinte à vos droits, ouvrez une issue ; nous l'examinerons rapidement et le retirerons si nécessaire. Si un jeu revient officiellement, soutenez la version officielle.

En utilisant le contenu de ce dépôt, vous acceptez ce qui précède.

## 🤝 Contribuer

Vous avez ressuscité un jeu avec cette skill ? Vous êtes tombé sur un nouveau piège ? Les issues et PR proposant de **nouvelles études de cas de moteurs** (Cocos, Unreal, Godot, IL2CPP…) et de **nouvelles entrées pour le registre des échecs** sont les bienvenues.

Si cela a sauvé un jeu que vous aimiez, une ⭐ aide d'autres joueurs à le trouver.

Comment participer (issues, pull requests, devenir mainteneur) : voir [CONTRIBUTING.md](../CONTRIBUTING.md).

## 💚 Soutiens

Merci à toutes les personnes qui ont soutenu SWLab sur Afdian (爱发电). Leurs noms figurent sur la [page des soutiens](SUPPORTERS.md).

## ⭐ Historique des étoiles

[![Star History Chart](https://api.star-history.com/svg?repos=Cynthia-wlan9509/offline-game-revival&type=Date)](https://star-history.com/#Cynthia-wlan9509/offline-game-revival&Date)

## 📄 Licence

[MIT](../LICENSE)

<sub>Keywords: game preservation · time travel testing · multi-agent · DeepSeek · ChatGPT · Codex · shut down game · server shutdown · offline mode · APK repack · Lua · LayaAir · Unity · Cocos · IL2CPP · HybridCLR · Adobe AIR · WebGL · reverse engineering for preservation · screen recording OCR · keyframe extraction · Claude Code skill · agent skills · tests de voyage dans le temps · multi-agents · agents IA multiples · jeu fermé · fermeture des serveurs · jouer hors ligne · préservation du jeu vidéo · jeu mobile sans serveur · fin de service</sub>
