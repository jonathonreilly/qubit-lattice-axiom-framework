# Row 2346. Sparse Haar deletion in the terminal density

Research checkout `9d2668058514f65ac44a6ddd1a0f79b9992f528e`. The construction is due to Ethan Sussman and Levent Alpöge with Claude and Codex. [Pinned construction release](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/tree/3932084a9b82fc79466b4a2faad9ec032b637445).

Write $A_n=\{(x,4):x\equiv0\bmod b\text{ in all four coordinates}\}$ on the unit-mesh coarse torus. Fix all outputs off $A_n$ to one and set $I_A(k,n)=\int[F_n(v_{A_n},1)/F_n(1)]\prod_{e\in A_n}dv_e$, with probability Haar on each coordinate. The signed fold is $\Delta_A=16\log I_A(k,n)-\log I_A(k,2n)$. The fine physical mesh is $L^{-k}$ and the smaller fine side in lattice units is $nL^k$.

**PROVED on paper.** For one spacing $b$ fixed from the construction data, all aligned sides $b\le n\le\eta_1 b^{4/3}$ satisfy $|\Delta_A(k,n)|\le 1/1000$ for every late $k$. In particular one can choose $n=8bL$ and independently integrate $(8L)^4$ full SU(2) links. Row 2338's scalar allowance holds on the same tail. At unbounded sides the same comparison pays for up to $\rho n$ unrestricted marks at arbitrary grid sites, with the rest pinned. For the full grid, the higher-order connected sum in (13) remains open. Constants and the order of choices are in (3), (5), and (15)–(17).

**Falsifier fixed before the attempt.** Compare a single deletion on sides $n,2n$. For a bare pair test both disjoint plaquette stars and two parallel links on a common plaquette. At positive depth test the same integral on an open Haar neighborhood of the central element $-1$. Track the previous-field and shared-base law in each connected contribution.

## Bare falsifier

**PROVED.** Write $c(u)=\operatorname{Re}\operatorname{tr}(u)/2$. On either torus a vertical link appears in the plaquette based at its source and the plaquette based one unit back in each transverse direction. Each costs $1-c(u)$. Thus $W(e)=\int e^{-6\beta(1-c(u))}\,du$ on both sides. Distinct marks on the specified grid have disjoint plaquette stars in the sense that no plaquette reads two marks. On this grid the product of these one-link integrals is exact and the fold vanishes at bare depth for every $\beta$. For adjacent parallel marks on sides at least four, the union has five exclusive plaquettes on either link and a common plaquette with half-trace $c(vu^{-1})$. Independent Haar gives zero mean to each of the three half-traces by multiplication by the centre. Differentiation at zero under the bounded energy integral gives $\partial_\beta(\log W(e,f)-\log W(e)-\log W(f))|_0=-11+6+6=+1$. This pair tests a proposed connected representation even though it is outside the grid. The Wilson plaquette and its incidence convention are in `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/FieldsOnATorus.lean:39–49,83–90`.

**CHECKED by Codex, numerical guide.** SU(2) class-angle quadrature on sides 4 and 8 gave the same one-mark log integral, $-1.025097645392$ at $\beta=0.2$. The connected log at distance two was zero to the printed precision. At distance one it was $0.111665870323$, and a centered difference at zero gave $1.000000016$. The integrator averages the relative colour-axis cosine over $[-1,1]$. Script and output are in `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmteu-sparse-haar/bare_probe.py` and `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmteu-sparse-haar/bare_probe.out`. The analytic proofs here use no quadrature or finite enumeration. Prior kernel checks of the bare incidences and slope are recorded in `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmteu-check-coarse-links/coarselinks.out`.

## The pinned law and the cold comparison

**CITED.** Write $x=x_k$, $h=p.\mathrm{coupling}\,x_{k-1}$. Claims 1–3 in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmter-check-flat-flow.md:45–97` supply one table and the common late tail with $y\le x\le W'$ at $\beta_k=(\mathrm{renormalizedBareCoupling}(L,M,k,g_0)^2)^{-1}$ on both volumes (`.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage0.lean:151`). `YM4 Lean/YangMills/Construction/FreeEnergiesOfTheFlow/ExpansionAlongTheFlow.lean:6–9` and `YM4 Lean/YangMills/Construction/TheStatementsProvedTogether/FromSimilarityCarriesTheInfiniteLatticeProof.lean:107–109` give the terminal expansion and $h\le H:=p.\mathrm{coupling}(W'+2p.B)$. All constants below are allowed to depend on the fixed table and $g_0$.

**PROVED.** Let $m_e$ be the real quaternion contour mean at the last step, $|m_e|\le1$. Let $D_-(W)$ be the preceding functional on side $nL$, and let $\mathcal B(W)$ be its allowed final-step base choices. Relative to previous-field probability Haar and counting measure in $B$, the pinned law is
$$
 dP_{k,n}(W,B)=
 \frac{D_-(W)}{F_n(1)}\frac{\mathbf1_{\{B\in\mathcal B(W)\}}}{|\mathcal B(W)|}
 \prod_{c} K_c(W,B;1)\,dW\,d\#(B).
$$
The kernel image at the identity gives total mass one. Admissibility gives nonempty base choices (`YM4 Lean/YangMills/Construction/TheStatementsProvedTogether/FromZetaOfAGroundIsBorelProof.lean:116`). With this single shared base for all factors at fixed $W$, the normalized partial-field density is
$$
 w_n(v_S,1)=\mathbb E_{P_{k,n}}\exp\left[h\sum_{e\in S}\{\langle m_e,v_e\rangle-\langle m_e,1\rangle\}\right].                         \tag{1}
$$
Here $\langle m,v\rangle=\operatorname{Re}(m v^{-1})$ for unit $v$. In the kernel integrand the partition denominators cancel against those in $dP_{k,n}$ and leave (1). In particular $e^{-2H|S|}\le w_n(v_S,1)\le e^{2H|S|}$ everywhere on the real group. Independent output Haar and bond normalization give $W_n(S):=\int w_n(v_S,1)\,dv_S=\mathbb E_{P_{k,n}}\prod_{e\in S}Q_e$, where $Q_e=1/K_e(W,B;1)$. Both calculations take place inside the sum over a common $B$ within each sample. The two tori have their own laws. Sources are `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/LumpsOnATorus.lean:52–78`, `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/FlowOfTheExpansion.lean:9–12`, `YM4 Lean/YangMills/Construction/HoleBesideASecondHole/CutsLumpsBasesAndContours.lean:95–107` and `YM4 Lean/YangMills/Construction/TheStatementsProvedTogether/FromGaugeFixingOfTheStepProof.lean:56,121`. For a further deletion the ratio is the mean of $Q_e$ under the law tilted by the preceding deletions. Writing $r_e=|m_e|$, its log integrand is $\log Z(hr_e)-h(m_e)_0$, where Jensen and the unit-norm bound give $1\le Z(hr_e)\le e^{hr_e}$. Hence $e^{-h}\le W_n(S+e)/W_n(S)\le e^{2h}$. This confirms row 2343, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteu-check-coarse-links.md:91–124`.

