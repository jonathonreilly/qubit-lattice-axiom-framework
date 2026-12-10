Provenance (lead): grok-4.7 --reasoning-effort xhigh, laptop grok CLI, 2026-12-10, FINISH row 2418; copied unchanged from ~/ym4d-lead/crux-grok/crux.md (home and tmp paths masked); not an audit.

# Row 2418 — SU(2) physical mass gap, one route

Provenance: Grok 4.7, effort as launched, commit c8e427ba90a713e0f007401f66b135bc0a4e4181, not an audit.

Scope: one nontrivial local SU(2) theory on R^4. One route only. Claims labeled PROVED, CHECKED, ARGUED, GUESSED, or CITED.

Route chosen: the four-cube defect on the Wilson measure,
Φ_β(D) = 16 log Z_β(D^4) − log Z_β((2D)^4),
in the window where the bare coupling is large compared with the box. This is the only place a complete Laplace comparison is available. The Sussman–Alpoge and October entrances sit far outside this window; they are not claimed.

Cheap test, fixed before the estimates. The mechanism is the volume-independent deficit in the quadratic rank on T^4 (kernel dimension 9 per volume, from gauge plus constant modes). It forces a positive multiple of log β in Φ after the extensive terms cancel. The same count on a massive lattice scalar has no deficit, so it does not force Φ large. Massless noncompact Maxwell has a deficit and Φ grows like log β, so the entrance fails there, which is the correct control. A massive Gaussian with the zero modes restored to the quadratic rank is a different operator; it is not a counterexample to the massless count. The implication under test is: rank r(V) = 9V − 9, with a volume-independent soft block of dimension at most 12, implies Φ_β(D) → ∞ as β → ∞ faster than any fixed power of D, once the integral is comparable to that Gaussian.

## What is proved

Family, throughout: untwisted periodic Wilson \(SU(2)\) on the four-cube of side \(n\ge 2\). Probability Haar on every link. One factor \(\exp[-\beta(1-\operatorname{tr}(U_p)/2)]\) for each geometric plaquette. Write \(a(g)=1-\operatorname{tr}(g)/2\) and \(Z_\beta(n^4)\) for the untwisted partition function, all electric sectors, all multiplicities. \(\Phi_\beta(n)=16\log Z_\beta(n^4)-\log Z_\beta((2n)^4)\). No continuum field, no Osterwalder–Schrader axiom, and no phase identification is claimed. Lattice units only.

The Gaussian model below is an explicit comparison object. It is not asserted to equal \(Z\) except where a proof is given.

### 1. Curvature symbol. PROVED

Identify \(\mathfrak{su}(2)\) with \(\mathbb R^3\) so that \(a(\exp X)=1-\cos|X|\) for \(|X|\le\pi\). The quadratic part of \(\sum_p a(U_p)\) at the identity, on one color, is
\[
Q(A)=\sum_{x}\sum_{1\le\mu<\nu\le 4}|F_{\mu\nu}(x)|^2,
\]
\[
F_{\mu\nu}(x)=A_\mu(x)+A_\nu(x+e_\mu)-A_\mu(x+e_\nu)-A_\nu(x).
\]
In the unitary Fourier basis on the \(n\)-torus, with \(\zeta_\mu=1-\exp(2\pi i k_\mu/n)\) and \(\lambda(k)=\sum_{\mu=1}^4|\zeta_\mu|^2=\sum_{\mu=1}^4 4\sin^2(\pi k_\mu/n)\),
\[
\sum_{\mu<\nu}|\hat A_\mu\zeta_\nu-\hat A_\nu\zeta_\mu|^2
=\lambda(k)\,|\hat A|^2-\Bigl|\sum_\mu\hat A_\mu\overline{\zeta_\mu}\Bigr|^2.
\]
Thus for each \(k\ne 0\) the operator of \(Q\) has eigenvalue \(\lambda(k)\) of multiplicity 3 and a simple zero (the longitudinal mode). At \(k=0\) all four polarizations vanish. The three colors decouple at this order, so the nonzero spectrum on all links is \(\lambda(k)\) with multiplicity 9 for each \(k\ne 0\). The product of the nonzero eigenvalues is \(\prod_{k\ne 0}\lambda(k)^9\). The zero eigenvalue has multiplicity \(3n^4+9\).

