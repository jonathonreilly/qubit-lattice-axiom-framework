OpenAI gpt-6.2-astra, max effort · FINISH row 2421 · commit `678e6125f5dbaf62ff826f961e8317886597c1d7` · research check, not an audit.

## Repo search

CITED and CHECKED. The lead’s November 8 digest covers thirteen UV targets across main and PRs 10114, 10133, 10134 and 10141. I checked its closest hits on main at 8b11ae2bb (the September 14 Dirichlet Maxwell note, 120–145, and finite-clock Villain note, 4, 79–94) and on PR 10114 at f76f6c649 (MASS_GAP_LOCAL_BLOCK_ASTRA.md, 106–149, 315–322, one-step correlation and strong coupling). A phrase search of the soft-route and snapshot paths on those refs and PR 10144 gave no matching comparison. The pin contains neither prior/check-crux-grok.md nor the standalone codex-V/brief-full-phase.txt. The open registry gave no matching assignment. I derived the verdict from row 2418 and ym4d-exercise-1208/CRUX_STATEMENTS.txt, 23–46, without reading an earlier check of this row. [Lead’s repo search](prior/repo-search-2026-11-08.md).

| Closest lane source | What it supplies |
|---|---|
| gap-solve-astra62.md, 19–69, 84–108 (row 1143) | Comb gauge, winding bound, identical $J_+$ order, and an $O(n^4)$ defect error. Already $\Phi_\beta(n)>1$ for $\log\beta\ge C n^4$ with large enough $C$, including at each fixed $n$. Line 200 of row 2418 overlooks this if read repository-wide. |
| gap-solve2-astra62.md, 54–99 (row 1145) | Identical determinant, fixed-$n$ Wilson coefficient, harmonic seam projection, and the stronger $S(n)=In^4+2\log n+k_\Delta+o(1)$. Line 77 leaves uniform Wilson errors open. |
| gap-weak-edge-astra62.md, 92–155, 195–219 (row 1841) | Reconstruction and massive determinant comparison on specified short-time rectangles. These are adapted to arbitrary cubes below. |
| gap-weak-j-astra62.md, 166–203, and gap-iaem-carbon.md, 108–113 | The former bounds the error relative to the central Gaussian between $-7\log\beta$ and $-(9/16)\log\beta$. The latter treats rectangular purity above $\exp((2n)^{150})$. Neither supplies the uniform $O(n^2)$ error for the model in row 2418. |

## Checks of the four conclusions

Throughout, $Z_\beta(n^4)$ is the untwisted periodic $SU(2)$ Wilson integral with probability Haar on each positive link, one factor $\exp[-\beta(1-\operatorname{tr}U_p/2)]$ per geometric plaquette, and all electric sectors. The observable is $\Phi_\beta(n)=16\log Z_\beta(n^4)-\log Z_\beta((2n)^4)$. This fixes the measure and the normalization in every comparison below.

**1. HOLDS — the principal minor in row 2418, lines 44–84. CHECKED by OpenAI.** Put $V=n^4$, let $d_0$ be the forward vertex difference and let $d_1$ be the oriented plaquette curl. With $U_e=\exp X_e$, the quadratic Taylor *term* in the action is $\tfrac12\|d_1 X\|^2$. The form called $Q$ at line 25 is the Hessian form. The Gaussian in lines 81–82 has the correct factor $1/2$. At momentum $k$ the curl is exterior multiplication by $z_\mu=e^{2\pi i k_\mu/n}-1$. Its squared norm is $|z|^2|X|^2-|\langle X,z\rangle|^2$. Thus each nonzero $k$ has three transverse eigenvalues $\lambda_k=4\sum_\mu\sin^2(\pi k_\mu/n)$. The real dimension follows by complexification, including the self-conjugate modes. Over three colours the rank is $9(V-1)$ and the nullity on all links is $3V+9$.

