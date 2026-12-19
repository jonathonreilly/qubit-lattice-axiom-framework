# Variant of the Opus F7 majorant (carbon5/check-opus/majorant.py, copied unchanged as
# majorant_opus_copy.py) for agy's paired rungs: a kick into a rung costs c_+ (not x'),
# and a rung row has ONE external axial rung neighbour (its partner is internal) instead of two.
# Float fixed point (guide) + exact Fraction check of a rounded-up table.
from fractions import Fraction as Fr
from math import ceil
cp = Fr(129953077407,10**12)+Fr(1656901737,10**11); y = Fr(51,400); g = cp  # g: rung coeff
def rows(v, cp, y, g, eps=0):
    An,Ae,P,O,Un,Ue,Up,Uo,Rn,Re,Ro = v
    rn=cp*An; re=y*Ae; kick=max(cp*An,y*Ae)
    Ln=cp*Un; Le=y*Ue; uk=max(cp*Un,y*Ue)
    R=max(Rn,Re,Ro); rk=max(cp*Rn,y*Re)
    return [
      eps+max(1+3*cp*An+g*P+max(g*O,rn*kick), 1+2*cp*An+y*Ae+g*P+max(g*O,rn*kick)),
      eps+1+4*cp*An+g*P+max(g*O,re*kick),
      eps+5+4*cp*An+y*Ae+max(g*P, y*Ae+0*P),   # one external axial rung or one end spoke
      eps+4*cp*An+y*Ae+max(g*O, y*Ae+0*O),
      eps+max(1+3*cp*Un+g*Up+max(g*Uo,Ln+rn*uk), 1+2*cp*Un+y*Ue+g*Up+max(g*Uo,Ln+rn*uk)),
      eps+1+4*cp*Un+g*Up+max(g*Uo,Le+re*uk),
      eps+1+4*cp*Un+y*Ue+max(g*Up, y*Ue),
      eps+1+4*cp*Un+y*Ue+max(g*Uo, y*Ue),
      eps+max(1+3*cp*R+(2-c)*g*Ro+c*(Ln+rn*rk) for c in (0,1,2)),
      eps+max(1+4*cp*R+(2-c)*g*Ro+c*(Le+re*rk) for c in (0,1,2)),
      eps+1+4*cp*R+y*Re+max(g*Ro, y*Re)]
v=[0.0]*11
for it in range(200000):
    w = rows(v, float(cp), float(y), float(g), 2e-2)
    if max(w)>1e9: print("diverges"); break
    if sum(abs(a-b) for a,b in zip(v,w))<1e-12: v=w; break
    v=w
V=[Fr(ceil(x*1000+1),1000) for x in v]
chk = rows(V, cp, y, g, 0)
print("exact ok:", all(a>=b for a,b in zip(V,chk)))
R=max(V[8:11]); print("cap = 3*max(cp,y)*R =", float(3*max(cp,y)*R), "table", [float(x) for x in V])
