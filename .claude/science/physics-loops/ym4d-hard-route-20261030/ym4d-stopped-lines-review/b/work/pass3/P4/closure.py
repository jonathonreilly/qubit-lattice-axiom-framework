# import graph among the copies in work/pass3/sa-release (read only)
import os,re,sys
d=sys.argv[1]
mods={}
for f in os.listdir(d):
    if f.endswith('.lean'):
        t=open(os.path.join(d,f),encoding='utf-8').read()
        mods[f[:-5]]=[m.split('.')[-1] for m in re.findall(r'^import\s+(\S+)',t,re.M)]
have=set(mods)
roots=sys.argv[2:]
for r in roots:
    seen=set();st=[r]
    while st:
        x=st.pop()
        if x in seen: continue
        seen.add(x)
        st+= [y for y in mods.get(x,[]) if y in have]
    print(r,'reaches',len(seen)-1,'of',len(have),'copies:',sorted(seen-{r}))
allimp=set(y for v in mods.values() for y in v)
print('copies not imported by any other copy:',len(have-allimp))
