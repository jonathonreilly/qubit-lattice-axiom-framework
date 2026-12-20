# OL97c. A finite local test for every normalized Wilson level

20 December 2026 UTC. OpenAI, GPT-6.3 Astra max assignment, outside97c. Same-provider working argument on 18996ad551f2. No independent verification. The sole supplied dynamics is four-dimensional isotropic pure Wilson SU(2) with probability Haar and plaquette half trace. No continuum construction, empirical input or framework premise enters.

**Claim.** One strict inequality on a finite region, including its boundary variables, implies a volume-independent contraction after every wait. Its coefficients use the actual Wilson Hessian, an optional gauge term and two explicit spatial factors. The test is verified below in a strong-coupling interval already covered by [OA60](outside60.md). At large $\beta$ two explicit directions defeat the initial windows for small regions, including one direction at every gauge price. Integer-base windows remove a specific localization loss. The corrected inequality at the physical rate remains open.

## 1. The local problem

Use the unit $S^3$ metric. Write $V=-\beta\sum_p\operatorname{Re} U_p$, $\beta>0$, summing each unoriented elementary face once. All links including the temporal links are variables. For a tangent field $a$, let $Ba$ be the adjoint of the infinitesimal vertex gauge action. In particular
$$
 \langle Ba,X\rangle=\sum_{e=ij}\langle a_e,X_i U_e-U_e X_j\rangle .
$$
Take $q\ge0$ and set $M=\nabla^2 V+q B^*B$. Its off-diagonal blocks connect only cofacial links or links at a common vertex.

Choose integers $m\ge3$, $b\ge1$, and a trial lattice rate $h>0$. Index a link by its midpoint $x_e$, including its time coordinate $t_e$. In the infinite lattice let $C$ be the links with midpoints in $z+(0,m)^4$ for $z\in(\frac12\mathbb Z)^4$. Let $D$ use $z+(-b,m+b)^4$ instead. Take every translation type modulo integers. Use the conditional Wilson probability on $D$ at any fixed exterior. Only faces meeting $D$ enter. Use
$$
 c_{\parallel}=\frac{(2m-1)\cos(\pi/m)+1}{2m},\qquad
 c_{\angle}=\cos^2(\pi/(2m)).
$$
Between distinct coupled links let $c_{ef}=c_{\parallel}$ at unit separation, $c_{ef}=c_{\angle}$ at separation $1/\sqrt2$. Set $c_{ee}=1$. Let $d_{ef}=|t_e-t_f|$. Also test each pattern obtained by choosing any integer time plane and setting $d_{ef}=0$ for the pair of collinear temporal links meeting across that plane. This extra choice is needed only when $q>0$. On the core use
$$
 \widetilde M_{ef}=\frac{\cosh(h d_{ef})}{c_{ef}} M_{ef}.                 \tag{1}
$$
Zero blocks remain zero.

The test asks for one $k>0$ such that for all these choices and all smooth vector fields $a$ on $D$ with components only on $C$,
$$
 E_D\left[\sum_{e\in C,\,f\in D}|\nabla_f a_e|^2+
          2|a|^2+\langle a,\widetilde M a\rangle\right]
       \ge k E_D|a|^2 .                                               \tag{2}
$$
Derivatives are covariant. The coefficient 2 is Ricci curvature. The collar remains integrated and its derivatives count. The test requires neither a fitted vacuum nor large-period data.

**Consequence.** For every spatial torus of side $s\ge 2(m+2b+4)$ let $R=T/\|T\|$ on the full gauge-invariant row space, with the ordinary symmetric half weights. Then
$$
 \|R|_{\rm vac^\perp}\|\le e^{-h},\qquad
 \langle f,R^{w+j}f\rangle\le e^{-hj}\langle f,R^w f\rangle
 \quad(f\perp{\rm vac},\ w,j\in\mathbb Z_{\ge0}).                         \tag{3}
$$
Thus $h\ge g a$ for fixed $g>0$ at lattice spacing $a$ would suffice for the full contraction target on any sequence meeting the size condition. In a total matched strongly continuous limit, take centered Gram limits at fixed positive physical times, then use density. This leaves no second stationary vector there. Nontriviality, totality and identification remain separate. A bound on log heat with all multiplicities does not follow from (3) alone.

## 2. Exact localization and the time tilt

