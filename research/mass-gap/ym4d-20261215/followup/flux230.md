# FL230. Two Wilson instabilities for a nearly parallel curvature field

27 December 2026 UTC. Working argument on the supplied four-dimensional isotropic pure SU(2) Wilson tori and pinned cubes of [UD229](unstable229.md) with the same Haar law, unscaled potential, round metric and all incident faces. No averaging in the boundary pins. Use $P_{ab}(x)$ for a positive plaquette holonomy based at $x$, $a<b$. Let $M_i(r)$ be the maximum over $a,b,d$ and $x$ within maximum distance $r$ of the base of $i$ of
$$
 |P_{ab}(x)-U_d(x)P_{ab}(x+e_d)U_d(x)^{-1}|.
$$
Use the quaternion norm. There are absolute $C,c>0$ such that outside the **same** exceptional link-field pairs as in UD229 (1), simultaneously for $C/n\le\eta\le1$,
$$
 6-s_i\ge\eta\quad\Longrightarrow\quad
 M_i(\lceil C/\sqrt\eta\rceil)\ge c\eta^2.                         \tag{1}
$$
Take the charged links in the [PC227](alternate227.md) core with distance to pins greater than $n+4$, or on a torus with the UD229 period restriction, and $n$ sufficiently large. At $n=\lceil\beta^{1/8}\rceil$, $t=A_0/m^2$, $\beta\asymp\log m$, the exceptional cost in $\sum_i E|h_i f|^2$ is $O(\beta^{-1/16})D(f)$ on the whole indicated conditional band. The assertion allows curvature to vary. Even exactly self-dual homogeneous Abelian backgrounds with nonzero flux fail the stability test.

## 1. A common polarization for all six fluxes

On $\mathbb Z^4$ take any real skew matrix $F$ with $|F_{ab}|\le\pi$ and $\lambda=\|F\|_{\rm op}>0$. Put
$$
 U_d(x)=\exp(\mathbf k\,x^T F e_d/2).
$$
Its plaquettes are $\exp(\mathbf k F_{ab})$. Work transversely to $\mathbf k$, identifying $u\mathbf i+v\mathbf j$ with $u+iv$. Adjoint transport on the directed segment from $x$ to $y$ has phase $x^T F y$, also defining half-link transport. For any finite set of edge midpoints take complex variables with second moments
$$
 E\,\psi(p)\overline{\psi(q)}
    =\exp(-\lambda |p-q|^2/2+i p^T F q).
$$
These exist because $\lambda I+iF$ is positive semidefinite. After removing the two positive diagonal factors the kernel is the entrywise exponential of its Gram matrix on the points, positive by the tensor power series. A finite factorization suffices. For a complex unit vector $z\in\mathbb C^4$, use on $(x,d)$ the left-multiplication velocity $z_d\psi(x+e_d/2)$ transported back to $x$ along half the link.

The expected second variation per base with all positive faces retained once is
$$
 Q(z)=6(1-e^{-\lambda/2})
 -2\sum_{a<b}(1-\cos F_{ab})(|z_a|^2+|z_b|^2)
 -8e^{-\lambda/4}\sum_{a<b}\sin(3F_{ab}/4)\operatorname{Im}(z_a\bar z_b).
                                                                    \tag{2}
$$
Indeed in the oriented order the four transported velocities have coefficients $z_a,z_b,-z_a,-z_b$. Reversing an edge gives its minus sign and transport to its other endpoint. By direct differentiation as in [ST195 §1](star195.md), a mixed term for $j<k$ is $2\operatorname{Re}(e^{iF_{ab}}X_j\overline{X_k})$. On averaging, its phase besides the displayed coefficients is $F_{ab}$ minus twice $F_{ab}$ times the area between the forward midpoint path and its chord. This follows by summing $p^T F q$ on successive segments and closing with the covariance. The areas for separations one, two and three are $1/8,1/2,7/8$. Opposites therefore give the factor $-2e^{-\lambda/2}$ multiplying each squared coefficient on this face. The four adjacent pairs together give the sine term. The diagonals give twice the cosine times the sum of the two squares. These are raw Wilson Hessian terms, without gauge fixing or a continuum expansion.

## 2. The sign, including degenerate leading order

