# QS217. A local phase subtraction that retains the scalar sector

27 December 2026 UTC. Working argument for isotropic four-dimensional Wilson SU(2), probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$ per face. Use [MT200 §1](match200.md)'s spatial limits of stationary cylinders at each inverse spacing $m$ and finite $\beta_m\to\infty$. Keep the actual Perron normalization with both spatial half weights and integrated temporal links. Assume that note's same-law reflection, component and cone inputs, [AZ212c (1)](shell212c.md) and [MC214 §5](match214.md)'s microscopic inputs. No ergodicity of the selected cylinder limit or regularity of the running is required.

## 1. A scalar with no static mean in any phase

Take $h=h_\beta$ of MC214 §5, the incident action sum times $\beta/24$ with the mixture mean subtracted. Write $C(t)$ for its axial return in lattice steps, $A=\lim_{k\to\infty} C(k)$ and $C^+(t)=C(t)-A$. Use the radius-three scalar
$$
   d=Qh,\qquad Q=\sum_{i=0}^3(\tau_i+\tau_i^{-1}-2)^2,
   \qquad D(t)=E[d\,\tau_0^t d],
$$
where $\tau_i$ shifts by one in axis $i$. All translation-invariant phases have $E d=0$ exactly. The sum of the four separate squares matters. For large integer $t$, with absolute comparison constants,
$$
 C(t)-C(2t)\asymp C^+(t),\qquad
 c t^{-8} C^+(t)\le D(t)\le C_0 t^{-8} C^+(\lfloor t/2\rfloor).
 \tag{1}
$$
In particular $D(2m)>0$ eventually and $-\log D(2m)=o(m)$.

Indeed write $C(t)=\int e^{-(t-2)E}d\nu(E,p)$ with $E$ in lattice units, using the reflected vector of $h$ shifted forward by one. The zero atom accounts for $A$. For $t>6$ both stencils act under this integral, giving multiplier $q^2$ with
$$
 q=16\big(\sinh^4(E/2)+\sum_{j=1}^3\sin^4(p_j/2)\big),\qquad
 E^4\le q\le 4E^4 e^{2E}.
 \tag{2}
$$
The upper uses [MA53 (2)](match53.md). Null transfer terms vanish. AZ212c on the scalar in four axes gives $C^+(Lt)\le C_1L^{-2}C^+(t)$. Fix an integer $L$ so the coefficient is at most $1/2$. Since $1-z^{L-1}\le(L-1)(1-z)$ on $[0,1]$, the first comparison follows. In the positive part of the integral at $t$, normalized to probability when nonzero, $1-e^{-tE}$ has mean bounded below. Jensen and $tE\ge1-e^{-tE}$ give the lower in (1). For the upper absorb $16 E^8e^{4E}$ in the excess time over $\lfloor t/2\rfloor$.

For each fixed large $k$, MC214 §5 gives a limiting $C(k)\ge c k^{-8}$. These limiting covariances tend to zero as $k\to\infty$ by Gaussian pairing and the integrable Fourier entries of the curl projection. Choose a second fixed $K>k$ with limiting covariance below $c k^{-8}/2$. Hence $\liminf_m C^+(k)\ge c k^{-8}/2$ since $A\le C(K)$. Apply MC214's Jensen argument to the positive-energy measure alone, padding its mass by null transfer to a fixed upper bound. First send $m$ and then $k$ to infinity. This proves $-\log C^+(2m)=o(m)$ and then the claim by (1). No microscopic approximation at growing separation entered.

The bounded-ratio test [MC214 (7)](match214.md) at all fixed fractions is equivalent for $C^+$ and $D$. In either case
$$
                       D(2m)\asymp m^{-8} C^+(2m).                 \tag{3}
$$
For the $C^+$ test use (1) directly. Given the $D$ test, restrict $D(2m)$ first to $E\le K/m$. Its contribution is at most $C_Km^{-8}C^+(2m)$. The tail costs at most $e^{-K}D(m)$, absorbed for a large fixed $K$ (for odd $m$ use monotonicity). Apply the lower in (1) at the fractional lag. Monotonicity also handles floors by using smaller fixed fractions. Thus (3) compares the actual normalizations. At every fixed physical band $0<a\le mE\le b$, (2) keeps the two normalized positive measures mutually comparable, even for modes tending to a null shell.

## 2. Selection from an unconditioned test

Use **one** mark $g_m=d/\sqrt{D(2m)}$ on the tori, cylinder limit and all joint ergodic components. Suppose the signed line [AX216 (1)](axis216.md) holds for it. Along any convergent subsequence of ordered mixture moments one can further extract a nontrivial simple-vacuum scalar completion on a sequence of actual cutoff components, preserving **every** open joint spectral hole of the mixture. In fact there is an exact decomposition of the generated mixture space.

