#!/usr/bin/env python3
"""Write the entry: the single most terrifying sentence a senior engineer can say at 4:59 PM on Friday, right before logging off."""
import os

SENTENCE = "Just so you know, I pushed the billing migration to prod at 4:45 \u2014 it's still running, there's no rollback, and I'm the only one who knows how it works."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