**CITED and applied.** There is a cold local density for the *whole* log ratio, including the minimized head. Specifically `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/SharesAreACurvatureFamily.lean:10–21`, exported by `YM4 Lean/YangMills/Construction/TheStatementsProvedTogether/FromThirdOrderOfTheStepProof.lean:120–121`, represents the positive-depth minimized action by a sum of centered level shares. Those shares satisfy the cross-volume and decay estimates in `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/FamiliesAtConstantCurvature.lean:9–26` with constant $C_{\rm sh}=\texttt{weightGrowthSup}(T.rt,T.n_1)\,\texttt{maxOfFirstFour}(T.N)$. Subtract $x$ times this centered share from the centered $f$ of `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/EffectiveDensityOfAStep.lean:29–51`. Call the result $d_{k,n}(z,U)$. On cold backgrounds, $\log w_n(U)=\sum_z d_{k,n}(z,U)$, $d_{k,n}(z,1)=0$, and agreement on a radius-$R$ bond box gives
$$
 |d_{k,n}(z,U)-d_{k,n'}(z',U')|\le C_d/\mathrm{weight}(R),\qquad C_d=p.E+W'C_{\rm sh},\quad 2R+2<\min(n,n').                 \tag{2}
$$
This is the order-zero clause for both centered densities. It also applies on the same torus. `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/ParametersOfARenormalizationStep.lean:71–88,90–126` gives the same $p=T.\mathrm{stepParameters}(y)$ for these two exports, including $0<\sigma=p.\mathrm{threshold}\le1$. A cold output here retains every previous field in (1).

## Continuing the actual insertion to full Haar

**PROVED.** The following estimate will be used for both the fold and its connected terms. Compare two positive weights $X,Y$, each a normalized density (1) or a product of such densities, with at most $q$ changed link occurrences on each side. Fix arbitrary real target values $v_e=\cos t_e+u_e\sin t_e$, with $0\le t_e\le\pi$ and $u_e$ a unit imaginary quaternion. Any axis works at a central element. In every occurrence replace $v_e$ by $v_e(z)=\cos(zt_e)+u_e\sin(zt_e)$, using the *real-coordinate linear functional* in (1), extended complex linearly. This defines entire functions of a single complex $z$. For real $s,t$, the real part of the continued scalar product at $z=s+it$ is
$$
 \cosh(t t_e)\{(m_e)_0\cos(s t_e)+(\mathbf m_e\mathbin{\cdot}u_e)\sin(s t_e)\}.
$$
The expression in braces has absolute value at most one. Compact-strip domination of the integrand in (1) proves holomorphy under the pinned expectation, for example by Morera's theorem. Thus $g=X-Y$ is real on the real line and $|g|\le M=2\exp[Hq(1+\cosh(2\pi))]$ on $|\operatorname{Im}z|\le2$. Only the changed links enter this majorant. All fields in these weights are cold on $[0,\tau]$, $\tau=\sigma/(8\pi)$, since telescoping the product of four unit factors bounds the curvature by $4\pi\tau<\sigma$.

If $|g|\le\epsilon$ on $[0,\tau]$, put $P=2\mathrm e/\tau$, $\theta=\log 2/\log(2P)$. For $d\ge1$ interpolate at $i\tau/d$, $0\le i\le d$. At 1 the sum of the absolute Lagrange basis values is at most $(d/\tau)^d2^d/d!\le P^d$, since all numerator factors have modulus at most one (and $d!\ge(d/\mathrm e)^d$ by integrating $\log t$). The real interpolation remainder is at most $M2^{-(d+1)}$ by the Cauchy derivative estimate on radius-two disks about $[0,1]$. The same inequality for degree zero follows at the node 0. For $0<\epsilon\le M$, use $d=\lfloor\log(M/\epsilon)/\log(2P)\rfloor$. This proves $|g(1)|\le 2M^{1-\theta}\epsilon^\theta$. The cases $\epsilon=0$ and $\epsilon>M$ follow by the identity theorem and the strip bound, respectively.

Suppose the *real cold* log difference has absolute value at most $E_0$ on that interval. The mean value theorem and (1) allow $\epsilon=e^{2Hq}E_0$. At the target both weights are at least $e^{-2Hq}$, so a second application of the mean value theorem gives
$$
 |\log X(1)-\log Y(1)|\ \le\ 4e^{C_1q} E_0^\theta,\qquad C_1=H(5+\cosh(2\pi)).                    \tag{3}
$$
The right side also bounds the absolute log ratio of the integrals of the two weights against any common positive measure of finite nonzero mass if the cold bound is uniform in the target values. Indeed the resulting pointwise *multiplicative* inequalities integrate in both directions. The holomorphic quantities were the weights themselves. Taking a complex logarithm would require a zero-free region.

## A numerical allowance at a freely chosen fixed side

**PROVED.** Put $a=p.rt/2^{10}>0$. The weight obeys $\mathrm{weight}(R)\ge e^{aR}$ by `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/EffectiveDensityOfAStep.lean:10–14`. In the comparisons below $b$ is a multiple of $8L$. For every aligned $n\ge b$ tile the large torus by sixteen boxes of side $n$. In each coordinate start the intervals at $-b/2$ and $n-b/2$ modulo $2n$. Give every large-torus marked bond its *own* target value and identify the values in each tile with those of a separate small torus. Write $R_b=b/8$. At every site the resulting large field and its own periodic tile field agree on the radius-$R_b$ bond box. Away from the faces this is the identification of coordinates. If a box crosses a face, all its bond sources are within $2R_b+1<b/2$ of the corresponding mid-gap plane (using $b\ge 8L$), so that coordinate cannot be a multiple of $b$. All those bonds have value one in both fields.

For $0\le z\le\tau$, sum (2) over the sites, comparing each site to its own tile. This gives $E_0=C_d(2n)^4 e^{-aR_b}$ for the log difference of $X=w_{2n}$ and $Y=\prod_{i=1}^{16} w_n^{(i)}$. Each side has $q=(2n/b)^4$ changed occurrences. At $z=1$, integrate (3) against the full product Haar on these $q$ coordinates. The integral of $Y$ is exactly $I_A(k,n)^{16}$. Thus at positive depth, on the entire common late tail,
$$
 \boxed{\ |\Delta_A(k,n)|\le 4\exp\!\left[C_1(2n/b)^4\right]
       \left[C_d(2n)^4 e^{-ab/8}\right]^\theta.\ }                    \tag{4}
$$
This comparison allows all of the independent large-torus coordinates to range over SU(2), including combinations in which an arbitrary selection of them lies near $-1$.

**PROVED, order of choices.** Fix $L,(T,y),M,\delta,g_0$ as in row 2338, then its $W'$ and a common late-tail threshold $k_0$ for this fixed $g_0$. These determine $H,C_d,a,\theta,C_1$. Put $\eta=(\theta a/[512(1+C_1)])^{1/4}$. Choose *once*, including the strengthening conditions at (15)–(17) for the sharper result, a finite multiple $b$ of $8L$ at least the scalar threshold of row 2338 (including $L n_0$), at least $16(1+\lceil(W')^{1/100}\rceil)$, and so large that
$$
 \eta b^{1/4}\ge 16L,\qquad
 4(16 C_d\eta^4 b^5)^\theta e^{-3\theta a b/32}\le 1/1000 .       \tag{5}
