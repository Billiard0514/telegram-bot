# Telegram Group Message Bot

Send messages automatically to your Telegram group (DSGs).

## Setup

### 1. Revoke your exposed token!
If you shared your bot token anywhere, go to [@BotFather](https://t.me/BotFather) → `/revoke` → select your bot. Get a new token.

### 2. Get your Chat ID
- Add your bot to the group: https://t.me/+xqdgtRI8GjAxYjJh
- Send a message in the group
- Visit: `https://api.telegram.org/botYOUR_TOKEN/getUpdates`
- Find `"chat":{"id":-1001234567890}` — that number is your chat_id

### 3. Configure
```bash
cp .env.example .env
# Edit .env and add your TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID
```

### 4. Install and run
```bash
pip install -r requirements.txt
python send_message.py
```

## Automate (optional)
Run on a schedule with cron:
```bash
# Every day at 9 AM
0 9 * * * cd /Users/mac/Documents/telegram-group-bot && /usr/bin/python3 send_message.py
```

Or use the `schedule_message.py` script for Python-based scheduling.
