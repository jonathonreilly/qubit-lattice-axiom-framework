# QS306. High moments of the Wilson box likelihood root

31 December 2026 UTC. Working argument given [PR176i (1)](perimeter176i.md), [W10's Green estimates](ward10.md), [WH304 §§2–3](wilson304.md), [TA305 §3](arms305.md), [DB305 §§2–5](dense305.md) and [PP305 §§1,5](pins305.md). No independent or formal verification.

## Statement

For probability laws use
$$
 d_q(P,Q)^q=\int |(dP/d\lambda)^{1/q}-(dQ/d\lambda)^{1/q}|^q\,d\lambda
$$
with any common dominating measure. Thus $d_2$ is the Hellinger distance used in DB305. The same definition works for finite measures. The reverse triangle inequality in the $L^q$ norm on each fiber proves contraction under a common kernel, including when the input laws are singular. For mixtures with common mixing law the $q$th powers are therefore bounded by the mixed $q$th powers.

Use DB305's stationary pure isotropic four-dimensional Wilson SU(2) law, with probability Haar, face cost $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face, both spatial halves, integrated time links and actual Perron divisor. Retain time links for the Gibbs calculations. Put $L=\lfloor\beta^{1/5}\rfloor$, $d=64L$, $s\ge200L$ and $1\le\ell\le\beta^{3/25}$ for sufficiently large $\beta$. Read all internal links of one spatial cube of side $\ell$ at time zero. Fix all links except those internal to the spacetime cube of radius $8L$ about its lower corner as exterior $\mathcal E$. Let $P_{\mathcal E}$ be this reading's conditional law. Use DB305's common reference $Q$ from the chord Gaussian, with its positive-real mapping and fallback, and independent Haar tree links. For any nonnegative row units $g,h$ in stationary second norm use $w=g(X_{-d})h(X_d)$. For every fixed even $q\ge2$,
$$
 \boxed{\quad E[w\,d_q(P_{\mathcal E},Q)^q]\le C_q
      (\ell^{5/2}\beta^{-3/10})^q .\quad}                         \tag{1}
$$
This does not divide by $Ew$, which can be arbitrarily small. One may replace $Q$ by the stationary box law at the price of a constant, by (1) at $w=1$ and the triangle inequality.

The same estimate with $w=1$ holds in the law conditioned on **any** PP305 pin on the opposite row at distance $M$, with $\beta\asymp\log m$, $M/m\to A>0$, $s\ge2M$, at most $m^{1/2-\alpha}$ pinned raw links and fixed $0<\alpha<1/2$. Then the exterior contains the pin. In particular, for the entire box law $P_x$ after this pin,
$$
 \sup_x d_q(P_x,Q)\le C_q\ell^{5/2}\beta^{-3/10}.                \tag{2}
$$
All statements allow constants depending on fixed scaling parameters and moment orders. No growth rate of these constants with $q$ is asserted.

## Force on each displaced face

In either case take moment estimates in the indicated measure of mass at most one. Every coordinate rectangle chord of longer side $u$ used within the chart costs $O_q(\sqrt{u/\beta})$. For $w$ use TA305 §3 with the stated slab margins. For hard pins apply PP305 §1 with the time spacing a sufficiently large multiple of $L$. Its number of samples divided by one plus the pin count still exceeds every fixed power of $\beta$. The last fixed-time argument in PP305 §5 applies to a chart starting $O(L)$ steps before its center. The time error multiplied by $2^q\beta^{q/2}$ tends to zero for each fixed $q$. In particular the moments here hold at the specified time. All Gibbs differentiations are inside the exterior boundary.

Keep the **same** coordinate tree and root for all faces of the DB305 fillings. For each such face $f$ use the translated potentials and remainder of DB305 §3 at radius $L$ and write $D_i(h_f)$ for the exact tree variation. Then
$$
       D_i(h_f)S-W_f^i=O_q(L^{-3/2}+L/\sqrt\beta)
                        =O_q(\beta^{-3/10}).                       \tag{3}
$$
Here we use just the outer-radius argument in WH304 §3. We give the details that matter for a displaced face and for high moments.

In that argument the field $\widehat D_i(h_f)$ uses averaged color transports $M_x$ in place of the tree transports. Start the construction of WH304 (6) with the common tree. Its initial comparison follows by sorting a bounded number of axial runs of lengths $O(L)$ through the actual root. The supports of the potentials lie within $3L$ of that root, and the sum of the averaging widths is less than $2L$ for the fixed large division factor. Path and rectangle margins therefore fit. At every fixed order, $M_x-\operatorname{Ad}_{G_x}=O_q(\sqrt{L/\beta})$, and the transported nearest neighbor difference is $O_q(1/\sqrt\beta)$. As in WH304 §3 the two prefix summations in each plane give $\langle b_f,W\rangle=O_q(L^{-3/2}+L/\sqrt\beta)$, using the $O(L^{-2})$ first norm of the mixed difference, the scaled boundary product of size $O_q(\sqrt L)$ and the product expansion error $O_q(L^3/\sqrt\beta)$. Replacing $W$ by $\widehat W$ there and at $f$ costs $O_q(\sqrt{L/\beta})$. The transported six-face identity and moving the force insertions to face bases cost $O_q(1/\sqrt\beta)$ per local term against the two potentials of first norms $O(L)$. The decomposition of $f$ gives (3) for $\widehat D_i$.

For $V=\widehat D_i(h_f)-D_i(h_f)$ the proof of WH304 (7) is unchanged by translating the **kernel**. Its absolute sum on each axial run remains bounded independently of the starting point by inverse-cube summability. The expected number of traversals of the particular link starting at $x$ by the averaging path to $x$ is bounded independently of $x$. The tree and finest connector cost at most two, and a connector of width $a$ with next finer width $b$ costs at most $4a/(2b+1)^4$ by translating it by the finer offset. Thus $\|\operatorname{div}V\|_\infty\le C L/\sqrt\beta$. With coefficients frozen the two insertions in $V^2 S$ cost $O_{q/2}(L/\beta)$ by the square summability of $h_f$. Differentiating the transport coefficients along the paths costs $O_{q/2}(L^{3/2}(1+\log L)/\beta)$ after summing, using the $O_q(\sqrt{L/\beta})$ transport change and bounded scaled face moments at increased orders. Hence $\|V^2 S\|_{q/2}\le C_q L^2/\beta$. Integration by parts against $(VS)^{q-1}$ gives
$$
 \|VS\|_q^q
 \le(q-1)\|VS\|_q^{q-2}\|V^2 S\|_{q/2}
      +\|VS\|_q^{q-1}\|\operatorname{div}V\|_\infty .
$$
This proves (3) for the exact tree. Neither derivatives of the end weights nor higher derivatives of the conditional density enter.

## Corrected score

Let $k=2\ell^3+3\ell^2$ be the number of chords, $J$ their loop matrix, $C=J\Delta^{-1}J^t$ and $\Sigma=C\otimes I_3$. Use the fields $L_{ai}$ of DB305 §4 with the new radius. Write $B_{ai}=L_{ai}S-\operatorname{div}L_{ai}-Z_a^i$. We claim
$$
          \big\|\,|\Sigma^{-1/2}B|\,\big\|_q
                     \le C_q \ell^{5/2}\beta^{-3/10}.               \tag{4}
$$
Before correction, DB305 (3) and (3) here give cost $O_q(\ell\beta^{-3/10}+\ell^2/\sqrt\beta)$ per scalar entry. Use $\|\Sigma^{-1/2}\|\le4$, Minkowski on the sum of squares and $\ell\le\beta^{3/25}$.

For completeness the correction itself costs only $O_q(\ell^{5/2}/\sqrt\beta)$ in (4). Fix a corrected chord $b:x\to y$. The coefficient vectors $\alpha,\gamma$ in DB305 (6), indexed by $a$, are $J\Delta^{-1}u$ for the signed edge paths $u=G_x+b,G_y$, respectively. All these paths lie in the uncut cores. Gram projection gives
$$
       |C^{-1/2}J\Delta^{-1}u|^2\le\langle u,\Delta^{-1}u\rangle
                                      \le C_0\ell.
$$
The last bound sums the inverse-square Green bound along a bounded number of axial runs for each edge of $u$. The coefficient $C_{\cdot b}$ is $\alpha-\gamma$. The smooth cutoff correction of DB305 is linear in $\alpha,\gamma$, with bounded first derivatives of its coefficient functions on the unit sphere and zero values at the identity. Thus after whitening its generator before division by $\sqrt\beta$ costs $O_q(\sqrt\ell\,\sqrt{\ell/\beta})$, and its divergence costs $O_q(\sqrt{\ell/\beta})$. Multiplying the generator by the ordinary scaled link force of bounded moments gives
$$
       T_b=\Sigma^{-1/2}\big((V_b^{ai} S-\operatorname{div}V_b^{ai})_{ai}\big),
                    \qquad \|\,|T_b|\,\|_q\le C_q\ell/\sqrt\beta .
$$
Here $V_b^{ai}$ is the correction of $D_{ai}$ on $b$. All bounds precede the common chart cutoff.

Color the chords with at most thirteen colors, separating any two sharing a face. Only four spatial faces at a link can meet another such chord, with at most three others in each. Within one color, condition on every other link. The remaining Gibbs factors are independent, each $T_b$ depends only on its own remaining link since the tree contains no chord, and each has conditional mean zero by one-link integration by parts. The end weight is fixed. Expand $|\sum_b T_b|^q$ as $q/2$ inner products. A singleton index integrates to zero and at most $C_q k^{q/2}$ tuples remain. Bound each by Hölder with the preceding unconditional moments, then sum the thirteen norms. This proves the stated correction cost and (4).

## From (4) to the full reading

With $\chi$ the DB305 chart cutoff, use $\chi^q$ as density multiplier and write $\rho\,dz$ for its conditional image in chord coordinates $Z$ given $\mathcal E$. Let $\phi$ be the centered Gaussian density with covariance $\Sigma$. Integration by parts as in DB305 (8) gives on each fiber of positive density
$$
   \Sigma\nabla\log(\rho/\phi)
      = E_{\chi^q}\!\left[-B+q(L_{ai}\chi)_{ai}/\chi
                               \,\middle|\,Z,\mathcal E\right].
$$
The expectation uses the cut posterior. For $u_\xi=(\rho/\phi+\xi)^{1/q}$, $\xi>0$, conditional Jensen and differentiation give
$$
 \int|\Sigma^{1/2}\nabla u_\xi|^q\phi
    \le 2^{q-1}E\!\left[
      q^{-q}\chi^q|\Sigma^{-1/2}B|^q+
       |\Sigma^{-1/2}(L_{ai}\chi)_{ai}|^q
          \,\middle|\,\mathcal E\right].
$$
Indeed the added constant only enlarges the denominator, and at zeros the smooth nonnegative density has zero gradient. The cutoff derivative is bounded by a polynomial in $\beta$ and supported on departure of some chord from the cutoff core, whose weighted probability is $O_N(k(\ell/\beta)^N)$ at every fixed $N$ by the chord moments. This absorbs the derivative and the omitted mass at every required fixed order. Taking the indicated outer expectation bounds the right side by (4) raised to power $q$, times a constant.

Use Gilles Pisier's Gaussian inequality with the rotation proof attributed to Bernard Maurey in Sergey G. Bobkov and Bruno Volzone, [Theorem 1.1, (1.1)–(1.2) and proof, pp. 2–3](https://arxiv.org/pdf/2311.03506#page=2). For independent standard Gaussians $X,Y$, rotate from $X$ to $Y$ along $X\cos t+Y\sin t$. At each time the velocity is an independent standard Gaussian. Integrate the derivative of $u_\xi$ after applying $\Sigma^{1/2}$ to the path. Jensen for the second endpoint and Minkowski give
$$
 \|u_\xi-E_\phi u_\xi\|_{L^q(\phi)}
 \le (\pi/2)\|N(0,1)\|_q\,
             \|\,|\Sigma^{1/2}\nabla u_\xi|\,\|_{L^q(\phi)}.
$$
Pass to $\xi=0$ in $L^q$, since the pointwise difference is at most $\xi^{1/q}$. By reverse triangle, $\|u_0-1\|_q$ is at most twice its centered norm plus $(1-\int\rho)^{1/q}$. Restore the common Haar tree, independent of the rooted chords given the exterior by the interior gauge changes. Map back as in DB305 and remove the cutoff at $q$th-power cost at most the omitted mass by domination of the cut law. The triangle inequality proves (1) and (2).
