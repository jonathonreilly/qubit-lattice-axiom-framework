from pathlib import Path
import re

finish = Path('.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md')
row = re.compile(r'^\|\s*(\d+)\s*\|')
kill = re.compile(r'\b(kill(?:ed)?|refut(?:ed|es)|FAILS?|failed|counterexample|obstruction|wrong|does not close|cannot pass|cannot prove|no progress|ruled out|dead|fails as|not imply|does not imply)\b', re.I)
result_marker = re.compile(r'\*\*RESULT\b.*?:\*\*|\bRESULT(?:\s*\([^)]*\))?\s*:', re.I)
entries = []
for lineno, line in enumerate(finish.read_text().splitlines(), 1):
    m = row.match(line)
    if not m:
        continue
    number = int(m.group(1))
    if 1600 <= number <= 2091:
        entries.append((number, lineno, line))
print(f'ROWS_IN_SCOPE={len(entries)}')
print('Rows with a failure marker (RESULT suffix when available; otherwise anywhere in row text):')
for number, lineno, line in entries:
    markers = list(result_marker.finditer(line))
    marker = markers[-1] if markers else None
    evidence = line[marker.end():] if marker else line
    if not kill.search(evidence):
        continue
    name = line.split('|', 3)[2].strip()
    brief = re.sub(r'\s+', ' ', evidence).strip()
    print(f'{number}\tFINISH line {lineno}\t{name}\t{brief[:1200]}')
