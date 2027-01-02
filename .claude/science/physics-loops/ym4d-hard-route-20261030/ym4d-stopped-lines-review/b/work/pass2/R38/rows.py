import re,sys
a,b,n=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
with open('record/FINISH.md') as f:
    for i,l in enumerate(f,1):
        m=re.match(r'\| (\d+)[A-Za-z]* \| ([^|]*)\|(.*)',l)
        if m and a<=int(m.group(1))<=b:
            body=m.group(3)
            k=body.find('RESULT')
            s=body[k:k+n] if k>=0 else body[-n:]
            print(f"F:{i} {m.group(1)} {m.group(2).strip()} :: {s.strip()}\n")