Re-derive the minor by volumes. On one colour use, in order, the $V-1$ rooted vertex gradients, the four closed wrapping indicators, and the coordinate columns on the other $M=3V-3$ links. In tree, kept and remaining rows this is triangular by blocks with determinant of modulus one. The tree incidence block has unit diagonal up to orientation in a parent order. The rooted-gradient Gram determinant is $\prod_{k\ne0}\lambda_k/V$, since the constant unit vector has squared root component $1/V$ and the adjugate is the nonzero eigenvalue product times its orthogonal projector. For the forward difference, the indicator of wrapping $\mu$-edges minus the constant form $1/n$ in that direction is exactly $d_0(-x_\mu/n)$, with $0\le x_\mu<n$. Constants are orthogonal to gradients. Its squared norm is $V/n^2=n^2$, and the four projections are orthogonal. Their joint squared volume is $n^8$. Therefore the squared volume of the remaining columns projected normally to the kernel is $1/(V\prod_{k\ne0}\lambda_k)$. Multiplication by the transverse eigenvalue product gives
\[
 \det A=V^{-1}\prod_{k\ne0}\lambda_k^2,\qquad
 \det A_3=V^{-3}\prod_{k\ne0}\lambda_k^6 .
\]
This works for any one kept wrapping edge per direction, including $n=2$ with distinct positive links attached to different base vertices. It agrees with row 1145, 63–74. For the intermediate quantity in row 2418 the normalized seam vectors have kept minor $n^{-6}$ (each norm is $n^{3/2}$). The complementary minor identity gives $\det' H_{TT}=n^{12}\det A=n^8\prod\lambda_k^2$. The full tree gauge change includes the $V-1$ vertex variables with probability Haar. Integrating out those variables leaves product Haar on the remaining links. The bijection at line 46 requires keeping the vertex variables as coordinates.

**2. HOLDS — the eigenvalue sum, lines 86–108. CHECKED by OpenAI.** Write $S(n)=\sum_{k\ne0}\log\lambda(k/n)$ and $I=\int_{\mathbb T^4}\log\lambda(\theta)\,d^4\theta$, with $\lambda(\theta)=4\sum_i\sin^2(\pi\theta_i)$ on the unit torus. Use signed representatives and $\rho=\operatorname{dist}(\theta,\mathbb Z^4)$. Then $16\rho^2\le\lambda(\theta)\le4\pi^2\rho^2$, $|\partial_i\lambda|\le8\pi^2\rho$, and $|\partial_i\partial_j\lambda|\le8\pi^2$. Consequently $|\partial_i\partial_j\log\lambda|\le H/\rho^2$, with $H=\pi^2/2+\pi^4/4$. This uses the *actual* first derivatives in the Hessian identity because the coarser second term printed at line 96 alone is $O(\rho^{-4})$. In a centred mesh cell with signed centre $k/n$ and $m=\|k\|_\infty\ge1$, the whole segment from centre to any cell point has distance at least $(m-1/2)/n$. Its integrated linear Taylor term is zero. Since the offset has $\ell^1$ norm at most $2/n$, the error per cell after multiplying by $V$ is at most $8H/m^2$. Each shell has at most $(2m+1)^4-(2m-1)^4=64m^3+16m$ points, including at the Nyquist boundary. The omitted origin cell has scaled integral $-2\log n+O(1)$ by $\theta=u/n$, the two bounds on $\lambda$, and integrability of $\log|u|$ in four dimensions. Summation proves $|S(n)-In^4|\le K n^2$ for $n\ge2$. The source specifies $K$ by existence. For example the determinant difference is at most $120K n^2+180\log n+12\log2$ by the minor formula.

The first literal error in the sum proof is line 88. At $\phi=-1/2$ its printed sine inequality would read $-1\ge1$. The required inequality is $|\sin(\pi\phi)|\ge 2|\phi|$ for $|\phi|\le1/2$, by concavity on $[0,\pi/2]$ and oddness. Squaring gives the stated lower bound on $\lambda$.

**3. HOLDS — two-sided order of $J_+$, lines 110–128. CHECKED by OpenAI.** No failing proof line for that statement. These lines claim $\asymp$, with a bounded error in the logarithm. They give no limiting multiplicative coefficient. For unit quaternions $h=(x,u),k=(y,v)$, right multiplication preserves length, so $2a([h,k])=|hk-kh|^2=4|u\times v|^2$. The uniform sphere $S^3$ has polar angle density $2\sin^2 t/\pi$, hence $w(r)=4r^2/(\pi\sqrt{1-r^2})$ on both scalar-sign branches together. In exponential coordinates the Lebesgue density is $\rho_0(\sin t/t)^2$, $\rho_0=1/(2\pi^2)$.

