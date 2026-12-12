from fractions import Fraction
import itertools
exec(open('family.py').read().split('best=None')[0])
for w in [(1,0,0,0),(7,1,1,0),(7,1,1,-3),(6,1,1,0),(5,1,1,0),(4,1,0,0),(5,1,0,0),(6,1,0,0)]:
    a=pot(*w); a={k:v for k,v in a.items() if v!=0}
    i,t=evaluate(a); print(w,len(a),i,t,Fraction(i*i,t),float(Fraction(i*i,t)))