For some $z$, $Q(z)\le-\lambda^2/2000$. First take orthonormal real $u,v$ with $Fv=\lambda u$, $Fu=-\lambda v$, and $z=(u-iv)/\sqrt2$. Then $\sum_{a<b}F_{ab}\operatorname{Im}(z_a\bar z_b)=\lambda/2$. Write $p_a=|z_a|^2$, $x=|F_{ab}|$ in each summand and $E_2=\sum_{a<b} x^2(p_a+p_b)$. Since $FF^T\ge\lambda^2(uu^T+vv^T)$,
$$
 E_2\ge 2\lambda^2\sum_a p_a^2\ge\lambda^2/2.
$$
Replace the sine in (2) first by its linear term. The constant and linear contribution is
$$
 6(1-e^{-\lambda/2})-3\lambda e^{-\lambda/4}
 =12e^{-w}(\sinh w-w)\le\lambda^2/16\le E_2/8,\qquad w=\lambda/4.
$$
Here $\sinh w-w\le(w^2/6)\sinh w$ by the series. Per $x^2(p_a+p_b)$ the cosine saves $A(x)=2(1-\cos x)/x^2$, decreasing from one. With $y=3x/4$, the error of the linear replacement costs at most
$$
 B(x)=\tfrac9{32}xe^{-\lambda/4}(1-y^2/20+y^4/840)
$$
by the alternating sine series and $2|\operatorname{Im}(z_a\bar z_b)|\le p_a+p_b$. The following outward bounds have slack.

* For $0\le x\le5/2$, $A>.57$ and $B<.405$ since $\lambda\ge x$ and $xe^{-x/4}$ increases up to $\pi$.
* For $\lambda\ge15/4$ and $5/2\le x\le59/20$, $A>.45$ and $B<.347\cdot.84$. For $59/20\le x\le\pi$ at this same $\lambda$, $A>.405$ and $B<.347\cdot.79$. The polynomial in parentheses decreases, and $(9/32)\pi e^{-15/16}<.347$.

Thus $A-B-1/8>.005$ on these ranges. For the remaining case $\lambda<15/4$ with one angle $x\ge5/2$, use only that coordinate pair, equal magnitudes $1/\sqrt2$ and $\operatorname{Im}(z_a\bar z_b)=\operatorname{sgn}(F_{ab})/2$. Discarding the other nonpositive cosine contributions gives
$$
 Q(z)\le 6(1-e^{-15/8})-2(1-\cos x)-4 e^{-15/16}\sin(3x/4)<-.01.
$$
The right side is convex on $[5/2,\pi]$ and below $-.01$ at both endpoints. All numerical inequalities here follow, for instance, by $3.14159<\pi<3.14160$ and Taylor polynomials through degree 18 with the next absolute term as error on these arguments. This proves the asserted sign.

Multiply the trial field by the same real unit $\ell^2$ product sine on link bases in a cube of side $L$ as in PC227 (1). The expected squared norm becomes one. Diagonals sum exactly and each mixed average gets the overlap of two translates, differing from one by at most $\pi^2/(L+1)^2$. There are boundedly many terms per base and all are bounded. Only the finite set of midpoints on the support is required. Hence taking $L=\lceil C_0/\lambda\rceil$ for large absolute $C_0$ gives a nonzero realization with quotient $\le-\lambda^2/4000$. Multiplication by a common unit complex number leaves the form invariant, so the realization and its quarter turn span a **real two-plane** with this upper bound. This localization needs the incident faces too. It works in any gauge on a box containing those faces, including the gauge of ordered coordinate paths.

## 3. Comparing an arbitrary field

Translate the charged base to zero. If $6-s_i\ge\eta$, some incident face has $1-\operatorname{Re}P\ge\eta/6$ by [NC229](propagate229.md). Assume $M_i(R)\le\epsilon=c\eta^2$ where $R=\lceil C_1/\sqrt\eta\rceil$. On the good pairs of UD229 there is a root plaquette with imaginary part of norm $\ge c_0\sqrt\eta$ for an absolute $c_0>0$. Indeed if all six at zero have smaller imaginary parts, those on a three-cube through the marked face have imaginary parts $\le c_0\sqrt\eta+O(\epsilon)$ by transport over bounded length. Choose $c_0,c$ sufficiently small. The marked face must then be near $-I$ since $1-a\le1-a^2$ for $0\le a\le1$. The near-center exclusion of UD229 §4 gives a second eigenvalue at most $-1/64$, impossible.

Take this root imaginary direction as $\mathbf k$. Transporting each other root plaquette around the chosen one changes it by at most $4\epsilon$. The commutator difference of unit quaternions has norm twice the cross product norm of their imaginary parts. Thus each root plaquette is within $C\epsilon/\sqrt\eta$ of a common circle $\exp(\mathbb R\mathbf k)$, by normalization of the orthogonal projection. Choose these approximants $\exp(\mathbf k F_{ab})$ in the principal range, retaining the chosen face exactly. Then $\lambda\ge c_0\sqrt\eta$.

