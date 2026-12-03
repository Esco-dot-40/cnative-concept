# ClassicNative: Kiro handoff

## Before you start
1. Put the banner, mascot and wordmark files in `assets/brand/`.
2. Put 2-4 screenshots of the Dribbble reference in `assets/reference/`.
3. Have ready: Twitch channel name, Twitch app client ID and secret, domain, real social links.

## Run it
Copy everything here (including the hidden `.kiro` folder) into an empty project, open it in Kiro, open the `classicnative-site` spec and paste:

> Read the steering files and the classicnative-site spec. These are approved; do not regenerate them. Implement task 1 only, run its tests, then stop and summarise. Ask me about anything missing instead of inventing it.

Then run one task at a time. Review visually after tasks 2, 6, 8 and 12.

## Choices made in this stage (change before task 1 if wrong)
- React + Vite + FastAPI + SQLite on a VPS behind Cloudflare.
- 2D canvas embers instead of Three.js.
- One admin with TOTP.
- Phones in portrait link out to Twitch (the embed minimum is 400x300).

## For stage 3
Review for gaps and contradictions only. Do not add features.
