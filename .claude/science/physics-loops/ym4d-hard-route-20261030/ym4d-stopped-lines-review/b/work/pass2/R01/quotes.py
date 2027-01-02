# Checks every "quoted" string of R01.md against the record and prints where it is found.
import re,sys,os,glob
root="(SSD)/Mac Storage/Work/Codex/ym4d/review-b"
rec=root+"/record/"
md=open(root+"/work/pass2/R01.md",encoding='utf-8').read()
def norm(t):
    t=t.replace('\\(','$').replace('\\)','$')
    t=t.replace(' / ',' ')
    t=re.sub(r'\s+',' ',t)
    t=t.replace('“','"').replace('”','"').replace('’',"'")
    return t.strip()
notes={1:'cmtev-crux-gpt-6.2-astra.md',2:'cmtev-crux-grok-4.7.md',3:'cmtev-crux-gpt-6.2-astra-check.md',4:'cmtev-crux-grok-4.7-check.md',5:'cmtev-crux-grok-4.7-check-2424.md',6:'cmtew-crux-carbon.md',7:'cmtew-crux-carbon-check.md',8:'cmtew-crux-fable-5-2-check.md'}
extra=['library/gap-pinned-cell-gauge-max.md','library/cmteh-checkmixture-astra62.md','library/gap-collapse-frame-check-astra.md','library/gap-solve17-astra62.md','library/gap-brainstorm-max.md','library/cmtey-crux-fable.md','library/gap-solve9-astra62.md','library/gap-neutral-chain-check-astra.md','library/gap-direction8-fable.md','library/cmtew-crux-fable-5-2.md','library/cmtei-checkthermalport-opus.md','committee-Y/opus/brief-crux-y.txt','FINISH.md','library/prior/outside-port-2026-12-12.md','library/prior/outside-credit-2026-12-12.md','library/gap-solve18-astra62.md','library/cmteo-check-sources.md','library/cmtev-skeleton-r1.md']+(sys.argv[1:] or [])
texts={}
def load(f):
    if f not in texts:
        L=open(rec+f,encoding='utf-8',errors='replace').read().split('\n')
        # joined text with line map
        out=[];m=[]
        for i,l in enumerate(L,1):
            n=norm(l)
            out.append(n);m.append(i)
        texts[f]=(out,m)
    return texts[f]
def find(q,f):
    out,m=load(f)
    hits=[i+1 for i,l in enumerate(out) if q in l]
    if hits: return hits
    # across two or three lines
    if f=='FINISH.md': return []
    for span in (2,3):
        for i in range(len(out)-span+1):
            j=norm(' '.join(x for x in out[i:i+span] if x))
            if q in j: return ['%d-%d'%(i+1,i+span)]
    return []
cur=0
parts=re.split(r'(?m)^## ',md)
bad=0
for part in parts[1:]:
    h=part.split('\n',1)[0]
    m=re.match(r'Note (\d)',h)
    k=int(m.group(1)) if m else 0
    body=re.sub(r'\n  ',' ',part)
    body=body.replace('\n',' ')
    for q in re.finditer(r'"([^"]*)"',body):
        t=norm(q.group(1))
        if len(t)<6: continue
        pre=body[max(0,q.start()-70):q.start()]
        post=body[q.end():q.end()+90]
        files=(['library/'+notes[k]] if k else [])+extra+(['library/'+v for v in notes.values()] if not k else ['library/'+v for v in notes.values()])
        res=[]
        seen=set()
        for f in files:
            if f in seen: continue
            seen.add(f)
            hh=find(t,f)
            if hh: res.append((f,hh[:4]))
        tag='OK ' if res else 'MISSING'
        near=re.findall(r'L(\d+)',pre[-60:])
        near2=re.findall(r'L(\d+)',post[:40])
        near3=re.findall(r':(\d+)',pre[-60:]+post[:90])
        lines=set()
        for f,hh in res:
            for x in hh:
                if isinstance(x,int): lines.add(str(x))
                else:
                    a,b=x.split('-'); lines.update(str(z) for z in range(int(a),int(b)+1))
        cited=near[-1:]+near2[:1]+near3
        flag='' if (set(cited)&lines) else 'LINE? cited=%s'%cited
        if not res: bad+=1
        print(tag,flag,'| note',k,'|',t[:90],'|',res[:3],'| ...'+pre[-45:])
print('missing',bad)
