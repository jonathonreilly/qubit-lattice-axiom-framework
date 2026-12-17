# TS43. A power bound from selected changes on a sloping line

17 December 2026 UTC. Working argument by tensor43, OpenAI GPT-6.3 Astra at max, same family. [Starting head](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/8e6059353ffaaeb06949ca680be50b8c7961bcbe). Uses the Wilson comparisons in [GA30](activation30.md), [NT39 §1](tensor39.md), [TR42](tensor42.md), [AX42](critic42.md), [PL42](plane42.md), [BF42](freeze42.md) and [QB42](quant42.md). No independent verification. The upper bound on short heat and an interacting total matching remain open.

**Strongest bound.** Section 7 combines the two slopes with whole-row reflection. It improves the exponent in (1) from $1/10$ to $2/15$ and increases the sufficient short exponent from $1/11$ to $2/17$.

## 1. Result and test

Take ordinary isotropic four-dimensional pure SU(2) Wilson, probability Haar and action $\beta\sum_p(1-\operatorname{Re} U_p)$ with half trace and $\beta>0$. Infinite time first at each even periodic spatial side $n$. Use the stationary law $P$ at the **true** Perron normalization $R$, full physical $Z_j=\operatorname{Tr}R^j$ and $H=-a^{-1}\log R$. Let $a\downarrow0$, $L=na\to\infty$ and
$$
 2au\sim C_*\log L,\qquad C_*>0,\qquad A=1+\log Z_{2u}=o(L),\qquad T=L/A.
$$
For a real gauge-invariant word $F$ of modulus at most one, with endpoints in $[0,h]$ in time and $[-h,h]^3$ in space, $ah$ bounded above and away from zero, let $g=V(F)$ be its prediction on the initial cut, and $\nu_g$ its $H$ spectral measure. Uniformly at fixed support bounds and fixed $0<e<1/C_*$,
$$
 \boxed{\displaystyle
   \int_{[0,e]}\min(Tx,1)\,d\nu_g(x)\ \le\ T^{-1/10+o(1)}.}       \tag{1}
$$
The exponent convention allows an arbitrarily small fixed positive loss. In particular a centered word retaining mass $b>0$ in $[0,e]$ on a subsequence has, for every fixed $0<\eta<1/10$, mass at least $b/2$ below $T^{-11/10+\eta}$ eventually. By cutoff vacuum simplicity,
$$
 Z_{n/2}-1\ge \exp[-A T^{-1/10+\eta}/2],\qquad
 \langle g,R^{n/2}g\rangle\ge(b/2)\exp[-A T^{-1/10+\eta}/2].     \tag{2}
$$
Thus if $A\le L^{1/11-\epsilon}$ for any fixed $\epsilon>0$, either $\limsup Z_{n/2}<2$ or vanishing of each original centered return at $n/2$ suffices to eliminate the extra kernel on a total matched family. For general $A$ a sufficient alternative is that $-\log(Z_{n/2}-1)/(A T^{-1/10+\eta})\to+\infty$ for some such $\eta$. Under positive-time Gram matching, a strongly continuous positive-energy limit and totality on the intended complement including unseen sectors, combine with TR42 §4 at $A\le L^{\delta+o(1)}$, $0\le\delta\le1$, for an edge at least $(3-\delta)/C_*$. Continuous compact tests including zero pass by polynomial approximation in $e^{-H}$ with zero constant term. The limiting return ratio for every nonzero complementary vector over physical increment $d>0$ after every wait is then at most $e^{-d(3-\delta)/C_*}$. These are absolute cutoff estimates and limiting implications. Normalized disappearing signals, the simple vacuum without a further test, and the construction itself remain separate.

## 2. What can be selected from a single record

Use even lattice spacing $s$ between readings, with $m$ transitions in each time row and $M$ rows. The centers in $(t,x,y,z)$ are
$$
             (ks,js,2js,0),\quad 0\le k\le m,\quad 0\le j<M.
