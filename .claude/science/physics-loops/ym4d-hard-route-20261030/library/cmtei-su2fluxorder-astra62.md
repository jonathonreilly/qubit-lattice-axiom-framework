# Row 2264. Slice order and a slab bound for SU(2) electric flux

## GUIDE criteria recorded before reading computations

Use the two-dimensional Wilson torus with one marked time slice as a cheap falsifier of the proposed ordering mechanism. Integrate over the angle of its spatial holonomy. For square periods 2, 4 and 8, couplings 0.1, 0.816, 2, 6 and 20, and adjoint-line pin strengths 0, 0.5, 2 and 8, measure the twisted minus untwisted expectation of the adjoint character. At zero pin also compare the torus twist ratio with the flat-to-flat slab twist ratio at full height and half height. A positive expectation difference or a smaller torus ratio by more than 1e-9 triggers a higher-precision recheck. A violation in this reduced geometry challenges the mechanism and needs a separate test on the four-dimensional target. An unresolved sign at this tolerance is inconclusive. Agreement on this grid is GUIDE only. Check the small-coupling powers separately before using a volume-dependent comparison.

**CHECKED by the author (GUIDE only).** The script uses representation dimensions $k=1,\ldots,64$, coefficients $u_k=I_k(\beta)/I_1(\beta)$, and 512 Haar-angle midpoints. The torus weights are $u_k^{P^2}$, the centre signs are $(-1)^{k-1}$, and flat pins give weights $k^2u_k^{P^2/m}$. At a marked angle the diagonal weights, including Haar, are proportional to $u_k^{P^2}\sin^2(k\theta)$. These formulas follow by convolving the one-plaquette class weight in two dimensions and using $\chi_{(k-1)/2}(\theta)=\sin(k\theta)/\sin\theta$. The pin multiplies the weights by $\exp(K(4\cos^2\theta-1))$.

| Comparison | Proposed sign beyond tolerance | Unresolved | Violations beyond tolerance |
|---|---:|---:|---:|
| Adjoint-line ordering | 40 | 20 | 0 |
| Torus ratio minus full-height flat ratio | 10 | 5 | 0 |
| Torus ratio minus half-height flat ratio | 11 | 4 | 0 |

At $K=0$ the script also checks the angle quadrature by character fusion. With $E_2,O_2$ the even and odd sector weights and the trivial weight normalized to 1, the difference is $-2O_2/(E_2^2-O_2^2)$. Indeed $\int\chi_1\chi_j^2\,dg$ is 1 for $j\ge1/2$ and 0 for $j=0$, by the decomposition of $j\otimes j$. No entry triggered the preregistered higher-precision recheck. The two-dimensional slice has no line transverse to the twist plane. The full grid and the script are in `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtei-su2fluxorder/guide.out` and `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtei-su2fluxorder/guide.py`.

## Four-dimensional witness

**PROVED.** On the isotropic $4^4$ Wilson torus take $K=0$, an electric twist $e_1$ in the $01$ plane, and the observable $O_q=\chi_1(h_2)$ on the straight spatial line in direction 2 through the origin at time zero. Put $L=100P^4$. An explicit finite coupling is
$$
             \beta=L^{32L},\qquad P=4 .
$$
At this coupling $\langle O_q\rangle^{e_1}_0>\langle O_q\rangle^0_0$. The bounds below give the same reversal for every even $P\ge2$ and every $\beta\ge L^{32L}$. The threshold is deliberately coarse. The finite-coupling separation follows from two different powers of the coupling in (3) and (4).

### 1. Transverse holonomy in the twisted ensemble

Identify $\mathrm{SU}(2)$ with the unit quaternions in $\mathbb R^4$. Write $|\,\cdot\,|$ for Euclidean norm, $v(q)=\operatorname{Im}q$, and $h_\mu$ for the four positive straight cycles based at the origin. Then
$$
  3-\chi_1(q)=4|v(q)|^2,\qquad
  S_\sigma(U)=\sum_p(1-\sigma_p\operatorname{Re}U_p)
             =\tfrac12\sum_p |U_p-\sigma_p|^2.
