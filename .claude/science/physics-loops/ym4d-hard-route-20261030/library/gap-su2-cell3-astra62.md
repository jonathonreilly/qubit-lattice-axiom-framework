## Repo search

**CITED.** Row 1805, SU2 rung S1, at `14abcb149`. The lead's November digest covers main and four YM4D PRs. It has no row-specific hit. The target-specific prior file is absent. TWO-PER treats a coupling derivative, WMIX-SLICE treats a whole slice, and row 1787 owns the separate order estimate for bare staples. [Lead's search](prior/repo-search-2026-11-08.md) · [Registry](open-registry.md) · [SU2 ladder](ladders/SU2.md)

**CITED.** On main (`8b11ae2bb`), `lg1.md`, Lemmas 3–4, gives reflection positivity and chessboard bounds. The common envelope in `in1.md` 175–195 is an open input. I checked PR 10114's `MASS_GAP_LOCAL_BLOCK_ASTRA.md` 106–149 (one time step for a bare loop), `ROUGH.md` 390–414 (a count given a majorant) and `LOCOP.md` 51–70 (an embedded support). Grok's H′ on PR 10133 assumes entry into a contracting law. Grok's PR 10134, `upper-chain.md` 478–492, controls shifts of insertions on one torus. PRs 10141 and 10144 identify their copies as snapshots. None of these passages estimates this class across periods. [Main, Lemmas 3–4](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/8b11ae2bb95e641494fe75ed83d108ee712fa3a9/research/ym4d/library/lg1.md#L89)

**CITED.** The closest local results are row 1784 (8), (17) and row 1797 (3), (14). Check 1802 shows why row 1797's two-state examples fail as Wilson laws. Row 1155 (27), (32) already reconstructs centre signs in a time collar. Row 1157 integrates signs subject to a global class condition. Row 1801 counts connected sets of bare faces. Below I adapt Mack and Petkova's centre variables and row 1155's switch to the boundary of the flowed cell. [Check 1790](gap-su2-cell-astra62-check-opus.md) · [Check 1802](gap-su2-cell2-astra62-check-opus.md) · [Row 1155](gap-solve7-astra62.md#L461) · [Check 1156](gap-solve7-check-opus.md#L195) · [Row 1157](gap-solve8-astra62.md#L257) · [Row 1801](gap-su2-sheets-fable.md#L56)

## Work plan

Read the rung and both previous attempts. Test the actual zero class against the Wilson support, angular and energy bounds. Price the remaining signed response on the two pairs of boxes with the same cutoffs and constants.

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, give the Wilson conditional law, its embedded-window identity CC2, and the slab chessboard inequality AM6. The index and its neighbouring rows lead to the passages below at `31a47c543775`. CA-I's free-current theorem requires separate admission of its background. Here the local integral is the bare Wilson integral in CC2. Row 1797 (1)–(4) supplies the versions of the face estimates with electric cuts. [Conditional law](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2094) · [CC2](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L24426) · [AM6](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2885) · [CA-I, scope](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L49495)

## Which class the upper tests measure

**CITED.** Fix the release parameters $L,M,g_0$, then $r>0$ and integers $v\ge8$, $j\ge1$, before $K$. Require $s=rL^K$ integral at late cutoffs and $\ell=2048rv\in1024\mathbb N$. Put $m=512v$, $V=m^{d-1}v$, $V'=2^dV$, $h=\log(625/457)$. The pairs on mesh $2r$ are $(m,v),(m,2v)$ and $(2m,2v),(2m,4v)$. Use the original least-root $\beta_K$ on all four. Each neutral mean divides the sum of cut integrals by the sum of their masses. The entrance test is $1/4\le\mathbb E[1-c(U_p)]\le3/4$ for the unmarked four-link square at mesh $r$. S1 requires the bounds together on an unbounded common set of original cutoffs, for every specified cube and its aligned half. The estimates below hold on all sufficiently late cutoffs at fixed admissible parameters, with the same numerical $\beta_K$ for the twins. [Row 1779](gap-purity-direction2-astra62.md#L62)

