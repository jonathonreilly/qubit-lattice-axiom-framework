# OD53. Quadratic low-energy mass outside the square average

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, conecrit53. Same-family exploratory argument. No empirical premise, independent check or formal verification. [Prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round53.md). [H16.1](physical16.md) and [S16.2](scalar16.md) obtained first inverse moments under a seed on stationary cylinders. Here the volume order and group differ. We get every inverse power below two with no seed.

## 1. Setting and bound

Use [MA53 §§1–2](match53.md) on its infinite-volume law at a fixed coupling, its continuous scaling law, or the latter's time phases of [BA53 §2](bands53.md). Thus the regulator is four-dimensional isotropic pure Wilson SU(2), probability Haar, half trace, $0<\beta<\infty$, with periods $n(e_0\pm e_1),n(e_2\pm e_3)$ and $n\to\infty$ even first at each coupling. Use the indicated local gauge-invariant algebra, including geometric images. On refining assume convergence of the joint law on the continuous generators with the buffers of MA53. Only the translations, symmetries and reflection positivities in the 01 plane are needed. In the phase version these hold simultaneously on the countable system, then by continuity. The reflected forward transfer fixes the unit vector of the probability law. There is no comparison with a stationary cylinder or substitution for its Perron value.

Take a bounded real local word $F$ in the square $(-R,R)^2$ in coordinates 0,1, with arbitrary finite extents in the other two. At cutoff use integer $R\ge1$ in lattice units, $H=-\log R_{\rm step}$ with energy infinity on the transfer kernel. In the limit take physical $R>0$ and the continuum $H$. Write
$$
 \psi_F=[U_0(2R)F]_0,\qquad
 F_{\rm av}=\tfrac18\sum_{g\in D_4}gF,\qquad D=F-F_{\rm av},
$$
where $D_4$ is the group of signed permutations of coordinates 0,1 about the square center. For an absolute constant $C$,
$$
 \boxed{\quad\|\mathbf1_{[0,r]}(H)\psi_D\|^2
      \le C\min(1,(Rr)^2)\,\|D\|_{\rm raw}^2,\qquad r>0.\quad}           \tag{1}
$$
This concerns a subtraction **before** passing to the time completion. The square group need not act there. It implies $\|H^{-\alpha/2}\psi_D\|^2\le C_\alpha R^\alpha\|D\|_{\rm raw}^2$ for $0<\alpha<2$ by dyadic summation, including absence of the zero projection. At inverse spacing $M$, replace $H$ by $MH$ and $R$ by $R/M$ together.

## 2. Two averages

First suppose $F$ is odd under reflection with either normal $n$ below. Include the other diagonal since time reversal exchanges the diagonals. In each case use the indicated tangent $v$.
$$
 (n,v)=((0,1),(1,0)),\qquad ((1,\pm1),(1,\mp1)).
$$
Normalize $\|F\|_{\rm raw}=1$ unless zero. Write $\bar F=J_0F$ for the time mirror, including reversal of oriented links. It is a gauge-invariant word in the same square, odd for a listed normal up to sign. Let $\nu_F,\nu_{\bar F}$ denote the time energy measures of the two buffered vectors, $\mu=(\nu_F+\nu_{\bar F})/2$ and $A(r)=\mu([0,r])$. They need not be equal.

Average raw translates over $0\le s<L$ in the indicated direction, denoting this operation by $M_{v,L}$ or $M_{n,L}$, using the uniform interval or the integer points. Put $G=M_{v,L}F$. It remains odd and the width along the normal is unchanged. For $s>2R$ the raw correlation $\langle G,U(sn)G\rangle$ is nonpositive. Indeed the reflection midway exchanges the copies with a minus sign and each is strictly on its own side. To use only origin reflections on the lattice, take **even** $s$ by averaging the normal translates at $0,2,\ldots,2(L-1)$ there. This convention also avoids any issue about half-step diagonal cuts. Expanding the normal average and counting nearby pairs gives
$$
 \|M_{n,L}G\|_{\rm raw}^2\le C(R/L)\|G\|_{\rm raw}^2.                 \tag{2}
$$
The continuum follows by integration, or strictly separated dyadic translates and continuity. Tangent averages may be approximated by finite sums before applying positivity.