$$
Such an integer exists by exponential decay. Now take $K=\{k\ge\max(1,k_0)\}$. For **every** aligned side in the finite interval
$$
                  b\le n\le\eta b^{5/4},                              \tag{6}
$$
choose the side freely, before or after selecting an element of $K$. Indeed $C_1(2n/b)^4\le\theta a b/32$ and $(2n)^4\le16\eta^4 b^5$. Equations (4)–(5) give $|\Delta_A|\le1/1000$ for all $k\in K$. The grid has fixed density $b^{-4}$ among sites and has $(n/b)^4$ independent Haar variables. One explicit admissible selection is $n=8bL$, with $(8L)^4$ such variables. Both $8bL$ and $16bL$ are included as choices of the *small* side. More generally membership of $2^s r_0$ in (6) is the condition on the freely chosen exponent for this conclusion. The small side and fine side are divisible by four, and in the explicit example even $n/4$ is a multiple of $bL$. The smaller physical side of the computed fold is $n$. At each side in (6) the scalar obeys $|16\log F_n(1)-\log F_{2n}(1)|\le1/1000$ on precisely the same tail, by `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmter-check-flat-flow.md:84–97,113–117`. For fixed $b$, the exponential prefactor in (4) grows with $n$. Equation (6) is a fixed-side result.

## The connected terms on arbitrarily large sides

**PROVED, a cluster in a box.** Suppose the $j$ changed bond sources lie within sup distance $n/8$ of a site on the small torus. Lift these bonds *once* to the corresponding box on the large torus, calling the two sets $S,\widetilde S$. For the cold-path comparison of $w_n(v_S,1)$ to $w_{2n}(v_{\widetilde S},1)$, center one tile about that site. Its boundary is at least $n/2-2-n/8$ from each mark. Use periodic copies of the identity field as comparison fields for the other fifteen tiles. The argument giving (4) now works with $R=\lfloor n/16\rfloor$ because every crossing box sees only identities. By (2)–(3), writing $W_n(\varnothing)=1$,
$$
 |\log W_n(S)-\log W_{2n}(\widetilde S)|\le
 4e^{C_1j}\big[C_d(2n)^4 e^{-a\lfloor n/16\rfloor}\big]^\theta .          \tag{7}
$$
The same inequality holds for the pointwise log weights over the entire real field on $S$. In particular (7) is the positive-depth, full-Haar single-deletion comparison. For a cover projection $\pi$ the absolute sum of the one-mark discrepancies over $e'\in A_{2n}$ is at most $(2n/b)^4$ times (7) at $j=1$, which tends to zero. Translations of the *full* density, if used, follow from `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/EffectiveDensityOfAStep.lean:230–234` since identity axis permutation, positive signs and integral offset give a torus isometry (`YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/FieldsOnATorus.lean:52–62` and `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/SharesAreACurvatureFamilyProof.lean:72–84`). Product Haar transports with the bonds. The placement count in (7) can also be made mark by mark without any symmetry inference about the bases.

