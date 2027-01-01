# Notes for Claude

- Always write to the user in Persian (Farsi), in every message, including scheduled-task updates. Code, commit messages and PRs stay in English.
- Doodle Pals kids channel lives in `kids-shorts/` (see its README). Code changes: open a PR and merge it yourself after testing. Uploading to YouTube needs the user's approval; standing approval (2026-12-30): each evening's batch (two long videos: the new episode and the marathon, plus shorts) is reviewed and uploaded scheduled with `publish_at=09:00` for its date, so it goes public at 9:00 Berlin. Always keep the next day ready ahead.
- Never upload a topic twice: `daily.js` only picks topics not yet in `state/used.json`. When a category runs low (see `topicsLeft` in batch.json), tell the user and add 10 new topics for it (PR + merge).
- Instagram @doodlepals2027 (`kids_instagram.yml`): 3 Reels a day (09:00 new episode Short, 14:00 + 19:00 back catalogue) with a YouTube end card. Standing approval (2027-01-01): post without asking, just report what was posted. Its token is `DOODLE_IG_TOKEN`; never touch `IG_ACCESS_TOKEN`/`IG_USER_ID` (the gold-signals bot).
