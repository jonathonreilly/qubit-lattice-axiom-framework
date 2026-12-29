*Row 2759, gpt-6.3-astra max, state during its second session, 29 December 2026, 19:30 UTC. Written by the author, NOT CHECKED by another model, Lean drafts not run. The job goes on; the final file will replace this one.*

# 2759 · A neutral signal and its scale dependence

> **Expert prompt · imagined for Michael Aizenman, not a quotation**  
> Win with an exact inequality for a gauge-invariant observable in the interacting measure, with a free comparator fixed before taking limits. Perturbative running loses control of the remainder, a strong-coupling expansion loses the weak-coupling regime, and the proposed pair estimate loses the signal to absolute errors. Find a sign that survives conditioning or reflection, sum it across scales, and prove which limits preserve it. Test the result against three free colours and state precisely what it says about the spectrum.

## Current summary

**ARGUED · choice of question.** Keep the Jaffe–Witten goal. A band exit alone needs a control on the same geometry, in the same state preparation, with the same reading for three free colours. Even a true difference at fixed cutoff could disappear on a continuum trajectory. Seek a signed cumulative difference with an explicit scale interval and separate its origin from the question of a physical mass.

**PROVED on paper, subject to review.** There is an **upper exit** on the actual isotropic four-dimensional $SU(2)$ Wilson law. Take any infinite-volume limit from periodic hypercubes with sides powers of two. Write $B_{ij}$ for the average of the four equally oriented scaled magnetic plaquettes at a vertex and $T$ for covariant time shift. Read
\[
         O=((2-T-T^{-1})B_{12})\cdot(B_{13}\times B_{23}).
\]
It uses three time slices. There is no added quadratic term. Let $P_n$ be its centered correlation at separation $2n$ and $G_n$ the same experiment on three independent Maxwell colours with ordinary shifts. For any fixed $1/9<\alpha\le\beta<1/6$, uniformly at $t^\alpha\le n\le t^\beta$,
\[
 G_n\sim A_* n^{-16},\qquad P_n-G_n\sim D_* t^{-1} n^{-8},
 \qquad A_*,D_*>0.
\]
The constants are given in (26), (31), (38). With $x=(D_*/A_*)n^8/t$, the doubling ratio divided by the free one exceeds one by $(255+o(1))x/(1+x)$. The first exit from $(2^{-17},2^{-15})$ starting at a large fixed delay occurs at $n\sim(A_* t/(254D_*))^{1/8}$. The signed log excess sums to $(8\beta-1)\log t+O(1)$ from below crossover to $t^\beta$ for $1/8<\beta<1/6$. See §§6 and 8. Section 11 pushes the upper exponent for this comparison a little further, to any fixed $\beta<1/6+1/60000$.

**Mechanism.** A localized equation at each endpoint preserves the small free term and exposes the first interaction before taking norms. The quadratic coefficient is a sum of two same-sign integrals from the Wilson action after the common-frame cancellation. The delayed overlap with $|B_{13}|^2+|B_{23}|^2$ tends to $-1$ past crossover. Subtracting the calculated admixture restores the faster free power (§7). At first exit the limiting energy probability has weight $1/255$ in a slower component and reaches zero energy (§10). Separated products have a free composite-field description there. This identifies operator mixing and gives no physical mass.

**PROVED on paper for the question's original detector.** Its axis interchange cancels this coefficient. Rederiving its linearization and free calibration gives free-band retention through every fixed power below $t^{1/6}$ in the state used here (§9). In a narrow power interval (58) also resolves its pair up to $o(t^{-1}n^{-10})$ with a nonnegative correction. Strictness and the sign of the change in that ratio are open. Equality with row 2754's state is open.

**FAILED as a gap proof.** The smaller signed correction in the original determinant, a running coupling over exponential scales, matching to a physical continuum trajectory and a uniform positive gap remain open. The next calculation is specified at the end. No imported draft theorem, numerical inference, independent review or Lean run. The finite algebra source is [work/Mixing.lean](work/Mixing.lean). No owner action or paid resource was needed. The physics-loop repository guides are absent here. This is a standalone paper attack, with no change to the supplied record.

## 1. Target and design

**CITED.** Jaffe–Witten §4 asks for a theory with field identification as well as a gap. The compact simple group quantifier is material. There is no reason here to weaken that statement. I work on an earlier question on the homogeneous four-dimensional Wilson law, in lattice units. Nothing below assumes the continuum releases.

**ARGUED.** In 2754 §§47–49 the number for three colours is an asymptotic ratio, not an identity at every lattice separation. If a single field has a gap in its positive spectral measure after some fixed delay, moving the delay out by a further $s$ suppresses the correlation by at least the exponential of minus that gap times $s$. The converse for a single band exit would be invalid. In particular a local operator with three linearized field strengths can acquire a two-field component. That would give the *opposite* change in its doubling ratio. A polynomial crossover might precede the scale at which an effective coupling becomes large. The distinction is important even if the ultimate fall is exponential.

**Plan.** Differentiate just one of three magnetic fields covariantly many times. Remove that leg at *each* end by the Wilson equations with a spatially and temporally localized inverse Laplacian. The boundary terms retain the free signal. The interior defects come with a small factor at each end before estimating any moments. Calculate their quadratic projection on two soft curvatures. The reading must be fixed before selecting the delay, with no tunable admixture of a lower power. In particular try a straight time connector and no appended loops.

## 2. The signal

Use unit quaternions for $SU(2)$, dot and cross in the imaginary part, $ab=-a\cdot b+a\times b$ there. Write $g=t^{-1/2}$, a bookkeeping parameter. The probability on a periodic lattice has product Haar reference and density proportional to
\[
 \exp(-S),\qquad S=g^{-2}\sum_p(1-\operatorname{Re}U_p),
\]
one orientation per unit square. Take any local subsequential limit as all four periods, equal powers of two, tend to infinity at fixed $t$. Time is coordinate 0. The limits can be chosen anew for each $t$. Use no boundary fields or conditioning in the resulting law.

Let $B_{ij}$ be the magnetic clover at a vertex. Average the four $g^{-1}\operatorname{Im} U_p$ in the $ij$ plane touching the vertex, all based there, all oriented as $ij$. In particular reversing $ij$ negates it. Let $T$ on such fields be one time translation followed by conjugation back along the forward time link. Its inverse uses the backwards link. Put
\[
 \begin{split}
 M&=2m,\\
 A_h&=(2-T-T^{-1})^m B_{12},\\
 O&= A_h\cdot(B_{13}\times B_{23}),\\
 P_n&=\operatorname{Cov}(O(0),O(2n\hat 0)),\qquad n>m .
 \end{split}                                                     \tag{1}
\]
Here and below $M$ is fixed independently of $t,n$. The harmless overall factor $g^{-3}$ in $O$ cancels from its doubling ratio. This finite polynomial uses only plaquette holonomies and straight transports. All three factors rotate together at their common base, so it is neutral. Centering removes a possible constant. The reading is time-reflection even, with support radius $m$ in time.

In the free experiment replace each scaled face by one linear curl in each of three independent real colours, with potential covariance the inverse scalar lattice Laplacian in each link direction. Transport is identity. The curvature covariance is the orthogonal Fourier projection $\Pi=dd^*/\Delta$ off momentum zero. Here $d$ is forward exterior difference, $d^*$ its counting adjoint, $\Delta=dd^*+d^*d$ the positive scalar nearest-neighbour Laplacian on each component, by the exterior algebra anticommutators. Write $G_n$ for (1) in this experiment. The two readings use exactly the same clover and time stencil. The free reading is nonzero. No power of a single photon is the reference.

**ARGUED · why differentiate.** This suppresses a hard-to-estimate remainder at *both* sources. Inverting one free equation on a single magnetic leg now gives a summable kernel, even with several powers of distance. A total time difference on the whole scalar would also differentiate any slower signal and would defeat the purpose.

## 3. Local controls from the measure

**PROVED.** For every fixed $q<\infty$, $t\ge2$, every face satisfies
\[
 \|g^{-1}|1-U_p|\|_q\le C_q (1+\log t)^{1/2}.                 \tag{2}
\]
In estimates below $\mathcal L$ denotes a factor $C(1+\log t)^C$ whose fixed constants may change. No rate will require its removal.

Indeed the compact product space gives local limits by subsequences. Conditional integration over any finite list of links uses just the incident faces and product Haar. This passes to the limit against continuous exterior functions because the conditional integral is continuous with a strictly positive denominator, and hence gives the Gibbs identity. Gauge, translation, axis reflection and permutation symmetries pass as well. For a site reflection on a torus, condition on the links within the two fixed planes. The open halves are independent reflected copies, since no face meets both open halves. Thus the expectation of $F\,\theta F$ for real half-functions is nonnegative, including functions with free colour components. Cauchy–Schwarz holds for this form.

For (2) mark one unit four-cube by $f=\exp[t(1-\operatorname{Re}U_p)/2]$ on a face of it. Reflect through opposite site planes bounding a half containing the mark. Cauchy–Schwarz against the empty other half bounds its expectation by the square root of that for two reflected marks. Starting at the end of a marked interval of cubes, double the interval this way as long as it fits in a half-period, then do the same in each successive axis. Marks on the fixed planes are included with their multiplicities. This gives the $1/V$ power of an expectation with one mark in each of the $V$ cubes. Each face belongs to four cubes. To avoid multiple charges use $t/8$ in place of $t/2$ from the outset, so the full integrand including the action is at most one. The partition integral is at least $\exp[-CV(1+\log t)]$ by restricting all $4V$ links to a ball of radius $g$ at identity, of Haar mass at least $c g^3$ by the sphere chart. Then $|1-U_p|\le4g$ and $1-\operatorname{Re}U_p=|1-U_p|^2/2$. Consequently the one-mark tail at $t(1-\operatorname{Re}U_p)\ge u$ is at most $\min(1,\exp[C(1+\log t)-u/8])$. Integration proves (2) uniformly before the limit.

For completeness site positivity gives an actual positive spectral description of (1) at even separations. On the real cylinder functions of the closed upper half take the scalar product $\mathbb E[(\theta F)G]$. A unit forward shift is symmetric by translation. The squared reflected norms $a_j$ of the successive shifts are bounded by the ordinary squared norm and satisfy $a_j^2\le a_{j-1}a_{j+1}$ for $j\ge1$. A strict increase would force unbounded growth, and a zero first norm forces the next to vanish. This gives a self-adjoint contraction on the completed quotient. For the centered source moved up by $m$, $P_n$ is the integral of $\lambda^{2(n-m)}$ against its positive spectral measure on $[-1,1]$. Only the even powers are needed.

### 3.1 Frames and one differentiation

**PROVED.** From a root use paths moving monotonically in fixed coordinate order. Let $G_z$ be their products, $V_e=G_zU_eG_{z+\hat\mu}^{-1}$ and
\[
 A_e=g^{-1}\operatorname{Im}V_e,\qquad X_p=g^{-1}\operatorname{Im}(G_z U_p G_z^{-1}).
\]
Use positive links, faces based at their lower corners, and signs for the opposite orientation. Write $r_z=1+|z-\text{root}|_1$. A framed link is a closed word reducible by at most $C r_z$ adjacent step exchanges and cancellations, by moving the appended step into place. Each exchange costs one conjugated face in distance to identity. Between two coordinate orders a path change costs at most $C r_z^2$ such exchanges. By (2) and Hölder,
\[
 \|1-V_e\|_q\le \mathcal L g r_z,\quad
 \|X_p\|_q\le\mathcal L,\quad
 \|X_p-X'_p\|_q\le \mathcal L g r_z^2 .                         \tag{3}
\]
The last bound is for two orders with the same root, using the rotation of the already scaled face. On a cube use an extra local frame based at one corner. In that frame the link distances are $O_{L^q}(\mathcal L g)$, so after expanding its faces the oriented linear terms cancel in the cube sum. Returning to global frames uses a bounded number of framed links and rotates scaled faces. Thus
\[
                    \|(d X)_c\|_q\le \mathcal L g r_z .       \tag{4}
\]
All estimates are for arbitrary fixed finite moment orders.

For a finitely supported deterministic vector link array $v$ in root colours, vary each raw link so that in the frames **held fixed during the direction evaluation** the variation is
\[
            \dot V_e=\tfrac g2(v_e V_e+V_e v_e).               \tag{5}
\]
This specifies a vector field on the raw links. Its product Haar divergence is zero. On a link outside the path tree neither endpoint path contains that link. On a tree edge $V_e=1$ identically and the two prescriptions coincide, so use the invariant multiplication with coefficient from the nearer endpoint, independent of this link. This also handles backwards branches. Write $D_v$ for differentiation on the original variables, including moving paths when differentiating functions that contain them. Then $\mathbb E[(D_v S)f]=\mathbb E D_v f$ by the Gibbs identity and Haar integration by parts. For one coordinate unit test $e$ and any fixed-degree monomial $f$ in framed faces,
\[
 \left|\mathbb E[(X,de) f]-\mathbb E[\partial_{de} f]\right|
                       \le \mathcal L g r_z .                  \tag{6}
\]
Indeed the insertion in each incident face, referred to its base, is the signed unit direction up to error $O_{L^q}(\mathcal L g r_z)$ by (3). The real-part derivative in the action pairs that direction with the scaled imaginary face, with positive sign in $D_e S$. The imaginary-part derivative of a scaled face equals the incidence direction up to the same error, using $1-\operatorname{Re}U_p=|1-U_p|^2/2$. A differentiated path in a conjugation rotates the scaled face by $O(g)$ since each monotone path visits the link at most once. The product rule gives (6), uniformly in the positions of the other factors. For sums of monomials the error scales with the sum of the absolute coefficients.

### 3.2 Suppressing the low frequencies

**PROVED.** In (6) one can reach a moment error $\mathcal L t^{-1/4}$ relative to scale one. I give the details because the power limits how late an exit the method sees.

Write $D=\Delta^{-1}$ on finite tests, convolution by the Fourier inverse of $1/\sum_\mu 4\sin^2(p_\mu/2)$ in four dimensions. Its differences of any order $k$ are bounded by $C_k(1+|z|)^{-2-k}$. Indeed split a smooth neighbourhood of zero into dyadic annuli of radii $\rho$ by telescoping smooth cutoffs. After rescaling an annulus the symbol times $\rho^{2-k}$ has bounded derivatives of every fixed order. Integration by parts bounds its kernel by $C_{k,N}\rho^{2+k}(1+\rho |z|)^{-N}$, summable with the claimed bound. The complement is smooth periodic and decays to arbitrary order by the same argument.

For a scalar point choose a smooth radial cutoff $\chi(z/B)$ equal to one inside radius $B$ and zero outside $2B$, $B\ge4$, and put
\[
 a_B=\chi(\cdot/B)D\delta_0,\qquad r_B=\delta_0-\Delta a_B.
\]
Then $r_B$ is even in each coordinate, supported within one step of the annulus $[B,2B]$, has $\ell^1$ norm at most $C$, sup norm at most $C B^{-4}$ and $k$th differences at most $C_k B^{-4-k}$. This follows by the difference product rule, using $\Delta D\delta_0=\delta_0$. First differences of $a_B$ have $\ell^1$ norm at most $CB$.

We claim for any $ij$ component with centre of the average within $CB$ of the root that
\[
       \left\|\sum_z r_B(z-z_0) X_{ij}(z)\right\|_2
                      \le \mathcal L(B^{-2}+gB^2).             \tag{7}
\]
First root at $z_0=0$ with $i$ first. Use in place of each face the mean of two transports. The first goes from the axis at layer $z_i$ by the ordered transverse path to the lower corner. The second goes at layer $z_i+1$ to the upper $i$ corner and uses the same oriented square based there. Both start along the $i$ axis. Changing the first to the second costs at most $\mathcal L gB$ in $L^2$ on the support, by commuting one step through the transverse path and rotating the scaled face. Call the symmetrized average $Y$.

