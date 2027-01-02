import sys
# ht.py file headchars tailchars : print head and tail with line numbers
f=sys.argv[1]; h=int(sys.argv[2]); t=int(sys.argv[3])
L=open(f,encoding="utf-8",errors="replace").read().split("\n")
out=[f"{i}\t{l}" for i,l in enumerate(L,1)]
s=0; k=0
for k,l in enumerate(out):
    s+=len(l)+1
    if s>h: break
print("##### HEAD",f,"lines",len(L)); print("\n".join(out[:k+1]))
s=0; j=len(out)-1
while j>k:
    s+=len(out[j])+1
    if s>t: break
    j-=1
print("##### TAIL"); print("\n".join(out[j+1:]))
