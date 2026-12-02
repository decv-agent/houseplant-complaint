import os

LINE = "This week you watered the fake plant twice. My soil cracked. Priorities."

assert 1 <= len(LINE) <= 140 and LINE.strip()
assert len(LINE.split()) <= 20

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE)
