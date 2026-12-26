# count terms given at type `Prediction G`-like, leaving out the other two types of the same name (Tokens.lean: Prediction ι ; XSpace/Forecast.lean: Prediction G d)
import os,re
from collections import Counter
root='_releases/OpenAI-YM-20261104/lean'
pat=re.compile(r'(?<![\w.])(?:[\w.]*\.)?Prediction\s+([\w.]+|\([^()]*\))\s*:=\s*(?:--[^\n]*\n\s*)*(let|have|show|by|@|fun|[\w.]+)',re.S)
c=Counter(); skipped=Counter()
for d in ('YM','YangMills','Comparators'):
    for dp,dn,fn in os.walk(os.path.join(root,d)):
        for f in fn:
            if not f.endswith('.lean'): continue
            p=os.path.join(dp,f); t=open(p,encoding='utf-8',errors='replace').read()
            for m in pat.finditer(t):
                k=m.group(2); kk=k if k in('let','have','show','by','@','fun') else 'other'
                if m.group(1).startswith('ι') or 'MatchingLedger' in p or 'XSpace/' in p: skipped[kk]+=1
                else: c[kk]+=1
print(dict(c),sum(c.values()),'skipped',dict(skipped))