Let $S_i$ on root colour variables be translation by one in $i$ followed by transport back along the axis. This is unitary in ordinary $L^2$ by stationarity and pointwise isometry. Choose odd $L$ between $10B$ and $12B$. Reflection about the site plane at $(L+1)/2$ exchanges $Y$ and the translated average with a minus sign. In fact a face at layer $s$ goes to the opposite orientation at lower layer $L-s$, the two transports exchange, and $r_B$ is even in $i$. Bring the first average to the plane along the axis before testing its three components. The paths concatenate to the straight connector, so site positivity gives $\mathbb E[Y\cdot S_i^L Y]\le0$. In the normalized spectral measure of $S_i^L$ on $Y$, $|1-z|^2$ has mean at least two if $Y\ne0$. Jensen therefore gives
\[
                8\|Y\|_2^2\le\|(1-S_i^L)^3 Y\|_2^2 .
\]
On the right restore the lower-corner paths, at cost $\mathcal L gB$ in norm. Along the axis these paths concatenate exactly. Each component is now a pairing $F=(X,f)$ with $f$ the third difference at step $L$ of a translate of $r_B$ times a component unit. It has norms $\|f\|_1\le C,\ \|f\|_\infty\le CB^{-4}$ and support within $CB$.

Set $v=d^*Df,\ w=dDf$. Each satisfies
\[
 \|v\|_\infty+\|w\|_\infty\le CB^{-3},\qquad
 \sum_z(1+|z|)(|v_z|+|w_z|)\le CB^2.                           \tag{8}
\]
Within a sufficiently large multiple of $B$ convolve $CB^{-4}$ against the first derivative bound. Beyond it move the three long differences to the kernel and telescope into at most $L^3$ fourth differences, bounded there by $CB^3|z|^{-6}$ in total. This explains the third power above.

By $f=dv+d^* w$, (4), and the action estimate in the proof of (6),
\[
 \mathbb E F^2=\mathbb E[D_v F]+O(\mathcal L g B^2\|F\|_2).
\]
The deterministic incidence part is $(f,dv)\le\|f\|_2^2\le CB^{-4}$ since $dv=\Pi f$. Its derivative error is at most $\mathcal L g B^{-2}$ in expectation. Indeed each tested face costs $O(\mathcal L gB)$ times the maximum of $v$ on its incident edges, and differentiating the paths costs $O(\mathcal L g)$ times the sum along at most $CB$ edges. Use (8) and $\|f\|_1\le C$. All uses of infinite arrays here follow by finite truncation using (8) and (2)–(4). Solving the quadratic bound gives $\|F\|_2\le\mathcal L(B^{-2}+g B^2)$, since $g B^{-2}\le B^{-4}+g^2 B^4$. This proves (7) in this frame. Changing the root and order costs at most $\mathcal L gB^2$: join the roots by a common path, then each path mismatch reduces by $O(B^2)$ unit squares. The common rotation does not affect the vector norm.

### 3.3 The moment comparison

**PROVED.** In any fixed list of bounded length of component faces within $CB$ of a common root, the difference of the actual joint moment and the three-colour free joint moment is bounded by
\[
                    \mathcal L (B^{-2}+g B^2).                \tag{9}
\]
For the first coordinate $h_0$ of the list use the translate of $a_B$ on this component and write
$h_0=dd^*a_B+d^*d a_B+r_B$ with translates and component indices implicit. In expectation against the product of the others apply (6) to $d^*a_B$, (4) to $da_B$, and (7) with Cauchy–Schwarz to $r_B$. The first two errors cost at most $\mathcal L gB^2$. The deterministic derivative is in direction $\Pi(h_0-r_B)$, so replacing that direction by $\Pi h_0$ costs at most $\mathcal L\|r_B\|_2\le\mathcal L B^{-2}$. This is precisely the Gaussian integration by parts recursion with the stated error. Induct on the number of factors using $|\Pi_{ab}|\le1$. Take $B=\lceil t^{1/8}\rceil$ from now on. For products invariant under a common rotation within each of a bounded number of local frames, we can use separate roots and path orders within the same ball. Joining to the common root as in (7) costs at most $\mathcal L gB^2$ per factor. This proves the same estimate there, also for covariances by expanding them.

### 3.4 A stronger comparison for averages

**PROVED.** If $4\le N\le t^{1/8}$, call a component test on a ball of radius $CN$ an average if $\|f\|_\infty\le C N^{-4}$. Then for all fixed $p<\infty$,
\[
                    \|(X,f)\|_p\le\mathcal L N^{-2}.          \tag{10}
\]
In any fixed product of such averages multiplied individually by $N^2$, the moment error is at most
\[
                         \mathcal L N^2 t^{-1/4}.              \tag{11}
\]
As in (9) for separate frames, use invariant products at the separate roots, all within $CN$.

Here are details of the higher-moment issue in this assertion. In the proof of (7) at scale $N$, take one component $y$ of $Y$ and its odd power $y^k$. Site reflection acts on that component with a minus sign after transport to the plane. To keep the rotations at the plane harmless, use the whole tensor $Y^{\otimes k}$ instead. Reflection positivity on its components gives
$\mathbb E\langle Y^{\otimes k}, (S_i^L Y)^{\otimes k}\rangle\le0$.
Consequently for $p=2k$, by telescoping the tensor difference and Hölder,
\[
 \sqrt{2}\|Y\|_p^k
 \le\|Y^{\otimes k}-(S_i^L Y)^{\otimes k}\|_2
 \le k\|Y\|_p^{k-1}\|(1-S_i^L)Y\|_p .
\]
For an isometry $U$ on $L^p$ let $J=(1+\cdots+U^{b-1})/b$. The identity $(1-U)J=(1-U^b)/b$ and the factorization of $1-J$ by $1-U$ give
$\|(1-U)Z\|\le 2\|Z\|/b+b\|(1-U)^2 Z\|$.
Apply this first to $Y$ with $U=S_i^L$ and $b$ large depending on $k$, and absorb the first term. Apply it then to $(1-U)Y$, using $\|(1-U)Y\|\le2\|Y\|$ and taking the second $b$ large enough. This gives $\|Y\|_p\le C_p\|(1-U)^3Y\|_p$.

For $F$ in the third-difference argument test against $F^{p-1}$ instead of $F$. The same bounds give, for $a=\|F\|_p$,
\[
 a^p\le\mathcal L\{g N^2 a^{p-1}+(N^{-4}+g N^{-2})a^{p-2}\}.
\]
Indeed the action and closure errors hold in $L^p$ and the derivative error in $L^{p/2}$ by (2)–(5), (8) and Hölder. This proves (7) in all these norms, hence all fixed finite norms by increasing $k$. For general averages use $f=\Delta(a_N*f)+r_N*f$. The last term is bounded by the translated version of (7) and $\|f\|_1\le C$. For $v=d^*(a_N*f)$ and $w=d(a_N*f)$ the bounds (8) at scale $N$ follow directly by summing first differences on the support. Apply the same test against $(X,f)^{p-1}$. The deterministic derivative has magnitude at most $C N^{-4}$ since $dv=\Pi(f-r_N*f)$ and both arguments have $\ell^2$ norm $O(N^{-2})$. The extra term from $r_N*f$ costs at most $\mathcal L(N^{-2}+gN^2)a^{p-1}$. This proves (10).

For (11) use the argument of (9) for the first normalized test $N^2 f$ at the larger scale $B=\lceil t^{1/8}\rceil$. Action, closure and residual cost at most $\mathcal L N^2(gB^2+B^{-2})$ by (10) and Hölder. For the derivative, $v=N^2 d^*(a_B*f)$ has sup norm at most $C/N$, by summing the kernel $C(1+|z|)^{-3}$ on a ball of radius $CN$ and using the sup bound on $f$. Each other normalized factor has paths of length $O(N)$ in a common frame, so the error in differentiating it is at most $\mathcal L g N^2$ in each fixed norm. Replacing $dv$ by the full projected direction costs $CN^2 B^{-2}$ per contraction by $\ell^2$ Cauchy–Schwarz. The full contractions are bounded since the normalized tests have bounded $\ell^2$ norms. Changing roots in an invariant product costs at most $\mathcal L gN^4$ per normalized factor in every fixed norm by (3), within (11). This proves (11) by the recursion. In particular the error tends to zero on any fixed power range strictly below $t^{1/8}$.

### 3.5 Passing the eighth power threshold

**PROVED.** In fact (10) holds up to $N\le t^{1/7}$ and the error in (11) there is at most
\[
                         \mathcal L N^2 t^{-2/7}.              \tag{12}
\]
This gain will allow just $M=2$. It comes from a line sum estimate, before any small-coupling expansion of the observable.

In the chosen tree a framed link is exactly a product of at most $C r_z$ framed plaquettes or inverses. Peel off the last occupied direction later in the ordering than the link direction, one layer at a time toward coordinate zero. Both transverse links in each such square are tree links, hence identity, so solve the square for the link in question and repeat. The final link is itself in the tree. The linear imaginary sum in this product is a signed sum $a_e(X)$ along at most three straight segments. No face is repeated within any one segment. In particular the coefficient sum is at most $C r_z$.

Consider a segment of length at most $CB$ within $CB$ of the root, $4\le B\le C t^{1/5}$. For its signed component test $f$, $\|f\|_2\le C\sqrt B$, and $v=d^*(a_B*f),w=d(a_B*f)$ have sup norms at most $C$ by summing the inverse cube on a line, and $\ell^1$ norms at most $CB^2$. Test $F=(X,f)$ against $F^{p-1}$ for even $p$ as in §3.4, with the original, unimproved estimates. The residual $r_B*f$ costs at most $\mathcal L B(B^{-2}+gB^2)$ by the all-scale bound (7) in $L^p$. The proof of that bound used no restriction $B\le t^{1/8}$ before simplifying its right hand side. Action and closure errors cost $\mathcal L g B^3$. The deterministic derivative is $O(B)$ by the $\ell^2$ projection bound and $\|r_B\|_1\le C$, and the derivative error is at most $\mathcal L g B^2$ in $L^{p/2}$. The same quadratic inequality therefore gives
\[
               \|F\|_p\le\mathcal L(\sqrt B+gB^3)
                           \le\mathcal L\sqrt B.
\]
In a product of unit quaternions the error after subtracting one and the linear deviations is bounded by the sum of pairwise products of distances to one, by two telescopings. The real-part errors are quadratic by (2). Hence
\[
           \|1-V_e\|_p\le\mathcal L(g\sqrt{r_z}+g^2 r_z^2)
                       \le\mathcal L g\sqrt{r_z}
                \quad (r_z\le C t^{1/5}).                      \tag{13}
\]
For a pair of paths to the same endpoint of lengths $O(B)$ in this region, one the tree path, the mismatch costs $\mathcal L g B^{3/2}$ by summing framed links. This includes changes of root after appending a common path.

Now in (4) and the action estimate use $\sqrt{r_z}$ in place of $r_z$ up to $C t^{1/5}$, by the same proofs. Beyond that distance use (3). In (8) with $B\le C t^{1/7}$ the new weighted sum is $O(B^{3/2})$ inside this region. Outside, the integral of $CB^3 |z|^{-6}$ with the old weight costs $O(B^3 t^{-1/5})$. At the largest $B$ this last crude cost would be too large. Use **four** long differences in place of three throughout (7) and §3.4. The spectral lower factor is now $16$, and the $L^p$ proof applies by one more use of the isometry inequality, absorbing the lower first term after bounding $\|(1-U)^2Y\|_p\le4\|Y\|_p$. The tail becomes $CB^4 |z|^{-7}$, with old weighted cost $O(B^4 t^{-2/5})\le C B^{3/2}$. The bounds on the support and all unweighted norms are unchanged up to constants. In the derivative estimate for that test the old $gB^{-2}$ is harmless since $gB^2$ is bounded. Thus (7) holds with $B^{-2}+gB^{3/2}$, including frame changes. Repeat the general-average proof with this bound, using (13) within the finite support, to obtain (10) for the enlarged range. Finally set $B=\lceil t^{1/7}\rceil$ in the normalized recursion. The error is at most
$\mathcal L N^2(B^{-2}+gB^{3/2})$, including frame changes and the old derivative cost. This proves (12).

## 4. Removing hard factors separately at the two ends

From here on take **$M=2$, $m=1$**. The differentiated field uses just its two neighbours in time. All radii below are in lattice units. The comparison to be proved is
\[
 \boxed{\displaystyle P_n=G_n+D_*\,g^2 n^{-8}+o(g^2 n^{-8}),
                  \qquad D_*>0,}                             \tag{14}
\]
uniformly for $t^\alpha\le n\le t^\beta$, $5/42<\alpha\le\beta<1/7$. We will also obtain the leading relative estimate down to the free end. The exact finite-lattice $G_n$ in (14) is useful for resolving the sign *before* crossover.

### 4.1 Local identities and size conventions

Write $\equiv$ for equality of integrals against every bounded exterior function, including the constant, outside a ball of radius $n/3$ about the insertion. An error in such an identity below is an actual variable inside the ball, estimated in ordinary $L^p$ for every fixed finite $p$. All expressions are finite and bounded at fixed $n,t$. Two identities in disjoint balls can be applied successively, also for covariances. There is no assertion of pointwise equality for $\equiv$.

Use the coordinate tree with time first at each insertion. Put $R=\lfloor n/1000\rfloor$ for $n$ sufficiently large. For a face test $f$ use the arrays
\[
        r_f=r_R*f,\qquad v_f=d^*(a_R*f),\qquad
                      d^*(f-r_f-dv_f)=0.                     \tag{15}
\]
Here $a_R,r_R$ are the scalar kernels of §3.2. The identity follows from $d^{*2}=0$. The tests $h,b,c$ are the ordinary oriented face stencils of the three factors of (1) on linear curls, high time difference included in $h$. For example $b$ assigns $1/4$ at lower corners $0,-\hat1,-\hat3,-\hat1-\hat3$ on component 13. In a colour component $a$ use $v_f^a$ for $v_f$ times the corresponding colour basis vector. Positive $f$ subscripts here label tests, with no sign convention beyond linearity.

For $l=2$ on $h$ and $l=0$ on $b,c$, the kernel bounds of §3.2 give
\[
 \begin{split}
 |r_f(z)|&\le C n^{-4-l},\\
 |v_f(z)|&\le C(1+|z|)^{-3-l},\qquad
 |dv_f(z)|\le C(1+|z|)^{-4-l}.
 \end{split}                                                  \tag{16}
\]
Indeed move the time differences to the kernels. For a point face anywhere in the ball the same $l=0$ estimates hold about that point. Kernels have radius $2R+O(1)$ about the input. All new paths are monotone to their vertices. With the maximum coordinate norm for the support ball the tree introduces no radius increase. Below there are at most three initial eliminations and at most $4+5+6$ further one-factor eliminations along a term (at orders one through three). Each adds at most $2R+O(1)$ to the maximum radius. Thus the identity balls suffice.

Here are precise polynomial conventions for the expansion. For any closed word $p$ in the fixed frame set
\[
 L_p(A)=\sum_{e\in p}\epsilon_e A_e,\qquad
 q_p(A)=\sum_{s<j}(\epsilon_s A_{e_s})\times(\epsilon_j A_{e_j}).
\]
The signs specify traversals and the sums include repeated edges. For the standard faces write $L=d$ and $q=(q_p)_p$. Use $q_f^\circ$ for the actual weighted loop words of a clover or the time-transported clover in (1), including the outgoing and returning path in each word. For a raw face test $q_f^\circ=(f,q)$. Use $a=a(X)$ for the linear tree link array of §3.5, distinguished from the scalar cutoff kernel $a_R$. On curls, $d a(X)=X$ when $X$ is closed. Indeed for $X=dA'$ solving the tree equations gives $a_e=A'_e$ minus the forward difference of the sum of $A'$ on the root paths. The peeling argument gives the same answer. This applies to all the free fields and constant backgrounds used below.