**PROVED, splitting two groups.** On one side let $S=U\sqcup V$ have $j$ marks, both groups nonempty, at minimum torus sup distance $D$ between their sources. For a site $y$ put $s_y=\max(d(y,U),d(y,V))$, and use $R_y=\lfloor s_y/2\rfloor$. Since the sources are distinct and $n\ge 8$, $R_y<s_y$ and $2R_y+2<n$. The farther group is invisible in this box. Apply (2) twice on the same torus, once with the nearer group present and once without it. The site contribution to $\log w(U,V)-\log w(U)-\log w(V)$ on the cold path has magnitude at most $2C_d e^{-aR_y}$. We have $s_y\ge D/2$ by the triangle inequality, and $s_y\ge d(y,U)$. Consequently the sum of these errors is at most $C_2 j e^{-aD/8}$, where one may use
$$
 C_2=2 C_d e^a \sum_{v\in\mathbb Z^4} e^{-a|v|_\infty/4}<\infty.
$$
Indeed one can bound $e^{-a d(y,U)/4}$ by a sum over its individual sources and inject the minimum-displacement representatives for torus sites into $\mathbb Z^4$. Apply (3) to the joint weight and the product of the two separate weights. Product Haar gives the *actual* split-integral estimate
$$
 \left|\log\frac{W_n(U\cup V)}{W_n(U)W_n(V)}\right|
 \le 4 e^{C_1 j}(C_2 j)^\theta e^{-a\theta D/8}.                         \tag{8}
$$
It holds for arbitrary real target values before integration as well. With $U=\{e\},V=\{f\}$, the ratio is exactly $\mathbb E_{P_{k,n}}[Q_eQ_f]/(\mathbb E_{P_{k,n}}Q_e\,\mathbb E_{P_{k,n}}Q_f)$, by (1). This pays a distance-dependent price for two full deletions in the all-pinned ensemble. It permits either sign, including the adjacent-pair test above.

**PROVED, counting after subtraction.** Define
$$
 c_n(S)=\sum_{T\subseteq S}(-1)^{|S|-|T|}\log W_n(T),\qquad
 \Delta_j=16\!\sum_{\substack{S\subseteq A_n\\|S|=j}}c_n(S)
             -\!\sum_{\substack{S'\subseteq A_{2n}\\|S'|=j}}c_{2n}(S').              \tag{9}
$$
Möbius inversion gives $\Delta_A=\sum_{j\ge1}\Delta_j$ exactly on each finite torus. For $j\ge1$, put $t=\lfloor n/(128j)\rfloor$, and join two marked sources at torus distance at most $t$. For a connected $j$-set, lift along a spanning tree starting at a chosen lift of one source. Each tree path has total sup length at most $(j-1)t<n/8$. Every additional edge is consistent since its cycle has total length at most $jt<n$, too short to have nonzero displacement in $n\mathbb Z^4$. Conversely a connected large-torus set projects injectively, since a short path joining coincident projections cannot have a nonzero multiple of $n$ as its displacement in any coordinate. Choosing among the sixteen lifts of a fixed small root gives exactly the sixteen connected preimages of a small set. All are marked because $b\mid n$. Thus (7) bounds the difference for every subset of this matched set, using the same box even for disconnected subsets. Summing its Möbius signs in absolute value costs at most $2^j$.

For a disconnected set choose a nonempty component $U$. Its separation from the complement $V$ exceeds $t$. In (9) subtract $\log W(T\cap U)+\log W(T\cap V)$ from each summand, which sums to zero by cancellation over the nonempty opposite group. Subsets meeting just one group give zero. Equation (8) pays the other summands, on either torus. Bounding placements by the number of ordered lists of sites gives, with constants $C,c>0$ depending only on the construction at $g_0$,
$$
 |\Delta_j|\le C\,(2n)^{4j+4}e^{Cj}\,e^{-c n/j}.                           \tag{10}
$$
To see the constants, the matched part costs at most $16 n^{4j}2^j$ times (7), and the remaining sets cost at most $(16n^{4j}+(2n)^{4j})2^j$ times the right side of (8) at $D\ge t$. The floors cost only fixed factors. This argument pays each fixed order, including *all* pair placements and pairs with large displacement. In fact if $J=\lfloor n^{1/3}\rfloor$, then for all sufficiently large $n$
$$
 \sum_{j\le J}|\Delta_j|\le C' e^{-c' n^{2/3}}.                            \tag{11}
$$
Indeed $(4J+4)\log(2n)+CJ+\log(J+1)=o(n^{2/3})$, while $n/j\ge n^{2/3}$. Choosing instead $J_*=\lfloor\lambda\sqrt{n/\log(2n)}\rfloor$ with any fixed $0<\lambda<\sqrt{c/8}$ in (10) gives a bound $C_\lambda e^{-c_\lambda\sqrt{n\log(2n)}}$ on $\sum_{j\le J_*}|\Delta_j|$ because the leading placement exponent is at most $4\lambda\sqrt{n\log(2n)}$ and the negative exponent is at most $-(c/\lambda)\sqrt{n\log(2n)}$. These estimates hold with the same $b$, all $k\in K$, and unbounded aligned $n$.

## The large-field test inside the integral

