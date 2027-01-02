# Static check: every dotted name in the added lines of the old draft patch, is it declared anywhere in the release?
# usage: python3 -I names.py REL PATCH
import os,re,sys
root,patch=sys.argv[1:3]
added=[]
for i,l in enumerate(open(patch,encoding='utf-8'),1):
    if l.startswith('+') and not l.startswith('+++'):
        added.append((i,re.sub(r'--.*','',l[1:].rstrip('\n'))))
tok=re.compile(r"(?<![\w.'])((?:_root_\.)?(?:YM|YangMills|PhysicalMatching|IssuedBridge|IssuedMaxwell|WilsonProof|R2I|MSbar|NativeFVAPlateau|WilsonFundedWindowMenu|WilsonReportingAbsoluteInlet\w*|WilsonOriginal\w*|WilsonWindow\w*|StageTariff|Vision|SourceOnlyGraphSum|OPE|Push|FullVolume|Next|Jams|Luna|Mallow|Muse)(?:\.[\w'₀-₉]+)+)")
want={}
for i,l in added:
    for m in tok.finditer(l):
        n=m.group(1).replace('_root_.','')
        want.setdefault(n,[]).append(i)
newdecl=set()
decl=re.compile(r"^\s*(?:@\[[^\]]*\]\s*)*(?:(?:noncomputable|protected|private|unsafe|partial|scoped|local|nonrec)\s+)*(theorem|lemma|def|abbrev|structure|class|inductive|instance|opaque|axiom|export)\s+([^\s:({\[]+)(.*)")
lastnames={n.split('.')[-1] for n in want}|{x for n in want for x in n.split('.')}
full={}
def scan(path,mod):
    st=[]
    for ln,l in enumerate(open(path,encoding='utf-8',errors='replace'),1):
        s=l.strip()
        m=re.match(r'^namespace\s+(\S+)',s)
        if m: st.append(('n',m.group(1)));continue
        m=re.match(r'^(?:noncomputable\s+|public\s+|@\[expose\]\s+)*section\b\s*(\S*)',s)
        if m: st.append(('s',m.group(1)));continue
        if re.match(r'^end\b',s):
            if st: st.pop()
            continue
        m=decl.match(l)
        if m:
            name=m.group(2)
            if m.group(1)=='export':
                full.setdefault('EXPORT '+name+' '+m.group(3)[:150],[]).append((mod,ln));continue
            if name.split('.')[-1] not in lastnames: continue
            ns='.'.join(x[1] for x in st if x[0]=='n').replace('_root_.','')
            f=name[7:] if name.startswith('_root_.') else (ns+'.'+name if ns else name)
            full.setdefault(f,[]).append((mod,ln))
for d,ds,fs in os.walk(root):
    ds[:]=[x for x in ds if not x.startswith('.')]
    for f in fs:
        if f.endswith('.lean'):
            p=os.path.join(d,f); scan(p,os.path.relpath(p,root))
suff={}
for f in full:
    parts=f.split('.')
    for k in range(len(parts)): suff.setdefault('.'.join(parts[k:]),set()).add(f)
print('dotted names in the draft:',len(want))
nf=[]
for n in sorted(want):
    exact=n in full
    rel=suff.get(n,set())
    # maybe the last parts are fields/projections of something declared
    base=None
    p=n.split('.')
    for k in range(len(p)-1,1,-1):
        b='.'.join(p[:k])
        if b in full or b in suff: base=b;break
    if not exact and not rel:
        nf.append(n); print('NOT DECLARED UNDER THIS NAME:',n,'patch lines',want[n][:6],'| longest declared prefix:',base)
print('found:',len(want)-len(nf))
print('exports in the release:',[k for k in full if k.startswith('EXPORT')][:20])