Choose a largest radius $r$ (factor four, ties null), with axis $e$. If $v_j^\perp$ denotes the perpendicular part of the other three vectors, put $T=r^2\sum_j|v_j^\perp|^2$. The sum over all six pairs lies between $T$ and $5T$ before the quaternion factor two. Indeed $|u_i\times u_j|\le r(|v_i^\perp|+|v_j^\perp|)$ by splitting off the parallel part of one vector. Squaring and summing counts each of the three smaller vectors twice. At fixed radius $v$ the absolute cosine is uniform on $[0,1]$. From $1-y\le 1-y^2\le2(1-y)$ the angular average of $e^{-b(1-y^2)}$ is bounded above and below by absolute multiples of $(1+b)^{-1}$. For the radial integral up to $r$, restriction to $[r/2,r]$ gives the lower bound $c r^3/(1+s r^4)$. Dropping the denominator or using $sr^2v^2$ gives upper bounds $Cr^3$ and $C/(sr)$, respectively, by $v=rt$ and integrability of $(1-t^2)^{-1/2}$. The resulting outer integrand is comparable to $r^{11}/[\sqrt{1-r^2}(1+sr^4)^3]$. Up to $r=1/2$, $x=sr^4$ changes $r^{11}dr$ to $x^2dx/(4s^3)$, with upper endpoint $s/16$. Between $1$ and that endpoint, $1/(8x)\le x^2/(1+x)^3\le1/x$. The remaining $r\ge1/2$ piece is $O(s^{-3})$ for $s\ge32$, and compactness covers the bounded $s$ interval. This proves the two-sided $\log(2+s)/(1+s)^3$ bound at the scope of row 1143, 46–69.

**4. HOLDS — the implication exactly as quantified at lines 145–153. CHECKED by OpenAI, with a repaired proof.** Line 172 is the first invalid displayed step. It replaces two-sided error estimates by fixed negative error terms in an equality. When line 172 is read as a lower bound, line 174 still needs repair. Its assertion $\log\log(2+\beta n)=\log(C_* n^2)+O(1)$ on the entire half-line is false at fixed $n$ as $\beta\to\infty$. Applying the hypothesis at $2n$ also requires $C_*\ge4C_0$ when $C_0>0$. If “on that window” at line 208 means with the *same* $C_0$, that wording **HOLDS WITH NARROWER SCOPE**, namely a sufficiently large $C_*$ as in line 149.

The reference mass is exactly $Z^G_\beta(n)=\rho_0^{M}(2\pi/\beta)^{r/2}(\det A_3(n))^{-1/2}J_+(\beta n^2)$, with $r=3M=9(V-1)$. Put $s=\beta n^2\ge e$, $H(s)=\log J_+(s)+3\log s-\log\log s$ and $\Phi^G=16\log Z^G_\beta(n)-\log Z^G_\beta(2n)$. The third check gives bounded $H$ on this half-line. In the difference the link count is $16M(n)-M(2n)=-45$ and the real dimension count is $16r(n)-r(2n)=-135$. The determinant contributes $-3[16S(n)-S(2n)]+90\log n-6\log2$. The holonomies contribute $-45\log s+3\log4+15\log\log s+R(s)$, where
\[
 R(s)=16H(s)-H(4s)-\log(1+\log4/\log s).
\]
Both the explicit $\log n$ terms and the explicit $\log2$ terms cancel. With $c_H=-45\log\rho_0-(135/2)\log(2\pi)$ this gives the identity
\[
 \Phi^G=\tfrac{45}{2}\log\beta+15\log\log s-3[16S(n)-S(2n)]+c_H+R(s).
\]
Here $R$ is bounded even for unbounded $\beta$. The scalar bracket costs at most $20K n^2$, and replacing both model logarithms costs at most $20K_E n^2$. Take
\[
 C_*\ge\max\{1,4C_0,\ (2/45)(60K+20K_E+|c_H|+\|R\|_\infty+1)\}.
\]
The positive $15\log\log s$ can be dropped in the lower bound, yielding $\Phi_\beta(n)\ge1$ on the asserted tail. This establishes the implication without assuming its premise in any other regime.

## The comparison at lines 182–185

**PROVED by hand in this check, pending independent review of this extension.** There exist absolute $C_0,K_E$ such that for every integer $n\ge3$ and every real $\beta\ge e^{C_0n^2}$,
\[
 \big|\log Z_\beta(n^4)-\log Z^G_\beta(n)\big|\le K_E n^2 .
 \tag{1}
\]
The proof needs both the coefficient of $\log\beta$ and the winding factor $\log(\beta n^2)$ uniformly up to $\beta=\infty$. A missing logarithmic winding factor would leave an unbounded $\log\log\beta$ discrepancy even at fixed $n$.

