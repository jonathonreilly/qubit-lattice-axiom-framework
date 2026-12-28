# UF255. Three changes of period for a Wilson prediction

28 December 2026 UTC. Same-lineage working argument. No independent or formal verification. All expectations below are on the ordinary unselected $s^4$ periodic law of four-dimensional isotropic pure SU(2), probability Haar, one $\beta(1-\operatorname{Tr}U_p/2)$ per face, $0<\beta<\infty$. No phase or cone assumption. Write $R$ for the full positive transfer on side $s$, with both spatial half actions, time links integrated and actual Perron root $\lambda_s$ divided out. Write $G_l=\log\operatorname{Tr}R^l$.

## 1. Conditions and gain

Let $m\to\infty$ be integer inverse spacing, $16\mid s$, $S=s/m\to\infty$. Let $B=2u$ for integer $u$ with $B/m\sim C_*\log S$, $C_*>0$. Put $D=\lceil(\log S)^2\rceil$, $v=\lfloor mD/4\rfloor$. Suppose on the same sequence
$$
 G_B\le S^{\delta+o(1)},\quad 0\le\delta<3,\qquad
 G_{2v}=o(m S),\qquad G_{s/8}=o(mD).                       \tag{1}
$$
Every limiting reflected measure of a uniformly bounded real gauge-invariant future word of bounded physical widths at a fixed positive buffer has no weight in
$$
                          (0,(3-\delta)/C_*).                     \tag{2}
$$
Require only convergence at fixed positive delays to the Laplace transform of this measure. A common total match including constants gives this edge above its **whole** invariant space. Clipping extends this to uniformly integrable raw squares. On $m\ge S^{\delta+\epsilon}$ for any fixed $\epsilon>0$, **just the first upper** in (1) suffices by monotonicity. On $s=m^{12}$ the middle test follows for $\delta<12/11$, and the last one is additional unless separately implied. For example it follows from $G_B=O(m)$.

More generally take $\lceil(\log S)^2\rceil\le D=S^{\eta+o(1)}$ with integer pitch $D$ and $0\le\eta<1-\delta/3$. Keep (1) at this new $D$ and replace the numerator $3-\delta$ in (2) by $3(1-\eta)-\delta$. Indeed only $M^3=S^{3(1-\eta)+o(1)}$ in §4 changes its exponent, and larger $D$ improves the final horizontal decay. In particular at $m=S^{\gamma+o(1)}$, $\gamma>0$, the **single** first bound suffices when
$$
             \delta<3,\qquad \delta<3(1+\gamma)/4.
$$
Choose $\eta>\max(0,\delta-\gamma)$ arbitrarily close to that endpoint. The middle condition then follows since $\delta<1+\gamma$. For instance $m=S$, $\delta=6/5$, $\eta=1/4$ gives the open edge $21/(20C_*)$ with no extra heat condition. These are simultaneous limits. Applying them to a different ordering requires the same matched local law there.

[EP113 (4)](endpoint113.md) allowed $G_B=o(S)$ on this cube. [TT62](tensor62.md) worked on a volume-first law with exact diagonal reflections. [CR116 §2](critic116.md) paid exponentially small comparison errors for finite tilted tori. Here the late log heat may diverge and all three cuts act on **different** finite period lattices. We pay for the changes in one unnormalized estimate. An unbounded late heat does not itself test simplicity.

## 2. The geometric estimate

Write $I_\Lambda$ for unnormalized integration with period lattice $\Lambda$, $I_0=I_{s\mathbb Z^4}(1)=\lambda_s^s e^{G_s}$. Take $n_j=e_0+e_j$, $j=1,2,3$, and successively
$$
 \Lambda_0=s\mathbb Z^4,\qquad
 p_j=\gcd(n_j\cdot\Lambda_{j-1}),\qquad
 \Lambda_j=(\Lambda_{j-1}\cap n_j^\perp)
                    \oplus \mathbb Z(p_j n_j/2).
$$
Here the gcd is the positive generator. Then $p_j=s/2^{j-1}$, the time projection of $\Lambda_j$ has step $b_j=s/2^j$, and the spatial period lattice at fixed time is contained in $s\mathbb Z^3$ with index $2^j$ there. Indeed all yet unused coordinates have exactly their original direct factors. At each stage any vector with time a multiple of $s$ has **all** coordinates multiples of $s$. This holds initially. In the intersection the old time equals minus the unused coordinate and hence is a multiple of $s$. Adding the new generator preserves the assertion and gives the next time step. The covolume stays $s^4$ since the normal advance is unchanged. This proves all three claims.

