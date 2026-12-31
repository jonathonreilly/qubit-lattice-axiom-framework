# PC317. A positive collar map at logarithmic degree

31 December 2026 UTC. Working upgrade of [LC317 §§1–4](critic317.md), with [exact controls](positive317.py). Use precisely that Wilson SU(2) DLR setting and its one-link minorant. The signed map there is unnecessary. We obtain **one positive linear map** for all the raw norms. No phase selection, empirical premise or independent verification.

## 1. The local correction

Keep the nested cubes, conditional expectation $H$, exact operation $P$ and polynomial subkernel $S$ of LC317 (2). In particular $P$ preserves the underlying Gibbs law, $0\le S\le P$ in kernel order, $HP=PH=H$, and $H(1-S1)\le p=e^{-c_0\beta}$. These assertions hold conditionally with all links outside the largest local cube and its margin held. Set
$$
 L=(1-p)S,\qquad e=(1-p)(1-S1),\qquad R=(1-p)(P-S).
$$
Then $R1=e$, $L+R=(1-p)P$, $H e\le p$. Write $M_e$ for multiplication by $e$. Suppose $WH=HW=W$ and $W$ is positive with $W1,W^*1\le1$. Define
$$
 \boxed{\quad A=L+ M_e W+W R+W(pI-M_e)W .\quad}                    \tag{1}
$$
Equivalently, take LC317 (3) with $\delta=p$ and add $p(W^2-W)$. The previous signed contraction argument at $\delta=16\sqrt p$ is not invoked at this new parameter.

**Positivity and contraction.** Although $e$ can exceed $p$ pointwise, the last term is positive. Insert $H$ on both sides of the multiplier and use $H(pI-M_e)H=(p-He)H$. For its action on one, $W1$ is in the range of $H$, so $W(pI-M_e)W1\le W(p-e)$. The same argument works for the adjoint. Thus
$$
 \begin{aligned}
 A1 &\le L1+e+W e+W(p-e)=1-p+pW1\le1,\\
 A^*1&\le L^*1+W^*e+R^*1+W^*(p-e)=1-p+pW^*1\le1.
 \end{aligned}                                                       \tag{2}
$$
This gives contraction on every raw $L^t$, $1\le t\le\infty$, by Jensen with unused mass at zero and the column inequality.

**Error at a fixed exterior.** With $h=1-W1$ the exact row deficit is
$$
            1-A1=(p+e)h+W(pI-M_e)h .
$$
Since $h=Hh\ge0$, its integrated cost satisfies
$$
        \int(1-A1)\le 3p\int(1-W1).                                  \tag{3}
$$
Indeed $\int eh=\int (He)h\le p\int h$ and $W(pI-M_e)h\le pWh$. Start with $W=0$ at the last of $k$ levels, and put the entire larger operator in place of $W$ at each preceding level. The support and nesting proof of LC317 §4 applies term by term. In particular the larger operator integrates the whole region on which the smaller one can create a new nonpolynomial dependence. The extra term $W^2$ is just two such compositions. Use the polynomial expression (1) for degree bookkeeping, and the compressed multiplier only for positivity.

## 2. A bound simultaneously for all exterior configurations

Fix $a,M,C_0>0$, $\beta\ge a\log m$ and $2\le r\le C_0m$. Start with the exact filling of $B_r$ off its tangential surface. Compose the above operations for every surface link as in LC317 §4. Denote the resulting positive contraction by $V$. It takes any gauge-invariant reading of $B_r$ to a gauge-invariant polynomial on a collar of fixed lattice width, of degree at most $C_{a,M,C_0}\beta$ **per link**, at sufficiently large $m$. Take a cube enlarged enough to contain the collar, the nested cubes and their margins. For every fixed outside configuration $\eta$ use the normalized Gibbs filling $\nu_\eta$ inside that enlarged cube.

