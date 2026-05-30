# Telegram Bot Setup Guide

## Step 1 — Create the Bot

1. Open Telegram
2. Search for **@BotFather**
3. Send `/newbot`
4. Enter a display name (e.g. `Job Alert`)
5. Enter a username (e.g. `sarathjobbot`) — must end in `bot`
6. BotFather gives you a **Token** like: `8959301323:AAFabc...`

## Step 2 — Get Your Chat ID

1. Search your new bot in Telegram
2. Press **Start** or send any message (e.g. "hi")
3. Open this URL in your browser (replace YOUR_TOKEN):
   ```
   https://api.telegram.org/botYOUR_TOKEN/getUpdates
   ```
4. Find the `"id"` inside `"chat"`:
   ```json
   {"chat": {"id": 525572481, "first_name": "sarath", "type": "private"}}
   ```
5. That number (`525572481`) is your **Chat ID**

## Step 3 — Send a Test Message

Open this URL in your browser (replace TOKEN and CHAT_ID):
```
https://api.telegram.org/botTOKEN/sendMessage?chat_id=CHAT_ID&text=Hello+from+Job+Scout!
```

If you see `"ok":true` — it works!

## Step 4 — Add to Scheduled Task

In your Claude scheduled task prompt, replace:
- `YOUR_TOKEN` with your bot token
- `YOUR_CHAT_ID` with your chat ID

The agent sends alerts by navigating Chrome to:
```
https://api.telegram.org/bot{TOKEN}/sendMessage?chat_id={CHAT_ID}&text=URL_ENCODED_MESSAGE
```
