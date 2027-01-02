import os,re
pats=[r'\by\(t\)[^.$]{0,60}(?:bounded|O\(1\))', r'bounded[^.]{0,50}\by\(t\)', r'bounded \\?\(?y\\?\)?\b', r'\\?\(?\by\\?\)? is bounded', r'\by\b[^.]{0,20}(?:stays|remains|is) bounded',
      r'\b[XY]\(t\)[^.]{0,40}bounded', r'bounded[^.]{0,40}\b[XY]\(t\)', r'c_\{?\\?(?:rm|mathrm)?\s*\{?UV', r'rho(?:_2)?\(\(0,\s*[a-z]\^?2?\]\)', r'rho(?:_2)?\(\(0,\s*[a-z]\]\)', r'O\(t\^\{-10\}\)', r't\^\{10\}\s*C', r'A_-', r'O\(1\) curl', r'curl reading[^.]{0,60}(?:bounded|grow)', r'no growth']
cps=[(p,re.compile(p)) for p in pats]
root='record/library'
for f in sorted(os.listdir(root)):
    if not re.match(r'(plan-|next-plan|check-)',f) or not f.endswith('.md'): continue
    if f.startswith('stopped-lines'): continue
    t=open(os.path.join(root,f),encoding='utf-8',errors='replace').read()
    for n,l in enumerate(t.split('\n'),1):
        for p,c in cps:
            for m in c.finditer(l):
                a=max(0,m.start()-90); b=min(len(l),m.end()+110)
                print(f"{f}:{n} [{p[:22]}] ...{l[a:b]}...")
