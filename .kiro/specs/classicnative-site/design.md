# Design Document

## Overview
One deployable app: FastAPI serves the JSON API, uploaded media and the built React SPA. Caddy terminates TLS; Cloudflare sits in front.

```mermaid
flowchart LR
  V[Visitor] --> CF[Cloudflare] --> C[Caddy] --> A[FastAPI]
  A --> DB[(SQLite)]
  A --> M[Media on disk]
  A --> T[Twitch Helix API]
  V -. after click .-> P[Twitch player]
```

## Layout
```
web/src/{pages,admin,components,styles,lib}
api/app/{routers,models,services,core}   api/migrations   api/tests
deploy/{Caddyfile,classicnative.service,backup.sh}
```

## Routes
Public: `/`, `/about`, `/wins`, `/wins/:slug`, `/watch`, `/watch/:id`, `/socials`, `/community`.
Admin (`/admin/...`): overview, analytics, wins, vods, posts, socials, home, about, media, live, settings, security.

## API
- `GET /api/public/{home,about,wins,videos,links,live}`
- `POST /api/events` (rate limited, allow-listed event types)
- `/api/admin/auth/{login,logout,password,sessions}`
- `/api/admin/{wins,videos,posts,links,pages,media,settings}` CRUD, plus `PUT .../order`
- `POST /api/admin/videos/resolve` (URL to prefilled metadata)
- `GET /api/admin/{overview,analytics}`

Public endpoints return published records only.

## Data model
| Table | Fields |
|---|---|
| win | id, slug, title, description, date, category_id?, media_id, source_url?, featured, published, position |
| video | id, kind(vod/clip), twitch_id, vod_type?, title, description, broadcast_date, thumb_media_id?, twitch_thumb_url?, category_id?, featured, published, position, available, checked_at |
| category | id, kind(win/video), name, position |
| post | id, title, body_markdown, published_at?, pinned |
| link | id, label, url, group(social/community/contact), primary, enabled, position |
| page_content | key(home/about), json, updated_at |
| media | id, filename, alt, width, height |
| setting | key, value |
| admin, session | password_hash (argon2id), totp_secret (encrypted), token_hash, expires_at |
| event | day, type, path, target?, referrer_domain?, visitor_hash |

## Twitch integration
App access token (client credentials), server-side only.

| Need | Call |
|---|---|
| Live status | `GET /helix/streams?user_login=` |
| VOD metadata | `GET /helix/videos?id=` (`type`: archive, highlight, upload) |
| Clip metadata | `GET /helix/clips?id=` |

Accepted URLs: `twitch.tv/videos/{digits}`, `twitch.tv/{channel}/clip/{slug}`, `clips.twitch.tv/{slug}`. Anything else is rejected.

Embeds:
- VOD: `https://player.twitch.tv/?video=v{id}&parent={host}&autoplay=false`
- Clip: `https://clips.twitch.tv/embed?clip={slug}&parent={host}&autoplay=false`
- `parent` is the bare hostname (no scheme or port); include one per hostname served.
- Size: width 100%, height `max(300px, width * 9/16)`. Measure the container before mounting; under 400px wide, or viewport under 300px tall, render the "Watch on Twitch" card. Remove the player if a resize breaks the minimum.
- CSP `frame-src https://player.twitch.tv https://clips.twitch.tv`.

Expiry: past broadcasts are deleted by Twitch after a period that depends on account type (about 7 to 60 days). A daily job re-checks every item. Mark unavailable only on a definitive not-found, never on a network or auth error. Copy Twitch thumbnails into the media library on save. Recommend Highlights or clips for anything permanent (Highlights and uploads share a 100-hour cap).

## Components
- `Loader`: CSS/SVG logo reveal and light sweep; once per session; never blocks content fetching.
- `Embers`: one fixed canvas, capped device pixel ratio, pauses when hidden.
- `WinCard`, `WinDialog`, `VideoCard`, `TwitchPlayer`, `LiveBadge`, `LinkList`, `EmptyState`.

## SEO
FastAPI injects title, description and Open Graph tags into `index.html` per route, with values HTML-escaped.

## Security
Markdown rendered with raw HTML disabled. External URLs must be https. CSRF token on state changes. Login rate limit uses the real client IP, trusted from Cloudflare only. Strict CSP and security headers.

## Analytics privacy
visitor_hash = HMAC(daily rotating secret, IP + user agent). Discard old secrets. Delete raw events after 90 days.

## Error handling
API errors return `{code, message}`. Twitch failures use the last good data where safe and never break a page.

## Testing
pytest: auth, publish filtering, URL parsing, uploads, availability logic. Vitest: player sizing and embed URLs. Playwright: browse wins, watch on desktop and phone widths, admin publish flow, reduced motion. All Twitch calls are mocked.
