# LF43. One spatial shift and a fixed-aspect collision

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lift43. Same-family working proof. One short **single-circle** mean and a second, much longer **two-circle** collision suffice. The latter only needs to clear a fixed threshold. Neither test is proved at the unsmoothed crossing. No arithmetic result, empirical input or framework axiom is used.

## 1. Propagating an ordinary collision

Use ordinary isotropic four-dimensional pure Wilson SU(2), probability Haar and weight $\exp[-\beta(1-\operatorname{Re} U_p)]$ per plaquette, half trace, $0<\beta<\infty$. For a spatial cube of side $m$ put $R_m=T_m/\lambda_m$ on physical states at the true positive Perron top. Write
$$
 M_t(m)=\operatorname{Tr} R_m^t,\qquad
 p_t(m)=M_{2t}(m)/M_t(m)^2,\qquad
 d_s=-\log p_{s/2}(s).
$$
Use integer periods at least four, $s\ge8$ divisible by four, $n\ge s$ even. These are **full** heats. Positivity gives $M_t^{-2}\le p_t\le M_t^{-1}$. For even $t$ use the bounded independent-circle read of [L29 §1](lift29.md) at period $t$. No Perron data are needed in the read.

For every such $s,n$ at the same coupling,
$$
 \log M_{s/2}(n)\le (2n/s-1)^3 d_s.                              \tag{1}
$$
Indeed let $P$ denote log ordinary partition per lattice site, $D_s=P(s,s,s,s)$ and $P_*(n)=n^{-3}\log\lambda_n$. As in [TH39 §3](theta39.md), $P$ is increasing and convex in each inverse period by monotonicity and Hölder for the sequence norms of the nonnegative Wilson transfer eigenvalues. The zero inverse period means the infinite-period limit. In every axis use the **same** ordinary partition. Exactly
$$
 P(s/2,s,s,s)-D_s=d_s/s^4.
$$
Starting from $s^4$ enlarge the three spatial sides to $n$ in turn, then the time side to infinity. If the accumulated pressure drop before a step is $x$, enlarging the next period from $s$ to $v$ costs at most
$(1-s/v)(d_s/s^4+x)$
by the secant from $s/2$ to $s$ with the current transverse periods. Its first pressure is at most $P(s/2,s,s,s)$. Thus $x+d_s/s^4$ grows by at most $2-s/v$, giving
$$
 s^4(D_s-P_*(n))\le[2(2-s/n)^3-1]d_s\le15d_s .                   \tag{2}
$$
Bound $P(s/2,n,n,n)$ by $P(s/2,s,s,s)$ and subtract $P_*(n)$ to get (1).

In particular
$$
 d_s\le 1/4096\quad\Longrightarrow\quad
 M_{n/2}(n)-1\le 2^{-n/s},\qquad
 \|R_n|_{\Omega_n^\perp}\|\le 2^{-2/s}.                         \tag{3}
$$
For $y\le1/4096$, $y\ge0$, $e^{27y}-1\le28y$. By (1) with $n=2s$, and squaring only the nonvacuum weights,
$$
 d_{2s}\le 2\log M_s(2s)\le2(e^{27d_s}-1)^2\le2048 d_s^2 .
$$
Thus for $r=2^j s$ one has $2048d_r\le2^{-r/s}$. Take the largest such $r\le n$. By (1), $M_{r/2}(n)-1\le28d_r$. Power the nonvacuum sum by $n/r\ge1$ to get (3). This argument allows all intervening larger sides without divisibility by $s$.

[PT9](plateau9.md) and [J9](joint9.md) treat a different, **flat-neutral** test at very short aspect. They can tolerate hidden charged levels. Here time is half the spatial side and the required full excess is much smaller. Substitution of a projected pressure into the four secants would lose the common partition. A bounded physical $as$ in (3) suffices by itself for a uniform physical edge, subject to nontrivial total matching. The $s$ below has $as\to\infty$, so that edge alone degenerates.

## 2. A character average on a single period

