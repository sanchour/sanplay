# Sanplay Curation Guidelines

Sanplay is a finite, hand-picked library of video essays, documentaries, lectures, craft films, and short cinema. Every entry should earn its place.

## The 4-Question Filter
A video belongs in Sanplay if it passes at least **3 of 4**:
1. **Changes how you see something** — leaves a lasting lens, image, or question.
2. **Real work behind it** — primary research, fieldwork, lived craft, or genuine originality (not a Wikipedia summary over stock footage).
3. **Ages well** — still worth watching in 5 years; skips news cycles and hype.
4. **Respects the viewer** — no padded intros, clickbait pacing, or manufactured outrage.

## Hard "No" List
- Ragebait, culture-war commentary, reaction videos.
- Pseudoscience, conspiracy, sensationalized "forbidden history".
- Listicle/content-farm channels and AI-voiced slop.
- Disguised product/course ads.
- Broken, private, or non-embeddable videos.

## Sourcing Diversity
- **Platforms**: YouTube, Vimeo Staff Picks & independent docs (`src: "vimeo"`), Internet Archive public-domain films & archival reels (`src: "archive"`), TED (`src: "ted"`), NFB (`src: "nfb"`), and Open Culture picks.
- **Channel cap**: Aim for max 6–8 videos per maker so no single voice dominates.
- **Hidden Gems**: Keep ~45–50% of the catalog from smaller/independent/archival makers (`gem: true`).
- **Languages**: Primarily English with curated Russian, Spanish, and subtitled international works.

## Entry Checklist (`data.json`)
- **`desc`**: 2–4 plain, human sentences. Zero AI clichés or em-dash filler.
- **`links`**: Exactly 5 unique `https://` links (Wikipedia articles, books, primary sources) so Read More is always 6 with *"More from [channel]"*.
- **`tags`**: 3–5 specific, lowercase topic tags.
- **Verify**: Confirm live embeddability via platform oEmbed/API and bump `data.json?v=...` in `index.html`.
