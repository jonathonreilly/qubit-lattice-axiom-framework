# Size needed by the relaxation criterion of row 1262, formula (15): b_R (R/R')^4 (1-rho)^2 gamma > e_{s,R}, R' = R + 2 b
import math
def bR(R):
    th = math.pi/(R+1)
    s1 = sum(math.sin(i*th) for i in range(1,R+1)); s2 = sum(math.sin(i*th)**2 for i in range(1,R+1))
    return (s1*s1/(R*s2))**4
def e(s,R):
    th = math.pi/(R+1)
    return 4/3*(2+1/s)**4*s*(s+1)*(1-math.cos(th))
def need(s,gamma,b,rho=0.0):
    R=1
    while True:
        Rp=R+2*b
        if bR(R)*(R/Rp)**4*(1-rho)**2*gamma > e(s,R): return R, R+s-1+2*b
        R+=1
for g in (1.0,0.1,0.01):
    for s in (1,2,4,8,16):
        for b in (0,s):
            R,side=need(s,g,b)
            print(f"gamma {g:5} s {s:2d} collar {b:2d}: R {R:5d}  outer side {side:5d}  side/s {side/s:7.1f}")
# large-s threshold with b = 0 and with b small compared with R
print('large s, no collar: gamma >', 4/3*16*math.pi**2/2/((8/math.pi**2)**4), '(s/R)^2')