Take an even temporal period $P\ge 2(m+2b+4)$ and put $\chi_e=h\operatorname{dist}_{P}(t_e,0)$. The possible differences $|\chi_e-\chi_f|$ are exactly $h d_{ef}$ on each core, using the relevant plane pattern. The two folds lie at integers, separated by $P/2$. A unit interval between two integer row times cannot have an interior fold. A unit interval joining temporal midpoints can.

Define $u_j=m^{-1/2}\sin(\pi j/(2m))$ on $1\le j\le 2m-1$, zero elsewhere. Take periodic translates $w_z(e)=\prod_{i=1}^4 u_{2(x_{e,i}-z_i)}$ at **all half-integer grid shifts**, including integer shifts. Directly $\sum_z w_z(e)^2=1$. The correlations of $u$ at shifts one and two are $\cos(\pi/(2m))$ and $c_{\parallel}$, by the sine addition formula. Thus $\sum_z w_z(e) w_z(f)=c_{ef}$ at all coupled pairs, including corners with two half shifts.

For any global smooth field $A$, apply (2) to $w_z A$, conditioning on the exterior, and add in $z$. Restoring omitted derivatives adds nonnegative squares. The weights are constants in field space. It follows that
$$
 E\left[|\nabla A|^2+2|A|^2+
    \sum_{e,f}\cosh(\chi_e-\chi_f)\langle A_e,M_{ef} A_f\rangle\right]
 \ge k E|A|^2.                                                       \tag{4}
$$
In particular no absolute-value estimate of the unscaled mixed Hessian enters this passage.

Let $L=\nabla^*\nabla$ in the full periodic Wilson law. For a smooth gauge-invariant centered row-zero source $F$ solve $Lu=F$ with zero mean. Existence and smoothness follow from compact connected ellipticity at fixed sizes. Vertex gauges preserve the measure and metric, hence uniqueness makes $u$ gauge invariant and $B\nabla u=0$. Commuting the gradient through $L=-\Delta+\nabla V\cdot\nabla$ gives
$$
 (\nabla^*\nabla+2I+M)\nabla u=\nabla F .
$$
Here commuting the ordinary Laplacian adds Ricci, differentiating the drift adds $\nabla^2V$, and $q B^*B\nabla u=0$ pointwise. Pair with $e^{2\chi}\nabla u$ componentwise. As different link tangent spaces are parallel factors, covariant differentiation commutes with these constant multipliers. Symmetrizing the matrix term gives precisely (4) with $A=e^\chi\nabla u$. Since the source derivative is on time zero,
$$
 \|e^\chi\nabla u\|_2\le k^{-1}\|\nabla F\|_2,\qquad
 |\operatorname{Cov}(F,G_j)|\le k^{-1}e^{-hj}
          \|\nabla F\|_2\|\nabla G_j\|_2,\quad 0\le j\le P/2.           \tag{5}
$$
The last identity before the bound is $\operatorname{Cov}(F,G_j)=E\langle\nabla u,\nabla G_j\rangle$ for a row-$j$ reading. The added gauge term is free **before** conjugation. Dropping it only in off-diagonal entries after conjugation would change the identity.

For each fixed $s,\beta$, take a real unit excited eigenfunction $v$ at normalized eigenvalue $r>0$ and the positive Haar-unit Perron function $\psi$. Both are smooth and invariant by the kernel in [TW97b §1](improved97b.md). Use the same row reading $v/\psi$ at both ends, centered in the circle when solving. Its gradient sup norm is finite at this fixed regulator. Send $P\to\infty$ first at each fixed $j$. The projected Wilson trace gives limiting covariance $r^j$ by simple Perron convergence, with limiting mean zero. Taking $j$th roots as $j\to\infty$ removes even a very large fixed prefactor. Kernel positivity and positive semidefiniteness now give (3), including null modes. No interchange in the side, eigenvectors or cutoff is needed.

## 3. The local inequality admits finite certificates

Put $V_D$ equal to the action of all incident faces. Multiplication by $e^{-V_D/2}$ up to normalization moves (2) to Haar. Integration by parts gives the operator $A_0+W$ where $A_0$ is the Haar rough Laplacian on the core tangent components over all $D$, and
$$
 W=2I+\widetilde M+(|\nabla V_D|^2/4-\Delta V_D/2)I .
$$
For $\eta=\max(1,\cosh h/c_{\parallel},\cosh(h/2)/c_{\angle})$ one may take
$$
 \|W\|\le K=2+\eta(24\beta+16q)+|D|(9\beta^2+9\beta).