**Comb coordinates and curvature bounds.** Write $E(U)=\sum_p a(U_p)$, $W(h)=\sum_{i<j}a([h_i,h_j])$. Bi-invariance gives $a(q)=|q-1|^2/2$ in unit quaternion chord length. Fix the comb tree, keep the four wrapping links on the coordinate axes through the root, and put $B_e(h)=h_i$ on all wrapping $i$-edges and $1$ elsewhere. Conditionally on $h$, the $M$ remaining $U_e B_e(h)^{-1}$ have product Haar as integration variables. There are $n^2$ double-seam $ij$ plaquettes per pair, so $E(B(h))=n^2W(h)$. Filling the $n$-by-$n$ root $ij$ rectangle expresses $[h_i,h_j]$ as a product of conjugates of its $n^2$ plaquettes (add the squares one row at a time and cancel internal edges). The chord triangle inequality followed by Cauchy–Schwarz gives $a([h_i,h_j])\le n^2\sum_{p\text{ in rectangle}}a(U_p)$. Distinct pairs use disjoint orientations. Thus $W(h)\le n^2 E(U)$, as in row 1143, 39–45.

Putting $q=\max_p|U_p-1|$ gives the uniform free-edge estimate
\[
 \max_e|U_e-B_e(h)|\le18 n^2 q. \tag{2}
\]
For an interior non-tree $i$-edge decrement the least nonzero coordinate $x_j$ with $j<i$. In the intervening square the two $j$-edges are on the tree, so each decrement costs at most $q$. At most $3(n-1)$ decrements reach a tree edge. For a wrapping $i$-edge decrement any nonzero transverse coordinate until reaching the kept edge. Both transverse edges of each square are interior. Telescoping products of unit quaternions now gives error at most $(1+6(n-1))q$ per decrement. There are at most $3(n-1)$ decrements, proving (2). For a commuting tuple $h^\circ$, $B(h^\circ)$ is flat. Differentiate (2) at $U_e=\exp(tX_e)B_e(h^\circ)$, with $X=0$ on fixed links. If $D_{h^\circ}X$ is the vector of linearized plaquettes, (2) and $\sqrt M\le2n^2$ give
\[
 \|X\|_2\le 40 n^4\|D_{h^\circ}X\|_2 . \tag{3}
\]
In particular this holds at the identity windings. No numerical smallest eigenvalue is needed.

**Gaussian determinant on the flat locus.** Put $A_H=D_H^*D_H$ on the free links at a commuting tuple $H$. Write $A_I=A_3$ and $P=\prod_{k\ne0}\lambda_k$. We need a lower bound on $\det A_H$ that keeps the extensive Gaussian normalization. We will use the bound
\[
 (\det A_H)^{-1/2}\le e^{1/2}5^{12}120^{12}n^{66}(\det A_I)^{-1/2}. \tag{4}
\]
Use real adjoint colours, $p=3V$, $m=(120n^6)^{-1}$, and let $d,C$ denote the covariant gradient and curl on all links at $B(H)$. The covariant shifts $T_i f(x)=\operatorname{Ad}_{B_i(x)} f(x+e_i)$ are commuting unitaries, by flatness. In a joint eigenbasis, $d$ is the vector of forward differences, and $C$ its exterior multiplication on one-forms. Direct differentiation of an oriented plaquette gives $(T_i-I)X_j-(T_j-I)X_i$. For $L=d^*d+m^2I$ and $K=C^*C+m^2I$ the four eigenvalues per vertex mode therefore give $\det K=(m^2)^p(\det L)^3$, including the modes where all differences vanish.

Also $\det L\ge\det L_I$ at identity windings. Indeed $L=(8+m^2)I-\sum_i(T_i+T_i^*)$. The logarithmic power series converges in operator norm since $8/(8+m^2)<1$. In the trace of each power of the shift sum only closed walks contribute. Each colour transport has trace at most three, the identity value. Each trace enters $\log\det L$ with a negative coefficient. In particular $\det L\ge(m^2)^3 P^3$.

