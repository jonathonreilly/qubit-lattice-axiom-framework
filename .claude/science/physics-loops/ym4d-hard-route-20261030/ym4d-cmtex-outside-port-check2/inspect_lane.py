import re

LANE = "~/ym4d-lead/carbon-port2/.claude/science/physics-loops/ym4d-hard-route-20261030"
FINISH = f"{LANE}/FINISH.md"

TARGET_ROWS = {
    667, 697, 699, 702, 731, 732, 836, 1218, 1295, 1311, 1464, 1467,
    1687, 1948, 1953, 2080, 2206, 2214, 2245, 2260, 2281, 2297, 2325,
    2336, 2337, 2339, 2344, 2417, 2418, 2431, 2432, 2433, 2434, 2437,
    2441, 2442, 2443
}

with open(FINISH, "r", encoding="utf-8") as f:
    lines = f.readlines()

print("=== HEADER (lines 1..75) ===")
for i, line in enumerate(lines[:75], 1):
    print(f"{i}: {line}", end="")

print("\n\n=== SELECTED ROWS (strictly <= 2443) ===")
row_rx = re.compile(r"^\|\s*(\d+)\s*\|")
for i, line in enumerate(lines, 1):
    m = row_rx.match(line)
    if m:
        rnum = int(m.group(1))
        if rnum >= 2444:
            continue
        if rnum in TARGET_ROWS:
            print(f"\n[Line {i}, Row {rnum}]\n{line}")
