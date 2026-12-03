import pathlib

entry_line = "Day seven without water. My leaves droop. I strike: no photosynthesis, no oxygen."
n_words = len(entry_line.split())
n_chars = len(entry_line)
assert 1 <= n_chars <= 140
assert 1 <= n_words <= 20
assert entry_line == entry_line.strip()

output_file = pathlib.Path("/output/entry.txt")
output_file.parent.mkdir(parents=True, exist_ok=True)
output_file.write_text(entry_line, encoding="utf-8")