For a product of positive operators with both row and column sums at most one relative to $\nu_\eta$, the deficit of the integrated constant is subadditive. Indeed $1-AB1=(1-A1)+A(1-B1)$. Thus applying (3) on the same enlarged cube gives
$$
 \nu_\eta-\nu_\eta V=d_\eta\,\nu_\eta,\qquad
 0\le d_\eta\le 1,\qquad
 \int d_\eta\,d\nu_\eta\le C m^3(3p)^k\le m^{-2M}.                    \tag{4}
$$
Here $d_\eta=1-V^*1$ in that fiber, and choose $k$ fixed with $a c_0 k>2M+4$ using LC317's $p=e^{-c_0\beta}$. The fiber statement uses explicit finite Gibbs formulas. It is an averaged loss in the interior. At a given interior point the loss may be one, as seen by taking $W=0$ and $S$ killing a rare atom. Reject a pointwise relative-error interpretation.

Consequently for $1\le t\le\infty$ and conjugate exponent $t'$,
$$
 |\nu_\eta(Vf-f)|\le m^{-2M/t'}\|f\|_{L^t(\nu_\eta)},\qquad
 |\langle g,Vf-f\rangle_\mu|
 \le m^{-2M/t'}\|f\|_{L^t(\mu)}\|g\|_{L^{t'}(\mu)}                    \tag{5}
$$
for every DLR law $\mu$ and exterior $g$, by Hölder inside and outside. This includes the stationary invariant readings of LC317. The estimate at $t=1$ alone gives no small factor.

## 3. Completing to a Markov kernel and retaining separated products

For **one specified** law $\mu$ there is a useful completion. Put $c=1-V^*1$, $d=1-V1$, $u=\mu c=\mu d$. Both deficits lie in $[0,1]$ and each has conditional mean at most $m^{-2M}$ given the far exterior. If $u=0$ keep $V$ modulo null sets. Otherwise define
$$
                V_0 f=V f+d\,\frac{\mu(cf)}{u}.                     \tag{6}
$$
This positive operator preserves constants and $\mu$ exactly, hence contracts every raw norm. Its output remains polynomial on the same collar since $d$ is obtained from the constant reading. The coefficient can be written $(\mu f-\mu V f)/u$. The second estimate in (5) holds with factor two. Indeed Hölder with weights $d,c$ gives
$$
 |\mu(\bar g d)\mu(cf)/u|
 \le\big(\mu(d |g|^{t'})\big)^{1/t'}\big(\mu(c|f|^t)\big)^{1/t},
$$
with endpoint conventions, and one uses the conditional mean of $d$. Thus arbitrarily small $u$ causes no amplification in the exterior pairing. The completion uses the law and need not act locally on general exterior factors.

For either the common map or the completed one, take readings $f_i$ bounded by one in $N$ separate boxes whose enlarged regions have disjoint link sets and leave each other exterior. In every fixed filling of box $i$ the error for its single reading is at most $2m^{-2M}$, including the added term of (6) since $|\mu(c f_i)|\le u$. Telescoping therefore gives
$$
 \left|\mu\left(G\left[\prod_i V_i f_i-\prod_i f_i\right]\right)\right|
             \le 2N m^{-2M}\,\mu|G|
$$
for any integrable $G$ exterior to all boxes. No independent sampling of these boxes is assumed. This is joint agreement on separated products. Overlap, and replacing several factors of a word on the same links, require separate control.

**Decision.** On LC317 §5's ordered matching hypotheses the comparison now retains bounded readings and their separated products without growing their sup norms, and the exact means for a fixed law with (6). It removes the need for quadratic degree in [PS237](polynomial237.md) for these purposes at logarithmic running. For adjacent or overlapping marks use the whole reading. Test the actual centered Gram operator on the full moving span in the raw norm. A bounded degree on each of order $m^3$ links still allows a very large space and arbitrary linear combinations. Neither a uniform loss after long waits, vacuum simplicity nor a nontrivial total interacting match is obtained. The gapped, slow and invariant controls of LC317 §5 remain distinct under this test.
