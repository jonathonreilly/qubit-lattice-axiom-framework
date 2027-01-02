import json,re,os,sys,collections
base='(SSD)/Mac Storage/Work/Codex/ym4d/review-b'
rows=json.load(open(base+'/work/rows.json'))
# names of notes in rows 1924..2440
def num(k):
    m=re.match(r'(\d+)',str(k)); return int(m.group(1)) if m else -1
names=collections.defaultdict(set)
for k,v in rows.items():
    n=num(k)
    if 1924<=n<=2440:
        s=v if isinstance(v,str) else json.dumps(v)
        m=re.match(r'\|\s*[^|]*\|\s*`([^`]+)`',s)
        if m: names[m.group(1)].add(n)
        for f in re.findall(r'library/((?:prior/)?[A-Za-z0-9_.\-]+)\.md',s):
            b=os.path.basename(f)
            if m and (b==m.group(1) or b.startswith(m.group(1))): names[b].add(n)
exist={os.path.basename(f)[:-3] for d,_,fs in os.walk(base+'/record/library') for f in fs if f.endswith('.md')}
pat=re.compile(r'([A-Za-z0-9][A-Za-z0-9_\-]+)\.md')
hits=collections.defaultdict(lambda: collections.defaultdict(list))
skipdirs={'packets'}
for root in ('record','_astra-thread'):
    for d,ds,fs in os.walk(os.path.join(base,root)):
        rel=os.path.relpath(d,base)
        if rel.startswith('record/library'): ds[:]=[]; continue
        ds[:]=[x for x in ds if x not in skipdirs]
        for f in fs:
            if not f.endswith('.md') and not f.endswith('.txt'): continue
            p=os.path.join(d,f)
            if rel=='record' and f in ('FINISH.md','QUEUE_DONE.md'): continue
            try: txt=open(p,errors='replace').read()
            except Exception: continue
            if len(txt)>12_000_000: continue
            for i,line in enumerate(txt.split('\n'),1):
                for b in pat.findall(line):
                    if b in names and b in exist:
                        hits[b][os.path.relpath(p,base)].append(i)
out=[]
bigre=re.compile(r'(astra63|1214|opus56|committee|thread|exercise|scan)')
for b in sorted(hits,key=lambda b:min(names[b])):
    fl=hits[b]
    s='; '.join(f"{p.replace('record/','')}:{','.join(map(str,ls[:12]))}{'…' if len(ls)>12 else ''}" for p,ls in sorted(fl.items()) if not re.search(r'(prompt|snapshot|survey|index|INDEX|inventory|TASK|BRIEF|brief)',p))
    if s: out.append(f"{min(names[b])}\t{b}\t{s}")
open(base+'/work/citeall.out','w').write('\n'.join(out))
print(len(names),len(hits),len(out))
