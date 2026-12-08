# Launch (phase 9) and live ops (phase 10)

Nothing here goes public without the developer's explicit yes.

## Thumbnails and icon
- **Best results: Google Flow** with your reference thumbnails, in a browser
  signed in to a Google account with a Pro plan. Driving it from an agent:
  - upload the `ref_*` images by intercepting the file input;
  - attach them all with shift-click in the + picker;
  - set 16:9 and Nano Banana Pro;
  - ask for "10 SEPARATE thumbnails, one per idea";
  - send with the arrow button, since Return only adds a newline;
  - collect the 1376x768 results.
- **Fallback: Meshy `text_to_image`** at 16:9. Put the style in the prompt and
  name invented buildings ("not a real building"). Costs 9 credits each.
- **Write 10 distinct ideas first** (`PB/thumbnails/*` if you keep a
  playbook): one focal action, a big readable title, the game's colour
  identity. Show them, let the developer pick 3-5, then iterate.
- **The icon** is a 512x512 crop of the strongest thumbnail idea, readable at 50 px.

## Store setup
- **Name, description, genre, max players, and devices** (phone, tablet,
  console as they apply).
- Draft the products, descriptions, prices and associated images for review.

## Publishing

Use Studio's publishing workflow after approval of the place, owner and visibility. Confirm prices before making store changes.

## Analytics

Use Roblox AnalyticsService to measure milestones when the project calls for it.

## Live ops (after launch)
- **Read the funnel daily for the first week.** The biggest drop-off is the
  next fix.
- **Plan updates with a design-advice skill**: what to ship
  next, and what goes in the thumbnail and update log.
- **Record** what changed and the effect it had in `GAME.md` (and generic
  lessons in `PB`).
