from pathlib import Path

line = 'Before I go, just know that "Delete for everyone" and "Delete for me" were very close together.'
# The 160-character limit excludes the trailing newline added when writing.
assert len(line) <= 160
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line + "\n", encoding="utf-8")
