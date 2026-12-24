import re,os,sys
s=open('review.md',encoding='utf-8').read()
qs=sorted(set(q for q in re.findall(r'"([^"\n]{12,200})"',s)))
def norm(t):
    t=t.replace('\u2019',"'").replace('\u2018',"'").replace('\u201c','"').replace('\u201d','"').replace('\u2013','-').replace('\u2014','-').replace('\u2011','-')
    t=re.sub(r'[*`_$\\]','',t); t=re.sub(r'\s+',' ',t); return t.lower()
need={q:norm(q) for q in qs}; found={q:[] for q in qs}
for root,d,fs in os.walk('record'):
    for f in fs:
        if not f.endswith(('.md','.txt','.lean','.patch','.log')): continue
        p=os.path.join(root,f)
        try: t=norm(open(p,encoding='utf-8',errors='replace').read())
        except Exception as e: continue
        for q,n in need.items():
            if len(found[q])<3 and n in t: found[q].append(p)
for q in qs: print('OK ' if found[q] else 'MISSING', '|', q, '|', ', '.join(found[q])[:200])