The identity is the expansion
\[
\sum_{\mu\ne\nu}|a_\mu\zeta_\nu-a_\nu\zeta_\mu|^2
=2\sum_\mu|a_\mu|^2(\lambda-|\zeta_\mu|^2)-2\Bigl|\sum_\mu a_\mu\overline{\zeta_\mu}\Bigr|^2+2\sum_\mu|a_\mu|^2|\zeta_\mu|^2,
\]
which simplifies to \(2(\lambda|a|^2-|\langle a,\zeta\rangle|^2)\).

### 2. Tree gauge and the fluctuation determinant. PROVED

The comb tree consists of the nonwrapping \(\mu\)-edges based at vertices with all coordinates of index less than \(\mu\) equal to zero. It has \(n^4-1\) edges and spans. Fixing those links to the identity is a Haar bijection onto the remaining links: along any leaf order, each tree link is a left-right translate of a gauge element at its outer vertex, and probability Haar is invariant. There is no residual volume factor. The slice \(T\) is the coordinate subspace of vanishing tree links. Dimension \(3n^4+1\) per color.

On one color the kernel of \(Q\) inside \(T\) is four-dimensional. The vector \(k_\mu\) which equals \(1\) on every wrapping \(\mu\)-edge and equals \(0\) elsewhere lies in \(T\), the two wrapping edges of any plaquette cancel, and the four vectors have disjoint supports. Every closed real 1-form is exact plus one of these holonomy classes, and the tree condition fixes the exact part, so these four vectors are the whole kernel. Each has Euclidean norm \(n^{3/2}\).

The harmonic representative of the class of \(k_\mu\) is the constant form of value \(1/n\) on every \(\mu\)-edge. Its norm squared is \(n^4\cdot n^{-2}=n^2\), and it is the minimum of \(|k_\mu+d\lambda|^2\).

Let \(\Delta\) be the periodic lattice Laplacian \(\langle f,\Delta f\rangle=\sum_{x,\mu}(f(x+e_\mu)-f(x))^2\), with eigenvalues \(\lambda(k)\). Its kernel is the constants. All cofactors are equal: the adjugate is a multiple of the all-ones matrix because every column lies in the kernel. The sum of the \(n^4\) principal cofactors equals \(\prod_{k\ne 0}\lambda(k)\), so each cofactor equals \(n^{-4}\prod_{k\ne 0}\lambda(k)\). In particular, in coordinates with the root value set to zero, \(\det L=n^{-4}\prod_{k\ne 0}\lambda(k)\).

Schur complement on the gauge parameters against the slice, with regulator \(\varepsilon|A|^2\), gives
\[
\det(H+\varepsilon I)=\det(\varepsilon L)\cdot\det(H_{TT}+\varepsilon M),
\]
where the quadratic form of \(M\) is \(\min_\lambda|d\lambda+\iota(t)|^2\). The left side is \(\varepsilon^{n^4+3}\prod_{k\ne 0}(\lambda(k)+\varepsilon)^3\). The right side’s first factor is \(\varepsilon^{n^4-1}n^{-4}\prod_{k\ne 0}\lambda(k)\). Hence
\[
\det(H_{TT}+\varepsilon M)\sim\varepsilon^4\, n^4\prod_{k\ne 0}\lambda(k)^2.
\]
On an orthonormal basis of the kernel, \(M\) has determinant \(n^{-4}\): the orthonormal vectors are \(k_\mu/n^{3/2}\) and the minimized norm squared scales by \(n^2/n^3=1/n\). The perturbation expansion of a positive semidefinite matrix plus \(\varepsilon M\), in an eigenbasis, gives
\[
\det(H_{TT}+\varepsilon M)\sim\varepsilon^4\det'(H_{TT})\cdot n^{-4}.
\]
Therefore, per color,
\[
\det'(H_{TT})=n^8\prod_{k\ne 0}\lambda(k)^2=(n^4)^2\prod_{k\ne 0}\lambda(k)^2.
\]

