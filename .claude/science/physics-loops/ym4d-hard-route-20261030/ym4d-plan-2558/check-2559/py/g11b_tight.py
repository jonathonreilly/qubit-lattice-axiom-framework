"""G11b. Which instance makes S_end/bound(2) print 1.0000 in G11? Same seed and same draws as G11, nothing changed in the test;
only prints per instance the total relative fall S_1 - S_end, the gain n*lam/(d(1+M)) and one minus the ratio."""
import re,io,contextlib
s=open(__file__.replace('g11b_tight','g11_end_to_end')).read()
s=s.replace("rhs=Sj[1]/(1+n*lam/(2*(1+M)));","rhs=Sj[1]/(1+n*lam/(2*(1+M))); rows.append((1-Sj[1+n]/rhs,1-Sj[1+n]/Sj[1],n*lam/(2*(1+M)),inst));")
s=s.replace("maxdeg=0\nfor inst","maxdeg=0; rows=[]\nfor inst")
with contextlib.redirect_stdout(io.StringIO()) as o: exec(s)
print(o.getvalue().splitlines()[0])
rows.sort()
print('slack 1-ratio | relative fall over the window | gain in (2) | instance')
for r in rows[:4]+rows[-2:]: print('%.3e | %.3e | %.3e | %d'%r)
print('instances with slack <= 0:',sum(r[0]<=0 for r in rows),'of',len(rows))
