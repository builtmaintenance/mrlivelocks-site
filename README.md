# Mr. LiveLocks site

Live at https://mrlivelocks.netlify.app. Netlify publishes the `public` folder whenever `main` changes.

## Updating plays

Edit `plays.json` on the `data` branch only. The site reads it live, so nothing needs publishing. Don't push daily updates to `main`: each publish costs Netlify credits, and running out takes every site on the account offline. `public/plays.json` is only a fallback.

 Records, units and line value are worked out by the page.

- `updated`: date of this change, `YYYY-MM-DD`
- `today`: `date` and a `note`, which shows when that date has no plays
- `plays`: one entry per posted play, never deleted

```json
{
  "date": "2026-12-27", "league": "NFL", "type": "official",
  "away": "Away Team", "home": "Home Team", "start": "12:00 PM",
  "pick": "Home Team", "line": 2.5, "price": -110, "book": "DraftKings",
  "reason": "One clear reason.", "result": "pending"
}
```

After the game, set `result` to `win`, `loss` or `push`, and add `score` ("24–20") and `close` (the closing line for the same side, as a number).

Rules: `official` is NFL only, and everything else is `test`. Every play is 1 unit. Fix a mistake with a visible `note`, not by removing the play.
