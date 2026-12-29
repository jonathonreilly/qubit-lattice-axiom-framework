"""PF267 finite proof controls, exact SymPy arithmetic. No Wilson simulation."""
from itertools import combinations, product
from sympy import Matrix, Rational, diag, eye, zeros, kronecker_product

# A periodic 2^4 cochain complex. All positive edges, including parallel
# neighbors at period two, are distinct. Compute row precision from the
# four-dimensional real-space curl projection, without inverse gauge modes.
sites = list(product(range(2), repeat=4))
edges = list(product(sites, range(4)))
faces = list(product(sites, combinations(range(4), 2)))


def advance(x, i):
    y = list(x)
    y[i] = 1 - y[i]
    return tuple(y)


curl = zeros(len(faces), len(edges))
for row, (x, (i, j)) in enumerate(faces):
    for vertex, axis, sign in ((x,i,1), (advance(x,i),j,1),
                               (advance(x,j),i,-1), (x,j,-1)):
        curl[row, edges.index((vertex, axis))] += sign
row_faces = [r for r, (x, (_, j)) in enumerate(faces) if x[-1] == 0 and j < 3]
row_edges = [r for r, (x, i) in enumerate(edges) if x[-1] == 0 and i < 3]
spatial = curl.extract(row_faces, row_edges)
selected = spatial.T.rref()[1]
J = spatial.extract(selected, range(spatial.cols))
basis = curl.extract(range(curl.rows), curl.rref()[1])
W = basis.extract([row_faces[i] for i in selected], range(basis.cols))
C = W*(basis.T*basis).inv()*W.T
K = J.T*C.inv()*J

# The temporal frequencies are 0 and pi. In (5) use their discrete mean,
# keeping the spatial transverse projection. Check all mixed entries.
fourier, longitudinal_error = zeros(K.rows), zeros(K.rows)
cube = list(product(range(2), repeat=3))
for p in cube[1:]:
    v = Matrix([(-1)**sum(a*b for a,b in zip(p,x)) for x in cube])
    grad = -2*Matrix(p)
    d = grad.dot(grad)
    multiplier = 2/(1/d + 1/(d+4))
    spatial_factor = multiplier*v*v.T/len(cube)
    fourier += kronecker_product(spatial_factor, eye(3)-grad*grad.T/d)
    longitudinal_error += kronecker_product(spatial_factor, eye(3))
assert K == fourier and K != longitudinal_error
assert K[0, 3*cube.index((1,1,1))] != 0  # a nonlocal precision entry

# Raw covariance test of common-U conditioning, (4) and (9).
# Variables in the order X1,X2,U,V1,V2. Noise coordinates have unit variance.
A = Matrix([[1,0,2,1,0], [0,2,2,-1,1], [0,0,1,0,0],
            [0,0,1,2,0], [0,0,-1,1,1]])
cov = A*A.T
precision = cov.inv()
S = precision[:2,:2].inv()
B = -S*precision[:2,3:]
conditional = cov - cov[:,2:3]*cov[2:3,:]/cov[2,2]
D = conditional[3:,3:]
L = conditional[:2,:2]-S
assert B*D*B.T == L and L.det() > 0
H = Matrix([[1,1], [0,1]])
assert precision[:2,3:]*H == -S.inv()*B*H
assert (H.T*(precision[3:,3:]-D.inv())*H).is_positive_semidefinite
# Compute the Gaussian affinity integral in the original noise variables
# of two copies. Tying U removes the third column of the mean shift.
shift = A[:2,2:]
common = shift[:,1:].row_join(-shift[:,1:])
fresh = shift.row_join(-shift)


def inverse_squared_integral(diff):
    return (eye(diff.cols)+diff.T*S.inv()*diff/2).det()


determinant = (eye(2)+S.inv()*L).det()
assert inverse_squared_integral(common) == determinant
assert inverse_squared_integral(fresh) != determinant

# Arbitrarily dependent binary outcomes. A copied outcome differs from
# an independent repetition. A hidden level multiplies thermal purity.
z = Rational(2,5)
weights = {(0,0,0):2, (0,1,0):3, (1,0,1):5, (1,1,1):7}
law = {x:Rational(w, sum(weights.values())) for x,w in weights.items()}
direct = sum(p*z**sum(x) for x,p in law.items())
thinned = 0
for mask in product(range(2), repeat=3):
    prob = sum(p for x,p in law.items() if not any(a*b for a,b in zip(mask,x)))
    thinned += prob*(1-z)**sum(mask)*z**(3-sum(mask))
assert direct == thinned
a = law[0,0,0]
assert 0 < a*a < a
rho = diag(3,2,1)/6
h = diag(5,4)/9
joint = kronecker_product(rho,h)
project = diag(1,0,0)
assert (rho*project).trace() == (joint*kronecker_product(project, eye(2))).trace()
assert (joint**2).trace() == (rho**2).trace()*(h**2).trace() < (rho**2).trace()
print("PF267 exact finite row, common conditioning, thinning and hidden-level controls passed")
