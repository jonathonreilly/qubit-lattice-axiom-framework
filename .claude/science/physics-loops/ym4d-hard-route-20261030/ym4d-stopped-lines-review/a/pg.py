import sys,re
t=open('work/outside/nov15-text/cym.txt',encoding='utf-8').read()
P=re.split(r'\n\[\[page (\d+)\]\]\n',t)
d={int(P[i]):P[i+1] for i in range(1,len(P),2)}
a,b=int(sys.argv[1]),int(sys.argv[2])
for n in range(a,b+1): print('=== PDF page',n); print(d[n])
