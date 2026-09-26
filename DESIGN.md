# Workforce Field Guide design contract

This contract describes the implemented India H2 Workforce Atlas. CSS, HTML, and runtime code remain the source for implementation details. Keep this document aligned with `web/style.css`, `web/field-guide.css`, `web/motion.css`, `web/briefing.css`, `web/index.html`, and `web/main.js.template`.

## Identity and type

Use one unbroken `HyGOAT` wordmark in Mukta 700. Colour `Hy` `#00994C` and `GOAT` `#FF8A00`. Keep both parts on the same baseline, with equal size and weight. Use no alternate logo. Navigation uses paper, ink, and a thin border. The report repeats the wordmark in its masthead and page footer.

| Role | Value | Use |
| --- | --- | --- |
| HyGOAT green | `#00994C` | Wordmark, rules, brand accents, quantitative bars |
| Dark green | `#007A3D` | Active controls and focus |
| HyGOAT orange | `#FF8A00` | Wordmark and restrained accents |
| Paper | `#FAFAF8` | Page and report preview background |
| Surface | `#FFFFFF` | Explorer and panels |
| Ink | `#1B1B18` | Primary text |
| Soft ink | `#46453F` | Secondary text and small labels |
| Border | `#E8E6DF` | Dividers and table rules |
| Wash | `#F3F7F3` | Scope and summary background |

Mukta carries headings, body, controls, and the wordmark. JetBrains Mono carries compact metadata and section kickers. `web/fonts.css` embeds both locally, so rendering does not depend on a font CDN. Keep text labels with colours so colour alone never conveys a value.

## Data and visual encoding

The opening explains the current scope before the explorer. Scope numbers count occupation profiles, not employed workers or vacancies. The scope strip separates H2-ready, adjacent, other, and unscored profiles.

The Atlas map groups occupations by sector. Rectangle area uses `2 x H2 adjacency + Transition Demand + Skill Transferability`. This display weight is not employment, modeled demand, or a seventh score dimension. Rectangle colour shows only the selected 0-10 dimension. The six dimensions remain separate ratings. Changing dimension updates the legend and cell values. H2 adjacency at least 5 defines the focus view. H2 adjacency at least 7 defines H2-ready. Do not use those H2 labels for another dimension.

| Atlas score | Colour |
| --- | --- |
| 9-10 | `#00994C` |
| 7-8.99 | `#50C878` |
| 5-6.99 | `#86EFAC` |
| 3-4.99 | `#FF8A00` |
| 1-2.99 | `#DC2626` |
| Unscored | `#374151` |

Scenario and supply-and-demand maps size rectangles by modeled occupation demand. Colour shows the dominant lifecycle phase. Construction is `#3B82F6`, commissioning `#8B5CF6`, operations `#0D9488`, and mixed `#6B7280`. The gap view uses the phase legend, not the unused red/green gap legend. State totals cover configured hydrogen clusters only. PLFS supply is allocated from subdivision estimates, not observed occupation counts. Transition Demand is a score, not scenario headcount.

Map labels use contrast-aware white or ink text. Small cells can omit visible text while retaining accessible labels. List rows offer the same selection path. List starts at 640px or less; Map starts above 640px. Resizing preserves the reader's chosen view. Keep `aria-pressed` synchronized.

## Disclosure, layout, and access

Keep search and Map/List visible. Put score dimensions and scope filters inside native `Refine View` details. Reveal scenario controls only in scenario modes. Place detail beside the map on wide screens and below it at 960px or less. Put coverage and limits in the evidence disclosure, with a methodology link.

Provide a visible skip link and a 2px focus outline with offset. Map rectangles act as buttons with occupation and value labels. Arrow keys move through cells; Enter or Space selects one. List rows are buttons. Closing detail restores focus to its trigger. The download menu reports `aria-expanded`; Escape closes it and returns focus. Escape and outside clicks close `Refine View`. Report preview has Back and Save PDF / Print controls.

Map tooltips sit outside the clipped plot container. They show the full occupation title and value on pointer hover or keyboard focus, stay within the viewport, and remain open while hovered. Escape dismisses them without moving focus. Small map labels can be abbreviated; the tooltip and List view retain the full title and score.

## Motion decisions

Motion explains state and gives brief pointer feedback. Data changes, keyboard work, and frequent navigation remain immediate. The easing token is `cubic-bezier(0.23, 1, 0.32, 1)`.

| Before | After | Why |
| --- | --- | --- |
| Static mode underline | A 200ms indicator follows the active mode | Position shows state without moving content. |
| Abrupt download menu | Opacity changes over 150ms; movement takes 180ms from the trigger | The menu has spatial context and stays interruptible. |
| No press response | Pointer controls scale to 0.97 for 160ms | A short response confirms input. |
| Animated data cells and score bars | Cells and bars change immediately | Frequent data changes must not slow reading. |
| Pulsing selection | A fixed green stroke or inset mark shows selection | The state stays legible without repeated motion. |
| Motion on every entry | Intro and scope enter once over 300ms | One-time motion introduces the page. |

`motion.js` tracks keyboard and pointer input. Keyboard entry cancels active animations and smooth scrolling. Reduced-motion preference cancels transitions, animation, and transform feedback. Hover effects apply only to fine pointers. The mode indicator cannot intercept input and follows `aria-pressed`, resize, and font readiness.

## Workforce Briefing and print

The report is a HyGOAT A4 portrait sheet. Preview and print use the same `#briefingSheet` content. Print uses a white sheet with branded accents. `@page` margins are 18mm vertically and 16mm horizontally. The masthead states mode, scope definition, geography, applicable scenario preset, actual H2 target and year, dataset version, update label, and indicative status. A changed preset target is labeled customized. The printed footer repeats the brand and India H₂ Workforce Atlas / dataset version. A margin box supplies page number and total pages. Notes include a generation line when supplied, limitations, source citation, and canonical methodology URL.

Atlas reports show up to 15 roles ranked by H2 adjacency and give the omitted count. Scenario reports show up to 15 modeled-demand rows, phase totals, and the allocation caveat. Gap reports compare supply and demand for the same covered occupations, identify the net surplus or shortage, and show occupation shortages separately. Missing supply remains unavailable; uncovered demand is separate. Empty demand views show text, not an empty table. Scores, modeled demand, and allocated supply keep distinct labels.

Keep section headings and introductions with the next content. Repeat table headers after breaks. Keep each row intact and avoid isolated first or last rows. Keep compact gap and pathway sections together when they fit. Notes should stay together. The wordmark requests exact print colour, while text and values must remain clear in black and white.

## Verification still required

Browser review must check desktop and 640px layouts, view-choice persistence, focus return, keyboard map navigation, menus, reduced motion, and contrast. PDF review must check A4 pagination, repeated headers, intact rows, footers, links, and black-and-white legibility. This document does not claim those checks passed.
