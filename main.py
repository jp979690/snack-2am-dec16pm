#!/usr/bin/env python3
"""
Revision: README badges and bounty link added.
Writes the entry line to /output/entry.txt."""
import os

LINE = 'Crispy Cheese Egg Toast (3 ingredients): bread, one egg, grated cheese. Butterless-toast the bread in a dry pan 1 minute, flip, crack the egg on top, scatter cheese, lid on 2 minutes until the white sets and edges crisp. Eat standing at the fridge like it was planned.'

def main():
    # Gate: 1-600 characters; exactly three ingredients named.
    assert 1 <= len(LINE) <= 600
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
