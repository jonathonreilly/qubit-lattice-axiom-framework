# quasi-2D doubling defect of the blocked model at beta_23=0: F(R) = 4 log Z(R,R,T,T) - log Z(2R,2R,T,T);  dF/dB = 4 V_R [E_R - E_2R], E = P01 + 4 PM
import sys,re,math
d={}
for l in open(sys.argv[1]):
    h,r=l.split("|"); h=h.split(); v=[(float(a),float(b)) for a,b in re.findall(r"(-?[\d.]+)\(([\d.]+)\)",r)]
    d[(int(h[0]),float(h[3]))]=(int(h[1]),v[4],v[5])
R=min(k[0] for k in d); Bs=sorted(k[1] for k in d if k[0]==R); F=0;e2=0;prev=None
for B in Bs:
    T,a,b=d[(R,B)]; _,A,C=d[(2*R,B)]; V=R*R*T*T
    f=4*V*((a[0]-A[0])+4*(b[0]-C[0])); e=4*V*math.sqrt(a[1]**2+A[1]**2+16*(b[1]**2+C[1]**2))
    if prev: F+=(B-prev[0])*(f+prev[1])/2; e2+=((B-prev[0])/2)**2*(e*e+prev[2]**2)
    prev=(B,f,e); print("B %.2f  dF/dB %7.2f (%.2f)   F(B)-F(%.1f) = %6.2f (%.2f)"%(B,f,e,Bs[0],F,math.sqrt(e2)))
print("sign-sector prediction for the rise at T=2: 15 log 2 = %.2f"%(15*math.log(2)))
