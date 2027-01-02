# Independent check of row 2572

**CITED** — Paths below use LANE = `.claude/science/physics-loops/ym4d-hard-route-20261030`, NOTE = `library/opus56-angle-bound.md` under LANE, F = its `FINISH.md`. I use NOTE:10–16, 20–21, 34, 36, 41–44, 47–48, 55–57, 61 for the questions. **CHECKED.** I took the statements first. Two short proofs (49, 59) were visible with the statements. I give independent arguments including for those conclusions. I distinguish the abstract result on a nonzero positive operator from the Wilson application at $\beta\ge0$.

## Verdict

| Statement | Verdict | Qualification or first repair |
|---|---|---|
| Theorem 1 | **PROVED — HOLDS** | Sharp as stated. NOTE:23 is false at $D=2$. Keep the full double sum at 29. |
| Null directions | **PROVED — HOLDS** | Use bounded real antisymmetric generators, or bounded skew-adjoint ones over the complex numbers. The modified quantity is a quadratic form on insertions. |
| Lemma 2 | **PROVED — HOLDS** | For the periodic Wilson exponential tilt. A bare operator path has no such variance identity. |
| Corollary 3 | **PROVED — HOLDS** | Even $0.708$ works. There is a global angle inequality below. |
| Corollary 3a | **PROVED — HOLDS** | Use the mean over all plaquettes in each of the four boxes. Even $9.82$ works. |
| Theorem 4 | **PROVED — HOLDS given (ACT) and the start** | Doubling includes side two by the proof below. At NOTE:59 use a rise greater than $0.04141$. No extra (ACT) domain is needed. |
| Contrapositive | **PROVED — HOLDS AFTER CORRECTION** | First failure at NOTE:61, “there”. The obstruction is along moving couplings approaching the first loss of a seed. The assertion of relevance fails as an inference. Corrected text and a separating family follow below. |

**CHECKED / PROVED — worth.** I found precursors for the derivative, midpoint minimum, variance estimate and band restart, but no earlier row paying for the purity derivative by this midpoint covariance. On each compact coupling interval the existence of (ACT) bounds is **equivalent to coverage by seeds**, the earlier (NOCRIT) issue on that interval. A single sequence on the whole half-line imposes an additional uniformity requirement, strictly stronger in a wider class of local positive-transfer models. **ARGUED.** It remains possible that special Wilson estimates close that difference.

**ARGUED — decision for Wilson SU(2).** I cannot prove or refute (ACT) on the full half-line. I would keep the inequality and ask first for an integrated, one-sided bound on the mean plaquette difference of two cubes. For (ACT) itself I give an equivalent conditional variance and a variational problem on actual Wilson links. Neither the old logarithm in the thermal transport criterion nor positivity supplies this input. No conclusion about the calibrated continuum gap follows.

## First pass from the statements

**PROVED — Theorem 1 HOLDS.** Here is a collision proof. Write $H=T'$, $m=D/2$, $Z=\operatorname{Tr}T^D>0$, $\mu=\operatorname{Tr}(T^{D-1}H)/Z$. With the full eigenbasis, including the kernel and with $T^0=I$,
$$
 C(m)=\|T^{(m-1)/2}(H-\mu T)T^{(m-1)/2}\|_{HS}^2/Z.
$$
This follows by expanding the square and cycling traces. All factors of positive exponent are bounded and $H,T$ are Hilbert–Schmidt. In particular, for a random index $I$ of law $p$ on the positive spectrum (with multiplicities), the score $S(I)=D(H_{II}/t_I-\mu)$ has mean zero and $\mathbb E S^2\le D^2 C(m)$ by keeping just diagonal entries. This also proves square integrability without any inverse bound.

**PROVED.** Take $J$ an independent copy and $E=1_{I=J}$. Differentiation of the two traces by the product rule in trace norm and cyclicity gives
$$
 q'=\mathbb E[(E-q)(S(I)+S(J))],\qquad
 |q'|^2\le q(1-q)\,2D^2 C(m).
$$
Indeed the first term before centering the scores is $2D\sum_i t_i^{2D-1}H_{ii}/Z^2$ and normalization subtracts $2D\mu q$. Dividing by $4q(1-q)$ gives the squared angle bound, and division by $q^2$ gives the squared log bound. No moving eigenbasis or derivative of an ordered eigenvalue is used. For a diagonal two-level family $T=\mathrm{diag}(1,e^s)$ with rare probability $r=p_2\downarrow0$, the squared ratio $|\theta'|^2/(D^2 C)$ is $(1-2r)^2/(2q)$, tending to $1/2$. This proves optimality in the abstract class for each $D$, without a claim about Wilson optimality.

**PROVED — Remark HOLDS** on a real Hilbert space (use bounded skew-adjoint $X$ in the complex case). The change $[T,X]$ is self-adjoint trace class and invisible in both differentiated traces. The modified quadratic form belongs to the new insertion. Its value can differ from the original correlation. In fact the **infimum** is the same square with $H$ compressed to equal-eigenvalue blocks, including the zero block when $m=1$. Cross-block entries only add squares. Among finitely many basis vectors cancel each with $X_{ij}=-H_{ij}/(t_i-t_j)$ for $t_i\ne t_j$, and set other entries to zero. These finite-rank skew-adjoint choices exhaust the cross-block sum by Hilbert–Schmidt summability. No bounded minimizing $X$ is required. Diagonalizing the compact compressions within blocks gives precisely the score variance divided by $D^2$, plus $\|P_0 H P_0\|_{HS}^2/Z$ when $D=2$. At an interior point of a two-sided positive path that last compression vanishes by differentiation of nonnegative quadratic forms at zero.

## Wilson realization and proof audit

**PROVED — (1) HOLDS.** Use one independent Haar variable per **positive oriented bond with specified base point**, reversal giving the inverse, and one positive plaquette per site and coordinate pair. This convention matters at side two. On the real $L^2$ of a slice let $x,y$ be spatial link fields, $S$ the spatial action on one slice, $u$ a field of vertex elements, $(u y)_e=u_{o(e)}y_e u_{t(e)}^{-1}$ for each spatial edge $e$. With $f(a)=\tfrac12\operatorname{tr}a$ set
$$
 b(x,u,y)=\tfrac12 S(x)+\sum_e f\big(x_e (u y)_e^{-1}\big)+\tfrac12 S(y),\qquad
 K_\beta(x,y)=\int e^{\beta b(x,u,y)}\,du .
$$
The middle sum goes around the temporal plaquettes with $u$ the forward time links. Let $P$ average vertex gauges, $W$ multiply by $e^{\beta S/2}$ and $L$ have kernel $\exp(\beta\sum_e f(x_ey_e^{-1}))$. Then $K$ represents $WLPW=PWLPW$ since $W,L$ commute with the orthogonal projection $P$ by spatial gauge invariance and invariance under simultaneous gauges. Thus restriction to the fixed space gives $T$ and the complement is zero for all $\beta$. Symmetry also follows by $(x,u,y)\mapsto(y,u^{-1},x)$ with a change of Haar variables. In particular the insertion is self-adjoint. Dropping one half-weight or inserting the action at $u=1$ after averaging the kernel need not give the derivative.

**PROVED.** Identify a link with a real unit quaternion, so $f(xy^{-1})=x\cdot y$. Concatenate the $N$ links into $v(x)$ of squared norm $N$. Each kernel $(v(x)\cdot v(y))^n$ is a finite Gram sum of tensor-coordinate functions, positive with trace norm equal to the sum of their squared $L^2$ norms, $N^n$. The exponential series and its derivative converge locally uniformly in trace norm. Multiplication by $W$ is analytic in operator norm by boundedness. This proves the required differentiability, trace class and positivity for $\beta\ge0$ (including the right endpoint convention at zero). Strict positivity of the kernel gives a simple top eigenvalue. Indeed a maximizing eigenfunction cannot change sign since taking its absolute value would strictly improve the quadratic form, and the kernel sends a nonzero nonnegative function to a strictly positive one, precluding two orthogonal top vectors. The same Gram argument works for circle spins in the compact U(1) Wilson link kernel.

**PROVED.** Differentiate under $du$ to insert $b$ **inside** that integral. For $D\ge2$ the trace of the cyclic product is its cyclic kernel integral, by pairing two Hilbert–Schmidt kernels (compose the other factors first by bounded-kernel integration). This remains true with two derivative kernels. Every time step has its own $u$ integration. The spatial halves add, $\sum_i B_i=A$, so the cyclic integral is the periodic partition function, and replacing one or two **distinct** factors inserts exactly those random variables, proving (1). Adjacent slabs may share spatial links. At $D=2$ both spatial boundaries are shared and the two sets of time links are still independent integration variables before weighting. The factors give $B_0 B_1$, even for terms using the same spatial plaquette twice. A same-slab second moment instead uses $b^2$ inside **one** integral. Additive volume normalizations cancel from all defects and centered insertions.

**CHECKED — first false proof line is NOTE:23**, “the others contribute zero to every trace below”. The differentiation at 24–26 is sound, as is the moment estimate at 27 by expansion. At 29 the equality with the sum restricted as in 23 can lose terms for $D=2$. **PROVED — replacement for 23, 29.** Restrict only the scores and differentiated single-insertion sums to $t_i>0$. Take both indices in the full basis in the two-insertion trace with zeroth powers one, then drop all but positive diagonal terms by inequality. To see why this matters, rotate a positive two-level diagonal operator with a third, zero, level by mixing one positive level with the kernel. The derivative has a nonzero off-block matrix element even for an analytic two-sided positive path. Its square contributes at $D=2$. This symbolic family diagnoses the proof error. The preceding argument proves the bound independently. With complex operators “real antisymmetric” in NOTE:34 should mean skew-adjoint after complexification. No local Wilson representative of an arbitrary commutator is implied.