$$
Here $\sigma_p=-1$ on the twist sheet and $+1$ elsewhere, or $+1$ everywhere for the ordinary torus. Gluing the last time slice to the first by $c_1$ inserts exactly this sheet sign on the wrapping $01$ plaquettes. The centre flip acts trivially on the transverse observable. Use the normalized partition integral $I_\sigma=\int e^{-\beta S_\sigma}\,dU$. The common bulk factor cancels in all torus ratios. There are $V=P^4$ vertices, $E=4V$ positive links and $M=6V$ plaquettes indexed by their basepoint and direction pair. This convention counts the distinct periodic bonds also at $P=2$.

Swapping two successive perpendicular steps in a path changes its holonomy by at most $|U_p-\sigma_p|$ after inserting the central sign $\sigma_p$ for this swap. This follows by multiplying the two path products by unit quaternions on the left and right. Interchanging two full coordinate cycles takes $P^2$ swaps, using every plaquette of their coordinate two-torus once. The product of its signs is negative for $01$ and positive for $02$ and $12$. Thus, with $\delta=P^2\sqrt{2S_\sigma}$, $a=h_0$, $b=h_1$ and $c=h_2$,
$$
   |ab+ba|\le\delta,\qquad |ac-ca|\le\delta,\qquad |bc-cb|\le\delta .
$$

**The non-Abelian step.** For unit quaternions, $ab-ba=2v(a)\times v(b)$ and $|ab-ba|^2+|ab+ba|^2=4$. For $\delta\le1$, $|v(a)\times v(b)|\ge\sqrt{3}/2$. For vectors $u,v,w$,
$$
   |u\times v|\,|w|\le |u|\,|v\times w|+|v|\,|u\times w| .
$$
For $w\ne0$ split $v$ parallel and perpendicular to $w$ and apply the triangle inequality. Applying this to $v(a),v(b),v(c)$ gives $|v(c)|\le 2\delta/\sqrt{3}$. When $\delta>1$, $|v(c)|\le1$. Consequently, for every configuration,
$$
                  3-\chi_1(h_2)\le 32 P^4 S_\sigma .                 \tag{1}
$$
At zero twisted action the first two holonomies anticommute and their common centralizer is $\{1,-1\}$. This is specific to the noncommuting $\mathrm{SU}(2)$ holonomies.

For later estimates let $dg$ be normalized Haar measure. For $0<r\le1$ and $\lambda>0$,
$$
 \int_{|g-1|\le r}dg\ge L^{-1}r^3,\qquad
 \int_{|v(g)|\le r}dg\le Lr^3,\qquad
 \int e^{-\lambda|g-1|^2}\,dg\le L\lambda^{-3/2}.                  \tag{2}
$$
Indeed the Haar angle density is $(2/\pi)\sin^2\theta$ on $[0,\pi]$, $|g-1|=2\sin(\theta/2)$ and $|v(g)|=\sin\theta$. For the first bound integrate on $[0,r]$ using $\sin\theta\ge2\theta/\pi$. For the second integrate at the two endpoints to $\arcsin r\le\pi r/2$, using $\sin\theta\le\theta$ at the first endpoint. For the third use $|g-1|\ge 2\theta/\pi$ and extend the Gaussian integral to infinity. The three respective constants obtained are $8/(3\pi^3)$, $\pi^2/6$ and $\pi^{5/2}/16$, which give (2).

Place the twist on the doubly wrapping $01$ plaquettes. Translating the sheet in time, or moving it by centre changes of direction-1 links, preserves the transverse observable. Set every link to 1 except the wrapping links of directions 0 and 1, which are respectively the quaternion units $\mathbf i$ and $\mathbf j$. Each signed plaquette is then 1. On the product of chord balls of radius $\beta^{-1/2}$ about these links, every signed plaquette is within $4\beta^{-1/2}$ of 1. For $\beta\ge1$, (2) gives
$$
      I_\sigma\ge e^{-8M}L^{-E}\beta^{-3E/2}.
$$
Nonnegativity of the relative entropy of $e^{-\beta S_\sigma}/I_\sigma$ with respect to product Haar gives $\beta\langle S_\sigma\rangle\le-\log I_\sigma$. Since $32P^4,E,M\le L$ and $8+\log L\le L$, (1) gives
$$
    \langle 3-\chi_1(h_2)\rangle^{e_1}_0
           \le L^3(1+\log\beta)/\beta .                              \tag{3}
