import sys, math
from pathlib import Path
d=Path(__file__).parent
sys.path.insert(0,str(d))
from pilot_interp import verify,Q,emin,emax
from pilot_flow import step
z=Q('6.815')
p=Q('6.81')
N=96
M=10**11
x0=Q('0.0331')
assert x0*x0<emax(z)
E=math.ceil(1/emax(z)*10000)
print(float(1/emax(z)),E, float(x0**2))
def emit(stem,s):
    with (d/(stem+'.lean')).open('x') as f:
        f.write('namespace R2456.'+stem+'\n'+s.rstrip()+'\nend R2456.'+stem+'\n')
def interp():
    m,seq,cs=verify(z,p,N,verbose=True)
    assert m>0
    def rc(x):
        return f'{x.numerator}/{x.denominator}'
    simp=r'''set_option maxRecDepth 12000
set_option maxHeartbeats 1000000
def z : Rat := 6815/1000
def p : Rat := 681/100
def e0 : Rat := C0
def e1 : Rat := C1
def e2 : Rat := C2
def z0 : Rat := z*4/7
def z1 : Rat := z*3/7
def cap (c r y : Rat) : Rat :=
   let u := r-y
   c*(1+u+3/5*u^2)
def left (i e k : Rat) : Rat :=
   let t := i/3
   let v := (i+1)/3
   let f := 4/7+e/14*k
   let a := z-p*k*t/(1+k)+3/10*p*t*(1-t)*k^2
   let d := p/3/(1+k)+3/10*p*(t*(1-t)-v*(1-v))*k
   let b := a-k*d
   let h := (1+k)*a
   (1+k)^3*(2*f*d*(1+97/200*k*d*f)-(2+cap e0 z0 (f*a))
    -f*(a+d)*(cap e1 z1 (b-f*a)+cap e1 z1 (h-f*a)+cap e2 z b+cap e2 z h))
def fits (i e : Rat) (c : List Nat) (l j : Nat) : Bool :=
   let rhs := (List.range 13).map fun r => c[r]! * j^r * (12-j)^(12-r)
   decide (left i e ((j:Rat)/(12*96)) = (rhs.sum:Rat)/l/(12^12))
def ok (i e : Rat) (c : List Nat) (l : Nat) : Bool :=
    c.length == 13 && l > 0 && c.all (· > 0) && (List.range 13).all (fits i e c l)
'''
    for j,c in enumerate(cs):
        simp=simp.replace("C"+str(j),rc(c))
    for k,a in enumerate(seq):
        l=math.lcm(*(x.denominator for x in a))
        c=[int(x*l) for x in a]
        i=k//2;e='(-3)' if k%2==0 else '11'
        simp+=f"""theorem check{k} : ok {i} {e}
  {c}
  {l} = true := by decide +kernel
#print axioms check{k}
"""
    emit('PilotPoly',simp)
    simp=r'''set_option maxRecDepth 20000
def z : Rat := 6815/1000
def p : Rat := 681/100
def ea : Rat := C0
def eb : Rat := C1
def ec : Rat := C2
def series (y : Rat) (n : Nat) : Rat := ((List.range (n+1)).map
   fun j => y^j/(List.range (j+1)).tail.prod).sum
theorem exps :
   ea*series (z*4/7) 18 > 1 ∧ eb*series (z*3/7) 18 > 1 ∧ ec*series z 18 > 1 ∧
   series z 18 + z^19/(List.range 20).tail.prod/(1-z/20) ≤ CE/10000 ∧ z/20<1 ∧
   (331/10000:Rat)^2*CE/10000 < 1 := by decide +kernel
#print axioms exps
theorem plane :
   z-p=1/200 ∧ 4/7-3/(14*96:Rat)>1/2 ∧ (4/7:Rat)+11/(14*96)<2/3 ∧
   (4/7-3/(14*96:Rat))*(z-p/96)>7/2 ∧ 1/(1+1/series (7/2) 9)>97/100 ∧
   p/3+3/10*p/4/96<3 ∧ p/3/(1+1/96)-3/10*p/4/96>0 ∧
   z/96+3/96+(11/14)*z/96<1/2 ∧ 1/2/(1-(1/2:Rat)/3)=3/5 ∧
   1/(z-p/96) < 1/3 := by decide +kernel
#print axioms plane
theorem tail :
   p+88/200=29/4 ∧ 813/100000*series (29/6) 12>1 ∧
   88*8+2/12 < 235*3 ∧ 96=8*12 := by decide +kernel
#print axioms tail
'''.replace('88*8+2/12','(88*8+2/12:Rat)').replace('CE',str(E))
    for j,c in enumerate(cs):simp=simp.replace("C"+str(j),rc(c))
    emit('PilotBounds',simp)
