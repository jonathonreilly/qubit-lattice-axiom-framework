import io
s=io.open('work/v6-part4-5.md',encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90])
    s=s.replace(o,n)
def cut(start,end,new):
    global s
    i=s.index(start); j=s.index(end,i)
    s=s[:i]+new+s[j:]

# 4.2 consequence
cut('*Consequence.* For (E0) and for S(b;b^3)','As a GUIDE (hand estimate with a string and glueball model)' if 'As a GUIDE (hand estimate with a string and glueball model)' in s else 'As a GUIDE',
'''*Consequence (PROVED).* For (E0) and for S(b;b^3): no theorem "one-box value at most c implies a gap" that uses only the listed facts can have c at or above the
Weyl value. For (E1) to (E4) the two-vacua value is the lower one. The datum F = log 2 itself is not a torus datum, because its top eigenvalue is double. Take instead (the referee's datum)

  F_eps(L) = log(1 + exp(-eps V)), eps > 0.

It is a torus datum with a simple top. Its gap on the cube of side D is eps D^3, so D times the gap tends to 0 with eps. For eps -> 0 its one-box values tend to the two-vacua values from below: the terms of first order in eps cancel, those of second order are
negative for (E0), (E1) and (E4), and (E2) is exp(-8 eps M^4). (E3) is (E1) with another name for the side. So no theorem "one-box value at most c implies a gap of at least kappa/D on the cube of side D", with a fixed kappa > 0, can have c at or above the two-vacua value. The criteria on file are of this form.
For theorems that promise only some gap the bound is row 705's (the 4D Ising model at large J; "above" instead of "at or above"), PROVED GIVEN two recalled facts.

''')
rep('As a GUIDE (hand estimate with a string and glueball model):\neven with','*Sizes, as a GUIDE* (hand estimate with a string and glueball model, repeated by the referee): even with') if 'As a GUIDE (hand estimate with a string and glueball model):\neven with' in s else None
io.open('work/v9-part4-5.md','w',encoding='utf-8').write(s)
i=s.index('### 4.2'); print(s[i:i+5200])
