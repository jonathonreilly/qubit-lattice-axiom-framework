# Repo search

**CITED.** Row 1817, checkout `36c858056`. The target-specific prior note is absent. I searched `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141` in the full repository. Terms included “magsign”, “magnetic sign”, “127/4096”, “magnetic bridge odds”, “magnetic Fourier mode”, “one-step plaquette correlation” and “coarse covariance”. The exact search for the target name, the fraction and the magnetic bridge phrases returned no lines on any of the five refs.

- Main's `docs/RP_WILSON_TEMPORAL_GAUGE_BRIDGE_SIGN_AND_POSITIVITY_REPAIR_NOTE_2026-06-06.md`, lines 54–70, fixes the positive sign of the Wilson crossing weight. Main's `research/ym4d/library/lg1.md`, Lemmas 3–4, gives finite-torus reflection positivity and the mixed-product chessboard inequality. Both concern the transfer or its folds.
- `pr/10114:MASS_GAP_LOCAL_BLOCK_ASTRA.md`, lines 106–166, gives a positive lower bound for a centered simple loop one time step from itself in the ground state. Its elementary plaquette bound contains the factor $e^{-68\beta}$. `CODEX_REVIEW_SEAM.md`, lines 21–46 on that branch, retains the covariance of the coarse means even when the conditional covariance vanishes. Both files are in `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/`. The November 8 digest records these hits. Main’s `research/ym4d/library/out-tpi.md` treats the retained *free* background. [Prior search](prior/repo-search-2026-11-08.md)
- `pr/10133:MASS_GAP_CW_CROSSOVER_ATTACK.md`, lines 260–279 in the same directory, assumes entry near its contracting reference and transport of its sources in Theorem H′. Neither hypothesis evaluates the sign. The `pr/10141:research/ym4d/README.md`, lines 25–38, identifies a byte-identical snapshot. The search on `pr/10134` gave no target result.
- In this checkout rows 1143–1145 supply the fixed-box 4D partition estimate and the flat-field determinant. Row 1215 treats transverse fluctuations of local plaquettes in the vacuum. I use their flat-field analysis below. Row 1814 supplies the sign, the two bridge laws, and identity (7). Its binary transfers distinguish that identity from the full purity test. WMIX-SLICE owns a whole-slice criterion. Row 1812 owns the pinned block gap. I found no second owner for this test in the registry. [Direction row](gap-purity-direction3-astra62.md) · [Registry](open-registry.md) · [SU2 ladder](ladders/SU2.md)

## Plan

1. Check the SU2 ladder, direction row, prior work and registry for overlap.
2. Fix the finite-cube law, sign, times, and quantifiers from the indexed sources.
3. Test both inequalities with reflection positivity, sheet positivity, single-plaquette control, and the stated weak-coupling estimates. Record each implication and its hypotheses.
4. Check the same steps in weak compact U(1) and weak five-dimensional SU(2). Record what the result establishes on rung S5.

## The finite-volume question

**CITED.** Fix an admissible $L$, its calibration $M,g_0$, integers $r\ge1$, $b\ge4$, and $0<\tau\le r/8$ before $K$. Write $\ell=2048br$, $n=\ell L^K$, $s_r=rL^K$, $u=n/512$ and $q=u/4=bs_r$. Use the spatially weighted Wilson transfer, zero magnetic twist, and the projector onto the neutral sector. It averages over the eight electric cut choices. Flow each spatial slice for $s_r^2/8$ as in row 1814 (1). Let $W_x$ be its flowed $s_r$-square in plane 12. Let $H_x$ follow positive coordinate steps in order from the origin to $x$ on that slice. For spacetime dimension $d$ and axis exchange $\sigma=(12)$, write
$$
 B=n^{1-d}\sum_x\cos(2\pi x_1/n)\operatorname{Im}(H_xW_xH_x^{-1}),
 \qquad D=|B|^2-|B\circ\sigma|^2,\qquad F=\operatorname{sgn}D .
$$
The sign has square one almost everywhere and changes sign under $\sigma$. The circle uses the sine of the square angle and three half-turn generators. The five-dimensional theory uses the same quaternion formula and four generators.

Write $C_K=\mathbb E_u(F_0F_{2q})$. Row 1814 (2), (7) gives $C_K=\mathbb E_{\pi_u}m^2$ with $m=(I_+-I_-)/(I_++I_-)$. The bad endpoint event is $|m|>1/8$. Outside it $m^2\le1/64$, and everywhere $m^2\le1$. Hence a value above $127/4096$ rejects the odds clause on that cube. A value at most $1/4096$ proves the short-period odds clause there. Refuting the existential lemma requires a failing cube at each sufficiently late $K$ for each admissible choice of constants. The longer period has a different endpoint law. [Row 1814, equations (1)–(7)](gap-purity-direction3-astra62.md)

## What the fine plaquettes can pay

**PROVED by hand from POS and the release slope.** Mark a fine plaquette when its physical half trace is at most $-19/20$. On the neutral short torus the probability of a link-connected set of six marked plaquettes tends to zero in 4D. The same holds for the compact circle. In 5D it holds for a set of eight. These counts and the width are independent of $K$.