Take $b=2u\ge4$ divisible by four for the equal-arc reads, $k=\lfloor(n/b)^{1/4}\rfloor\ge2$, $N=k^4 b\le n$, $s=k^3 b$. On the ordinary $b$-circle with spatial side $N$ let $A$ be the fully integrated kernel of $T_N^{b/2}$, opposite endpoints $(x,y)$ of density $A(x,y)^2/\operatorname{Tr} T_N^b$ against product Haar. For $i=1,2,3$ choose $j_i$ independently and uniformly among units modulo $k^i$. Let $U_h$ be spatial translation with
$$
 h_i=N j_i/k^i,\qquad
 q_h=\mathbb E\frac{2W}{1+W^2},\qquad W=\frac{A(x,U_h y)}{A(x,y)},\qquad q=\mathbb E_h q_h .
$$
Then
$$
 \boxed{\quad \log M_b(n)\le(n/N)^3[\log(1/q)+15d_s],\qquad
 p_b(n)\ge(q e^{-15d_s})^{2(n/N)^3}.\quad}                       \tag{4}
$$

First $q_h=\operatorname{Tr}(T_N^b U_h)/\operatorname{Tr}T_N^b$ up to the immaterial shift sign. Indeed $(x,y)\mapsto(y,U_{-h}x)$ interchanges the two kernel values by symmetry and common translation. Average the two integrands to get their product divided by the partition. Thus $q$ is a normalized thermal momentum contrast. For total momentum label $p$ modulo $N$ its multiplier is
$$
 \prod_{i=1}^3\frac{\sum_{j\bmod k^i,\ (j,k)=1}e^{2\pi i p_i j/k^i}}
                         {|(\mathbb Z/k^i)^\times|}.
$$
For dyadic $k$ each factor is $1_{p_i=0\bmod k^i}-1_{p_i=k^i/2\bmod k^i}$. Keeping only the first term would invalidate the comparison.

The shifted numerator has periods $(b,h)$ and $N e_i$. Its first spatial projection has period $s$ since $\gcd(h_1,N)=s$. The transverse lattice at first coordinate zero has temporal generator $(kb,kh_2,kh_3)$ and the two remaining pure spatial periods $N$, since the coefficient of $(b,h)$ must be divisible by $k$. A period vector with first coordinate $s$ closes the first transfer by a tangential translation. Remove that unitary by $|\operatorname{Tr}D^s U|\le\operatorname{Tr}D^s$ on the transverse torus. The Wilson transfer is positive there by the usual product of positive link convolutions, gauge averaging and half tangential weights. Periodic identifications by translations preserve that argument. The second projection now has period $\gcd(kh_2,N)=s$, leaving generator $(k^2 b,k^2 h_3)$. Repeat at $\gcd(k^2 h_3,N)=s$ to leave pure time $k^3 b=s$. Thus every term has upper bound $\exp(s^4 D_s)$ and $s^4=bN^3$. This closure argument requires no continuous rotation. Consequently
$$
 P(b,n,n,n)\le P(b,N,N,N)\le D_s+\log(1/q)/s^4 .
$$
Subtract $P_*(n)$, use (2) and restore the volume. This proves (4), including the cost of rounding the spatial side. The auxiliary side really is $N$ unless $n=k^4 b$.

## 3. Consequence and attempted falsification

Take infinite time first at each original cutoff, $a\downarrow0$, $L=an\to\infty$, $ab\sim C_*\log L$, $C_*>0$. Thus $n/N\to1$, $as\sim (L^3 ab)^{1/4}$ and $n/s\to\infty$. It would suffice on this same tuning that
$$
                 q\ge L^{-K}\quad(K<\infty),\qquad d_s\le1/4096
                                                                    \tag{5}
$$
eventually. By (3)–(4) the original short heat is polynomial and the original long heat tends to one. Under [RF42](rare42.md) and its stated inputs this gives a simple vacuum and edge at least $3/C_*$ on a nontrivial strongly continuous, positive-energy limit with positive-time Gram matching of a **total** bounded local family. The return ratio at increment $v>0$ is at most $e^{-3v/C_*}$ after every limiting wait on the vacuum complement. For sectors outside that matching a separate argument is necessary. Equation (3) alone controls their cutoff loss only on scale $as$. No relative bound on disappearing cutoff directions is asserted.