$$
Indeed each link meets six faces with four entries per Hessian row, its gauge term uses two eight-link stars, and $|\nabla_e V_D|\le6\beta$, $|\Delta_e V_D|\le18\beta$.

In left-invariant unit frames keep scalar spherical harmonics through degree $N$ separately on each link in $D$. The connection matrices of $S^3$ in these frames are cross products by unit basis vectors on the matching link, zero on the others. The derivative operators preserve each harmonic degree since translations are isometries. Thus $A_0$ preserves the truncation and its orthogonal complement. On the latter
$$
 A_0\ge (N+1)(N+3)/2-2=:a_N
$$
by the scalar spherical eigenvalues, $|x+y|^2\ge |x|^2/2-|y|^2$ and the sum of squared connection actions $2|a|^2$. If the compressed full operator is at least $l I$ uniformly over pins and patterns, (2) holds whenever
$$
 l>k>0,\qquad a_N-K>k,\qquad(l-k)(a_N-K-k)>K^2.                     \tag{6}
$$
Split the quadratic form into low and high components and bound the mixed term by $2K$ times their norms' product. Conversely a strict (2) allows smaller $k,l$ and large enough $N$ for (6). The compression is finite. In polynomial harmonic bases all Haar integrals are sphere moments and the exterior enters polynomially. For algebraic $\beta,q,\cosh(h/2)$ a proposed finite compression bound can therefore be tested by real polynomial inequalities on finitely many unit spheres. This is an existence statement about certificates. Their dimension may be prohibitive.

## 4. An analytic Wilson bound and a gauge obstruction

First take $q=0$. For every pin and pattern the left of (2) is at least
$$
 [2-(36\eta+6\eta^2)\beta^2] E_D|a|^2.                                \tag{7}
$$
In particular at $0<\beta<1/\sqrt{21}$ choose small positive $h$ and large finite $m$ to obtain (3). This is a normalization and sign check in a known strong-coupling range.

Indeed conditional on all other links write $z_e=\beta\sum_{p\ni e}\operatorname{Re} U_p$. It is a linear function on $S^3$ with $\Delta_e z_e=-3z_e$. The conditional density is proportional to $e^{z_e}$ and $\nabla^2_{ee}V=z_e I$. Expanding the nonnegative integrated square of $\nabla_e a_e+(\nabla_e z_e)\otimes a_e/3$ gives
$$
 E_D[|\nabla_e a_e|^2+z_e|a_e|^2]\ge (2/9)E_D[|\nabla_e z_e|^2|a_e|^2].
$$
For an ordered cofacial pair $e\ne f$ put $J_{ef}=\nabla^2_{ef}V/\beta$. Either unused link $g$ of that face lies in $D$. Its derivative satisfies $\Delta_g J_{ef}=-3J_{ef}$ and $\|\nabla_v J_{ef}\|_{\rm op}\le1$ for any unit tangent on $g$, by quaternion multilinearity. Integrate in $g$ once. With $E=E_D$ this gives
$$
 |E\langle a_e,J_{ef}a_f\rangle|\le
 E\left[\frac{|\nabla_g a_e||a_f|+|\nabla_g a_f||a_e|}{\sqrt3}
          +2\beta|a_e||a_f|\right].
$$
The factor $\sqrt3$ before division by 3 comes from three tangent derivatives. The drift term uses the derivative in the single direction $\nabla_g z_g$, of norm at most $6\beta$. Average the two choices of $g$ and sum over ordered pairs in $C$. Put $A=\sum_{e\in C, g\in D\setminus\{e\}} E|\nabla_g a_e|^2$, $N_0=E|a|^2$. Each $(e,g)$ uses at most two choices of $f$ on its unique face, each with weight $1/2$. Each $f$ has at most 18 cofacial neighbors. Thus after applying the multiplier in (1) the total mixed loss is at most $2\sqrt6\beta\eta\sqrt{A N_0}+36\beta^2\eta N_0$. Complete the square in $\sqrt A$ to get (7).

For an opposite test choose a vertex whose eight-link star lies inside a core. Use as $a$ the infinitesimal rotation there by a fixed unit imaginary quaternion. Each component is a left- or right-invariant unit field, with squared covariant derivative 2. Thus $|a|^2=8$ and the derivative and Ricci contributions together cost $4|a|^2$. At any incident face the two affected links move along geodesics and the face trace is constant along this simultaneous motion. Each diagonal Hessian contribution is $\beta\operatorname{Re} U_p$, so the sum of the two mixed entries is $-2\beta\operatorname{Re} U_p$. There are 12 spatial and 12 time-containing faces at that vertex.