Take $0<r\le1/8$ and $L=1/(4r)$, rounded down at cutoff. In the reflected space the joint variables satisfy $|p|\le E$ in the limit and $|p|\le2E$ for $E\le1/8$ at cutoff by MA53 (2), on the principal branch. Both averages act on the buffered vector by averages of $e^{-s a_0 E+is a_1p}$ for $a=v,n$. Forward support is preserved. On $E\le r$ each real part is at least $e^{-1/2}\cos(1)>0$, also using the doubled lattice normal pitch. Raw norm bounds reflected norm, so (2) gives
$$
 \nu_F([0,r])\le C Rr\,\|M_{v,L}F\|_{\rm raw}^2.                       \tag{3}
$$

For tangent separation $s>4R$ the exact raw pairing is
$$
 \langle F,U(sv)F\rangle_{\rm raw}
   =\langle\psi_{\bar F}, e^{-(s-4R)H}e^{isv_1P_1}\psi_F\rangle .
$$
Indeed the reflection of $U_0(2R)J_0F$ is $U_0(-2R)F$. The absolute pairing is bounded by $\int e^{-(s-4R)E}d\mu$ by spectral Cauchy and the arithmetic mean inequality. Smaller lags cost at most one. Integrating the triangular weights, or using $\sum_{k=1}^L e^{-kE}\le\min(L,1/E)$, gives for either original or mirrored word
$$
 \|M_{v,L}F\|_{\rm raw}^2\le C\left(Rr+\int\min(1,r/E)\,d\mu\right).   \tag{4}
$$
Use the tangent for that word. The integral counts zero with weight one and infinity with weight zero.

First (3) gives $A(r)\le C Rr$. This holds for all $r>0$ by total mass at larger lattice $r$, and in the continuum the construction of (3) works at **every** $r>0$. Thus $\int E^{-1/2}d\mu\le C R^{1/2}$ by dyadic summation below $1/R$ and total mass above. Insert $\min(1,r/E)\le(r/E)^{1/2}$ in (4), then (3), to obtain $A(r)\le C(Rr)^{3/2}$ for $Rr\le1$. This gives $\int E^{-1}d\mu\le CR$ by the same summation. Repeat (4) and (3) with exponent one to prove (1) for the odd words.

Finally the spatial flip and diagonal swap generate $D_4$. Write $D$ as the average of $D-gD$, telescoping by successive **left** generator applications to the current image. Every difference is odd under its generator and has raw norm at most $2\|D\|_{\rm raw}$. Word length is bounded by four. The triangle inequality proves (1).

## 3. Both extrapolations fail

For every wait $w>0$ and increment $\tau>0$ in the continuum, (1) gives
$$
 \|e^{-(w+\tau)H}\psi_D\|\le C\min(1,R/(w+\tau))\|D\|_{\rm raw}
$$
by integration of the cumulative distribution. The lattice version uses integer total steps. This is absolute. It permits a ratio to the surviving norm arbitrarily close to one.

For controls outside Wilson theory take a real planar Gaussian field on smooth compactly supported **zero-integral** tests, constant in the other two coordinates, with covariance multiplier $(k^2+p^2+m^2)^{-1}$, $m\ge0$, measure $dk\,dp/(2\pi)^2$. Zero integral makes the massless variance finite and permits taking the zero-mass limit by dominated convergence in the Fourier pairings. Integrating the normal frequency in any reflected pairing gives the kernel $e^{-(t+s)\omega}/(2\omega)$ at tangential momentum $p$, $\omega=\sqrt{p^2+m^2}$. This gives positivity, and Gaussian exponentials inherit it by the positive series in the cross Gram. The same expansion in the time pairing gives sums of energies $\omega$ and momenta $p$, hence the cone. For $m>0$ the nonconstant terms have energies at least $m$ on the generated space by density of exponentials.

Take $F=\sin\phi(\partial_1 g)$ with $g$ a nonnegative radial bump of integral one inside the square. Average its translates against a second small radial probability bump $b$ if a deterministic translation modulus is desired, keeping supports inside. The word is spatially odd. Its one-field contribution to the buffered squared measure is
$$
 e^{-\operatorname{Var}(\phi(\partial_1g))}
 \frac{p^2}{4\pi\omega} e^{-4R\omega}
 |B_g(\omega,p) B_b(\omega,p)|^2\,dp,\qquad
 B_f(y,p)=\int f(t,x)e^{-ty+ipx}\,dt\,dx .
