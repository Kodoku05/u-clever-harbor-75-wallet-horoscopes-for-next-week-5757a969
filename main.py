from pathlib import Path

LINE = "Your wallet this week: Monday frames the green candle, Thursday crops it out of the screenshot."

assert 1 <= len(LINE) <= 140
assert len(LINE.split()) <= 20
assert "\n" not in LINE and "\r" not in LINE

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(LINE + "\n", encoding="utf-8")
