# PR49. A physical-scale reserve in the exact zero sector

17 December 2026 UTC. Lead49 with critic49 and projectcritic49, OpenAI GPT-6.3 Astra max. Working argument. The point is to detect a second invariant at the **non-strict** heat threshold while tolerating an inverse-power error. The upper on that heat remains open.

## 1. Statement

Take the ordinary four-dimensional isotropic pure Wilson SU(2) model of [ZM49](zero49.md), half trace and probability Haar, stationary time first at each even spatial side $n$, actual Perron normalization, $m=1/a\to\infty$ dyadic, $n/m^2\to\infty$, $L=n/m$. Work on [MC35 §4](matching35.md)'s positive trajectory, with the same coupling, packets, averages, filters, bridge and $q_m\ge q>0$. No limit field, vacuum uniqueness, heat upper or empirical premise enters the reserve estimate. Put $P$ for the average over **all** spatial translations, $\Pi_0$ for flat neutrality, and
$$
               B_j=\operatorname{Tr} P\Pi_0 R^j .
$$
Write the eigenvalues on this sector as $1,z_2,z_3,\ldots$ in descending order for $R^j$, with multiplicity. Keep even $j$, $T=j/m\sim C_*\log L$, $0<C_*<\infty$.

Use $E_c=-\log(\xi^{(2)})$ on [HF46 §3](filter46.md)'s norm and first-root inputs. Without those improvements one can always use $E_c=\log(1/q)/4$. Put $\alpha=C_* E_c$. There exists $\kappa>0$ depending only on these fixed inputs such that for every fixed even $r\ge2$, eventually
$$
 \boxed{\quad S=B_j-1-z_2\ \ge\ L^{3(r-1)-r\alpha+r\kappa}.\quad}   \tag{1}
$$
The same inequality holds for $D_P=B_j-B_{2j}$ if $B_j=O(1)$. In particular bounded projected heat requires $\alpha>3$ by testing each fixed even $r$ separately. When $\alpha>3$, put $A_*=2\alpha-3$. **Either** of
$$
 B_j\le2+O(L^{-A_*})\qquad\text{or}\qquad
              p_P=B_{2j}/B_j^2\ge1/2-O(L^{-A_*})                 \tag{2}
$$
suffices for [ZM49 (5)](zero49.md) at infinity. In fact the first implies $\delta=1-z_2\gtrsim S$ and the second $\delta\gtrsim\sqrt S$, even if the second state has arbitrarily small overlap with the chosen mark. For the first use $B_j=2-\delta+S$ and (1) with $r=2$. For the second use $p_P\le1/B_j$ first, then the [JC46 §2](lastcritic46.md) spectral calculation on the projected space,
$$
 2B_j^2(1/2-p_P)
  =-\delta^2+(4-2\delta)S+S^2-2\sum_{i\ge3} z_i^2
  \ge-\delta^2+2S+S^2
$$
by $z_i\le z_2$. The error in each test is $o(S)$. Thus in either case $-\log\delta=O(\log L)$. At $\alpha\le3$ neither test is possible. This gives a physical inverse-power tolerance to compare with the calibration-free [MA49 (5)](multiaffine49.md).

On ZM49's matched strongly continuous completion of bounded local predictions, (2) would give a simple vacuum and
$$
 \|e^{-(w+\tau)\mathcal H}v\|\le e^{-3\tau/C_*}\|e^{-w\mathcal H}v\|,
          \qquad w\ge0,\quad\tau>0,\quad v\perp1 .
$$
The positive MC35 norm must survive in this same matching. There is no inference to arbitrary new sectors after a choice of completion.

## 2. One spatial projection after the product

Use the spatially averaged packet of MC35 with all three second differences $\Delta=\prod_{i=1}^3[(1-U_i^m)^2/4]$, without temporal averaging, shifted back by $2m$. Denote the resulting future mark by $G$, $g=V(G)$. It has modulus at most one and spatial spans at most $w=Cm$ for fixed $C$. Its deterministic spatial translation modulus is $C'|z|_1/m$ by the boundary fraction in the shift average. It is flat neutral since the undifferenced readings have contractible support. With $J=\lfloor\varepsilon m\rfloor$ as in the averaging, MC35 gives
$$
 q\le\langle g,\phi_m(R^m)g\rangle,\quad
 \phi_m(x)=x^4(1-x)^2\left((J+1)^{-1}\sum_{i=0}^J x^{i/m}\right)^2 .
