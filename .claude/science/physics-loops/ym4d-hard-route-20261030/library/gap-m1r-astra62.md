# Repo search

Row 1985. Codex research text at `b598f91a1`. Author's hand proofs, no audit or change in standing.

**CITED.** The lead's November 8 survey, §11, found the one-step plaquette lower bound on a cylinder in PR 10114, MASS_GAP_LOCAL_BLOCK_ASTRA.md, equations (5)–(11). I checked it at `f76f6c649`. PR 10133 has the same blob. Row 1982 supplies the two cuts and the local weight comparison on a time torus. We use both and allow a prediction from other plaquettes to be subtracted at both ends. Row 700 gives the periodic trace and a seed-conditional decay theorem on specified shapes. I checked its copy on main, `8b11ae2bb`. [Lead's survey](prior/repo-search-2026-11-08.md#11-w1w2w5-witness-matching) · [Row 1982, equations (4)–(6)](gap-m1-astra62.md#distinct-slices-within-the-first-period) · [Row 700, §7](gap-seed-limit.md#7-the-conditional-theorem-its-inputs-and-what-is-open)

Main and PRs 10114, 10133, 10134 and 10141 gave no match in the YM4D sources searched for the repaired statement, plaquette information lower bound or signed path radius. The task-specific prior file is absent and the pinned registry lists no other owner. Rows 839 and 849 identify the cylinder chi-square information with the excited trace. Row 1600 bounds affinity at a prescribed aspect. Row 1348 counts scalar cube circuits. Row 1867, line 84, discusses a $1/5$ counting threshold for *surfaces*. The Lean file GapChain/LemmaM1.lean bounds a Hilbert–Schmidt norm, and GapChain/PurIo.lean uses passing cutoffs. [Row 849, §8](gap-compress-check-astra.md#8-identity-i1-and-its-seed-interpretation) · [Row 1600](gap-wmix-solve-fable.md) · [Row 1348](gap-blockstep3-astra62.md)

Rows 814/824 give the tilted one-spin inequality. Rows 834/857 and 1867 treat the flat-exterior test. Row 936 gives the cut model. Rows 845 and 1858 treat block-dynamics response and persistence. Row 1949 bounds the partition function under reduced plaquette couplings. Row 859, lines 277 and 621–625, proposes the frustration bootstrap. Row 1967, §§4–6, specifies its static environment estimate. Check 1983 delimits its quenched certificate and corrects (k2). Row 1984 owns nonlinear (DIA). [Row 1967, §§4–6](gap-direction-fable.md#4-decision) · [Check 1983](gap-direction-fable-check-astra62.md#section-5-the-threshold-the-seed-and-the-tests)

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, give the positive transfer and product crossing kernels at outline lines 2313–2336 and 2834–2860. The full-read index points to chunks 02 and 03. Its obligations list points to lines 588–599 on polynomial decay. CA-I, lines 2706–2710, sets aside clustering and a gap. CA-I §4.18, lines 54986–54995, invokes Balaban's stage theorem for preparatory integrations. [Outline at the supplied revision](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2313-L2336) · [Complete account](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L2706-L2710)

## The repaired target and the result

(M-1r) asks for a rational $\beta_1>1011/1000$, $n_0$, $m>0$ and finite $C(F,G)$ such that on every even periodic rectangle with periods at least $n_0$,

$$
 |\operatorname{Cov}(F,G\circ\tau_t)|
 \le C(F,G)e^{-m\min(t,T-t)},\qquad 0\le t<T .
$$

Here $n_0$ is an integer. The tests $F,G$ are bounded gauge-invariant functions of finitely many spatial links on one slice. The rate is common to all tests and $C(F,G)$ is independent of the torus.

**M-1r remains open. Two classes of annealed estimates fail.** The first compares the full pair of slices with independent slice laws, possibly using a shared finite label. Each additional disjoint plaquette contributes a positive minimum amount of conditional information at each fixed lag. The second sums signed spatial paths between two local marks. After removing all immediate reversals its exact radius in the weight per step is $1/5$. The radius persists after the loop means are subtracted, including in every full-lattice periodic limit at fixed time lag. For the uncentered rooted tests it also persists when several local Wilson-loop readings must match before a bond can be used. The bare slope $\beta/4$ and the exact first harmonic both cross that radius.

## A plaquette sign after subtraction of a prediction

**PROVED.** Use the Wilson density proportional to $\exp(\beta\sum_p w(U_p))$, where $w(g)=\tfrac12\operatorname{Tr}g=\operatorname{Re}g$ on $SU(2)$. Let $\beta>0$ be finite. All four periods are even and at least four. Write $T$ for the time period. Draw edge-disjoint elementary plaquettes $p_1,\ldots,p_M$ on one spatial slice. Put $X_i=\operatorname{sgn}w(U_{p_i})$, with sign $+1$ at zero. Use a common ordering on the translated slice. For **any** function $b_i$ of the earlier signs with values in $[-1,1]$, let

$$
 f_i=X_i-b_i(X_1,\ldots,X_{i-1}),\qquad
 r_\beta=\frac{\int w(g)e^{\beta w(g)}\,dg}{\int e^{\beta w(g)}\,dg},
 \qquad a_\beta=\tfrac14 r_\beta^4 e^{-68\beta}.
$$

Here $dg$ is normalized Haar measure. Then

$$
 \mathbb E[f_i(0)f_i(1)]\ \ge\ a_\beta>0. \tag{1}
$$

This is an uncentered second moment for arbitrary $b_i$. We will choose a centering prediction below.

Use the two cuts of row 1982, equation (4), between slices $0,1$ and $T/2,T/2+1$. Denote by $H$ the Wilson integral on one half with its two boundary slices fixed. Row 1982 proves the identity

$$
 \mathbb E[f(0)f(1)]=
 \frac{\langle fH,K(fH)\rangle}{\langle H,KH\rangle}.
 \tag{2}
$$

The cut first inserts an average over vertex gauges on each boundary. Each half integral and our real test $f$ are gauge invariant, so both averages act as the identity. The same cancellation applies to any bounded real gauge-invariant slice test. The two cuts have disjoint crossing links. The kernel $K$ on their spatial bonds is the product of the normalized kernels $k(u,v)=e^{\beta w(uv^{-1})}/\int e^{\beta w}$.

Let $B$ be the four links of $p_i$ in the first cut. Denote their values by $s$ and all remaining boundary variables by $o$. For $h(o)=\min_s H(s,o)$, row 1982, equation (5), gives

$$
 0<h(o)\le H(s,o)\le e^{34\beta}h(o).
 \tag{3}
$$

Indeed, changing $s$ affects at most thirteen spatial plaquettes on the boundary and four temporal plaquettes inside the half. Each action reading changes by at most $2\beta$. Integration preserves the ratio bound. The prediction $b_i$ is fixed at given $o$. This is where edge disjointness enters.

Factor $K=K_B\otimes K_o$. Both factors are positive operators and have positive kernels. For positivity one can expand $e^{\beta u\cdot v}$ into Gram kernels of tensor powers of unit quaternions. The expansion converges uniformly. Write $W(s)=w(U_{p_i})$. The product of independent Haar links around $p_i$ is Haar. Normalized surface measure on the unit quaternions is Haar since left multiplication preserves it. Thus $\int W=0$ and $v=\int W^2=1/4$, by symmetry of the four coordinates of a unit quaternion. The one-link $k$-mean of a new link is $r_\beta$ times the old link, by inversion symmetry and Haar translation. The same holds for its inverse. Linearity in each of the four independent link factors gives $K_B W=r_\beta^4 W$. Haar symmetry under $g\mapsto-g$ gives $\int w e^{\beta w}=\int w\sinh(\beta w)>0$, and $r_\beta<1$. Projection onto $W/\sqrt v$ in the positive operator gives

$$
 K_B\ \ge\ (r_\beta^4/v)\,|W\rangle\langle W|.
 \tag{4}
$$

Pointwise, $W(\operatorname{sgn}W-b_i)\ge0$. At each $o$ this gives

$$
 B_i(o)=\int W(s) f_i(s,o)H(s,o)\,ds
   \ge h(o)\int (|W|-b_i W)\,ds
   = h(o)\int |W|\,ds\ \ge\ v h(o).
 \tag{5}
$$

Tensor (4) with $K_o\ge0$. The numerator of (2) is at least $(r_\beta^4/v)\langle B_i,K_o B_i\rangle$. The positive **kernel** of $K_o$ and (5) bound this below by $r_\beta^4 v\langle h,K_o h\rangle$. By (3), the denominator is at most $e^{68\beta}\langle h,K_o h\rangle$, since $K_B1=1$. This proves (1). In particular the constant is independent of the size of the prediction history.

## Information at any time separation

**PROVED.** Let $Y_i=X_i\circ\tau_t$, $X=(X_1,\ldots,X_M)$, $Y=(Y_1,\ldots,Y_M)$, and $d=\min(t,T-t)$. For $1\le t<T$, their mutual information in natural logarithms satisfies

$$
 I_\Lambda(X;Y)\ \ge\ \frac{M}{2}\,a_\beta^{2d}.
 \tag{6}
$$

In particular one may take $M=L_1L_2L_3/2$, where the spatial periods are $L_1,L_2,L_3$. In each $1,2$ plane take the unit squares with lower corner of even $x_1+x_2$. Two squares sharing an edge have opposite parity. Even periods preserve parity at the seam.

**Propagation of a single prediction error.** Choose $b_i(X_{<i})=\mathbb E[X_i\mid X_{<i}]$ in the actual one-slice marginal. Use the same function on both slices. Write $v_i=\mathbb E f_i^2=\mathbb E[1-b_i^2]\le1$. The error has mean zero. For $C_i(s)=\mathbb E[f_i(0)f_i(s)]$, positivity of the physical transfer gives

$$
 C_i(d)\ \ge\ v_i\big(C_i(1)/v_i\big)^d\ \ge\ a_\beta^d .
 \tag{7}
$$

Here are the steps at finite $T$. For bounded real $f=f_i$, let $M_f$ multiply by $f$. The symmetric transfer $R$ on a spatial slice consists of a half spatial weight on each side of the gauge-averaged product crossing kernel. Integrating the layers in order gives $Z=\operatorname{Tr}R^T$ up to the common normalization and

$$
 C_i(s)=\operatorname{Tr}(R^{T-s} M_f R^s M_f)/Z .
$$

This is the slice case of row 700, Lemma T. It holds on a rectangular slice by the same factorization, one crossing factor per spatial link. The product kernel is positive by the Gram expansion above. It commutes with the gauge projection since simultaneous vertex gauges preserve the kernel. Compression and the two spatial half weights preserve positivity. On the finite product of groups the continuous kernel is Hilbert–Schmidt, hence compact, and $R^T$ is trace class for $T\ge2$. Use an orthonormal eigenbasis, with nonnegative eigenvalues $\lambda_j$. For $\lambda_j>0$ assign mass

$$
 \lambda_j^T|\langle e_k,M_f e_j\rangle|^2/Z
 \quad\hbox{at}\quad \lambda_k/\lambda_j
$$

for each $k$, including $\lambda_k=0$. Its total mass is $v_i$, and its $s$-th moment is $C_i(s)$ for $1\le s<T$. Terms with a zero left eigenvalue vanish since $T-s>0$. These sums have nonnegative terms and are finite by the trace formula. Bound (1) makes $v_i>0$. Apply convexity of $u\mapsto u^d$ to this measure divided by $v_i$. Interchanging the two spectral indices gives $C_i(t)=C_i(T-t)$ at interior times. This proves (7) for the actual separation. In particular the *fixed* sign of one plaquette has covariance at least $a_\beta^d$ after its two means are subtracted. A rate in (M-1r) at this coupling must therefore satisfy $m\le-\log a_\beta$. Take $T\ge 2d$ and send $d$ to infinity with that one test fixed.

**Sum of the information in the signs.** Define

$$
 u_i=\mathbb E[X_i\mid X_{<i},Y]-b_i(X_{<i}).
$$

Since $f_i(Y)$ is known from $Y$, conditioning gives $\mathbb E[u_i f_i(Y)]=C_i(t)$. Cauchy–Schwarz and equal one-slice marginals give

$$
 \mathbb E u_i^2\ \ge\ C_i(t)^2/v_i\ \ge\ a_\beta^{2d}.
 \tag{8}
$$

For binary variables, the relative entropy of success probability $p'$ against $p$ is at least $2(p'-p)^2$. Indeed its value and first derivative at $p'=p$ vanish, and its second derivative in $p'$ is $1/[p'(1-p')]\ge4$. Take endpoint limits. If a conditional probability $p$ is zero or one, $p'=p$ almost surely on that history. Changing a sign mean changes the success probability by half as much. Consequently

$$
 I(X_i;Y\mid X_{<i})\ \ge\ \tfrac12\mathbb E u_i^2 .
$$

Factoring the two probabilities of the sign string, given $Y$ and without $Y$, and taking the mean log ratio gives $I(X;Y)=\sum_i I(X_i;Y\mid X_{<i})$. Equations (7) and (8) prove (6). The chain rule permits arbitrary dependence between the signs on a slice.

## Cost of comparison with conditionally independent slices

For the product $Q_0=P_X\otimes P_Y$ of the two marginals of the observed law $P$, the difference of expectations of $F(X)G(Y)$ under $P,Q_0$ is the covariance. Its size is at most $2\|F\|_\infty\|G\|_\infty\|P-Q_0\|_{\rm TV}$, using total variation in $[0,1]$. Coarsening to an event attaining that distance and applying the binary inequality above gives $2\|P-Q_0\|_{\rm TV}^2\le D(P\|Q_0)$. This explains the use of a static product comparison for such tests.

**PROVED.** Let $P$ be the observed joint law in (6). Allow any reference law of the form

$$
 Q(x,y)=\sum_{j=1}^{K}\pi_j\,q_j(x)\,s_j(y).
$$

The weights and the two laws for each label can depend on the torus, the coupling, the chosen plaquettes and the separation. Each law can have arbitrary correlations *within* its slice. Then

$$
 D(P\|Q)+\log K\ \ge\ \tfrac12 M a_\beta^{2d}.
 \tag{9}
$$

For $D=\infty$ this holds at once. Otherwise extend $P$ by the conditional label probabilities $Q(j\mid x,y)$. The log density ratio is still $\log(P(x,y)/Q(x,y))$. Factoring by $j$ expresses its mean as $D(P_J\|\pi)+\sum_j P_J(j)D(P_{XY|j}\|q_j\otimes s_j)$. Each term in the sum dominates $I_P(X;Y\mid J=j)$, since their difference is the sum of the two marginal divergences. Relative entropy is nonnegative by concavity of $\log$. The entropy chain rule gives $I_P(X;Y)-I_P(X;Y\mid J)=I_P(X;J)-I_P(X;J\mid Y)\le H_P(J)\le\log K$, the last bound by comparison to the uniform label. This proves (9). The same bound applies if a reference first describes more links and is then read through these signs. The projection preserves the product form in each component and can only decrease relative entropy, by conditional factorization of the density ratio.

In particular, for $K=1$ let $L=dP/dQ$. At any $p>1$, Jensen under $P$ gives $\log\mathbb E_Q L^p\ge(p-1)D(P\|Q)$. Thus the $p$-th moment needed for an $L^p$ product-density comparison grows at least exponentially in $M$ at each fixed lag. More generally, no static argument can bound the left side of (9) by $o(M)$ at that lag. This permits arbitrary annealed estimates before the comparison. It includes one independent reference chosen *after* seeing the exact marginal, or a mixture over $\exp(o(M))$ labels with bounded forward relative entropy. For any proposed finite cost depending on $d$ alone, choose $T\ge\max(4,2d)$ even, then choose $M$ large enough to violate it. One can take $d\to\infty$ in that order of choices.

## Distinguishing a pair of long slices from any product

**PROVED.** Even a whole-slice comparison that only asks for positive Hellinger affinity with a product fails uniformly over the rectangles in (M-1r). Fix $\beta>0$, $d\ge1$, even $T\ge\max(2d,4)$, and even $L_2,L_3\ge4$. Send the even period $L_1=L$ to infinity. In each column $j$ perpendicular to direction 1, observe the sign of one $2,3$ plaquette, at times 0 and $d$. Let $P_L$ be the joint law of the two strings and $Q_L$ the product of its marginals. Then

$$
 \|P_L-Q_L\|_{\rm TV}\longrightarrow1,\qquad
 \sup_{\nu,\eta}\ \sum_{x,y}\sqrt{P_L(x,y)\,\nu(x)\eta(y)}
       \longrightarrow0 .
 \tag{10}
$$

The supremum ranges over *all* laws on each string. It also tends to zero for mixtures of any fixed finite number of such products. Projecting a full-slice law to the strings increases affinity by Cauchy–Schwarz on each fibre. Thus (10) excludes a volume-uniform positive affinity on the full slices as well.

Let $m_L$ be the common one-plaquette sign mean. Use the statistic

$$
 Z_L=L^{-1}\sum_j(X_j-m_L)(Y_j-m_L).
$$

Under $P_L$ each summand has expectation at least $a_\beta^d$, by (1) and (7) with just that plaquette. Under $Q_L$ its expectation is zero. Both variances of $Z_L$ tend to zero. This use of a long spatial period requires no mixing estimate uniform in the other three periods.

Integrate the direction-1 links between successive columns. Write $s_j$ for all transverse links in column $j$, including time links. Its transverse plaquette weight times Haar, normalized, gives a probability $\sigma(ds_j)$. The column ring has density proportional to $\prod_j K(s_j,s_{j+1})$ against $\prod_j\sigma(ds_j)$. Each of the $3L_2L_3T$ crossing plaquette readings lies in $[-1,1]$. The sets of links integrated in distinct interfaces are disjoint. Thus $0<k_-=\exp(-3\beta L_2L_3T)\le K\le k_+=1/k_-$. Write $c=k_-/k_+>0$.

Delete one interface factor to form an open chain. The ring density relative to the open law is at most $1/c$. Its conditional open-chain transition from $s$ to the next column $v$ has density proportional to $K(s,v)h(v)\,\sigma(dv)$, where $h>0$ integrates the remaining open tail. This kernel dominates $c\,h\,d\sigma/\int h\,d\sigma$, a common measure of mass $c$ for every $s$. Subtraction of the common part shows that the oscillation $\sup g-\inf g$ of any bounded future reading contracts by $1-c$ per intervening transition. On two independent open chains the product transitions have the same property with $c^2$.

In one chain or a pair of chains the column reading above has absolute value at most 4. For two columns $i<j$ in the open law, subtract the mean from the first reading and condition the second on column $i$. The absolute covariance is at most $64(1-c')^{j-i}$, where $c'=c$ in one chain and $c'=c^2$ in two. Summing this geometric bound and the bounded diagonal variances gives $\operatorname{Var}_{\rm open} Z_L=O_{c'}(1/L)$. For the corresponding rings use $\operatorname{Var}_{\rm ring} Z_L\le\mathbb E_{\rm ring}(Z_L-\mathbb E_{\rm open}Z_L)^2$. The density bound costs at most $1/c$ in one ring and $1/c^2$ in two. One ring supplies $P_L$. Two independent rings, one slice read from each, supply $Q_L$. The constants can be large and are fixed before $L$ varies.

For $E=\{Z_L>a_\beta^d/2\}$, Chebyshev gives $P_L(E)\to1,\ Q_L(E)\to0$. This proves the total variation claim. Cauchy–Schwarz separately on $E,E^c$ gives affinity to the product marginals at most $\sqrt{Q_L(E)}+\sqrt{P_L(E^c)}$. To pass to the best product, use the row and column norm argument of row 1600, Lemma HS. Here the matrix $B(x,y)=\sqrt{P_L(x,y)}$ need only have nonnegative entries. Let $s=\|B\|_{2\to2}$. Maximizers in the bilinear variational formula can be chosen nonnegative by taking absolute values. For unit maximizing vectors $u,v$, $Bv=su$, $B^tu=sv$ by equality in Cauchy–Schwarz. Thus $s$ is the best product affinity. The row and column norms $\sqrt{P_X(x)},\sqrt{P_Y(y)}$ dominate $s u_x,s v_y$, respectively. Their pairing through $B$, the affinity to $Q_L$, is at least $s^3$. Finally $\sqrt{\sum_j\pi_j q_j}\le\sum_j\sqrt{\pi_j q_j}$ bounds the affinity to a $K$-product mixture by $\sqrt K\,s$. This proves (10). For a prescribed $n_0$ take all transverse periods at least $n_0$. One may also send the transverse periods and $d$ to infinity in stages by choosing $L$ last at each stage. The argument gives (10) on such a sequence, with no aspect-ratio constraint.

## A local obstruction for sums of signed paths

**PROVED.** Fix two distinct time slices of the same Wilson torus, with spatial links $A,B$. For an oriented spatial bond $e$, use the rotation of row 1967,
$R_e u=A_e u B_e^{-1}$ on the real quaternions, with $R_{\bar e}=R_e^{-1}$. Fix a spatial path $\gamma:x\to y$, independent of the fields. For any path $\omega:x\to y$ put

$$
 h_\omega=\tfrac14\,\mathbb E\operatorname{Tr}_{\mathbb R^4}
                   (R_\omega R_\gamma^{-1}).
$$

Products follow the path order. The expectation integrates **all** spatial and temporal links. Let $N_n(\gamma)$ sum $h_\omega$ over paths of length $n$ from $x$ to $y$ with no edge immediately followed by its inverse. On every such torus and in every full-lattice limit of these tori at fixed time separation,

$$
 \sum_{n\ge0} z^n N_n(\gamma)
 \quad\hbox{has radius of convergence }1/5 .
 \tag{11}
$$

There is no restriction to $x=y$. Below the radius the series converges absolutely. Above the radius the partial sums at positive real $z$ tend to $+\infty$. No boundary value at $1/5$ is needed.

**The sign after integration.** For unit quaternions $a,b$, left multiplication by $a$ and right multiplication by $b^{-1}$ have combined real trace $4w(a)w(b)$. For example, conjugate $a,b$ separately into the same complex axis. The two real rotation planes have angles $\alpha-\delta,\alpha+\delta$, so their traces add to $4\cos\alpha\cos\delta$, as in Lemma ROT of row 1967. Hence $h_\omega=\mathbb E[W_c(A)W_c(B)]$ for the single Wilson loop $c=\omega\bar\gamma$, where $W_c=w(U_c)$. The positive transfer trace in the proof of (7) makes this number nonnegative, including loops with repeated or reversed edges. Also $h_\omega\le1$. Erasing immediate reversals preserves it exactly. This sign is a property of the *annealed* coefficient. An individual field can give a negative trace.

**Walks in one box.** First allow all walks and write $D_n(\gamma)$ for their sum. For the empty reference at $x$, it is the expected normalized trace of the $x,x$ block of $A_R^n$, where $(A_R v)_u=\sum_{v'\sim u}R_{uv'}v_{v'}$. Translation invariance gives the same $D_n$ at every starting site for the empty reference. Take an embedded cube $Q$ of side $b$ and let $A_Q$ use only its internal bonds, with the boundary open. Summing over starting points in $Q$ and discarding the walks that leave gives

$$
 D_{2k}(\varnothing)\ \ge\ \frac{1}{4|Q|}\,
       \mathbb E\operatorname{Tr} A_Q^{2k}.
 \tag{12}
$$

Termwise positivity **after** Wilson integration justifies discarding those walks.

For $0<\eta<1$, choose a ball $U$ about the identity such that $w(ab^{-1})\ge1-\eta$ for $a,b\in U$, by continuity. All internal bonds of both slices lie in $U$ with probability at least $p=(e^{-12\beta}|U|)^{6b^3}>0$, where $|U|$ is Haar probability. A spatial link meets six plaquettes, so at fixed other links its normalized conditional density is at least $e^{-12\beta}$. Successive conditioning gives the product lower bound on at most $6b^3$ links. This is the finite-energy observation of check 1983, (k6). It holds regardless of correlations between the two slices.

On this event use the unit vector on $Q$ with all fibre values $1/\sqrt{|Q|}$, the real quaternion. Its $A_Q$ Rayleigh quotient is at least $s=6(1-1/b)(1-\eta)$. There are $3(b-1)b^2$ internal unoriented bonds, and each contributes twice. Since $A_Q$ is real symmetric, its even trace is at least $s^{2k}$ on the event and nonnegative elsewhere. Thus $D_{2k}(\varnothing)\ge p\,s^{2k}/(4b^3)$. For any $w>1/6$, first choose $b$, then $\eta$, so $ws>1$. The series $\sum_n w^nD_n(\varnothing)$ diverges, with this bound valid on every torus that contains the open cube. On an individual smaller torus take the whole spatial torus for $Q$. Every vertex then has degree six and $s=6(1-\eta)$, with a positive event probability for that finite torus. In the full-lattice limit each fixed walk coefficient is the expectation of a bounded continuous cylinder function. Inequality (12) and its lower bound pass at each $k$, using the fixed cube. Thus divergence persists in that limit. Finally, appending $\gamma$ to a closed walk gives $D_{n+|\gamma|}(\gamma)\ge D_n(\varnothing)$. The connector cancels in the trace and the other terms have nonnegative means.

**Erase all immediate reversals.** For $z>1/5$ choose
$1/5<u<\min(z,1/\sqrt5)$ and set $w=u/(1+5u^2)$. Then $w>1/6$, since $(5u-1)(1-u)>0$. Form a tree rooted at the empty path at $x$. Its other vertices are the nonbacktracking paths starting at $x$. A step erases the last edge or appends one of five forward edges. The root has six choices. A walk on the spatial lattice lifts uniquely to a walk on this tree. Its final tree vertex is its reduced path. This description retains distinct paths around a spatial period.

Fix a tree vertex $\rho$. If $A_{\mathrm{tr}}$ is the tree adjacency, the positive function

$$
 g(v)=\frac{u^{\mathrm{dist}(v,\rho)}}{1-6wu}
 \quad\hbox{satisfies}\quad g-w A_{\mathrm{tr}}g=\mathbf 1_{\{\rho\}} .
$$

Off $\rho$, one neighbor is closer and five are farther. At $\rho$ all six are farther. The denominator is positive because $6wu<1$ is equivalent to $u^2<1$. Iteration bounds the $w$-weighted count of all walks of at most any given length from the root to $\rho$ by $g(\mathrm{root})=u^{|\rho|}/(1-6wu)$. The omitted term is nonnegative. Group all lattice walks by their reduced path. Their annealed coefficient is constant in each group and nonnegative. Increasing the finite sums therefore gives

$$
 \sum_n w^n D_n(\gamma)
 \ \le\ (1-6wu)^{-1}\sum_j u^j N_j(\gamma).
$$

The left side diverges by (12), including for separated endpoints. Thus the series on the right diverges at $u$ and also at $z$. Below $1/5$ the count of nonbacktracking walks of length $n\ge1$ is at most $6\cdot5^{n-1}$. With $0\le h_\omega\le1$ this proves (11).

**Which comparison fails.** Consider any static local path estimate that needs the sum of these Wilson-averaged traces to be finite and assigns each sufficiently long nonbacktracking path a deterministic coefficient at least $c z^{|\omega|}$, with $c>0,\ z>1/5$. Coefficients may depend on path shape subject to that lower bound. The required series is infinite even with the exact signed rotation product inside each expectation and a fixed local connector. Equation (11) excludes this class for every positive finite $\beta$. Walk length in (11) counts spatial response steps. It is distinct from the time lag in (6).

Two specific weights cross this threshold throughout the requested range. The derivative at zero of the tilted unit-spin mean $\int u e^{F\cdot u}/\int e^{F\cdot u}$ is $I/4$ by Haar symmetry. Keeping that slope on every bond gives $z=\beta/4>1/5$ for $\beta\ge1$. Using the exact one-bond first harmonic gives $z=r_\beta>1/5$ there as well. To check this without numerical quadrature, differentiate the defining ratio for $r_\beta$. Its derivative is the strictly positive tilted variance of $w(g)$. At $\beta=1$, Haar symmetry gives numerator $\int w\sinh w\ge\int w^2=1/4$. For $|s|\le1$, $\cosh s\le1+s^2\sum_{j\ge1}1/(2j)!<1+s^2$ if $s\ne0$, since $(2j)!\ge2^j$ with strict inequality for $j\ge2$. The denominator is $\int\cosh w<5/4$. This proves the claim. These bond factors describe the tested series. Interactions between visits in the nonlinear spin law can change them.

## Paths restricted by matching local Wilson data

**PROVED.** In (11) permit a bond only when its local data on the two slices agree, as follows. Give each undirected bond a label $\ell_e(A)$ in a countable set. It is a gauge-invariant Borel function of a fixed finite collection of spatial links. For each orientation use translates of the same rule and the same set of accepted labels. Open $e$ if $\ell_e(A)=\ell_e(B)$ and this common label is accepted. The rule must give one accepted label throughout a neighborhood of the identity assignment on its support. Elsewhere it can discard any label. It can, for example, require that plaquette class angles on several fixed scales fall in the same bins on the two slices. A binary rule can require that both slices pass a local test.

For closed paths rooted at a single site, the annealed nonbacktracking series restricted to open bonds still has radius $1/5$. This also holds for the sum of the six one-bond connector tests, with the connector itself required open. Both statements hold on each torus large enough to support the rule and in every full-lattice periodic limit at fixed lag. With cubic symmetry of both the law and the rules, the conclusion holds for each of the six tests separately.

For a closed walk $c$, sum over accepted common label strings on its distinct bonds. A string contributes the two-slice second moment of $W_c$ multiplied on each slice by the indicator of that string. Each such moment is nonnegative by the transfer formula. The joint string events are disjoint, and the absolute value of the trace reading is at most one. This justifies summation even for countably many labels. In a box $Q$ retain only the open internal bonds. Their rotations define a symmetric adjacency $A$ and a diagonal degree operator $D$. On its directed edges define the operator

$$
 (\mathcal B h)_{uv}=\sum_{w\sim v,\ w\ne u}R_{vw}h_{vw}.
$$

Here $h_{uv}$ is a vector in the fibre at $v$. The trace of $\mathcal B^n$ sums transported real traces over rooted closed paths that also avoid reversal where the last edge joins the first. Integration gives a sum of nonnegative coefficients. Each is among the rooted nonbacktracking paths counted above.

We need a bound on the negative contribution to the *unaveraged* even trace. For $\lambda\ne\pm1$, the eigenvalue equation for $\mathcal B$ implies

$$
 (\lambda^2 I-\lambda A+D-I)s=0,\qquad
 s_v=\sum_{w\sim v}R_{vw}h_{vw}.
 \tag{13}
$$

Indeed $\lambda h_{uv}=s_v-R_{vu}h_{vu}$, hence $(\lambda^2-1)h_{uv}=\lambda s_v-R_{vu}s_u$. Summing the latter formula with the transport at a vertex proves (13), with $s\ne0$ for an eigenvector. Conversely this last expression defines an eigenvector from any nonzero solution of (13) when $\lambda\ne\pm1$. Summing reconstructs $s$ and verifies the directed-edge equation. If $\lambda$ is nonreal, the scalar quadratic from pairing (13) with $s$ has real coefficients. Its other root is $\bar\lambda$, so $|\lambda|^2=\langle s,(D-I)s\rangle/\|s\|^2\le5$. Real eigenvalues have nonnegative even powers. Thus even without diagonalizability the real trace is bounded below by $-24|Q|5^k$ at power $2k$. There are at most $6|Q|$ directed edges with four-dimensional fibres. The trace of a power is the sum of the eigenvalue powers with algebraic multiplicities, by triangularization. Row 1348 uses the related Ihara–Bass formula for a scalar cube. Equation (13) includes the rotations and the deleted bonds.

Fix $\sqrt5<s_0<5$. At a flat field on a large open cube, the constant unit test from (12) has Rayleigh quotient for the pencil at $s_0$ at most

$$
 s_0^2-6(1-1/b)s_0+5.
$$

Its limit is $(s_0-1)(s_0-5)<0$. Choose $b$ large enough to keep the sign, then require the links in the cube and the finite supports of its gates to be close enough to the identity in both slices. This opens every internal bond and preserves the strict sign by continuity of the rotations. The event has conditional probability at least $p_Q>0$, uniformly in the exterior, the large torus and the lag, by the finite-energy bound used in (12). For large positive $\lambda$ the pencil is strictly positive since $\|A\|\le6$ by the triangle inequality and the degree bound. Its least eigenvalue is continuous by minimization on the unit sphere. A zero occurs above $s_0$, which yields a real eigenvalue of $\mathcal B$ above $s_0$. Consequently

$$
 \mathbb E\operatorname{Tr}\mathcal B^{2k}
      \ge p_Q s_0^{2k}-24|Q|5^k.
 \tag{14}
$$

Divide by $4|Q|$. By translation invariance and annealed coefficient positivity, the result is a lower bound on the full rooted coefficient. For $z>1/5$, choose $s_0$ also greater than $1/z$. The positive term then grows faster than the possible negative part, and the $z$-weighted even terms do not tend to zero. On a fixed torus one can instead take the entire spatial torus for $Q$. At the identity its Rayleigh quotient is exactly $(s_0-1)(s_0-5)$, and the neighborhood still has positive probability. The elementary count from (11) gives convergence below $1/5$.

For the infinite-volume passage, the marginal on any fixed $h$ links has density at most $e^{12\beta h}$ against product Haar. The one-link upper density bound follows from the same six plaquettes as the lower bound in (12). Expose the links in order, averaging the one-link bound over the links still unexposed. Every weak limit inherits the bound on nonnegative continuous tests and hence on Borel sets by regularity. Approximation in $L^1$ of product Haar by continuous functions now gives convergence on bounded local Borel tests as well. Thus (14) passes for each fixed $Q,k$. The same argument passes (6) at fixed $M,d$, since the entropy of a finite sign string is continuous in its point probabilities. The information in the two entire infinite sign arrays, defined as the supremum over finite readings, is infinite at every finite positive lag.

For adjacent endpoints, delete the last edge of each cyclic path in the trace. Use the reverse of that edge as the reference from the root to its neighbor and require it open. Closing by the reference restores the deleted edge and its label condition. After averaging over roots in $Q$ as above, the sum over six reference directions dominates the right side of (14) divided by $4|Q|$, with path length $2k-1$ in the tests. Cubic symmetry makes the six sums equal under the stated symmetry assumption. The obstruction allows local Wilson-dependent exclusions on any prescribed finite set of scales. It uses positivity of the matching-label expansion and a fixed positive cost for each extra traversal of an open edge.

## Subtracting the loop means

**PROVED.** Keep every bond open. In (11) replace $h_\omega$ by $\widehat h_\omega=\operatorname{Cov}(W_{\omega\bar\gamma}(A),W_{\omega\bar\gamma}(B))$. The radius is still $1/5$ on each finite torus and in every full-lattice periodic limit at fixed positive time separation. The estimate that allows the volume limit is local. On a fixed spatial cube the joint density of two **adjacent** slice patches exceeds its product density by a positive amount near gauge-equivalent patches.

**The local density bound.** Let $Q$ be an open spatial cube of side at least two, with internal bonds $B$. All densities are with respect to product Haar on the indicated links. Write $p_Q(a,b)$ for the two-patch density at lag one, $\pi_Q(a)$ for either marginal, and $J_Q(a,b)=p_Q(a,b)-\pi_Q(a)\pi_Q(b)$. For any set of $h$ links its marginal density is between $e^{-12\beta h}$ and $e^{12\beta h}$ by one-link conditioning as above. These densities are continuous with a common modulus for each fixed set. Indeed replacing link values $u_e$ by $v_e$ changes the full log weight by at most $6\beta\sum_e|u_e-v_e|$. Telescope each affected plaquette product and use that unit quaternion multiplication and inversion preserve chord length. Integration gives the same ratio bound on marginal densities. Independent vertex gauge changes on the two patches preserve $p_Q$.

We prove $J_Q(a,a)\ge j_Q>0$ with $j_Q$ independent of $a$ and of the ambient torus. Fix one plaquette in $Q$, with trace $W$. For patch $a$ let $P_a(u)=(W(u)-W(a))^2$. Its Haar integral is at least $v=1/4$. There is a constant $c_Q>0$ for which

$$
 K_B\ \ge\ c_Q\,|P_a\rangle\langle P_a|\quad\hbox{for every }a.
$$

To see this, expand the product of the kernels $e^{\beta u_e\cdot v_e}/\int e^{\beta w}$ in coordinate monomials. Each multi-index $\alpha$ contributes $\gamma_\alpha\,u^\alpha v^\alpha$ with $\gamma_\alpha>0$, by the exponential series in each coordinate. The finite product converges absolutely and uniformly. The polynomial $P_a$ has a fixed finite set of monomials, since inverse unit quaternions are coordinate-linear. Its coefficients $r_\alpha(W(a))$ are bounded on $[-1,1]$. Take $c_Q^{-1}=1+\sum_{\alpha}\sup_{|b|\le1}|r_\alpha(b)|^2/\gamma_\alpha$ over that finite set and apply weighted Cauchy–Schwarz.

Let $\varphi$ be an approximate point mass at $a$, averaged over vertex gauges. More explicitly, normalize Haar on the patch ball $\max_e|u_e-a_e|<\epsilon$, then average its density over the compact vertex gauge group. This is a bounded gauge-invariant function of Haar integral one. On its support $P_a\le16\epsilon^2$, by the four-link telescoping bound. Put $m=\mathbb E\varphi\ge L^{-1}$ and $f=\varphi-m$, with $L=e^{12\beta|B|}$. Apply (2) with these $B$ and $f$. The half integral satisfies $h(o)\le H(u,o)\le L h(o)$ by the same counting as in (3), allowing six affected plaquettes per varied link. Therefore

$$
 \int P_a(u) f(u)H(u,o)\,du
 \ \le\ h(o)(16\epsilon^2 L-mv)
 \ \le\ -h(o)v/(2L)
$$

once $16\epsilon^2 L\le v/(2L)$. The sign is uniform over $o$. Tensor the rank-one bound with $K_o$ as in (5). Its positive kernel gives a numerator in (2) of at least $c_Q(v/(2L))^2\langle h,K_o h\rangle$. Its denominator is at most $L^2\langle h,K_o h\rangle$. The quotient equals $\int\varphi(u)\varphi(v')J_Q(u,v')\,du\,dv'$. As $\epsilon\downarrow0$ this tends to $J_Q(a,a)$ by continuity and separate gauge invariance. This proves the claim with $j_Q=c_Q v^2/(4L^4)$. The common modulus of continuity gives a fixed neighborhood $U$ of all gauge-equivalent pairs on which $J_Q\ge j_Q/2$, uniformly in the ambient torus.

**Walks on the patch.** Let $\lambda_Q$ be the largest eigenvalue of the scalar adjacency on $Q$. The top eigenvalue of $A_Q$ for a pair of patches is at most $\lambda_Q$. Replace each vector value by its length in the Rayleigh quotient to get this bound. Equality holds precisely on gauge-equivalent pairs. For equality the lengths must maximize the scalar quotient. A nonnegative maximizer is positive everywhere, since a zero in its eigenvalue equation forces zeros at all neighbors. Equality on each edge now forces the unit directions to satisfy $q_x=a_{xy}q_y b_{xy}^{-1}$. These unit quaternions give the required vertex gauge. Conversely, multiply a nonnegative scalar top eigenvector by these directions to attain equality. Such a scalar eigenvector exists by taking absolute values of a maximizer. The graph is bipartite, so its covariant operator norm equals its top eigenvalue.

On the compact complement of $U$ the norm is therefore at most $s_Q<\lambda_Q$. An empty complement needs no negative term. For any $s_Q<s'<\lambda_Q$ with $s'>0$, a neighborhood $U'$ of the identity pair, contained in $U$, has top eigenvalue greater than $s'$. Write $|U'|$ for its positive product Haar probability. On $U$ the even trace is nonnegative. Outside $U$ it is at most $4|Q|s_Q^{2k}$. Expand the even walk trace as in (12), now integrating against $J_Q$. Every single closed-walk covariance is nonnegative by the positive transfer applied to the centered loop. Thus one may again discard walks that leave $Q$ after integration. For the unrestricted connected walk sum at lag one this gives

$$
 \widehat D_{2k}(\varnothing)\ \ge\
 \frac{1}{4|Q|}\int J_Q(a,b)\operatorname{Tr}A_Q^{2k}\,da\,db
 \ \ge\ \frac{j_Q|U'|}{8|Q|}(s')^{2k}-C_Qs_Q^{2k}.
 \tag{15}
$$

Here $C_Q$ is a uniform upper bound for $|J_Q|$ from the marginal bounds above. Given $w>1/6$, first choose the side $b$ so that $\lambda_Q\ge6(1-1/b)>1/w$, then choose $s'>\max(s_Q,1/w)$. All constants are now fixed before $k$ or the ambient volume varies. This proves divergence at $w$ on every torus containing the patch and in every full-lattice periodic limit, by passage at fixed $k$ on bounded continuous loops. For an individual smaller torus use its entire spatial slice as the patch. Its scalar top eigenvalue is six and the proof of the density bound is unchanged.

Connected loop coefficients are at most one by Cauchy–Schwarz. Erasing immediate reversals preserves the loop, its mean and its covariance. Appending the connector and applying the tree estimate after (12) proves the radius $1/5$ at lag one. For lag $d\ge1$ apply the spectral moment argument of (7) to each centered loop at lag one. Its variance is at most one, so its coefficient at lag $d$ is at least its lag-one coefficient raised to the power $d$. Zero variance gives zero at both lags. Write $\widehat N_n(d)$ for the sum over nonbacktracking paths with the given endpoints and connector. By convexity and the count of paths,

$$
 \widehat N_n(d)\ \ge\
 \frac{\widehat N_n(1)^d}{(6\cdot5^{n-1})^{d-1}}\qquad(n\ge1).
$$

At fixed $d$ the limsup of the $n$-th root is therefore at least $5^d/5^{d-1}=5$, and the path count bounds it above by five. This argument also passes to every periodic limit at fixed $n,d$. It proves the centered statement without a separation near the end of a time period.

## Scope and the twin tests

**PROVED.** Positive local decay can coexist with the information obstruction. To see the distinction, put an independent time chain at each spatial site. Use signs and the transition $P(a,b)=(1+r ab)/2$ with $0<r<1$. Multiplication gives $P^s(a,b)=(1+r^s ab)/2$. On the periodic chain the pair probability is $P^t(a,b)P^{T-t}(b,a)/\operatorname{Tr}P^T$. The one-time sign is fair and its time correlation is $q=(r^t+r^{T-t})/(1+r^T)\le2r^d$. On any finite support expand two functions in the orthonormal products of signs. Only equal nonempty subsets contribute to the covariance, each with factor $q^{|S|}\le q$. Cauchy–Schwarz gives the bound $2\|F\|_\infty\|G\|_\infty r^d$ on every rectangle. Yet the mutual information for $M$ sites is at least $Mq^2/2$ by the binary inequality above and independence between chains. This example separates the two requirements. The Wilson lower bound itself comes from the Wilson integral.

**ARGUED, scope of (k1)–(k6).** The flat exterior in (k1) supplies no estimate for the time covariance of spatial links. The test is at $\beta\ge1$ and uses no numerical comparison with $4G_3$. In (12) and (14) we pay the probability of a *finite* patch near the identity under the joint law, as required by (k6). The patch size and its probability are fixed before the walk length tends to infinity. For (k2), a coexistence argument must show that the ordinary periodic boxes at one fixed coupling select a mixture with positive weights and distinct means for a slice test. Equations (6) and (10) require no phase choice.

For (k3), the matched compact $U(1)$ rotation trace is $\cos(\theta_A-\theta_B)$. It is the sum of the cosine-cosine and sine-sine two-time products. Each has nonnegative expectation by the positive Wilson transfer, since the circle kernel is also $e^{\beta u\cdot v}$. The same site degree, flat-patch test and tree count give the same path threshold. The equality test on labels preserves each positive form. Centering gives the sum of the two covariances. In the density proof use $W=\cos\theta_p$ in $P_a$. Its Haar variance is $1/2$ by circle symmetry, and equality in the adjacency comparison gives vertex phases. The information proof also transfers with $v=1/2$ and the circle one-bond mean in (1).

For (k4), a five-dimensional lattice has eight spatial neighbors and seven forward choices. Replacing six and five by eight and seven in the path proofs gives the corresponding threshold $1/7$. No transition location enters this calculation. The spin twins in (k5) have no spatial gauge-loop pair on which to apply the Wilson trace identity. The independent chains above test the logical step from local decay to whole-slice mixing. [Crux card, §3](gap-purity-crux-card.md#3-the-test-for-new) · [Check 1983, the six tests](gap-direction-fable-check-astra62.md#section-5-the-threshold-the-seed-and-the-tests)

**GUESSED.** A weight that decreases with repeated visits to the same bonds could change the sum in (11). To use it for (M-1r) one would need an upper bound on the actual nonlinear response with that weight. Neither the one-bond harmonic nor the matching-label rule gives such a bound.

## Summary

**PROVED by hand, author only.** At finite $\beta>0$ the true Wilson slices retain at least $M a_\beta^{2d}/2$ nats in $M$ disjoint plaquette signs. A mixture of product laws must pay this amount in forward relative entropy plus log label count. On long rectangles even its affinity can tend to zero for any fixed count. Locally, the annealed signed path series has radius exactly $1/5$ after all immediate reversals have been removed. The same radius holds after subtracting the loop means, both on tori and in their full-lattice limits at fixed lag. Closing bonds by matching finite local Wilson data gives that radius for the uncentered rooted tests. Both the Haar slope and the exact first harmonic put the proposed per-bond weight strictly above $1/5$ in the requested range. These results concern specified comparisons. A bound on a single named covariance can hold alongside them.

The argument uses normalized Haar measure, finite-volume transfer positivity, elementary spectral theory and the probability inequalities proved above. There is no computed proof step, numerical run or Lean certificate. Independent review remains pending.

RESULT: M-1r remains open. Proved obstructions for static annealed product comparisons and for signed nonbacktracking path sums, including the stated Wilson-dependent matching rules, at every candidate coupling.
