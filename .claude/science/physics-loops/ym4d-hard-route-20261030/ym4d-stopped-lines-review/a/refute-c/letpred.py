# search the release for any definition or term whose expected type is Prediction _ and whose body starts with let/have
import os,re,sys
root='_releases/OpenAI-YM-20261104/lean'
pat=re.compile(r'Prediction\s+[\w.()]+\s*:=\s*(?:--[^\n]*\n\s*)*(let|have|show|by|@|fun|[\w.]+)',re.S)
from collections import Counter
c=Counter(); ex={}
for d in ('YM','YangMills','Comparators'):
    for dp,dn,fn in os.walk(os.path.join(root,d)):
        for f in fn:
            if not f.endswith('.lean'): continue
            p=os.path.join(dp,f)
            t=open(p,encoding='utf-8',errors='replace').read()
            for m in pat.finditer(t):
                k=m.group(1)
                kk=k if k in('let','have','show','by','@','fun') else 'other'
                c[kk]+=1
                ln=t.count('\n',0,m.start())+1
                ex.setdefault(kk,[]).append((p,ln,t[m.start():m.end()+70].replace('\n',' ')))
print(c)
for k in ('let','have','show','by'):
    for e in ex.get(k,[])[:12]: print(k,e)
print('--- others')
for e in ex.get('other',[])[:12]: print(e)
