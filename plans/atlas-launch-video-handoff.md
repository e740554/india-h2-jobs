# Claude Code handoff: Atlas launch video

## 1. Mission

Create an inspection-ready, 60-second launch video for the India H2 Workforce Atlas. Use the shipped product, HyGOAT's current brand, and the story below. Deliver an editable video project, a 1920 x 1080 H.264 MP4 at 30 fps, a poster, captions, and a verification report. The film must explain the product without sound. Finish with files Mr.E can open locally; publication is a separate decision. This file is a brief, not evidence that a video exists.

Work from `D:\Work\india-h2-jobs`. Put editable source in `video/atlas-launch/`. Put rendered files in `output/video/atlas-launch-v1.5.0.1/`. Do not overwrite an existing deliverable; use a new revision directory if those paths contain work.

## 2. Read first

Read in this order. Current code and rendered output take priority over historical campaign examples.

1. `C:\Users\74055\.codex\AGENTS.md`, then `D:\Work\india-h2-jobs\AGENTS.md` and the repository instructions it references. Resolve stale policy conflicts through the global precedence rule.
2. `D:\Work\india-h2-jobs\docs\dev\lessons.md`, `README.md`, `DESIGN.md`, `VERSION`, and `CHANGELOG.md`.
3. `D:\Work\india-h2-jobs\web\index.html`, `web\_chunks\nav.html`, `web\field-guide.css`, `web\motion.css`, `web\motion.js`, and `web\briefing.js`.
4. `D:\Work\india-h2-jobs\web\methodology\index.html`, `DATASOURCES.md`, `LICENSE`, and `qa-evidence\field-guide\hygoat-integration.md`.
5. `C:\Users\74055\OneDrive - Ekavikalp Pvt Ltd\Ekavikalp101125\Vault\Ekavikalp\Ekavikalp-Vault\.claude\skills\brand-design\references\infographics\hygoat.md`.
6. Under that same Vault root: `HyGOAT\200-Product\design-system.md`, `HyGOAT\200-Product\UI_UX.md`, and `HyGOAT\200-Product\Brand\brand-brief.md`. Use the brand brief's visual rules, not its historical SCREEN prices or product claims.
7. Under that same Vault root: `.claude-design\pitch-decks\HyGOAT-Data-Deck-Drummi-2026.html` and `.claude-design\pitch-decks\HyGOAT-Pitch-Deck-2026.html`. Borrow composition and pacing where they fit the current calm palette.
8. `C:\Users\74055\.agents\skills\emil-design-eng\SKILL.md`, `agent-leverage\SKILL.md`, `remotion-docs\SKILL.md`, and `remotion-render\SKILL.md` under the same skills directory. Follow the current global model roster when a skill lists older models.

The Atlas already embeds Mukta and JetBrains Mono in `web/fonts.css`. It includes an approved full-color asset at `web/hygoat-logo.svg`. Keep its font licenses with reused font assets.

## 3. Hard scope constraints

- Own only the new video source directory and the new render directory. Do not modify Atlas code, data, scores, model assumptions, release metadata, or generated `docs/` files.
- Do not change the website, DNS, redirects, or hosting. The Atlas remains an MIT-licensed public project at `https://github.com/e740554/india-h2-jobs`.
- Use real product captures. Do not invent screens, cursor results, testimonials, customers, or worker counts. Keep each captured figure paired with its actual scenario and units.
- Occupation scores are AI-generated ratings, not hiring counts or certified skills. Demand is modeled. Supply is allocated from PLFS 2023-24 subdivisions, not a survey count for each occupation. A supply gap is not a vacancy count.
- Treat the Atlas as a workforce research tool. Do not import SCREEN certification, RFNBO, GHCI, pricing, or compliance verdict claims into this film.
- Use `https://e740554.github.io/india-h2-jobs/` as the CTA unless a fresh browser check proves the Atlas itself is available on the custom domain. Do not advertise `hygoat.in/workforce-atlas/` merely because it redirects somewhere.
- Keep every styled HyGOAT wordmark together: `Hy` in `#00994C`, `GOAT` in `#FF8A00`, equal size and weight, Mukta 700. Do not fade, recolor, distort, or redraw the logo.
- Use paper `#FAFAF8`, white surfaces, ink `#1B1B18`, and secondary ink `#46453F`. Use green and orange with restraint. No neon, dark dashboard styling, blueprint grids, or decorative status colors.
- Use Mukta for titles and reading text. Use JetBrains Mono for short numeric metadata. Keep data colors and their meanings unchanged in captures. Do not use orange for small reading text on paper.
- Do not add stock factories, fabricated operators, generated charts, unlicensed music, cloned voices, or paid assets. Default to a silent, caption-led film. An optional audio track requires a documented license and no new purchase.
- Do not delete, revert, stage, or commit unrelated work. No binaries or temporary captures enter Git by default.

