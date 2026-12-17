# MA51. Spacelike commutation on the Wilson completion and a volume test

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, match51. Same-family exploratory argument. Uses the [round 50 handoff](sources50.md). No empirical premise or independent verification.

## 1. The operator statement

Use isotropic pure four-dimensional Wilson SU(2), half trace and probability Haar. At each even spatial side $n$ take stationary infinite time first, $R_n$ the physical transfer divided by its true Perron value, $Z_j(n)=\operatorname{Tr}R_n^j$. Keep the original positive coupling throughout, including on other boxes. Put $a=1/m$, $m$ dyadic, $m,L=n/m\to\infty$. Assume the still open [MAT50 (1)](mat50.md)
$$
                    1+\log Z_{n/2}(n)=o(L).                         \tag{1}
$$
Use its full ultralimit construction on any such sequence. Denote its Hilbert space, constant, energy and spatial translations by $\mathcal H,\Omega,H,U_x=e^{i x\cdot P}$. We use MAT50 §§1–5 and [CC46 §§1,5](compactcritic46.md), namely the following inputs.

* All uniformly bounded gauge-invariant future marks of fixed physical support with strictly positive time buffer have their stationary prediction vectors on the same completion. Their span is dense. Spatial translations and forward time shifts converge there in Gram entries also for rounded displacements. The generators strongly commute and $H\ge |P|_2$.
* A correlation of two bounded groups strictly separated along **any** signed axis is the corresponding reflected pairing with a free semigroup in the gap, in that orientation. The axis swap in MAT50 §2 is uniform over bounded local marks, including unaveraged ones. Thus apply it to the whole product at the requested real displacement and invoke its buffered-prediction result in the swapped coordinates. One may put part of the positive gap into each buffer. This requires no raw continuity at contact.

Call a mark thin if it has uniformly bounded modulus, is gauge invariant, has spatial support in a fixed axis-parallel rectangular box up to $o(1)$ and has all times within $o(1)$ of zero in physical units. It may depend arbitrarily on cutoff. Each thin $F$ gives a bounded operator $A_F$ on $\mathcal H$ with norm at most its bound. For two such marks $F,G$ in boxes $B_F,B_G$,
$$
 [A_F,e^{-itH}A_G e^{itH}]=0 \quad
      (|t|<\operatorname{dist}_2(B_F,B_G)),\qquad
 A_{FG}=A_F A_G \quad (\operatorname{dist}_2>0).                   \tag{2}
$$
This holds on the whole bounded buffered completion. The distance is between the boxes, not their centers. In particular the real-time translates generate commuting algebras whenever the corresponding sets of boxes are mutually spacelike. Neither the existence of nonconstant thin operators nor their cyclicity is assumed or deduced from (1).

**Compression.** In the Hilbert ultraproduct of stationary slice spaces embed $\mathcal H$ by its buffered vectors. A marked insertion $K_F$ across an interval containing its support is the stationary conditional kernel, with endpoints included. Equivalently divide by the Perron value to the interval length and conjugate by the Perron vector. Its modulus is dominated by $\|F\|_\infty R_n^{\text{length}}$ as a kernel. Compress the uniformly bounded ultraproduct to $\mathcal H$ to get $A_F$, using intervals of vanishing physical width for thin marks. Enlarging such an interval within $o(1)$ does not affect the compression since the added powers tend strongly to the identity on each buffered vector. The adjoint corresponds to time reflection and conjugation.

In a matrix element between bounded buffered vectors, separated insertions compose with the actual limiting semigroups between them. Indeed any positive macroscopic power after an insertion applied to a buffered prediction gives another bounded buffered prediction, by the path Markov property. The ultraproduct power is self-adjoint and preserves $\mathcal H$, so it kills the contribution of the orthogonal part of the preceding result to pairings on $\mathcal H$. Spatial shifts preserve $\mathcal H$ as well. Small roundings can be absorbed in the positive gaps by spectral calculus. This justifies multiplication at strictly separated Euclidean times. It does **not** justify multiplication of compressed marks at equal time.

## 2. Two orders of four insertions