Gauge by paths from zero following the axes in fixed order, also allowing negative steps. Each transported positive plaquette on the radius-$R$ box differs from its constant approximant by $O(R\epsilon+\epsilon/\sqrt\eta)$. In this gauge every link on the smaller box of radius $R-2$ differs from the same path gauge of §1 by at most
$$
                  C R(R\epsilon+\epsilon/\sqrt\eta).
$$
For detail, append the link to the ordered path to its start. Move the appended step back over all later axes, interchanging at most $4R$ adjacent steps, then cancel a possible reverse step. Each interchange contributes one face or inverse conjugated by the prefix, possibly with another bounded number of steps to the positive face base. Every such prefix has length $O(R)$ and stays in the box. Thus the same error holds for these transports directly from $M_i(R)$, regardless of which ordered paths were chosen. Products telescope since all factors are unitary.

First choose $C_1$ large enough to fit the trial of §2 and its incident faces, then $c$ small. The principal Hessian in the invariant frames changes in operator norm by at most $C(C_1)c\eta$, by bounded derivatives, bounded entries per row and symmetry. The same plane gives a second eigenvalue $\le-c_2\eta$ with absolute $c_2>0$. Enlarging the lower cutoff constant in $\eta\ge C/n$ puts the plane inside $J_i(n)$ with quotient at most $-1/n$. This contradicts UD229 and proves (1). Enlarging the radius in (1) only increases its left-hand test $M_i$. No union over scales, polarizations or exteriors enters the cost.

## 4. Varying Abelian fields in a small identity neighborhood

There is an absolute $\delta>0$ such that for each fixed $0<\eta\le1$ there are finite $r_\eta$ and $b_\eta>0$ with the following consequence on those same good pairs for all sufficiently large $n$. If $6-s_i\ge\eta$, within radius $r_\eta$ either a plaquette has angle greater than $\delta$, or two plaquettes $P,Q$ transported back by ordered paths from the charged base satisfy $|PQ-QP|\ge b_\eta$. Angles here are $\arccos(\operatorname{Re}P)$. This tests commuting curvature even with no prior derivative bound.

Otherwise extract a pointed limit on $\mathbb Z^4$ by letting the radii tend to infinity, the commutator bound to zero and $n$ to infinity, using compactness on each finite box. The limit is stationary and has no compactly supported negative two-plane by UD229, while retaining the marked deficit. In ordered path gauge all based plaquettes now commute, hence lie in one circle. All links also lie in that circle. For the ordered paths from zero in all orthants, fix an axis $d$. For $b>d$, the positive face identity is a recursion for $U_d(x+e_b)$ from $U_d(x)$, $P_{db}(x)$ and the two $b$-links. All $d$-links where later coordinates are zero are identity by the path choice. Descend from $d=4$ to $1$, extending the recursion for either sign of each later coordinate. This proves the assertion directly with the actual based positive faces.

Write the plaquette angles in that circle as a signed real 2-form $\theta$ with $|\theta_{ab}|\le\delta<\pi/3$. The product on a cube gives $d\theta=0$ exactly since six such angles cannot wind. Stationarity gives $d^*\sin\theta=0$ by variation in the circle. Here $d$ uses forward differences, $d^*$ is the counting-measure adjoint and $dd^*+d^*d$ is the scalar lattice Laplacian componentwise.

We show that any such bounded entire form is constant for small absolute $\delta$. On $B_R=[-R,R]^4$ let $a$ be the componentwise mean, $E(R)=\|\theta-a\|_{2,B_R}$ in counting measure. Project $1_{B_R}[(\theta-\sin\theta)-(a-\sin a)]$ orthogonally onto the closure in $\ell^2$ of exact 2-forms of finite support potentials. The projection $v$ has $dv=0$, $\|v\|_2\le(1-\cos\delta)E(R)$, and its codifferential agrees with that of the input by testing finite support potentials. Hence $h=\theta-a-v$ is componentwise harmonic on $B_{R-2}$ and $\|h\|_{2,B_R}\le2E(R)$.