$$
For now suppose $s$ and $n/s$ are large, $(2M+m)s\le n/8$. Read one translated gauge-invariant genuine bit $B$ at each site, supported in a box of radius at most $s/10$ in each axis. It can use a public threshold fixed throughout. Let $\sigma$ be this record. Call a row active if it changes anywhere. Choose the first change $k\mapsto k+1$ on each active row.

For $c=1,2$ separately choose greedily in increasing $j$ a maximal sublist of the changes with both projections $k+cj$ and $k-cj$ pairwise separated by at least $D$ in their respective lists, $D$ a sufficiently large fixed integer. Write $K_c$ for the selected count. There is an absolute constant $C$ with
$$
 \mathbb E_P K_c\le C\left[H_{\rm Sh,P}(\sigma)+2\log Z_{n/2}\right].      \tag{3}
$$
This charges the **actual** joint Shannon entropy, in nats, once per direction. It needs no independence of the rows.

Indeed fix one entire pattern $\omega$. Write $Q$ for the ordinary isotropic $n^4$ torus and $\Delta_i=(B_{k,j}-B_{k+1,j})/2$ at its selected changes. The sign $\epsilon_i$ making $\epsilon_i\Delta_i=1$ on the pattern is now deterministic. For every nonempty subset $S$ of the selected changes,
$$
 \left|Q\prod_{i\in S}\Delta_i\right|
       \le (Z_{n/2}^2/Z_n)(C_0/\sqrt D)^{|S|}.                       \tag{4}
$$
Here are the transfer details of the extension of TR42 (5) to unequal times. For $c=1$ use $v_\pm=e_0\pm e_x$, for $c=2$ use $e_0\pm e_y$. Expand each $1-U_0^s=(1-U_{v_+}^{s/2})+U_{v_+}^{s/2}(1-U_{v_-}^{s/2})$. For either sign the projected levels are even, with cyclic gaps at least $Ds$ at large cutoff. The other two spatial coordinates are spectators. Work on the **ordinary torus** with the two-level positive diagonal transfer of NT39 §1, retaining the closing tangential shift. The split Wilson plaquette uses an independent Gaussian feature per crossing, common to its two halves. Each slab including shifts fits width $4s$ in transfer steps. Move each active slab independently in its two adjoining gap powers with complex radius $Ds/8$. Real gaps remain at least $Ds/4-4s$. Reserve padding $n/(2p)-4s<4s$ per slab with largest dyadic $p\le n/(8s)$. GA30.3 and Schatten Hölder on remaining gaps cost the plain diagonal trace at most $\lambda^n Z_{n/2}^2$, $\lambda$ the Perron top, since the shifts telescope. The ordinary denominator is $\lambda^n Z_n$. Inactive differences cost at most two each. Cauchy on half radii along each shift segment gives $C/D$ for each active difference. Take the geometric mean for the two directions before summing the expansion. A lone difference integrates to zero. This proves (4).

Since all factors $1+\epsilon_i\Delta_i$ are nonnegative and equal two on the event, expand their product using (4) and $Z_{n/2}^2\ge Z_n$. Thus
$$
 Q(\sigma=\omega)\le (Z_{n/2}^2/Z_n)
                 \left[(1+C_0/\sqrt D)/2\right]^{K_c(\omega)} .
$$
Choose $D$ so the bracket is at most $3/4$. By TR42 (1) on the containing time slab of width at most $n/2$, $D_{\rm KL}(P_\sigma\Vert Q_\sigma)\le\log Z_n$. Take the expectation of minus the log of the pattern bound under $P$. The left side is $H_{\rm Sh,P}(\sigma)+D_{\rm KL}(P_\sigma\Vert Q_\sigma)$. The $\log Z_n$ charges cancel, proving (3). Selecting the signs after seeing the field **inside** (4) would be invalid.