**PROVED — Lemma 2 HOLDS for the Wilson family.** For $\tau\ne0$ the centered trace has paired weights $x^{\tau-1}y^{D-\tau-1}$ and $y^{\tau-1}x^{D-\tau-1}$ on the same squared entry. Their arithmetic mean is at least their geometric mean $(xy)^{m-1}$, including zero eigenvalues by continuity with zeroth powers one. At zero lag, stationarity and $\operatorname{Var}(B_0-B_m)\ge0$ suffice. Summing over ordered pairs of slabs gives $D\sum_\tau C(\tau)=\operatorname{Var} A$. The last equality in NOTE:36 follows by two differentiations of the bounded finite-volume exponential tilt. For a general statistical path the inequality still works with a stationary additive score and (1), but $\partial_s^2\log Z$ also contains the mean second log-weight derivative. There is no such variance conclusion from a $C^1$ operator family alone.

**PROVED — where the kernel really occurs for Wilson.** For $\beta>0$ the Gram sum is injective before gauge projection. Vanishing of its quadratic form kills every tensor moment of the function, hence every $L_h$ applied to it for $h>0$. The kernels $L_h$ divided by their constant row integral form an approximate identity as $h\to\infty$. Indeed the exponent has its unique maximum at $y=x$, and by Haar translation the mass outside a fixed neighbourhood tends uniformly to zero by comparison with a smaller neighbourhood. This gives uniform convergence on continuous test functions, which are dense in $L^2$ by approximation of indicator sets from inside and outside on the compact product. Pairing with those tests proves injectivity. On the invariant space $W$ is invertible and $P$ is the identity, so there is no kernel there at positive coupling.

**PROVED.** At zero coupling the invariant transfer is the projection onto constants. Each temporal term in $H$ averages to zero because its spatial edge has distinct endpoints. Thus $H$ has kernel $(S(x)+S(y))/2$, where the spatial action $S$ has Haar mean zero and nonzero variance (it is continuous and nonconstant). At $D=2$, $C(1)=\operatorname{Var}_{\rm Haar}(S)/2>0$ while the positive-spectrum-only sum is zero. Here $\theta=0$, outside the differentiated angle statement. The rotating family above shows the proof error also at positive angle. Even when $D>2$, use the full basis at lag one in Lemma 2.

## Combining the four directions

**PROVED — stronger version of Corollary 3.** Use $\sum p_i^3\le q^{3/2}$ from $\max p_i\le\sqrt q$. The score identity $q'=2\mathbb E[(p_I-q)S(I)]$ gives, even at rank one,
$$
 |\delta'|\le 2D\sqrt{e^{\delta/2}-1}\sqrt{C(m)}.
$$
In fact this moment bound is sharp at fixed $0<q<1$ as a supremum. Spread the remaining mass uniformly among $n$ atoms after one atom of mass $a_n$, choosing the larger solution of $a_n^2+(1-a_n)^2/n=q$ for sufficiently large $n$. Then $a_n\to\sqrt q$, and the diagonal choice $t_i=p_i^{1/D}$ with log-slopes $(p_i-q)/D$ saturates Cauchy–Schwarz. This describes a limit, with no finite search.

**PROVED.** The telescoping weights $w_j=2^{4-j}$ in NOTE:41 are exact. By Cauchy–Schwarz and superadditivity of $e^u-1$ for nonnegative $u$ (count each weight by repetition),
$$
 |\Phi'|\le2\sqrt{e^{\Phi/2}-1}\sqrt{\mathcal R},\qquad
 \left|\frac{d}{d\beta}\{2\arccos(e^{-\Phi/4})\}\right|\le\sqrt{\mathcal R}\quad(\Phi>0).
$$
The integrated angle bound holds without a smallness restriction. For this or any square-root estimate with a continuous nonnegative right side, integrate first within components of $\{\Phi>0\}$ and pass to endpoints by continuity. If there is an intervening zero, use the first and last zero and add the two outer estimates. This also rules out a hidden differentiability assumption in 3a.

**PROVED — Corollary 3 HOLDS.** On $0<\Phi\le1/100$, $|(\sqrt\Phi)'|\le\sqrt{(e^{\Phi/2}-1)/\Phi}\sqrt{\mathcal R}\le\sqrt{200/399}\sqrt{\mathcal R}\le0.708\sqrt{\mathcal R}$. Here $e^u-1\le u/(1-u/2)$ follows termwise from $n!\ge2^{n-1}$ for $n\ge1$, and $(0.708)^2=0.501264>1/2+1/798$. NOTE:45 also works. Indeed the tail after the linear term in $(e^x-1)/x$ (terms starting at $x^2/6$ after division) is at most $x^2/[6(1-x/4)]<0.00002$ at $x=1/100$, and $(1.00251)^2>1.00502$, $2(0.709)^2>1.00502$.

**PROVED — Corollary 3a HOLDS** for ordered endpoints and $P_j=\mathbb E_j A/(6|V_{j-1}|)$ averaged over all plaquettes, including orientations. Each is nondecreasing. Integrating the variance identity separately gives
$$
 \int_{\beta_1}^{\beta_2}\mathcal R_D\,d\beta
 \le 48 D^4\sum_{j=1}^4\Delta P_j
 \le 192 D^4\Delta P .
$$
Indeed $w_j|V_{j-1}|=8D^4$. Apply integral Cauchy–Schwarz and the preceding zero argument. Even the printed coefficient suffices since $192(0.709)^2=192(0.5+0.002681)<96.52<(9.83)^2$. The stronger coefficient gives $0.708\sqrt{192}<9.82$. This is an increment estimate with a square root of the interval length and a box-dependent plaquette change. A pointwise rate of order $D^2$ would require further input.

## The ladder and the endpoint

**CITED.** F:2435,2439 (rows 2344,2348), `library/cmteu-kernel-seed.md`:141–162, 211–214 record the contraction and the separate, calibrated continuum consumer. The side restriction is real in the citation, see `library/cmte-contraction-opus.md`:64–85,178 and `library/gap-phi-engine-astra62.md`:35–72. Merely citing that package for side 2 would leave a hole.

**PROVED — side 2 extension.** Here are the details of why the algebra in the latter file applies. For the proof abbreviate $F=\log Z$, $d_i$ for doubling axis $i$, $a_i=2F-F\circ d_i$, $U(x)=16F(x)-F(2x)$. The rectangular trace just proved gives $a_i=-\log q\ge0$ and changes $p$ to $p^2/q$ on doubling. For $z=a_i\le1/12$,
$$
 1-e^{-a_i(d_i x)}
 =2\sum_{l<r}(p_l p_r)^2/q^2
 \le (e^z-1)^2/2\le (288/529)z^2\le 2/529.
$$
Use the exponential bound above and $-\log(1-u)\le u/(1-u)$ to get $a_i(d_i x)\le c z^2$ with $c=11/20$. Taking $i$ last in the telescope gives $a_i(2x)\le cU(x)^2$ whenever $U(x)\le1/12$. The identity $U(d_i x)=2U(x)-16a_i(x)+a_i(2x)$ gives $1+cU(d_i x)\le(1+cU(x))^2$. From $s=U(x)\le1/100$, after the first $h\le3$ distinct doublings this gives successively
$$
 U(x_h)\le (e^{2^h c s}-1)/c\le 2^h s/(1-2^h c s/2)
 \le(41/40)2^h s\le41/500<1/12.
$$
Indeed the denominator is at least $1-11/500>40/41$, closing the induction. Telescope at $2x$ using $a_i(2x_h)$ to get $U(2x)\le c(41/40)^2\,8(1+2+4+8)s^2<70s^2$ for $s>0$, with zero mapping to zero. No side-three hypothesis survives in this proof.

**PROVED — Theorem 4 HOLDS** with the full untwisted Wilson integral, $D_0\ge2$ even, finite $\beta_0\ge0$ and “gap” understood below. Set $b=0.01$, $a=0.00343$, $d=\sqrt b-\sqrt a$. Two doublings send at most $b$ to at most $70(70 b^2)^2=a$ through $0.007\le b$. Here is a direct time-budget proof. Fix a target $B\ge\beta_0$. If none of the first $n+1$ scales $D_0,\ldots,D_n$ passes at $B$, let $v_0=\beta_0$. For $1\le k\le n$ take the **first** hit $v_k$ of $b$ at scale $D_k$ after $v_{k-1}$ and the **last** hit $u_k$ of $a$ on $[v_{k-1},v_k]$. Both exist by continuity and the two doublings at $v_{k-1}$. Then
$$
 B-\beta_0\ \ge\ \sum_{k=1}^n(v_k-u_k)
 \ \ge\ \frac{d}{0.708}\sum_{k=1}^n g_k^{-1}.
$$
Only the open crossings enter the integral. This contradiction for large $n$ uses no monotonicity, no derivative bound at $D_0$ or $2D_k$, none below or above the named window and none beyond $B$. The **doubling theorem** is used also at $2D_k$. With a common $g$, take $n=\lfloor g(B-\beta_0)/0.0584\rfloor+1$. Some passing size is at most $4D_0 e^{23.8g(B-\beta_0)}$, already better than the stated 16.

**CHECKED — NOTE:59 has a rounding gap. PROVED — repair.** $0.709\cdot0.0584=0.0414056>0.0414$, so the rounded rise printed there does not imply the next inequality. Use $\sqrt{0.00343}<0.05859$ by squaring (even $0.0586^2-2\cdot0.0586\cdot0.00001>0.00343$). Then $d>0.04141$. For the exponent, $\log 2=2\sum_{l\ge0}(1/3)^{2l+1}/(2l+1)<0.694$ by keeping the first two terms and bounding the rest by $2/(5\cdot3^5)(1-1/9)^{-1}$. Thus $\log 4<1.388<23.8\cdot0.0584$. These are hand inequalities.

