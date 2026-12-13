# PulseBot

The Discord bot for **Hack The Cure 2026**: event info, team finding, mentor requests, trivia and an AI helper.

## Commands

| Command | What it does |
|---|---|
| `/deadline` `/schedule` `/rubric` `/faq` `/tracks` `/links` | Event info, with times in each person's own time zone |
| `/pulse` | Event vitals: members, open team posts, open mentor requests |
| `/lfg` · `/teamfull` | Post in #team-formation · mark your post as full |
| `/mentor` · `/resolved` | Ask a mentor (alerts #mentors with a Claim button) · mark it done |
| `/ask` or **@PulseBot** | AI answers about the event and help with your project (Claude Haiku 5.5) |
| `/trivia` `/leaderboard` `/kudos` `/prognosis` `/break` | Fun |

Automatic posts: daily trivia in #games (16:00 UTC, Dec 14 – Jan 3) and deadline reminders in #announcements (24h, 6h, 1h, closed).

## Updating event details

Edit `content.py` (times, FAQ, tracks, trivia), commit and push. Railway redeploys automatically.
Set `OPENING_CEREMONY` / `CLOSING_CEREMONY` there once the times are confirmed.

## Running

Environment variables:

- `PULSEBOT_TOKEN` (required): the Discord bot token
- `ANTHROPIC_API_KEY` (optional): turns on `/ask` and @PulseBot answers
- `DATA_DIR` (optional): where points and kudos are saved (default `./data`). On Railway, attach a volume and point this at it to keep points across redeploys.

```
pip install -r requirements.txt
python bot.py
```
