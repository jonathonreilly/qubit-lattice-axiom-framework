# usage: python3 -I ctx.py REGEX BEFORE AFTER MAXHITS FILE...
import re,sys,io
rx=re.compile(sys.argv[1],re.I); b=int(sys.argv[2]); a=int(sys.argv[3]); mx=int(sys.argv[4])
for f in sys.argv[5:]:
    n=0
    for i,l in enumerate(io.open(f,encoding="utf-8",errors="replace"),1):
        for m in rx.finditer(l):
            n+=1
            if n>mx: break
            s=l[max(0,m.start()-b):m.end()+a].replace("\n"," ")
            print(f.split("record/")[-1],"L%d:"%i,"..."+s+"...")
            print()
        if n>mx: break
