# usage: textscan.py root[,root2] maxbytes ctx pattern [pattern...]   (line numbers, context)
import os,re,sys
roots=sys.argv[1].split(','); mx=int(sys.argv[2]); ctx=int(sys.argv[3]); pats=[re.compile(p) for p in sys.argv[4:]]
ext={'.md','.txt','.log','.lean','.tsv','.csv','.json','.jsonl','.item','.sh','.py','.pl','.rb','.source','.pre','.err','.out','','.patch','.toml'}
for root in roots:
    if os.path.isfile(root): files=[root]
    else:
        files=[os.path.join(d,f) for d,_,fs in os.walk(root) for f in fs]
    for p in sorted(files):
        if 'work/attack2/h3' in p: continue
        if os.path.splitext(p)[1] not in ext: continue
        try:
            if os.path.getsize(p)>mx: continue
            t=open(p,encoding='utf-8',errors='replace').read()
        except Exception as e: continue
        for q in pats:
            for m in q.finditer(t):
                i=m.start(); ln=t.count('\n',0,i)+1
                print(f'{p}:{ln}: ...{t[max(0,i-ctx):m.end()+ctx]}'.replace('\n',' '))
