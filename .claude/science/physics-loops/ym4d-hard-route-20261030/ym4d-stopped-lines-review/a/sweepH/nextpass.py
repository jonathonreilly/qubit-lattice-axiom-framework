# lists every passage starting with "Next" in F/*.md, by round number
import re,os,sys
F="(SSD)/Mac Storage/Work/Codex/ym4d/review-a/_astra-thread/research/mass-gap/ym4d-20261215/followup"
lo,hi,cut=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
out=[]
for f in os.listdir(F):
    if not f.endswith('.md') or f.startswith('._'): continue
    m=re.search(r'(\d+)([a-z]*)\.md$',f) or re.search(r'(\d+)([a-z]*)-?[a-z]*\.md$',f)
    r=int(m.group(1)) if m else 0
    if not lo<=r<=hi: continue
    s=open(os.path.join(F,f),encoding='utf-8',errors='replace').read()
    for i,l in enumerate(s.split('\n'),1):
        for mm in re.finditer(r'(\*\*Next[^*]*\*\*|(?<=[.*] )Next\b|^Next\b)',l):
            t=re.sub(r'\]\([^)]*\)',']',l[mm.start():mm.start()+cut*2])[:cut]
            out.append((r,f,i,t)); break
out.sort()
for r,f,i,t in out: print('%s:%d| %s'%(f,i,t))
print(len(out))