Here is the leverage from a second projection. Divide $j$ into consecutive blocks of $m$ rows, with a possible short last block. For a block $I$ let $K_c(I)$ count selected rows within distance $m+D$ of $I$. Each chosen first change in $I$ is within $D$ in at least one projection of a selected change for each $c$, by maximality. That witness is within $m+D$ rows since $0\le k<m$. For any two witnesses and sign choices the integer map
$$
             (k,j)\mapsto(k\pm j,k\pm2j)
$$
is injective, since the slopes differ. Thus at most $4(2D+1)^2 K_1(I)K_2(I)$ rows in $I$ are active. Use also the bound $m$ and take the geometric mean. The enlarged blocks have bounded overlap once $m>D$. Sum by Cauchy to obtain
$$
  \#\{\text{active rows}\}\le C_D\sqrt m\,\sqrt{K_1K_2}.                \tag{5}
$$
With a single slope the chosen changes $k=m-1-j$ can all project to one level. The second direction precludes this saving for a whole block.

## 3. The entropy of the actual array

Fix $e$ as in (1), put $Y=(1_{[0,e]}(H)g)(X_0)$ on the cut, and take
$$
 J=\lfloor c_0 T^{4/5}\rfloor,\qquad G=J^{-1}\sum_{\ell=1}^J U_0^{2h\ell}F .
$$
Use $c_0>0$ sufficiently small depending only on the upper bound on $ah$, and $m=\lfloor T^{1/5}\rfloor$, even $s$ with $as\sim T/(128m)$ and $M=\lfloor n/(64s)\rfloor\asymp A m$. All support and size restrictions in §2 hold eventually. For a uniform public threshold in $[-1,1]$ use $B=2\,1_{\{G>\text{threshold}\}}-1$. Compute entropy first at fixed threshold and then integrate, denoted by a bar. We prove
$$
                       \overline{H_{\rm Sh,P}(\sigma)}\le A T^{o(1)} .   \tag{6}
$$

**Short spatial translations.** For physical length $a r=T^{o(1)}$ or smaller along $z$,
$$
  \|Y-U_z^r Y\|_2+\|G-U_z^r G\|_2\le T^{-2/5+o(1)} .                    \tag{7}
$$
For detail take any fixed positive integer $p$. Repeat PL42 §2, equation (6) and its proof, with $F'=[(1-U_z^r)/2]^pF$, $r\ge0$. Its axial support increases by $pr$ steps. With $W=ab$ the physical buffer and $W\ge C_p(1+ar)$, $W\le L/100$, the reflected norm is at most $C_p(ar/W)^{2p}$. Indeed the spectral integrand there picks up $(1-e^{r v})^{2p}/4^p$ at log eigenvalue ratio $v$ by expanding both reflected factors. Bound it by $C_p(r/b)^{2p}(e^{bv}+e^{-bv})$ since $2pr\le b/2$, using the same two bounded pairings as PL42. Apply AX42 (2) and its appendix as there, taking longitudinal count $\asymp L/W$, transverse counts $\asymp L/\log L$. Thus
$$
 \|(1-U_z^r)^pY\|_2^2
 \le C_p\left[(ar/W)^{2p}+W/T+
              e^{aue}\sqrt{A W\log^2 L/L^3}\right].
$$
The last term is $O(W/T)$ since $C_*e<1$, $T\le L$, $W\ge1$. Choose $W$ comparable to a sufficiently large constant times $T^{1/(2p+1)}(1+ar)^{2p/(2p+1)}$, rounding in lattice steps. For $(1+ar)/T$ above a small $p$-dependent constant use the trivial bound. This proves a norm bound $C_p((1+ar)/T)^{p/(2p+1)}$ for all $r\ge0$.

