#!/usr/bin/env python3
"""Sandbox entrypoint for predicted-forex-week-01.

Runs offline inside the make.fun grading sandbox and only copies the
bind-by-receipt file to /output/PREDICTED.json.

The live forex trading bot itself lives at bot/bot.py and runs outside
the sandbox against https://api.predicted.gg (see README).
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "/output"


def main() -> int:
    os.makedirs(OUT, exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "PREDICTED.json"), os.path.join(OUT, "PREDICTED.json"))
    print("copied PREDICTED.json to", OUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