$$
This follows by moving the two $2m$ delays, time averages and time differences to the initial predictions. Thus for some fixed $u>e^{-E_c}$ there is $a_u>0$ such that eventually
$$
           \|{\bf1}_{R^m\ge u}g\|^2\ge a_u .
$$
Indeed it suffices that a bound $M'$ on $\|g\|^2$ satisfy $M'\sup_{[0,u]}\phi_m<q$ with fixed slack since $\phi_m\le1$. For the elementary version use $M'=1$ and $\phi_m(x)\le x^4(1-x)^2$, whose maximum on $[0,q^{1/4}]$ is strictly below $q$, then continuity. For the sharper one take $M'=A_{\rm sph}^2(0.67925)^2(0.803)$, strictly above HF46 §3's limsup bound and strictly below its $M_2$, with $A_{\rm sph}$ its spherical constant. Up to the first root $\xi^{(2)}$ the limiting multiplier is at most $q/M_2$ by [JC46 §1](lastcritic46.md). The strict margin permits a slightly larger $u<1$. Uniform convergence on this interval follows by Riemann sums away from zero and the $x^4$ bound near zero.

Take the average $g'$ of $U_zg$ over the integer cube $[0,c m]^3$, $c=c(u)>0$ sufficiently small. The same squared weight is at least $a_u/4$ there by the modulus bound. Let $\nu$ be the law of the difference of two independent uniform points of the cube. Then $\nu(z)\le C_u/m^3$ and, at any positive integer $t$,
$$
   \sum_z\nu(z)\langle g,U_z R^t g\rangle
                  =\langle g',R^t g'\rangle\ge (a_u/4) u^{t/m}.
$$

Now draw $r$ positions $X=(x_1,\ldots,x_r)$ independently uniformly on the entire spatial torus. Set
$$
 v_X=V\Big(\prod_i U_{x_i}G\Big),\qquad A=E_X|v_X\rangle\langle v_X|.
$$
Each tensor factor is a mark on **one common Wilson field**. All expectations of operator-valued functions of $X$ are finite sums. For each shift $z$ the stationary reflected pairing gives
$$
 \operatorname{Tr}(A U_z R^t)=
 E_{\rm field}\left[n^{-3}\sum_x (\theta U_xG)(U_{x+z}U_0^t G)\right]^r
 \ \ge\ \langle g,U_z R^t g\rangle^r\ge0,                          \tag{3}
$$
where the expectation applies to the whole power, $U_0$ shifts time and $\theta$ is time reflection. The inequality is real Jensen for even $r$. By positivity at **every** shift, $n^{-3}\ge c_u L^{-3}\nu(z)$ and Jensen a second time,
$$
    \operatorname{Tr}(P A R^t)\ge c_{r,u} L^{-3} u^{rt/m}.          \tag{4}
$$
This is one projection on total momentum. Averaging each mark before multiplication gives zero because of $\Delta$. A single retained identity shift instead of the neighborhood above would pay $n^{-3}$.

## 3. The same volume price at zero delay

Here are details adapting [GA30.3–4](activation30.md) to uniform positions. For a list of $2r$ translates of $G$, any subset reflected in time, let $H$ be its expected product. In axis $i$ let $d_{i,l}$ be the lattice distance around that circle of label $l$ to the nearest other label, zero for coincident positions. For fixed $r$,
$$
       |H|\le C_r \prod_{l=1}^{2r}(1+d_{i,l}/m)^{-2}                \tag{5}
$$
in each of the three axes. No regular grid is needed. In that axis choose a scale $a_0$ between $w$ and $C_r w$ with no cyclic successive gap in $[a_0,100r a_0)$. One of $2r+1$ disjoint geometric intervals works. Join labels across smaller gaps. Each group fits in an integer slab of width at most $3r a_0$ after rounding and all separating gaps are at least $100r a_0$. Labels in larger groups cost a bounded factor depending only on $r,w/m$. Retain their marks as one insertion.

