import os,re,sys
L='record/library/'
pat=[p for p in sys.argv[1:]]
for f in sorted(os.listdir(L)):
    if not f.endswith('.md'): continue
    if not any(f.startswith(p) for p in pat): continue
    T=open(L+f,errors='replace').read().split('\n')
    r=[i+1 for i,l in enumerate(T) if re.match(r'^\W*RESULT',l)]
    u=[(i+1,l) for i,l in enumerate(T) if re.search(r'first (unproved|missing|unpaid)',l,re.I)]
    print('== %s (%d lines) RESULT@%s'%(f,len(T),r[-3:]))
    for i,l in u[-3:]:
        k=re.search(r'first (unproved|missing|unpaid)',l,re.I).start()
        print('   %d: %s'%(i,l[max(0,k-60):k+260].strip()))
