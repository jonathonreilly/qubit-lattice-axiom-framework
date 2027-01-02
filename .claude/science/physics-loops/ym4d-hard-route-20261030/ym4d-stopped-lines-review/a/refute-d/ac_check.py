# GUIDE: does "rho_2(0,s] <= C c_uv s, C universal" and "gap iff a_UV - a_IR = a_UV" survive known theories?
# central charges in units 1/360 (a) and 1/120 (c): scalar a=1,c=1; Weyl a=11/2,c=3; vector a=62,c=12 (from memory)
from fractions import Fraction as F
S,W,V=(F(1),F(1)),(F(11,2),F(3)),(F(62),F(12))
def tot(ns,nw,nv): return (ns*S[0]+nw*W[0]+nv*V[0], ns*S[1]+nw*W[1]+nv*V[1])
for n,x in (("scalar",S),("spinor",W),("vector",V)): print(n,"a/c in the 4(a/c) normalization:",F(x[0],360)/F(x[1],120))
print("name | a_UV c_UV | a_IR c_IR | c_IR/c_UV | a_UV-a_IR >= 0 | a_IR >= c_IR/3 (same units)")
rows=[]
rows.append(("free photons",tot(0,0,1),tot(0,0,1)))
for Nc,Nf in ((3,2),(3,3),(3,16),(2,2)):
    uv=tot(0,2*Nf*Nc,Nc*Nc-1)
    ir=tot(Nf*Nf-1 if Nc>2 else (2*Nf*Nf-Nf-1),0,0) if Nf<9 else uv
    rows.append((("SU(%d), %d massless quarks"%(Nc,Nf))+(" (weak fixed point, leading order)" if Nf>=9 else " (chiral breaking)"),uv,ir))
rows.append(("pure SU(2), gap",tot(0,0,3),tot(0,0,0)))
for n,u,i in rows: print(n,"|",u[0],u[1],"|",i[0],i[1],"|",round(float(i[1]/u[1]),3),"|",u[0]-i[0]>=0,"|",i[0]>=i[1]/3*F(360,120)/3*1 if False else (F(i[0],360)>=F(i[1],120)/3))
aUV=tot(0,0,3)[0]
print("precision needed for pure SU(2): threshold a_IR below that of one free scalar =",float(F(1)/aUV)," of the total; below one vector =",float(F(62)/aUV))
print("universal bound on c_IR/c_UV from a_IR>=c_IR/3 and a_IR<=a_UV for pure SU(2):",float(3*F(aUV,360)/F(tot(0,0,3)[1],120)))