**PROVED — what the seed actually gives.** Here is a direct bridge independent of the continuum consumer. At a fixed passing $D$, for $N=2^rD$ put $s_r=\Phi_N$. Then $s_r\le(7/10)^{2^r}/70$. The pressure $p(x)=F(x)/|x|$ is non-increasing in each side by raising normalized transfer probabilities to a power at least one. It has a finite infimum $p_\infty$ by bounded action, reached in the increasing-cube limit by cofinality. Telescoping gives
$$
 N^4[p(N^4)-p_\infty]=\sum_{j\ge0}16^{-1-j}s_{r+j}\le s_r/15 .
$$
Here $N^4$ as an argument denotes the cube. For every $N\le L<2N$, the spectral sum on spatial $L^3$ therefore satisfies
$$
 G(N;L^3)=\log\sum_i(\lambda_i/\lambda_0)^N
 \le NL^3[p(N^4)-p_\infty]\le 8s_r/15 ,
$$
since $\log\lambda_0/L^3=\lim_{t\to\infty}p(t,L^3)\ge p_\infty$. Thus $(\lambda_1/\lambda_0)^N\le e^G-1\le2G\le(7/10)^{N/D}$. The simple top and positivity give a uniform lattice transfer gap at least $\log(10/7)/D$ for all $L\ge D$, and positivity for each of the finitely many smaller admissible $L$. A missing excited level means infinite gap.

**PROVED — scope.** The periodic vacuum limit also follows in the usual transfer sense. For fixed $L$ let the time period tend to infinity. In the normalized trace the complement of the top goes to zero in trace norm by summability and simplicity. An insertion of a bounded function supported in $w$ time steps has operator norm at most $\|f\|_\infty\lambda_0^w$ by absolute kernel domination by $\|f\|_\infty T^w$ (a slice multiplication for $w=0$). For two such functions separated by $r$ free time steps, subtracting the top projection in those steps bounds the connected correlation by the product of sup norms times $e^{-r\log(10/7)/D}$ for $L\ge D$. This survives any local limit as $L\to\infty$. For isotropic periodic cubes the same conclusion holds directly. Choose a dyadic descendant $N$ in $(L/4,L/2]$ for large $L$. Then $G(N;L^3)\le64s_r/15\to0$. On the closing arc of length $L-w$ for any fixed total span $w$, the trace norm of the normalized transfer power less its top projection is bounded by $e^{G(N;L^3)}-1\to0$, and the normalized denominator tends to one. In the reflection-positive transfer reconstruction, the bound on autocorrelations of centered local slab vectors excludes spectral support above that contraction factor by taking even moments, then density. Reflection positivity here follows by integrating the two reflected halves at fixed boundary slices, giving a square, and by positivity of the intervening transfer for a link reflection. This establishes a periodic-limit statement. Other Gibbs states and a fixed physical normalization are outside its scope.

## Where the contrapositive lives

**PROVED — NOTE:61 HOLDS AFTER CORRECTION.** The pointwise reading **FAILS first at “there”**. Replace the two sentences after “Contrapositive” by the following.

> **PROVED.** Suppose some finite $B\ge\beta_0$ has no passing scale, in particular if the periodic lattice gap is zero there. Let $\beta_*$ be the first coupling without a passing scale. There are strictly increasing crossing endpoints $v_k\uparrow\beta_*\le B$ and intervening couplings $\xi_k\in(v_{k-1},v_k)$ with $a<\Phi_{D_k}(\xi_k)<b$ such that
> $$
>  \sum_{k\ge1}\frac1{\sqrt{\mathcal R_{D_k}(\xi_k)}}<\infty.
> $$
> In particular $\mathcal R_{D_k}(\xi_k)/\log^2 D_k$ is unbounded, even in every left neighbourhood of $\beta_*$. Along a subsequence, on at least one fixed member of the four box shapes, the connected zero-spatial-momentum **slab action density** correlator per spatial volume is not $O(D_k^{-5}\log^2 D_k)$. This conclusion is about moving window points. It assigns no scaling dimension.

**PROVED.** The set with a passing scale is open relative to the parameter interval, since the next scale passes strictly. Thus the first failure exists. Take $B=\beta_*$ in the construction above and use the mean value theorem on each $[u_k,v_k]$. It gives $1/\sqrt{\mathcal R_{D_k}(\xi_k)}\le(0.708/d)(v_k-u_k)$. At a limit of $v_k$ below $\beta_*$ one fixed scale would pass strictly on a neighbourhood. All sufficiently later scales would then be strictly below $b$ there, a contradiction. This proves the limit assertion. The series excludes even an eventual bound by **any** prescribed positive envelope with divergent reciprocal sum for $\sqrt{\mathcal R}$, for example $k\log(k+1)$. It need not give a power law. The same reasoning works with the commutator infimum in each box.

**PROVED.** Write $B_i=\sum_x b_i(x)$ with the half-slice convention, and $P_j^{\rm conn}=\sum_x\operatorname{Cov}(b_0(0),b_m(x))$ in box $j$. Translation invariance gives $C_j=2^{j-1}D^3 P_j^{\rm conn}$, hence $\mathcal R=8D^5\sum_j P_j^{\rm conn}$. Each aggregate is nonnegative. There are only four, so pass to a subsequence with one fixed shape. Further expansion is a finite sum of orientation pairs and offsets of boundary slices. It does not select a particular single-plaquette auto-correlation, a pointwise spatial separation, or an infinite-volume state. Even growth by extra logarithms could violate the indicated big-O. **GUESSED.** If a nonvanishing pure power with dimension $\Delta$ governed the sum uniformly, with the usual spatial factor $D^3$, one would expect $\mathcal R\asymp D^{8-2\Delta}$. Neither that scaling ansatz nor the exclusion of marginal logarithms follows. “The plaquette acts as a relevant operator” is not a theorem here.

### Two tests by families of local weights

**CITED.** The wall construction below adapts `library/gap-r11-thermal-solve-fable-check-astra62.md`:70–107 (row 1523). I change the field to test the endpoint claim and compute the full cubic defect for the sharpness question. These are analytic families at arbitrarily large volumes, not numerical examples.

**PROVED — a zero endpoint response despite gap closure.** In four dimensions allow spins $\pm1$ with the hard plaquette constraint that each plaquette is constant or consists of two opposite constant rows of opposite signs (either axis). Each disagreeing edge costs a fixed $J>0$. At plus and minus sites independently sum internal weights
$$
 w_+(z)=e^{2z}+2e^{-z},\qquad w_-(z)=e^{-2z}+2e^z,\qquad z=\beta-\beta_c.
$$
This is an exponential tilt by fixed bounded site scores with fixed positive base weights. Divide out the scalar $\sqrt{w_+w_-}$ per site, leaving the field $h=\tfrac12\log(w_+/w_-)$. It is zero at zero only, since the difference is $4\sinh z(\cosh z-1)$, and both means of the internal score vanish there.

**PROVED.** A disagreement propagates to every parallel edge in its transverse hyperplane by the constraint. Two different wall normals cannot coexist. Thus in any time direction the two constant slices of spatial volume $V$ have transfer block
$$
 \begin{pmatrix}e^{hV}&e^{-JV}\\e^{-JV}&e^{-hV}\end{pmatrix},
$$
and every nonconstant allowed slice must repeat, with eigenvalue $e^{h\sum\sigma-Jw}$ for $w>0$ spatial disagreements. These are positive, the block determinant is positive, and the larger eigenvalue strictly exceeds $e^{|h|V}$. This gives positive transfer traces, simple top and the same doubling algebra. The local half-weights and internal variables may also be retained, by lifting each slice with the square roots of its conditional probabilities (an isometry) and taking zero on the complement. For $h=0$ the two block eigenvalues are $1\pm e^{-JV}$, hence the periodic gap tends to zero. At fixed $h\ne0$ the nonconstant eigenvalues are at most $e^{|h|V-2JL^2}$ on $L^3$ and the smaller block eigenvalue is below $e^{-|h|V}$. There is a uniform gap at that coupling. On an $N^4$ torus the constant of favored sign dominates at fixed $h\ne0$, since the opposite constant costs $2|h|N^4$ and there are at most $4\cdot2^N$ nonconstant stacks, each costing at least $2JN^3$. Thus $\Phi_N\to0$ there, supplying the start on the left. At $z=0$ the internal scores are conditionally independent with conditional mean zero given spins. Disjoint slabs have zero score covariance. In particular $\mathcal R_{D_k}(\beta_c)=0$ for all $k\ge1$. No general transfer or linear-tilt argument turns the moving conclusion into one at the critical coupling. This does not decide a special endpoint law for Wilson SU(2).

**PROVED — the power in (5) can really be necessary in the wider class.** Keep the walls and use instead $h=\beta-\beta_c$ with the spin itself as bounded score. At $\beta_c-u/D^4$ on a cube of side $cD$, $c=1,2$, the nonconstant terms relative to the favored term go to zero by the same area bound. Therefore
$$
 \Phi_D\longrightarrow H(u)=16\log(1+e^{-2u})-\log(1+e^{-32u})
$$
uniformly for $u$ in compact positive intervals. $H$ is positive and strictly decreasing to zero (differentiate). Choose two distinct fixed large $u$ with the intervening values strictly below $b$. The left side of the analogue of (5) stays bounded away from zero while $\Delta\beta=O(D^{-4})$ and the mean score change is bounded. No power below $D^2$ works in that form even inside the small window. The number of terms per site only affects constants. Choosing $H(u)$ inside $(a,b)$ also gives an extensive score jump across the window in the sense that the derivative of $\Phi$ has order $D^4$ somewhere, so $\mathcal R$ reaches order $D^8$. This resolves the class-level heuristic at NOTE:51, not Wilson sharpness.

## What (ACT) says, with the quantifiers kept

**PROVED — exact test.** For an interval $I$ starting at $\beta_0$, define
$$
 M_k(I)=\sup\{\sqrt{\mathcal R_{D_k}(\beta)}:\ \beta\in I,\ a\le\Phi_{D_k}(\beta)\le b\},\qquad \sup\varnothing=0.