First the padded-insertion norm bound in AX216 §1 passes to almost every component with the same constant. At each fixed cutoff multiply the two half tests by bounded local approximations of the same invariant event, translated far into their respective halves and reflected for the past. By [OB52 §4](oblique52.md) and MT200 §1 reflections fix joint invariants, with gauge-invariant approximation allowed. The errors vanish by raw Cauchy at fixed cutoff. On the diagonal this localizes both inequalities
$-D_m(b)\|F\|^2\le\langle F,A_d F\rangle\le D_m(b)\|F\|^2$
to every invariant event, with $D_m(b),A_d$ here in AX216 notation. Disintegrate on countable dense continuous local tests and polarize, then intersect over pads. The component estimates use the *mixture's* constant without requiring periodic phase selection.

Take the law of all component expectations of rational strictly ordered words, using fixed rounding. Include the constant and rational word translations. Each coordinate is uniformly bounded on a common full-measure set by the padded bounds (for the finitely many small cutoffs use raw suprema). Take a weak limit $\eta$ on the compact countable product of these intervals. Each $z$ in its support is attained as a limit of actual component lists by taking shrinking neighborhoods along a subsequence. AX216 §2 compactness then realizes its ordered moments and translation Grams, uniquely by rational density. [MC214 §4](match214.md) gives simple vacuum on each such $\mathcal H_z$. It needs the uniformly bounded separated parities there, furnished by the same component bounds after coordinate permutations. The list includes the squared norm of the single mark at buffer one. Its mean is one and it is bounded, hence a positive set of $z$ has that coordinate at least $1/2$. The mark has zero mean in each.

There is a unitary intertwining time and space translations,
$$
  \mathcal H_{\rm mix}\simeq\int^\oplus\mathcal H_z\,d\eta(z),
  \qquad [V]\longmapsto ([V]_z)_z,\qquad
  \ker H_{\rm mix}\simeq L^2(\eta)\Omega_z.                        \tag{4}
$$
Use rational words as fundamental sections. Inner products are moment coordinates (bounded rounding changes vanish by compactness), giving the isometry and intertwining first at rational translations and then by continuity. For surjectivity, append a word $W$ far later than $V$. In each fiber its vector is the bounded padded product for $V$ applied to $e^{-TH_z}[W]_z$, with the intervening empty gap $T$ tending to infinity. It tends to $z(W)[V]_z$ by simplicity. The uniform bound gives convergence in integrated norm. Thus the closed range is invariant under multiplication by each real moment coordinate, hence by all continuous functions on the support by Stone–Weierstrass. Such multiples of the fundamental sections are total, by density of continuous functions in the squared-norm weighted finite measures. This proves (4).

In particular the mixture vacuum is simple exactly when $\eta$ is a point mass. This is a test on *all* products. A common open spectral hole passes to every support point. For a rational word its translated autocorrelations at rational times and positions depend continuously on $z$ by construction, with continuity in the translations uniform on compact sets by the same ordered compactness. Thus its finite joint spectral measures vary weakly. For example use the cone and the uniform smaller-buffer bound to get tightness, then Laplace and spatial Fourier uniqueness. Any nonnegative continuous compact test inside the hole therefore has continuous nonnegative integral of mean zero. Apply this to every rational word and use density. Combining with (4), the edge off the kernel is the essential infimum of the phase edges, with an empty positive space assigned infinity. The line power of AX216 (2), when available, is inherited unchanged.

## 3. Recovery of the undifferentiated scalar space

Here assume separately a simple phase match with the padded bounds of AX216 §1 at the strengths in AX216 **(1)** for the undifferentiated scalar with normalization $\sqrt{C^+(2m)}$ and its own phase mean subtracted. Use $C^+$ and $D$ computed on that sequence of phases throughout §3. The derivative products, with the constant, generate the entire scalar completion. This rules out losing a low product mode even when the energy-momentum transfer at an intermediate insertion is zero.

Indeed (3) applies by the padded vacuum bound. Pass to a subsequence where $\sqrt{C^+(2m)}/(m^4\sqrt{D(2m)})$ tends to a finite positive constant. The normalized stencil words converge in their mixed Grams to that factor per letter times
$$
                      \mathcal Q=\sum_{i=0}^3\partial_i^4