Let the boxes be separated in one or more spatial coordinates. Orient each separated coordinate so that $G$ lies to the right, writing $r_i=\inf B_{G,i}-\sup B_{F,i}>0$ for these gaps only. Put $R_0=|r|_2$. Use exterior words giving bra $u$ and ket $v$ with time buffers at least $M$. Place the reflected bra word to the left of $F$ and the ket word to the right of $G$ in **every separated coordinate**, so the gaps between the two groups are still $r_i$. These test families are individually total for any fixed large $M$. Indeed any bounded buffered word can be spatially translated into the required orthant with an open set of translates. Pairings of its translates are real analytic by the buffer and $H\ge |P|_2$. Orthogonality there gives orthogonality to every translate. Adding the common delay $M$ preserves totality by injectivity of $e^{-MH}$.

Move $G$ **and the ket word together** by Euclidean time $z$ and spatial displacement $x$, varying only the separated coordinates. The original group contains the reflected bra and $F$. At real displacements, with $z>0$ or $-M<z<0$, respectively, the resulting expectation has the two formulas
$$
 \begin{split}
 C_+(z,x)&=\langle u,A_F e^{-zH}U_x A_G v\rangle,\\
 C_-(z,x)&=\langle u,e^{-zH}U_x A_G e^{zH}U_{-x} A_F e^{-zH}U_x v\rangle .
 \end{split}                                                       \tag{3}
$$
The exterior powers on the second line are paired against buffered vectors. The middle interval has length $-z$. Thus these are holomorphic, respectively, for $\Re z>|\Im x|_2$ and $-M+|\Im x|_2<\Re z<-|\Im x|_2$. They extend continuously to $z=it$ at real $x$ from their respective sides. The exterior powers would be wrong if just $G$ were moved.

On the other hand the very same real expectation, **also at $z=0$**, extends by spatial transfer in direction $i$ to
$$
 y_i=r_i+x_i,\qquad
 \Re y_i>\sqrt{(\Im z)^2+\sum_{k\ne i}(\Im y_k)^2}.                \tag{4}
$$
Indeed the full gap is available up to any arbitrarily small loss for strict buffers, and tangential shifts are bounded by the cone in that orientation. Use fixed reference cuts at the facing endpoints with small margins, allowing the real normal shift to vary in the remaining power. Real agreement glues the holomorphic formulas on overlaps by uniqueness, since the domains and intersections in question are convex and have real interior where nonempty. If some $r_i>0$, continuity along real $z$ through zero in (4) at $x=0$ proves the product identity of (2) using (3) and totality. One uses the *single* insertion for $FG$ there. At imaginary time it proves commutation for $|t|<\max_i r_i$.

## 3. From the largest component to the full distance

Here is the extension for $|t|<R_0$ with the offsets of (4) kept fixed. Choose $|t|<J<R_0$. We will construct an analytic function of $z$ in $|\Im z|<J$ agreeing with **both** expressions (3) at $x=0$ in their respective domains. Only finite contours are needed. The exterior buffer $M$ can be chosen after them since (4) is independent of it.

For a pair of positive components $y=(q\cos\theta,q\sin\theta)$ with $0<\theta<\pi/2$, write $J_0^2=J^2+\sum (\Im y_k)^2$ for the transverse price outside this pair. If $a_0=\Re q>J_0$, use the [MAT50 §5](mat50.md) rectangle $0\le\Re\xi\le\pi/2$, $|\Im\xi|\le B$, and put
$$
 Q=a_0+(q-a_0)e^{\epsilon(\xi-\theta)^2}-\delta(\xi-\theta)^2,\qquad
 (Y_1,Y_2)=(Q\cos\xi,Q\sin\xi).
$$
Use sufficiently small $\epsilon,\delta>0$, then large $B$. On the two sides at angles zero and $\pi/2$ the winning real coordinate is positive and its square less the square of the other imaginary part is $(\Re Q)^2>J_0^2$. Indeed at $\xi=v+iu$,
$\Re Q\ge a_0-C|\Im q|\sqrt\epsilon-\delta\pi^2/4+\delta u^2$ by the sine bound on the imaginary part of the exponential. On $|u|=B$ use the larger of $\cos v,\sin v$. In the cosine case the difference of squares is $(\Re Q)^2\cos^2v-(\Im Q)^2\sin^2v$ and the winning real coordinate is positive, since $\Re Q=\delta B^2+O(1)$ and $\Im Q=O(1+B)$. The sine case interchanges them. Integrate the values from (4) around the boundary against $d\xi/(2\pi i(\xi-\theta))$.

