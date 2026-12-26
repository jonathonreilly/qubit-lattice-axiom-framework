from pathlib import Path
import re

path = Path(__file__).resolve().parents[1] / "FINISH.md"
terms = re.compile(r"killed|refuted|\bFAILS?\b|counterexample|obstruction|wrong|does not close|doesn't close|fails? (?:at|on|because|the|its|to|in)|no[- ]go|not viable|dead|closed by", re.I)
for line_no, line in enumerate(path.read_text().splitlines(), 1):
    match = re.match(r"\|\s*(\d+)\s*\|", line)
    if match and 1000 <= int(match.group(1)) <= 1599 and terms.search(line):
        print(f"{match.group(1)}\t{line_no}\t{line}")
