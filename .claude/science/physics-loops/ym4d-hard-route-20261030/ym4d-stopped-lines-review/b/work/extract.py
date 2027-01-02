# usage: python3 -I work/extract.py FIRST LAST  -> for each row's own note, the RESULT line(s) and first-unproved-step sentences with line numbers
import json,re,os,sys
idx=json.load(open('work/rows.json')); f=json.load(open('work/row_files.json'))
a,b=int(sys.argv[1]),int(sys.argv[2]); cap=int(sys.argv[3]) if len(sys.argv)>3 else 420
pat=re.compile(r'(RESULT:|first unproved|first outstanding|first missing|FIRST UNPROVED|remains? open|stays? open|not attempted|not tried|not done|not run|next step|next row|next target|KILL|K1|K2|K3|K4)',re.I)
seen=set()
for n in range(a,b+1):
    for k in (str(n),str(n)+'a',str(n)+'b'):
        if k not in idx: continue
        t=idx[k]
        # the row's own output: prefer 'Output library/x.md' else first
        m=re.search(r'(?:Output|output)[^`\n]{0,40}`?library/([A-Za-z0-9_.\-]+?\.md)',t)
        own=None
        if m and os.path.exists('record/library/'+m.group(1)): own=m.group(1)
        else:
            m2=re.match(r'\|\s*\S+\s*\|\s*`([A-Za-z0-9_.\-]+)`',t)
            if m2 and os.path.exists('record/library/'+m2.group(1)+'.md'): own=m2.group(1)+'.md'
        print('=== row',k,own)
        if not own or own in seen: continue
        seen.add(own)
        L=open('record/library/'+own,errors='replace').read().split('\n')
        hits=[(i+1,l) for i,l in enumerate(L) if pat.search(l)]
        res=[h for h in hits if 'RESULT:' in h[1]]
        unp=[h for h in hits if re.search(r'first (unproved|outstanding|missing)',h[1],re.I)]
        for i,l in (sorted(set(res[-1:]+unp[-1:]))):
            m=pat.search(l); s=max(0,(re.search(r'RESULT:|first (unproved|outstanding|missing)',l,re.I) or m).start()-60)
            print('   L%d/%d: %s'%(i,len(L),l[s:s+cap]))
