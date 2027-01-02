# scan each own note (rows 1924-2450) for sentences that name an untried step
import json,re
rl=json.load(open('work/result_lines.json'))
pat=re.compile(r"(never (been )?(tried|tested|attempted|run)|not (yet )?(been )?(tried|attempted|tested here|run here)|untried|untested|did not (try|attempt|run|test)|I have not (tried|attempted|tested)|was not (tried|attempted|tested|run)|were not (tried|attempted|tested|run)|(T\d|test \d) not run|left untested|no row (has )?(tried|tests)|remains? untested|not explored|unexplored|would be (the )?(next|first) (step|test|run)|next (step|test|run) (is|would be))",re.I)
seen=set()
import sys
a,b=int(sys.argv[1]),int(sys.argv[2])
for k,(own,r,u,n) in rl.items():
    num=int(re.match(r'\d+',k).group())
    if not(a<=num<=b) or not own or own in seen: continue
    seen.add(own)
    L=open('record/library/'+own,errors='replace').read().split('\n')
    hits=[]
    for i,l in enumerate(L):
        for m in pat.finditer(l):
            s=max(0,m.start()-170); hits.append((i+1,l[s:m.end()+200].replace('\n',' ')))
    if hits:
        print('=== ',k,own)
        for i,t in hits[:6]: print('  L%d: %s'%(i,t))