$$

### 2. Untwisted holonomies fluctuate on a larger scale

For each vertex $x$ use the path from 0 that first takes its $x_0$ steps, then $x_1,x_2,x_3$ steps in order, all with representatives $0,\ldots,P-1$. These paths are a spanning tree. Fix its links to 1. More explicitly, conditional on its links, left and right multiplication by the tree transports changes the other link variables by Haar-preserving translations. The tree integrals now integrate to one. The four links closing the coordinate cycles have values $h_\mu$ and carry independent Haar factors in the reference measure. There are $N=E-(V-1)-4$ further links. This leaves the common conjugation symmetry at the root intact.

Define $W_e(h)$ to be 1 on nonwrapping links and $h_\mu$ on wrapping links of direction $\mu$. In tree gauge every one of the $N$ further links satisfies
$$
            |U_e-W_e(h)|\le B\max_p |U_p-1|,\qquad B=4P^2 .
$$
To see this, append $e$ to the tree path to its tail. Move this last step left across the later coordinate directions to put it in its ordered position. For a nonwrapping link the result is the tree path to the head. On a wrap, slide the resulting full block of $P$ steps left across the earlier coordinate directions to the origin. It gives $h_\mu$ followed by the tree path to the head. There are at most $3(P-1)+3P(P-1)\le B$ swaps. Each costs at most the displayed plaquette maximum, including across periodic seams. It follows on the whole configuration space that
$$
     S_0\ge (2NB^2)^{-1}\sum_{e\ {\rm further}}|U_e-W_e(h)|^2 ,
$$
where the subscript $0$ denotes untwisted action. At fixed $h$ the integration in the $N$ remaining variables is therefore at most $L^{7N}\beta^{-3N/2}$ by (2) and $2NB^2\le L^4$. Under the reference measure the four conditions $|v(h_\mu)|\le r$ contribute at most $L^4r^{12}$.

For a lower bound on $I_0$, let $|h_\mu-1|\le\beta^{-1/4}$ in each direction and $|U_e-W_e(h)|\le\beta^{-1/2}$ on the $N$ further links. The reference field $W$ has only trivial plaquettes or commutators of two $h_\mu$. The distance of such a commutator from 1 is at most $2|h_\mu-1||h_\nu-1|$, by expanding $h_\mu h_\nu-h_\nu h_\mu$ about 1. Moving four links by $\beta^{-1/2}$ adds at most $4\beta^{-1/2}$. Thus $\beta S_0\le18M$ on this event, and
$$
                I_0\ge e^{-18M}L^{-N-4}\beta^{-3N/2-3}.
$$
Dividing the preceding joint upper bound by this lower bound gives
$$
  \Pr_0\{\max_\mu |v(h_\mu)|\le r\}
      \le e^{18M}L^{8+8N}\beta^3r^{12}
      \le L^{32L}\beta^3r^{12}.
$$
This estimate uses all four holonomies, independent only under reference Haar. With $r=L^{-3L}\beta^{-1/4}$ its right side is less than $1/2$. Permutations of the four axes are symmetries of the untwisted isotropic Wilson law. Therefore
$$
 \langle3-\chi_1(h_2)\rangle^0_0
   =\left\langle\sum_{\mu=0}^3|v(h_\mu)|^2\right\rangle^0_0
   \ge \tfrac12L^{-6L}\beta^{-1/2}.                                 \tag{4}
$$
Since $1+\log\beta\le4\beta^{1/4}$ for $\beta\ge1$, the ratio of (3) to the lower bound (4) is at most $8L^{6L+3}\beta^{-1/4}$. At $\beta\ge L^{32L}$ this is at most $8L^{3-2L}<1$. Subtracting from 3 proves the strict reversal for the actual Wilson integrals at the stated finite coupling.

