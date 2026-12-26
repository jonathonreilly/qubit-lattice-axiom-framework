"""GT200 finite spectral checks and controls. No Wilson data."""
from math import sin, exp, log
import numpy as np
from scipy.linalg import expm

T, tau, alpha = 2., 6., 1.45
t = alpha*T
r = exp(-t)

def adj(x):
    return x.conj().T

def realpart(x):
    return (x+adj(x))/2

def expect(rho, x):
    return np.trace(rho@x).real

def gibbs(d):
    q = expm(-d)
    z = np.trace(q).real
    return q/z, log(z)

def check(energies, bs):
    h = np.diag(energies)
    cold, gc = gibbs(tau*h)
    _, gh = gibbs(T*h)
    J = gh-gc-(tau-T)*expect(cold,h)
    w = sum(r*((1+t)*adj(b)@b-T*realpart(adj(b)@(h@b-b@h)))-b@adj(b) for b in bs)
    levels, index, g = np.unique(energies,return_inverse=True,return_counts=True)
    avg = np.eye(len(levels))[index]
    v = avg.T@w.diagonal().real/g
    rates = sum(avg.T@(np.abs(b.T)**2)@avg for b in bs)/g[:,None]
    dx = levels[None,:]-levels[:,None]
    expected = r*((1+t-T*dx)*rates).sum(axis=1)-(rates.T@g)/g
    assert np.allclose(v,expected,atol=1e-12,rtol=0)
    mass = sum(expect(cold,adj(b)@b) for b in bs)
    lo, hi = min(dx[rates>0]), max(dx[rates>0])
    assert lo>0 and hi<alpha and alpha*T<lo*tau
    assert expect(cold,w)>=r*(1+t-T*hi-exp(t-tau*lo))*mass-1e-12
    for shell, V in enumerate((w,np.diag(v[index]))):
        R = sum(realpart(adj(b)@(b@V-V@b)) for b in bs)
        if shell:
            signed = (rates*(v[:,None]-v[None,:])).sum(axis=1)
            assert np.allclose(signed,avg.T@R.diagonal().real/g,atol=1e-12,rtol=0)
            M = max(0.,signed.max())
        else:
            M = max(0.,np.linalg.eigvalsh(R).max())
        for u in (0.,0.005,0.1,0.75,2.):
            gamma, z = gibbs(T*h-u*V)
            assert abs(expect(gamma,V-w))<1e-11
            assert expect(gamma,V) <= u*r*expect(gamma,R)+2e-11
            assert z-gh<=0.5*u*u*r*M+1e-11
            assert J >= u*expect(cold,V)-0.5*u*u*r*M-1e-11
    return v, signed, np.linalg.norm(h@w-w@h)

# Degenerate ground shell and a genuinely noncommuting complex perturbation.
d = np.array([0.,0.,0.9,1.1,2.])
b = np.zeros((5,5),complex)
b[2,0],b[2,1],b[3,0],b[4,2],b[4,3] = 0.7,0.2j,0.5,0.65,0.2+0.3j
v,signed,defect = check(d,[b,b.conj()*0.6])
assert defect>0.01

# Enumerate shared-site flips directly in the binary basis.
for N in (3,5,7):
    n = N-1
    μ = 0.5
    occ = np.array([k.bit_count() for k in range(2**N)])
    ops = []
    for i in range(1,N):
        mask = 1+(1<<i)
        op = np.zeros((2**N,2**N))
        for k in range(2**N):
            if not k&mask:
                op[k+mask,k] = 1.
        ops.append(op)
    v,signed,_ = check(μ*occ,ops)
    k = np.arange(N+1)
    a = r*(1+t-2*μ*T)
    exact = (a*(N-k)*(N-k-1)-k*(k-1))/N
    assert np.max(abs(v-exact)) < 1e-12 and max(signed)<=4*n
    assert np.max(abs(v[2:]-v[:-2]))<=4
    # Repeating the same bit has quadratic cost.
    _,repeat,_ = check(np.array([0.,1.]),[np.array([[0.,0.],[1.,0.]])]*n)
    assert abs(repeat[0]-n*n*(1+a))<1e-10

# Trace out each fresh bit after a probabilistic unitary. Compare the recurrence.
p,theta,eps = 0.08,0.37,0.06
q = 1/(1+exp(tau*μ))
one = np.diag([1-q,q])
flag = one
pair = np.zeros((4,4))
pair[3,0] = 1.
U = expm(1j*theta*(pair+pair.T))
effect = pair@pair.T/(1+eps)
A = adj(U)@effect@U
readings = []
for j in range(400):
    joint = np.kron(flag,one)
    z = q+(1-2*q)*(1-p*sin(theta)**2)**j
    readings.append(expect(joint,A))
    assert abs(flag[0,0]-z)<1e-13
    assert abs(readings[-1]-(sin(theta)**2*z*(1-q)+(1-sin(theta)**2)*(1-z)*q)/(1+eps))<1e-13
    out = (1-p)*joint+p*U@joint@adj(U)
    flag = np.trace(out.reshape(2,2,2,2),axis1=1,axis2=3)
asymptotic = (sin(theta)**2-q)*(1-2*q)/(1+eps)
assert 0 < readings[0]-readings[-1] < asymptotic
assert abs(readings[0]-readings[-1]-asymptotic*(1-(1-p*sin(theta)**2)**399))<1e-13

# Incorrect sign in the tilt inequality fails even for one bit at tangency.
V = np.diag([r,-1.])
R = np.diag([1+r,0.])
gamma,_ = gibbs(np.diag([0.,t])-0.1*V)
assert -0.1*r*expect(gamma,R)<expect(gamma,V)<=0.1*r*expect(gamma,R)
print('GT200 noncommuting and shell inequalities passed, wrong sign rejected')
print('shared-site final costs, repeated cost, change of reading', max(signed),repeat[0],readings[0]-readings[-1])
