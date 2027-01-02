# smallest limit of Phi_2 for free photons over the coupling b (formula of photon_phi2.py)
import math
def theta(b):
    return 1+2*sum(math.exp(-2*math.pi**2*b*m*m) for m in range(1,400))
def lim(b): return 15*(1.5*math.log(2*math.pi*b)+6*math.log(theta(b)))+25.51824
best=min((lim(10**(k/400)),10**(k/400)) for k in range(-1200,1201))
print("minimum of the limit over b in [0.001,1000]:",round(best[0],4),"at b =",round(best[1],4),"; self-dual point 1/(2 pi) =",round(1/(2*math.pi),4))
print("value at the self-dual point:",round(lim(1/(2*math.pi)),4))
