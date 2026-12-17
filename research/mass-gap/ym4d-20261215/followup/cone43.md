# CE43. A long heat test for the vacuum without a short heat hypothesis

17 December 2026 UTC. Lead43, OpenAI GPT-6.3 Astra max. Working argument, pending review, using [GA30.3](activation30.md), [NT39 §1](tensor39.md) and [DT40 §2](diagonal40.md). The bound below uses only the heat at half the side. A sharp distinction from [RF42](rare42.md) is that the bound is proportional to the **square of the heat itself**. A growing heat can make it useless. It does not by itself give a gap.

## 1. Finite bound

Ordinary isotropic pure four-dimensional Wilson SU(2), probability Haar, plaquette action $\beta(1-\operatorname{Re} U_p)$ with half trace, $\beta>0$. Take infinite time at even spatial period $n$ first. Use the full physical transfer $R=T/\lambda$ at the true Perron top in stationary coordinates, $H=-a^{-1}\log R$ on positive spectrum, $Z_j=\operatorname{Tr}R^j$, $L=an$. Take a real gauge-invariant mark $|F|\le1$ with endpoints in $[0,d]\times[-d,d]^3$ for an even $d\ge2$, padding the future end if needed. Write $g=V(F)$ for its stationary initial-cut prediction, $\nu_g$ its spectral measure. Take even pitch $h\ge8d$, $\tau=ah$, $M=n/h$. Absolute constants suffice. For $M$ large and $0<\tau E<c_0$,

$$
 \boxed{\displaystyle
 \int_{[0,E]} \min(1,Lx)^2\,d\nu_g(x)
 \ \le\ C Z_{n/2}^{\,2}\left[(\tau E)^2+
                    \frac{(1+\log M)^3}{M^2}\right].}              \tag{1}
$$

This is a low-energy weight bound for every such mark, with no lower cutoff on its overlap. The factor on the left deliberately vanishes at the vacuum. The proof uses the axial, diagonal and reflected transfer estimates on **one** ordinary $n^4$ torus. The two uses of the diagonal transfer are different. A fixed eighth difference extracts a positive first spectral difference of a spatial mean. Differences of order proportional to $M/r$ stop low energy escaping this mean by oscillating in space.

Let $Q$ denote ordinary torus probability, $K_F$ the width-$d$ insertion with initial slice as row, normalized by $\lambda^d$ in stationary coordinates. Then $g=K_F1$. For any real slab function $B$ in the same time interval and $0\le\ell\le n/2-d$,
$$
 \|R^\ell V(B)\|^2
 \le \|R^\ell K_B R^{n/2-d-\ell}\|_{\rm HS}^2
 = Z_n Q\big[(\theta B)(U_0^{2\ell} B)\big].                    \tag{2}
$$
Here $\theta$ reflects through the initial time slice, $U_0$ shifts by one step. This is the norm on the vacuum vector bounded by the squared Hilbert–Schmidt norm, followed by cyclic trace expansion. In particular $\|V(B)\|^2\le Z_n Q(B^2)$. Using $Q$ as if it were the stationary cylinder would lose this price.

## 2. Diagonal derivative bound

For two marks of modulus at most one with supports of the sizes above (either orientation), suppose their projected centers along $e_i\pm e_j$ have cyclic separation at least $b$ in levels, $b\ge C h$. A positive two-level step is translation by $v=e_i\pm e_j$. Displace one mark by an integer multiple of $v$. The corresponding torus expectation extends to a function of this displacement holomorphic on $|z|<c b$, bounded there by
$$
                     D= Z_{n/2}^2/Z_n\ge1.                         \tag{3}
$$
Here and below centers need not have the same parity. The slabs can be centered at the neighboring even levels with one more level of padding.

Indeed read the ordinary torus in that diagonal, as in DT40 §2. The split crossing plaquette uses the private Gaussian identity there. The two-level transfer $S$ is positive semidefinite by the half-transfer factorization, with nonnegative kernel. Keep the tangential closing shift, of operator norm one. The plain trace $W=\operatorname{Tr} S^{n/2}$ has a skew pair of periods $n(e_i\mp e_j),(n/2)(e_i\pm e_j)$. Read along $i$, drop the closing unitary and use the sequence norm inequality in $j$ to obtain
$$
 W\le\mathcal Z(n/2,2n,n,n)\le\mathcal Z(n/2,n,n,n)^2=\lambda^n Z_{n/2}^2 .
