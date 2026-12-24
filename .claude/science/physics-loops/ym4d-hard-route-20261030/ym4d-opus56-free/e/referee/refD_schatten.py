# Referee D: explain the single "violation" of (Tr tau^n)^(1/n) nonincreasing in refD_checks.py
import random
from fractions import Fraction
random.seed(5)
found=[]
for trial in range(200000):
    ev=[random.random()**random.choice([1,5,20]) for _ in range(random.randint(1,30))]
    p=[sum(x**n for x in ev)**(1.0/n) for n in range(1,25)]
    for i in range(23):
        if p[i+1]>p[i]*(1+1e-12):
            found.append((max(ev),len(ev),i+1,sum(x**(i+1) for x in ev),sum(x**(i+2) for x in ev)))
            break
print("raw floating point:",len(found),"cases of 200000")
print("largest value of max(ev)^n among them (n = the power where it happens):",max([f[0]**(f[2]+1) for f in found] or [0]))
# exact test: (sum x^n)^(n+1) >= (sum x^(n+1))^n with rational numbers
bad=0
for trial in range(400):
    ev=[Fraction(random.randint(1,1000),1000)**random.choice([1,3]) for _ in range(random.randint(1,8))]
    s=[sum(x**n for x in ev) for n in range(1,9)]
    for n in range(1,8):
        if s[n-1]**(n+1) < s[n]**n: bad+=1
print("exact rational arithmetic, violations:",bad)
# floating point after dividing by the largest eigenvalue
bad=0
for trial in range(200000):
    ev=[random.random()**random.choice([1,5,20]) for _ in range(random.randint(1,30))]
    m=max(ev); ev=[x/m for x in ev]
    p=[sum(x**n for x in ev)**(1.0/n) for n in range(1,25)]
    if any(p[i+1]>p[i]*(1+1e-12) for i in range(23)): bad+=1
print("floating point after scaling the top eigenvalue to 1, violations:",bad,"of 200000")
