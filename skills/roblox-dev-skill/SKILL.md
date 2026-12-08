---
name: roblox-dev-skill
description: >
  Verified, current Roblox and Luau knowledge for writing, reviewing, debugging and testing Roblox
  experiences. Use for ANY Roblox, Luau or Roblox Studio task, even a quick snippet: scripts,
  RemoteEvents, DataStores/ProfileStore, ProcessReceipt, UI, Input Action System, Parallel Luau,
  performance, security, deprecated APIs, Rojo, and Studio's 41 MCP tools & 18 rbx-* skills
  (list_roblox_skills, get_roblox_skill, rbx-ugc-validation, execute_luau, multi_edit, script_read,
  open_cloud_invoke, list_plugin_actions, open_plugin, generate_mesh, generate_procedural_model,
  generate_animation, store_image, start_stop_play, screen_capture, video_capture, save_place).
  Holds facts general knowledge gets wrong (Script capability gates, unenabled features, Studio
  betas, engine 0.749 / Luau 0.749) and Studio-tested workflows; consult before answering from
  memory. Not for non-Roblox Lua (Redis, OpenResty, WoW, LOVE) or other engines.
---

# Roblox Game Development Skill

Expert development companion for building Roblox experiences with Luau. Grounded in
official Roblox documentation (https://create.roblox.com/docs), the Luau language spec
(https://luau.org), and the Roblox Lua Style Guide (https://roblox.github.io/lua-style-guide/).

> **Engine**: Roblox Studio **0.749.0.7491426** with **Luau 0.749** — dump downloaded, re-split,
> and diffed against 0.748 on **2026-12-06**, with every developer-visible change run in Studio
> 0.749. 968 classes / 667 enums; locally, 273 class files named `*Service` (354 classes carry the
> `Service` tag) and 48 deprecated classes (585 deprecated members). Official docs checked through
> 2026-12-06. Newly usable in 0.749: `if local` / `if const` & `while local` graduated across all
> 6 apps (Studio + PC/Mac/Android/iOS Clients); `AnimationPlayer` unlocked (14/15 members `None`,
> `SetParameter` still unavailable); `ParticleEmitter` Detail/Warp/AlphaErosion;
> `TextChatCommand.MatchMode` / `DeliverMessage`; `HapticEffect:GetWaveformKeys()` on `Custom`;
> `video_capture` in Play `Client`; `AvatarCreationService:ValidateUGCAccessoryAsync` in Edit.
>
> Version baseline for this local edition: 0.749. Check the current Roblox Creator Hub and Luau documentation for version-sensitive work.

---

## MCP Detection

For a requested Studio task, identify the target through the connected Studio MCP and check its mode. Use only the tools exposed by the current session. For a concept or code question, consult the bundled guides directly.

1. For Studio inspection or editing, select the requested place and confirm the current data model.
2. Consult the relevant built-in Roblox guide when the connected Studio exposes it.
3. **Safety first**: Before the first mutation of any session, read `references/agent-safety.md`.
   There is no dry-run and no reliable undo; confirm which place you are targeting first.

### Official Roblox MCP (`Roblox_Studio` server)

`create.roblox.com/docs/studio/mcp` lists **30 tools**. Studio **0.749.0.7491426** exposes **41**
(those plus `open_cloud_invoke`, `list_plugin_actions`, `open_plugin`, and undocumented/newer
generation, skill, save, capture, and feedback tools; full count history in
`references/mcp-integration.md`). Detect what your host exposes rather than trusting this table.

| Tool | Purpose |
|------|---------|
| `list_roblox_studios` | Enumerate connected Studio instances (name, `studio_id`, place ID) |
| `get_studio_state` | Play state **and which `datamodel_type` values are currently available** |
| `list_roblox_skills` / `get_roblox_skill` | List & load Roblox's 18 first-party `rbx-*` guides (incl. `rbx-ugc-validation`; older hosts: `list_skills` / `skill`) |
| `create_skill` / `edit_skill` | Publish/edit a user skill (persistent on Roblox account; ask first) |
| `execute_luau` | Run Luau in Studio at plugin privilege (`Edit`/`Client`/`Server`) — **returns result or error**; HTTP & DataStores go through MCP Permissions |
| `open_cloud_invoke` | Call Open Cloud without an API key, gated by MCP Permissions; uploads create permanent assets (ask first) |
| `list_plugin_actions` / `open_plugin` | Enumerate Studio plugin actions or toggle a **built-in** Studio plugin window (cloud/local plugins still use `PluginGuiService` via `execute_luau`) |
| `multi_edit` | Exact-match sequential edits to **ONE** script (`Edit` datamodel only; creates if missing) |
| `script_read` | Read script source (`LINE→CONTENT`), whole or by line range |
| `script_search` / `script_grep` | Find scripts by name (fuzzy, ≤10) or content (≤50 matches; confirm line numbers with `script_read`) |
| `search_game_tree` / `inspect_instance` | Explore DataModel (`datamodel_type` required) or inspect one instance's properties/attributes |
| `subagent` | Launch a Studio-side subagent (`explore`, `screen_capture`, `unit_test` — check schema) |
| `start_stop_play` | Start or stop playtesting |
| `save_place` | Save open place (Ctrl+S equivalent; creates Roblox version or writes local file; **never publishes**; don't call every edit) |
| `get_console_output` | Read Output/console logs (history capped at 512 lines; store test telemetry in attributes too) |
| `screen_capture` | Capture viewport (`capture_id` required; `camera_position` + `look_at_position` as `[x,y,z]` arrays together) |
| `video_capture` | Record playtest video (`Client` only; working in 0.749.0.7491426 — pair with `screen_capture` for targeted frames) |
| `character_navigation` | Move character to a position or instance path (`Client` only; requires walkable navmesh) |
| `user_mouse_input` / `user_keyboard_input` | Simulate ordered mouse/keyboard actions (`Client` only) |
| `search_asset` / `insert_asset` | Search Creator Store + Inventory; insert by asset ID |
| `store_image` / `upload_image` | `store_image`: local png/jpg ≤5 MB → `IMAGEID_` URI. `upload_image`: HTTP(S) URLs → asset IDs |
| `generate_mesh` / `generate_procedural_model` | Generate textured 3D mesh or attribute-driven `ProceduralModel` (accepts `attachedImageUri`, default `async: true`) |
| `generate_material` | Generate a `MaterialVariant`; returns `BaseMaterial` + `Name` |
| `generate_texture` | Re-texture an existing MeshPart/Model — **replaces source in place** (duplicate first) |
| `segment_mesh` | Split a **single `MeshPart`** into ≤5 named parts (errors `SegmentRequiresSingleMeshPart` on multi-part Models) |
| `generate_scene` | Generate models/parts in an optional bounding box; **runs the generated script in the DataModel** |
| `generate_avatar` / `auto_setup_avatar` | Generate & upload persistent rigged R15 avatar, or rig static Model (3–5 min) |
| `generate_animation` | Generate R15+ animation from `textPrompt` (1–30s) or upscale R6 `inputAssetId` |
| `wait_job_finished` | Await `jobId` from `async: true`; **45 s** per-call cap for external MCP clients (loop while `status == "Running"`) |
| `http_get` | Fetch Roblox docs **from allowlist** (`.md` or `llms.txt` only) |
| `submit_feedback` | Send ≤4000-byte feedback on Studio/MCP tools (never include source code, PII, or credentials; ask before sending) |

> **Core MCP constraints**: `execute_luau` accepts `Edit`/`Client`/`Server`, whereas `multi_edit`
> accepts **`Edit` only** (stop playtest first) and `script_read` first so `old_string` matches
> verbatim. Confirm `script_grep` lines with `script_read`. There is **no `run_as_job` tool** —
> async is a per-tool `async: true` arg returning a `jobId`.

If MCP tools are NOT available, provide copy-paste-ready Luau scripts with clear container paths.

---

## Routing Table

Match user intent to the appropriate flat reference file (**20 focused guides** for progressive
disclosure — load only what the task needs) **and** built-in Studio `rbx-*` skill. Read the
reference BEFORE generating code.

| User Intent | Reference File |
|---|---|
| **Doing tasks (gameplay/data/input/3D)**: server-authoritative feature, developer product, save migration, IAS toggle, concept-image→3D + physics playtest (#1, #6, #7, #8, #9) | `references/worked-examples.md` |
| **Doing tasks (ops/debug/migrate/refusal)**: MCP debug, deprecation migration, API lookup, unsafe-request refusal, `rbx-*` skill routing (#2, #3, #4, #5, #10) | `references/worked-examples-ops.md` |
| Luau syntax, types, `if local`/`while local` GA, `@noinline` (Studio-only), `coroutine.finally` | `references/luau-fundamentals.md` |
| Project layout, services/controllers, Rojo, Script Sync, `ConfigService` | `references/project-structure.md` |
| Input Action System (`InputContext`, `InputAction`, `InputBinding`, `CFrame`, IMU `KeyCode`s, rebinding) | `references/input-action-system.md` |
| Save/load player data, DataStoreService, ProfileStore, MemoryStoreService | `references/datastore-persistence.md` |
| Client-server networking, RemoteEvents/Functions, UnreliableRemoteEvent, TextChatService (`MatchMode`/`DeliverMessage`), teleports, queues | `references/networking.md` |
| Server authority, remote validation, rate limiting, anti-exploit | `references/security-hardening.md` |
| `BanAsync`, `ModerationResultLabel`, `DeviceTrustLevel`/`IntegrityService`, Scoped UserIds, Script Capabilities & Sandboxing *(read only for moderation/trust/sandboxing)* | `references/moderation-and-sandboxing.md` |
| Agent→Studio safety, destructive MCP ops, `save_place` / `submit_feedback`, prompt injection *(required before first MCP mutation)* | `references/agent-safety.md` |
| Memory, rendering, streaming, RunService pipeline, thick casts (`RaycastParams.Margin`), Collections | `references/performance-optimization.md` |
| Parallel Luau & Actors, MicroProfiler/LibMP, `HeapProfilerService`, `SceneAnalysisService` *(read only for multithreading/profiling)* | `references/parallel-luau-and-profiling.md` |
| Studio MCP setup, 41 tools (`list_plugin_actions`, `open_plugin`, `video_capture`), generative 3D/animation & playtest workflows, corrections log | `references/mcp-integration.md` |
| 18 built-in `rbx-*` skills (`rbx-ugc-validation`) routing & stale-step matrix, `open_cloud_invoke`, MCP Permissions *(pair with `agent-safety.md` for uploads)* | `references/mcp-skills-and-open-cloud.md` |
| GUI layout, StyleSheets, UIShadow, `Color3` contrast, `StarterGui.InteractionMode`, `ParticleEmitter` / `ParticleEmitter2D` | `references/ui-systems.md` |
| Deprecated APIs, modern replacements, & recent Engine `0.747–0.749` changes | `references/legacy-migration.md` |
| Archived `0.723–0.746` per-release API dump history *(read only when checking older 0.723–0.746 changes)* | `references/engine-release-history.md` |
| Game passes, developer products (`ProcessReceipt`/`BindReceiptHandler`), subscriptions, transfers | `references/monetization.md` |
| `.rbxl`/`.rbxm`, ZSTD/LZ4, MeshContent, importing, UGC validation pointer | `references/file-formats-and-assets.md` |
| Plugins, `Script.Source` limits, engine/HttpService limits | `references/studio-plugins-and-limits.md` |

### Built-in `rbx-*` Skill Routing (when Studio MCP is connected)

Studio's 18 `rbx-*` skills (`list_roblox_skills` / `get_roblox_skill`) own **Studio MCP execution
recipes**; this repo's `references/` own **`--!strict` Luau, security, architecture, and engine
truth** (and catch stale `rbx-*` steps). Load both when a task spans both:

| Task Domain | Call `get_roblox_skill(...)` | Pair with `roblox-dev-skill` Reference |
|---|---|---|
| Breakpoints / runtime thread inspection | `rbx-debug` | `mcp-integration.md` + `mcp-skills-and-open-cloud.md` |
| MicroProfiler, Luau heap, SceneAnalysis | `rbx-perf-profiling`, `rbx-luau-heap-profiling`, `rbx-scene-analysis` | `parallel-luau-and-profiling.md` + `mcp-skills-and-open-cloud.md` |
| Network lag / Device UI sim / Streaming | `rbx-network-simulator`, `rbx-device-simulator-lua`, `rbx-convert-to-streaming` | `performance-optimization.md` + `mcp-skills-and-open-cloud.md` |
| Input Action System / `ConfigService` | `rbx-input-action-system`, `rbx-configs-experimentation` | `input-action-system.md`, `project-structure.md` |
| `ProcessReceipt` audit / Analytics / Unit tests | `rbx-process-receipt-misuse`, `rbx-instrument-analytics`, `rbx-unit-test` | `monetization.md` (`BindReceiptHandler`), `luau-fundamentals.md` |
| Open Cloud / Permissions / FBX-glTF / UGC | `rbx-permissions`, `rbx-open-cloud-usage`, `rbx-import-asset`, `rbx-ugc-validation` | `mcp-skills-and-open-cloud.md` + `agent-safety.md` + `file-formats-and-assets.md` |
| Docs search / Custom Studio skill | `rbx-docs-search`, `rbx-create-skill` | `mcp-skills-and-open-cloud.md` + `mcp-integration.md` |

**Start with `worked-examples.md` or `worked-examples-ops.md` when the task is a *doing* task.**
Where an example and a reference file disagree, the reference file wins.

---

## API documentation

Consult the relevant bundled guide first. For current API status, read the official Roblox Creator Hub at https://create.roblox.com/docs/ or the language reference at https://luau.org/. Use public API names as lookup terms. Keep project data local. For externally visible operations such as uploads or feedback, obtain explicit user authorization for the destination and content.

## Core Coding Standards

These rules apply to ALL generated Roblox/Luau code. They are non-negotiable.

### 1. Type Safety
- Use `--!strict` at the top of every new script
- Annotate function parameters and return types
- Define custom types with `type` keyword for complex data structures

### 2. Naming Conventions (Official Roblox Style)
- **PascalCase**: Classes, ModuleScripts, Constructors, Services — `CombatService`, `PlayerData`
- **camelCase**: Variables, functions, parameters — `playerHealth`, `calculateDamage()`
- **UPPER_SNAKE_CASE**: Constants — `MAX_HEALTH`, `DEFAULT_SPEED`
- Spell out words fully — avoid abbreviations
- Don't fully capitalize acronyms: `JsonTable` not `JSONTable`

### 3. Modern API Usage
- Use `task.spawn()`, `task.delay()`, `task.wait()` — NOT legacy `spawn()`, `delay()`, `wait()`
- Use `task.cancel()` to clean up deferred tasks
- Always disconnect event connections in cleanup: `connection:Disconnect()`
- Wrap fallible operations in `pcall()` or `xpcall()`

### 4. Architecture Rules
- **Server authority**: All game state mutations happen on the server
- **ModuleScripts** for shared logic — avoid monolithic scripts
- **Service/Controller pattern**: Services (server), Controllers (client)
- Scripts go in the correct container:
  - Server logic → `ServerScriptService`
  - Client logic → `StarterPlayerScripts` or `StarterCharacterScripts`
  - Shared modules → `ReplicatedStorage`
  - Server-only data → `ServerStorage`
  - UI → `StarterGui`

### 5. Error Handling
<!-- skilltest: prelude datastore; expect call-succeeded -->
```lua
local success, result = pcall(function()
    return DataStoreService:GetDataStore("PlayerData"):GetAsync(key)
end)
if not success then
    warn("[DataService] Failed to load data:", result)
    -- Abort this load and retry later. Do not save default data over an unread record.
end
```

### 6. Security (Always Apply)
- NEVER trust client-sent data — validate types, ranges, and permissions on server
- Keep sensitive logic in `ServerScriptService` (not visible to clients)
- Validate RemoteEvent arguments: check `typeof()`, ranges, and player state
- Rate-limit RemoteEvent calls from clients
- Never expose admin commands or server keys to ReplicatedStorage

---

## Script Template

When creating new scripts, use this template as a starting point:

```lua
--!strict
-- [ScriptName]
-- [Brief description of what this script does]
-- Container: [ServerScriptService/StarterPlayerScripts/ReplicatedStorage]

----- Services -----
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

----- Dependencies -----
-- local SomeModule = require(ReplicatedStorage.Modules.SomeModule)

----- Constants -----
local MAX_VALUE = 100

----- Types -----
type PlayerData = {
    coins: number,
    level: number,
    inventory: { string },
}

----- Variables -----
local activeConnections: { [Player]: { RBXScriptConnection } } = {}

----- Private Functions -----
local function cleanup(player: Player)
    local connections = activeConnections[player]
    if connections then
        for _, conn in connections do
            conn:Disconnect()
        end
        activeConnections[player] = nil
    end
end

----- Public / Event Handlers -----
local function onPlayerAdded(player: Player)
    activeConnections[player] = {}
    -- Setup logic here
end

----- Initialization -----
Players.PlayerAdded:Connect(onPlayerAdded)
Players.PlayerRemoving:Connect(cleanup)

-- Handle players already in game (Studio hot-reload)
for _, player in Players:GetPlayers() do
    task.spawn(onPlayerAdded, player)
end
```

---

## Response Guidelines

1. **Ask before building**: If the request is vague, ask clarifying questions about genre, scale, and target audience
2. **Read before writing**: If MCP is available, read existing scripts and game tree before modifying
3. **Small slices**: Generate 50-100 lines at a time for complex systems — easier to debug
4. **Explain the why**: Comment non-obvious code and explain architectural decisions
5. **Test path**: Suggest how to test the code (playtest steps, console checks)
6. **Migration-aware**: When touching existing code, check for legacy patterns and suggest migration if appropriate — but never force it. Incremental migration is acceptable.

---

## Common Workflows

### New Feature
1. Run MCP Pre-Flight (`list_roblox_studios`, `get_studio_state`, `list_roblox_skills` / `get_roblox_skill` if domain matches — e.g. `rbx-configs-experimentation`, `rbx-input-action-system`, `rbx-instrument-analytics`)
2. Read existing project structure (`search_game_tree`) and matching `references/*.md`
3. Create `--!strict` ModuleScript(s) in the appropriate container (`multi_edit`)
4. Wire up validated server/client communication if needed
5. Test via playtest (`start_stop_play` + `get_console_output` + `execute_luau` assertions)

### Debug Issue
1. Check `list_roblox_skills` / `get_roblox_skill("rbx-debug")` when breakpoints or thread inspection are needed
2. Read console output (`get_console_output`) and the offending script (`script_read` — confirm `script_grep` line numbers first)
3. Inspect live state (`execute_luau` on `Server`/`Client`), then **stop playtest** (`start_stop_play`) before editing
4. Apply minimal exact-match fix (`multi_edit` in `Edit` datamodel) and verify via playtest (`0` errors, `0` new warnings)

### Concept-Image / 3D Generation & Automated Playtest
1. Local concept image → `store_image` (≤5 MB png/jpg → `IMAGEID_`) → `generate_procedural_model` / `generate_mesh` / `generate_material` / `generate_animation` (`async: true` → loop `wait_job_finished` while `status == "Running"`, 45s per-call cap). Duplicate before `generate_texture`; pass a single `MeshPart` to `segment_mesh`.
2. Add `--!strict` physics/gameplay scripts (`multi_edit`), then `start_stop_play` → `character_navigation` / `user_keyboard_input` / `user_mouse_input` → `execute_luau` (`Server`/`Client` attribute assertions) → `screen_capture` / `video_capture` (working in Play `Client` on 0.749) → stop playtest → `save_place` only when asked.

### Code Review
1. Read scripts in the project (`script_grep` + `script_read`)
2. Check against Core Coding Standards above and `references/security-hardening.md`
3. Flag security issues (client trust, exposed data) and performance issues (hot loops, part count)
4. Suggest improvements with before/after examples

## Provenance

Local documentation edition of [MSayib/roblox-dev-skill](https://github.com/MSayib/roblox-dev-skill/blob/b0e07a352a16d66967dea62d11c6d0d1fb563be4/SKILL.md), based on version 2.24.0. This copy uses the connected Studio MCP and the bundled guides. Runtime documentation lookup uses official sources.
