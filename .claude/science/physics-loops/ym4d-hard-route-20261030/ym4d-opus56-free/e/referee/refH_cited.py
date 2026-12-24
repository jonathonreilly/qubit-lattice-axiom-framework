# Lists every Lean file that refH.md cites, by section, and compares the list with the files
# of the October tree whose code differs in November or that have no namesake there.
# Usage: python3 -I refH_cited.py "<folder opus-free-e>"
# Reads files only. Writes nothing.
import sys, os, re

root = sys.argv[1]
REP = os.path.join(root, "work/referee/refH.md")
OCT = os.path.join(root, "_releases/OpenAI-YM-20261028")
NOV = os.path.join(root, "_releases/OpenAI-YM-20261104/lean")

def strip(src):
    out, i, n, depth = [], 0, len(src), 0
    instr = False
    while i < n:
        two = src[i:i+2]
        if depth == 0 and not instr and src[i] == '"':
            instr = True; out.append(src[i]); i += 1; continue
        if instr:
            if src[i] == '\\':
                out.append(src[i:i+2]); i += 2; continue
            if src[i] == '"': instr = False
            out.append(src[i]); i += 1; continue
        if two == '/-':
            depth += 1; i += 2; continue
        if depth and two == '-/':
            depth -= 1; i += 2; continue
        if depth:
            i += 1; continue
        if two == '--':
            j = src.find('\n', i)
            i = n if j < 0 else j
            continue
        out.append(src[i]); i += 1
    return ''.join(out)

def code(src, imports=True):
    s = strip(src)
    s = re.sub(r'#print\s+axioms\s+\S+', '', s)
    s = re.sub(r'set_option\s+maxHeartbeats\s+\d+(\s+in\b)?', '', s)
    if not imports:
        s = re.sub(r'^\s*import\s+\S+\s*$', '', s, flags=re.M)
    return re.sub(r'\s+', '', s)

# index of all October files by path tail
idx = {}
for d, _, fs in os.walk(os.path.join(OCT, "YM")):
    for f in fs:
        if f.endswith('.lean') and not f.startswith('._'):
            rel = os.path.relpath(os.path.join(d, f), OCT)
            parts = rel.split(os.sep)
            for k in range(1, len(parts) + 1):
                idx.setdefault('/'.join(parts[-k:]), []).append(rel)

text = open(REP, encoding='utf-8').read().split('\n')
sec = 'head'; cited = {}
for n, line in enumerate(text, 1):
    m = re.match(r'##\s+(\d+)', line)
    if m: sec = m.group(1)
    for m in re.finditer(r'[A-Za-z0-9_]+(?:/[A-Za-z0-9_]+)*\.lean', line):
        cited.setdefault(m.group(0), []).append((sec, n))
    # paths in backticks without extension, for example `EveryPhase/Vacuum` 146
    for m in re.finditer(r'`([A-Z][A-Za-z0-9_]*(?:/[A-Za-z0-9_]+)+)`', line):
        cited.setdefault(m.group(1) + '.lean', []).append((sec, n))

def status(rel):
    p = os.path.join(OCT, rel); q = os.path.join(NOV, rel)
    if not os.path.exists(q): return 'NO NAMESAKE'
    a = open(p, 'rb').read(); b = open(q, 'rb').read()
    if a == b: return 'identical'
    a = a.decode('utf-8', 'replace'); b = b.decode('utf-8', 'replace')
    if code(a) == code(b): return 'same code'
    if code(a, False) == code(b, False): return 'imports only'
    return 'DIFFERENT CODE'

rows = {}; unresolved = []; ambiguous = []
for c, where in sorted(cited.items()):
    hits = sorted(set(idx.get(c, [])))
    if not hits:
        unresolved.append((c, where)); continue
    if len(hits) > 1:
        ambiguous.append((c, hits, where))
    for h in hits:
        rows.setdefault(h, []).extend(where)
from collections import Counter
cnt = Counter(); bad = []
for h, where in sorted(rows.items()):
    s = status(h); cnt[s] += 1
    if s in ('NO NAMESAKE', 'DIFFERENT CODE'):
        bad.append((h, s, sorted(set(where), key=lambda t: t[1])))
print("October YM files cited:", len(rows), dict(cnt))
print("--- cited files with different code or without namesake:")
for b in bad: print("  ", b)
print("--- ambiguous short names (all candidates tested):", len(ambiguous))
for a in ambiguous: print("  ", a[0], a[1], a[2][:4])
print("--- not under October YM/ :", len(unresolved))
for u in unresolved: print("  ", u[0], u[1][:4])