def dynamic():
    prev=None
    start=int(x0*M)
    a=lambda b:(8*b+11)//14
    rows=[]
    for b in range(24,N):
        h=b+1;c=a(b);t=a(h)
        if b%2==0:
            fresh=math.ceil(M*float(x0)**(2*c/b))+1
            prev=max(fresh,prev or 0)
        y=prev
        caps=[y]
        for j in range(3):
            x=math.ceil(math.exp(-c*step(-math.log(y/M)/c,b,c))*M)+5
            def passes(x):
                v=math.ceil(M*(x/M)**(b/c))+1
                u=math.floor(M*(y/M)**(h/c))-1
                return ((M+y)**h*(M+v)**c < (M+x)**b*(M+u)**c*M,u,v)
            ok,u,v=passes(x)
            while not ok:
                x+=1;ok,u,v=passes(x)
            caps.extend([x,u,v])
            y=x
        prev=math.ceil(M*(y/M)**(t/c))+1
        rows.append([b,c,t]+caps)
        if len(rows)>1:rows[-2].append(caps[0])
        print(b,c,-math.log(caps[0]/M)*b/c, -math.log(prev/M)*h/t)
    rows[-1].append(prev)
    assert prev**N*E**t <= M**N*10000**t
    simp=f'''set_option maxRecDepth 12000
def s : Nat := {M}
def turn (a b y x u v : Nat) : Prop :=
    x<s ∧ 0<x ∧ x^b*s^a ≤ v^a*s^b ∧ u^a*s^(b+1) ≤ y^(b+1)*s^a ∧
    (s+y)^(b+1)*(s+v)^a < (s+x)^b*(s+u)^a*s
instance (a b y x u v : Nat) : Decidable (turn a b y x u v) := by unfold turn; infer_instance
def row (b a t y x u v j q r l m n w : Nat) : Prop :=
    a=(8*b+11)/14 ∧ t=(8*(b+1)+11)/14 ∧ b≤2*a ∧ a≤t ∧ t≤b ∧ y<s ∧
    (b%2=1 ∨ {start}^(2*a)*s^b ≤ y^b*s^(2*a)) ∧
    turn a b y x u v ∧ turn a b x j q r ∧ turn a b j l m n ∧
    l^t*s^a ≤ w^a*s^t
instance (b a t y x u v j q r l m n w : Nat) : Decidable (row b a t y x u v j q r l m n w) :=
   by unfold row; infer_instance
'''
    for k in range(0,len(rows),4):
        simp+=f'theorem step{rows[k][0]} :\n'+' ∧\n'.join('    row '+' '.join(map(str,row)) for row in rows[k:k+4])
        simp+=f' := by decide +kernel\n#print axioms step{rows[k][0]}\n'
    simp+=f'''theorem finalStep :
   331*s={start}*10000 ∧ (8*96+11)/14={t} ∧ {prev}^96*{E}^{t} ≤ s^96*10000^{t} := by decide +kernel
#print axioms finalStep
'''
    emit('PilotStep',simp)
interp()
dynamic()
