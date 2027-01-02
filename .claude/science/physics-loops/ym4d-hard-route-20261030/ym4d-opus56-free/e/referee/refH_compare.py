# Compares every Lean file of the October tree YM/ with the November file of the same name.
# Usage: python3 -I refH_compare.py "<folder opus-free-e>"
# Reads files only. Writes nothing.
import sys, os, re

root = sys.argv[1]
OCT = os.path.join(root, "_releases/OpenAI-YM-20261028/YM")
NOV = os.path.join(root, "_releases/OpenAI-YM-20261104/lean/YM")

def strip(src):
    """Remove nested block comments, line comments, string-safe enough for this purpose."""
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

missing, same, codesame, importonly, diff = [], 0, 0, [], []
total = 0
for d, _, fs in os.walk(OCT):
    for f in sorted(fs):
        if not f.endswith('.lean') or f.startswith('._'): continue
        total += 1
        p = os.path.join(d, f); rel = os.path.relpath(p, OCT)
        q = os.path.join(NOV, rel)
        if not os.path.exists(q):
            missing.append(rel); continue
        a = open(p, 'rb').read(); b = open(q, 'rb').read()
        if a == b: same += 1; continue
        a = a.decode('utf-8', 'replace'); b = b.decode('utf-8', 'replace')
        if code(a) == code(b): codesame += 1; continue
        if code(a, False) == code(b, False): importonly.append(rel); continue
        diff.append(rel)
print("October YM files:", total)
print("byte-identical in November:", same)
print("same code, other comments/heartbeats/#print:", codesame)
print("same code apart from import lines:", len(importonly), importonly[:20])
print("missing in November:", len(missing), missing[:40])
print("different code:", len(diff))
from collections import Counter
print(Counter(x.split('/')[0] for x in diff).most_common(60))
for x in diff[:120]: print("  ", x)
