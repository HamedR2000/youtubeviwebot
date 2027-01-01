# Doodle Pals — kids' YouTube Shorts factory

Code-driven 2D animation for ages 2–6: **Penny the Pencil** draws a simple shape, it turns into a friendly
character (circle → sun, triangle → pizza…), and the English word is spelled out letter by letter.

## Daily flow (with owner approval)
1. A daily Claude scheduled task runs the **Kids Shorts** workflow with `mode=generate`.
2. The workflow renders 5 Shorts (least-recently-used topics, no repeated shape per day, a different
   soundtrack each) and puts them in a pre-release `shorts-YYYY-MM-DD` for review.
3. The owner watches them and approves (optionally rejecting some).
4. The workflow runs again with `mode=publish`, `date=…`, `skip=…` and uploads the approved videos to YouTube
   as *Made for Kids*, category Education.

## Local use
```bash
npm ci
node daily.js --count 5 --out out                         # renders out/<today>/*.mp4 + batch.json
node render.js scenes/draw-shape.html triangle-pizza out/p.mp4 --preview   # stills of one topic
python3 upload.py out/<date> --dry-run                     # show what would be uploaded
```
Output: 1080×1920, 30 fps, H.264 + AAC, 20 s.

## Marble races ("Who wins?")

Every day (`--marbles auto`) one new vertical marble race Short: the board is built shape by shape (the narrator names
each shape), a 3-2-1 countdown, then the marbles race to the cup; every bounce plays the next note of a public-domain
tune. Models live in `marble/models.js` (layout, shapes, theme, marble colours) and are never repeated (`marble:<id>`
in `state/used.json`); `topicsLeft.marble` in batch.json says how many are left. Once 10 published races are not in a
compilation yet (`--marble-mix auto`), a ~5 min 16:9 compilation of them is made too (`marblemix-<date>`).
Files: `scenes/marble.html` (matter-js physics, simulated once at load), `audio/marble_audio.py`, `marble.js`.

## Adding topics
Add an entry to `topics.js`: the shape outline(s) Penny draws (`strokes`), the colour `fill`, `face` position,
and `back`/`front` decoration elements. Preview it with `render.js --preview`.

## Instagram (@doodlepals2027)

`.github/workflows/kids_instagram.yml` posts each day's Shorts as Reels at 09:00 Berlin, when the same batch
goes public on YouTube (`instagram.py`). Only batches already published to YouTube are posted (reviewed and
approved); what was posted is kept in the Release's `instagram.json`, so nothing is posted twice.
Token: repository secret `DOODLE_IG_TOKEN` (system user `doodlepals-bot` of the Doodle Pals business portfolio,
app "Doodle Pals Publisher", never expires). Do not confuse it with `IG_ACCESS_TOKEN`, which belongs to the
gold-signals bot in `instagram_bot/`. Read-only check of both tokens: `.github/workflows/ig_check.yml`.

## YouTube credentials (one-time)
Follow the steps in `get_token.py`, then add repo secrets `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`.
Note: until the Google API project passes YouTube's API audit, videos uploaded through the API are locked to private.

## Files
- `scenes/draw-shape.html` — SVG scene: `setup(topicId)`, deterministic `render(t)`.
- `render.js` — steps time with Playwright/Chromium and pipes frames into ffmpeg.
- `audio/music.py` — numpy synth music + SFX synced to the scene timeline; seeded per video.
- `audio/narration.py` — English narrator (Kokoro TTS, Apache-2.0, voice `af_heart`) mixed over the ducked music. Needs `KOKORO_DIR` with the model files; set `NARRATION=0` to skip.
- `daily.js` — batch picker/renderer + YouTube metadata. `state/used.json` tracks topic rotation.
- `upload.py` — YouTube Data API uploader.