$$
Use the same local normalization in all traces. The actual ordinary denominator is $\lambda^n Z_n$. Place both insertions in slabs of a common integer width $w=O(h)$ in transfer steps, with a seam in an empty gap. Moving one replaces the two empty lengths by $g_1+z,g_2-z$. Choose the disc small enough that both real gaps remain greater than $2w$. For the largest dyadic $p\le n/(2w)$, reserve $n/(2p)-w<w$ on each following gap. GA30.3 gives padded Schatten norms at most $W^{1/p}$. Each remaining real length $l$ contributes $W^{2l/n}$ by Schatten Hölder, imaginary powers cost at most one, and the reciprocals sum to one. This proves (3) including genuine marks at the integer displacements. Positive real lengths justify holomorphy. The lower bound $D\ge1$ follows by squaring the sum of the half-period eigenvalue powers.

Consequently $j$ successive forward differences with the same step $s$ along $v$ cost at most
$$
                     D(C j s/b)^j                                \tag{4}
$$
if $js\le c b/2$. Integrate the derivative $j$ times and use Cauchy on half-radius discs. This retains the factorial price even at growing $j$.

For a difference of order $k$ in a single axis $i$ with **even** stride $u$, set $A=U_{e_i+e_j}^{u/2}$ and $B=U_{e_i-e_j}^{u/2}$. Expand
$$
              (1-AB)^k=((1-A)+A(1-B))^k .
$$
Each term contains at least $k/2$ differences in one of the two diagonals. Keep those, expand the others as ordinary translations. If both original projections are separated by $b$ and $ku\le c' b$, with $c'$ sufficiently small, the translated supports still have separation at least $b/2$. Apply (4) to the kept differences. The absolute sum of coefficients is at most $4^k$. An additional order-$k$ difference on the second mark can also be expanded, costing at most $2^k$ and a further $ku$ of displacement. Thus in either case the bound is
$$
                        D(C k u/b)^{k/2}.                           \tag{5}
$$
The condition can be tightened so the base is below one. Fixed extra translations of size $O(u)$ are allowed by adjusting separation. This only estimates products of two bounded insertions before differences. No assumption on independence between placements enters.

## 3. A positive first difference from an eighth difference

Let $F_r$ be the spatial average on $h\{0,\ldots,r-1\}^3$, $1\le r\le M/100$. Split it into $B_+,B_-$ even and odd under time reflection about $d/2$ (including link reversal). Put
$$
 C_\pm(j)=Q[B_\pm U_0^{jh} B_\pm].
$$
These functions are even in $j$ by translation. For any **fixed** symmetric Laurent stencil of order $k=4$ or $8$ at one, the corresponding combination of $C_\pm$ about zero is bounded in absolute value by $CD/r^2$ or $CD/r^3$, respectively. To see this, factor out $(1-z)^k$, leaving finitely many shifts. For a pair of averaging sites a distance $m$ apart in grid maximum norm use a spatial axis of largest separation. Both diagonal projections with time have separation $mh$ up to $O(h)$, so (5) costs $CD(1+m)^{-k/2}$, using the trivial bound for bounded $m$. Sum over $O((1+m)^2)$ choices per shell per first site and divide by $r^3$. Only the eighth-order sum converges at infinity.

In the time transfer $K_{B_\pm}^{*}=\pm K_{B_\pm}$. For $1\le j\le16$, $M$ sufficiently large, $\pm C_\pm(j)$ is a positive sum of functions
$$
                   e^{-jz}+e^{-(M-j)z},\qquad z\ge0 .
$$
Indeed expand $Z_n C_\pm(j)=\operatorname{Tr}(K_{B_\pm}R^{jh-d}K_{B_\pm}R^{n-jh-d})$. Pair eigenvalues $a_1\ge a_2>0$ with $z=h\log(a_1/a_2)$. The weight before division by $Z_n$ is $|(K_{B_\pm})_{12}|^2 a_1^n/(a_1a_2)^d$ for distinct indices, with the usual half for one diagonal entry. Zero eigenvalues drop out of both strictly positive gaps. The assertion does not use such a representation at overlapping lag zero.

