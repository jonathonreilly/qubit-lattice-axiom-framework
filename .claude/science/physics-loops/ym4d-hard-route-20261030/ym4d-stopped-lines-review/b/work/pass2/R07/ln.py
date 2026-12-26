# print given lines of files: ln.py CAP file:line [file:line ...]  (file relative to record/)
import sys,re
cap=int(sys.argv[1])
for a in sys.argv[2:]:
    f,l=a.rsplit(':',1)
    if '-' in l: x,y=map(int,l.split('-'))
    else: x=y=int(l)
    try: L=open('record/'+f,encoding='utf-8',errors='replace').read().split('\n')
    except Exception as e: print('ERR',a,e); continue
    for i in range(x,y+1):
        if i<=len(L):
            t=re.sub(r'\]\((https?:[^)]*)\)',']',L[i-1])
            print(f"{f}:{i}: {t[:cap]}")
    print()
