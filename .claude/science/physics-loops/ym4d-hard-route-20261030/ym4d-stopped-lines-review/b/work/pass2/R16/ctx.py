# scratch: print context around a regex in given files
import re, sys
pat = re.compile(sys.argv[1], re.I)
w = int(sys.argv[2]); mx = int(sys.argv[3])
for f in sys.argv[4:]:
    n = 0
    for i, l in enumerate(open(f, encoding="utf-8", errors="replace"), 1):
        for m in pat.finditer(l):
            a = max(0, m.start() - w); b = min(len(l), m.end() + w)
            print("%s:%d: ...%s..." % (f.split("/")[-1], i, l[a:b].strip().replace("\n", " ")))
            n += 1
            break
        if n >= mx: break
