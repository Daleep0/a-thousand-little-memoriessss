A THOUSAND LITTLE MEMORIES — SAHEJ · 2027
Premium cinematic edition · Phase 1 (base design)
====================================================

OPEN index.html in a modern browser to begin.
Click "OPEN YOUR STORY" to open the book and enter the scrapbook.

WHAT THIS IS
A multi-page cinematic memory book. The opening shell (index.html) keeps the
music player and chapter navigation OUTSIDE the chapter frame, so the song keeps
playing while you move between chapters. Each chapter is its own page in /pages
with its own visual identity, animations and atmosphere.

CHAPTERS
  Home · Our Memories · The Randomness Museum · The Little Things That Matter ·
  A Few Words For You · Sahej's Gallery · Her Little Moon World ·
  The Kimi Antonelli Era · Mission: Tom Cruise · The Damon Salvatore Files ·
  Boxer's Little Corner · The New Year Finale

MUSIC
The soundtrack is "Night Changes" by One Direction (Spotify track
5O2P9iiztwhomNh8xkR9lJ). The player loads ONLY after you press "PLAY OUR SONG",
then press Play inside the Spotify player. Nothing autoplay-plays before you
interact. The player stays in place across chapters.

PHOTOS
The personal photographs already present in /assets (Sahej, Boxer, moon, Kimi)
are carried over from the original site and are NOT altered. Designed empty
frames mark where new photographs will go. See PHOTO-MANIFEST.md for the exact
list of slots and what each one needs. Tom Cruise and Ian Somerhalder portraits
load from Wikimedia Commons with credit/licence links on the page.

INTERACTIVE THINGS TO TRY
  - The opening book cover
  - "Open When…" envelopes (tap to open)
  - The Memory Jar (pick a random note)
  - "Guess the Memory" quiz in the Randomness Museum
  - Reveal-note exhibit plaques
  - Tap any photograph for the lightbox
  - Five hidden ✦ stars tucked around the chapters — find them all for a
    surprise in the finale (the counter lives in the top bar)

TECHNICAL
  - Static site: no backend, login or database.
  - Fonts are bundled locally in /assets/fonts (no Google Fonts dependency).
  - Atmospheric background art is bundled in /assets/art.
  - Spotify and the Wikimedia celebrity portraits need an internet connection.
  - Responsive across desktop, tablet and mobile; respects reduced-motion.
  - GitHub Pages ready: the included .github/workflows/static.yml deploys the
    repository root. Push to main and enable Pages (Source: GitHub Actions).

FILES
  index ............ cinematic shell (landing book, nav, music, transitions)
  site.css ......... shared design system + per-chapter identities
  shared.js ........ particles, reveals, lightbox, envelopes, jar, quiz, stars
  build_pages.py ... regenerates the chapter pages (content kept in one place)
  /pages ........... the twelve chapter pages
  /assets .......... photos, fonts, art, placeholders

To rebuild the chapter pages after editing content:  python3 build_pages.py

Made with care · by Daleep · for Sahej · 2027
