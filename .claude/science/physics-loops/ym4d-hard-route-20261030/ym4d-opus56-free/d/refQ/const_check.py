# the numerical constants in the proof of Prop. 7.4, on fine grids that contain the extreme points
import math
m=lambda f,xs:max(f(x) for x in xs)
g=[i/20000 for i in range(1,20001)]
print('(e^{2x/39}-1)/x <= 0.052 on x<=0.26      :',m(lambda t:math.expm1(2*.26*t/39)/(.26*t),g))
print('0.052*0.26 <= 0.0136, 0.052^2 <= 0.0028  :',.052*.26,.052**2,'  0.26^2 <= 0.068 :',.26**2)
w=0
for a in range(1,401):
    Th=.068*a/400
    for b in range(0,401):
        N=.0136*b/400
        w=max(w,(math.exp(Th/39)*((1+N)**2+.0028*Th)-1)/(2.02*N+.03*Th))
print('step / (2.02 N + 0.03 Th) <= 1           :',w)
print('(2.02/16+0.03)^2*16 <= 1                 :',(2.02/16+.03)**2*16,'  2.02/16+0.03 <= 0.157 :',2.02/16+.03)
print('all base sides: ratio to 0.2 U <= 1      :',max((math.exp(U/78)*(1+.157*U)-1)/(.2*U) for U in [.2176*t for t in g]))
print('16*0.0136 =',16*.0136,'< 1/4')
# asymptotics quoted in the text: -log u/(M omega) "tends to 2 like 2 - C/m"
def modes(n,M4):
    out=[]
    for e1,e2 in ((0,1),(1,0),(1,1)):
        for a in range(n):
            for b in range(n):
                for q in range(M4):
                    k=(math.pi*(2*a+e1)/n,math.pi*(2*b+e2)/n,2*math.pi*q/M4)
                    out.append(2*math.asinh(math.sqrt(sum(math.sin(x/2)**2 for x in k))))
    return out
n=2;om=2*math.asinh(math.sin(math.pi/(2*n)))
for mm in (5,10,20,40,80,160,320):
    M=mm*n; tot=0
    for c,(e1,e2) in enumerate(((0,1),(1,0),(1,1))):
        w=[]
        for a in range(n):
            for b in range(n):
                for q in range(2*M):
                    k=(math.pi*(2*a+e1)/n,math.pi*(2*b+e2)/n,2*math.pi*q/(2*M))
                    w.append(2*math.asinh(math.sqrt(sum(math.sin(x/2)**2 for x in k))))
        S=sum(math.exp(-M*(x-om)) for x in w); S2=sum(math.exp(-2*M*(x-om)) for x in w)
        tot+=2*S*S+S2                      # degree-2 part of prod (1-x)^-2 , colour by colour, in units e^{-2 om M}
    r=2-(math.log(16*tot))/(om*M)
    print('m %4d  -log(16 N_G)/(om M) = %.4f   (2 - that)*m = %.2f   (2-that)*om*M - log m = %.3f'%(mm,r,(2-r)*mm,(2-r)*om*M-math.log(mm)))
