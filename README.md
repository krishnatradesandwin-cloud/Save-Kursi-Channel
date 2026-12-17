# Telegram Channel Keyword Cleaner

A small Telegram bot that deletes **new channel posts** containing
`@ReportProtectionBot` in the post text or media caption.

## Important: secure your bot token

Do not use a token that has been pasted into a chat, committed to GitHub,
or shared with anyone. Revoke it with `@BotFather` (`/revoke`) and create
a fresh token. Add the fresh token only as a hosting environment variable.

## 1. Configure the Telegram bot

1. Create the bot with `@BotFather` (or use your existing bot after rotating
   its exposed token).
2. Add it to your Telegram channel.
3. Promote it to administrator and grant **Delete Messages** permission.
4. Keep the bot in the channel while the cleaner is running.

## 2. Environment variables

Set these in your hosting provider's environment-variable settings:

- `BOT_TOKEN`: fresh token from BotFather (required)
- `TARGET_KEYWORD`: `@ReportProtectionBot` (optional; this is the default)
- `LOG_LEVEL`: `INFO` (optional)

Do not put `.env` or real tokens in GitHub.

## 3. Run locally (optional test)

Python 3.10+ is recommended.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

Set `BOT_TOKEN` in your shell, then run:

```bash
python main.py
```

## 4. Hosting

This is a continuously running polling worker, not a web service.

- **Oracle Cloud Always Free VM:** suitable for a continuously running process
  where an eligible free VM is available. Install Python, clone this repository,
  install requirements, set environment variables, and run it under `systemd`.
- **Render:** use a Background Worker. Render's free offering does not provide
  an always-on free background worker; check current pricing before deploying.
- **Railway:** check current plan/usage and any trial credits; do not assume
  continuous hosting is permanently free.

For a host that supports worker processes:
- Build/install command: `pip install -r requirements.txt`
- Start command: `python main.py`
- Add `BOT_TOKEN` and optionally `TARGET_KEYWORD` in environment variables.

## Behaviour and limitations

- Only **new** channel posts are checked.
- Text posts and media captions are checked.
- Matching is case-insensitive and looks for the literal substring
  `@ReportProtectionBot`.
- Posts without the keyword are left alone.
- Old posts are not scanned.
- Telegram may not deliver channel posts that are sent under an anonymous
  channel identity by another bot in a way that exposes the original sender;
  this cleaner does not rely on sender identity, only the text/caption.
- The bot must have Delete Messages permission. Telegram/API errors are logged.
- The cleaner does not inspect comments, discussion-group messages, or
  messages in private chats.
