import os,re,sys
# places where the critical power of the curl / spin-two measure is stated: v^5, t^{-10}, rho_2((0,..]) = O(..)
pats=[r'b\(v\)=[oO]\(v\^\{?[0-9.+\\a-z-]+\}?',r'\\rho_\{?2\}?\(\(0,[^\]]{1,24}\]\)\s*=?\s*(?:\\le|[oO]_?[a-zA-Z\\]*\()',r'O\(v\^5\)|o\(v\^5\)|o\(v\^4\)',r'critical power',r'BM\.1']
cp=[re.compile(p) for p in pats]
for p in sys.argv[1:]:
    for i,l in enumerate(open(p,encoding='utf-8',errors='replace'),1):
        for c in cp:
            m=c.search(l)
            if m:
                print(os.path.basename(os.path.dirname(p))[5:30]+'/'+os.path.basename(p)+':'+str(i),'|',l[max(0,m.start()-150):m.end()+170].strip().replace('\n',' ')); break
