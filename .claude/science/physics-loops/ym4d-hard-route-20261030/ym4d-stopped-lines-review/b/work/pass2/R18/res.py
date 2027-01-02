# res.py CAP row row ... : prints for each log row the text from the first RESULT/VERDICT, cap CAP
import re,io,sys
L=io.open('(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record/FINISH.md',encoding='utf-8',errors='replace').read().split('\n')
cap=int(sys.argv[1]); want=sys.argv[2:]
D={}
for i,s in enumerate(L,1):
    m=re.match(r'\|\s*(\d+)\s*\|\s*`?([^`|]*)',s)
    if m: D.setdefault(m.group(1),[]).append((i,m.group(2),s))
for r in want:
    for (i,h,s) in D.get(r,[(0,'NOT FOUND','')]):
        j=min([x for x in (s.find('RESULT'),s.find('VERDICT'),s.find('Verdict')) if x>=0] or [max(0,len(s)-cap)])
        print('L%d row %s %s: %s\n'%(i,r,h,s[j:j+cap]))
