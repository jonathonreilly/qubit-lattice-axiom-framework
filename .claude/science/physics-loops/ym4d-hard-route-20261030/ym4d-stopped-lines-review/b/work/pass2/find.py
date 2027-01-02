import sys,io
f,n,keys=sys.argv[1],int(sys.argv[2]),sys.argv[3:]
L=io.open(f,encoding="utf-8").read().split("\n")[n-1]
for k in keys:
    i=L.find(k)
    print("L%d %r at %d: ...%s..."%(n,k,i,L[max(0,i-350):i+650] if i>=0 else "NOT FOUND"))
    print()
