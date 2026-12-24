# print, for every note of rows A..B, the sentence(s) that name the first unproved step
import json,re,sys
rl=json.load(open('work/result_lines.json'))
a,b,cap=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
pat=re.compile(r'(first unproved|FIRST UNPROVED|first (?:open|missing|unpaid|failing) (?:step|input|estimate|lemma)|Open lemma|remaining (?:input|lemma|step)|OPEN:)',re.I)
seen=set()
for k,(own,r,u,n) in sorted(rl.items(),key=lambda kv:(int(re.match(r'\d+',kv[0]).group()),kv[0])):
    num=int(re.match(r'\d+',k).group())
    if not(a<=num<=b) or not own or own in seen: continue
    seen.add(own)
    try: L=open('record/library/'+own,errors='replace').read().split('\n')
    except Exception as e: print(k,own,'ERR',e); continue
    out=[]
    for i,l in enumerate(L):
        m=pat.search(l)
        if m: out.append((i+1,l[max(0,m.start()-40):m.start()+cap].replace('\n',' ')))
    # prefer last occurrence (usually the RESULT line)
    if out:
        i,t=out[-1]; print(f'{k} {own} L{i}: {t}\n')
    else: print(f'{k} {own}: (none)\n')
