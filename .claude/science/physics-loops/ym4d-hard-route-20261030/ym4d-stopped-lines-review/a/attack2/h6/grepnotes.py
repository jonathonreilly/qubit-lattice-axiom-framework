import re,sys,os,io
# usage: grepnotes.py pattern [path prefix ...]
pat=re.compile(sys.argv[1],re.I)
roots=sys.argv[2:] or ['record/library']
W=160
for root in roots:
    if os.path.isfile(root):
        files=[root]
    else:
        files=[]
        for d,ds,fs in os.walk(root):
            for f in fs:
                if f.endswith(('.md','.txt','.lean','.tex','.log')):
                    files.append(os.path.join(d,f))
    for f in sorted(files):
        try:
            for ln,l in enumerate(io.open(f,encoding='utf-8',errors='replace'),1):
                for m in pat.finditer(l):
                    i=m.start()
                    print('%s:%d: ...%s'%(f,ln,l[max(0,i-W):i+W].replace('\n',' ')))
                    break
        except Exception as e:
            print('ERR',f,e)