At a singleton vary the undifferenced position along this axis in the two adjacent unmarked powers, keeping all the other differences. One common integer slab width $W\le4r a_0$ and radius $d_{i,l}/8$ at each singleton leave enough gap for the dyadic padding of GA30.3. Indeed each gap loses at most a quarter of the separating distance to shifts and at most the common width to the slab. For the largest dyadic $p\le n/W$ reserve $n/p-W<W$ following each slab. Schatten Hölder with the remaining gap powers bounds the normalized torus pairing by one on the polydisc. The real shifts telescope and imaginary powers are contractions. A sole group needs only the trivial bound. Restoring each second difference by Cauchy and integrating the derivative on the two intervals of length $m$ costs $C m^2/d_{i,l}^2$ per singleton. This proves (5) first on a sufficiently long time circle, then in the prescribed stationary limit. Temporal reflections do not affect those spatial widths.

In $\operatorname{Tr}(P A)$ the list is $X,X+z$ with $z$ uniform. Apply the geometric mean of (5) over axes. Retain only the two factors with labels $x_1,x_1+z$ in each axis, now at exponent $2/3$. Each of the corresponding distances satisfies
$$
              E(1+d/m)^{-4/3}\lesssim_r L^{-1}.                    \tag{6}
$$
Indeed replace the maximum over competing labels by the sum. Each signed displacement in the sum is uniform on the circle, including $z$ itself. Cauchy handles the two factors, and coordinates from different axes are independent. Consequently
$$
                          \operatorname{Tr}(P A)\le C_r L^{-3}.     \tag{7}
$$
This estimate on the projected mass avoids raising a factor $L^{-3}$ to the ratio of the long and short periods.

For $0<\gamma<1/(4r)$ call a tuple separated if in each axis all mutual distances are at least $\gamma n$. Keep only these tuples in the expectation defining $A_\gamma$, **without** renormalizing. For $r\ge4$, a bad pair in one axis costs $O_r(\gamma L^{-3})$ in (7) for all large cutoffs. Indeed in that axis condition on the pair positions and use as the two anchors a label outside the pair and its translate. All the competing signed displacements are still marginally uniform, since the extra label and $z$ are independent uniform. In the other axes apply (6) as before. Sum the fixed number of events. Because $P R^t$ is positive and at most $P$,
$$
      0\le\operatorname{Tr}((A-A_\gamma)P R^t)\le C_r\gamma L^{-3}.
                                                                    \tag{8}
$$

### Two marks, including the antipodal alias

The third label in (8) is unavailable for $r=2$. A collision of the two marks could itself contribute at order $L^{-3}$. The following repair is due to projectcritic49. By translation set $x_1=0$, $d=x_2-x_1$ uniform. Use $H(d,z)$ for the reflected product with time gap $t$ and spatial positions $0,d,z,z+d$ as in (3). On $\|z\|_\infty\le Km$ with $K\ge1$ fixed large enough to contain the support of $\nu$, (3)–(4) give the full lower (4) on this region. Deleting nonseparated $d$ here loses at most $C\gamma K^3 L^{-3}$ by $|H|\le1$, for large cutoffs.

In the remaining region, for a single axis write $d,z$ also for the corresponding scalar coordinates and $k(a)=(1+|a|_n/m)^{-4/3}$, where $|a|_n$ is the cyclic distance to zero. After the geometric mean of (5), this axis costs at most a constant times
$$
       [k(d)+k(z)+k(z+d)] [k(d)+k(z)+k(z-d)] .