For the odd component $C_-(1)\le C_-(2)\le0$. Hence
$$
 3 C_-(0)\le 3 C_-(0)-4 C_-(1)+C_-(2)\le CD/r^2
$$
by the fourth-order stencil (symmetrize each nonzero lag). For the even component let $D_j=C_+(j)-C_+(2j)$. Each spectral summand is proportional to
$(1-e^{-jz})(e^{-jz}-e^{-(M-2j)z})$, so $0\le D_{2j}\le2D_j$ for $j=1,2,4$. Consequently
$$
 1400 D_1\le4096 D_1-1344 D_2+84 D_4-D_8\le CD/r^3 .                 \tag{6}
$$
The symmetric stencil in (6) annihilates powers through degree seven. The three vanishing even moments follow from $(X-4)(X-16)(X-64)$ at $X=4,16,64$, with the opposite sign for the displayed coefficient list. A bound on the eighth spectral power alone would not give (6).

Set $y=\tau x$ in spectral integrals. Keep just the vacuum-to-excited pairs in $D_1$. Their weights contain $e^{ad x}\ge1$ times the squared entries of $V(B_+)$ divided by $Z_n$. On $0\le y\le1$ the difference factor dominates $c y(1-e^{-My/2})$ for large $M$. For $B_-$ apply (2) at zero and the fourth-order bound. Since $V(F_r)=V(B_+)+V(B_-)$, we have
$$
  \int_{y\le1/r} y(1-e^{-My/2})\,d\nu_{V(F_r)}
                          \le C Z_{n/2}^2/r^3 .                    \tag{7}
$$
This is a finite estimate on the actual vacuum spectral measure. The odd contribution pays the extra $1/r$ from the restricted band.

## 4. Controlling what spatial averaging misses

Let $U_i$ act on the stationary cut by a spatial translation. It commutes with $H$. Put $G=(1-U_i^{jh})^k F$ for $1\le j\le r$ and $\ell=\lfloor n/10\rfloor$. Apply (2), with $V(G)=(1-U_i^{jh})^k g$. The two original centers have temporal separation $2\ell+d$, so their separations in both diagonal projections with $i$ are at least $n/6$ before the shifts. Use (5) including the second mark. For $kr\le c M$,
$$
   \|R^\ell(1-U_i^{jh})^k g\|^2
            \le Z_{n/2}^{\,2} (C k r/M)^{k/2}.                      \tag{8}
$$
Both temporal reflections and any spatial signs here act on the entire mark. The large power is paid before any spectral restriction.

Let $\mu$ be the joint measure of $g$ in $y=\tau x$ and the three unit-circle translation eigenvalues $\omega_i$. On $y\le c_1/r$ the inverse heat price for the squared norm is at most $\exp(2c_1 M/r)$. Choose $k=\lfloor\epsilon M/r\rfloor$, $\epsilon$ a fixed small constant. For $M/r$ large, (8) gives
$$
 \int_{y\le c_1/r}|1-\omega_i^{jh}|^{2k}\,d\mu
      \le Z_{n/2}^2\,12^{-2k}e^{-c_2 M/r}.                         \tag{9}
$$
Indeed first take $(C\epsilon)^{1/2}<12^{-2}e^{-4}$ and then $2c_1<\epsilon$, using $k\ge\epsilon M/(2r)$. We can take $c_1<1$.

The multiplier of $V(F_r)$ is $m=\prod_i r^{-1}\sum_{j=0}^{r-1}\omega_i^{jh}$. If $|m|<1/2$, at least one factor has mean distance of its summands to one greater than $1/6$, since $(5/6)^3>1/2$. Jensen in $j$ and (9) bound the mass of this exception in the band by $3Z_{n/2}^2 e^{-c_2 M/r}$. Thus (7) gives
$$
 \int_{y\le c_1/r} y(1-e^{-My/2})\,d\nu_g
   \le C Z_{n/2}^2(r^{-3}+r^{-1}e^{-c_2 M/r}).                     \tag{10}
$$
The argument does not require convergence of joint momentum measures. It suffices that the translations are unitary commuting symmetries at each cutoff. It does not rule out high momentum aliases of the pitch, which the spatial mean keeps.

