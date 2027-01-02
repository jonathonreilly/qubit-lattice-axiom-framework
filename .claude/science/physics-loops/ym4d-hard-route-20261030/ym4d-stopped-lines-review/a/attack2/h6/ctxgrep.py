import re,sys,io
f=sys.argv[1]; pat=re.compile(sys.argv[2],re.I); lo=int(sys.argv[3]) if len(sys.argv)>3 else 1; hi=int(sys.argv[4]) if len(sys.argv)>4 else 10**9; W=int(sys.argv[5]) if len(sys.argv)>5 else 200
for ln,l in enumerate(io.open(f,encoding='utf-8',errors='replace'),1):
    if ln<lo or ln>hi: continue
    for m in pat.finditer(l):
        i=m.start(); print('%d: ...%s'%(ln,l[max(0,i-W):i+W].replace('\n',' ')))
        break
