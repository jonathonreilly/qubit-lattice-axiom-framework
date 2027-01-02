# usage: python3 -I ctx.py WIDTH FILE PHRASE [PHRASE...]
# prints file:line and the text around each occurrence of a phrase (case-insensitive, plain text)
import sys
w=int(sys.argv[1]); f=sys.argv[2]
L=open(f,encoding='utf-8',errors='replace').read().split('\n')
for ph in sys.argv[3:]:
    n=0
    for i,l in enumerate(L,1):
        k=l.lower().find(ph.lower())
        while k>=0:
            a=max(0,k-w); b=min(len(l),k+len(ph)+w)
            print(f"[{ph[:40]}] {f.split('/')[-1]}:{i}: ...{l[a:b]}...")
            n+=1
            k=l.lower().find(ph.lower(),b)
            if n>6: break
        if n>6: break
    if n==0: print(f"[{ph[:60]}] NOT FOUND in {f.split('/')[-1]}")