Make the unit-determinant change of link columns $[d',F,J]$, with the root's three vertex columns omitted from $d$, free coordinate inclusion $F$, and twelve kept coordinate columns $J$. The tree incidence has unit triangular blocks. The first diagonal block in Gram elimination for $K$ is $m^2 d'^*d'$, since $Cd'=0$. Also $\det(d'^*d')\le\det L/(m^2)^3$ because adding $m^2 I$ increases that vertex minor's determinant, and the complementary three-dimensional Schur complement of $L$ is at least $m^2 I$ by minimization. The next diagonal block is $A_H+m^2 F^*\Pi F$, with $\Pi$ the orthogonal projection off the based gradients. Its determinant is at most $e\,\det A_H$ by $\log(1+x)\le x$ and (3), since
\[
 m^2\operatorname{tr} A_H^{-1}
 \le m^2(9n^4)(40n^4)^2=1 .
\]
The last Schur complement is at most $25I$ on its twelve coordinates because four terms per plaquette and six faces per edge give $\|C\|^2\le24$, and $m^2\le1$. Comparing the product of the three blocks with $\det K$ gives
\[
 \det A_H\ \ge\ e^{-1}25^{-12}(m^2)^6(\det L)^2
 \ \ge\ e^{-1}25^{-12}(m^2)^{12}P^6 .
\]
Since $\det A_I=V^{-3}P^6$, taking inverse square roots proves (4). In particular the constants are uniform at central tuples, where the dimension of the unrestricted kernel changes.

**Upper bound for (1).** Set $t=\beta^{-9/20}$ and $\eta=n^{-2}$. First work on $E(U)\le t^2$. Here $q\le\sqrt2\,t$, and (2) gives unique free-link logarithms $U_e=\exp X_e B_e(h)$ with $\|X\|_\infty\le C n^2t$ and $\|X\|_2\le C n^4t$. Take $C_0$ large enough that the chords are below one, where each angle is at most twice its chord. With $h_i=(a_i,u_i)$, the winding bound gives $\max_{i<j}|u_i\times u_j|\le nt/\sqrt2$. There is a commuting $H$ within $C(nt)^{1/2}$ in maximum chord distance of $h$. To see this, put $d=\max|u_i\times u_j|$. If $d=0$, take $H=h$. If the largest $|u_i|$ is at most $\sqrt d$, take the nearest central quaternion in each coordinate. Otherwise choose the axis of the largest vector. Each perpendicular part has length at most $\sqrt d$. Project each quaternion onto the real-axis two-plane spanned by $1$ and that imaginary axis and normalize it. The projection has length at least $\sqrt{1-d}$, the change is at most $2\sqrt d$, and the resulting four quaternions commute.

Write $b=(B_p(h)-1)_p$ and $\mathcal F(U)=(U_p-1)_p$ in ambient Euclidean quaternion coordinates. Uniformly for any such pair $h,H$,
\[
 \|\mathcal F(U)-b-D_H X\|_2
 \le C\big(\max_i|h_i-H_i|+\|X\|_\infty\big)\|X\|_2 . \tag{5}
\]
For each plaquette differentiate its product of four unit factors along $U_e(v)=\exp(vX_e)B_e(h)$. The second derivative is bounded by $(\sum_{e\in\partial p}|X_e|)^2$, also for inverse links. The change in the first derivative between $h$ and $H$ is bounded by $C\max_i|h_i-H_i|\sum_{e\in\partial p}|X_e|$ by telescoping the four products. Squaring and summing uses only the fixed incidence counts. This proves (5) with an absolute constant. It also proves (5) for arbitrary $X$ in the small chart without any small-action assumption.

We have $\|b\|_2=\sqrt{2n^2W(h)}\le\sqrt2 n^2t$, $\|b+D_H X\|_2\le C n^4t$, and the right side of (5) is at most $C n^6t^{3/2}$. Subtract squared norms, using also $\|\mathcal F(U)\|_2\le\sqrt2\,t$. The error in $\beta E(U)$ compared with $\tfrac{\beta}{2}\|b+D_H X\|_2^2$ is at most $C n^{10}\beta t^{5/2}=C n^{10}\beta^{-1/8}\le1$ after increasing $C_0$.

Reserve the fraction $\eta$ of $\beta E$ for $W(h)$ and apply (5) to the remaining fraction as just estimated. At fixed $h$ with a nonempty small-action fibre, $H$ may be chosen using $h$ alone. The Haar density is at most $\rho_0^M$. Extend the $X$ integral to $\mathbb R^{9(V-1)}$. Completing the square for $\|b+D_H X\|^2$ leaves a nonnegative squared residual, so the shifted integral is bounded by the centred one. Write $r=9(V-1)$ and $G_I=\rho_0^M(2\pi/\beta)^{r/2}(\det A_I)^{-1/2}$. By (4) the small-action contribution is at most
\[
 C\,n^{66}(1-\eta)^{-r/2}G_I\, J_+(\beta/n^4).
\]
The width factor costs at most $C n^2$ in the log. The ratio $J_+(\beta/n^4)/J_+(\beta n^2)$ is at most $C n^{18}$ by the third check. In the ratio of the two estimates, the logarithmic factor is at most one and the cubic factor is at most $(n^6)^3$. The complementary Haar integral is at most $e^{-\beta t^2}=e^{-\beta^{1/10}}$. Meanwhile $Z^G=G_I J_+(\beta n^2)\ge e^{-C n^4\log\beta}$ by $\lambda_k\le16$, the formula for $\det A_I$, and the winding lower bound. With $x=\log\beta\ge C_0n^2$, $e^{x/10}$ dominates $C n^4x$ uniformly after increasing $C_0$ (use $n^4x\le x^3$ for $C_0\ge1$). This proves $\log Z-\log Z^G\le K_+ n^2$ on the full half-line.

**Lower bound for (1).** Integrate over all four $h_i$ with positive real part and $|u_i|\le\delta=\beta^{-1/8}$, and over $\|D_I X\|_2^2\le 2r/\beta$. By (2) differentiated at the identity, $\|X\|_\infty\le C n^4/\sqrt\beta$, and (3) gives $\|X\|_2\le C n^6/\sqrt\beta$. The coordinates lie inside the injective exponential chart, with product Haar density at least $e^{-1}\rho_0^M$ after increasing $C_0$, since $2\log(\sin|X_e|/|X_e|)\ge-C|X_e|^2$ for $|X_e|\le1$. Apply (5) with $H=I$ and use (3) to bound its error by $C n^4(\delta+n^4/\sqrt\beta)\|D_I X\|_2\le\eta\|D_I X\|_2$. The elementary squared-norm inequality with parameter $\eta$ now gives the pointwise upper bound
\[
 E(U)\le (1+\eta^{-1})n^2 W(h)+\tfrac12(1+\eta)^3\|D_I X\|_2^2 .
\]
In the centred Gaussian with this new precision, the mean of $\|D_I X\|_2^2$ is $r/[\beta(1+\eta)^3]$. Markov's inequality retains at least half its mass on the specified ellipsoid. Thus
\[
 Z\ge \tfrac12e^{-1}(1+\eta)^{-3r/2}G_I\,J_{\rm cap}(s'),\qquad
 s'=\beta n^2(1+n^2),
\]
where $J_{\rm cap}$ restricts the four windings as above. To retain the logarithm, use the radial lower bound of the third check for $(s')^{-1/4}\le r_{\max}\le\delta\le1/2$. Selecting the positive scalar branch costs exactly $2^{-4}$ in those radial measures. The integrand on that interval is at least $c(s')^{-3}/r_{\max}$, and $\log(\delta(s')^{1/4})\ge(\log\beta)/8$. Hence $J_{\rm cap}(s')\ge c(s')^{-3}\log\beta\ge c' n^{-6}J_+(\beta n^2)$, since $s'/(\beta n^2)=1+n^2\le2n^2$ and $\log(2+\beta n^2)\le C\log\beta$. The Gaussian width costs at most $3r\eta/2=O(n^2)$ in the log. This proves $\log Z-\log Z^G\ge-K_-n^2$.

A single $C_0$ works throughout. For each of the finitely many smallness conditions $A n^j\beta^{-\epsilon}\le1$, take $C_0$ larger than $\sup_{n\ge3}(\log^+A+j\log n)/(\epsilon n^2)$, which is finite, and large enough for the tail inequality. The two absolute constants $K_\pm$ can then be fixed and $K_E=\max(K_+,K_-)$. This completes the comparison at its original quantifiers. Together with the fourth check it proves the *unconditional* inequality $\Phi_\beta(n)\ge1$ on $\beta\ge e^{C_*n^2}$. The new part is the uniform estimate for full, untwisted Wilson masses. Neither the guide eigenvalue nor an entrywise inverse bound is a premise.

## What the negative result tests

**PROVED scope.** Lines 188–194 identify a loss in a particular upper estimate. If one pays the full inverse spectral norm, assumes its guide size $O(n^4)$, and uses $\|L\|_2\le C n|\alpha|^2$ with $|\alpha|\le K(\beta n^2)^{-1/4}$, the available majorant is $O(n^4)$ after multiplication by $\beta$. An upper majorant above budget is no lower bound on the cost. The spectral scaling in line 190 was numerical. For an affine curl $b+DX$, orthogonal projection gives the recovered squared norm $\|P_{\operatorname{im}D} b\|^2$ and the residual squared norm $\|(I-P_{\operatorname{im}D})b\|^2$. The scale $r_{\max}=O(s^{-1/4})$ in lines 188–192 contributes only $O(s^{-3})$. The radial interval above it supplies the additional logarithm. A small-coupling fluctuation estimate on one ball alone would miss this logarithm. Equation (1) supplies the comparison. The Maxwell and massive-scalar examples at lines 13 and 204 concern their own Gaussian measures. In the noncompact massless case the gauge and harmonic coordinates need a prescribed normalization for the integral to be finite.

**Family data CITED. Scale comparison PROVED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, use this Haar/plaquette normalization in their outline, lines 238–271. Their conditional first-passage bounds (outline 20781–20805, RF24–25, and CA-I 3636–3660) concern the depth versus the bare coupling. Neither excerpt is a Wilson mass comparison. The local release definition uses the calibrated $\beta_k$, one fixed $r\ge1$, $n=rL^k$, and infinitely many passing $k$ (GapChain/SeedStatement.lean, 24–37, in ym4d-cmteu-kernel-seed, and lean/gapchain/GapChain/Stage0.lean, 151 and 298–309). The committee specifies the logarithmic bare law $\beta/\log(1/a)\to11/(3\pi^2)$ on the two trajectory families (CRUX_STATEMENTS.txt, 29–41). On the aligned SA sides $\log\beta_k=O(\log k)$ while $n^2=r^2 L^{2k}$. Thus the new lower bound does not test their calibrated entrance. The chunk and obligation indices locate these passages at 31a47c543775. [Wilson normalization](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L238-L271), [outline first passage](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20781-L20805), [complete account, Part I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L3636-L3660).

October admits an important qualification to row 2418 lines 178 and 202. Its full-trace premise fixes a witness, refinement and a physical upper side $r>0$ before taking cofinally many periods and, at each, arbitrarily fine good meshes. **The premise allows a choice of side** $3\le D\le\min(r/a_N,X_{N,P})$ at the actual $\beta_{N,P}$ (cmteh-thermalport-astra62.md, 7, and cmtev-skeleton-r1.md, 90). On any such mesh, (1) and the fourth check exclude as witnesses exactly the range tested by the theorem, $3\le D\le\sqrt{\log\beta_{N,P}/C_*}$, intersected with those admissible sides. Here “exclude” means the mathematical incompatibility of $\Phi\ge1$ and $\Phi\le1/100$, subject to the adverse-use rule below. This gives a necessary lower bound on any possible witness side. Every fixed $D$ is eventually in the excluded range along a diverging bare coupling. Sides comparable to a fixed positive physical length times $a_N^{-1}$ lie far above this range on the stated logarithmic trajectory. The October existential, the aligned SA seed, and the neutral trace each stay open. Equality of leading slopes provides no transfer of phases, couplings at a given cutoff, or estimates between traces.

**Credit under contract r8, 0.2–0.3, and FINISH rules 13(d) and 14.** Row 2418 earns 0.2(b) credit for its correct finite-lattice/model statements and the corrected conditional implication. Existing results are credited to rows 1143 and 1145. Row 2418 itself supplied neither its new comparison input nor a strict weakening of a physical entrance. This check supplies that input by a written proof for the off-trajectory implication. The proved-input branch of 13(d) is met for that implication if recorded as a reduction to its comparison. Its conclusion is a finite-volume lower bound, in the opposite direction to the desired small defect. The bound and its precise falsifying consequence fall under 0.2(b),(d). There is no replacement or discharge of the physical seed, no positive physical gap, no MS1–MS6, and no larger range for either yardstick inequality (0.3(a),(b),(c),(g)). “No mass gap” at row 2418 line 208 would be false as a description of what was shown if read as a proof of gaplessness.

Under FINISH 13(g), the large inverse-norm upper bound is a K3 failure of that estimate. The erroneous equality at line 172 is a repaired K2 step. A K1 counterexample to a small-defect assertion requires a pair in the assertion’s own domain.

This is one independent provider's check of xAI's text. The proof of (1) first written here has OpenAI authorship and awaits its own independent check. An adverse use needs the exact pinned test and scope, two highest-effort providers other than its author under FINISH 14(b), and the rule 12(g) check for steering. Until those requirements are met, the adverse decision is deferred and existing credit stands. A targeted search for a row-2418 or row-2421 rejection in the pinned test registries found none. No contract defect or prior rejection to redo was established. A decision actually made using a wrong test is reopened and redone under the corrected test under 14(d).

## Lean 4.36.0 replay

**CHECKED by the local Lean 4.36.0 kernel.** The file is [Crux2421.lean](</Volumes/SANDISK SSD/lean-replay/r2421/Crux2421.lean>) (SHA-256 59af26952510f3dde9184cf207c1698282f223c14cb978561c6e66ec1001e5ce). The [verbatim log](</Volumes/SANDISK SSD/lean-replay/r2421/lean.log>) has SHA-256 ba602812c64ea30ab4000191a8521e743bce7f11621c1e76ab23399db8ccfa83. The final run started at 67 percent free memory and exited zero with one thread and a 4000 MB cap. The source uses plain decide and proof terms. The trusted base is the Lean kernel and the axioms printed for each theorem below. The checked source has no admitted theorem, added axiom, native decision procedure, or dependency on a compiled evaluator's arithmetic.

The kernel checks the affine count coefficients, determinant powers, angular and radial integer factors, shell coefficients, defect coefficients with denominators cleared, regulator powers, and localization exponents. It also checks an independent finite instance using the **actual plaquette curl** at $n=2$. There are 96 oriented positive plaquettes and 45 free links per colour. The four-bit momenta have weights $0,1,2,3,4$ with multiplicities $1,4,6,4,1$. Thus $P=4^4\,8^6\,12^4\,16$. For the direct check, an untrusted generator produced 45 integer columns. Lean checks that their free-link restrictions form an upper triangular matrix $X$ with positive specified diagonal and zeros on every fixed link. For each column $v$, the checker computes the Gram action independently as $\sum_{j\ne i}(F_{ij}(x)-F_{ij}(x-e_j))$ on link $(x,i)$. It checks every upper-zero and every diagonal entry of $AX$. The two triangular determinant products obey $16\prod\operatorname{diag}(AX)=P^2\prod\operatorname{diag}(X)$. Determinant multiplicativity now gives $\det A=P^2/16=2^{72}3^8$, in agreement with the general proof. The matrix certificate uses the data of this cube only. The file also states the comparison and the conditional theorem as predicates parameterized by the two log masses and real operations. Its last theorem checks the order implication from the defect lower bound to failure of the entrance at that same pair. The Gaussian integration and the uniform Wilson comparison are written proofs.

A monolithic fraction-free determinant exceeded the 4000 MB kernel limit. The final certificate is checked in groups of five columns. Failed setup and memory-limited attempts are preserved separately in the replay directory. The successful checker's complete output follows.

```text
'R2421.rankCoefficients' does not depend on any axioms
'R2421.determinantExponents' does not depend on any axioms
'R2421.angularAndRadialCounts' does not depend on any axioms
'R2421.shellCoefficients' does not depend on any axioms
'R2421.defectCoefficients' does not depend on any axioms
'R2421.flatDeterminantCounts' does not depend on any axioms
'R2421.localizationPowers' does not depend on any axioms
'R2421.smallCubeCounts' does not depend on any axioms
'R2421.edgeOrder' depends on axioms: [propext, Quot.sound]
'R2421.frequencyCounts' does not depend on any axioms
'R2421.columns0To4' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2421.columns5To9' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2421.columns10To14' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2421.columns15To19' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2421.columns20To24' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2421.columns25To29' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2421.columns30To34' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2421.columns35To39' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2421.columns40To44' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2421.smallCubeDeterminant' does not depend on any axioms
'R2421.excludesOnTestedPairs' does not depend on any axioms
```

RESULT: All four row-2418 conclusions HOLD at their stated mathematical scope, with the conditional proof repaired at lines 172–174 and its threshold enlarged for the doubled side. The formerly FAILED comparison is PROVED here by hand for all $n\ge3$, $\beta\ge e^{C_0n^2}$. Consequently the full untwisted Wilson defect is at least one for $\beta\ge e^{C_*n^2}$. The inverse-norm estimate lost two powers of $n$ against the required bound. The first unproved physical step is a calibrated small-defect entrance on the required SA cutoffs or October period-by-period meshes. This earns finite-lattice credit, with independent review of the new proof outstanding, and establishes no mass gap or endpoint advance.
