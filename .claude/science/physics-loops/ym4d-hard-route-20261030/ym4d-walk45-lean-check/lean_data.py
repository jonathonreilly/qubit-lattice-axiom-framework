"""Parse Board.lean, Basis.lean, Tables.lean (data only; no lane code imported)."""
import re, os
LANE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ym4d-walk45-lean")
def _txt(n): return open(os.path.join(LANE, n), encoding="utf8").read()
def _def(txt, name):
    m = re.search(r"def %s\s*:[^=]*:=\s*(.*)" % name, txt)
    return m.group(1).strip()
def _nums(s): return [int(x) for x in re.findall(r"-?\d+", s)]
B = _txt("Board.lean")
_rules = _nums(_def(B, "board"))
board = [tuple(_rules[6*i:6*i+6]) for i in range(len(_rules)//6)]
_pl = _def(B, "linkPlanes")
linkPlanes = [_nums(row) for row in re.findall(r"#\[([^\[\]]*)\]", _pl)]
S = _txt("Basis.lean")
selected = _nums(_def(S, "selected")); otherLinks = _nums(_def(S, "otherLinks"))
arcParents = [_nums(r) for r in re.findall(r"#\[([^\[\]]*)\]", _def(S, "arcParents"))]
linkParents = [_nums(r) for r in re.findall(r"#\[([^\[\]]*)\]", _def(S, "linkParents"))]
flatMarks = _nums(_def(S, "flatMarks"))
_sw = _nums(_def(S, "shortWords")); shortWords = [tuple(_sw[3*i:3*i+3]) for i in range(len(_sw)//3)]
T = _txt("Tables.lean")
counts = []
for f in range(4):
    v = _nums(_def(T, "counts%d" % f)); counts.append([(v[2*i], v[2*i+1]) for i in range(len(v)//2)])
boxes = [tuple(_nums(_def(T, "box%d" % f))) for f in range(4)]
if __name__ == "__main__":
    print(len(board), len(linkPlanes), [len(r) for r in linkPlanes][:3], len(selected), len(otherLinks),
          len(arcParents), len(linkParents), len(flatMarks), len(shortWords), boxes, [len(c) for c in counts])
