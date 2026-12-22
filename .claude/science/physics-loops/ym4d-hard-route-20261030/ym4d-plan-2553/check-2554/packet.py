# Independent packet check: run texts vs section 2 of PLAN, hashes, tags, BRIEF text vs text 0.
import hashlib, re, sys
from pathlib import Path
L = Path(sys.argv[1])
plan = (L/'library/next-plan-2553-astra63.md').read_text()
man = dict((r.split('\t')[0], r.split('\t')[2]) for r in (L/'ym4d-plan-2553/manifest.tsv').read_text().splitlines()[1:])
sha = lambda b: hashlib.sha256(b).hexdigest()
print('plan sha matches manifest:', sha((L/'library/next-plan-2553-astra63.md').read_bytes())==man['next-plan-2553.md'])
sec = plan.split('\n## 2. Texts ready to send\n')[1].split('\n## 3. Return rule')[0]
for part in sec.split('\n### ')[1:]:
    head, body = part.strip('\n').split('\n\n',1)
    key = head.split(' ')[0]
    plain = '\n'.join(r[2:] if r.startswith('> ') else r[1:] for r in body.splitlines())+'\n'
    f = (L/f'ym4d-plan-2553/briefs/{key}.txt')
    print(key, 'verbatim:', plain==f.read_text(), 'sha:', sha(f.read_bytes())==man[f'briefs/{key}.txt'], 'words:', len(plain.split()))
brief = Path(sys.argv[2]).read_text()
zero = (L/'ym4d-plan-2553/briefs/0.txt').read_text().strip()
print('dispatched brief starts with text 0 unchanged:', brief.startswith(zero))
app = brief.split('Process appendix')[1].split('---')[0]
b53 = (L/'committee-Y/BRIEF-2553.txt').read_text()
print('appendix same as in BRIEF-2553:', app.strip()==b53.split('Process appendix')[1].split('---')[0].strip())
