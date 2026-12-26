"""BG193 finite matrix controls on a short torus, using Python 3 and NumPy."""
import itertools
import numpy as np

def cross(v):
    a,b,c=v
    return np.array([[0.,-c,b],[c,0.,-a],[-b,a,0.]])

def near(x,y):
    np.testing.assert_allclose(x,y,atol=3e-10,rtol=3e-10)

def run():
    # Only color incidence and invariant Hessian blocks are tested on this torus.
    n=3
    theta=.38
    sites=list(itertools.product(range(n),repeat=3))
    N=len(sites)
    D=np.zeros((9*N,3*N))
    A=np.zeros_like(D)
    v=np.zeros(9*N)
    I=np.eye(3)
    for i,x in enumerate(sites):
        for j in range(3):
            y=tuple((x[l]+(l==j))%n for l in range(3))
            k=sites.index(y)
            z=I[:,j] if j<2 else np.zeros(3)
            # Adjoint doubles the quaternion angle.
            C=cross(z)
            R=I+np.sin(2*theta)*C+(1-np.cos(2*theta))*(C@C)
            row=slice(9*i+3*j,9*i+3*j+3)
            D[row,3*i:3*i+3]=I
            D[row,3*k:3*k+3]=-R
            v[row]=(-1)**j*z
            A[row,3*i:3*i+3]=-cross(v[row])
            A[row,3*k:3*k+3]=-cross(v[row])@R
    near(D.T@v,0)
    near(D.T@A,A.T@D)
    L=D.T@D
    vals,Q=np.linalg.eigh(L)
    assert min(vals)>=.875*np.sin(theta)**2-1e-10
    M=np.linalg.solve(L,D.T)
    P=D@M
    H=A@M+(A@M).T-P@A@M
    near(H,H.T)
    near(H@D,A)
    near((np.eye(len(P))-P)@H@(np.eye(len(P))-P),0)
    T=(D@Q)/np.sqrt(vals)
    near(T.T@T,np.eye(3*N))
    green=np.linalg.inv(L)
    top=np.diag(green).reshape(N,3).sum(axis=1).max()
    assert np.sum(H**2)<=2*np.sum((H@T)**2)+1e-8
    assert 2*np.sum((H@T)**2)<=8*top*(v@v)+1e-8
    for t in [.04,1.,6.]:
        block=(Q[:3]*np.exp(-t*vals))@Q[:3].T
        scalar=np.exp(-2*t*np.sin(np.pi*np.arange(n)/n)**2).mean()**3
        assert np.linalg.norm(block,2)<=np.exp(-.5*t*vals[0])*scalar+1e-10
    # Treating the vertical frame as unweighted is incorrect.
    assert np.linalg.norm(D.T@D-np.eye(3*N))>1
    # A zero Hessian on every pair would violate invariance.
    assert np.linalg.norm(A)>1

if __name__=="__main__":
    run()
    print("BG193 vertical symmetry, completion, heat diagonal and adverse controls passed.")
