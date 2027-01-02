import re,sys
t=open('work/outside/nov15-text/cym.txt',encoding='utf-8').read()
P=re.split(r'\n\[\[page (\d+)\]\]\n',t); d={int(P[i]):P[i+1] for i in range(1,len(P),2)}
a,b,pat=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
for n in range(a,b+1):
    L=d[n].split('\n')
    for i,l in enumerate(L):
        if re.search(pat,l,re.I): print(n,'|',l.strip()[:170])
