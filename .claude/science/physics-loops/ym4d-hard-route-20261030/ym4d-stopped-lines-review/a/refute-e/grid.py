"""(1389),(1394),(1396) on a grid, with the smallest admissible parameters; and with the parameters used in Lean"""
from math import sqrt
bad=0;n=0;tight=[9,9,9]
g=12/13
for it in range(0,51):
    t=.5+it*.01
    for ir in range(1,100,2):
        rho=ir/100
        A=max(t**g,sqrt(t**g*rho),rho**1.5)
        for a in range(1,14):
            l=t**g*rho**(max(3*a-4,0)/2); n+=1
            if l>A**a*(1+1e-12): bad+=1
        C=max(t**(g/2),rho,t**g*sqrt(rho)/A)
        delta=max(t**(g/2),rho); H=delta**2; A2=max(H,sqrt(H*rho),rho**1.5)
        for a in range(0,9):
            for b in range(0,9):
                if a+b: 
                    n+=1
                    if t**g*rho**(max(3*a+2*b-4,0)/2)>A**a*C**b*(1+1e-12): bad+=1
                for c in range(0,9):
                    if a+b+c==0: continue
                    n+=1
                    L=H*delta**b*rho**(max(3*a+2*b+4*c-4,0)/2); R=A2**a*H**(b+c)
                    if L>R*(1+1e-12): bad+=1
                    if t**g>H*(1+1e-12): bad+=1
print('grid inequalities (1389),(1394),(1396):',n,'cases, violations:',bad)
