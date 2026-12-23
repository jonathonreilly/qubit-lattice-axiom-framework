import sys,re,os,hashlib
plan,briefs=sys.argv[1:3]
t=open(plan,encoding='utf-8').read()
sec=t[t.index('## 2. Sendable bodies'):t.index('## 3. Rules after the returns')]
heads=re.findall(r'^### (\S+) ·.*?\n\n~~~text\n(.*?)\n~~~',sec,flags=re.S|re.M)
files=sorted(os.listdir(briefs))
print('files',files)
for tag,body in heads:
    p=os.path.join(briefs,tag+'.txt')
    f=open(p,encoding='utf-8').read()
    print(tag,'identical' if f.rstrip('\n')==body.rstrip('\n') else 'DIFFERENT',len(body),hashlib.sha256(f.encode()).hexdigest()[:16])