**PROVED, flux-sector interpretation.** At $K=0$ set $P_\pm=(1\pm C_1)/2$ and $Z_\pm=\operatorname{Tr}(P_\pm T^P)$. The strictly positive twisted Boltzmann integral gives $Z_+-Z_->0$. Positivity of $P_\pm T^P$ bounds the absolute observable numerators by $\|O_q\|_\infty Z_\pm$, so $Z_-=0$ would make the twisted and ordinary means equal. The strict reversal gives $Z_->0$. Writing $O_\pm$ for the normalized sector means, the twisted minus ordinary mean is $2Z_+Z_-(O_+-O_-)/(Z_+^2-Z_-^2)$. Thus $O_-<O_+$ for this transverse line. It also persists for sufficiently small positive $K$ by continuity of the two finite-volume expectations.

## What survives for the slab-to-torus comparison

Write $R_t=Z^{e_1}/Z^0$, $R_s=F_d(-1)/F_d(1)$ and $D_t=1-R_t$, $D_s=1-R_s$. Cutting the time trace at a slice gives $R_t=\int T^P(c_1w,w)\,dw/\int T^P(w,w)\,dw$, the expectation in (FU-B). At specified identity pins on the two walls, moving the twist sheet to the lower boundary changes that wall to $c_1$ and gives the slab ratio $R_s$. The common spatial wall plaquette factors cancel. The definitions and the cut with specified pins are in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-fluxbridge-opus.md`, lines 56–85. All repository sources in this note refer to revision `d6286d100`.

### 3. The unit-coefficient inequality holds at the counterexample

**PROVED.** For every even $P\ge2$, every integer $1\le d\le P$ and every $\beta\ge H_P=16L\log L$, one has $R_t>R_s$. In particular (FU-B) holds strictly at the coupling of the counterexample, for every admissible divisor.

At fixed transverse coordinates $(x_2,x_3)$, compare the path winding once on the lower wall and then going up, with the path going up and then winding once on the upper wall. Their holonomies differ in chord norm by 2 because their wall holonomies are $-1$ and $1$. Interchanging their steps costs at most $\sum_{p\ {\rm in\ strip}}|U_p-1|$. Cauchy–Schwarz on the $Pd$ plaquettes and summation over the $P^2$ disjoint strips show that the signed-wall slab has ordinary action at least $2P/d$. In particular it has no zero-action configuration. With both walls trivial, the free links in chord balls of radius $\beta^{-1/2}$ about 1 give action at most $8M_s/\beta$, where $M_s$ counts the slab plaquettes with a free link and $E_s$ counts free links. Volume counting gives $M_s\le6(d+1)P^3\le L$ and $E_s\le4(d+1)P^3\le L$. With the common bulk weight removed, these facts and (2) give
$$
 R_s\le e^{8M_s}L^{E_s}\beta^{3E_s/2}e^{-2P\beta/d},
 \qquad R_t\ge e^{-8M}L^{-E}\beta^{-3E/2}.                         \tag{5}
$$
The second inequality uses $I_0\le1$ and the explicit zero-action twisted torus field above. The logarithm of the ratio of the upper bound to the lower bound is at most $16L+2L\log L+3L\log\beta-2\beta$. At $\beta=H_P$ one has $\log H_P\le3\log L$, so the three positive terms sum to at most $27L\log L=(27/16)H_P$. After division by $\beta$, the sum of those terms decreases on $\beta\ge H_P$ since $\log\beta/\beta$ decreases there. The ratio of the two bounds in (5) is therefore at most $e^{-5\beta/16}$. This proves $R_s<R_t$. The lower bound on $R_t$ in (5) is itself at most 1, so $R_s\le e^{-5\beta/16}<1/2$ throughout this range and $D_s\to1$ at fixed $P,d$ as $\beta\to\infty$.

### 4. An all-coupling comparison with explicit period dependence

**PROVED.** Fix $m=2$ on every even torus and set $d=P/2$, $A=Pd$. For instance take $C(P)=2(4L)^{P^2}\exp(6L H_P)$. Then for every $\beta\ge0$,
$$
  D_t\le C(P)\,D_s^2,\qquad
 \max_z(1-Z^z/Z^0)\le3C(P)\,D_s^2.           \tag{6}
$$
Thus at fixed period a vanishing slab deficit forces a vanishing torus deficit. For variable periods (6) suffices when $C(P)D_s^2\to0$. In particular this constant gives no control from an area-exponentially small slab deficit alone as $P$ grows.

*Lower bound on the slab deficit.* Transfer in direction 1, around the periodic direction of the slab. A cross-section has free links in the $0,2,3$ directions, $s$ internal plaquettes with a free link, and multiplication weight $W=\exp(\beta\sum_{p\ {\rm internal}}\operatorname{Re}U_p)$, so $Ps\le M_s\le L$. The adjacent cross-sections are coupled by product link convolution $K_0$ with $\kappa(g)=e^{\beta\operatorname{Re}g}$, followed by the projection $\Pi$ averaging the intermediate gauge frames at the interior vertices. The bottom and top frames are fixed to 1. Indeed each cross plaquette pairs a next-section link, transformed by its two endpoint frames, with the inverse current-section link. Integration of the direction-1 links is exactly this Haar average. On the last transition the bottom frame is instead $-1$ for the centre-twisted slab. Writing $R$ for that bottom-frame action, the resulting operator and traces are
$$
  T_x=W^{1/2}K_0\Pi W^{1/2},\qquad
  F_d(1)=\operatorname{Tr}T_x^P,\qquad F_d(-1)=\operatorname{Tr}(R T_x^P).
$$
Both convolution and the plaquette weight commute with gauge frame changes of the section (the bottom frame is constant on its wall), and $R$ commutes with $T_x$. The kernel $\kappa$ is of positive type by expanding $\exp((\beta/2)\chi_{1/2})$ in characters of tensor powers with nonnegative coefficients. Thus $T_x\ge0$. Its continuous kernel is Hilbert–Schmidt, sufficient for the power trace at $P\ge2$. This is the change of transfer direction in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-shortstep-fable.md`, lines 70–82, also examined in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-checkwallcharge-astra62.md`, lines 48–71.

Take a nonzero $f$ given by the fundamental trace along a straight temporal path of $d$ free links from bottom to top in the section. Interior frames cancel, $Rf=-f$, and $K_0 f=b_0^{\ell-d}\lambda_f^d f$, where $\ell$ counts the free section links. Here $b_0=\int e^{\beta x}dg\ge1$ and $\lambda_f=\int x e^{\beta x}dg\ge\beta/4$, $x=\operatorname{Re}g$. Indeed the integral of the fundamental matrix against this central weight is scalar, with scalar given by its normalized trace. Each traversed link contributes this scalar by convolution. The other links contribute $b_0$. The bound follows from symmetry under $g\mapsto-g$, $x\sinh(\beta x)\ge\beta x^2$, and $\int x^2dg=1/4$ by symmetry of the four unit-sphere coordinates.

The unit vector $u=W^{-1/2}f/\|W^{-1/2}f\|$ in the odd space has $\langle u,T_xu\rangle\ge e^{-s\beta}(\beta/4)^d$. By the spectral theorem and convexity of $t^P$ on $t\ge0$, the odd trace of $T_x^P$ is at least $\langle u,T_xu\rangle^P$. The untwisted slab partition with the original Wilson weight is at most $e^{M_s\beta}$. Consequently
$$
             D_s\ge 2e^{-2L\beta}(\beta/4)^A .                       \tag{7}
$$

*Upper bound on the torus deficit.* In the Taylor series in $\beta$, multiplicities of plaquettes that are odd give a closed mod-2 two-chain since flipping a single Haar link kills every term with odd total incidence there. A term changing sign under $e_1$ has odd intersection with the twist sheet. Project the chain to the periodic $01$ square lattice. Only $01$ faces project to faces, and the parity at the sheet's square is odd. Closedness says the parities on adjacent projected faces agree. Hence all $P^2$ squares have an odd lift and the Taylor degree is at least $P^2$. This projection commutes with the boundary because the projected boundary of each collapsed face cancels modulo 2. Bounding the absolute Taylor tail by the exponential tail and the ordinary partition below by $e^{-M\beta}$ gives
$$
             D_t\le 2e^{2L\beta}(L\beta)^{P^2}/(P^2)! .              \tag{8}
$$
For $0<\beta\le H_P$, divide (8) by the square of (7). The powers of $\beta$ cancel because $2A=P^2$. The quotient is at most $e^{6L\beta}(4L)^{P^2}/(2(P^2)!)$. For $\beta\ge H_P$, (5) gives $D_t<D_s$ and $D_s>1/2$, so $D_t<2D_s^2$. Both deficits vanish at $\beta=0$. This proves the first inequality of (6). For the maximum over twists, the commuting centre operators decompose the torus trace into nonnegative electric-sector weights. Odd parity in a sum of bits requires at least one selected bit to be 1. Taking the expectation of this indicator bound and permuting the three spatial axes gives the factor 3. This is the proof of Lemma S in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-fluxbridge-opus.md`, lines 127–135.

