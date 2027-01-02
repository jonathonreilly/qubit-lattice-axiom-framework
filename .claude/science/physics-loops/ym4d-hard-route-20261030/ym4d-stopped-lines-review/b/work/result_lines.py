# For every row 1924..2450: own note, line of last RESULT, line of last 'first unproved/outstanding/missing' sentence
import json,re,os
idx=json.load(open('work/rows.json')); f=json.load(open('work/row_files.json'))
out={}
for n in range(1924,2451):
    for k in (str(n),str(n)+'a',str(n)+'b'):
        if k not in idx: continue
        t=idx[k]
        m=re.search(r'(?:Output|output)[^`\n]{0,40}`?library/([A-Za-z0-9_.\-]+?\.md)',t)
        own=None
        if m and os.path.exists('record/library/'+m.group(1)): own=m.group(1)
        else:
            m2=re.match(r'\|\s*\S+\s*\|\s*`([A-Za-z0-9_.\-]+)`',t)
            if m2 and os.path.exists('record/library/'+m2.group(1)+'.md'): own=m2.group(1)+'.md'
        if not own:
            out[k]=[None,None,None,None]; continue
        L=open('record/library/'+own,errors='replace').read().split('\n')
        res=[i+1 for i,l in enumerate(L) if 'RESULT:' in l]
        unp=[i+1 for i,l in enumerate(L) if re.search(r'first (unproved|outstanding|missing)',l,re.I)]
        out[k]=[own,res[-1] if res else None,unp[-1] if unp else None,len(L)]
json.dump(out,open('work/result_lines.json','w'))
for k,v in out.items(): print(k,*v)
