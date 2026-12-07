# ROBLOX RPG SKILL

Roblox Studio MCP로 RPG를 만드는 데 쓰는 Codex 스킬 31개를 모았습니다. Roblox 개발 23개, 게임 기획 4개, Blender 제작·검수 4개로 구성됩니다.

## 설치와 사용

저장소를 내려받아 `skills/` 안에서 필요한 스킬 폴더를 골라 Codex 개인 스킬 디렉터리(`~/.codex/skills/`)에 복사하세요. 예를 들어 `~/.codex/skills/roblox-npc-ai/SKILL.md`가 있으면 폴더 구조가 맞습니다. 같은 이름의 스킬을 이미 사용 중이라면 기존 버전과 비교한 뒤 교체하세요. 새 Codex 세션에서 스킬 이름을 지정해 사용할 수 있습니다.

Studio에서 작업하려면 Roblox Studio MCP를 연결하고 플레이스를 연 뒤, “roblox-studio-mcp와 roblox-npc-ai로 마을 NPC가 플레이어를 따라오게 해 줘”처럼 요청하세요. Blender 스킬의 Python 스크립트는 Blender 환경에서 사용합니다.

| 작업 | 함께 쓰는 스킬 예시 |
| --- | --- |
| 던전 구조와 플레이 흐름 기획 | `game-designer`, `level-design`, `procedural-gen` |
| RPG 진행도와 보상 저장 | `roblox-game-systems`, `roblox-data-stores`, `roblox-security` |
| NPC 전투와 피격 반응 | `roblox-npc-ai`, `roblox-characters-animation`, `game-feel` |
| 장비 모델 검수와 내보내기 | `blender-asset-qa`, `blender-texture-baking`, `blender-export-pipelines` |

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

### 설치본에 반영된 수정

- `game-designer` — 기획 초안의 외부 공유를 사용자가 지정한 경우로 제한했습니다.
- `blender-export-pipelines` — 에셋 이름으로 생성한 출력 경로가 지정 폴더 안에 있는지 검사합니다.
- `blender-texture-baking` — 생성하는 텍스처 파일의 이름과 출력 경로를 검사합니다.
- `blender-stylized-npr` — 스타일을 적용하거나 해제할 때 기존 장면 데이터와 이름이 충돌하는지 확인하고, 스크립트가 만든 데이터를 식별합니다.