## Tests and the remaining inequality

**T1. PROVED at fixed period.** Equations (7)–(8) give the following estimate on the entire interval $0<\beta\le0.816$, including the even periods at least 26 specified in the question.
$$
  D_t\le K_P\beta^{P^2/2}D_s,\qquad
  K_P=e^{4L}4^{P^2/2}L^{P^2}/(P^2)! .
$$
In particular $D_t\le D_s/2$ for $0<\beta\le b_P=\min(1,(2K_P)^{-2/P^2})$. The exact asymptotics at any fixed even $P$ and $d=P/2$ are
$$
 D_t\sim 2P^2(\beta/4)^{P^2},\qquad
 D_s\sim 8P^2(\beta/4)^{Pd},\qquad
 \frac{D_t}{D_s}\sim \tfrac14(\beta/4)^{P^2-Pd}
 \quad(\beta\downarrow0).                                           \tag{9}
$$
To verify the slab power, project the odd-multiplicity faces as in (8), this time to the $01$ cylinder relative to its two ends. The twist is the sign on the bottom seam. The corresponding projected bottom edge has odd incidence, so the adjacent square is odd. Across every internal edge the two adjacent square parities agree, forcing at least $Pd$ plaquettes. At minimum degree there is exactly one $01$ face above each square, once. Faces sharing a free edge must be at the same transverse coordinates to cancel their edge parities. These adjacencies connect the cylinder, including for height one through its temporal edges. Thus there are $P^2$ minimal cylinders. The identical argument on the torus yields $P^2$ minimal sheets.

