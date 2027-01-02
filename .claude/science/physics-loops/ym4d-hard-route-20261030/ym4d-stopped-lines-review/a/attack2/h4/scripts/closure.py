# Own import-closure counter for the November release.
# usage: python3 -I closure.py ROOT MODULE [MODULE ...]    prints size of the closure of each module and of the union
import os,re,sys,pickle
root=sys.argv[1]; mods=sys.argv[2:]
cache=os.path.join(os.path.dirname(os.path.abspath(__file__)),'graph.pkl')
def build():
    g={}
    for d,ds,fs in os.walk(root):
        ds[:]=[x for x in ds if not x.startswith('.')]
        for f in fs:
            if not f.endswith('.lean'): continue
            p=os.path.join(d,f)
            m=os.path.relpath(p,root)[:-5].replace(os.sep,'.')
            imps=[]
            depth=0
            with open(p,encoding='utf-8',errors='replace') as h:
                for line in h:
                    s=line
                    # strip comments (block comments may open and close on the header lines)
                    out='';i=0
                    while i<len(s):
                        if depth==0 and s.startswith('--',i): break
                        if s.startswith('/-',i): depth+=1;i+=2;continue
                        if depth>0 and s.startswith('-/',i): depth-=1;i+=2;continue
                        if depth==0: out+=s[i]
                        i+=1
                    t=out.strip()
                    if not t: continue
                    if re.match(r'^(module|prelude)\b',t): continue
                    k=re.match(r'^(?:public\s+|private\s+|meta\s+)*import\s+(?:all\s+)?(.*)$',t)
                    if k:
                        imps+=[x for x in k.group(1).split() if x not in('public','private','meta','import','all')]
                        continue
                    break
            g[m]=imps
    return g
if os.path.exists(cache): g=pickle.load(open(cache,'rb'))
else:
    g=build(); pickle.dump(g,open(cache,'wb'))
def clos(ms):
    seen=set();st=list(ms)
    while st:
        m=st.pop()
        if m in seen or m not in g: continue
        seen.add(m); st+=g[m]
    return seen
if __name__=='__main__':
    print('local modules in the release tree:',len(g))
    ext=set(x for v in g.values() for x in v if x not in g)
    print('imported names that are not local files:',len(ext), sorted(x.split('.')[0] for x in ext if True)[:0])
    from collections import Counter
    print(Counter(x.split('.')[0] for x in ext).most_common(12))
    tot=set()
    for m in mods:
        if m not in g: print('NOT FOUND',m); continue
        c=clos([m]); tot|=c
        print('%6d  %s'%(len(c),m))
    if len(mods)>1: print('%6d  union'%len(tot))