For completeness $\sup_{B_{R/2}}|\nabla h|\le CR^{-3}\|h\|_{2,B_R}$ for large $R$. Test the harmonic equation with $\chi^2 h$ on nested cubes separated by a fixed fraction of $R$. On an edge $x,y$ the product of differences is $|\chi_x h_x-\chi_y h_y|^2-h_xh_y|\chi_x-\chi_y|^2$. A cutoff equal to one on the smaller cube and of slope $O(1/R)$ therefore gives a first difference bound in $\ell^2$ of $C/R$ times the outer norm. Differences remain harmonic after losing one layer. Iterate four times, using nested margins, to bound orders $j\le4$ by $C R^{-j}\|h\|_{2,B_R}$ on $B_{3R/4}$. Multiply a first difference by a smooth sampled cutoff to $B_{2R/3}$ equal to one on $B_{R/2}$. Its differences of orders $j\le3$ obey the corresponding bounds $C R^{-1-j}\|h\|_{2,B_R}$. Fourier inversion and Cauchy with weight $(1+R^2\sum_d|e^{ik_d}-1|^2)^3$ give the stated pointwise estimate since the integral of the reciprocal over the Fourier torus is $O(R^{-4})$.

Consequently $E(r)\le [C(r/R)^3+1-\cos\delta]E(R)$ for $1\le r\le R/2$, comparing to the constant $a+h(0)$. Take $R=Kr$ with a fixed sufficiently large integer $K$ and then $\delta$ sufficiently small. The normalized excess $E(r)/r^2$ is at most half $E(Kr)/(Kr)^2$. Iterating outwards gives zero by boundedness. Constant $\theta$ with the surviving deficit has nonzero flux and contradicts §2 by the path gauge comparison. This proves the alternative without a quantitative radius.

## 5. Tests, sources and limits

The [exact algebra checks](flux230.py) multiply the original four quaternion matrices in a square at zero, differentiating positive and reversed factors on their respective sides. Contracting the resulting Laurent polynomial with the midpoint moments reproduces (2) facewise on four polarizations spanning Hermitian tests. Reversing the half-link phase fails. The script also checks the rational bounds used in §2. Run with Python 3 and SymPy. For $F_{12}=F_{34}=x>0$ with other entries zero, the circular polarization of the first pair gives
$$
 6(1-e^{-x/2})-2(1-\cos x)-4e^{-x/4}\sin(3x/4)=-x^2+O(x^3).
$$
The linear contribution cancels. At $F=0$ the Hessian is a sum of squared curls, and one cannot keep a strictly negative margin. The cutoff size and separation from the pins matter even for nonzero $F$.

Search at main de138ed5e845d9bce916d6c91d4e20b413fc55f6 on Wilson Hessian, constant Abelian Wilson flux and covariantly constant plaquette, and open PR searches on Wilson Hessian and mass gap including #10114 and #10133 supplied no lemma used here. Literature searches on constant chromomagnetic fields, the Nielsen–Olesen instability, lattice saddles, Harper operators and magnetic Laplacian bounds motivated the magnetic trial. [Paolo Cea and Leonardo Cosmai, (8)–(10), (15)](https://arxiv.org/pdf/hep-lat/9607028#page=2) study a single magnetic plane with frozen links and explicitly approximate the eigenvalues after dropping operators. [Margarita García Pérez and Pierre van Baal, (3), (6)–(8)](https://arxiv.org/pdf/hep-lat/9403026#page=2) distinguish the Wilson functional from the squared equations of motion. We use the former, directly.

As a separate method comparison, [OpenAI, Arithmetic tensor geometry, lines 459–503](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L459-L503) extract a block with small relative squared error and then a minor under integral divisibility assumptions. [Levent Alpöge, pp. 1 and 4, items 8–10, 12 and 14–16](https://alpo.ge/remark.pdf) outlines multiplicity with a common Bessel period and normalization costs, separate from the [December source archive](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html). Here a single positive covariance has to realize the phases for all faces. Averaging extracts one vector with a small quotient and the second real direction comes from exact circle symmetry. Neither arithmetic argument gives a Wilson rank bound or a theorem used above.

The harmonic comparisons do not treat large Abelian fields with possible winding, or general noncommuting fields. One next test is to bound the charged share on those two explicit alternatives at every fixed deficit. The Gaussian examples in [PC227 §5](alternate227.md) have positive Hessians at both mass scales while their interior losses differ. [CL229](cold229.md) survives at vanishing deficit with unrestricted running. This local exclusion controls no common physical time rate after long waits. It gives no [GA30.5](activation30.md#limits-and-discrimination), volume-first total match, vacuum uniqueness or edge on the full vacuum complement. Same-lineage working derivation. No independent or formal verification.
