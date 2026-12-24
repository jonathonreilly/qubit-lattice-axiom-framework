import re,sys
p=sys.argv[1]
cur=None;stat={}
decl=re.compile(r'^\+(?:@\[[^\]]*\]\s*)?(?:noncomputable\s+)?(theorem|lemma|def|abbrev|structure|instance|private\s+\w+)\s+(\S+)')
for i,l in enumerate(open(p,encoding='utf-8',errors='replace'),1):
    l=l.rstrip('\n')
    if l.startswith('+++ '): cur=l[6:];stat[cur]=[0,0,[],[]];continue
    if l.startswith('--- ') or l.startswith('diff ') : continue
    if cur is None: continue
    if l.startswith('+'):
        stat[cur][0]+=1
        m=decl.match(l)
        if m: stat[cur][2].append((i,m.group(1),m.group(2)))
    elif l.startswith('-'):
        stat[cur][1]+=1; stat[cur][3].append((i,l[:150]))
for f,(a,b,d,m) in stat.items():
    print(f"{f}: +{a} -{b}")
    for x in d: print("    new",x)
    for x in m: print("    minus",x)
