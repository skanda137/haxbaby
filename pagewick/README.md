# Pagewick: in this town, every page has a house

**haX.baby 404 Hackathon · World: Cute (File 04-B)**

In Pagewick, every page on the site is a little house, and every house has exactly one door. When you type an address that doesn't exist, a door walks in from that address with no house to live in. A narrator introduces it "In this town…" style, and you help it find a home. The page returns a real `HTTP 404`.

- **Live site:** `https://<your-site>.netlify.app`
- **Try a broken URL:** `https://<your-site>.netlify.app/moon/cheese/shop`

## What happens on the 404 page

- **It explains first.** The top card names the exact missing path in plain words and shows a **Take me home** link (`/`). If the URL looks like a typo of a real page, it adds "Did you mean …?". The Back button only appears when there is history to go back to. All of this is plain HTML, so it still works with JavaScript turned off and in a fresh tab.
- **"In this town…" captions.** A short narration follows the format of the "In this town…" videos: one absurd town rule, then the single exception, which is the visitor's broken URL. It has Show all and Replay buttons, and screen readers get it as one static transcript instead of a stream of announcements.
- **The door.** Each broken address gets its own door. The address decides its colour, its shape, which of 8 town rules the narrator announces, and how many streets it walked (one per URL segment). Some rules also change the scene: rain falls upwards, a cat mayor appears on the Town Hall roof, or the clock runs backwards.
- **The interaction.** Pick a house and the door walks there. The wrong house politely declines but still links to its page. The right house is the one the broken URL most likely meant (Town Hall if nothing matches). The door fits, the windows light up, a **HOUSED** stamp lands, and keyboard focus moves to the "Go inside" link.
- **Side quests:**
  - *It knows the way back:* typo-tolerant edit distance, so `/abuot` → `/about/` and `/my-portfolio` → `/projects/`.
  - *Sound, with a mute:* starts silent and turns on only by click. It's a synthesised music box, footsteps and knocks, with no audio files.
  - *Works offline:* a service worker shows the 404 page from cache, still with status 404.
  - *A secret for the curious:* knock on the door (tap it three times, or press **K**).
  - *Lost in three languages:* English, हिंदी and ಕನ್ನಡ.

## Stack

Plain HTML, CSS and JavaScript with no framework, no build step and no dependencies.

```
404.html            the whole 404 experience, self-contained (inline SVG, CSS, JS)
index.html          Town Hall (home)
about/ projects/ contact/   the other real houses
town.css            styles for the real pages
favicon.svg
sw.js               offline support (network-first, status codes untouched)
serve.py            local server that returns 404.html with status 404, like the host
verify.py           checks a deployed URL against the 404 gates
```

`404.html` makes **zero sub-requests** (system fonts, inline everything). It loads in a single response on a slow connection and works at any URL depth without broken relative paths.

## Run locally

Requires Python 3.9+.

```bash
python serve.py
# open http://localhost:8404/deep/lost/page
curl -I http://localhost:8404/deep/lost/page   # HTTP/1.0 404 Not Found
curl -I http://localhost:8404/                 # HTTP/1.0 200 OK
```

Don't use `python -m http.server`: it serves its own plain error page instead of `404.html`.

## How the 404 routing works

The site has no rewrite and no SPA fallback. Any path that doesn't match a real file is answered by the host with `404.html` and status **404**.

- **Netlify (used for this entry):** a root `404.html` is served automatically with status 404 for every unmatched path. No config needed. There is deliberately **no** `_redirects` or `netlify.toml` rule with `/* /index.html 200`.
- **Cloudflare Pages:** same behaviour when `404.html` exists at the root.
- **GitHub Pages:** also serves `404.html` with 404, but only use a user or organisation site (`<name>.github.io`) or a custom domain. On a project site (`/<repo>/`) the `/` home link points outside the site.

The service worker passes every navigation straight to the network, so the browser sees the host's real status (404 stays 404). Only when the network fails does it answer from cache, building a `404` response for unknown paths.

## Verify the gates

```bash
python verify.py https://<your-site>.netlify.app
```

It checks that `/`, the three pages and every asset return 200, and that a random shallow path and a random nested path return 404 with no redirect and contain the custom page.

In the browser, open DevTools → Network → **Doc**, load two invented URLs and hard-reload. The status column must read `404`. Chrome also prints `Failed to load resource: … 404` for the document itself. That message is the browser reporting the required 404 status, not a page error.

## Accessibility

- Keyboard: a skip link, then language, sound, Home, captions, the four houses and the door. Focus is always visible (3px ink outline).
- `prefers-reduced-motion`: no walking, drifting, blinking or rain animation. Captions appear all at once and the door moves instantly.
- Contrast: body text is Strawberry ink `#592a35` on Parcel paper `#fff1cb`, well above 4.5:1. The Wax stamp colour `#b87579` is used for decoration only, never for text.
- Checked at 360px width with no horizontal scroll.

## Project story

**World:** Cute, File 04-B ("warm paper, helpful characters, gentle directions back to town").

**The lost destination:** a broken link is an address with nothing behind it. Pagewick turns that literally into a town where every page is a house and every house has one door. The missing page becomes a small lost door that walked in from an address nobody has heard of. The visitor isn't scolded for a typo; they're asked to help it find somewhere to live. Doing that walks them back to a real page.

**The twist:** the narration borrows the "In this town…" short-video format (a deadpan rule plus one exception), because a 404 is exactly that: every page exists except one. Since the broken URL is the raw material, a different typo gives a different door, a different town rule and a different walk, and a third visit still surprises.

**How it was built:** one self-contained static `404.html` (inline SVG drawings, CSS animation with a reduced-motion path, a small JavaScript state machine for the walk and match, and Web Audio for sound), served by the host as a true 404. It was tested with a local server that mirrors the host's 404 behaviour and an automated Chromium pass at 360px, at 1440px and with reduced motion (status codes, console output, keyboard order, fuzzy guesses, three languages, the knock secret and offline mode).

## AI disclosure

- **Claude (Anthropic):** concept, visual design, all HTML/CSS/JavaScript, copy, the Hindi and Kannada translations, the README and the automated browser tests.
- **Human (Skanda):** choosing the direction, reviewing, manual testing, deployment and submission.

## Asset credits

None from third parties. All drawings are original inline SVG, the sound is synthesised live with the Web Audio API, and the text uses the visitor's system fonts. No libraries, trackers or analytics.