**PROVED.** Give just the marked link $e$ a value with angle in $E_\epsilon=(\pi-\epsilon,\pi]$, where $0<\epsilon<\pi/3$. Each incident plaquette has curvature $2\sin(t_e/2)>\sigma$. At $-1$ itself, (1) gives $w_n(-1_e)=\mathbb E_{P_{k,n}} e^{-2h(m_e)_0}$. On the whole cap, whose Haar mass is $p_\epsilon=(2/\pi)\int_{\pi-\epsilon}^\pi\sin^2 t\,dt>0$ by radial surface measure on the unit three-sphere, the contribution lies between $p_\epsilon e^{-2H}$ and $p_\epsilon e^{2H}$. Equation (7) bounds the log ratio of the two cap integrals with the same bound as for unrestricted Haar. This follows by restricting the common integration measure in (3). Equation (8) also applies with caps on either or both links.

**PROVED, direct use of the SA hull price.** Put $r=\lceil x^{1/100}\rceil$, $\nu=p.rt/2^{12}$. The hot lumps $\mathcal H$ throughout the cap consist of the same grid lumps at the corners of the incident hot plaquettes. See `YM4 Lean/YangMills/Construction/HoleBesideASecondHole/CutsLumpsBasesAndContours.lean:37–54` and `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/LumpsOnATorus.lean:44–51`. Every admissible hull $Y$ contains their $2r$-thickening, in particular the source of $e$. For any such $Y$, let $D_q(U,Y,\omega)$ denote its nonnegative SA state weight (here the subscript is the release's state notation), and $\ell_Y=\mathrm{excessLength}(p,r,Y,U)$, which is constant on the cap. Then
$$
 \frac{1}{F_n(1)}\int_{E_\epsilon}du\int D_q(U,Y,\omega)\,d\mu^Y(\omega)
 \le p_\epsilon\exp\!\left[C_\nu |Y|e^{-\nu r/16}
       -x\kappa\sigma^2|\mathcal H|-x\kappa_1\sigma^2\ell_Y\right],        \tag{12}
$$
where $C_\nu=e^\nu\sum_{v\in\mathbb Z^4}e^{-\nu|v|_\infty/4}$. All quantities on the right are uniform in the colour angle on the cap. The constants $\nu,C_\nu,\kappa,\kappa_1,\sigma$ are fixed on $K$, with $y\le x\le W'$.

To prove (12), use `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/EffectiveDensityOfAStep.lean:78–93,118–124,144–146,153–167,175–189,197–210`. Take $P$ to be all the $r$-components of $Y$, whose union is $Y$. The label integral of the product of their $\Phi$'s times the exponential of the $\phi$-sum within distance $<r/4$ of $Y$ has exactly the two negative exponents on the right of (12) as its log upper bound. Zero factors have zero state weight. With all labels replaced, `glueLabel` is just the integration label, as in `YM4 Lean/YangMills/Construction/HullsInEveryVolume/TheArrayPaysItsLumpsProof.lean:49–74`. For an exterior site put $d=d(z,Y)\ge r/4$, $m=\lfloor d/2\rfloor$. We have $m\ge r/64$ since $r\ge2^{16}$, and $2m+2<n$. The field, support and label membership in the box are exactly those of the empty state at the identity. `forget_cold` therefore bounds $|\phi(z)|$ by $e^{-\nu m}$ whenever all component factors are nonzero. Summing the tail as in (8) gives $C_\nu |Y|e^{-\nu r/16}$. The cut action vanishes because the hot link has its source in the omitted region. All internal top bonds are the identity. Taking all lower fields equal to one gives a trial history with zero cost, and every plaquette and block-fit cost is nonnegative. See `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/FieldsOnATorus.lean:94–101` and `YM4 Lean/YangMills/Construction/ColdChainAtEveryLevel/LevelsAndFields.lean:72–82,89–100`. This trial evaluates the infimum in SA's display. The underlying kernel still integrates over all lower fields. Multiply the price and the exterior bound, then integrate in $u$ to get (12). The same proof gives the product of cap masses for several disjoint plaquette stars with every changed link hot, since all their sources lie in $Y$.

**PROVED, matching states before integrating labels.** For one cap mark consider hulls entirely inside the common radius-$\lfloor n/8\rfloor$ box about its source, using that *same* box on both tori. Take $n$ sufficiently large compared with $\lceil(W')^{1/100}\rceil+2^{15}$. The hot grid boxes agree by `lumpOf` because $L\mid n$ makes the grid offsets invariant under subtracting a period and each grid interval has length below $2^{15}$. Thus their thickenings and the admissible localized hulls match. Components agree because distances inside the box are the same. For each matched $Y$, use the measure-preserving bijection of the two product label spaces induced by the bijection of their sites. `one_rule` with center the mark and a radius containing the component (e.g. $\lfloor n/4\rfloor$) gives equality of every $\Phi$, including its zero set. On positive products compare the $\phi$-sums as in (7). In the central tile invoke `forget` for the two matched states. In each other tile compare to the empty identity state using `forget_cold`. No box of radius $\lfloor n/16\rfloor$ crossing a tile face can see a changed link or a hull site. Where a box meets the hull, the sites compared differ in their coordinate representatives by multiples of $n$, hence have `SameBlockPosition`. This gives a multiplicative factor between $e^{-u_n}$ and $e^{u_n}$ for the *normalized* localized-state contributions, with $u_n=(2n)^4e^{-\nu\lfloor n/16\rfloor}$. Sum and integrate over the cap. The expansion has already performed each volume's base average. The measure-preserving identification pairs the integration variables on congruent finite hulls.

For example, let $T_n,T_{2n}$ be the cap masses from the hulls outside this common-box comparison (all masses in units of the respective $F(1)$). If $v_n$ is the right side of (7) at $j=1$, positivity and subtraction of the matched partial sums give
$$
 |T_n-T_{2n}|\le p_\epsilon e^{2H}\{(e^{v_n}-1)+(e^{u_n}-1)\}.
$$
This is a signed control on the remainder for one hot mark, including winding hulls. Its proof uses the full kernel comparison for the total cap integral. Equation (12) bounds the mass on each specified support after integrating its labels.

## The first unpaid interaction

**PROVED, exact remaining term.** At unbounded sides and the fixed spacing of (5), after (11) the first unpaid sum in this representation is
$$
 \mathcal R_{k,n}=16\!\sum_{\substack{S\subseteq A_n\\|S|>J}}c_n(S)
                 -\!\sum_{\substack{S'\subseteq A_{2n}\\|S'|>J}}c_{2n}(S'),\qquad
 \Delta_A=\mathcal R_{k,n}+O(e^{-c'n^{2/3}}).                             \tag{13}
$$
One may replace $J$ by the larger $J_*$ above and the displayed error by $O(e^{-c_\lambda\sqrt{n\log(2n)}})$. In (8) the decay is for a separation between groups. A many-mark connected set can have nearest-neighbor steps of length $b$ throughout. Splitting once gives a factor at scale $b$, while (3) costs $e^{C_1|S|}$. The lump count and excess length in (12) price a specified hot support. A connection through other integrated marks can contribute even when that support is empty. Using an independent pinning law for either factor in a connected average drops those connections.

**PROVED, the insertion that has to be controlled.** Let $P_S$ denote $P_{k,n}$ tilted by $\prod_{i\in S}Q_i/W_n(S)$, and $d_e(S)=\log W_n(S+e)-\log W_n(S)$. For distinct $e,f\notin S$,
$$
 d_e(S+f)-d_e(S)=\log\frac{\mathbb E_{P_S}Q_eQ_f}
 {\mathbb E_{P_S}Q_e\,\mathbb E_{P_S}Q_f}.                              \tag{14}
$$
For $m=|S|+2$ the present calculation bounds the absolute value by $16e^{C_1m}(C_2m)^\theta\exp[-a\theta d(e,f)/(16m)]$. To see this, graph $S+e+f$ with edges of length at most $d(e,f)/(2m)$. The component of $e$ excludes $f$ by the triangle inequality. Split off that component in all four log weights in (14) using (8). The four separated log sums cancel. This includes an arbitrary **fixed number** of earlier deletions. For a second disjoint set $B$ the extra interaction is exactly $\log[W(A\cup B)/(W(A)W(B))]$, a sum of (14) obtained by telescoping successively in $A$ and $B$. Its two-volume difference enters with its own sign.

**PROVED implication, open hypothesis.** A cutoff- and background-uniform bound $|d_e(S+f)-d_e(S)|\le C e^{-\gamma d(e,f)}$ for all subsets of the grid would suffice for (13). The corresponding estimate on the enlarged grid would justify a second set of distinct-source links. To verify sufficiency, give the grid independent continuous uniform ranks and write $\log W_n(A_n)=\sum_e\mathbb E[d_e(S_{<e})]$ by telescoping in rank order. Truncate the preceding set about each $e$ at $R=\lceil (12/\gamma)\log n\rceil$. Removing more distant links changes each expectation by at most $C' e^{-\gamma R/2}$, by the lattice shell sum. Couple just the ranks in the two corresponding rooted balls. They now select the same relative subset in the ball. Twice (7) controls the two local insertion logs by $8e^{C_1((2R+1)^4+1)}[C_d(2n)^4e^{-a\lfloor n/16\rfloor}]^\theta$, since eventually $R<n/8$. Both errors still tend to zero after multiplying by $(2n/b)^4$. This argument identifies a sufficient *pair estimate under deletions* independent of the volume-fold target. The proved bound just above depends on $m$, so it does not give that hypothesis for a growing background.

## Integrating the cold backgrounds before continuation

**PROVED, a sharper fixed-side window.** The exponential in the *spacing* in (4) came from a pointwise comparison across seams. On the short real interpolation interval the two-volume comparison of the *averages* decays exponentially in the *side*. This also yields an estimate for two unrestricted insertions in a background with arbitrarily many independently averaged cold outputs.

For $0\le t\le\tau$, use independent probability reference laws on the marked coordinates and the maps $v\mapsto v(t)$ above. Point masses and Haar are allowed. Write $L_n=\log w_n$ on these fields, keeping other bonds pinned. Changing the value of one coordinate $e$ with all others fixed changes $L_n$ by at most $2H$, since the extra last-step exponential lies between $e^{-2H}$ and $e^{2H}$ before taking its expectation in the old field's law. For any four choices at $e\ne f$, the mixed difference in $L_n$ is bounded by
$$
                       T_{ef}=C_2 e^{-a d(e,f)/8}.                      \tag{15}
$$
Indeed the site argument for (8) works with any common background on all other marks. Make the two comparisons changing only the farther coordinate, for each of the two choices at the nearer one. All four fields are cold. Sum the site bounds with $U=\{e\}$, $V=\{f\}$. These bounds also work when different sites have different interpolation parameters in $[0,\tau]$.

In the Gibbs law with positive weight $e^{L_n}$ on a set $S$ of free coordinates, changing only coordinate $j$ changes the one-site conditional law at $i\ne j$ in total variation by at most $c_{ij}=e^{T_{ij}}-1$. Indeed the oscillation over $v_i$ of the unnormalized log likelihood ratio is at most $T_{ij}$, so the normalized likelihood ratio lies between $e^{-T_{ij}}$ and $e^{T_{ij}}$. Take $c_{ii}=0$, $\gamma=a/16$, $A_0=e^{C_2}-1$. Convexity gives $c_{ij}\le A_0 e^{-2\gamma d(i,j)}$. Impose in the original choice of $b$ the construction-only condition
$$
          A_0\sum_{u\in\mathbb Z^4\setminus\{0\}}e^{-\gamma b|u|_\infty}\le1/2.
$$
Minimum-displacement representatives of the mark grid are multiples of $b$, so every weighted row sum $\sum_j c_{ij}e^{\gamma d(i,j)}$ is at most $1/2$, on either torus.

Fix two boundary values at $f\notin S$, with $e$ pinned at one, and denote the corresponding Gibbs laws on $S$ by $\mu,\mu'$. Couple a random-site heat-bath update on the two laws by their common conditional density (the minimum of the two densities), using the residual laws otherwise. Start from their product, so each marginal stays stationary. If $p_i$ is the disagreement probability at site $i$, its value after an update conditional on choosing $i$ is at most $c_{if}+\sum_{j\in S}c_{ij}p_j$ by changing the differing coordinates successively. Thus the maximum of $e^{\gamma d(i,f)}p_i$ after an unconditional update is at most $(1-1/(2|S|))$ times its previous maximum plus $A_0/|S|$. Iteration gives limiting upper bounds $2A_0 e^{-\gamma d(i,f)}$ on the disagreement probabilities. This uses finite-volume iterations and requires no limiting coupling. Empty $S$ needs no update.

At fixed $v_f$ consider $G_e=\int\exp[L_n(v_e,S,v_f)-L_n(1,S,v_f)]\,d\lambda_e$, where $S$ in these arguments denotes the background values. Its mean under the background Gibbs law is the insertion ratio. The range of $G_e$ lies in $[e^{-2H},e^{2H}]$, and its oscillation at $i\in S$ or $i=f$ is at most $e^{2H}T_{ei}$, by (15) and the real mean value theorem. Comparing its two means with the updates above, and then taking logs, costs at most
$$
 e^{4H}\Big[T_{ef}+2A_0\sum_{i\in S}T_{ei}e^{-\gamma d(i,f)}\Big]
 \le C_4 e^{-\gamma d(e,f)}.                                           \tag{16}
$$
For the last inequality use $d(i,f)\ge d(e,f)-d(e,i)$ and sum $e^{-\gamma d(e,i)}$ on the lattice. All constants are uniform in $S,k,n,t$. Fixed endpoint choices at $e$ follow by taking point measures. Integrating $f$ gives a convex combination of its fixed-value insertion ratios, weighted by their positive background partition functions. This proves the same bound for (14) in the cold restricted system.

In particular keep any number of background coordinates in $S$ under fixed real cold reference laws as above. Take the two distinguished coordinates along their complex paths and divide out the baseline partition function of that cold background. This gives (1) under the positive probability law obtained by integrating and tilting by the background, with strip and lower bounds involving only the distinguished coordinates. On the real cold segment (16) compares their joint ratio to the product of their singleton ratios. Apply (3) with $q=2$. The connected log for two **full-Haar** insertions in this extensive cold background consequently has magnitude at most $4e^{2C_1}C_4^\theta e^{-\theta\gamma d(e,f)}$. The pointwise comparison includes both distinguished coordinates at $-1$, and it persists upon restricting either Haar measure to the cap. These background laws have support on the short real arcs $v(t)$, $0\le t\le\tau$. They retain the complete finer-field integral.

Now let $I_A(k,n;t)$ denote the average with all marks drawn independently from Haar and mapped to $v(t)$. For its log use the rank telescoping preceding (15). For $t\in[0,\tau]$ truncate the preceding set at radius $R=\lfloor n/16\rfloor$. Equation (16) bounds the omitted terms per root by $C'e^{-\gamma R/2}$ on each torus. Couple the ranks in the two rooted balls. The cold box comparison in the proof of (7), *before* (3), bounds the log ratio of the integrals on the matching selected set by $C_d(2n)^4 e^{-a\lfloor n/16\rfloor}$, irrespective of its cardinality. Apply it with and without the root. After summing over all large roots there are constants $C_5,\alpha>0$, depending only on the construction and $g_0$, such that
$$
 |16\log I_A(k,n;t)-\log I_A(k,2n;t)|\le C_5 n^8 e^{-\alpha n},\qquad 0\le t\le\tau.
$$
For example $\alpha=\min(\gamma/32,a/16)$ works after absorbing the floors, and $C_5$ can be taken independent of every $b$ satisfying the weighted-row condition. For all real target values the Haar-angle choice of axes above is measurable, including the fixed choice at central endpoints. The averages defining $I_A(k,2n;z)$ and $I_A(k,n;z)^{16}$ are entire by the same strip domination as in (1), with at most $q=(2n/b)^4$ occurrences each. Their positive upper and lower bounds on the real axis also survive averaging. Apply the interpolation proof of (3) to the *difference of these two entire averaged weights*. This yields
$$
  |\Delta_A(k,n)|\le 4e^{C_1(2n/b)^4}(C_5 n^8 e^{-\alpha n})^\theta.       \tag{17}
$$
In the single choice of $b$ in (5), additionally take $b$ large enough that $4C_5^\theta u^{8\theta} e^{-\theta\alpha u/2}\le1/1000$ for every real $u\ge b$. Put $\eta_1=(\theta\alpha/[32(1+C_1)])^{1/3}$, and require $\eta_1 b^{1/3}\ge16L$. These requirements, like the weighted-row condition, use no physical side, dyadic exponent or particular cutoff. Then **every aligned $b\le n\le\eta_1 b^{4/3}$** satisfies the full-Haar allowance on $K$, as $C_1(2n/b)^4\le\theta\alpha n/2$. The same scalar allowance applies throughout. The explicit example $n=8bL$ works for both proofs. The price in (17) still grows with the number of unrestricted coordinates, so it leaves (13) open for unbounded $n$ at this fixed spacing.

**PROVED on unbounded sides, unrestricted marks.** A consequence of the same comparison is an actual partial-Haar pressure bound for up to a linear number of arbitrary marks. Let $S_n\subseteq A_n$ be any set of $m_n$ sources and take $S_{2n}=\pi^{-1}(S_n)$, giving $16m_n$ independently integrated bonds. Keep everything else pinned. The rank and heat-bath proof through (16) applies verbatim to these subsets: removing vertices decreases the weighted row sums, and the rooted reference laws agree under the cover. Thus (17) holds with $(2n/b)^4$ replaced by $16m_n$, with the same $C_5,\alpha$. In particular, for the fixed positive number $\rho=\theta\alpha/[32(1+C_1)]$, one has uniformly on $K$ and all aligned $n$
$$
 m_n\le\rho n\quad\Longrightarrow\quad
 |16\log W_n(S_n)-\log W_{2n}(\pi^{-1}S_n)|
 \le 4 C_5^\theta n^{8\theta} e^{-\theta\alpha n/2}.
$$
This permits any positions in the grid and all SU(2) values, independently in each lifted set. For example the number of unrestricted marks can grow linearly with the physical side at fixed $b$. The prescribed set $A_n$ grows as the fourth power.

The same conclusion up to constants holds if the other marked outputs are averaged with independent laws on the short cold arcs, matched under projection. Keep those laws real throughout the continuation. Divide each entire weight by its own integral at $z=0$ with the $m_n$ distinguished coordinates pinned. It then has the strip and real bounds of (3) with at most $16m_n$ changed occurrences. Both the log fold on $[0,\tau]$ and its value at zero have the preceding $C_5n^8e^{-\alpha n}$ bound by (16) and rank comparison. The log fold of the normalized weights on that interval is bounded by twice this quantity. Apply (3) and add back the baseline fold. This yields
$$
 C_5 n^8e^{-\alpha n}+4e^{16C_1m_n}(2C_5 n^8 e^{-\alpha n})^\theta
$$
as an absolute bound for the mixed integral's fold. The extensive cold reference laws are optional in this corollary.

## Pressure accounting and verification

**PROVED.** With $Z_n=Z_{\beta_k}(nL^k)$, define $B_A=Z_n/(F_n(1)I_A(k,n))$. The mass identity is `YM4 Lean/YangMills/Construction/FreeEnergiesOfTheFlow/MassOfTheFlow.lean:7–12`, exported by `YM4 Lean/YangMills/Construction/TheStatementsProvedTogether/FromSimilarityCarriesTheInfiniteLatticeProof.lean:107–108`. For $\delta f=16 f(n)-f(2n)$,
$$
 \delta\log Z=\delta\log F(1)+\Delta_A+\delta\log B_A.
$$
Throughout both fixed-side ranges from (6) and (17), on the same $K$, the first two terms together are at most $2/1000$. The additional upper bound needed there on $\delta\log B_A$ is $8/1000$ for the sufficient $1/100$ entrance. For the stipulated winding control $2-c(U_\gamma)$, every sampled configuration has value one, since $\gamma$ uses direction one. In full product Haar its simple winding product is Haar (integrate one of its links), so its integral is two. Hence $\Delta_A=0$ while $\delta\log B_A=15\log 2$. The calculation leaves the Maxwell or weak-U(1) massless modes, SU(2) coexistence examples, and unseen neutral spectators outside its scope.

**CITED, other insertion estimates checked for scope.** The October cut comparison leaves a covariance of conditional means in its own ensemble. Row 2334's graph estimate concerns bare Wilson path observations under the stationary slice law. Row 2065 freezes straight path products in a comparison between cutoffs. Row 1463 identifies the change in the finer-field law caused by a cold restriction. None supplies (14) uniformly in the deletion background. See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmten-pinned-cuts.md:230–252`, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtep-check-crux-carbon.md:59–90`, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-uvrate-astra62.md:311–338` and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-crux-direction-fable-check-astra62.md:57–77`. For the pointwise kernel range see `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-k2-tool-design-check-astra62.md:125–141`.

**CHECKED by Codex.** The definitions and exporting theorems cited above were read at the specified release commit. The proofs here are analytic hand proofs. The sandbox denied the SSH connection at the pre-launch memory check, so no new Lean job ran and there is no new axiom output. The initial wrapper could not change the process priority or install a data-segment limit. The replay verified the inherited nice value of 15, both BLAS thread variables at one, and peak RSS of 15,106,048 bytes. Its values match the first quadrature run. The numerical check enters none of the inequalities.

**CITED kernel receipts.** Row 2343's archived Lean 4.36.0 output below concerns the volume ratio, the side-four incidences, and the integer slope arithmetic. The new analytic comparisons have no kernel receipt. Source `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmteu-check-coarse-links/coarselinks.out:1,5–8,12`.

```text
'CoarseLinks.volume_ratio' depends on axioms: [propext]
'CoarseLinks.six_plaquettes' does not depend on any axioms
'CoarseLinks.six_plaquettes'' does not depend on any axioms
'CoarseLinks.one_shared' does not depend on any axioms
'CoarseLinks.eleven_total' does not depend on any axioms
'CoarseLinks.connected_slope' does not depend on any axioms
```

RESULT: PROVED $|\Delta_A(k,n)|\le1/1000$ and row 2338's scalar allowance on the same common tail for every aligned $b\le n\le\eta_1 b^{4/3}$, including $n=8bL$ with $(8L)^4$ independent full-Haar links. On unbounded sides the fold tends to zero for up to $\rho n$ unrestricted marks with all others pinned. For the full fixed-density grid the terms through $J_*$ are paid, and the first unpaid term is the signed higher-order sum (13). A background-uniform spatial estimate on the tilted pair interaction (14) would pay it. The physical complement retains its $8/1000$ obligation.
