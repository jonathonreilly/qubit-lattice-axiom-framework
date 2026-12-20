# OA104. A sum over unconditioned Wilson shells

20 December 2026 UTC. Working argument for ordinary four-dimensional pure isotropic Wilson SU(2), probability Haar and plaquette half-trace exponent at fixed $0<\beta<\infty$. Same family, no independent verification. This gives a finite upper for the normalized heat and a necessary **multiscale** test for the residual of [CP103 (9)](caps103.md). The shell information on the right remains to be estimated.

## 1. An unconditional experiment

On the tori of [RT102](tail102.md) let $V=L^3$, $B$ the even period, $R=T/\|T\|$, $h_B=\log\operatorname{Tr} R^B$, $G,Z$ the two opposite Gaussian seam displays in separate local frames. Use all three outgoing spatial readings per site. Write
$$
 S=I(Z;G)/V,\qquad C=6\log(1+\beta).
$$
We use $h_B/V\le S$ as in RT102. Each display has independent standard four-dimensional noises per edge over raw means of norm at most $2\sqrt\beta$. The excess over noise entropy per site is at most $C$ by the covariance trace bound and Gaussian maximum entropy.

Take concentric cubes $Q_j$ in the spatial seam of side $3^j$ and volume $b^j$, $b=27$. For each $1\le m\le M$ require $3^m\le\min(L/2,B/2-2)$. The box in spacetime consists of the vertices of $Q_m$ at times $-(3^m-1)/2$ through $1+(3^m-1)/2$, around the seam $0,1$. Take as interior the links with **both** endpoints there, omitting the time links from 0 to 1 at spatial sites on the rim of $Q_m$ (those with a nearest neighbor outside). Read $P_m$, the exterior links sharing a plaquette with some interior link. For $0\le n<m$ define
$$
    D_{nm}= b^{-n} I(Z_{Q_n};P_m).
$$
There is no earlier disclosure, unknown posterior, or shared frame in this test. We obtain
$$
 \boxed{\displaystyle
 \sum_{m=1}^{M}\max_{0\le n<m}
    b^{n-m}[S-D_{nm}]_+\le \frac b{b-1}(C-S).}                 \tag{1}
$$
In particular choose one $n_m<m$ on any nonempty set $E$ of outer indices and $w_m=b^{n_m-m}$. Writing $A=b/(b-1)$,
$$
 \frac{h_B}{V}\le S\le
 \frac{AC+\sum_{m\in E} w_m D_{n_m,m}}{A+\sum_{m\in E}w_m}.       \tag{2}
$$
The same bounds hold substituting $d_{nm}=b^{-n}I(Z_{Q_n};G,Z_{Q_m^c})$ for $D_{nm}$, even without the temporal size restriction. All complements of $Q_m$ here are in the seam torus. One can take the minimum over all aligned descendant cubes at depth $m-n$ for this last version.

## 2. Proof

Let $N$ be the noise entropy per site and put
$$
 c_m=b^{-m}H(Z_{Q_m}\mid G,Z_{Q_m^c})-N,\qquad
 h=H(Z)/V-N .
$$
All entropies are finite by the noise floor and the second moment bound. The sequence $c_m$ increases weakly by dividing into $b$ equal subcubes and conditioning each on all others. Moreover
$$
 0\le c_m\le h-S,\qquad b^{-m} H(Z_{Q_m})-N\ge h.                \tag{3}
$$
For the first upper, order all sites arbitrarily. Expand each translated conditional block in this order. Every term conditions on $G$ and at least the preceding sites of the whole torus. For the second inequality expand an unconditioned block, which uses at most the preceding sites. Sum over all translates and use stationarity. Each site occurs $b^m$ times. No divisibility of $L$ by $3^m$ is needed.

In the conditional entropy defining $c_m$ put $Q_n$ first. The remaining region consists of $b-1$ sibling cubes of size $b^{p-1}$ at each level $n<p\le m$. Condition each sibling also on all unread sites. This yields
$$
 b^m c_m\ge H(Z_{Q_n}\mid G,Z_{Q_m^c})-b^nN
             +(b-1)\sum_{p=n+1}^m b^{p-1}c_{p-1}.
$$
Subtract the sibling sum and telescope. With $\Delta_p=c_p-c_{p-1}\ge0$ this gives
$$
 b^{n-m}(S-d_{nm})
 \le b^{n-m}(S-h+c_n)+\sum_{p=n+1}^m b^{p-m}\Delta_p
 \le \sum_{p=1}^m b^{p-m}\Delta_p.                               \tag{4}
$$
The last bound is common to every descendant. Take the maximum of positive parts **once per outer scale** and sum the geometric series in $m\ge p$. The result is at most $A(c_M-c_0)\le A(C-S)$. Charging each descendant separately would lose this bound.

The smaller cube is inside the larger with at least one lattice step of padding. In fact $3^m-3^n\ge2$ and when $n=0,m=1$ an outgoing edge from the center may end on the rim. In that case the tested mean uses a removed time link on the rim, itself in $P_m$ by the plaquette of the reading. Thus all tested means are functions of interior links and $P_m$. Outside readings use only exterior links. In particular if an outgoing edge enters the box, the time link at its inner endpoint was omitted from the interior. The opposite readings also use exterior links. The Wilson conditional density on the interior given the exterior depends only on $P_m$. Independent noises give $d_{nm}\le D_{nm}$ by data processing. This proves (1) and (2).

