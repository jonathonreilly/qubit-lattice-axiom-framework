import re,io,os,sys,glob
base='record/'
lib='record/library/'
snap='record/ym4d-exercise-1208/committee-snapshot/'
def rd(p):
    return io.open(p,encoding='utf-8',errors='replace').read().split('\n')
cache={}
def lines(p):
    if p not in cache: cache[p]=rd(p)
    return cache[p]
ab={'BUILD':'record/ym4d-fresh-attack-astra63/build.md','B53':'record/ym4d-fresh-attack-astra63/build.md',
'TRANSFER':'record/ym4d-method-transfer-astra63/transfer.md','T56':'record/ym4d-method-transfer-astra63/transfer.md',
'T14':'record/ym4d-method-transfer-1214-astra63/transfer.md','LOG':'record/FINISH.md','FINISH':'record/FINISH.md',
'JREP':snap+'J-opus/report.md','KREP':snap+'K-opus/report.md','LREP':snap+'L-opus/report.md','MREP':snap+'M-opus/report.md',
'HBRIEF':snap+'H-opus/brief-window-step.txt','IBRIEF':snap+'I-opus/brief-window-covariance.txt','SBRIEF':snap+'I-opus/brief-scale-reach.txt',
'CHK2284':lib+'cmtej-checkledgers.md','NC':lib+'cmteh-nexitc-astra62.md','NO':lib+'cmteh-nexito-astra62.md','NS':lib+'cmtei-neutralslice-opus.md','NR':lib+'cmtej-neutral-resolution.md',
'SKEL':lib+'cmtev-skeleton-r1.md','OD':lib+'cmteq-owner-decisions-neon.md'}
rows={}
for f in glob.glob(lib+'*.md'): pass
t=rd('work/pass2/R07.md')
cur=None
names={}
for l in t:
    m=re.match(r'## (\d{4}) (\S+)',l)
    if m: names[m.group(1)]=lib+m.group(2)+'.md'
names.update({'2235':lib+'cmteg-shortstep-fable.md','2241':lib+'cmteg-exit-opus.md','2252':lib+'cmteh-nexito-astra62.md','2269':lib+'cmtei-windowcov-opus.md','2278':lib+'cmtei-averagedstep-opus.md','2271':lib+'cmtei-neutralslice-opus.md','2287':lib+'cmtej-neutral-resolution.md','2284':lib+'cmtej-checkledgers.md','2277':lib+'cmtei-periodicflux-astra62.md','2292':lib+'cmtej-flux-average.md','2273':lib+'cmtei-loopwitness-astra62.md','2290':lib+'cmtej-loop-transfer.md','2312':lib+'cmtel-wallrunning.md','2288':lib+'cmtej-replica-response.md','2257':lib+'cmteh-fluxbridge-opus.md','2309':None})
def norm(s):
    s=s.replace('**','').replace('*','')
    s=re.sub(r'\s+',' ',s)
    return s.strip()
bad=0;ok=0
for i,l in enumerate(t,1):
    m=re.match(r'## (\d{4}) (\S+)',l)
    if m: cur=names[m.group(1)]
    if re.match(r'# [A-Z]',l): cur=None
    for m in re.finditer(r'L(\d+)(?:-L?(\d+))?((?:, ?L\d+(?:-L?\d+)?)*)[^"\n]{0,60}?"([^"\n]{12,})"',l):
        a=int(m.group(1)); b=int(m.group(2) or a); q=m.group(4)
        ls=[(a,b)]
        for mm in re.finditer(r'L(\d+)(?:-L?(\d+))?',m.group(3) or ''): ls.append((int(mm.group(1)),int(mm.group(2) or mm.group(1))))
        pre=l[:m.start()][-160:]
        f=None
        mm=list(re.finditer(r'(BUILD|B53|TRANSFER|T56|T14|LOG|FINISH|JREP|KREP|LREP|MREP|HBRIEF|IBRIEF|SBRIEF|CHK2284|\bNC\b|\bNO\b|\bNS\b|\bNR\b|SKEL|\bOD\b|[Rr]ow (\d{4})|LIB ([\w./-]+\.md)|`?([\w./-]+/report\.md)`?|([\w-]+\.md))',pre))
        cands=[]
        for k in reversed(mm):
            g=k.group(1)
            if k.group(2): cands.append(names.get(k.group(2)))
            elif k.group(3): cands.append(lib+k.group(3))
            elif k.group(4): cands.append(snap+k.group(4).split('committee-snapshot/')[-1])
            elif k.group(5): cands.append(lib+k.group(5))
            else: cands.append(ab[g])
        cands.append(cur)
        qn=norm(q)
        # split at ellipsis
        parts=[p.strip() for p in re.split(r'\.\.\.|\[\.\.\.\]',qn) if len(p.strip())>6]
        found=False
        for c in cands:
            if not c or not os.path.exists(c): continue
            L=lines(c)
            for (x,y) in ls:
                seg=norm(' '.join(L[max(0,x-2):y+1]))
                if all(p in seg for p in parts):
                    found=True;break
            if found: break
        if found: ok+=1
        else:
            bad+=1
            print('R07 L%d: L%s "%s" cands=%s'%(i,m.group(1)+('-'+m.group(2) if m.group(2) else ''),q[:110],[os.path.basename(c) if c else None for c in cands][:3]))
print('ok',ok,'bad',bad)
