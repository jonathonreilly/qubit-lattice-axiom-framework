## Repo search

**CITED. Continuation at `ec9bb4efd`.** The target-specific prior note is absent at this pin. I searched Markdown and TeX on `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141`. `cumulantsAtSeparation`, `cumulantsOnTheWindow`, `tieOfThePairs`, `ShapesOfAPair`, `gap.weak.cumulant` and `terminal pair calibration` gave no hits. I also searched for `free curvature kernel`, `mixed cumulant`, `interacting matching` and `separated quadratic`. PR 10114's `LGF.md` (41) bounds the difference between each free lattice curvature entry and its continuum value by $2^{1002}(r^{-5}+T^{-4})$ for $1\le r\le T/4$, where $T$ is the side in lattice units. `TSE55.md` 474–477 uses that bound for its free term. Its source and interaction hypotheses still enter separately. Main's `out-lsc.md` 712 handles a zero test. Here both tests have positive mass. `CODEX_REVIEW_LARGE.md` 134 on PRs 10114 and 10133 gives a common-sign example separating source nonvanishing from spatial control. Row 1847 owns the block step. Its check accepts the obstruction in the release's step form and rejects using row 1846 as evidence for a pair floor of $2^{8089}$. [Step check](gap-weak-step-fable-check-grok.md#L148-L152)

**CITED.** A search for `positive correlation` and `reflection positivity` with `plaquette` found the reflected-plaquette Gram inequality in main’s `DERIVATION_ATLAS.md` 261. PR 10114’s `MASS_GAP_LOCAL_BLOCK_ASTRA.md` (8) treats a centred simple spatial loop in the ground state at one time step. The search for `temporal plaquette` with `eigen` or `character` also found `spatial-wilson-mixing-20260907/reviews/NATIVE_REVIEW.md` 11. It certifies a nonzero off-diagonal entry at one anisotropic parameter. These hits do not estimate this torus covariance.

