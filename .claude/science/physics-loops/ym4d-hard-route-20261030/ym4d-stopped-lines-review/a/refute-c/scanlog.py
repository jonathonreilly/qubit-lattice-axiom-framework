import sys,re
# scan log rows with line >= start for words; print row number + snippets
pat=re.compile(sys.argv[1], re.I)
start=int(sys.argv[2]); end=int(sys.argv[3])
w=int(sys.argv[4]) if len(sys.argv)>4 else 160
with open('record/FINISH.md',encoding='utf-8',errors='replace') as f:
    for n,l in enumerate(f,1):
        if n<start: continue
        if n>end: break
        ms=list(pat.finditer(l))
        if not ms: continue
        m=re.match(r'\|\s*([0-9]+[a-z]?)',l)
        print('L%d row %s hits=%d'%(n,m.group(1) if m else '-',len(ms)))
        last=-1000
        c=0
        for x in ms:
            if x.start()-last<w: continue
            last=x.start()
            print('    ...'+l[max(0,x.start()-w):x.end()+w].replace('\n',' ')+'...')
            c+=1
            if c>=6: break
