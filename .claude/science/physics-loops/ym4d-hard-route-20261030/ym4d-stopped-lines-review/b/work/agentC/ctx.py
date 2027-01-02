import sys,re,os
# usage: ctx.py REGEX width maxhits file...
rx=re.compile(sys.argv[1]); w=int(sys.argv[2]); m=int(sys.argv[3])
for f in sys.argv[4:]:
    n=0
    try:
        fh=open(f,errors='replace')
    except Exception as e:
        print('ERR',f,e); continue
    for i,l in enumerate(fh,1):
        last=-10**9
        for k in rx.finditer(l):
            if k.start()-last< w: continue
            last=k.start()
            s=l[max(0,k.start()-w):k.end()+w].replace('\n',' ')
            print(f"{os.path.basename(os.path.dirname(f))}/{os.path.basename(f)}:{i}: ...{s}...")
            n+=1
            if n>=m: break
        if n>=m: break
