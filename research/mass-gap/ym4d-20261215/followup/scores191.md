# LS191. Local scores bound the translation spectrum from below at every frequency

25–26 December 2026 UTC. Working argument, same lineage. We use ordinary four-dimensional isotropic pure Wilson SU(2), probability Haar, action $\beta H$ for $H=\sum_p(1-\operatorname{Re}P_p)$, real part the quaternion scalar or half trace. This tests the **normalization** of [RC190](relative190.md) and the [geodesic bound](geodesic191.md). No vacuum, gap or existence conclusion follows.

## 1. Results and input laws

Let $\beta\to\infty$. Use either of the following regimes.

* **Circles.** Even ordinary periodic rectangles with smallest side divided by $\log\beta$ tending to infinity. More generally all sides may diverge at any rates if the fixed-list Gaussian limit in §2 holds on those rectangles.
* **Volume first.** At each fixed $\beta$ use any local weak limit of even ordinary rectangles with every side tending to infinity. In this case we additionally use the axial cones of [SG189i §2](spatial189i.md), on the [QR129i](rigidity129i.md) and [MA53](match53.md) inputs, for **all** ordered pairs of distinct axes, on that law. There is no finite-circle cone assumption.

Write $F_{\beta,p}=\sqrt\beta\operatorname{Im}P_p$ in a common frame, transporting to a fixed root along fixed paths inside a fixed box for each finite list. The limit $F$ is the three-color exact two-form Gaussian with covariance $P$, the orthogonal projection onto the closure of lattice curls on square-summable fields, separately in each color. Use the one-face moment estimate [UT188i (2)](uniform188i.md) throughout. Section 2 treats the fixed-list input including rectangular sides. The [earlier local weak limit](coarse18.md#local-weak-limit-and-its-integrated-gaussian-covariance) suffices on its own domain.

Take a centered real gauge-invariant mark $O_\beta$ in a **fixed microscopic box**. Assume that in local tree gauge it converges to a centered square-integrable function $O_*$ of finitely many $F$'s, invariant under common color rotations. Precisely, require convergence of its second moments, its covariances with each fixed translate and its products in expectation with each fixed polynomial in any finite rooted list of $F_\beta$, to the corresponding Gaussian values. We allow passage to subsequences for this condition. Section 5 gives an application with multipliers varying on scale $\beta^{-1/2}$.

Use the raw translation spectrum of $O_\beta$. On a finite rectangle its density $D_\beta$ is the unnormalized Fourier sum of the covariance, with probability counting measure on the frequency grid. On an infinite law use probability Haar $dq$ on the four-torus. The Gaussian density $D_*$ is continuous. In both regimes, with no reflection parity required,
$$
    d\mu_\beta(q)\ \ge\ (D_*(q)-o(1))\,dq .                         \tag{1}
$$
Here and below $dq$ in the finite case is grid measure. The error is uniform, including at frequency zero. On infinite laws (1) leaves any singular part untouched.

Assume now that $O_\beta$ is odd in time about the central plane through zero. Then
$$
                  \|D_\beta-D_*\|_\infty=o(1)                       \tag{2}
$$
in the following two cases.

1. On the circles assume in addition that it is odd under each of the three spatial reflections about zero.
2. In the volume-first regime there is **no spatial parity restriction**. Density is with respect to full Haar, with no singular part.

For any two arrays of translates with coefficient second norms at most one whose indexing sets have distance tending to infinity (cyclic distance in the periodic case), their raw covariance tends to zero in (2). Indeed replace $D_*$ uniformly by a fixed trigonometric polynomial. Its covariance between the two arrays is eventually zero and the errors cost their supremum by Parseval. In particular the reflected returns of [RC190 (2)](relative190.md) for such normalized marks vanish at every fixed positive physical lag if the two words separate in both time directions. This applies at arbitrary diverging lattice separations and does not use the relative heat assumption.

## 2. Microscopic limit in a rectangular box

Here is a route using only one-face moments, a pressure comparison and integration by parts. It adapts the tile idea in [Hexagon 2612.05597v1, §§3 and 5](https://hexagonmath.org/pdf/2612.05597v1#page=13), December 2026. [Page 1](https://hexagonmath.org/pdf/2612.05597v1#page=1) lists Toru Tanaka as sponsor and submitter, and credits OpenAI Codex, Google Gemini and Anthropic Claude. Proposition 5.2 takes $n=\lfloor\beta^{1/24}\rfloor$, group dimension $D$, the tile and chart regime of Proposition 5.1 and a continuous marginal density with entropy at most $M n^3\log\beta$ relative to the free tile, $8(M+1)\le(300D+300)n$. It gives a coupling to the tile Maxwell law with summed squared normalized Hilbert–Schmidt error at most $(1050D+20M+50)n^3\log\beta$ on the scaled plaquette matrices. The proof outline uses a cutoff, Gaussian transportation and gluing. In the rendered text on pp. 13–14, the bad set and the cutoff use the same threshold $A n^4 \log(\beta)/2$, with $A=300D+300$. The dimension count below is related to Theorem 3.2(a). No conclusion of that paper is used as an input, and there was no Lean replay.

Let $V$ be the number of sites. Take $n=\min(\lfloor\log^2\beta\rfloor,\min_i L_i)$ with $L_i$ the periods, and cut each circle into intervals of $n$ to $2n$ vertices (allow a single interval, removing the wrap edge). Write $B$ for a tile. Delete faces using edges between tiles or across the cuts. In each open tile gauge a coordinate-ordered spanning tree to identity. On in-tile edges product Haar separates into tree variables and independent Haar on the remaining $k_B=|E_B|-|B|+1$ links by successive translations at vertices. Transform also cut edges by those gauges, which preserves their independent Haar. Each non-tree link in this gauge is a loop fillable with $O(n)$ elementary faces by commuting one step through a coordinate-ordered path. The same linear identity for infinitesimal coordinates telescopes the signed curls.

Write $Z_B(t)$ for the open tile partition at $t\in[\beta/2,2\beta]$. In the identity chart $U_e=\exp(a_e)$, $a_e\in\mathbb R^3$ on non-tree links, normalized Haar has density $c(1+O(|a_e|^2))$. Let $d_B$ take the curl after setting tree entries to zero. It is injective by the preceding loop formula. Uniformly on these tiles,
$$
 Z_B(t)=(1+o(1))c^{k_B}\int_{\mathbb R^{3k_B}}
                         \exp(-t\|d_B a\|^2/2)\,da .               \tag{3}
$$
For details let $b=\log\beta$. The sublevel $t H_B\le b^{12}$ lies in $\max_e |a_e|\le C b^8/\sqrt\beta$ by the chord triangle inequality and the loop fillings. The analogous Gaussian sublevel lies in the same chart box by the linear formula. In that box the log Haar error is $O(n^4 b^{16}/\beta)$ and the action Taylor error is $O(n^4 b^{24}/\sqrt\beta)$, both vanishing. The Wilson integral outside the box costs at most $\exp(-b^{12})$. Both full integrals are at least $\exp(-C b^9)$ by taking all $a_e$ within $\beta^{-1/2}$ of zero. The Gaussian probability outside the box is at most $\exp(-b^{12}/2+O(n^4))$ by its chi-square moment. These estimates prove (3).

The same lower comparison, with an extra factor $\exp(-C n^3\log\beta)$, holds when all non-tree links on the surface are constrained by $|a_e|\le\beta^{-1/2}$. To see this, each scalar coordinate has Gaussian variance $\le C n^2/t$ by the linear filling and covariance $t^{-1}$ times an orthogonal projection for $d_Ba$. Thus for the $r=O(n^3)$ constrained scalar entries the covariance has norm $\le C r n^2/t$. A standard $r$-dimensional Gaussian of Euclidean norm $\le c_1/(\sqrt r\,n)$ maps into the constraint ball. Its probability is at least $\exp(-C n^3\log(2n))$ by a cube inside the ball, with the empty case automatic. The discarded Gaussian tail is smaller. Constrain each cut edge separately to the same radius, at Haar cost $\exp(-O(\log\beta))$ per edge. Every restored face now costs $O(1)$ in action since all its edges are cut or surface links. There are $O(V/n)$ such faces and cut edges. The opposite comparison follows by dropping those nonnegative actions.

Consequently at fixed $1/2\le u\le2$, writing $Z$ for the full partition and using the **same** tiles at the two couplings,
$$
 V^{-1}\log[Z(u\beta)/Z(\beta)]
    =-\frac{3\sum_B k_B}{2V}\log u+o(1)\longrightarrow-\tfrac92\log u .
$$
The error $O(\log\beta/n)$ tends to zero. Convexity in $u$ and the two difference quotients at one give $\beta E H/V\to9/2$. The argument is uniform in larger periods, so it passes also to volume-first laws. By UT188i and $|\operatorname{Im}P_p|^2=2h_p-h_p^2$ with $h_p=1-\operatorname{Re}P_p$, the sum of the limiting second moments on the six faces at one base point, all colors, equals nine.

To identify the law, take a subsequential limit of the rooted fields using UT188i for every fixed moment. On finite sets one can change fixed paths at vanishing cost in every finite moment, since the comparison loop has bounded filling. For an oriented unit link-color basis vector $e$ write $d e$ for its lattice curl. Haar integration by parts gives, in the limit, for every polynomial $f$ of finitely many face variables,
$$
                E[F(d e) f(F)]= E[\partial_{d e} f(F)] .            \tag{4}
$$
Indeed vary that link by multiplication at its base, using the chosen unit color transported from the root, scaled by $1/\sqrt\beta$. The divergence of this field is $O(\beta^{-1/2})$ since transport paths are fixed. In a common local tree gauge each link differs from identity by $O(\beta^{-1/2})$ in every fixed moment. Differentiating a rooted face gives its signed incidence times the unit color up to the same error, since differentiation of its conjugating paths acts on the imaginary part. Differentiating the action gives the signed sum of the corresponding scaled face imaginary parts with that error, by the derivative of the real part under quaternion multiplication. These evaluations can be made in tree gauge with root gauge fixed to identity because the directional derivatives transform covariantly. This proves (4). The same identity follows from the local conditional law after volume first.

For finite curls $w$, (4) gives Gaussian moments on their span recursively, hence a Gaussian law by moment determinacy. It also gives $E F(w)F(a)=\langle w,a\rangle$ for any finitely supported face list $a$. Approximate $P a$ by finite curls in second norm of coefficients. The corresponding random variables converge in second norm and the squared residual from $F(a)$ equals $E F(a)^2-\|Pa\|^2$. On each face-color basis entry this is nonnegative. The sum of the projection diagonals at a site equals nine by Fourier transformation, since the curl symbol has rank three per color except at zero. The moment sum above holds at every site by translation and invariance of the color norm. All residuals therefore vanish. This identifies the full Gaussian and proves the input, without assuming that a random constant curvature is absent.

## 3. A lower bound uniform in the frequency

First consider only the Gaussian. The projection of $O_*$ onto constants is zero by centering. Its projection onto linear Gaussian variables is also zero since no nonzero color vector is invariant under common rotations. The same applies separately to its tails after truncation in the orthogonal expansion in Wick polynomials. If $G$ is any such tail then
$$
 \sum_x |E\,\overline{G}\,\tau_x G|\le C_{\mathcal B}\|G\|_2^2       \tag{5}
$$
where $\mathcal B$ is the fixed finite list. Indeed, whiten the variables in this list on their nonsingular subspace, and let $R_x$ be their cross covariance with the whitened translate. Its operator norm is at most one, and its squared norm is summable in $x$ by Parseval since the covariance symbol $P(k)$ is bounded. The degree $l$ cross pairing is the tensor power $R_x^{\otimes l}$ in the normalized symmetric tensors, and different degrees pair to zero. This follows by expanding the cross expectation of the two Wick exponentials $\exp(u\cdot X-|u|^2/2)$, which gives $\exp(u^t R_x v)$. Thus every degree $l\ge2$ gains the same summable majorant $\|R_x\|^2$. This proves (5) and continuity of $D_*$. The finite-dimensional Hermite expansion used here follows for example by density of polynomials, since a function orthogonal to them has Gaussian-weighted Laplace transform identically zero by its power series.

Use local Wilson scores
$$
 G_\beta=\frac1{\sqrt\beta}\sum_e
      \big(\beta V_{\beta,e}\cdot\nabla_e H-\operatorname{div}_e V_{\beta,e}\big).
                                                                    \tag{6}
$$
Here $e$ now ranges over finitely many links, with a three-component tangent field at each. Start from color-equivariant polynomials $V_e$ of a finite list of rooted fields, evaluate on $F_\beta$ and transport the output to the link frame along fixed paths. Thus the scalar score is gauge invariant. The computation of (4) shows joint local convergence in moments of the scores and the fields, with
$$
    G_*=\sum_{e,a}\big[F(d e_a)V_{e,a}(F)
                       -\partial_{d e_a} V_{e,a}(F)\big],
$$
where $a$ labels a unit color. More precisely (6) differs from this polynomial evaluated on $F_\beta$ by a quantity tending to zero in second norm. In mixed products with $O_\beta$ use Cauchy and the local hypothesis of §1. Fixed translates may be evaluated in the common frame since all end products are invariant, and comparing fixed transport paths costs a vanishing error.

The crucial locality is **exact**. Integrating at each differentiated link in (6) moves the derivative onto the other factor. Thus the covariance of $G_\beta$ with any translate of $O_\beta$ or $G_\beta$ vanishes if the translated support misses these links. No differentiability of the other factor is needed for this disjoint case. The mixed and score spectra are trigonometric polynomials of fixed range converging uniformly to their Gaussian counterparts. Hence positivity of the spectrum of $O_\beta-G_\beta$ gives
$$
 d\mu_\beta\ge(2\operatorname{Re}D_{O_*,G_*}-D_{G_*}-o(1))\,dq .      \tag{7}
$$
This is also valid on an infinite law by testing finite translation sums.

We can approximate $O_*$ by such $G_*$ with $\|D_{O_*-G_*}\|_\infty$ arbitrarily small. By (5) first truncate to finitely many Wick degrees $l\ge2$. Each term is a finite linear combination of Wick products of $l$ linear forms $F(a_i)$ for finitely supported face lists $a_i$. We may use coefficients invariant under simultaneous color rotations by averaging them over that compact group. In each product replace the first argument $a_1$ by
$$
       B_N a_1=\big[I-(I-dd^*/16)^N\big]a_1 .
$$
This has finite support and is the curl of a finite link list. The resulting Wick product is a Gaussian score of the required form. Indeed write $B_Na_1=d v$ and take $V$ equal to $v$ times the Wick product of the other $l-1$ forms. The derivative term in (6)'s limit subtracts precisely the contractions with that first argument since $P d v=d v$. Color averaging commutes with this construction and gives an equivariant $V$ for the invariant sum.

For completeness, the degree $l$ covariance density at total frequency $q$ is the integral of $l!$ times the squared norm of the tensor
$$
 \frac{1}{l!}\sum_{\pi\in S_l}\bigotimes_{i=1}^l P(k_i)\widehat a_{\pi(i)}(k_i)
$$
with $k_l=q-\sum_{i<l} k_i$, against probability Haar on the first $l-1$ angles in four dimensions. This is the Wick pairing formula followed by convolution, with the same symmetrization applied to the sum of tensors for a linear combination. On exact two-forms $dd^*$ has multiplier $\omega(k)=4\sum_{i=0}^3\sin^2(k_i/2)$ by exterior multiplication by the difference vector and its adjoint. The residual in the changed argument therefore has multiplier $(1-\omega(k)/16)^N$. The other factors are uniformly bounded for the fixed truncation. **Each** individual $k_i$ has Haar law on this slice even at $q=0$, because $l\ge2$. The residual density is bounded uniformly in $q$ by a fixed multiple of
$$
                 \int (1-\omega(k)/16)^{2N}\,dk\longrightarrow0.
$$
This proves the approximation. Taking a fixed accurate score in (7) before the lattice limit proves (1). A single linear Gaussian variable would not justify this slice argument.

## 4. Upper bounds and the role of parity

Use one normal axis and write $u$ for its angle, $p$ for the other three. Take a common even width $r\ge2$ so the mark fits in $[-r/2,r/2]^4$. Its sign under reflection in the selected central plane is $\sigma=\pm1$. Write $R_0(p)$ for the tangential marginal density in the finite case. For fixed $p$ with positive marginal, normalize the raw Fourier coefficients in the normal variable by this marginal. They have modulus at most one. At lags $r\le l\le n-r$ on a circle of length $n>2r$ they have the form
$$
        \sigma\int_{[0,1]} (z^{l-r}+z^{n-r-l})\,d\nu_p(z),
                 \qquad \nu_p([0,1])\le1.                           \tag{8}
$$
In fact integrate the width-$r$ mark, with its spatial Fourier coefficients, as a transfer insertion. Reflection gives its adjoint times the sign and conjugates Fourier coefficients. The raw terms are $\sigma$ times nonnegative squared entries multiplied by $\lambda_i^{l-r}\lambda_j^{n-l-r}$ divided by the ordinary trace. Pair the interchanged orders using transposition of the insertion with the same Fourier coefficients in a real eigenbasis. Its transpose is $\sigma$ times itself. Factor out the larger eigenvalue to the power $n-2r$ and set $z$ to the ratio of smaller to larger. Split equal pairs evenly and omit doubly zero pairs, using $0^0=1$. The bound at $l=r$ gives the mass bound. This uses positive transfer in each axis as in [OL188i §1](link188i.md). The translation transverse to the chosen axis leaves its Fourier phase unchanged under that axial reflection. At a zero marginal all densities there vanish.

Here are uniform consequences for the conditional density $D(u,p)/R_0(p)$. The part of (8) with $z\le1/2$ has bounded second Fourier derivative in the following sense. Write each lag with the representative of smallest absolute value, pair opposite lags as cosines, and extend to continuous $u$. The sum of the absolute coefficients times $1+l^2$ in those representatives is bounded by $C_r$. For $z>1/2$ extend (8) to all lags $0,\ldots,n-1$ and correct the finitely many contact coefficients of absolute cyclic lag $<r$. Those corrections too cost at most $C_r$ in the same weighted sum. Thus the conditional density is the sum of an even polynomial with uniformly bounded value and first two derivatives and
$$
  \sigma\int_{(1/2,1]} z^{-r}\,
      \frac{(1-z^n)(1-z^2)}{1-2z\cos u+z^2}\,d\nu_p(z) .           \tag{9}
$$
Use $2n\mathbf1_{\{u=0\}}$ for the fraction at $z=1$. The formula follows by two finite geometric sums. In particular, for $\sigma=-1$,
$$
  0\le D(u,p)\le C_r R_0(p),\qquad
  D(u,p)\le D(v,p)+C_r v^2 R_0(p)\quad(0\le |u|\le |v|\le\pi).       \tag{10}
$$
For either sign, values and difference quotients of the conditional density on any arc away from zero are bounded uniformly on that arc. These assertions follow from the sign, monotonicity of the fraction, and its uniform smoothness there.

If all four signs are negative, successively apply the first bound of (10) in each coordinate, averaging the current coordinate with the others fixed. This gives $D_\beta\le C_r E O_\beta^2$ everywhere. The marginals are then uniformly bounded too. On compact sets where **every** angle is nonzero, the difference quotient bounds and local covariance convergence give uniform convergence to $D_*$. Indeed weak convergence follows by polynomial testing and the bounded masses. A deviating value would force a deviation of the same sign on a fixed neighborhood with positive limiting grid measure. For any sequence of frequencies converging to $q$, move each coordinate tending to zero to a grid angle tending to a fixed small $\delta>0$. By (10) the original density is at most the moved density plus $O_r(\delta^2)\sup E O_\beta^2$ in the limit superior. Send $\delta$ to zero. Continuity of $D_*$ and (1) prove (2) by compactness.

On the infinite law first take a mark of definite parity in each spatial coordinate as well. Disintegrate over the tangential marginal in each normal direction. The normalized Fourier coefficients at $l\ge r$ are now $\sigma\int z^{l-r}d\nu_p(z)$ by the positive reflected transfer on the mark shifted into the future, with $z=e^{-E}$ and the same mass bound at $l=r$. Indeed the reflected tangential measure on the shifted mark is dominated by the raw tangential marginal by Cauchy on every tangential translation polynomial, so it can be disintegrated against that marginal. The cone bounds $|\sin(p_j/2)|\le\sinh(E/2)$ for each tangential coordinate. The infinite version of (9) has factor $1$ in place of $1-z^n$ and a unit atom at zero for $z=1$. This follows by matching all Fourier coefficients. For a negative sign positivity excludes that atom. Thus (10) holds conditionally in time, and in each normal direction the conditional density and first derivative are bounded away from zero angle. When a tangential angle has absolute value at least $\delta>0$, the cone keeps $z\le1-c_\delta$, giving those bounds throughout the normal circle.

To justify joint densities, restrict first to $|q_i|\ge\delta$. Test a rectangle there, integrating out each of the other three coordinates successively with its conditional bound, retaining the restriction in $i$. Then apply the away-from-zero conditional bound in $i$. This dominates the joint measure on the strip by $C_{r,\delta} E O_\beta^2$ times Haar. The only possible singularity left is at the common origin, which oddness in time excludes. In fact the time conditional upper in (10) puts at least half the mass outside $|q_0|<\delta_r$ for sufficiently small fixed $\delta_r$. The strip bound then bounds the full tangential marginal omitting time by $C_r E O_\beta^2$ times Haar. A second use of (10) bounds $D_\beta$ globally, hence all tangential marginals. On a strip $|q_i|>\delta$ the conditional derivative bounds now give uniform bounds for all four weak first derivatives of the joint density there, by integrating against smooth test functions. Local mollification gives equicontinuous representatives on compact subsets away from the common origin. Weak convergence gives locally uniform convergence there. Use the second bound of (10) in time alone to bound the upper near the origin by the value at time angle $\delta$ plus $O_r(\delta^2)\sup E O_\beta^2$, almost everywhere. This proves (2) after $\delta\downarrow0$ for the definite parities.

Finally split the time-odd mark into its eight spatial parities. The local convergence condition holds for their real linear combinations. Indeed approximate $O_*$ in Gaussian second norm by color-invariant polynomials. The local mixed moments and second moments give the same approximation error in the limit for $O_\beta$. Reflections preserve second norm and transform the finite rooted lists into signed reflected lists up to a vanishing transport error. Thus the approximation passes to each combination. Apply (1) to the sum and the difference of any two pieces. Since the two diagonal densities converge uniformly, the two lower bounds squeeze the real part of their mixed density to its Gaussian value uniformly. All cross measures are absolutely continuous by spectral Cauchy. Adding proves (2) on the full time-odd class.

## 5. Which normalized fields this excludes

In the notation of [BC190](bridge190.md) take $O_\beta=K^{-1/2}W(X)\cdot(u_{+,e}-u_{-,e})$, with $|W|\le1$ and $K\ge\beta$. Suppose that the spatial input list is in a fixed box and that in a left frame the sum of the uniform first derivatives is $O(\sqrt\beta)$. In local spatial tree gauge the remaining links are fixed loops. After multiplication by $\sqrt\beta$ their imaginary parts equal the corresponding signed sums of rooted face fields up to $o(1)$ in every fixed moment, by multiplication of a bounded number of near-identity factors. The restrictions of $W$ to links $\exp(a_e/\sqrt\beta)$ in this gauge are uniformly bounded and equi-Lipschitz on compact sets of the $a_e$. Along any sequence one can extract locally uniform convergence and convergence of $\sqrt{\beta/K}$. The difference of the two half scores divided by $\sqrt\beta$ uses just the signed imaginary parts of the two temporal face fields in the link frame, the spatial weights canceling. All fixed paths used to compare these frames have the vanishing errors of §2. Thus the local convergence requirements hold on that subsequence by UT188i and gauge invariance, also for reflected pieces. The same reasoning works for a fixed formula in scaled transported faces continuous outside a Gaussian null set and bounded by one. In particular, saturating $\sqrt\beta\,\operatorname{Im}P$ by $v\mapsto v/\sqrt{1+|v|^2}$ on a fixed spatial plaquette at the frame endpoint is allowed. So is the unit imaginary direction of a fixed transverse plaquette in [GD191 (4)](geodesic191.md). The limiting three-vector for that plaquette has covariance $I_3/2$ by color and lattice symmetry of the projection, so its origin has probability zero. This example can retain order-one raw variance while its positive-time reflected return vanishes in the volume-first regime.

So the four-odd projection of each such current cannot give a nonzero matched vector on the stated circles, and **no** such time-odd current can do so on the specified volume-first laws. The vanishing of returns holds along the full sequence by subsequence extraction. A positive limiting semigroup at a fixed positive time is injective for a self-adjoint nonnegative Hamiltonian, so a matched vector with this vanishing return is zero. There is no assertion for arbitrary growing input sets, for scalings that increase the coefficient second norm, or for general even spatial components on the finite circles. Weak convergence and bounded density alone would permit a narrowing upward spike on a spatial coordinate plane there. A decreasing dip is ruled out by (1).

## 6. One field with positive raw variance and vanishing separated returns on the circles

At each spatial vertex $x$ of **row zero** form the transverse clover
$$
 A_x=\sum_{\eta,\zeta=\pm1}\eta\zeta\,
         \operatorname{Im}P(x,\eta e_2,\zeta e_3),\qquad
 C_x=A_x/|A_x| ,
$$
using zero when $A_x=0$. Here $P(x,a,b)$ traverses $a,b,-a,-b$ from $x$ in that order, inverting links for negative steps. All four loops are based at $x$, so $C_x$ transforms by conjugation there. For a positive spatial 1-link $X$ from $x$ to $y=x+e_1$ use the tangent vector
$$
 v_X=(C_x X+X C_y)/2,\qquad W_X=X^{-1}v_X .
$$
This uses the left trivialization $X\exp(tW_X)$. The coefficient norm is at most one. With the transverse links frozen, $W_X=(\operatorname{Ad}_{X^{-1}}C_x+C_y)/2$ reads only $X$ and its derivative has norm at most one by the unit quaternion commutator bound. Thus one may take $K=\beta+2$ in [GD191 (1)](geodesic191.md). No derivative of $C_x$ is needed.

Let $J_x$ be the difference of the outgoing and incoming log derivatives at that link in direction $v_X$ as in [BC190](bridge190.md), before integrating time links. At the spatial origin of row zero set
$$
                  O_\beta=(J_0+J_{-e_1})/(2\sqrt K).
$$
Reflection about time zero exchanges the two incident steps. Reflections in coordinates 2 and 3 through zero each reverse the sign of the clover by reindexing the signed steps. Reflection in coordinate 1 interchanges the two marked links and reverses them. On reversal the vector prescribed at $X^{-1}$ with interchanged endpoints is
$$
       (C_y X^{-1}+X^{-1}C_x)/2
        = X^{-1}v_X X^{-1}
        =-D(\mathrm{inv})_X v_X.
$$
The log weights are invariant under these geometric reflections. The sum is therefore odd about **all four vertex planes** with no residual translation.

In a common local frame the two endpoint vectors $\sqrt\beta A_x,\sqrt\beta A_y$ converge to the sums of the four positively oriented $23$ Gaussian faces incident at each vertex in that transverse plane. The signs $\eta\zeta$ undo the face orientations. These six scalar coordinates have nonsingular covariance. In a single color the two face lists have adjoint curls supported on the distinct outer boundaries of the two transverse squares, with disjoint link sets. No nonzero combination has zero adjoint curl, which is exactly the kernel condition for $P$. Colors are independent. Hence the two limiting vectors have a joint density, with neither a zero nor exact antiparallel directions of positive probability. In the same tree gauge $X$ tends to identity. This proves the local convergence required in §1 for the mark, by UT188i for the temporal factors, and gives $\lim E|v_X|^2>0$.

For a direct lower on $E O_\beta^2$ use the outgoing temporal link $g$ at $e_1$ above the far endpoint of the positive link from the origin. It occurs in just that one of the four marked temporal plaquettes. Write its half trace as $\operatorname{Re}(XgB)$, with the traversal from the spatial origin going first along $X$ and then forward in time. The active derivative inserts $W_X$ between $X$ and $g$. Vary $g$ by $\exp(t W_X)g$, leaving all other links fixed, and call this derivative $D$. Its coefficient is independent of $g$ so it is divergence free there, even with measurable clovers. Spatial half weights cancel in the mark. Since $W_X^2=-|v_X|^2$,
$$
      D O_\beta=-\frac{\beta}{2\sqrt K}|v_X|^2\operatorname{Re}(XgB).
$$
For $S=-\beta H$, integration by parts gives $E(DS)^2=-E D^2S\le6\beta$ by the six incident plaquettes, and $E[O_\beta DS]=-E D O_\beta$. UT188i gives $E(1-\operatorname{Re}(XgB))=O(1/\beta)$. Hence Cauchy gives
$$
    \liminf E O_\beta^2>0,\qquad
    E[(\theta Y_\beta)\tau_l Y_\beta]\ \longrightarrow\ 0,          \tag{11}
$$
where the second claim is (2) for any unit-second-norm coefficient array of translates $Y_\beta$ of this mark with the two indexing sets separating as in §1. The first claim concerns one unsmeared mark. A nonzero local raw norm therefore survives at the very normalization that loses the reflected signal.

[Finite diagnostic](scores191.py). The check compares a Wick covariance computed in position space with the spectral convolution and the finite curl filter, and tests the contact correction and a false parity extension. Direct two by two matrices test the four clover reflections, the failure of the one-ended version and the temporal derivative. It does not verify the limiting Wilson arguments. Independent review remains open.