For three components group the last two in their fixed real direction. First use that direction and the first axis as the pair starting at $q=R_0$. If the group wins, apply the inner pair construction to its complex amplitude, charging the imaginary first component in $J_0$. If the first axis wins, its price for the group is exactly the absolute imaginary amplitude. Strict margins and compactness permit fixed inner choices on finitely many arcs, also fixing $a_0$ in each formula at the chosen parameter. All evaluations are holomorphic in $z$ on the strip. For two components just use the one rectangle.

Take $C$ greater than the largest $|\Im x|_2$ on all the closed rectangles including their interiors, and $M>4C+4$. For $\Re z=C+1$ and $\Re z=-C-1$ the integrands agree respectively with (3) wherever evaluated by (4). The chronological expressions are holomorphic throughout the filled rectangles. Hence inner then outer Cauchy integration gives the corresponding value at $x=0$. One-variable uniqueness in $z$ gives the asserted agreement up to the imaginary axis. Taking both limits at $it$ in (3) proves (2), since $e^{-itH}v$ also ranges over a total set. This proof assumes neither boost invariance nor a continuous action of the Euclidean rotations.

## 4. A two-array lower bound with no locality hypothesis beyond (1)

Take a real thin mark $|F|\le1$. If its vector $A_F\Omega$ has positive spectral weight in $(0,E)$, choose a smooth $0\le\chi\le1$ compactly supported there with
$$
 b=\langle A_F\Omega,\chi(H) A_F\Omega\rangle>0,\qquad
 \chi(h)=\int k(t)e^{-ith}\,dt .
$$
For fixed sufficiently large $S$ take even integers $s,j$ with $s/m\to S$ and $j/m\to T$, $0<T\le S/16$, keeping $\beta_m$ unchanged on the auxiliary cube of side $s$. Write $\lim_\omega$ for the same ultralimit in $m$, allowing infinity. Then
$$
                 \lim_\omega\log Z_j(s)\ \ge\ c_b S^3 e^{-ET}.       \tag{5}
$$
Here $c_b>0$ can depend on $F,\chi,b$ but is independent of $S,T$. The claim also holds with an ordinary lower limit when the same filter and a common positive signal bound work on every further subsequence. No interchange of $S\to\infty$ with the cutoff limit is used.

**Proof.** Put $N\gtrsim_D S^3$ translates on a finite Cartesian grid of spacing $D$ in a cube of side $S/4$. At the original cutoff on side $n$, observe private signs of conditional means $F_i$ at each translate and an independently randomized reflected copy across a time gap $u=j/2$ steps. Put any vanishing slab widths outside the free gap. Call the signs $X_i,Y_i$, with $X$ on the future side. Take the joint probability limit at fixed array and $T$. For arbitrary real functions $p,q$ on the array let $A_p,A_q$ be the compressions after averaging their coins. In particular $A_{X_i}=A_{F_i}$. Reflection and positive separation give
$$
                 \mathbb E[q(Y)p(X)]
       =\langle A_q\Omega,e^{-TH/2} A_p\Omega\rangle .              \tag{6}
$$
The probability limit includes both marginals. Any prefix function of supremum norm at most one gives a contraction, by averaging at the cutoff *before* compression. It also belongs to the algebra of the corresponding $A_{F_i}$ by expanding in square-free sign monomials. Indeed each product matches by (2), first splitting the grid into coordinate slabs, then rows, then singletons. Subsets inherit the same construction. No assertion that $A_{F^2}=A_F^2$ at the same site is needed.

Set $p_i(X)=\mathbb E[X_i\mid X_{<i}]$ in this finite limit, with a bounded choice on null outcomes. Write $B_i(t)=e^{-itH}A_{F_i}e^{itH}$. Since $H\ge0$, the term with $B_i(t)$ on the left of $A_{p_i}^*$ integrates to zero against $k(t)$, by $\chi(-H)=0$. Thus for a common spatial box diameter $d$,
$$
 |\langle A_{p_i}\Omega,\chi(H)A_{F_i}\Omega\rangle|
 =\left|\int k(t)\langle\Omega,[A_{p_i}^*,B_i(t)]\Omega\rangle dt\right|
 \le 2\int_{|t|\ge D-d}|k(t)|dt\le b/2
