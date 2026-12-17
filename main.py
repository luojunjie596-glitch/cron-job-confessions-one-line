#!/usr/bin/env python3
"""Cron Job Confessions - make.fun entry.

Writes one funny one-line excuse about a cron job that ran every
minute instead of once a month, to /output/entry.txt, and prints it too.
"""

ENTRY = "My cron job ran every minute instead of monthly — I billed the server 43,200 apologies and called it proactive maintenance."


def main():
    print(ENTRY)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