**PROVED · first order formula.** For the actual scaled loop combination $Y_f$ (or a raw component), and a colour basis vector $e_a$,
\[
 \begin{split}
 Y_f^a={}&(r_f,X)^a+D_{v_f^a} S+g\,R_f^a(X)+\text{higher orders},\\
 R_f^a(X)={}&(q_f^\circ(a(X)))^a-(r_f,q(a(X)))^a
             -(dv_f^a,q(a(X)))-(X,q'(a(X))v_f^a).
 \end{split}                                                  \tag{17}
\]
The last two pairings include colours. In fact with the framed links evaluated at the given configuration, expansion of each word gives $L_p(A)+gq_p(A)$ through first order for its scaled imaginary part. In particular $X=dA+g q(A)+\cdots$. By (15) the entire linear part of $Y_f^a-(r_f,X)^a$ equals $(dv_f^a,dA)$. In differentiating the action we may hold frames fixed, since it is a sum of real parts of closed words. The symmetric prescription (5) gives $\dot A_e=(\operatorname{Re}V_e)v_e$. Thus
\[
 D_v S=(X,dv)+g(X,q'(a(X))v)+\cdots .
\]
For example for small links use $g^{-2}(1-\operatorname{Re}P)=|g^{-1}\operatorname{Im}P|^2/2+O(g^2)$ in the Taylor coefficients, with the real part positive at the expansion point. Equivalently insert the generator directly into the real part and transport it back to the base. This latter exact formula uses only $X_p$ dotted with the rotated generator and gives the same linear coefficient. Subtracting gives (17). Replacing $A$ by $a(X)$ in first-order terms is valid by peeling. When the derivative hits another **actual loop based at the root**, the first two orders are
\[
               D_v Y_b=(b,dv)+g(q_b^\circ)'(a(X))v+\cdots      \tag{18}
\]
and likewise for $c$. No frame derivative is needed for these rooted words. When it hits a bare framed $X$, the paths must also be differentiated. In particular we do not drop rotations on individual factors.

### 4.2 Uniform remainders

**PROVED.** Use the sum of absolute scalar coefficients in the raw $X$ variables as polynomial norm, including a sum over a bounded number of components. The following bounds apply to (17), (18) and to derivatives of raw faces. We give the details to specify exactly which expansion is controlled. No expansion of the probability density is being integrated term by term.

* In (17) at order $g^j$, $1\le j\le3$, the coefficient is a homogeneous polynomial of degree $j+1$. Its norm is at most $\mathcal L n^{2j}$ for ordinary tests (including a point anywhere in the working ball), and $\mathcal L n^{2j-2}$ for $h$ at the root. Truncating just before $g^j$, $1\le j\le4$, gives the same bounds times $g^j$ in each fixed $L^p$ for the tail. Here $D_v S$ stays exact.
* In differentiating any other raw face or fixed rooted loop with these $v$ the incidence derivative is bounded. Order $g^j$ has degree $j$, norm at most $\mathcal L n^j$, with the analogous tail through $j=4$. For $v_h$ differentiating the fixed root loops the bound is $\mathcal L$ at every such order.

To verify this, the product representation in §3.5 expands any $V_e$ in framed face variables. Through degree $k$ its coefficients at degree $j$ cost $C_k r_z^j$, and the error after degree $k-1$ costs $\mathcal L g^k r_z^k$ in $L^p$. For one face expand the real part at the positive square root of $1-g^2|X|^2$. The Taylor remainder estimate holds on $|1-U_p|\le1/2$; on the complement the bounded polynomial in $gX$ and the real part have error bounded by $C_k |1-U_p|^k$. Use (2). For products of arbitrarily many factors, telescope at the first deviation from one, then repeat on the remaining product up to the desired order. Unexpanded suffixes have norm one. Terms with $k$ deviations cost at most $C_k r_z^k$ choices times the fixed-order moment bound by Hölder. Expanding the shorter terms with the one-face remainder yields the stated estimates. This also bounds multiplication by fixed-length words and their derivatives.

In more detail, in $X_p-(dA)_p$ and its rooted analogues the first remaining degree is two in link deviations. The scaled order $j$ costs $\mathcal L r_z^{j+1}$, including the remainder in the stated sense. In $D_v S-(X,dv)$ use the exact incident generator formula above. Its order $j$ costs $\mathcal L |v_e| r_z^j$ on each incident face since the scaled $X_p$ is kept. In (17) the other costs after the linear cancellation are weighted by $|r_f|+|dv_f|$ and the finite input stencil. Thus for $h$ the radial sums cost at most
\[
 C\left(1+n^{j-1}+\sum_{s=1}^{C n}s^{j-2}\right),
\]
up to $\mathcal L$; for ordinary tests use $r_z\le C n$, $\|v_f\|_1\le Cn$ and $\|dv_f\|_1\le C\log n$. These imply the asserted weaker powers. In differentiating a framed face, the incident part has the fixed-word bounds. The path variation is a sum of $O(n)$ terms with one explicit $g$, a scaled face and generators transported on the tree. At the given configuration the tree links are identity, and the prescribed infinitesimal motions on them are $g v_e$. Hence the path term costs at most $\mathcal L g n\|v\|_\infty$ and is linear in $X$. This proves the derivative bounds. All these estimates survive multiplication by any bounded number of raw factors by Hölder. The homogeneities follow by counting one scaled field per power of a link increment and the one division by $g$ in a scaled face. Throughout this calculation $n\le t^{1/7}$, so logarithms of $n$ are absorbed by $\mathcal L$.

### 4.3 The two polynomials that survive

**PROVED.** Put $Z_f=(r_f,X)$ and $H=\epsilon_{abc} Z_h^a Z_b^b Z_c^c$, with summation over colour indices (the subscripts $h,b,c$ on fields always denote the three stencils). Write $B=(b,X), C=(c,X)$ for the *linear* root fields in the following polynomials. Define
\[
 Q_h=\epsilon_{abc}\left\{R_h^a B^b C^c+
       [(q_b^\circ)'(a(X))v_h^a]^b C^c+
       B^b[(q_c^\circ)'(a(X))v_h^a]^c\right\}.                \tag{19}
\]
In this notation $a(X)$ is always the tree map, regardless of a summation index. Let $Q$ be $Q_h$ plus
\[
       \epsilon_{abc}\left\{ Z_h^a R_b^b C^c+
                                      Z_h^a Z_b^b R_c^c\right\} \tag{20}
\]
and the following derivative terms. Add the order-one coefficients (meaning coefficients of $g$) of
\[
       \epsilon_{abc}\big\{(D_{v_b^b} Z_h^a)Y_c^c+
             Z_h^a D_{v_b^b}Y_c^c+D_{v_c^c}(Z_h^a Z_b^b)\big\}. \tag{21}
\]
These terms have norm $\le\mathcal L/n$ since $\|r_h\|_1\le C n^{-2}$ and §4.2 gives at most $Cn$ up to logarithms for their derivative. Zeroth-order derivatives in all these expressions vanish after contraction with $\epsilon$: the two colour slots would have to agree. This cancellation holds before making estimates.

The local identity is
\[
            O\equiv H+g Q+g^2 Q_2+g^3 Q_3+
                              O_{L^p}(\mathcal L g^4 n^6),     \tag{22}
\]
where $Q_j$ has degree at most $3+j$ and norm at most $\mathcal L n^{2j-2}$, including $Q_1=Q$. Indeed use (17) first on $Y_h$. Apply integration by parts to $D_{v_h^a}S$ against the other two actual loops, using (18). This gives (19) at order one, and leaves $Z_h Y_b Y_c$ with the colour contraction. Apply the same replacement to $Y_b$ there and then to $Y_c$ in $Z_h Z_b Y_c$. This gives (20)–(21). In all positive-order terms expand any remaining fixed root loops in raw faces by peeling. The bounds of §4.2 apply, with $n^{-2}$ saved by $Z_h$ after the first step. This proves (22), including the tail estimate. Each replacement is an identity modulo the stated exterior tests because no differentiation reaches the exterior.

For the positive orders of (22) eliminate remaining raw factors as follows. In a monomial choose one raw $X_p^a$ and use (17) for the corresponding point. Keep its residual $Z_p^a$ as a smoothed factor, never choosing it for elimination again at this order. Integrate the action derivative by parts on all the other factors, **including** any smoothed factors. At order zero this is just the incidence derivative (a scalar contraction). Its coefficient is bounded by (16) and the bounded $\ell^1$ norms of the smoothing kernels. At positive orders expand any smoothed factors back into raw ones if necessary. An order increment $j$ costs at most $\mathcal L n^{2j}$ in coefficient sum and increases the degree by at most $j$. Keep total order through three. At a fixed order each zero-cost step reduces the number of raw factors by at least one. This proves termination and the support bound in §4.1. At the first order discarded use the tail version of §4.2 with the original coefficient norm. Thus the error remains $O_{L^p}(\mathcal L g^4 n^6)$. There is no factor for the number of faces in a ball beyond what the coefficient sums already charge.

Write $Q^\sharp,Q_2^\sharp,Q_3^\sharp$ for the resulting smoothed polynomials, with the same coefficient bounds in the symbols $Z_p$ as for the corresponding raw polynomials. In particular $Q^\sharp$ is obtained from $Q$ with **only the zero-order rules**. All steps can use the slots in their written order independently of colour. They preserve invariance under a common colour rotation because only invariant contractions and equivariant maps occur. Thus after summing there is no linear term: a rotation-invariant linear form on a direct sum of colour vectors is zero (one may average all coefficient tensors over rotations). Constants disappear in covariances. By (10), after subtracting constant terms,
\[
 \|H\|_p\le\mathcal L n^{-8},\quad
 \|Q^\sharp\|_p\le\mathcal L n^{-4},\quad
 \|Q_j^\sharp\|_p\le\mathcal L n^{2j-2}n^{-4},\quad j=2,3 .    \tag{23}
\]
For $H$ use that $n^2 r_h$ is an average kernel. The same bounds hold for the Gaussian variables by their $\ell^2$ covariance bounds. The total error after keeping $H+gQ^\sharp$, in a representative of the centered insertion, has $L^2$ norm at most
\[
                  \mathcal L (g^2 n^{-2}+g^3+g^4 n^6).        \tag{24}
\]
Centering the representative costs at most twice the uncentered error. This treatment of the higher orders is why an estimate on the microscopic absolute error need not be paid against the small pair.

### 4.4 Comparison after elimination

**PROVED.** Write $s_n=n^{-8}+g n^{-4}$. Denote by $\operatorname{Cov}_0$ the free covariance, with the two arguments placed $2n$ apart in time whenever only the polynomial names are given. Then
\[
 \left|P_n-G_n-g^2\operatorname{Cov}_0(Q,Q)\right|
 \le\mathcal L\left[n^2 t^{-2/7}s_n^2+
               s_n(g^2 n^{-2}+g^3+g^4 n^6)\right].            \tag{25}
\]
Indeed (24) is smaller than $s_n$ up to a constant for $n\le t^{1/7}$, since dividing by $g n^{-4}$ gives the powers $g n^2,g^2 n^4,g^3 n^{10}$ up to logs. Use the disjoint identities and Cauchy–Schwarz. Apply (12) to $H+gQ^\sharp$ at each end using (23) to count the normalized coefficients, dropping constant terms first. The mixed Gaussian term is zero by odd total degree. In the free law all the zero-order replacements hold exactly against exterior polynomial tests. In fact
$\Pi(f-r_f)=dv_f$, so Gaussian integration by parts gives precisely the derivative rule, and $dv_f$ has no overlap with exterior faces. This proves $\operatorname{Cov}_0(Q^\sharp,Q^\sharp)=\operatorname{Cov}_0(Q,Q)$ and $\operatorname{Cov}_0(H,H)=G_n$ by the same three vanishing internal contractions as in (22). This establishes (25).

## 5. Which part of the first interaction propagates?

### 5.1 Free long-distance kernel

**PROVED.** For $s\to+\infty$ the covariance of elementary equal-orientation spatial curls at displacement $s\hat0+O(1)$ is $\kappa s^{-4}+O(s^{-5})$, $\kappa=1/\pi^2$, per colour. Different spatial orientations have zero leading coefficient. Every face pair at distance $s$ is $O(s^{-4})$. For equal stencils at the time axis one can take $j$ further time differences, differentiating the leading term and gaining $j$ powers also in the error. To see the leading coefficient, compare the scalar inverse multiplier near zero with $e^{-|p|^2}/|p|^2$ on $\mathbb R^4$. With a smooth cutoff equal to one near zero the difference has dyadic order zero, by Taylor expansion of the lattice symbol. The proof of §3.2 bounds its $k$-difference kernel by $C_k(1+|x|)^{-4-k}$; the remaining smooth tails decay to arbitrary order. The Euclidean comparison kernel by integrating the Gaussian from heat time one to infinity is
$(1-e^{-|x|^2/4})/(4\pi^2 |x|^2)$.
The two spatial differences in the equal-curl covariance give $-(\partial_i^2+\partial_j^2)$ to leading order and the mixed derivatives vanish on the axis. Taylor's formula gives the stated errors and the same argument works for fixed offsets.

The three clovers at a common spatial point have diagonal free cross-time covariance by coordinate reflections. In a determinant each colour occurs just once. Contracting across time therefore gives
\[
 G_n=A_* n^{-16}(1+O(n^{-1})),\qquad
 A_*=6(4\cdot5\cdot6\cdot7)\kappa^3\,2^{-16}>0 .            \tag{26}
\]
The four extra differences are the two second differences on the first pair. In particular this calibration has exactly the free exponent of the question.

### 5.2 Reduction of the Gaussian covariance to a local coefficient

**PROVED.** For a polynomial $Q$ of degree two plus four set
\[
       \mathcal B_Q(Y)=[\,\mathbb E_0 Q(X+Y)\,]_{\deg Y=2}
\]
on arbitrary deterministic face arrays $Y$. This is precisely the coefficient of its Wick quadratic: for the quartic choose one internal pair and leave the other two slots for $Y$, and keep the quadratic unchanged. In the connected covariance across the two balls there must be either two or four crossing pairs. The two-pair contribution is obtained by contracting $\mathcal B_Q$ across the gap both ways, and the four-pair contribution is $O(\mathcal L^2 n^{-16})$ by the coefficient bound and the kernel decay. These assertions also follow by expanding the Gaussian exponential generating function.

We now show that $\mathcal B_Q$ converges in absolute coefficient sum to an absolutely summable quadratic form $\mathcal B_\infty$ based at the source. Its value on constant $Y$ will determine the leading coefficient. In this argument the coefficient bound for $Q$ is $C(1+\log n)$, directly from (16)–(21).

Here are the tail details. Pairing one slot of a tree link $a_e(X)$ with a local clover costs $C$ uniformly in $e$ by summing $(1+|z|)^{-4}$ on each of its at most three line segments. With $Z_b$ it still costs $C$ by its bounded coefficient sum. With $Z_h$ it costs $C n^{-2}$. A raw $X$ paired with a local clover costs $C(1+|z|)^{-4}$ at location $z$. With $Z_b$ or $Z_h$ the corresponding bounds in the working ball are $C n^{-4}\log n$ or $C n^{-6}\log n$, by (16) and summing the fourth inverse power. Each *unpaired* tree slot costs $C(1+|z|)$ in coefficient sum.

In $R_f$ the mean of an internal pair vanishes, since it contracts two colour slots of a cross product. In (19) or (20) pairing the two other linear factors together vanishes by $\epsilon$. Thus in the quartic terms only a pairing from $R_f$ to a linear factor matters. For $R_h$ against $B$ or $C$ the $q_h^\circ$ term is local. The $r_h q$ term after pairing costs $O(n^{-1})$. With $s=1+|z|$, the $dv_h\,q$ and $Xq'v_h$ contributions on shells of unit width have absolute coefficient sums bounded by
\[
                 C s^3(s^{-6}s + s^{-5}(1+s\,s^{-4}))
                          \le C' s^{-2}.                      \tag{27}
\]
For each fixed site $v_h$ tends to $d^*D h$ and $r_h$ vanishes, so these bounds give absolute convergence, including the derivative terms of (19).

For $R_b$ or $R_c$ against a local clover or $Z_b$, use instead $s^{-4}$ and $s^{-3}$ in place of $s^{-6}$ and $s^{-5}$ in (27). In the $X$ contraction $s^{-4}$ can also be replaced by $C n^{-4}\log n$ for $Z_b$. Including $r_f q$ gives at most $C n(1+\log n)$ after summing. The unpaired $Z_h$ gives $C n^{-2}$. When pairing with $Z_h$ itself use the same smoothed estimates with that extra $n^{-2}$ in the contraction. Thus (20) vanishes in the quadratic coefficient norm, and so does (21) by its norm already proved. This proves the claimed convergence, with only (19) remaining.

It follows that in computing $s^8\operatorname{Cov}_0(Q,Q)$ at $s=2n$ we may replace the kernels in the quadratic contractions by their leading tensors on the time axis. Indeed for any fixed finite set of offsets this follows from §5.1, and the rest is uniformly small by the absolute tail and the lower bound on separation between balls. Each tensor is independent of the fixed offsets, so the resulting quadratic form is precisely $\mathcal B_\infty$ on **constant** arrays. This use of constant fields is a calculation of a coefficient, with no constant-flux assumption about the law.

### 5.3 Cancelling the frame exactly

**PROVED.** Let $Y$ now be constant and let $P$ denote a link potential with $dP=Y$ (temporarily not a correlation). For $u=b$ or $c$, use the infinite arrays
\[
       v=(d^*D h)e_a,\qquad w=(d^*D u)e_d .
\]
They are divergence-free, and $d^*dv=d^*(h e_a)$, $d^*dw=d^*(u e_d)$. Define
\[
 \begin{split}
 \mathscr S(P,v,w)={}&(dP,q'(v)w)+(dv,q'(P)w)+(dw,q'(P)v),\\
 W_{hu}^{ad}(Y)={}&[(q_h^\circ)'(P)w]^a+
                [(q_u^\circ)'(P)v]^d-\mathscr S(P,v,w).
 \end{split}                                                   \tag{28}
\]
The first line is the trilinear polarization, coefficient of three different parameters, of the cubic action $(dA,q(A))$. Then
\[
 \mathcal B_\infty(Y)=
 \epsilon_{abc}\left\{W_{hb}^{ab}(Y)Y_{23}^c+
                              W_{hc}^{ac}(Y)Y_{13}^b\right\}. \tag{29}
\]

To verify, first take $P=a(Y)$ and in place of $w$ use $w'=a(dw)$. The contraction of a free raw face with the linear $u$ slot is $dw$, since $\Pi(u e_d)=dw$. The contraction of a tree link is therefore $w'$. In the three terms of $R_h$ left after dropping $r_h$ the cross term with this contraction and $Y$ gives $(q_h^\circ)'(P)w'$ in the required component, minus the three pairings of $\mathscr S(P,v,w')$ since $dw'=dw$. The two explicit derivatives in (19) give the remaining root terms of (28). This proves (29) with these choices.

For clarity, the replacement of $w'$ by $w$ is a Ward identity which we derive. For scalar-site colour array $\phi$ the vertex change $U_{xy}\mapsto e^{-g\lambda\phi_x}U_{xy}e^{g\lambda\phi_y}$ has infinitesimal effect in the scaled imaginary coordinate
\[
          d\phi+g M_\phi(A)+O(g^2),\qquad
          M_\phi(A)_{xy}=-\phi_x\times A_{xy}+A_{xy}\times\phi_y .
\]
Writing $\ell_f(A)=(f,dA)$, covariance of a rooted loop and invariance of the action give
\[
 \begin{split}
 (q_f^\circ)'(P)d\phi+\ell_f(M_\phi(P))
                  &=[\ell_f(P),\phi_0],\\
 \mathscr S(P,v,d\phi)+(dP,d M_\phi(v))+(dv,d M_\phi(P))&=0 ,
 \end{split}                                                    \tag{30}
\]
where $[a,b]=2a\times b$. These follow by taking the first scaled-order coefficient of the vertex change and polarizing the quadratic term in the action variation. They hold face by face for the action before summation. Since $w'-w$ is a gradient, $d^*dP=0$ and $\ell_h(P)=0$, substitution and summation by parts in (30) cancel the entire change in (28). In particular a rotation of the high leg is not a separately priced error.

One may also replace $P$ by any other linearly growing potential with the same curl. The difference is $d\phi$ by path integration, with $\phi=O((1+|z|)^2)$ since square circulations vanish. The two leftover rotation terms are $[\ell_h(w),\phi_0]^a+[\ell_u(v),\phi_0]^d=0$ by symmetry of $\Pi$ and skew symmetry of a rotation. All sums and integrations by parts here converge: $v,w$ decay as inverse fifth and third powers, their curls gain one power, and $w'-w$ is a gradient of a bounded path sum of $w$ along at most four straight lines. For that change the boundary with $dP$ costs at most $C s^3 s^{-5}$ and the one with $dv$ at most $C s^3 s^{-6}s$ on a box of radius $s$. For the change of $P$ the boundary terms are bounded by $C s^3(s^{-6}s^2s^{-3}+s^{-4}s^2s^{-5})$. This justifies using (30) without a gauge choice in the measure.

The formula in ordinary, tree-independent arrays now respects spatial axis reflections. Under a coordinate sign change the clover has the product of the signs of its two axes, and the time stencil is even. The cubic action is invariant, since changing the base or reversing a face leaves its real part unchanged, and the link potential transforms by oriented pullback. The scalar inverse and curl pairing are equivariant (reflection changes link and face base points with their orientation). Consequently the only possible component of $Y$ in $W_{12,13}$ is $Y_{23}$. More generally for distinct spatial $i,j,k$ the high $ij$ with low $ik$ can respond only to $Y_{jk}$. The time-axis reflection is included. It remains to see whether that coefficient vanishes.

### 5.4 A nonzero coefficient from the action alone

**PROVED.** For high $ij$, low $ik$ as above,
\[
 \begin{split}
 W_{ij,ik}^{ad}(Y)&=-K(e_a\times e_d)\cdot Y_{jk},\\
 K&=\int_{[-\pi,\pi]^4}
   s_0^2 c_i^2 c_j^2 c_k^2
   \left(\frac{4s_i^2}{L^2}+\frac{8s_j^2s_k^2}{L^3}\right)
                                     \frac{d^4p}{(2\pi)^4}>0,\\
 s_\mu&=2\sin(p_\mu/2),\qquad c_\mu=\cos(p_\mu/2),\qquad
 L=\sum_{\mu=0}^3 s_\mu^2 .
 \end{split}                                                    \tag{31}
\]
The value of $K$ is unchanged under spatial permutations. This calculation is at the lattice cutoff. No expansion of a continuum effective action or presumed sign of its beta function enters.

Take $Y_{jk}=H_0$ only, and choose $P_k(x)=x_j H_0$, all other components zero. **Every edge of the two source words has zero background**: the $ij$ words have no $k$ link and the $ik$ words lie at $x_j=0$. The time connectors have no background. Thus both explicit loop terms in (28) vanish. This is important for identifying a contribution of the field interaction.

Here is a direct computation of $\mathscr S(P,v,w)$. Write $v=V e_a,\ w=W e_d$ with real link arrays $V,W$ supported in directions $i,j$ and $i,k$, respectively. In the next calculation $T_\mu$ denotes the ordinary positive lattice shift, and $\mathcal T_\mu$ its colour-transported version in the background links $\exp(gP_\mu(x))$. Work with formal Taylor coefficients in **finite words** at a site. The resulting sums of coefficients converge by the decay in §5.3. Parameterize the test links by
\[
                         e^{g Z_\mu(x)} e^{gP_\mu(x)}
\]
and retain the order-$g$ term of the part quadratic in $Z$, at its mixed coefficient $Z=\lambda v+\eta w$. This gives exactly $\mathscr S(P,v,w)$: the scaled link coordinate is $P+Z+g Z\times P+\cdots$. The extra mixed terms from the quadratic action are $(dv,d(w\times P))+(dw,d(v\times P))$. Summing by parts replaces $dv,dw$ by $h e_a,u e_d$ in these pairings, and $P$ vanishes on their edges. The same decay as in §5.3 justifies this calculation.

For one ordered face $\mu\nu$, move the background factors to the right. The four inserted increments are
\[
 Z_\mu,\quad \mathcal T_\mu Z_\nu,\quad
 -\operatorname{Ad}_{U_p^P}\mathcal T_\nu Z_\mu,\quad
 -\operatorname{Ad}_{U_p^P} Z_\nu .
\]
Here $U_p^P$ is the background face. Set $p'=Z_\mu,\ q'=T_\mu Z_\nu,\ r'=T_\nu Z_\mu,\ s'=Z_\nu$, suppressing the site. Put $\nabla_\mu=\mathcal T_\mu-1$. The sum of increments to first order is
$\nabla_\mu Z_\nu-\nabla_\nu Z_\mu-g[Y_{\mu\nu},r'+s']$.
The quadratic coefficient of the plaquette action is half the squared length of this sum times the background real part, plus at first order $gY_{\mu\nu}$ dotted with the pairwise cross sum of $p',q',-r',-s'$. This follows by multiplying the four exponentials and taking the real part against $U_p^P$. The background real part has no linear term. Relative to $\tfrac12|\nabla_\mu Z_\nu-\nabla_\nu Z_\mu|^2$ the correction is thus $g Y_{\mu\nu}$ dotted with
\[
 p'\times q'-(p'+q')\times(r'+s')+r'\times s'
            +2(p'+q'-r'-s')\times(r'+s').                     \tag{32}
\]

For extracting the mixed coefficient we can add $\frac12\|\sum_\mu\nabla_\mu^* Z_\mu\|^2$. Its first-order mixed term is zero because both free divergences vanish. In the covariant curl square plus this square the diagonal part is $\frac12\sum_{\mu,\nu}\|\nabla_\mu Z_\nu\|^2$ since $\mathcal T_\mu$ is unitary. The remaining term for $\mu<\nu$ is
$(Z_\mu,[\nabla_\mu,\nabla_\nu^*]Z_\nu)$ by expanding the two cross terms. The commutator to first order in $g$ is $-g[Y_{\mu\nu},T_\mu T_\nu^{-1}(\,\cdot\,)]$: the two paths enclose the square in the negative orientation. After shifting the sum this adds $2r'\times q'$ inside (32). By bilinearity and antisymmetry the new vector there is
\[
              p'\times r'+q'\times s'+
                            (p'+r')\times(q'+s').              \tag{33}
\]
These manipulations can equally be made on the first-order coefficients alone; shifting the absolutely summable mixed terms introduces no boundary.

Only the $jk$ face has background curvature. In (33) the first two products have no mixed term, giving the contribution, after extracting $(e_a\times e_d)\cdot H_0$,
\[
           \sum_x ((1+T_k)V_j)(x)\,((1+T_j)W_k)(x).             \tag{34}
\]
The diagonal part has only the common component $i$ and direction $k$ varying with background. Expanding $\mathcal T_k=T_k+g[x_jH_0,T_k(\,\cdot\,)]+\cdots$ gives the other contribution
\[
       2\sum_x x_j (V_i T_k W_i-W_i T_k V_i)(x)
              =2\sum_x x_j V_i(x)((T_k-T_k^{-1})W_i)(x).      \tag{35}
\]
In (34)–(35) one may order the $jk$ square as written since reversal changes both orientations.

For the Fourier calculation use link midpoints in the transform with negative exponential. The forward curl at face centres has symbol $\mathrm i s_\mu$ on the $\nu$ component minus $\mathrm i s_\nu$ on the $\mu$ component. Averaging to the four corners gives $c_\mu c_\nu$. Hence
\[
 (\widehat V_i,\widehat V_j)=
    (\mathrm i s_j,-\mathrm i s_i)c_i c_j s_0^2/L,\quad
 (\widehat W_i,\widehat W_k)=
    (\mathrm i s_k,-\mathrm i s_i)c_i c_k/L .                 \tag{36}
\]
In (34) both sums are centered at the same $jk$ face centre so their extra multipliers are $2c_k,2c_j$. This gives the first integrand in (31). In (35), $x_j$ on an $i$ link is its midpoint coordinate as well. Pair $\overline{\widehat V_i}$ with $\mathrm i\partial_{p_j}(2\mathrm i\sin p_k\,\widehat W_i)$, multiplying by the outer two. The derivative hits only $1/L$ with derivative $-2\sin p_j/L^2$. This gives the second integrand, with the **same** sign. These Fourier operations hold in $L^2$: the differentiated shift difference has derivative $O(1/|p|)$ at zero, and the midpoint boundary phases match. They also follow by cutting out a ball of radius $\varepsilon$ there, whose derivative-of-cutoff contribution has $L^2$ norm $O(\varepsilon)$. Both displayed terms are integrable, nonnegative and strictly positive on open sets. The minus sign in $W$ is the one in (28). This proves (31).

### 5.5 The coefficient in the pair

**PROVED.** For the second pairing of (29), reverse $12$ to $21$ to put the common axis first. Thus $W_{12,13}^{ab}=-K\epsilon_{abd}Y_{23}^d$ and $W_{12,23}^{ac}=+K\epsilon_{acd}Y_{13}^d$. Summing the alternating symbols in (29) yields
\[
             \mathcal B_\infty(Y)=-2K(|Y_{23}|^2+|Y_{13}|^2).
                                                               \tag{37}
\]
In the Gaussian pair there are six independent component labels at leading order and two cross pairings of each square. By §5.2,
\[
     \operatorname{Cov}_0(Q,Q)=D_* n^{-8}+o(n^{-8}),\qquad
                      D_*=48K^2\kappa^2\,2^{-8}>0 .           \tag{38}
\]
The first nonzero interaction in this comparison is a genuine Wilson cubic action contribution at each endpoint. In the gauge used to compute it the two root-word variations vanish separately. Changing the common colour frame did not produce the effect.

## 6. Exit and accumulation

**PROVED.** In (25) divide the error by $g^2 n^{-8}$. The first term costs at most
$\mathcal L(t^{5/7} n^{-6}+t^{-2/7}n^2)$ by the square inequality. The second costs at most
\[
     \mathcal L(n^{-2}+g n^2+g+g^2 n^4+g^2 n^6+g^3 n^{10}).
\]
All vanish in the interval of (14). Equations (26), (38) therefore prove (14). For every $n\to\infty$ with $n\le t^\beta$, $\beta<1/7$, the error in (25) is also $o(s_n^2)$ by direct division. Consequently
\[
 P_n=A_*n^{-16}+D_*t^{-1}n^{-8}+o(n^{-16}+t^{-1}n^{-8})        \tag{39}
\]
throughout that range. For fixed $n$ the limit is $G_n$ by (9) and the expansion of fixed words in the tree. These comparisons and everything below are uniform over the choices of periodic limits. A bounded fixed enlargement of an interval of powers with strict endpoint inequalities is harmless.

Put
\[
      q_n=P_{2n}/P_n,\qquad q_n^0=G_{2n}/G_n,\qquad
                x_n=(D_*/A_*)n^8/t .
\]
Then for $5/42<\alpha\le\beta<1/7$ uniformly on $[t^\alpha,t^\beta]$,
\[
 \boxed{\displaystyle
     \frac{q_n}{q_n^0}-1=(255+o(1))\frac{x_n}{1+x_n}.}          \tag{40}
\]
Indeed the fractional increases at the two ends are $(1+o(1))x_n$ and $(256+o(1))x_n$ by (14). The same formula holds with $2^{-16}$ in place of $q_n^0$, since $n^{-1}=o(x_n/(1+x_n))$ here. In particular on any subinterval ending at a fixed multiple of $t^{1/8}$ the change of $q_n/q_n^0$ from $n$ to $2n$ is
\[
              (255^2+o(1))\frac{x_n}{(1+x_n)(1+256x_n)}>0 .
\]
After crossover the excess stays positive, with $q_n\to2^{-8}$ when $n/t^{1/8}\to\infty$ in the proved range. A sign of the *second* difference arbitrarily far into this plateau is not asserted.

The effect adds without a loss proportional to the number of estimates. For $N=2^j n$ in the range of (40),
\[
  \sum_{\ell=0}^{j-1}\log\frac{q_{2^\ell n}}{q^0_{2^\ell n}}
      =\log\frac{P_N/G_N}{P_n/G_n}
      =\log\frac{1+x_N}{1+x_n}+o(1).
\]
For $\alpha<1/8<\beta$ take $n=\lceil t^\alpha\rceil$ and the last doubling $N\le t^\beta$. The sum is $(8\beta-1)\log t+O(1)$. Every summand is positive at sufficiently large $t$.

Choose a sufficiently large fixed integer $n_0$ so that $G_n>0$ and $q_n^0$ lies in a closed interior subinterval of $(2^{-17},2^{-15})$ for all $n\ge n_0$, possible by (26). For large $t$ the first integer $n\ge n_0$ at which $q_n$ leaves that interval exists, is an **upper exit**, and satisfies
\[
         \boxed{\displaystyle n_{\rm exit}
                \sim \left(\frac{A_*}{254 D_*}\right)^{1/8} t^{1/8}.} \tag{41}
\]
In fact any bounded list stays inside by the fixed-delay limit. On any sequence of diverging delays below a fixed multiple of $t^{1/8}$, (39) gives $q_n/2^{-16}=(1+256x_n)/(1+x_n)+o(1)$. This increasing function starts at one and reaches two at $x=1/254$. For each fixed fractional margin on either side of the value in (41), the lower side and all earlier delays stay strictly inside for large $t$ by the sequence argument, and the rounded upper side is strictly above. The lower threshold cannot be crossed first. Positivity of all denominators in this argument follows from the same estimates. No monotonicity assumption on $t$ or on the finite-lattice ratio between successive integers was used.

## 7. Separating the two signals on the actual law

The exit is real but has a short-distance origin. We can test this explanation without the free experiment in the measured quantity. Write
\[
      L_B=|B_{13}|^2+|B_{23}|^2,\quad
      O_{\rm sub}=O+2gK L_B,\qquad C_*=12\kappa^2 2^{-8}.
\]
Every covariance uses the actual mean subtraction. $K$ in this diagnostic is the single number (31), independent of the delay and the state. It was not used to define the exiting signal.

**PROVED.** For any fixed $3/28<\alpha\le\beta<1/7$, on $t^\alpha\le n\le t^\beta$,
\[
 \begin{split}
 \operatorname{Cov}(L_B,L_B)&=(C_*+o(1))n^{-8},\\
 \operatorname{Cov}(O,L_B)&=(-2K C_*+o(1))g n^{-8},\\
 \operatorname{Cov}(O_{\rm sub},O_{\rm sub})&=(1+o(1))G_n ,
 \end{split}                                                   \tag{42}
\]
with the same separation convention. In particular after crossover the normalized delayed overlap of $O$ and $L_B$ tends to $-1$, and after subtracting that component the *faster* power can still be resolved, even where it is a vanishing fraction of the total. This last statement requires more than cancellation of the leading numerical coefficients of three asymptotics.

**Proof.** Take $J$ to be the sum of squares of the two raw component averages $(r_R*X)_{13},(r_R*X)_{23}$ at the root. In what follows $[F]$ means centering under the actual law. The smoothing rule of §4 gives, in a representative and in each fixed $L^p$,
\[
 [L_B]\equiv[\,|Z_b|^2+|Z_c|^2\,]+
         O_{L^p}(\mathcal L(g n^{-2}+g^2+g^3 n^6)).             \tag{43}
\]
Indeed first expand the fixed loops in raw fields. At zero order the two-factor contraction is a constant and the remaining two slots are smoothed. Keep terms through order two. At orders one and two the coefficient sums cost $\mathcal L n^{2j}$ and the degree is at most $2+j$. There is no invariant linear term and each pair of smoothed factors costs $\mathcal L n^{-4}$ in norm. The raw third-order remainder costs $\mathcal L g^3 n^6$. This proves (43). Replacing the leading term by $[J]$ costs $\mathcal L n^{-5}$ by the kernel derivative bound and (10). For (43) the two clover tests have exactly the same finite stencils as in (1).

Here is the corresponding stronger form of (37) for smoothed variables:
\[
                         \|[Q^\sharp+2KJ]\|_p
                                    \le\mathcal L n^{-5}.      \tag{44}
\]
To prove it, write $\bar X_p=(r_R*X)_p$ for every point slot. In the zero-order elimination of a monomial of degree four, a contraction between two raw slots differs from the corresponding entry of $\Pi$ by $O(n^{-4})$: the difference is $\Pi r_R$ on a point, bounded by the Fourier $L^1$ norm of $\widehat r_R$, which is $O(n^{-4})$ by the arbitrary difference bounds of §3.2 (sum by parts to bound the transform by $C_k(1+n|p|)^{-k}$). A contraction with a previously smoothed slot is itself $O(n^{-4})$ by the same estimate. For each choice of an internal pair there is exactly one leading contraction, when its first member is eliminated and its partner is still raw. Any second contraction gives a constant. Together with the two raw slots in degree two, this proves
\[
         [Q^\sharp]=[\mathcal B_Q(\bar X)]
                         +O_{L^p}(\mathcal L n^{-8})
\]
by (10), including the surviving quartics.

In (27) the tail of the infinite coefficients from radius $s$ onward is $O(1/s)$. In the region inside $R-O(1)$ the finite kernels acting on the fixed root stencils agree exactly with the infinite ones in (19). All tree slots generated at radius $s$ lie within $Cs$ of the root. The discarded $r_h$ term and (20)–(21) cost at most $\mathcal L/n$ in coefficient norm. For each slot at offset $z$ in the remaining finite region,
\[
      \|\bar X_p(z)-\bar X_p(0)\|_p
        \le\mathcal L n^{-2}\min(1,|z|/n)
\]
where the slots have the same orientation and colour. This follows by differencing the smoothing kernel, telescoping and (10). Thus replacing both slots by their values at zero costs at most $\mathcal L n^{-4}\sum_{s\le C n}s^{-2}(s/n)$ plus the tail cost $\mathcal L n^{-5}$. Apply (37) to the constant array of root averages. This proves (44).

By (23)–(24), (43) and (44) we have
\[
        [O_{\rm sub}]\equiv [H]+
          O_{L^p}(\mathcal L(g n^{-5}+g^2 n^{-2}+g^3+g^4 n^6)). \tag{45}
\]
Each error is $o(n^{-8})$ on the asserted range. In particular the last quotient is bounded by $\mathcal L g^4 n^{14}$, which explains why the strict endpoint matters. Use (12) for $H$ and its free elimination as in (25) to get the last line of (42). For $L_B$ the errors in (43) are $o(n^{-4})$; apply (12) and undo the zero-order steps in the Gaussian cross covariance. This gives the first line by §5.1 and the two pairings of each of six squares.

For the cross term, the Gaussian pair of $H$ and the squared smoothed clovers is zero by parity. The actual pair therefore costs at most $\mathcal L n^{-12} n^2 t^{-2/7}$, which divided by $g n^{-8}$ is at most $\mathcal L t^{3/14} n^{-2}$. This tends to zero for $\alpha>3/28$. The error of (45) times $\mathcal L n^{-4}$ and the error of (43) times $\mathcal L n^{-8}$ are also $o(g n^{-8})$ by direct division. Subtracting $2gK$ times the first line gives the middle line of (42). This proves all three assertions. By time reflection these cross covariances are inner products at equal displacement from a plane. The overlap statement follows from $D_*=4K^2 C_*$ and (39).

## 8. Extending past $t^{1/7}$

**PROVED.** The bounds above can be pushed further. Equations (39), (41) hold on the enlarged range $n\to\infty,\ n\le t^\beta$ for any $\beta<1/6$ (with (41) referring to the first exit as before). Equations (14) and (40), including the comparison with $2^{-16}$, hold for
\[
                   1/9<\alpha\le\beta<1/6.                    \tag{46}
\]
Equation (42) holds for $1/12<\alpha\le\beta<1/6$. In particular the sum of the excess log ratios can grow as $(8\beta-1)\log t+O(1)$ for any $1/8<\beta<1/6$. This section proves the extension. It does not use a thermodynamic limit different from the one already fixed.

### 8.1 A better frame in a finite cube

The apparent cost $gB^{3/2}$ comes from traversing $B$ links of size $g\sqrt B$ in the tree. We construct a correction for the estimates only. All the identities in §4 will continue to use the tree.

**PROVED.** In a vertex cube of side $d_0=\lfloor t^{1/6}\rfloor$ with root near its centre, there are rotations $R_z$ of the tree frame, represented by unit quaternions, with
\[
 \|1-R_z\|_p\le\mathcal L g d_0,\qquad
 \|1-R_x V_{xy} R_y^{-1}\|_p\le\mathcal L g.                  \tag{47}
\]
For the unit directions of (5) defined in the corrected frame the product Haar divergence is at most $\mathcal L g$ in $L^p$. The estimates are for any fixed finite $p$, including boundary vertices for (47).

Use the ordinary real edge array $A=g^{-1}\operatorname{Im}V$ in the cube. Decompose it by the finite graph orthogonal projection
\[
                    A=d\psi+J_0,\qquad d^*J_0=0 ,
                    \qquad\psi(\mathrm{root})=0.
\]
Here the adjoint uses only edges in the cube. We need the following elementary kernel facts. The map from $A$ to the zero-mean potential has absolute row sums $\le C d_0$. The divergence-free remainder is a linear combination of $dA$ on faces with kernel bounded by $C(1+\operatorname{dist}(x,p))^{-3}$ from link $x$ to face $p$.

To see both facts, reflect the cube of vertices $0,\ldots,d_0-1$ across the half-integer end planes in every direction, producing a torus of periods $2d_0$. Use oriented pullback for cochains: the reflected normal crossing edges are zero, tangential edges even and the other normal edges odd under reflection with base shifted. Curl commutes with this extension; on a face straddling a mirror the two tangential edges cancel and the crossing edges vanish. The adjoint on vertices restricts to the graph adjoint. The total mean of each extended link component vanishes by its normal reflection. Thus on this torus $\psi=\Delta^{-1}d^* A$ up to a constant and $J_0=d^*\Delta^{-1}dA$ by the same Laplacian identity, the inverses omitting the zero mode. The vertex solution is even at the mirrors by uniqueness up to constants, and restriction gives the required projection. The kernel of one difference of the inverse is bounded by $C(1+|z|_{\rm tor})^{-3}$. Indeed take the same dyadic frequency cutoffs as in §3.2 down to radius comparable to $1/d_0$. Each band with symbol of order $-1$ gives at most
$C_k\rho^3(1+\rho |z|_{\rm tor})^{-k}$
by discrete summation by parts: one grid difference of the multiplier costs $C/(d_0\rho)$ relative to its sup bound, the number of grid points is $O((d_0\rho)^4)$, and the largest-coordinate phase difference has magnitude at least $c|z|_{\rm tor}/d_0$. The last bounded number of modes costs $O(d_0^{-3})$. Sum the bands. Folding to the original cube gives only a fixed number of images, none nearer than the ordinary distance up to fixed offsets, proving both kernel facts.

By (13), $\|A_e\|_p\le\mathcal L\sqrt{d_0}$, so $\|(dA)_p-X_p\|_p\le\mathcal L g d_0$ by multiplying four framed links. The resulting kernel error in $J_0$ is at most $\mathcal L g d_0^2$. To bound the action on $X$, decompose the kernel into spatial annuli of radii $b$ doubling from one to $C d_0$. For $b\le t^{1/8}$ its coefficients divided by $b$ are average tests at scale $b$. For larger $b$ partition the support into boxes of radius $l=\lfloor t^{1/8}\rfloor$, at most $C(b/l)^4$. In each small box change to a nearby root by (13), at cost at most $\mathcal L g d_0^{3/2}$ per face, ignoring the common rotation for the vector norm. Kernel coefficients are real and colour independent. Apply (10) locally (bounded scales use (2)). The annulus therefore costs at most
\[
              \mathcal L b\left(\min(b,l)^{-2}+g d_0^{3/2}\right).
\]
The sum is bounded by $\mathcal L$, since $d_0/l^2$ and $g d_0^{5/2}$ are bounded. We have proved $\|J_0(e)\|_p\le\mathcal L$. Since $A$ vanishes on tree links, summing $d\psi=-J_0$ on root paths gives $\|\psi_z\|_p\le\mathcal L d_0$. Take $R_z=\exp(g\psi_z)$. In $R_x V_{xy}R_y^{-1}$ the first-order term is $gJ_0$, and the remaining norm is at most $\mathcal L g^2 d_0^2$ in $L^p$, by Taylor with bounded derivatives on imaginary quaternions and (13). This proves (47).

For the divergence consider a raw invariant multiplication on just one link at speed $g$ in a unit colour. A path through this link varies by an infinitesimal left rotation $g\eta_z$ of its frame, $|\eta_z|\le1$, zero at the root. Differentiating $A$ thus gives a term on the varied edge bounded by one, the pure gradient $-d\eta$, and a pointwise error bounded by $C|1-V|$ (use the exact formula for differentiating a conjugated link with different endpoints). On the pure gradient the pinned potential projection returns $-\eta$ exactly. On the single edge its coefficients are bounded by the kernel estimate; on the error its $L^p$ norm costs $\mathcal L g d_0^{3/2}$ by the row sum and (13). Thus the derivative of $\psi_z$ in this variation is bounded by $\mathcal L$ in $L^p$ and that of $R_z$ by $\mathcal L g$, since the exponential on imaginary quaternions has bounded first derivative. The coefficients in (5) are just rotations of the chosen generator by endpoint frames. In a left or right invariant unit basis the divergence of each summand is the corresponding same-edge derivative of its coefficient, with the factor $g$ already included in the speed just used. The frames $G_z$ themselves cost at most $g$ in that variation. This proves the claimed divergence bound without treating the field-dependent rotation as fixed in the integration by parts.

### 8.2 Improved averaging

**PROVED.** For any $\gamma<1/6$, $4\le N\le t^\gamma$, (10) holds and the error in (11) may be replaced by
\[
                     \mathcal L N^2 t^{-2\gamma}.              \tag{48}
\]
Constants may depend on the strict exponent. Here $\gamma>0$ is understood.

Use the corrected frames only in the action and closure parts of the proof. Denote the corrected face by $X'$. For tests supported in the cube of §8.1 we have the following estimates.
* Replacing $(X,f)$ by $(X',f)$ costs $\mathcal L g d_0\|f\|_1$ in each fixed norm, by (47). Changing tree paths or roots within this region also costs $\mathcal L g d_0$ per scaled face up to a common rotation, by summing corrected links along paths of length $O(d_0)$.
* For $X'$ (4) has right hand side $\mathcal L g$. The corrected variation with coefficients $v$ gives $D'_v S=(X',dv)+O_{L^p}(\mathcal L g\|v\|_1)$ by the incident insertion calculation and (47). The divergence term from integration by parts costs the same. Use links a bounded distance inside the cube.
* Differentiate the test factors in the **original tree**. At a face within $C N$ the error from the incidence derivative is bounded in $L^p$ by $\mathcal L g(d_0+N)\|v\|_\infty$. In the tree frame the directions at the endpoints differ from $v$ by at most $\mathcal L g d_0\|v\|_\infty$ by (47). Then apply the original path and incident estimates. No derivative of the corrected frames in a test is needed.

Here are the localization details for (7). For a scale $B\le\lceil t^\gamma\rceil$ take a fixed number $k\ge4$ of long differences with $k(1/6-\gamma)>1/3$. The higher-power isometry argument in §3.4 works inductively: if $\|Y\|_p\le C_j\|(1-U)^jY\|_p$, apply the isometry inequality to $(1-U)^{j-1}Y$, using $2^{j-1}\|Y\|_p$ as its bound and absorbing the first term. For the resulting $f$, $v,w$ as in (8) have sup bound $C_k B^{-3}$ and $\ell^1$ bound $C_k B$. Their tails beyond a large multiple of $B$ are bounded by $C_k B^k |z|^{-3-k}$ by telescoping. Multiply both by a smooth cutoff equal to one inside $d_0/8$ of the root and zero beyond $d_0/4$. The identity $f=dv+d^*w$ now has an error of $\ell^1$ norm at most $C_k(B/d_0)^k$ by a single difference of the cutoff; the original $f$ is inside the inner region for large $t$. This costs at most $\mathcal L B^{-2}$ when paired with $X'$.

In the $p$th-moment calculation for $F=(X,f)$ these estimates give the linear cost $\mathcal L(g d_0+gB+B^{-2})$ multiplying $\|F\|_p^{p-1}$. The deterministic derivative is still at most $CB^{-4}$ since on the support of $f$ the full $dv$ is unchanged. The derivative error costs at most $\mathcal L g d_0 B^{-3}$ multiplying $\|F\|_p^{p-2}$. Since $g d_0\le C B^{-2}$ this gives $\|F\|_p\le\mathcal L B^{-2}$. It proves the improved (7), including restoring the tree paths from the reflection. The general-average argument of §3.4 uses compactly supported kernels and the same bounds with $N$ in place of $B$. Finally take $B=\lceil t^\gamma\rceil$ for the normalized recursion, with $\|v\|_\infty\le C/N$ as before. The linear cost is $\mathcal L N^2 B^{-2}$, and the derivative error against another normalized factor is at most $\mathcal L N^2 g d_0/N$. Frame changes cost at most $\mathcal L N^2 g d_0$ per normalized factor. This proves (48).

### 8.3 Orders and powers in the extended interval

**PROVED.** Take $\beta<\gamma<1/6$, choosing $\gamma$ close enough to $1/6$ for the strict lower endpoint under consideration. In §4 keep through order five instead of three. The Taylor and telescoping proof of §4.2 is unchanged for the finitely many orders through six; it used only fixed moment estimates and the explicit kernel sums. The number of eliminations on a branch is at most $3+4+5+6+7+8$, within the support budget. The positive-order coefficients still have sums at most $\mathcal L n^{2j-2}$ by exactly the same multiplication of costs. After centering the orders two through five therefore cost at most $\mathcal L g^2 n^{-2}$ together since $g n^2=o(1)$. The new raw remainder is $\mathcal L g^6 n^{10}$. In (25) this gives the bound
\[
          \mathcal L\left(n^2 t^{-2\gamma}s_n^2+
                         s_n(g^2 n^{-2}+g^6 n^{10})\right).    \tag{49}
\]
Dividing by $g^2 n^{-8}$ costs at most
\[
 \mathcal L\left(t^{1-2\gamma}n^{-6}+t^{-2\gamma}n^2+
                   n^{-2}+g n^2+g^4 n^{10}+g^5 n^{14}\right).
\]
These powers tend to zero in (46) by taking $2\gamma>1-6\alpha$. Direct division by $s_n^2$ proves (39) down to any diverging delay. The ratio proof follows since $n^{-1}=o(x_n/(1+x_n))$ in (46).

For (43) keep through order four so the error becomes $\mathcal L(g n^{-2}+g^5 n^{10})$. The raw coefficient of order $j$ there costs $\mathcal L n^{2j}$ and the same geometric comparison applies after centering. Equation (44) still holds by (48) and (10). In (45) the bound is now $\mathcal L(g n^{-5}+g^2 n^{-2}+g^6 n^{10})$. Dividing by $n^{-8}$ gives $\mathcal L (g n^3+g^2 n^6+g^6 n^{18})=o(1)$ for $\beta<1/6$. The mixed Gaussian comparison divided by $g n^{-8}$ costs $\mathcal L t^{1/2-2\gamma}n^{-2}=o(1)$ if $2\gamma>1/2-2\alpha$, possible for $\alpha>1/12$. The other mixed errors divided by $g n^{-8}$ cost at most
$\mathcal L(n^{-1}+g n^2+g^5n^{14}+n^{-2}+g^4 n^{10})$.
This proves the extended statements.

## 9. Return to the specific determinant of row 2754

**PROVED on the periodic-limit state of §2.** The particular determinant in the question behaves differently. Its doubling ratio **stays** in the free band up to $t^\beta$ for every fixed $\beta<1/6$, starting at a sufficiently large fixed delay, at large $t$. It has **no** order-$t^{-1}n^{-8}$ mixing coefficient of the type driving (41). This extends control of the free approximation on the state used here and also explains why I changed the reading. I do not identify the two infinite-volume state constructions.

### 9.1 Definition and free calibration derived directly

Use $u$ for time and $x,y,z$ for space. Let $P_{a,b}$ traverse $a,b,-a,-b$ from the site for signed coordinate unit steps. Put $A=P_{-y,+z},\,D_0=P_{-y,-z}$ and let $\mathcal B$ be the scaled imaginary part of the rectangle $-2y,+z,+2y,-z$. For $i=x,u$ set
\[
 H_i=\mathcal B+g^{-1}\operatorname{Im}
       \left(D_0-\tfrac12(P_{+y,+i}+P_{+y,-i})A\right),\qquad
 J_{\rm old}=\det(H_x,H_u,\mathcal B).
\]
This is the unnormalized determinant of 2754 §42.1 multiplied by $g^{-3}$: adding the last row and a cyclic permutation do not change the determinant. Its mean is zero by interchange of $x,u$. This section uses only the supplied definition.

Write $T_i$ for ordinary shifts here. For a curl $F$ the three linear tests are
\[
 \begin{split}
 bF&=-(T_y^{-1}+T_y^{-2})F_{yz},\\
 h_iF&=(T_y^{-1}T_z^{-1}-T_y^{-2})F_{yz}
                        -\tfrac12(1-T_i^{-1})F_{yi}.
 \end{split}                                                   \tag{50}
\]
Indeed the negatively oriented two-unit rectangle sums its two squares with a minus sign. $D_0$ contributes $T_y^{-1}T_z^{-1}F_{yz}$, $A$ contributes $-T_y^{-1}F_{yz}$, and the two $yi$ faces have opposite orientations based one layer apart. This proves (50). Each of the first two rows has one difference, with total coefficient zero on every orientation. Each is even under $x$ and $u$ reflections, also in the actual words.

Let $G_n^{\rm old}$ denote the free covariance. It is asymptotic to $A_{\rm old} n^{-16}$ for $A_{\rm old}>0$. To prove this use §5.1 with the extra differences of (50). Each cross-row entry scales as $n^{-4-l_i-l_j}$ with $l_x=l_u=1$, $l_b=0$, with the meaning that after rescaling it tends to the continuum cross entry at time separation 2. The continuum rows are
\[
       -2F_{yz},\quad
       (\partial_y-\partial_z)F_{yz}-\tfrac12\partial_i F_{yi}
                          \quad (i=x,u).
\]
These limits follow by the same Taylor estimate, including when the leading entry vanishes. The determinant covariance is six times the determinant of the single-colour cross matrix by expanding the two alternating sums and pairing the independent colours. All determinant terms have the same extracted power $16$.

For strict positivity of the limiting determinant, invert the continuum potential multiplier $(p_0^2+|p|^2)^{-1}$ in time. The kernel is $e^{-|p||s|}/(2|p|)$, as follows by solving the decaying one-dimensional Green equation with derivative jump $-1$. Each later-time row is evaluated with time derivative $-|p|$, spatial derivatives $\mathrm i p$; the earlier coefficients are conjugated with the time potential coefficient negated by reflection evenness. If a later row has coefficients $(a_u,a_s)$, annihilation of gradients gives $-|p|a_u+\mathrm i a_s p=0$. Hence the time-potential subtraction projects the spatial coefficients perpendicular to $p$. The limiting cross matrix is the Gram integral with positive measure $e^{-2|p|}\,d^3p/(2|p|(2\pi)^3)$ over the two transverse polarizations. There are no contact terms at time 2. For unit polarization $e\perp p$ let $f=\mathrm i(p_y e_z-p_z e_y)$, $f_{yx}=\mathrm i(p_y e_x-p_x e_y)$. In the order $b,x,u$ its column is
\[
 \left(-2f,\ \mathrm i(p_y-p_z)f-\tfrac12\mathrm i p_x f_{yx},\
              \mathrm i(p_y-p_z)f+\tfrac12|p|^2 e_y\right).
\]
At $(p,e)=(\hat y,\hat z),(-\hat y,\hat z),(\hat x,\hat y)$ these are $(-2\mathrm i,-1,-1),(2\mathrm i,-1,-1),(0,-1/2,1/2)$. They span, and the same nondegeneracy holds on neighbourhoods by projecting the chosen polarizations continuously. Thus the Gram matrix is positive definite and finite. This proves the calibration without assuming the draft's free limit.

### 9.2 What two single differences change

**PROVED.** In the notation of §4 use the ordered stencils $h=h_x,\ b'=h_u,\ c'=b$ in place of $h,b,c$. Let $H_{\rm old}$ be the corresponding product of three residuals with the determinant sign. Its $L^p$ size is at most $\mathcal L n^{-8}$ by (10), since the first two residuals now each have an extra $n^{-1}$. In the chosen frame (16) holds for these two with $l=1$ from their one difference. The root words are fixed in size. Each such row costs $\mathcal L n^{2j-1}$ at order $j\ge1$ in (17), including the tail sense: the radial sum in §4.2 is bounded by $C(1+n^j+\sum_{s\le Cn}s^{j-1})$. Higher-order coefficients after the three eliminations and subsequent smoothing cost at most $\mathcal L n^{2j-1}$. Indeed the first row already has that bound, the second is multiplied by a residual of coefficient sum $O(n^{-1})$, and the third by two such residuals. Derivatives of other slots satisfy the same budgets. Keep through order six with a raw error $\mathcal L g^7 n^{13}$. The count of steps $3+4+\cdots+9$ still fits the balls. At order $j$ the degrees are congruent to $3+j$ modulo two, since (17) gains $j$ slots at cost $j$ and an incidence contraction loses two, with the same parity for its derivative corrections. At order two at least three slots therefore remain after removing any constant and using colour invariance. By (10) the contributions at orders two and higher, including the raw error, cost in a centered representative at most
\[
                 \mathcal L(g^2 n^{-3}+g^3 n+g^7 n^{13}).     \tag{51}
\]
Here the orders three through six used at least two slots and a geometric sum in $g n^2$. After division by $n^{-8}$ these vanish for $\beta<1/6$. The delicate part is the first order.

### 9.3 The quadratic coefficient vanishes

**PROVED.** Use (19)–(21) in the new row order. The analogue of (44) is
\[
                        \|[Q_{\rm old}^\sharp]\|_p
                                      \le\mathcal L n^{-5}.    \tag{52}
\]
We detail the changed tail argument. For a tree link of direction $\mu$ at $z$, the contraction of $a_e(X)$ with any of the fixed linear rows is bounded by
\[
                         C(1+|z_\mu|)^{-3}.
\]
Each peeling segment used in §3.5 runs in a direction other than $\mu$ at the same $\mu$ coordinate up to a bounded offset. Summing the fourth inverse power along it gives this bound. On a unit shell of radius $s$ in maximum norm these weights sum to $O(s^2)$: on a face normal to $\mu$ the weight is $O(s^{-3})$, and on each other face sum in the free $\mu$ coordinate. This saves one power over the uniform bound in §5.2.

Consequently (27) still has shell cost $C s^{-2}$ for the first row, despite the loss of one power in each kernel. In detail the term with $dv_h$ costs $C s^{-5}s\,s^2$, and that with $v_h$ costs $C s^{-4}(s^2+s^3 s\,s^{-4})$. The $r_h q$ term is at most $C n^{-5} n\, n^3=C/n$ by summing the same weights through the ball. This controls contraction with either other fixed row. If the first residual is unpaired in (20), its $O(n^{-1})$ mass multiplies the same bounded contraction of the second differentiated row with the fixed last row. If a residual of a differentiated row is paired, the raw face contraction costs at most $C n^{-5}\log n$ and a tree link costs at most $C n^{-4}\log n$, by the sup bound and the strip length. Thus a differentiated $R$ of raw coefficient sum $O(\mathcal L n)$ or an ordinary $R$ of sum $O(\mathcal L n^2)$ against that residual costs at most $\mathcal L/n$ (one can simply apply the raw face bound before summing). These cases include the last-row term with two residuals. For (21), on a residual the path derivative now costs $O(1)$ per slot at order one, since the sum of $|v_e|\le C(1+|z|)^{-3}$ along each monotone coordinate segment is bounded; the incident derivative costs $C(1+|z|)|v|$ locally, also bounded. The first residual again supplies $n^{-1}$. On a fixed root loop the derivative cost is bounded. This proves the same coefficient-tail and first-moment estimates as used for (44). The raw norm $O(\mathcal L n)$ instead of $O(\mathcal L)$ makes the smoothing contraction error at most $\mathcal L n^{-7}$ instead of $\mathcal L n^{-8}$, which suffices.

It remains to evaluate the limiting quadratic form on constant $Y$. A pairing leaving the second row linear and unpaired vanishes since $h_uY=0$. The only other term is (28) for $h_x,h_u$ contracted with the last linear row. The derivation of (28)–(30) holds here: the two potentials now both decay as the inverse fourth power and their curls as the inverse fifth. The boundary errors there still vanish, bounded for the change of $w$ by $C s^3(s^{-4}+s^{-5}s)$ and for the change of $P$ by $C s^3 s^{-5}s^2s^{-4}$. The root stencils are the actual signed loop sums, so their derivatives in (28) obey (30). The response is even under either $x$ or $u$ reflection, allowing only the $Y_{yz}$ component. Interchanging $x$ and $u$ leaves this component unchanged and exchanges the two word sums. But (28) is symmetric under simultaneous interchange of the two stencils and their colour indices, and is antisymmetric in those colour indices for fixed stencils, since every term contains one scalar triple product with $Y$. Thus this remaining response equals its own negative. This symmetry argument is made after removing the tree dependence. It does not assume the individual path expansions have the symmetry.

The limiting constant form is therefore zero. The tail and translation argument of (44), using the $O(s^{-2})$ shell bound just proved, gives (52).

### 9.4 Consequence for the original ratio

**PROVED.** Equations (51)–(52) give
\[
       [J_{\rm old}]\equiv [H_{\rm old}]+o_{L^p}(n^{-8})
\]
as $n\to\infty$, $n\le t^\beta$, $\beta<1/6$, since the first-order ratio is bounded by $\mathcal L g n^3$. By (48), and Gaussian elimination with the vanishing equal-colour contractions, the actual pair is $G_n^{\rm old}+o(n^{-16})$. At fixed delays (9) applies. The same sequence argument as for (41) gives the claimed band retention. In particular at the very delays where (1) has already exited, this other neutral signal can still have the free doubling ratio up to a vanishing error. The first order calculation accounts for the absence of the same quadratic contribution. It does not give a sign of the smaller remainder in the old observable.

## 10. What the early exit sees

### 10.1 Positive energy probabilities

**PROVED.** Give time one the physical length $1/n$. For (1) define the energy $E=-n\log|\lambda|$ in the probability obtained from §3 by weighting with $|\lambda|^{2(n-1)}/P_n$. This uses the positive two-step transfer, so a possible negative one-step eigenvalue causes no ambiguity. Zero eigenvalues carry no weight. If $n\to\infty,\ n\le t^\beta,\ \beta<1/6$, and $x_n\to x\in[0,\infty]$, these probabilities converge to
\[
 \frac{1}{1+x}\,\Gamma(16,2)
       +\frac{x}{1+x}\,\Gamma(8,2),                            \tag{53}
\]
with the endpoint conventions and **rate** two. In particular the slower component carries exactly $1/255$ of the limiting weight at the first exit. Yet both components put weight in every interval $(0,\varepsilon)$.

Indeed for every integer $j\ge0$ the $j$th moment of $e^{-2E}$ is $P_{(1+j)n}/P_n$. By (39) this converges to $((1+j)^{-16}+x(1+j)^{-8})/(1+x)$, interpreted by continuity. The density $2^k E^{k-1}e^{-2E}/(k-1)!$ gives the corresponding moments $(1+j)^{-k}$ by integration by parts. Polynomial approximation on $[0,1]$ proves convergence there, and the limiting law has no mass at zero in the variable $e^{-2E}$, giving tightness and convergence in $E$. Equation (41) gives the stated weight. The same argument applied to the original determinant in §9 gives $\Gamma(16,2)$ alone in this range, as it does for the subtracted reading in the range of (42).

### 10.2 Separated products, beyond the two-point function

**PROVED.** There is a useful interpretation of these particular scales without invoking any reconstruction. For each fixed finite set of distinct macroscopic points $z_j\in\mathbb R^4$, take lattice sites $\lfloor n z_j\rfloor$. Suppose $n\to\infty$, $n\le t^\beta$ with fixed $\beta<1/6$, and $g n^4\to r<\infty$. Then the expectations of the products with **one** centered insertion $n^8[O]$ at each site tend to the separated Wick correlations of the following continuum free-colour polynomial:
\[
   (-\partial_0^2 F_{12})\cdot(F_{13}\times F_{23})
              -2Kr\, :\!(|F_{13}|^2+|F_{23}|^2)\!: .         \tag{54}
\]
Here $F$ is the curl of three independent four-component Gaussian potentials with kernel $(4\pi^2 |x|^2)^{-1}$. The formula means a finite sum of products of derivatives of that kernel at **nonzero** displacements. The colons omit pairings inside the same insertion; internal pairings in the cubic already vanish. If $g n^4\to\infty$, use $n^4/g$ instead of $n^8$ and only the square part with coefficient $-2K$ remains. Corresponding joint statements hold with $n^4[L_B]$ at other distinct positions, giving the Wick square with coefficient one. No assertion at coincident points is made.

To see this, take the cutoff fraction in §4 smaller if needed so that all replacement balls are disjoint, keeping it fixed as $n$ grows. The estimates depend on that fraction only by constants. Equations (43)–(45) with §8.3 apply in every fixed $L^p$, and their errors vanish after the stated normalizations. For example the centered representative of $O$ equals $[H]-2gK[|Z_b|^2+|Z_c|^2]$ up to $o_{L^p}(n^{-8})$ on the power range, by the explicit errors. Use the product identity for disjoint balls and Hölder. The finitely many normalized smoothed factors have bounded Gaussian moments and their actual joint moments converge to the Gaussian ones by (48); constants from centering can be replaced at the same cost. In the Gaussian law undo the replacements against the other balls as in §4.4. For the centered squares the internal contraction is constant and is exactly removed by centering. The free moments now contain only cross-site pairings. The kernel estimate and Taylor proof of §5.1 at general nonzero displacements give the continuum derivatives, with $2-T-T^{-1}$ tending after scaling to $-\partial_0^2$. This proves (54). In particular even the separated higher correlations at this crossover have an explanation using a mixture of local operators of a free field.

**ARGUED.** This is a reason to reject the identification of an arbitrary first band exit with a dynamically generated mass scale. The initial reading is fixed, local, neutral, has no explicit lower-degree term, and distinguishes the Wilson law from its three-colour free version. The nonzero coefficient is generated by the action. Nevertheless the signal left at the crossover is reproduced by different free composite operators. The exit is a power-divergent operator mixing effect, in the sense that the lower-dimension term grows relative to the original one under rescaling. Neither (53) nor (54) is a result on the infrared spectrum of a Yang–Mills theory constructed with the physical scale fixed by another prescription.

## 11. A further gain for the still-unresolved term

The absolute error $g d_0$ in §8 would be comparable to the typical smoothed signal at the exponent $1/6$. We can improve it by exploiting the colour of the error. I give explicit small exponents to distinguish a strict power gain from a logarithmic saving. The constants in this section are not intended for practical lattice sizes.

### 11.1 Averaging the error rather than summing its norm

**PROVED.** Put
\[
 \eta=1/60000,\quad \gamma_+=1/6+\eta,\quad
 d_0=\lfloor t^{1/6+2\eta}\rfloor,\quad l=\lfloor t^{1/100}\rfloor .
\]
For $t^{1/7}\le N\le t^{\gamma_+}$, (10) holds for $p\le18$ and (48) for products of at most eight normalized averages with $\gamma=\gamma_+$. The finite orders here suffice for the pair estimates.

Keep the corrected frame of §8.1 in the enlarged cube. Its proof of (47) still works: $d_0<t^{1/5}$, $g d_0^{5/2}$ and $g d_0^2$ are bounded, and the old scale $t^{1/8}$ still satisfies $d_0 t^{-1/4}\le C$. We need three refinements.

**First, frame changes on averages.** On a box of diameter $Cl$ the rotation $R_z$ varies in each fixed norm by at most $\mathcal L g l \sqrt{d_0}$, since $d\psi=A-J_0$ and the exponential is Lipschitz. For any average $f$ at scale $N$ as above, split its support into boxes of side $l$. On each box freeze the frame correction at one point. The sum of the norms of the original vector averages over these boxes is at most $\mathcal L(l^{-2}+g d_0^{3/2})$, by using a nearby root, (13) and (10) exactly as for the annuli in §8.1. In using a nearby root a common rotation of the resulting vector does not affect its norm; apply this argument separately for each real component weight. The frozen rotation differs from identity by at most $\mathcal L g d_0$ in any fixed norm. Hölder now gives
\[
 \|(X'-X,f)\|_p
 \le\mathcal L g\{ l\sqrt{d_0}+d_0(l^{-2}+g d_0^{3/2})\}
 \le\mathcal L g d_0\,t^{-1/100}.                             \tag{55}
\]
The same estimate holds, up to one common rotation, between two ordered path systems in the cube. To compare the second tree to the corrected frame of the first, transport the corrected links from the second root, first choosing the root rotation to agree there. The rotation at a vertex then differs from identity by at most $\mathcal L g d_0$ by (47). Its variation on a small box is at most $\mathcal L g l\sqrt{d_0}$ because steps in the second frame are bounded by (13) and steps in the corrected frame by (47). The freezing argument applies again. The upper-corner to lower-corner switch in the reflection costs at most $\mathcal L g\sqrt{d_0}$ per slot, since it uses one framed link for the base change and the ordered tree variants at the two corners belong to the same tree. This is within (55). All uses of different origins are at distances $O(N)$, in the interior for large $t$.

**Second, the divergence.** The calculation at the end of §8.1 gives more than bounded derivatives. For a raw left variation of edge $xy$ at speed $g$ in a unit direction $b$, write $b_0=\operatorname{Ad}_{G_x} b$. The direct variation of $A$ at that edge equals $b_0$ up to $\mathcal L g\sqrt{d_0}$. Thus the variation of $\psi_z$ is
\[
          -\eta_z+c_{z,xy} b_0+O_{L^p}(\mathcal L g d_0^{3/2})
\]
for a bounded real kernel entry $c_{z,xy}$ of the pinned projection. Here $\eta_z$ is the path variation variable of §8.1, not the exponent above. For a right variation use $b_0=\operatorname{Ad}_{G_y} b$ instead, with the same reasoning. Differentiating $R_z G_z$ and multiplying by its inverse cancels the $g\eta_z$ terms, leaving $g c_{z,xy} b_0$ up to $\mathcal L g^2 d_0^{3/2}$. Indeed the error of replacing the differential of the exponential, translated to identity, by its linear part is bounded by a constant times $g^2|\psi_z|\,|\dot\psi_z|$, by the integral of conjugations. For the left coefficient in the divergence use $z=x$, and for the right one $z=y$. The derivative paired with the basis direction $b$ is a rotation generator about $b_0$ paired with $\operatorname{Ad}_{R_z}b_0$: its leading term vanishes because a cross product is perpendicular to $b_0$. Replacing the latter vector by $b_0$ costs only $\mathcal L g d_0$ before the factor $g$. Thus for a unit corrected direction the divergence costs at most $\mathcal L g^2 d_0^{3/2}$ in fixed norms.

**Third, local quadratic errors.** Let $A'=g^{-1}\operatorname{Im}(R_x V_{xy}R_y^{-1})$. The proof of (47) gives
\[
        A'=K_{\rm box} X+O_{L^p}(\mathcal L g d_0^2),
\]
where $K_{\rm box}$ is the real face-to-edge kernel of §8.1. Truncate it within distance $l$ of the edge. The additional error is at most
$\mathcal L(l^{-1}+d_0 t^{-1/4}+g d_0^{5/2})\le\mathcal L t^{-1/100}$
by the same annulus sum. The truncated kernel has coefficient sum $\le C l$. A corrected face itself can be replaced by the original $X$ at cost $\mathcal L g d_0$. These approximations have bounded fixed norms up to $\mathcal L$.

We claim that a sum of local cross products of two such fields (each $A'$ or $X'$ on edges or faces within bounded offsets of $z$), with scalar weights $\omega_z$ satisfying
\[
             \sum|\omega_z|\le C,\qquad
             \sup|\omega_z|\le C N^{-4},
\]
has norm $\le\mathcal L t^{-1/3000}$ for $p\le18$. The weights may fill the cube. First use the truncated approximations. For up to four raw faces anywhere in the cube their joint moment in the original tree differs from the free one by at most $\mathcal L t^{-1/5}$. To see this, apply the point recursion of §3.3 at scale $\lceil t^{1/8}\rceil$ about the selected face, leaving the tree rooted at the cube centre. The action and closure cost at most $\mathcal L g d_0 t^{1/8}$ by (3)–(6), with the tree extended outside the cube for this argument. The residual uses a nearby root at cost $\mathcal L g d_0^{3/2}$ by (13) and then (7) in that root. A common rotation does not change its vector norm. The projected-direction cost remains $\mathcal L t^{-1/4}$. These powers suffice, and (6) is uniform in the locations of the other factors.

In the squared norm of the weighted sum this comparison costs at most $\mathcal L l^4 t^{-1/5}$. In the Gaussian value an internal contraction vanishes by the cross product. Pairs of centres within $C' l$ cost at most $C l^4(l/N)^4$ by the weight bounds. For the rest, choosing $C'$ larger than the support diameters in units of $l$, two crossing kernels cost at most $C l^{-8}$ before the coefficient factor $C l^4$. Thus the actual norm in $L^2$ is at most $\mathcal L t^{-1/100}$ including truncation. The original sum has $L^{36}$ norm at most $\mathcal L$ by the triangle inequality and (47). Interpolating to $18$ gives an exponent $1/1700$, which implies the weaker claimed one.

Now the defects in the action and the cube equation are exactly of this local type to first order. For the action use the insertion formula, expanding the transported generator one step in $g$: the first correction pairs a generator with a sum of $X'\times A'$ terms on the incident faces. The remainder is $O_{L^p}(\mathcal L g^2)$ per unit direction by (47), as for (17). For the cube use $X'=dA'+g q(A')+O_{L^p}(\mathcal L g^2)$ and $d^2=0$. For the average tests used to prove (7) and (10), the arrays $v,w$ have $\ell^1$ norm $\le C N$ and sup norm $\le C N^{-3}$; here $N$ is the scale of that test. Thus both summed errors cost at most
\[
                 \mathcal L g N(t^{-1/3000}+g)                 \tag{56}
\]
in the needed norms. The divergence is smaller than this bound by the second refinement.

For precision in the localization take $k=24000$ long differences as a fixed integer in §8.2. Then $k\eta=2/5>2\gamma_+$, and for all sufficiently large $t$ their support fits the cube and the cutoff error is $O(t^{-2\gamma_+})$. The large constants are immaterial to this asymptotic statement. Apply (55) to the original average, (56) to the action and closure and the old derivative bound $\mathcal L g d_0 N^{-3}$ in the $18$th moment proof of (7). The first two costs are $\le\mathcal L N^{-2}$ and the derivative error is $\le\mathcal L N^{-4}$. The reflection argument needs only the $18$th moment, since $18=2\cdot9$ and lower norms follow by Hölder. This proves (7) with bound $\mathcal L N^{-2}$ on this interval, and the same proof works for general averages as in §8.2.

In the normalized comparison use $B=\lceil t^{\gamma_+}\rceil$ and the same refinements. In particular for $v=N^2d^*(a_B*f)$ with $\|f\|_\infty\le C N^{-4}$, its $\ell^1$ norm is at most $CN^2 B$ and its sup norm at most $C/N$. Dividing by $N^2 B$ gives weights bounded by $C N^{-4}$ since $N\le B$, so the local quadratic argument applies at scale $N$. Its cost is at most $\mathcal L N^2 g B(t^{-1/3000}+g)$. The derivative error $\mathcal L N^2 g d_0/N$ also fits $\mathcal L N^2 t^{-2\gamma_+}$ since $N\ge t^{1/7}$. The frame and residual bounds give the same comparison rate. Hölder for products of at most eight factors uses no moment above $18$ for the averaged slots and defects. This proves the assertion.

### 11.2 Consequences on the two signals

**PROVED.** For the new reading, (14), (39), (40) hold with the upper restriction relaxed to
\[
                       \beta<1/6+1/60000.                    \tag{57}
\]
Indeed use (49) with $\gamma_+$ for $n\ge t^{1/7}$; on smaller intervals the previous proof suffices. In that pair calculation the highest order retained has degree eight, so its $L^2$ norm uses at most the $16$th moments of the smoothed slots, and the Gaussian comparison for the two leading polynomials has at most eight slots. The raw remainder still uses only (2) and the expansion bounds. All the exponents in the division of (49) still give decay. This extension also applies to (53) for $O$. The statements about subtraction and general separated products retain their previous ranges.

**PROVED · a smaller absolute error for the old determinant.** Denote its actual centered correlation by $P_n^{\rm old}$. Let $Q_{\rm old}$ be precisely (19)–(21) with the row order in §9.2. Form its reflected free pair $C_n^{\rm old}$ with the insertion at $+n\hat u$ and its geometric reflection at $-n\hat u$ including reversal of the oriented time links. Then
\[
 \begin{split}
 &P_n^{\rm old}=G_n^{\rm old}+t^{-1} C_n^{\rm old}
                                     +o(t^{-1}n^{-10}),\\
 &0\le C_n^{\rm old}\le C(1+\log n)^C n^{-10},\\
 &\hspace{10mm}t^\alpha\le n\le t^\beta,\qquad
                    1/6-1/120000<\alpha\le\beta<1/6 .          \tag{58}
 \end{split}
\]
This one-sided comparison for the *pair* need not give a signed comparison for the old *ratio*.

Indeed apply the construction at the positive site and reflect its entire identity, possible since $J_{\rm old}$ is time even and the state reflection invariant. For every fixed large $n$, nonnegativity of $C_n^{\rm old}$ follows by applying site reflection positivity to the same raw polynomial of framed Wilson faces, then sending $t$ to infinity using (9) at fixed support. At $g=0$ the zero-order replacements undo in each ball, including against a reflected exterior test. Thus the same free pair can be calculated with $Q_{\rm old}^\sharp$.

The proof of (52) gives the stated norm bound **in normalized coefficients**, after dropping constants: the $O(\mathcal L n^{-7})$ quartic and contraction errors use products of $n^2$ times averages with coefficient sum at most $\mathcal L n^{-7}$. For translated quadratic slots write every kernel difference divided by $\min(1,|z|/n)$ as a new average by the difference bound used in (44), omitting zero differences. The shell sum then costs $\mathcal L n^{-5}$ in normalized coefficients and the root constant-array form vanishes. These coefficient bounds involve only $C(1+\log n)^C$, since their proofs use the deterministic kernels. Thus the upper bound on $C_n^{\rm old}$ follows by Gaussian Cauchy–Schwarz. Geometrically reflected stencils obey the same norm bounds; all frame comparisons allow monotone ordered paths from either side, with a bounded corner change for a reversed face. In particular the latter change costs at most $\mathcal L g\sqrt{d_0}$ per raw face by (13), within the normalized comparison of §11.1.

Now (51) times $\mathcal L n^{-8}$ divided by $g^2 n^{-10}$ costs at most $\mathcal L(n^{-1}+g n^3+g^5 n^{15})=o(1)$. For (51) we can use the original (10) and §8 on this interval. The two leading polynomials have normalized coefficients bounded by $\mathcal L(n^{-8}+g n^{-5})\le\mathcal L n^{-8}$. By §11.1 their pair comparison divided by $g^2 n^{-10}$ costs $\mathcal L t^{1-2\gamma_+} n^{-4}=o(1)$ exactly under the strict lower exponent in (58). Free odd-even cross terms vanish. This proves (58), with no assumption on whether the next coefficient is positive.

### 11.3 A spectral consequence and its limitation

**PROVED.** Let $e_t$ be the infimum of the **strictly positive** support in lattice energy $-\log|\lambda|$ of the centered reading (1), with the two-step convention of §10. For every fixed $\beta$ strictly between zero and the upper endpoint of (57),
\[
                              e_t=o(t^{-\beta}).
\]
In fact choose $n=\lfloor t^\beta\rfloor$. The parameter $x_n$ has a limit, possibly infinite. For every fixed $\varepsilon>0$ the probability of $(\varepsilon/2,\varepsilon)$ in (53) is strictly positive and the endpoints are continuity points. For all sufficiently large $t$ the actual spectral measure therefore has positive weight in that interval in units of $1/n$. The positive shift reweighting cannot create support there. This proves the assertion even if a vacuum atom were present. It is an upper bound in lattice units, consistent with much smaller energies. There is no lower bound on the spectrum of all states in physical units here.

## 12. Remaining calculation and verification status

**FAILED · original signed drift.** For $J_{\rm old}$ the leading constant-array coefficient vanishes by a symmetry of the ordered words. In (58) positivity gives no strict lower bound and does not compare two consecutive scales. More precisely, writing $q_n^{\rm old,0}=G_{2n}^{\rm old}/G_n^{\rm old}$, (58) gives
\[
 \frac{P_{2n}^{\rm old}/P_n^{\rm old}}{q_n^{\rm old,0}}-1
  =t^{-1}\left(\frac{C_{2n}^{\rm old}}{G_{2n}^{\rm old}}
                      -\frac{C_n^{\rm old}}{G_n^{\rm old}}\right)
      +o(t^{-1}n^6).
\]
Indeed the error of linearizing the denominator is $O(t^{-2}n^{12}(1+\log n)^C)=o(t^{-1}n^6)$ in the strict range of (58). The precision issue has moved to the *first spatial or temporal moment* of the quadratic coefficient in §9.3. The absolute shell estimate there costs $\sum_{s\le n}s^{-1}$ after weighting by displacement, so taking a first derivative under the infinite sum without another cancellation would be unjustified.

**ARGUED · next decision.** Compute that moment on the affine curvature jets that actually occur in a separated free contraction. These obey $dY=d^*Y=0$ off contact. Retain the boundary terms in (30) until after combining the two differentiated rows. For example, with expansion about the origin, one admissible test jet has constant $Y_{yz}$ together with $Y_{yx}(z)=z_x v$ and $Y_{yu}(z)=-z_u v$ for a fixed colour $v$, other independent components zero. Its curls vanish since the only varying coordinates repeat an index, and the two divergence terms cancel. It tests the interchange-odd product of the constant field with the difference of derivatives. Neither elimination of the boundary terms for this jet nor a nonzero coefficient is claimed. If $n^{10}C_n^{\rm old}$ tends to a strictly positive number $c$, the displayed ratio excess will be $(63c/A_{\rm old}+o(1))t^{-1}n^6$ there. If it vanishes, the determinant may require still higher terms. This conditional observation is not counted as the result.

**FAILED · mass gap.** There is no estimate here of running-coupling drift after projection away from lower-dimensional operators at exponentially large distances. At $g n^3$ of order one the error in the subtracted representative (45), even with §8.3, can equal its entire $n^{-8}$ size. There is also no matching of these polynomial scales to a fixed Yang–Mills continuum trajectory. The state is an ordinary periodic limit with site positivity. I did not use the diagonal-reflection construction or assume uniqueness. A first exit of a single composite observable, even one followed by a growing interval of signed excesses, cannot by this argument identify the physical mass scale.

**Verification.** PROVED means a written proof here, pending independent review. The algebra file [Mixing.lean](work/Mixing.lean) covers the component identity (32)–(33), numerator and positivity in (31), the spanning determinant in §9.1, the pair factor, ratio arithmetic and some power inequalities. **Unrun, no kernel check.** It does not formalize the field estimates. No floating-point computation, Monte Carlo, external solver, subagent or separate review pass was used. The releases and their Lean proofs were not verified. No money, account, publication or changes to the source record were required. This file is the sole checkpoint.

## 13. Continuing the original calculation

**ARGUED · working target.** Starting from the local draft with digest prefix 3075bb93b4887bf7, resolve the first nonconstant quadratic response of the three actual words (50) on separated Maxwell tests, including the finite-cutoff terms of (20)–(21). A nonzero coefficient must give a positive reflected norm after imposing the Maxwell equations. A response solely on a contact term would fail this test. Next determine whether the control of higher orders actually reaches the associated crossover.

### 13.1 An exact cancellation with two residual legs

**PROVED.** Write $f_1=h_x,f_2=h_u,f_3=b$, with respective orders $l_i=1,1,0$. For a row $f$ let $\rho f=r_R*f$, interpreted now as the **sum of faces transported along the tree from the root**, including the paths in the loop word. Thus the corresponding actual reading is exactly $Z_f$. For any of these stencils $s$ let $V_s=d^*Ds$, with a colour attached as in (28). For a test curvature $Y$ closed and coclosed on the working ball, choose a potential $P$ there with $dP=Y$. Extend $P$ by zero outside a slightly larger box if necessary. The two-leg expression $W(s,l;P)$ uses (28) with $v=V_s,w=V_l$, and with the full rooted words in both $q^\circ$ terms. Use the **same** extension for all terms below. Write $\ell_f(Y)=(f,Y)$ in this section, using the face input directly.

Then the Wick quadratic coefficient of $Q_{\rm old}$ on $Y$ is exactly
\[
 \mathcal B_{Q_{\rm old}}(Y)
  =\sum_{i<j}\epsilon_{a_1a_2a_3}
    \{ W(f_i,f_j;P)-W(\rho f_i,\rho f_j;P)\}^{a_i a_j}
           \ell_{f_k}(Y)^{a_k},\qquad k\notin\{i,j\}.        \tag{59}
\]
All repeated colour indices are summed. This removes the tree from the main term **before** taking a moment in position.

Indeed $\ell_{\rho f}(Y)=\ell_f(Y)$ by $\Delta Y=0$ on the required neighbourhood. In a single elimination put $s=f-\rho f$. Its potential $V_s=v_f$ is compactly supported by (15). When the other slot is the current word $l$, either original or residual, its free contraction with a tree link is the link of $w'=a(dV_l)$ as in §5.3. The coefficient from (17) paired with that slot and the order-one derivative of the slot is
\[
 [(q_s^\circ)'(a(Y))w']^{a_i}
      +[(q_l^\circ)'(a(Y))v_f]^{a_j}
      -\mathscr S(a(Y),v_f,w').
\]
Here $q_{\rho f}^\circ$ on two tree potentials agrees with the sum of the ordinary face quadratics, since both potentials vanish on tree edges. In the derivative on $l=\rho f$ the paths **do** contribute. Its derivative formula is (18) for the whole transported word, which follows by differentiating the product, or by retaining its outgoing and returning path increments. The unpaired slot is linear. The other possible internal contractions vanish by the two colour cancellations of §5.2. This accounts for all the terms of (19)–(21).

One may replace $w'$ by $V_l$ here. The difference is a gradient, and (30) leaves only a root rotation of $\ell_s(Y)=0$, plus a pairing against $d^*Y=0$ on the support of $v_f$. Likewise change $a(Y)$ to $P$ by a gradient on the box. The root rotations cancel by self-adjointness of $\Pi$ as in §5.3. More explicitly in this second change the two action terms after summation by parts use $d^*dV_s=d^*s$ and $d^*dV_l=d^*l$. The resulting two loop variations leave just the rotations of $(s,dV_l)$ and $(l,dV_s)$, equal scalar coefficients with opposite skew matrix entries. The gradients can be cut off beyond all the supports of $s,l,v_f$ and their nearest neighbours, so there is no boundary condition at infinity here. These arguments also apply with the slots in reverse order by symmetry of (28). The two eliminations affecting a given pair therefore contribute
\[
 W(f_i-\rho f_i,f_j;P)+W(\rho f_i,f_j-\rho f_j;P).
\]
Linearity gives (59). This proof identifies why discarding the individual residual terms at first order in displacement could give a wrong answer.

### 13.2 The limit is a first derivative

**PROVED.** Use face centres for the coordinate of a field. Let $Y$ on the inner ball be a bounded slowly varying Maxwell field with differences of orders one and two bounded by $C/n,C/n^2$ respectively. Write $Y_0$ for the constant part and $Y_1$ for the linear part in a first-order expansion about the root, with $|Y_1(z)|\le C(1+|z|)/n$ and remainder $O((1+|z|)^2/n^2)$. We may use any affine approximation with those bounds. Define $\mathcal D(Y_0,Y_1)$ to be the terms bilinear in $Y_0,Y_1$ in
\[
 \sum_{i<j}\epsilon_{a_1a_2a_3}
     W(f_i,f_j;P_0+P_1)^{a_i a_j}
     \ell_{f_k}(Y_0+Y_1)^{a_k}.                             \tag{60}
\]
Use the tree primitives of these arrays (the linear map $a$ even on arrays that are not closed). For affine closed, coclosed arrays the answer is independent of the choice of potentials growing at most quadratically. Then
\[
       \mathcal B_{Q_{\rm old}}(Y)=
                   \mathcal D(Y_0,Y_1)+O(n^{-2}\log(2n)).    \tag{61}
\]

Here are estimates justifying the claimed limit. In (59) take the tree potential, of size $O(s)$ at $s=1+|z|$, cut off smoothly between two fixed fractions of $n$ outside the supports, with $dP=O(1)$ everywhere. The fractions can be chosen inside the region on which the tests are harmonic. For the residual words
\[
 |V_{\rho f}(z)|\le C(n+|z|)^{-3-l_f},\qquad
 |dV_{\rho f}(z)|\le C(n+|z|)^{-4-l_f}.
\]
For the near bound move the $l_f$ differences and, for the curl, one more difference to $r_R$, then sum the inverse cube. For the far bound move the differences to the Green kernel. In the action polarization the product of the two residual potentials, or of one curl, one potential and $P$, sums to $O(n^{-2-l_i-l_j})$. In a transported face derivative the local edge terms cost $O(n\,n^{-3-l_j})$, and the two transport terms cost $O(n^2 n^{-4-l_j}+n n^{-3-l_j})$, from a path sum times the other curl. This follows by expanding conjugation to first order, giving a commutator of path sum and face circulation. Multiply by the coefficient mass $O(n^{-l_i})$. Thus the entire second $W$ in (59) has that same small bound.

In the first $W$, $V_{f_i}=O(s^{-3-l_i})$, $dV_{f_i}=O(s^{-4-l_i})$. The shell bound for $\mathscr S$ with a constant field and its linearly growing potential is $C s^{-3-l_i-l_j}$, with an affine linear increment it is $C s^{-2-l_i-l_j}/n$. The tree potential error on the inner box is $O(s^3/n^2)$ by peeling and its curl error is $O(s^2/n^2)$. For the latter assertion, the finite differences of the Taylor remainder are $O(s/n^2)$ for the ordinary Taylor choice, and differentiating a line sum gives at most its length times this bound and a bounded number of endpoint errors. Equivalently, any two admissible affine approximations differ in their coefficients by $O(n^{-2})$ by comparison on a fixed set of points. Hence the summed error is at most $C n^{-2}\sum_{s\le Cn}s^{-1}$. The omitted tails and cutoff region cost $O(n^{-2})$ by the same bounds. The fixed loop terms obey the Taylor bounds directly. The constant term is zero by §9.3, and the product of two linear increments is $O(n^{-2})$. This proves (61). In changing an affine primitive by a gradient in (60) the site potential can grow cubically. The boundary terms of (30) are at most $C s^3 s^{-4-l_i}s^3 s^{-3-l_j}$ and the same with the indices exchanged, tending to zero. The root rotation cancellation applies unchanged.

**PROVED · use in the reflected pair.** Let $c_{\rm old}$ be the reflected continuum Wick norm of the colour-invariant quadratic field $\mathcal D(F,\partial F)$ with the two sites at times $\pm1$, using the kernel in (54). Here the notation inserts the field and its linear Taylor term into (60). Then
\[
                 n^{10} C_n^{\rm old}\longrightarrow c_{\rm old}.       \tag{62}
\]
To justify applying (61) to both ends, use the free time transform as follows. At spatial momentum $p$ put $\omega=2\operatorname{arsinh}(|s_{\rm sp}|/2)$, where $s_{\rm sp}=(2\sin(p_j/2))_{j=1}^3$. The scalar kernel across positive integer time $m$ is $e^{-m\omega}/(2\sinh\omega)$ by substitution in the one-dimensional difference equation with unit source. Across the two disjoint balls take the appropriate differences on this formula. With midpoint phases the later-site curl on a spatial potential polarization $e\perp s_{\rm sp}$ has multipliers
\[
 Y_{ij}=\mathrm i(s_i e_j-s_j e_i),\qquad
 Y_{0j}=-|s_{\rm sp}|e_j,
\]
times the exponential plane wave measured at the face centre relative to its root. There is no contribution of the longitudinal potential. Indeed with the reflected time component negated the time-potential contribution cancels the spatial longitudinal one, since the derivative vector is $(-|s_{\rm sp}|,\mathrm i s_{\rm sp})$ and a curl kills gradients. This is the lattice version of the projection in §9.1. Each wave satisfies both Maxwell equations exactly by the null dispersion relation. The pair of reflected Wick quadratics is the sum of squares of their **polarized** evaluations on two such waves, with the two Wick matchings, the two factors $e^{-2n\omega}/(2\sinh\omega)$, spatial measures $d^3p/(2\pi)^3$, and sums over colours and transverse polarizations. Polarization here uses the symmetric bilinear form with diagonal the given quadratic, giving the factor two. Complex conjugation is at the reflected end. This representation follows by multiplying the two cross-kernel integrals in the finite Wick sum.

Change variables to $p=k/n$ and multiply each curl by $n$. The rescaled one-wave measure, after extracting $n^{-2}$, tends to $e^{-2|k|}d^3k/(2|k|(2\pi)^3)$. The curl and measure together supply $n^{-4}$ per crossing. By (61) and polarization, $n$ times the quadratic evaluation on rescaled curls tends to the evaluation of (60) on the continuum waves with their first derivatives. The convergence of the polarization sums can use the transverse projections, or continuous frames away from an axis of measure zero. For domination, the wave bounds in (61), including the two scaled differences, cost at most $C(1+|k|)^3 e^{n\omega/2}$ per wave since the working balls fit within that time radius. The estimates are bilinear with the product of these costs, by applying them to each factor or polarizing after normalizing each input separately. The remaining measure is bounded by $C e^{-c|k|}d^3k/|k|$ per wave since $\omega$ is comparable to $|p|$ on the spatial cube. This proves convergence of the quadratic part. The four-crossing part is $O((1+\log n)^C n^2 n^{-16})$ by §9.2 and separation, which disappears in (62). Thus the next task is a strict inequality, with no undifferentiated logarithm left in the leading coefficient.

## Sources and places used

**CITED · read directly in the places indicated.**

* Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf), §4 p. 6, field correspondence, definition of gap and problem statement, and §5 p. 6 on clustering. Used to delimit the goal. No continuum existence theorem is imported.
* Matthew Rizik, Christopher Monahan and Andrea Shindler, [Renormalization of CP-Violating Pure Gauge Operators in Perturbative QCD Using the Gradient Flow](https://arxiv.org/pdf/1810.05637), §1 paragraph on lower-dimensional mixing and §3.1, equations (3.1)–(3.5). Context for mixing of three- and two-curvature operators. Their operator, symmetry and regularization differ. No coefficient or theorem from there is used.
* Martin Lüscher and Peter Weisz, [Background field technique and renormalization in lattice gauge theory](https://arxiv.org/abs/hep-lat/9504006), abstract only, for background gauge symmetry context. The finite-word polarization and gauge cancellations in §5 are derived here. No perturbative renormalizability assertion is a premise.
* Owner, [brief for 2759](BRIEF.txt), WHAT WE WANT through HOUSE RULES, SHA-256 prefix 7a97fe117afc02bd. Supplied [push index](drafts/push/README.md#L192), items 85–101, prefix aa2f516cc9940c81, for orientation and the stated comparison. The expert prompt is an original proposal, not a quote or an endorsement.
* Astra, [Slow neutral signals on the Wilson field](drafts/push/2754.md), row 2754, prefix ba789e785d532733. Read the summary, §33 for the state distinction and reflection idea, §42.1 for the three words, §§43–44 for the framed curl and free comparison, §§47–49 for the band, linear equations, open colour line and outstanding relative error. The finite statement used from the row is the definition of its observable. The estimates and free powers used in this note have been derived above.
* Astra, [What survives integration over the links?](drafts/push/2753.md#L21), row 2753, prefix d988ef98e825c008. Consulted selected passages, especially the single-plaquette first-moment discussion in the opening transfer calculation near line 34. The weaker logarithmic all-moment estimate (2) is derived independently by reflection on the periodic cube.

No other work known only through the supplied record is used as a source of a statement or idea. The two public release directories were located but supply no hypothesis. The calculations use standard elementary Haar integration, Fourier, probability and Hilbert-space identities as detailed in the text.

