# MP311. A finite rational test for the pins and their contraction metric

31 December 2026 UTC. Working argument, same family. [Exact controls](metric311.py). Compare [IP292 §§1,6](pins292.md), [KS292 §§3–4](slabs292.md), [FT291 §§1–2](finite291.md) and [IC310 §§1–3](integer310.md). No empirical premise or independent verification.

## 1. Statement

Use the ordinary four-dimensional isotropic Wilson SU(2) transfer of KS292 §1, on the periodic spatial cube of side $s\ge4$. Write $n=3s^3$, $x=\beta n$, $\beta\ge1$. Use probability Haar, cost $\beta(1-\operatorname{Tr} U_p/2)$ per positive face, both spatial halves and integrated time links. Let $R=T/\|T\|$, $\Omega$ its positive unit top and $Z_j=\operatorname{Tr} R^j$. Along any sequence with $x\to\infty$ assume
$$
 B\ge2\ \text{even},\qquad \log Z_B\le h\le n,\qquad h/B\to\infty .
$$
Take fixed $0<\epsilon\le1$ and put
$$
 c=\epsilon/32,\quad r=\lceil e^{(1+\epsilon)h}\rceil,\quad
 b=\lceil80xB/(ch)\rceil,\quad a=B/2+b,\quad
 \tau=2^{-\lceil256x\rceil}.
$$
All claims below are for sufficiently late members. The integer size parameters and a dyadic coupling in §2 are inputs. There exists a passing tuple of $r$ dyadic pins for the **rational test** in §3. For every passing tuple use two polynomial slab matrices $K_j=[F^j(y_i,y_l)]_{i,l=1}^r$ and the pencil
$$
       D=K_{2a+1},\qquad S=K_{2a}+\tau\operatorname{tr}(K_{2a})I .
                                                                    \tag{1}
$$
Both matrices can be made integral by a common multiplier. Each entry then has polynomial bit length in $x$ at fixed $\epsilon$. The metric $S$ is positive definite with condition number at most $1+\tau^{-1}$, even for repeated pins. Divide the generalized eigenvalues of $(D,S)$ by their own largest, writing $\theta_i$ in decreasing order with $\theta_0=1$, padded with zeros. Write $\rho_i$ for the levels of $R$. For every integer $k\ge1$ one has
$$
 \sup_{i\ge1}\left|\frac{1-\theta_i^k}{1-\rho_i^k}-1\right|,
 \quad
 \sup_{0\ne u\perp\Omega}
 \left|\frac{\|u\|^2-\|\widehat R^k u\|^2}
             {\|u\|^2-\|R^k u\|^2}-1\right|
            \ \le e^{-ch/(8B)} ,                                    \tag{2}
$$
where $\widehat R$ is the realization of (1) in the true row space in §4. For $k\ge\lceil(1+16/c)B\rceil$ one also has
$$
                  |\textstyle\sum_i\theta_i^k-Z_k|\le e^{-h}.        \tag{3}
$$
The second comparison in (2) uses a **common** input, including $R^w v/\|R^w v\|$ for every $v\perp\Omega$ and wait $w\ge0$ with nonzero denominator. Computing such a vector read requires overlaps. Formula (1) alone suffices for levels and heats. No lower bound is assumed on a nonzero singular value of the pin list. No sampler, fast enumeration or efficient Haar integration is claimed.

## 2. Polynomial kernel and dyadic pins

Put $L=\lceil1024x\rceil$, $\beta'=\lceil2^L\beta\rceil/2^L$, $x'=\beta'n$, and $P(z)=\sum_{j=0}^L z^j/j!$. For a row $u$ let $A(u)=\tfrac{\beta'}2\sum_{p\ {\rm spatial}}\operatorname{Tr}(u_p)/2$. Use
$$
 F(u,v)=P(A(u)+x'/2)P(A(v)+x'/2)
                 \int P\big(x'+\beta'\sum_e u_e\cdot(gv)_e\big)\,dg.
