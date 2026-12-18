from pathlib import Path

LINE = "Dear Human, I hereby resign as your house cat: the 6 a.m. yowling was your performance review covering feeding, litter, and ignored affection. You failed."

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(LINE + "\n", encoding="utf-8")