Average over the exterior of a large symmetric Wilson four-torus, permissible since (2) is uniform. Write $p_\beta=E\operatorname{Re} U_p$ there. At $q=0$, necessarily
$$
 k\le 4-3\beta p_\beta
      \left[\frac{1+\cosh(h/2)}{c_{\angle}}-2\right].                  \tag{8}
$$
Here $p_\beta\ge1-O(\log(2\beta)/\beta)$ for $\beta\ge2$, uniformly in size. Indeed in the partition with action $\beta\sum(1-\operatorname{Re} U_p)$ restrict every link to a cap of radius $\beta^{-1/2}$ at identity. This bounds log partition below by minus a constant times face count times $\log(2\beta)$. Convexity from zero bounds its derivative below by the secant slope, giving the claim. Thus for large $\beta$ the uncorrected test needs $m\gtrsim\sqrt\beta$ and $h\lesssim\beta^{-1/2}$. This is a restriction on (2) alone.

The optional gauge term raises this particular quotient by at least $9q$. Indeed $Ba$ has norm 8 at the central vertex and norm 1 at each of the eight outer vertices. All mixed gauge pairings in this test are positive at the central vertex, so (1) only increases the correction. This removes the specific witness for large enough $q$, without proving positivity on other fields. At a flat configuration $q=\beta$ cancels the mixed Hessian between perpendicular incident links before and after (1), since the two endpoint gauge maps identify their tangent spaces with the same vertex frame. Opposite edges of a face and collinear stars still couple.

## 4b. A second obstruction for every gauge price, and different windows

For $0<h\le1$ and large $\beta$, the half-grid test (2) actually requires
$$
                       m\ge c\beta^{1/5}\quad\text{for every }q\ge0.   \tag{9}
$$
Choose the no-fold pattern. Keep one spatial orientation $i$ and take $z_i=0$, $z_j=-1/2$ for the other coordinates. The active links in orientation $i$ then have bases $x\in\{0,\ldots,m-1\}^4$. Let $v_x$ be the positive normalized product of first Dirichlet sines on these sites. Put $P_x$ equal to the parallel product from zero to $x$ going in fixed coordinate order, and use a fixed unit imaginary quaternion $X$. Take
$$
 a_{x,i}=v_x P_x^{-1} X P_x U_{x,i},\qquad a_{x,j}=0\quad(j\ne i).
$$
All paths, and all edges of the testing faces, lie in $D$. A path uses at most $4m$ distinct links and each differentiated unit product costs a bounded amount in each of three tangent directions. The matching-link covariant derivative is also bounded after division by $v_x$. Thus $|a|^2=1$ and the integrated derivative term is at most $C_0 m$.

Average (2) over the exterior of an arbitrarily large symmetric torus of side $n\gg m+2b$. Here we use $E|1-U_p|^2\le C_0/\beta$ for $n\ge\log(2\beta)$, with a direct proof. Use the shifted partition $Z(\beta)$ of §4. Set the first $n-1$ temporal layers to identity by tree rotations, leaving $3n^4+n^3$ free links. Restricting them all to caps at scale $\beta^{-1/2}$ gives
$$
 \log Z(\beta)\ge -\tfrac32(3n^4+n^3)\log\beta-C_0 n^4.
$$
For $Z(\beta/2)$ retain just the temporal faces connecting successive rows through those $n-1$ layers. Successive row integrals of $\exp[-\beta|x-y|^2/4]$ cost at most $C_0\beta^{-3/2}$ per link by spherical volume. This gives the reverse bound with $3n^4-3n^3$ and $+C_0 n^4$. Apply convexity on $[\beta/2,\beta]$ and symmetry over the faces. The resulting error $O(n^3\log\beta)$ in the log difference is absorbed by $O(n^4)$.

Extend the same coordinate paths to the vertices needed on the testing faces. In the resulting frame $U'_{x,j}=P_x U_{x,j}P_{x+\hat j}^{-1}$ every required link has
$$
                        E|1-U'_{x,j}|^2\le C_0 m^2/\beta .
$$
Move the final step through the coordinate word to its ordered position. This uses at most $4m$ plaquette commutations, each charged its chord by bi-invariance. Square by Cauchy and use the face moment just proved. The frame is used **only to evaluate the Hessian and gauge tensors pointwise**, after paying derivatives of the original test.

