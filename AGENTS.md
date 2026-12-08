# Codex에서 이 저장소 설치하기

사용자가 이 저장소의 URL과 함께 설치를 요청하면 기본 대상은 `skills/`의 38개 스킬 전체입니다. 특정 스킬을 지정했다면 지정한 범위를 따릅니다. 설치에는 사용자의 Codex 스킬 디렉터리를 사용합니다.

1. Node.js 18 이상과 npm이 있으면 아래 명령을 실행합니다. Windows PowerShell에서는 `npx.cmd`를 사용할 수 있습니다.

   ```sh
   npx --yes https://github.com/ASKAUTU/ROBLOX-RPG-SKILL/releases/download/v1.1.0/roblox-rpg-skills-1.1.0.tgz
   ```

2. Node.js를 사용할 수 없는 환경에서는 공개 저장소의 `v1.1.0` 태그를 임시 폴더에 받아 같은 스킬을 설치할 수 있습니다. `skills/*/SKILL.md`를 기준으로 38개 폴더를 찾고, 기존 대상 경로는 보존하면서 새 폴더만 복사합니다. 설치 위치는 `$CODEX_HOME/skills`이며, `CODEX_HOME`이 없으면 `~/.codex/skills`입니다. 스킬 폴더에 LICENSE가 있으면 함께 복사합니다. 폴더에 LICENSE가 없는 스킬은 `install.cjs`의 매핑에 따라 `licenses/`의 원본 LICENSE와 해당하는 NOTICE를 함께 넣습니다.

3. 릴리스에 수록된 38개 이름을 기준으로 설치 위치에 각 `<스킬 이름>/SKILL.md`가 있는지 확인합니다. 기존 경로에 파일이 빠져 있다면 해당 이름을 알려줍니다. 새로 설치한 개수와 기존 스킬 수를 보고하고 새 Codex 세션에서 사용할 수 있다고 안내합니다.
