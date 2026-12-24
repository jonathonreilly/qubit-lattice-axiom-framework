# for each of the 18 changed files: private declarations in the release source, and whether the added patch lines mention them
import re
patch=open('record/ym4d-lean-replay-astra63/draft-proposed.patch',encoding='utf-8').read().split('\n')
files={}; cur=None
for l in patch:
    m=re.match(r'diff --git a/lean/(\S+) b/lean/',l)
    if m: cur=m.group(1); files[cur]=[]; continue
    if cur and l.startswith('+') and not l.startswith('+++'): files[cur].append(l[1:])
for f,add in files.items():
    src=open('_releases/OpenAI-YM-20261104/lean/'+f,encoding='utf-8').read()
    pr=re.findall(r'private\s+(?:noncomputable\s+)?(?:theorem|lemma|def|abbrev)\s+([^\s({\[:]+)',src)
    txt='\n'.join(add)
    used=[p for p in pr if re.search(r'(?<![\w.])'+re.escape(p)+r'(?![\w])',txt)]
    print('%-95s private %2d  used by added text: %s'%(f,len(pr),used))
