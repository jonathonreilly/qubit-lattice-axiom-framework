"""Exact one-plaquette tests for MW44 §§2,4. No asymptotic estimate."""
from sympy import I, Matrix, Rational as Q, eye, ones, zeros, kronecker_product as kron


def cross(a):
    x, y, z = a
    return Matrix([[0, -z, y], [z, 0, -x], [-y, x, 0]])


def determinant_jet(blocks):
    """Degree <= 3n for the n-row matrix jet. Interpolate via forward differences."""
    n = blocks[0].rows
    values = [sum((t**k * b for k, b in enumerate(blocks)), zeros(n)).det(method="domain-ge")
              for t in range(3*n + 1)]
    coefficients, falling = zeros(4, 1), Matrix([1, 0, 0, 0])
    for k in range(len(values)):
        coefficients += values[0] * falling
        values = [v - u for u, v in zip(values, values[1:])]
        shifted = Matrix([0, *falling[:3]])
        falling = (shifted - k*falling)/(k+1)
    p, a, b, c = coefficients
    return (a/p, b/p - a**2/(2*p**2), c/p - a*b/p**2 + a**3/(3*p**3))


def bulk_symbol():
    # Exact rational points on the frequency torus. The rows come from
    # the differential of a flat plaquette, before multiplying out traces.
    n = Matrix([1, 2, 2])/3
    C, P = cross(n), n*n.T
    for phases in [(I, -1, 1, -I), ((3+4*I)/5, (5-12*I)/13, -1, I), (Q(1), -I, -1, 1)]:
        e = phases[0]
        d = [z-1 for z in phases]
        c, s = e.as_real_imag()
        L = sum(z*z.conjugate() for z in d).expand()
        q = 2-2*c
        C1 = 0
        for j in range(1, 4):
            F = Matrix.hstack(-d[j]*eye(3), d[0]*eye(3))
            A = Matrix.hstack(-d[j]*C, 2*e*C)
            B = Matrix.hstack(-d[j]*(P-eye(3)/2), 2*e*C*C)
            H1 = (F.H*A + A.H*F).expand()
            H2 = (F.H*B + B.H*F + A.H*A).expand()
            # Different j couple only to axis 1, with zero 11 first variation.
            assert H1[:3,:3] == zeros(3)
            C1 += (H2.trace()/L - (H1*H1).trace()/(2*L**2)).expand()
        assert C1 == ((L-q+24*c)/L-(48*s*s+2*(4-q)*(L-q))/L**2).expand()
        X = (d[0].conjugate()*(e+1)*C/L).expand()
        Y = -q*eye(3)/(2*L)
        determinant = (X*X-2*Y).trace().expand()
        C2 = determinant-1
        derivative = (16*(c/L-2*s*s/L**2)).expand()
        assert C1+C2 == derivative and C1+determinant != derivative
    print("three bulk symbols sum to the derivative, missing Haar term rejected")


def main():
    # Imaginary hemisphere links, lambda scaled out. Corner 0 is fixed.
    d = Matrix([[-1,1,0,0], [0,-1,1,0], [0,0,1,-1], [-1,0,0,1]])
    D, ends = kron(d, eye(3)), kron(d.applyfunc(abs), eye(3))
    anchor, constants = eye(12)[:, 3:], kron(ones(4, 1), eye(3))
    centered = (eye(12) - constants*constants.T/4) * anchor
    div = anchor.T * D.T  # delete the redundant root equation
    T = [zeros(12) for _ in range(4)]
    raw = zeros(12, 9)
    haar = Q(1)
    seeds = [(1,0,1), (0,2,1), (1,1,-1), (2,-1,0)]
    steps = [(2,-1,0), (0,1,-2), (1,0,1), (1,2,3)]
    for e, (seed, step) in enumerate(zip(seeds, steps, strict=True)):
        u, v = Matrix(seed)/10, Matrix(step)
        a = 2*u/(1+u.dot(u))
        s = (1-u.dot(u))/(1+u.dot(u))
        haar /= s
        assert s*s+a.dot(a) == 1
        # Imaginary part of G_i^{-1} U_e(A) G_j at identity.
        links = slice(3*e, 3*e+3)
        for i, side in enumerate(d.row(e)):
            if i and side:
                raw[links, 3*i-3:3*i] = side*s*eye(3)+cross(a)
        s1 = -a.dot(v)/s
        s2 = -(v.dot(v)+s1*s1)/(2*s)
        s3 = -s1*s2/s
        for k, (scalar, imag) in enumerate([(s,a), (s1,v), (s2,zeros(3,1)), (s3,zeros(3,1))]):
            T[k][links,:] = -scalar*D[links,:]-cross(imag)*ends[links,:]
    H = [div*t*anchor for t in T]
    # Full map (A,G) -> (imaginary raw links, projected divergence).
    jac = Matrix.vstack(Matrix.hstack(eye(12),raw), Matrix.hstack(div,zeros(9))).det()
    assert jac == H[0].det()
    assert jac != (div*T[0]*centered).det() and haar != 1
    print("rooted Jacobian matches full map, mean-zero substitution rejected")
    # Apply the unanchored inverse and solve for its missing constant.
    K = centered*(div*D*centered).inv()*div
    unroot = (eye(12)-K*(T[0]+D)).inv()
    z, L = -unroot*K, unroot*constants
    S = z - L*L[:3,:].inv()*z[:3,:]
    assert S == anchor*H[0].inv()*div
    assert div*T[0]*(z-constants*z[:3,:]) != div
    print("rooted inverse exact, bare subtraction rejected")
    # The edge trace must include both the mixed derivative and the 3-cycle.
    X, Y, Z = [t*S for t in T[1:]]
    trace = (X.trace(), (Y-X*X/2).trace(), (Z-X*Y+X**3/3).trace())
    assert determinant_jet(H) == trace
    assert (X*Y).trace() != 0 and (X**3).trace() != 0
    print("log determinant jets 1-3 exact, mixed and cyclic omissions rejected")
    bulk_symbol()


if __name__ == "__main__":
    main()
