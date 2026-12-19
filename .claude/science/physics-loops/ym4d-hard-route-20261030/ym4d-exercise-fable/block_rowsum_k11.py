"""block_rowsum_big.py with the first step after f split into its five subtrees, to bound memory at k = 11.
Same quantity, same safe direction of the hash.  Usage: python3 -I block_rowsum_k11.py K BUCKETS"""
import sys, os
from collections import Counter
from fractions import Fraction as Q
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from graph import Indexed
from block_rowsum import r_bracket, sqrt_up, sqrt_dn

def main(K, P):
    G = Indexed(); root = (0, 0, 0, 0, 0); r = G.id(root)
    rlo, rhi = r_bracket(Q(1))
    done = set()
    for first, h0 in G.nb(r):
        kind = "parallel" if G.nodes[first][4] == root[4] else "adjacent"
        if kind in done:
            continue
        done.add(kind)
        subs = [(first, nb, hh) for nb, hh in G.nb(first) if nb != r]
        S_up = Q(0); SN_dn = Q(0); ends = 0; tot = 0; totZ = 0
        for b in range(P):
            acc = Counter()
            for (p0, c0, h00) in subs:
                states = Counter({(p0, c0, h00): 1})
                for k in range(2, K):
                    nxt = Counter()
                    for (p, c, h), n in states.items():
                        for nb, hh in G.nb(c):
                            if nb != p:
                                nxt[(c, nb, h ^ hh)] += n
                    states = nxt
                for (p, c, h), n in states.items():
                    for nb, hh in G.nb(c):
                        if nb != p and nb % P == b:
                            acc[(c, nb, h ^ hh)] += n
                del states
            N = Counter(); Z = Counter()
            for (c, nb, h), n in acc.items():
                N[(c, nb)] += n; Z[(c, nb)] += n * n
            del acc
            ends += len(N); tot += sum(N.values()); totZ += sum(Z.values())
            S_up += sum(sqrt_up(z) for z in Z.values())
            SN_dn += sum(sqrt_dn(n) for n in N.values())
        assert tot == 5 ** K
        theta = 2 * S_up * rhi ** K
        print(f"arc {kind:8s} k={K:2d} endpoints={ends:6d} sumN={tot} sumZ={totZ} sum sqrt(Z) <= {float(S_up):.2f} "
              f"sum sqrt(N) >= {float(SN_dn):.2f} (2S)^(1/k) <= {float(2*S_up)**(1/K):.4f} "
              f"2 S r(1)^k <= {float(theta):.5f} exact-fraction test theta<1: {theta < 1}", flush=True)

if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
