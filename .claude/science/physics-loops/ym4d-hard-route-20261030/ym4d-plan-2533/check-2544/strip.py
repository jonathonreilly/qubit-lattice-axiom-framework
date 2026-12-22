"""Guide (row 2544). (19) on the line, i.e. after the period limit. The first test in kernel18.py used a short circle,
where a uniform vector has J=0 and Pi>0; that is outside the stated order of limits and is not a counterexample."""
import numpy as np
rng = np.random.default_rng(3); worst = -9; best = 0
def J_and_mass(v, s, width):
    v = v/np.linalg.norm(v); w = np.zeros(len(v)+s); w[:len(v)] = v; t = np.zeros_like(w); t[s:] = v
    cs = np.cumsum(np.r_[0, w*w]); return 1-w@t, np.max(cs[width:]-cs[:-width])
for _ in range(20000):
    P = 400; width = int(rng.integers(1,20)); s = int(rng.integers(width,61)); x = np.arange(P); kind = rng.integers(4)
    if kind==0: v = np.exp(-np.abs(x-P//2)/rng.uniform(.5,60))
    elif kind==1: v = rng.normal(size=P)*np.exp(-((x-P/2)/rng.uniform(2,60))**2)
    elif kind==2: v = np.exp(-np.floor(np.abs(x-P//2)/s)*rng.uniform(.05,2))*(np.abs((x-P//2+s//2)%s-s//2)<=width//2)
    else: v = rng.normal(size=P)
    J, m = J_and_mass(v, s, width); worst = max(worst, m*m-2*J)
    if 0 < J < 1: best = max(best, m*m/(2*J-J*J))
print("line: max of Pi^2-2J:", round(worst,8), "  max of Pi^2/(2J-J^2):", round(best,6))
s=1; rho=.9; v = rho**np.abs(np.arange(-400,401)); J,m = J_and_mass(v,s,1); print("a_j=rho^|j|, rho=.9: Pi^2/(2J)=",round(m*m/(2*J),5)," Pi^2/(2J-J^2)=",round(m*m/(2*J-J*J),6))
print("short circle, uniform vector: Pi =", 10/240, " J = 0 (the period limit has to come first)")
