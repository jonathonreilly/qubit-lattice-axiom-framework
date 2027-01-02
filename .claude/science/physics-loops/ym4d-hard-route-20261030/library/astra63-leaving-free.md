*Row 2759, gpt-6.3-astra max, ended 29 December 2026, 20:39 UTC, at its limit of four sessions, with a next step named (section 38). Written by the author, NOT CHECKED by another model, Lean drafts not run.*

# 2759 · A neutral signal and its scale dependence

> **Expert prompt · imagined for David Brydges, not a quotation**  
> Start with an exact, gauge-invariant comparison across scales on the interacting measure. Find a signed contribution that survives subtraction of the full three-colour Gaussian answer and bound the remainder on the scale of that contribution. A formal running coupling leaves the error open, and absolute bounds on a tiny separated pair lose the signal. Prove what accumulates, specify the order of limits, and test whether the effect can really say anything about a gap.

## Current summary

**ARGUED · question.** Keep the full Jaffe–Witten target. Ask what remains after local operators with slower correlations are removed from a neutral reading. A first exit in either direction can coexist with a limiting distribution of energies that charges every neighbourhood of zero. No owner action, money or account is needed.

**PROVED on paper, pending independent review.** On the actual four-dimensional $SU(2)$ Wilson law of §17, including the two-stage limits of row 2754 and periodic-limit states, the original unnormalized determinant first exits on the **high side**. A different fixed word (157) first exits on the **low side** and then comes back up. A third fixed word (166) has the original free exponent and exits at a later power. All comparisons use three free colours. All lengths are in lattice units, $g=t^{-1/2}$, and the delay is $2n$.

| Reading | Leading pair, with a power-saving relative error on fixed positive powers as specified below | First exit from a factor of two about its free ratio |
|---|---|---|
| Original $J_{\rm old}$, §9.1 | $G^{\rm old}_n+c_5t^{-1}n^{-10}$ | Upper at $\sim (A_{\rm old}t/(62c_5))^{1/6}$ |
| Spatial inversion average $J_+$, §28, or $J_1=J_{\rm old}-gL_5$ | Its free leading term $A_{\rm old}n^{-16}$ plus $c_6t^{-1}n^{-12}$ | Upper at $\sim(A_{\rm old}t/(14c_6))^{1/4}$ |
| $J_2=J_1-g L_6$ | $G^{\rm old}_n+c_4t^{-3}n^{-8}$ | None through powers below $3/8$. Strictness of $c_4\ge0$ is open |
| $Z_p$, (157), $p\ge4$ | Free pair times $1-2rx+rx^2$, $x=2K n^4/((8+4p)_4 t)$ | **Lower** at (162), order $t^{1/4}$. Its own free power is $16+4p$ |
| $Z_R^\circ$, (166), sufficiently large fixed $R$ | $A_\circ n^{-16}+D_R t^{-3}n^{-8}$, $D_R>0$ | Upper at $\sim(A_\circ t^3/(254D_R))^{1/8}$ |

The first three estimates are (156) and §28 on $t^{1/8}\le n\le Ct^\beta$ for every $\beta<2/5$, with earlier scales treated in §§6–26. For the last two use (158) and (167) on any fixed positive lower power through $\beta<2/5$. In unscaled link variables both new words have numerical coefficients independent of coupling and delay. Their free comparisons retain both terms of each reading.

**PROVED · accumulation.** The log excess of the original ratio over the free one sums to $(6\beta-1)\log t+O(1)$ from a power just below the first exit to the last doubling below $t^\beta$, $\beta>1/6$. The second and later upper exits give $(4\beta-1)\log t+O(1)$ and $(8\beta-3)\log t+O(1)$ respectively on intervals straddling them. For the low exit, (163) has a strict negative sign all the way down to a cumulative $\log(1-r)+o(1)$ on the chain of (164). This is finite for a fixed word. It can be made arbitrarily negative by first increasing its fixed difference order. The rebound and the limiting spectral density (165) rule out interpreting that dip alone as evidence of a gap.

**Mechanism and checkpoint.** The cubic Wilson action produces slower quadratic components. Equations (31), (63)–(67) and (110) give strict tests. The reaction in (157) is destructive interference with the same quadratic in another term of the reading. Sections 31–34, continuing snapshot `076380b53cb1e522`, replace the absolute strip estimate of §30.4. They count the position sums used by internal contractions, sum chains of unconsumed strips in planes, and keep single and double path derivatives. The error parameter becomes $gD^{5/4}$, extending the comparison beyond $t^{1/3}$. Section 35 gives a convergent third-order tensor for $J_2$. Section 37 proves strictness for a different word without assuming that tensor is nonzero.

**FAILED as a gap proof.** Neither the sign of an entry of (155) nor control at $n\asymp t^{2/5}$ has been obtained. Section 38 improves the plane bound to $\mathcal L\sqrt M$ and the actual bounded-segment loop estimate to $\mathcal L gD$ inside the proved range. The next calculation is to bound both contractions at a single first-order defect jointly in §32.1. Lowering the plane cost alone leaves that price in (139). There is no established running coupling, continuum scale matching or gap here.

**Verification.** The earlier integer checks are [§13.4](work/jet.log) and [§27](work/certificate.log). [Square.lean](work/Square.lean), [Jet.lean](work/Jet.lean), [Mixing.lean](work/Mixing.lean) and [Exit.lean](work/Exit.lean) are **unrun**. The last file covers the finite balance and exit algebra of §§32, 36–37. There is no kernel check or independent review of the analysis. No verification of the continuum releases or edits to the source record.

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

## 12. Earlier obstruction, before the solution in §§13–18

**FAILED at this stage · original signed drift.** For $J_{\rm old}$ the leading constant-array coefficient vanishes by a symmetry of the ordered words. In (58) positivity gives no strict lower bound and does not compare two consecutive scales. More precisely, writing $q_n^{\rm old,0}=G_{2n}^{\rm old}/G_n^{\rm old}$, (58) gives
\[
 \frac{P_{2n}^{\rm old}/P_n^{\rm old}}{q_n^{\rm old,0}}-1
  =t^{-1}\left(\frac{C_{2n}^{\rm old}}{G_{2n}^{\rm old}}
                      -\frac{C_n^{\rm old}}{G_n^{\rm old}}\right)
      +o(t^{-1}n^6).
\]
Indeed the error of linearizing the denominator is $O(t^{-2}n^{12}(1+\log n)^C)=o(t^{-1}n^6)$ in the strict range of (58). The precision issue has moved to the *first spatial or temporal moment* of the quadratic coefficient in §9.3. The absolute shell estimate there costs $\sum_{s\le n}s^{-1}$ after weighting by displacement, so taking a first derivative under the infinite sum without another cancellation would be unjustified.

**ARGUED · next decision.** Compute that moment on the affine curvature jets that actually occur in a separated free contraction. These obey $dY=d^*Y=0$ off contact. Retain the boundary terms in (30) until after combining the two differentiated rows. For example, with expansion about the origin, one admissible test jet has constant $Y_{yz}$ together with $Y_{yx}(z)=z_x v$ and $Y_{yu}(z)=-z_u v$ for a fixed colour $v$, other independent components zero. Its curls vanish since the only varying coordinates repeat an index, and the two divergence terms cancel. It tests the interchange-odd product of the constant field with the difference of derivatives. Neither elimination of the boundary terms for this jet nor a nonzero coefficient is claimed. If $n^{10}C_n^{\rm old}$ tends to a strictly positive number $c$, the displayed ratio excess will be $(63c/A_{\rm old}+o(1))t^{-1}n^6$ there. If it vanishes, the determinant may require still higher terms. This conditional observation is not counted as the result.

**FAILED · mass gap.** There is no estimate here of running-coupling drift after projection away from lower-dimensional operators at exponentially large distances. At $g n^3$ of order one the error in the subtracted representative (45), even with §8.3, can equal its entire $n^{-8}$ size. There is also no matching of these polynomial scales to a fixed Yang–Mills continuum trajectory. Through this section the state is an ordinary periodic limit with site positivity. Section 17 gives the extension to the other construction without assuming uniqueness. A first exit of a single composite observable, even one followed by a growing interval of signed excesses, cannot by this argument identify the physical mass scale.

**Verification through §12.** PROVED means a written proof here, pending independent review. The algebra file [Mixing.lean](work/Mixing.lean) covers the component identity (32)–(33), numerator and positivity in (31), the spanning determinant in §9.1, the pair factor, ratio arithmetic and some power inequalities. **Unrun, no kernel check.** It does not formalize the field estimates. No floating-point computation, Monte Carlo, external solver, subagent or separate review pass was used. The releases and their Lean proofs were not verified. No money, account, publication or changes to the source record were required. This file is the sole checkpoint.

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

### 13.3 A nonzero jet entirely from the action

**PROVED.** A useful choice differs from the example in §12 by using the other transverse axis. With a fixed unit colour $H$ take
\[
    (Y_0)_{yz}=H,\qquad
    P_z(r)=\tfrac12(r_x^2-r_u^2)H,\quad P_{\mu\ne z}=0,
    \qquad Y_1=dP.                                           \tag{63}
\]
The linear components in face-centre coordinates are $(Y_1)_{xz}=r_x H$ and $(Y_1)_{uz}=-r_u H$. Both discrete Maxwell equations hold by exactness and cancellation of the two second differences. All relevant edges of the original words have **zero** $P$. Moreover $\ell_{f_i}(Y_1)=0$ for all three rows and only $\ell_b(Y_0)=-2H$ survives on the constant field. Thus only the response of $h_x,h_u$ to $Y_1$ is needed. In particular no explicit loop variation can give a positive result on this test.

At linear order write $h_i=h_{\rm c}+k_i$, where $h_{\rm c}$ is the common $yz$ combination in (50) and $k_i$ the $yi$ part. In $\mathscr S$ the $h_{\rm c},h_{\rm c}$ term vanishes by antisymmetry in the two scalar stencils after factoring $(e_a\times e_d)\cdot H$. The $k_x,k_u$ term vanishes by $z$ reflection, under which both stencils are even and $P$ is odd. Interchange of $x,u$ negates $P$, so the two remaining terms add. Put $I$ equal to the scalar coefficient of $\mathscr S(P,V_{h_{\rm c}} e_a,V_{k_x}e_d)$. With the minus sign in (28) we get $W(h_x,h_u;P)^{ad}=2 I(e_a\times e_d)\cdot H$ and
\[
                      \mathcal D(Y_0,Y_1)=-8 I .              \tag{64}
\]

Here is an explicit calculation of $I$. Write $V=V_{h_{\rm c}}, W=V_{k_x}$ in scalar components. In (32)–(33) the curvature may vary on faces. Indeed in the commutator of $\mathcal T_\mu,\mathcal T_\nu^{-1}$ the negative square is based one step back in $\nu$, and shifting it forward in the sum places the curvature at precisely the face of $r',q'$. All other terms were computed word by word. The change to left increments still contributes zero since $P$ vanishes on the source edges. The integrations by parts converge by the affine bounds of §13.2. The common link direction is $y$, and among faces with background only $xz$ can couple the $x$ and $z$ components. Consequently the diagonal and curvature terms give respectively
\[
 I=\sum_r(r_x^2-r_u^2) V_y(T_z-T_z^{-1})W_y
       -\sum_r(r_x+\tfrac12)((1+T_x)V_z)((1+T_z)W_x).       \tag{65}
\]
In the diagonal term we have used $T_z P_z=P_z$. In the curvature term the order of the two colours is reversed. No terms of the form $p'\times r'$ or $q'\times s'$ mix the $x,z$ components.

For clarity put $a=s_x^2,\ d=s_u^2,\ b=s_y^2,\ c=s_z^2$, $A=1-a/4,\ D=1-d/4,\ C=1-c/4$ and $L=a+d+b+c$, using (31). The two face multipliers in the negative-exponential transform are
\[
 h=e^{\mathrm i(p_y+p_z)/2}-e^{\mathrm i(3p_y-p_z)/2},
 \qquad k=\tfrac{\mathrm i}2s_x e^{-\mathrm i p_y/2}.
\]
Thus $(\widehat V_y,\widehat V_z)=(\mathrm i s_z,-\mathrm i s_y)h/L$ and $(\widehat W_y,\widehat W_x)=(\mathrm i s_x,-\mathrm i s_y)k/L$. Use $\mathrm i\partial_x$ for the midpoint $r_x+1/2$ at the $xz$ face, and $-\partial_x^2+\partial_u^2$ for the coordinate square difference on the $y$ link. Before averaging phases, (65) is the integral with common factor $c_z\bar h e^{-\mathrm i p_y/2}$ of
\[
 -\frac{c}{L}(-\partial_x^2+\partial_u^2)\frac aL
             +\frac{2 b A}{L^2}\left(1-\frac{2a}{L}\right).
\]
In particular the sign of $k$ follows from $-\tfrac12(1-e^{\mathrm i p_x})$ at the lower corner. The derivatives in this display are momentum derivatives. The differentiated first-order symbol $\sin p_z\,a/L$ has second derivatives $O(|p|^{-1})$, so the Fourier operation is justified in $L^2$ by excision as in §5.4. Averaging the phase in $y,z$ gives $C(\cos p_y-\cos 2p_y)=C b(3-b)/2$. Integrate the diagonal part by parts once, using $\partial_x a=2s_x c_x$. Its integrand inside the common factor becomes $4c[aA/L^3-a(aA-dD)/L^4]$. The boundary of a ball about zero contributes $o(1)$ by the displayed orders, and the periodic faces cancel. Average the result under $a\leftrightarrow d$. This gives the real integral
\[
 \begin{split}
 I&=\mathbb E\left[C\,\frac{b(3-b)}2
             \left(\frac{T_3}{L^3}+\frac{T_4}{L^4}\right)\right],\\
 T_3&= b[(A+D)(b+c)+(a-d)^2/4],\\
 T_4&= 2c[(aA+dD)(b+c)+2ad(A+D)].                            \tag{66}
 \end{split}
\]
Here $\mathbb E$ uses independent uniform momenta on the four circles. The numerators are nonnegative. The factor $3-b$ changes sign. Replacing the whole integrand by its absolute value would not prove strictness.

### 13.4 A rational lower bound

**PROVED on paper by finite integer calculation, Lean source unrun.** For $k=3,4$ replace $L^{-k}$ by
\[
  \sum_{m=0}^{160}{m+k-1\choose k-1}(16-L)^m/16^{m+k}.
\]
Call the resulting integral $I_{160}$. The inequalities used below are
\[
             10^9 I_{160}>28000,\qquad
             10^9{164\choose3}(13/16)^{161}<3.                \tag{67}
\]
For $b\le3$ this replacement is a lower bound. For $b>3$ we have $L>3$. With $q=1-L/16$ the relative tail equals the probability that at most $k-1$ successes have occurred in $160+k$ independent trials of success probability $1-q$, by counting failures before success number $k$. In particular some set of $161$ trials failed, so a union bound gives at most $\binom{164}{3}(13/16)^{161}$. On this region $|C b(3-b)/2|\le2$, $T_3\le 3L^2$ and $T_4\le 4L^3$ by the defining expressions and $0\le a,d,b,c\le4$. For $T_3$ one may use $(a-d)^2/4\le a+d$. For $T_4$ use $4ad\le(a+d)^2$. The absolute integrand there is at most $14/3<5$. It follows that $I>(28000-15)/10^9>0$.

For reproducibility here is the integer calculation of (67), with no trigonometric evaluations. Define arrays indexed by $0\le m\le160$,
\[
 p_j(m)=\sum_{i=0}^j(-1)^i{j\choose i}4^{j-i}{2(m+i)\choose m+i},
 \quad q_j=4p_j-p_{j+1},\quad r_j=3p_{j+1}-p_{j+2}.
\]
Indeed $p_j(m)$ is the mean of $x^j(4-x)^m$ on one circle with $x=2-2\cos p$, since the constant term of $(2+z+z^{-1})^m$ is $\binom{2m}{m}$. For arrays use $(v*w)_m=\sum_{i=0}^m{m\choose i}v_i w_{m-i}$ and
\[
 [v,w,r,s]_k=\sum_{m=0}^{160}{m+k-1\choose k-1}16^{164-m-k}
                               ((v*w)*(r*s))_m.
\]
Expand $(16-L)^m$ by the multinomial theorem. Equation (66), using $a,d$ symmetry, gives the following numerator over $32\cdot16^{164}$:
\[
\begin{split}
  &2[q_0,p_0,r_2,q_0]_3+2[q_0,p_0,r_1,q_1]_3
   +2[p_2,p_0,r_1,q_0]_3-2[p_1,p_1,r_1,q_0]_3\\
  &\quad +4[q_1,p_0,r_1,q_1]_4+4[q_1,p_0,r_0,q_2]_4
                  +8[q_1,p_1,r_0,q_1]_4.
\end{split}
\]
Integer division after multiplication by $10^9$ gives $28109$. The ceiling of the other left side of (67) is $3$ with a nonzero remainder before rounding up. See [integer calculation](work/jet.py) and [full integers](work/jet.log). The computation used a single process. The sign needs the finite inequalities, not a floating-point approximation of (66).

**PROVED · strict reflected norm.** In (62), if the norm vanished, the continuous bilinear wave evaluations would vanish for every pair of nonzero momenta and transverse polarizations, by positivity of the measure on open sets. They would therefore vanish on the complex span of their constant and linear jets. At any fixed direction a wave with frequency scale $r$ has constant term proportional to $r$ and derivative proportional to $r^2$. Two distinct positive scales isolate either part. Take polarization $\hat z$ with the chosen colour. The difference for directions $\pm\hat y$ isolates a pure constant $yz$ component after projection onto constants. The average for directions $\pm\hat x$ in the derivative part has just $\partial_x F_{xz}=-1$ and $\partial_u F_{uz}=1$ at unit scale, since the mixed derivatives cancel. Thus the two inputs in (63) are in the span. Their polarized value is half of (64), nonzero by (67). This contradiction proves
\[
                                c_{\rm old}>0.                 \tag{68}
\]
The sign comes from a squared matrix element of the cubic Wilson interaction. No input about a running coupling has been used.

## 14. Crossing the old detector's threshold

### 14.1 The third order

**PROVED.** In (51) the cost $g^3 n$ is avoidable. In fact at order three the centered representative costs at most $\mathcal L g^3$ whenever (10) holds in the required fixed moments. Here and below enlarge the fixed support budget by decreasing the fraction in $R$ if needed.

An ordinary point replacement of positive cost $j$ in (17) costs at most $\mathcal L n^{j+1}$, by the actual radial bounds of §4.2, hence saves at least one power against $n^{2j}$ for $j\ge2$. For the first differentiated row the corresponding bound is $\mathcal L n^j$, saving one against $n^{2j-1}$ for $j\ge2$. For the second or third row in the initial replacements the preceding residuals give the bounds of §9.2, saving at least one for a positive cost there. An initial derivative of either fixed root word costs $O(1)$ at order one, and on a residual the path sum of the root kernel is bounded as in §9.3. The derivative in any later positive-cost rule costs at most $\mathcal L n^j$ and also saves a power. Expanding a remaining fixed root word costs $O(1)$ at every fixed order. These savings are relative to the total budget $n^{2j-1}$ at order $j$. Zeroth-order contractions and smoothing do not increase it.

Thus terms of coefficient size potentially exceeding $\mathcal L n^4$ at third order arise only from $R_{h_x}$ with two other raw root rows, followed by two order-one $R$ replacements and otherwise only zero-cost steps. Terms with four or more final factors already suffice by (10). To end at degree two these exceptional terms require two scalar incidence contractions, since each $R$ adds one factor to the initial three.

Here are the absolute kernel details for the saving in these terms. Think of each $R$ as creating two new point slots, discarding its input. Divide the absolute coefficients of the first such operation by $n$ and the other two by $n^2$. For fixed input the resulting mass is at most $\mathcal L$. Each of the two new slots has single-point marginal mass at most $\mathcal L/n$. For a tree link expanded by peeling this follows by counting at most a bounded number of occurrences of a prescribed face instead of $C s$ occurrences of arbitrary faces, $s=1+|z|$ about the tree root. For the $q$ terms on the first row the remaining weighted sum is bounded by
\[
 \frac Cn\left(1+\sum_{s\le Cn}s^3 s^{-5}s+n^{-5}n^5\right)
 \le C(1+\log n)/n.
\]
For $Xq'v$ on that row, fixing the tree slot leaves $n^{-1}\sum_s C s^3 s^{-4}$, and fixing the explicit $X$ leaves at most $C s^{-4}s/n$ at its location. For the other two operations use $\|dv\|_1+\|r\|_1\le C(1+\log n)$, $\|v\|_1\le Cn$, $\|v\|_\infty\le C$ and at most $Cn$ terms in any tree slot. These prove the same marginal bounds, including a fixed input face's $q^\circ$. If **both** slots of one operation are paired with each other, the same gain holds after weighting by the incidence kernel. In a product of two tree slots fix the location of the word and the second slot, then sum the kernel on the first strip at cost $C$ instead of $Cs$. In $Xq'v$ use the strip with the explicit $X$ held fixed. The bounds just given apply. The local root term of the first operation costs only $C/n$ to begin with.

