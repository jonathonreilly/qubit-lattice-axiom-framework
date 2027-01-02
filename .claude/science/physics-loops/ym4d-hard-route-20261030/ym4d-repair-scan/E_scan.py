"""Reading-only FINISH inventory for row 2125E; creates no files."""
from pathlib import Path
import re
import signal
import sys

signal.signal(signal.SIGPIPE, signal.SIG_DFL)
ROOT = Path(__file__).resolve().parents[1]
FLAGS = re.compile(
    r"kill|refut|\bfails?\b|counterexample|obstruction|wrong|does not close|"
    r"failed|failure|stopp|negative|no.go", re.I
)
rows = []
for line, text in enumerate((ROOT / "FINISH.md").read_text().splitlines(), 1):
    match = re.match(r"\| (\d+) \| ([^|]+) \| (.*)", text)
    if not match:
        continue
    result = re.split(
        r"(?:\*\*)?RESULT(?:\s*\([^)]*\))?\s*:(?:\*\*)?",
        match[3], maxsplit=1,
    )
    rows.append(dict(row=int(match[1]), line=line, name=match[2].strip(" `"),
                     text=text, result=result[-1] if len(result) > 1 else ""))

mode = sys.argv[1] if len(sys.argv) > 1 else "stats"
selected = [row for row in rows if 1300 <= row["row"] <= 2091]
if mode in ("stats", "inventory", "results"):
    raw = [row for row in selected if FLAGS.search(row["text"])]
    completed = [row for row in selected if FLAGS.search(row["result"])]
    print("screened", len(selected), "flagged TEXT", len(raw),
          "flagged RESULT", len(completed))
    if mode != "stats":
        for row in completed if mode == "results" else raw:
            source = row["result"] if FLAGS.search(row["result"]) else row["text"]
            matches = list(FLAGS.finditer(source))
            excerpt = " ... ".join(source[max(0, m.start()-65):m.end()+150]
                                  for m in matches[:2])
            print(f"{row['row']} L{row['line']} {row['name']}: {excerpt}")
elif mode == "rows":
    for row in rows:
        if str(row["row"]) in sys.argv[2:]:
            print(f"FINISH L{row['line']}: {row['text']}\n")
elif mode == "find":
    pattern = re.compile(sys.argv[2], re.I)
    for row in rows:
        if row["row"] >= int(sys.argv[3]) and pattern.search(row["text"]):
            print(f"{row['row']} L{row['line']} {row['name']}: {row['result'][:1600]}")
else:
    raise SystemExit("Use stats, inventory, results, rows IDS..., or find REGEX MIN_ID")