Take dyadic $r$ up to the largest $r_*\le c_3 M/(1+\log M)$, for $c_3$ small so the exponential in (10) is at most $M^{-3}$. On the last interval $y\le c_1/r_*$, $\min(1,My)^2\le C M y(1-e^{-My/2})$, giving the second term of (1). On each $c_1/(2r)<y\le c_1/r$, (10) bounds the mass by $C Z_{n/2}^2 r^{-2}$. Sum the geometric series over intervals meeting $[0,\tau E]$, with $c_0<c_1/2$. This proves (1).

## 5. Consequences, sharpness and limits

Take $a\downarrow0$, $L\to\infty$, $\tau$ bounded above and away from zero. No short heat premise is needed for the following vacuum test. If $Z_{n/2}=O(1)$, first take the upper cutoff limit in (1) at fixed small $E$ and then $E\downarrow0$. Any surviving zero-energy weight is confined to $Lx\to0$ in this order, in the sense that for each $\eta>0$ the limsup mass in $[\eta/L,E]$ tends to zero. For a centered mark the stationary Perron projection is exactly zero at each cutoff. Therefore if a positive-time matched centered measure has an atom at zero, then
$$
                 \liminf Z_{n/2}\ge2 .
$$
Indeed a violating subsequence has bounded heat and some $\eta>0$ for which $Z_{n/2}-1<e^{-\eta/2}$, excluding every positive level through $\eta/L$. Apply (1), using a continuous spectral test equal to one at zero, supported below $E$. Its convergence follows from positive-time matching by uniform polynomial approximation in $e^{-x}$ with zero constant term at infinity, using bounded cutoff norms. The same reasoning works on a subsequence with bounded full heat and a strict heat threshold below two in the mark's own reducing sector containing the vacuum.

Thus even $\liminf Z_{n/2}<2$ suffices for simplicity on a **matched total centered** family of the stated bounded words. Alternatively, under bounded long heat, vanishing of each original centered return at $n/2$ suffices, since $e^{-Lx/2}\ge e^{-1/2}$ for $Lx\le1$. For a genuine positive edge one can add the separate [TR42](tensor42.md) short test at $2au\sim C_*\log L$, $A=1+\log Z_{2u}=o(L)$, $A\le L^{\delta+o(1)}$, $0\le\delta\le1$. The conditional edge is then at least $(3-\delta)/C_*$ on that complement, giving a return ratio at most $e^{-\Delta(3-\delta)/C_*}$ over every fixed physical increment $\Delta>0$ after every limiting wait, for any nonzero limiting vector there. No relative assertion for vanishing cutoff overlaps is made.

For example a single centered level with nonvanishing weight and $x=b/L$, $b>0$, would satisfy bounded long heat and could have $Z_{n/2}<2$ as a bare spectrum. It violates (1) with $E=b/L$. A level with $x=L^{-2}$ passes the order test and contributes $1-o(1)$ beyond the vacuum to the heat. That distinction cannot be made by a test of nonzero energies in the fixed-time limit. The exponent two on the continuum side is consistent with a free massless scalar in three spatial dimensions. With bounded smooth compactly supported smearing of the test function, the one-particle low norm has radial integrand bounded by a constant times $p^2/p$, hence integral $O(E^2)$. For a nonzero Fourier value at the origin the order is exactly $E^2$. This comparison concerns spectral weights only. The zero-oscillator-removed free Bose gas still violates the separate short test by [GA30 §Limits](activation30.md#limits-and-discrimination), whereas a positive-mass gas passes at large enough $C_*$. Neither gas supplies the Wilson inputs.

This improves the conditional vacuum test for bounded long heat. It does **not** establish that heat bound at an interacting matching. Nontrivial construction, totality (including any larger sectors) and the general Yang–Mills question remain open. Next target an upper bound strictly below two on a subsequence or an undifferenced late pair with bounded long heat. Multiple independent replicas multiply partition costs. All manipulations here use one ordinary torus trace and a deterministic average, with no iid reading of translates.

The [finite diagnostic](cone43.py) and [output](CONE43.txt) exercise the stencil, parity, normalization and slow controls. They cannot verify the Wilson analytic inequalities or any limit. Related searches for diagonal transfer, bounded point fields, reflection positivity and infrared bounds found classical background including J. Fröhlich, R. Israel, E. H. Lieb and B. Simon, [Reflection Positivity and Phase Transitions I](https://www.math.caltech.edu/SimonPapers/93.pdf). No Gaussian domination theorem is used. The actual transfer inputs and proof locations are given above.