$$
Indeed the sine pairing is the exponential variance factor times the hyperbolic sine of the cross covariance. The first term gives this measure by integration by parts, and all higher odd powers give positive measures by tensor products, also after smearing. At $m=0$ both transforms tend to one at the origin, so this term alone costs a positive constant times $r^2$ below $r$. Thus exponent two is sharp for these hypotheses and the inverse second moment can diverge. The squared norm ratio over any fixed increment tends to one by concentration of the waited measure at its lower edge zero. Multiplying the word by any tiny positive constant leaves this ratio unchanged. Conversely $m>0$ gives a gapped control with a nonzero odd reading since both transforms are positive at $(m,0)$. Nonnegativity matters here. A signed test $g=m^{-2}(-\Delta+m^2)\eta$ made from a normalized radial bump $\eta$ has integral one and vanishes under the transform on the entire mass shell. A shared independent static sign is square-invariant and is invisible to (1).

The next obligation is a relative estimate on survivors, including square averages. Neither the packet lower of BA53 nor (1) excludes tiny low-energy overlaps. No conclusion on the physical running or uniqueness of the full vacuum follows.

**Comparisons.** [OB52 §4](oblique52.md) uses the sign at separated normal translates. [CU52 §§1–3](continuum52.md) pays a cut operator cost for arbitrary directions. Here the tangent keeps the normal width fixed and the cone controls both reflected multipliers. A targeted main search for “reflection odd inverse moment” returned no code hits. A query on open PRs for “Wilson reflection odd” returned only [10129](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10129) and [10172](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10172), with no input used. The literature search on reflection-odd infrared bounds found the sign discussion in [Vicari and Panagopoulos](https://arxiv.org/pdf/0803.1593#page=53). The derivation here uses the reflection forms directly. [Finite tests](odd53.py) check the pitches, square decomposition and adverse rates, without verifying the Wilson limits.

## 4. Eight square averages suffice on a fixed band

Use the continuous setting of §1. We give an exact reduction to the remaining square averages, with quantitative losses. For any fixed $b>0$ choose $h,x>0$ so small that $xb\le\pi/2$ and the eight words $U_0(-jh)U_1(y)F$ for $j=0,1,2,3$, $y=0,x$ lie strictly in the original square. Dyadic choices suffice. Put
$$
 \Phi_{j,y}=\psi_{(U_0(-jh)U_1(y)F)_{\rm av}},\qquad
 T_I=e^{-wH}\mathbf1_I(H),\qquad
 M_I=\max_{j,y}\|T_I\Phi_{j,y}\|,\qquad N=\|F\|_{\rm raw}
$$
for any wait $w\ge0$. Then
$$
 \boxed{\quad \|T_{(0,b]}\psi_F\|\le C_{h/R,x/R} N^{4/5} M_{(0,b]}^{1/5}.\quad}       \tag{5}
$$
The offsets stay fixed as momentum tends to zero and as the wait grows. The constants can deteriorate for smaller offsets. No lower bound on the norm of any tested word is used.

**Interpolation on a compact band.** Take $I\subset[a,b]$, $0<a\le b$. All formulas below are on this energy band. Define
$$
 q(z)=(z-e^{-hH})(z^2-2\cos(hP_1)z+1)=\sum_{j=0}^3 q_j z^j .
$$
Then
$$
 8\sum_j q_j T_I\Phi_{j,y}
 =q(e^{hH})\left(e^{iyP_1}T_I\psi_F+e^{-iyP_1}T_I\psi_{J_1F}\right).     \tag{6}
$$
Indeed in the eight terms of the group average the initial displacement $-jh e_0$ becomes $-jh\,g e_0$. Hence the four possible multipliers raised to the power $j$ are $e^{\pm hH},e^{\pm ihP_1}$. Negative time displacements here only invert forward translations between buffered words **on a bounded energy band**. The extra displacement $y\,g e_1$ is independent of $j$. The polynomial kills all terms except those with $g e_0=e_0$, precisely the identity and $J_1$.

Write $F_\pm=(F\pm J_1F)/2$. We have $\sum_j\|q_j\|\le8$ and
$$
 q(e^{hH})\ge(e^{ha}-e^{-ha})(e^{ha}-1)^2\ge 2(ha)^3.
$$
Use (6) at zero for the even part. Subtract $\cos(xP_1)$ times the identity at zero from the identity at $x$ for the odd part. For every $\delta>0$,
$$
 \|T_I\psi_{F_+}\|\le\frac{16 M_I}{(ha)^3},\qquad
 \|\mathbf1_{|P_1|\ge\delta}T_I\psi_{F_-}\|
       \le\frac{16\pi M_I}{(ha)^3 x\delta}.                          \tag{7}
$$
Here $|\sin(xp)|\ge2x|p|/\pi$ by the cone and choice of $x$. A pointwise inverse at $p=0$ would be invalid.

**Small momentum.** For a spatially odd word $G$ in the square, at every $s,\delta>0$,
$$
 \|\mathbf1_{\{H\le s,\ |P_1|<\delta\}}\psi_G\|^2
 \le C R\delta\min(1,Rs)\|G\|_{\rm raw}^2.                           \tag{8}
$$
Use the spatial normal of §2 with averaging length $1/\delta$ and time tangent with length $1/s$. On this joint set the two multipliers have real parts bounded below by $e^{-1}\cos(1)$. Estimate (2) costs $C R\delta$ times the raw squared norm of the time average. This norm costs at most $C\min(1,Rs)\|G\|_{\rm raw}^2$ by the lag calculation in (4) and the first inverse moments from (1) for both $G$ and $J_0G$. This proves (8) including $p=0$.

For $I\subset[a,2a]\cap(0,b]$ combine (7) and (8) on $F_-$ and optimize $\delta$. The two squared costs are bounded by constants times $M_I^2/((ha)^6 x^2\delta^2)$ and $e^{-2wa} R^2 a\delta N^2$. Thus
$$
 \|T_I\psi_F\|\le C\left(\frac{M_I}{(ha)^3}
     +\left[\frac{e^{-2wa}R^2 N^2 M_I}{h^3 x a^2}\right]^{1/3}\right).     \tag{9}
$$
If $M_I=0$ take $\delta\downarrow0$. For the whole positive interval let $M=M_{(0,b]}\le N$. Up to energy $a_0$ the cost in norm is at most $M+C R a_0 N$ by (1) and $\Phi_{0,0}$, since $\|D\|_{\rm raw}\le N$. Above $a_0$ sum (9) on successive disjoint dyadic bands starting at $a_0$, truncated at $b$, replacing $M_I$ by $M$. The two sums are geometric and bounded by the same right side at $a_0$ up to constants. Taking $a_0=R^{-1}(M/N)^{1/5}$ proves (5) since $(M/N)^{2/5}\le(M/N)^{1/5}$. If $a_0>b$ only the low bound is needed. Use $a_0\downarrow0$ for $M=0$, with $N=0$ trivial.

Consequently a common forbidden positive band $(0,b]$ for **all** square averages implies the same exclusion on the entire generated time space, using all squares and density. A local future word can first be translated forward into the padded position, with injective time translation on the band. Equivalently a common strict norm factor $\rho<1$ on their positive parts for every wait at a fixed increment $\tau>0$ would exclude every $(0,b]$ with $b<-\log(\rho)/\tau$. Indeed iteration forces the spectral mass there to vanish. This use of exact absence avoids taking a fifth root of a relative inequality. A finite list of observations at one wait cannot supply the premise. The zero-energy sector is separate.

**Surviving square averages.** Under [BA53 §2](bands53.md)'s packet assumptions, at a scale $u$ where the packet $F$ satisfies $\|[F]_0\|^2\ge c$, let $Q$ project onto its band (3), written $d/u\le|P_1|\le H\le B/u$. Here $d=2(c/2)^{1/4}$ and $B=\log(2/c)/4$. Choose $R=C_0 u$ large enough for the packet and offsets by the fixed scaled supports in [MC35 (9)](matching35.md). Take $h=\kappa u$, $x=\kappa' u$ with fixed small positive dyadic constants and $\kappa'B\le\pi/2$. Apply (6)–(7) with the additional commuting projection $Q$ throughout, $a=\delta=d/u$. Then
$$
 \max_{j,y}\|Q\Phi_{j,y}\|\ \ge\
 \frac{(\kappa d)^3}{16+16\pi/(\kappa'd)}\, e^{-2C_0B}\sqrt{c/2}.
$$
Indeed $\psi_F=e^{-2RH}[F]_0$ and the initial squared band mass is at least $c/2$. The same choice of offsets works at every successful scale for this $c$. The maximizing word can depend on the phase and scale. These band projections contract after every wait by the cone, leaving their small-momentum complements open.
