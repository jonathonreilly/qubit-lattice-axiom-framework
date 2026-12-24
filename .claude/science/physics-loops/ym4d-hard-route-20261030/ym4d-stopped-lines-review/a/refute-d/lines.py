import sys
f=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3]); m=int(sys.argv[4]) if len(sys.argv)>4 else 10**9
L=open(f,encoding="utf-8",errors="replace").read().split("\n")
for i in range(a,min(b,len(L))+1):
    l=L[i-1]
    print(f"{i}\t{l[:m]}"+(" ...<%d>"%len(l) if len(l)>m else ""))
