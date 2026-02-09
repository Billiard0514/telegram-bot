"""
Send messages on a schedule at multiple times per day.
Run with: python s_messages.py --time 09:00 14:00 18:00 --message "Hello!"
Or run without args to be prompted.
"""

import argparse
import schedule
import time
import datetime
from send_message import send_message


def main():
    parser = argparse.ArgumentParser(description="Schedule a Telegram message at multiple times")
    parser.add_argument("-t", "--time", nargs="+", help="Times to send (HH:MM, e.g. 09:00 14:00 18:00)")
    parser.add_argument("-m", "--message", nargs="+", help=(
        "Message(s) to send. Provide one message per time, or a single message for all times. "
        "Examples: --message ""Hello"" ""Bye""  or --message ""Hello everyone"""
    ))
    args = parser.parse_args()

    times = args.time
    messages = args.message

    if not times:
        raw = input("Enter times to send (comma or space separated, e.g. 09:00, 14:00, 18:00): ").strip()
        times = [t.strip() for t in raw.replace(",", " ").split() if t.strip()]
    if not messages:
        raw = input("Enter message(s) to send (one per time separated by commas, or a single message for all times): ").strip()
        # allow comma or pipe separators
        messages = [m.strip() for m in raw.replace("|", ",").split(",") if m.strip()]

    if not times or not messages:
        print("Error: at least one time and at least one message are required.")
        return

    # If a single message provided, use it for all times
    if len(messages) == 1 and len(times) > 1:
        messages = messages * len(times)

    # If user provided a different count, prompt per-time to resolve mismatch
    if len(messages) != len(times):
        print(f"Provided {len(messages)} message(s) for {len(times)} time(s). Prompting for a message for each time.")
        new_messages = []
        for t in times:
            m = input(f"Enter message for {t}: ").strip()
            new_messages.append(m)
        messages = new_messages
    # normalize/validate times so schedule accepts them (HH:MM or HH:MM:SS)
    def normalize_time(ts: str) -> str:
        s = ts.strip().strip('"').strip("'")
        # try common formats first
        for fmt in ("%H:%M:%S", "%H:%M"):
            try:
                dt = datetime.datetime.strptime(s, fmt)
                return dt.strftime(fmt)
            except ValueError:
                continue
        # try to zero-pad numeric parts like 9:5 -> 09:05
        parts = s.split(":")
        if 2 <= len(parts) <= 3 and all(p.isdigit() for p in parts):
            parts = [p.zfill(2) for p in parts]
            return ":".join(parts)
        raise ValueError(f"Invalid time format: '{ts}'")

    normalized_times = []
    for t in times:
        try:
            nt = normalize_time(t)
            normalized_times.append(nt)
        except ValueError as e:
            print(e)
            print("Please provide times in HH:MM or HH:MM:SS format (e.g. 09:00 or 18:30:00).")
            return

    # schedule each time with its corresponding message
    for time_str, msg in zip(normalized_times, messages):
        def make_job(m):
            return lambda: send_message(m)
        schedule.every().day.at(time_str).do(make_job(msg))

    pairs = [f"{t} -> '{m}'" for t, m in zip(normalized_times, messages)]
    times_str = ", ".join(pairs)
    print(f"Scheduler running. Press Ctrl+C to stop. Schedule: {times_str}")
    while True:
        schedule.run_pending()
        time.sleep(60)


if __name__ == "__main__":
    main()