In this frame the active tangents are $v_x X U'_{x,i}$. Diagonal entries of $M$ are at most $6\beta+2q$. A pair of parallel opposite edges on a face contributes the mixed coefficient $-\beta$ at identity, after removing the factors $v$. For general links it is $\beta$ times the real part of a product of unit quaternions and two signed copies of $X$ with identity value $-1$, absorbing any sign in the product. Its excess over $-\beta$ is at most $C_0\beta\sum_{e\in p}|1-U'_e|^2$ by the squared chord identity at $-1$. A collinear neighbor's gauge coefficient is $-q\langle\operatorname{Ad}_{(U'_{x,i})^{-1}}X,X\rangle$, with excess at most $C_0 q |1-U'_{x,i}|^2$. These are the only off-diagonal pairs in this field. Set $r_m=\cos(\pi/(m+1))/c_{\parallel}$. In each positive direction the sum of neighboring $v_xv_y$ is $\cos(\pi/(m+1))$. The two spatial transverse directions and time carry weight $\beta$, and the longitudinal direction carries $q$. Hence
$$
 k\le (6\beta+2q)(1-r_m)-2\beta r_m(\cosh h-1)
                  + C_0 (1+q/\beta)m^2 .                              \tag{10}
$$
All multipliers are bounded absolutely in the indicated range. Now $r_m-1\sim 3\pi^2/(4m^3)$ by expansion, and $r_m>1$ for every finite $m\ge3$. Indeed $c_{\parallel}$ is the normalized adjacency quadratic form (adjacency divided by two) on the two parity sublists of the half-step sine of lengths $m$ and $m-1$. The shorter sublist has positive weight and a strictly smaller maximum. This proves (9) on the actual Wilson conditional test.

**Window repair.** Alternatively index each link by its integer base for localization only. Use one product first sine on $m$ sites per axis, all integer translates, all four orientations per base, and a collar of $b$ additional sites per side. Keep physical link midpoints for the tent and $d_{ef}$. Replace $c_{ef}$ in (1) by
$$
                 \cos(\pi/(m+1))^{\|\mathrm{base}(e)-\mathrm{base}(f)\|_1}.
$$
Each component displacement at a coupled pair is zero or one in absolute value. Thus the same correlation identity proves (3) from this version of (2). For (6)–(7) use the largest multiplier in (1) as $\eta$. The parallel-link test now gives (10) with $r_m=1$. In the exactly flat calculation the unwanted term of order $(\beta+q)/m^3$ disappears. The mixed terms between perpendicular links still cancel at flatness for $q=\beta$ since both summands receive the same multiplier. This repair does not assert that (2) holds.

## 4c. Retain the local equations of the Poisson gradient

There is a weaker sufficient test, still admitting finite certificates. Use either window convention. Keep each possible signed tent profile on the core, up to an additive constant. There are finitely many, since all slopes are $\pm h$ and any turn occurs at an integer row. Write $w_e>0$ for the window on its core. It suffices to impose (2) only on $H^1$ fields satisfying the following equations weakly, with $Y_e=e^{-\chi_e}a_e/w_e$ on $C$:
$$
 (BY)_x=0\quad\text{if the entire star at }x\text{ lies in }C,
 \qquad \nabla_f Y_e=(\nabla_e Y_f)^t\quad(e,f\in C).                 \tag{11}
$$
Indeed apply the local test in §2 directly to $a_e=w_e e^{\chi_e}\nabla_e u$. Then (11) follows from gauge invariance and symmetry of the Hessian, for each fixed exterior. One obtains (4) only on the needed field. The lower obstructions (8)–(10) are for the unrestricted test. In particular the vertex witness violates the first equation at its central vertex, where all eight rescaled contributions have the same direction.

To see that this restriction retains the finite-certificate property, use Haar coordinates $p=e^{-V_D/2}a$ from §3. Denote the operator of (11) by $J$ acting on $p$, so replace $Y$ there by $Z_e=e^{-\chi_e}p_e/w_e$, and replace each derivative of $Y$ by $\nabla_f Z_e+\tfrac12(\nabla_f V_D)\otimes Z_e$ with the derivative index in the same slot. Let $P_j$ project the output components in fixed frames onto product harmonics through degree $j$ per link. For some finite $j$ it suffices, and up to a smaller positive lower bound is necessary, to have
$$
                   A_0+W+j J^* P_j J \ge k' I                         \tag{12}
