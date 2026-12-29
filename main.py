from pathlib import Path

entry = Path("/output/entry.txt")
entry.parent.mkdir(parents=True, exist_ok=True)
entry.write_text('In our defense, you said "phone, wallet, keys," heard 37 cents jingle in your pocket, and marked us present.\n', encoding="utf-8")
