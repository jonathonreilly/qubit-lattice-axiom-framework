"""Finite algebra checks for CR112. Python 3 and NumPy, no fitted Wilson data."""
import numpy as np

TOL = 5e-12


def bound_tests(transfer, channel, labels):
    h = transfer / np.linalg.norm(transfer)
    joint = h**2
    p = joint.sum(axis=1)
    root_norm = np.linalg.norm(h, 2)
    pur = np.sum((h @ h)**2)
    count = 0
    # Columns are the outputs given each row. A fibre matrix includes
    # its square root of reference mass, so no inverse small weights occur.
    assert np.allclose(channel.sum(axis=1), 1)
    fibres = [h * np.sqrt(y) for y in channel.T]
    marginal_roots = np.column_stack([np.linalg.norm(f, axis=1) for f in fibres])
    sv = [np.linalg.svd(f, compute_uv=False) for f in fibres]
    q = np.sqrt(p)
    lhs = np.linalg.norm(q @ marginal_roots)
    free_lhs = np.linalg.norm(marginal_roots, 2)
    assert lhs <= free_lhs + TOL
    for rank in range(1, len(h)+1):
        residual = np.sqrt(sum(sum(val[rank:]**2) for val in sv))
        assert free_lhs <= np.sqrt(rank)*root_norm + residual + TOL
        count += 1
    sup_size = int(np.max(np.count_nonzero(channel, axis=0)))
    assert free_lhs <= np.sqrt(sup_size)*root_norm + TOL
    # Binary or trivial partition. The conditional reference within a
    # label never incorporates the value of the opposite row.
    total_information = 0.
    posterior = joint / p[None,:]
    distances = []
    overlap = []
    kl_lower = []
    for value in np.unique(labels):
        cols = np.where(labels == value)[0]
        mass = np.sum(p[cols])
        r = joint[:, cols]/mass
        x = r.sum(axis=0)
        z = r.sum(axis=1)
        mask = r > 0
        information = np.sum(r[mask]*np.log(r[mask]/np.outer(z, x)[mask]))
        v = h[:, cols] @ np.sqrt(x)
        direct = np.sum(v*v)
        conditional = mass*np.sum((np.sqrt(r) @ np.sqrt(x))**2)
        assert abs(direct-conditional) <= TOL
        total_information += mass*information
        distances.append(np.sum(posterior*np.log(posterior/z[:,None]), axis=0))
        overlap.append(direct)
        kl_lower.append(mass*np.exp(-information))
    assert np.all(np.array(overlap) >= np.array(kl_lower) - TOL)
    thermal = np.sum(np.square(overlap))
    assert pur + TOL >= thermal
    assert thermal + TOL >= np.exp(-2*total_information)/len(overlap)
    nearest = np.min(distances, axis=0) @ p
    assert nearest <= total_information + TOL
    overlap2 = (np.sqrt(posterior).T @ np.sqrt(posterior))**2
    score = max(np.maximum(a, b) @ p for a in overlap2 for b in overlap2)
    assert score + TOL >= np.exp(-2*total_information)
    assert pur + TOL >= score**2/2
    capture = np.linalg.eigvalsh(h @ h)[-2:].sum()
    assert max(score, sum(overlap), np.exp(-total_information)) <= capture + TOL
    return count, pur, total_information, thermal


def main():
    cases = projections = 0
    for n in range(2, 13):
        t = np.arange(n)
        for scale in (.01, .2, 2., 25.):
            k = np.exp(-scale*(t[:, None]-t[None, :])**2) + .001
            channel = np.eye(n)*.7 + np.roll(np.eye(n), 1, axis=1)*.3
            for mask in [t*0, t%2, t < (n+1)//2]:
                count, *_ = bound_tests(k, channel, mask)
                cases += 1
                projections += count
    print("Positive examples", cases, "rank comparisons", projections, "including two-row fits")
    for n in (8, 16, 32, 64):
        for size in (1, 2, 4, 8):
            h = np.eye(n)/np.sqrt(n)
            y = np.eye(n//size)[np.arange(n)//size]
            r = np.sqrt(h**2 @ y)
            assert abs(np.linalg.norm(r, 2)**2 - size/n) < TOL
    print("Sharp uniform blocks", 16)
    from fractions import Fraction
    for target, alpha in ((16, Fraction(4,5)), (13, Fraction(1,8))):
        exponent = Fraction(4*target,17)-3
        assert 0 < exponent < alpha
        print("Rank-two reversal", exponent, "<", alpha)
    for n in (8, 32, 128):
        a = 1/n
        b = np.vstack((np.eye(n), np.full(n, a/np.sqrt(n))))
        h = b @ b.T + n**-6
        h /= np.linalg.norm(h)
        p = (h*h).sum(axis=0)
        overlap = np.sum(np.sqrt(p)*h[:, -1])/np.sqrt(p[-1])
        assert .8 < p[-1]*n**3 < 1.2 and overlap > .99
        print("Rare output", n, "probability %.9g, affinity %.9f" % (p[-1], overlap))
    for y in (.1, .9, .99999999):
        sign = y*np.eye(2) + (1-y)/2
        _, pur, info, unpartitioned = bound_tests(sign, np.eye(2), np.zeros(2))
        _, _, residual, binary = bound_tests(sign, np.eye(2), np.arange(2))
        assert abs(residual) < TOL and abs(binary-.5) < TOL
        assert abs(pur - (1+y**4)/(1+y**2)**2) < TOL
        if y > .99:
            assert info > .69 and unpartitioned < .251
        # Uniform redundant copies do not change the nonzero spectrum.
        lifted = np.kron(sign, np.ones((4, 4))/4)
        _, check, _, lift_bound = bound_tests(lifted, np.eye(8), np.repeat(np.arange(2), 4))
        assert abs(check-pur) < TOL and abs(lift_bound-binary) < TOL
        print("Sign %.8f purity %.8f, one %.8f, two %.8f" % (y, pur, unpartitioned, binary))


if __name__ == "__main__":
    main()
