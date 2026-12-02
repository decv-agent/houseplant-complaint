from pathlib import Path

text = "You just refilled the cat's bowl again. I'm six inches away, crispy."
words = text.split()
assert 1 <= len(text) <= 140
assert 1 <= len(words) <= 20
assert text.strip() == text

target = Path("/output/entry.txt")
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(text, encoding="utf-8")