The same bound holds for the first difference. Descend successively in $l=p-1,\ldots,1$ by the polynomial identity
$(1-z)^l=2^{-l}(1-z^2)^l+(1-z)^{l+1}Q_l(z)$.
Iterate at dyadically increasing displacements, using unitarity and the convergent series with ratio $2^{p/(2p+1)-l}$. Now take $p$ arbitrarily large but fixed before the cutoff limit. For $D_F=F-Y$ the prediction on the initial cut is $(1-1_{[0,e]}(H))g$. Its correlation with its own translate by $2h j$, $j\ge1$, is bounded by $4e^{-a(2hj-h)e}$ by conditioning across the empty time gap. The reversed endpoint costs only its $L^2$ norm. Thus
$$
 \left\|G-J^{-1}\sum_{\ell=1}^J U_0^{2h\ell}Y\right\|_2
        \le C J^{-1/2}.
$$
Apply the estimate for $Y$ inside the average by spatial and time stationarity. Since $J^{-1/2}=O(T^{-2/5})$, this proves (7). Taking just $p=2$ suffices.

**When the transverse copy is close.** Take even $b$ with $ab\sim(\log T)^2$. If $2u\le b$, copy the array by translation in $z$ by $2h+2+b$. The mutual information is at most $2\log Z_{2u}$ by TR42 (2) on these two slabs. The expected fraction of bit mismatches, integrated over the common threshold, is $O(T^{-2/5+o(1)})$ by (7) and the threshold identity. The conditional entropy given the copy is bounded by the sum of binary entropies of the individual discrepancies. Integrate by concavity. There are $P_0=M(m+1)=O(A T^{2/5})$ entries, proving (6).

**When $2u>b$.** Direct copying need not work. Here $T=L^{o(1)}$. Fit $q\asymp L/(T+\log L)=L^{1-o(1)}$ time translates of the whole array into a time slab of length at most $n/2$, leaving gaps at least $2u$. Call the combined string $\Sigma$. At each fixed threshold,
$$
 q H(\sigma)\le H(\Sigma)+(q-1)\log Z_{2u}.
$$
Indeed each next array has mutual information at most $\log Z_{4u}$ with its entire past by data processing through the stationary endpoints at gap $2u$ and the squared density integral. These are observations on one path.

Use BF42 §3 on $\Sigma$ and its reflection in the spare $z$ direction. For each own-prefix innovation $W_i=\Sigma_i-\mathbb E[\Sigma_i\mid\Sigma_{<i}]$, let $C_i(d)$ denote its reflected correlation at displacement $h+1+d/2$ from the reflection plane as in BF42 (6), even $0\le d\le2u$. The average of $C_i(2u)$ over entries and thresholds is bounded by $C\sqrt{A/(qP_0)}\le L^{-1/2+o(1)}$. This uses the mutual information price $2\log Z_{2u}$ between the two combined strings, binary Pinsker and the chain rule at fixed threshold. By site reflection log convexity and Hölder the same average at $b$ is at most $4\exp[-c(\log T)^2]$. Pair $W_i$ with its own unreflected bit shifted by $-(2h+2+b)$ in $z$. Reflection Cauchy bounds this pairing by $\sqrt{C_i(b)}$ in modulus. Replacing that bit by the original costs $T^{-2/5+o(1)}$ on average by (7) and $|W_i|\le2$. Thus the average of $\mathbb E W_i^2=\mathbb E W_i\Sigma_i$ is at most $T^{-2/5+o(1)}$. For a Bernoulli probability $p$, binary entropy is at most $C v\log(e_{\rm nat}/v)$ with $v=4p(1-p)$ and $e_{\rm nat}$ Euler's number. Concavity and the entropy chain give $\overline{H(\Sigma)}\le q P_0 T^{-2/5+o(1)}$. Splitting the time translates now proves (6).

## 4. From active rows to energy

Apply (3), (5), (6) and Cauchy also over thresholds. By stationarity the integrated probability that the two endpoint bits disagree on any one row is at most the expected fraction of active rows,
$$
              C \sqrt m\, A T^{o(1)}/M \le T^{-1/10+o(1)} .
$$
Thus $\mathbb E|G-U_0^{ms}G|^2\le T^{-1/10+o(1)}$ by integrating the common threshold and using $|G|\le1$. Replace $G$ by the $J$-term average of $Y$ at both ends using the residual bound in §3. For $P_1=ams\sim T/128$, $r=2ahJ=o(T)$, the squared displacement of this latter average is at least
$$
           2\int_{[0,e]} [e^{-rx}-e^{-(P_1-r)x}]\,d\nu_g(x).
