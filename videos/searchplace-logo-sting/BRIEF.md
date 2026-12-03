# Brief – SearchPlace Logo-Animation

Logo-Sting, 6,5 s, mit Ton. Zwei Formate aus einer Vorlage (`build_sting.py` schreibt beide index.html):
- `videos/searchplace-logo-sting/` – 1920 × 1080 (16:9)
- `videos/searchplace-logo-sting-9x16/` – 1080 × 1920 (9:16)

Ablauf:
1. 0,1–1,5 s: dunkle Suchzeile, „Was suchst du?“ tippt sich ein, Mikrofon pulsiert
2. 1,65–3,3 s: Morph zum dunklen, glänzenden Logo (SEARCH-Pille, PLACE-Band, AI-Pille), Lichtstreif
3. 3,75–4,6 s: Lichtwelle (Kreis-Reveal) zum hellen, flachen türkisen App-Logo (#0198b2):
   weißer Grund, türkiser Ring, SEARCH-Pille und AI-Kreis türkis mit weißer Schrift, PLACE türkis
4. bis 6,5 s: helles Logo steht

Ton: `assets/music/compose_logo_sting.py` (Tippen, Pop, Swish, Glocken-Akkord, Schimmer), −16 LUFS.
Exporte: `exports/SearchPlace_Logo-Animation_1920x1080.mp4`, `../searchplace-logo-sting-9x16/exports/SearchPlace_Logo-Animation_1080x1920.mp4`.
