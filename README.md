# Project 29 — The Rohitha Mystery

Three-page birthday website, with seven personalized cases and seven local friend videos.

## Run it

Open a terminal in this `project29_3page_preview` folder and run:

    python -m http.server 8000

Then visit http://localhost:8000 and open `index.html` if it is not already displayed.
Keep `assets/` beside the HTML files. Opening HTML directly via file:// may interfere with local media.

## Video mapping / case order

1. Krishnaja — assets/videos/krishnaja.mp4
2. Triveni — assets/videos/triveni.mp4
3. Pallavi — assets/videos/pallavi.mp4
4. Janani — assets/videos/janani.mp4
5. Satyankar — assets/videos/satyankar.mp4
6. Rithvika — assets/videos/rithvika.mp4
7. Arun — assets/videos/arun.mp4

The videos are optimized MP4 versions of the final seven uploaded clips; the original recordings are preserved separately in the user's uploads. Video captions already embedded in the uploaded recordings are retained.

## Experience

Pages 1 → 2 → 3; on Page 3, a friend video opens when a case is solved, even if the guess was wrong. The final case unlocks after all seven. Completed case state is saved in browser localStorage.

## Notes

The website depends on external Google Fonts / Tailwind CDN and currently uses remotely hosted page imagery where included in the supplied master. It is best run with an internet connection. Browsers may require a click before enabling audible autoplay. If older cached versions appear, refresh with Ctrl+F5.

Satyankar and Arun's memory/sweet lines are approved draft personal-note wording; they are not confirmed exact quotations from their videos.

## Recommended Windows start (video playback fix)

1. **Right-click the downloaded ZIP and choose Extract All**. Do not open the HTML directly inside the ZIP preview.
2. Open the extracted `project29_3page_preview` folder.
3. Double-click `START_WEBSITE.bat` (requires Python). It will open Chrome/Edge automatically.
4. Leave the terminal window running.

The launcher starts a local web server with MP4 byte-range support, so videos seek and load reliably. If Windows blocks the BAT, run `python serve_site.py` in a terminal in this folder. You can still use `python -m http.server 8000`, but the custom launcher is recommended for video playback.

If a birthday video cannot load, the player provides a direct link to its MP4 and an explanatory message. Do not move only `game.html` out of the extracted folder; all seven videos must stay in `assets/videos/`.
