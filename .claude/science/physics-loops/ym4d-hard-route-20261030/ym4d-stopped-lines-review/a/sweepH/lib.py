# helper for gen.py: quotes are checked against the source line (markdown links stripped)
import re
B="(SSD)/Mac Storage/Work/Codex/ym4d/review-a/"
L=B+"_astra-thread/.claude/science/physics-loops/ym4d-gap-20261215/"
T=B+"_astra-thread/research/mass-gap/ym4d-20261215/"
bad=[]; count=[0]
def path(k):
    if k=="G": return L+"GOAL.md"
    if k=="P": return L+"parts/gap.md"
    if k=="S": return L+"parts/gap--slow-sectors.md"
    if k=="R2": return B+"work/thread-readme2.txt"
    if k=="LOG": return B+"_astra-thread/LOG.txt"
    if k=="OP": return B+"record/library/check-astra-thread-r63-opus.md"
    if k=="FA": return B+"record/library/check-astra-thread-tr42-fable.md"
    if k.startswith("F/"): return T+"followup/"+k[2:]
    if k.startswith("L/"): return L+k[2:]
    if k.startswith("T/"): return T+k[2:]
    return B+k
cache={}
def lines(k):
    if k not in cache: cache[k]=open(path(k),encoding='utf-8',errors='replace').read().split('\n')
    return cache[k]
def norm(s):
    s=re.sub(r'\]\([^)]*\)',']',s); s=re.sub(r'<[a-z0-9A-Z_./#-]+\.(md|py|txt)[^>]*>','',s)
    s=s.replace('[','').replace(']','').replace('*','').replace('`','')
    return re.sub(r'\s+',' ',s).strip().lower()
def q(k,ln,text):
    """verified quotation: file key, line number (or 'a-b' range), text"""
    count[0]+=1
    a,b=(map(int,ln.split('-')) if isinstance(ln,str) and '-' in ln else (int(ln),int(ln)))
    src=norm(' '.join(lines(k)[a-1:b]))
    parts=[norm(p) for p in text.split(' … ')]
    pos=0
    for p in parts:
        j=src.find(p,pos)
        if j<0:
            bad.append((k,ln,text)); break
        pos=j+len(p)
    return '"%s" (%s:%s)'%(text,k,ln)
