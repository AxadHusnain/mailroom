from pathlib import Path

text: str = Path("data/subscribers.csv").read_text()
lines: list[str] = text.splitlines()

print(len(lines))
print(lines[0])
print(lines[1].split(","))

# Modify
print(lines[len(lines) - 1])
print(lines[3].split(",")[2])
print(lines[5].split(",")[3])
