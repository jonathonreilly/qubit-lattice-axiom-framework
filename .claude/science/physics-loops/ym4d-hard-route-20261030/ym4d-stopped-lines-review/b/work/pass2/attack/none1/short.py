# print condensed later rows: name + text from RESULT on, cut
import sys,re
a,b,lim=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
L=open('record/FINISH.md',encoding='utf-8').read().split('\n')
for i in range(a,b+1):
    s=L[i-1]
    if not s.startswith('| '):
        print(f"[{i}] (cont) {s[:200]}"); continue
    p=s.split('|')
    name=(p[1].strip()+' '+p[2].strip())
    body='|'.join(p[3:])
    k=-1
    for key in ['RESULT (','RESULT:','RESULT','VERDICT','Verdict','DONE','Ended','ENDED']:
        k=body.find(key)
        if k>=0: break
    t=body[max(k,0):max(k,0)+lim]
    print(f"[{i}] {name} :: {t}\n")