The shell has order $3^{3m}$ links, so charging its entire capacity separately does not give a small information density. For slabs $Q_m$ of width $3^m$ in one spatial coordinate and full periodic extent in the other two, take $b=3$, divide entropies also by $L^2$, and use the same proof with only two siblings at each level. The other two periods require no enlargement.

## 3. Consequences and a raw-row version

In a maximizing local limit of CP103 (9), (1) holds with $S=r_*=s$ for every $M$, hence also for the infinite sum. For fixed boxes the conditional Gaussian entropy given the shell converges by finite Wilson kernels, compactness and the Gaussian envelopes in RT102 §2. The unconditional entropy converges likewise. 

If $s>0$ and $0<\delta<s$, at indices with $D_{m-k_m,m}\le s-\delta$ one has
$$
        \sum_{m\text{ at these indices}} b^{-k_m}
                 \le A(C-s)/\delta .                              \tag{5}
$$
Thus $s\le\liminf_m D_{m-k,m}$ for **each** fixed $k\ge1$. More strongly, $D_{m-k_m,m}\to0$ with $k_m=\max(1,\lceil\log_b m\rceil)$ suffices to prove $s=0$, since the weights dominate $1/(bm)$. Here the separation divided by inner side grows like $(\log \text{side})^{1/3}$. Even a set of scales of divergent harmonic sum suffices. A sequence on which the information dips with finite total weight need not work. This uses no uniformity in the prediction of one site from a masked list.

There is a separate strengthening for the raw spatial row $X$, using the additional erasure identity in [SE80](separate80.md) from two-slab (737). Let $h_X$ denote the entropy rate relative to Haar and $c_m^X=b^{-m}H(X_{Q_m}\mid X_{Q_m^c})$. The identity says $\sup_m c_m^X=h_X-s$ (tiling makes ternary sizes cofinal). Use $D^X_{nm}=b^{-n} I(X_{Q_n};X_{Q_m^c})$, now in the **same spatial row alone**. The proof of (4) uses only $H(X_{Q_n})/b^n\ge h_X$ and $c_n^X\le h_X-s$. The Gibbs lower density bound ensures $c_0^X> -\infty$. Thus
$$
 \sum_{m\ge1}\max_{0\le n<m}
 b^{n-m}[s-D^X_{nm}]_+\le A(h_X-s-c_0^X).                         \tag{6}
$$
This version does not exchange a decreasing intersection with adjoining observations. It also avoids the two temporal boundaries. The finite heat bound (1) does not require (737).

## 4. Scope and comparison

The point of multiscale summation is to test a whole array before dividing by its size. An argument from fixed windows alone sees no possible defect on the left of (5). Conversely, an array of independent bits copied identically at every time has $S=\log2$ for exact displays and its temporal shell reveals every tested bit. Its spatial row alone is iid, so (737) cannot be used there. For independent reversible fair sign chains with correlation $\rho$ per step, $0<\rho<1$, the exact row-pair information per sign at distance $t$ is $\log 2-H_{\rm bin}((1-\rho^t)/2)$, which tends to zero. These are comparisons outside Wilson theory.

At $aB\sim C_*\log L_{\rm phys}$, (2) still has a capacity term of order $C/\log \min(L,B)$ even with all $D$ replaced by zero and the largest possible weights. This route alone misses [GA30.5](activation30.md). A massless Bose field without the zero oscillator contributes order at least $(L_{\rm phys}/\log L_{\rm phys})^3$ to log heat by the low momentum cube of GA30. One hidden centered level of energy $L_{\rm phys}^{-2}$ contributes at most $\log 2$ and returns a normalized factor $e^{-T/L_{\rm phys}^2}$ after any prior wait for a further physical $T>0$. A gapped complement with edge $g>0$ returns at most $e^{-gT}$. There is no such Wilson estimate here.

The comparison is with Ruizhi Liu and Lauritz van Luijk, [An entropic characterization of Haag duality](https://arxiv.org/abs/2609.13550), v2, §2.2 pp. 7–8, (17)–(20), Theorem 2.2 and its proof. They take a translation-invariant **pure** state on the one-dimensional chain of finite matrix algebras $M_d$. Complementary interval entropy differences give an annular conditional mutual information tending to $4ms$ at fixed inner half-width $m$ and entropy density $s$, yielding equivalence of zero density and half-chain Haag duality via their abstract criterion. Here the complement is an actual classical conditional experiment. The estimate for the unknown density uses the nonnegative increments at every scale in (4). No purity, quantum duality, or monotonicity in shell width of an individual conditional gain is assumed.

**Decision.** Try an upper on the raw **one-row** separation experiment (6) at a growing ratio with nonsummable weights. Uniform smallness for all large inner sizes at fixed arbitrarily large ratios also suffices if the bound tends to zero in the ratio. Neither follows from the fixed-support exterior theorem. The physical rate, nontrivial total matching and vacuum obligations remain open.
