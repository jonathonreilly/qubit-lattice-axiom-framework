"""Finite-state checks of FF20's algebra (not a Wilson continuum test)."""
import numpy as np

def trpow(T,u):
    return np.trace(np.linalg.matrix_power(T,u))

# Degenerate top: two independent symmetric Markov blocks with positive entries.
A=np.array([[.99,.01],[.01,.99]])
T=np.kron(np.eye(2),A)
E=np.kron(np.eye(2),np.ones((2,2))/2)
label=np.array([0,0,1,0])
D=T*(label[:,None]==label[None,:])
eps=1-np.trace(E@D)/np.trace(E)
r=np.linalg.eigvalsh(D)[-1]
assert abs(eps-.005)<1e-12 and r>=1-eps-1e-12
for u in [4,10,40]:
    ratio=trpow(D/r,u)/trpow(T,u)
    pair=1-np.sum(D*np.linalg.matrix_power(T,u-1))/trpow(T,u)
    assert 1-u*pair-1e-12<=ratio<=(1-eps)**(-u)+1e-12
    assert 1-u*pair-1e-12<=trpow(D,u)/trpow(T,u)<=1+1e-12
print('Degenerate Perron projection and exact pinched normalized trace checked.')

# Genuine small wrong-label weights and nonzero off-diagonal couplings in both true sectors.
# Similarity to a stationary Markov kernel gives symmetric PSD top 1.
P=np.array([.999,.001])
v=np.sqrt(P)
A=.8*np.eye(2)+.2*np.outer(v,v)
T=np.zeros((4,4)); T[:2,:2]=A;T[2:,2:]=.995*A
mu=np.array([0,0,1,1]); label=np.array([0,1,1,0])
G=np.diag(label==0); H=np.diag(mu==0)
B=G@T@G;S=H@T@H
r=np.linalg.eigvalsh(B)[-1]
delta_inf=(v[1]**2)
assert r>=1-delta_inf-1e-12
for u in [4,10,40]:
    x=np.diag(np.linalg.matrix_power(T,u)); delta=x[label!=mu].sum()/x.sum()
    ratio=trpow(B/r,u)/trpow(S,u)
    assert trpow(T,u)<=64*trpow(S,u)
    assert 1-64*u*delta-1e-12<=ratio<=(1+64*delta)*(1-64*delta_inf)**(-u)+1e-12
print('Zero true class with small decoded leakage and distinct moving top checked.')