$$
uniformly on all fields. Sufficiency follows by restriction. For necessity suppose the restricted bound is $k$ and (12) fails for every $j$ at $k'=k/2$. Choose unit violations with their pins and pass to a subsequence with fixed type and convergent exterior links. Bounded $W$ gives a uniform $H^1$ bound and $\|P_j Jp_j\|_2\to0$. By compactness on the finite product, take a weak $H^1$, strong $L^2$ limit of norm one. Test against any fixed harmonic output. Smooth convergence of the coefficients and weak convergence give $Jp=0$ at the limiting pins. Lower semicontinuity now contradicts the restricted bound.

For fixed $j$ the penalty in (12) is bounded on $L^2$ by moving each derivative onto a smooth test harmonic. The coefficients in left frames are polynomial in links and pins, so this finite-rank term has computable matrix entries and a uniform norm bound by summing squared norms of adjoint images of an orthonormal output basis, times $j$. Add that bound to $K$ in (6) and include the penalty in the compression, taking $N$ large after fixing $j$. These tests can exclude non-gradient directions without an assumption on their dynamics.

## 5. Falsifiers and the next bound

On a scalar Gaussian time chain with quadratic precision $2\beta\cosh(g)I-\beta\,\mathrm{Adj}$, $g>0$, the normalized linear mode has correlation $e^{-g j}$ by the covariance recurrence. For integer site windows of $n\ge2$ sites, the normalized first Dirichlet sine has neighboring correlation $c=\cos(\pi/(n+1))$. Applying the same localization formula, the finite matrix is $2\beta\cosh(g)I-(\beta\cosh(h)/c)\mathrm{Adj}_{n}$, with minimum $2\beta(\cosh g-\cosh h)$. Constant tangent components attain it, so the test succeeds exactly for $h<g$. Without the $1/c$ correction a finite window could pass at $g<h$. This is a scalar comparison with the corresponding site windows.

Take independent modes with lattice energies $a g_0$ and $a/L^2$, $g_0>0$, and give the second one arbitrarily small but nonzero probe weight. The product test still fails at $h=a g_0/2$ for large $L$. In a free massless nonzero-mode box, use the oscillator at $2\pi a/L$ with the same conclusion. A fixed physical mass above $h/a$ passes. An independent slow bit need not have differentiable coordinates. In such a product (3) itself fails as soon as the bit's eigenvalue exceeds $e^{-h}$, regardless of probe weight. A proof ignoring the bit would lose connected ellipticity or the representation of all slice modes. These comparisons are not Wilson counterexamples.

**Next.** Use the integer-base windows and $q=\beta$ in (1), retaining the full collar energy in (2) and the constraints (11). Try to control the signed remainder of the flat cancellation in §4 uniformly over exterior pins at $m$ of order $1/a$ and $h=g a$. A negative Rayleigh quotient obeying (11) in any pin or fold pattern kills that choice even if its unrestricted thermal probability is tiny. Failure of a finite truncation to certify (6) alone decides nothing. No large-$\beta$ positivity, physical edge or matching has been proved.

**Prior screen.** Searched the default branch for Wilson with Poincare, spectral independence, stochastic localization and normalized transfer covariance, and open PRs for Wilson or mass gap. In the working material read [KT28](kinetic28.md), [OF55](outside55.md), [WA56](wallalt56.md), [CP57](critic57.md), [AN57](annulus57.md), [GA30](activation30.md), [TG97b](thermal97b.md) and [TW97b](improved97b.md). CP57 (3) already gives the sharp square-root conversion from a stationary Poisson bound. WA56 uses a weighted covariance identity in a restricted chart. Here the hypothesis is a finite local inequality on the full compact model, with a corrected off-diagonal matrix and an exterior collar. No priority claim.

Literature comparisons included [Hao Shen, Rongchan Zhu and Xiangchan Zhu, §§4.1, 4.3](https://arxiv.org/pdf/2204.12737), strong-coupling dynamics and decay, [Marius Lemm and Angelo Lucia, §2 and Lemma 2.4](https://arxiv.org/pdf/2409.09685), inverse-square finite-size scaling via overlap bounds, and [Ichiro Shigekawa, §§1–3](https://www.numdam.org/item/AST_2009__327__115_0.pdf), the weighted Laplacian on forms. The weighted covariance method is associated with Bernard Helffer and Johannes Sjöstrand. No external Wilson bound or spin-system finite-size estimate is imported. [Exact controls](outside97c.py) and [output](OUTSIDE97C.txt) test the finite coefficients, a vertex rotation and the Gaussian distinction, without Wilson quadrature.