Write an electric cut as a sign pattern $z_p$ on time plaquettes. The physical half trace in this representation is $z_p c(U_p)$. Sum the positive Wilson integrals over the $2^{d-1}$ cuts. For a prescribed set $A$ of $j$ marked plaquettes, flip the coupling on each plaquette of $A$ in the numerator. The ratio of integrands on the event is at most $e^{-19\beta_Kj/10}$. POS bounds every flipped partition function by the untwisted partition function. The neutral denominator includes the untwisted term. Thus
$$
 \Pr_{0,u}(A\text{ marked})\le 2^{d-1} e^{-19\beta_Kj/10}. \tag{8}
$$
The sector average cancels between numerator and denominator. This proof applies POS only to the full partition functions. It uses its rectangular even-torus version. All periods here are even and eventually at least four. The circle has the same partition comparison by its positive Fourier expansion. The 5D induction is in check 1806. [POS and T, rows 1801/1806](gap-su2-sheets-fable-check-astra62.md)

There are $\binom d2 n^d/512$ possible roots. The plaquette adjacency degree is at most $\Delta_d=4(2d-3)$. Every connected $j$-set with a root has a spanning tree. A walk of $2j-2$ steps from the root visits exactly that set by traversing each tree edge twice. There are at most $\Delta_d^{2j-2}$ such walks. A larger connected component contains a connected $j$-set. The union bound and (8) now apply.

The release witnesses give $\beta_K/(K\log L)\to11/(3\pi^2)$. The theorem at the cited lines extracts that limit inside every infinite subset of original cutoffs. An infinite set outside a fixed neighbourhood would contradict it. Since $\log n=K\log L+\log\ell$ and $\pi^2<10$, eventually $\beta_K\ge(11/30)\log n$. The twins use this same numerical sequence. With $D_{d,j}=2^{d-1}\binom d2\Delta_d^{2j-2}/512$, the bounds are
$$
 D_{4,6}n^{-9/50}\quad(d=4),\qquad
 D_{5,8}n^{-43/75}\quad(d=5).                                   \tag{9}
