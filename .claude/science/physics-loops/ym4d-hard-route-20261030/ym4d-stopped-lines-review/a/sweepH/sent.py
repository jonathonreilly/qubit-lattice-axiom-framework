# print only sentences matching a regex, with file:line
import sys,re
pat=re.compile(sys.argv[1])
lo=int(sys.argv[2]); hi=int(sys.argv[3])
for f in sys.argv[4:]:
    base=f.split('/')[-1]
    for i,l in enumerate(open(f,encoding='utf-8',errors='replace'),1):
        if i<lo or i>hi: continue
        l=re.sub(r'\]\([^)]*\)',']',l)
        for s in re.split(r'(?<=[.!?])\s+(?=[A-Z\[$*`"“\\])',l.strip()):
            if pat.search(s):
                print(f"{base}:{i}: {s[:420]}")
