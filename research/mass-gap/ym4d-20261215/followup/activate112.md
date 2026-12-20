# FA112. A sublinear log-heat test on the calibrated four-cube

20 December 2026 UTC. Same-family working argument. Independent and formal checks open. Use exactly the real bounded marks, isotropic Wilson SU(2) probability and normalized axial transfers of [FT112](fourier112.md). The proof uses [GA30 (3)–(4)](activation30.md) on the finite circle before its infinite-time limit. It uses neither swaps nor any infinite-volume phase hypothesis. The two spectral estimates below remain open.

## 1. Two levels of conclusion

Let $s=m^{12}$, $S=s/m$, $B/m\sim C\log S$ as before. Assume on the **same** sequence
$$
                  G_B=\log Z_B\le S^{\gamma+o(1)},\qquad 0\le\gamma<1.       \tag{1}
$$
On the diagonal $s^4$ laws, every uniformly bounded buffered local family has no limiting reflected spectral weight in the open interval
$$
                              (0,3(1-\gamma)/C).                   \tag{2}
$$
The origin is not excluded here. The finite, two-delay motion supplies a nonzero positive part on the crossing. If also for some $0\le a<1-\gamma$
$$
                         E_1=-m\log r_1\ge S^{-a}                 \tag{3}
$$
eventually, then the centered families have no weight at zero either and the whole inner half-side cell matches every stationary volume-first Gibbs restriction in variation. One may allow $E_1\ge S^{-a-o(1)}$ by slightly increasing $a$. Thus one needs only a **vanishing** physical lower bound at cutoff, on top of (1). For example $\limsup Z_{\lceil mS^a\rceil}<2$ suffices for this second input, by retaining the first two levels. A constant upper on $Z_B$ smaller than two is unnecessary. These tests are alternatives to sharp purity, with an explicit price for unresolved very slow levels.

Use the bounded smoothed completion of [CQ111 §4](calibrate111.md), or common ultralimits of all uniformly bounded local buffered families. Under both hypotheses the whole vacuum complement there contracts in norm by at least the fraction $1-e^{-3(1-\gamma)D/C}$ over each fixed physical increment $D>0$ after any wait. The conclusion extends by reflected-norm approximation, including by clipping for uniformly integrable raw squares. It does **not** cover every bounded-raw-second-norm family without such approximation. For that stronger conclusion keep the separate FT112 test. No identification with interacting continuum fields is inferred.

## 2. Products on the actual finite circle

Fix a transfer axis and a real mark $U$ of magnitude at most one supported in an axial slab of width $d=O(m)$. In $j=1$ or $3$ transverse axes apply one factor $(I-\tau_{h_i})^2/4$ per axis, giving $W$. The resulting transverse widths in those axes are $O(m S^\sigma)$, with $0\le\sigma<1-\gamma$. Use common enclosing width $w\ge2\max h_i$ of this order, pitch $10w$, $M=\lfloor s/(10w)\rfloor\gtrsim S^{1-\sigma}$. No displacements occur in the transfer direction. Write $c_t$ for the reflected return of $W$ at gap $t$. We claim for $t/m\to T>0$,
$$
                \limsup c_t\le \exp[-j(1-\sigma-\gamma)T/C].       \tag{4}
$$

Choose $\gamma<\kappa<1-\sigma$, even $r\sim S^\kappa$, and take a uniform tuple of $r$ grid points with replacement across the chosen axes. For its product mark on a single realization let $K$ be the normalized marked slab. Form the random vector indexed by the two row eigenstates
$$
       v_{ba}=K_{ba}r_a^{(s-2d)/2}/\sqrt{Z_s},\qquad
       Q=E_{\rm locations}|v\rangle\langle v|.
$$
Thus $\operatorname{Tr}Q\le1$. The inner product of two such vectors is exactly the periodic reflected product expectation at gap zero. Consequently
$$
     \operatorname{Tr}Q^2\le(C_0r/M)^{jr},\qquad
     c_t^r\le E_{\rm locations}\left[
              Z_s^{-1}\sum_{a,b}|K_{ba}|^2 r_b^t r_a^{s-2d-t}\right].  \tag{5}
$$
The first estimate uses the finite-torus padding and singleton proof of GA30.4. In one selected axis each singleton displacement contributes inverse squared nearest distance in grid units, and the squared bound has power four in that axis. With three axes take their geometric mean, leaving power $4/3$ in each. Both exponents are summable, so the same cyclic count gives $(C_0r/M)^r$ per axis. The other coordinates have no role in this count. This application does not require a small axial width in comparison to $m$ for the **rotated** traces. The second inequality is Jensen for the even power of the real grid average of the reflected pair. Only locations are independent.

To justify the finite outer index, put $b_0=S^{-(1-\kappa)/2}$. The contribution of outer energies above $b_0$ in the right side of (5) is at most
$$
                  Z_B \exp(-S b_0/2)
$$
eventually by $\|K\|\le1$ and $Z_s\ge1$. Its $r$-th root vanishes. On the retained terms the inverse factor $r_a^{-t}$ costs at most $e^{b_0 t/m}$. At inner energies above $rL$ use $\operatorname{Tr}Q\le1$, paying $e^{-rLt/m}$ besides that factor. The number of remaining pairs is at most $Z_B^2\exp[(b_0+rL)B/m]$. The sum of their diagonal entries of $Q$ is at most the square root of this number times $\sqrt{\operatorname{Tr}Q^2}$. Its $r$-th root tends to zero when $CL<j(1-\sigma-\kappa)$, by (1) and (5). Taking $r$-th roots of the three contributions and sending $L$ up and $\kappa$ down proves (4). Replacing the periodic return by a stationary one before the count would lose the outer index.