$$
in the corresponding positions. On compact strictly ordered boxes, padded insertions with reserved intervening heat give uniformly bounded holomorphic interpolations of the meshes in relative displacements by the joint cone, as in AX216 §2. Explicitly choose one common integer pad at a fixed dyadic physical scale shorter than a quarter of every gap. Insert the spectral exponentials for the remaining displacements, keeping padded insertions fixed at zero spatial position. This agrees exactly on the mesh. On smaller boxes derivatives converge by Cauchy and uniqueness on real positions. The repeated fundamental theorem of calculus gives the scaled finite differences, including cross Grams. The same kernel differentiation constructs the limiting derivative vectors by norm limits of difference quotients.

Let $v$ annihilate all derivative products and the constant. Remove the derivatives one slot at a time. With the other slots fixed, some differentiated and some plain, write $F(t,\mathbf x)$ for the pairing with $v$ using the **plain** letter in this slot. The induction hypothesis gives $\mathcal Q F=0$ throughout its allowed interval of real times. Continue $t$ to a vertical line $t_0+iu$ in that open strip. The neighboring gaps have fixed positive real parts. The padded formula bounds $F$ uniformly in $u,\mathbf x$ since imaginary times and real spatial translations are unitary. Cauchy estimates on smaller neighborhoods give the same bound when the other slots carry derivatives. Consequently
$$
                 (\partial_u^4+\textstyle\sum_j\partial_{x_j}^4)
                       F(t_0+iu,\mathbf x)=0.
$$
The Fourier transform as a tempered distribution is supported at the origin because the symbol is strictly positive elsewhere. A distribution supported at one point is a finite sum of delta derivatives, so the bounded function is constant.

To identify this constant, first choose other positions distinct in spatial coordinate one. Approximate $v$ by finite sums of exterior words whose reflected positions in that coordinate are all distinct and avoid those other positions, possible by continuity. Send $x_1$ to positive infinity with real time fixed. Ordering along coordinate one on the same law now puts the plain insertion last. Vacuum simplicity in this ordering follows by the axis permutation. The large intervening heat projects onto the constant and the final mean is zero. For derivatives of the other slots, factor out a common long heat interval, independent of variations of those slots in small fixed complex neighborhoods. The remaining factors there are bounded by the reserved pads and cone, so Cauchy gives the same vanishing, using permutation invariance of $\mathcal Q$. The uniform original-order norm bound allows passage from exterior approximants back to $v$. Continuity removes the generic restriction. Thus $F=0$ and induction gives $v=0$. This proves totality on the stated scalar completion. No inversion of the stencil on arbitrary cutoff operators was used.

## 4. At each cutoff the two spans already agree

This separate statement needs no line bound in refinement. Fix one joint-ergodic component with the preceding axial, permutation and cone inputs, and subtract its own mean from $h$. Let $R$ be the positive selfadjoint time contraction on the gauge-invariant reflected completion, possibly with nullspace. In any axial ordering this completion is separable by continuous cylinder approximation on the countable lattice. Write $\mathcal S(f;a,l)$ for the closed span of the constant and all finite products of translates of $f$ with arbitrary spatial centers, integer first time at least $a$ and integer consecutive time gaps at least $l$. For integers $b>1$, $a\ge b+3$ and $l\ge2b+5$,
$$
                \mathcal S(Qh;a,l)=\mathcal S(h;b+1,2b+1).          \tag{5}
$$
All these vectors are in $(\ker R)^\perp$. There is no claim about coincident products, a larger representation or uniform costs of approximation.

Use the padded insertion $B(x)$ at $b$ for $h$ at spatial point $x$. It is bounded by $\|h\|_\infty$ already at this cutoff. Indeed the formula of [LN215 (4)](line215.md) is symmetric on bounded future cylinder vectors by moving the insertion across reflection, hence respects null vectors. Iterated Cauchy on a unit cylinder vector bounds $\|B(x)[F]\|$ by $\|B(x)^{2^j}[F]\|^{1/2^j}\le\|h\|_\infty\|F\|_{\rm raw}^{1/2^j}$. Let $j$ grow. A plain word is therefore
$$
     R^{t_1-b}B(x_1) R^{t_2-t_1-2b}B(x_2)\cdots
                  R^{t_k-t_{k-1}-2b}B(x_k)\Omega .
$$
The positive first exponent proves the nullspace assertion, and expansion of the stencils gives one inclusion in (5).