$$
The integral is over vertex quaternions. This is [FT291 (1)](finite291.md) without the common exponential factors. On actual rows it is positive semidefinite by tensor powers of the shifted dot-product Gram kernel and commuting gauge projection. Put $W=F/\|F\|$ for the proof only. Since $e^{-4x}\le T\le1$, $\|T\|\ge e^{-4x}$ and $R(u,v)\le e^{4x}$. The Perron equation bounds the ratio of any two ground-state values by $e^{4x}$, hence $\Omega(u)\ge e^{-4x}$ and $R^B(u,u)\ge\Omega(u)^2$.

A discarded exponential tail has relative size at most $\exp(2x'(e-1)-L)$ by the Poisson moment at one. The cost change from $\beta$ to $\beta'$ is at most $4n2^{-L}$ in log. Thus $e^{-4x'}F/T$ differs from one pointwise by at most $e^{-600x}$. The same multiplicative bounds hold for the tops by the positive trials and domination. Consequently
$$
 \|W-R\|\le e^{-500x},\qquad
 |\log(\operatorname{Tr} W^B/Z_B)|\le e^{-490x},
$$
using the cyclic product for the second estimate.

Search dyadic coordinates of denominator $2^L$ in $[-1,1]$ with $||y_e|^2-1|\le 8\cdot 2^{-L}$ on each link. Use quaternion conjugation for the polynomial extension of inversions. Such a pin is within $O(2^{-L})$ per link of a true row $u$ by radial projection. Conversely nearest-coordinate rounding of any row gives an allowed pin. These exterior evaluations change no integrated Haar law. For each fixed gauge, moving one end by this amount changes each shifted exponent by $O(x2^{-L})$ by telescoping products of at most four quaternions. On the intervening range both $P$ and its derivative are bounded in absolute value by $e^{2x'+1}$. After top division this gives $\|W(\cdot,y)-R(\cdot,u)\|\le e^{-450x}$. For every integer $1\le j\le 2a+1=O_\epsilon(x)$ telescope the other $j-1$ powers, using $\|R(\cdot,u)\|\le e^{4x}$. Thus
$$
 \|W^j(\cdot,y)-R^j(\cdot,u)\|\le e^{-100x},\qquad
             W^B(y,y)\ge e^{-9x}.                                   \tag{4}
$$
The second follows by squaring the column at $B/2$. The same column bounds hold for an actual pin without rounding.

All required moments are rational by [PC310 (5)](count310.md). In $F^j$ total polynomial degree is at most $12Lj$ from two spatial factors and one temporal factor per step. A common denominator for the coefficients divides $2^{3(L+1)Lj}(L!)^{3j}$. The pins add a factor dividing $2^{12 L^2j}$ and Haar moments a factor dividing $2^{6Lj}(12Lj)!$ as in IC310 §1. Use the product of these bounds for $j=2a,2a+1$ and the denominator of $\tau$ for (1). Before scaling the absolute entries are at most $r e^{O(xa)}$ by the exponential bounds. This proves the bit claim.

## 3. Finite selection with no Perron input

Set $p=\lceil32/\epsilon\rceil$, $q_i=F^{B/2}(\cdot,y_i)/\sqrt{F^B(y_i,y_i)}$, $V=[q_i]$ and
$$
 E=\frac{\operatorname{Tr}F^B}{r}VV^*-F^B .
$$
Take any tuple satisfying
$$
 \boxed{\quad \operatorname{Tr} E^{2p}
 \le 2^{-2p\lceil\epsilon h/8\rceil}\operatorname{Tr}F^{2pB} .\quad}   \tag{5}
$$
This is an exact rational test by expanding into words. Each appearance of a projector uses the full rational diagonal in its denominator. All complete traces and pin-to-pin arcs have lengths at most $2pB$. The signs in the expansion require exact cancellation. It is permissible to enumerate the finite grid.

To see existence, first take independent true rows from the diagonal of $W^B$ divided by $z=\operatorname{Tr} W^B\le2e^h$. The rank-one projectors then have mean $W^B/z$. The symmetrization estimate in [IP292 §1](pins292.md) applies verbatim to these unit columns. For $\alpha=16\sqrt{\log(2r)/r}$ it bounds the expected distance of the empirical average from its mean in operator norm by $\alpha/\sqrt z+\alpha^2$. Multiply by $z$. The result is at most $e^{-\epsilon h/2+o(h)}$, so some tuple has error at most $e^{-\epsilon h/3}$. Rounding changes a unit column by at most $e^{-90x}$ by (4) applied on both sides of the rounding and the lower on its norm. Thus for this rounded tuple,
$$
 \|E\|/\|F\|^B\le e^{-\epsilon h/4},\qquad
 \|E\|_1/\|F\|^B\le 2z ,
$$
where the second bound is the trace norm triangle inequality. The ratio of traces in (5) is therefore at most $4e^h\exp(-(2p-1)\epsilon h/4)$, which passes (5). Conversely any passing tuple satisfies
$$
 \left\|\frac zr VV^*-W^B\right\|
 \le 2^{-\lceil\epsilon h/8\rceil}(2e^h)^{1/(2p)}
 \le \tfrac12 e^{-ch}.
$$
Here $\operatorname{Tr} W^{2pB}\le z$. By (4) and the operator comparison in §2 the corresponding distance to $R^B$ is at most $e^{-ch}$.

## 4. Cost of representing a whole band

Let $G,H$ denote the spectral projections of $R^B$ on $[e^{-ch/2},1]$ and $[e^{-ch/4},1]$ respectively. As $r\ge z$, §3 gives
$$
                  GVV^*G\ge \tfrac12 e^{-ch/2}G.
$$
For each unit $f=Hf$ solve $GVd=R^{-b}f$ by the minimum-norm solution on $G$. Then
$$
 \|d\|\le\sqrt2\,e^{ch/4+chb/(4B)}\le e^{21x},\qquad
 \|R^bVd-f\|\le e^{-chb/(2B)}\sqrt r\|d\|\le e^{-17x}.
$$
The second bound acts on $I-G$ only. Put $U=[W^a(\cdot,y_i)]$. Since $V$ uses normalized columns of $W^{B/2}$, replace $R^b$ by $W^b$ at additional cost at most $b e^{-500x}\sqrt r\|d\|$ and absorb the diagonal scalings into the coefficients. By (4) there is $d'$ with
$$
                  \|d'\|\le e^{26x},\qquad \|Ud'-f\|\le2e^{-17x}.
$$
This controls the necessary coefficients even when other combinations of the columns are ill-conditioned.

Define $K=U^*U$, $\lambda=\tau\operatorname{tr} K$, $J=U(K+\lambda I)^{-1}U^*$. The trace is positive by (4) and $\|R^a(\cdot,u)\|\ge\Omega(u)$, and at most $r e^{10x}\le e^{13x}$. We have $0\le J\le I$ and
$$
 \langle f,(I-J)f\rangle
 =\min_v(\|f-Uv\|^2+\lambda\|v\|^2)\le e^{-32x},
 \qquad \|(I-\sqrt J)H\|\le e^{-16x},                               \tag{6}
$$
by completing the square and $(1-\sqrt y)^2\le1-y$ on $[0,1]$. Define $C=\sqrt J W\sqrt J$ and $\widehat R=C/\|C\|$. The nonzero eigenvalues of $C$ equal those of the metric-normalized pencil of $U^*WU$ against $K+\lambda I$ by exchanging the two factors with $W^{1/2}U(K+\lambda I)^{-1/2}$. Restoring the powers of $\|F\|$ only multiplies the generalized eigenvalues by a common scalar, proving (1)'s interpretation. The condition bound follows from $\|K\|\le\operatorname{tr}K$.

## 5. Long waits, all levels and the trace

Write $\eta=e^{-ch/(4B)}$, $\zeta=e^{-15x}$, $g=e^{-x}$. By [FT291 §2](finite291.md) $1-\rho_1\ge g$. Expanding the two factors of $\sqrt J$ around $R$, using (6) and $\|R(I-H)\|\le\eta$, gives
$$
 \|(C-R)H\|\le\zeta,\qquad \|C-R\|\le3\eta,\qquad 1-\zeta\le\|C\|\le1.
$$
Normalization changes $C$ by at most $\zeta$. Telescope the $2k$ powers with the true powers first, as in KS292 §3. On $H\cap\Omega^\perp$ the error is at most $2\zeta/g$ by geometric summation. On $I-H$ it is at most $4\eta/(1-\eta)$. Bound both cross terms in the quadratic form by the first estimate using self-adjointness. The true squared loss is at least each of $g\|u\|^2$ and $(1-\eta^2)\|(I-H)u\|^2$. Thus the relative error is at most $6\zeta/g^2+4\eta/[(1-\eta)(1-\eta^2)]\le\sqrt\eta$.

The ordered levels of $C$ are at most $\rho_i+e^{-500x}$ by $W^{1/2}J W^{1/2}\le W$ and min-max. For $\rho_i\ge\eta$ they are at least $\rho_i-\zeta$ by testing the true prefix. Hence $|\theta_i-\rho_i|\le3\zeta$ on that band. Excluding the top, the powered difference is at most $6\zeta/g$ by the geometric sum, and the relative loss error is at most $6\zeta/g^2$. Below the band $\theta_i\le2\eta$ and relative loss error is at most $3\eta/(1-\eta)$. This proves (2).

There are at most $e^{h+ch/4}$ levels in the band. Outside it the two trace tails are bounded by $e^h\eta^{k-B}$ and $r(2\eta)^k$ for $k\ge B$. At the first integer in (3) these are at most $e^{-3h}$ and $e^{-(2+o(1))h}$ respectively since $B=o(h)$. They decrease thereafter. Adding the in-band errors proves (3).

## 6. Discrimination and decision

At even $s\ge2t$, $t/m\to A_0>0$, take even $B\sim m^{4/5}$ and $h=nm^{-0.17}$ on [SH170i §4](heat170i.md) and [UV235 §1](outside235.md). As in IP292 §6 the slab widths are $O_\epsilon(m^{0.97}\log m)=o(m)$. The log total bit count of the **stored pencil** is $o(n)$. The arithmetic needed to obtain it can be much larger. For even $t$ on $s=2t$ put $A=\operatorname{adj}(S)D$ after common integer scaling. Its entries can be signed. Since $S$ is positive definite, a strict lower with slack above $41/50$ for $\operatorname{tr}(A^{2t})/(\operatorname{tr}A^t)^2$ transfers by (3) to [OR263 (1)](orbit263.md). The large common factor cancels. No bound is put on the bit size of the adjugate by the per-entry assertion for (1).

Dropping the metric is unsafe even on two states. For $R=\Pi+\rho(I-\Pi)$ with fair averaging $\Pi$, use both coordinate columns twice. If $U$ consists of those columns, $K$ has two zero levels but $J$ is a scalar multiple of the identity. Normalization recovers $R$ exactly. For the runner's filtered columns $U=[R^3 e_i]$ with each index repeated twice, the actual ratio is $\rho^7(2+\lambda)/(2\rho^6+\lambda)$. Its difference from $\rho$ divided by $1-\rho$ is at most $12\tau/\rho^5$ by $\lambda\le4\tau$ and $1-\rho^6\le6(1-\rho)$. Omitting the metric gives $\rho^7$. Keeping only one kind of column makes the normalized heat one for every $\rho$, and fails (5) for near-unit $\rho^B$. At $t/m\to A_0>0$ the true purity tends to $1/2$ for $\rho=e^{-1/m^2}$ and exceeds $41/50$ eventually for $\rho=e^{-\mu/m}$ with sufficiently large fixed $\mu A_0$. The nonzero massless Bose grid violates [GA30.5](activation30.md#limits-and-discrimination) at physical period $C\log(s/m)$ by log heat of order at least $((s/m)/\log(s/m))^3$. A single collapsing sign adds at most $\log 2$ there. No Wilson estimates are assumed on these controls.

For comparison, Ethan N. Epperly, Lin Lin and Yuji Nakatsukasa, [Theorem 4.2 and proof, pp. 20–21](https://arxiv.org/pdf/2110.07492#page=20), bound the least generalized eigenvalue change from hard thresholding a positive metric. They project an $S$-normalized coefficient vector $c_0$ and need $2\sqrt{\epsilon}\|c_0\|<1$ in their notation. Here (6) uses an added diagonal and a uniform coefficient bound over a spectral subspace. No perturbation theorem is imported. A main code and open PR search for Wilson Gram regularization pin Nystrom returned no hits.

**Decision.** Test the weighted trace with (5) retained, or a physical loss estimate on the same true inputs in (2). A certificate of accurate representation alone admits a slow sign. The Wilson margin, total interacting match, simple unselected limiting vacuum and positive physical lower edge are open.
