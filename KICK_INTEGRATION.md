# Kick.com Integration Notes

This project was originally spec'd for Twitch but has been adapted for **Kick.com** streaming.

## Changes from Original Spec

### Streaming Platform
- **Original**: Twitch (twitch.tv)
- **Current**: Kick (kick.com)
- **Channel**: https://kick.com/classicnative

### API Endpoints

**Kick API Base**: `https://api.kick.com`

| Feature | Endpoint |
|---------|----------|
| Live Status | `GET /channels/{slug}` or `GET /livestreams?channel_slug={slug}` |
| Channel Info | `GET /channels/{slug}` |
| VODs | Available via channel data |

**Documentation**: https://github.com/KickEngineering/KickDevDocs

### Player Embeds

**Kick Player URL Format:**
```
https://player.kick.com/{USERNAME}
```

**Parameters:**
- `?autoplay=true` - Auto-play (default: false)
- `?muted=true` - Muted (default: false)  
- `?allowfullscreen=false` - Disable fullscreen

**Example:**
```html
<iframe
  src="https://player.kick.com/classicnative?autoplay=false"
  width="100%"
  height="400"
  frameborder="0"
  allowfullscreen
></iframe>
```

**Minimum Size**: 400x300 pixels (same as Twitch)
- Desktop: Embed player
- Mobile portrait (< 400px wide): Link to Kick instead

**CSP Frame Source:**
```
frame-src https://player.kick.com
```

### Authentication

Kick uses **OAuth 2.1** (similar to Twitch):
1. Create app at https://kick.com → Settings → Developer
2. Get Client ID and Client Secret
3. Use client credentials flow for server-side API calls

### VOD/Clip Handling

Kick handles VODs differently than Twitch:
- Clips and VODs are managed through the Kick API
- No "past broadcasts vs highlights" distinction like Twitch
- Check Kick API docs for exact fields and expiration policies

### Social Links

From the user's profile:
```
Instagram: classicnativekick
X/Twitter: Classicnative
YouTube: ClassicnativeYT
Discord: USwHWcuv6E
TikTok: Classicnative
Kick: classicnative
```

## Implementation Tasks

### Task 7: Kick Service (Updated)
Instead of "Twitch service", implement:
- Kick OAuth client credentials flow
- Channel status checking
- Kick URL parsing (if applicable for VODs/clips)
- Daily availability check for content

### Task 8: Watch Pages (Updated)
- Embed format: `https://player.kick.com/classicnative`
- Same size requirements (400x300 minimum)
- Same mobile fallback behavior (link instead of embed)

### Task 9: Live Status (Updated)
- Fetch from Kick API
- Cache for 60 seconds
- Show channel URL: https://kick.com/classicnative

## API Response Examples

### Live Status
```json
{
  "is_live": true,
  "title": "Stream Title Here",
  "viewer_count": 150,
  "url": "https://kick.com/classicnative"
}
```

### Channel Embed
```html
<iframe 
  src="https://player.kick.com/classicnative"
  width="100%"
  height="max(300px, 56.25%)"
  frameborder="0"
  allowfullscreen
></iframe>
```

## Testing Notes

All Kick API calls should be mocked in tests (same as original Twitch plan).

## References

- Official Docs: https://github.com/KickEngineering/KickDevDocs
- Dev Portal: https://dev.kick.com/
- Embed Guide: https://help.kick.com/en/articles/8010826-how-to-embed-your-kick-livestream
