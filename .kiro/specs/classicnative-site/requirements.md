# Requirements Document

## Introduction
Personal creator website for ClassicNative with a private admin panel. See the steering files for product, design and tech rules.

## Requirements

### Requirement 1: Loading experience
**User Story:** As a visitor, I want a short branded introduction, so that the site feels personal.
#### Acceptance Criteria
1. WHEN a visitor first opens the site in a session, THE SYSTEM SHALL show a loader using the supplied brand assets.
2. WHEN the page is ready, THE SYSTEM SHALL dismiss the loader without any artificial minimum delay.
3. IF loading exceeds 2 seconds, THEN THE SYSTEM SHALL dismiss the loader and show the page.
4. WHERE reduced motion is requested, THE SYSTEM SHALL skip the loader animation.

### Requirement 2: Ember atmosphere
**User Story:** As a visitor, I want subtle atmosphere that never gets in the way.
#### Acceptance Criteria
1. THE SYSTEM SHALL render sparse orange and gold embers behind content, ignoring pointer events.
2. THE SYSTEM SHALL use at most 60 particles on desktop and 25 on small screens.
3. WHILE the tab is hidden, THE SYSTEM SHALL pause the animation.
4. WHERE reduced motion is requested or canvas is unavailable, THE SYSTEM SHALL show a static fallback.

### Requirement 3: Public pages
**User Story:** As a viewer, I want to quickly learn who he is and where to find him.
#### Acceptance Criteria
1. THE SYSTEM SHALL provide Home, About, Wins, Watch, Socials and Community pages.
2. THE Home page SHALL show identity, introduction, live status, main socials, featured wins, recent highlights and any published announcement.
3. IF a section has no published content, THEN THE SYSTEM SHALL hide it on Home or show a designed empty state on its own page.
4. THE SYSTEM SHALL be usable from 320px width upward without horizontal scrolling.

### Requirement 4: Big wins
**User Story:** As a viewer, I want to browse his biggest wins as a curated archive.
#### Acceptance Criteria
1. THE SYSTEM SHALL support image, title, description, date, optional category, optional external source and featured status per entry.
2. THE SYSTEM SHALL show featured entries prominently and the rest in the owner's order.
3. WHEN a visitor selects an entry, THE SYSTEM SHALL open an accessible detail view with its own URL.
4. WHEN a visitor chooses a category, THE SYSTEM SHALL show only that category.

### Requirement 5: Twitch VODs and clips
**User Story:** As a viewer, I want to watch selected broadcasts without leaving the site.
#### Acceptance Criteria
1. THE SYSTEM SHALL show thumbnail cards and SHALL NOT load any Twitch player until the visitor chooses to watch.
2. WHEN the visitor chooses to watch and the player area can be at least 400x300 pixels, THE SYSTEM SHALL load the official Twitch embed with the correct `parent` parameter.
3. IF the player area cannot be 400x300 (most phones in portrait), THEN THE SYSTEM SHALL link to Twitch instead of embedding.
4. THE SYSTEM SHALL always offer a direct link to the item on Twitch.
5. IF an item is no longer available on Twitch, THEN THE SYSTEM SHALL hide it publicly and flag it in admin.
6. THE SYSTEM SHALL NOT download or rehost video.

### Requirement 6: Live status
**User Story:** As a viewer, I want to know if he is live.
#### Acceptance Criteria
1. THE SYSTEM SHALL fetch status server-side and cache it for 60 seconds.
2. WHILE live, THE SYSTEM SHALL show a live indicator, stream title and link to the channel.
3. IF Twitch cannot be reached, THEN THE SYSTEM SHALL hide the status rather than claim offline.

### Requirement 7: Socials and community
**User Story:** As a viewer, I want verified links to his accounts.
#### Acceptance Criteria
1. THE SYSTEM SHALL show only links the owner has added and enabled.
2. WHEN a visitor clicks an outbound link, THE SYSTEM SHALL record the click without delaying navigation.

### Requirement 8: Admin access and security
**User Story:** As the owner, I want a private panel only I can use.
#### Acceptance Criteria
1. THE SYSTEM SHALL support exactly one admin, created from the command line, with password and TOTP.
2. THE SYSTEM SHALL use HttpOnly, Secure, SameSite=Strict session cookies and CSRF protection.
3. IF 5 sign-ins fail within 15 minutes, THEN THE SYSTEM SHALL temporarily block further attempts from that source.
4. THE SYSTEM SHALL reject unauthenticated admin API requests.
5. THE Security page SHALL allow changing the password and ending all sessions.

### Requirement 9: Content management
**User Story:** As the owner, I want to change everything myself.
#### Acceptance Criteria
1. THE SYSTEM SHALL allow add, edit, delete, reorder, feature, publish and unpublish for wins and VODs.
2. WHEN the owner pastes a Twitch VOD or clip URL, THE SYSTEM SHALL validate it, extract the ID and prefill title, date and thumbnail where Twitch provides them.
3. THE SYSTEM SHALL let the owner override title, description, thumbnail and category.
4. WHEN the owner adds a past broadcast (not a highlight or clip), THE SYSTEM SHALL warn that Twitch will expire it.
5. THE SYSTEM SHALL allow editing posts/announcements, social links, homepage content, About, and site settings.
6. THE Overview page SHALL show live status, content counts, flagged items and recent traffic.

### Requirement 10: Media library
**User Story:** As the owner, I want to upload images safely.
#### Acceptance Criteria
1. THE SYSTEM SHALL accept JPEG, PNG and WebP up to 10 MB and reject everything else, including SVG.
2. THE SYSTEM SHALL re-encode uploads, strip metadata and generate responsive sizes.
3. IF an image is in use, THEN THE SYSTEM SHALL block deletion and say where it is used.
4. THE SYSTEM SHALL require alt text before publishing an image.

### Requirement 11: First-party analytics
**User Story:** As the owner, I want to see what visitors use.
#### Acceptance Criteria
1. THE SYSTEM SHALL record page views, referrer domain, outbound clicks and watch clicks.
2. THE SYSTEM SHALL NOT set analytics cookies or store raw IP addresses.
3. THE Analytics page SHALL show 7, 30 and 90 day totals and top items.

### Requirement 12: Quality
**User Story:** As the owner, I want a site that is fast and accessible.
#### Acceptance Criteria
1. THE public pages SHALL target LCP under 2.5s, CLS under 0.1 and Lighthouse 90+ on mobile.
2. THE SYSTEM SHALL meet WCAG 2.1 AA for contrast, keyboard use and focus visibility.
3. THE SYSTEM SHALL serve per-page titles, descriptions and Open Graph tags in the initial HTML.
4. THE SYSTEM SHALL back up the database and media daily with a documented, tested restore.
