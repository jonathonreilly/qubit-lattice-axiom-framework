import re,os,sys
# lists every `file.md` Lnnn reference in the given files, with the text of the line, and flags missing files or lines
lib='record/library/'
short={'B53':'record/ym4d-fresh-attack-astra63/build.md','T56':'record/ym4d-method-transfer-astra63/transfer.md','T63':'record/ym4d-method-transfer-1214-astra63/transfer.md'}
cache={}
out=[]
for fn in sys.argv[1:]:
    for ln,t in enumerate(open(fn),1):
        for m in re.finditer(r'`([A-Za-z0-9_./\-]+\.md)`((?:[^`|]{0,40}?L\d+(?:[–-]\d+)?(?:(?:, | and |, input \(F\) near )L?\d+(?:[–-]\d+)?)*)?)',t):
            f=m.group(1); refs=re.findall(r'L?(\d+)(?:[–-](\d+))?',m.group(2)) if 'L' in m.group(2) else []
            p=None
            for c in (lib+f,'record/'+f,f):
                if os.path.exists(c): p=c;break
            if p is None: out.append((fn,ln,f,'MISSING FILE','')); continue
            L=open(p,errors='replace').read().split('\n')
            if not refs: out.append((fn,ln,f,'(no line)','')); continue
            for a,b in refs:
                a=int(a); 
                if a>len(L): out.append((fn,ln,f,'L%d BEYOND END %d'%(a,len(L)),'')); continue
                out.append((fn,ln,f,'L%d'%a,L[a-1][:140].replace('\n',' ')))
for fn in sys.argv[1:]:
    for ln,t in enumerate(open(fn),1):
        for m in re.finditer(r'\b(B53|T56|T63) (L\d+(?:[–-]\d+)?(?:(?:, | and )L?\d+(?:[–-]\d+)?)*)',t):
            f=m.group(1)
            if f not in cache: cache[f]=open(short[f],errors='replace').read().split('\n')
            L=cache[f]
            for a,b in re.findall(r'L?(\d+)(?:[–-](\d+))?',m.group(2)):
                for x in [a]+([b] if b else []):
                    x=int(x)
                    out.append((fn,ln,f,'L%d BEYOND END'%x if x>len(L) else 'L%d'%x,'' if x>len(L) else L[x-1][:140]))
for o in out: print('%s:%d %s %s | %s'%(os.path.basename(o[0]),o[1],o[2],o[3],o[4]))