## 3. Recovering the omitted directions

For a real local $F$ of sup norm one choose a fixed even stride $l=wm$ with $w$ dyadic, now fixed large enough to exceed all original widths in physical units. Form
$$
                       X=(I-\tau_{h e_0})^2 F/4
$$
where $h=m$ for (2), and for the assertion including zero take $h=\lceil m S^\sigma\rceil$, $a<\sigma<1-\gamma$. For each spatial axis $i$ let $\Pi_i$ be the raw label projections of translation by $l$ in that axis, measured in principal angles. Then
$$
       \lim_{\eta\downarrow0}\limsup_m
             \|\Pi_i(|q|\le\eta)X\|_{\rm raw}^2=0 .               \tag{6}
$$
Indeed use axis $i$ as transfer, with time now a transverse direction. Both $X$ in that spatial slab and its reflection in the slab center retain the time difference. By weighted Cauchy in the spectral trace as in FT112 §2, the raw correlation at distance $kl$ is bounded by the geometric mean of the two reflected returns at gap $kl-d_i$, where $d_i$ is the enclosing spatial width. The two square sums use respectively the mark and its reversed version with exactly these gaps, by cyclicity. Use $d_i=l$ by padding. For each fixed $k\ge2$, (4) with $j=1$ bounds the limiting absolute correlation by $\exp[-(1-\sigma-\gamma)(k-1)w/C]$. Consequently the limiting upper of the squared raw norm of the average of $N$ successive translates is at most $C'/N$, taking $m$ to infinity at fixed $N$. Its multiplier has modulus at least $1/2$ on $|q|\le1/N$. This proves (6). No infinite-volume cone or ergodicity is being inferred.

For (2) apply the three spatial differences at step $l$ to $X$ itself. The resulting mark has bounded time width in physical units. Formula (4) with $j=3,\sigma=0$ shows it has vanishing reflected weight in each compact subinterval of (2). More explicitly, by (5)'s outer-tail estimate for a single mark one may retain only $E_a=o(1)$ in FT112 (6) at each fixed delay. Use, for example, the same $b_0$ with any $\gamma<\kappa<1$. The remaining weight is the zero-delay sum there with multiplier $\exp[-(E_b-E_a)t/m]$. For $E_b\le E<3(1-\gamma)/C$, multiply the return upper by $e^{Et/m}$ and then let $T$ diverge to see that even the closed band $[0,E]$ has vanishing inner weight for the differenced mark. On spatial labels outside the three exceptional strips in (6) the squared spatial multiplier is bounded away from zero for fixed $\eta$. On the strips the reflected weight of $X$ at delay zero is at most the raw mass, by applying the commuting spatial projection to $X$ before reflection. Thus the same exclusion holds for $X$. For inner energies in a compact **positive** band the multiplier from $F$ to $X$ in the zero-delay weighted sum is $(1-(r_b/r_a)^h)^2/4$ on amplitudes, since the longer slab consumes $2h$ steps of outer padding on each side. It stays away from zero on the retained outer energies. This proves (2). The assertion about the limiting projection follows by uniqueness of Laplace transforms, or polynomials in the fixed-delay contraction. Buffered support keeps the high inner tail tight by spending part of the buffer.

For (3), $Z_{s/4}-1\le Z_B\exp[-(s/4-B)E_1/m]=o(1)$ by $1-a>\gamma$. Thus only the ground outer term survives in the bounded reflected calculation, even with the $O(h)=o(s)$ padding. For the centered mark $(K_F)_{00}=o(1)$ by the one-mark trace. The reflected norm of either $\tau_h F$ or $\tau_{2h}F$ tends to zero by $r_1^h\to0$, so $F-4X$ tends to zero in reflected norm. This remains true after any spatial orthogonal projection. It follows from (6) that the reflected weight of $F$ on the exceptional strips tends to zero in the same order of limits. Now apply the three spatial differences to the **original** $F$, whose time support is still bounded in physical units, and use (4) with $j=3,\sigma=0$ and the same closed-band argument. This excludes all of $[0,E]$ on the centered families. The comparison to stationary laws and continuity follow from FT112 §5 using $Z_{s/4}-1=o(1)$. Real and imaginary parts give the complex result. This proves the two assertions.

## 4. Discrimination and decision

The free massless Bose control without its zero oscillator violates (1) by the GA30 mode cube. A hidden sign at energy $S^{-2}$ costs at most $\log 2$ in (1) but violates (3). A state of energy $S^{-b}$ with $0<b<1-\gamma$ is allowed by both scalar tests. The proof shows why such a state would have to disappear on all these bounded Wilson families. One may not append a surviving sign and still assume all the spatially rotated estimates. The separate energy and logarithmic cost hypotheses are essential to this argument against a zero sector. The result gives no fixed-increment uniform cutoff contraction on arbitrary discarded vectors.

**Next test.** On this same calibration seek (1) and a second logarithmic heat strictly below $\log 2$ at duration $m S^a$, $a+\gamma<1$. The latter costs only a fixed precision but needs genuinely slow-state control. Keep the full rank and unbalanced estimate of FT112 for arbitrary rare readings. [Finite controls](loss112.py) · [output](LOSS112.txt). No proof of either new upper, or of interacting continuum Yang–Mills, is claimed.