The fluctuation block \(A\) is the principal submatrix on the non-tree, non-kept links (the four kept wrapping edges, one per direction, deleted). Those four coordinates meet the kernel transversely: the orthonormal kernel basis has diagonal components \(n^{-3/2}\) there, determinant \(n^{-6}\). For a positive semidefinite matrix, the complementary principal minor equals \(\det'(H)\) times the square of that determinant. One color:
\[
\det A=n^{-4}\prod_{k\ne 0}\lambda(k)^2.
\]
Three colors decouple, the blocks multiply, and
\[
\log\det A_3=6\,S(n)-3\log(n^4),
\]
where \(S(n)=\sum_{k\ne 0}\log\lambda(k/n)\). The Gaussian integral over the fluctuation coordinates is
\[
\int_{\mathbb R^{r}}\exp\bigl(-\tfrac\beta2\,\xi\cdot A_3\xi\bigr)\,d\xi
=(2\pi/\beta)^{r/2}(\det A_3)^{-1/2},
\]
with rank \(r=9n^4-9\).

### 3. The eigenvalue sum. PROVED

Let \(f=\log\lambda\) on \(\mathbb R^4/\mathbb Z^4\). The integral \(I=\int_{[0,1]^4}f\) converges: near the origin \(\lambda(\theta)\ge 16|\theta|^2\), because \(\sin(\pi\phi)\ge 2|\phi|\) on \([-1/2,1/2]\), and \(\int_{|\theta|<1/2}|\log|\theta||\,d\theta<\infty\). Also \(\lambda\le 16\).

The centered cells of side \(1/n\) tile the torus. The cell at the origin contributes \(O(\log n)\) after multiplication by \(n^4\), and the \(O(1)\) cells with \(\|k\|_\infty\le 1\), \(k\ne 0\), contribute \(O(\log n)\) the same way. On every remaining cell the center \(c\) satisfies \(\operatorname{dist}(c,\mathbb Z^4)\ge 3/(2n)\). The second derivatives obey
\[
|\partial_\mu\partial_\nu f|\le C\operatorname{dist}(\theta,\mathbb Z^4)^{-2}.
\]
Indeed \(\partial_\nu\lambda=4\pi\sin(2\pi\theta_\nu)\) and \(\partial_\mu\partial_\nu\lambda=8\pi^2\cos(2\pi\theta_\nu)\delta_{\mu\nu}\), so
\[
|\partial^2 f|\le\frac{8\pi^2}{\lambda}+\frac{(4\pi)^2}{\lambda^2}.
\]
On \(\operatorname{dist}\le 1/2\) one has \(\lambda\ge 16\rho^2\) and \(|\partial\lambda|\le 8\pi^2\rho\), and both terms are at most a constant over \(\rho^2\). Off that neighborhood \(f\) is smooth on a compact set, so a larger constant covers it.

The linear Taylor term integrates to zero on a centered cell. The remainder per cell, multiplied by \(n^4\), is at most \(C/|k|^2\). The lattice sum \(\sum_{0<\|k\|\le n}1/|k|^2\) is at most a constant times \(n^2\), by comparing to \(\int_1^{n} r\,dr\). Therefore there is an absolute \(K\) such that for every integer \(n\ge 2\),
\[
\bigl|S(n)-I n^4\bigr|\le K n^2.
\]
Consequently
\[
\bigl|16\log\det A_3(n)-\log\det A_3(2n)\bigr|\le K_1 n^2
\]
for an absolute \(K_1\): the bulk terms \(6I n^4\) cancel, and \(16\log(n^4)-\log((2n)^4)\) is \(O(\log n)\).

### 4. The four-holonomy integral. PROVED

Let
\[
J_+(s)=\int_{SU(2)^4}\exp\Bigl(-s\sum_{i<j}a([h_i,h_j])\Bigr)\,dh,
\]
with \([h,k]=hkh^{-1}k^{-1}\) and probability Haar. For a unit quaternion with vector part \(u\), \(a([h,k])=2|u\times v|^2\). The radius \(r=|u|\) has density \(w(r)=4r^2/(\pi\sqrt{1-r^2})\) on \((0,1)\).

There are absolute constants \(0<c\le C<\infty\) such that for every \(s\ge 0\),
\[
c\frac{\log(2+s)}{(1+s)^3}\le J_+(s)\le C\frac{\log(2+s)}{(1+s)^3}.
\]
Proof. Restrict to the largest vector radius \(r\), at the price of a factor 4. For the three transverse radii the angular integral at height \(v\) contributes a factor comparable to \((1+sr^2 v^2)^{-1}\), because \(1-y\le 1-y^2\le 2(1-y)\) and \(\int_0^1 e^{-b(1-y)}\,dy\asymp(1+b)^{-1}\). The cross terms among the three smaller vectors change the quartic form by a fixed factor between 1 and 5. The inner integral is comparable to \(r^3/(1+sr^4)\): the lower bound integrates \(v\in[r/2,r]\), and the upper bound splits the integrand without the denominator from the integrand with denominator \(sr^2 v^2\). Thus
\[
J_+(s)\asymp\int_0^1\frac{r^{11}\,dr}{\sqrt{1-r^2}\,(1+sr^4)^3}.
\]
For \(s\ge 32\) the region \(r\le 1/2\), in the coordinate \(x=sr^4\), is comparable to \(s^{-3}\int_0^{s/16} x^2(1+x)^{-3}\,dx\). For \(x\ge 1\) the integrand lies between \(1/(8x)\) and \(1/x\), so this is comparable to \(s^{-3}\log(2+s)\). The region \(r\ge 1/2\) is \(O(s^{-3})\). For \(s\le 32\) both sides are continuous and positive. This is the same radial splitting as gap-solve-astra62.md §2; the constants are re-derived here and that note’s pending review label is not used.

In particular \(\log J_+(s)=-3\log(1+s)+\log\log(2+s)+\theta(s)\) with \(\theta\) bounded above and below, independently of \(s\).

### 5. Conditional defect. PROVED as an implication

Haar density in exponential coordinates is \(\rho(X)\,d^3X\) on \(|X|<\pi\), with
\[
\rho(X)=\frac{\sin^2|X|}{2\pi^2|X|^2},\qquad\rho(0)=\rho_0=\frac1{2\pi^2}.
\]
(The angle density is \((2/\pi)\sin^2\theta\), the direction is uniform on \(S^2\), and \(d^3X=\theta^2\,d\theta\,d\sigma\).)

Let \(M=3n^4-3\) and \(r=9n^4-9=3M\). Define the model
\begin{align*}
\log Z^{\mathrm{G}}_\beta(n)
&=M\log\rho_0+\frac r2\log\frac{2\pi}\beta-\frac12\log\det A_3(n)+\log J_+(\beta n^2).
\end{align*}
The determinant term uses §2. The factor \(\rho_0^M\) converts Lebesgue measure on the \(M\) fluctuation links; Haar on the four kept holonomies sits inside \(J_+\).

**Theorem (conditional).** Suppose absolute constants \(C_0,K_E\) exist so that for every integer \(n\ge 3\) and every \(\beta\ge\exp(C_0 n^2)\),
\[
\bigl|\log Z_\beta(n^4)-\log Z^{\mathrm{G}}_\beta(n)\bigr|\le K_E n^2.
\]
Then there exists an absolute \(C_*\) such that for every integer \(n\ge 3\) and every \(\beta\ge\exp(C_* n^2)\),
\[
\Phi_\beta(n)\ge 1.
\]
In that window the entrance \(\Phi_\beta(n)\le 1/100\) is false for the full untwisted partition function.

Proof of the implication. Write \(V=n^4\). Then
\[
16M(n)-M(2n)=16(3V-3)-(48V-3)=-45,
\]
so the \(\rho_0\) terms contribute \(-45\log\rho_0\), a constant. Next
\[
16\cdot\frac{r(n)}2-\frac{r(2n)}2=\frac{16(9V-9)-(144V-9)}2=\frac{-135}2.
\]
Applied to \(\log(2\pi/\beta)\) this contributes \((135/2)\log\beta-(135/2)\log(2\pi)\). Section 3 bounds the determinant contribution by \(K_1 n^2\). For the holonomy integrals, \(s=\beta n^2\) and \(s_2=\beta(2n)^2=4s\),
\begin{align*}
16\log J_+(s)-\log J_+(4s)
&=-48\log(1+s)+3\log(1+4s)+O(\log\log(2+s))\\
&=-45\log(1+s)+O(\log\log(2+\beta n)).
\end{align*}
Adding these,
\[
16\log Z^{\mathrm{G}}_\beta(n)-\log Z^{\mathrm{G}}_\beta(2n)
=\frac{45}2\log\beta-K'n^2-C\log\log(2+\beta n)-C',
\]
because \(135/2-45=45/2\). The expansion \(-45\log(1+\beta n^2)=-45\log\beta-90\log n+O(1)\) contributes only \(O(\log n)\) beyond \((45/2)\log\beta\). On \(\beta\ge\exp(C_* n^2)\) one has \(\log\log(2+\beta n)=\log(C_* n^2)+O(1)\), also \(O(\log n)\). Every \(O(\log n)\) is dominated by a positive multiple of \(n^2\). The comparison hypothesis moves \(\Phi\) by at most \(16K_E n^2+K_E(2n)^2\). Choose \(C_*\ge C_0\) large enough that \((45/2)C_* n^2\) dominates \(K'n^2\), the comparison term, the bounded terms, and \(1\), at every \(n\ge 3\). The logarithms \(\log n\) and \(\log(C_* n^2)\) are absorbed by the same choice.

No step of this implication uses a floating-point value. The arithmetic \(16(9V-9)-(144V-9)=-135\) and \(135/2-45=45/2\) is the expansion just given.

What the conditional theorem would consume. The contraction of row 2206 (CHECKED there, not re-used as a mass-gap input) says that \(\Phi\le 1/100\) forces a doubling inequality. The conditional theorem says the hypothesis \(\Phi\le 1/100\) is false for \(\beta\ge\exp(C_* n^2)\). It does not feed the Sussman–Alpoge seed, the October mesh-first entrance, or the neutral trace. Those sit at \(\beta\) of order \(\log(1/a)\), and \(\log(1/a)\ll\exp(C n^2)\) for the sides \(n\) in those constructions.

## The first unproved inequality

**Comparison (unproved).** There exist absolute constants \(C_0\) and \(K_E\) such that for every integer \(n\ge 3\) and every real \(\beta\ge\exp(C_0 n^2)\),
\[
\bigl|\log Z_\beta(n^4)-\log Z^{\mathrm{G}}_\beta(n)\bigr|\le K_E n^2.
\]
This is the hypothesis of the conditional theorem. It is not proved. A bound with \(K_E n^2\log n\) in place of \(K_E n^2\) would still close the conditional theorem, with \(\beta\ge\exp(C_* n^2\log n)\). A bound of order \(n^4\) does not: \((45/2)\log\beta\) cannot absorb \(n^4\) when \(\log\beta\) is only a constant times \(n^2\).

Where a direct estimate stops. On the quartic peak the four kept holonomies have size \((\beta n^2)^{-1/4}\). At that background the derivative \(L\) of the action in the fluctuation coordinates does not vanish: only seam plaquettes fail to sit at the minimum of \(a\), and each contributes a force of size \(O(|\alpha|^2)\). Completing the square in the Gaussian costs \((\beta/2)\, L\cdot A^{-1} L\).

The smallest eigenvalue of the one-color fluctuation block satisfies \(\lambda_{\min}(A)\asymp n^{-4}\) as a guide (values \(A_{\min}n^4\in\{3.03,3.00,2.98\}\) at \(n=2,3,4\)). Combined with \(\|L\|_2\le C n|\alpha|^2\) and \(|\alpha|\le K(\beta n^2)^{-1/4}\), the spectral bound \(\|L\|^2/\lambda_{\min}\) produces only an \(O(n^4)\) majorant after multiplication by \(\beta\). That majorant is too large for the conditional theorem. It is a bound on the method, not a disproof of an \(O(n^2)\) cost.

An entrywise bound \(\|(A^{-1})_{ee'}|\le C\log n\), if proved, would restore an \(O(n^2\log n)\) majorant and close the comparison at \(\beta\ge\exp(C n^2\log n)\). The trace guide \(\operatorname{tr}(A^{-1})/M\in\{0.66,1.04,1.41\}\) at \(n=2,3,4\) tracks \(\log n\), which is consistent with that bound and does not prove it. A single-sample completion cost \((\beta/2)LA^{-1}L\) was about \(12.5\), \(30.4\), and \(67.8\) at \((n,\beta)=(2,400),\ (3,160),\ (4,80)\), i.e. a small multiple of \(n^2\) rather than of \(n^4\). These floating-point values are a guide. They are not an input to any proved statement.

The same obstruction appears if one tries to absorb the seam force by a uniform relative shift of the quadratic form on a ball large enough to contain both the Gaussian mass and the quartic peak: the ball’s corner makes \(\beta\) times the cubic remainder larger than every multiple of \(n^2\) once the radius reaches \((\beta n^2)^{-1/4}\).

## Scope of the failure

Proved here: the symbol, the tree-gauge fluctuation determinant, the \(O(n^2)\) eigenvalue-sum bound, the four-holonomy asymptotic, and the implication from the comparison to \(\Phi_\beta(n)\ge 1\) for \(\beta\ge\exp(C_* n^2)\).

Not proved: the comparison itself. Therefore it is not proved that \(\Phi_\beta(n)\ge 1\) anywhere, and the entrance \(\Phi\le 1/100\) is not ruled out on any window.

Not touched, and not claimed: a continuum limit, Osterwalder–Schrader axioms, a normalized stress tensor, short-distance or OPE control, and a positive physical mass. The Sussman–Alpoge and October trajectories remain outside the window in which the comparison was attempted. Equal one-loop slopes are not a phase identification.

The massless noncompact Maxwell theory has the same rank deficit and the same determinant cancellation; its entrance fails for large \(\beta\) by the same arithmetic once its Gaussian integral is exact. That is the cheap test fixed above, and it does not obstruct a Wilson bound. A massive lattice scalar has no rank deficit. The guide computations do not alter either statement.

Imported and not used as proof steps: the contraction check of row 2206 (the algebra after an entrance), the Sussman–Alpoge consumer (row 2348), and the October pressure identity. gap-solve-astra62.md is a predecessor for the radial integral and the comb tree; every identity used above is proved in this note. Its \(O(V)\) Cauchy–Schwarz comparison is not imported. No Lean run was required: the integer identities are the expansions in §5, and no floating-point value enters a proof.

RESULT: No mass gap and no entrance. PROVED: the tree-gauge fluctuation determinant \(\det A_3=n^{-12}\prod_{k\ne0}\lambda(k)^6\), the bound \(|S(n)-I n^4|\le K n^2\), the asymptotic of \(J_+\), and the implication that a comparison \(|\log Z-\log Z^{\mathrm{G}}|\le K_E n^2\) for \(\beta\ge\exp(C_0 n^2)\) yields \(\Phi_\beta(n)\ge 1\) and kills the entrance on that window. FAILED: that comparison. The first unproved inequality is \(|\log Z_\beta(n^4)-\log Z^{\mathrm{G}}_\beta(n)|\le K_E n^2\) for \(\beta\ge\exp(C_0 n^2)\). The \(\lambda_{\min}\asymp n^{-4}\) majorant of the seam completion gives only \(O(n^4)\), which this budget does not absorb. The Sussman–Alpoge and October windows stay open.