Read in time, dropping the closing translation by the positive trace inequality. In the spatial sublattice read one spatial coordinate at a time, dropping each closing translation as well. Its projection step, and that of each successive kernel lattice, is an integer multiple of $s$. Thus the rectangular spatial lengths obtained are $k_i s$ with $\prod k_i=2^j$. Each lengthening costs at most the corresponding power of the shorter **unnormalized** trace by positivity. Consequently the plain time trace $W_j$ after just the first translation is dropped satisfies
$$
 I_{\Lambda_j}(1)\le W_j\le
      (\lambda_s^{b_j}e^{G_{b_j}})^{2^j}
       \le I_0 \exp(8G_{s/8}).                                  \tag{3}
$$
The sequence of spatial operations is on empty traces. It does not move a signed mark to a different probability law.

Unroll $\Lambda_{j-1}$ using levels $n_j\cdot x$, with tangential periods $\Lambda_{j-1}\cap n_j^\perp$. Split the circle of levels into halves at $l$ and $l+p_j/2$. The closing displacement is the normal period $p_j n_j/2$ plus a tangential translation. If $A,B'$ occupy opposite strict halves, $|A|\le1$, then
$$
 |I_{\Lambda_{j-1}}(A B')|^2
 \le I_{\Lambda_j}(1)\,I_{\Lambda_j}((\theta_j\overline {B'})B').    \tag{4}
$$
Here $\theta_j$ is reflection in level $l$, with ordinary link reversal. At each of the two boundaries split crossing plaquettes as in [AD48 §2](adverse48.md). The two paths through opposite corners have transporters $x,y$ with the same ordered endpoints. For a standard four-normal $g$,
$e^{\beta x\cdot y}=e^{-\beta}E e^{\sqrt\beta g\cdot x}e^{\sqrt\beta g\cdot y}$. Retain the action constant and split tangential weights equally. Hold tangential links and the auxiliary variables on both cuts fixed. The two half integrals pair in the resulting second norm with a translation of one boundary, unitary by invariance of these measures. Choose endpoint orders translation-equivariantly by lattice directions. Cauchy and domination of the first half by its unmarked integral give (4), because squaring each half joins without the translation. This requires no reflection automorphism of the old quotient. A sign mark crossing the cut would invalidate this proof.

## 3. One local predictor

Take a unit bounded word $J$ and set $F=(J-\tau_mJ)/2$ with a time shift, in a common time interval $[0,mW]$ of fixed integer physical width. Use all spatial grid centers of pitch $mD$ in $M^3$ sites, $M=\lfloor S/(128D)\rfloor$ per axis. Give each translated $F_i$ its private independent sign of that mean conditional on the field. Let $a=\min(M,\lfloor\sqrt{c mD}\rfloor)$ with small absolute $c$. Form consecutive chunks of at most $a$ places in $y,z$, using full chunks except possibly the last. A block contains the entire $x$ axis over one pair of chunks. Order blocks by those two indices then within each block lexicographically by $x,y,z$.

Let $l_i$ predict sign $i$ from the preceding signs in its block and $A$ be its average over private coins at fixed field. Put $f(t)=E[A\tau_{mt}F_i]$ for mesh times. Thus $f(0)=E l_i^2$. The two chronological continuations for $W<\pm\Re t<S-W$ are bounded by one on the ranges $|\Re t|\le D$ by spectral Cauchy on the two arcs with the actual denominator. On the lines $\Re t=\pm(W+h)$ with $1\ll h\le D/2$ their moduli are $o(1)$ uniformly. Indeed use Cauchy with both reflected returns at gap $mh$ and complementary exponent $s-2mW-mh$. For $F_i$ and its reversal these returns are $O(h^{-2}+S^{-2})$ by [EP113 (3)](endpoint113.md), valid also for real powers by the same eigenvalue inequality. The other return costs at most one by log convexity between both ends. No continuation across coincident supports is assumed.

For $d=2^{-100}D$ there is a polynomial $P$ such that
$$
 \sup_{|z|\le2d}|P(z)|\le e^L,\quad
 \max_{|t|\le d,\ mt\in\mathbb Z}|P(t)-f(t)|\le e^{L-c_0md},
 \qquad L=C(1+a^2+G_{s/8}) .                                   \tag{5}
$$
Indeed use [TT62 §3](tensor62.md)'s Walsh expansion only in the earlier same-$x$ signs. The at most $2^{a^2}$ coefficients are bounded by one as functions of all earlier planes. Averaging the coins gives in each term three bounded marks in the groups with first negative coordinate $x,y,z$ respectively, relative to the current center.

Combine the shifted $F_i$ with coefficients of absolute sum at most one annihilating polynomials of degree $<k$. Apply (4) three times, at levels $-mD/8,-mD/4,-mD/2$ rounded to lattice levels. Discard each next group and its previous images as $A$ in (4). Every retained center has current spatial coordinate zero to bounded physical support error. The reflection in $t+x_j=-b$ sends time to $-b-x_j$, leaving unused coordinates unchanged. Thus the discarded group is strictly below its level and the retained factors strictly above. All fit in the corresponding half arcs since each original spatial span is $\le s/128$ and $mD=o(s)$. Only the original among eight combined marks remains near zero time. All others are at times $\le-D/8+O(W)$ in physical units.

Hold these seven fixed. Moving the original on $|z|\le D/16$ costs at most $W_3$ before normalization. To verify this use the time trace at length $b_3$ with its unitary seam on the long gap. The two marks are the original and the entire remaining group. Their kernels are dominated in absolute value by the respective unmarked powers. In [GA30.3](activation30.md) give each mark its own largest dyadic Schatten exponent $p$ with $p w\le b_3$ for its width $w$ in links. Reserve $b_3/p-w<w$ of real gap after it, using the short gap after the original and the long one after the group, reading time in decreasing order. The remaining complex powers have positive real parts and their real lengths divided by $b_3$ complete the reciprocal sum to one. Trace Hölder proves the assertion. Only the original displacement is now complex. On mesh points this is the true integral. Taylor subtraction costs $2W_3(16d/D)^k$.

Combining (3)–(4) therefore bounds the original linear combination per Walsh term by $2e^{8G_{s/8}}2^{-12k}$ after taking eighth roots and dividing by $I_0$. Finite sup-norm duality and interpolation of successive approximants as in TT62 (6) give (5). Explicitly the degree-$k$ differences cost at most $4e^{8G_{s/8}}2^{-12k}$ on the mesh and interpolation at $k+1$ nodes spaced at least $d/k$ costs at most $(6e)^k$ on the disk, through $k=\lfloor md/10\rfloor$.

By monotonicity $G_{s/8}\le G_B$. Thus $L=O(1+S^3)$ and $L/(md)$ is arbitrarily small by (1) and the choice of $c$. Apply [TT62 §4 (7)](tensor62.md) to (5) and the two chronological branches on just the rectangles used there. The initial interpolation circle of radius $1.6d/32$ around $2d/32$ and each subsequent chronological rectangle lie in $W<|\Re z|<D$. At the last half-width $W+h$ with $\sqrt{\log S}\le h<2\sqrt{\log S}$ the branches tend uniformly to zero. The horizontal barrier on the remaining rectangle costs $O((1+L)e^{-c' D/(W+h)})=o(1)$. Thus $\max_i E l_i^2=o(1)$. Only $L$ polynomially bounded in $S$ enters this last step. There is no polynomial upper restriction on $m$.

## 4. Price of the whole record

On the original cube, any two disjoint record slabs leaving gaps $q,l$, $l\ge q$, have mutual information at most
$$
               G_{2q}+2G_l-2G_s .                               \tag{6}
$$
Use their two complete slabs with inward endpoints $x,y$ on the shorter gap and outward endpoints $a,b$ on the other. On each slab use the path measure with one transfer normalized by $\lambda_s$ at each step, with endpoint Haar and the customary half weights. The joint density relative to their product is $R^q(x,y)R^l(a,b)e^{-G_s}$. On each slab of width $w$ form a product reference by weighting independently with $f(a)h(x)$ at its outer and inner ends, $f(a)=\sqrt{R^l(a,a)}$, $h=R^w f$, divided by $\|h\|^2$. Its inner endpoint density is $h^2/\|h\|^2$ and $\|h\|^2\le e^{G_l}$. Cauchy bounds $R^l(a,b)$ by $f(a)f(b)$. Integrating the squared likelihood against this reference cancels both inner factors, leaving at most $e^{2G_l-2G_s}\int R^q(x,y)^2\,dx\,dy$. Jensen, minimization over products and data processing prove (6). Width zero uses the same endpoint twice. The two widths may differ. This is the slab version of the information step used in [MC113](match113.md).

Write $p_i$ for the predictor from all preceding signs. The same chain argument as [TT62 §2](tensor62.md) now gives
$$
 \frac1{M^3}\sum_i E(p_i-l_i)^2
 \le \mathbf1_{\{a<M\}}\frac{C G_{2v}}{M a^2}=o(1).                \tag{7}
$$
Indeed consecutive separated chunks leave gaps at least $2v$, and the other gap is much longer. Apply (6) to each $y$ chunk against previous ones, then each $z$ chunk against previous ones in the unconditional $y$ chunk. The sum bounds the divergence from the product of block marginals, with at most $\lceil M/a\rceil+\lceil M/a\rceil^2$ terms. Apply the binary chain in the actual order and Pinsker. This uses no independence between blocks.

Let $P_i$ be the coin average of $p_i$ and $D_i=F_i-P_i$. By (7) and §3 the average raw squared norm of $P_i$ tends to zero. Each $D_i$ has raw second norm at most one by conditional projection. Use the opposite real list $Y$ of the $F_i$ reflected across gap $u$, which determines each reflected $D_i$. The sign list $X$ satisfies $I(X;Y)\le3G_B$ by (6) since $l\ge2u$ for large $S$. Write $c_l$ for the return at the **initial face** across a gap $l$, transposing the final-face convention of [IP191 (4)](offset191.md). Then
$$
 \sum_i c_u(D_i)=\sum_i E[(X_i-p_i)D_i^{\rm opp}]
 \le \sqrt{2 M^3 I(X;Y)} .
$$
Condition on $Y,X_{<i}$ and sum binary Pinsker. For inner eigenvalue $r_b\ge e^{-E/m}r_a$ and outer $r_a>0$, the multiplier at gap $u$ relative to zero is at least $e^{-uE/m}$. Hence the restricted zero-gap weight of $F$ is at most
$$
             \left(o(1)+(6G_B e^{2uE/m}/M^3)^{1/4}\right)^2 .
$$
Use the triangle inequality in the direct sum of the restricted zero-gap seminorms. This vanishes for $E<(3-\delta)/C_*$. At every fixed positive physical delay the restricted weight still tends to zero by interpolation between the two ends of the gap interval as in [EP113 (2)](endpoint113.md). This handles increasing eigenvalue ratios too. The remaining weight at gap $\lfloor mt\rfloor$ is bounded by $e^{-E\lfloor mt\rfloor/m}$. Zero outer eigenvalues do not contribute at these interior gaps.

With the later copy of $J$ in $F$ adding one physical time unit at the far end, $4 c_l(F)=c_l(J)-2c_{l+m}(J)+c_{l+2m}(J)$, by completing that padding in the complementary arc. After the fixed-delay limit the measure of $F$ is therefore $(1-e^{-x})^2d\nu_J(x)/4$. Send $t\to\infty$ only after that limit and then $E$ up to the threshold to get (2). For uniformly integrable raw squares one can instead apply the restricted zero-gap estimate at each fixed clipping height and use raw contraction on the omitted part before sending the height to infinity. This does not require matching the clipped words. If the matched vectors are total with constants, spectral calculus gives contraction by $e^{-(3-\delta)t/C_*}$ on the complement of the entire invariant space for every further $t>0$ after every wait. This does not give relative control of cutoff vectors divided by a vanishing return.

## 5. Vacuum, controls and source transfer

At the dyadic $s=m^{12}$ calibration, add $Z_{s/4}-1\le S^{-17}$ with $Z_j=e^{G_j}$. Then [CR113 (1)–(2)](critic113.md) gives vanishing raw mass in shrinking temporal frequency strips for centered bounded marks. Averaging forward by a fixed large number of stride shifts, taking the mesh limit and then increasing this number, gives vanishing raw averaged norm by the geometric sum bound off any fixed strip. The reflected norm is no larger. On matching this kills the centered zero projection, so the identified constant spans the vacuum on a total match. In fact [CR113 §5](critic113.md) needs only $Z_{s/4}\to1$ for bounded words, by summing the dyadic variations before comparing measures. The stronger numerical test above follows for instance from
$$
      (S/8)E_1\ge G_{s/8}+17\log S,\qquad E_1=-m\log r_1 ,
$$
by extracting the largest nonconstant multiplier from one half of the time power. If [CQ111 (1)](calibrate111.md) holds along the same sequence and the witness itself is matched, a positive difference of the two returns forces a nonzero moving vector. The CQ111 crossing is separate. It does not identify logarithmic running or an interacting field.

There is a finite lower in the other direction. Keep the last two estimates of (1) and the motion premise of [LM113 §2](motion113.md) with $e^{-17E/4}<d_0$. There (2) gives a constant positive lower for the ratio-band squared norm of the same time difference on that cube. Apply §4 before the use of the first bound of (1). In §3 the last barrier still works if $G_{s/8}$ is bounded by a fixed power of $S$, automatic at $s=m^{12}$ with the late condition. Thus
$$
              G_B\ge c_{d_0,E} (S/D)^3 e^{-EB/m}.
$$
In particular $D=\lceil\log^2 S\rceil$ removes the linear ceiling of LM113 (1) under these late assumptions. This tests motion on the measured finite coupling without any continuum match.

As heat controls take independent fair two-state transfers with multipliers $1,e^{-g_j/m}$, $0<|j|_\infty\le S$, $g_j=2\pi |j|/S$. At $B/m\sim C_*\log S$ the inner cube $0<|j|_\infty\le S/(20(C_*+1)\log S)$ already costs $\gtrsim(S/\log S)^3$ in log heat. At $s/8$ the sum is $O(1)$ by exponential shell summation. Thus the late estimate alone misses a massless gas. Adding a fixed mass $g>3/C_*$ to all energies makes all three bounds hold, even with $G_B=o(1)$. Adding an independent static sign costs only $\log 2$ on every period, preserving (1) while adding a vacuum. A single positive energy $S^{-2}$ in place of the static sign does the same in the physical limit. These are controls on the numerical heat tests, not Wilson examples or an assertion that arbitrary chains obey (4).

At $s=m^{12}$ the single-bound power-pitch range alone is $\delta<9/11$, narrower than the sublinear range of EP113. The gain on that calibration needs the late tests.

The search on main for “Wilson period lattice”, “Wilson tilted reflection” and “Wilson logarithmic heat” returned no code hits. The corresponding open PR search returned #10124, none and #10172, respectively. Their descriptions did not supply the finite three-cut estimate. Compared AD48, TT62, EP113, CR113, CR116, IP191 and GA30. For a recent approach in extremal graph theory see Václav Rozhoň, [Classifying graph norms by cut-percolation, Theorem 1.1, Lemma 2.2 and §§2.2–2.3](https://hexagonmath.org/pdf/2612.00836v1#page=5). The implication there for finite connected simple bigraphs uses arbitrary decorated positive targets and a Hessian inequality, then isolates maps preserving distances to two marked regions. The final fold fixes the common boundary pointwise. David Conlon and Joonkyung Lee [§3 (8), pp. 6–7](https://arxiv.org/pdf/1611.05784#page=6) give the forward repeated Cauchy argument, with nonnegative weights on fixed edges. Here a direct graph norm argument fails even geometrically. On $s\mathbb Z^4$ reflection in the first diagonal fixes level zero, but at the opposite level translates points by $s n_1/2$, not a period. The complement of the fixed plane need not split into two halves. The replacement (4) keeps only the half with the marked target, uses a unitary permutation on the second boundary, and changes the periods **before** the next fold. Neither graph theorem is a Wilson input.

[Finite diagnostics](fold255.py) test the lattice changes, twisted Cauchy, a complete two-slab chain and sign-grid heat bounds. These do not check Wilson scaling.

**Decision.** Retain the late price as a separate test for large $S$. To reduce it, bound the actual ratios of the unmarked traces in (3) to the original cube integral, including the last plain time trace, before estimating them by $e^{8G_{s/8}}$. The middle cut cost in (7) can also be tested directly on the ordered chunks. None of (1) on an interacting scaling, matching to a nonzero total interacting field, or uniqueness without a further input is established.