## 4. Execution steps

1. Inventory Git status and the target directories. Record the exact Atlas commit, version, capture URL, viewport, and date in the video project's `README.md`. Inspect existing tooling before installing anything. No Atlas video project existed during the source pass; Node was available, while FFmpeg execution was not yet verified.
2. Use a deterministic composition project, preferably Remotion. Read current official documentation and licensing before selecting versions. Pin dependencies and keep the lockfile. The project must expose `npm.cmd run typecheck` and `npm.cmd run validate` scripts. The latter must check composition duration, dimensions, frame rate, required local assets, and caption time bounds.
3. Write `storyboard.md`, `script.md`, and `capture-manifest.json` before rendering. The manifest must map every product image, figure, and claim to its source capture and UI state. Keep the following sequence and message; refine spacing, timing, and composition within it.

| Time | Picture and action | Reading text |
| --- | --- | --- |
| 0-5 s | Paper canvas. A restrained green rule leads into the real occupation map. Keep the full-color wordmark stationary. | Hydrogen runs on people. |
| 5-15 s | Show Explore Roles. Search for a role, switch List to Map, and reveal a full occupation tooltip. Make the score large enough to read. | Find the roles behind hydrogen. |
| 15-24 s | Select a role with a real reskilling pathway. Crop into its details without hiding the role title or score label. | See the skills and paths forward. |
| 24-35 s | Open Model Demand. Show the selected target, year, and scenario before changing one input. Hold the resulting worker estimate steady. | Test a workforce scenario. / Modeled demand, not observed hiring. |
| 35-43 s | Open Compare Supply for a covered role. Keep supply, demand, and gap labels visible together. | Compare demand with estimated supply. / Supply uses allocated PLFS data. |
| 43-52 s | Open the branded briefing preview. Show its title, context, a readable table, and a clean page transition. Do not imply a download succeeded without checking the saved file. | Take the assumptions into the discussion. |
| 52-60 s | Return to a calm end card with the full-color wordmark, Atlas name, direct working URL, and project source URL. Hold all text steady. | Explore the India H2 Workforce Atlas. / Open-source code. MIT license. / An indicative research tool. |

4. Capture the real application at a readable desktop viewport. Use the available browser tooling and verify each action through rendered state. Record a path only if the selected role actually has that path. Never composite values from different scenarios into one apparent screen. If a release defect prevents a truthful shot, record the exact blocker and choose another truthful shot within the same story.
5. Build the motion around hierarchy and continuity. Use the Emil design engineering framework. Cut or gently translate between related product regions; do not animate every text line. Use ease-out `cubic-bezier(0.23, 1, 0.32, 1)` for entrances and ease-in-out `cubic-bezier(0.77, 0, 0.175, 1)` for camera movement. Keep values still while viewers read. Animate containers, not the wordmark's opacity or colors. Avoid bouncing charts, counting through invented intermediate values, rapid flashes, and gratuitous 3D movement.
6. Use a 1920 x 1080, 30 fps, 1,800-frame composition named `AtlasLaunch`, with entry `src/index.ts`. Keep essential text inside a 96-pixel safe margin. Use titles of at least 64 pixels and captions of at least 32 pixels. Magnify product regions when needed; do not shrink a full dashboard into unreadable footage. Hold each short statement for at least three seconds. Provide matching `.srt` and `.vtt` captions and a plain-text transcript.
7. Render the MP4 and a poster. Deliver a text-safe contact sheet from the final encoded file, plus inspection frames at every scene boundary and text-heavy hold. Watch the complete encoded MP4, not just a browser preview. Verify wordmarks, scores, units, line breaks, and the CTA in the actual frames.
8. Use bounded parallel tasks only when useful: capture inventory, caption timing, and final artifact review can be independent. Declare owned paths and keep one writer per path. Check delegated progress through changed files, log lines, or commits. If a delegation produces no verifiable progress, execute it locally and record `FALLBACK: <delegation> - <symptom>`. Inspect returned artifacts before accepting completion.

