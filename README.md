# ROBLOX RPG SKILL

Roblox Studio MCP로 RPG를 만드는 데 쓰는 Codex 스킬 38개를 모았습니다. Roblox 개발·제작 30개, 게임 기획 4개, Blender 제작·검수 4개로 구성됩니다.

## Codex 채팅에서 설치하기

아래 한 줄을 Codex 채팅에 붙여넣으세요.

> https://github.com/ASKAUTU/ROBLOX-RPG-SKILL 설치해줘

이 저장소의 기본 설치 단위는 **스킬 38개 전체**입니다. Codex는 아래의 v1.1.0 설치 명령을 실행해 사용자 스킬 폴더에 설치합니다. 같은 이름의 스킬은 보존합니다. 설치가 끝나면 새 Codex 세션을 여세요.

설치를 처리하는 Codex는 [설치 절차](./AGENTS.md)를 참고할 수 있습니다.

## 한 번에 설치하기

[Node.js](https://nodejs.org/) 18 이상과 npm이 설치된 Windows, macOS, Linux에서 터미널을 열고 다음 한 줄을 실행하세요.

```sh
npx --yes https://github.com/ASKAUTU/ROBLOX-RPG-SKILL/releases/download/v1.1.0/roblox-rpg-skills-1.1.0.tgz
```

설치 위치는 `~/.codex/skills/`입니다. `CODEX_HOME`을 설정했다면 그 아래의 `skills/`를 사용합니다. 이름이 같은 항목은 건너뛰므로 일부 스킬이 이미 있어도 그대로 실행할 수 있습니다. 완료 메시지에서 설치한 개수와 건너뛴 항목을 확인한 뒤 새 Codex 세션을 여세요.

Windows PowerShell에서 `npx.ps1` 실행이 차단되면 같은 명령의 `npx`를 `npx.cmd`로 바꾸세요. 저장소를 이미 내려받았다면 저장소 폴더에서 `node install.cjs`로도 설치할 수 있습니다.

## 사용 예시

Studio에서 작업하려면 Roblox Studio MCP를 연결하고 플레이스를 연 뒤, “roblox-studio-mcp와 roblox-npc-ai로 마을 NPC가 플레이어를 따라오게 해 줘”처럼 요청하세요. Blender 스킬의 Python 스크립트는 Blender 환경에서 사용합니다.

| 작업 | 함께 쓰는 스킬 예시 |
| --- | --- |
| 던전 구조와 플레이 흐름 기획 | `game-designer`, `level-design`, `procedural-gen` |
| RPG 진행도와 보상 저장 | `roblox-game-systems`, `roblox-data-stores`, `roblox-security` |
| NPC 전투와 피격 반응 | `roblox-npc-ai`, `roblox-characters-animation`, `game-feel` |
| 장비 모델 검수와 내보내기 | `blender-asset-qa`, `blender-texture-baking`, `blender-export-pipelines` |
| HTML 시안과 Studio UI 제작 | `roblox-ui-maker`, `roblox-ui`, `roblox-studio-mcp` |
| 이펙트와 게임 트레일러 | `roblox-vfx`, `roblox-game-score`, `roblox-trailer` |

## 수록 스킬

### Roblox 개발

- [roblox-analytics-liveops](skills/roblox-analytics-liveops/SKILL.md)
- [roblox-architecture](skills/roblox-architecture/SKILL.md)
- [roblox-audio](skills/roblox-audio/SKILL.md)
- [roblox-characters-animation](skills/roblox-characters-animation/SKILL.md)
- [roblox-code-review](skills/roblox-code-review/SKILL.md)
- [roblox-data-stores](skills/roblox-data-stores/SKILL.md)
- [roblox-game-systems](skills/roblox-game-systems/SKILL.md)
- [roblox-input](skills/roblox-input/SKILL.md)
- [roblox-luau](skills/roblox-luau/SKILL.md)
- [roblox-monetization](skills/roblox-monetization/SKILL.md)
- [roblox-networking](skills/roblox-networking/SKILL.md)
- [roblox-npc-ai](skills/roblox-npc-ai/SKILL.md)
- [roblox-open-cloud](skills/roblox-open-cloud/SKILL.md)
- [roblox-performance](skills/roblox-performance/SKILL.md)
- [roblox-physics](skills/roblox-physics/SKILL.md)
- [roblox-security](skills/roblox-security/SKILL.md)
- [roblox-studio-mcp](skills/roblox-studio-mcp/SKILL.md)
- [roblox-teleport-matchmaking](skills/roblox-teleport-matchmaking/SKILL.md)
- [roblox-testing](skills/roblox-testing/SKILL.md)
- [roblox-text-chat](skills/roblox-text-chat/SKILL.md)
- [roblox-tooling](skills/roblox-tooling/SKILL.md)
- [roblox-ui](skills/roblox-ui/SKILL.md)
- [roblox-world-building](skills/roblox-world-building/SKILL.md)
- [roblox-dev-skill](skills/roblox-dev-skill/SKILL.md)
- [roblox-game-pipeline](skills/roblox-game-pipeline/SKILL.md)
- [roblox-game-score](skills/roblox-game-score/SKILL.md)
- [roblox-trailer](skills/roblox-trailer/SKILL.md)
- [roblox-ui-maker](skills/roblox-ui-maker/SKILL.md)
- [roblox-vfx](skills/roblox-vfx/SKILL.md)
- [studify](skills/studify/SKILL.md)

### 게임 기획

- [game-designer](skills/game-designer/SKILL.md)
- [level-design](skills/level-design/SKILL.md)
- [game-feel](skills/game-feel/SKILL.md)
- [procedural-gen](skills/procedural-gen/SKILL.md)

### Blender

- [blender-asset-qa](skills/blender-asset-qa/SKILL.md)
- [blender-export-pipelines](skills/blender-export-pipelines/SKILL.md)
- [blender-stylized-npr](skills/blender-stylized-npr/SKILL.md)
- [blender-texture-baking](skills/blender-texture-baking/SKILL.md)

## 출처와 라이선스

각 링크는 이 묶음의 기반이 된 커밋을 가리킵니다. Apache-2.0 스킬의 [저작권 고지](licenses/awesome-gamedev-agent-skills/NOTICE)도 포함했습니다.

| 원본 저장소 | 수록 스킬 수 | 라이선스 |
| --- | ---: | --- |
| [EL4CTEO/roblox-skills](https://github.com/EL4CTEO/roblox-skills/tree/726361be30971bc58076b9fc0d3b71b089c1e54c) | 23 | [MIT](licenses/roblox-skills/LICENSE) |
| [edhahn/agent-skills](https://github.com/edhahn/agent-skills/tree/ffc6fc4bf1408bc3cac522916bb58e603f39ab45) | 1 | [MIT](licenses/agent-skills/LICENSE) |
| [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/523eb36dee00ab9c4c1d7a5eff1406e49ea5bc10) | 3 | [Apache-2.0](licenses/awesome-gamedev-agent-skills/LICENSE) |
| [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills/tree/9e2c3aa216bafc7561287b1dcd3a40a09e69f508) | 4 | [MIT](licenses/blender-skills/LICENSE) |
| [MSayib/roblox-dev-skill](https://github.com/MSayib/roblox-dev-skill/tree/b0e07a352a16d66967dea62d11c6d0d1fb563be4) | 1 | [MIT](skills/roblox-dev-skill/LICENSE) |
| [zriptic/roclicks-skills](https://github.com/zriptic/roclicks-skills/tree/a8b66c1bb9cad59cc7c188a0688e80a0637a9f55) | 6 | [MIT](skills/studify/LICENSE), [VFX의 Roqer MIT 고지](skills/roblox-vfx/LICENSE-ROQER-SKILLS.txt) |

### 설치본에 반영된 수정

- `game-designer` — 기획 초안의 외부 공유를 사용자가 지정한 경우로 제한했습니다.
- `blender-export-pipelines` — 에셋 이름으로 생성한 출력 경로가 지정 폴더 안에 있는지 검사합니다.
- `blender-texture-baking` — 생성하는 텍스처 파일의 이름과 출력 경로를 검사합니다.
- `blender-stylized-npr` — 스타일을 적용하거나 해제할 때 기존 장면 데이터와 이름이 충돌하는지 확인하고, 스크립트가 만든 데이터를 식별합니다.
- `roblox-dev-skill` — 원격 설치와 외부 패키지 실행, 스킬 자체 갱신 절차를 제거했습니다.
- `roblox-game-pipeline`, `roblox-game-score` — 연결된 도구에 맞춰 작업하고 사용자가 승인한 업로드만 진행합니다.
- `roblox-ui-maker` — HTML 시안과 Studio 네이티브 UI 템플릿을 사용합니다. 프로젝트 코드 실행과 자동 변환 도구를 제거했습니다.
- `roblox-vfx` — Studio 설치 폴더를 수정하는 미리보기 기능을 제거하고 편집 범위를 선택한 이펙트 내부로 제한했습니다.
- `roblox-trailer` — Windows의 Studio 창 캡처를 추가했습니다. 녹화 승인과 대상 선택이 필요하며, 편집에는 Python, Pillow, FFmpeg를 사용합니다.
