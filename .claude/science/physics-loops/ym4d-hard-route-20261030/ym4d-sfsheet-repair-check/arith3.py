from fractions import Fraction as Fr
import math, random
ok=lambda name,cond: print(("OK  " if cond else "FAIL"),name)
# c bounds
ln3_lo = 2*sum(Fr(1,(2*k+1)*2**(2*k+1)) for k in range(0,6))   # partial sum of 2 artanh(1/2), all terms positive
ok("log3 > 13/12 from first two terms", 2*(Fr(1,2)+Fr(1,24))==Fr(13,12))
ok("pi^2<10 via pi<22/7", Fr(22,7)**2<10)
c_lo=Fr(11,3)*Fr(13,12)/10
ok("c > 143/360",c_lo==Fr(143,360))
ok("143/360-1/16-20/81 > 1/12",c_lo-Fr(1,16)-Fr(20,81)>Fr(1,12))
print("  margin 143/360-1/16-20/81 =",c_lo-Fr(1,16)-Fr(20,81))
ok("20/81 < c-1/16 needs c>401/1296; 143/360>401/1296",Fr(143,360)>Fr(20,81)+Fr(1,16))
print("  c float",11*math.log(3)/(3*math.pi**2)," 401/1296=",float(Fr(401,1296)))
# upper bound of c
e11=sum(Fr(11,10)**k/math.factorial(k) for k in range(6))
ok("exp(11/10)>3 from series through degree 5",e11>3)
ok("c<121/270<53/108",Fr(11,27)*Fr(11,10)==Fr(121,270) and Fr(121,270)<Fr(53,108))
ok("239/1296=20/81-1/16",Fr(20,81)-Fr(1,16)==Fr(239,1296))
ok("1/16-3*239/1296=-53/108",Fr(1,16)-3*Fr(239,1296)==Fr(-53,108))
ok("K7 -160a/81",Fr(200,81)-3*Fr(40,27)==Fr(-160,81))
# losses
for d,exp_s,exp_i in ((4,Fr(3,32),Fr(3,16)),(5,Fr(1,10),Fr(9,40))):
    st=Fr(d-1,8*d); inn=4*Fr(3,2)**d/(27*d)
    ok(f"d={d} losses",st==exp_s and inn==exp_i)
ok("4D joint loss 1/16",Fr(2,9)*(Fr(3,32)+Fr(3,16))==Fr(1,16))
ok("5D joint loss 13/180",Fr(2,9)*(Fr(1,10)+Fr(9,40))==Fr(13,180))
ok("5D Wilson part 242/405",3*(1-Fr(1,243))/5==Fr(242,405))
ok("4D Wilson part 20/81",(1-Fr(1,81))/4==Fr(20,81))
# ratio identity with symmetric functions: roots of y^3-6y^2+9y-g ; sum f(x)/(A+x)
def sums(A,g):
    # power sums of roots x: e1=6,e2=9,e3=g
    e1,e2,e3=Fr(6),Fr(9),Fr(g)
    p=[Fr(3),e1]; p.append(e1*p[1]-2*e2); p.append(e1*p[2]-e2*p[1]+3*e3)
    Pv=A**3+6*A**2+9*A+g; dP=3*A**2+12*A+9
    inv=dP/Pv  # sum 1/(A+x)
    # f(x)/(A+x) for polynomial f with coeffs: divide
    def s(coeffs):  # coeffs low->high
        # synthetic division by (x+A)
        n=len(coeffs)-1; q=[Fr(0)]*n; r=Fr(0)
        acc=Fr(0)
        for k in range(n,-1,-1):
            acc=acc*(-A)+coeffs[k] if k<n else Fr(coeffs[n])
            if k>0: q[k-1]=acc
        r=acc
        return sum(q[k]*p[k] for k in range(n))+r*inv
    return s([0,3,-1]), s([9,-6,1])   # x(3-x), (3-x)^2
random.seed(1)
good=True; inrange=True
for _ in range(300):
    A=Fr(random.randint(0,4000),random.randint(1,300)); g=Fr(random.randint(0,4000),1000)
    s1,s2=sums(A,g)
    r=-s1/(3*s2); rf=-(A+1)*g/(3*(3*(A+3)**2-(A+4)*g))
    good&= (r==rf); inrange&= (Fr(-1,8)<=r<=0)
ok("ratio closed form (300 random rational A>=0, g in [0,4])",good); ok("ratio in [-1/8,0]",inrange)
# numeric spot check with actual cos roots
k=1.234; A=0.7; xs=[2-2*math.cos((k+2*math.pi*j)/3) for j in range(3)]
g=2-2*math.cos(k)
print("  roots satisfy x(3-x)^2=g:",[round(x*(3-x)**2-g,12) for x in xs], " sum x, sum x^2:",round(sum(xs),12),round(sum(x*x for x in xs),12))
# -4/33 at k=pi e1, mu=2, nu=1: other coords q=0 -> A=a_2+a_3+a_4 at q=0? aliases with A=0 for nu=1 coordinate fixed others zero
s1,s2=sums(Fr(0),Fr(4)); ok("ratio -4/33 at A=0,g=4",-s1/(3*s2)==Fr(-4,33))
w=[Fr(9,11),Fr(15,11),Fr(9,11)]
ok("same -4/33 from (2) weights t1^2-2/3",sum((t*t-Fr(2,3))*w[t+1] for t in (-1,0,1))/sum(w)==Fr(-4,33))
# prefix inequalities on w=1-x/3 for actual alias triples (exact rational sample on a grid of cos)
bad=0
for i in range(2001):
    kk=math.pi*i/2000
    xs=sorted(2-2*math.cos((kk+2*math.pi*j)/3) for j in range(3))
    ws=[1-x/3 for x in xs]
    for m in (1,2,3):
        if sum(ws[:m])>1.5*sum(v*v for v in ws[:m])+1e-12: bad+=1
        if sum(v**4 for v in ws[:m])<sum(v*v for v in ws[:m])/3-1e-12: bad+=1
ok("prefix inequalities on a grid of k (float guide)",bad==0)
