# Every numerical constant of Sections 1 and C, re-derived with Decimal (50 digits).
from decimal import Decimal as D, getcontext
getcontext().prec = 50
ln=lambda x: D(x).ln()
ex=lambda x: D(x).exp()
bad=[]
def chk(name, lhs, rhs):
    ok = D(lhs) <= D(rhs)
    print(("ok  " if ok else "FAIL"), name, "  lhs=%.9g rhs=%.9g  ratio=%.4f"%(float(lhs),float(rhs),float(D(lhs)/D(rhs))))
    if not ok: bad.append(name)
# --- 1.2
S=ex('0.1')-1
chk("1.2 S<=e^.1-1<.106", S, '0.106')
chk("1.2 S^2<=.0113", D('0.106')**2,'0.0113')
chk("1.2 (e^d-1)/d at .1", (ex('0.1')-1)/D('0.1'),'1.0518')
chk("1.2 half product <= .54", D('1.0113')*D('1.0518')/2,'0.54')
chk("1.2 (c) 2*.54^2<=.6", 2*D('0.54')**2,'0.6')
# --- Theorem 1 with eps=1/100 (ratio to eps)
e=D('0.01')
chk("T1.2", 2+D('0.6')*e,'2.006')
chk("T1.3a .6*2.006^2", D('0.6')*D('2.006')**2,'2.42')
chk("T1.3", 2*D('2.006')+D('2.42')*e,'4.04')
chk("T1.4", 2*D('4.04')+D('0.6')*D('4.04')**2*e,'8.2')
chk("T1.4 <=.1", D('8.2')*e,'0.1')
chk("T1.5", D('0.6')*D('8.2')**2,'50')
chk("T1 c3", D('0.6')*D('4.04')**2,'10')
# --- sigma
chk("sigma .34", D('0.34'), ln(2)/2)
# --- conseq (2)
chk("cons2 1e-3", D('0.001'), (ln(2)/10)/64)
# --- C.1(a)
chk("C1a 2.2", -ln(1-2*D('0.08'))/D('0.08'),'2.2')
# --- C.3
q=D('0.5'); qp=lambda p: q**(2**p)
chk("C3a x_{k-1}<=1/100", D('0.02')*q,'0.01')
chk("C3a 10*.02=1/5 ; 5^-2/10", D('0.04')/10,'0.004')
chk("C3b y_m", D('2.42')*D('0.0004'),'0.001')
chk("C3b y_{m+1}", D('2.42')*D('0.001')**2,'3e-6')
chk("C3b y_{p+1} ind", D('2.42')*D('3e-6')**2,'3e-6')
chk("C3c recursion", 2*D('0.6')*D('0.0004')+D('0.001'),'0.0015')
s=sum(D(4)**(-l-2**l+1) for l in range(1,6))
chk("C3c sum .064", s,'0.064')
chk("C3c .0001", D('0.0015')*D('0.064'),'0.0001')
# d=3 version: v_{p+1}<=2v_p+.001 q_p
for start,cl in ((D('0.004'),D('0.0041')),(D('0.02'),D('0.0201'))):
    for j in range(0,12):
        v=2**j*(start+sum(D('0.001')*D(2)**(-l)*D(4)**(-(2**l-1)) for l in range(1,j+1)))
        if v> 4**j*cl: bad.append("C3c d3"); print("FAIL d3",j)
# --- C.4 start
chk("C4 start p=1", D('0.54')*D('0.6')/2500,'0.01')
chk("C4 start p=2", D('0.54')*D('0.004'),'0.01')
chk("C4 start p=3", D('0.54')*D('0.0041')*4,'0.01')
chk("C4 (i) .0804<=.1", D('0.0201')*4,'0.1')
chk("C4 (Cd)", ex('0.1')*D('1e-4'),'1.2e-4')
chk("C4 (ii) g", D('2.2')*D('1.2e-4'),'2.7e-4')
chk("C4 (ii) coefficient 5.006", D('5.006')*D('0.001'),'0.0051')
chk("C4 (ii) total", 9*D('2.7e-4')+D('0.0051'),'0.01')
chk("Ce k=1", D('0.54')*D('0.0041')*16,'0.036')
chk("Ce first", 9*D('2.7e-4')+D('5.006')*D('3e-6'),'0.0025')
chk("Ce 5.006*3e-6<=2e-5", D('5.006')*D('3e-6'),'2e-5')
chk("Ce second", 9*D('0.0025')+D('2e-5'),'0.036')
# --- C.6
chk("C6 33", 4*D('0.54')*(1+D('2.006')+D('4.04')+D('8.2')),'33')
chk("C6 f=1", 66+D('2.16'),75)
for f in (2,3,4):
    chk("C6 f=%d"%f, 66+D('2.2')+25*(D(4)**(f-1)-1)*4, 25*(D(4)**f-1))
chk("C6 Sj(M)", D('0.54')*(1+D('0.3')*e),'0.55')
chk("C6 Sj(EiM)", D('0.54')*D('0.6')*e,'0.01')
chk("C6 4u", 2*D('1.01')+D('1.1'),4)
# --- C.7
chk("C7b .03", D('2.2')*D('0.01'),'0.03')
chk("C7b sqrt8", D(8).sqrt(),3)
chk("C7c d0(N)", D('0.6')*D('4.04')**2/2500,'0.004')
chk("C7c S0(N)", D('0.54')*D('0.004'),'0.0022')
chk("C7c S0(EiN)", D('0.54')/50,'0.0108')
chk("C7c x^L_k", 2*(D('0.004')+D('0.0108'))+2*D('0.0022'),'0.035')
chk("C7c x^L_k<=1/100", D('0.035')/4,'0.01')
chk("C7c y^L_m", D('2.42')*D('0.035')**2,'0.003')
chk("C7c y^L_{m+1}", D('2.42')*D('0.003')**2,'3e-5')
chk("C7c rec", 2*D('0.6')*D('0.035')**2+D('0.003'),'0.0045')
chk("C7c d1", D('0.035')+D('0.064')*D('0.0045'),'0.036')
chk("C7c S0[k,k;p,p]", D('0.54')*D('0.0041')*4,'0.009')
chk("C7c Cf m=k", D('0.036')*D('1.009'),'0.037')
chk("C7c d1(B') .144", D('0.036')*4,'0.144')
chk("C7c .0016", ex('0.144')*D('0.037')**2,'0.0016')
chk("C7c .0036", D('2.2')*D('0.0016'),'0.0036')
chk("C7c Cf step", 9*D('0.0036')+D('5.006')*D('3e-5'),'0.037')
chk("remark .41", D('0.41'), -ln(50*D('0.035')/4)/2)
for l in range(1,40):
    if 2*l>2**l: bad.append("4^l")
for dlt in range(1,50):
    if (3*dlt*dlt)**0.5>2*dlt: bad.append("C8 2delta")
# 1.6: sum of halves and geometric sum
chk("1.6 geometric", 1/(1-D(2)**(-3)),2)
print("BAD:",bad)