**CITED.** Write $F=(1-Qc(W_{\partial x}))/2$, $Q=81/256$, $J_0=1-C_x$, $J_1=C_x$. It is the joint mean $b_0=\mathbb E[J_0F]$ that enters the zero-class log. At fixed mesh the total cost is $A=|H_0|+|H_1|$. Thus a lower bound on $|H_0|$ alone can reject the absolute test. An upper bound on it alone leaves $|H_1|$ to pay. Check 1800 established the limitation of LOW at $(\beta,\delta)=(2,1/4)$ for a bare mark. Its Haar calculation supplies no estimate on the two period means of the flowed mark. The choice of zero class as the main contribution is **ARGUED**. The same distinction holds with cosine on the circle and with seven outer staples in five dimensions. [Row 1779, (2)–(4)](gap-purity-direction2-astra62.md) · [Row 1794, §6](gap-su2-wells-fable.md) · [Check 1800](gap-su2-wells-fable-check-astra62.md)

Here $c=\operatorname{ReTr}/2$ on SU(2) and $c=\cos\theta$ on U(1). Each mesh link is the product on a straight fine path after row 1779's local version of Martin Lüscher's Wilson flow. $C_x=1$ requires all eight outer staple sums on the spatial square to have norm at most $(2d-3)/8$. The requested tests are $A(2v)\le A(v)/2$ and $A(2v)\le h/8$. [Flow, mark and tests](gap-purity-direction2-astra62.md#L62)

## A positive lower bound for the zero-class mean

**PROVED.** At each of the four periods and sides, for the original flowed mark,

$$
 k=2(d-2),\qquad \Pr(C_x=0)\ge 1/k,\qquad
 b_0\ge \frac{175}{512k}.                                      \tag{1}
$$

Take the mesh link from $0$ to $r e_1$. It has $k$ spatial staples $T_a$ and two temporal staples with sum $Y$. Orient all staples as this link. Each is a unit vector in quaternion or complex coordinates. Write $S=Y+\sum_a T_a$ and $z=|S|$. For each spatial axis $j\ne1$, take the two squares spanned by $2r e_1$ and $\pm2r e_j$ from the origin. Their anchors lie on the $2r$ mesh. In each square just one of the faces for $T_a$ is inside at the fixed link. The outer sum there is $S-T_a$. Translations, spatial axis symmetries and covariance of the free-box flow give every square the original mark probability. The neutral cut sum preserves these symmetries.

Suppose all $k$ squares pass. Then $|S-T_a|\le\rho=(2d-3)/8$ for every $a$. Squaring and summing gives

$$
 k(z^2+1-\rho^2)\le 2\langle S,S-Y\rangle\le 2z^2+4z.
$$

The minimum over $z\ge0$ of $(k-2)z^2-4z+k(1-\rho^2)$ is $k(1-\rho^2)-4/(k-2)$. It equals $7/16$ in 4D and $13/32$ in 5D. Hence at least one of the squares fails in each configuration. Average their failure indicators. Row 1779 (2) gives $F\ge175/512$, which proves the mean bound. Equivalently, one may average $J_0F$ over this fixed family *before* taking either period mean. The averaged read lies in $[175/(512k),337/512]$ pointwise and has mean $b_0$. This removes the constant lower endpoint from the period contrast.

In 4D compact U(1) the same calculation in the complex plane gives $k=4$. In 5D SU(2) it gives $k=6$. For both twins and the target the separate means of the zero class stay macroscopic, even without the calibration interval. Equation (1) supplies a probability bound at each period. Equal period means would still give exactly zero signed cost.

## Centre signs in the Wilson integral

**PROVED.** Only a shell of fixed width in fine links is needed to integrate the signs for this comparison. Put $D_R=[-R,R]^d$ in the fine covering lattice, $R=6s$, and let $\Sigma=\partial D_R$. Take the closed cubical shell $U=D_{R+w}\setminus\operatorname{int}D_{R-w}$, with all its cells, for an integer $1\le w\le s$. Its side fits the shortest fine period $2sv$ for $v\ge8$. Move the closing seam outside it and its interior. Write $Y_i=k^{-1}\sum_a J_{i,a}F_a$ for the average in the proof of (1). With the selected link starting at the origin, its test squares lie in $D_{2s}$. The outer staples use at most one more mesh edge in each coordinate. Their fine flow boxes extend by $s$ more. Thus $D_{4s}$ contains the full read. Let $g_i(\xi)$ be the Wilson mean of $Y_i$ in $D_R$ given its tangential boundary links $\xi$. It uses the same finite integral at each period.

For each link in $U$ keep its class modulo the two signs. Call these data $y$. In SU(2) they are SO(3) links. On the circle use $e^{2i\theta}$. Sum over all lifts in $U$, with weight $\exp(\beta_K\sum_{p\subset U}c_p)$ and free signs on both walls of $U$. Define $\Phi_i(y)$ as the normalized mean of $g_i$ of the lifted links on $\Sigma$. This finite sum and inside integral specify the same function for both periods, without a fit or an exterior partition function.

Let $q_-=175/512$, $q_+=337/512$. The two pointwise ranges for $Y_i$ are contained in $I_0=[q_-/k,q_+]$ and $I_1=[0,(1-1/k)q_+]$. Write $R_i=\operatorname{length}(I_i)$. For the $q$ distinct mesh edges needed by the family, (8) of row 1784 gives the common lower measure $\omega_K H^{\otimes q}$ for their transports given the fine boundary. Here $H$ is normalized Haar and $\omega_K$ is the explicit constant in that equation. Every $g_i(\xi)$, and hence every $\Phi_i$, is in $\omega_K\int Y_i\,dH^{\otimes q}+(1-\omega_K)I_i$. This also follows at a prescribed boundary by applying the pivot proof of (8) inside $D_R$. Write $R'_i=(1-\omega_K)R_i$ for this range length. [Row 1784, (8)](gap-su2-cell-astra62.md#L30)

Let $\nu_t$ be the actual marginal of $y$ on a box with time period $t$. Put $g=\dim G$, $D=10(d-2)$, and $N_\Sigma=\binom d2(12s)^2[(12s+1)^{d-2}-(12s-1)^{d-2}]$, the number of faces of $\Sigma$. For $u_K=eD\,4^g e^{-3\beta_K/4}<1$, the estimate is

$$
 \left|b_i(t)-\int\Phi_i\,d\nu_t\right|\le R'_i E_{K,w},\qquad
 E_{K,w}=\min\{1,\,2^{d-1}N_\Sigma u_K^{w}/(1-u_K)\}.             \tag{2}
$$

To prove it, draw a true Wilson field and a free lift of its quotient shell by the rule above. The relative link signs form a one-cochain over $\mathbb F_2$. Its coboundary has support $B$ on faces of the shell. Join faces in a common elementary three-cube. The degree is at most $D$, since a face belongs to at most $2(d-2)$ such cubes and each has five other faces. Every connected component of $B$ is itself a cocycle. A three-cube meets only one component if it meets any. Its total parity is even.

The shell retracts radially to a cube boundary, a sphere of dimension $d-1$. In dimensions four and five its second cohomology vanishes, so each component is a coboundary on the shell. The sphere has one zero-cell and one top cell in its usual CW structure, which gives this cohomology directly. For any prescribed exact support $S\subset B$, correct its faces in the free copy by a link sign with that coboundary. The change is injective at fixed true field. The original weight divided by the corrected weight is $\exp(-2\beta_K\sum_{p\in S}c_p)$. Each trace here is that of the true field. The probability that $S\subset B$ given that field is at most the minimum of one and this ratio. Use $\min(1,z)\le z^{3/8}$ and the mixed-face moment of row 1797 (4). It follows that

$$
 \Pr(S\subset B)\le 2^{d-1}(4^g e^{-3\beta_K/4})^{|S|}             \tag{3}
$$

for any *prescribed* coboundary support $S$. This is row 1155's erasure with the stronger neutral chessboard moment. A component meeting a face of $\Sigma$ and a face on either wall contains at least $w$ faces, since adjacent face centres differ by at most one in sup norm. For each root there are at most $(eD)^{n-1}$ connected sets of $n$ faces by COUNT. Sum (3) over the entire exact supports with $n\ge w$ and the $N_\Sigma$ roots. This gives $E_{K,w}$ for the probability of a crossing. [Mixed-face moment and cut removal](gap-su2-cell2-astra62.md#L96) · [Free-lift erasure](gap-solve7-astra62.md#L465)

Off the crossing event take the union of the components meeting $\Sigma$. Choose a sign cochain with this coboundary. Its restriction to each wall is closed, since the union has no face there. Each wall is simply connected, so these restrictions are vertex coboundaries. Extend the two vertex functions to the shell and subtract their coboundary. The resulting link cochain is zero on both walls. Select it in a fixed order from the finite choices, using only $B$. Apply it to both lifts. This is an involution. On each changed face the two traces are exchanged. The full Wilson weight times the open weight is preserved, including its normalizers, because all quotient data and the fine links outside the shell are fixed. Use the identity map on the crossing event. On $\Sigma$ the transformed true lift and the original free lift now differ by a flat sign cochain. On this sphere it is a vertex gauge. The inside integral $g_i$ respects that gauge. Thus the two means agree on the good event after the change of variables. On the crossing event their difference costs at most $R'_i$. This proves (2).

**Size and twins.** Fix $w=22$ before $K$. On the given trajectory $\beta_K\ge (4/11)\log s$ eventually. The face count is $O_d(s^{d-1})$. Thus $E_{K,22}=O(s^{-3})$ in 4D and $O(s^{-2})$ in 5D. In 4D U(1) use $D=20$, $g=1$, and three independent half-turn cut bits. In 4D SU(2) use $D=20$, $g=3$. In 5D SU(2) use $D=30$, $g=3$, and four cut bits. The argument uses the common two-element central subgroup and cubic geometry. It controls the error of integrating signs for all three laws. The distribution $\nu_t$ of the remaining links still depends on the period. [Original-cutoff slope and twin convention](gap-su2-cell2-astra62.md#L132)

This also controls the normalized class-zero mean. Set $p_t=\Pr_t(C_x=0)$ and apply the same construction to the average of $J_{0,a}$ alone. Call its reconstructed mean $\widehat p_t$ and write $\widehat b_{0,t}=\int\Phi_0\,d\nu_t$. Both probabilities are at least $1/k$ by the pointwise family bound. The construction preserves $q_-\widehat p_t\le\widehat b_{0,t}\le q_+\widehat p_t$. Hence

$$
 \left|\mathbb E_t[F\mid C_x=0]-\frac{\widehat b_{0,t}}{\widehat p_t}\right|
 \le k\,[R'_0+q_+(1-\omega_K)(1-1/k)]E_{K,w}.
$$

Indeed $p_t$ times the left side is at most $|b_{0,t}-\widehat b_{0,t}|+q_+|p_t-\widehat p_t|$. The joint mean $b_{0,t}=p_t\mathbb E_t[F\mid C_x=0]$ is still the input to $H_0$ in all three laws.

## Which continuous data survive the face tests

**PROVED.** The bounds on fine faces apply even in the zero class. The density of the law conditioned on $C_x=0$ relative to the original law is at most $k$ by (1). For the law weighted by $J_0F/b_0$ the bound is $kq_+/q_-$. Thus at all four sizes and periods one can charge the probability of any discarded bare-face event under the actual zero-class law. In particular, for a set $S$ of $N$ distinct middle-boundary faces in one orientation, (14a) of row 1784, proved in row 1797, discards

$$
 \left|\frac{\beta_K}{N}\sum_{p\in S}(1-c_p)-g/d\right|\ge
                  [\log(2+\beta_K)]^{-1/4}
$$

at a cost at most $(kq_+/q_-)2^d\exp[-cN/\sqrt{\log(2+\beta_K)}]$ in the weighted law. It is the **true signed fundamental trace** which enters this energy. The quotient retains $|c_p|$. The centres $g/d$ are $3/4$, $1/4$ and $3/5$ in the target and the two twins. [Row 1797, (1)–(3)](gap-su2-cell2-astra62.md)

**PROVED.** A continuous thickening of a constant-curvature example still fails a Wilson test if it keeps three quarters of the quotient face angles near one profile. Here is a quantitative version, including in the zero class. Fix a profile of $N$ target angles in $[0,\pi/2]$, one for each prescribed face. A hit means $\arccos |c_p|$ belongs to its prescribed interval of length at most $w_0/\sqrt{1+2(d-1)\beta_K}$. Write $k_f=2(d-1)$, $D_0=k_f(1+3k_f)$. There is a fixed $w_0>0$ such that

$$
 \Pr\{\#\text{hits}\ge3N/4\}\le (16/27)^{N/(4D_0)}.               \tag{4a}
$$

Assign each face a pivot edge. Give two faces different colours when their pivots coincide or share a plaquette. At most $1+3k_f$ edges equal or share a plaquette with one pivot. At most $k_f$ faces have any given pivot. Greedy colouring thus takes at most $D_0$ colours. In one colour, given the other links and the cut, the pivots are independent. Each tested fundamental angle has density at most $C\sqrt{1+k_f\beta_K}$ by the Wilson one-link estimate used for (17) of row 1784. Folding to the quotient angle uses at most two intervals. Choose $2Cw_0\le1/2$. The conditional hit chance is then at most $1/2$ for each pivot. If $X_j$ counts hits in colour $j$ on $n_j$ faces, $\mathbb E3^{X_j}\le 2^{n_j}$. Hölder over $D_0$ colours gives $\mathbb E3^{\sum_j X_j/D_0}\le 2^{N/D_0}$. Markov gives (4a). No conditioning on a mark is needed for the pivot independence. Multiply the final bound by $kq_+/q_-$ to pass to the mark-weighted law.

The bound survives a union over $\exp(o(N))$ predetermined profiles. To test an unknown common angle, use grid centres spaced by half the stated width. Angles within one quarter of that width of one value all fit in a single grid interval. There are $O(1+\sqrt{\beta_K})$ intervals, negligible for a full orientation of $\Sigma$. A proposed comparison can have full support and the right four energy means and still violate (4a) if it keeps fixed positive mass on those profiles. The circle uses $D_0=114$ as in 4D SU(2). Five-dimensional SU(2) uses $D_0=200$. [Row 1784, (17)](gap-su2-cell-astra62.md#L185)

**CITED and applied to class zero.** Random angles in a common local circle still fail a Wilson test in SU(2). On a time facet take the forward $12$ and $13$ fine plaquettes $P,Q$ at each of $N$ bases spaced five links apart. One can take $N$ of order $s^{d-1}$. Put $u_1=\operatorname{Im}P$, $u_2=\operatorname{Im}Q$ and $h_e=\min_{|n|=1}\max_{j=1,2}|u_j\times n|$. This number respects vertex gauge changes and independent centre signs. The two-plaquette estimate in the earlier twist work gives $\Pr(h_e<a/\sqrt{1+k_f\beta_K}\mid\text{other links, cut})\le C a^2$ when the two private pivots are free. Take $a\le1/4$ with $Ca^2\le1/4$. One can choose the two parallel pivots opposite the common edge. No plaquette contains any two of the selected pivots, so the separated pairs are independent given the other links. For the count $X$ of such small values, $\mathbb E3^X\le(3/2)^N$. Thus $\Pr(X\ge N/2)\le(\sqrt3/2)^N$. The class-zero weight costs at most $kq_+/q_-$ as above. The proof of the cited estimate reads $|h|\le k_f\beta_K$ for the one-link tilt, so it also applies with eight staples in 5D. In the 4D circle all plaquette axes are parallel and $h_e=0$. The two SU(2) laws show colour spread at each period. Its sign in a difference of periods is still unknown. [Two-plaquette estimate (3)](gap-solve18-astra62.md#L47) · [One-link tube estimate](gap-crux2-astra62.md#L55)

## A signed test on the quotient shell

**PROVED.** Take the following observations together. The period contrast is $o(1)$ uniformly over functions of these data whose absolute value is at most one.

1. Read every **bare straight** quotient transport on a cubical grid of the middle boundary $\Sigma$. Choose its spacing $p_K$ in fine links between $(1+\log s)^3$ and $L(1+\log s)^3$, dividing $s$. For example take the first power of $L$ at least $(1+\log s)^3$. It divides $s=s_{K_*}L^{K-K_*}$ for all sufficiently late $K$, with $s_{K_*}$ integral. The physical grid spacing tends to zero.
2. For each orientation take all its $N$ faces on $\Sigma$. Record whether $\overline Y=\beta_K N^{-1}\sum(1-|c_p|)$ is within $2\varepsilon_K$ of $g/d$, where $\varepsilon_K=[\log(2+\beta_K)]^{-1/4}$. Report a profile in any prescribed bank of $\exp(o(N))$ profiles only if at least $3N/4$ faces hit in (4a). For SU(2) report whether at least half of the separated pairs fail the colour test. For U(1) the colour report has the fixed value “parallel”. On an exceptional report one may reveal the whole quotient shell.

For the first observation, use the conditional integration of row 1145 (1)–(3). Delete the first and last link from the list of pivots on each straight segment. All remaining pivot links belong to distinct paths or positions with no common plaquette between any two pivots. Given the other links and the cut, the products are independent. For a pivot tilt of strength $b\le k_f\beta_K$ its Fourier multipliers, up to translations, are products of the adjacent Bessel ratios $I_{j+1}(b)/I_j(b)$. These start at $j=1$ for SU(2) and at $j=0$ on the circle. For clarity, each ratio is the mean $m_j$ of $z$ under the weight $e^{bz}(1-z^2)^{j-1/2}\,dz$. Integrating the derivative of $e^{bz}(1-z^2)^{j+1/2}$ gives $(2j+1)m_j=b\mathbb E(1-z^2)\le2b(1-m_j)$. Thus each ratio is at most $\exp[-1/(1+2k_f\beta_K)]$, also at $b=0$ by continuity. Fourier inversion on one segment bounds the sup-norm error of its density from Haar by $C e^{-x}$ for $x=(p_K-2)/(1+2k_f\beta_K)\ge1$. Indeed the SU(2) sum is bounded by $\sum_{l\ge1}(l+1)^2e^{-lx}$ for dimension $l+1$. The circle sum is at most $2\sum_{l\ge1}e^{-lx}$. In 5D use $k_f=8$. The cut is fixed before integrating. Pushing forward to the quotient and mixing cuts preserve the total variation bound. With $M_K=O_d(s^{d-1})$ segments, the error from common product Haar is at most $(1+Ce^{-x})^{M_K}-1=o(1)$ since $\beta_K=O(\log s)$. This is the growing-grid case of row 1145 applied to this shell. [Row 1145](gap-solve2-astra62.md#L15) · [SU(2) Fourier kernel, GL3](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2197)

For the second observation the quotient and fundamental scaled energies differ by at most $2\beta_K N^{-1}\#\{p:c_p<0\}$. By row 1797 (4) the expectation of this difference is at most $2^d4^g\beta_K e^{-3\beta_K/4}$. Markov at $\varepsilon_K$ and (14a) pay the energy errors. Equation (4a) pays the profile bank. The colour estimate pays the exceptional count in SU(2). There are only $\binom d2$ orientations. Hence the probability $p_{\rm exc}$ of an exceptional report is $o(1)$ at all four periods and sides. The joint law of the two observations is within $\eta_K+p_{\rm exc}$ in total variation of product Haar with its usual report. Here $\eta_K=(1+Ce^{-x})^{M_K}-1$.

The raw grid bound holds given **every** unselected link and the cut. Those links include the entire nonlinear flowed read in $D_{4s}$. Thus the same $\eta_K$ applies to the grid after conditioning on $C_x=0$, or weighting by $J_0F/b_0$. In either law the full report costs at most $kq_+p_{\rm exc}/q_-$ in addition. This compares the two true normalized class-zero boundary summaries, also when the physical grid becomes dense. It applies with cosine on the circle and with $k_f=8$ in 5D.

**What remains after this test.** Write $T$ for the observations above, $\zeta_t$ for their law, and $f_{i,t}(T)=\mathbb E_{\nu_t}[\Phi_i\mid T]$, taking versions in the common range of length $R'_i$. On either spatial box, at its short and long periods $S,L'$,

$$
 \left|b_{i,S}-b_{i,L'}-
       \int(f_{i,S}-f_{i,L'})\,d\zeta_{L'}\right|
 \le R'_i\bigl(2E_{K,22}+d_{\rm TV}(\zeta_S,\zeta_{L'})\bigr)=o(1).
                                                                    \tag{4b}
$$

Add and subtract $\int f_{i,S}\,d\zeta_{L'}$ in (2). The summary predicts the period's own mean to the following accuracy.

$$
 \int |f_{i,t}-b_{i,t}|\,d\zeta_t
 \le R'_i E_{K,22}+2R_i(\eta_K+p_{\rm exc}).                       \tag{4c}
$$

To see this, test $\Phi_i-b_{i,t}$ against any function of $T$ of modulus at most one. Replacing its report by the usual one costs at most $2R_i p_{\rm exc}$. The resulting test depends only on the quotient grid on $\Sigma$. Given the tangential links there we may first replace $Y_i$ by $g_i$. The switch in (2) preserves the grid, so it compares the two *weighted* means of $g_i$ and $\Phi_i$ with error $R'_i E_{K,22}$. Finally the conditional grid bound gives error at most $2R_i\eta_K$ in the integral of $Y_i-b_{i,t}$, whose product-Haar contribution is zero. Taking the supremum proves (4c). Thus (4b) leaves a possible shift of the conditional mean itself. In 4D U(1) the quotient is a circle. In 4D and 5D SU(2) it is SO(3). Equations (4b)–(4c) yield no sign for that shift in any of the three laws.

## The signed budget

**PROVED.** Put $s_0=1/4$, $s_1=1/2$. At a fixed spatial size let $V_b$ be its short-period volume, $S,L'$ its short and long periods. Then $H_i=2V_b\log[(1-s_i b_{i,L'})/(1-s_i b_{i,S})]$. Form $\widehat H_i$ by using $\widehat b_{i,t}=\int\Phi_i\,d\nu_t$. Write $\widehat A=\sum_i|\widehat H_i|$, $\lambda_i=s_i/(1-s_i\sup I_i)$, and $B=\sum_i\lambda_i R'_i$. Integration of the log derivative and (2) give

$$
 |A-\widehat A|\le 4V_b B E_{K,22},\qquad
 A\le 2V_b B\,[d_{\rm TV}(\nu_S,\nu_{L'})+2 E_{K,22}].            \tag{5}
$$

Here $d_{\rm TV}=\sup_E|\nu_S(E)-\nu_{L'}(E)|$. The second bound uses the range length $R'_i$ of the common function $\Phi_i$. The reconstruction error fits below any fixed positive allowance at large $K$, since $V_b$ is fixed. Thus $\widehat A(2v)\le h/8-4V' B E_{K,22}$ suffices for the absolute test. A strict failure above $h/8+4V' B E_{K,22}$ also transfers. The error in $A(2v)-A(v)/2$ is at most $(4V'+2V)B E_{K,22}$. In 4D, $V'=16V$ for either group. In 5D, $V'=32V$.

**PROVED, a sharper rejection threshold for the actual zero class.** On the larger box write $\delta'_0=b_0(2m,2v)-b_0(2m,4v)$ and $\mu_0=q_-/k$. For two means with lower endpoint $b$ and separation $z$, the absolute log cost is $-2V'\log(1-s_0 z/(1-s_0 b))$. This increases with $b$. Substitute the lower bound (1) for $b$. Since $A(2v)\ge|H_0(2v)|$, passage of the absolute test requires

$$
 |\delta'_0|\le(s_0^{-1}-\mu_0)(1-e^{-h/(16V')})
 < \frac{(1-s_0\mu_0)h}{16s_0 V'}.                                  \tag{6}
$$

In both 4D laws the last quantity is $8017h/(32768V')$, or $8017h/2^{58}$ at $v=8$. In 5D use $\mu_0=175/3072$ and $V'=32V$. A strict violation of the first bound on an actual larger cube rejects that instance regardless of $H_1$. For the eight-link perimeter let $\Delta'\mathbb E c(W)$ be its short-minus-long mean there. The minimum slope of the zero-class log is $s_0/(1-s_0\mu_0)$. The other class has slope at least $s_1$, which is larger. Use $\delta'_0+\delta'_1=-Q\Delta'\mathbb E c(W)/2$ in (2) of row 1779. Passage also requires $|\Delta'\mathbb E c(W)|\le(1-s_0\mu_0)h/(2QV')$. This sharpens row 1797 (14) by the factor $1-s_0\mu_0$ for all three laws. It gives a threshold for a measured signed mean. The calibration interval bounds a different plaquette at each period. [Earlier perimeter threshold](gap-su2-cell2-astra62.md#L256)

For the halving test let $\delta_i=b_i(m,v)-b_i(m,2v)$. Its left side is at least $2V's_0|\delta'_0|/(1-s_0\mu_0)$ and its right side is at most $V\sum_i\lambda_i|\delta_i|$. Thus passage requires $|\delta'_0|\le (1-s_0\mu_0)\sum_i\lambda_i|\delta_i|/(2^{d+1}s_0)$. The volume denominator uses $2^{d+1}=32$ for both 4D groups and $64$ in 5D.

**PROVED, scope of a counterexample.** The Wilson one-link conditional laws fix the finite-volume law in each cut. Each update at a prescribed link has density at least $e^{-2k_f\beta_K}$ against Haar for every exterior. On $n_E$ links one sweep in a fixed order therefore dominates $\epsilon=e^{-2k_f\beta_K n_E}$ times full product Haar. Its transition kernel is a mixture of that common Haar law with weight $\epsilon$ and a Markov kernel with weight $1-\epsilon$. Every law with the specified conditionals is invariant under the sweep. Two such laws have distance at most $1-\epsilon$ times their original total variation distance, so they agree. The Wilson partition masses fix the cut mixture. The proof holds on the circle and in 5D SU(2) with their respective $k_f$. Any change to row 1797(d) offered as a Wilson counterexample must also recover these conditionals and cut masses. The moment inequalities alone assert less.

## Ladder update

**PROVED by hand here, author only.** Equation (1) rules out paying the actual flowed zero class by making its separate means rare at either period. Equations (2)–(5) remove the centre lifts with vanishing cost and bound the signed contribution from the stated quotient observations, also under the class-zero conditioning. Equation (6) gives a necessary zero-class threshold. The estimates use the original four neutral Wilson integrals. No numerical result or Lean computation is a proof input here.

**GUESSED for the Wilson law.** The first missing estimate in (4b) is a bound on $\int(f_{0,S}-f_{0,L'})\,d\zeta_{L'}$ at the larger size. The energy, colour and straight-path estimates permit a different conditional mean at each period. The outline's GCB47 Taylor bound applies to its admitted chart and its own plaquette. It gives no estimate of this integral for the free-box flow at time $s^2/8$. Even a sufficiently small zero-class contrast leaves the class-one cost in the total. I obtained neither upper inequality on an unbounded common set of cutoffs and no Wilson-law counterexample. [Outline, GCB47](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L28050) · [Ladder S1](ladders/SU2.md)

**Controls.** At $\beta=0$ independent Haar fine links give identical embedded-cell laws and zero cost at both periods. The large-$\beta_K$ shell error does not apply at a fixed strong coupling. In 3D compact U(1) one has $k=2$ and $H^2(S^2;\mathbb F_2)\ne0$, so neither the minimum in (1) nor the component argument for (2) gives the required 3D sign. An independent neutral identity transfer multiplies each partition mass by its dimension and preserves all normalized cell means here. There is no selective sign or claim on purity from these estimates. [Control definitions and spectator](gap-purity-direction2-astra62.md#L138) · [Crux card, §3](gap-purity-crux-card.md#L42)

RESULT: SU2 rung S1 remains open. The flowed zero class has probability at least 1/4 in 4D. Neither upper test has a verdict for its signed response on the remaining SO(3) shell data. No Wilson-law counterexample was established.
