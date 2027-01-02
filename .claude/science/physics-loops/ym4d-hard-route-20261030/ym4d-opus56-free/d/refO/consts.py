import math
# (1) Psi_2(x)/x^2 <= 13 for x <= 1/50
def Psi2(x):
    Q0=x; Q1=2*x+2*(math.exp(x)-1)**2
    return 4*(math.exp(Q0)-1)**2+2*(math.exp(Q1)-1)**2
print("Psi_2(1/50)/x^2 =", Psi2(0.02)/0.02**2, " log(50/13) =", math.log(50/13))
# (2) Phi_G(M) = 2 P(M,M) + P(M,2M), thin side n, M = m n
def PG(n,M3,M4):
    s=0.0
    for (e1,e2) in ((0,1),(1,0),(1,1)):
        for a in range(n):
            k1=math.pi/n*(2*a+e1); s1=math.sin(k1/2)**2
            for b in range(n):
                k2=math.pi/n*(2*b+e2); s2=math.sin(k2/2)**2
                for c in range(M4):
                    k4=2*math.pi*c/M4
                    w=2*math.asinh(math.sqrt(s1+s2+math.sin(k4/2)**2))
                    x=math.exp(-M3*w)
                    if x>1e-300: s+=2*(math.log1p(x)-math.log1p(-x))
    return s
for n in (2,3,4,6,8,12,16):
    M=4*n
    print("n=%d Phi_G(4n)=%.6f"%(n, 2*PG(n,M,M)+PG(n,M,2*M)))
for n in (4,8):
    for m in (3,4,5,6,8):
        M=m*n; v=2*PG(n,M,M)+PG(n,M,2*M)
        print("n=%d m=%d Phi_G=%.3e  exp(-omega_n M)=%.3e"%(n,m,v,math.exp(-2*math.asinh(math.sin(math.pi/2/n))*M)))
# (3) cone: c_m d_m <= 1.5 (J+5) + 0.75 <= 2 (J+10)
for J in (4,10,100): print("J",J, sum((J+5+i)*3.0**-i for i in range(200)), "<=", 2*(J+10))
# (4) Remark 4 induction: worst constant a_j <= a_{j-1} + 2^(4-j)
a=1
for j in range(1,5): a=a+2**(4-j)
print("Remark 4: E >= -",a,"C L v/s^4")
