from pathlib import Path

line = 'Before I go, just know that "Delete for everyone" and "Delete for me" were very close together.'
source = Path(__file__).with_name("main.py").read_text(encoding="utf-8")
assert line in source
assert len(line) <= 160
print("OK")