## 5. Verification

Run from `D:\Work\india-h2-jobs` before work, and record the baseline:

```powershell
git status --porcelain=v1 --untracked-files=all
git rev-parse HEAD
Get-Content VERSION
node --version
ffmpeg -version
ffprobe -version
python -m http.server 8084 --bind 127.0.0.1 --directory docs
```

Use `http://127.0.0.1:8084/` for the capture session. Verify navigation destinations when serving a production build at the local root. Run the server in a separate session. Do not rebuild the committed website for video work.

After the project exists, run these commands from `video/atlas-launch/`:

Command references: [Remotion render](https://www.remotion.dev/docs/cli/render) and [Remotion still](https://www.remotion.dev/docs/cli/still). Recheck them against the pinned version before rendering.

```powershell
npm.cmd ci
npm.cmd run typecheck
npm.cmd run validate
npx.cmd remotion render src/index.ts AtlasLaunch ../../output/video/atlas-launch-v1.5.0.1/atlas-launch-1080p.mp4 --codec h264 --pixel-format yuv420p --overwrite=false
npx.cmd remotion still src/index.ts AtlasLaunch ../../output/video/atlas-launch-v1.5.0.1/poster.png --frame 1590
ffprobe -v error -show_entries format=duration:stream=codec_type,codec_name,width,height,r_frame_rate -of json ../../output/video/atlas-launch-v1.5.0.1/atlas-launch-1080p.mp4
ffmpeg -v error -i ../../output/video/atlas-launch-v1.5.0.1/atlas-launch-1080p.mp4 -f null NUL
ffmpeg -i ../../output/video/atlas-launch-v1.5.0.1/atlas-launch-1080p.mp4 -vf "fps=1/5,scale=480:-1,tile=4x3" -frames:v 1 ../../output/video/atlas-launch-v1.5.0.1/contact-sheet.png
```

Passing means: type and asset checks succeed; output is 1920 x 1080, 30 fps, H.264, and 60 seconds; decode reports no errors; caption times stay within the film. Captions match the script. Every claim matches a visible capture. Read all text at ordinary playback size. Check the full-color wordmark in every scene. Verify the final URLs through the browser before export.

Create `verification.md` with exact command results, screenshots, provenance, and any limitation. Keep `git diff --stat` and the final status beside the baseline so unrelated changes remain identifiable. Do not claim screen-reader or hearing-access certification from these checks.

## 6. Stop boundaries

Prepare and validate local deliverables without another approval round. Stop before publishing, uploading, sending, deploying, pushing, deleting existing files, changing licenses, buying assets, or using a paid API. Use Claude Code's existing subscription; do not request an API key as a substitute. If required execution permission or tooling remains unavailable, preserve the source and report the exact blocked render step. Do not call the video finished without inspecting the encoded file.

## 7. Final report format

Lead with `SHIP` or `NO-SHIP` for the local video artifact. Then report, in order:

1. Changed: source files, rendered files, and any commits actually made.
2. Skipped: optional work and its reason.
3. Blocked: exact missing permission, tool, asset, or failed step; write `None` if clear.
4. Verification results: dimensions, frame rate, duration, decode result, caption checks, brand checks, provenance, and URL checks.
5. Where to inspect: clickable absolute paths to the MP4, poster, storyboard, source README, captions, and verification report. Embed the poster. Publication remains pending Mr.E's decision.
