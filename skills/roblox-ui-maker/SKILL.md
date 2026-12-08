---
name: roblox-ui-maker
description: Design original Roblox HUDs, menus and interfaces, prototype them in HTML and CSS where helpful, and build native Roblox ScreenGui interfaces through Studio MCP.
---

# Roblox UI maker

1. Identify the interface states, input devices, safe area and intended visual style. Treat references as design direction for an original interface. Use the user's licensed texture and icon assets where applicable.
2. For a visual prototype, use the bundled CSS as a starting point in a new project-local folder. Build a lightweight HTML preview, including empty, disabled and selected states where relevant. Review it with the user before translating the layout.
3. Translate visual hierarchy into native ScreenGui, layout constraints, text and responsive sizing. Read [Patterns](PATTERNS.md) for native UI components. Choose the relevant bundled Luau modules and review what they do before adapting them.
4. Use the connected Roblox Studio MCP for project inspection and edits. Identify the place and read existing scripts before changing a component. Add native UI under the intended container and update a named component in place only when that edit is in scope. Preview images locally before any approved asset upload.
5. Compare the finished UI to the approved layout on desktop, touch and gamepad as applicable. Check focus, text fit, safe margins, contrast and loading states.

## Provenance

Based on RoClicks commit a8b66c1bb9cad59cc7c188a0688e80a0637a9f55. This edition uses an HTML prototype and native Studio implementation. It includes styles and Luau templates. See LICENSE.
