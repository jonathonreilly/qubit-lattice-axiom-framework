# prints the neighbourhood of a phrase in a given line of a file (reading aid only)
import sys
f,n,ph=sys.argv[1],int(sys.argv[2]),sys.argv[3]
w=int(sys.argv[4]) if len(sys.argv)>4 else 250
with open(f,encoding='utf-8') as fh:
    for i,l in enumerate(fh,1):
        if i==n:
            k=l.find(ph)
            print(f"[{f.split('/')[-1]}:{n}] found={k>=0}")
            if k>=0: print(l[max(0,k-w):k+len(ph)+w].strip())
            break