Orient each minimal sheet consistently, which preserves its real fundamental traces. In a product of normalized traces each of the $A'$ faces contributes a factor $1/2$. On a free shared edge Schur orthogonality pairs the two matrix indices at each endpoint and contributes $1/2$. Each internal vertex then contributes one free colour sum of size 2. On a closed square torus the edge and vertex counts are $2A'$ and $A'$, giving $4^{-A'}$. On a cylinder of circumference $P$ the free shared edge and internal vertex counts are $2A'-P$ and $A'-P$. The two fixed identity boundary circles each give one further colour sum. This gives $4^{1-A'}$. The twist difference doubles each odd sheet. Finite-volume analyticity and partition functions equal to 1 at zero coupling finish (9). In particular $D_t/D_s^2\to 1/(32P^2)$. The exponent 2 in (6) is optimal at fixed $P$ among pure-power bounds with a finite coupling-independent coefficient. With $d=P$ the same sheet count gives the limiting one-direction ratio $D_t/D_s\to1/4$.

**CITED, scope of T1.** The rooted Kotecký–Preiss endpoint is recorded in `.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md`, line 72, and in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-walk85c-repair-astra62.md`, lines 149–176 and 208. Equation (6) covers that full band for its stated period-dependent coefficient. The unit coefficient and termwise ordering on the whole band have not been established here. Absolute convergence of the bulk expansion alone does not sign the difference of the two deficits.

**T2. PROVED for the Abelian comparison.** There is no anticommuting pair in $\mathrm{U}(1)$ or $\mathbb Z_2$. One can pin each selected spatial link directly by $\exp(K\sum_\ell\operatorname{Re}U_\ell)$, on any number of specified slices. These link observables obey the same Abelian comparison as plaquettes. For $\mathrm{U}(1)$ let $f(x)=\cos(a\cdot x)$, $a$ integral. In a doubled Haar integral set $x=\phi+\psi$, $y=\phi-\psi$ using independent Haar variables. This map onto the doubled torus is a surjective homomorphism. Each factor $f(x)+f(y)$ gives twice a product of cosines and each $f(x)-f(y)$ gives minus twice a product of sines. With an even number of minus signs the integrated product is a positive multiple of a square. With an odd number the one-copy integral vanishes by inversion. On $\mathbb Z_2$ the substitution $y=xu$ gives a character on $x$ whose integral is 0 or 1, multiplied by nonnegative factors $1\pm f(u)$. For the ordinary and sign-twisted couplings $J,J'$ one has $J\pm J'\ge0$. Expanding the doubled Gibbs exponential in the sums and differences just considered proves $\langle f\rangle^0_K-\langle f\rangle^{e_1}_K\ge0$. The expansion is absolutely convergent. Hence $d\log R_K/dK\le0$. Direct link pinning has a unique maximum at the specified all-identity links. Continuity of the integrated kernels and compactness give $R_\infty=R_s$ by concentration there. This proves $R_t\ge R_s$ for both groups and all divisors. The doubled-integral proof of Ginibre's comparison for the twist is given in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-fluxbridge-opus.md`, lines 137–161.

**PROVED, a correction for multiple pinned slices.** In row 2257, lines 163–172 and 179–185, the centre-blind pin of the brief leaves the three central holonomy signs free on *each* marked slice. For a single slice the stated Laplace endpoint is correct. With two slices write $f(a)=T^d(c^a,1)>0$ for $a\in H=(\mathbb Z_2)^3$. Gauge invariance reduces each flat slice to its seam representative. A simultaneous centre flip of both ends of a slab preserves its kernel. At relative sign $a$ the conditioned ratio is $f(a+e_1)/f(a)$, which takes reciprocal values at $a=0,e_1$. These differ for $\beta>0$ by (7). Independent centre flips of the two marked slices preserve their respective Haar measures and pinning weights. Thus, before multiplying by the continuous integrated kernels, the concentrating pin measure gives equal weight to all sign labels. The actual limiting ratio is
$$
 \frac{\sum_{a\in H}f(a)f(a+e_1)}{\sum_{a\in H} f(a)^2}.
$$
Its deficit is $\sum_a(f(a)-f(a+e_1))^2/(2\sum_a f(a)^2)$. The relative-cycle argument for (9) gives $f(a)-f(a+e_1)=O_P(\beta^{Pd})$ for every $a$ (other seam signs only multiply Taylor terms by signs). Common wall-normalization factors can be dropped. Hence this deficit is $O_P(\beta^{2Pd})$ near zero, while $D_s$ has the nonzero term of degree $Pd$. This distinguishes the two endpoints even after averaging. The endpoint with *specified* flat identity pins in Identity 3 remains valid. The link pin in T2 fixes the sign ambiguity for the Abelian bridge.

**T3. ARGUED in the thermal limit, with a proved geometric distinction.** On an anisotropic box with a short periodic thermal circle and growing spatial size $n$, the deconfinement interface picture gives $\log R_t=-\sigma_{\rm int}n^2+o(n^2)$ with $\sigma_{\rm int}>0$. The torus *deficit* stays large and tends to 1. In the orientation used in row 2257, lines 242–247, the short thermal circle runs *along* the slab wall. The two walls then pin its Polyakov loop to opposite centres. The interface picture predicts an order-one slab deficit as well. Equal leading area costs alone cannot order the two ratios. The sign of unit-coefficient (FU-B) in that thermodynamic limit remains open here. The thermal area law in this test is a physical input, distinct from the fixed-$P$ theorem (5). [De Forcrand and von Smekal, temporal twists, equations (15)–(21) and figure 3](https://arxiv.org/pdf/hep-lat/0107018).

There is a different outcome if the short thermal direction is *opened* to form the slab. In fact if the wall's winding direction has length $b$ and its transverse area is $A_\perp$, there is the exact bound
$$
  -\log R_s\le\beta b A_\perp(1-\cos(\pi/b))
              \le \frac{\pi^2\beta A_\perp}{2b}.                    \tag{10}
$$
To prove it, represent the twisted lower wall by a constant $u=\exp(\pi\mathbf i/b)$ on its direction-1 links. The wall gauge change with site frames $u^{x_1}$ turns these links into the single seam with holonomy $-1$, leaving all other wall links trivial. Only the first-layer $01$ plaquettes change relative to the all-trivial wall. On the untwisted law their untraced products $Q_p$, based at the wall, have zero mean imaginary part by simultaneous conjugation symmetry. Jensen's inequality for the exponential of $\beta\sum_p\operatorname{Re}[(u-1)Q_p]$ gives (10) using $\langle\operatorname{Re}Q_p\rangle\le1$. With $b=n$ and $A_\perp=n^2$ this lower-bounds the slab **ratio** by $e^{-\pi^2\beta n/2}$ at every height. Under the stated area-law input at fixed $\beta$, $R_t<R_s$ eventually in this orientation. With the short circle along the wall, $b$ is fixed and (10) instead allows an area cost. The rectangular thermal sequence lies outside the cubic quantifiers, and (10) gives no sequence with $D_s\to0$ and $D_t$ bounded below.

## Scope of the obstruction

**PROVED reduction.** The four-dimensional example rules out a termwise Ginibre comparison for the specified family. Its positive derivative in one transverse pin allows cancellations with the longitudinal line and plaquette derivatives along the common-$K$ path. For a precise next step on the cubic torus, use $m=2$ and the direct link pin of T2. Write $\mathcal L=\sum_\ell\operatorname{Re}U_\ell$ on the two marked slices. The endpoint is exactly $R_s$ also for $\mathrm{SU}(2)$ by the same unique-maximum argument. The remaining unit-coefficient claim is the single integrated sign
$$
  \int_0^\infty \big(\langle \mathcal L\rangle^0_K-\langle \mathcal L\rangle^{e_1}_K\big)\,dK
       = \log(R_t/R_s)\ \stackrel{?}{\ge} 0,\qquad b_P<\beta<H_P .                \tag{11}
$$
The integral is the limit of the identity at finite $K$. At the two excluded coupling ends its sign was proved above. For a bound on growing tori, a coefficient compatible with the available decay of $D_s(P)$ would also suffice. The transverse line witness supplies neither a failure of (11) nor a K1 family. At its own couplings (5) proves the opposite strict comparison of ratios to the one a K1 witness would require.

**No-go discipline scope checks (N1–N8).** The reduced character sum tests the longitudinal line. The twisted action estimate and the untwisted Haar estimate test the transverse line in the actual measure. The odd-sector trial vector, mod-2 area count, and fixed-wall action comparison instead test integrated deficits (N1). The remaining sign is (11) (N2). Gauge fixing retains the Haar integrals of the closing links, and the thermal interface assumption occurs only in T3 (N3). Row 2257's two-dimensional sums and the Wilson-loop bounds of Tomboulis–Yaffe and Kanazawa concern different observables and supply no evidence for the sign of the transverse difference (N4). The witness concerns one straight line at a time, with $K=0$ sufficient (N5). The fixed-period estimate and cancellation in the total or integrated derivative are explicit surviving possibilities (N6–N7). The earlier flat-pin argument is valid for one slice, and its free relative-centre signs for two slices are accounted for above (N8). [Tomboulis and Yaffe, Appendix I](https://doi.org/10.1007/BF01206134), [Kanazawa, Theorems 1–2, equations (4), (26)–(27)](https://arxiv.org/html/0808.3442v3).

**Verification.** The author supplied the written proof. Independent provider review is pending. No theorem was submitted to the Lean kernel. All sign and volume estimates used in the proof are analytic and hold symbolically in the period. The finite grid supplies GUIDE evidence only. The locked replay matched every displayed grid value and sign count, including the separate fusion check at zero pin. It ran at niceness 15 with peak resident memory 16 MiB. The sandbox declined a hard data-size limit during setup. The final runner records actual peak memory. The lane's older model-floor preflight omitted the worker named by this row. Standalone numerical preflight and the shared numeric lock were used for the replay. The continuum existence and mass-gap question is beyond these finite-volume comparisons. [Jaffe and Witten, problem statement, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf).

RESULT: PROVED that (G-SU2) fails on the 4^4 Wilson torus at K=0 and every beta >= (100·4^4)^(32·100·4^4), for the straight transverse adjoint line. PROVED strict (FU-B) at those couplings and an all-beta quadratic fixed-period deficit bound (6). The first unproved step for unit coefficient is the integrated sign (11) at intermediate coupling. The increasing-period bridge from a vanishing slab deficit alone remains open. No K1 counterexample.