**First attempt.** Could the balanced comparison already give the short heat? In (1) it gives decay at $s/2$, too late for $b$. For a control put independent two-state chains of eigenvalues $1,r$ on each line of each coordinate, one spin per orientation at each site. The transfer spectra are positive and the scalar partition is isotropic. With $B_t=\log(1+r^t)$, direct orbit counting gives
$$
 \log M_b(N)=N^3 B_b,\quad d_s=s^3(2B_{s/2}-B_s),\quad
 -\log q=N^3 B_b-s^3 B_s.
$$
Indeed the shift has order $k^3$, so there are $s^3$ time orbits of length $s$. Take $a=1/L$, $n=L^2$ for even integers $L$, $ab\sim10\log L$. For $r=e^{-a}$ both costs vanish. For $r=e^{-a/\sqrt L}$ the balanced cost tends to zero but $-\log q\sim N^3\log2$, defeating the short heat. These are axis-transfer controls. No Wilson realization or diagonal reflection positivity is assumed. For the free massless Bose control even one nonzero mode of energy $2\pi/(as)$ costs $\log[(1+e^{-\pi})/(1-e^{-\pi})]$ at the balanced collision.

**Second attempt.** Translation positivity cannot by itself pay for stationary multiplicity. A static translation-invariant sign adds zero shift cost and $\log2$ to $d_s$. Arbitrarily many such labels defeat any polynomial bound from the shift alone. A positive two-state approximation with vanishing total loss over $n$ steps has the same limiting single-label behavior. On actual Wilson, [CW36](charge36.md) gives the opposite of the balanced hypothesis if $\beta\ge10^4s$ with its other hypotheses and $\beta\to\infty$, by applying its charged trials at side $s$. Then $M_{s/2}(s)\ge8-o(1)$ and $d_s\ge\log(8-o(1))$. The available unsmoothed crossing bounds do not force that comparison. [Tube10](tube10.md) varies the coupling to cross a neutral heat threshold. Tuning a different crossing would not verify (5). Even a first crossing with compact heat can lose all nonvacuum local signals as in [the decorated spin example](escape10.md).

For an exact [0,1] mean $p$ at least $p_0>0$, $\lceil1/(p_0\epsilon^2\eta)\rceil$ independent groups suffice for relative error $\epsilon$ with failure probability at most $\eta$ by variance and Chebyshev. For $q$ use a fresh short circle and shift, for $p_{s/2}$ two independent balanced circles. For absolute tolerance $\epsilon$ one can instead use $\lceil1/(4\epsilon^2\eta)\rceil$ groups. Averaging all shifts on one circle leaves variance of its conditional mean. Separate complete replicas add log prices. Exact sampling and exact marginalized kernels have no efficiency guarantee here.

## 4. Readings

Followed [Levent Alpöge's November outline with Claude](https://alpo.ge/remark.pdf), p. 1, p. 3 n. 4 and p. 4 items 8–10, 12, 14–16. The proposed square-root chain of theta lifts creates multiplicity, with separate norm and divisibility costs, a common Bessel period and extra averaging over characters. Here all characters tested in (4) have the same triangular period sizes. The exponent $1/4$ is forced by the volume. No automorphic lifting or divisibility theorem is assumed.

Separately read the [December Alpöge–Anonymous–Claude release](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's verification report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). Selected source passages only through the [unofficial Deicyde mirror at e4d4ff2](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P). M29208 w909312 and M48539 w307752, w001988 normalize nonnegative shares, using unramified primes for equality. M17167 and M56340 w621260 lines 17–36 use simultaneous witnesses at square scale. M71675 w354439 requires approximation and ideal-norm control. M62381 w525077 uses strict exponent slack, M94366 w614371 and M10965 w148325 cancel a common displaced term before charging rounding, M98999 w979540 separates tail and displacement. The contrast here is signed after Fourier expansion. No archive identity check, Lean replay or import of arithmetic claims.

Compare Leonardo Giusti and Harvey B. Meyer, [Thermal momentum distribution from path integrals with shifted boundary conditions](https://arxiv.org/pdf/1011.2727), (1), (2), (6). No continuum equation of state is used. Targeted main and open PR searches on Wilson swap collision, entropy and pressure, Yang–Mills reflection positivity, plus literature search on thermal shifts gave no matching implication in the returned material. [Finite checks](lift43.py) and [output](LIFT43.txt) exercise the arithmetic and controls only. Next bound the signed momentum contrast and the full aspect-two collision together, or find a neutral replacement for the four ordinary secants.
