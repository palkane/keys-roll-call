from pathlib import Path

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(
    'In our defense, you said "phone, wallet, keys," heard 37 cents jingle in your pocket, and marked us present.\n',
    encoding="utf-8",
)
