# Heuristic trace of citations inside build.md (row 2453).
# Blocks: a line starting with "**LABEL" or "## " opens a new block. Edges: "(k)" with k a known tag, "Theorem/Lemma/Corollary/Proposition n".
# Section references (the paragraph sign) are followed only if option "sec" is given (all blocks of the section, so an over-estimate).
import re, sys, collections
path, starts, targets = sys.argv[1], sys.argv[2].split(","), sys.argv[3].split(",")
usesec = len(sys.argv) > 4 and sys.argv[4] == "sec"
lines = open(path, encoding="utf-8").read().split("\n")
blocks, cur = [], None
sec = 0
for i, l in enumerate(lines, 1):
    m = re.match(r"^## (\d+)\.", l)
    if l.startswith("## "):
        sec = int(m.group(1)) if m else -1
        cur = [i, i, sec, []]; blocks.append(cur)
    elif re.match(r"^\*\*[A-Z]", l):
        cur = [i, i, sec, []]; blocks.append(cur)
    if cur is None:
        cur = [i, i, sec, []]; blocks.append(cur)
    cur[1] = i; cur[3].append(l)
tagdef, thmdef, secblocks = {}, {}, collections.defaultdict(list)
for b, (a, z, s, ls) in enumerate(blocks):
    t = "\n".join(ls)
    secblocks[s].append(b)
    for k in re.findall(r"\\tag\{(\d+[a-z]?\*?)\}", t): tagdef.setdefault(k, b)
    m = re.match(r"^\*\*[^*]*?(Theorem|Lemma|Corollary|Proposition|Theorems|Lemmas) (\d+)", ls[0])
    if m: thmdef.setdefault(int(m.group(2)), b)
def cites(t):
    out = set()
    t2 = re.sub(r"\\tag\{[^}]*\}", "", t)
    for k in re.findall(r"\((\d{1,4}[a-z]?\*?)\)", t2):
        if k in tagdef and (len(k) > 1): out.add(("eq", k))
    for a, z in re.findall(r"\((\d{2,4})\)\s*(?:–|-|--|to)\s*\((\d{2,4})\)", t2):
        for k in range(int(a), min(int(z), int(a) + 60) + 1):
            if str(k) in tagdef: out.add(("eq", str(k)))
    for grp in re.findall(r"(?:Theorem|Lemma|Corollar(?:y|ies)|Proposition)s? ((?:\d+(?:, | and |–|-|, and )?)+)", t2):
        for a, z in re.findall(r"(\d+)[–-](\d+)", grp):
            for k in range(int(a), min(int(z), int(a) + 40) + 1):
                if k in thmdef: out.add(("th", k))
        for k in re.findall(r"\d+", grp):
            if int(k) in thmdef: out.add(("th", int(k)))
    if usesec:
        for a, z in re.findall(r"§§?(\d+)(?:–(\d+))?", t2):
            for k in range(int(a), min(int(z or a), int(a) + 40) + 1): out.add(("sec", k))
    return out
adj = []
for a, z, s, ls in blocks:
    adj.append(cites("\n".join(ls)))
def node(ref):
    kind, k = ref
    if kind == "eq": return [tagdef[k]]
    if kind == "th": return [thmdef[k]]
    return secblocks.get(k, [])
def parse(x):
    return ("eq", x[1:]) if x[0] == "e" else ("th", int(x[1:]))
st = {}
q = collections.deque()
for x in starts:
    for b in node(parse(x)):
        if b not in st: st[b] = (None, x); q.append(b)
while q:
    b = q.popleft()
    for r in adj[b]:
        for c in node(r):
            if c not in st: st[c] = (b, r); q.append(c)
print("blocks", len(blocks), "tags", len(tagdef), "numbered", len(thmdef), "reached", len(st))
for x in targets:
    for b in node(parse(x)):
        if b in st:
            p, k = [], b
            while k is not None:
                par, r = st[k]; p.append("L%d[%s]" % (blocks[k][0], r if isinstance(r, str) else r[0] + str(r[1]))); k = par
            print(x, "REACHED:", " <- ".join(p))
        else: print(x, "not reached (block L%d)" % blocks[b][0])