Indeed the absolute incidence kernel between raw slots is bounded by $C(1+|z-z'|)^{-4}$ with total mass $O(\log(2n))$ in the ball by (16). A contraction against a previously smoothed slot costs $O(n^{-4}\log(2n))$. Of the two contractions at least one uses a created slot, since only two original slots remain after the first $R$. If its two slots have different birth steps use the marginal bound at the later step with the earlier position fixed. Subsequent operations can be summed out first at their uniform mass bounds, discarding other scalar contractions by their sup bounds. The selected slot cannot have been replaced before its contraction. If the birth steps agree use the same-operation estimate above. The elimination order can be fixed by slot labels, independently of the positions. This proves the extra $n^{-1}$ up to logarithms. The centered quadratic term therefore costs at most $\mathcal L n^4 n^{-4}$ before the factor $g^3$. This proves the assertion.

### 14.2 First consequence

**PROVED on paper.** Provided the finite inequalities (67) are used as above, the specific determinant (176) in its **unnormalized** version has an **upper exit** in the state of §2. Already the estimates of §11.1 suffice for the following uniform result, where $\gamma_+=1/6+1/60000$:
\[
 \begin{split}
 P_n^{\rm old}-G_n^{\rm old}
    &=(c_{\rm old}+o(1))\,t^{-1} n^{-10},\\
 1/6-1/120000&<\alpha\le\beta<\gamma_+,\qquad
                        t^\alpha\le n\le t^\beta.             \tag{69}
 \end{split}
\]
To see this, keep through order seven. The degree is at most ten. The averaging proof of §11.1 works through moment $22=2\cdot11$ by interpolating the quadratic error between 2 and 60 instead of 2 and 36. The interpolation weight of the 2-norm is $(1/22-1/60)/(1/2-1/60)>1/30$. All other bounds there hold for this fixed moment. Thus by (51), §14.1, parity at even orders and the geometric factor $g n^2$, the centered representative after $H_{\rm old}+gQ_{\rm old}^\sharp$ costs at most
\[
       \mathcal L (g^2 n^{-3}+g^3+g^4 n+g^5 n^5+g^8 n^{15}).   \tag{70}
\]
Here the fourth order uses at least three slots, the fifth and later retained orders at least two. Write $\sigma=n^{-8}+g n^{-5}$. Multiplying (70) by $\mathcal L\sigma$ and dividing by $g^2 n^{-10}$ gives, apart from logs, the sums of the two rows
\[
 \begin{array}{ccccc}
 n^{-1}&g n^2&g^2 n^3&g^3 n^7&g^6 n^{17}\\
 g n^2&g^2 n^5&g^3 n^6&g^4 n^{10}&g^7 n^{20}.
 \end{array}
\]
All vanish with a strict power margin in (69), so the quadratic error from (70) also suffices. The two leading terms have normalized coefficient mass at most $\mathcal L\sigma$ as proved in §11.2. The comparison cost after division is at most $\mathcal L(t^{1-2\gamma_+}n^{-4}+n^2 t^{-2\gamma_+})$. It vanishes in precisely the indicated strict range. Undo the Gaussian replacements as in (58) and apply (62), (68). This proves (69).

Put $x^{\rm old}_n=(c_{\rm old}/A_{\rm old}) n^6/t$. Uniformly there,
\[
 \frac{P_{2n}^{\rm old}/P_n^{\rm old}}{G_{2n}^{\rm old}/G_n^{\rm old}}-1
           =(63+o(1))\frac{x^{\rm old}_n}{1+x^{\rm old}_n},
 \qquad n^{\rm old}_{\rm exit}\sim
        \left(\frac{A_{\rm old} t}{62 c_{\rm old}}\right)^{1/6}.       \tag{71}
\]
Indeed the relative pair increments have leading parts $x^{\rm old}_n,64x^{\rm old}_n$. The increasing limit $(1+64x)/(1+x)$ reaches two at $x=1/62$. The free ratio tends to $2^{-16}$ with error $O(n^{-1})$ by §9.1 and §5.1, negligible even compared with the small excess here. Combine (69) with §9.4 on overlapping powers and use the first-integer argument of (41), starting at any sufficiently large fixed delay. For bounded $x^{\rm old}_n$ the excess increases on doubling, its increment asymptotic to $63^2 x^{\rm old}_n/((1+x^{\rm old}_n)(1+64x^{\rm old}_n))$. The sum of the log excesses from a starting power below $1/6$ to the last doubling at or below $t^\beta$ for $\beta>1/6$ is $(6\beta-1)\log t+O(1)$, by the same telescoping proof as §6. This answers the signed question left in §12. The continuum issue there remains.

## 15. A larger interval from the equations inside the moments

**PROVED.** For every fixed $0<\beta<1/4$, all fixed finite moments in (10) are bounded there for $4\le N\le t^\beta$. For any fixed product of normalized averages as in (11), including invariant products at separate nearby roots, the error on this range is bounded by
\[
                           \mathcal L \sqrt g\, N .            \tag{72}
\]
This argument uses only the original tree. It avoids the progressively smaller power gains of §§8 and 11. The point is to do the elimination of a *vector error* while retaining the moment against which it is tested. A constant cannot survive that elimination. A derivative that reaches the test has a separate small bound.

### 15.1 A weak estimate for vector errors

Work first with scale $B$, radius $C_0 B$ about a tree root and possibly a larger working radius $C_1 D$ with $B\le D$, $D\le C t^\lambda$ for some fixed $\lambda<1/4$. Constants such as $C_0,C_1$ may be enlarged a fixed number of times. Put $\epsilon=gD^2$. In addition to lower-corner framed faces allow an average of faces read from another corner, always using the tree path to that corner and then a cyclic traversal of the unit face. Averages use real deterministic coefficients bounded by $C B^{-4}$. Let $U_p(B,C_0)$ be the supremum of their component $L^p$ norms with coefficient bound $B^{-4}$, over locations within $C_0B$ of the root, orientations, corners, roots and orders. A bounded sum of such tests changes constants only. Initially $U_p\le\mathcal L$ by (2).

For a fixed component $F$ of such a sum, $a=\|F\|_p$, take even $p\ge 2$. Let $E$ be the same component of an equivariant vector error in the lower-corner tree, consisting of positive orders $g^j$, with degrees bounded at each order and coefficient sums $\le\mathcal L D^{2j}$ before the factor $g^j$, retained to any needed fixed order, with $L^q$ tails $\le\mathcal L\epsilon^j$ starting at order $j$ in every fixed norm. The following inequality holds with arbitrarily large fixed $M$, some fixed $P\ge p$, and enlarged $C_2$:
\[
 \begin{split}
 |\mathbb E E F^{p-1}|\le \mathcal L\big[
   (\epsilon U+t^{-M})a^{p-1}
       +\epsilon(B^{-4}+g U)a^{p-2}\big],
 \qquad U=U_P(B,C_2).                                         \tag{73}
 \end{split}
\]
As usual fix all power margins before choosing the order. The $P,C_2$ can depend on these choices and on $p,C_0$.

Here is the proof. Smooth raw factors in $E$ by the point algorithm following (22), with cutoff radius $B$. All new point slots lie within $C_1 D+O(B)$ of the root per step. For using $U$ at distance $O(D)$ rather than $O(B)$ there is a detail: in (73) take $U$ to include **all centres within $C_2 D$** of the root, with support of each average in a ball of radius $C_2 B$ about its centre. The same convention applies to $F$, and will be maintained in the iteration below. More precisely write $U_p(B,D,C_0)$ for this enlarged supremum. For tests away from the root the tree path has length $O(D)$ but still at most four straight segments. This is the only enlargement needed.

The bounds in §4.2 apply with $D$ in place of $n$ since $\|v_{\rm point}\|_1\le CB$, $\|dv_{\rm point}\|_1\le C(1+\log B)$ and all framed edges have peeling length $O(D)$. Every positive increment $j$ costs at most $\mathcal L\epsilon^j$ and a zeroth-order step has bounded cost. Stop a branch **immediately** if a derivative hits an exterior factor $F$ (here exterior means outside the polynomial being eliminated, even on overlapping links). Otherwise continue to smoothed slots, cutting off at a fixed order large enough that all the raw tails cost at most $\mathcal L t^{-M}$. The number of steps is bounded by degree and order as in §4.3. Terms reaching only smoothed slots still form an equivariant vector, since the internal rules commute with colour rotations and the slots are chosen in fixed order. Thus the total constant is zero. Each remaining monomial has at least one average at scale $B$. Hölder with $P$ large and (2) on the other factors bounds its $L^p$ norm by $\mathcal L U$. This gives the first term of (73).

For the stopped terms, with a point kernel $v$ and any of the allowed $F$,
\[
                 \|D_vF\|_{p}\le
                   \mathcal L(B^{-4}+g U).                   \tag{74}
\]
The derivative on the face edges costs at most $CB^{-4}(1+\log B)$ by (16), if its incidence and correction are estimated separately: the incidence uses $|dv|$, and the correction costs at most $\mathcal L B^{-4}g D\|v\|_1$ by (3) and the insertion formula. This is within the bound since $gDB\le\epsilon$. This applies to a different base corner as well since the incidence is unchanged and only a bounded number of edges enter. On the path to that corner the infinitesimal rotations in the tree are exactly $g$ times the deterministic signed sums of $v$ on its edges, since the tree links are identity. The sums are bounded by $C$ from the inverse cube along each of the four segments. Consequently that part of the derivative is $g$ times a bounded combination of new allowed averages, with the same corner convention. No random rotation is pulled out of an average here. Hölder with the remaining bounded-degree raw factors, $F^{p-2}$ and (74) gives the second term of (73), since $1/p+1/p+(p-2)/p=1$. Enlarging the moment index for (74) if needed does not affect the argument. This proves (73).

Examples of admissible $E$ include the positive-order remainder in the first line of (17) after leaving $(r_f,X)$ and $D_v S$ exact, summed for any tests of bounded coefficient mass. Another example is the difference between the same face average in two trees after joining their roots by one path, or between two corners. To check this, in the first tree the path mismatch is a product of $O(D)$ framed links. Each is a product of $O(D)$ framed faces by peeling. Expand its conjugation on the scaled face using §4.2 with $O(D^2)$ letters. A common rotation used in joining the roots is included in that word. This produces precisely positive-order equivariant errors of the indicated size, even if letters repeat. The same argument works term by term for multiple nearby roots, with a bound on the sum of the absolute weights.

### 15.2 Closing the estimate by reflection

Choose $\lambda_0<1/4$, $4\le B\le C t^{\lambda_0}$, and $D=\lceil B t^\delta\rceil$ for fixed $\delta>0$ with $\lambda_0+\delta<1/4$. We claim
\[
 U_p(B,D,C_0)\le
       \mathcal L\{B^{-2}+\epsilon^{1/2}U_P(B,D,C_2)\}.        \tag{75}
\]
It suffices to prove this for $p=2h$ with $h$ odd, arbitrarily large. Increase $P$ also to such an index.

First take a lower-corner component $F=(X,f)$ of a fixed $k$th long difference of a translate of $r_B$ in a tree rooted at its centre with the differenced direction first, as in §3.2. The arrays $v=d^*Df,w=dDf$ here use the **inverse Laplacian** denoted by $D$ in §3.2, distinct from the working length. Cut them off at a small fixed fraction of the working length. By the tail calculation of §8.2, $f=dv+d^*w+e$ with $\|e\|_1\le C_k(B/D)^k\le C_k t^{-M}$ by taking $k$ large, $\|v\|_1+\|w\|_1\le C_k B$, $\|v\|_\infty+\|w\|_\infty\le C_k B^{-3}$. Also $\|dv\|_1\le C_k(1+\log B)$ by the derivative kernel bound in the near region and the differenced tail outside. On the support of $f$ the full projected incidence is unchanged. The corresponding compact identity is
\[
                        F=D_v S+ E+O_{L^q}(\mathcal L t^{-M}).
\]
Indeed use $(f-e-dv,dA)=0$ with the cochain $A$ of §3.1 since $d^*(f-e-dv)=0$, then expand $X-dA$ and $D_v S-(X,dv)$ as in (17). The $|f-e|+|dv|$ bound costs at most logarithms times $D^{j+1}$ at order $j\ge1$, and the generator correction costs at most $\mathcal L B D^j$. These fit (73). The $e$ term pairs directly with $X$.

Test against $F^{p-1}$. The action derivative gives the deterministic incidence $O(B^{-4})$ plus an error at most $\mathcal L g D B^{-3}\le\mathcal L B^{-4}$ in each fixed norm, from the pointwise insertion and tree path bounds since $gDB\le\epsilon$. Thus (73) implies
\[
 a^p\le\mathcal L\{(\epsilon U+t^{-M})a^{p-1}
                +(B^{-4}+\epsilon g U)a^{p-2}\}.
\]
This implies (75) for these $F$, since $\sqrt{\epsilon g U}\le(\epsilon U+g)/2$ and $g\le B^{-2}$. For the difference of the two corner choices in the symmetrization of §3.2 the same bound holds by (73) with $F$ itself the difference and $E=F$, with no action term. By the isometry and odd-tensor reflection argument of §§3.2–3.4 the symmetrized average has norm bounded by a constant times that of its $k$th long difference. Tree paths with the reflected direction first concatenate exactly under the long translations for **both** corner choices. The difference estimate and the estimate for the lower-corner long difference therefore bound the symmetrized average and hence the lower one by the right side of (75).

For a general lower-corner average near any of the allowed centres use $v=d^*(a_B*f)$ and $(r_B*f,X)$ as residual, with the corresponding formula (17). The deterministic incidence is $O(B^{-4})$ by the projection bound, the sup norm of $v$ is $O(B^{-3})$, and the path and incident error is again at most $\mathcal L g D B^{-3}$. Write the residual as a sum of centered-at-each-site $r_B$ averages with total absolute weights bounded, using a tree at that site with the chosen face direction first, rotated back by the path from the global root. Each vector norm satisfies the just-proved estimate. Replacing the local trees by the global one in this identity costs an error of type (73), as verified after (74). Thus Hölder against $F^{p-1}$ and the same quadratic inequality give (75). Other corners follow from (73) on the difference itself. This reasoning applies uniformly to all centres within $C_0 D$ of the global root. The additional constants in the supremum at the next step are independent of $t$.

Finally $\epsilon\le C t^{-\xi}$ for some fixed $\xi>0$. Iterate (75) a fixed number of times with successive larger moment indices and support constants, until the product of the small factors is $O(\mathcal L t^{-1})$. At that point (2) suffices. This proves (10) all the way to every strict power below $1/4$. In particular there is no circular use of an improved moment on an unbounded sequence of larger boxes.

### 15.3 Quantitative Gaussian comparison

For normalized averages of scale $N$ in a common tree near all the centres choose
\[
                       B=\lceil (N^2/g)^{1/4}\rceil .
\]
This lies below a fixed power strictly less than $1/4$ for $N\le t^\beta$, $\beta<1/4$. For this calculation take the working radius a fixed multiple of $B$. Apply (17) to the first unnormalized test with cutoff $B$. Its residual costs $\mathcal L B^{-2}$ by (75). In the action derivative normalize both slots by $N^2$. The incidence differs from the full projection by $O(N^2/B^2)$ by the $\ell^2$ bound on $r_B*f$. The derivative error is $\mathcal L g N^2$ by the calculation of §3.4 using $\|d^*(a_B*f)\|_\infty\le C/N$ and trees of length $O(N)$ at the differentiated tests.

For the vector error of this first test use the proof of (73) with the other normalized factors as tests, smoothing the error at scale $B$. With no derivative hitting them, the cost including the first normalization is $\mathcal L N^2 g B^2 B^{-2}$, up to arbitrarily small tails. On the first derivative hitting another normalized slot stop as before. Equation (74) at test scale $N$, with kernel cutoff $B$, gives $\mathcal L N^{-2}$ **after** that slot's normalization. Indeed the incidence is summed with the inverse fourth power on the test support, the path sum is bounded, and the incident correction is bounded by $\mathcal L g B^2 N^{-4}$ before normalization. The path contribution uses the now proved $N^{-2}$ average bound. The cost including the first normalization is therefore $\mathcal L g B^2$. The recursion of §3.3 gives total error $\mathcal L(N^2/B^2+g B^2)$, as claimed.

For separate trees let $A,B'$ be the same unnormalized vector average in two trees and $U$ the rotation along a common joining path from the first to the second. Then
\[
 \|A-U B'\|_2^2
     =\mathbb E A\cdot(A-U B')+\mathbb E B'\cdot(B'-U^{-1}A).
\]
Apply (73) with $p=2$ at scale and working length $N$ to each summand **in its own tree**. The difference is the admissible equivariant error described there. With the proved moment estimates this costs $\mathcal L g N^2 N^{-4}$ in total. Thus a normalized change costs $\mathcal L\sqrt g N$ in $L^2$. Common joining rotations cancel inside each invariant product. Telescoping the changes with Hölder on all other slots proves (72), also for reflected balls and bounded changes of base corner. No independence of the joining rotation and the field is assumed.

## 16. Following both signals up to every power below one quarter

### 16.1 Two powers in the quadratic terms

**PROVED.** For the old determinant at every fixed odd order $j\ge3$ the degree-two part after smoothing has coefficient mass
\[
                            \le\mathcal L n^{2j-3}.             \tag{76}
\]
Here the symbols in the result are the unnormalized smoothed point slots, as in (23). Take the fraction in the smoothing radius small enough for the fixed truncation order. The estimate strengthens §14.1 by one more power. To prove it we need to keep track of two contractions instead of just one.

Call a scalar incidence contraction a pairing. Treat a positive-cost operation as consuming its input slots and creating the raw slots in its output. Keep slot labels independent of locations. If a smoothed slot is reexpanded into point slots for a later operation, its location is summed with a kernel of bounded mass and sup norm $O(n^{-4})$. Such an extra displacement before a pairing only helps: convolution of the absolute incidence kernel with this kernel is bounded by $C n^{-4}\log(2n)$ uniformly. A slot that passes straight through a step retains its birth label. Zero-cost pairings consume two slots. All these statements refer to the algorithm of §4.3 and apply term by term to the bounded list of possible patterns, with sums over locations implicit.

Use the budget $n^{2j-1}$ of §9.2, ignoring logarithms. For an initial order $i$ the budget is $n^{2i-1}$ and for each later increment $i$ it is $n^{2i}$. We need two powers of saving. We detail every pattern which has fewer than two already.

* With no saving, the initial operation is the nonlocal part of $R_{h_x}$, followed by ordinary order-one point $R$ operations. The other two root words are still linear when brought into the raw algorithm. Call their slots the two original slots. The fixed $q^\circ_{h_x}$ term already saves one power and is treated below. All other created slots satisfy the one-pair bounds of §14.1. A pairing between the two original slots is zero: it identifies two indices of the same alternating tensor. This is true as long as neither has been consumed by any positive operation, even if one was smoothed, since its colour has not changed.
* For an ordinary order-one point $R$, if the **two** new slots are paired to two earlier positions, its normalized weight summed against these two kernels is $O(\mathcal L n^{-2})$ uniformly in the input and the earlier positions. In the terms with two tree links, each strip can be summed against its own kernel at cost $C$ and the outer weight has mass at most $\mathcal L$. For the $Xq'v$ term, the strip costs $C$ and the location of $X$ sums $|v|$ against the other kernel at cost at most $\mathcal L$ by the sup bound on $v$. Divide by $n^2$. This argument holds for coincident earlier positions as well. No such double bound is needed for the first $R_{h_x}$.
* In the no-saving case there are $j-1\ge2$ pairings to finish at degree two. Select two. Assign each to the later birth step of its endpoints, or to the common step if equal. Sum in reverse order of birth, discarding unselected pairing kernels by their sup bounds. A single assignment gives the one-power gain of §14.1, including for a pair born together. A double assignment to an ordinary point operation gives the preceding two-power bound. A double assignment to the first operation would use up both its new slots and both original slots. There would then be no input for **any** further positive operation, impossible for $j\ge3$. This gives the required two powers. In this summation it is essential that a selected endpoint survives unmodified to its pairing. If a descendant is used instead, it is the descendant's own birth step to which the rule applies.

It remains to handle patterns with exactly one saving before pairings. Only one further power is needed. The following list gives the size and the necessary contraction count.

1. An initial order-two nonlocal replacement of $h_x$ costs $\mathcal L n^2$, or an ordinary order-two point replacement costs $\mathcal L n^3$. The other operations are of the no-saving type. Their order-two output has three slots. Any assignment of **one** pairing to this output saves a further power, also for two of its own slots. In detail, in the terms from a fixed-length loop minus its linear link sum there are three strip letters with weight $|dv|+|r|$ or the input stencil. In the action term there are two strip letters and one explicit $X$ with weight $|v|$. These descriptions follow by the degree count in §4.2, with a strip letter a factor from the face product for a link. Terms using two powers of one letter from the real-part expansion already save a strip sum. Otherwise drop ordering restrictions after taking absolute values. A kernel on a strip saves a factor of its length bound, also when its partner is in the same product by holding that partner fixed. For an ordinary point, the three-strip cost thus becomes $\mathcal L n^2$ and the action cost at most $\mathcal L n^2$, using $\|v\|_1\le Cn$ or summing $|v|$ against the pairing kernel for a paired explicit $X$. For the first row use the unit shell sums with $s=1+|z|$. After one strip saving they cost at most
\[
    C\left(1+n^{-5} n^4 n^2+
           \sum_{s\le Cn}s^3(s^{-5}s^2+s^{-4}s)\right)
                      \le C' n(1+\log n).
\]
For a paired explicit $X$ use $\sup_s s^{-4}s^2\le1$ times the kernel mass $O(\log(2n))$. Thus here too one assignment suffices. All operations increase degree by their cost in this case, so there are $(j+1)/2$ pairings, with the direct original-original pairing zero.
2. A later positive derivative of order one costs at most $\mathcal L n$. It consumes two slots and creates one. Its path term costs only $O(1)$ in coefficient mass since a point kernel has bounded sum on every tree path, giving the second saving already. The incident term at order one has a single strip letter by the first-order generator formula on a face. The weight on that strip is bounded by $C$ at fixed inputs. Thus a pairing assigned to the created slot saves the required power. The total number of pairings is $(j-1)/2\ge1$, and the two original slots still cannot be paired directly.
3. An initial fixed quadratic $q^\circ_{h_x}$ leaves four local slots. An initial order-one root derivative leaves two local slots. A positive replacement on the second or third initial row with the previous residuals present costs at most $\mathcal L$ at order one and leaves at most four slots. In these cases we may regard all initial slots as arbitrary, using only the coefficient mass bound. All later operations are ordinary order-one $R$ steps. With four initial slots we need $(j+1)/2\ge2$ pairings. At least one initial slot must be consumed by a later positive operation, leaving at most three of the four available for direct pairing. With two initial slots the same argument leaves at most one available and $(j-1)/2\ge1$ pairings are needed. Thus some pairing is assigned to a later birth. This supplies the last saving.

For exhaustion, an initial nonlocal order $i$ costs $\mathcal L n^i$ on the first row and $\mathcal L n^{i-1}$ on either subsequent row including previous residuals. A subsequent initial derivative on a residual has the extra residual mass and a bounded path sum at order one, with the higher incident powers bounded as in §4.2. Root derivatives and additional fixed root-word expansions have bounded costs. Ordinary point increments cost $\mathcal L n^{i+1}$ or, for a derivative, $\mathcal L n^i$. Thus any omitted pattern already has the two powers. This proves (76).

### 16.2 The long signed interval

**PROVED.** For every fixed
\[
                         3/20<\alpha\le\beta<1/4               \tag{77}
\]
the original determinant satisfies (69) and (71), including the comparison to $2^{-16}$, uniformly on $t^\alpha\le n\le t^\beta$. Both the free-plus-slower-power asymptotic and the energy conclusion below apply down to any diverging delay in this upper range.

Indeed truncate before a sufficiently high fixed order $J$ depending on $\beta$. With $\sigma=n^{-8}+g n^{-5}$ the centered representative error after $H_{\rm old}+gQ_{\rm old}^\sharp$ is at most
\[
             \mathcal L\{g^2 n^{-3}+g^3 n^{-1}
                                    +g^J n^{2J-1}\}.           \tag{78}
\]
Even positive orders have at least three slots by parity and invariance. Odd orders from three on use (76) for two slots and the original budget for four or more. This proves (78) by (10), (75) and $g n^2=o(1)$. The raw tail divided by any required fixed inverse power of $t$ can be made negligible since $g n^2\le t^{-1/2+2\beta}$. All moments and lengths of elimination branches remain fixed once $\beta$ is fixed. The argument uses smaller fixed support fractions for larger $J$. The leading constant in (62) is independent of that fraction by (59)–(61).

Multiply (78) by $\mathcal L\sigma$ and divide by $g^2 n^{-10}$. The first two terms cost at most $\mathcal L(n^{-1}+g n^2+g n+g^2 n^4)$. These vanish. Use (72) on the normalized coefficients from §11.2. The comparison error divided by the same target is bounded by
\[
                      \mathcal L(t^{3/4} n^{-5}+t^{-1/4}n).
\]
This vanishes in (77), proving (69). Also $n^{-1}=o(x_n^{\rm old}/(1+x_n^{\rm old}))$ there, so all the ratio statements of (71) follow. For smaller delays use §9.4 on the overlap. In particular
\[
 \boxed{\displaystyle P_n^{\rm old}
     = A_{\rm old} n^{-16}+c_{\rm old} t^{-1}n^{-10}
                      +o(n^{-16}+t^{-1}n^{-10}) .}            \tag{79}
\]
The signed cumulative log excess from below $t^{1/6}$ in (77) to the last doubling at or below $t^\beta$, $1/6<\beta<1/4$, is $(6\beta-1)\log t+O(1)$. Every term is positive for large $t$. The limiting ratio beyond crossover in this interval is $2^{-10}$.

For (1) the same extension to **every $\beta<1/4$** holds in (14), (39), (40) with the previous lower restriction $\alpha>1/9$. To see this it suffices to extend from $n\ge t^{1/7}$. There $s_n\le Cg n^{-4}$, (72) gives relative error $o(1)$ and the positive orders from two on cost at most $\mathcal L g^2 n^{-2}=o(g n^{-4})$ in the representative by the same geometric bound, with an arbitrarily small raw tail. This proves the extension. The log sum there can grow as $(8\beta-1)\log t+O(1)$.

**PROVED · spectrum at the old exit.** For the original determinant reuse the positive spectral measure of §3 with $m=1$. For $n\to\infty$, $n\le t^\beta$, $\beta<1/4$ and $x_n^{\rm old}\to x$ in $[0,\infty]$, the probabilities of §10.1 converge to
\[
                \frac{\Gamma(16,2)+x\,\Gamma(10,2)}{1+x}.      \tag{80}
\]
This follows directly from (79) by the moment proof of (53). At first exit the slow weight is $1/63$. The strictly positive support has infimum $o(t^{-\beta})$ in lattice units for each such positive $\beta$, by §11.3. The same extension holds for (53) and that support bound for (1). In particular neither first exit has a limiting positive threshold in these units. This is a statement about the displayed spectral experiments on polynomial scales. It neither supplies nor contradicts a gap in a continuum theory with a different physical scale.

## 17. Including the actual state of row 2754

**PROVED.** No equality of thermodynamic limits is needed. The estimates through §16 hold uniformly in **every translation-invariant Wilson Gibbs state on the full lattice that is invariant and reflection positive on link functions in coordinate site planes**. For a vanishing mean of the old determinant also require the $x,u$ interchange. Otherwise use its centered pair. In particular (69), (71), (77), (79) and (80) apply to the two-stage limits of 2754 §33 on $\mathbb Z^4$, with no choice of subsequence based on the delay.

To prove the extension, mark a single unit cube by $\exp[t(1-\operatorname{Re}U_p)/8]$ as in §3. In infinite volume double the marked box across its outer site plane each time, using reflection Cauchy–Schwarz against one. After doubling each direction to length $L$ a power of two, the one-mark expectation is at most the $1/L^4$ power of the expectation of the product. Now condition on the exterior of all links internal to the closed box. In the conditional numerator all marked charges are paid by the internal action, since any one face is used at most four times. The remaining factors are at most one in the convention of §2. In the conditional denominator restrict all internal links to the radius-$g$ ball. Interior plaquettes then cost at most a constant each, and the $O(L^3)$ plaquettes involving exterior links cost at most $2t$ each. The denominator is at least $\exp[-C L^4(1+\log t)-CtL^3]$ uniformly in the conditioning. Take $L\to\infty$ at fixed $t$ before using the resulting tail bound. This proves (2) with no finite-volume assumption. The other inputs of the moment and elimination proofs are the finite-set Gibbs identity, stationarity, and site reflection on all colour components. The permutation arguments in (28)–(38), (50), (59)–(66) concern deterministic words and the Gaussian kernel. Only the stated zero mean used a further symmetry of the actual state. This proves the extension.

For precision here is a derivation that the state in question qualifies. Fix transverse $y,z$ periods even and at least four. On the two infinite $u,x$ axes give a face with projected centre $w$ the coupling $t f_L(w)$, where $f_L$ equals one up to radius one, equals $1-\log |w|/\log L$ from radius one to $L$, and zero beyond. This is a finite density relative to product Haar. It is invariant under $x,u$ interchange and coordinate reflections at zero. For each coordinate site reflection there, given the plane links the halves have reflected product densities, using both fixed planes in a periodic direction. This proves the needed positivity including open colour components.

For each grid of projected centres the sum of absolute values of the **two-dimensional Laplacian** of $f_L$ is $O(1/\log L)$. On the bounded inner region every difference is of that size. The outer annulus of width four has $O(L)$ points with first differences $O(1/(L\log L))$. Elsewhere in the support the second derivatives of the logarithm cancel in the Laplacian, and Taylor remainders are $O(|w|^{-4}/\log L)$ by homogeneity of fourth derivatives. This proves the sum. With density $p$ and four unit translates $p_e$, the sum of their relative entropies from $p$ is bounded by $Ct|\Lambda_{yz}|/\log L$: subtract the log densities, whose normalizers agree by translation, sum the four differences **before** taking absolute values and use $|\operatorname{Re}U_p|\le1$. Each entropy is nonnegative by Jensen, and $\int\sqrt{p p_e}\ge\exp[-\tfrac12\int p\log(p/p_e)]$ by Jensen again. Hence $\int|p-p_e|\to0$ by Cauchy–Schwarz on the difference and sum of square roots. All first-stage limits as $L\to\infty$ are stationary. They inherit the reflections at zero, thus also their translates. On any fixed finite link set the conditional Gibbs integrals converge uniformly in exterior links because the incident couplings converge, the groups are compact and the normalizations are bounded away from zero. Testing against continuous exterior functions proves the homogeneous conditional identity, extended by measure uniqueness. Now send both periods to infinity by local subsequences. Compactness gives the limits and the same identities hold once every tested neighbourhood embeds. This proves all the required hypotheses directly. No diagonal or half-integer positivity is needed for this use of that construction.

Thus the upper exit in (71) is for the specific unnormalized three-word reading in its originally proposed state as well. The factor $g^{-3}$ cancels in the ratio. No claim about the version divided by the length of the cross product is made.

## 18. Removing the contaminant of the original reading

**PROVED.** The leading difference in (79) can be removed by subtracting **one fixed local quadratic reading** with coefficients computed from the action. On each power interval ending strictly below $t^{3/14}$ this recovers the original faster correlation, including after the exit. We prove this on the Wilson law in §17. The proof requires control of a small difference of correlated readings, beyond the individual leading asymptotics.

### 18.1 The local counterterm

For $j=y,z$ let $Y_1^{(j)}$ be the linear curvature from (63) with $P_j=(r_x^2-r_u^2)H/2$ in place of $P_z$. In both tests keep $(Y_0)_{yz}=H$ with $|H|=1$. Define
\[
 b_j=\tfrac12\mathcal D(Y_0,Y_1^{(j)}),\qquad
 b_z=-4I,\qquad
 \mathcal D(F,\partial F)=
 F_{yz}\cdot\sum_{j=y,z} b_j(\partial_x F_{xj}-\partial_u F_{uj}).       \tag{81}
\]
The last equality holds on closed, coclosed affine inputs, the only ones needed. Indeed in (60) the unpaired last row is proportional to $F_{yz}$ on constants. The response of $h_x,h_u$ to constants vanishes. In the other two terms the unpaired row vanishes on constants and the response of $h_i,b$ to constants can involve only $F_{yz}$ by $x,u$ signs. The resulting derivative factor is even under each of those reflections and odd under their interchange. To have even signs a derivative with index $x$ or $u$ must repeat that index of the curvature and avoid the other. With derivative $y,z$ only the $yz$ component is allowed and its coefficient is killed by interchange. This leaves precisely the two differences in (81). These symmetry operations on (60) are legitimate by the primitive independence in §13.2. Equivalently one may average the linear functional on all affine arrays over these signed permutations with the required character to obtain a symmetric extension from the Maxwell subspace. The two test jets evaluate the two differences as twice the corresponding coordinate vectors. Colour contraction gives the dot product. In particular both $b_j$ are fixed absolutely convergent lattice sums specified by (28), (50), (60), with no fit to correlations.

Use the clover of §2 on any coordinate pair, including temporal faces. Write $\delta_i=(T_i-T_i^{-1})/2$ with **covariant** shifts in direction $i$. Set
\[
       L_5=B_{yz}\cdot\sum_{j=y,z}b_j(\delta_x B_{xj}-\delta_u B_{uj}),
       \qquad J_{\rm sub}=J_{\rm old}-g L_5.                  \tag{82}
\]
Both are time even and interchange odd. Write $L_5^0(Y)$ for its linear-face quadratic polynomial (identity transports). It agrees with (81) on affine fields, since clover averaging gives the face-centred affine value at the vertex. The following statements hold uniformly for $n\to\infty,\ n\le t^\beta,\ \beta<3/14$:
\[
 \begin{split}
    \operatorname{Cov}(J_{\rm sub},J_{\rm sub})
                      &=(1+o(1))G_n^{\rm old},\\
    \operatorname{Cov}(L_5,L_5)&=(c_{\rm old}+o(1))n^{-10},\\
    \operatorname{Cov}(J_{\rm sub},L_5)&=o(n^{-13}).           \tag{83}
 \end{split}
\]
As always these are centered pairs at distance $2n$. In particular for $n/t^{1/6}\to\infty$ in this interval the delayed overlap of the original $J_{\rm old}$ and $L_5$ tends to $+1$. These assertions do not require that the numerical value of $b_y$ be known in decimal form.

### 18.2 Projecting the two slots onto actual solutions of the free equations

Here we use a finite projection only as an intermediate operation in an identity against exterior tests. In a cubical complex of side $l$ comparable with $n$, with room between the original smoothing supports and its boundary, use counting inner products. Take the orthogonal projection $\mathsf H$ of face arrays onto the complement of the following two mutually orthogonal spaces:
* curls $dv$ of edge arrays with tangential boundary edges zero,
* boundaries $d^*w$ of arbitrary arrays of three-cells in the complex.

The arrays in the definitions are extended by zero. The stated boundary condition makes $dv$ vanish outside the complex. A boundary of three-cells uses only their own faces. The spaces are orthogonal by $d^2=0$, and $\mathsf H$ has closed and coclosed outputs in the interior. For $f$ supported in the complex write
\[
     f-\mathsf H f=dv+d^*w,\qquad
             \|v\|_2+\|w\|_2\le C l\|f\|_2.                  \tag{84}
\]
To see the bound use the difference complexes of an interval with vertices $0,\ldots,l$. With all vertices allowed the kernel on vertices is constant and the sum of squared deviations from the mean is at most $C l^2$ times the sum of squared edge differences by telescoping and Cauchy–Schwarz. With endpoint values zero the same inequality follows by telescoping from zero. Thus all positive singular values of both difference matrices are at least $c/l$. In the tensor product of four such complexes the Laplacian is the sum of the four one-dimensional Laplacians since the alternating exterior signs cancel mixed terms. This uses all vertices for the unrestricted complex and only interior vertices in each vertex factor for the relative one, giving exactly the zero tangential condition. Diagonalize each one-dimensional Laplacian, whose positive edge eigenvalues are the same as on vertices. The smallest positive product Laplacian eigenvalue is at least $c^2/l^2$. On the orthogonal complement of the kernel of a differential, the preceding adjoint vanishes and the Laplacian is the squared differential there. The corresponding assertion holds for an adjoint. Take the minimum-norm preimages on the two orthogonal ranges. This proves (84).

Choose smaller fixed smoothing fractions as needed so that the ball for (59), thickened by the support of $r_R$, is in the inner part of this complex. Use a further scalar kernel $r_{l'}$ as in §3.2 with $l'$ another small fixed fraction of $n$. Everything including the extra point eliminations below fits strictly inside the exterior-test ball, by fixing the number of orders first and then choosing the fractions. For any real average test $f$ at scale $n$ supported in the complex, the replacement
\[
       (f,X)\quad\longmapsto\quad
       (f,\mathsf H(r_{l'}*X))                                \tag{85}
\]
has an exact test displacement $dV+d^*W$, with
\[
  V=d^*(a_{l'}*f)+r_{l'}*v,\qquad
  W=d(a_{l'}*f)+r_{l'}*w,\qquad
  \|V\|_\infty+\|W\|_\infty\le C n^{-3},\quad
  \|V\|_1+\|W\|_1\le Cn.
\]
Indeed $r_{l'}$ is even and commutes with differences, so this follows from (84) and $1-r_{l'}=\Delta a_{l'}$ in convolution notation. For the sup bounds use $\|f\|_2\le Cn^{-2}$, $\|r_{l'}\|_2\le C n^{-2}$ and Cauchy–Schwarz on the projected pieces, and (8) for the other pieces. Each of $dV,d^*W$ has bounded absolute mass by the $\ell^2$ estimate on the projected pieces and the Fourier projection bound on the other pieces, followed by Cauchy–Schwarz on the support. The new test $r_{l'}*(\mathsf H f)$ is again an average by the same $\ell^2$ bounds. These facts avoid any regularity assumption on the projection near the box boundary.

In a **centered invariant quadratic** of two averages at scale $n$, replacing either slot by (85) costs at most
\[
                \mathcal L(g n^{-4}+g^2+g^J n^{2J})           \tag{86}
\]
in a representative in every fixed $L^p$, with $J$ arbitrarily large and fixed. In fact use $d^*(dV+d^*W-dV)=0$ in the argument of (17) to remove the displacement. Its action derivative on the other test gives a scalar at zero order, removed by centering. All other terms have the same budgets $n^{2j}$ as ordinary rows by the bounds on $dV,d^*W,V$ and §4.2. The derivative on the other slot fits those budgets by the point rule and its bounded test mass. Smooth the raw factors as before. At order one the degree is odd and there is no invariant linear term, so there are at least three slots, costing $n^{-6}$ up to logs. At higher orders there are at least two slots after centering. Sum using $g n^2=o(1)$. This proves (86), including the error from changing two slots successively.

### 18.3 Computing the small difference

Set $\bar X=r_R*X$. The centered first-order representative from §9.3 differs from $[\mathcal B_{Q_{\rm old}}(\bar X)]$ by at most $\mathcal L n^{-7}$ in every fixed norm, by (44) with the raw coefficient norm of §9.2. Both this quadratic form and $L_5^0(\bar X)$ have representations by invariant products of two averages at scale $n$ with coefficient sum $\le\mathcal L/n$. For the former this is the deterministic translation-difference expansion in §11.2, before multiplying each slot by $n^2$. For the latter move the one difference to the kernel. Thus (86) can be applied to their difference at cost
\[
                   \mathcal L(g n^{-5}+g^2 n^{-1}+g^J n^{2J-1}).
\]
After these replacements the common input to the two quadratics is exactly
\[
                    Y=r_R*\mathsf H(r_{l'}*X).
\]
In the inner region this is closed and coclosed, since convolution commutes with both equations away from the boundary. Each fixed $k$th difference is $O_{L^p}(\mathcal L n^{-2-k})$ there. Indeed move the differences to $r_R$ before applying (85) and use (10) on the resulting test. Consequently (61) and (81) give
\[
       \|\mathcal B_{Q_{\rm old}}(Y)-L_5^0(Y)\|_p
                                      \le\mathcal L n^{-6}.
\]
For this application one can take Taylor differences at the nearest face centre of each component. Discrete Taylor remainders follow by two telescopings, with the half-site offsets included in the constant part. These affine jets obey the continuum Maxwell equations up to $O_{L^p}(\mathcal L n^{-4})$ because the actual equations involve the first differences at bounded offsets. Project the derivatives onto the kernel of the finite linear system of Maxwell constraints, changing them by at most that error by the fixed finite-dimensional inverse on the kernel complement. The resulting jets obey the discrete affine equations exactly. The proof of (61) now applies term by term with Hölder on the two random inputs, using the uniform moment bound on each Taylor remainder **before** summing the absolute shell bounds. No random supremum over the box is needed. The local stencil agrees on these jets by (81)–(82).

To relate this to the actual $L_5$, eliminate its differentiated row first. The zeroth-order result after centering is $[L_5^0(\bar X)]$. At positive order $j$ the coefficient bound is $\mathcal L n^{2j-1}$ by the one-difference estimate of §9.2, including the residual preceding the second row. Parity at order one and centering at all orders give the same error $\mathcal L(g n^{-5}+g^2 n^{-1}+g^J n^{2J-1})$ as above. Finally the order-two term of $J_{\rm old}$ in (78) can be bounded by $\mathcal L g^2 n^{-4}$. Indeed a degree-three term at order two needs only **one** power saved against the budget. In a full-cost pattern the two $R$ operations give degree five and there must be one incidence pairing to reach three. The two original slots cannot be paired with one another, so §14.1 gives that saving. All cheaper patterns already have it, and degree five suffices without a saving. The even orders starting at four cost at most $\mathcal L g^4 n$ together, within $\mathcal L g^3 n^{-1}$.

Combining these facts and taking $J$ sufficiently large yields
\[
 [J_{\rm sub}]\equiv [H_{\rm old}]+
              O_{L^p}\big(\mathcal L(g n^{-6}+g^2 n^{-4}+g^3 n^{-1})\big)
                                                                    \tag{87}
\]
with negligible raw tails absorbed. After division by $n^{-8}$ these costs are $\mathcal L(g n^2+g^2 n^4+g^3 n^7)=o(1)$ for $\beta<3/14$. The error for $L_5$ itself is $o(n^{-5})$. Its leading representative has normalized coefficient sum $O(n^{-5})$, while that of $H_{\rm old}$ is $O(n^{-8})$. Apply (72) to the two leading representatives at disjoint ends. Undo the Gaussian elimination, which for the quadratic has only a constant internal contraction. The Gaussian cross term is zero by odd degree. The leading quadratic pair has limit $c_{\rm old}$ after scaling by $n^{10}$ by (81) and the wave proof of (62), or by the differentiated kernel limit in §5.1. This proves (83), including control of the smaller signal **after** subtraction. For fixed delays the term multiplied by $g$ vanishes in the limit by (2), so the subtracted ratio stays in the free band from a sufficiently large fixed delay through this power range.

## 19. Transporting the subtraction through the full interval

**PROVED.** The restriction $\beta<3/14$ in (83) can be relaxed to **every fixed $\beta<1/4$**. The expensive third-order error in (87) need only be paid at the crossover. At later scales transport the first-order response instead of expanding again from the point source. This is useful because the first-order calculation (59) composes exactly on the Maxwell subspace.

### 19.1 A bound for moving smooth polynomials

At scale $m$ call $m^2(f,X)$ a normalized slot if $f$ is supported in the working box of side $O(m)$ with $\|f\|_\infty\le m^{-4}$. Constants in this bound can be moved to the coefficients. Use the sum of absolute coefficients in these slots, including sums over deterministic component labels, as a bound on a polynomial. This is a representation bound. By §15 it implies the same $L^p$ bound up to $\mathcal L$. Conversely we will use actual coefficient estimates below, not an inference from a moment estimate. In the rest of this section all working scales are between a fixed multiple of $t^{1/6}$ and $C t^\beta$ with $\beta<1/4$. Choose all orders fixed. Absorb bounded powers of logarithms into $\mathcal L$.

Here are two rules for these representations.

1. Move a centered invariant polynomial of bounded degree $d$ from scale $l$ to $m\ge l$, in the same tree, by smoothing with a fixed small fraction of $m$. If its bound is one, the zero-order centered output has bound $C_d(l/m)^4$ at scale $m$. The order-$i$ output for $i>0$, **including its coupling factor**, has bound at most
\[
                  \mathcal L (m/l)^{2d} (g m^2)^i.             \tag{88}
\]
The degree increases by at most $i$. Arbitrarily small raw tails can be obtained at sufficiently high fixed order.
2. At a common scale $m$, replace every slot by (85) using a box at that scale. The zero-order part after centering is obtained simply by substitution for a quadratic. Positive orders satisfy (88) with $l=m$. Here the comparison is against exterior tests as throughout §4.

For the first zero-order assertion the Gaussian incidence contractions between normalized inputs are bounded by $C$ by $\ell^2$ projection, including a previously smoothed input since the smoothing kernel has bounded mass. A surviving normalized input costs $C(l/m)^2$ at the new scale by the sup bound on the smoothing kernel and the original mass. At least two survive by centering and invariance. For (88) first charge $(m/l)^2$ per slot to view the inputs as normalized at $m$, using their sup bounds. It suffices to prove the positive-order statement at a common scale.

Here are details controlling the normalization factors in this last step. Select one smooth input to eliminate, treating all the others, including previously finished smooth slots, as external to this one operation. Its zeroth-order residual has bounded normalized cost. Its generator acting on a second smooth input has bounded incidence by the $\ell^2$ bounds, and the positive derivative costs at most $\mathcal L(gm^2)^i$. Indeed the normalized generator has sup norm $C/m$ and the incident coefficient of order $i\ge1$ costs $C_i m^i$ per unit direction before the other input's factor $m^2$, giving $C_i m^{i+1}\le C_i m^{2i}$. On the tree path the order-one contribution is $g$ times a normalized test reweighted by a bounded sum along that path. The same estimates apply with the generator in (85). The positive vector error of the selected input has raw coefficient bound $\mathcal L m^2(g m^2)^i$; the extra $m^2$ is the normalization still to be discharged.

Smooth **all raw factors of this error first**. The internal raw rules cost $\mathcal L(gm^2)^j$ for increment $j$ as before. Each raw survivor smoothed at this scale supplies a factor $m^{-2}$ on writing it as a normalized slot. If no derivative reaches an external smooth input, a constant in this vector vanishes by equivariance, so at least one such factor is available. If a point generator reaches an external normalized input it instead costs at most
\[
                          \mathcal L m^{-2}(g m^2)^j
\]
at increment $j$, in raw coefficients with any reweighted smooth path slot kept normalized. For $j=0$ sum the absolute incidence kernel against the bound $m^{-2}$ on normalized weights. For an incident term $j\ge1$ use $m^{-2}\|v_{\rm point}\|_1 m^j\le C m^{j-1}\le C m^{2j-2}$. For the path derivative the signed sum of the point generator on each path is bounded, hence the factor $g$ times a reweighted normalized test gives exactly the required order-one bound. Thus the extra $m^2$ is paid in either case. When a derivative reaches a raw factor already smoothed within this operation, it may be kept normalized by the same estimates. Prior to any external derivative the internal constant cancellation is for the entire vector, independently of the external factors. After such a derivative there is no further need for that cancellation. Finish the raw operation and continue on any remaining unprocessed smooth inputs. Newly produced point residuals count as finished. A reweighted path slot produced at positive cost can be smoothed again if needed. At each order zero-cost operations reduce the number of unfinished slots, and only a bounded number of increments is allowed. This proves (88), including the second rule, where the zeroth-order derivative on the other quadratic slot is constant. For the first rule the same argument allows a prescribed residual on a selected input if the test displacement is $dV+d^*W$ with the bounds following (85), and the residual is another average with bounded cost at the common scale. For tails, before finishing an operation one can lose a fixed power of $m$ from the bounded number of original normalized slots and the one active vector. More directly keep the raw remainder in the one active operation and use (2) on its raw factors, (10) on the other normalized ones. This loses at most the active $m^2$ up to logs. The strict power margin in $gm^2$ allows either loss.

### 19.2 A representation that composes

For a scale $l$ let $s_i(l)=r_{R_l}*f_i$ with $R_l$ a small fixed fraction of $l$. Use the actual transported face words. Write $H_l$ for the determinant of these three rows. In an inner box define the linear map on fields
\[
                 \mathcal P_l X=\mathsf H_l(r_{l'}*X)
\]
as in (85), with all radii fixed fractions of $l$. Choose the box large enough to contain the residuals, the first-order kernels and their smoothing supports with a fixed buffer. For a Maxwell field $Y$ there, write
\[
 D_l(Y)=\sum_{i<j}\epsilon_{a_1a_2a_3}
       \{W(f_i,f_j;P)-W(s_i(l),s_j(l);P)\}^{a_i a_j}
                         \ell_{f_k}(Y)^{a_k} - L_5^0(Y).      \tag{89}
\]
Use the compact difference interpretation of (59). This depends only on the field on the indicated box. The polynomial $D_l(\mathcal P_l X)$ has normalized coefficient bound $\mathcal L l^{-6}$. To see this, every test of $\mathcal P_l X$ in the interior may first be smoothed by a further $r$ of radius a small fraction of $l$ there, since $(1-r)Y=\Delta a*Y=0$ on interior Maxwell fields. Thus the value and its $j$th differences have normalized coefficient bounds $C_j l^{-2-j}$ exactly as in §18.3. Use the proof of (61) with these bounds instead of $L^p$ bounds. Products multiply coefficient bounds, and the finite-dimensional correction of the Taylor derivatives is a fixed linear map. The constant and linear terms cancel by (81). The same shell sums now give the claimed coefficient bound. This argument uses only evaluations inside the buffer. Also $H_l$ has normalized bound $C l^{-8}$.

At $l_0=\lceil t^{1/6}\rceil$ the proof of §18 gives the following centered representative for $J_{\rm sub}$:
\[
             [H_l+gD_l(\mathcal P_l X)]+E_l,\qquad
                \|E_{l_0}\|_{\rm coeff}\le\mathcal L g^2 l_0^{-4}.    \tag{90}
\]
Here and below we omit arbitrarily small raw tails from the display. The symbol $\|\,\|_{\rm coeff}$ is the normalized bound at the current scale. For clarity, stop §18.3 just **before** estimating the projected difference by its Taylor remainder. The projected argument $r_R*\mathcal P_l X$ is $\mathcal P_l X$ in the interior. Thus what was retained is exactly (89). The quartic and contraction errors are bounded in normalized coefficients by $\mathcal L g l^{-7}$ and the other errors by $\mathcal L(g^2l^{-4}+g^3l^{-1})$ from §18.3. All are within (90) at $l_0$. These are coefficient estimates because each used only sums of kernels, numbers of smoothed slots and their normalizations, including the translation differences in (52). When an error was estimated in §18 after smoothing, retain its smoothed polynomial instead and take the raw tails to an arbitrarily high fixed order.

Now move $l$ to $m$ with $K=m/l$ sufficiently large that the entire preceding box, including its smoothing neighbourhoods, lies in the Maxwell interior at the next step. We claim the new error in (90) **besides propagation of $E_l$** has bound
\[
                          \mathcal L K^C g^2 m^{-4}            \tag{91}
\]
for a fixed $C$. In moving $H_l$ prescribe exactly the three new residuals $s_i(m)$. This is possible since
\[
     s_i(l)-s_i(m)=\Delta\big((a_{R_m}-a_{R_l})*f_i\big).
\]
The two first differences of the parenthesized potential, meaning $d$ and $d^*$ applied separately, satisfy the bounds for $W,V$ of (85) after charging a fixed power of $K$ and the row masses $l^{-l_i}$, by (16). Their differentiated arrays have at most logarithmic absolute mass times those factors. The zeroth-order contractions vanish by colour. At orders $i\ge2$ the normalized estimate is $\mathcal L K^C l^{-8}(g m^2)^i$, within (91). For these three prescribed replacements one may charge $K^C$ directly on the original rows and their three kernels. All later point steps are at scale $m$.

The order-one polynomial before point smoothing is obtained by the same three eliminations as in (19)–(21), with old and new residual words as input and output. Its **raw** coefficient mass is at most $\mathcal L K^C$: the original three tests have product mass $O(l^{-2})$, and a single positive rule costs at most $\mathcal L K^C m^2$ by §4.2, including the derivatives of the paths. Its smoothed representation has normalized bound $\mathcal L K^C m^{-6}$ before the factor $g$ by the common-scale proof of (88). In that proof for order one, after the first positive operation use precisely the zero-order point algorithm, with all remaining inputs expanded to raw slots if desired. For the coefficient bound with that convention, a contraction onto an external normalized input is the incidence estimate in the proof of (88), and an uncontracted external input becomes its smoothed test with bounded normalized cost. Thus no change of the free quadratic rule is required. Quartic survivors and the error from substituting full free contractions for the localized ones cost at most $\mathcal L K^C m^{-8}$ in normalized coefficients by the argument of (44). Their contribution with $g$ is within (91), since $g m^4\ge c$ at these scales.

Project the surviving quadratic by (85). The positive changes cost at most $\mathcal L K^C g m^{-6}(gm^2)$ by (88), as required. For the zero-order substitution evaluate the Wick coefficient on $Y=\mathcal P_m X$; further point smoothing on this field is identity in the interior. The contraction error bound remains valid on substitution by the normalized test bounds. The derivation of (59) now gives exactly
\[
  \sum_{i<j}\epsilon_{a_1a_2a_3}
       \{W(s_i(l),s_j(l);P)-W(s_i(m),s_j(m);P)\}^{a_i a_j}
                       \ell_{f_k}(Y)^{a_k}.
\]
Indeed both initial and final stencils are now tree-transported words. Their difference has the compact potential just displayed, their circulation on $Y$ is the same, and the rooted derivatives enter (30) exactly as in §13.1.

Finally apply (85) directly to $gD_l(\mathcal P_l X)$ using its normalized representation. Its positive errors obey (91) by (88) and the $l^{-6}$ bound. Its zero-order centered part is $gD_l(Y)$, since $\mathcal P_l Y=Y$ on the previous box. For this identity, the convolution is unchanged by harmonicity throughout its neighbourhood, and restriction of a Maxwell field is orthogonal to both ranges in (84) by the defining sums against their zero extensions. Adding the last two expressions telescopes exactly to $g D_m(Y)$. This proves (91). In using representations of polynomials on the Maxwell subspace, all substitutions here are applied to the underlying linear tests on $X$ after the earlier projection. Hence the identity $\mathcal P_l Y=Y$ justifies the substitution even for representations which used Taylor cancellation.


### 19.3 Choosing the scales and controlling degree

**PROVED.** It suffices to handle $t^{1/5}\le n\le t^\beta$ with $1/5<\beta<1/4$, by overlap with §18. Fix $\xi=1/2-2\beta>0$, so $g m^2\le C t^{-\xi}$ throughout. Assign each error monomial of degree $d$ the additional weight $t^{\rho d}$, with $0<\rho<\xi/100$. A constant factor from centering can be charged at every step; keep the uncentered polynomial modulo constants and center the final identity. For the initial error and for each newly generated error (91) the weighted bounds are at most
\[
                      \mathcal L K^C t^{10\rho} g^2 m^{-4},   \tag{92}
\]
with $K=1$ initially. Indeed the explicitly listed quartic and contraction errors have degree at most four, and orders $i\ge2$ from a cubic have degree at most $3+i$, with a factor $(g m^2)^{i-2}$ remaining after charging the second order. The corrections from a quadratic start one order later including the outside factor $g$, with degree at most two plus the additional order. At initialization the order-three saving in (76) is used first, after which higher odd orders have the geometric factors from the proof of (78). The even orders from four on have the bound $\mathcal L g^4 m$ times the geometric factors, within (92) at $m=l_0$. Thus a fixed weight loss for the first few degrees suffices.

Choose an integer degree cutoff $d_*$ with $\rho d_*>20$. In each operation retain through an order large enough to make raw tails $O_{L^p}(t^{-10})$ for the needed fixed moments, possible by (88) and $g m^2\le C t^{-\xi}$. Then discard smoothed degrees above $d_*$ using their weighted bound and (10). In choosing parameters, first fix these degree and order bounds with $K^{2d_*}$ and the fixed powers of $K$ allowed a loss of at most $t^{\xi/4}$ each. In (91) the only extra powers for prescribed kernels are from a bounded number of original rows, or one may take the maximum over the fixed orders. The point tail estimates in §19.1 involve the one extra normalization $m^2$ and no factor growing with the number of later scales. Thus these choices can be made before fixing the step ratio. Now choose $\delta>0$ small enough that for $K\le 2t^\delta$ all the fixed powers in (92) cost at most $C t^{\xi/4}$ and
\[
                          K^{2d_*+4}\le C t^{\xi/4}.
\]
For propagation of a previous error, the zeroth-order weighted bound is multiplied by at most $C K^{-4}$, since the degree cannot increase. The positive increments multiply it in total by at most $\mathcal L K^{2d_*} t^{-\xi+\rho}\le\mathcal L K^{-4}$. This also bounds newly discarded high degrees before removing their weights. A discarded degree therefore costs at most $\mathcal L t^{-20}$ times the weighted bound. These estimates explain why charging the full change of scale for every surviving input at zero order would not suffice.

Take a fixed number $b$ of steps with $(1/4-1/6)/b<\delta$, rounding the geometric progression from $l_0$ to $n$ to integers. Every ratio tends to infinity uniformly since the last exponent is at least $1/5$, so the previous working regions fit in the next interior. Constants, smoothing fractions and numbers of operations are now fixed, independent of $t$. Normalize the error bounds by multiplying by $m^4$. The factor $K^{-4}$ just proved cancels the change of this normalization. The finite iteration of (92) therefore bounds the final error by
\[
                 \mathcal L\, t^{10\rho+\xi/4}g^2 n^{-4}
                             + O_{L^p}(t^{-9}) .
\]
Here the first term bounds ordinary norms as well by §15; the second accounts for all discarded representatives, which can be left unchanged inside the successive larger boxes. Relative to $n^{-8}$ the first term costs at most $\mathcal L t^{10\rho+\xi/4-2\xi}=o(1)$. The retained $gD_n(\mathcal P_n X)$ has relative size $\mathcal L g n^2=o(1)$ by §19.2. We conclude that $[J_{\rm sub}]\equiv[H_n]+o_{L^p}(n^{-8})$ throughout this interval. The corresponding $L_5$ estimate of §18.3 has relative error at most $\mathcal L(g+g^2 n^4)$ plus arbitrarily small tails, so is already sufficient. Applying the same separated Gaussian comparison as at the end of §18 proves the extension of all of (83).

## 20. Earlier obstruction and verification before §§21–30

**FAILED · physical scale.** Even in the original state the upper exit is explained by a fixed lower-dimensional local field. After subtracting it the free band survives every strict power below $t^{1/4}$. The first remaining scale in this approach is $n$ comparable with $t^{1/4}$. At that scale the parameter $g n^2$ used for truncating the path expansion and for absorbing the vector error in (75) is no longer small. Nor does (72) then yield a vanishing error. This is a loss of the proof, not evidence of physical strong coupling there. A low-side exit after subtraction, a matched continuum scale and the physical mass gap are all unproved.

**ARGUED · next attack.** Retain the vector cancellation in (73) but avoid expanding a change of path of area $O(n^2)$ at full absolute cost. The exact identity at the end of §15.3 reduces that question to two tests in single trees. A possible gain is to use cancellation along strips of curvature inside each change of frame while the other end is still a normalized average. One must also control generator derivatives on the other tests at that accuracy. A line bound alone does not provide the needed mixed moments. This is a possible route beyond the present range.

**Verification.** PROVED denotes a written proof here, subject to review. The exact integer program [jet.py](work/jet.py) produced [jet.log](work/jet.log), with $10^9 I_{160}$ between $28109$ and $28110$ and the scaled relative tail bound below $3$. [Jet.lean](work/Jet.lean) encodes the finite arithmetic, symmetrization algebra and old threshold. It and [Mixing.lean](work/Mixing.lean) are **unrun, no kernel check**. Resource use of the Lean reductions has not been tested. Neither file formalizes the analytic estimates. No floating-point or Monte Carlo step is used in the proof. No independent review or verification of the public continuum constructions was performed. The source record was left untouched.

## 21. A different expansion above the quarter power

**ARGUED · choice of scale.** The following continuation starts at digest `595b1fda159c10e9`. The area bound in §20 is avoidable. We will use the cube relation in place of expanding $X-dA$ at arbitrary points. Each correction can then leave one **point** curvature and a **line** sum. The long-distance estimates must include the cost of differentiating such a line. The new small parameter at working length $D$ is
\[
                       e=gD^{3/2}.                             \tag{93}
\]
Here and below $D$ as a length is unrelated to the inverse in §3.2. Assume $4\le D\le C t^\lambda$, for any fixed $0<\lambda<1/3$. All boxes have fixed multiples of the indicated lengths, and all orders and moments are fixed after choosing strict power margins. We use the law of §17. Its required inputs are just (2), Haar integration by parts, translation and coordinate site reflection.

### 21.1 A line in a distant tree

**PROVED.** In the ordered tree, for any segment of length at most $C D$ at distance at most $C D$ from its root and any component weights of absolute value at most one,
\[
 \Big\|\sum_{p\ \mathrm{on\ segment}} h_p X_p\Big\|_q
         \le \mathcal L\sqrt D,\qquad
                 \|1-V_a\|_q\le\mathcal L g\sqrt D .           \tag{94}
\]
Boundedly many segments, signs and orientations are allowed. Here $a$ denotes an edge. No independence along a strip is assumed.

Put $b=\lceil\sqrt D\rceil$ and denote the supremum of the first norms by $M_q$ with the support constant implicit. By peeling and two telescopings as in §3.5,
\[
             \|1-V_a\|_q\le Cg M_q+\mathcal L g^2D^2.
\]
Enlarge the support constant by a fixed amount on the right. Test the segment $F=(f,X)$ against $F^{p-1}$ for even $p$, using the compact split $f=dv+d^*w+r_b*f$, $v=d^*(a_b*f)$, $w=d(a_b*f)$. Both potentials have sup norm $O(1)$ by summation on a line and absolute mass $O(Db)$. In the action and cube estimates (4)–(6) the local error in $L^p$ per incidence is at most $\mathcal L g(1+M_{2p}+gD^2)$ by the preceding bound, Hölder and (2). The translated averages of $r_b$ in their own local trees cost $\mathcal L b^{-2}$ by §15 since $b\le C t^{\lambda/2}$. To compare one with the global tree, join at its centre by the global tree path. In the global frame only the $O(b)$ further links of the local path remain. The cost per average is at most $\mathcal L gb(1+M_{2p}+gD^2)$ by the same link estimate, with a harmless increase of moment index. The joining rotation is common to the local average.

The deterministic derivative costs $C D$ by projection on $\ell^2$. The derivative error on $F$ costs $\mathcal L gD^2$ by the crude (3) and the path length, which is at most $\mathcal L D$. Consequently with $a=\|F\|_p$ the moment inequality has right side
\[
 a^p\le\mathcal L\left[
 (D b^{-2}+gDb(1+M_{2p}+gD^2))a^{p-1}+D a^{p-2}\right].
\]
Since $gD^2=e\sqrt D$, this gives $M_p\le\mathcal L(\sqrt D+e M_{2p})$. Iterate a fixed number of times up to the crude $\mathcal L D$ bound, as $e$ has a strict power saving. This gives (94). This derivation uses the earlier subcritical estimate only at the smaller scale $b$.

### 21.2 Local rules with one curvature left explicit

**PROVED.** Work in the same frame, with the variation (5). Use lower-corner faces as point variables. If a compact displacement of a face test is $f-s=dv+d^*w$, the exact identity is
\[
 (f,X)=(s,X)+D_vS+
                 ((dv,X)-D_v S)+(w,dX).                     \tag{95}
\]
An attached colour index is implicit. We describe positive-order errors in the last two terms. At order $g^i$, $i\ge1$, each local summand before multiplication by $v$ or $w$ is a sum of the following type, with constants depending on $i$:

* a point face within a bounded distance of the summation site, times $i$ more faces, each either local there or on one of the peeling strips of a nearby edge. Its absolute raw coefficient sum is at most $C_i D^i$.
* At $i=1$ the nonlocal second face occurs as a **whole signed strip sum**. In the strip of an edge in direction $\mu$ the varying coordinate is $\nu$ later than $\mu$ in the tree order. Its $\mu$ coordinate equals that of the edge up to a bounded offset.

For the action this follows from the exact incident insertion against the scaled imaginary face, expanding the short transports by peeling. For the cube, bring its six outward-oriented faces to one vertex along bounded paths so their product is one, in a suitable order. One construction removes the top square, then successively attaches the four sides to a growing disk before attaching the bottom. On attaching a side, replace the shared boundary arc of the disk by the complementary arc by multiplying by the based square conjugated along the boundary to the arc. The last square cancels the boundary. Thus the identity follows by cancellation of link words. In the imaginary part divided by $g$, the signed sum of the six lower-corner $X$'s is $dX$ up to the global choice of sign. All corrections contain at least one imaginary face, with a rotation differing from identity or additional face deviations. At first order the latter give only local products of two faces. Use the real-part expansion of §4.2 on the six squares and peel the bounded transports. This proves the stated form and homogeneity. At truncation before order $i$ the local tail in $L^q$ is bounded by $\mathcal L g^i D^i$ by that same telescoping proof, using (2). All claims use expansions of words in identities, never of the probability density.

A derivative on a point face gives incidence, plus at order $i\ge1$ an incident term with $i$ local or strip letters of mass at most $C_i D^i$ per unit generator on incident edges. At $i=1$ a nonlocal letter is again a whole strip. There is also the **exact** path derivative
\[
                g\left[\sum_{a\in\pi_p}\pm v_a,X_p\right],    \tag{96}
\]
where $\pi_p$ is the tree path. Indeed every tree link is one in its frame. Other base corners are allowed in the derivative, taking the corresponding path and the actual face at that corner on the right. In (95) the point and the generator need not be near the tree root.

### 21.3 Cost of smoothing a vector

Here is the accounting used below. It is important for truncation, since a bound only on the low orders after all pairings would leave an uncontrolled remainder. For point smoothing take cutoff radius $B$ or a fixed fraction of $B$, $4\le B\le D$. As in (15) the two point potentials have absolute mass $O(B)$ and point bound $C(1+|z-z_0|)^{-3}$, and the incidence has bound $C(1+|z-z_0|)^{-4}$. In particular the absolute sum of a point generator on any ordered tree path is bounded.

Use three kinds of internal slot in smoothing the errors. They are a point $X$, a sum on a segment with weights bounded by $D^{-1/2}$, and a finished average with weights bounded by $C B^{-4}$ on a box of size $O(B)$. The latter is a point residual or its bounded reweighting. Count only unfinished points for parity. For $h$ such points use
\[
                  w(h)=
        \begin{cases}1& h\ \text{even},\\ D^{-1/2}&h\ \text{odd}.\end{cases}       \tag{97}
\]
Always choose an unfinished point first, then a line when there are no unfinished points. Multiply each absolute coefficient by (97) and an additional $D^{-1/2}$ for **each** finished average. The full weight is therefore
\[
                   D^{-(h_{\rm raw}\bmod2)/2-h_{\rm fin}/2}.   \tag{98}
\]
Formula (97) applies to the unfinished points alone. For ordinary estimates each finished average must now be bounded by $\mathcal L D^{-1/2}$, or the corresponding norm left in the estimate. We give below a way of avoiding any dependence on the number of finished averages when their full-scale moments are still being proved.

**PROVED · preliminary bound.** When $D/B\le C t^\delta$ and $B$ is large enough that $B\ge\sqrt D$, each such average is bounded in every fixed norm by $\mathcal L D^{-1/2}$. Partition the box into boxes of scale $b=\lceil D^{1/4}\rceil$, charging $C (b/B)^4$ per box. In a tree local to that box apply §15, giving $\mathcal L b^{-2}$, then use the comparison along the $O(b)$ remaining links in the proof of (94). The added error is $\mathcal L g b\sqrt D\le\mathcal L D^{-1/2}$. This proves the assertion, including arbitrary deterministic reweightings. It suffices that $B\ge D^{1/4}$ up to constants. For the uses below with $B$ smaller we will use the previously established §15 directly or take $D$ comparable to $B$.

**PROVED · internal steps.** With (98) the order-zero rules cost at most $\mathcal L$ and a positive increment $i$ at most $\mathcal L e^i$ in weighted coefficients. The zeroth-order residual on a point adds a finished slot with loss at most $\sqrt D$ from parity, canceled by its weight. On a line the sum of input weights is $O(\sqrt D)$, also canceled. A zero-order contraction between two points costs $O(1)$, between a point and a line $O(D^{-1/2})$ by the kernel sum, and between two lines $O(1)$ by summing first on one segment. A contraction into a finished slot costs at most $\mathcal L B^{-4}$ for a point generator and $\mathcal L\sqrt D B^{-4}$ for a line generator. The weight loss is at most $D$ or $\sqrt D$, respectively. We use $B\ge\sqrt D$ in these estimates.

For a point input in (95) the nonlocal order one creates one point and one line with coefficient $O(gD\sqrt D)$. Parity is unchanged. The local two-point terms cost $O(gD)$ with at most $\sqrt D$ loss. At $i\ge2$ expand to raw points, costing $C_i g^i D^{i+1}$. Even $i$ preserve parity and odd $i\ge3$ allow the $\sqrt D$ loss. For a line input first multiply the same costs by $\sqrt D$ for its mass. There were no unfinished points, so creation of one at nonlocal order one or of $i+1$ at even $i$ gains $D^{-1/2}$. The other cases fit $e^i$ directly.

For positive incident derivatives with a point generator on another point the cost is $C_i g^i D^i$ with at most $\sqrt D$ parity loss. On a line gain $D^{-1/2}$ by summing the generator along it. With a line generator on a line undo this gain by the generator mass. For a finished slot the point-generator bound before the weight change is $\mathcal L g^i D^i B^{-4}D$, by summing the generator, with an extra $\sqrt D$ for a line generator. The weight loss is at most $D$ for a point generator and $\sqrt D$ for a line generator. These fit by $B^4\ge D^2$. For (96) a bounded reweighting leaves a line or finished slot of the same type and one pays $C g$ for a point generator or $C g\sqrt D$ for a line generator. To justify the reweighting one may sum over the choice of generator point first in absolute coefficients, keeping the differentiated slot a sum for each such choice. Thus all the asserted internal costs hold. For a fixed positive order the number of steps is bounded since zero-cost operations reduce the number of unfinished slots, and an increment $i$ increases the total degree by at most $i$.

Two kinds of starting vectors will be needed. The first is the error in (95) with $\|v\|_1+\|w\|_1\le C D$. The second is the difference of one vector average in two trees or corners after joining the roots as in §15. Both have weighted coefficient cost
\[
                         \mathcal L D^{-1/2}e^i
                   \quad\text{at order }i\ge1.                 \tag{99}
\]
For the first use the point bounds just proved with no initial point weight to divide out. For the second the conjugation uses $O(D)$ framed links in one tree. Each order-one link gives a line at cost $C\sqrt D$ before the factor $g$, while order $j\ge2$ gives $j$ points at cost $C_jD^j$. Allow $C D$ choices per link. Each link thus fits $D^{3j/2}$. If all orders beyond one are even, the original face still gives odd point parity. If any odd order at least three occurs, that link already saves $D^{1/2}$. Local changes of corner obey these bounds as well. For tails telescope first in whole link deviations, whose norms cost $\mathcal L g\sqrt D$ by (94). In terms with fewer deviations expand each link by §4.2, using $D^{j+1}\le D^{3j/2}$ for a tail starting at $j\ge2$, and use (94) for a whole order-one deviation. This proves arbitrarily high fixed-order control without expanding $D^2$ plaquettes at absolute cost.

In all these algorithms a tail cut at total order $J$ can be made $O_{L^q}(t^{-M})$ for any prescribed fixed $M$. Indeed (98) on the previously produced monomial loses at most $\sqrt D$ in ordinary norms by the preliminary bound, and breaking open one generator and one target, or a fixed local tail, loses at most a fixed additional power of $D$ independent of $J$. More explicitly removing a line costs at most $\sqrt D$ in point mass, releasing a finished slot from its weight at most $\sqrt D$, and the local tails cost $C_J\mathcal L g^i D^{i+1}\le C_J\mathcal L D e^i$. All other finished factors retain the preliminary bound in Hölder. Thus a fixed power such as $D^5$ times $\mathcal L e^J$ suffices here. The number of successive support enlargements is fixed after this choice, as in §4.3.

## 22. Averaging past the former barrier

**PROVED.** Under the hypotheses of §17, for every fixed $\beta<1/3$ the moment bound (10) holds through $t^\beta$, with the following refinement. A test on an $O(B)$ box, with sup norm $C B^{-4}$ and absolute mass at most $H\le1$, satisfies
\[
                   \|(f,X)\|_p\le
              \mathcal L B^{-2}\sqrt{\max(H,B^{-1})}.          \tag{100}
\]
The box may lie within $C D$ of the root, $B\le D\le C t^\lambda$, $\lambda<1/3$, $B\ge\sqrt D$, with a strict power margin $D/B\ge c t^\delta$ available for the large-difference cutoff. This last margin can be created by enlarging the working region whenever $B$ is a positive power and $\sqrt D\le B$ still holds up to constants. Below, the use for comparable $D,B$ permits that enlargement. The unweighted (10) for bounded or smaller $B$ with root distance $O(B)$ already follows from §15. Reflected versions and other corners are included.

### 22.1 The same-colour test

Let $U$ be the enlarged supremum $U_P(B,D,C_2)$ of §15, and $R=\max(U,B^{-2})$. The preliminary bound of §21.3 also holds for other corners by changing a bounded number of links using (94). For the moment first take $H=1$. Write $F$ for a real component of an average or fixed bounded sum of averages in one tree, possibly with different corner conventions but **one common colour index** $a$. Test an error $E^a$ of (99) against $F^{p-1}$, $p$ even. The following estimate replaces (73), with $A=\|F\|_p$:
\[
 |\mathbb E E^a F^{p-1}|
      \le\mathcal L e\!\!\sum_{r=1}^{\min(3,p)} R^r A^{p-r}
                           +O(t^{-M}) A^{p-1}.                \tag{101}
\]
Here and below a tail arising after a derivative on an external test can instead be charged inside the corresponding $r\ge2$ term, since $R\ge B^{-2}$ and tails can be made arbitrarily small. The statement holds with an additional factor $H$ on the main bound if the vector error has that factor in its starting masses.

To prove (101), smooth internal slots by §21.3. Use the following rule for derivatives on the $p-1$ external tests. Stop on the first **incident** derivative or on the second **path** derivative. Retain the first path derivative as an external slot with changed deterministic component weights, with its bracket tensor still explicit. In applying the rules a sum on a line can be opened at its turn to generate an operation, with point choice charged in absolute mass. The following are costs relative to the current internal weight, before the initial $D^{-1/2}$ of (99).

* On an external test the incident derivative costs $\mathcal L\sqrt D B^{-4}$. For the point generator, the incidence kernel sums at logarithmic cost. The actual incident correction costs $\mathcal L g\sqrt D B\cdot B^{-4}$ by (94), (2) and the insertion formula. Use the $L^q$ bound here because this branch stops. For an incoming point, dropping its weight costs at most $\sqrt D$; for a line, its mass costs $\sqrt D$ with no point parity change. The other raw slots, if evaluated by their ordinary norms at a stop, require a joint check of this loss. With $h$ unfinished points before an incoming point the original denominator is at worst $D^{-1/2}$, and no weight is needed for the remaining points at a stop. With an incoming line there are no unfinished points. Thus the same single $\sqrt D$ suffices.
* A path derivative costs $C g\sqrt D$ with the reweighted external test retained, by the absolute path sum for the point generator and (96). This bound holds in the remaining internal weight. At a second path derivative, stopping and using ordinary norms gives the same bound for that step by the preceding parity check.

With no external derivative and all internal slots finished, a constant vector vanishes by colour equivariance. Each surviving average can use the preliminary bound, except for one that uses $U$ and costs $\sqrt D U$ in weighted units. Together with (99) this gives the $r=1$ term. An immediate incident stop gives $\mathcal L e B^{-4} A^{p-2}$.

After exactly one external path derivative there is a possible term with **no** remaining internal slot. It is zero. In fact before contracting the bracket on the external factor the remaining constant tensor has two free colour indices, the original output $a$ and the generator colour $b$. It is a multiple of $\delta_{ab}$ by rotations. The bracket entry on the external component is proportional to $\epsilon_{abc}$, giving zero. This argument holds with fixed external location and path, since all internal choices use position and slot labels only. It applies to finite-order sums, with no symmetry assumption on the distribution of a truncated expansion. It is essential here that the external component is $a$. With a surviving internal slot the cost is at most $\mathcal L e g\sqrt D U^2 A^{p-2}$ by (99).

After a path derivative and an incident stop one pays at most $\mathcal L e g\sqrt D B^{-4}$ times $A^{p-2}$ if the same factor is consumed, or $U A^{p-3}$ if another is consumed. After two path derivatives the corresponding bounds are $\mathcal L e g^2\sqrt D$ times $U A^{p-2}$ or $U^2 A^{p-3}$. These fit (101) since $g\sqrt D\le1$ and $g^2\sqrt D B^2\le e^2$. All Hölder bounds here use the moment $p$ on unchanged factors, increasing the other indices a fixed amount. Each displayed $A^{p-r}$ leaves $r/p$ in Hölder, sufficient for the bounded number of remaining variables. This proves (101).

### 22.2 Reflection and small test mass

Use the long differences in §15.2 with working length $D$ and enough differences that the tail is $O(t^{-M})$. In (95) the compact displacement is now $f$ up to this tail, with $\|v\|_\infty+\|w\|_\infty\le C B^{-3}$, $\|v\|_1+\|w\|_1\le C B$. For this $F$, or a general average with $v=d^*(a_B*f)$, the action derivative tested on another copy of $F$ costs $\mathcal L B^{-4}$ in the needed norm. The incidence uses the projection bound. The incident correction costs $\mathcal L g\sqrt D B^{-3}$ by (94). The path part is bounded by $\mathcal L g D B^{-3}D^{-1/2}$ by the preliminary bound on the reweighted average. Both are within the stated estimate. The errors in (95) satisfy (101). Thus the long difference obeys
\[
                   A\le\mathcal L(B^{-2}+e^{1/3}U).           \tag{102}
\]
Indeed from the inequality for $A^p$ some term bounds a fixed fraction of it, and the roots taken for the error terms are at most third roots. This uniformity in the number of roots matters when $p$ increases.

For the difference of the two corner readings in the reflection proof, the starting vector is itself an error of (99) and the same argument applies without an action term. The odd tensor isometry proof of §§3.2, 3.4 and 15.2 now gives (102) for each $r_B$ average in its local tree. For general lower-corner averages, write $r_B*f$ as a sum of those local averages joined to the global root. Their norms suffice by Hölder. The replacement by the global tree costs (101) with the original component $F$ as test. This is why no estimate against a product of differently rotated external tests was needed. Other corners follow by the difference bound. Thus (102) holds for the supremum, increasing the moment index and support constant at each step. Since $e\le C t^{-\eta}$ for fixed $\eta>0$, a fixed number of iterations starting with arbitrarily large even $p=2h$, $h$ odd, suffices by (2). This proves the unweighted assertion, including every required higher moment at an enlarged fixed support constant. For $D$ comparable to $B$ and $B\ge t^{1/8}$ take a slightly larger working power by increasing $D$ by a factor $t^{\delta}$ with $\delta$ sufficiently small. For smaller $B$ with root nearby use §15 as stated.

Finally let $B^{-1}\le H\le1$. For a general test at this mass the residual has norm $\mathcal L H B^{-2}$ by the unweighted bound directly in the given tree. The deterministic incidence costs $C H B^{-4}$ by $\ell^2$ projection. The incident correction has the factor $H$ from the test mass. The path part costs $\mathcal L gD B^{-3}B^{-2}\le\mathcal L H B^{-4}$. Apply (101) with factor $H$ since the convolution potentials have absolute mass at most $C B H$. The $r=1,2$ terms suffice as written with $R\le\mathcal L B^{-2}$. For $r=3$ retain the extra $g\sqrt D$ or $g^2\sqrt D B^2$ in its proof. Both are at most $C D^{-1/2}\le C\sqrt H$, so this term has the necessary $H^{3/2}$. Solving the inequality gives (100), also for smaller mass by using $H=B^{-1}$. The same proof applies to an additional corner by expanding its difference and using (101) with factor $H$ on the difference test. In this last argument, for the difference the pointwise subtraction is itself the starting error, exactly as above.

## 23. The path that rotates a different colour

The Kronecker delta argument in §22.1 need not apply to two different components. The potentially large term after normalization is a *single* path derivative with no internal survivors. We estimate it in position space. This also supplies the coefficient bound needed to move operators to larger delays.

### 23.1 A marked test

**PROVED.** At common scale $D$ call $D^2(f,X)$ an ordinary normalized slot as in §19. Permit one slot with $\|f\|_\infty\le C D^{-4}$, $\|f\|_1\le C H$, $D^{-1}\le H\le1$, at cost $\sqrt H$ in place of one. Call it marked. By (100) this cost bounds its norm up to logs. Use lower-corner points. Write
\[
     u_z(y)=\sum_{a\in\pi_y} (1+|z-a|)^{-3},\qquad
     h_z=D^{-1}+D^{-4}\sum_{y\ \mathrm{in\ box}}u_z(y),       \tag{103}
\]
with an enlarged box of size $C D$. Edges can be represented by either endpoint. Then $u_z(y)$ and $h_z$ are bounded. The path derivative with point generator at $z$ leaves a reweighted external normalized slot of cost $C\sqrt{h_z}$ after factoring out $g$. This follows from (96), (103) and the point kernel bound.

For each peeling segment $I$ of an edge as in §21.2, and for each point $x$,
\[
 \sum_{z\in I} h_z\le C,\qquad
       \sum_{z\ \mathrm{in\ box}}(1+|z-x|)^{-3} h_z\le C.     \tag{104}
\]
For the first bound, a segment in $\pi_y$ not parallel to $I$ gives a double sum bounded by the summable inverse cube on a two-dimensional plane. For a parallel segment in direction $\nu$, the earlier coordinate $\mu$ of the peeling edge on that segment of $\pi_y$ is **already $y_\mu$**. Summing along that segment costs at most $C(1+|y_\mu-z_\mu|)^{-2}$. This has average $O(1/D)$ over $y$, and $z_\mu$ is fixed on the strip up to bounded shifts. There are $O(D)$ strip sites. This proves the first assertion, including the floor $D^{-1}$. For the second bound the convolution of two inverse cubes in four dimensions is bounded by $C(1+|x-a|)^{-2}$. Split the sum into the two half-distance balls and dyadic annuli in the remainder to see this directly. Sum that bound on the path and use its bounded number of segments. The floor costs $O(1)$ here too. Both assertions tolerate bounded shifts. By Cauchy–Schwarz both sums with $h_z$ replaced by $\sqrt{h_z}$ are $O(\sqrt D)$ instead of the trivial $O(D)$. With a smoothed point of weights bounded by $C D^{-4}$ the mean of $\sqrt{h_z}$ is $O(D^{-1/2})$, by summing the inverse cube about each path edge or by the second assertion.

### 23.2 One exceptional coefficient

**PROVED.** Start with a vector error of the first type in (99), obtained using (95) for an unnormalized input. Require additionally that the initial $|v|+|w|$ be bounded by a sum of translates of $C(1+|z|)^{-3}$ with coefficient mass at most $H$ (up to fixed constants). A sup bound $C H D^{-3}$ on the working box also suffices, by comparison with one translate. In particular convolution with the point potentials for a test of mass $H$ suffices. Smooth internally. Consider terms with exactly one external path derivative and no other derivative on external slots, ending with no internal survivor. Assume the targeted slot is ordinary. If $k$ is the sum of all increments except the external derivative, the sum of coefficients, **including** the resulting marked-slot cost and including $D^2$ for normalization of the original vector input, is bounded by
\[
                          \mathcal L H e^{k+1}.               \tag{105}
\]
Here $k\ge1$. The estimate concerns the actual coefficient representation even if the reweighted external test is needed in a later elimination.

To prove this, open the internal line sums, keeping labels. At a fixed order all choices of position-independent operation patterns are finite. Name the following operations, counting the first defect among them.

* A defect at order $i$ consumes one slot and produces $i+1$ slots. Before coupling factors its raw budget is $D^{i+1}$ by (95).
* An internal positive incident derivative of order $i$ consumes two slots and produces $i$, of budget $D^i$. An internal path derivative consumes its generator, retains the target and has budget one at order one. A bounded reweighting can be dropped in absolute estimates.
* A scalar incidence contraction consumes two slots. Smoothing a slot preserves its label until it is used. Its average kernel has bounded mass.

Write $a,b$ for the numbers of positive internal incident and internal path derivatives. Since the initial count is one, the external path removes one and there are no survivors, the number of scalar contractions is $k/2-a-b$. In particular $k$ is even. Dividing the raw budgets by $D^{2k}$ already saves
\[
       \sum_{\rm defects}(i-1)+\sum_{\rm incident}i+2b
\]
powers. Every scalar contraction saves **one more power**, and in case of equality with $a+b$ in the last display the marked slot saves a further **half** power.

Here is the simultaneous summation proof. Assign a contraction to the later birth of its endpoints, or the common birth for a pair of siblings. Sum in reverse order of birth with earlier positions fixed. A selected endpoint retains its location until its contraction except for a possible residual smoothing. The incidence kernel is bounded by $C(1+|z-z'|)^{-4}$. A smoothed endpoint gives a uniform bound $\mathcal L D^{-4}$ after summing its smoothing displacement. Otherwise the budget of a defect has one factor $D$ for the point location summed with a translated inverse cube, and $i$ factors $D$ for the additional letters. A local letter or a repeat constrained to a previous letter can instead be charged as local at cost one or its equality restriction can be dropped for an upper bound. In particular one can allow independent strip sums by dropping ordering and coincidence restrictions. Each assigned pair using a local letter saves its missing strip factor. On any remaining assigned strip, sum the incidence against that strip at bounded cost, holding its partner fixed, including for two siblings. Distinct pairs use disjoint slots. At most the explicit point of the defect remains to be charged against an earlier endpoint, in which case use the sup bound of its inverse cube and the logarithmic total mass of the incidence. These estimates work also for two assignments at one birth because the strip estimates are uniform in the explicit point. For an incident derivative there is no explicit point sum at its birth, only the $i$ additional letters with a bounded prefactor at fixed inputs. This proves the saving there too. Internal path operations create no new site. When a smoothed site is used for a later birth the subsequent estimate is uniform in the site, so its smoothing kernel costs only bounded mass. This verifies the assignment argument including dependencies between operations.

If no full extra power has already been saved, only first-order defects and first-order incident derivatives occur, without internal path derivatives. The endpoint used for the external path has no scalar contraction assigned to it. Charge (103) at its birth. For a strip use the first bound of (104) with the square root. For an explicit point use the second bound after summing any sibling-strip contraction uniformly. A local additional letter already saves a full power, and a smoothed endpoint uses the last bound after (104). This proves the extra half power in all cases. The argument only charges the marked test after the other dependencies on its generator site have been removed. No averaging of the unmodified random field along the external path is presumed.

The resulting raw bound is $\mathcal L H D^{2k-k/2-1/2}$. Multiplication by $D^2 g^{k+1}$ gives (105). This is where the order of coordinates on the paths enters the mixed-colour estimate.

### 23.3 Moving arbitrary smooth polynomials

**PROVED.** The two movement rules of §19.1 hold with $gm^2$ in (88) replaced by $g m^{3/2}$, for any fixed powers below $1/3$ in the large-scale regime $t^{1/8}\le l\le m$. The assertion includes prescribed displacement potentials of (85) and §19.2 with the stated fixed powers of $K=m/l$. It also gives an estimate for a single ordinary elimination in the presence of other normalized factors, whether the product is invariant or not. We give details since a small moment of a change of frames alone would not prove these coefficient estimates.

First use common scale $D=m$. Choose the marked input first if present. On ordinary convolution its residual costs $C H$ because of the sup bound of the smoothing kernel. An incidence contraction onto any ordinary slot costs $C\sqrt H$ by $\ell^2$ projection. For the positive derivative directly from $D_v S$, include the input normalization. The potential has mass $C H D^3$ and sup bound $C/D$ by convolution. The direct path derivative costs $C g$ with bounded reweighting, within $C\sqrt H e$ even at $H=D^{-1}$. The direct incident coefficient at order $i$ has mass $C_i H g^i D^{i+1}$ using the target's normalized sup bound $C D^{-2}$. At $i=1$ use a line for the nonlocal letter and the bounded cost for a local letter, reducing $D^2$ to $D^{3/2}$. These bounds fit $\mathcal L\sqrt H e^i$ in the internal weight (98). Subsequent internal smoothing preserves these estimates in normalized output slots by the rules below.

For the vector error of (95) the starting weighted bound including normalization is $\mathcal L H D^{3/2}e^i$ by (99). Each **internal** finished survivor now costs at most $C D^{-3/2}$ in going from (98) to a normalized slot, since the unnormalized average costs $D^{-2}$. A derivative on any **external** normalized slot has the following weighted costs, which apply also to the internal smoothing of a direct incident coefficient.
\[
 \begin{array}{c|c}
 \text{incidence or positive incident term of order }j\ge0
                     &\mathcal L D^{-3/2}e^j\\
 \text{path term}   &C g\sqrt D .
 \end{array}                                                   \tag{106}
\]
Indeed the incidence costs $\mathcal L D^{-2}$ per point generator. A positive incident term costs $C_j g^j D^{j-1}$ per point since the generator has mass $O(D)$. For $j=1$ keep the strip as a line, gaining $D^{-1/2}$, or use the smaller local cost. Allow $\sqrt D$ for the generator from parity or line mass, never both since points go first. At a positive incident derivative on a line generator with no points present the new point parity can only help. For (96) use the same bound as in (101), retaining the reweighted external slot without expanding it. All resulting incident letters are internal and are smoothed before starting another external slot. This proves (106).

Thus a single internal survivor or a single incident hit pays the $D^{3/2}$ in the starting vector bound. Two external path hits also suffice since $(g\sqrt D)^2 D^{3/2}\le e^2$. No survivor and no external hit gives zero by equivariance. The sole outstanding case is (105). Its output is charged as a marked slot in the external list. Choose that slot next even if its predecessor was a finished external input. It has deterministic weights once the other summation labels are fixed. All remaining external slots are ordinary. In particular a first path hit inside an unfinished operation is retained with bounded ordinary weights until it is known to be the exceptional case. At that point charge the mark. A mark is always consumed before another one is created. Continue until only ordinary normalized finished slots remain. A zero-order action strictly reduces the number of unfinished inputs. Every additional marking of a previously finished input costs positive order. This proves termination at any fixed order. The degree increases by at most the total order, and rotation equivariance is preserved.

For prescribed displacements on ordinary inputs, the first generator bounds just used hold by (85) or §19.2, including the initial majorant needed for (105) by the sup bound. The residual is prescribed only at the original replacement. New marked or internally generated inputs always use ordinary smoothing. The order-zero derivative between normalized tests is bounded by the stated $\ell^2$ estimates. With different scales charge $C K^2$ per ordinary input by sup bounds at scale $m$, as in (88). All prescribed displacements are charged separately only on their original rows. On the zero-order branch for **ordinary convolution** the sharper $C_d K^{-4}$ remains valid after centering an invariant, by the two surviving slots and bounded contractions as in §19.1. For independent support choices a marked replacement can use a fresh small fixed smoothing fraction. The number of choices is fixed before setting these fractions.

For tails, one active vector may still have the $D^{3/2}$ and an unfinished mark may cost $\sqrt D$ prior to its replacement. The ordinary norm of an internal active operation incurs at most the fixed loss of §21.3. All other normalized inputs use (100), including the larger fixed moments required by Hölder. A truncated incident expansion uses the corresponding word remainder with the same powers as before, allowing one extra $D$ if a first-order strip is estimated crudely. Consequently the loss before $e^J$ is bounded by a fixed power of $D$ independent of $J$, besides the initial scale-change charges. Taking the order sufficiently large and then all support fractions sufficiently small gives any needed raw tail. This proves the strengthened (88). The proof for a single ordinary elimination can leave the one marked output without further processing if only a norm estimate is needed.

### 23.4 Gaussian moments with a power margin

**PROVED.** On $t^{1/8}\le N\le C t^\beta$, $\beta<1/3$, any fixed joint moment of ordinary normalized averages in one tree differs from its projected Gaussian value by $O(t^{-\zeta})$ for some $\zeta>0$ depending on the moment and $\beta$. The assertion includes invariant products in separate nearby trees, and allows different corners. 

In a common tree eliminate the first normalized input with cutoff $D=\lceil N t^\delta\rceil$. The residual has norm $\mathcal L (N/D)^2$ by (100). The incidence on other inputs differs from the full projection by $O((N/D)^2)$ by $\ell^2$ Cauchy–Schwarz, as in §15.3. All positive terms in this one elimination have norm or expectation bounded by $\mathcal L (D/N)^{2d} gD^{3/2}$ by §23.3, treating the other $d-1$ factors as ordinary normalized external tests after charging for the scale difference. Choose $\delta>0$ sufficiently small that both exponents give strict savings. This proves the Gaussian recursion, since full contractions are bounded. For separate trees apply the squared norm identity of §15.3 at common scale $N$ with $p=2$ in (101), using (100) and $A\le\mathcal L N^{-2}$ for the single-tree factor. The squared error after normalization is at most $\mathcal L g N^{3/2}$ up to arbitrarily small tails. The same argument works for a change of corner. The invariances cancel joining rotations as in §15.3. Hölder on the unaffected factors proves the assertion. This proof needs neither an independence assumption on transported colours nor a Gaussian estimate on the large path itself.

## 24. A second interaction in the original determinant

**PROVED on paper, using the sign in (67).** There is another nonzero local term even after the subtraction in (82). It has two derivatives in total. We give its coefficient without fitting to any pair, and identify a finite local reading realizing it. The sign of its effect in the measured pair will require the transport argument in §25.

### 24.1 Second derivatives on a Maxwell field

Write $Y_j$ for the homogeneous degree-$j$ part in face-centre coordinates about the source. On polynomials of degree at most two the lattice Maxwell equations are exactly the continuum ones at the natural centres of the three-cells and links, since all their differences are centred. In particular homogeneous components of a polynomial solution are solutions. Use $\mathcal W(Y)$ for (60) with all its $W$'s computed at the tree primitive $a(Y)$ and its last factors at $Y$. Define
\[
 \mathcal D_6(Y_0,Y_1,Y_2)
    =[s^2]\big\{\mathcal W(Y_0+sY_1+s^2Y_2)
                        -L_5^0(Y_0+sY_1+s^2Y_2)\big\}.         \tag{107}
\]
Here $[s^2]$ extracts a coefficient and does not denote centering. $L_5^0$ is the actual linear-face version of (82). Its displayed second-order coefficient is zero by the parity of the clover and centred derivative under inversion of all four coordinates. The $W$'s in (107) converge absolutely. A degree-$j$ input has potential $O(r^{j+1})$ and curl $O(r^j)$ at $r=1+|z|$; the shell in §13.2 costs $C r^{j-3-l_i-l_k}$ on a pair $i,k$ and $l_i+l_k\ge1$. Even at $j=2$ the sum converges. Changing the primitive by a gradient of a site function of growth $O(r^4)$ leaves boundary errors $O(r^{-l_i-l_k})$ in (30), which tend to zero. Thus the coefficient transforms as the words do on polynomial solutions. In particular the whole scalar is even in $u,x$ and odd under their interchange.

For bounded inputs with differences through third order $\le C_j m^{-j}$ on the working interior, the expansion (61) on solutions can be sharpened to
\[
 \mathcal B_{Q_{\rm old}}(Y)-L_5^0(Y)
       =\mathcal D_6(Y_0,Y_1,Y_2)+O(m^{-3}\log(2m)),           \tag{108}
\]
with smoothing radius a fixed small fraction of $m$. Here take the degree-two interpolating polynomial near the root, corrected to satisfy Maxwell. For clarity, use the ten types of constant, linear and second differences in four variables with the constant and four linear entries counted separately (there are ten second entries and fifteen entries in all). In each orientation the grid of face centres is a translate of the integer grid. Newton interpolation using offsets of total degree at most two gives value error at most $C r^3 m^{-3}$ and first-difference error at most $C r^2 m^{-3}$ in the interior. This follows by telescoping the second differences from their initial values using the third differences, then telescoping twice more. The interpolating polynomial's two Maxwell errors are affine with coefficients $O(m^{-3})$ by evaluation on a fixed spanning set of sites. Subtract their preimage in a fixed complement to the kernel of the polynomial Maxwell map. This changes all coefficients by $O(m^{-3})$. These same estimates hold for the corrected polynomial, with each homogeneous part of size $O(m^{-j})$ in its finite coefficient norm.

In (59) the terms with two residual words are $O(m^{-2-l_i-l_k})$ times the remaining bounded row by §13.2. The cutoff and omitted tails in the first $W$ cost $O(m^{-2-l_i-l_k})$ by the same shell estimates with $m^{-j}r^j$ included. The tree primitive of the Taylor error costs $C r^4 m^{-3}$ with curl $O(r^3 m^{-3})$. Thus its polarizations cost at most $C m^{-3}\sum_{r\le C m}r^{-l_i-l_k}$, within (108). The fixed words have Taylor error $O(m^{-3})$, as do all products of total degree at least three. The constant term vanishes by §9.3 and the first-order term cancels by (81). This proves (108). It also proves it in normalized coefficient bounds upon inserting $\mathcal P_m X$ from §19.2 and multiplying the error by $m^{-4}$, since each tested value and its $j$th differences have coefficient bound $C_j m^{-2-j}$. The argument is termwise linear algebra, kernel sums and products of two tests, as for (89).

Define $L_6$ locally as follows. For each oriented component use the fifteen interpolation values just described starting at the lower-corner face at the origin, using positive coordinate steps, and transport those faces to the origin by the same fixed coordinate order. Compute their polynomial coefficients with the true face-centre offsets. Apply the bilinear expression (107) to those homogeneous parts, extending to all polynomial inputs by the tree formula in (60) without a Maxwell correction. On a nonclosed polynomial use $P=a(Y)$ with $dP$ in the action and the indicated face input for the last row. This is a fixed finite set of coefficients, given by absolutely convergent sums, on a finite set of local measurements. Finally average the resulting reading over the signs of $x,u$ and their interchange, weighting by $-1$ for interchange, $+1$ otherwise. This preserves (107) on solutions by the symmetry just proved. It makes the actual reading time even and interchange odd. It is colour neutral because all inputs rotate at the same point and the resulting quadratic uses only dot products. Denote the linear-face quadratic by $L_6^0$. Every term is a product of rows of difference orders adding to two. Indeed extracting a degree-$j$ homogeneous part annihilates polynomials below degree $j$ and hence uses a sum of stencils with at least $j$ differences, by the finite Newton formulas. This remains true after signed permutations. In particular (108) gives
\[
 \|\mathcal B_{Q_{\rm old}}(\mathcal P_m X)
              -L_5^0(\mathcal P_m X)-L_6^0(\mathcal P_m X)\|_{\rm coeff}
                                 \le\mathcal L m^{-7}.         \tag{109}
\]
Here no correction of the measured data is required, since the uncorrected interpolation on the projected field differs from the corrected one by a coefficient error of order $m^{-5}$ per slot.

### 24.2 A second nonzero test from the same action integral

Use the **pure derivative** $Y$ of (63), omitting its constant companion, so $(Y)_{xz}=xH$, $(Y)_{uz}=-uH$. Define the following other pure derivative $Z$, giving only nonzero components up to antisymmetry, in the same unit colour $H$:
\[
 \begin{split}
 Z_{yz}&=(3y+4z)H,\quad Z_{yx}=-2xH,\quad Z_{yu}=-2uH,\\
 Z_{xz}&=-\tfrac32 xH,\qquad Z_{uz}=-\tfrac32 uH .
 \end{split}                                                   \tag{110}
\]
Closure holds since every derivative repeats an index. The two possibly nonzero divergences cancel by $-4+2+2=0$ and $3-3/2-3/2=0$. Each $h_i$ on $Z$ is $3-4+1=0$ by (50), whereas the rectangle gives $(2\partial_y-\partial_z)Z_{yz}=2H$ from its two centres. All three rows vanish on $Y$. Consequently in $\mathcal D_6(0,Y+Z,0)$ the mixed term, subtracting the two diagonal values, is **$+8I$**. Only $W(h_x,h_u; a(Y))$ times the rectangle on $Z$ remains. This is the calculation in (64) with $+2H$ in place of $-2H$. It has no contribution from a source-word variation or $L_5^0$. It is strictly nonzero by (67).

Let $c_6$ denote the continuum reflected Wick norm of the polarized second-derivative expression (107) at times $\pm1$, in the normalization of (62). Then
\[
               \operatorname{Cov}_0(L_6^0,L_6^0)
                     \sim c_6 n^{-12},\qquad c_6>0 .           \tag{111}
\]
For existence of the limit use the two-wave integral in §13.2. After rescaling each curl by $n$, the quadratic evaluated on it is multiplied by $n^2$, owing to two differences. Taylor expansion of the finite stencils gives (107) on the continuum wave jets. Equivalently the constant, linear and quadratic jets of a wave of frequency scale $r$ are proportional to $r,r^2,r^3$, respectively. The rescaled stencils are bounded by a polynomial in the two rescaled momenta times the same exponential factors as in (62), giving an integrable majorant. Two crossings give $n^{-8}$ and the two quadratic evaluations a further $n^{-4}$. Centering discards internal constants.

For strictness, if the integral of the squared evaluations were zero they would vanish everywhere on pairs of transverse waves by continuity, and hence on their complex linear span in jet space. Three distinct positive frequency scales isolate each of the three orders by an invertible Vandermonde matrix. For $i,j$ distinct spatial axes let $D_{ij}$ denote the pure derivative obtained by averaging directions $\pm\hat i$ with polarization $\hat j$ at unit scale. Its only entries are $\partial_i F_{ij}=-H$ and $\partial_u F_{uj}=H$. Thus $Y=-D_{xz}$ and
\[
              Z=-3D_{yz}+\tfrac32 D_{xz}+4D_{zy}-2D_{xy}.
\]
The mixed evaluation on $Y,Z$ just computed precludes vanishing. This proves strictness without a second numerical integral.

## 25. Transport after two subtractions

Define the fixed local readings
\[
            J_1=J_{\rm sub},\qquad
            J_2=J_{\rm old}-g L_5-g L_6 .                    \tag{112}
\]
No coefficient depends on the delay. The subscript here counts subtractions, not a power of a local random variable. We work uniformly on $t^{1/8}\le n\le Ct^\beta$ for $1/8\le\beta<1/3$.

**PROVED.** For some $\zeta>0$ depending only on the strict power margins and fixed moment requirements, there are representatives in the two disjoint balls with
\[
 \begin{split}
 [J_2]&\equiv[H_n]+O_{L^p}(t^{-\zeta}n^{-8}),\\
 [L_j]&\equiv[B_{j,n}]+O_{L^p}(t^{-\zeta} n^{-j}),\qquad j=5,6 .
 \end{split}                                                   \tag{113}
\]
$H_n$ is the determinant on the three ordinary residuals of §19.2. $B_{j,n}$ uses the linear-face stencils of $L_j^0$ on $r_{R_n}*X$ with $R_n$ a fixed small fraction of $n$. In particular the smaller remainder after **both** subtractions can still be resolved when the second signal exceeds it. We supply the coefficient argument. Merely comparing two pair asymptotics with a common leading term would not yield (113).

### 25.1 Keeping the fourth degree separate

Use Wick polynomials with the infinite-lattice covariance $\Pi$ even while writing polynomials of the **actual** $X$. This is an algebraic choice of basis. For a displacement $f-s=dv+d^*w$, $\Pi(f-s)=dv$. At order zero in (95), replacing a slot $f$ by $s$ in a Wick product gives **exactly** the Wick product with that substitution. To see it, expand the Wick product as the alternating sum over partial matchings, with factor $-(f,\Pi h)$ for a matched pair. If $f$ is unmatched its incidence derivative against each unmatched partner $h$ adds $(dv,h)$. Group with the match to $h$, leaving $-(s,\Pi h)$. All matchings not involving $f$ are unchanged. This argument also works on a fixed polynomial via successive substitutions. At zero order on a raw monomial the same result for each Wick coefficient follows by first expressing the monomial as a sum over partial matchings with positive contractions times Wick products, or by the same recursion. In particular when only the value of a quadratic Wick coefficient on a Maxwell input is needed, the sequence of compact zero-order replacements does not change that value. Each displacement annihilates the input on the working interior. The argument applies to each fixed selection of sites in a coefficient sum, including at a slot reached after reweighting a line.

For the order-one vector in (95) evaluated on a closed array the formula agrees with the first-order vector in (17) for the same prescribed displacement and words. Indeed take the tree primitive $A=a(X)$ on the box and links $\exp(gA)$ with tree edges identically one. In the expansion of the exact identity (95) on these data the face is $X+g q(A)+O(g^2)$ and the same incident insertion gives $D_v S=(dv,X)+g((dv,q(A))+(X,q'(A)v))+O(g^2)$. The difference of the two face tests contributes the two word quadratics in (17). The zeroth-order identity vanishes identically in the remainder, so this is precisely the first coefficient of the new rule evaluated on $X$. A finite closed array on a box has such a primitive by the peeling construction, or by successively setting the last-direction links to zero and using closure on each cube to extend one layer at a time. In particular the calculation applies on sums of Gaussian curls and deterministic Maxwell inputs. It suffices for contractions in (59), since the Wick quadratic is the quadratic part in the deterministic input of the Gaussian average. The derivatives on the other residual words still include their entire paths. Thus the compact-difference calculation leading to (59) is the same with (95).

### 25.2 Representatives at successive scales

Write $e_m=gm^{3/2}$. Let $D_m^{(2)}$ be the polynomial (89) with $L_6^0$ also subtracted, evaluated at $\mathcal P_m X$ when used as an insertion. By (109) its normalized coefficient bound is $\mathcal L m^{-7}$. At scale $m$ keep, modulo constants, the following representative of $J_2$:
\[
       H_m+gD_m^{(2)}(\mathcal P_m X)
                   +W_m+E_{2,m}+E_{\ge3,m}.                  \tag{114}
\]
$W_m$ is a Wick polynomial of pure fourth degree including its factor $g$. $E_{2,m}$ is the homogeneous **coupling order** two, a polynomial of odd degree parity. After summing it has no linear term by invariance under common colour rotations. $E_{\ge3,m}$ comprises higher orders. Constants can always be retained until the final centering. All claims about coefficients of a Wick polynomial below bound its expansion in ordinary slots also, by $\ell^2$ bounds for the contractions of normalized tests. Conversely extracting Wick degrees at bounded degree is bounded in this representation. Higher-order tails will be controlled separately.

For initialization take $l_0=\lceil t^\eta\rceil$ with $\eta>0$ sufficiently small. The proof of the common-scale movement estimates (100)–(106) works at every fixed positive lower exponent: in (102) take the exponent of enlargement smaller than that lower exponent and the available upper margin. At the first scale one can also use §15 directly for (10). Eliminate the three original words as in (19)–(22) with the order and stencils of §9.2, using the original rule (17) near the source. At order one smooth the remaining points by zero-order convolution, then project the Wick quadratic by (85). The calculation of (59) and §25.1 gives exactly the $W$-difference in (89) on the projected input. Treat $-gL_5,-gL_6$ in the same way at coupling order one, so their linear-face quadratics there are evaluated on the very same projected input. All stencils are inside its Maxwell interior. This yields $gD_{l_0}^{(2)}$. The remaining fourth Wick degree is $W_{l_0}$, bounded by $\mathcal L g l_0^{-7}$ from the raw order-one coefficient mass $\mathcal L l_0$ in §9.2 and four factors $l_0^{-2}$. In particular **no** fourth-degree contraction error of order $g$ is propagated as an arbitrary quadratic.

At initialization higher orders may be estimated crudely. For each fixed $J$ there is a fixed $C_J$ such that the normalized bounds through order $J-1$ at $j\ge2$ are $\mathcal L g^j l_0^{C_J}$, parity $3+j$ modulo two and degree at most $3+j$. The raw tail is at most $\mathcal L g^J l_0^{C_J}$. To see this use the finite rules and summation bounds of §§4.2–4.3 with (85) on the quadratic, expanding the fixed extra words by peeling, and retain all the smoothed outputs. The order costs and degrees in those rules justify these polynomial bounds without an estimate uniform as $J$ increases. Parity is preserved because an insertion of order $i$ adds $i$ to degree modulo two and a scalar contraction removes two. This observation also applies to (95)–(96), and the two subtractions begin at coupling order one with even degree.

Now move $l$ to $m$, $K=m/l$ large enough for all the previous boxes to fit in the Maxwell interior. For the three slots of $H_l$ prescribe exactly $s_i(m)$ as in §19.2. Their compact potentials are the two differences applied to $(a_{R_m}-a_{R_l})*f_i$. The sup and mass bounds for prescribed replacements follow also directly since this kernel difference vanishes inside radius $R_l-O(1)$ and each further row difference gains $C/l$ there. Charge a fixed power of $K$. Zeroth-order contractions vanish by the determinant. At positive order $i$ the normalized bound from §23.3 is
\[
                         \mathcal L K^C m^{-8} e_m^i .         \tag{115}
\]
For order one retain its quadratic Wick coefficient and project both its inputs by (85). Prior to projection their normalized coefficient bound, now including $g$, is at most (115) for $i=1$. That bound is for the **whole smoothed polynomial**, and extracting the quadratic costs only a fixed factor. Extra coupling increments from the projection again satisfy (115) at the resulting orders by §23.3. The pure fourth Wick part goes into $W_m$ with bound (115) for $i=1$. For this application one may finish the zero-order operations on all slots after the first positive step, using ordinary smoothing on any raw factors. The proof of §23.3 covers this choice. In particular line slots can be opened at the moment of smoothing and their surviving linear tests summed with the line weights. Zero-order contractions of a line were already counted in §21.3.

Evaluate the projected quadratic on $Y=\mathcal P_m X$. By §25.1 the value is exactly $g$ times
\[
   \sum_{i<j}\epsilon_{a_1a_2a_3}
   \{W(s_i(l),s_j(l);P)-W(s_i(m),s_j(m);P)\}^{a_i a_j}
                          \ell_{f_k}(Y)^{a_k} .                \tag{116}
\]
Here $dP=Y$ on the box. Both initial and final words are actual tree transports of faces and the intermediate zero-order smoothings do not affect their on-shell Wick coefficient. Explicitly, for a pair the first elimination contributes $W(s_i(l)-s_i(m),s_j(l);P)$ and the later one $W(s_i(m),s_j(l)-s_j(m);P)$. The root derivative and action terms combine as in (59). The unpaired slot agrees on $Y$ because all prescribed displacements vanish there. This proves (116) before discarding any contraction term.

Apply (85) to the two slots of $g D_l^{(2)}(\mathcal P_l X)$. At zero order this adds $gD_l^{(2)}(Y)$ up to a constant since $\mathcal P_l Y=Y$ on the previous box as proved in §19.2. Together with (116) it gives exactly $gD_m^{(2)}(Y)$. The starting bound $\mathcal L g l^{-7}$ is at most $\mathcal L K^7 m^{-8} e_m$, so positive orders fit (115) as well. Transfer $W_l$ by ordinary convolution, coherently on its Wick factors. At zero order it remains a pure fourth Wick degree with coefficient bound multiplied by $C K^{-8}$, by the residual sup estimate per slot. All positive increments are bounded by $\mathcal L K^C e_m^i$ times its input bound, using §23.3 at increment $i$. This establishes the transport of both first-order pieces, including the fourth degree.

### 25.3 Higher orders and the choice of margins

Here are explicit power budgets for the iteration. Up to losses specified next, the respective bounds for $W_m,E_{2,m},E_{\ge3,m}$ are
\[
       m^{-8}e_m=g m^{-13/2},\qquad
       m^{-8}e_m^2=g^2 m^{-5},\qquad
       m^{-8}e_m^3=g^3 m^{-7/2}.                              \tag{117}
\]
Their zero-order propagation factors are at most $C K^{-8}$, $C K^{-6}$ and $C K^{-4}$. For the middle estimate, an invariant odd polynomial after zero-order substitution has no term of degree one, even after contractions. For the last estimate a centered invariant has at least two surviving slots. The power in each propagation factor suffices for the corresponding power of $m$ in (117).

For detail put $\xi=1/2-3\beta/2>0$ and choose $a>0$ so small that $100a<\xi$. Give coefficients an additional weight $t^{\rho d}$ at degree $d$, $0<\rho<a/20$. For $W_m$ assign degree four to the whole Wick product. Choose fixed $d_*$ with $\rho d_*>30$. All movement estimates through a sufficiently high fixed order can be used with any required $L^p$ tail $O(t^{-12})$ by §23.3. Choose that order first with all extra scale-change factors allowed a loss $t^a$. This is possible since $e_m\le C t^{-\xi}$, the raw tail loss in $m$ is fixed, and $d_*$ is fixed. Choose the initialization order likewise, and then $0<\eta<1/16$ so small that the initialization powers $l_0^{C_J+10}$ cost at most $C t^a$. For example the contributions from orders $j\ge3$ at initialization, after weighting, are then at most $\mathcal L t^{2a}g^3 l_0^{-7/2}$ by the factor $g^{j-3}t^{\rho(3+j)}$. Order two and $W_{l_0}$ fit their weighted bounds in (117) with the same loss.

Choose $\delta>0$ so small that for $K\le2t^\delta$ every fixed product of scale-change factors used within one transition costs at most $C t^a$, including the conversion of the powers in (117) from $l$ to $m$ for positive increments, and $K^{2d_*+8}\le C t^a$. The choices are finite. Use a fixed number of steps on the geometric progression from $l_0$ to $n$ exceeding $(1/3-\eta)/\delta$, rounded to integers. Then $K$ tends to infinity uniformly because $n\ge t^{1/8}$. All support fractions and buffers may be chosen fixed for the required operations. The last box and its additional smoothing supports lie strictly in the disjoint insertion ball.

The positive propagation of any previous high-order error on degrees $\le d_*$ multiplies its weighted bound in total by at most $\mathcal L K^{2d_*} t^{-\xi+\rho}\le\mathcal L K^{-4}$. This uses the increase of at most $i$ degrees at increment $i$. Contributions of (115), including the extra projection, cost at most $\mathcal L t^{2a}$ times the respective budgets after weighting, by degree $\le3+i$ and the extra powers of $e_m$ for $i>3$. For transport of $W_l$ a positive increment deposits into order two or higher, and for $E_{2,l}$ only into higher orders. These deposits cost at most $\mathcal L t^{2a}$ times the new budget times the preceding budget's loss factor, by the increments in §23.3 and the allowed $K$ factors. Thus **only two** transfers between the three budgets can multiply losses along a branch. All same-budget propagation costs only fixed constants and logarithms after the corresponding normalization (117). Since the number of scales is fixed, a common loss $\mathcal L t^{8a}$ suffices. Discard newly produced degrees above $d_*$ after each step using the weighted bound and (100), for an additional loss at most $\mathcal L t^{-30}$ times that bound in ordinary norm. This operation can be done by homogeneous degree and preserves invariance. Raw and discarded errors can be left in their original boxes, with all subsequent replacements performed on the other summands. This proves (117) with the asserted harmless losses. The retained $g D_m^{(2)}$ costs at most $\mathcal L g m^{-7}$, also within the first budget. Since $t^{8a}e_n$ has strict power decay, the first assertion of (113) follows.

For $L_j$ the same proof is shorter. Use the finitely many products of two differentiated rows of total difference order $j-4$. At each step prescribe their new ordinary residuals exactly. The zeroth-order internal contraction is constant. The leading normalized bounds are $C m^{-j}$ and the positive deposits at order $i$ are bounded by $\mathcal L K^C m^{-j}e_m^i$ since the row orders in the displacement estimates are now $0,1$ or $2$. At initialization use the fixed local words, giving the same crude fixed-order bounds with the small initialization loss as above. Group the errors into first order and higher with budgets $g m^{3/2-j}$ and $g^2 m^{3-j}$. First order is odd, hence has propagation factor $C K^{-6}$. Higher orders use $C K^{-4}$. Both suffice since $j\le6$. The weighted argument just given has only one transfer between budgets. This proves the other assertions of (113).

## 26. The two upper exits and the later spectral scale

**PROVED on paper.** Let $P_n^{(r)}$ be the centered pair of $J_r$ at delay $2n$ for $r=1,2$ and $P_n^{(0)}=P_n^{\rm old}$. Continue to use the *same* three-colour free determinant pair $G_n^{\rm old}$ for the linearization at $g=0$. The additional local terms in (112) explicitly carry $g$, and (113) and the cross correlations below separate their effects. In particular the second exit concerns exactly the diagnostic (82) which was fixed before the second calculation. For every fixed $1/8\le\beta<1/3$ there is a $\zeta>0$ such that, uniformly on $t^{1/8}\le n\le C t^\beta$,
\[
 \begin{split}
 P_n^{(2)}&=G_n^{\rm old}+O(t^{-\zeta} n^{-16}),\\
 P_n^{(1)}&=G_n^{\rm old}+c_6 g^2 n^{-12}
               +O\big(t^{-\zeta}(n^{-16}+g^2 n^{-12})\big),\\
 P_n^{(0)}&=G_n^{\rm old}+c_{\rm old} g^2 n^{-10}
               +O\big(t^{-\zeta}(n^{-16}+g^2 n^{-10})\big).
 \end{split}                                                   \tag{118}
\]
Here the actual laws can be chosen anew at each $t$ as in §17. No matching of the choices across $t$ is needed.

Apply §23.4 to (113) at the two ends, absorbing logarithms by decreasing $\zeta$. The leading representatives have normalized coefficient sums $O(n^{-8}),O(n^{-5}),O(n^{-6})$. Undo the free replacements against the exterior as in §4.4. In particular the two mixed pairs $\operatorname{Cov}(J_2,L_j)$ are $O(t^{-\zeta} n^{-8-j})$ by odd total Gaussian degree. The free quadratic pair estimates for $j=5,6$ have errors $O(n^{-1})$ relative to their displayed leading terms. Indeed these are now **fixed finite stencils**, so apply the differentiated kernel estimate of §5.1 and Taylor expansion after moving each difference to its cross kernel. There are two crossings, and the leading values are the ones computed in (83) and (111). For $j=5$ or $6$ all row differences survive on crossing kernels since the internal contractions are removed by centering. Thus
\[
 \operatorname{Cov}(L_j,L_j)
       = (c_j+O(t^{-\zeta}))n^{-2j},\qquad c_5=c_{\rm old}.
\]
The remaining mixed quadratic pair is $O(n^{-11})$ by the same normalized bounds and comparison. Expand (112), using $2ab\le a^2+b^2$ for the mixed errors. This proves (118). For instance the delayed correlation coefficient of $J_1$ with $L_6$ tends to $+1$ whenever $n/t^{1/4}\to\infty$ in this range. This is a test on the interacting law of the origin of the second exit.

In particular (69), (71), (77)–(80) for the original determinant extend to **every fixed $\beta<1/3$** with the same lower restriction $\alpha>3/20$ for the signed comparison. Below a fixed power between $1/6$ and $1/4$ use §16. Above that power (118) already gives the relative error needed for the slow term. The original signed log excess can therefore reach $(6\beta-1)\log t+O(1)$ throughout the enlarged range.

For the second exit put
\[
       y_n=\frac{c_6 n^4}{A_{\rm old}t},\qquad
       q_n^{(r)}=\frac{P_{2n}^{(r)}}{P_n^{(r)}} .
\]
For each $1/4<\beta<1/3$ there exists a fixed $\alpha<1/4$ such that on $t^\alpha\le n\le t^\beta$
\[
 \boxed{\displaystyle
  P_n^{(1)}-G_n^{\rm old}=(c_6+o(1))t^{-1}n^{-12},\qquad
      \frac{q_n^{(1)}}{2^{-16}}-1=(15+o(1))\frac{y_n}{1+y_n}.} \tag{119}
\]
The ratio formula holds also relative to the exact free lattice ratio. Indeed take $\alpha>1/8$ with $1-4\alpha<\min(\zeta,\alpha)$ in (118), allowing the fixed enlargement for the doubled delay. The error relative to the excess then vanishes, including the lattice error $O(n^{-1})$. The increase of the normalized ratio on doubling is $(15^2+o(1))y_n/((1+y_n)(1+16y_n))$ on every bounded $y_n$ interval in this range, as follows by subtraction. Each log excess is positive throughout (119), and by telescoping against the lattice pair their sum to the last doubling at or below $t^\beta$ is
\[
                         (4\beta-1)\log t+O(1) .              \tag{120}
\]
For the constant free reference, summing the $O(n^{-1})$ errors on dyadic scales leaves this unchanged.

The first integer exit after any sufficiently large fixed launch is on the **high side**, at
\[
                n_1\sim (A_{\rm old} t/(14 c_6))^{1/4}.       \tag{121}
\]
Indeed $(1+16y)/(1+y)=2$ at $y=1/14$. Use (118) and the fixed-fraction margins in the first-exit argument of §6. The smaller scales for $J_1$ are covered by §§18–19 and the fixed-delay limit. The twice-subtracted reading stays in the band from such a launch through every $t^\beta$, $\beta<1/3$. To cover $n<t^{1/8}$ for this last assertion one needs a bound for $L_6$ there. For a diverging such $n$ smooth its two rows by §4.3. The centered zeroth-order representative costs $\mathcal L n^{-6}$ by moving their two differences to the kernels. The positive-order cost is at most $\mathcal L g n^{-2}$ by the point budget $n^{2i}$ and at least two surviving slots, plus an arbitrarily small raw tail. Thus the change $g L_6$ relative to the $n^{-8}$ scale costs at most $\mathcal L(g n^2+g^2 n^6)$, tending to zero. In applying this estimate one can take the $J_1$ representative of §18.3 on the same disjoint balls. At fixed delays (2) suffices for both subtractions. This proves the band assertion without assuming a monotone ratio on integer scales.

**PROVED · spectral limit.** The two-step spectral probability for $J_1$ at the first exit tends to
\[
                    \frac{14\,\Gamma(16,2)+\Gamma(12,2)}{15} . \tag{122}
\]
More generally for $y_n\to y$ the mixture has weights $1/(1+y),y/(1+y)$ in the extended range. For $J_2$ there is only $\Gamma(16,2)$. For the original determinant the law (80) now holds through all these powers. To see this, use the reflected Hilbert space argument of §3 with any fixed initial shift large enough for the whole local source. The ratio of correlations at $(j+1)n$ and $n$ for each fixed integer $j\ge0$ is still the $j$th moment of $e^{-2E}$ in the probability weighted at $n$. Equation (118) or its smaller-delay versions give those moments exactly in the limit. Polynomial density and the Gamma integral as in §10.1 prove the assertions, including the infinite-weight-ratio case. In particular in **each of these three channels** the infimum of the strictly positive lattice-energy support is $o(t^{-\beta})$ for each $0<\beta<1/3$ by testing $(\varepsilon/2,\varepsilon)$ at $n=\lfloor t^\beta\rfloor$. All these conclusions concern those channels in lattice units. Even the second exit does not place a positive lower edge under the energy law in its own units.

## 27. A shorter finite sign certificate

**PROVED on paper by exact integers, Lean unrun.** Here is a second, variational proof of the strict sign used by both exit calculations. It replaces the large partial sum and tail bound of (67). It shares the reduction to (66) and the one-circle moment identity, so it does not independently check the derivation of (65)–(66).

Set
\[
 P=C b(3-b)(L T_3+T_4)/2,\quad Q=b^4/64,\quad H=P+L^4 Q .
\]
Then $H\ge0$. For $b\le3$ this follows from the signs. For $b>3$, (66) and the bounds $T_3\le3L^2,T_4\le4L^3$ of §13.4 give $-P/L^4\le(7/2)(b-3)$, since $b/L\le1$. Also $b^4-256(b-3)=(b-4)^2(b^2+8b+48)$. For **any** polynomial $z$ we therefore have
\[
 I\ \ge\ \mathbb E[ H(2z(L)-L^4 z(L)^2)-Q].
                                                               \tag{123}
\]
The difference of the integrands is $H(1-L^4 z(L))^2/L^4$ off the null set $L=0$. There is no series remainder.

Take $z(L)=\sum_{j=0}^{25} v_j (L/16)^j/2^{40}$ with the explicit integers $v_j$ listed as `witness` in [Square.lean](work/Square.lean) and in [certificate.log](work/certificate.log). Here is the full arithmetic specification of the check. Write $M_j(n)=\binom{2(n+j)}{n+j}$, $W_j=4M_j-M_{j+1}$, $R_j=3M_j-M_{j+1}$. Use a product of four arrays to denote the binomial convolution of §13.4 in all four factors, **without** the sum over $m$ there. With subscripts on arrays in the order $a,d,b,c$, put
\[
\begin{split}
 u&=2(W_0M_0R_3W_0+W_0M_0R_2W_1+M_2M_0R_2W_0-M_1M_1R_2W_0),\\
 v&=4(W_1M_0R_2W_1+W_1M_0R_1W_2+2W_1M_1R_1W_1),\\
 h_n&=2(u(n+1)+v(n))+(M_0M_0M_4M_0)(n+4).
\end{split}
\]
Here $v$ without a subscript is a moment array distinct from the witness integers. The constant Fourier coefficients of $x^{n+j}$ give $M_j(n)$, so these are the ordinary moments in powers of $L$. Direct expansion of $T_3,T_4$ with $a,d$ symmetry gives $h_n=64\mathbb E[H L^n]$, and $64\mathbb E Q=70$. Put $d_0=2^{40}16^{25}$ and $z_i=v_i16^{25-i}$. The integer numerator of (123) over $64d_0^2$ is
\[
       2d_0\sum_i z_i h_i-\sum_{i,j}z_i z_j h_{i+j+4}-70d_0^2
        =3091890325458951685429024482985170646721763635046397965804991673412204967496253440.
\]
The largest $h$ index needed is 54, hence the arrays before shifts need indices only through 58. Integer division gives $24868$ after scaling the bound by $10^9$ and rounding down. In particular $I>24000/10^9>0$.

[variational.py](work/variational.py) selects a witness by solving $ \sum_j h_{i+j+4}\lambda_j=h_i$ over the rationals. The exploratory [log](work/variational.log) includes negative lower bounds at shorter lengths, including 24. [certificate.py](work/certificate.py) rounds the 26 scaled coefficients exactly, evaluates the displayed quadratic using the rounded values, and writes [Square.lean](work/Square.lean). Optimality of the witness and the linear solver are irrelevant to the proof. The Lean source uses integer convolution, the cleared square and endpoint identities, and the second threshold. **No Lean file has been run.** This is an alternative smaller check of the sign, not a kernel result.

## 28. Seeing the second exit without any subtraction in the detector

**PROVED.** Let $\iota$ invert the spatial coordinates at the insertion, reversing every affected oriented link. Since $J_{\rm old}$ is even in time, this has the same effect there as full inversion. Take
\[
           J_+=\tfrac12(J_{\rm old}+\iota J_{\rm old}).
                                                               \tag{124}
\]
Use exactly this word average in both experiments, replacing every face by its ordinary linear curl in the three-colour free experiment as in the question. Even the overall $g^{-3}$ may be omitted from the two actual terms. There is no coupling-dependent admixture. The entire second-exit result (119)–(122) holds for $J_+$ with its **own** free lattice pair $G_n^+$ in place of $G_n^{\rm old}$.

Indeed $L_5$ is odd under full inversion, including its actual transports. Conjugated clovers are even under reversing both face axes and the covariant central difference is odd. Thus
\[
 J_+=(J_2+\iota J_2)/2+g(L_6+\iota L_6)/2 .
\]
The leading free determinant is unchanged on inversion: the two differentiated rows each change sign and the rectangle does not. Hence $G_n^+=A_{\rm old} n^{-16}(1+O(n^{-1}))$ by the free kernel calculation, also for the cross terms between the two choices of orientation. The leading quadratic (107) is even under inversion by its total of two derivatives. The same calculation at this end gives $c_6 n^{-12}(1+O(n^{-1}))$ for the free pair of the averaged quadratic. Apply the two representative identities (113) and their inverted versions at either end. The joint moment estimate §23.4 includes different corners and orders, so the parity cancellation of the mixed Gaussian term still holds. This proves the middle line of (118) with $P_n^+,G_n^+$ in place of $P_n^{(1)},G_n^{\rm old}$. Below $t^{1/8}$ use (87) and its reflected version for $J_1$, whose spatial inversion average is also $J_+$. Its leading free representatives give the stated free lattice pair by undoing the disjoint eliminations. For fixed delays the convergence follows from (9). This proves the first-exit and energy assertions by the same inequalities as in §26. The result uses only coordinate reflections of the actual state.

**PROVED · a different calibration for (82).** The $g=0$ reference for $J_1$ suppresses its explicit counterterm. If the free experiment **also** subtracts $g L_5^0$ at each $t$, the conclusion about the direction of the first relative change is different. Let $\widehat G_n$ be that pair and $\widehat q_n=\widehat G_{2n}/\widehat G_n$. Then, exactly, by odd Gaussian degree,
\[
                   \widehat G_n=G_n^{\rm old}
                                      +g^2\operatorname{Cov}_0(L_5^0,L_5^0).
\]
For any fixed $1/6<\beta'<1/4$ and some $\alpha'<1/6$, uniformly on $t^{\alpha'}\le n\le t^{\beta'}$,
\[
      \frac{q_n^{(1)}}{\widehat q_n}-1
             =-(63+o(1))\frac{x}{1+64x},
             \qquad x=c_5 n^6/(A_{\rm old}t).                 \tag{125}
\]
Indeed the calibrated free ratio divided by the original free ratio is $(1+64x)/(1+x)$ up to relative $O(n^{-1})$ by the differentiated free kernel estimate. In the actual pair the extra term from $L_6$ relative to $G_n^{\rm old}$ is $O(n^4/t)$, and the remaining relative error $O(t^{-\zeta})$ by (118). Choose $\alpha'>1/8$ such that $1-6\alpha'<\min(\zeta,\alpha',1-4\beta')$. These errors are then $o(x/(1+x))$. The sum of the log ratios in (125) from that lower power to the last doubling at or below the upper power is $-(6\beta'-1)\log t+O(1)$ by telescoping. This is a downward change **relative to the modified comparator**. The actual pair still has no low-side exit there. Formula (124) avoids this distinction altogether.

## 29. Reading the sign before squaring it

**PROVED.** There are fixed local quadratic probes that give the two opposite signed matrix elements of the action calculated in (64) and (110), now as cross-correlations of actual neutral readings. We construct the probes by finite linear algebra in the *free* theory. Their definitions use neither $I$ nor Wilson expectations.

For $j=5,6$ take the finite-dimensional real space of colour-dot-product quadratic differential expressions on two Maxwell curvatures with a total of $j-4$ derivatives, even in time and $x$ and odd under their interchange. Give this space the positive semidefinite symmetric form from the reflected free pair at times $\pm1$, with internal constants discarded and the full two-matchings normalization of (62). On its null space the evaluations on any two transverse wave jets vanish by the squared-integral argument. Define linear functionals on expressions as follows.

* For $j=5$ take the mixed coefficient on the constant and derivative inputs of (63), including the constant $yz$ field.
* For $j=6$ take the mixed coefficient on the two pure derivatives of §24.2.

Here a mixed coefficient of a quadratic $Q$ is $Q(A+B)-Q(A)-Q(B)$. Both functionals annihilate the null spaces, since all indicated inputs are in the respective spans of the wave jets by §§13.4 and 24.2. Choose any basis modulo that null space from the dimension's elementary dot products averaged with the stated symmetry signs, and solve the finite Gram system with the functional values as right side. Equivalently discard each dependent element of a fixed lexicographic list in order. The restricted Gram matrix is positive definite, so this defines an expression $T_j^0$. Its pairing with any expression of the indicated symmetry is precisely the corresponding mixed coefficient. This construction uses only derivatives of the free kernel at displacement two. Realize $T_j$ as an actual local reading by the interpolation, transport and signed averaging of §24.1, extracting orders adding to $j-4$ even for $j=5$.

The proof of (113) for $L_j$ uses only its order of differences, two colour slots and finite local stencil. It applies unchanged to $T_j$. Using that comparison and the definition of the Gram pairing gives, for each fixed $b>0$ and $\beta<1/3$ on the respective nonempty intervals,
\[
 \begin{array}{ll}
 \displaystyle \frac{n^{10}}g\operatorname{Cov}(J_{\rm old},T_5)
                       =-8I+o(1),& b\,t^{1/6}\le n\le t^\beta,\\[4pt]
 \displaystyle \frac{n^{12}}g\operatorname{Cov}(J_+,T_6)
                       =+8I+o(1),& b\,t^{1/4}\le n\le t^\beta .
 \end{array}                                                    \tag{126}
\]
Indeed $\operatorname{Cov}(J_2,T_j)=O(t^{-\zeta} n^{-8-j})$ since the Gaussian part is odd, and likewise for the inversion averages with the chosen time parity. Dividing by $g n^{-2j}$ costs only a bounded factor on each indicated interval. The $gL_6$ contribution to the first line costs $O(n^{-1})$ after this division. The remaining pairs are exactly the two reflected Gram evaluations to vanishing error by (113) and the fixed-stencil limit. This proves (126). Both corresponding three-colour Gaussian cross pairs vanish at every separation by parity with the cubic linearization of (124) or §9.1. Thus the two signs can be detected at the level of the measured fields without recovering them from a squared norm. These signs are in the conventions of the explicitly specified probes.

**PROVED · measuring the fraction that is left.** For instance use just $L_5,L_6$ as the lower-order comparison space at delay $2n$. Let
\[
 V_n=\inf_{a,b\in\mathbb R}\operatorname{Cov}
       (J_{\rm old}-aL_5-bL_6,J_{\rm old}-aL_5-bL_6)
\]
with the same delay on both arguments. Then uniformly on the power interval of (118),
\[
                V_n=(1+O(t^{-\zeta'})) G_n^{\rm old}           \tag{127}
\]
for some $\zeta'>0$. Indeed the Gram matrix of $n^5 L_5,n^6 L_6$ tends to $\mathrm{diag}(c_5,c_6)$. Its off-diagonal leading term vanishes by spatial inversion of the continuum fields, since the total derivative orders are one and two and both are time even. Positivity of the diagonal terms was proved above. The cross vector with $n^8 J_2$ is $O(t^{-\zeta})$ by §26. The span of the adjustable terms is unchanged on translating the coefficients by those in (112). Completing the square in the positive definite matrix proves (127). This variational measurement of the faster component does not require accurate knowledge of the magnitudes of the two coefficients in (112). Since optimizing at each delay changes the observable, no transfer spectral measure for the sequence $V_n$ itself is assumed.

## 30. Attacking the next loss at the third power threshold

The expansion in §21 counts $D$ framed links at cost $g\sqrt D$ each. Is there an actual loss of frame coherence at that scale? The following bounds give a partial answer in the **original** Wilson law. They do not yet extend (118).

**PROVED.** In this section take any fixed $\lambda<2/5$, $4\le D\le Ct^\lambda$. In one ordered tree in an $O(D)$ box the following hold in every fixed $L^p$, with deterministic weights bounded by one. A line or plane may be any coordinate line or plane, with any fixed face orientation.
\[
 \begin{split}
  \left\|\sum_{\text{line segment of length }r} f_z X_z\right\|_p
                          &\le\mathcal L \sqrt r,\qquad 1\le r\le C D,\\
  \left\|\sum_{\text{planar set of }M\text{ sites}} f_z X_z\right\|_p
                          &\le\mathcal L(\sqrt M+M D^{-3/4}),\\
  \|1-U_{\rm loop}\|_p    &\le\mathcal L gD^{5/4}.
 \end{split}                                                   \tag{128}
\]
The last bound is for a closed path of a fixed bounded number of straight coordinate segments of total length $O(D)$. It includes a change of tree with a bounded-segment joining path. Consequently $1-\mathbb E\operatorname{Re}U_{\rm loop}\le\mathcal L g^2 D^{5/2}$ even at the former barrier. Here $\mathcal L$ can depend on $\lambda,p$ and the fixed number of segments. We use $gD^{5/4}\le C t^{-\epsilon}$ for some $\epsilon>0$.

### 30.1 Short smoothing on a long line

Repeat §21.1 with $b=\lceil D^{1/4}\rceil$. The crude two-deviation estimate for the framed edge itself would be insufficient. For the ordered product of peeled faces $P_i$ put $A_k=\sum_{i\le k}(P_i-1)$. The suffix expansion followed by summation by parts gives
\[
   \left|\prod_i P_i-1-A_{\rm last}\right|
                     \le\sum_{k<{\rm last}} |A_k|\,|P_{k+1}-1|.
\]
Indeed telescope with the unexpanded suffix on the right, and difference successive suffixes. Every prefix has the same bounded-segment property as the full strip. Its imaginary sum costs $C g M_q$ and its real sum costs $\mathcal L g^2 D$, where $M_q$ is the line supremum of §21.1. Hence $\|1-V_a\|_q\le\mathcal L g(1+M_{2q})$ since $gD$ is bounded. The right side may use enlarged support constants as there.

For a length $r$ line the bounds in the moment inequality of §21.1 now give
\[
 \|F\|_p\le\mathcal L(\sqrt r +r b^{-2}
                                      +g r b(1+M_{4p})).
\]
Indeed the incidence is $O(r)$ and the derivative error is at most $\mathcal L grD\le\mathcal L r$ by (3) and the pointwise potential bound. The residual uses local averages and the last $O(b)$ links just as before. Taking the supremum first, $Db^{-2}\le C\sqrt D$ and $gDb$ has a power saving. Iterate with larger moments a fixed number of times, obtaining $M_p\le\mathcal L\sqrt D$ and $\|1-V_a\|_p\le\mathcal L g\sqrt D$. Returning to the inequality with length $r$ gives the first line of (128) since $r/\sqrt D\le C\sqrt r$. The same comparison of trees at a local average gives, directly for any scale $s$ used below,
\[
             \|(f_s,X)\|_p\le
                   \mathcal L (s^{-2}+g\sqrt D\,s),           \tag{129}
\]
where $f_s$ has mass $O(1)$ and sup bound $C s^{-4}$ in an $O(s)$ box. The local estimate uses §15 since $s\le C D^{2/5}\le C t^{4/25}$ here. In particular at $s=b$ this costs $\mathcal L D^{-1/2}$.

### 30.2 One further equation inside the surface error

Put $B=\lceil D^{2/5}\rceil$. Test a component $F$ of the planar sum against $F^{p-1}$, $p$ even. Use (95) with the compact point convolution at $B$. The two potentials have mass at most $C M B$ and bounded sup by summing the inverse cube on the plane. The deterministic incidence derivative on $F$ is $O(M)$ by projection, and the derivative errors cost $\mathcal L gD M\le\mathcal L M$ by (3). For the residual we need a better bound than taking (129) directly at $B$. Subdivide the residual averages by testing the equation inside them, as follows.

At either the first step or any displacement with potentials of mass $O(M B)$, the action and cube errors per unit of potential have the form
\[
                     \sum X_z K_z + O_{L^q}(\mathcal L g),    \tag{130}
\]
with boundedly many terms and deterministic component contractions. Here $K_z$ is an entry of a bounded product of nearby framed links or its rotation matrix minus the identity entry, so $\|K_z\|_q\le\mathcal L g\sqrt D$. This follows **without expanding a strip** by the incident insertion and the transported cube product in §21.2. Products with two face deviations after division by $g$ cost $\mathcal L g$ by (2). For a point generator $v'$ of cutoff $b$,
\[
                         |D_{v'} K_z|\le C g
\]
pointwise. Each framed edge has its own bounded incident variation plus the two path sums, bounded by the inverse cube on a line. All group factors have norm one.

Now apply (95) to the explicit $X_z$ in (130) with this smaller cutoff $b$. Its residual and new action and cube errors cost $\mathcal L D^{-1/2}$ in norm by (129) and $g\sqrt D\, b\le C D^{-1/2}$. The derivative on $K_z$ costs $C g$. A derivative reaching $F$ costs at most $\mathcal L(1+gM)$: the incidence is summable on the plane, the incident correction costs $\mathcal L g\sqrt D$ by the inverse cube on that plane, and each path rotation costs $O(g)$ before the face norm. This gives
\[
 |\mathbb E\, X_z K_z F^{p-1}|
   \le\mathcal L\{g A^{p-1}+g\sqrt D(1+gM)A^{p-2}\},
               \qquad A=\|F\|_p.                              \tag{131}
\]
In particular one power of $D^{1/2}$ was removed from the linear error. The derivative on the other test has been kept, including the full path factor.

For the residual at $B$ we use an estimate for a global-frame average at $B$ that avoids the last term of (129). Partition a cube containing that average into dyadic subcubes down to unit size (start with a power of two comparable to $B$). At each size $s$ use for each subcube the average in its own ordered tree, joined to the large root by its global path, and sum with the original weights. The local bound is $\mathcal L(s/B)^4 s^{-2}$ per subcube by §15 and (2). For parent and child trees, insert the parent-tree path from parent root to child root. The rotation discrepancy from the two joining paths costs $\mathcal L g\sqrt D\,s$, common on that child. For the remaining discrepancy between the parent path and the concatenated local paths inside the parent, the loop has length $O(s)$ and lies entirely in a box of size $O(s)$. We claim its norm of deviation from one is at most $\mathcal L g s$.

To verify this local claim directly, use a tree inside the parent and (95) for a planar sum there with cutoff $s$ and at most $C s^2$ faces. Each potential has bounded sup norm and mass at most $C s^3$. The translated residual averages in the same local tree cost $\mathcal L s^{-2}$ each by §15, the action and closure errors in ordinary norm cost $\mathcal L g s^{7/2}$ by the local line estimate (94), and the derivative in the moment calculation costs $\mathcal L s^2$ by the same argument as for $F$. Since $s\le C D^{2/5}$ and $g s^{5/2}$ is bounded, this gives norm $\mathcal L s$ for the planar sum. Peel each link on a straight segment in this tree. Its linear part summed on the segment uses a bounded number of planar sums with bounded weights: the varying segment coordinate $\mu$ fixes that coordinate on each of the strips in later directions. Hence it costs $\mathcal L g s$. The crude peeling remainder costs $\mathcal L g^2 s^3$ on the segment. The product error beyond adding its link deviations costs $\mathcal L g^2 s^3$ as well by two telescopings with (94). Since $g s^2$ is bounded these estimates prove the local claim by summing over the bounded number of segments. Conjugation by a common frame preserves the distance from identity.

Thus the change between parent and child sums, over all children at one scale, costs at most $\mathcal L(g\sqrt D/s +g s)$ by Hölder, using the child average for the common discrepancy and the raw face moment for the local discrepancy. At unit size the root at the lower corner gives exactly the original global frame. Summing dyadically, the residual average at $B$ has norm bounded by
\[
        \mathcal L(B^{-2}+g\sqrt D+g B).
\]
This is at most $\mathcal L D^{-3/4}$. In particular the $M$ translated residuals of the surface test cost at most $\mathcal L M D^{-3/4}$, including the case of irregular planar weights.

It remains to combine the bounds. Using (130)–(131) in the moment test gives
\[
 A^p\le\mathcal L\big[
   M(D^{-3/4}+g B) A^{p-1}
      +(M+ M B g\sqrt D(1+gM))A^{p-2}\big].
\]
Here $gB\le C D^{-17/20}$, $Bg\sqrt D\le C$ and $Bg^2\sqrt D\le C D^{-8/5}$. Solving gives the second estimate of (128). In particular this bound contains a cost for a derivative on the external test even if its path shares a long initial portion with the others.

### 30.3 From sums of links to path products

For any subinterval of $r$ links on one straight segment, write the sum of the link deviations $V_a^{\pm1}-1$. Its linear part from peeling is $g$ times a bounded number of weighted planar sums of at most $C r D$ sites as in the local argument above. The remainder at a single edge has norm $\mathcal L g^2 D^{3/2}$ by the prefix summation by parts in §30.1 and the proved line norms, including the sum of real deviations. Thus the sum on this interval costs
\[
   \mathcal L \big(g\sqrt{rD}+g rD^{1/4}+ g^2 rD^{3/2}\big)
              \le\mathcal L gD^{5/4}\sqrt{r/D}.                \tag{132}
\]
It would be insufficient here to bound the product error by the square of the sum of absolute link deviations.

Bisect the interval recursively into a balanced binary tree. Pad by identities to a power of two of size comparable to $D$, including subsegments as needed. Let $Z$ be the maximum of the absolute sums in (132) divided by $\sqrt{r/D}$ over these dyadic intervals. For any fixed $p$ one can bound this maximum without a power loss in the conclusion by the following two-step argument. At first use a large moment $q$ and the union bound, so $\|Z\|_q\le\mathcal L D^{1/q}gD^{5/4}$. Outside an event of probability $O(t^{-M_0})$ for arbitrarily large fixed $M_0$, we therefore have $Z\le t^{-\epsilon/2}$ by choosing $q$ sufficiently large. On that good event, every dyadic subproduct differs from identity by at most $2Z\sqrt{r/D}$. Indeed expand the product minus one as the sum of all singleton deviations plus at each inner node the product of its two child deviations. By induction on depth the latter terms inside an interval of size $r$ sum in norm to at most $C Z^2(r/D)\log(2D)$, since counts times child lengths are bounded by $r$ per level. This fits the second copy of $Z\sqrt{r/D}$ for large $t$. For the whole segment use (132) itself for the linear sum, and bound the accumulated error in $L^p$ by $C\log(2D)\|Z\|_{2q}^2$ with $q\ge p$ large enough that $D^{1/q}gD^{5/4}$ stays bounded. The bad event costs at most twice its probability to power $1/p$ by unitarity. This proves the segment bound in (128) up to logs and hence the closed-loop bound, since in the tree the product of the segments around a closed path is conjugate to its holonomy. The trace assertion follows from the unit quaternion identity in §3.

### 30.4 What is still missing

**FAILED · next step.** The estimate (128) controls the actual rotation, including loops larger than $t^{1/3}$. It does not justify charging only that norm inside a differentiated identity. At $D$ comparable to $t^{1/3}$ a point step of (95) can still produce $g\sum_z v_z X_z$ times a strip at $z$ with absolute mass $O(D)$ in $v$ and line norm $O(\sqrt D)$. A chain of these steps with the explicit point repeatedly selected costs $(gD^{3/2})^k$ before the chain terminates. Formula (131) gains on a single such interaction at shorter smoothing radii, but the powers in (132) do not bound a chain of differentiated products against other normalized averages. The first missing bound here is a decaying tail for these repeated vector replacements at $D\asymp t^{1/3}$, with the mixed-colour path derivatives retained. The next calculation would use intermediate smoothing of the active point while keeping its strip as an actual framed-link function, as in (130)–(131), and estimate the derivative on each earlier link before expanding any of them. No control of the twice-subtracted ratio at that scale, still less a low-side exit or the continuum gap, follows yet.

## 31. Beyond the reach of the absolute strip estimate

**ARGUED · checkpoint.** Starting from the draft with SHA-256 prefix `076380b53cb1e522`, keep the readings fixed. The present issue is whether, after the two quadratic subtractions, the free comparison survives the scale where the absolute bound on a repeated strip stops shrinking. A bound just on the actual angle of an ordered product is insufficient for this proof. The missing calculation is on products *inside* the Haar identity.

### 31.1 Scales and the two estimates needed from the field

**PROVED.** I will use $D$ for a length again. Work in one ordered tree in a box of size $C D$. Throughout §§31–34 take $D$ between a fixed positive power of $t$ and $Ct^\lambda$, $\lambda<2/5$, and put
\[
                         \epsilon_D=gD^{5/4}.                 \tag{133}
\]
Fixed factors in the length and all fixed powers of logarithms are harmless. The point of this exponent is that in the estimates below each extra power of $g$ can be paid for at this price, even in a long sequence of defects in (95).

Here are consequences of §30 used in the proof. Write $q$ for any fixed finite moment index. A signed component of the linear peeling sum at one edge has norm $\le\mathcal L\sqrt D$. If the base point of the edge varies over $r$ consecutive values in the edge direction, the sum of these components with **arbitrary bounded deterministic weights on the individual plaquettes** has norm
\[
               \le\mathcal L(\sqrt{rD}+rD^{1/4}).              \tag{134}
\]
Indeed on a segment of the strip the other free coordinate is later than the edge direction. The segment lies on a plane when the edge is varied, with bounded multiplicities. Apply (128). A bounded local term instead of a strip also satisfies this by (2). Finally every test of sup norm $C D^{-4}$ supported in the box has norm against $X$ at most $\mathcal L D^{-3/4}$. Partition into boxes of size $\lceil D^{2/5}\rceil$ and use the last residual estimate of §30.2 with the weights restricted to each box and rescaled. This last conclusion needs no regularity of the test. All three statements are preliminary, with no use of the improved moments to be proved.

For clarity about the dependence on the older argument, (128) here uses the short line equation with $b=D^{1/4}$, followed by the single further application of (95) to $X_z K_z$ in (130). At the latter step differentiating the link function costs $O(g)$ because the generator is summable along either endpoint path. The $gM$ term in (131) must be included. With $B=D^{2/5}$ the squared cost from that term is at most $\mathcal L M^2 D^{-8/5}$, smaller than the allowed $M^2 D^{-3/2}$. The change of tree for a small residual in that proof is local, using the already established smaller-scale bounds. In particular (134) does not assume Gaussian comparison at the new scale.

### 31.2 Expanding the initial changes of tree

**PROVED.** An initial relative rotation in §22, including one joining path with boundedly many straight pieces, may be expanded in the first tree through any fixed order $k-1$ with error $O_{L^q}(\mathcal L\epsilon_D^k)$. Each order is the formal peeling polynomial of that order. Keeping these actual polynomials will matter when a slot of the rotation is differentiated.

Here are details. On a peeling segment replace each plaquette by the polynomial through degree $k$ in a complex parameter $w$ obtained by replacing $g X$ by $w g X$ in its imaginary part and using the positive square-root series in the real part. Inverses mean reversed signs on the imaginary part. At $w=1$ the local error is $O_{L^q}(\mathcal L g^{k+1})$ by §4.2. The coefficient at degree $i\ge1$ in a strip subproduct on $r$ letters has norm at most $\mathcal L (g\sqrt r)^i$, for $i\le k$. For degree one use (128). For $i\ge2$ bisect, writing the coefficient as the sum of singleton coefficients and, at every inner node, products of positive degrees adding to $i$ in its two children. Induction on degree and Hölder give at most $\mathcal L g^i r^{i/2}$ since at each level the sum of lengths to power $i/2$ is at most $r^{i/2}$. Boundedly many segments are treated by the product rule. This proves the coefficient assertion also for the framed link polynomials truncated at degree $k$.

The following elementary product estimate gives the error at both stages. Suppose sums of the degree-$i$ coefficients of the factors on each dyadic subinterval of length $r$ have norm at most $\mathcal L a^i\sqrt{r/D}$ for $1\le i\le k$. Pad by identities to length comparable to $D$. For a strip take $a=g\sqrt D$ using the line bound and the singleton bounds. For a path segment of framed links take $a=\epsilon_D$ using (134) at order one and $r(g\sqrt D)^i\le C(gD^{5/4})^i\sqrt{r/D}$ for $i\ge2$. Take arbitrarily high fixed moments. For any small fixed $\tau>0$ the stated bounds hold simultaneously with additional factor $t^{\tau i}$ outside an event of probability $O(t^{-M})$ for any prescribed fixed $M$, by the union bound. On $|w|=(a t^{2\tau})^{-1}$ the sums of factor deviations from identity are then bounded by $C_k t^{-\tau}\sqrt{r/D}$. The binary-product induction of §30.3 works also for complex matrices in operator norm. The term from the products of two child deviations sums to at most $C_k t^{-2\tau}(r/D)\log(2D)$ inside any such interval. Hence all interval products are bounded there, including arbitrary subintervals by their decomposition into at most two dyadic pieces per level. The same holds inside that circle. Cauchy's formula now bounds the remainder from degree $K$ at $w=1$ by $C(a t^{2\tau})^K$ for any fixed $K$ up to the desired truncation.

To remove the small power loss, perform the argument with polynomial degree and truncation $K>k+2$, taking $\tau$ small enough using the strict margin in (133). The intervening coefficients have the bounds $\mathcal L a^i$ by exactly the positive-degree split above, now starting with the bounds for sums of degree-$i$ coefficients over a subinterval. In the latter induction the scale factor for *all* degrees on a subinterval can be kept at $\sqrt{r/D}$, since two such factors sum at logarithmic cost over the binary tree. At the strip stage telescoping between exact and polynomial factors at one costs at most $\mathcal L D g^{K+1}$ on the good event in $L^q$, using bounded partial products. At the path stage the cost of substituting the link polynomials through $K-1$ is at most $\mathcal L D(g\sqrt D)^K$ by the strip result, again telescoping with exact unitary prefixes and bounded polynomial suffixes. Increase $K$ if necessary. The exceptional events cost arbitrarily little by unitarity for the exact products and Hölder for their fixed-order coefficients. These arguments apply with arbitrarily high fixed precision at the inner stage first. Multiplying finitely many pieces and their reversed words proves the assertion for rotations. No expansion at $w\ne1$ of an expectation or density is used.

### 31.3 Which sums must be kept together

The following proof uses scalar positions for summation and keeps colour tensors until any stated cancellation is made. A primary position will mean a point curvature created explicitly by (95). Secondary positions are the other faces generated at a link, including local faces. These names describe the order of summation only.

**PROVED · rules.** Use one normalized vector $D^2(f,X)$, $\|f\|_\infty\le C D^{-4}$, with other normalized slots external to this one elimination. Upper bounds for the ordinary displacement and for a prescribed one as in (85) or (116) will use the unnormalized potential majorants
\[
  C(1+|z-x|)^{-3}\quad\hbox{per input point }x,\qquad
  C D^{-3}\quad\hbox{after averaging}.                        \tag{135}
\]
The first is used with the input weights, or the second directly for a prescribed replacement. The total mass is $O(D)$. Scale-change constants will be charged separately. For internal point smoothings take radii fixed fractions of $D$. Leave the residual as a finished label, subject to differentiation like any other factor. Select the unfinished primary first whenever present, otherwise an unfinished secondary in a fixed order. Operation choices never depend on colour values. Initially there is just one primary. There remains at most one unfinished primary, even during the following branches.

* In a defect of (95) of order $i\ge1$ sum a site $z$ with (135), giving a new primary at $z+O(1)$ and $i$ secondary labels. Its raw cost before $g^i$ is $D^{i+1}$. A secondary is either local, or on a strip with edge direction $\mu$, varying in direction $\nu>\mu$ and preserving the edge coordinate $\mu$ up to bounded shifts. In the first coordinate of the tree **every** strip preserves the edge coordinate.
* For an initial path change use the expansion of §31.2 multiplying the initial point. Each chosen link of order $i$ has cost $D^{i+1}$, with $D$ for the position along the segment in its own direction $\mu$, and $i$ secondaries. This birth produces no primary. The initial point remains. A bounded corner change is included, with a link at a fixed site. A fixed site here can be charged as a restricted segment of length one.
* A scalar contraction between internal labels consumes two at order zero with kernel bounded by $C(1+|x-y|)^{-4}$, by (15)–(16). A positive incident derivative of order $i$ consumes two and produces $i$ secondaries at its target. Its cost at fixed input and target is $C_i D^i(1+|x-y|)^{-3}$. An internal path derivative consumes the generator, retains the target with a bounded weight, and costs $C g$ by (96). These rules include derivatives on already smoothed labels. In using the point rule on a primary, the other target is necessarily a secondary or a smoothed label.
* On an external normalized slot the zero-order incident hit costs $\mathcal L D^{-2}$ and a positive one at order $i$ costs $\mathcal L D^{i-1}$ before $g^i$, producing $i$ secondaries. Indeed sum the appropriate kernel against its $C D^{-2}$ weights. A path hit costs $C g$, consuming the generator and retaining the external slot with bounded reweighting. The direct path from an ordinary or prescribed initial input costs $C g$ **including** its own normalization, by the second estimate of (135). The direct zero-order incidence uses the projection or the prescribed $\ell^2$ estimate. We separate these two direct operations when appropriate.
* A residual smoothing uses $r$ of mass $O(1)$ and sup $C D^{-4}$. A final such label supplies $D^{-2}$ on conversion to a normalized output test. At a cut with unfinished labels present we will instead use only $D^{-3/4}$ for its ordinary norm, by §31.1.

All costs here and below allow $\mathcal L$ and bounded shifts. For instance the positive derivative on a point can insert the real or imaginary part of the face itself, as well as peeled edges. Its local factors count among the secondaries. All these rules follow by the exact Haar and cube identities of §§3.1 and 21.2. A differentiated framed face includes its whole path derivative. A fixed change of corner can also be included by reading a unit face in the corresponding cyclic order. The first-order defect is an equivariant bilinear vector of two colours, a scalar multiple of their cross product for each pair of positions. This follows directly from imaginary quaternion multiplication and first-order conjugation. The immediate scalar contraction of these two children therefore vanishes.

One technical convention permits the sums just described to be made independently. Expand the restrictions on the ordering of chosen letters on each segment into sums of products of bounded one-variable factors, with total absolute coefficient at most a fixed power of $\log(2D)$. For a comparison $s\le s'$ on integer intervals of length $O(D)$ take the discrete Fourier expansion of the interval indicator of $s'-s$ on a cycle longer than twice the difference range. Its normalized coefficients are bounded by $C/(1+\min(j,L-j))$ by the geometric sum on a cycle of size $L$. Equality and reversal obey the same bound. Apply this for each of the finitely many comparisons. A repeated letter in a real-part power may thus be given a separate position with an equality constraint. Split a peel into its boundedly many straight pieces and signs before doing this. A secondary then has a free segment coordinate with bounded deterministic weights depending on its birth site, also allowing an interval restricted to one point. Path-link ordering in the initial rotation admits the same separation, parametrizing steps along each piece. Logarithms at fixed order are harmless. This decoupling is for ordered *sums*, before taking norms.

For reference, an unfinished label has no position dependence in descendants until used. The sole earlier use allowed is as a path target with a bounded multiplier. A smoothed label can likewise be a path target before its consumption. Its smoothing displacement remains summed with its residual weight. When such a label is finally a survivor, the path multipliers merely reweight it, with all consumed positions fixed. A multiplier on an external slot is handled in the same fashion. In a stopped term, labels still present as targets can be summed separately with these reweightings since their generators have been consumed. For the extra gain in (134) we will explicitly exclude those path targets whose weight could couple to a position still to be summed.

## 32. A bound at an arbitrary stopping order

**PROVED.** In an elimination as in §31.3, at total coupling order $k$ the sum of stopped terms with unfinished factors is bounded in each fixed $L^p$ by
\[
                         \mathcal L D^{C_0}\epsilon_D^k,        \tag{136}
\]
with $C_0$ independent of $k$. Here the other external normalized slots can cost a further fixed power per original slot. The assertion applies to an initial tree or corner change. At completion in normalized coefficients the power $D^{C_0}$ can be removed for the movement rules, as specified in §33. In particular (136) permits an arbitrarily small raw error by working at sufficiently high fixed order. I give the counting proof in detail.

### 32.1 The contraction saving

Use the lists of births and operations of §31.3. Assign a scalar contraction of two unsmoothed labels to the later birth of its two endpoints, or the common birth if they are siblings. A primary from a defect if consumed in such a contraction is consumed immediately. The initial point counts as earlier than a new defect. In the initial rotation take the point to be older than the path links, with a fixed order on those links. A smoothed endpoint gives a bound $\mathcal L D^{-4}$ on summing its displacement, so that case can be charged separately. When it is the target and its partner is the original point of a later operation, this estimate is uniform in the partner.

Sum positions backwards from later births. Give one power of $D$ saving to each scalar contraction. Give one to each internal positive incident derivative also, **in addition** to its fixed-position cost in §31.3. The following details prove simultaneous availability.

1. A designated secondary endpoint at the charged birth can be summed on its strip against the other fixed endpoint, at bounded cost in place of $D$. This also works for siblings by fixing the other position first. No generator used in a contraction has any other descendant. For a positive incident derivative first do its descendant sums uniformly in the input and target, retaining the factor $(1+|x-y|)^{-3}$. Its target is a secondary or a smoothed label. Sum that target along its strip at bounded cost or with its smoothing factor at $O(D^{-3})$. A point of that strip used only as a path target before this hit contributes just a bounded multiplier. Thus the incident saving is from a distinct label. A scalar contraction on a primary and an earlier unsmoothed secondary may take the same saving on the earlier secondary.
2. At a defect or path-link birth having at least one assigned **non-sibling** scalar pair, take **one additional power at this birth**. If the primary pairs with an earlier secondary, sum the earlier secondary as above but retain the distance perpendicular to its line. The bound is $C(1+\operatorname{dist}(z,I))^{-3}$ for the full line $I$. This sums against $(1+|z-x|)^{-3}$ at logarithmic cost at most, instead of $D$. For example sum over the line direction in the latter kernel and use the dyadic shell bound in the remaining three dimensions. Equivalently one can keep just the inverse square in one perpendicular coordinate and use the logarithmic one-coordinate marginal of the inverse cube. If a new secondary pairs with an old label, sum the new one against that label and retain $C(1+|z_\mu-y_\mu|)^{-3}$, with bounded shifts, since the peeling edge coordinate is fixed. The mass of the primary kernel with $z_\mu$ fixed is $O(\log(2D))$. For a path-link birth this coordinate itself parametrizes the link and the marginal costs one. A local letter can be summed directly with the location fixed by the birth. These arguments work for path links restricted to one value as well. All other assigned pairs involving secondaries can take their first saving uniformly. An immediate sibling contraction at a first-order defect is zero by §31.3. A smoothed endpoint already has enough saving for both charges.
3. When the earlier secondary is used as the summation variable at a later birth, its original $D$ is deleted from the earlier budget. Its strip location depends only on the earlier anchor. It did not determine the location of the later input, since it has survived until this very contraction. The separation of ordering constraints in §31.3 matters here. One may hold that anchor and all earlier unused positions fixed when making the estimate. This also explains why one may use a different earlier secondary for each of two simultaneous assignments. For example at a binary defect with both children paired to older labels, sum the new strip against one of them uniformly, then the other old strip against the primary and use its perpendicular gain. One extra power, rather than two, has been claimed in this example.

At order $i$ let a defect or path-link birth have allowance $i-1$, and an internal or external positive incident birth allowance $i-1$ also. Denote their sum by $L$. The incident birth will receive another half power below. In addition to the first power per scalar, the extra gains in item 2 and these allowances pay **half a power per scalar pair**. Indeed a first-order defect has at most two assigned pairs and no nonzero immediate sibling pair. A path-link birth of order one has only one child. At order $i\ge2$ there are at most $i+1$ assignments, and $i-1+1\ge(i+1)/2$. With siblings alone there are at most $\lfloor(i+1)/2\rfloor$, already covered by $i-1$. At an incident birth there are at most $i$ assignments, covered by $i-1+1/2$. A contraction with a smoothed endpoint can instead pay all its charges itself. No assignment to a path derivative is needed. This argument so far concerns scalar contractions only.

### 32.2 What is left on a long branch

Use the following counts in a branch starting with one point. Write $c$ for scalar internal pairs, $u$ for positive internal incident hits, $b$ for internal path hits, $j$ for external path hits and $h$ for all external incident hits. Let $S$ be the number of final residual averages and $T$ the number of unfinished labels. The order satisfies the exact identity
\[
                k=2c+2u+2b+2j+h+S+T-1.                       \tag{137}
\]
For instance a positive internal incident hit at order $i$ adds $i-2$ to the number of internal labels, an external incident hit adds $i-1$, a path hit subtracts one at order one, and a defect adds $i$. The initial rotation adds $i$ per chosen order-$i$ link.

In powers saved from $D^{2k}$, before including the normalization $D^2$ of the starting point, we have
\[
       L+2u+2b+2j+2h+c+R+\sigma S+\tfrac12 T-O(1).            \tag{138}
\]
Here $R$ counts the extra savings of §32.1 beyond the first power per scalar, and $\sigma=3/4$ at a cut or $2$ in completed coefficients. The $O(1)$ loss in powers can be zero at completion. An unfinished secondary gives a half power by the line estimate after holding the birth site fixed. Other unfinished labels consist of at most one primary. At a cut each residual gives the preliminary estimate of §31.1. A normalized external slot hit on a path can retain its bounded weight. If measured crudely at a cut, charge its original norm loss only once per external slot. Formula (138) follows directly from the costs. For example an internal incident hit saves $i$ from $2i$ at fixed inputs and one more on its target, hence $(i-1)+2$. The zero-order external hit saves two.

Subtract $3k/4+2$, the saving required for $\epsilon_D^k$ including the starting normalization. The resulting balance, apart from a fixed loss at a cut, is
\[
 L+\tfrac12(u+b+j)+\tfrac54 h+(\sigma-\tfrac34)S
                 +R-\tfrac12 c-\tfrac14 T-\tfrac54 .           \tag{139}
\]
Thus the problem at a cut is a further quarter power for each unfinished secondary. Paying for it with one common loss at the end would fail when $T$ is large.

At higher-order defect and path-link births the allowance argument of §32.1 already pays this quarter as well as the half for assigned pairs. With $a$ assigned pairs and $r$ unfinished secondaries we have $a+r\le i+1$ and $r\le i$. If there is a non-sibling assignment use $i-1+1$. With siblings alone use $2a+r\le i+1$ and $(i+1)/4\le i-1$ for $i\ge2$. At incident births use $a+r\le i$ as before. For a first-order path link the pending secondary is directly estimated by (134) on summing the link position, giving the extra quarter. For a first-order defect with its primary contracted and its strip pending, the extra power in §32.1 pays both charges. A pending first-order strip which has been a path target may instead take the quarter from that internal path hit.

There remains a sequence of first-order defects in which the strip at each step is pending and untouched, and the primary is selected again. Such steps are consecutive along the primary because of the priority rule. The terminal possibilities for their last primary are as follows.

* At a new defect use the estimate of §32.3 below, preserving the incoming kernel bounds for that next defect. At a residual use the version there with a residual at the end.
* At an internal positive incident hit on an older strip one gains an extra power on the last primary sum as in §32.1, now with the inverse cube in place of the inverse fourth power. Summing the older strip retains at least an inverse square in one transverse coordinate. A smoothed target gives still more. Thus the last pending strip can be charged separately at that step. A scalar hit has already been covered.
* An external incident hit has ample spare allowance, since even a positive incident birth only needs $i/2$ of $i-1+5/4$. A path hit can spend a quarter for this last strip and another quarter for a possible pending strip it targets. In the case of an external path the target is external. A cut at the sole unfinished primary costs only a fixed power. In each of these cases the preceding part of the sequence ends with a new defect as in the first case.

If the final residual of a sequence is reweighted later as a path target, one can omit the gain on the last strip and use a quarter from that path hit instead, counting its residual as the target. The preceding sequence again feeds an ordinary defect. If a residual is consumed later in a scalar or incident hit its displacement has the sup bound used in §32.1, paying for the last strip without a further assumption on that later generator. The same applies to a strip at a path-link birth reweighted by an internal path hit. These charges use at most two quarters per internal path hit. This accounts for all pending labels except for bounded losses independent of order.

### 32.3 Simultaneous summation on a sequence of defects

**PROVED.** Here is the estimate used in the first case. It also specifies how the counting works when several consecutive kernels are singular. There are $s\ge1$ intermediate primary sites $z_1,\ldots,z_s$ with untouched strips, between an input $x$ and the next site $y$. Each strip is a linear sum $A_i(z_i)$ of actual $X$'s. Set $z_0=x,z_{s+1}=y$. For ordinary kernels $K_i$ of the point potentials in (95), consider the random coefficient
\[
          \sum_{z_1,\ldots,z_s}
              \prod_{i=1}^{s+1}K_i(z_{i-1},z_i)
              \prod_{i=1}^s A_i(z_i).                         \tag{140}
\]
Products here are componentwise after a finite colour expansion. The sum over $y$ of its $L^q$ norms is at most $\mathcal L D^{5s/4}D$. With any one coordinate of $y$ fixed the bound is $\mathcal L D^{5s/4}$. Thus after paying $D^{5/4}$ per intermediate birth the same two bounds used for a fresh primary kernel hold. The result includes a first prescribed potential of sup $C D^{-3}$ in place of a kernel from $x$, and a final residual in place of the last kernel with the corresponding preliminary norm $\mathcal L D^{-3/4}$ in place of the last $D$.

To prove this, split each inverse-cube kernel into dyadic radii $r_i\in[1,CD]$ using smooth cutoffs, including the bounded shifts explicitly. On its piece it is supported within $C r_i$, has size $C r_i^{-3}$, and its differences of order $a$ have size $C_a r_i^{-3-a}$ by §3.2. On a cycle box of side a sufficiently large multiple of $r_i$, its Fourier series has absolute coefficient sum $O(r_i^{-3})$. Indeed take six differences in a largest frequency coordinate and use the geometric phase difference, giving normalized coefficients bounded by $C r_i^{-3}(1+|k|)^{-6}$ with centred frequencies. The unit piece needs just the sup bound. Restrict $z_i$ to boxes of side comparable to $d_i=\min(r_i,r_{i+1})$ on a fixed grid. For two adjacent boxes keep only centre distances $\le C' r_i$ across edge $i$, so the periodic expansion is exact there with a large enough cycle. Frequencies can be fixed while estimating each box. They now give separate bounded factors at its two ends. A first prescribed weight uses $r_1=D$, no Fourier expansion and its full pointwise bound. Direction choices, bounded offsets and restrictions within a peel at a site only modify the deterministic weights in its own box.

In a box of side $d_i$, fix all coordinates except the edge direction, then apply (134) along that direction. Per unit of box volume the resulting norm costs
\[
      \mathcal L(\sqrt{D/d_i}+D^{1/4})
                \le \mathcal L D^{1/4}(D/d_i)^{1/4}.           \tag{141}
\]
The inequality uses $d_i\ge1$ and $d_i\le C D$. Multiply by the box volume and use Hölder on the different sums. There is no independence assumption. To sum the box volumes, replace each by its count of points and enlarge the radius of each kernel indicator by a fixed factor. The resulting positive convolution has mass at most $C_s\prod r_i$ and one-coordinate marginal at most $C_s\prod r_i/\max r_i$, since a single radius-$r$ ball with height $r^{-3}$ has mass $O(r)$ and one-coordinate marginal $O(1)$. This works with $x$ fixed and with the prescribed first weight on the box as well.

The product of the extra factors $(D/d_i)^{1/4}$ costs at most $(D/r_1)^{1/4}(D/r_{s+1})^{1/4}\prod_{i=2}^s(D/r_i)^{1/2}$ up to fixed constants. It is paid out of $\prod (r_i/D)$. After that payment the remaining product is $\le C_s\max r_i/D$ because the sum of the remaining nonnegative exponents is at least one. This proves both assertions on summing the logarithmic number of shells per edge. For the residual at the end use $r_{s+1}=D$ and the smooth Fourier expansion of $r_{\rm cutoff}(y-z_s)$ at cost $O(D^{-4})$. The $y$ sum against $X_y$ gives $\mathcal L D^{-3/4}$ after that normalization. One can use a single cycle containing the entire box in this case. Bounded partial boxes in (141) are filled with zero weights.

The intermediate sites of (140) have no children used elsewhere except the successive primaries. No other summand can depend on their positions after the ordering separation and the exclusions in §32.2. One can therefore make these sums first, fixing both endpoints. At the next birth use the marginal estimate just proved, including against a transverse inverse square as in §32.1. Different sequences can be treated with Hölder at increased fixed indices. This proves the simultaneous summation claim. In particular it would not have sufficed to insert a norm estimate for the whole change of tree in place of a differentiated polynomial.

### 32.4 Cutting the exact identity

The accounting in (139) and (140) proves (136) for retained polynomial branches. To justify the truncation, first take the initial rotation through sufficiently high order by §31.2. Local rules admit the tails of §21.2, from order $i$ at most $\mathcal L g^iD^{i+1}$ for a point displacement, and $\mathcal L g^iD^i$ times the point generator bound for an incident derivative. If at current order $k$ the next increment would reach a chosen cutoff $J$, take that local tail with $i=J-k$. For the norm bound on the prefix one can expose the generator and at most one target by taking them in absolute point masses. This loses only a fixed power of $D$: for a pending secondary lose at most its three quarters, for a residual its preliminary bound, for a primary the one fixed loss already allowed. An exposed last strip ends a sequence just before its own birth, to which the marginal bound still applies. The exposed variables need no later dependence on intermediate sites. Apply Hölder with the uniform tail estimate for fixed exposed positions. Local costs then lose at most one further power beyond $\epsilon_D^i$. If an original smooth external factor is opened there is only a fixed power per original factor. All other unconsumed factors keep their slot estimates. These observations also cover an ordinary partial sum ending at order $J$ with unsmoothed labels.

For fixed $J$ the number of operations is bounded: each positive increment increases the internal count by at most that increment, and each zero-cost operation finishes or removes an unfinished factor. The number of choices of positions has already been included in the summation bounds. Fix $J$ before choosing sufficiently small smoothing fractions and support buffers. Since $\epsilon_D$ has a strict power margin, the resulting raw error can be made $O_{L^p}(t^{-M})$ for any prescribed fixed $M$. This completes (136).

## 33. The terms containing only path derivatives on the outside

At completion take $\sigma=2,T=0$ in (139). After paying for scalar pairs the remaining saving in powers of $D$ is at least
\[
                 \tfrac54(S+h)+\tfrac12 j-\tfrac54 .          \tag{142}
\]
This counts actual normalized polynomial coefficients, since the residual and external slots retain bounded pointwise reweightings for every fixed choice of the other positions. With $S=h=j=0$ the constant vector is zero by equivariance under common rotations. This applies also with an initial tree change, order by order, before multiplication by the outside factors. It leaves two deficits, both with $S=h=0$. They are $1/4$ for $j=2$ and $3/4$ for $j=1$.

### 33.1 Two hits

**PROVED.** Allow one external slot to have bound $C D^{-4}$ on its unnormalized weights but mass $\le C H$, $D^{-1}\le H\le1$, and price its normalized version at $H^{1/4}$. This is a change from the half power in §23. A newly marked output will always be processed before another can be made. For the moment proof below the same price is included in the supremum being estimated.

For a point generator at $z$ and ordinary external target the retained weights are bounded by $C D^{-4} u_z(y)$ from (103), after factoring out $g$. Thus the marked cost is $C h_z^{1/4}$ with (103) on the current box. The same bounds apply to another corner by a bounded shift. For any strip and for a primary with the inverse-cube weight, (104) and Hölder give, respectively,
\[
              \sum_{z\in I}h_z^{1/4}\le C D^{3/4},\qquad
   \sum_z(1+|z-x|)^{-3}h_z^{1/4}\le C D^{3/4}.                \tag{143}
\]
Indeed for the strip the parallel part of a target path has already set the earlier edge coordinate, uniform over a box in the average defining $h$. The nonparallel sum is an inverse cube summed on two coordinates. For the primary the convolution of inverse cubes costs an inverse square, summable on the path. The floor costs only a constant in (104). A prescribed first potential with bound $C D^{-3}$ also obeys the second estimate by comparison with a translated kernel.

If either generator of the two hits is a secondary use its strip for (143). It has no incidence or scalar assignment, and the estimate is uniform in its anchor. A local letter already saves one. If both are primaries, at least one comes from a defect, since the starting point can be used only once. At its birth, if no scalar is assigned there, use (143) on the primary. If a scalar is assigned there, only the secondaries can be assigned. At a first-order defect a single such assignment to an older label earns one extra power, with a half left over. At order $i\ge2$ the allowance $i-1$ with the extra power for any non-sibling also leaves a quarter, since at most $i$ secondaries are assigned, at most $\lfloor i/2\rfloor$ with siblings alone. Thus in this case the ordinary unmarked cost suffices. One can take a mark on either of two different outside slots or on the single slot if touched twice, because the other multiplier is bounded. For use with an input test already of small mass, the estimate before the mark has its full input mass factor on ordinary convolution: keep the initial point fixed in the summation proof and use the first majorant in (135). For an initial rotation, the argument with two primary hits never uses the original point to earn the gain. This proves the required quarter.

### 33.2 One hit

**PROVED.** For a test against a power of its own colour component, the $S=h=0,j=1$ term vanishes as in §22.1. At fixed outside location the two-index tensor before inserting the bracket is a multiple of the identity by colour rotations. Contracting it with the alternating bracket on that same component gives zero, even with a change of tree. This is all that will be needed for the moment bootstrap.

For moving a polynomial of mixed colours we require a coefficient estimate. There is no initial tree change in this operation. The case of the direct generator on the first slot is bounded by (135) as already noted. Otherwise start with a defect. With only one external hit and no survivors, all remaining positions can be summed into the coefficient of the **one target at fixed location $y$**, taking the supremum over $y$ afterwards. We prove a gain of one power beyond the scalar payments in (139) for ordinary or prescribed inputs. For ordinary convolution of input mass $H$, interpolation will give $D^{-3/4}H^{1/4}$. This procedure needs no estimate on mixed moments of open paths.

First suppose the generator comes from a secondary. A local letter already saves one. For a strip the difficulty at fixed $y$ is a portion of the outside path parallel to the strip. Use the second majorant in (135) at the first defect. In the sums of absolute values keep a **common translation along the first tree coordinate** as one free variable. More explicitly, write the first defect site as $(a,z_\perp)$ and subtract $a$ from the first coordinate of all sites in this internal calculation, maintaining all relative displacements. Every secondary in a peel preserves that coordinate of its anchor up to fixed offsets. Bounds on kernels, incident distances and scalar contractions are unchanged. Extend relative boxes by a fixed factor, dropping interval restrictions in the absolute bounds, including those from path targets. The first potential can now be bounded by $C D^{-3}$ independently of $a$ in its $O(D)$ range. This change of variables costs no power: the remaining first-site box has $O(D^3)$ points and the original first-site marginal bounds hold after summing the translation. The selected secondary's strip parameter is free since the label is consumed by this path hit only. For a target path piece not parallel to the strip the strip sum of $u_z(y)$ is bounded, as in (104). For a parallel piece the strip direction is different from coordinate one. Sum over the strip, the parallel piece and $a$. At fixed difference along the parallel direction there are $O(D)$ pairs, and the inverse cube is summable in that difference and $a$. The total is $O(D)$ in place of $D^2$. This bound is uniform in all remaining relative positions. Restore the factor $D$ for the translation and do the ordinary scalar summations, thereby saving one power on the secondary. In this argument one may enlarge every translated interval to a box before restoring the translation. The selected secondary can have been a path target but its bounded factors were already discarded. No secondary parameter used for the saving is used in a scalar payment.

If the generator is a primary from a defect, the estimate
\[
     \sum_z(1+|z-x|)^{-3}u_z(y)
         \le C\sum_{I\subset\pi_y}(1+\operatorname{dist}(x,I))^{-1}       \tag{144}
\]
uses the inverse-square convolution and the finitely many straight pieces $I$ of the path (including endpoints). It saves a full power at this birth. A prescribed first generator works with a translate of the same majorant. The only possible conflict with an extra scalar payment is a secondary at this birth paired to an older label. There is then a preceding birth producing the input $x$, since the first defect has no older partner. At order $i$ in the current defect, the allowance $i-1$ pays all assignments on its $i$ secondaries except possibly a half power at $i=1$. Use just their first savings, uniformly in $z$.

For the outstanding half, if $x$ is a secondary, sum the right side of (144) over its strip. A nonparallel piece costs at most a logarithm, a parallel one costs at most a logarithm on averaging over the common translation just used. The latter follows from the inverse first power in the first coordinate. The variable of this older strip is free because it was used to generate the current defect. A local input saves a full power directly. If $x$ is an earlier primary, sum (144) against its own inverse-cube kernel. The cost is at most logarithmic instead of $D$: convolution of the inverse cube with the inverse square costs $C/(1+|x' - a'|)$ at separation from a path site $a'$ to the preceding input $x'$, then sum along the path. The convolution estimate follows by the two half-distance balls and exterior dyadic shells, just as in (104). This gains one more power. At that preceding birth only the secondaries could have scalar assignments, so at most half this new gain is needed to complete their payment. These estimates work with a prescribed first potential by the same majorization. They prove the full extra power in all cases. An input already smoothed is never selected again as an internal generator.

For a marked input under ordinary convolution, the estimate without any extra gain has the factor $H$ by fixing the first point. Take the smaller of this bound and the improved $D^{-1}$ one. It is at most $D^{-3/4}H^{1/4}$, as required. This is a coefficient bound in an ordinary output test. In particular the operation does not multiply several small-mass prices on a single output.

### 33.3 Movement at a common scale

**PROVED.** The movement estimates of §19.1 now hold with
\[
                   (g m^2)^i\ \text{in (88) replaced by}\
                            (g m^{5/4})^i.                     \tag{145}
\]
This applies through every fixed upper power $\beta<2/5$, with a fixed positive lower power, including the prescribed displacements of §25.2. Here and below a fixed number of additional factors $K^C$ for prescribed inputs are as in that section, $K=m/l$. There is no change of tree inside (145).

Indeed at a single elimination use (139), (142) and §§33.1–33.2. With a marked input its residual costs $C H$ by convolution and its direct incidence costs at most $C\sqrt H$ by the projection bound. The direct path costs $C g H^{1/4}$ since summing the inverse cube against $|f|$ costs at most $C D^{-3}H^{1/4}$, by splitting at radius $D H^{1/4}$. All other ordinary operations retain the input mass factor before the special treatments above. In (142) use $H\le H^{1/4}$ for the ordinary branches. When a mark remains, take that slot next by ordinary smoothing, even if previously finished. There is only one mark at a time. Any original prescription affected by this convention can be dropped on the branch with two external paths, already of positive order at least two, where only a bound is needed. Prescriptions through first order are unchanged. A new mark requires positive order. A zero-order operation strictly reduces the number of unprocessed factors. At fixed total order the number of steps and the degree are bounded, with degree increase at most the order. All rules preserve rotation equivariance and degree parity as in §25.

Use (136) for a cut in a single operation. When the normalized moment bound in §34 has been established, all inactive slots cost at most logarithms in each fixed norm, and at most one mark can lose $D^{1/4}$ at a cut. Thus the raw loss in an active operation is fixed independently of the truncation order even in a succession of eliminations. The proof of §34 uses only a **single** elimination, with a fixed number of external factors, so the use of its conclusion here is noncircular. At different scales charge $K^2$ per original slot to view it at the new scale. At zero order the sharper contraction and surviving-slot estimates are unchanged: each surviving slot of an ordinary replacement costs $C K^{-2}$ and each Gaussian pairing is bounded by its original $\ell^2$ norms. This proves (145), subject only to the normalized moments established next.

## 34. Closing the moment estimate on the Wilson measure

**PROVED.** In the states of §17, for $D$ as in (133) and any fixed $p$,
\[
  \|D^2(f,X)\|_p\le\mathcal L H^{1/4},\qquad
  \|f\|_\infty\le C D^{-4},\quad \|f\|_1\le C H,\quad
                       D^{-1}\le H\le1.                      \tag{146}
\]
Allow the same support, corner and component conventions as §22. Moreover at any scale $N$ in a fixed positive power interval with upper exponent $\beta<2/5$, joint moments of ordinary normalized slots have error $O(t^{-\zeta})$ from their Gaussian moments for some $\zeta>0$. As before one may use separate nearby trees for invariant products.

### 34.1 A uniform inequality for the supremum

Use $U_p(D,C_0)$ for the supremum in (146) after division by $H^{1/4}$, for unit bounds on weights and mass, with root and supports within the indicated multiple of $D$. Increasing constants on a fixed finite sum only changes overall constants. Include faces based at other corners, using the ordered paths to those corners. Let $R=\max(1,U_P(D,C_1))$ for an increased fixed support and moment. The preliminary bound gives $U_p\le\mathcal L D^{3/2}$, also for a corner change by the estimate on individual framed links in §30.1. Even the crude $C\mathcal L D^{9/4}$ from (2) will suffice.

Here is the weak estimate in the moment calculation. Take $F$ a normalized test of mass parameter $H$, with one real colour component, or a bounded sum with that component. Set $A=\|F\|_p$, $p$ even. For the vector error of its displacement, with the original normalization, or a relative tree or corner change on such a test, integrate that component against $F^{p-1}$. In the relative tree case the external factors are in the tree used for expansion. Each positive order $k$ through a fixed sufficiently high cutoff is bounded, after summing, by a fixed sum of terms
\[
           \mathcal L\epsilon_D^k (R H^{1/4})^r A^{p-r},
           \qquad 1\le r\le\min(p,k+2).                       \tag{147}
\]
Terms beyond cutoff can be made $O(t^{-M})$ in this expectation with $M$ arbitrary. In the latter assertion use crude bounds on the fixed number $p-1$ of external slots, or retain powers of $A$ by Hölder.

To verify (147), take $r$ equal to one plus the number of distinct external factors hit. Keep at most one final internal residual at the full normalized price $R$ and use the preliminary $D^{-3/4}$ on every other internal residual. Thus if $S>0$ the balance (142) holds with $S$ replaced by one. The other reweighted external tests cost at most $R$ each. Unchanged factors retain $A$ by Hölder, since the remaining $r/p$ of the reciprocal exponents can be distributed over all other variables by increasing $P$. Every ordinary initial vector error carries the mass factor $H$, by fixing the initial point before summing, including for a rotation attached at that point. For $r\le4$ that factor suffices. For $r>4$ use $r\le1+h+j$ and
\[
             \tfrac54 h+\tfrac12 j-\tfrac54
                           \ge (h+j-3)/4\quad(h+j\ge4)
\]
to pay the additional loss since $H\ge D^{-1}$. If $S=h=0$ and $j$ is one or two use §§33.1–33.2, with (146) still only a supremum definition for the mark. At $j=0$ a remaining constant vector vanishes. In (137) one has $1+h+j\le k+2$. This proves (147) for the vector part. For a direct external incident correction at positive order the same counting begins with an external incident birth, $h\ge1$. The direct zeroth-order incidence against another copy costs $C H$ by the $\ell^2$ projection with both normalizations. The direct path has zero bracket in the same colour. These last statements use the incidence at either corner with the same linear orientation. On a different corner the initial error can be treated by the corner difference alone.

In particular if $F$ itself is a difference of the two corner readings in one tree, apply (147) to the positive-order rotation multiplying the original point and test against that difference. This bounds its $L^p$ norm by $\mathcal L\epsilon_D^{1/3} R H^{1/4}$ up to arbitrary small tails. For this conclusion and below, divide the moment inequality by the appropriate power of $A$ on a term that bounds a fixed fraction of $A^p$, or take a $p$th root of the absolute tail. The bound $k/r\ge1/3$ is uniform in $p$. This is the reason for the preliminary price on surplus internal averages.

### 34.2 Reflection with a smaller residual radius

Take $B=\lfloor D t^{-\delta}\rfloor$, choosing $\delta>0$ smaller than the lower power and very small relative to $\xi=1/2-5\lambda/4$. First estimate the $r_B$ average in a tree based at its centre, with one face direction first. Use a $k_0$th long difference with odd translation between $10B$ and $12B$ as in §15.2. Truncate its inverse potentials at a small fixed fraction of $D$. To recall the estimates, beyond a fixed multiple of $k_0 B$ the first-difference Green kernel with the long differences is $O_{k_0}(B^{k_0}|z|^{-3-k_0})$. Its cutoff error in the displacement has mass $O_{k_0}((B/D)^{k_0})$. The potential mass is $O_{k_0}(B)$ and its sup $O_{k_0}(B^{-3})$ by summation near the support and that far estimate. One can retain the pointwise inverse-cube majorant with the absolute input weights for the initial displacement, since the cutoff multiplies the full convolution. Take $k_0$ large enough for an arbitrarily small error. All subsequent internal smoothings have scale a fixed fraction of $D$.

With normalization $D^2$ the long-difference input fits the ordinary bound after charging $C_{k_0}t^{4\delta}$. Apply the moment inequality to the input divided by this charge, with $H=1$. The deterministic incidence is bounded, since the cutoff does not affect the tested faces and the original projection is bounded on $\ell^2$. The displacement error of the cutoff pays for the omitted residual by (2). Thus the normalized long difference costs at most $\mathcal L t^{4\delta}(1+\epsilon_D^{1/3}R)$. The corner difference has the same bound by §34.1. For the symmetrized reading, reflection in the site plane at half the translation plus one half exchanges corners with a minus sign. Transport both tensors to the plane on the first axis. For $p=2d$ with $d$ odd, positivity on the $d$-fold tensor and telescoping give $\sqrt2\|Y\|_p\le d\|(1-S_i^L)Y\|_p$ as in §3.4. The elementary isometry inequality there, successively absorbing with large fixed averaging lengths, bounds the first norm by a constant times the $k_0$th difference norm for every fixed $k_0$. Axis paths concatenate for both choices of corner. Restoring the lower corner therefore proves the same bound for the single $r_B$ average in its own tree.

For a general lower-corner input use (95) with cutoff $B$ and its ordinary convolution. Resolve the $r_B*f$ term into translated $r_B$ readings in local trees, joined by the common path to each centre. The local norms contribute at most $\mathcal L H t^{4\delta}(1+\epsilon_D^{1/3}R)$ after normalization. Their differences from the global frame are relative rotations of §31.2 in that frame. For these errors apply (147) with the original $F$ as test. The position of each incoming point can be fixed before that estimate, with total mass $O(H)$ over all centres and points, so there is no loss for their concentration at scale $B$. In particular the $j=2$ gain on a primary there is taken at a **new** defect, never on the initial concentrated point. Other displacement terms obey §34.1. The incidence contribution $C H A^{p-2}$ gives $\sqrt H\le H^{1/4}$ in norm. Restore other corners by their differences. Consequently
\[
        U_p(D,C_0)\le\mathcal L t^{4\delta}
                (1+\epsilon_D^{1/3} U_P(D,C_1)).              \tag{148}
\]
This holds for arbitrarily high $p=2d$ with $d$ odd. Take $4\delta<\xi/6$. A fixed number of iterations at higher moments and enlarged support constants removes the last unknown term by (2).

For removal of the front $t^{4\delta}$ in (148), use the resulting $U_P\le\mathcal L t^{4\delta}$ back in the preceding calculation **with the actual normalization of the long difference**. Its direct incidence has size $C(D/B)^4$, giving $C(D/B)^2$ in norm. The positive errors are bounded as before by $\mathcal L t^{4\delta}\epsilon_D^{1/3}R=o(1)$. Thus the normalized $r_B$ estimate improves to $\mathcal L(D/B)^2$. More directly, to finish for the desired arbitrary test of radius $D$, carry out (147) and the reflection step at working length $D'=\lceil D t^{\delta'}\rceil$ with residual radius **$D$**. Take $\lambda'>\lambda$ still below $2/5$, and $\delta'$ small enough for this enlargement and the strict margins just used. The coarse estimate (148) holds there with $\delta'$ and $\xi'=1/2-5\lambda'/4$. Divide the improved $r_D$ bound by $(D'/D)^2$ to return to normalization $D^2$. For the general test at radius $D$ first divide it in the $D'$ convention by $(D'/D)^4$ on the unnormalized weights, keeping mass parameter $H$. On undoing this conversion every positive error costs at most $\mathcal L(D'/D)^2\epsilon_{D'}^{1/3}R H^{1/4}$, harmless by (148). Compute the direct incidence in its original $D$ normalization to get $C H$, and use the just-proved $r_D$ estimate with total mass $C H$. The corner changes cost the same positive error. This proves (146) without a power loss.

### 34.3 The free recursion

For a common tree at scale $N$, take cutoff and working length $D=\lceil Nt^\delta\rceil$, with $\delta$ sufficiently small for the degree and upper power. The first normalized residual has norm $\mathcal L (N/D)^2$ by (146). The difference of the zeroth-order contraction and $\Pi$ is bounded by $C(N/D)^2$ by the $\ell^2$ norm of $r_D*f$ after normalization. All positive corrections have bound $\mathcal L(D/N)^{2d} \epsilon_D$ for a product of $d$ slots by §33.3, using (146) at any higher moment, taking a sufficiently precise fixed cutoff. An output mark may be left at its price by (146). Choosing $\delta$ small gives a strict power saving. Recursion on the remaining ordinary slots proves the Gaussian comparison. To switch trees on an invariant product, for corresponding vector tests $A,B$ with common joining rotation $Q$ use
\[
  \|A-QB\|_2^2=\mathbb E[A\cdot(A-QB)]+\mathbb E[B\cdot(B-Q^{-1}A)] .
\]
At common scale $N$ each summand is $O(\mathcal L\epsilon_N)$ by (147) and (146), expanding in its own frame. The argument includes a change of corner. Telescope with the other factors in higher norms. This proves the assertions of §34. In particular the power loss in the old repeated substitution at $D\asymp t^{1/3}$ is removed, including in estimates of coefficients before taking moments.

## 35. The next coefficient of the original detector

**PROVED.** There is a fixed real colour-invariant quadratic form $C_4$ on constant curvatures, given below by a convergent series. Let $L_4$ be that form applied to the six clovers at the observation site. Then for the **same** $J_2$ as in (112), through every fixed power $\beta<2/5$ on $t^{1/8}\le n\le C t^\beta$,
\[
 \begin{split}
  [J_2-g^3L_4]&\equiv[H_n]+O_{L^p}(t^{-\zeta}n^{-8}),\\
  [L_j]&\equiv[B_{j,n}]+O_{L^p}(t^{-\zeta}n^{-j}),\qquad j=4,5,6 .
 \end{split}                                                   \tag{149}
\]
Here fixed radii comparable to small fractions of $n$ are allowed in the final ordinary residuals. The brackets mean centering as in §4. The form is even under the separate $x,u$ reflections and odd under interchange, so the new reading can be taken time even. Its nonvanishing for this particular detector is **unproved**. The conclusion through powers below $3/8$ for $J_2$ itself does not require a nonvanishing test.

### 35.1 Isolating a convergent series

For this construction use fixed ratio $K$ large, initial scale $m_0$ a large fixed integer, $m=m_0 K^a$ for integer $a\ge0$. Stop at the last scale no larger than $n$, so $n/K<m\le n$. Use a fixed box as a fraction of $m$ at each scale, inside the ball of §4 at the last one. All radii for operations at a given scale are fixed fractions and the whole preceding box fits in its interior. We use fixed truncations, taking $K$ sufficiently large after fixing fractions. All logarithms in **coefficient** estimates at a single step can use $\log(2m)$ instead of $\log t$: the completed coefficient sums above used only deterministic kernels and finite sums. The large-field bounds are needed for tails and norms, not for the coefficients.

Carry the construction (114) through coupling order three. Use the prescribed displacements on $H$, the projection and the separation into Wick degrees of §§25.1–25.2. The order-one quadratic is exactly $D_m^{(2)}(\mathcal P_m X)$, up to a constant and with $g$ removed. In fact the equality follows at each step by adding (116) to the preceding compact difference, since $\mathcal P_l Y=Y$ for the next Maxwell field on the previous box. The linearized displacement of a Wick product substitutes its residual in each slot with no lower-degree terms: its contraction change is exactly the incidence $(dv,h)=(f-s,\Pi h)$. This is why it is legitimate here to transport the fourth degree separately. In what follows coefficient bounds at order $i$ have $g^i$ stripped off.

Take a small $\eta>0$, less than $1/16$ and to be further decreased. The order-one fourth degree and order-two odd polynomial have bounds
\[
                      C_\eta m^{-27/4+\eta},\qquad
                      C_\eta m^{-11/2+\eta}.                  \tag{150}
\]
The retained first quadratic costs $\mathcal L_m m^{-7}$ by (109), where $\mathcal L_m=C(1+\log(2m))^C$. To see (150), a fresh increment $i$ from the leading term has bound $\mathcal L_m C_K m^{-8+5i/4}$ by (145). The fourth Wick degree propagates at zero order with factor $C K^{-8}$. An odd invariant propagates with $C K^{-6}$ because its Wick linear degree is zero by rotations. Each constant $C$ here is independent of $K$ with the smoothing fractions fixed: a normalized old test has mass at most $C l^2$, and its convolution gives a new normalized coefficient at most $C(l/m)^2$. The contraction estimates are bounded by fixed $\ell^2$ norms. For positive steps $C_K$ can depend on $K$. Divide by the relevant bound and choose $K$ so the zero-order factors are strictly below one. Sum the two geometric recursions in order, allowing a small part of $\eta$ for the fixed logarithms at each transfer. At initialization use §§4.2–4.3 and 25.2 on the fixed box. All coefficients there are finite. This proves (150).

At order three let $Q_m$ be the Wick quadratic polynomial with the factor $g^3$ removed, viewed as an ordinary quadratic in its two input fields when evaluating its tensor. The remaining Wick degrees are four and six. Transfer all three degrees by ordinary convolution. The new contributions at order three from lower orders, in all degrees, have normalized bound
\[
                          C_\eta m^{-17/4+\eta}.               \tag{151}
\]
Indeed the exponents are $-8+15/4$, $-27/4+10/4$ and $-11/2+5/4$, all $-17/4$. One can use, for example, $\eta/4,\eta/2,3\eta/4$ as successive losses in these three orders. The higher Wick degrees at order three themselves obey (151) by their $C K^{-8}$ propagation.

Let $\mathcal C_m$ be the value of the tensor of $Q_m$ on constant inputs $Y_p=Y_{\mu\nu}$ for each orientation. Each slot of a normalized test on such inputs costs at most $C m^2 |Y|$. Since convolution residuals have mass one, the old tensor is unchanged on constants. Therefore
\[
       C_4=\mathcal C_{m_0}+
                \sum_{a\ge1}(\mathcal C_{m_0K^a}-\mathcal C_{m_0K^{a-1}}),
       \qquad |\mathcal C_m-C_4|\le C_\eta m^{-1/4+\eta}.      \tag{152}
\]
The invariant tensor is a sum of colour dot products. The series is absolutely convergent by (151). This describes an algorithm in finite lattice sums and the already specified free contractions at each stage, with no measured pair as input.

Subtract the actual clover reading $g^3L_4$ at initialization, without yet assuming any reflection symmetry of the tensor. Its order-three tensor on constants is exactly $C_4$. The new order-three quadratic has norm at most $C_\eta m^{-17/4+\eta}$. Here are details of why information just on constants suffices. Split off the current constant tensor realised on an ordinary residual at the root in each orientation, at cost $C m^{-4}|\mathcal C_m-C_4|$. The remaining quadratic vanishes on constants. At its next zero-order transfer replace every shifted convolution kernel $r_{R_m}(\cdot-z)$ by $r_{R_m}$ plus the difference. The term with two unshifted kernels is zero. At least one slot gains $C l/m$ by the first difference estimate for $r$, so propagation costs $C K^{-5}$. The piece split off previously costs at most $C K^{-4}$ times its known bound. Charge it and the new split to the source in the geometric recursion. Since $5>17/4$, this proves the assertion. In this proof one can transport the split pieces by the same linear zero-order map as the unsplit quadratic. The higher-order terms of the measured clover subtraction are included in their own orders.

### 35.2 Remainders with a growing number of scales

For precision, fix $\beta<2/5$, $\xi=1/2-5\beta/4>0$, then take $\eta$ so small that $10\eta<\xi$. The preceding bounds include only finitely many transitions **between** the low orders. At all orders at least four together, modulo constants, use the budget
\[
                     g^4 m^{-3+2\eta}.                         \tag{153}
\]
Give degree $d$ an extra weight $t^{\rho d}$ for $0<\rho<\min(\eta,\xi)/100$. For this budget allow an overall loss $t^{10\rho}$ for entry from the lower orders. At zero increment use ordinary convolution. An invariant has at least two surviving slots after centering, so the propagation factor in the weighted norm is $C K^{-4}$ through any fixed maximum degree. This follows directly in ordinary monomials with contractions, since degrees do not increase. On increments $i>0$ the relative weighted factor is at most $\mathcal L C_K (\epsilon_m t^\rho)^i$ by (145). At fixed $K$ this tends to zero uniformly. Increments from orders zero to three fit (153) with the indicated weight loss: a contribution first reaching order four has starting degree at most seven there and exponent $-8+4(5/4)=-3$ up to the preceding losses. All further increments have a strict power saving. Use the unused $\eta$ in (153) for the local logarithms. The fixed initialization at higher orders obeys the same bound. Thus after normalizing by (153) the propagation factor can be made at most $1/2$ for all large $t$, and new terms are bounded uniformly. This argument avoids raising a logarithmic bound to a number of order $\log t$.

To implement it, choose a degree cutoff $d_*$ with $\rho d_*>40$. Use the raw tail estimate (136) and (146) at fixed orders high enough to get $O_{L^p}(t^{-20})$ per transition on bounded inputs, also at the fixed initial scale by the local Taylor remainder. The coefficient argument for the movement is deterministic for all $m\ge m_0$. The field estimates including tails hold for these scales too: for $m$ below a small fixed power of $t$, use §3.4 for the moments, (128) and §30.2 with the same inequalities since their short-scale inputs only require upper bounds, or use §4.2 with $(g m^2)^J$ for the raw tail at those small scales. In this last option the **retained** coefficients are still those of (95), whose finite-order bounds follow from the completed counting, independently of the field estimates. The crude $D^{2i}$ raw cost per positive increment follows by opening all the strips and using the $O(D)$ point potential mass. Fix the maximum order and degree before the fractions, then $K$ and $m_0$. At positive increments the constants depending on $K$ are fixed before taking $t$ large. Discard smoothed degrees above the cutoff by (146) or §3.4 and the degree weight. This costs $O_{L^p}(t^{-20})$ per transition after decreasing the tail if necessary. There are $O(\log t)$ transitions. Leave discarded terms in their own balls and center at the end. These choices do not affect the low-order recurrence or the strict powers.

After restoring $g^i$, (150), (151) after subtraction, and (153) are all $O(t^{-\zeta}n^{-8})$ for some $\zeta>0$ at $m\asymp n$. For the quadratic probes of dimensions $j=4,5,6$, propagate the two leading stencils by prescribing their ordinary residuals. Their scale is $m^{-j}$. At order one the cost is $g m^{5/4-j+\eta}$, with $C K^{-6}$ propagation by odd parity. For orders at least two together it is $g^2m^{5/2-j+2\eta}$ with the same harmless weight loss, using $C K^{-4}$ propagation. These powers suffice even at $j=6$. This proves (149) prior to the symmetry assertion.

### 35.3 Identifying the tensor without choosing a scheme

The form in (152) is independent of all the fixed auxiliary choices. To see this, for $3/8<\alpha<2/5$ use $n=\lfloor t^\alpha\rfloor$. In any construction valid there, (149), (146) and §34.3 identify
\[
          \lim_{t\to\infty}\frac{n^8}{g^3}
                    \operatorname{Cov}(J_2,L)
                      =\langle C_4,L^0\rangle_{\rm time}       \tag{154}
\]
for every fixed quadratic clover test $L$ with no derivatives. The original cubic has scale $n^{-8}$ at one end, negligible here since $g^3n^4\to\infty$. The form on the right uses ordinary translation of the two tensors. It is nondegenerate even without time parity. Indeed the one-colour crossing of curvatures at distance $2n$ after scaling by $n^4$ is diagonal, equal to $\kappa 2^{-4}$ on the three spatial faces and $-\kappa 2^{-4}$ on the three temporal faces by differentiating the scalar kernel in §5.1. The quadratic form on symmetric tensors uses the two Wick matchings, so it is invertible. Any two constructions for upper powers above $3/8$ overlap. Use one of these also for smaller upper powers. This proves uniqueness. Alternatively the recurrence through order three can use the same choices for the smaller ranges.

To see the spatial-time interchange symmetry use the same argument at separation along **any** coordinate, which needs no reflection of the insertion: disjointness of the balls, the Gaussian comparison and the diagonal crossing calculation hold with that axis in place of time. Take the periodic-limit states with all coordinate symmetries, whose existence and required properties were proved in §3. Transform (154) and its separation axis by the signed permutations preserving $J_2$ up to sign. Nondegeneracy gives that same character on $C_4$. The deterministic series is independent of state. In particular it has the form
\[
    C_4(F)=\sum_{a,b=y,z} M_{ab}
            (F_{xa}\cdot F_{xb}-F_{ua}\cdot F_{ub}),\qquad M=M^{\mathsf T}.
                                                                    \tag{155}
\]
Signs of $x,u$ allow no other products odd under interchange. This completes (149).

### 35.4 Consequences for the question

**PROVED.** Write $c_4=\langle C_4,C_4\rangle_{\rm time}\ge0$, with equality exactly for the zero tensor, since (155) is time even. On the entire interval of (149),
\[
 \begin{split}
 P_n^{(2)}&=G_n^{\rm old}+c_4 t^{-3} n^{-8}
                 +O\!\left(t^{-\zeta}(n^{-16}+t^{-3}n^{-8})\right),\\
 P_n^{(1)}&=G_n^{\rm old}+c_6 t^{-1}n^{-12}
                 +O\!\left(t^{-\zeta}(n^{-16}+t^{-1}n^{-12})\right),\\
 P_n^{(0)}&=G_n^{\rm old}+c_5 t^{-1}n^{-10}
                 +O\!\left(t^{-\zeta}(n^{-16}+t^{-1}n^{-10})\right).
 \end{split}                                                     \tag{156}
\]
If $C_4=0$ remove the corresponding $t^{-3} n^{-8}$ in the error as well. The first line uses Gaussian oddness in the cross term of (149), the exact removal of the free residuals outside each ball, and the fixed-stencil error in §5.1. For the second line the added $g^3 n^{-4}$ at a single end divided by $g n^{-6}$ is $g^2 n^2$, uniformly power small. The third follows the same way. This extends (119), (120), the signed result on the original reading and the corresponding spectral limits in §§26 and 28 to $\beta<2/5$. In particular the accumulated log excess for the original signal can reach $(6\beta-1)\log t+O(1)$ for every such $\beta>1/6$, with lower launch as in §26. For $J_1$ it can reach $(4\beta-1)\log t+O(1)$ for $1/4<\beta<2/5$. The same reasoning extends (126). For $J_2$ the band is retained through every fixed power below $3/8$, with no extra hypothesis. The once more subtracted $J_2-g^3 L_4$ retains the free comparison through every power below $2/5$. At scales below $t^{1/8}$ this last small correction is negligible by (2) alone since $g^3n^8\le t^{-1/2}$ there.

**FAILED · strict test for (155).** The series proof gives no sign of any entry of $M$. A nonzero $M$ would imply a third upper exit at $(A_{\rm old}t^3/(254 c_4))^{1/8}$ to relative $o(1)$ by the argument below. This statement about $J_2$ is conditional. The following alternative needs no assumption on $M$.

## 36. A first exit on the low side with no coupling in the word

**PROVED.** One can get the direction suggested in the question on the same Wilson law. It is important for interpretation that this signal subsequently **comes back up**. This example uses the action coefficient (31). The reading does not use its value. Throughout §§36–37, $K$ in an action coefficient means (31), distinct from the fixed enlargement ratio in §35.

Let $\mathcal D=2-\tau^2-\tau^{-2}$ on neutral scalars, with $\tau$ ordinary translation by one time unit. Take the $m=1$ reading $O$ of (1) and $L_B$ of §7. For a fixed integer $p\ge4$ set
\[
             Z_p=\mathcal D^p\big(\mathcal D^2 L_B+g O\big).
                                                                    \tag{157}
\]
In **unscaled** words $g^2 Z_p$ is obtained by taking the two squares of imaginary clovers with coefficient one, applying $\mathcal D^2$, adding the determinant of three imaginary clovers with its original covariant difference on the first, and applying $\mathcal D^p$ to the sum. There is no adjustable weight, bare parameter or selected delay in this word. The free comparison retains **both** terms of (157), with the same $g$ in scaled coordinates, three independent colours and exactly the same time stencils. Let its pair be $G^Z_n$ and the actual pair $P^Z_n$.

Define rising products $(a)_j=a(a+1)\cdots(a+j-1)$, and set
\[
 a=8+4p,\quad d=a+8,\quad r=\frac{(a)_4}{(a+4)_4},\quad
 x=\frac{2K n^4}{(a)_4 t},\qquad F(x)=1-2rx+rx^2 .
\]
For every fixed positive lower power and upper power below $2/5$, uniformly on that interval,
\[
 \begin{split}
 G^Z_n&=C_*(8)_{4p+8}\, n^{-d}(1+O(t^{-\zeta})),\\
 \frac{P^Z_n}{G^Z_n}&=F(x)+O(t^{-\zeta}(1+x^2)),\\
 \frac{P^Z_{2n}/P^Z_n}{G^Z_{2n}/G^Z_n}
    &=\frac{F(16x)}{F(x)}(1+O(t^{-\zeta})),\qquad
 F(16x)-F(x)=15rx(17x-2).
 \end{split}                                                     \tag{158}
\]
Constants and $\zeta>0$ may depend on $p$ and the strict margins. Thus with respect to its own free power $2^{-d}$ there is a **lower first exit from the factor-two band**. For $p=4$ the free power is $2^{-32}$. This is a different reading from the determinant of 2754.

### 36.1 The magnetic matrix element at the required separations

Here is the extension of §7 needed to justify (158). In representatives on disjoint balls at scale comparable to $n$, write $U_n$ for the Gaussian-stencil quadratic of $L_B$ on ordinary residuals and $H^O_n$ for the corresponding cubic of (1). Then for any positive power interval as above
\[
 \begin{split}
 [L_B]&\equiv[U_n]+O_{L^q}(t^{-\zeta}n^{-4}),\\
 [O]&\equiv [H^O_n-2K g U_n]
               +O_{L^q}\big(t^{-\zeta}(n^{-8}+g n^{-4})\big).
 \end{split}                                                     \tag{159}
\]
The first line is the dimension-four quadratic case of (149). For the second, follow the same fixed-ratio construction from a fixed box with the row orders $2,0,0$, prescribing exact residuals on the three leading rows. Their order-zero internal contractions vanish by colour. The degree-four Wick part at order one with $g$ removed costs $C_\eta m^{-27/4+\eta}$ by (145) and pure propagation, since the leading coefficient bound is $C m^{-8}$. The order-one Wick quadratic evaluated on constants is the finite difference (59) for these three rows. Indeed the proof of (59) uses only the compact displacement and the alternating colour contraction, and zero-order substitution preserves its value on constant arrays. With successive replacements the two-word differences telescope. The two residual-word terms for a pair with the differentiated row cost $O(m^{-4})$ on constants by the inverse-cube estimates of §13.2 with the two time differences on that row. The remaining pair has the differentiated row unpaired, hence zero. The limit is exactly (37), by the background and Fourier calculation of §§5.3–5.5. In particular $-2K$ comes from the cubic action: the source variations vanish in the background of §5.4.

Subtract that constant tensor at each scale as an ordinary residual quadratic. Its remainder on constants is $O(m^{-4})$ in tensor size. The zero-constant part propagates with $C K_{\rm step}^{-5}$ by the kernel difference argument of §35.1, where $K_{\rm step}$ denotes the enlargement ratio. Transferring a split-off root average by ordinary convolution instead of a prescribed replacement can produce an error of the same order as the desired term when this tensor does not decay. To avoid that error **prescribe the new residuals on the split-off constant tensor**, by the $l,m$ displacement of §19.2 on elementary faces. This gives the new constant tensor exactly at zero order. The same choice works with the clover stencils of $U_n$. Fresh quadratic terms at order one have normalized cost $\mathcal L_m C_{K_{\rm step}}m^{-27/4}$ before splitting, so the remaining bound is $C_\eta m^{-5+\eta}$, including the $O(m^{-4})$ tensor tail times $m^{-4}$. Equivalently carry the subtracted reading $O+2gK L_B$ through order one and split only the small tail on constants. All orders at least two together are bounded by $g^2 m^{-11/4+\!2\eta}t^{10\rho}$ as in §35.2: the largest input is $g m^{-4}$ times $\epsilon_m$ and zero-order propagation is $C K_{\rm step}^{-4}$. The higher bound divided by $g m^{-4}$ is power small. Choose $\eta$ also smaller than the desired strict lower power. This proves (159).

The same construction through (159) gives bounds with an error $\mathcal L_n g n^{-5+\eta}$ in the order-one part for slower growing $n$ (fixed fractions and fixed initial scale understood). For controlling a launch it is enough to use (159) on positive power intervals and the following simpler observation at short delays. For each fixed finite list of words used here, expand in a common tree by peeling. The errors in their fixed-degree scaled local readings have norm $\mathcal L g$ relative to the linear-face polynomials in the local trees. The comparison (11) at $N$ comparable to $n$ gives a bound $\mathcal L n^{C}t^{-1/4}$ on the absolute error of their pair from the free one by charging a point as a normalized test times $O(n^2)$. The fixed exponent $C$ may depend on the words. This suffices through some fixed small positive power even after multiplying by any required fixed power of $n$.

By (159), (146) and Gaussian oddness, put $s_1(n)=n^{-4}$ and $s_2(n)=n^{-8}+g n^{-4}$. The pair matrix of $(L_B,O)$ at delay $2n$ is
\[
 C_* n^{-8}
 \begin{pmatrix}1&-2K g\\-2K g&4K^2 g^2\end{pmatrix}
      + A_* n^{-16}\begin{pmatrix}0&0\\0&1\end{pmatrix}
      +\big(O(t^{-\zeta}s_i(n)s_j(n))\big)_{ij}.               \tag{160}
\]
The fixed lattice powers have errors $O(n^{-1})$ relative to their own scales, absorbed on a positive power interval. Both rows are even under time reflection. Free disjoint replacements undo as in §4.4.

### 36.2 Transferring the power errors through actual time differences

**PROVED.** For any fixed number $b$ of time-index differences on these pair entries, the errors in (160) acquire the factor $n^{-b}$ with possibly smaller $\zeta>0$. It would be incorrect just to difference the absolute error bound.

Indeed, after a common fixed shift $m_*$ the centered even-time matrix has entries $\int_0^1 v^{n-m_*}\,d\mu_{ij}(v)$ with a positive matrix measure by §3, using $v$ equal to the square of the transfer eigenvalue. For real $s$ comparable with $n$ define the same integral with $s$ in place of $n$. Its derivative of order $l$ is bounded by $C_l n^{-l}s_i(n)s_j(n)$ on $[n/2,2n]$. Split off the weight at $\lfloor n/4\rfloor$ and use $\sup_{0<v<1}|\log v|^l v^{n/5}\le C_l n^{-l}$ and matrix Cauchy–Schwarz with the two diagonal bounds there. The atom at zero does not enter. The explicit leading functions have the same bounds. Thus the error as a real function has these derivative bounds without the power saving and is $O(t^{-\zeta}s_i(n)s_j(n))$ at the integers.

For an integer near $n$ take its forward difference of order $l$ at integer step $h=\lfloor n t^{-\gamma}\rfloor$, dividing by $h^l$. This differs from the derivative there by at most $C h n^{-l-1}s_i s_j$ by integrating the next derivative. Its own bound is $C_l h^{-l}t^{-\zeta}s_i s_j$. Take $\gamma$ smaller than the lower power and $\zeta/(l+1)$. This restores a power gain on the derivative, also on the bounded intervening real intervals by the next derivative bound. Integrating over unit steps proves the assertion for any fixed finite list of differences. This proof works unchanged with other positive power envelopes whose values at fixed multiples of $n$ are comparable.

For the Gaussian comparator one can directly difference its fixed kernels as in §5.1. In either case a total $\mathcal D$ on one end of a pair is the negative central second difference in $n$. On $n^{-8}$ a total of $b$ such operations gives $(-1)^b (8)_{2b} n^{-8-2b}(1+O_b(n^{-1}))$. Ordinary translation invariance suffices for applying the same rule at either end. The three contributions from the first matrix in (160) to the pair of (157) therefore have factors
\[
 (8)_{4p+8} n^{-d},\qquad
       -4K g^2 (8)_{4p+4} n^{4-d},\qquad
        4K^2g^4(8)_{4p} n^{8-d}.
\]
The cubic free contribution of the second matrix is $O(g^2 n^{-d})$, also present in the comparator. The differenced errors from (160) are at most $C t^{-\zeta} n^{-d}(1+x^2)$ by the preceding argument. Divide by the first term and use $F(x)=1-r+r(x-1)^2$ with $0<r<1$. This proves (158), including a uniform relative estimate near its minimum.

### 36.3 Direction, first crossing, accumulation and return

**PROVED.** Since $r$ increases with $p$, for $p\ge4$ it is at least
\[
          \frac{24\cdot25\cdot26\cdot27}{28\cdot29\cdot30\cdot31}
                >\frac{256}{481}.
\]
At $x=1/16$ the relative doubling ratio tends to $(1-r)/(1-31r/256)<1/2$. It starts at one, and is below one through $0<x<2/17$ in the limiting formula. Thus if $x_-$ is the smaller positive root of
\[
                          1-62rx+511rx^2=0,                   \tag{161}
\]
the first integer exit after any sufficiently large fixed launch from $(2^{-d-1},2^{-d+1})$ is on the **low side**, with
\[
                          n_- \sim \left(\frac{(a)_4 x_- t}{2K}\right)^{1/4}.
                                                                    \tag{162}
\]
Indeed $2F(16x)-F(x)$ is the polynomial in (161), positive at zero and negative at $1/16$. The crossing is strict and simple. Use fixed fractional margins on the two sides and the compact-subinterval argument of §6. At bounded delays choose the launch large enough for the pure differentiated free quadratic, and at slower than power growth use the short-delay observation following (159). The same asymptotic holds for the band relative to the full free lattice ratio. The free cubic by itself could not supply this negative interference: its Gaussian cross term with the quadratic is identically zero at all delays.

More quantitatively take a power $\alpha<1/4$ sufficiently close to $1/4$ that $1-4\alpha<\zeta$ in (158), using a comparison already valid on a wider fixed interval. On $t^\alpha\le n$ up to any fixed $x\le b<2/17$,
\[
        \frac{P^Z_{2n}/P^Z_n}{G^Z_{2n}/G^Z_n}-1
                =-(1+o(1))\frac{15 r x(2-17x)}{F(x)}.         \tag{163}
\]
Every step has the same sign. To realize the accumulation, take $N$ asymptotic to $((a)_4t/(2K))^{1/4}$ and a dyadic chain ending at $N$, starting near $t^\alpha$. One can take the integer part at the start and double to the end, with relative endpoint error $o(1)$. All initial arguments of its steps have $x\le1/16+o(1)$. The sum of the signed logarithms of the ratio relative to free is
\[
                \log\frac{P_N^Z/G_N^Z}{P_{\rm start}^Z/G_{\rm start}^Z}
                         =\log(1-r)+o(1).                    \tag{164}
\]
For a fixed word this is a finite drop. It can be made as large in magnitude as desired by first fixing $p$ large, since $r\uparrow1$. The support and free exponent then change. For this **same fixed** $p$, (158) gives a return above the free ratio past $x=2/17$ with fixed margins, and a relative ratio tending to $256$ as $x\to\infty$ within the power window. At the last doubling near $t^\beta$, $1/4<\beta<2/5$, the net log excess from the original starting power is $(8\beta-2)\log t+O(1)$. Thus the first low exit does not identify a positive spectral threshold.

In fact if $x\to x_0<\infty$ the limiting energy law in the notation of §26 has density proportional to
\[
                 e^{-2E} E^{a-1}
                       \big((2E)^4-(a)_4 x_0\big)^2,
                         \qquad E>0 .                          \tag{165}
\]
Expand the square and integrate the powers against $e^{-2(1+j)E}$ for integer $j\ge0$. The normalized moments of $e^{-2E}$ are $(1+j)^{-d}F((1+j)^4 x_0)/F(x_0)$, exactly those from (158). Polynomial density on $[0,1]$ proves convergence. This is a square with at most one positive zero, so the law charges every neighbourhood of zero. In particular the low exit here arises from destructive interference of two contributions to one slow component. It does not measure growth of a running coupling.

## 37. A fixed word with free power sixteen and first exit at the three-eighths power

**PROVED.** There is also a reading with a strictly signed third-order contribution and the original free power $16$. It avoids any choice based on the unknown matrix (155). This is an intentionally modified detector. The conclusion here does not decide whether the third-order term of the original $J_2$ is present.

Use $1=x,2=y,3=z$ for the spatial axes, $u$ for time, and define
\[
 \begin{split}
  W&=\det(B_{yx},B_{xu},B_{uz})-\det(B_{zx},B_{xu},B_{uy}),\\
  T_R&=g^{-2}(1-\operatorname{Re} U_{12}(R\hat x)),\\
  Z_R^\circ&=\mathcal D W+g^2 T_R O .
 \end{split}                                                     \tag{166}
\]
Here $R$ is any sufficiently large **fixed integer** and $\mathcal D$ is the two-step scalar difference in §36. The $12$ plaquette lies in the time slice of the source. Multiplying by $g^3$ gives just a sum of an ordinary time difference of determinants and the determinant of (1) times a plaquette action density $1-\operatorname{Re}U_{12}$, with no dependence on $t$ in this unscaled word. This and (157) are local in the sense of fixed finite support. Both are time even and gauge invariant.

In the three-colour comparison use the linearized clovers and $T_R^0=|F_{12}(R\hat x)|^2/2$ with the displayed $g^2$ retained. Write $P^\circ_n,G^\circ_n$ for the two centered pairs. For fixed $R$ as above there is $D_R>0$ such that, on every fixed positive power interval with upper power below $2/5$,
\[
 \begin{split}
  G^\circ_n&=(A_\circ+O(t^{-\zeta}))n^{-16},\qquad
          A_\circ=12\,\kappa^3 2^{-12}(12)_4,\\
  P^\circ_n&=A_\circ n^{-16}+D_R t^{-3}n^{-8}
          +O(t^{-\zeta}(n^{-16}+t^{-3}n^{-8})).
 \end{split}                                                     \tag{167}
\]
The dependence on $R$ is determined by an absolutely convergent series as in (152). A single entry of the unsquared tensor tends to $-3K/2$ as $R\to\infty$, with $K>0$ from (31). The $R$ limit is taken on coefficients only. There is no increase of the reading's radius along the sequence of couplings.

### 37.1 Protecting the fast component

The cubic $W$ is odd separately under signs of $y,z$, even under signs of $x,u$, and odd under interchange of $y,z$. In a colour-invariant quadratic on constant curvatures the first four signs allow only $F_{yx}\cdot F_{zx}$ and $F_{yu}\cdot F_{zu}$. Each is symmetric under the interchange. Thus a quadratic with the same character vanishes. There is a further cancellation of first derivatives by full inversion. The following implementation of this observation avoids imposing these symmetries on an individual tree.

Repeat the leading and first-order construction of §25 with the two determinants of $W$, all row orders zero. For a solution on the working box the first-order quadratic after projection is the sum of the two expressions (59), with their signs and the three respective clover rows. On constants the **infinite** first-word sum has the stated character. To verify this with no decay assumption on a random background, take the deterministic primitive $P=a(Y)$ of a constant field. Each term of the action polarization with the two ordinary potentials $O(s^{-3})$, their curls $O(s^{-4})$, $P=O(s)$ and $dP=O(1)$ has absolute shell cost $O(s^{-3})$. Under a change of primitive the gradient potential is $O(s^2)$. The boundary from summation by parts in (30) costs $O(s^3s^{-4}s^2s^{-3})=O(s^{-2})$. The root rotations cancel by the symmetric two-leg pairing as in §13.1. Thus it is legitimate to transform the words and the scalar kernels together by signed permutations and then change the primitive. The same proof works on affine inputs for the terms linear in the derivative, with one extra power of $s$ in the two bounds. That coefficient vanishes because full inversion fixes the two-form value and reverses its derivative. These arguments apply to the full signed sum.

The error from replacing a slowly varying Maxwell field of unit size by its affine jet is $O(m^{-2}\log(2m))$ in this calculation. Indeed the primitive and its curl errors are bounded by $C s^3 m^{-2}$ and $C s^2m^{-2}$ in the interior, from the first-order Taylor estimate as in §13.2. Correct the affine Maxwell error on a fixed complement as in §24.1, now to order $m^{-2}$. The product of two first derivatives obeys the same quadratic bound. Thus the shell sum for the error is $C m^{-2}\sum_{s\le C m}s^{-1}$. The omitted constant and affine tails cost $O(m^{-2})$ including the $m^{-1}$ on the derivative, and the two-residual word expression costs $O(m^{-2})$ by the same estimates as in §13.2 with no row differences. After restoring the two normalized factors this gives $\mathcal L_m m^{-6}$ for the order-one projected quadratic. The projection is the same exact (85) on both slots. Its interior estimates and composition with the next projection were proved in §§18.2–19.2.

The leading representative now costs $m^{-6}$. Its fourth Wick degree at order one costs $C_\eta m^{-6+5/4+\eta}$ by (145) and pure propagation. All orders at least two together fit $g^2 m^{-6+5/2+2\eta}t^{10\rho}$ since $6-5/2<4$. Use the geometric argument of §35.2 with these exponents. It follows that $[W]$ is represented by its ordinary three-row residuals with $O_{L^q}(t^{-\zeta}n^{-6})$ error. The Gaussian pair of the latter is the exact free pair. At leading order the three orientations of each determinant are distinct and two are temporal. The cross term between the two determinants has different sets of orientations, hence zero leading coefficient by the diagonal crossing kernel. The two determinant pairs each give $6\kappa^3(2n)^{-12}$. Consequently
\[
                    P_n^W=(12\kappa^3 2^{-12}+O(t^{-\zeta}))n^{-12}.
                                                                    \tag{168}
\]

### 37.2 Isolating the action in the slow component

Let $V_R=g^2 T_R O$. There is a quadratic form $B_R$ on constant curvatures with
\[
 [V_R]\equiv g^3 [B_R(\text{ordinary residuals})]
             + O_{L^q}\!\left(t^{-\zeta}(n^{-8}+g^3 n^{-4})\right).
                                                                    \tag{169}
\]
To construct it, initialize at a scale $m_0$ a sufficiently large fixed multiple of $R$. At coupling order two the leading polynomial is the Gaussian product of the trace quadratic and the magnetic determinant, with no powers of $g$ inside it. Its Wick degree is odd, at least three by invariance. Its zero-order propagation therefore costs $C K_{\rm step}^{-6}$. At later scales its bound with $g^2$ removed is $C_{R,\eta} m^{-6+\eta}$. At order three the deposits from this polynomial cost $C_{R,\eta}m^{-19/4+2\eta}$ by (145). Their constant quadratic tensors therefore converge absolutely since $19/4-2\eta>4$. Define $B_R$ by the sum starting with the order-three tensor at initialization. Split off the limiting tensor by prescribing the elementary residuals on it, as in (159), or by subtracting its measured clover polynomial at order three. The remaining bound at order three is $C_{R,\eta}m^{-19/4+2\eta}$ by $C K_{\rm step}^{-5}$ propagation on the quadratic vanishing on constants and $C K_{\rm step}^{-8}$ on higher even Wick degrees. All orders at least four fit $C_{R,\eta} g^4 m^{-11/4+3\eta} t^{10\rho}$ using (153)'s recurrence with largest entry $g^3m^{-4}\epsilon_m$. The order-two error relative to $n^{-8}$ costs at most $C_{R,\eta} g^2 n^{2+\eta}$ and the higher errors are power small relative to $g^3n^{-4}$. This proves (169). As in (154), testing against all dimension-four probes at $n=t^\alpha$ with $3/8<\alpha<2/5$ identifies this tensor uniquely, and time reflection makes it even.

Here is the strictness calculation. Use two disjoint initial balls of radii a small fixed fraction of $R$ about the two factors of $T_R O$. Perform the ordinary first eliminations in each separately. Choose the tree order with $x$ first. In the larger box based at zero it agrees exactly with the tree of the second ball after the straight connector along $x$, because the two consecutive motions in that direction cancel any backtracking. The common rotation of all slots of the second ball drops out. Thus both initial representatives can be combined in a common tree with no new order-one term between the two factors. More explicitly the second identity can be used against the first representative in its local frame before cancelling the connector, by disjointness. Terms discarded in this initialization use the fixed-box expansions through sufficiently high order at each fixed $R$.

With $g^2$ removed, call the order-zero and order-one coefficients of the two representatives $T^{[0]},T^{[1]}$ and $O^{[0]},O^{[1]}$. Constants in these four polynomials must be retained before multiplying. Their following bounds are in normalized coefficients at scale comparable to $R$.

* $T^{[0]}$ is $3/4$ plus a Wick quadratic of cost $O(R^{-4})$, evaluating on constants as $|Y_{12}|^2/2$ in the latter tensor. Indeed $\Pi$ has trace three on six orientations at every nonzero momentum, by the curl projection, and permutation symmetry gives diagonal mean $1/2$. Include three colours and the factor $1/2$. The initial real part expands as $|X|^2/2+O(g^2)$ in each fixed norm up to logs by §4.2. $T^{[1]}$ is odd invariant of degree at most three, of cost $\mathcal L_R R^{-4}$ by the crude order-one budget $O(R^2)$ and three surviving slots. The linear Wick part is zero.
* $O^{[0]}$ is a pure Wick cubic of cost $O(R^{-8})$. At order one, apart from the scalar, $O^{[1]}$ has cost $\mathcal L_R R^{-4}$ by (19)–(23) with the two differences. Its Wick quadratic on constant arrays tends to (37) by §§5.2–5.5. The contraction identity for Wick substitution in §25.1 shows this also after the point smoothings. The scalar need not be evaluated.

Consequently at the unit constant test $Y_{23}=H_0$, all other components zero, the order-three quadratic of $V_R$ at initialization tends to
\[
                     \tfrac34(-2K)=-3K/2 .                   \tag{170}
\]
In detail the polynomial to test is $T^{[0]}O^{[1]}+T^{[1]}O^{[0]}$. The scalar of $O^{[1]}$ multiplies a tensor zero on this test. The nonconstant parts in the first product cost $\mathcal L_R R^{-8}$ together, and the second product costs $\mathcal L_R R^{-12}$. Extracting a Wick degree in a bounded product costs a constant by the normalized $\ell^2$ estimates, and evaluation of its quadratic on constants costs $C R^4$. Both costs thus vanish after evaluation. The only remaining term gives (170).

The further order-three deposits do not change this limit. In fact the initial order-two product has norm $O(R^{-8})$ and all later orders two at scale $m$ cost at most $C R^{-8}(m/m_0)^{-6+\eta}$. Each next increment contributes at most $\mathcal L_m C_{K_{\rm step}}m^{4+5/4}$ times that bound to the tensor, with comparable adjacent scales. The geometric sum is $O(\mathcal L_R R^{-11/4})$. Here the fixed enlargement ratio and fractions were chosen independently of large $R$. Thus $B_R(Y)$ tends to the strictly negative number in (170). This derivation distinguishes the cubic action term from both a one-point expectation of the determinant and the nonlinearity of the scalar plaquette factor. In particular the sign on this test uses the vanishing of the source variations in §5.4.

### 37.3 Pair, exit and signed interval

Set $D_R=\langle B_R,B_R\rangle_{\rm time}$. On time-even forms the crossing tensor of §35.3 is positive definite, so $D_R>0$ for all sufficiently large fixed $R$. From (169) the pair of $V_R$ is $D_R g^6 n^{-8}$ up to a power saving times $(n^{-8}+g^3 n^{-4})^2$. The cross pair of $W,V_R$ is $O(t^{-\zeta} n^{-6}(n^{-8}+g^3n^{-4}))$ by odd Gaussian degree for the two leading representatives. Apply §36.2 to this entry and (168), with envelopes $n^{-6}$ and $n^{-8}+g^3n^{-4}$. The two-step scalar difference at one end gains two powers in the cross error. The two ends of (168) give the coefficient $A_\circ$ in (167). In the full free comparator the extra product is an invariant odd polynomial with no linear Wick part. At least three kernels cross in its centered pair, giving $O_R(n^{-12})$ before the $g^4$ factor. This follows directly from the fixed stencils and §5.1. Cauchy–Schwarz for the reflected Gaussian pair, or the same crossing sum with the two time differences, bounds the cross term by $O_R(g^2 n^{-14})$. Since $g^2 n^2$ is power small, this proves all of (167). The short-delay comparison of §36.1 also applies to (166) for each fixed $R$.

Let $z=D_R n^8/(A_\circ t^3)$. Take $3/8<\beta<2/5$ and $\alpha<3/8$ close enough for $3-8\alpha<\min(\zeta,\alpha)$. Uniformly for $t^\alpha\le n\le t^\beta$,
\[
 \frac{P^\circ_{2n}/P^\circ_n}{G^\circ_{2n}/G^\circ_n}-1
               =(255+o(1))\frac{z}{1+z},\qquad
 n_{\rm exit}\sim\left(\frac{A_\circ t^3}{254 D_R}\right)^{1/8}.
                                                                    \tag{171}
\]
The first exit is upper from the original band $(2^{-17},2^{-15})$ after a sufficiently large fixed launch, by $(1+256z)/(1+z)=2$ at $z=1/254$ and the margin proof of §6. The log excesses on doublings from the lower power to the last one below $t^\beta$ sum to $(8\beta-3)\log t+O(1)$ by telescoping. The first-exit law is $(254\,\Gamma(16,2)+\Gamma(8,2))/255$ by the same moment calculation as §26. It too has support down to zero. This proves a strictly signed exit **past** the previous third-power threshold without using an assumption on the tensor of $J_2$.

## 38. Removing the extra area term in (128)

**PROVED.** In the full range of (133), for any coordinate plane, any subset of $M$ sites of the plane in the working box, any one face component and weights of absolute value at most one,
\[
      \left\|\sum_{\rm subset} f_z X_z\right\|_p
                    \le\mathcal L\sqrt M,\qquad
             \|1-U_{\rm loop}\|_p\le\mathcal L g D .           \tag{172}
\]
The loop has a bounded number of straight pieces as in (128). Thus even the cost $gD^{5/4}$ is excessive for the undifferentiated loop. We derive (172) after closing the previous estimates, so it is legitimate to use (136) with its older, weaker terminal bounds.

For $M\le D^{3/2}$ the second term of (128) is already within the first. Otherwise divide the planar test by $\sqrt M$ and write $F$ for one component of the result, $A=\|F\|_p$ for even $p$. Put
\[
                        Z=D^2/\sqrt M .
\]
Up to constants $D\le Z\le D^{5/4}$. Let $U$ be the maximum of one and the supremum of these normalized norms at a larger fixed moment and support constant, with the same $M$. The support is allowed to have fewer than $M$ sites, retaining that denominator. Apply (95) with point cutoff a fixed fraction of $D$ and test against $F^{p-1}$. The residual has norm $\le\mathcal L/Z$ by (146) and the input mass. The direct incidence is bounded by the projection estimate in $\ell^2$. The direct path vanishes by same colour.

For all the other terms repeat the completed coefficient proof of (142), without applying either exceptional path estimate. The input saves $Z^{-1}$ by total mass, since the internal bounds are per initial point. Each external incident target costs at most $C Z$ extra. Indeed at order zero the inverse fourth power sums on the plane at bounded cost and at positive order the inverse cube does too. With normalized weights this costs $C M^{-1/2}$ and $C_i M^{-1/2}D^i$ respectively, within $C Z$ times the two original costs. This estimate includes the direct positive incident hit by opening the initial point. The external path multiplier on a point generator is bounded and leaves a reweighted test of the same planar type. The surviving internal averages now have the full (146) bounds. It remains to check the total change $Z^{h-1}$ against (142).

* For $h\ge1$, $Z^{h-1}\le C D^{5(h-1)/4}$, completely paid by (142).
* For $h=0$, $Z^{-1}\le C D^{-1}$. If $S+j>0$ the deficit of (142) is at most $3/4$. If both vanish use the zero constant vector as before.

Thus each term at positive order $k$ costs $\mathcal L\epsilon_D^k U^r A^{p-r}$ or less, for $r\le k+2$ as in (147). At the cut one may pay the crude fixed power for every original planar factor since $p$ is fixed. This gives $A\le\mathcal L(1+\epsilon_D^{1/3}U)$ up to arbitrary small tails. Iterate at increasing moments and support as in §34, starting from the trivial bound $\mathcal L\sqrt M$. This proves the first estimate of (172).

In a sum of the framed link deviations along $r$ steps in one direction the linear parts now cost $\mathcal L g\sqrt{rD}$. The terms beyond linear at one link cost $\mathcal L g^2 D$ by the strip coefficient and remainder proof in §31.2, which used only (128). Thus the additional cost $r\mathcal L g^2 D$ fits the first since $g\sqrt{rD}\le C gD$. Use the dyadic interval product proof of §30.3 with $gD$ in place of $gD^{5/4}$. The squared error has room to absorb the maximum over dyadic intervals by the strict power margin. This proves the second estimate and gives $1-\mathbb E\operatorname{Re}U_{\rm loop}\le\mathcal L g^2D^2$.

**ARGUED · next calculation.** The immediate gain in (141) is replacement of the per-volume price by $\mathcal L\sqrt{D/d_i}$, since the planar set there has at most $C d_i D$ sites. For a chain of $s$ pending insertions with all kernel radii comparable to $D$ this removes the entire factor $D^{s/4}$. But this does not change the completed bound (142) for two scalar contractions assigned to a first-order defect. For example its primary and new strip may both contract with earlier strips. In §32.1 one sums the new strip at fixed primary location and takes a uniform bound before restricting the primary against the other earlier strip. Two first powers and just one additional power are then saved. The yet unused information is the distance of the first old partner to the **line of the new strip**, jointly with the distance of the primary to the other old line. A calculation retaining those two distances must include the case when old and new strips are parallel, since their common earlier coordinates can coincide. An estimate on such assignments should also be checked on the terminal path cases of §33 and in the preliminary surface bound before enlarging (133). No impossibility claim is made about these routes.

### 38.1 A joint bound and a case it misses

**PROVED.** Consider the absolute sum at one such birth, with the two older secondary labels on lines $I,J$ and the new strip in direction $\nu$ preserving the coordinate $\mu$. Write $k_i(x)=(1+|x|)^{-i}$. After summing the old partner of the primary, the new strip and its other old partner, the weight on the primary displacement is bounded by
\[
 C\sum_z k_3(x-z)(1+\operatorname{dist}(z,I))^{-3}
  \begin{cases}
     1,& J\text{ not parallel to }\nu,\\
     D(1+|z_\mu-J_\mu|)^{-3},&J\text{ parallel to }\nu .
  \end{cases}                                                   \tag{173}
\]
The $O(1)$ offsets in a link or face only affect $C$. Here $J_\mu$ denotes the constant $\mu$ coordinate on that line in the second case. Indeed the contraction on the primary sums $k_4$ in one dimension. On the other pair, for nonparallel lines the double sum of $k_4$ is bounded by the sum on a plane. For parallel lines each fixed longitudinal difference has at most $C D$ occurrences, and the $\mu$ separation is retained. The first case saves a **fourth** power from the raw $D^4$ consisting of the displacement mass and the three strip lengths. In the second case the bound is at most
\[
          C D\log(2D)(1+\operatorname{dist}(x,I))^{-2}.       \tag{174}
\]
For this last assertion discard the $\mu$ factor and use the original sum of $k_4$ over the segment on $I$. The convolution $k_3*k_4$ costs at most $C\log(2+|w|)k_3(w)$ by splitting into half-distance balls and dyadic shells. The segment is within $O(D)$ of $x$, and summing the last inverse cube along its full line gives (174), with distance to that line. If the input $x$ itself has a free strip coordinate **not parallel to $I$**, its sum against the remaining inverse square is bounded. This gains the missing power from the input coordinate when it has no other assignment. Both estimates are uniform in the earlier anchors. They can therefore be used at disjoint assignments in reverse order.

**PROVED · limitation of this absolute majorant.** Take the two long strips on the second contraction parallel and coincident for the value $z=x$ in the majorant, and let $I$ contain $x$. A positive fraction of $D$ identical longitudinal pairs then give $k_4(0)=1$ in that second contraction. The primary and its partner can coincide too. The absolute model sum is at least $c D$ at this fixed input. In particular the gain in the first case of (173) is not uniform in all anchors. This example is about the positive kernel majorant alone. It does not establish a contribution of this size after summing tensor components of any Wilson term. The first remaining configurations to examine are parallel strips with the earlier primary already on the first old strip, for example when that strip was created alongside the input. In that case transferring (174) to a putatively independent input coordinate is unjustified. One can still try to sum the location of the other old anchor or keep the oriented incidence instead of $k_4$.

## Sources and places used

**Scope of §§31–38.** I continued [this draft](attack.md) from prefix `076380b53cb1e522`. The state, detector, action and comparison inputs are the written derivations here, in particular §§2–5, 9, 13, 17–19, 21–26 and 30. I consulted the supplied row 2754 directly at §33.1 (135), §42.1 (176), the exit proof of §47 and §49. The state and detector are derived in §§17 and 9.1 without importing the row's unreviewed estimates. The external papers listed below were read in the indicated places by the earlier sessions as recorded in this draft. I used no additional external paper for this continuation. The prompt attributed imaginatively to David Brydges is original, with no claim of endorsement. The proof of (165) uses a second calculation by integrating the spectral density, separate from time differencing the pairs. It checks the polynomial dependence, not the Wilson error estimates. [Exit.lean](work/Exit.lean) contains the new finite algebra, unrun. No numerical input enters §§31–38.

**Scope of the continuation.** Sections 21–30 use the local definitions and identities in the indicated sections of this same attack, continuing snapshot `595b1fda159c10e9`. The row 2754 source for the task and the detector is listed below. I consulted §33.1, §42.1 equation (176), §47 and §49 directly in this continuation. No theorem or estimate of that row is an input. No new outside paper was used for §§21–30. The direct outside readings listed below are those recorded by the earlier sessions. The new exact integer and Lean sources are linked in §27. The analytic estimates are written proofs subject to review, with no independent verification claimed.

**CITED · read directly in the places indicated.**

* Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf), §4 p. 6, field correspondence, definition of gap and problem statement, and §5 p. 6 on clustering. Used to delimit the goal. No continuum existence theorem is imported.
* Matthew Rizik, Christopher Monahan and Andrea Shindler, [Renormalization of CP-Violating Pure Gauge Operators in Perturbative QCD Using the Gradient Flow](https://arxiv.org/pdf/1810.05637), §1 paragraph on lower-dimensional mixing and §3.1, equations (3.1)–(3.5). Context for mixing of three- and two-curvature operators. Their operator, symmetry and regularization differ. No coefficient or theorem from there is used.
* Martin Lüscher and Peter Weisz, [Background field technique and renormalization in lattice gauge theory](https://arxiv.org/abs/hep-lat/9504006), abstract only, for background gauge symmetry context. The finite-word polarization and gauge cancellations in §5 are derived here. No perturbative renormalizability assertion is a premise.
* Owner, [brief for 2759](BRIEF.txt), WHAT WE WANT through HOUSE RULES, SHA-256 prefix 7a97fe117afc02bd. Supplied [push index](drafts/push/README.md#L192), items 85–101, prefix aa2f516cc9940c81, for orientation and the stated comparison. The expert prompt is an original proposal, not a quote or an endorsement.
* Astra, [Slow neutral signals on the Wilson field](drafts/push/2754.md), row 2754, prefix ba789e785d532733. Read the summary, §33 including (135)–(136) for the state definition, translation and reflection argument rederived in §17, §42.1 for the three words, §§43–44 for the framed curl and free comparison, §§47–49 for the band, linear equations, open colour line and outstanding relative error. Inputs from this row are its state construction and the definition of its observable. The estimates and free powers used in this note have been derived above.
* Astra, [What survives integration over the links?](drafts/push/2753.md#L21), row 2753, prefix d988ef98e825c008. Consulted selected passages, especially the single-plaquette first-moment discussion in the opening transfer calculation near line 34. The weaker logarithmic all-moment estimate (2) is derived independently by reflection on the periodic cube.

No other work known only through the supplied record is used as a source of a statement or idea. The two public release directories were located but supply no hypothesis. The calculations use standard elementary Haar integration, Fourier, probability and Hilbert-space identities as detailed in the text.