$$
by (2), for fixed $D$ sufficiently large. This bound has no factor counting prefix outcomes. The raw monomial expansion alone would not give it. For $h_i(X)=X_i-p_i(X)$, (6) and Cauchy in the $\chi(H)$ form imply
$$
             \mathbb E[h_i(Y)h_i(X)]\ge e^{-TE/2} b/4 .
$$
Conditional binary relative entropy gives $2I(X_i;Y\mid X_{<i})\ge\mathbb E|\mathbb E[h_i(X)\mid Y,X_{<i}]|^2$ (the second derivative in the sign mean is at least one). Since $\mathbb E h_i(Y)^2\le1$, Cauchy and the chain rule yield $I(X;Y)\ge N b^2 e^{-TE}/32$. This is the [LI35 §§1–2](locality35.md) mechanism with its locality and joint-product inputs now derived for these marks.

At finite cutoff both records fit strictly inside the same $s/2$ four-box, and the independent coins are private. Thus [MX46 (2)](mixcritic46.md) gives $I(X;Y)\le35\log Z_j(s)$ on the *original* stationary law. Its transfer comparison pays for the two directions of the rectangular change and the normalized short gap. Mutual information is continuous on the fixed finite alphabets. This proves (5). The argument uses exact laws, with no bound on the computational cost of the prefix probabilities.

Consequently, if for unbounded $S$ at $T\sim C_*\log S$ the upper in this order is $\lim_\omega\log Z_j(s)\le S^{\delta+o(1)}$, $0\le\delta<3$, $C_*>0$, then the interval $(0,(3-\delta)/C_*)$ has zero projection on the closed span of thin vectors and their time translates. The same test on flat-neutral heat costs at most $\log 8$ extra by [J9](joint9.md). Complex thin marks reduce to real and imaginary parts. A polynomial bound on $Z_j$ gives $\delta=0$. Compared to [RR46](rows46.md), the exponent range in this test reaches three from below at the cost of restricting the class of vectors and taking the auxiliary-volume limit last. It does not establish a uniform cutoff rate or exclude any part of $\ker H$.

## 5. The missing estimate at the original calibration

For a bounded strictly buffered local reading $W$ and cutoff slice $X_0$ put
$$
 g=\mathbb E[W\mid X_0],\qquad
 f_A=\mathbb E[W\mid X_0\text{ restricted to }[-Am,Am]^3].
$$
Here $A$ is fixed before the cutoff limit. Haar gauge invariance allows a gauge-invariant version on that box by averaging. At the [MC35 §4](matching35.md) crossing, with its packet, bridge, shift and positivity inputs unchanged, take $W$ here to be MC35's **time-differenced** $D$ of (9). Its vector $w$ has squared norm $q>0$ and is orthogonal to the whole kernel. The identity
$$
 \langle A_{f_A}\Omega,w\rangle=\lim_\omega \|f_A\|_2^2
     =q-\lim_\omega\|g-f_A\|_2^2                                \tag{7}
$$
uses the true stationary slice, so one strict upper below $q$ on the last residual would force positive energy in the thin family. With $\chi$ replaced by the spectral projection on $(0,E)$, if $\gamma=\lim_\omega\|f_A\|^2>0$ and $\|(1-1_{(0,E)}(H))w\|<\sqrt\gamma/2$ then that band has mass at least $\gamma^2/(4q)$ for $A_{f_A}\Omega$, by Cauchy and $\|A_{f_A}\Omega\|\le\sqrt\gamma$.

For totality a sufficient stronger test is
$$
        \lim_{A\to\infty}\lim_\omega\|g-f_A\|_2^2=0                 \tag{8}
