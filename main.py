"""Entry writer for the 47 Tabs, One Typo bounty.
One line, written exactly as given — no edits to the wording."""
import os

ENTRY = "I opened 47 tabs to fix one typo because each tab was a witness, and the typo needed to see what it had done to this family."

os.makedirs("/output", exist_ok=True)
handle = open("/output/entry.txt", "w", encoding="utf-8")
handle.write(ENTRY)
handle.close()
