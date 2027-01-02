# Like cites.py, but only citations of notes that are named in log lines 2009-2269 (my half).
import re, sys, os
a, b, w = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
root = os.getcwd()
fin = open('record/FINISH.md', encoding='utf-8').read().split('\n')[2008:2269]
names = set(re.findall(r'(?:library/)?([A-Za-z0-9_.-]+\.md)', '\n'.join(fin)))
cache = {}
def load(name):
    base = os.path.basename(name)
    if base in cache: return cache[base]
    for p in ('record/library/' + base, 'record/library/prior/' + base):
        if os.path.isfile(p):
            cache[base] = open(p, encoding='utf-8', errors='replace').read().split('\n'); return cache[base]
    cache[base] = None; return None
rev = open('review.md', encoding='utf-8').read().split('\n')
tok = re.compile(r'`([^`]+\.md)`|\b(B53|T56|T63)\b|\bL(\d+)(?:[–-]L?(\d+))?')
cur = None
for n in range(a, b + 1):
    s = rev[n-1]
    if s.strip() == '' or s.startswith('|') or s.startswith('- ') or s.startswith('**'): cur = None if s.strip()=='' else cur
    for m in tok.finditer(s):
        if m.group(1): cur = m.group(1); continue
        if m.group(2): cur = None; continue
        if cur is None or os.path.basename(cur) not in names: continue
        i = int(m.group(3)); j = int(m.group(4) or i)
        t = load(cur)
        if t is None: print(f'R{n} [missing] {cur} L{i}'); continue
        if i > len(t): print(f'R{n} [OUT OF RANGE] {cur} L{i} of {len(t)}'); continue
        ctx = (rev[n-2][-60:] + ' ' if m.start() < 60 else '') + s[max(0, m.start()-200):m.start()]
        body = ' / '.join(x.strip() for x in t[i-1:min(max(i, j), i+14)] if x.strip())
        print(f'R{n} {cur} L{i}-{j}\n   claim: ...{ctx}\n   text : {body[:w]}')
