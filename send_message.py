"""
Send messages automatically to your Telegram group.
Uses environment variables for security - never commit your token!
"""

import os
import warnings

from dotenv import load_dotenv
import requests

# Suppress urllib3/OpenSSL warning on macOS with LibreSSL
warnings.filterwarnings("ignore", message="urllib3 v2 only supports OpenSSL")

load_dotenv()  # Load .env file if it exists


def send_message(text: str) -> bool:
    """Send a message to your Telegram group."""
    bot_token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat_id = os.environ.get("TELEGRAM_CHAT_ID")

    if not bot_token:
        print("Error: TELEGRAM_BOT_TOKEN not set. Add it to .env or export it.")
        return False

    if not chat_id:
        print("Error: TELEGRAM_CHAT_ID not set. Add it to .env or export it.")
        return False

    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": text,
    }

    response = requests.post(url, json=payload)

    if response.ok:
        print("Message sent successfully!")
        return True
    else:
        data = response.json() if response.text else {}
        desc = data.get("description", response.text)

        if "chat not found" in str(desc).lower():
            print("Failed to send message: chat not found")
            print()
            print("Fix: 1) Add your bot to the group first")
            print("     2) Get chat ID: https://api.telegram.org/bot<TOKEN>/getUpdates")
            print("     3) Put the numeric 'chat.id' (e.g. -1001234567890) in .env as TELEGRAM_CHAT_ID")
        else:
            print(f"Failed to send message: {response.text}")
        return False


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Send a message via Telegram bot")
    parser.add_argument("-m", "--message", help="Message text to send. If omitted, prompts interactively.")
    args = parser.parse_args()

    if args.message:
        message = args.message
    else:
        message = input("Enter message to send: ").strip()

    if message:
        send_message(message)
    else:
        print("No message provided; aborting.")