$$
Indeed the nearest-distance maxima occur twice each, at opposite corners. Every term with distinct linear arguments has mean $O(L^{-2})$ over uniform independent $d,z$, since the associated pair map is invertible or has fibers of size at most two. In particular $(z+d,z-d)$ can have two preimages on an even circle, and dropping the separation indicator is safe for these positive terms. On separated $d$ the $k(d)^2$ term is $O_\gamma(L^{-8/3})$. The $k(z)^2$ term averages to $O(L^{-1})$, or $O(K^{-5/3}L^{-1})$ restricted to $|z|_n>Km$, by integral comparison. Thus by independence across axes and the union bound the absolute contribution on $\|z\|_\infty>Km$ for separated tuples is at most
$$
              C K^{-5/3}L^{-3}+o_{\gamma,K}(L^{-3}),               \tag{8a}
$$
with $C$ independent of $\gamma$. The smaller powers in the one-axis estimates are essential here. Time offsets have not changed any spatial slab width. One must take $K$ large before choosing $\gamma$ small. Positivity at each shift in (3) was used **before** the deletion of bad tuples.

## 4. Operator norm after separation

For two separated tuples $X,Y$, in a given axis every cross pair within $\gamma n/3$ is a mutual nearest pair. They form a partial matching. Complete it arbitrarily to a permutation $\sigma$ matching the two lists. Every unmatched position had nearest distance at least $\gamma n/3$, and the distance to its new partner is at most $n/2$. With $d_n$ the cyclic distance, (5) and the geometric mean give
$$
 |\langle v_X,v_Y\rangle|
 \le C_{r,\gamma}\prod_{i=1}^3\left[
    \sum_{\sigma\in S_r}\prod_{l=1}^r
       (1+d_n(x_{l,i},y_{\sigma(l),i})/m)^{-4/3}\right].            \tag{9}
$$
Different axes may use different permutations since these are upper bounds on the same absolute product. The tuple law is unchanged. At fixed good $X$ integrate (9) in $Y$, dropping the restriction on the positive majorant. Independence gives $C_{r,\gamma} L^{-3r}$ by summability of each kernel. By symmetry the same column bound holds. The map from the tuple $L^2$ space to the prediction space, integrating the coefficient times $1_{\rm sep}v_X$, has squared norm equal both to the norm of its Gram operator and to $\|A_\gamma\|$. The absolute row and column bounds on the former therefore give
$$
                         \|A_\gamma\|\le C_{r,\gamma} L^{-3r}.       \tag{10}
$$