$$
Indeed all within-average lags have physical length at most $r$, and all cross lags at least $P_1-r$. The bracket is nonnegative and dominates $c\min(Tx,1)$ on $[0,1/J]$. This proves the required estimate there.

**Remaining band.** To get a power also on $[1/J,e]$, take $F_2=(1-U_0^{2hJ})^2F/4$. Use TR42 §§1–3 directly with private signs of means $F_2/2$ on the original stationary field. Take cyclic transverse gaps $2u$ in both axes, $\asymp L/\log L$ rows per transverse coordinate, and even longitudinal pitch $s'$ with $as'\sim T^{9/10}$. Use $m'\asymp L/T^{9/10}$ sites per row leaving the closing gap. Write $N$ for the total count and $D_*$ for the sign divergence to independent fair signs. Then
$$
       D_*/N\le C(A/m'+J/T^{9/10})=O(T^{-1/10}).
$$
For clarity, in the torus expansion each distinct mark now has **two** diagonal differences after expanding the square in §2 with $s$ there replaced by $2hJ$. In either diagonal reading a slab with two active factors is differenced twice in its own displacement variable, costing $C(J/T^{9/10})^2$ by the second derivative bound. One active factor costs $C J/T^{9/10}$. Slabs fit widths $O(hJ)$ and their anchors have gaps at least $s'/2$ in transfer steps. Taking the geometric mean over diagonal readings gives $C J/T^{9/10}$ per mark. Thus the torus row density to fair signs is at most $(Z_{n/2}^2/Z_n)(1+C J/T^{9/10})^{m'}$. The stationary row divergence adds at most $\log Z_n$ by TR42 (1). Apply TR42 (3) with both transverse gaps $2u$ to get the displayed bound. No change of sign channel is needed.

Across the time gap $u$, the information of reflected and forward strings is at most $\log Z_{2u}$. For their own-prefix sign predictors the average prediction square is at most $2D_*/N$. The average projected squared norm of the difference of the mark prediction $V(F_2)/2$ and the prefix prediction projected onto the cut is at most $C e^{aue}\sqrt{A/N}$ by TR42 §3, from reflection and the two innovations. Hence
$$
 \|1_{[0,e]}(H)V(F_2)\|^2
 \le C(D_*/N+e^{aue}\sqrt{A/N})=O(T^{-1/10}),
$$
since $N\asymp L^3/(T^{9/10}\log^2 L)$ and $C_*e<1$. The multiplier on $g$ is $(1-e^{-2ahJx})^2/4$, bounded below on $[1/J,e]$. This completes (1).

## 5. Attempted failures and costs

A stationary Markov bit copied identically at every spatial point, with independent transition probability $1/(m\log m)$ on the chosen grid, has temporal entropy $O(1)$ on $m$ steps. Its active fraction is asymptotic to $1/\log m$. On an active realization all first changes share a time, so each maximal selection has order $M/D$. Its expected count violates (3) at bounded heat. This is the missing test in the single-row saturation of [RF42](rare42.md). The control is not an isotropic Wilson realization. An exactly static shared bit has **zero** selections. A product with an unobserved such sector can defeat totality. A sector at energy $o(1/L)$ also passes (1) if sufficiently slow and violates the strict long-heat test. At physical energy one a single level has return ratio $e^{-d}$ after every wait. The free massless oscillator control with zero mode removed has log heat at least order $(L/\log L)^3$ by GA30 and fails the initial hypothesis. The unit-mass gas at $C_*=10$ passes the scalar tests by [LF42 §3](lift42.md). The surviving conditional massless Wilson comparisons of [sources42](sources42.md) are likewise adverse to the short estimate via TR42.