$$
These follow by subtracting $(19/10)(11/30)j$ from $d$. All constants precede $K$. [Release slope](../lean/gapchain/GapChain/PurIo.lean#L389) · [Full-sequence argument](gap-purity-orient-solve-astra62.md#L24)

**CITED.** SHEET sums $e^{|A|/10}\Pr(A\text{ marked})$ over connected sets through one fixed fine face. It gives $1/19$ at width $1/20$ for 4D SU(2) on the ordinary Wilson torus for $2\le\beta\le8$. Its entropy factor uses the 3-sphere Haar cap. The circle has a different cap and 5D has degree 28. Equation (9) uses the all-$\beta$ energy comparison underlying SHEET. [Checked constants and twins](gap-su2-sheets-fable-check-astra62.md#L36)

**PROVED.** Either product $F_0F_{2q}=+1$ or $-1$ occurs on an open set with *every* unflowed plaquette arbitrarily close to the identity. Work in the untwisted summand. Row 1814 constructs a flowed slice with positive sign using a commuting wave of arbitrarily small nonzero amplitude. Its axis exchange has negative sign. At each fixed cutoff, inverse spatial flow for the specified finite time is continuous and fixes the identity. Both raw slices therefore approach the identity with the amplitude. Put the positive slice at time zero and either slice at $2q$. Set the other slices and the time links to the identity. All plaquettes approach the identity and both sign inequalities are strict. Continuity gives an open neighbourhood of positive Haar and Wilson measure. The construction uses one circle subgroup, so both twins have it.

In particular the infimum of the untwisted total action deficit is zero for either sign product at every finite cutoff. A sign reversal has no required sheet or positive minimum action. This is a support statement. It gives no estimate on the relative masses of the two open sets. If $G$ excludes the large marked components in (9), then $|C_K-\mathbb E(F_0F_{2q}\mid G)|\le2\Pr(G^c)$. The integral on $G$ still includes both signs. For a path change by one marked spatial plaquette $g$, row 1814's exact loss of overlap with the same colour vector $w$ is $2|\operatorname{Im}g\times w|^2\le(39/200)|w|^2$. It is zero for the circle. The 5D quaternion has the same bound. A change of path tested against a different vector has no such sign. [Path comparison in row 1814](gap-purity-direction3-astra62.md)

## An upper test from the axis exchange

**PROVED.** Let $A=P_0T^{2q}$ on the neutral slice space. Let $S$ exchange axes 1 and 2. It commutes with $A$. Multiplication by $F$ exchanges the even and odd subspaces of $S$ unitarily, since $F^2=1$ almost everywhere and $SFS=-F$. Write $A_+,A_-$ for the two blocks and $V$ for this unitary from even to odd. Squaring $A$ gives the short-period transfer. In the two blocks its magnetic trace gives
$$
 C_K=\frac{2\operatorname{Tr}(A_+ V^* A_- V)}
             {\operatorname{Tr}A_+^2+\operatorname{Tr}A_-^2}
 \le \sqrt{1-\left(\frac{Z_S(u)}{Z(u)}\right)^2},
 \qquad Z_S(u)=\operatorname{Tr}(S A^2).                        \tag{10}
$$
Positivity of the transfer gives the nonnegative numerator. The inequality is Hilbert–Schmidt Cauchy–Schwarz. If $Z_S/Z\ge\sqrt{1-(127/4096)^2}$, (10) proves the requested upper bound. This trace uses an axis exchange at the time seam. It still sums the electric cuts. It can be written as the integral of $K_u(a,Sa)$.

A direct Wilson comparison changes only the last time bond layer. The spatial action sum is invariant under $S$. Each of its $(d-1)n^{d-1}$ time plaquettes changes its normalized real trace by at most two. Comparing the integrands and summing over cuts gives
$$
 e^{-2\beta_K(d-1)n^{d-1}}\le Z_S(u)/Z(u)\le1 .
$$
The upper inequality follows from the two parity traces. This bound from the action tends to zero on its left side. POS controls signs of individual *couplings*. The exchanged seam instead changes which spatial links the last time layer joins. The sole change to this proof for the compact circle or for 5D is the trace convention or the number of links.

**PROVED in a transfer comparison.** The sufficient condition in (10) is stronger than passage of the sign test. Add an independent fair binary variable $y$ to an independent-in-time fair sign $x$. Let $S(x,y)=(-x,-y)$ and $F=x$. The sign correlation is zero. If the transfer for $y$ has even and odd eigenvalues $1,\gamma$, with $0<\gamma<1$, the exchanged trace ratio is $(1-\gamma^u)/(1+\gamma^u)$. It can approach zero. This uses the spectator method of row 1814. The Wilson comparison still needs an estimate on the exchanged seam, or one that retains the matrix elements of $F$.

## A lower test using the unthresholded powers

**PROVED.** For the power difference $D$ put $v=\mathbb E_u D^2>0$, $X=D/\sqrt v$ and $k=\mathbb E_u X^4$. These variables use precisely the flow and paths of (1). Put $h_D=\mathbb E_u[X_0X_{2q}]$. These two smooth-moment bounds on the same torus would reject (3).
$$
 k\le9,\qquad h_D\ge63/64 \quad\Longrightarrow\quad
 C_K\ge25/576>127/4096 .                                       \tag{11}
$$
Here $D^4$ has eight factors of the transported Fourier amplitudes. There is no small-amplitude expansion in (11).

To prove it, condition on the two boundary slices at $-q,q$. Write $m_F,m_X$ for the two conditional means at the midpoint. The two half-circle interiors are conditionally independent. Reversibility interchanges their endpoints. Row 1814 (7), applied also to the real variable $X$, gives $\mathbb E m_F^2=C_K$ and $\mathbb E m_X^2=h_D$. Orthogonal projection onto the boundary data and Cauchy–Schwarz give
$$
 \mathbb E|X|=\mathbb E(FX)
 \le \sqrt{C_Kh_D}+\sqrt{(1-C_K)(1-h_D)}
 \le\sqrt{C_K}+\sqrt{1-h_D}.
$$
Hölder gives $1=\mathbb E|X|^2\le(\mathbb E|X|)^{2/3}(\mathbb E|X|^4)^{1/3}$. Thus $\mathbb E|X|\ge1/\sqrt k$. The two inequalities in (11) give $\sqrt{C_K}\ge1/3-1/8=5/24$. All steps hold for the two compact twins with their own $v,k,h_D$.

The moment test is sufficient in one direction. For example, take a fair binary sign with positive temporal correlation greater than $127/4096$. Multiply it by an independent positive magnitude which is large with small probability. The sign is unchanged, and the normalized fourth moment can exceed nine. One can keep the magnitude bounded by using values $1,\varepsilon$ with probability $p,1-p$ and sending $\varepsilon$ to zero at fixed $p<1/9$. This comparison makes no assertion about the Wilson magnitudes.

## What happens to a fixed-box weak-coupling argument

**PROVED on the actual short torus.** On any prescribed raw spatial slice, the probability that every plaquette has angle at most $1/8$ goes to zero. Here angle is the geodesic distance to the identity in the unit-sphere or circle metric. This holds in all three Wilson laws, even conditional on the electric cut. It tests the concentration argument used for the fixed-box circle in row 1814.

Choose all direction-1 links with every transverse spatial coordinate even on that slice. Their number is $N=n^{d-1}/2^{d-2}$. No plaquette contains two chosen links. Given all other links, the chosen links are independent. At each chosen link take the forward 12-plaquette. Its holonomy $g$ is an isometric translate of the link. The conditional density is proportional to $\exp[\beta_K k\cos d(g,h)]$ for some $h$, with $0\le k\le2(d-1)$. This follows by adding the $2(d-1)$ staple vectors, including any cut signs. It is the same one-link law used in the proof of SHEET.

There is a ball of radius $1/16$ on which $d(g,1)>1/8$ and $d(g,h)<1/2$. If $d(h,1)\ge1/4$, center it at $h$. Otherwise extend a radial geodesic from 1 through $h$ to distance $1/4$ and center it there. At $h=1$ take any direction. Let $a_G>0$ be the Haar mass of the ball. Divide its Boltzmann weight by the maximum density before normalization. Since $k\le8$ and $1-\cos(1/2)\le1/8$, the conditional probability of the ball is at least $a_Ge^{-\beta_K}$. The release slope gives $\beta_K\le\log n$ eventually. Thus
$$
 \Pr\{\text{every spatial plaquette on the slice has angle}\le1/8\}
 \le (1-a_G/n)^N
 \le \exp[-a_G n^{d-2}/2^{d-2}].                               \tag{12}
$$
This estimate concerns the raw slice. It allows flow to remove local defects. A uniform proof by expanding *the entire raw field* in the fixed small chart would discard probability tending to one. A local expansion that integrates its complement is a different question. [One-link law](gap-su2-wells-fable.md) · [Fixed-box proof](gap-purity-direction3-astra62.md#L107)

## Trying the lower test at one time step

**PROVED.** The moments in (11) can be tested with one pair of adjacent slices. On the short torus put $g_j=\mathbb E_u(D_0D_j)/v$. Then $g_0=1$ and $h_D=g_{2q}$. In an eigenbasis of the positive neutral transfer, the second difference $g_{j-1}-2g_j+g_{j+1}$ is
$$
 \frac{1}{Z(u)v}\sum_{i,k}|D_{ik}|^2
 \lambda_i^{u-j-1}\lambda_k^{j-1}(\lambda_i-\lambda_k)^2\ge0
 \qquad(1\le j<u).
$$
Use $T^0=I$ for a zero exponent. Boundedness of $D$ and the finite thermal trace justify the sums. Thus $1-g_{2q}\le 2q(1-g_1)=q\,\mathbb E_u(D_1-D_0)^2/v$. In particular,
$$
 \mathbb E_uD^4\le16v^2,\qquad
 q\,\mathbb E_u(D_1-D_0)^2\le v/256
 \quad\Longrightarrow\quad C_K\ge(1/4-1/16)^2=9/256.            \tag{13}
$$
This is $144/4096$, above the rejection threshold. Both inequalities concern smooth functions. The second asks for a relative error of order $1/q$ on the squared time increment. The proof applies to the circle and to 5D with their respective contrasts. The bounded-magnitude example following (11) also separates (13) from the original rejection test.

**PROVED estimate with the wrong size.** Compare successive raw slices after transport by the time links. Then each link displacement angle is the angle of its time plaquette, using its physical trace at a cut. The gauge invariance and centre invariance of $D$ permit this comparison. Write $a_p=1-c_p$ with the physical sign included. The square of the product geodesic distance is at most $(\pi^2/2)\sum_{p\text{ in the time layer}}a_p$, since $1-\cos\theta\ge2\theta^2/\pi^2$ for $0\le\theta\le\pi$.

For each spatial plaquette, differentiate its trace twice along a product geodesic of velocity $w$. Each diagonal term is bounded by $|w_e|^2$ and each ordered mixed term by $|w_e||w_f|$. This follows from the product rule for unit quaternions, or for unit complex numbers. Sum $(\sum_{e\in p}|w_e|)^2\le4\sum_{e\in p}|w_e|^2$. Each spatial edge meets $2(d-2)$ spatial plaquettes. The operator norm of the spatial action Hessian is at most $8(d-2)$. The linear variation of its gradient flow then grows by at most $e^{(d-2)s_r^2}$ by time $s_r^2/8$.

Put $P=2(d-1)(n-1)+4s_r$. A transported square in (1) has at most $P$ link occurrences. Its variation is bounded by $P$ times the product metric speed. The cosine-weighted average has total absolute weight at most one. Both $B$ norms are at most one. Differentiating the two squared norms gives the bound $4P$ on the derivative of their difference in the flowed variables. Together these estimates give
$$
 \mathbb E_u(D_1-D_0)^2
 \le 8\pi^2 P^2 e^{2(d-2)s_r^2}
          \sum_{p\text{ in the time layer}}\mathbb E_u a_p.       \tag{14}
$$
The right side of (14) actually diverges on the calibrated sequence. At any time plaquette the one-link ball used in (12), applied to its physical holonomy, gives $\mathbb E_u a_p\ge(1-\cos(1/8))a_G e^{-\beta_K}$. Meanwhile $\beta_K\le\log n$ eventually and the layer has $(d-1)n^{d-1}$ plaquettes. The true squared increment is at most four and $v\le1$. The same loss occurs for both twins. Equation (14) identifies what a temporal smoothness argument must improve on the actual law.

## The compact laws when the box is fixed

**CITED.** Row 1143 §6 and check 1144 give the fixed-rectangle untwisted 4D partition asymptotic and concentration of the four winding holonomies at the centre. Row 1145 §2 identifies the free determinant. Row 1215 separates constant and transverse modes for a spatial cube in the infinite-time vacuum. These supply the flat-field geometry. The short torus here has finite time, all electric cuts, and the flowed read on two slices. [Row 1143](gap-solve-astra62.md#L174) · [Check 1144](gap-solve-check-opus.md) · [Row 1145](gap-solve2-astra62.md#L54) · [Row 1215](gap-solve23-astra62.md#L163)

The fixed-box calculation below tests whether gauge averaging, flat holonomies or electric cuts invalidate the photon answer before any limit in the size. All constants in that calculation may depend on the box.

**PROVED by hand at each fixed compatible box.** For both 4D and 5D $SU(2)$, let $\beta\to\infty$ with $n,u,s_r$ fixed. The actual neutral Wilson sign correlation tends to its value for three independent photon colours. In particular its limit exceeds $1/4$. For the 4D circle the one-colour limit exceeds $4/9$, by the fixed-box argument of row 1814 with time period $u$. Here is the treatment of the non-Abelian flat fields.

**1. Normal directions to flat fields.** Write $V_0=n^{d-1}u$ for the spacetime site count. Divide out vertex gauges fixed to 1 at one root. Fixing links on a spanning tree identifies the quotient with a smooth compact manifold of dimension $m=3((d-1)V_0+1)$ with smooth positive density. Each gauge orbit meets tree gauge once and Haar changes on the successive tree links have unit Jacobian. Global conjugation is still present.

Let $S_z=\sum_p(1-z_pc(U_p))$. At a minimum with $S_z=0$, adjoint transport is flat. Its winding matrices commute in $SO(3)$. Let $c_0$ be the dimension of their common fixed colour space. In the based quotient the kernel of the Hessian has dimension $3+(d-1)c_0$. Indeed the Hessian form is the squared norm of covariant curl. Diagonalize the commuting adjoint windings on the complexified colour space and flatten on the cover. For a twisted Fourier mode, curl is exterior multiplication by $z=(e^{ik_\mu}-1)_\mu$. At $z\ne0$ its kernel consists of gradients. At $z=0$ it contains $d$ constants per fixed colour. All gradients have dimension $3V_0-c_0$, and based gauge removes $3(V_0-1)$ of them. This count uses the flat Fourier argument in row 1215 and in outline 9558–9566. [Flat modes](gap-solve23-astra62.md#L80)

In the untwisted sector a noncentral flat tuple has $c_0=1$. A nontrivial electric cut at zero action gives at least one pair of anticommuting windings, by multiplying plaquettes across its wrapping plane. Such unit quaternions are pure imaginary with orthogonal axes. Hence $c_0=0$. If there is no zero, compactness gives an exponential bound for that cut. Near a zero with Hessian kernel dimension $k$, its integral over a small chart is $O_n(\beta^{-(m-k)/2})$. To see this, use $m-k$ coordinates with positive definite Hessian. For fixed remaining coordinates near the point, their local minimizer exists by the implicit function theorem. Taylor's inequality bounds the action below by a positive quadratic around that minimizer since its value is nonnegative. Integrate the Gaussian upper bound. Finite covers suffice away from any chosen neighbourhood of the central flats. Thus the contributions there are $O_n(\beta^{-(m-d-2)/2})$ for the untwisted law and $O_n(\beta^{-(m-3)/2})$ for the twisted laws.

**2. The central contribution.** A central winding sign can be removed by a centre translation at a wrapping cut. This preserves the action, the spatial flow and both measured powers. A temporal centre translation affects only time links. Near the trivial flat, use a representative with links
$$
 U_\mu(x)=\exp(a_\mu+y_\mu(x)),\qquad d^*y=0,\quad \sum_x y_\mu(x)=0.
$$
The $a_\mu$ are constant imaginary quaternions. At zero, based gauge gradients, constant links, and mean-zero divergence-free links form a direct sum. This follows from the Fourier decomposition above. The inverse function theorem therefore gives these coordinates and a smooth positive Jacobian $J(a,y)$ on the based quotient. Write $h=m-3d=\dim y$.

At every constant $a$ the first derivative of $S=S_{+}$ in $y$ vanishes. Translation invariance makes each directional coefficient constant in $x$. At zero the $y$ Hessian is $d^*d>0$ on this space. On a fixed small product chart,
$$
 c_n\|y\|^2\le S(a,y)-S(a,0)\le C_n\|y\|^2.
$$
In 4D row 1143 gives $Z_{\rm per}\asymp_n\beta^{-(m-6)/2}\log\beta$ for the deficit action. Hence the noncentral and twisted contributions above are negligible.

In 5D the central integral is comparable to $\beta^{-h/2-3d/4}$. Indeed $S(a,0)$ is comparable on this chart to $Q(a)=\sum_{i<j}|a_i\times a_j|^2$ with fixed-box constants. This follows from $1-c([g_i,g_j])=2|\operatorname{Im}g_i\times\operatorname{Im}g_j|^2$ and $g_i=e^{a_i}$. Put $A=\beta^{1/4}a$. The integral of $e^{-c_n Q(A)}$ on $\mathbb R^{3d}$ is finite for $d=5$. Choose the longest vector, of length $R\ge1$. Each other vector has parallel coordinate in $[-R,R]$. Its perpendicular coordinates have a Gaussian integral bounded by $C_n/R^2$ from the pair with the longest vector. With radial measure $R^2dR$ the tail is bounded by $C_n\int_1^\infty R^{3-d}dR$. Restriction to bounded rescaled $A,\sqrt\beta y$ gives the positive lower bound. This is the $SU(2)$ matrix-integral estimate recorded in row 1386. The noncentral untwisted term relative to this central mass is $O_n(\beta^{-1/4})$. The twisted terms are smaller. [Matrix-integral comparison and credit to Austing and Wheater](gap-mech-direction2-fable.md#L145)

In both dimensions, the neutral law now concentrates near the finitely many central flat orbits. Every fixed neighbourhood works. After removing their centre signs, $a\to0$ in probability. Also $Z_{\rm per}(\beta/2)/Z_{\rm per}(\beta)$ stays bounded at fixed $n$. Thus $\beta S$ is tight under the untwisted law, by the exponential tail bound $e^{-t/2}Z_{\rm per}(\beta/2)/Z_{\rm per}(\beta)$ for $\beta S>t$. The chart inequality gives tightness of $\beta S(a,0)$ there.

**3. The transported powers.** On a central chart and conditional on $a$, the density of $Y=\sqrt\beta y$ is proportional to
$$
 J(a,Y/\sqrt\beta)\exp\{-\beta[S(a,Y/\sqrt\beta)-S(a,0)]\}.
$$
For every sequence $a\to0$ the density before normalization tends to $J(0,0)e^{-\|dY\|^2/2}$ pointwise. The chart inequality bounds it by $C_n e^{-c_n\|Y\|^2}$. Dominated convergence, also in the normalization, yields the centred transverse Gaussian law for $Y$. This applies to random $a\to0$ by the same sequential limit. The chart can be taken as a product of balls, whose omitted mass tends to zero after summing centre copies.

The constant links require a separate test because they can fluctuate on the scale $\beta^{-1/4}$ or larger. At $y=0$ the spatial flow preserves translation invariance and decreases the spatial action. The flowed square has one value $W$ at every base site. Its distance from 1 is bounded by $C_n\sqrt{S(a,0)}$. Tile it by its $s_r^2$ elementary plaquettes and apply the product triangle inequality. Energy decrease and the chord-to-angle bound give the estimate. At this fixed flow time all flowed links are within $C_n|a|$ of 1 by smoothness at the identity. The same bound with another $C_n$ holds for every path $H_x$. The sum of the cosine over the slice is zero. Subtracting the constant $\operatorname{Im}W$ therefore gives
$$
 |B(a,0)|+|B(\sigma(a,0))|\le C_n |a|\sqrt{S(a,0)}.                \tag{15}
$$
Multiplication by $\sqrt\beta$ sends (15) to zero in probability. This cancellation is needed in the four-dimensional logarithmic regime as well.

The map to each flowed amplitude is smooth on the fixed finite chart. Taylor expansion in $y$, tightness of $Y$ and $a\to0$ give $\sqrt\beta B(a,y)=D_y B(0,0)Y+o_{\Pr}(1)$. This holds jointly on the two slices and for their axis exchanges. A change of based spacetime gauge may rotate the colour frame at each slice origin. Both norms used in the sign are gauge invariant.

At the identity the derivative of the parallel transport cancels with that of its inverse. The spatial flow linearizes to $e^{-s_r^2 d_s^*d_s/8}$ on links. Summing the curl over the square and Fourier projecting gives a nonzero multiple of one real magnetic wave. Its square multiplier includes $s_r\sum_{j=0}^{s_r-1}e^{2\pi i j/n}\ne0$. The exchanged square gives a distinct wave of the same variance. The three colours are independent in $e^{-\|dY\|^2/2}$. The harmonic mode that was removed above has spatial momentum zero and makes no contribution. [Free curvature symbol, outline 1735–1762](sa-index/chunk-02.md)

For either wave the temporal covariance at frequency $k_0$ is proportional to $(4\sin^2(k_0/2)+4\sin^2(\pi/n))^{-1}$. The normalized midpoint covariance on the circle of period $u$ is $\rho=\operatorname{sech}(\omega u/2)$ with $\omega=2\operatorname{arsinh}(\sin(\pi/n))$. These are the periodic Green function and its normalization from row 1814, now at the short period. Gaussian ties have probability zero, so the convergence of the four amplitudes gives convergence of the bounded sign product. Row 1814's Gaussian projection gives $C_{\rm three}\ge16\rho^2/(3\pi^2)>1/4$. Its circle formula gives $C_{\rm one}=[(2/\pi)\arcsin\rho]^2>4/9$. Here $\omega u/2\le\pi/512$. Thus for each fixed cube all three *compact Wilson laws* exceed $127/4096$ for all sufficiently large $\beta$, with a threshold that can depend on that cube.

## Attempt to carry the result to $s_r=rL^K$

**PROVED.** There is a version of (13) that stays at physical resolution. By convexity of $g_j$, $1-g_{2bs_r}\le2b(1-g_{s_r})$. Thus the two bounds
$$
 \mathbb E_uD^4\le16v^2,\qquad
 b\,\mathbb E_u(D_{s_r}-D_0)^2\le v/256                         \tag{16}
$$
would also give $C_K\ge9/256$. They concern the actual short torus, with one time displacement of physical length $r$. No sign insertion occurs in (16).

In the linear photon law, let $p=1$ or $3$ be the number of colours. Up to a common normalization its contrast is $D=2\sum_{i=1}^p G_iH_i$ for independent standard normals. Independence gives $v=4p$ and $\mathbb E D^4=16(9p+3p(p-1))$. Thus $k=3+6/p$. At separation $j$ the normalized contrast correlation is $g_j=\rho_j^2$, where $\rho_j=\cosh[\omega(2q-j)]/\cosh(2q\omega)$ for $0\le j\le2q$. Integrating its derivative gives $1-\rho_j\le j\omega\tanh(2q\omega)\le 2qj\omega^2$. For $j=s_r$ this implies
$$
 b\,\mathbb E(D_{s_r}-D_0)^2/v
 =2b(1-\rho_{s_r}^2)\le2(2q\omega)^2\le2(\pi/512)^2<1/256.
$$
Hence the linear laws reject on the full diagonal. The strict margins in (16) permit a comparison at the level of smooth moments. The strict bounds (16) hold on every fixed compact box for sufficiently large $\beta$ as well. Here the threshold can depend on the box. To check the moments, tile every flowed square by elementary plaquettes. Use the product triangle inequality, $d(g,1)^2\le(\pi^2/2)(1-c(g))$, and Cauchy–Schwarz on its $s_r^2$ tiles. Each 12-plaquette occurs $s_r^2$ times in the sum over square bases. Spatial flow decreases the full spatial action $S_{\rm sp}(t)$ on the slice. Thus, at every configuration in each electric cut,
$$
 |B_t|^2\le(\pi^2/2)s_r^4\, n^{1-d}S_{\rm sp}(t)
         \le(\pi^2/2)s_r^4\, n^{1-d}S_z .
$$
The same holds for $B\circ\sigma$. For either compact group the full neutral partition ratio $Z(\beta/2)/Z(\beta)$ of the deficit action is bounded at fixed size by the fixed-box asymptotics above. For the circle this follows from Gaussian integration on its curl subtorus. The exponential tail bound for $\beta S_z$ therefore holds on the full cut mixture. It implies uniform integrability of each fixed power of $\sqrt\beta B$ on that box. Apply the joint Gaussian limit also at times $0,s_r$. All moments used in (16), after scaling $D$ by $\beta$, converge to their free values. The limiting variance is positive. This argument supplies no error uniform in $K$ for either normalized moment.

**CITED.** ISO-SD takes two $N=2$ Schwinger–Dyson equations and eight positive-semidefinite blocks as hypotheses. The latter involve raw plaquettes at one star and the stated finite-size correction. For example, in 4D at $\beta=2$ and even $N\ge18$, it gives $20365/157453\le\mathbb E c(U_p)\le136665/166681$. In 5D at $\beta=4$ and $N\ge34$ it gives $\mathbb E c(U_p)\ge24055/190167$. Row 1811 checks the Wilson hypotheses by hand on the isotropic cubes. The reported Lean trusted base is the kernel with `propext`, `Classical.choice` and `Quot.sound`. No compiled evaluator enters. The circle has the angle Schwinger–Dyson equations in row 1787 §7.3 with different coefficients. These certificates provide neither $v$ nor either numerator of (16). Their bare couplings, geometry and read differ from this neutral torus. Substituting a matched one-plaquette coupling for $\beta_K$ has no identity behind it. [ISO-SD hypotheses](gap-sk-dual-neon.md#L304) · [Checked finite-cube bounds](../lean/isosd/IsoSD.lean#L693) · [Kernel receipt](gap-isosd-lean-astra62.md)

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of the text, use Bałaban's method. CA-I 4209–4238 cites CMP 122b, Theorem 1, assuming that the effective couplings through the reached step lie in $(0,\gamma]$. CA-I 56419–56460 states its first-passage conclusion with the listed hypotheses. Outline 6843–6861 takes first passage as the unit of physical length. It defines separated scalar action-density insertions there. The release fixes a positive covariance for two specified scalar sources on its reference torus. It also supplies the slope used in (9) and (12). Its torus block kernel and the spatial gradient flow in (1) define different observables. [Bałaban quotations](lit-balaban.md#L127) · [Account index](sa-index/ca-full/index.tsv) · [Release geometry and calibration](sa-ym4-lean-trajectory-check-astra62.md#L86)

At $r=1$ the requested spatial mesh is the size of $K$ blocking steps. Reaching that mesh for the density still requires transporting the two measured insertions. For larger $r$, any further use of the weak theorem requires its small-coupling hypotheses at the proposed steps. The shape and electric cuts of the measurement also need justification. Outline 9568–9577 restricts (FX30) to constrained flat quadratic variables. Outline 28050–28099 bounds the nonlinear single-plaquette readout on a specified chart. It says of (GCB48) that the measure is “still the Gaussian cutoff measure.” CA-I 49495–49511 requires separate admission of a background even in the stated operator application. These sources give no integrated error for the flowed $D$ across both slices. The release and the quoted 4D construction supply no such estimate for either compact twin. [Outline index for the chart](sa-index/chunk-25.md) · [Indexed obligations](sa-index/obligations.md)

**PROVED accounting, open estimate.** Suppose a block integration on the required torus is available through the mesh in question. Let $\mathcal G$ record its retained fields, and put $m_t=\mathbb E_u[D_t\mid\mathcal G]$. The exact contribution to (16) is
$$
 \mathbb E_u(D_{s_r}-D_0)^2
 =\mathbb E_u\operatorname{Var}(D_{s_r}-D_0\mid\mathcal G)
   +\mathbb E_u(m_{s_r}-m_0)^2.                                  \tag{17}
$$
For example $v/(512b)$ would pay each term. One also needs the relative fourth moment in (16). The second term integrates the varying coarse means. A flat-background estimate on the first term leaves that second integral. This is the coarse covariance distinction from the soft-route seam calculation. The same decomposition holds for the compact twins. Row 1145 exhibits the difference between the limits. At fixed physical size long *raw* straight windings become Haar on the calibrated 4D law, while at fixed lattice size they concentrate at the centre. That argument uses independent private links. Spatial flow couples those links. [Coarse covariance](gap-purity-direction3-astra62.md#L35) · [Straight windings](gap-solve2-astra62.md#L15)

**ARGUED.** Equation (12) shows exactly where the fixed-box proof loses the calibrated limit. A raw chart small enough to put every plaquette within angle $1/8$ has probability tending to zero there. Removing large connected sets of plaquettes near $-1$ has vanishing absolute cost by (9). Inside the resulting set, neither the smooth-moment estimates (16) nor a sufficiently large exchanged trace in (10) follows from the estimates above. This concerns the attempted comparisons. The actual sign on this set remains to be evaluated.

## Trying a pointwise comparison of the two signs

**PROVED on each actual cube, for every finite $\beta>0$.** Let $H=\{F=+1\}$. The two-time trace can also be integrated over $H\times H$. By simultaneous axis exchange and tie nullity,
$$
 C_K=\frac{2}{Z(u)}\int_{H\times H}
       [K_{2q}(a,b')^2-K_{2q}(a,\sigma b')^2]\,da\,db'.             \tag{18}
$$
The integrand is strictly positive on one open set and strictly negative on another. This blocks an attempt to order the two kernels pointwise by agreement of the measured signs.

To see strictness, write $X$ for the vector of all real components of the spatial links. Apart from a common constant the unaveraged kinetic kernel is $e^{\beta X\cdot Y}$. Its quadratic form on a real signed measure $\mu$ is the sum of $\beta^k/k!$ times the squared tensor moments $\|\int X^{\otimes k}d\mu\|^2$. It vanishes only at $\mu=0$, since coordinate polynomials are dense on the compact link space. This is the Gram expansion of outline (AM2). The neutral one-step kernel integrates it against the two orbit measures under vertex gauge and centre cuts, with positive spatial half-weights. The two averages reduce to one by simultaneous invariance. Distinct orbits have disjoint supports, so their weighted orbit measures are linearly independent. Also the one-step operator is positive and injective on the invariant $L^2$ space. Apply the tensor-moment argument to a density times its positive half-weight. [Wilson transfer kernel](../lean/gapchain/GapChain/Transfer.lean#L548) · [Reflection and chessboard index](sa-index/chunk-03.md)

Take a flat slice $a_*$ with winding of trace zero in direction 1 and identity in direction 2. Use constant links in one circle subgroup. Absolute values of the normalized real winding traces distinguish its orbit from that of $\sigma a_*$. The two diagonal one-step kernels are equal by symmetry, and $K_1(a_*,a_*)>K_1(a_*,\sigma a_*)$ by the strict quadratic form above. For $j\ge2$, twice the corresponding difference is $\langle f,T_0^{j-2}f\rangle$, where $T_0=P_0 T$ and $f=K_1(a_*,\cdot)-K_1(\sigma a_*,\cdot)$. The continuous $f$ is nonzero and invariant under gauge and cuts. Positivity and injectivity give the strict inequality.

Both signs approach either flat. In the flowed coordinates add either of the two small commuting waves of row 1814 to its constant links. The flat factors cancel around the square, conjugation fixes the wave, and the two choices have opposite signs. Inverse spatial flow is continuous and fixes the flat. Choosing two positive-sign points near $a_*$ gives the positive ordering in (18). Choosing one near each flat gives the negative ordering. Continuity supplies open sets in both cases. The argument applies on the circle using $|\cos\theta|$ for the winding test, and in 5D with the remaining windings trivial. In fact $C_K>0$ at finite $\beta$. Its numerator is $\|T_0^q F T_0^q\|_{\rm HS}^2$. The range of $T_0^q$ is dense on the invariant space, and multiplication by $F$ is unitary there. Hence this norm is positive. The seam bound in (10) also gives $C_K<1$. Neither strict inequality measures the sizes of the two parts of (18) uniformly in $K$.

## Ladder update

**PROVED by hand.** On the calibrated sequence the probability of six connected plaquettes near $-1$ in 4D, or eight in 5D, tends to zero by (9). Both sign products still occur in the complement. The small-plaquette chart of the fixed-box proof has vanishing probability by (12). The bounds in (16), if proved on the calibrated neutral short torus, would reject the proposed odds with $C_K\ge144/4096$. They test only the fourth moment of the power difference and its squared change over one physical distance $r$.

| Wilson law | Limit at fixed lattice size as $\beta\to\infty$ | Original sequence $n=\ell L^K,\ \beta=\beta_K$ |
| --- | --- | --- |
| 4D $SU(2)$ | Three-colour photon value, greater than $1/4$ | Neither side of $127/4096$ established |
| 4D compact $U(1)$ | One-colour photon value, greater than $4/9$ | Whether it passes remains open |
| 5D $SU(2)$ | Three-colour photon value, greater than $1/4$ | Whether it passes remains open |

**GUESSED.** The two weak compact comparison theories retain a slow magnetic mode and reject on the original sequence. The fixed-box limits and free diagonal calculation give evidence for that guess. Neither estimates the two terms in (17) for the compact measures. Passage of the same odds bound by either weak twin would defeat this read as a discriminator. The gapped three-dimensional comparison in row 1814 works for a massive Gaussian mode and its strong-coupling estimate works on the indicated compact laws. Those controls have different hypotheses. [Comparison rules](gap-purity-crux-card.md) · [Direction and controls](gap-purity-direction3-astra62.md)

**ARGUED.** Rung S5 stays open. The short-period threshold is undecided, as are the calibration, near-time signal and longer-period odds in (3). The new estimates and fixed-box limits are hand arguments. The ISO-SD certificate cited above is prior work. This research row grants no status.

RESULT: The calibrated 4D SU(2) magnetic-sign test remains open. All three compact laws reject in the fixed-box weak limit. The calibrated U(1) and 5D SU(2) tests remain open.