**CITED.** At checkout `763c2d38a`, the target-specific prior note is absent. The November 8 digest covers main and PRs 10114, 10133, 10134 and 10141. I checked the nearest hits. Main's `out-lsc.md` 572–580 bounds a last-scale integral at an admitted coupling. PR 10141's `ag1.md` 1173–1194 needs the history estimates and threshold as inputs. Its `fp1.md` 142–168 and `tp1.md` 71–88, 342–358 treat flat fibres and free curvature. PR 10114's `RTARGET.md` 695–711 gives a covariance bound at the trivial background. Its `K4MATCH.md` 538–550 leaves interacting matching open. A search for the release's window and pair-tie identifiers in the YM4D research and soft-route paths, on those refs and PR 10144, found no match. Registry R12 asks for transport from order-one coupling. The related H-C4c entry concerns a remainder column. Neither owns this terminal pair. [Lead's search](prior/repo-search-2026-11-08.md) · [Registry](open-registry.md)

**CITED.** Row 1842 supplies the sharp cutoff for the old window and the obstruction at the step. Row 1839 gives the band in bare Wilson units. The present target is the two-source estimate in the pair calibration. I use the public text of Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, on Tadeusz Bałaban's method. The outline and CA-I downloaded at `31a47c543775` have the same Git blobs at `2bc0658f91d2`. Local `GapChain/Stage0.lean` 9–15 identifies the imported YM4 Lean release as `3932084a9b82`. [Row 1842](gap-weak-floor-astra62.md) · [Band ledger](gap-band-ledger-opus.md) · [Release import](../lean/gapchain/GapChain/Stage0.lean#L9-L15)

## Plan

1. Check the prior-work note, repository search, and open rows for overlap.
2. Read the floor result and band ledger. Locate the exact cumulant statement, bump geometry, and constants in the indexed sources and Lean release.
3. Derive and test a bound at the prescribed separation. Record each condition and the proof status of each step.
4. Compute the floor that the bound permits, state the remaining step hypothesis, and update the ladder.

## The pair that calibration reads

**CITED.** Write $G=g^{-2}$, $P=G+2B$ and $n=P^{1/95}$. At a passage of positive depth $K$, $G<x=x_K\le P$. For every torus of side $s\ge\exp((\log P)^3)$, the release takes a radial tent of support radius $99n/100$, flat to radius $99n/200$. The second tent is its translate by $7n/2$ on axis zero. Let $S$ be their Wilson Ursell function and $J$ their inverse-eighth kernel. The consumer uses a real $S$, $a=9/\pi^4$, $J\ge10^{-8}/16$, and
$$
|x^2 S-\alpha_K^2 aJ|\le C x^{-1/100}.
$$
Its response theorem gives $|\alpha_K-1|\le c x^{-1/2}$, with $c=6C_*/[(3/4)\,\mathrm{slopeConst}(L)]$. The proof then bounds $|\sqrt{aJ/S}/x-1|$. It uses only two insertions and the given two tents. [Shapes](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/ParameterData/ShapesOfAPair.lean#L6-L14) · [Consumer](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/TotalDensitiesGiveASystem/TheTieOfThePairsToTheMeasureProof.lean#L248-L318)

## What the two-point results supply

**CITED.** Outline F2 calls for “extraction of the leading two-point term.” Its Proposition 7.3 uses a witness level with further levels available above it. CA-II 71279–71383 assumes the three parts of Gaussian extraction, the source lemma and the large-field bounds. It gives a relative error of at most $1/4$ under its depth and coupling conditions. The text identifies an incomplete step in part (b) of Gaussian extraction. CA-III 74320–74383 assumes run prolongation and the two-point law at a strong reference. Its physical distance satisfies $d\le1/40$. Neither result gives the error $Cx^{-1/100}$ on these terminal tents. The outline does prove the coefficient $9/\pi^4$ for the full free curvature. I use that coefficient below. [Outline F2](/Users/jonreilly/ym4d-lead/sa/YM4_sketch_500.tex:4289) · [Free coefficient](/Users/jonreilly/ym4d-lead/sa/YM4_sketch_500.tex:2019) · [Witness](/Users/jonreilly/ym4d-lead/sa/theorem_0_complete_account_raw_II.tex:71279) · [Prolongation](/Users/jonreilly/ym4d-lead/sa/theorem_0_complete_account_raw_III.tex:74320)

## The size of the signal on the prescribed tents

**PROVED for the Euclidean inverse-eighth integral.** Write $R=99n/100$ for the tent radius in this section. The centre distance is $d=7n/2$. The least distance between supports is $d-2R=38n/25$. Take $s\ge 12n$. Each cross-difference has a representative of length at most $d+2R<s/2$, so the shortest torus distance equals the Euclidean distance. Use physical Lebesgue measure. For the height-one tent, integration of its level sets gives
$$
m=\int f=\frac{\pi^2}{2}R^4\int_0^1(1-t/2)^4\,dt
=\frac{31\pi^2}{160}R^4.
$$
Let $U$ have density $f/m$ centred at the origin, and put $m_2=\mathbb E|U|^2$. The mean of $|u|^2$ on a four-ball of radius $r$ is $2r^2/3$. Integrating over the same level balls gives
$$
 m_2=\tfrac23 R^2\frac{\int_0^1(1-t/2)^6\,dt}{\int_0^1(1-t/2)^4\,dt}
     =\tfrac{635}{1302}R^2>R^2/3 .
$$
For $k(z)=|z|^{-8}$, $\Delta k=48|z|^{-10}$ is itself subharmonic off zero. On any ball avoiding zero, its spherical mean is at least its value at the centre. If $A_k(r)$ is the spherical mean of $k$ about $z$, then $(r^3A_k'(r))'=r^3 A_{\Delta k}(r)$. Integration gives $A_k(r)\ge k(z)+r^2\Delta k(z)/8$. Integrate over the radial law of $U$. Next average over the independent second tent. In the second average use the same inequality on $k$ and the usual subharmonic mean bound on $|z|^{-10}$. The two supports are disjoint, so every ball used here avoids zero. Thus
$$
 M:=aJ\ \ge\ 9(31/160)^2(99/350)^8\big(1+12m_2/d^2\big)>2^{-16}. \tag{1}
$$
For the strict inequality, $31/160>3/16$, $R/d=99/350>9/32$, and $12m_2/d^2>4(9/32)^2>1/4$. The lower bound exceeds $5\cdot 3^{20}/2^{50}>2^{-16}$ by $5\cdot59049^2>2^{34}$. Both the mass and the second moment enter this bound on the calibration signal.

**PROVED for the full free lattice reference.** Let $h=L^{-K}$ be the bare spacing, $K\ge1$, $L\ge2^{40}$, $G\ge2^8$, $G<x\le P$, $n=P^{1/95}$ and $s\ge\exp((\log P)^3)$. Take a periodic lattice of integer side $T=s/h$. Let $P_{\rm ex}$ be its counting-norm projection onto exact two-cochains. For the actual tent samples at plaquette centres put
$$
F_h=\tfrac32\sum_{p,q} f(x_p)f_2(x_q)P_{\rm ex}(p,q)^2 .
$$
Then $|F_h-M|\le2^{-20}x^{-1/100}$. In particular $|F_h/M-1|\le x^{-1/100}/16$. The estimate holds for every positive depth, including one step. It uses no lower bound on $n/R(x)$, where $R(x)$ now denotes the release's range.

### An explicit bound for the full free curvature

Use PR 10114's notation from `LGF.md` (1)–(8), (19)–(26) and (38)–(41). Put $T=s/h$. Write $G_T,G_\infty$ for its scalar lattice Green functions and $\Phi(v)=(4\pi^2|v|^2)^{-1}$. Its torus estimate gives $|\nabla_i^+\nabla_j^-(G_T-G_\infty)(v)|\le2^{712}T^{-4}$ for $|v|\le T/4$. Keep this bound. The coefficient $2^{1002}$ of the short-distance error in its (41) costs too much at depth one. The following estimate replaces just the infinite-lattice remainder at the distances used here. [LGF, §§2–5 and 8](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f76f6c649cff7dffbab664d8976e680e8f287fe9/.claude/science/toe-ruleset-20261021/agents/ym4d-proof/LGF.md)

Let $u(v)=(1-e^{-|v|^2/4})\Phi(v)$. On $[-\pi,\pi]^4$ set $q(z)=\sum_j z_j^2$, $\lambda(z)=\sum_j(2-2\cos z_j)$ and
$$
H(z)=(e^{iz_i}-1)(1-e^{-iz_j})
\left[\lambda(z)^{-1}-\sum_{k\in\mathbb Z^4}
              e^{-q(z+2\pi k)}/q(z+2\pi k)\right].
$$
The Fourier coefficient of $H$ at $v$ gives $\nabla_i^+\nabla_j^-(G_\infty-u)(v)$ in the convention of LGF (6)–(7). Its sign convention does not affect the bound. For a real frequency $p$, vary one coordinate by $w$. If $0<t=|p|\le1$ and $|w|\le t/8$, then
$$
\Re q(z)\ge47t^2/64,\qquad
|\lambda(z)-q(z)|\le (9/8)^4t^4/6<(9/32)t^4 .
$$
The Taylor bound uses $\cosh(9/8)<2$ and $\sum |z_j|^4\le(9t/8)^4$. It gives $|1/\lambda-1/q|<1$. Also $|(1-e^{-q})/q|\le1$ by integration along the unit interval. For $k\ne0$, $|p+2\pi k|\ge\pi|k|$ and $\Re q(z+2\pi k)\ge(7/10)|p+2\pi k|^2$. The absolute sum of these aliases is less than one. Indeed their denominators exceed one, and the exponential sum is at most $(1+2/63)^4-1<1$, using $e^{-(7/10)\pi^2}<1/64$. The product of the two difference factors is at most $((9/8)e^{1/8}t)^2<2t^2$. Thus $|H|\le8t^2$ on this disc.

If $|p|\ge1$, use $|w|\le1/16$. Then $\lambda(p)\ge4|p|^2/\pi^2>1/3$. Its change is at most $2|w|\cosh(1/16)<1/6$. The zero-alias term has modulus at most two and the other aliases still sum to less than one. The product of the difference factors is at most $(1+e^{1/16})^2<5$. Thus $|H|\le64$ on this disc. Both alias estimates give local uniform convergence. Cauchy's formula now bounds the $j$th derivative in any one coordinate by $8j!8^j t^{2-j}$ in the first region and $64j!16^j$ in the second.

Take $r=|v|\ge2^{40}$ and $b=1/r$. Choose a coordinate $l$ with $|v_l|\ge r/2$ for integration by parts, independent of the two differences. The ball $|p|<b$ contributes less than $r^{-6}$ to the normalized Fourier coefficient. Outside that ball integrate seven times. The torus faces cancel. The surface factor on $|p|=b$ is $b^3/(8\pi^2)<b^3/64$. For $j=0,\ldots,6$ the boundary term is at most
$$
r^{-6}\,8j!8^j2^{j+1}/64 .
$$
Their sum is less than $2^{35}r^{-6}$, since each coefficient is at most the last one, which is below $2^{32}$. In $b\le|p|\le1$ the normalized integral of $|p|^{-5}$ is below $r/64$. Its contribution after differentiation is below $2^{38}r^{-6}$. In $|p|\ge1$ it is at most $64\cdot7!16^7(2/r)^7<2^{54}r^{-7}$. Adding proves
$$
|\nabla_i^+\nabla_j^-(G_\infty-u)(v)|\le 2^{39}r^{-6}.
\tag{2}
$$

Let $D_{ij}$ now denote an entry of the continuum curvature matrix, with $i,j$ labelling planes. For each fixed pair of planes tile each copy of the torus by cubes of side $h$ centred at its plaquette barycentres. For integration points $v,w$ let $p,q$ be the two cell centres. A nonzero rounded or unrounded test product places $v,w$ in the two radius-$n$ balls. This uses $R+h<n$. Their distance is at least $3n/2$. The base-point differences and all their two-difference stencils then have physical lengths between $n$ and $6n$. Here $s\ge P^{28}\ge 24n$, since $\log 2>2/3$ and $(8\log 2)^2>28$ when $P\ge 2^8$. The bound on the torus Green function applies.

In each nonzero term of the curvature formula LGF (39), the planes share an axis. If the remaining axes are $l,m$, the midpoint of the stencil is the base-point difference plus $(e_l-e_m)/2$ in lattice units. This is exactly the difference of the two plaquette barycentres. The scalar difference of $\Phi$ is the unit-square average of $\partial_l\partial_m\Phi$ on that stencil. The first Taylor term about its midpoint integrates to zero. LGF (25) bounds each fourth derivative by $2^4 5! |v|^{-6}$ in lattice units. The displacement from the midpoint has $\ell^1$ norm at most one. Thus the Taylor error is at most $2^{11}(n/h)^{-6}$. LGF (26) bounds the two-difference error from $u-\Phi$ by $2^{30}(n/h)^{-6}$ using the same integral representation. Add (2), then sum at most four scalar terms. Moving the continuum entry from the cell centres to $v,w$ costs at most $2^{12}h n^{-5}$, by the third derivative bound $2^3 4!$ and total displacement at most $4h$ in $\ell^1$. For the full exact-cochain covariance $P_{\rm ex}$ this gives
$$
|h^{-4}P_{\rm ex}(p,q)-D_{ij}(v-w)|
\le 2^{42}h^2 n^{-6}+2^{12}h n^{-5}+2^{714}s^{-4}
\le 2^{-27} x^{-1/100} n^{-4}.
\tag{3}
$$
Indeed $h\le2^{-40}$, $n^{-1}=P^{-1/95}\le x^{-1/100}$, and $2^{714}(n/s)^4\le 2^{-40}x^{-1/100}$ since $s\ge P^{28}$ and $P^{112-4/95-1/100}\ge2^{888}>2^{754}$.

The continuum formula is $D(z)=(\pi^2 |z|^4)^{-1}\Lambda^2(I-2\hat z\hat z^t)$. Thus $|D_{ij}(v-w)|<n^{-4}/45$ on these cells. In taking the difference of squares in (3), their sum in absolute value is below $n^{-4}/20$. Rounding the two tent weights costs at most $6h/n$, since each height is at most one and each slope is below $3/n$. Each integration region has volume at most $(\pi^2/2)n^4<5n^4$. There are 36 ordered plane pairs. The three colours give a Wick factor $3/2$. Hence
$$
\begin{split}
F_h&:=\tfrac32\sum_{p,q} f(p)g(q)P_{\rm ex}(p,q)^2,\\
|F_h-M|&\le1350\left(2^{-27}/20+6\cdot2^{-40}/45^2\right)x^{-1/100}
< 2^{-20}x^{-1/100}.
\end{split}
\tag{4}
$$
Here $g(q)$ denotes the second tent. Each pair of integration cells has volume $h^8$, which cancels the two factors $h^{-4}$. The squared Frobenius norm of the continuum matrix is $6/(\pi^4|z|^8)$. This identifies the integral in (4) with $M$. CA-II proves the Wick identity for the full free field at 69682–69733. Formula (4) supplies the size at finite spacing and at the actual separation. [CA-II, Gaussian identity](/Users/jonreilly/ym4d-lead/sa/theorem_0_complete_account_raw_II.tex:69682)

## The interacting term

**PROVED for the finite Wilson measure.** The following test locates a problem with using only a two-point curvature propagator. Write the plaquette holonomy as a unit quaternion $U_p=(t_p,v_p)$. At a fixed positive terminal $x$, set
$$
Y_p=\sqrt{2x(1-t_p)}\,v_p/|v_p| .
$$
Set $Y_p=0$ at the identity. The event $U_p=-1$ has zero measure. Indeed the torus plaquette uses one of its bonds once. Conditional on all other bonds, its law has a density with respect to translated Haar measure. All the tori here have more than two bonds along each axis. Thus $|Y_p|^2=2x a_p$ almost surely.

Each $Y_p$ transforms by the adjoint rotation at its base vertex. A gauge transformation at that vertex leaves the Wilson law invariant. For plaquettes in different tents the base vertices are distinct, since their physical distance exceeds $n$. They admit independent rotations. It follows that $\mathbb EY_p=0$ and $\mathbb E Y_p^iY_q^j=0$ for every $i,j$. Expand the definition of the fourth joint cumulant of four centred variables. The two cross pairings vanish, giving the exact identity
$$
x^2 S=\tfrac14\sum_{p,q}f(p)g(q)
        \sum_{i,j=1}^3 \kappa(Y_p^i,Y_p^i,Y_q^j,Y_q^j).
\tag{5}
$$
In particular, Wick contraction of the *untransported* two-point Wilson tensor gives zero on this pair. If the Wilson pair has the leading term $\alpha_K^2 M$, formula (5) places that term in the summed fourth cumulant in these coordinates. In a common colour frame, obtained by parallel transport along a specified path, cross pairings can contribute. One must then estimate the transported law. Formula (5) tests the method on the actual Wilson measure. It gives no sign or upper bound for the fourth cumulant. [Wilson action and sourced observable](/Users/jonreilly/ym4d-lead/sa/YM4_sketch_500.tex:248)

**CITED.** The outline's GCB49 expands the nonlinear Wilson readout under the cut Gaussian law in a flat chart. The change of measure is a separate step. The clean-box comparison uses a pointwise bracket bound for the history sum and conditions on the exterior. Its old-activity term has only logarithmic decay in the displayed estimate. Even a bound by $(\log x)^{-m}$ for fixed $m>0$ does not give $O(x^{-1/100})$, since $x^{1/100}/(\log x)^m\to\infty$. The extraction also uses extra levels above the witness. At the terminal level there are none in the given prefix. [Flat-chart law](/Users/jonreilly/ym4d-lead/sa/YM4_sketch_500.tex:28089) · [Clean histories](/Users/jonreilly/ym4d-lead/sa/YM4_sketch_500.tex:26247) · [Old-activity term](/Users/jonreilly/ym4d-lead/sa/YM4_sketch_500.tex:26656)

There is also a loss from the size of these particular tests. The outline needs $p_0^2\hat{\mathsf d}^{\,8}(\log x)^{3\mathfrak p_0-q}\to0$ to control a mixed error. With $\hat{\mathsf d}=n$ in terminal units, its factor $n^8=P^{8/95}\ge x^{8/95}$ outgrows every fixed power of $\log x$. For any fixed $q$, this majorant misses the terminal estimate as $x$ tends to infinity. [Source error at the witness](/Users/jonreilly/ym4d-lead/sa/YM4_sketch_500.tex:26131)

**PROVED on the Wilson measure, for a bounded number of steps.** The error from replacing the plaquette action by $b_p=|v_p|^2/2$ can be priced separately. Write $\beta=x_0$. The one-plaquette transfer estimate of row 1149 gives $\mathbb E e^{\beta a_p/2}\le z_{\beta/2}/z_\beta$ on the periodic torus. The check covers any period. The Haar density of $t=1-\operatorname{Re}\operatorname{tr}(U)/2$ is $(2/\pi)\sqrt{t(2-t)}$ on $[0,2]$. In the integral for $z_{\beta/2}$ substitute $t=2u$. The ratio of the transformed density to the original on $[0,1]$ is at most $2\sqrt2$. Hence $\mathbb E a_p^j\le3j!(2/\beta)^j$. [One-link ordering, (16)](gap-solve4-astra62.md#L216-L222) · [Periodic trace check](gap-solve6-check-opus.md#L42-L48)

The quaternion identity gives $0\le b_p\le a_p$ and $a_p-b_p=a_p^2/2$. Expand the difference of two covariances into $\operatorname{Cov}(a_p-b_p,a_q)+\operatorname{Cov}(b_p,a_q-b_q)$. Cauchy–Schwarz with the second and fourth moments above bounds it by $96\sqrt3/\beta^3<192/\beta^3$. Each tent has total plaquette weight at most $30(n/h)^4$ by the cell count in (4). Let $S_b$ denote the covariance of the two $b_p$ sums in this same Wilson measure. At positive passage $\beta>P\ge x$ and $P\le3x/2$ if $4B\le G$. Thus
$$
x^2|S-S_b|\le 2^{18} x^2(n/h)^8/\beta^3
             \le 2^{19}L^{8K}x^{-1+8/95}.
\tag{5a}
$$
In particular this error is at most $2^{-20}x^{-1/100}$ whenever
$$
8K\log_2 L+39\le (1721/1900)\log_2 x .
\tag{5b}
$$
For example, $L\le2^{41}$ and $G\ge2^{2000}$ suffice through depth five, since $8\cdot5\cdot41+39<1800<(1721/1900)2000$. At $G\ge2^{2800}$ they suffice through depth seven. These are bounds on the actual nonlinear readout. In $SU(2)$, $b_p=(3-\chi_{\rm adj}(U_p))/8$ since $\chi_{\rm adj}(U_p)=4t_p^2-1$. Thus $S_b$ is exactly $1/64$ times the weighted sum of the adjoint-plaquette covariances. This correlation still uses the interacting law, even at depth one. At unbounded depth the factor $L^{8K}$ in (5a) prevents this moment estimate from closing the comparison.

### A strict Wilson lower bound on aligned tents

**PROVED for every positive depth and finite allowed torus in this subfamily.** Put the first tent centre on the time-zero site plane. Suppose $j=(7n/2)/h$ is an integer. For instance, $P=2^{1900}$ gives $n=2^{20}$ and this alignment at every depth for a tent centred at the origin. Let $N=s/h$, $V=N^3$, $E=3V$ and $W=\sum_p f(p)$. For every bare $\beta>0$ define the positive constants
$$
D_0=\lceil 2\beta V(2W+1)\rceil,\quad J_0=2(D_0+2)^{3E}+1,
\qquad d_0=\frac{\min(1,\beta/2)^{J_0-1}}{J_0!}.
$$
Then the actual Wilson Ursell function at the stated separation satisfies
$$
 S\ \ge\ \big(e^{-3\beta E}d_0^4\big)^N>0. \tag{5c}
$$
This bound concerns the finite torus itself. Its right side tends to zero as the volume increases. It does not bound $x^2S$ below by a fixed fraction of (1).

**Proof.** Write $R=99n/100$. Choose an integer $m$ with $R+h<mh<7n/4$. The first insertion is inside the time slab $[-m,m]$ in lattice units. Its weights and real plaquette traces are invariant under time reversal there. Write $\mathcal T$ for the one-slice Wilson transfer operator on spatial gauge-invariant functions and $Q$ for the slab operator with the centred insertion $A(f)-\mathbb E A(f)$, where $A(f)=\sum_p f(p)a_p$. Time reversal gives $Q=Q^*$. The translated slab has the same operator. The empty gaps have integer lengths $u=j-2m>0$ and $v=N-j-2m>0$. With normalized Haar measure, $0<Z=\operatorname{Tr}\mathcal T^N\le1$. The upper bound follows from $e^{-\beta\sum a_p}\le1$. Thus
$$
 S=Z^{-1}\operatorname{Tr}(Q\mathcal T^u Q\mathcal T^v)
  =Z^{-1}\|\mathcal T^{u/2}Q\mathcal T^{v/2}\|_{\rm HS}^2 .
$$
This is the reflected-bump identity in the account and its local port. For strictness the account uses a separate two-point theorem. Here a diagonal matrix element will give a finite lower bound. [Reflected observable](port/p9-witness.md#L483-L491) · [Use of the two-point theorem](/Users/jonreilly/ym4d-lead/sa/YM4_sketch_500.tex:26204) · [Periodic Wilson trace](gap-solve6-check-opus.md#L42-L48)

Write $\mathcal T=H\mathcal K H$, where $H=\exp[-(\beta/2)\sum_{p\text{ spatial}}a_p]$ and $\mathcal K$ is the product of the $E$ single-link convolutions with $e^{-\beta(1-\cos\theta)}$. The gauge projection acts as the identity on this space. There are $E$ spatial plaquettes, so $H\ge e^{-\beta E}$. On spin $l/2$, with $l$ a nonnegative integer, the single-link eigenvalue is
$$
 k_l=e^{-\beta}\sum_{t\ge0}\frac{(\beta/2)^{l+2t}}{t!(l+t+1)!},
 \qquad -\partial_\beta\log k_l\le1-l/\beta .
$$
To obtain the series, expand $e^{(\beta/2)\chi_1}$ in powers, where here $\chi_l$ denotes spin $l/2$. The multiplicity of $\chi_l$ in $\chi_1^{l+2t}$ is $\binom{l+2t}{t}-\binom{l+2t}{t-1}$ by the $SU(2)$ tensor rule (the second term is zero at $t=0$). Divide the character coefficient by $l+1$ for convolution. Each term of $e^{\beta}k_l$ has degree at least $l$, giving the derivative bound. All $k_l$ are positive, so $\mathcal T$ is positive and injective. The link series has a factorial tail at fixed $\beta$. Its sum over spins with multiplicities $(l+1)^2$ is finite. Hence the finite product, and then $\mathcal T$, are trace class. Its physical space contains an orthonormal character of a fixed simple spatial plaquette loop for each spin. Thus it has arbitrarily many positive eigenvalues. [Single-loop convolution in PR 10114, (5)–(8)](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f76f6c649cff7dffbab664d8976e680e8f287fe9/.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_LOCAL_BLOCK_ASTRA.md#L106-L149)

Take the first $J_0$ orthonormal transfer eigenvectors $\psi_i$, in order of decreasing eigenvalue $\lambda_i$. Then $\eta_i=\mathcal K^{1/2}H\psi_i/\sqrt{\lambda_i}$ are orthonormal. For a time-like plaquette on spatial edge $e$, its insertion between two slices replaces one link convolution by its negative $\beta$ derivative. On this diagonal matrix element, after division by $\lambda_i^{2m}$, its value is the expectation of $-\partial_\beta\log k_{l_e}$ in $\eta_i$. This follows by cancelling the other $2m-1$ transfer powers and taking out $\mathcal K^{1/2}$ on both sides. A spatial plaquette insertion on a slice has expectation at most two in $\psi_i$. The positive half powers of $\mathcal K$ put the vectors in the domain of the link spin operators by the factorial tail of the displayed series.

Average $Q$ over spatial translations and denote the result by $\bar Q$. The total time-like weight on each edge in direction $b$ is now $w_b=V^{-1}\sum_{p\parallel(0,b)} f(p)\ge1/V$. Each of the three time-like orientations has a plaquette centre inside the flat core. The centring subtracts a nonnegative mean. Put $H_{\rm spin}=\sum_e l_e$, the sum of the link labels in the product character decomposition. The last two bounds give
$$
 \langle\psi_i,\bar Q\psi_i\rangle/\lambda_i^{2m}
 \le 2W-(\beta V)^{-1}\langle\eta_i,H_{\rm spin}\eta_i\rangle .
$$
The space $H_{\rm spin}\le D_0$ has rank at most $(D_0+2)^{3E}$. On each link, $\sum_{l=0}^{D_0}(l+1)^2\le(D_0+2)^3$. The gauge constraint only reduces the rank. The sum of squared projections of the $J_0$ orthonormal $\eta_i$ into this space is at most its rank. For some $i$ the squared projection is below $1/2$, so the spin expectation exceeds $(D_0+1)/2$. The chosen $D_0$ makes the normalized diagonal of $\bar Q$ at most $-1$. At least one spatial translate of $\psi_i$ therefore has normalized diagonal at most $-1$ for $Q$. It has the same eigenvalue, since translations commute with $\mathcal T$.

It remains to bound $\lambda_{J_0}$. Use the span of the $J_0$ characters $\chi_l(U_C)$, $0\le l<J_0$, for one simple spatial plaquette loop $C$. Its four distinct edges carry label $l$, and the other edges carry zero. These characters are orthonormal because $U_C$ has Haar law under the spatial product Haar measure. On their span $\mathcal K\ge e^{-\beta E}d_0^4$, by the $t=0$ term of $k_l$ on each edge. Apply the min-max principle on the inverse image of this span under $H$. It gives $\lambda_{J_0}\ge e^{-3\beta E}d_0^4$. The squared diagonal of $\mathcal T^{u/2}Q\mathcal T^{v/2}$ in the translated vector is at least $\lambda_i^{u+v+4m}=\lambda_i^N$. Inserting it in the trace and using $Z\le1$ proves (5c). This supplies strict sign without a distance-window hypothesis. Its volume dependence prevents the required calibration.

## The error budget for calibration

**PROVED, conditional calibration bound.** Suppose a Wilson estimate supplies $D\ge0$ and $G_I$ such that
$$
|x^2 S-\alpha_K^2 F_h|\le D x^{-1/100}
\qquad(G\ge G_I)
\tag{6}
$$
uniformly at every positive passage and on every specified torus. This is the remaining interaction estimate. Equations (1)–(4) do not establish (6). Let $c$ come from the response bound above. Define
$$
Y_{\rm pair}=\max\left\{2^{18},\ G_I,\ (9c)^2,\
               [4(2^{16}D+1/12)]^{100}\right\}.
\tag{7}
$$
Keep $2^{18}$ from row 1842's list of pair inputs. The free estimate alone needs $2^8$. Fix $G_0\ge Y_{\rm pair}$ before varying $G\ge G_0$. Put $t=(G_0/x)^{1/100}\le1$. The response gives $|\alpha_K-1|\le t^{50}/9\le t/9$, so $|\alpha_K|^2\le81/64$. The absolute Wilson error in the requested normalization is at most $(D+81\,2^{-26})x^{-1/100}$ by (4) and (6). For $q=x^2S/M$, the relative free error and (1) give
$$
 |q-\alpha_K^2|\le (2^{16}D+1/12)x^{-1/100}\le t/4,
 \qquad |\alpha_K^2-1|\le19t/81 .
$$
Here $81/1024<1/12$. Thus $|q-1|\le(157/324)t<t/2$, and $S>0$. If $q\ge1$, $1-q^{-1/2}\le(q-1)/2$. Otherwise $q^{-1/2}\le(1-t/2)^{-1/2}\le1+(\sqrt2-1)t$ by convexity between zero and one. Hence, with one coefficient independent of $G,K,s$,
$$
 |q-1|,\quad\left|\frac{\sqrt{aJ/S}}{x}-1\right|
 \ \le E_{\rm cal}\,x^{-1/100},\qquad E_{\rm cal}=\tfrac12G_0^{1/100}. \tag{8}
$$
The release's additional small-error test $|2E_{\rm cal}|^{100}\le G_0$ now holds with equality. [Pair inputs](gap-weak-floor-astra62.md#L21-L27)

Formula (7) is a sufficient reference floor, conditional on (6) and the response bound. For example, $G_I\le2^{1801}$, $D\le1$ and $c\le2^{897}$ suffice at $G=2^{1801}$. Indeed $4(2^{16}+1/12)=2^{18}(1+1/(3\cdot2^{18}))$, and the hundredth power of the parenthesis is below two by the binomial bound $\sum_{j\ge0}(100/(3\cdot2^{18}))^j<2$. These are requirements on the Wilson estimate and the response. More generally a proposed reference floor $2^b$, $b\ge18$, passes this test if $G_I\le2^b$, $c\le2^{b/2}/9$ and $D\le2^{-16}(2^{b/100}/4-1/12)$.

## Moving the observation level

**PROVED, numerical window.** There is a better choice than the terminal level for one part of the old test. Set $A=2^{12}L$ and $p=x_{K-1}$. Use only positive passage, $4B\le G$ and $|p-x|\le2B$. Then $P<p\le 2P$. The same physical tents have scale $Ln$ in the preceding level's units. Both inequalities
$$
A\lceil p^{1/100}\rceil\le Ln\le p^{1/90}
\tag{9}
$$
hold if $P\ge L^{1710}$. In fact $\lceil p^{1/100}\rceil\le2P^{1/100}$ in this range. Also $P^{1/1900}\ge L^{9/10}\ge2^{36}>2^{13}$, which proves the left bound. For the right bound use $1/90-1/95=1/1710$ and $p>P$. The sharp terminal entry in row 1842 exceeds $A^{1900}$. Thus (9) saves more than $22{,}800+190\log_2 L\ge30{,}400$ bits **in the distance test**. The sufficient exponent is $1710\log_2 L$. It equals $68{,}400$ at the lower side bound $2^{40}$ and is larger for an admissible odd side.

**PROVED, transport of an estimate if available.** Suppose the preceding level supplies the bound $|p^2 S-\alpha_{K-1}^2 M|\le C_1p^{-1/100}$ for these same bare Wilson variables. Changing units by $L$ preserves $M$ by homogeneity. Assume the two response bounds with constant $c$ and take $x\ge(8c)^2$. Then $|\alpha_{K-1}^2-\alpha_K^2|\le5c/\sqrt x$ and $1-(x/p)^2\le4B/x$. Multiplication by $(x/p)^2$ gives
$$
|x^2S-\alpha_K^2M|\le C_1x^{-1/100}+M(5c/\sqrt x+6B/x).
\tag{10}
$$
The distances in (9) and the algebra in (10) do not by themselves supply the preceding-level estimate. In particular the use must cover $K=1$ (level zero), the same volume class and both original sources. The local gapchain imports the release. Its source tree here does not contain the window module. I have not verified those antecedents by a new application of the module.

**PROVED, test at $G=2^{2800}$.** An earlier level cannot rescue the old distance interval there, even if the level can be chosen separately for every passage. After $j\ge1$ backward steps with increments bounded by $2B$, put $p_j=x_{K-j}\le P+2Bj\le P(1+j)$. In those units the scale is $L^j n$. Even the outline's shape class allows a scale $D$ only if the support gap is at most $6D$. Thus $D\ge (38/150)L^j n>L^j n/4$. Its upper window would imply
$$
L^j/4 < P^{1/1710}(1+j)^{1/90} < 4\,2^{j/90}.
$$
But $L\ge2^{40}$ and $40j-2>2+j/90$ for $j\ge1$. At $j=0$ the support gap is less than $2^{31}$ and the lower window exceeds $2^{80}$. This test also rules out a mere change in the declared scale of the two whole tents within the outline's shape class. It leaves direct estimates for the measured pair open. [Shape conditions](/Users/jonreilly/ym4d-lead/sa/YM4_sketch_500.tex:26002)

## Ladder update

**PROVED, research hand proofs.** For the full free reference on the prescribed tents, $\log_2 G\ge8$ suffices for (4), uniformly in volume and depth. For the measured pair, (5c) gives a strictly positive finite-torus lower bound at aligned positions, at every depth, including $P=2^{1900}$. Its lower bound vanishes with increasing volume. The finite Wilson measure also obeys (5a). This bounds the error from replacing its plaquette action by $|\operatorname{Im}U_p|^2/2$ on the explicit range (5b). The connected covariance of those squared components still has to be compared to $\alpha_K^2 F_h$. The change of level saves at least 30,400 binary exponents in one geometric test. At $G=2^{2800}$ no level of the old window can test this pair under the stated increment bounds.

**ARGUED.** A lower Wilson endpoint needs (6) at all positive passages, with $D$ and $G_I$ small enough for (7). The compact-group moment estimate loses $L^{8K}$. The account's Gaussian extraction uses an additional comparison of measures. Assigning $D=1$ to the interacting measure on the strength of the free estimate would be **GUESSED**.

**What (a) must deliver.** For a proposed reference floor $G_0$, exhibit explicit $y_a,U_1,U_2,B,c$ with $\max(y_a,U_1,U_2,4B)\le G_0$. Here $y_a$ admits the repeatable step, and $U_1,U_2$ admit the passage window and the comparison of flows. Start from the bare Wilson weight. Return an admissible effective action after each exact marginal, for every incoming $u\ge y_a$ on the available range $\lceil u^{1/100}\rceil$. Give explicit decrements $0<\delta_1\le\delta_2\le2B$ with $u-\delta_2\le u'\le u-\delta_1$ at each step. Its first crossing from $\beta>P$ then takes at most $\lceil(\beta-P)/\delta_1\rceil$ steps. The last incoming value exceeds $P$, so $G<x_K\le P$. Carry the source normalization of the same Wilson insertions through this run, with $|\alpha_K-1|\le c/\sqrt{x_K}$ uniformly. At a change of level, preserve the two first source derivatives and the mixed second derivative of the original log partition function at zero, including the terms that depend only on the sources. For (7) at $G_0$ the response must satisfy $c\le\sqrt{G_0}/9$. The interaction budget (6) remains the obligation of (b). If the full release trajectory is used, each of the four remaining top-level witnesses $Y_i$ must also be at most $G_0$. For the purity chain the step must also preserve the ledger's exact trace quantity $X$. [Row 1842](gap-weak-floor-astra62.md) · [Band ledger, §5.2](gap-band-ledger-opus.md) · [Step obstruction and its scope](gap-weak-step-fable-check-grok.md#L148-L170)

**CITED.** Row 1847's checked obstruction applies to the release's form of density locality below the requested range. The ledger's weak endpoint is still existential. This note is research text. The calculations use the recorded Euclidean tents and plaquette-centre samples. The local gapchain contains the release imports. I could not check the imported window source in this checkout. The proofs above have no Lean kernel replay or separate review. Exact rational arithmetic served only to check the hand inequalities during drafting.

RESULT: log_2 y_F' is undetermined for the interacting Wilson pair. A reference exponent of 1801 suffices if (6) holds with $G_I\le2^{1801}$, $D\le1$ and $c\le2^{897}$. The finite-torus Wilson bound (5c) gives strict sign at aligned $P=2^{1900}$. No weak band endpoint moved.