Suppose $v$ annihilates the left side. For a fixed length, remove stencils one by one. The induction hypothesis says that all pairings for the current choices vanish for integer times with first time at least $a$ and gaps at least $l$. Write $n_1=t_1-a$, $n_j=t_j-t_{j-1}-l$ for $j>1$. After expansion each power is $R^{n_j+c_j}$ with an integer $c_j\ge1$ that can depend on the term. The entire pairing is a bounded multilinear functional of the independent continuous functions $r\mapsto r^{n_j}$ on $[0,1]$, by putting $f_j(R)R^{c_j}$ in each term. Vanishing on all monomials implies vanishing on all such functions by polynomial density. In particular the identity continues in the independent empty gaps to $\Re n_j>0$ with $r^{n_j}=0$ at zero. Purely imaginary displacements always retain strictly positive real padding. No logarithm on $\ker R$ is used.

Fix integer times strictly inside these bounds for the moment. At the slot being restored call the pairing with the plain insertion $F(t,x)$, holding all other slots fixed. The continued identity is $QF=0$ at $t=t_0+iu$, $u\in\mathbb R$, $x\in\mathbb Z^3$. All $F(t_0+\delta+iu,x)$ for $|\delta|\le2$ are bounded and holomorphic in a slightly larger strip by the reserved powers. Fourier transform in $(u,x)$ to $(\lambda,p)\in\mathbb R\times\mathbb T^3$ using $e^{-iu\lambda}$. Cauchy–Riemann gives $\partial_\delta\widehat F_\delta=\lambda\widehat F_\delta$, hence $\widehat F_\delta=e^{\delta\lambda}\widehat F_0$ locally in $\lambda$, by testing after multiplication by $e^{-\delta\lambda}$ on compact supports. Thus (2) with $E$ replaced by $\lambda$ multiplies $\widehat F_0$ to zero. Only $(0,0)$ remains and boundedness makes $F(t_0+iu,x)$ constant.

At $u=0$ approximate $v$ by bounded future cylinders. Move $x$ off to infinity along axis one. The other factors, including the reflected approximant, are one bounded cylinder at fixed cutoff. Order it opposite the departing plain mark in axis one. By [AX211b (3)](axes211b.md) and the cone in that ordering, the mark's zero-energy weight equals the squared norm of its joint invariant projection, zero by centering and ergodicity. Indeed averaging in the normal and all tangential coordinates kills every positive energy and retains the entire zero atom by the cone. Hence its long transfer tends to zero in norm. The original-order uniform product bound allows removal of the approximant. This proves constancy with value zero. The resulting pairing vanishes for all $n_j\ge1$. To include zero, approximate $r^{c_j}$ uniformly by $r^{c_j}p(r)$ with $p(0)=0$, using $p(r)=1-(1-r)^N$. This completes induction. Finally lower the integer thresholds for plain words to $b+1,2b+1$ by the same approximation with a sufficiently high fixed power of $p$ to impose any desired minimum degrees. This proves (5).

## Controls and next test

At a free one-particle energy $E=\sqrt{|p|^2+\mu^2}$ the limiting multiplier is $E^4+\sum p_i^4$. It preserves all nonzero massless momenta and the massive edge $\mu>0$. Squaring the sum of second derivatives instead gives $(E^2-|p|^2)^2$, zero on the massless shell. A constant independent static sign added to the plain field disappears under $Q$, so the simple phase in §3 matters. A mixture of two differently scaled centered free scalars can retain distinct two-point moments despite identical zero means, as (4) requires.

Removing the rotated clustering hypothesis can break (5). Put a spatially constant uniform three-state chain in time with $R=rI+(1-r)\Pi_1$, $0<r<1$, $\Pi_1$ projection onto constants. For the reading $f=(-1,0,1)$ a separated plain pair sees $(1,-2,1)$ through $r^l f^2$. But the stencil kills all matrix elements within the repeated $r$-eigenspace by the zero transfer difference. Its only remaining entries connect the constant to $f$, so no stencil word sees the third direction. This time-reflection-positive control lacks the rotated clustering used above.

Test AX216's signed line on this radius-three mark with the normalization of §1 and the strict moving-patch excess on the same mixture. Section 3 requires its separate plain-field input. No line upper, strict excess, total Wilson identification or group extension follows. For comparison [Henning Bostelmann, Claudio D'Antoni and Gerardo Morsella](https://arxiv.org/pdf/0812.4762), Proposition 3.1 and Theorem 3.2, pp. 8–10, (3.1)–(3.5), obtain surjectivity using central elements of a scaling algebra. In (4) widely separated products supply the multipliers directly. Compare the distinct raw-norm assumption of [MI107](mixtures107.md) and the Gaussian stencil of [AF216 §3](angular216.md). [Exact arithmetic checks](stencil217.py), run with `python3 -I stencil217.py`, exercise the two ends, the transfer at an intermediate slot, the phase coordinates and the lost direction. Same-family, no independent check or formal verification.
