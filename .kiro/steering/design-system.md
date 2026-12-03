# Design system

## Brand (preserve)
The supplied banner, mascot and original wordmark in `assets/brand/`. Never redraw, restyle or substitute them. If a file is missing, ask for it.

## Colour tokens
| Token | Value | Use |
|---|---|---|
| --bg | #080808 | page |
| --bg-2 | #111111 | sections |
| --surface | #191919 | cards, dialogs |
| --orange | #F47B13 | primary actions, focus |
| --gold | #FFC21A | accent, used sparingly |
| --orange-deep | #C94B0B | gradients, decoration only |
| --text | #FFFFFF | primary |
| --text-2 | #A6A6A6 | secondary |

- Text on orange or gold fills is --bg, never white.
- --orange-deep is not used for small text.
- No purple/cyan, cyberpunk, esports or casino styling.

## Reference
Vadim Carazan portfolio: https://dribbble.com/shots/27807157-Vadim-Carazan-Portfolio
Match its level of quality (spacing, type hierarchy, restraint, depth), not its layout. Screenshots, if provided, are in `assets/reference/`.

## Layout and type
- 4px spacing base; generous section spacing (96-160px desktop, 56-80px mobile).
- Content max width 1200px; reading measure 65ch.
- One display face for headings that sits well beside the wordmark, one clean sans for body. Self-hosted.

## Motion
- Allowed: loader, embers, page entry, one-time content reveal, hover, navigation, dialogs.
- 150-250ms for UI, up to 600ms for reveals. Animate transform and opacity only.
- No parallax, no scroll hijacking, no looping animation on UI components.
- `prefers-reduced-motion`: no loader animation, static embers, instant transitions.
