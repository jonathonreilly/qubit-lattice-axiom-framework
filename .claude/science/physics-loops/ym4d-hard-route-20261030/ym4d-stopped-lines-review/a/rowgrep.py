import sys,re,importlib.util
a,b=int(sys.argv[1]),int(sys.argv[2]); pats=sys.argv[3:]
av=sys.argv; sys.argv=['rows.py','stat']
sp=importlib.util.spec_from_file_location('rows','work/rows.py'); m=importlib.util.module_from_spec(sp)
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    try: sp.loader.exec_module(m)
    except SystemExit: pass
for n in range(a,b+1):
    for ln,t in m.rows.get(n,[]):
        for p in pats:
            for k in re.finditer(p,t,re.I):
                i=k.start(); print('%d (line %d): ...%s'%(n,ln,t[max(0,i-220):i+300]))