Take $u$ from §2 and choose $\kappa>0$ with $-\log u<E_c-2\kappa/C_*$. Put $E'=r(E_c-2\kappa/C_*)$. Take a large fixed integer $\tau$ and $t=m\tau$. Choose $\tau$ first so $C_r e^{-\tau E'}<c_{r,u}u^{r\tau}/4$, then $\gamma>0$ so the right side of (8) is less than $(c_{r,u}u^{r\tau}/4)L^{-3}$. For $r=2$ choose $K$ first after $\tau$, then $\gamma$, then the cutoff, to make (8a) and the near deletion together that small. On $R^m<e^{-E'}$ the pairing of $A_\gamma$ costs at most $C_r L^{-3}e^{-\tau E'}$ by (7). Equations (4), (8) or its two-mark replacement and neutrality give
$$
 \operatorname{Tr}(A_\gamma P\Pi_0 {\bf1}_{R^m\ge e^{-E'}})
                        \gtrsim_{r,u,E'} L^{-3}.
$$
By (10) this requires at least $c_{r,u,E'}L^{3(r-1)}$ eigenvalues in that interval on the projected space. No prior count on the other momenta was used. Delete any two levels and use $z_i\ge e^{-T E'}=L^{-r\alpha+2r\kappa+o(1)}$ on what remains there. This proves (1). With bounded $B_j$, delete instead every $z_i>1/2$, at most $2B_j$ levels, and use $z_i(1-z_i)\ge z_i/2$ on the rest. All choices precede the cutoff limit with fixed $r$. The constants need not be uniform as $r$ grows.

## 5. Applying the comparison on the projected law alone

Use the **common** neutral and translation quotient with arc $S_0=P\Pi_0 R^{j/2}$. It preserves constants and positivity of functions, is positive semidefinite, and squares to $P\Pi_0 R^j$. In stationary coordinates its kernel on the original domain is strictly positive from averaging. Zero eigenvalues on the discarded subspace contribute nothing to any of the spectral sums. The orbit-invariant nonconstant eigenfunctions include a slowest one and its positive and negative parts remain orbit-invariant. Thus [CP49 §§1–3](period49.md) applies with $B_j,D_P,p_P$ everywhere in place of $H,D,p$ and with every score formed on this same law. In that proof the only use of the unprojected calibration reserve was to dominate the additive error by $o(D)$ once heat is bounded, and then to bound $-\log\delta$. Here both follow by (1). In particular a sufficient comparison is
$$
          X_P\le E(B_C)_P+O(L^{-A_*}),                             \tag{11}
$$
with the determinant and any of the three prices there. The leading test to try for $2<B_j<7$ is the full split sum on two independent pairs from $S_0^2/B_j$ (pointwise square in this density). It asks for
$$
 E\left(1-\frac{2K(x,v)K(u,y)}{S_0(x,y)S_0(u,v)}\right)_+
        \le 2(p_P-B_{3j}/B_j^3)+O(L^{-A_*}),\qquad
 K=S_0(I-(2/B_j)S_0^2)^{-1}.
$$
The powers in $K$ use operator composition. This yields $\delta\gtrsim D_P^{5/2}$ by CP49. The range $B_j\ge7$ still needs exclusion, because (11) with this price already fails there by CP49 §5. At $B_j\le2$ use (2). These statements can be used on the respective subsequences.

There are three different sampling operations here. In (3) only **positions** were independent, on one field. Independent spatial projection of each factor would annihilate the signal. In (11) the roots really are independent, with rejection cost at most $n^3$ original neutral proposals per accepted pair in expectation, using all shifts of each arc as in [ZM49 §3](zero49.md). Independent replicated pairs cost that amount **per pair** by separate rejection. For (2) the purity itself is the mean of the swap ratio $W$ with $E W^2=1$ by swapping the terminal variables. Thus at fixed confidence absolute tolerance $L^{-A_*}$ costs $O(L^{2A_*})$ independent groups by Chebyshev, hence $O(n^3 L^{2A_*})$ expected original draws. This counts original draws only. It includes no bound on the computational work of generating one draw or evaluating a marginal kernel. For (11) with computed bounded scores the outer groups have the same precision cost. Using auxiliary sampled circles instead of the exact resolvent incurs the separate, potentially exponential, truncation and inner costs in CP49 §4. Conditioning the two roots to agree makes $W=1$ identically.

**Failures and limits.** The removed-zero massless gas already has $\log B_j\gtrsim(L/\log L)^3$ by opposite-momentum pairs in ZM49. Thus (2) and the full split test fail. Conversely take $L^3$ independently evolving fair signs on a translated cubic array, with excited ratio $L^{-4}$ at $T=C_*\log L$, and an extra translation-invariant independent sign of fixed energy $a/C_*$ for $0<a<A_*$. Then $1+L^{-a}\le B_j\le (1+L^{-a})(1+L^{-4})^{L^3}\to1$ and (2) passes. Append a translation-invariant sign of energy $e^{-L^2}$ and any strictly positive stationary weights. Its multiplier $1+\exp(-T e^{-L^2})$ now forces $B_j\ge2+L^{-a}$ eventually, so **both** alternatives fail even for vanishing stationary mass of one sign. A polynomially slow appended sign need not fail the scalar tests if its squared loss dominates the reserve. The inference to the limiting vacuum genuinely uses the Wilson return proof and all its matching hypotheses. These controls are comparisons of the tests only.

[Exact finite diagnostic](reserve49.py) · [output](RESERVE49.txt). The independent-field and one-field sums are different even in a translation-invariant finite example. The primary reading that prompted the simultaneous projection was [OpenAI's comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9230-L9304), particularly counting all projections before discarding them. CP49 separately records the common-period and multiplicity readings. The inequalities here are Wilson calculations. No nonarchimedean inequality or divisibility enters. See the [prior search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round49.md). Next bound the unconditioned fully integrated arc **upper** on the original calibration. The reserve alone says nothing sufficient about vacuum uniqueness or the physical lower edge.