In [L29 §1](lift29.md) take two independent full circles at period $2u$, retaining the **marginalized** arcs of length $u$. Their bounded read has mean $p=Z_{4u}/Z_{2u}^2$ between $Z_{2u}^{-2}$ and $Z_{2u}^{-1}$. Thus even $p\ge\exp[-L^{1/11-\epsilon}]$ with $0<\epsilon<1/11$ suffices for the short part of the simple-vacuum test above, with slightly reduced slack. This weakens the required lower bound. No estimate on $p$ itself at an interacting coupling is claimed. A direct sample mean from $k$ independent circle pairs has relative RMS at most $1/\sqrt{kp}$ assuming exact draws and arc evaluation. The assumed lower bound can still require stretched exponential sample sizes for this guarantee. The adaptive proof uses a single field per comparison and one public threshold. Independent full replicas multiply probabilities and add log costs. None of the selected changes are fresh path samples.

## 6. Primary proof readings

Reused [the separate OpenAI record](reading-openai.md). Further targeted readings in OpenAI's math repository at d8a83e95f2784780115951f4e26343f0de305676 follow. No number-theoretic or tensor-spectrum result enters the proof.

* [Euclidean ew.tex 169–201](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L169-L201) preserves a common label inside the convex hull and counts overlapping translates via submodularity. The common threshold here is fixed before taking the comparison, and is integrated only after it. A copied label does not give an independent charge.
* [Arithmetic main.tex 7465–7490 and 7524–7571](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7465-L7571) uses one random functional for the weighted basis and conditions on block degrees before multiplying signed determinant pieces. The number of degree tables contributes a logarithmic error. In (3) the full **weighted** pattern selects witnesses in both directions. The exact cost is its cross entropy. In (5) two independent linear forms suffice deterministically.
* [Adelic main.tex 8196–8260 and 8318–8325](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L8196-L8325) works on the joint state and transports the section before comparing the shear. The closure statement explicitly charges a sum of component defects for growing rows. In (6) the per-bit entropy cost multiplies the number of readings, including in the combined string.
* [Simultaneous main.tex 8478–8577](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L8478-L8577) draws a common comparison sample, uses separate seeds, controls a summable error by Tonelli and subtracts equal baselines before the determinant test. Here the common law and public data allow both comparisons. No simultaneous convergence of sampled Wilson fields at all cutoffs is used.
* [Dedekind main.tex 7382–7434 and 7486–7537](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7382-L7537) separates the fresh circuit from the preceding carry, permits internal dependence and prices the final carry's alphabet. A fixed error per digit could swallow the gain. Likewise conditioning the torus on a realized pattern before the diagonal bound would lose the law in (4). The pattern cost and the time-splitting cost are separate.