$$
These are finite even on the half-line, by bounded slab scores at fixed size. Existence of the $g_k$ in NOTE on $I$ is equivalent to
$$
 \sum_k(1+M_k(I))^{-1}=\infty .
$$
For necessity separate the case of infinitely many $g_k\le1$ and otherwise use $1+M_k\le2g_k$ eventually. For sufficiency take $g_k=1+M_k$. In particular one need only find a suitably weighted subsequence of good sizes. A uniform $O(\log^2 D)$ bound on $\mathcal R$ is one sufficient special case.

**PROVED — on every compact $I=[\beta_0,B]$ the following are equivalent**, assuming the start and doubling.

1. **PROVED** — (ACT) on $I$, even allowing general $g_k$.
2. **PROVED** — Every coupling in $I$ has a passing scale.
3. **PROVED** — All sufficiently large $k$ have **empty** windows throughout $I$.
4. **PROVED** — (ACT) on $I$ with some constant $g(I)$.

**PROVED.** Theorem 4 restricted to $I$ gives 1 to 2. Strict passing neighbourhoods give a finite subcover. Two further scale advances from the largest covering index put all of $I$ strictly below $a$, proving 3. Finitely many remaining boxes cost a finite constant, giving 4 and then 1. No bound on $g(I)$ as the right endpoint moves is obtained. One can even discard endpoint equality tests in the sufficient direction. This explains why a test only at already certified couplings has little diagnostic value.

**PROVED — identification with the earlier seed set.** For the transfer class at issue, passing somewhere on the prescribed ladder is equivalent, at each fixed coupling, to row 708's $\Sigma(1/25)$. Here $S(t;B)=e^{G(t;B)}-1$. A passing $D$ gives $G(N;(4N)^3)\le64s_r/15\to0$ by the pressure proof above. Conversely start with $S(a_0;(4a_0)^3)<1/25$ for some $a_0\ge3$. Use the enlargement inequality and iteration in `library/gap-seed-shape.md`:60–70,72–85,89–110,123,134 **(CITED)**. For clarity, the ingredients can be derived as follows. With two sides fixed, write $F(t,y)=t e(y)+G(t;y)$, $e(y)=\lim_{t\to\infty} F(t,y)/t$, $\ell=\inf e(y)/y$, $\kappa(y)=e(y)-\ell y\ge0$. Symmetry gives $G(t;y)=y\kappa(t)-t\kappa(y)+G(y;t)$. Also $\kappa$ is non-increasing since $e$ is convex in the integer length (take the limit of log power sums divided by length in the other direction), and $e(y)/y\downarrow\ell$, so a positive increment of $\kappa$ could never be recovered. Thus $\kappa(y)\le G(t;y)/(y-t)$ for $t<y$. Pressure monotonicity in $y$ now gives
$$
 G(t;h)\le(h/y)[G(t;y)+tG(t';y)/(y-t')],\qquad h\ge y>t'.
$$
The trivial lower bound on pressure gives finite $\ell$.