$$
for every bounded strictly buffered local $W$. Indeed orthogonal compression decreases each approximation error to $A_{f_A}\Omega$. Under (8) and the upper after (6), every $v\perp\ker H$, $s'\ge0$, $\tau>0$ satisfies
$$
 \|e^{-(s'+\tau)H}v\|\le e^{-\tau(3-\delta)/C_*}\|e^{-s'H}v\|.
$$
One cannot take $A$ large enough to cover the finite slice before passing to the limit. For real $|W|\le1$, the residual is exactly the change in optimal squared prediction error of a private sign of mean $W$ on adding the exterior to the inside data. It is bounded by twice the corresponding conditional mutual information. Unconditional information about the exterior does not suffice. A fair inside letter $I$ and an independent fair outside letter $O$ give $W=IO$ with no marginal signal at either letter and unit full prediction. In a model where the second letter escapes every fixed radius the order of limits in (8) matters. Also, compression of two multipliers need not preserve a product at contact. A mean-zero independent microscopic sign compresses to zero while its raw square gives the identity. Neither (7)'s strict gain nor (8) follows here from (1). The finite-width MC35 word itself cannot be called thin.

**A weaker way to exclude missed positive energies.** Write $E_*=(3-\delta)/C_*$. Under (1) and the upper after (6), every bounded buffered local sequence $W$ and every real continuous $\chi$ compactly supported in $(0,E_*)$ satisfy, for each fixed $A$,
$$
   Y_m=\chi(-m\log R_n)g,\qquad
   \lim_\omega \|\mathbb E[Y_m\mid X_0\text{ restricted to }[-Am,Am]^3]\|_2=0. \tag{9}
$$
Use zero on any null spectrum of $R_n$. Indeed the ultraproduct class of $Y_m$ is $\chi(H)w$, $w$ the vector of $W$. Approximate $\chi(-\log x)$ uniformly on $[0,1]$, setting the value at zero to zero, by polynomials and use powers of $R_n^m$. The phase of the displayed conditional expectation, taken as zero where it vanishes, is an admissible thin multiplier. Its pairing with $Y_m$ gives the first absolute moment, tending to zero by the thin spectral exclusion. To pass to second norm, for each $\epsilon>0$ the same polynomial approximation gives a sequence bounded pointwise by a constant $C_\epsilon$ within $\epsilon$ in second norm, since $R_n$ is Markov. Conditional expectation preserves these estimates. For the conditional mean $z_m$, pairing it with its bounded approximation yields
$\|z_m\|_2^2\le C_\epsilon\|z_m\|_1+\epsilon\|z_m\|_2$.
Take the ultralimit then $\epsilon\downarrow0$.

Thus for the edge on the full completion it would suffice to show that in each nonempty open band strictly inside $(0,E_*)$ with nonzero spectral projection, **some** choice of $W$ and $\chi$ with $\operatorname{supp}\chi$ in the band has positive limiting conditional second norm for one finite $A$. This needs no full recovery in (8). Without this step a surviving band can escape the local slice tests. No implication is made about a cutoff signal divided by a vanishing norm.

**Controls.** In the massless oscillator gas with zero mode removed, $\gtrsim(S/\log S)^3$ modes on the auxiliary cube cost order one apiece in log heat at logarithmic period, exceeding every tested power. For massive dispersion $\sqrt{\mu^2+|p|^2}$ and $C_*\mu>3$ the same heat stays bounded, since for any $0<b<\mu$ the dispersion dominates $b+c_b|p|$, $c_b>0$, and one can take $C_* b>3$. A static sign survives (2) and is invisible to the positive-frequency test. An independent slow sign of energy $e^{-L^2}$ and fixed stationary masses contributes at most $\log 2$ in log heat and can leave a second invariant. With one mass tending to zero even its normalized low level can have vanishing overlap with every uniformly bounded reading. These are logical controls outside the claimed Wilson derivation. Simplicity in the original limit, (1), the auxiliary upper, (8), continuous rotation covariance and a full continuum identification remain open.

## Sources

Read the [round prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round51.md), MAT50, [CC50](cone50.md), MC35 and the linked finite arguments. Main code and open PR searches combining “Wilson” with “locality commutator spacelike” and “Reeh Schlieder” returned no matches. Targeted searches also covered reflection positivity, invariant Gibbs laws and algebraic reconstruction. Dirk Schlingemann, [From euclidean field theory to quantum field theory](https://arxiv.org/pdf/hep-th/9802035), pp. 14–16, 18–21, 29–31, Lemmas 3.2, 3.8–3.9, Theorem 3.7 and Appendix B, uses time-zero algebras, dense domains and two orders of analytically continued products. His discussion credits E. Seiler for the locality idea. The Euclidean group and analytic boost domains used there are unavailable here. Equations (3)–(4) instead compare a single four-word law across its signed coordinate cuts. No external reconstruction or phase uniqueness result is imported.

[Finite controls](match51.py) · [output](MATCH51.txt). They test ordering, contours, entropy and missed-state mechanisms only. No Wilson sampling, formal verification or claim of novelty.