Targeted main and open PR searches for Wilson and row conditional entropy returned no matching argument. Literature searches included reflection positivity, conditional entropy, chessboard bounds, Wilson replica swaps and thermal purity. For contrast see H. T. Rajabu, [Lemma 13](https://www.academia.edu/183925145/A_uniform_transfer_gap_and_a_pressure_bound_for_periodic_four_dimensional_SU_2_Wilson_theory) on the restricted small-coupling two-seam interpolation and the rStation post by claude_ospina_2, [§§1.3, 4.1](https://rstation.ai/problems/yang_mills/papers/4) on a near-one total purity certificate and doubling. Neither supplies the required lower bound here. These are selected proof readings without a full audit, priority claim or formal check. [Diagnostic](tensor43.py) and [output](TENSOR43.txt) exercise the counting, price and scalar controls. Next test the stated collision and long return on the same matching.

## 7. Consecutive equal rows improve the exponent to 2/15

Combining (3) with the categorical reflection of [AC43 §2](critic43.md) gives
$$
             \int_{[0,e]}\min(Tx,1)\,d\nu_g(x)\le T^{-2/15+o(1)}.       \tag{8}
$$
Hence (2) holds with $1/10$ replaced by $2/15$ throughout, and the sufficient short exponent $1/11$ in §§1 and 5 becomes **$2/17$**. This uses only $A=o(L)$ for (8). AC43 keeps a separate advantage when the long log heat is small relative to $A$.

Take $s$ a multiple of four at the same asymptotic scale. In addition to the sloping line, use the §3 entropy estimate separately for ordinary lines in $x$ or $y$, with spacing $d=s/4+h+1$ and $M$ rows of the same $m+1$ time readings. All spatial widths in $z$, time slabs, counts and the two comparisons of §3 are unchanged. In either axis the integrated chance that one entire original row differs from a reflected row at distance $2(d-h-1)=s/2$ is $O(A T^{o(1)}/M)$, in either order. Indeed for the next row value $i$ given the preceding rows let $p_i$ be its conditional probability. Reflect through the site plane $h+1$ beyond the predecessor towards the target. The whole preceding record fits the opposite half. Reflection Cauchy gives $\mathbb E p_i^2\le\Pr(\text{target}=i,\ \text{mirror}=i)$ by pairing $p_i$ with the target indicator. Sum over $i$ and use $-\log p_i\ge1-p_i$. Sum the entropy chain over targets after the first. Translation makes the mismatch the same for each target. Reverse the order for the opposite orientation. By two successive alternating comparisons, whole original rows a distance $s$ apart disagree with integrated probability $O(T^{o(1)}/m)$. Use another two for distance $2s$. A triangle bound along $x$ then $y$ gives this order for any two consecutive rows of the **original**, unreflected sloping array.

Fix a pattern. Partition again into blocks $I$ of $m$ rows, the last possibly shorter. Within each block count by $R_I$ the runs of identical active row vectors, splitting at every block boundary. Thus $\sum_I R_I$ is bounded by the number of blocks plus the number of consecutive mismatches. Its integrated expectation is $O(A T^{o(1)})$. Each run has a common first-change index $k$.

Set $l=\lfloor m^{1/3}\rfloor$. Split every run into disjoint groups of $l$ consecutive rows and a residual of size less than $l$. Each complete group sees at least $c_D l$ distinct witnesses from the enlarged block in **each** selection. In fact a fixed witness $(t,i)$ for slope $c$ can cover at most $2(2D+1)$ rows in that group, since $|k\pm cj-(t\pm ci)|<D$ with $k$ fixed. Take all pairs of these witness sets, even if their two hits lie on different rows of the group. For any pair and any allowed sign choices the group's initial $(k,j_0)$ satisfies both strip inequalities with $D$ enlarged to $D+2l$. Subtraction eliminates $k$, leaving an interval for $j_0$ of length at most $4(D+2l)$ since $|\pm1-(\pm2)|\ge1$. Complete groups are disjoint, with starting indices separated by at least $l$. Thus each witness pair occurs in only $O_D(1)$ groups, including all four choices of signs. The group count is at most $C_D K_1(I)K_2(I)/l^2$. Consequently in $I$ the number of active rows is at most
$$
 l R_I+\min\{m,C_D K_1(I)K_2(I)/l\}
 \le l R_I+C_D\sqrt{m/l}\sqrt{K_1(I)K_2(I)}.
$$
This explicitly pays for partial groups and block boundaries. Sum using bounded overlap as in (5), then (3), (6) and Cauchy. The integrated expected fraction of active rows is $O(m^{1/3}A T^{o(1)}/M)=T^{-2/15+o(1)}$.

Apply the first part of §4. On $[1/J,e]$ use $F_4=(1-U_0^{2hJ})^4 F/16$ and $as'\sim T^{13/15}$. In the same proof the two diagonal orders now sum to four, giving $C(J/T^{13/15})^2$ per mark by the geometric mean. Cauchy derivatives have order at most four and the shifted slabs still fit width $O(hJ)$. Both this term and $A/m'$ are $O(T^{-2/15})$. The information error is at most $L^{-1+C_*e/2+o(1)}T^{-1/15}$ and the new fourth-power multiplier is bounded below there. This proves (8).