**PROVED.** For $r=2^j a_0$, $x=S(r;(4r)^3)$, apply this inequality on the three sides from $4r$ to $8r$ with $t'=3r$. For $t=3r$ the factor per side is 8, for $t=2r$ the recursion is twice the old value plus four times the old $G(3r)$. Hence $G(2r;(8r)^3)\le 8x^2+336x^3$, since $S(pr)\le S(r)^p$ on a fixed box. For $x\le1/25$ the right side is at most $22x^2<1/25$ and exponentiating gives $S(2r;(8r)^3)\le23x^2$ by $e^u-1\le u/(1-u)$. Thus $x\to0$. For any large side $D'$ take $4r\le D'<8r$ and enlarge the transverse sides to $D'$ or $2D'$ with $t=t'=r$. The total factor is at most $(16/3)^3$. Increasing time to $D'$ decreases $G$. Every directional loss is at most $2G(D')$. Consequently $\Phi_{D'}\to0$, including on the chosen ladder. The same eventual conclusion from any passing side follows by the pressure telescope and bounding intermediate sizes between dyadic ones.

**CITED / PROVED.** The set and (NOCRIT) are defined in `library/gap-mid-max.md`:188–207, checked in `library/gap-mid-check.md`:52–58. Thus on the part of the axis under consideration, **local-in-$\beta$ (ACT) is exactly the earlier no-loss-of-seed problem**, with the initial segment below $\beta_0$ to be covered separately if asserting (NOCRIT) from zero. This conclusion uses the seed set, without assuming that every abstract spectral gap implies a thermal seed.

### The half-line is strictly different in the broader class

**PROVED.** The single sequence valid for all $\beta\ge\beta_0$ is more demanding. Here is a separation even for an analytic bounded-score local exponential family. It prevents inferring global (ACT) from compact success by a diagonal argument. Use the same wall model, with two internal Laplace weights and $\beta\ge1$. Choose fixed $\omega>0$ small so that
$$
 I_\omega=\int_0^\infty e^{-x}x^{i\omega}dx\ne0,\qquad A=|I_\omega|\le1
$$
by dominated convergence at zero frequency. Set
$$
 w_-(\beta)=2\int_0^1 e^{-\beta x}dx,\qquad
 w_+(\beta)=\int_0^1 e^{-\beta x}[2+A+\cos(\omega\log x)]\,dx+3e^{-\beta/2}.
$$
These are positive finite site measures tilted by a score in $[-1,0]$, the last term an atom. Extending the difference integral to infinity gives
$$
 w_+-w_-=\beta^{-1}(A+\Re[I_\omega e^{-i\omega\log\beta}])+E(\beta),\qquad
 |E-3e^{-\beta/2}|\le2e^{-\beta}/\beta.
$$
Hence the field $h=\tfrac12\log(w_+/w_-)$ is strictly positive for every finite $\beta\ge1$. The constant-stack estimate gives seeds at every such coupling. Fix a passing even $D_0$ at 1.

**PROVED.** Choose $b_k\in[k^2,e^{2\pi/\omega}k^2]$ where the real part equals $-A$. At $\beta=b_k\exp(y/D_k^2)$ for fixed $y>0$, use $1-\cos z\sim z^2/2$ and $w_-\sim2/\beta$ to obtain
$$
 D_k^4 h(\beta)\longrightarrow A\omega^2 y^2/8 .
$$
The tail times $\beta D_k^4$ vanishes since $b_k\ge k^2$. The cubic defect tends to $H(A\omega^2 y^2/8)$ from the wall calculation, uniformly on compact positive $y$ intervals. Pick fixed $y_1<y_2$ mapping strictly inside the window with distinct limiting values. Its traversal takes $O(k^2/D_k^2)$ in $\beta$. The mean value theorem and Corollary 3 for the bounded score (the half-weight insertion proof applies also after integrating site variables) force $M_k\ge c D_k^2/k^2$ for all large $k$, with fixed $c>0$. Thus global (ACT) fails despite complete seed coverage. This example uses the actual logarithmic derivative of the family, without an arbitrary reparametrization of the score. It is not a Wilson counterexample.

## What changes relative to the record

**CHECKED — scope of search.** I limited the search to the supplied export. `check-2573/record.py` records the input hashes in `sources.tsv` and candidate lines in `matches.tsv` beside it. Searches covered F plus the library (also prior and scripts), including variants of half period, midpoint, purity, score, angle, response, third moment, susceptibility, Fisher and Hellinger. I followed up the relevant mathematical statements, not every lexical match. I found **no earlier combined purity derivative / centered half-slab inequality (2), nor (ACT) in the form stated**. This finding establishes no external priority.

| Status and source under LANE | What is already there |
|---|---|
| **CITED** — F:795–799, `library/gap-mid-max.md`:110–140,150–172, `gap-mid-check.md`:32–39, `gap-vir-sc.md`:61–80,89–104 | Thermal transport and level slopes. Theorem TR uses a continuous nonnegative $K$, real time along a characteristic, one-sided $G_\beta\le-KtG_t$. TR1 budgets $\int K\le\log((L/2)/\lceil\log_2 L\rceil)$ on one suitable cube. The unsubtracted bound leaves an extensive vacuum term. |
| **CITED** — F:1065, `library/gap-ladder-max.md`:154–172 | Open seed set, loss at the first endpoint and $\lvert G_\beta\rvert\le12\lvert B\rvert t\,S(t-1;B)$. It uses the shorter time $t-1$. This is a pointwise estimate for a different quantity. In (5) the mean increments may change rapidly. |
| **CITED** — F:1608–1610, `library/gap-r11-tool-design-fable.md`:66–91,161–221, `gap-r11-tool-design-fable-check-astra62.md`:23–46,75–77 | Commutator freedom, restart with any $C\log L$ on all sufficiently large even sides, cold restriction and a moving violation. The check rejects an all-vector converse and handles multiplicities and the possible unbounded generator. Here it is an infimum of squares. |
| **CITED** — F:1611–1612, `library/gap-twoperiod-solve-fable.md`:38–58,62–87,178–207, `gap-twoperiod-solve-fable-check-astra62.md`:12–22,48–54,91–111 | Two-period derivative, precisely the coefficient $p_i(1-p_i/q)$, and real-power regularity. That application uses the neutral trace and a separate schedule and error budget. It did not establish equivalence to VIR. |
| **CITED** — F:1613–1614, `library/gap-r11-thermal-solve-fable.md`:108–166,280–285, `gap-r11-thermal-solve-fable-check-astra62.md`:29–47,113–131 | BAND and ABS already use a fixed crossing band and a one-sided absolute $O(\log L)$ slope. SQ gives $G'\le\sqrt{2MG}$ with a **backward interval supremum** of the action variance and a step-size proviso. This is closer to NOTE than Lemma G alone. |
| **CITED** — F:1617,1691, `library/gap-agy-seed-approaches-neon.md`:189–215, `gap-wmix-solve-fable.md`:24–41 | Squared half-kernel laws, purity as an affinity, and Fisher control along paths of **boundary fields**. |
| **CITED** — `library/cmtew-crux-fable-5-2.md`:228–232 | Conditional-law affinity and the full fold derivative as a difference of thermal means at two periods. It points back to level slopes. It gives no half-slab derivative bound. |
| **CITED** — F:2616–2617, `library/plan-repair-F-fable.md`:131–150 and `plan-repair-F-fable-check.md`:146,194–198 | Half-period as minimum, and the $B^2$ times half-period covariance bound by total time-sum variance, for one-slice functions including a spatial plaquette sum. This is the core of Lemma 2 already on file. NOTE extends to genuine slabs with temporal plaquettes. |
| **CITED** — F:2678, `library/opus56-free-a.md`:48–57 | The proposed square-root variance estimate and the row 1010 motivation. No proof there. |

**CHECKED.** All abbreviated library filenames here are relative to `library/`. The repeated method is the restart and window. The new step I can identify is paying for the **coupling derivative** by the **midpoint quadratic form**, instead of the neighbourhood supremum, a uniform entropy or a signed rate assumption. It has consequences even for the older thermal observable.

### Exact comparison with VIR and a weaker test

**PROVED.** In a fixed box let $0$ label the simple vacuum. Within each positive spectral block diagonalize $H$ there, and put $v_i=D(H_{ii}/t_i-H_{00}/t_0)$, $v_0=0$, $u=1-p_0$. Write $\sigma^2=D^2 C_{\min}$ with $C_{\min}$ the commutator infimum. For $D>2$,
$$
 p_0\sum_{i>0}p_i v_i^2\le \sigma^2=\operatorname{Var}_p v\le\sum_{i>0}p_i v_i^2,\quad
 G_\beta(D)=\sum_{i>0}p_i v_i,\quad
 \delta'/2=\sum_{i>0}p_i(1-p_i/q)v_i .
$$
Subtract the square of the mean and apply Cauchy–Schwarz on the excited subspace. The simple top derivative follows by squeezing the variational quotient between the old and nearby normalized top vectors. The latter converge up to sign by the strict spectral separation and norm continuity. The formulas for the other derivatives use traces only. At $D=2$ retain the zero-block qualification above. As $q\le p_0$, all four boxes are cold whenever $\Phi\le b$. Thus the minimized test is precisely a weighted mean-square bound on the dimensionless, vacuum-subtracted slopes up to a factor $e^b$. The raw test also charges changes in the eigenvectors.

**PROVED — direct improvement of SQ.** Since $G_\beta=-S(0)$ in the earlier score notation, centering gives
$$
 |G_\beta(D)|\le\sqrt{u/p_0}\,\sigma
 \le\sqrt{e^{G(D)}-1}\ D\sqrt{C(m)} .
$$
Indeed $\mathbb E S^2\ge p_0 S(0)^2+p_0^2 S(0)^2/u$ for $u>0$, with zero derivative for $u=0$. The same estimate holds at real $t>2$ with the spectral quadratic form replacing literal slabs, by the trace differentiation at `library/gap-twoperiod-solve-fable-check-astra62.md`:97–103 (CITED). Moreover
$$
 |G_\beta(D)-\delta'/2|\le u^{3/2}\sigma/(q\sqrt{p_0}),
$$
by Cauchy–Schwarz and $\sum_{i>0}p_i^3\le u^3$. These are two-sided and local in the coupling. A bound $t\sqrt C=O(\log L)$ on the actual **thermal** BAND domain would give ABS there, hence the restarted VIR consumer. The domain in NOTE does not include all those times and shapes.

**PROVED / CHECKED — NOTE:65.** The shared logarithm is with TR2/BAND. TR1 has different quantifiers. By `library/gap-thermdi-astra.md`:154–164 (CITED), VIR tests the signed first moment against $D\sum p_i\log(t_0/t_i)$. A path with constant eigenvalues can have arbitrarily large raw $C$ by rotating two distinct positive levels sufficiently fast. Even after pinching, large negative $v_i$ satisfy the one-sided upper test. Conversely for two levels at arbitrarily small excited mass $u$, taking $v_1=u^{-1/2}$ costs bounded variance but gives ratio $u^{-1/2}/\log((1-u)/u)\to\infty$. That last example tests a single box without a lower bound on its excited mass. It does not contradict the ABS implication on a fixed thermal band. These comparisons are for operator derivatives. The compact seed equivalence supplies a **conclusion-level** implication to local ACT from successful thermal transport. Matching one logarithm is not an equivalence of estimates.

**PROVED — smaller sufficient input.** On the NOTE window, $0\le1-p_i/q\le1$ for $i>0$ since $p_i/q\le e^b-1$. Thus it suffices to bound only
$$
 L_D=\sum_j w_j\sum_{i>0}p_{ji}(v_{ji})_+,\qquad
 (\Phi_D')_+\le 2L_D .
$$
If on the crossings $L_{D_k}\le h_k$ with $\sum1/h_k=\infty$, each step costs at least $(b-a)/(2h_k)$. There is no observability or integrability issue for this pointwise use of the mean value theorem. ACT implies this test by Cauchy–Schwarz ($\sum_j w_j u_j\le\Phi$). A **single** excited atom of mass $u$ with $v=u^{-1}$ has bounded first cost and unbounded second cost as $u\to0$ even in the presence of a fixed second excited mass. Consequently large raw correlations alone would be a poor reason to abandon seed transport.

## Cutoff comparison

**CITED / CHECKED — NOTE:69 is conditional and its description of row 1010 needs correction.** See F:1101, `library/prior/gap-o3-continuum-rg-read-opus.md`:123–136,142–151,176–187,196–203, `library/cmte-2dcheck-opus.md`:86–92. The 2D argument uses an **integrated** comparison of covering sums. The pointwise relative estimate is explicitly problematic at 125. The price is linear in terminal volume. It is not obtained by assuming a uniform log-density difference, and row 1010 does not supply such a difference or a positive-transfer path in 4D. It proposes a 4D exponent budget. The input across the intermediate couplings and the comparison across cutoffs are separate.

**PROVED — corrected implication.** Write $\epsilon_K=L^{-(2-\nu)K}$, fixed $L>1$, and let $\lambda$ denote the exponent of the needed bare side in units of $L^K$. Take terminal side $m_K\asymp L^{\rho K}$ with $\rho>\max(0,\lambda-1)$ and the required rounding or divisibility. The volume charge tends to zero if $4\rho<2-\nu$. A charge $O(\epsilon_K m_K^2)$ instead needs $2\rho<2-\nu$, admitting any $\lambda<2-\nu/2$, hence any $\lambda<2$ if $\nu>0$ can be taken sufficiently small. To get this from NOTE on a unit parameter interval one needs matching scalar-stripped endpoints, a common differentiable trace representation for each doubling with a stationary additive log-weight derivative and the two-insertion identities, and $\operatorname{Var}(\partial_s\log w_s)\lesssim\epsilon_K^2m_K^4$ on the four relevant boxes, uniformly for the cutoffs compared. Use Corollary 3 up to the first exit from a seed with margin, or the unrestricted angle bound. The extra derivative of a nonlinear score need not vanish since only the variance inequality is used. Positivity of endpoint partition functions alone does not supply these identities. The conditional exponent improvement still needs a bare mixing theorem.

### An alternative with only the reference transfer

**PROVED — one-sided change of measure.** Here is a way to drop positive transfer along the path. On each of the five reference boxes $V_j$ suppose the new/reference partition ratio is $\mathbb E_j e^{X_j}$, up to a common per-cell scalar that cancels from $\Phi$. The reference box may be fine, with extra independent or conditionally sampled variables integrated into the observable, provided the support and copying conditions below hold on the transfer paths. Put
$$
 r_0=\log\mathbb E_0 e^{X_0}-\mathbb E_0 X_0 .
$$
For each doubled direction in turn decompose $X_{j-1}=\sum_\ell O_{j\ell}$ into arc observables, each supported on at most **half** the reference period including its end slices. Require that the expectation of $X_j$ equals twice the sum of the expectations of their individual copies on the doubled box. Copies must have the same marked bridge kernel on their support, with the same conditional law for any added variables. This works for a common sum of translates of local terms that fit, by unwrapping each arc separately. Put $A_j=\sum_\ell\sqrt{\operatorname{Var}_{j-1} O_{j\ell}}$. Then
$$
 \Phi_{\rm new}-\Phi_{\rm ref}
 \ \le\ 2\sum_j w_j\sqrt{e^{\delta_j/2}-1}\ A_j +16r_0 .
$$

**PROVED.** Pad one centered arc observable to half-period $m$ with ordinary unmarked transfer steps. Its kernel $K_O$ is $T^m(x,y)$ times its conditional mean along the bridge. The reference endpoint law is $T^m(x,y)^2\,dx\,dy/Z_D$, so conditional Jensen gives $\|K_O\|_{HS}\le\sqrt{Z_D\operatorname{Var}_D O}$. By sewing, the change of expectation is the trace pairing with $T^{3m}/Z_{2D}-T^m/Z_D$. The squared Hilbert–Schmidt norm of this difference times $Z_D$ is $\sum p_i^3/q^2-1\le e^{\delta/2}-1$. Apply Cauchy–Schwarz, sum arcs and telescope the expectations. The log ratios differ from the expectations by nonnegative Jensen remainders. The doubled-cube remainder occurs with a minus sign and can be dropped. No transfer derivative or positivity at intermediate cutoffs occurs.

**PROVED — usable sufficient data.** With $A_j=O(\epsilon_K m_K^2)$ and $r_0=O(\epsilon_K^2 m_K^4)$ this has the improved budget for a bounded reference defect. In fact the linear term is $O(\sqrt{\Phi_{\rm ref}}\epsilon_K m_K^2)$ for small defect. The first condition follows from variance $O(\epsilon_K^2 m_K^4)$ for each of a **bounded number** of macroscopic partial sums (e.g. group translates by starting quarter for terms of span at most a quarter). A bound for the full sum need not bound the parts. The second condition follows from $\int_0^1(1-s)\operatorname{Var}_{0,s}X_0\,ds$ by Taylor's formula under exponential tilting on the small cube, or from a direct bound on that log moment. Vanishing errors in the copying and scalar identities may be added with their telescope weights. **ARGUED.** This gives a concrete alternative task for the cutoff program. I have not established a suitable representation for the actual matched effective densities, the partial-sum estimates, or the moment estimate. Signed or wrapping terms cannot be treated as local log tilts without proof.

**PROVED — calibrated size caveat (NOTE:68).** Write the target sizes as $N_i=rL^i$, with the calibrated couplings $\beta_i$. If the passing size is bounded by $C L^i$ infinitely often, a fixed integer $r$ suffices. Indeed enlarge the passing size by a fixed number of doublings to make $s_j$ arbitrarily small uniformly, and choose $r$ to dominate that enlarged size divided by $L^i$. For any larger $T$ bracket by $N\le T<2N$ with $N$ a dyadic descendant. Then $\Phi_T\le16 T^4[p(N^4)-p_\infty]\le256s_j/15$. Thus, for example, $23.8g\limsup_i\beta_i/(i\log L)<1$ with a constant $g$ suffices. Arbitrary constant $g$ gives no such comparison from Theorem 4. The target in F:2435,2439 keeps one physical multiplier fixed. It is incorrect to identify all finite-$\beta$ seeds with that target.

## Attack on the Wilson input

**PROVED given the cited estimates — a smaller region.** At small coupling one can bound $\mathcal R$ even without a window. On any fixed $0\le\beta\le b_0<1/18$ the one-link comparison of `library/gap-mid-max.md`:282–304 (CITED) applies with $\alpha=18b_0$. Tilt by a bounded observable $g$ on a distant support using density $1+(g-\mathbb E g)/(2\|g\|_\infty)$, or first use a slightly smaller tilt. Only that support's conditional laws change. Its comparison applied to a plaquette $f$ gives $|\operatorname{Cov}(f,g)|\le 2\|g\|_\infty\Delta(f)\alpha^{\rm dist}/(1-\alpha)$, with $\Delta(f)$ the sum of single-link oscillations, at most 8 here. Link positions in a common plaquette differ by at most one cyclic time step. The two slabs have distance at least $D/2-1$ in that graph. Summing the pairs gives $\mathcal R=O_{b_0}(D^8\alpha^{D/2-1})$ for $D\ge4$. The comparison needs the one-link contraction, which is not available this way in the middle.

**CITED / PROVED — the window is also bounded above in coupling for each $D$.** The winding-sector estimate `library/gap-solve-astra62.md`:110–141, checked in `library/gap-solve-check-opus.md`:82–94, gives $m_\beta(D^3)\le 2KD/\beta$ for $D\ge3$, $\beta\ge\max(4,2K)$, with absolute $K$. On the first shape $p_0\ge q\ge e^{-b/8}$ at a passing point. Therefore $e^{-D m_\beta(D^3)}\le S(D;D^3)\le e^{b/8}-1<1$, so $\beta\le 2KD^2/\log(1/(e^{b/8}-1))$ in that range. Thus one can cut off all large $\beta>C D^2$ without any extrapolation. In particular each sufficiently large scale started at $\beta_0$ really must traverse its window at some finite coupling. Neither this upper bound nor the eventual failure at fixed $D$ proves a finite common endpoint.

### An equivalent single-box measurement using the Wilson law

**PROVED.** For $D=D_k,\ k\ge1$, write $D=4n$, $m=2n$. In each box take the two spatial link slices $X,Y$ at $0,m$. In the intervening half put $U=(B_{n-1}+B_n)/2$ and define
$$
 W_j=\operatorname{Var}(\mathbb E[U\mid X,Y]).
$$
This is measured with the original periodic law on that box, with typical boundary data. It satisfies
$$
 C_j(m)\le W_j=\tfrac12(C_j(m)+C_j(m-1))\le C_j(m-1).
$$
Indeed the two halves are conditionally independent given the slices and reversals of one another. The central **pair** is invariant under reversal. The covariance of its averages in the two halves is the conditional-mean variance, and expanding it gives the displayed lags. Equivalently the centered kernel is $T^{n-1}(MT+TM)T^{n-1}/2$ with $M=H-\mu T$. Replacing the pair by just one of its slabs without reflecting the location loses the identity.

**PROVED — no power or logarithm lost.** With $C=C_j$, Hölder in the centered spectral sum yields
$$
 C(m-1)\le C(m)^{1-1/(m-1)}C(1)^{1/(m-1)} .
$$
For $m=2$ this is just equality, with the zeroth power one. Here $C(1)\le C(0)\lesssim D^6$ by boundedness. Thus, writing $x=D^2 C(m)$,
$$
 D^2W_j\le \max(1,x)(C_*D^8)^{1/(m-1)}
$$
with a common $C_*\ge1$. The factor tends to one. It follows that (ACT) is **equivalent**, up to replacing $g_k$ by a constant multiple of $1+g_k$, to the same test with $W_j$ in place of $C_j$. This is a projected **local action** test, quite different from requiring that two whole slice laws nearly factor. Translation averaging is part of it. In particular it asks for the standard deviation of the conditional **spatially averaged** density $U/(2^{j-1}D^3)$ to be $O(g_k D^{-4})$ simultaneously on the four shapes. It does not require this estimate at each prescribed spatial site or boundary condition.

**PROVED — a variational route on actual SU(2) links.** Inside the first half keep $X,Y$ fixed, and for every other link $e$ let $P_e$ be conditional averaging of that link alone. The exact kernel is Haar tilted by $\exp(\beta\,v_e\cdot x_e)$ with $v_e$ the sum of the oriented unit-quaternion staples, by linearity of each plaquette in that link. In $L^2$ of the half-path marginal,
$$
 W_j=\inf_{\{F_e\}}\ \mathbb E\!\left[\left(U-\mathbb E U-\sum_e(I-P_e)F_e\right)^2\right] .
$$
Each $P_e$ is an orthogonal projection. The orthogonal complement of the sum of the ranges of $I-P_e$ is the intersection of the ranges of $P_e$. This consists precisely of functions of $X,Y$. At finite coupling the density is bounded above and below by positive constants on the finite product, so the intersection can be taken under product Haar, where successively integrating the interior coordinates proves the assertion. Taking the closure is automatic in the infimum.

**PROVED — one explicit failed attempt.** Single-link conditional replacements by themselves leave the opposite covariance unchanged. For any one of the above subtractions $R=U-\mathbb E U-\sum_e(I-P_e)F_e$, $\operatorname{Cov}(R,U_{\rm opposite})=W_j$ by conditional independence. Resampling interiors separately in both halves also leaves this covariance invariant. The variational formula needs a bound on the residual **norm**, which this orthogonality does not give. Single-link contraction pays up to a fixed influence per neighbour and the proof above stops at $\alpha=1$. Boundedness alone gives $O(D^6)$ for $W_j$. Even assuming extensive action variance yields only $O(D^4)$ for $\mathcal R$ by Lemma 2. Without that assumption, the immediate pointwise bound is $O(D^8)$, while its integral over any coupling interval is $O(D^4)$ by 3a's variance calculation. Thus NOTE:66 needs to specify which quantity or assumption gives the four powers.

**PROVED — a less demanding alternative to a uniform estimate.** Let $I=[\beta_0,B]$ be compact and $E_k$ the integral of $\mathcal R_{D_k}$ over its window in $I$, allowing the larger $D_k^2\sum_j w_j W_j$ as well. Each completed crossing in $I$ satisfies
$$
 (v_k-u_k)E_k\ge(d/0.708)^2
$$
by Cauchy–Schwarz. Thus $\sum_k(1+E_k)^{-1}=\infty$ suffices on $I$. A corresponding finite-endpoint obstruction is $\sum_k E_k^{-1}<\infty$. In particular an $O(\log D)$ **integral** on those windows would suffice. The test is local to an interval, so it too is equivalent to coverage there.

## What I would ask instead for lattice transport

**PROVED — one rectangular box, no window.** Fix $I=[\beta_0,B]$ and the start in NOTE. For even $D\ge4$, use **only** time $D$ on spatial $(4D)^3$. Write
$$
 Y_D=D\sqrt{C(D/2;(4D)^3)},\qquad E(D)=\int_I Y_D^2\,d\beta .
$$
There is a dichotomy.

**PROVED.** Under coverage, $Y_D$ tends to zero exponentially in $D$ uniformly on $I$.

**PROVED.** At a first loss $\beta_*\in I$, for every $\beta_0\le b'<\beta_*$,
$$
 \liminf_{D\to\infty}\int_{b'}^{\beta_*}Y_D\,d\beta\ \ge\ 2\arctan(1/5),
 \qquad E(D)\longrightarrow\infty .
$$
Moreover $\sum_{k\ge1}(1+E(2^k D_0))^{-1}<\infty$.

**PROVED — cold estimate.** Use the common passing size $D_*$ from the finite subcover. For all large $D$ choose $N=2^r D_*$ in $(D/8,D/4]$. The pressure proof gives $G(N;B_{\rm sp})\le 32^3s_r/15$ on the single shape and on all four shapes in NOTE. Hence for $l\ge D/2-1$, $S(l;B_{\rm sp})=O(e^{-cD})$ for some $c>0$, uniformly in $\beta\in I$. With $r_i=t_i/t_0$ and $M=(H-\mu T)/t_0$, absolute kernel domination gives $\|M\|\le 2\|B_0\|_\infty=O(D^3)$. In the centered trace $\sum_i r_i^{D-1}M_{ii}=0$, so $|M_{00}|\le\|M\|S(D-1)$. In the quadratic form sum first over $j$ for $i>0$, using $r_j^{m-1}\le1$, and then exchange indices to cover $j>0$. Thus
$$
 C(m)\le\|M\|^2\{ S(D-1)^2+2 S(m-1)\}.
$$
The polynomial factors can be absorbed by decreasing $c$. In particular **the unwindowed** $\mathcal R_D$ of NOTE also decays exponentially on every compact covered interval.

**PROVED — obstruction.** Put $X_D=S(D;(4D)^3)$. The earlier score estimate for $G$ gives
$$
 \left|\partial_\beta\,2\arctan\sqrt{X_D}\right|
 = |G_\beta|/\sqrt{e^G-1}\le Y_D
$$
where $G>0$, with the integrated extension at zeros. At $b'$ we have $X_D\to0$ by the same cold estimate for that one coupling. At $\beta_*$ we have $X_D\ge1/25$ for **every** $D\ge4$, by the equivalence with $\Sigma$. Integrate. Cauchy–Schwarz now gives $\liminf E(D)\ge (2\arctan(1/5))^2/(\beta_*-b')$ for every such $b'$, proving divergence.

**PROVED.** For the series take $x=1/50$. Start at a sufficiently large dyadic index with $X_D(\beta_0)\le x$. Every hit of $x$ puts $X_{2D}\le23x^2<x$ by the enlargement iteration above. Between that hit and the next scale's first hit of $x$ the next angle gains at least $2(\arctan\sqrt{x}-\arctan\sqrt{23x^2})>0$. The successive intervals are disjoint up to endpoints and fit in $I$. Their lengths are at least the square of this constant divided by the corresponding $E(2D)$. This proves the series claim. Thus even an **integrated** $E(2^kD_0)=O(k)$ suffices for coverage, as would bounded $E(D)$ along **any** unbounded sequence of even sides. The argument involves neither a continuum of transfer times nor a supremum over aspect ratios. These are tests for the compact consumer. They do not bound the global sequence in NOTE.

**CITED.** The finite-size mean-plaquette difference as an integrand is already in `library/prior/gap-o3-continuum-rg-read-opus.md`:182–187,196–198. The following uses just its positive part and asks for a tail bound.

**PROVED — a signed observable on just two isotropic cubes.** Let $P_D^{\rm cub}$ be the mean normalized plaquette on $D^4$, and define
$$
 H_D=D^4(P_D^{\rm cub}-P_{2D}^{\rm cub})_+
     =(\Phi_D')_+/96 .
$$
The equality follows directly from the densities of plaquettes and the factor 16. Coverage makes $H_D$ uniformly exponentially small on $I$ by the cold estimate and the global derivative bound. Failure gives
$$
 \liminf_{D\to\infty}\int_{b'}^{\beta_*}H_D\,d\beta\ \ge\ b/96
 \qquad (\beta_0\le b'<\beta_*).
$$
Indeed $\Phi_D(b')\to0$ and no such $D$ passes at $\beta_*$, since any passing size gives the prescribed ladder. Thus **uniform integrability** of these positive parts on $I$, even on an unbounded subsequence, is necessary and sufficient. For instance a bounded $\int_I H_D\log(1+H_D)\,d\beta$ on that subsequence suffices. Above a threshold $R$ the integral of $H_D$ is then bounded by a constant divided by $\log(1+R)$, below it by $R$ times interval length. A bound on first moments with an arbitrary constant alone would not give this tail argument.

**ARGUED — priority.** I would try to exclude concentration of this signed plaquette difference on shrinking coupling intervals. It keeps cancellations between the boxes and only the dangerous sign. If a method controls only squares, I would try the one-rectangle integral above. Both tests have the full difficulty of (NOCRIT) on compact intervals. They specify what would suffice without the extra large-$\beta$ uniformity of global (ACT). I have no proof of either estimate in the uncovered Wilson range.

## The compact U(1) test, including the missing periodic input

**CHECKED / CITED.** The qualification in `library/gap-r11-tool-design-fable-check-astra62.md`:33–38 was important. An infinite-volume fixed-boundary statement or a Villain Langevin conclusion would not by itself settle this question. A later route is F:1656,1662, `library/gap-band-cut-covariance-astra62.md`:145–245 (row 1565), `gap-band-cut-covariance-astra62-check-opus.md`:26–57. It proves a nonvanishing odd-charge probability at fixed aspect given the periodic Villain expansion cited there. Already at aspect $n/w=256$, any passing cube would imply $G(w;n^3)\to0$ along dyadic $w$ by the pressure estimate above with factor $256^3$, impossible since the vacuum is even. That is a sufficient bridge. The periodic expansion from outside this export was not rechecked.

**PROVED — independent version of the periodic step.** I give a direct argument on isotropic cubes, to avoid needing that expansion. The unit sheet, reduction of the phase modulo $2\pi$ and use of offset Gaussians are credited to row 1565. The replacement below splits off independent Gaussian damping before summing connected currents. Only existence of a large finite coupling is needed.

**PROVED — offset Gaussian flux.** On the dual periodic four-cube of side $N\ge4$, give closed integer two-forms $F$ weight $\exp(-\|F-y\|^2/(2\gamma))$ with arbitrary real offset $y$. Norms sum squares over positive cells. Use $d$ for coboundary in the appropriate degree and $d^*$ for its adjoint. The period $Q$ sums $F_{23}$ on a $23$ plane, independently of the other two coordinates by closure. Put $S_{23}=1_{\{x_2=x_3=0\}}$ and zero elsewhere. This closed unit-period sheet has harmonic part $h_{23}=N^{-2}$ with $\|h\|^2=1$. Write $S=h+db$. Indeed on each nonzero Fourier mode the coboundary is exterior multiplication by the vector $(e^{ik_i}-1)_i$, with contraction by its conjugate divided by its squared length giving a contracting homotopy. This also identifies $\operatorname{im}d^*$ on edges as the divergence-free real currents with zero directional sums.

**PROVED.** Put $\Lambda=d\mathbb Z^{\rm edges}$, a full lattice in $W=\operatorname{im}d$ on two-forms (it is discrete and spans). On any coset $F_0+\Lambda$ split $F_0-y=du+h_\perp$ by orthogonal projection onto $W$. The mass is
$$
 e^{-\|h_\perp\|^2/(2\gamma)}\Theta(u),\qquad
 \Theta(u)=\sum_{a\in\Lambda} e^{-\|a+du\|^2/(2\gamma)} .
$$
Shifting by $\pm S$ changes $u$ by $\pm b$ and $h_\perp$ by $\pm h$. I claim, uniformly in $N,u$ for sufficiently large fixed $\gamma$,
$$
 \sqrt{\Theta(u+b)\Theta(u-b)}\ge e^{-1/2}\Theta(u).                    \tag{6}
$$

**PROVED — Fourier representation.** Expand the periodized Gaussian on $W/\Lambda$. The coefficient at a dual vector $q$ is a common positive constant times $e^{-2\pi^2\gamma\|q\|^2}$ by unfolding the fundamental cell and integrating the Gaussian. The series converges absolutely. The map $q\mapsto j=d^*q$ identifies the dual lattice with the integer currents in $\operatorname{im}d^*$, since the duality condition is exactly integer pairing with all integer one-forms after applying $d^*$. Then $\|q\|^2=\langle j,Gj\rangle$ with $G=(d^*d)^{-1}$ on that image. There is a fixed $c>0$ with $G\ge cI$ there, since the number of incident cells is bounded (apply Cauchy–Schwarz to the four terms per face and sum). Split $G=cI+(G-cI)$. Represent the second factor by a centered Gaussian edge field of covariance $\gamma(G-cI)$ on the image, zero on its orthogonal complement. Add independent uniform $[0,1]$ constants in each of the four directions to impose the zero sums by Fourier integration. Thus, up to that same constant, $\Theta(u)$ is the expectation, with $z$ equal to $u$ plus these fields, of
$$
 Z(z)=\sum_{\substack{j\ {\rm integer}\\\operatorname{div}j=0}}
    e^{-2\pi^2 c\gamma\|j\|^2}e^{2\pi i\langle j,z\rangle}.
$$
All sums at fixed volume are absolutely convergent. Crucially one need not constrain each connected component to have zero winding.

**PROVED — connected pieces and interpolation.** Each current is uniquely a collection of vertex-disjoint connected nonzero currents $p$ (split the occupied edge graph into components). Denote its edge count by $r$, its vertex set by $V_p$, its damping by $a_p=e^{-2\pi^2 c\gamma\|p\|^2}$. Choose $d_p$ congruent to $2\pi\langle p,b\rangle$ in $[-\pi,\pi]$, with opposite signs for $p,-p$. Uniformly,
$$
 |d_p|\le C r\|p\|_1/N^2 .
$$
For $r\ge N$ use $|d_p|\le\pi$. Otherwise an integer divergence-free flow decomposes into directed simple cycles by successively removing cycles, counting multiplicities. Each length is at most $r<N$, so it lifts to a closed path without winding. Sorting the coordinate steps by adjacent swaps and cancelling opposite steps fills a cycle of length $l$ by at most $l^2$ unit faces with signs. The total integer filling has $\ell^1$ norm at most $r\|p\|_1$. Pair with $db=S-h$. The integer sheet disappears modulo one and $h$ gives the bound.

**PROVED — uniform logarithmic curvature.** Give a piece weight $a_p e^{2\pi i\langle p,z\rangle+itd_p}$ for real $t$, and let $Z_A(t)$ sum collections with vertices in $A$ including the empty collection. Here is a direct deletion argument. Uniformly in the vertex $x$ and $N$,
$$
 \sum_{p:\ x\in V_p} a_p e^{2r}(1+2r+C r\|p\|_1)^2=o_{\gamma\to\infty}(1).
$$
Indeed connected supports with $r$ edges through $x$ are at most $8^{2r}$ by a walk on the doubled graph. Sum all nonzero integer labels on those edges without the closure constraint. The polynomial factor is bounded by a constant times a polynomial in $r$ times $\prod_e(1+|p_e|)^2$. The one-edge sum of this factor times Gaussian damping tends to zero, giving a convergent geometric majorant. The same estimates justify the two derivatives.

**PROVED.** Induct on $|A|$ to obtain positivity and, for $x\in A$, bounds $1,N^{-2},N^{-4}$ respectively on the absolute value and first two derivatives of $L_{A,x}=\log(Z_A/Z_{A\setminus\{x\}})$. Start at $Z_\varnothing=1$. By singling out the piece containing $x$, the ratio is
$$
 1+\sum_{p:\ x\in V_p\subseteq A} a_p e^{2\pi i\langle p,z\rangle+itd_p}
                  Z_{A\setminus V_p}/Z_{A\setminus\{x\}}.
$$
The last quotient is the exponential of a negative sum of at most $2r$ smaller deletion logarithms, by removing the other vertices one at a time. It is bounded by $e^{2r}$. The first log derivative of each combined summand has magnitude at most $(Cr\|p\|_1+2r)N^{-2}$ and its second log derivative at most $2r N^{-4}$. Thus the sum after 1 and its first two derivatives, scaled respectively by $1,N^2,N^4$, are uniformly as small as desired. It is real by pairing opposite currents. Taking the real logarithm preserves the stated bounds for sufficiently large $\gamma$ by the formulas $R'/R$ and $R''/R-(R'/R)^2$, closing the induction. Summing $N^4$ deletion logarithms gives $|(\log Z_{\rm all})''|\le1$. At $t=0,\pm1$ the full partition sums are $Z$ evaluated at $z,z\pm b$. Integrate the second derivative against $1-|t|$ on $[-1,1]$, then average the positive sums and use Cauchy–Schwarz on the geometric mean. This proves (6).

**PROVED.** The perpendicular exponential factors cost $e^{-1/(2\gamma)}$ in geometric mean even for arbitrary offsets. Each shift $\pm S$ bijects even-period cosets to odd ones. Arithmetic mean dominates geometric mean, so summation gives
$$
 Z_{\rm odd}(y)\ge e^{-1/2-1/(2\gamma)}Z_{\rm even}(y).
$$
No limit of boundary conditions is involved.

**PROVED — Wilson instead of Villain.** For completeness here is the offset mixture step of row 1565:203–238, with an elementary moment-existence argument. Fix the large $\gamma$ above, let $t=1/\gamma$, and $w_j$ be the Fourier coefficients of $\exp(\beta\cos\theta)$. These are positive, even, summable, and $-\epsilon\le\Delta^2\log w_j\le0$ for all $j$ once $\beta$ is sufficiently large for a prescribed $\epsilon>0$. Indeed $w$ is the convolution of $a_j=(\beta/2)^j/j!$ on $j\ge0$ (zero otherwise) with its reflection. The Toeplitz matrix of $a$ has nonnegative ordered two-by-two minors by the decreasing successive ratios and interval support. Multiplying by its transpose preserves this by the minor expansion and passage from finite sums. For the other side, $j!(\beta/2)^{-j}w_j=\sum_{r\ge0}(\beta/2)^{2r}j!/[r!(j+r)!]$ is log convex on $j\ge0$ by the reciprocal linear factors and Cauchy–Schwarz. Hence $w_{j-1}w_{j+1}/w_j^2\ge j/(j+1)$ for $j\ge1$. On a fixed finite set $w_j/w_0\to1$ by concentration of the normalized weight at zero (the complement of any fixed arc about zero loses exponentially against a smaller arc). This handles both tails and the centre.

**PROVED.** Set $m_j=e^{tj^2/2}w_j$. For $k=0,1$ the matrix $(m_{i+j+k})_{i,j\in\mathbb Z}$ normalized by its diagonal has entries between $e^{-t(i-j)^2/2}$ and $e^{-(t-\epsilon)(i-j)^2/2}$ by summing the second differences from the midpoint with triangular weights. The lower Gaussian matrix has a strictly positive lower operator bound, since its Fourier series is a positive constant times the periodized Gaussian of reciprocal width (compute the coefficients by unfolding). The perturbation has absolute row and column sums tending uniformly to zero with $\epsilon$ by dominated convergence. Both forms are therefore positive on finite sequences for small enough $\epsilon$.

**PROVED.** The Laurent functional $x^j\mapsto m_j$ is nonnegative on every real Laurent polynomial nonnegative on $x>0$. Multiply by an even power of $x$ to clear denominators and substitute $x=y^2$. A nonnegative real polynomial on the line is a sum of two squares by factoring conjugate roots and even real multiplicities. Average these squares at $\pm y$ to split even and odd parts. After undoing the substitution and the even power, one has sums of Laurent squares and $x$ times squares, covered by the two forms. Consequently each finite moment vector $|j|\le n$ is in the closed conic hull of $(x^j)_{|j|\le n}$, $x>0$, by finite-dimensional separation. Approximate it to $1/n$ by finite positive measures. Their total masses and moments at $\pm1$ are bounded, so a subsequence has a weak limit on $(0,\infty)$ (equivalently compactify by $x/(1+x)$, take a subsequence of bounded distribution functions at rational points and use the two tail bounds). Every fixed moment passes to the limit by the next higher and lower moments controlling tails. This gives a measure with all the $m_j$. Push it forward by $y=t^{-1}\log x$ and multiply by $e^{ty^2/2}$ to obtain
$$
 w_j=\int e^{-(j-y)^2/(2\gamma)}\,d\lambda(y).
$$
The measure is finite by summing over $j$ and retaining a nearest integer.

**PROVED — verdict on NOTE:67.** Expand the Wilson cosine weight on each plaquette. Integrating each link enforces zero incidence sum of the integer plaquette indices, so dualizing gives precisely closed integer two-forms on the translated dual cube. A half-turn twist of the spatial 1-links through a cut at the closing time seam multiplies a term by $(-1)^Q$, since the crossed $01$ plaquettes correspond to the dual $23$ plane. Equivalently the twist inserts the spatial cut involution in the transfer trace. Thus for this involution $J$, $\operatorname{Tr}(JT^N)/\operatorname{Tr}(T^N)=1-2\Pr(Q\ {\rm odd})$, so the odd fraction is exactly the trace weight of $(I-J)/2$. Integrate the offset inequality using the positive mixture on every plaquette, by Tonelli. The odd fraction is bounded below by a positive constant independent of $N$ for every sufficiently large fixed $\beta$. The cut commutes with $T$ and fixes its positive simple top, so $p_0$ is bounded away from one on all these cubes. Since $q\le p_0$, $\delta_1$ stays bounded below. This contradicts the dyadic contraction from any passing cube. At zero coupling all cubes pass. Therefore **compact Wilson U(1) fails (ACT)** on some finite interval from the start, with the moving violation proved above. This does not locate the transition, prove failure at a prescribed point, or identify its order.

**ARGUED — mixed SU(2).** NOTE supplies neither a specified path with a starting seed and tangent score nor a proof of no seed at a finite endpoint of that path. For varying fundamental and adjoint couplings use the corresponding linear combination of insertions. If the no-seed premise holds the same obstruction follows. The mixed-action comparison in `library/gap-mid-max.md`:207,357 is explicitly recalled physics. The unconditional “must fail ... at the end point” in NOTE:67 is unsupported. The U(1) test rules out a proof applying unchanged to both models. It does not require a property unique to the single SU(2) Wilson weight.

## Checks and limits of this review

**CHECKED — NOTE:74–76.** I replayed both supplied scripts in one numerical process with single-thread settings. See `check-2573/guides.py` and `check-2573/guides.log`:1–33. The double run gave 29 flags in 4,000, including division warnings and an infinite reported maximum. At 80 decimal digits the maximum was 0.70619678 and 167 values had $1-q<10^{-13}$. All 24 spin cases passed the additional sharp-factor comparison and the largest displayed absolute finite-difference discrepancy was below $10^{-8}$. Peak reported resident memory was 322,813,952 bytes. The thread-pool inspector found no enumerable pools, so the thread settings were by environment. No gauge simulation was run.

**CHECKED — what these tests establish.** `opus56-angle/test_angle.py`:6–17,23–36 prints the loose $D\sqrt C$ and $\sqrt{\operatorname{Var}}$. Its flag uses the loose bound and a comparison with the variance, and the finite difference is printed separately. Dividing both displayed bounds by $\sqrt2$ reproduces the illustrative sharp comparison. The matrix scaling in the spin test omits its scalar derivative in the insertion. This is harmless for centered scores. `opus56-angle/test_exact.py`:4–17 counts ratios above one, with a stable off-diagonal sum for the tangent. The maximum also tests the sharp threshold. It reuses the random draws and rebuilds the matrices at higher precision, so it does not certify each rounded double matrix. Neither a high-precision replay nor the four critical sizes proves the claimed growth law.

**CHECKED — scope.** All mathematical proofs here are by hand. The numerical replay and search inventory supply no proof steps, in the sense of `GOAL.md`:10–20 (CITED). No computer-evaluated finite inequality is used. The process check `pgrep -x lean` could not list processes in this session, so I started no Lean process. There is no Lean certificate or axioms output. No outside expansion, external priority search, or mixed-action endpoint proof is assumed. The work products are this file and the inventory, replay and checkpoint under `check-2573/`. The supplied lane is unchanged.

RESULT: PROVED — Theorem 1 with sharp constant, the null-direction remark, Wilson Lemma 2, Corollaries 3 and 3a and conditional Theorem 4 hold. Repair NOTE:23/29 at zero modes and NOTE:59 in the rounding. The pointwise and relevance inferences at NOTE:61 fail. The corrected moving-window obstruction holds. Compact (ACT) is equivalent to seed coverage, and compact Wilson U(1) fails it on a finite interval. CHECKED — no earlier combined inequality found. ARGUED — the first unproved step for NOTE is $\sum_k(1+M_k([\beta_0,\infty)))^{-1}=\infty$ for Wilson SU(2), with $M_k$ the window supremum of $\sqrt{\mathcal R_{D_k}}$. Even the weaker exclusion of concentration of the scaled positive plaquette shift on every compact interval remains open here. No continuum gap follows.
