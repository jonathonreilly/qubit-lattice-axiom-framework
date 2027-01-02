# Repo search

FINISH 1777, lane commit `a58ab999a`. The target prior file is absent. The lead’s November 8 digest searched main and PRs 10114, 10133, 10134 and 10141 for fixed-rank construction steps. Row 1744 reports the later weak-branch search. I searched the same refs outside this lane for planar loop selection and a semicircular plaquette limit. On main `8b11ae2bb`, `docs/BETA6_PLAQUETTE_CLOSURE_NOTE_2026-05-29.md`, line 347, leaves the coupled resolvent in dimension above two open. The finite-volume crossover discussed there and `research/mass-gap/library/prior/gap-tests-lit.md`, lines 40–45, concern finite ranks. On PR 10114, `.claude/science/toe-ruleset-20261021/agents/ym4d-existence/EXISTENCE.md`, lines 1371–1389, uses Chatterjee’s fixed-rank box free energy. These hits give no boundary-uniform planar selection theorem. The open registry has no competing owner. [Lead digest](prior/repo-search-2026-11-08.md) · [PS ladder](ladders/PS.md)

**CITED.** Row 1720 already gives real, nonnegative plaquette means for translation-invariant Wilson limits by a block displacement. Row 1765, Theorem 1, supplies the full two-dimensional winding family. Check 1776, item 2, completes the rotation argument and identifies the Gross–Witten member. Row 1744, (9)–(11), gives configuration-wise concentration of the equation defects. Its tilted four-dimensional construction still needs zero leakage. The restricted criterion in row 1765, Theorem 4, also remains conditional. [Row 1720](gap-largen-gpu-build-astra62.md) · [Row 1765](gap-largen-ps8w-neon.md) · [Check 1776](gap-largen-ps8w-neon-check-opus.md) · [Row 1744](gap-largen-ps8weak-astra62.md)

**CITED.** The PR 10114 note in the sibling directory `ym4d-proof/MASS_GAP_LOCAL_BLOCK_ASTRA.md`, lines 106–149, uses positive one-link convolution to lower-bound a centered one-step correlation at fixed rank. The transfer estimate below uses the same character diagonalization for a different observable. Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, prove fixed-rank DLR subsequence existence in outline lines 442–469. CA-I lines 80–84 allow the blocking scale to depend on rank. Their outline and CA-I indexes yielded no planar selection theorem. [Pinned outline](https://raw.githubusercontent.com/ethanwsussman/Yang--Mills-LLM-experiment/31a47c543775/YM4_sketch_500.tex) · [Pinned complete account I](https://raw.githubusercontent.com/ethanwsussman/Yang--Mills-LLM-experiment/31a47c543775/theorem_0_complete_account_raw_I.tex) · [Outline index](sa-index/chunk-01.md) · [Obligations](sa-index/obligations.md)

## Result and plan

**PROVED on the plane.** A finite change of link phases excludes every nonzero winding parameter. A stronger test (V), built from finite Wilson integrals with arbitrary boundary links, fixes every loop to its Gross–Witten value. Continuity from the strong side admits a tilted branch even if all algebraic weak-coupling coefficients agree.

**Four-dimensional uniqueness at fixed finite coupling remains OPEN.** For each $\beta\ge2$, (8) identifies the largest and smallest selected values of any loop component. The plaquette spectrum excludes an arc about $-1$ throughout this interval on periodic samples and on every homogeneous selected solution. In the periodic theory (20) fixes the coefficient of $1/\beta$ for every loop as $\beta\to\infty$. Equality of the two local slopes in (8) at fixed $\beta$ remains undecided. These are author proofs and reductions in research text. They grant no status.

1. Check ownership, prior results, and the indexed Sussman–Alpoge source ranges.
2. State a condition inherited by the Wilson Gibbs limit. Test it on the full two-dimensional family and on its U(1) twin.
3. Test uniqueness on the weak branch on the four-dimensional lattice. Record the proof, counterexample, or precise open step.
4. Trace the result to PS, LD, and THM-T, with explicit assumptions and evidence labels.

## A local selection condition

Fix the lattice, its positive coordinate plaquettes and $\beta>0$. The finite action is $N^2\beta\sum_p\operatorname{Re}\operatorname{tr}U_p$, with $\operatorname{tr}=\operatorname{Tr}/N$. Use (P) and (C) with the signed cuts and the $\beta/(2n_e)$ factor of row 1744. All solutions below are normalized positive tracial **loop functions**. Give each positive link a scalar phase $a_e$, equal to one off a finite set. Give the inverse link the inverse phase. Let $a_p$ be their oriented product around $p$. A state passes the following test for every such choice of phases.

$$
 D_a(w):=\beta\sum_{p:a_p\ne1}\operatorname{Re}\big[(a_p-1)w(p)\big]\le0. \tag{S}
$$

(S) says that a finite change of link phases cannot raise the Wilson action evaluated on the plaquette means. It makes sense for an inhomogeneous state. It contains no reference value for a loop. Infinitesimal changes recover the centre equation. Finite changes cost information that its derivative loses.

**PROVED.** (S) holds almost surely in every subsequential law of empirical Wilson traces on exhausting boxes as $N\to\infty$, with arbitrary fixed exterior. It holds for their means as well. More precisely, let $q$ count all faces touching the support of $a$. On any box with those links integrated and their full stars present,

$$
 \Pr\{D_a(w_U)>u\}\le
 \exp\{-N^2(u-4\pi\beta q/N)\},\qquad u>0. \tag{1}
$$

For $U(N)$ the error is zero. Multiplication of the integrated links by prescribed central phases preserves product Haar measure. The action change is exactly $N^2D_a(w_U)$, so its exponential has mean one. In $SU(N)$ use the nearest $N$th root of unity at each link. The total angular error around one face is at most $4\pi/N$. The bound $|w_U(p)|\le1$ gives (1) by Markov's inequality. At fixed finite support pass to the limit for the open set $D_a>u$, then let rational $u$ decrease to zero. A countable dense set of angles for each finite support suffices by continuity. Affineness gives the claim for means. Row 1744 gives (P),(C) almost surely for the same empirical limits. A limit of the *means* needs factorization or a separate proof to satisfy (P). [Row 1744, equation (9) and the fixed-coupling test](gap-largen-ps8weak-astra62.md)

**U(1) twin, PROVED.** Put $N=1$, $w_U(p)=e^{i\theta_p}$ and use arbitrary angles in the Haar change. The exact exponential identity and the mean inequality hold with speed one and zero rounding error. A sample phase still fluctuates at finite coupling. The almost-sure conclusion in a growing-rank limit has no rank-one version.

## Selection on the plane

**PROVED.** On the full family in row 1765, (S) selects exactly $w_0$ for every $\beta>1$, endpoints included. In fact, for *any* homogeneous plaquette value $z$ in a coordinate plane of $\mathbb Z^d$, (S) forces $z\in[0,1]$. Use the finite block displacement of row 1720. On $\nu$-links inside a cube of side $R$, set $a_{x,\nu}=e^{i t x_\mu}$ with $\mu<\nu$. All other links have phase one. In the cube the $\mu\nu$-faces have phase $e^{it}$ and the other faces have phase one. At most $O_d(R^{d-1})$ faces cost at most $2\beta$ each at the boundary. Divide by the number $R^2(R+1)^{d-2}$ of interior faces of that orientation and send $R$ to infinity. This gives $\operatorname{Re}(e^{it}z)\le\operatorname{Re}z$ for all $t$. Conversely, nonnegative real plaquette values satisfy every test (S) term by term. [Row 1720, bulk flux test](gap-largen-gpu-build-astra62.md)

In row 1765 the imaginary part is $s(\phi)=\sin\phi\,[1-1/(\beta\cos\phi)]$. On $|\phi|\le\arccos(\beta^{-1/3})$, $\beta\cos\phi\ge\beta^{2/3}>1$. Thus $s(\phi)$ vanishes exactly at zero. There $w_0(p)=1-1/(2\beta)>0$. At any other member the best phase gives an action gain per interior face of $\beta(|z|-\operatorname{Re}z)\ge\beta(\operatorname{Im}z)^2/2>0$. The identity $|z|^2-(\operatorname{Re}z)^2=(\operatorname{Im}z)^2$ and $|z|\le1$ give the bound. This proof uses the previously constructed family and its checked identification of $w_0$ with the free-plaquette Gross–Witten field. [Row 1765, Theorem 1](gap-largen-ps8w-neon.md) · [Check 1776, item 2](gap-largen-ps8w-neon-check-opus.md)

**U(1) twin, PROVED.** The block calculation has the same sign and size for the complex mean of $e^{i\theta_p}$. On a free two-dimensional box, fixing the axial tree turns the Wilson measure into independent angles of density proportional to $e^{\beta\cos\theta}$. Its sine mean is zero. The cosine mean is positive by pairing opposite cosines in the integral. A law with a homogeneous nonzero sine mean fails the same finite displacement test. The free-product winding family and its $N=\infty$ recursion are specific to the planar model.

**PROVED counterexample to selection by continuity.** Even continuity from the strong side *and* agreement to every algebraic order at weak coupling leave a tilted branch on the plane. Use the physical solution for $\beta\le1$. For $\beta>1$ use row 1765 with

$$
 \phi(\beta)=\tfrac12\arccos(\beta^{-1/3})
       \exp[-\beta-(\beta-1)^{-2}].
$$

It lies strictly inside the allowed interval and has positive sine mean. For any fixed loop $l$, $|w_{\phi(\beta)}(l)-w_0(l)|\le C_l|\phi(\beta)|$. Indeed $W_1=\cos\phi+(\tan^2\phi-1)/(2\beta)+i s(\phi)$, and (T1.2) in row 1765 expresses $W_{k+1}$ as a polynomial in $\beta^{-1},s,W_1,\ldots,W_k$ with bounded coefficients for $\beta\ge1$. Induction on $k$, using $|W_k|\le1$, gives the stated Lipschitz bound on each one-face moment. A fixed free-product word is a polynomial in finitely many such moments and their conjugates, by the centered-word rule. The physical weak and strong values join at $\beta=1$ by the same one-matrix recursion and their common $W_1=1/2$. The difference on this branch decays faster than any power of $\beta-1$ at the join and of $1/\beta$ at infinity. Every finite $\beta>1$ still violates (S). This also shows why a perturbative determination of all fixed-loop coefficients could not by itself decide selection. [Row 1765, Proposition 1A](gap-largen-ps8w-neon.md) · [Row 1722, Theorem U1](gap-largen-ps7-fable.md)

**U(1) twin.** Rotate each independent scalar face by this same $\phi(\beta)$. The mean of a loop picks up $e^{i\phi(\beta)A(l)}$, with $A(l)$ its signed area in plaquettes, so both endpoint estimates still hold. The rotated law has a nonzero sine mean and changes the one-angle Wilson integration-by-parts identity. Exact coexistence along the continuous branch above uses the planar equations.

## A single plaquette on the four-dimensional torus

**PROVED.** On an even periodic torus of side at least four, for $G=SU(N)$ or $U(N)$, every plaquette $p$, every $\beta>0$ and every real $t$,

$$
 \mathbb E_\beta e^{t\operatorname{Im}\operatorname{Tr}U_p}
 \le \exp\{N^2(\sqrt{\beta^2+t^2/N^2}-\beta)\}
 \le e^{t^2/(2\beta)}. \tag{2}
$$

In particular the *unnormalized* imaginary trace has a Gaussian bound from zero, also in $SU(N)$. Row 1734, V2 and check 1742, already control a twist by any allowed centre element on this torus. Their $SU(N)$ tilt estimate uses a discrete angle. The argument below permits every angle in the **coupling**, without multiplying an $SU(N)$ link by that phase. [Row 1734, §§3.4–3.5](gap-largen-vort-fable.md) · [Check 1742, V2b](gap-largen-vort-fable-check-astra62.md)

Delete the action of $p$ and let $K(dW)$ be the resulting unnormalized marginal of $W=U_p$. For every finite-dimensional unitary representation $\rho$ of $G$,

$$
 \int\chi_\rho(W)K(dW)\ \ge 0. \tag{3}
$$

**CITED for $U(N)$**, row 1765, Proposition 5A, checked in item 7 of row 1776. For $SU(N)$ the same proof applies. Cut through $p$ and the opposite parallel mirror. At $p$ insert $\chi_\rho$. Expand each other crossing weight in tensor characters with nonnegative coefficients. For a fixed choice of representations the two half-integrals are conjugate vectors in the tensor product of the boundary representation spaces. At a crossing link, its Haar integral is the orthogonal projection onto the invariant subspace. The resulting term is the squared norm of the projected half-vector. The expansion is absolutely integrable, since characters are bounded by dimension and their dimension-weighted exponential series sums at the identity. The argument uses compact-group Haar measure on either group. Sussman and Alpoge, with Claude and Codex as authors of their text, give the corresponding $SU(2)$ crossing Gram series and Haar projection at outline lines 2773–2795 and 2834–2860. [Row 1765, §6.1](gap-largen-ps8w-neon.md) · [Outline index, chunk 03](sa-index/chunk-03.md)

Write $F(h)=\int e^{N\operatorname{Re}(h\operatorname{Tr}W)}K(dW)$, for complex $h$. Its $(m,n)$ term is

$$
 \frac{(Nh/2)^m(N\bar h/2)^n}{m!n!}
 \int(\operatorname{Tr}W)^m(\overline{\operatorname{Tr}W})^n K(dW).
$$

The integral is nonnegative by (3) for the tensor product of $m$ defining and $n$ dual representations. Therefore $F(h)\le F(|h|)$. This holds even if the phase of $h$ is outside the centre. Take $h=\beta-it/N$. Since $\operatorname{Re}\operatorname{tr}W\le1$, $F(|h|)/F(\beta)\le\exp[N^2(|h|-\beta)]$. This proves (2). Chernoff with both signs gives $\Pr(|\operatorname{Im}\operatorname{tr}U_p|>u)\le2e^{-N^2\beta u^2/2}$.

**PROVED.** The same coefficients give a lower bound for the real trace in every empirical periodic limit. Let $z_{G,N}(\beta)=\int_G e^{N\beta\operatorname{Re}\operatorname{Tr}W}dW$ with normalized Haar measure. In the character expansion at $h=\beta$, keep just the trivial irreducible representation, counting its multiplicity in each tensor product. Its coefficient is $z_{G,N}(\beta)$ by Haar projection. All other terms integrated against $K$ are nonnegative. Hence $F(\beta)\ge z_{G,N}(\beta) F(0)$, and

$$
 \Pr\left\{\operatorname{Re}\operatorname{tr}U_p<
       \frac{\log z_{G,N}(\beta)}{N^2\beta}-u\right\}
 \le e^{-N^2\beta u}. \tag{4}
$$

This follows by applying Markov's inequality to the negative real exponential, whose mean is $F(0)/F(\beta)$. In $U(N)$ the one-matrix pressure for $\beta\ge1$ is $p_1(\beta)=\beta-\tfrac12\log\beta-\tfrac34$ (Gross and Witten in the convention of row 1765, §3, step 1). The same limit holds for $SU(N)$. Indeed Haar $U(N)$ is the product of an independent Haar $SU(N)$ matrix and a scalar phase uniform on one interval of length $2\pi/N$ centred at zero. The action per $N^2$ changes by at most $\pi\beta/N$ under this multiplication. Thus on the four-dimensional even tori, for every $\beta\ge2$, every limiting sample satisfies simultaneously on all fixed plaquettes

$$
 \operatorname{Im}w(p)=0,\qquad
 1-\frac{\frac12\log\beta+\frac34}{\beta}
 \le \operatorname{Re}w(p)\le1. \tag{5}
$$

Countably many plaquettes suffice. This statement is sitewise and needs no translation invariance of a sample or concentration about an assumed common field. At $\beta=2$ the lower endpoint is $(5-2\log2)/8$. The two tails concern the ordinary periodic law. Fixed arbitrary exteriors still have the finite tests (1). [Gross and Witten, Phys. Rev. D 21 (1980), 446–453](https://doi.org/10.1103/PhysRevD.21.446) · [Normalization check](prior/gap-largen-lc-lit-luna.md)

**U(1) twin, PROVED.** In (3) take the characters $e^{ik\theta}$. The tensor coefficient is the Fourier coefficient of order $m-n$ and is nonnegative by the same reflection. Equations (2) and (4) hold with $N=1$, $\operatorname{Im}\operatorname{Tr}W=\sin\theta$, and $z_{1,1}=\int e^{\beta\cos\theta}d\theta/(2\pi)$. They bound a probability at speed one. The rank limit in (5) is absent. All these estimates hold for $U(N)$ as well as $SU(N)$.

## Two four-dimensional uniqueness tests

**PROVED.** A probabilistic mixture of two distinct exact loop functions cannot supply another solution by averaging their loop values. This rules out the proposed repair of a pair of opposite flux states by equal mixing. More generally, let $\mathcal W$ be a random exact solution and $\bar w=\mathbb E\mathcal W$. If $\bar w$ satisfies (P), each loop value of $\mathcal W$ is almost surely constant.

Fix a closed loop $l$. Transport it by a fixed path to the base of a remote plaquette $q$ so that the transported loop $b$ avoids a marked edge $e$ of $q$. Choose the path to avoid $e$. Then $w(b)=w(l)$ for every tracial loop function. At $e$ the loop $q b q^{-1}b^{-1}$ has two visits with opposite signs. Its cuts give $q b q^{-1}$ and $b^{-1}$. Thus the split term in its normalized (P) row is $-|w(l)|^2$. The parent and all deformations are linear in $w$. Subtract the expected row from the row at $\bar w$. The residual is exactly $\mathbb E|\mathcal W(l)|^2-|\mathbb E\mathcal W(l)|^2$. If both rows vanish, so does the variance. Apply this to the countable family of loops. For the equal mixture of $w_\phi,w_{-\phi}$, taking $l=p$ gives the explicit residual $s(\phi)^2$. This uses row 1744’s commutator cut with an arbitrary test loop. It also explains why convergence of symmetry-invariant means cannot establish a common solution on its own.

**U(1) twin, PROVED.** The variance identity for complex numbers is unchanged. For scalar links the commutator holonomy is always one. Finite-rank integration by parts averages the *product* of the two scalar cut traces. Replacing it by a product of the means discards exactly that covariance. The conclusion about solutions uses the factorized planar equation.

**PROVED.** Even with real positive plaquettes arbitrarily close to one, the negative Wilson action need not be convex along product geodesics. This addresses the weak-side convexity route of row 1717, §6.4, and row 1765, Proposition 5B, whose Hessian formula was checked but whose convexity consequence was left ARGUED. On any four-torus put the same links at every site. In the first two directions use

$$
 U_1(t)=e^{i(r+t)\sigma_1},\qquad U_2(t)=e^{i(r-t)\sigma_2},\qquad U_3=U_4=I,
$$

where $\sigma_1,\sigma_2$ are Pauli matrices and $0<r<\pi/8$. Use repeated identical blocks for any even $N$. The path is a product geodesic, also on the temporal-gauge slice. The $12$-plaquette is a commutator. Conjugation by the first matrix rotates $\sigma_2$ so its normalized trace pairing with $\sigma_2$ becomes $\cos(2(r+t))$. Multiplying by the inverse second link gives $\operatorname{tr}U_{12}=1-2\sin^2(r+t)\sin^2(r-t)$. All other faces equal $I$. The deficit per $12$-face is $2(\sin^2 r-\sin^2 t)^2$. Its second derivative at zero is $-8\sin^2r$. The negative action has this curvature times $N^2\beta$ times the number of $12$-faces. All traces stay real positive for small $t$ and pass (S). Taking $r$ small puts the spectra arbitrarily close to one. These are test configurations for convexity. Their commuting $12$- and $34$-plaquettes violate row 1744, (6), so they cannot refute selected uniqueness. [Row 1717](gap-largen-ld-build-fable.md) · [Check 1776, item 7](gap-largen-ps8w-neon-check-opus.md)

**U(1) twin, PROVED.** Constant scalar links commute, so the same path has zero deficit for all $t$. For varying scalar links the Hessian of the negative action along angle velocities $X$ is $\beta\sum_p\cos\theta_p\,(dX)_p^2$, which is nonnegative on the small arc. The negative direction above requires noncommuting colors. It works both in $SU(N)$ and $U(N)$ and uses only two of the four directions.

## A variational selector for all loop values

The following stronger condition uses only finite Wilson integrals. It permits a test of full uniqueness beyond the one-parameter family. Fix $G_N=SU(N)$, or fix $G_N=U(N)$ throughout. Write $A(w)=\operatorname{Re}\sum_{j=1}^k c_j w(l_j)$ for any finite list of placed loops. Place the list inside a growing lattice cube $B_R$. Integrate the interior links and fix all perimeter links to $b$ (in any dimension these are the links on the boundary). Constants from the exterior cancel. For $t\in\mathbb R$ put

$$
 H_R(t,A)=\limsup_{N\to\infty}\ \sup_b\ \frac1{N^2}
 \log \mathbb E_{B_R,b}\exp\{t N^2 A(w_U)\},\qquad
 H(t,A)=\lim_{R\to\infty}H_R(t,A).
$$

**Selection (V).** Require $t A(w)\le H(t,A)$ for every such $A,t$. A conditional integral on a larger cube averages conditional integrals on the smaller cube. Thus $H_R$ decreases with $R$. The functions are bounded by $|t|\sum_j|c_j|$ in absolute value. They are convex in $t$, including after the limsup (use the decreasing supremum over tails). They vanish at zero. One can change the cube exhaustion by inclusion. The selector is independent of any candidate value $W_\beta$.

**PROVED.** Every empirical limit of Wilson laws on exhausting boxes or tori passes (V) almost surely, and its means pass (V). Fix $R,t,A$ and $\delta>0$. All large ranks have $N^{-2}\log\sup_b\mathbb E_{B_R,b}e^{tN^2A}\le H_R(t,A)+\delta$. Conditional Markov gives a probability at most $e^{-N^2\delta}$ that $tA(w_U)>H_R(t,A)+2\delta$ in any larger volume. Let $R$ increase and $\delta$ decrease. Rational coefficients, loop lists and rational $t$ give a countable set. Boundedness of traces and the corresponding Lipschitz bound for the log integral extend it to all tests. This proof survives conditioning on any events with probability $\exp[-o(N^2)]$. The change of variables behind (1) gives $H(1,D_a)\le0$, so (V) implies (S).

**PROVED.** The same $H_R$ and $H$ work for $SU(N)$ and $U(N)$. On the fixed cube couple each Haar link as in (4). For a prescribed unitary boundary link use its special-unitary part and a scalar angle of modulus at most $\pi/N$. Changing every link this way changes each normalized plaquette trace by at most $4\pi/N$ and each fixed word by at most its length times $\pi/N$. The two logarithms per $N^2$ in the pressure ratio therefore change by $O_{R,\beta,t,A}(1/N)$, uniformly in the boundary. Every special-unitary boundary is itself unitary. Take the suprema, then the rank limit at fixed $R$. This comparison does not control a connected covariance multiplied by $N^2$.

**U(1) twin, PROVED.** The finite log integral, its convexity, conditional supremum, and the inequality for means by Jensen all hold at $N=1$. A fixed random plaquette in two dimensions has the full-support density $e^{\beta\cos\theta}/(2\pi z_{1,1})$. No growing rank forces a sample value into the tangent bounds of (V). The group comparison uses the shrinking phase interval $[-\pi/N,\pi/N]$. At rank one the special-unitary factor is trivial.

### On $\mathbb Z^2$ the full selected class is a singleton

**PROVED, using the cited one-matrix uniqueness.** For each fixed $\beta>0$, (V) fixes every loop value to that of independent free plaquette unitaries with the Gross–Witten one-matrix law. The term *free* means that the trace of every alternating product of centered elements from successively distinct plaquette algebras is zero. In particular (P)+(C)+(V) has exactly the Gross–Witten master field for $\beta>1$. Here are the boundary and rank estimates in the order in which the limits need them.

**1. Uniform boundary cost.** Let $q(g)=e^{N\beta\operatorname{Re}\operatorname{Tr}g}/z_{G,N}(\beta)$ and let $k_m=q^{*m}$ be the Haar density of the ordered product of $m\ge1$ independent increments. Then

$$
 \log\frac{\max k_m}{\min k_m}\le \frac{2\pi^2\beta N^2}{m}. \tag{6}
$$

Indeed take a maximizer $b_*$ and write any target as $b_*e^{iH}$. One may take $\|H\|_{\rm op}\le\pi$ for $U(N)$ and $\|H\|_{\rm op}\le2\pi$, $\operatorname{Tr}H=0$, for $SU(N)$. For the latter, the sum of the principal angles is $2\pi k$. When $k>0$ subtract $2\pi$ from $k$ positive angles, and use the reverse operation when $k<0$. There are enough angles of the required sign since each has modulus at most $\pi$. On the product fibre $(g_1,\ldots,g_m)$ with product $b_*$, substitute $g_j\mapsto e^{-i(j-1)sH/m}g_j e^{ijsH/m}$. The product becomes $b_*e^{isH}$. Left and right Haar translations of the first $m-1$ free factors preserve the fibre integration. Their weights and that of the last factor change by the same rule $\operatorname{Tr}g_j\mapsto\operatorname{Tr}(g_j e^{isH/m})$. The second derivative of the total action along this path is at least $-N\beta\operatorname{Tr}H^2/m$, since $|\operatorname{Tr}(V H^2)|\le\operatorname{Tr}H^2$ for unitary $V$. The mean first derivative at $s=0$ on the weighted fibre is $(\log k_m(b_*e^{isH}))'|_0=0$. Taylor's inequality and Jensen now give $\log k_m(b_*e^{iH})-\log k_m(b_*)\ge-N\beta\operatorname{Tr}H^2/(2m)$. This proves (6). Row 1746, §4.6, used a product bridge for a central twist in a heat-kernel model. Here the increments have the Wilson density and the bound holds for all boundary holonomies. [Row 1746](gap-largen-lv5-fable.md)

For clarity, on a square fix the tree of all vertical links and one horizontal row through the fixed test region. The unfixed horizontal links $h_{x,y}$ give plaquettes $g_{x,y}=h_{x,y}h_{x,y+1}^*$. Starting from the fixed row, successive Haar translations and inversions give a product of Haar plaquette measures. The Wilson weights make these independent copies of $q$. A fixed local loop list reads just $k$ such plaquettes with $k$ independent of the outer side. The positively oriented perimeter product contains each face variable once with positive orientation. This follows by writing the bottom horizontal links as products up to the tree row, and the reversed top links as products down to it. Cyclic choice of the root only conjugates the perimeter word. Boundary gauge moves identify all fixed perimeter assignments with the same based product, by fixing consecutive perimeter links to one. Hence, for trace observables, fixing the boundary imposes this one product constraint. The identity holds at every boundary value by continuity of the positive densities. After fixing the $k$ face variables read by the loops, move the known factors through the other increments by conjugation, which preserves their central laws. The weight of the remaining constraint is $k_m$ at a group element, with $m$ the number of unused faces. Normalization divides by its average. Thus every local event has its free-product-matrix probability multiplied by at most the ratio in (6). Here the finite matrices are classically independent before imposing the constraint.

**2. Independent matrices at speed $N^2$.** Under the product of $k$ copies of $q$, for each fixed finite loop test $A$ and $\epsilon>0$ there are $c>0,N_0$ such that

$$
 \Pr\{|A(w_U)-A(w_0)|>\epsilon\}\le e^{-cN^2}\quad(N\ge N_0). \tag{7}
$$

We give the moment argument since ordinary convergence would lose the boundary cost in (6). Start with $U(N)$. For a word $M$ of length $h$ in the $k$ matrices and their adjoints, vary one matrix $g$ either by left multiplication or by conjugation. Write its derivative as $\sum A_j T B_j$ for generator $T$, with signs included in $A_j$. Denote the corresponding formal cut by $D M=\sum A_j\otimes B_j$. Left variation gives $Dg=1\otimes g$, $Dg^*=-g^*\otimes1$. Conjugation gives $Da=1\otimes a-a\otimes1$ on the whole single-matrix algebra. Both vanish on the other generators. Write $\tau=\operatorname{tr}$ at this rank. The residuals are

$$
 R_L=(\tau\otimes\tau)DM-\tfrac\beta2\tau((g^*-g)M),
 \qquad R_C=(\tau\otimes\tau)DM
$$

for their respective variations. Each real or imaginary component $R$ satisfies $\Pr(|R|>v)\le2\exp[-N^2v^2/(2C_h)]$, where $C_h=1+4h^2+2\beta(h+1)$. To see this, take a real orthonormal basis $T_a$ of skew-Hermitian matrices for $-\operatorname{Tr}(XY)$. The identity $\sum_a(T_a)_{ij}(T_a)_{kl}=-\delta_{il}\delta_{jk}$ follows by pairing diagonal units $iE_{jj}$ and the two normalized off-diagonal skew generators for each pair. Put $V_a=\tau(T_a M)$ and write $L_a$ for the variation. Contraction gives the complex residual as $-N^{-1}\sum_a[L_a V_a+(L_a S)V_a]$, where $S$ is the action. In the conjugation case $L_a S=0$. In the left case $L_a S=(N\beta/2)\operatorname{Tr}(T_a(g-g^*))$, which gives the displayed force. Use the matching component of $V_a$ for a real residual. Its Euclidean norm is at most $1/\sqrt N$ by Hilbert–Schmidt orthogonality and unitarity of $M$. The vector $(L_a R)_a$ has norm at most $C_h/\sqrt N$. Indeed differentiation in a unit Hilbert–Schmidt direction costs at most $1/\sqrt N$ per occurrence in a normalized trace, twice this for conjugation. Each cut product has total length $h$ and at most $2h$ cuts occur. Haar integration by parts against $e^{sR}$ now gives $\mathbb E[R e^{sR}]\le s C_h N^{-2}\mathbb E e^{sR}$ for $s\ge0$. Integrate in $s$ and use both signs. This is the configuration-wise defect estimate of row 1744 applied to the face coordinates.

At zero defect the left rows for $M=1,g^j$ give $\operatorname{Im}\tau(g)=0$ and the one-matrix power recursion. Its unique positive solution is Theorem U1 of row 1722. The conjugation rows imply freeness. For a centered alternating word $a_1\cdots a_n$ with different first and last colors, apply the conjugation cut of the first color. Its first insertion supplies $\tau(a_1\cdots a_n)$. All remaining terms factor into traces of shorter nonempty centered alternating words and vanish by induction. If the end colors agree, use cyclicity and split $a_n a_1$ into its centered part and its scalar trace. Both words are shorter. The induction starts with a single centered letter. Thus all moments are fixed by the one-matrix laws. [Row 1722, Theorem U1](gap-largen-ps7-fable.md) · [Check 1727](gap-largen-ps7-fable-check-astra62.md)

Positive tracial word functions on $k$ unitaries form a compact set in the product of the closed unit discs. Positivity and all word relations are closed, and the trace representation follows by completing polynomials for the trace inner product. Each residual uses finitely many moments. On the closed set $|A-A(w_0)|\ge\epsilon$ the joint zero set is empty. Finitely many residual tests with a common positive tolerance therefore exclude this set. Their exponential tails give (7), absorbing their finite count by increasing $N_0$. For $SU(N)$ couple each Haar matrix to $U(N)$ by a scalar angle of modulus at most $\pi/N$ as in (4). The ratio of normalized product Wilson densities, on this common space, is bounded by $e^{2k\pi\beta N}$. Each word of length $h$ changes by at most $h\pi/N$. Apply the $U(N)$ bound at a smaller tolerance to obtain (7) for $SU(N)$.

**3. Selection.** Fix $\epsilon$ and use (7) on the interior words. Choose the outer square so large that $2\pi^2\beta/m<c/2$. For every exterior and all large $N$, the exceptional probability is then at most $e^{-cN^2/2}$. Write $B=\sum|c_j|$ for the bound on $|A|$. Split $\mathbb E e^{tN^2 A}$ on this event and its complement. For $t>0$ small enough that $2Bt<c/2$, the upper logarithmic rate is at most $t(A(w_0)+\epsilon)$. Using $-A$ gives the other side. Let $\epsilon\downarrow0$ in (V) to force $A(w)=A(w_0)$ for every fixed test. Conversely, the same probability bound gives convergence to $w_0$ and hence (V) for $w_0$. Its positive tracial realization and (P),(C) for $\beta>1$ are exactly row 1765 with the rotation step in check 1776. This proves full selected uniqueness in two dimensions. The weaker test (S) alone proved selection *within the winding family*.

**U(1) twin, PROVED.** Formula (6) is a scalar convolution bound with $N=1$. It makes the boundary density ratio tend to one for a fixed core. The core law consists of independent scalar angles, and gives the usual two-dimensional Wilson state with arbitrary remote boundary. The rank-squared rate in (7), the free alternating-moment rule and the use of that rate in the variational tangent require growing rank. For example the normalized scalar plaquette still has variance $1-|\mathbb E e^{i\theta}|^2>0$ at every finite $\beta$.

### What the four-dimensional variational test decides

**PROVED.** Fix $\beta\ge2$. Let $\mathcal G_\beta$ be the exact positive tracial solutions of (P),(C),(V) on $\mathbb Z^4$. No symmetry is assumed. For each real local linear test $A$,

$$
 \min_{w\in\mathcal G_\beta} A(w)=\partial_- H(0,A),\qquad
 \max_{w\in\mathcal G_\beta} A(w)=\partial_+ H(0,A). \tag{8}
$$

Both endpoints are achieved. In particular their difference is exactly

$$
 \max_{\mathcal G_\beta} A-\min_{\mathcal G_\beta} A
 =\lim_{t\downarrow0}\frac{H(t,A)+H(-t,A)}{t}.
$$

One positive value refutes selected uniqueness. A zero value for the real and imaginary parts of every placed loop proves it, with no specified centre needed. The criterion applies at each fixed finite $\beta$, including a corner in the thermodynamic pressure.

Here is the direction of (8) that needs a construction. The bounds on $A(w)$ follow directly from (V) with $t$ of both signs. Write $d_+=\partial_+H(0,A)$ and $B=\sum|c_j|$. Choose $R_j\to\infty$, $t_j,\eta_j\downarrow0$ positive. By convexity $H_{R_j}(t_j,A)\ge H(t_j,A)\ge t_jd_+$. For each $j$ the limsup and supremum give an arbitrarily large $N_j$ and boundary $b_j$ whose log integral per $N_j^2$ is at least $t_j(d_+-\eta_j)$. Choose $N_j\ge j$ and $N_j^2 t_j\eta_j\ge\log2$. Split that integral at $A=d_+-2\eta_j$. The part below costs at most $e^{N_j^2t_j(d_+-2\eta_j)}$. On the rest the integrand is at most $e^{N_j^2 t_j B}$. Thus

$$
 \Pr_{B_{R_j},b_j}\{A(w_U)\ge d_+-2\eta_j\}
 \ \ge\ \tfrac12 \exp[-N_j^2t_j(B-d_++\eta_j)].
$$

Its logarithm divided by $N_j^2$ tends to zero. Condition on this event and take a weak limit of the countable empirical word traces. By row 1744 the limits satisfy (P),(C) almost surely, and the local Markov bound above gives (V) almost surely. Every such sample attains $A=d_+$. Repeat with $-A$. This gives existence and (8), without averaging exact solutions or assuming factorization of the original torus means. Uniqueness would make this solution translation invariant, since translates obey the same tests.

**U(1) twin.** The convex one-sided slope bounds for means and the split of an exponential integral use only real-variable inequalities. The conditioning argument needs speed tending to infinity *for the fixed local observable*. At rank one, fixed positive fluctuations persist even for the unique two-dimensional law. Neither the planar residual concentration nor the extremal-sample conclusion (8) follows at $N=1$.

**PROVED obstruction to the two-dimensional proof.** In four dimensions the six face holonomies of a unit three-dimensional cube can be transported to one vertex and ordered so that their signed product is $I$. To see this, remove one face and successively join the other faces along the boundary of the growing disk. Each shared edge cancels with its inverse, with the connecting paths giving the conjugations. The remaining boundary is the missing face with the opposite orientation. The normalized trace of the six-factor product is one. Six independent free plaquette unitaries with the weak Gross–Witten mean $m=1-1/(2\beta)$ would give $m^6<1$ for that word. Thus one cannot use six independent face increments for these lassos. Integrating the exterior in (6) used precisely the single disk product constraint and the independent unused faces.

**U(1) twin, PROVED.** The six ordinary phases multiply to one with the same signs. Independent scalar Wilson angles would instead give $(\mathbb E\cos\theta)^6<1$ for the mean of that product. This obstruction appears as soon as the lattice contains three-cubes.

**PROVED sharp cost for spreading a scalar twist.** On a $d$-dimensional lattice torus of side $L\ge4$, give the real links angles $a$, and put $f=da$ before reducing angles modulo $2\pi$. Among all $f$ with $f(p)=1$ at a marked face,

$$
 \min\sum_{q\ne p}f(q)^2=\frac{d}{2(1-L^{-d})}-1. \tag{9}
$$

Let $P$ be the orthogonal projection onto exact face fields, counting each positive face once. At a nonzero Fourier mode the curl is $v\mapsto t\wedge v$, with $t_\mu=e^{ik_\mu}-1$. Its kernel has dimension one. The zero mode has rank zero. Thus $\operatorname{rank}P=(d-1)(L^d-1)$. Translations and coordinate permutations make all diagonal entries equal to $h=2(1-L^{-d})/d$. By Cauchy–Schwarz, $1=|\langle P\delta_p,f\rangle|^2\le h\|f\|^2$, with equality for $f=P\delta_p/h$. Subtract the marked face. The extra cost in (9) is $1/(L^2-1)$ in two dimensions and exceeds one in four. In particular a scalar change of the marked angle cannot repeat the plane's vanishing quadratic return cost in four dimensions. The Fourier symbol is that of Sussman and Alpoge with Claude and Codex, outline lines 1735–1762, also used in row 1744, (2). [Outline index, chunk 02](sa-index/chunk-02.md) · [Row 1744](gap-largen-ps8weak-astra62.md)

**U(1) twin, PROVED.** For scalar links (9) is the identical linear curl problem. It bounds the quadratic response about the flat configuration. It puts no bound on a large compact twist after a branch change.

**PROVED limit of the one-plaquette information.** Even positivity of *all* character coefficients in (3) allows a corner in the real local source. Fix $\beta\ge2$ and $h>0$, and use the following possible complement kernel on $U(N)$, relative to Haar measure,

$$
 K_N(W)=\frac1{z_{U,N}(\beta)}+
        \frac{e^{Nh\operatorname{Re}\operatorname{Tr}W}}{z_{U,N}(\beta+h)}.
$$

Both summands have nonnegative character coefficients. With the marked face weight restored, they give equal mass to the one-matrix laws at $\beta$ and $\beta+h$. For a real source $t$ the limiting log integral per $N^2$, normalized to vanish at zero, is

$$
 \max_{s\in\{\beta,\beta+h\}}[p_1(s+t)-p_1(s)].
$$

This follows by bounding a sum of two positive exponentials between its largest summand and twice that summand. The two slopes at zero are $1-1/(2\beta)$ and $1-1/[2(\beta+h)]$. The imaginary source still satisfies (2). This is a counterexample to deriving real-source differentiability from (3)–(5) alone. Realizing this kernel by the surrounding four-dimensional Wilson faces would be a separate theorem. It is neither asserted nor needed for this test.

**U(1) twin, PROVED.** The same two positive circle weights give the same character signs and the same finite mixture of untilted plaquette laws. Its finite-rank log integral is smooth at zero. The maximum of the two limiting pressure branches used the rank-squared limit.

**CITED + PROVED implication for a bulk pressure jump.** Row 1720 gives two exact solutions if a subsequential periodic pressure has unequal one-sided slopes. On even cubic tori its conclusion holds inside the stronger class (V), with the real sitewise bound (5). To check this, take differentiability points approaching the putative corner from each side. At each such point the finite slopes converge to the limiting slope, by bounding derivatives between two secants and shrinking their separation. Choose a diagonal sequence on either side. By periodic symmetry the finite slope is the mean real trace of the same fixed plaquette. On any fixed testing cube, changing the coupling by $u$ changes the log density ratio by at most $2N^2|u|$ times the number of affected plaquettes. Thus the strictly exponential local (V) tests and the (P),(C) defect tests persist as $u\to0$. Take empirical limits and select a sample at least as large as the upper mean, and one at most as large as the lower mean. Their limiting values differ at the same coupling. Row 1765 and check 1776 bound the slopes but establish no such jump for $\beta\ge2$. [Row 1720](gap-largen-gpu-build-astra62.md) · [Check 1776, item 4](gap-largen-ps8w-neon-check-opus.md)

**U(1) twin.** Convex secants, the boundary comparison and the identification of the finite derivative with a plaquette mean hold at rank one. Passing from a jump to individual factorized planar solutions uses $N\to\infty$. The rank-one thermodynamic analogue concerns Gibbs energy densities.

**PROVED four-dimensional bound for every selected homogeneous field.** For a cube $Q_m=[0,m]^4$, let $P_m=6m^2(m+1)^2$ count all its faces. Every field passing (V) satisfies the following bound, uniformly over translations of the cube,

$$
 \limsup_{m\to\infty}\ \sup_x\frac1{P_m}
 \sum_{p\subset x+Q_m}(1-\operatorname{Re}w(p))
 \le \frac{\log12}{2\beta},\qquad \beta\ge2. \tag{10}
$$

Use the test $A=-\sum_{p\subset x+Q_m}\operatorname{Re}w(p)$ with $t=\beta/2$. Condition the larger box on the perimeter of this cube. The local exponential integral is the ratio of its partition functions at $\beta/2$ and $\beta$ for the same perimeter. Include faces made entirely of fixed links in both partition functions. Deleting all faces touching the boundary leaves the same bulk integral for any fixed perimeter and for the periodic cube of side $m$. Only $O(m^3)$ faces differ from this integral in either geometry. Unused links have normalized Haar mass one. Each deleted face changes the log partition function per $N^2$ by at most its coupling. Thus either log partition function per $N^2P_m$ differs from the corresponding periodic pressure by $O(\beta/m)$, uniformly in rank and boundary. The replacement of $P_m$ by $6m^4$ on the torus costs $O(\beta/m)$ as well.

On any joint periodic subsequence, take a further locally uniform pressure limit $p$ by the unit Lipschitz bound. Row 1765, Theorem 2, with check 1776, item 4, gives $p(\beta/2)-p(\beta)\le-\beta/2+(\log12)/4$. If the iterated upper limit violated this bound, one could select $m_j\to\infty$ and arbitrarily large $N_j$ contradicting the joint bound. Divide the source inequality by $(\beta/2)P_m$. This proves (10) for every selected field, without assigning it a thermodynamic pressure derivative. [Row 1765, Theorem 2](gap-largen-ps8w-neon.md) · [Check 1776, item 4](gap-largen-ps8w-neon-check-opus.md)

For a translation-invariant exact selected solution write $r_{\mu\nu}=w(p_{\mu\nu})$. By (S) these six numbers are real and nonnegative. Each occurs equally often in (10). With the upper modulus bound of row 1744, (6), this gives

$$
 1-\sqrt{6\beta/(1+6\beta)}\ \le\ 1-r_{\mu\nu}
 \ \le\frac{3\log12}{\beta}.
$$

For a loop with a filling by $a_l$ conjugate elementary plaquettes or inverses $V_j$, put $D=\max_j\|V_j-I\|_{2,\tau}$. The trace of each $V_j$ is real. Thus $|\tau(V_j-I)|=\|V_j-I\|_{2,\tau}^2/2$. Subtract the linear terms from the product and telescope. Each new term $\tau[(V_1\cdots V_{j-1}-I)(V_j-I)]$ has modulus at most $(j-1)D^2$ by trace Cauchy–Schwarz. Hence $|1-w(l)|\le a_l^2D^2/2$. It is at most $3a_l^2\log12/\beta$ for every homogeneous selected solution. For possibly inhomogeneous periodic empirical samples (5) gives the sitewise bound $a_l^2(\log\beta+3/2)/(2\beta)$, improved to $128a_l^2/\beta$ by (11) on the large-coupling tail. This controls each fixed loop as $\beta\to\infty$. At a fixed coupling it still permits distinct values. [Row 1744, (6) and (10)](gap-largen-ps8weak-astra62.md)

**U(1) twin.** The source ratio, the surface estimate and the trace telescoping hold for scalar angles. The pressure bracket in (10) is the growing-rank four-dimensional input. At fixed rank the same argument uses that rank's two Wilson pressures. The one-matrix pressure in its elementary temporal comparison is $\log\int e^{\beta\cos\theta}d\theta/(2\pi)$. Row 1744’s upper modulus bound uses the planar equation, so it supplies no rank-one lower deficit by this proof.

## A hard spectral edge for the selected periodic law

**PROVED.** On the same even tori as (2), for every $\beta\ge256$ and every single plaquette $W=U_p$, for $SU(N)$ and $U(N)$,

$$
 \Pr\big\{\operatorname{spec}(W)\not\subset
 \{e^{i\theta}:|\theta|\le\arcsin(8/\sqrt\beta)\}\big\}
 \le 3 e^{-N}. \tag{11}
$$

This is a statement about the actual, untilted law, uniform in the torus side. It controls even one outlying eigenvalue. It uses the positive complement kernel from row 1765, §6.1, and the sphere-net idea of row 1744’s rank-one test. The latter acts on the sum of six forces. Here the matrix is the single plaquette itself.

Let $V$ be any *fixed* unitary matrix, even when the gauge group is $SU(N)$. In the tensor expansion from (3) take $\rho$ to be a product of defining and dual representations of $U(N)$. The matrix $M_\rho=\int\rho(W)K(dW)$ is positive semidefinite. Indeed $K$ is central by vertex gauge invariance. In each irreducible summand of the restriction to $G$, its integral is a scalar identity. Its scalar is the nonnegative character integral (3) divided by the dimension. In a basis decomposing equivalent copies, every $\rho(W)$ is block diagonal across the copies, so the integral has the same property. Since $\rho(V)$ is unitary, $|\operatorname{Tr}(\rho(V)M_\rho)|\le\operatorname{Tr}M_\rho$. Sum with the nonnegative exponential-series coefficients. This proves

$$
 \mathbb E_\beta\exp\{N\beta\operatorname{Re}\operatorname{Tr}[(V-I)W]\}\le1. \tag{12}
$$

Take a unit vector $v$ and $V=I+(e^{i\alpha}-1)vv^*$. Set $x+iy=v^*Wv$. Since $x\le1$, optimizing the signed rotation on either tail gives, for $s\ge0$,

$$
 \Pr(|y|\ge s)\le2e^{-N\beta(\sqrt{1+s^2}-1)},\qquad
 \Pr(x\le-s)\le e^{-2N\beta s}.
$$

For the first inequality maximize $s\sin\alpha+\cos\alpha-1$ with $0\le\alpha\le\pi/2$. For the second take $\alpha=\pi$. Fix a $1/4$-net of the complex unit sphere of size at most $9^{2N}$ by packing radius-$1/8$ balls. For Hermitian $Y$, approximating a unit eigenvector shows $\|Y\|\le2\max_v|v^*Yv|$ on this net. Set $Y=(W-W^*)/(2i)$. If $\|Y\|>8/\sqrt\beta$, use $s=4/\sqrt\beta$ on the net. The rate before paying for the net is $16N/(1+\sqrt{1+16/\beta})>6N$ for $\beta\ge256$. Since $2\log9<5$, the net costs less than $5N$ in the exponent. For $X=(W+W^*)/2$, if $\lambda_{\min}(X)\le-3/4$, some net vector has $v^*Xv\le-1/4$ because $\|X\|\le1$. Its probability, after the net, is at most $e^{5N-N\beta/2}\le e^{-N}$. On the complement of both events, $|\sin\theta|\le8/\sqrt\beta\le1/2$ for every eigenangle. A negative cosine would then be at most $-\sqrt3/2<-3/4$. This proves (11). The elementary bound $2\log9<5$ follows, for example, from the first five terms of the exponential series at $5/2$, whose sum exceeds nine.

Each periodic planar sample thus has its plaquette trace spectral measures supported on the stated arc, simultaneously on every fixed plaquette. Indeed the set of probability measures supported there is weakly closed, and the trace moments determine the measures. At finite $N$ (11) is stronger than this limiting assertion. Boundary conditioning can destroy (3). The tilted action in row 1744, (11), also changes the complement kernel. Applying (11) here to that different law would require a new sign proof.

**U(1) twin, PROVED.** The fixed-vector test is the ordinary one-angle test (2) or (12). The net has one complex direction up to phase. A scalar Wilson angle has positive probability on every open arc at finite $\beta$ in a finite box. The high-probability bound still holds with $N=1$, but the hard support in the rank limit has no scalar counterpart. The step reads large rank and positive character coefficients, equally for the two matrix groups.

**PROVED on the entire requested weak branch.** The following bound excludes a fixed arc about $-1$ starting at $\beta=2$.

$$
 \Pr\{\lambda_{\min}(\operatorname{Re}U_p)\le-3/4\}
 \le 7^{N-1}e^{-N\beta}
 =\tfrac17e^{-N(\beta-\log7)}. \tag{13}
$$

Here $\operatorname{Re}U_p=(U_p+U_p^*)/2$. Choose a uniform complex unit vector $v$ independent of $W$. Given a minimum eigenvector $u$, the cap $|\langle u,v\rangle|^2\ge6/7$ has probability $7^{1-N}$. Indeed $v$ is a normalized vector of independent standard complex Gaussians. Its first squared coordinate before normalization is exponential of mean one. Conditioning on the remaining $N-1$ exponentials gives $\mathbb E e^{-6\sum_{j=2}^N E_j}=7^{1-N}$. On the eigenvalue event, this cap has $v^*Xv\le1-(7/4)(6/7)=-1/2$, using $X\le I$. The fixed-vector half-turn bound from (12), integrated over $v$, gives $\Pr(v^*Xv\le-1/2)\le e^{-N\beta}$. Division proves (13). Since $e^2>7$ by its positive power series, every periodic planar sample at every $\beta\ge2$ has its plaquette trace spectral measure supported on $|\theta|\le\arccos(-3/4)<\pi$. The principal plaquette logarithm therefore exists as a bounded continuous function on that support. The estimate gives no sign for a source coupled to the *real* trace and no common plaquette density in the allowed arc.

**U(1) twin, PROVED.** The cap probability becomes one and the half-turn is an allowed scalar twist. The bound at $N=1$ is $e^{-\beta}$. At finite coupling there is still positive probability on a neighborhood of $-1$. It is the exponent growing with rank that produces the empty arc.

**PROVED. A density bound that also tests (V).** Fix a time direction and any set $S$ of plaquettes containing that direction on a periodic cube. Let $m_p$ count eigenvalues of $\operatorname{Re}U_p$ at most $-3/4$. For integers $0\le k_p\le N$,

$$
 \Pr\{m_p\ge k_p\text{ for all }p\in S\}
 \le \exp\{-N(\beta-\log7)\textstyle\sum_{p\in S} k_p\}. \tag{14}
$$

The proof needs a joint inequality. A product of single-plaquette tail estimates would require independence. Replace each marked temporal crossing weight $c(g)=e^{N\beta\operatorname{Re}\operatorname{Tr}g}$ by $c_V(g)=\mathbb E_Q c(QVQ^*g)$, where $Q$ is uniform on $G$ and $V$ is a prescribed unitary matrix. The expression $c$ here is evaluated by its trace formula also for arguments outside $G$. Each central convolution coefficient of $c_V$ is bounded in modulus by the corresponding coefficient of $c$. Indeed write $V=zV_0$ with $V_0\in G$, $|z|=1$. In the $(m,n)$ tensor term a constituent $\lambda$ acquires the multiplier $z^{m-n}\chi_\lambda(V_0)/\dim\lambda$ by conjugation averaging. Each such multiplier has modulus at most one, and the original coefficients add with positive multiplicity. For $U(N)$ take $z=1$.

On the Hilbert space of functions of all spatial links in a time slice with product Haar measure, let $C$ be the tensor product of the one-link convolution operators with kernel $c(xy^{-1})$. It is positive by the character expansion. Changing the marked kernels in one time step gives $C^{1/2}D_j C^{1/2}$, $\|D_j\|\le1$. To verify this, on matrix coefficients of each irreducible representation convolution by a central kernel multiplies by its character coefficient divided by its dimension, up to conjugation according to the convolution convention. On a zero coefficient the new one is also zero. Take the tensor product of the ratios on the nonzero spaces. Matrix coefficients span the group $L^2$ (Peter–Weyl). The kernel is smooth on a finite compact product. Alternatively the finite dimension-weighted sum of its positive coefficients at the identity gives trace-class $C$ directly.

Let $A$ multiply by the positive spatial plaquette weight on a slice, and let $P$ be Haar averaging over vertex gauges on it. Fixing the temporal links in one step acts by those vertex gauges on the next spatial slice. Integrating them inserts $P$. The central one-link convolutions commute with simultaneous vertex gauges, as does $A$. Thus the original transfer is $T=B^*B$ and the modified transfers are $B^*D_jB$, with $B=C^{1/2}P A^{1/2}$. Splitting each spatial weight into two square roots proves the formula also at the periodic seam. This is the crossing projection used in the outline at lines 2834–2860. For $L$ time steps, Schatten Hölder first gives $\|B^*D_jB\|_L\le\|B\|_{2L}^2=\|T\|_L$ and then bounds the absolute trace of their product by $\|T\|_L^L=\operatorname{Tr}T^L$. The modified real integral is positive. This proves the joint, independently conjugation-averaged version of (12) for any choices of $V_p$ on the temporal faces, even in different layers. [Crossing projection index](sa-index/chunk-03.md)

At each marked face take $V_p$ to be the half-turn on a random $k_p$-frame, independently between faces (this realizes the $Q$-averages). Given $W$ with $m_p\ge k_p$, choose the frame vectors successively. At step $i$ there is a unit bad eigen-subspace vector orthogonal to the previous $i-1$ frame vectors. In that complement the cap with squared overlap at least $6/7$ has probability $7^{-(N-i)}$. On the cap the quadratic form of $X=\operatorname{Re}W$ is at most $-1/2$. Thus with conditional probability at least $7^{-Nk_p}$ the trace of $X$ on this frame is at most $-k_p/2$. On the intersection over faces, the joint exponential gain is at least $e^{N\beta\sum k_p}$. Its joint mean is at most one, which proves (14). The argument chooses no frame as a function of the field in the partition integral.

Consequently, for $0<t<\beta-\log7$,

$$
 \mathbb E\exp\{tN\textstyle\sum_{p\in S}m_p\}
 \le [1-e^{-N(\beta-\log7-t)}]^{-|S|}. \tag{15}
$$

Bound each exponential by the sum over $0\le k_p\le m_p$ of $e^{tN k_p}$, expand and apply (14). For a cube of side $m$ use in (V) the sum over faces of one orientation of $\tau f(U_p)$, where $0\le f\le1$ is continuous and supported inside $\cos\theta<-3/4$. Such tests follow from Laurent polynomial approximation uniformly on the circle. Compare the marked and unmarked Dirichlet integrals to the corresponding periodic integrals by deleting boundary faces, as in (10). The log cost per $N^2$ is $O((\beta+t)m^3)$, uniformly in the exterior. Equation (15) has limiting log cost zero per $N^2$ at each fixed $m$. It follows that the limsup of the spatial average of $\tau f(U_p)$ is zero for **every** (V)-selected field. For every translation-invariant (V)-selected field this proves a plaquette spectral gap about $-1$ throughout $\beta\ge2$. The resulting support is $\cos\theta\ge-3/4$ in each orientation. This extends the hard edge from the periodic Gibbs samples to the homogeneous variational class. On general selected fields the comparison controls density.

**U(1) twin, PROVED.** The time-slice operators are circle convolutions. Their Fourier multipliers obey exactly the same modulus bound and the Schatten argument is unchanged. Frames have rank zero or one. Equation (14) pays $\beta-\log7$ per marked bad scalar face at $N=1$. In (15) the log cost per face then stays positive. The density-zero conclusion uses growing rank. The threshold here concerns a plaquette spectral marginal and does not establish local concentration of all loop traces about one master field.

## Which fields the variational test admits

**PROVED at every fixed $\beta>0$.** The exact solutions of (P),(C),(V) are precisely the local loop values attainable from Wilson boxes at cost $o(N^2)$. Here *attainable* means that some $R_j,N_j\to\infty$, boundary values $b_j$ and events $E_j$ have $N_j^{-2}\log\Pr(E_j)\to0$, and under that conditioning every fixed empirical loop trace tends in probability to the specified value. This characterization allows ordinary unconditioned limits when they concentrate. It specifies which subexponential conditioning is allowed when they do not.

Let $K$ denote this set. Equivalently, for every finite open cylinder neighborhood $O$ of the specified point, the decreasing limit in $R$ of $\limsup_N N^{-2}\log\sup_b\Pr_{B_R,b}(O)$ is zero. One direction follows by conditioning from larger boxes down to any fixed $B_R$. For the other, take a shrinking countable neighborhood base and choose successively larger ranks with log cost per $N^2$ above $-1/j$ on the $j$th cube. This criterion makes $K$ closed in the compact loop coordinate space. A point outside $K$ has an open cylinder with strictly negative rate. Every weak limit of laws conditioned at cost $o(N^2)$ therefore gives $K$ full mass, using a countable cylinder base. In particular the endpoint construction in (8) attains its extrema in $K$. Every member of $K$ satisfies (P),(C),(V) by the finite-rank defect and source bounds.

For any $w$ passing (V), the bound on every real linear test is now $A(w)\le\max_K A$. The projection of $w$ onto each finite list of real and imaginary coordinates lies in the convex hull of the projected $K$, by finite-dimensional separation. Thus a sequence of finite probability mixtures of points of $K$ has barycentres tending to $w$. A weak subsequence of those probability measures on compact $K$ gives a probability measure with barycentre $w$. If $w$ also satisfies (P), the remote commutator test proved above forces zero variance on every loop under this measure. Hence it is supported on $w$, and $w\in K$. This proves the assertion. It does not require a large-deviation principle or a previously known master field.

**U(1) twin.** Finite-dimensional separation and the barycentre argument are ordinary convexity. The collapse of a mixture to a point uses the split term in the planar equation. At fixed scalar rank an actual Gibbs state can average a nonconstant plaquette angle while obeying its finite-rank identities.

### The shrinking spectral arc with arbitrary remote boundaries

**PROVED.** For $\beta\ge256$, every translation-invariant exact solution of (P),(C),(V) has

$$
 \operatorname{supp}\mu_p\subset
 \{e^{i\theta}:|\theta|\le\arcsin(4/\sqrt\beta)\}
 \quad\text{at every plaquette }p.
$$

Here $\mu_p$ is the trace spectral measure. The issue is the possible effect of boundary links that invalidate the single-face reflection test. We use the joint transfer estimate and attainability.

Set $s=4/\sqrt\beta$ and fix one sign. At a temporal face write $Y=\pm\operatorname{Im}U_p$ and take $1\le k\le Ns/16$. Suppose $\operatorname{tr}Y\ge-s/8$ and at least $k$ eigenvalues of $Y$ are $\ge s$. In a uniform $k$-frame choose the vectors successively. At step $i$ choose a unit vector $u$ in the high spectral subspace orthogonal to the previous frame. Restrict the new frame vector to the cap of squared overlap $\ge3/4$ with $u$. The cap has probability $4^{-(N-i)}$. The average of $Y$ on the remaining $N-i$ dimensional space is at least $(-Ns/8-i)/(N-i)\ge-s/4$. Conditional on the cap, the cross term has zero mean by phase symmetry. Thus the new vector has expected quadratic form at least $3s/4-s/16\ge s/2$. Each cap probability depends only on $N,i$. Conditioning the entire frame to meet these successive caps therefore gives the same sequential conditional expectations.

Rotate the chosen frame by the common angle that maximizes $\cos\alpha-1+(s/2)\sin\alpha$, with its sign chosen to match $Y$. Jensen on the cap event gives conditional expected exponential gain at least $e^{Nk\beta(\sqrt{1+s^2/4}-1)}$ in (12), since $\operatorname{Re}U_p\le I$. The caps cost at most $Nk\log4$ in the log bound. For any set of temporal faces satisfying the two spectral tests with prescribed $k_p$, the joint bound used in (14) now gives

$$
 \Pr(\text{all tests hold})\le e^{-N c_\beta\sum_p k_p},\qquad
 c_\beta=\beta(\sqrt{1+s^2/4}-1)-\log4>0 .
$$

Indeed the first term in $c_\beta$ is $4/(1+\sqrt{1+4/\beta})\ge16/9>\log4$. Suppose a homogeneous selected field gave positive mass to $Y>s$. A continuous test supported there would have positive trace $\eta$. Its mean $\operatorname{tr}Y$ in this field is zero by (S). In every finite interior block a neighborhood of the field therefore satisfies the two tests with $k_p=\lfloor N\min(\eta/2,s/16)\rfloor$, choosing the test function bounded by one. Compare its probability with that on a periodic cube of side $m$, using only faces strictly inside that cube for the event. Deleting boundary face weights in numerator and denominator costs at most $O(\beta m^3)N^2$ in the logarithm, uniformly in every exterior, as in (10). The joint bound costs at least a positive multiple of $m^4N^2$ for the chosen orientation. Take even $m$ sufficiently large and keep it fixed as $N$ increases. The neighborhood then has strictly negative rate, contrary to attainability. Apply this to both signs. The hard edge $\cos\theta\ge-3/4$ from (15) removes the remaining arc near $\pi$. This proves the assertion.

**U(1) twin, PROVED.** The scalar temporal transfer still gives the joint rotation inequality. For $N=1$ there is no integer $1\le k\le Ns/16$. A scalar angle has full finite-coupling support. The positive-fraction frame test reads large rank for both matrix groups.

## The leading real plaquette slope in four dimensions

**PROVED.** Let $p$ be any one locally uniform subsequential pressure limit from even periodic cubes with rank and side both tending to infinity, in row 1765's normalization. Then for some finite constant $c_p$,

$$
 p(\beta)=\beta-\tfrac14\log\beta+c_p+o(1),\qquad
 \lim_{\beta\to\infty}\beta[1-p'_\pm(\beta)]=\tfrac14. \tag{16}
$$

In particular any slope jumps on this pressure have size $o(1/\beta)$ as $\beta\to\infty$. The assertion concerns each such limiting pressure. It does not locate or exclude a jump at any specified finite coupling.

**A lower deficit with integrable error.** There is an absolute $C$ such that for every periodic empirical planar sample at fixed $\beta\ge256$, on a set of full probability, every face $p$ satisfies the following bound. It also holds for every homogeneous exact (V)-selected field.

$$
 \beta[1-\operatorname{Re} w(p)]\ \ge\ \tfrac14-C\beta^{-1/7}. \tag{17}
$$

Use a faithful trace representation, by quotienting trace-null elements first. For periodic samples use (11). For homogeneous selected fields use the shrinking arc just proved. Either support bound gives $\|U_q-I\|\le16\epsilon$ and $\|\operatorname{Im}U_q\|\le8\epsilon$ simultaneously on all positive faces, where $\epsilon=\beta^{-1/2}$. Transport the normalized curvatures $F_q=\operatorname{Im}(U_q)/\epsilon$ to one base vertex along coordinate tree paths. Their norms stay at most eight. This transport is a conjugation. To bound a closed walk of length $h$, commute adjacent steps until the inverses cancel. This uses at most $h^2$ conjugate elementary faces. Telescoping the unitary product puts its holonomy within $16h^2\epsilon$ of $I$ in operator norm.

We need the integration-by-parts row with a specified base, before averaging cuts. For a loop word $M$ based at the tail of $e$, let $D_e M$ be the sum of its signed tensor cuts at visits to $e$. Both pieces of each cut are based loops. The product Haar calculation used in (7), with $V_a=\operatorname{tr}(T_a M)$ at link $e$, gives in a periodic planar sample

$$
 (\tau\otimes\tau)D_e M=-i\beta\,\tau\left(M\sum_{q\ni e}\operatorname{Im}U_{q|e}\right). \tag{18}
$$

Here each $q|e$ starts along $e$. The force has six terms. For a fixed length and $\beta$ the same gradient calculation as in (7) bounds each residual component at speed $N^2$. A derivative of a product of the two cut traces costs at most $h/\sqrt N$ per cut, and each force word costs $(h+4)/\sqrt N$. For $SU(N)$ omit the scalar basis element $iI/\sqrt N$. Its second-derivative contraction costs at most $h/N^2$, and its drift contraction is a multiple of $\tau(M)\,\beta\sum_{q\ni e}\operatorname{Im}w(q|e)$, which vanishes by (C). The finite test uses only the star of the varied link and the word. Its exponential bound is uniform in every exterior containing them in the interior, and survives conditioning at cost $o(N^2)$. By attainability it gives (18) for every exact selected field, as well as almost surely for the periodic samples. Take countably many words and use linearity at fixed $\beta$.

Write $d_{qe}=0,1,-1$ for the signed face-edge incidence and $B_e=\sum_q d_{qe}F_q$ in the common base. In a cube of radius $R\ge1$ about that base,

$$
 |\tau(F_q B_e)-d_{qe}|\le C_0(R+1)^3\epsilon. \tag{19}
$$

To verify this bound, in (18) take $M=(U_b-U_b^*)/(2i\epsilon)$ where $b$ goes from the tail of $e$ along the tree to the positive face $q$ and returns. Its length is at most $C_1(R+1)$ by coordinate paths. In either word each cut-trace product is within $32|b|^2\epsilon$ of one by the walk bound. The signed visits total $d_{qe}$ for $b$ and $-d_{qe}$ for $b^{-1}$. Multiplication by $i\epsilon$ in (18) yields $d_{qe}$ with error at most $32|b|^3\epsilon$. Transport its force to the common base. Choosing another start on an incident face or another tree stem conjugates its $F$ by a loop of length at most $C_2(R+1)$. This changes it in norm by at most $2\|F\|\cdot16[C_2(R+1)]^2\epsilon$. Sum six such errors and use $\|M\|\le8$. This proves (19) with an absolute constant, independent of rank, side, sample and $\beta$. No translation invariance of the sample entered.

Use a finite test approaching the exact-field projection in (9). Write $\Delta$ for the scalar nearest-neighbor Laplacian, acting on each component, with symbol $\omega=\sum_\mu |e^{ik_\mu}-1|^2\le16$. For an integer $m\ge1$ put

$$
 a=\tfrac1{16}\sum_{j=0}^{m-1}(I-\Delta/16)^j d^*\delta_p,\qquad f=da.
$$

Both supports lie within $m+3$ of the marked face. The lazy walk $I-\Delta/16$ has nonnegative entries and row and column sums one. Thus $\|a\|_1\le m/4$ and $\|f\|_1\le6\|a\|_1$. The Fourier multiplier taking $\delta_p$ to $f$ is $[1-(1-\omega/16)^m]P(k)$ with the projection in (9). It is a positive contraction, so $\|f\|_2^2\le f(p)$. Also $f(p)\ge1/2-C_3 m^{-2}$. Indeed the mean diagonal of $P(k)$ for this component is $1/2$ by coordinate symmetry and rank three in six components. Its error is bounded by the integral of $e^{-m\omega/16}$ with normalized angle measure. The bound $\omega\ge4|k|^2/\pi^2$ on the Fourier cube and the four-dimensional Gaussian integral give $C_3m^{-2}$.

Set $Z=\sum_q f(q)F_q=\sum_e a(e)B_e$. Equation (19) yields $|\tau(F_pZ)-f(p)|\le C_4(m+4)^4\epsilon$ and $|\tau(Z^2)-\|f\|_2^2|\le C_5(m+4)^5\epsilon$, by summing with $\|a\|_1$ and $\|a\|_1\|f\|_1$, respectively. Positivity of $\tau((F_p-Z)^2)$ now gives $\tau F_p^2\ge 1/2-C_6[m^{-2}+(m+4)^5\epsilon]$. Take $m=\max(1,\lfloor\beta^{1/14}\rfloor)$. Since $1-\cos\theta\ge\tfrac12\sin^2\theta$, (17) follows. The cutoff $m$ is chosen after $\beta$, and the fixed-$\beta$ planar limit has already been taken.

**Pressure.** At a differentiability point of $p$, convex secants identify $p'(\beta)$ with the limit of the finite real plaquette means. Estimate (17) therefore holds with $p'(\beta)$ in place of $\operatorname{Re}w(p)$. Let $g(\beta)=\beta-p(\beta)-\tfrac14\log\beta$. It is bounded on the tail by row 1765, Theorem 2. It is locally absolutely continuous, with $g'\ge-C\beta^{-1-1/7}$ almost everywhere. Hence $g(\beta)-7C\beta^{-1/7}$ is bounded and nondecreasing on the tail, and $g$ has a finite limit. This gives the first part of (16). For the second, use the concave function $\beta-p(\beta)$. Its slopes at $\beta$ lie between the forward secant to $q\beta$ and the backward secant from $\beta/q$, for fixed $q>1$. After multiplication by $\beta$ the two secants tend to $\log q/[4(q-1)]$ and $\log q/[4(1-1/q)]$. Let $q\downarrow1$. This proves the two slope limits without differentiating a remainder. No value is assigned to $c_p$. [Pressure bracket](gap-largen-ps8w-neon.md) · [Check 1776, item 4](gap-largen-ps8w-neon-check-opus.md)

**Compact U(1) twin, PROVED.** On a periodic scalar cube set $F_q=\sqrt\beta\sin\theta_q$ and $r=\mathbb E\cos\theta_p$, independent of the face by lattice symmetry. Scalar link integration by parts gives the exact identity $\mathbb E[F_q(\sum_s d_{se}F_s)]=r d_{qe}$. There are no parallel transports. For $P$ from (9), the second moment matrix of $F$ acts as $rI$ on exact fields. It is positive on their orthogonal complement. Thus $\beta(1-r)\ge\mathbb E F_p^2/2\ge r(1-L^{-4})/4$. In the thermodynamic limit this implies the lower deficit $\beta(1-r)\ge\beta/(4\beta+1)$ at differentiability points. To get the upper half of $p-\beta+\tfrac14\log\beta=O(1)$, keep the independent temporal differences away from the seam and use $\int e^{-\beta(1-\cos\theta)}d\theta/(2\pi)\le C/\sqrt\beta$. For the lower bound restrict each remaining temporal-gauge link to $|\theta|\le1/\sqrt\beta$, with face deficit at most $8/\beta$. There are $(3+1/L)L^4$ remaining links and $6L^4$ faces, as counted in row 1744. The bounded-remainder and secant argument then gives (16) also at rank one. The leading real slope reads the four-dimensional transverse mode count. It supplies no non-abelian mass estimate. [Temporal gauge counting](gap-largen-ps8weak-astra62.md)

## The weak-coupling limit of the periodic Wilson field

**PROVED.** Fix one sequence of even periodic tori and ranks with locally uniform pressure limit $p$. For each $\beta$, let $\nu_\beta$ be any subsequential law of its empirical planar traces. Transport the positive plaquettes to one root by fixed coordinate paths. Under $\nu_\beta$, all joint tracial moments of $F_q=\sqrt\beta\,\operatorname{Im}U_q$ converge in probability, as $\beta\to\infty$, to those of the centered jointly semicircular family with covariance $P$, the orthogonal projection onto the closure of exact square-summable face fields on $\mathbb Z^4$. Equivalently, its even moments are sums over noncrossing pairings, with a factor $P_{qr}$ for each paired pair of faces. Its odd moments vanish. This identifies the curvature in row 1765’s free Maxwell trial as the leading field of the periodic Wilson laws in this order of limits. [Row 1765, Theorem 3](gap-largen-ps8w-neon.md)

**Saturation of the second moment.** Periodic symmetry and finite convex secants put the mean real trace of each face under $\nu_\beta$ between $p'_-(\beta)$ and $p'_+(\beta)$, including at a corner. Hence (16) gives $\beta(1-\mathbb E_{\nu_\beta}\operatorname{Re}w(q))\to1/4$. On the arc in (11), $2(1-\cos\theta)-\sin^2\theta=(1-\cos\theta)^2=O(\beta^{-2})$. The proof of (17) bounds $\tau F_q^2$ below by $1/2-O(\beta^{-1/7})$ in every sample. Its mean now tends to $1/2$. Thus it tends to $1/2$ in $L^1(\nu_\beta)$.

Take a subsequential law of the bounded joint tracial moments of the $F_q$ as $\beta\to\infty$. Compactness follows from $\|F_q\|\le8$. In almost every limiting trace, $\tau F_q^2=1/2$ for all $q$ and (19) gives $\tau(F_qB_e)=d_{qe}$, where $B_e=\sum_s d_{se}F_s$. For every finitely supported edge field $a$, write $Z(da)=\sum_q(da)(q)F_q=\sum_e a(e)B_e$. Its pairing with $F_q$ is $(da)(q)$, so $\|Z(da)\|_{2,\tau}^2=\|da\|_2^2$. Extend this real isometry to the closure of exact fields. Then $\|Z(P\delta_q)\|_{2,\tau}^2=P_{qq}=1/2$, and its pairing with $F_q$ is $1/2$. Consequently $F_q=Z(P\delta_q)$ in trace $L^2$. This excludes a residual harmonic field in these limits.

**All moments.** In (18) use the product $M=F_{q_1}\cdots F_{q_n}$ transported to the tail of $e$. For one based lasso $b$ at $q$, the cut of $(U_b-U_b^*)/(2i\epsilon)$ is

$$
 D_e F_q=\frac{d_{qe}}{i\epsilon}\,1\otimes1+O_{b,e}(1),\qquad \epsilon=\beta^{-1/2}.
$$

Indeed each cut is a signed tensor of two closed walks of bounded length. Both walks are within $O_b(\epsilon)$ of the identity in operator norm by (11) and the filling bound before (18). Replacing their tensor by $1\otimes1$ costs $O_b(\epsilon)$ in the sum of products of factor norms. The net signed counts in $b,b^{-1}$ are $d_{qe},-d_{qe}$. This proves the formula, including stem visits. Use the Leibniz rule for cuts, multiply (18) by $i\epsilon$, and return the force to the root as in (19). All other factors have norm at most eight. The error tends to zero for each fixed word. In a limiting trace this gives

$$
 \tau(M B_e)=\sum_{j=1}^n d_{q_j e}\,
      \tau(F_{q_1}\cdots F_{q_{j-1}})
      \tau(F_{q_{j+1}}\cdots F_{q_n}).
$$

Sum against a finite $a$. Approximate $P\delta_r$ by $da$ in face $\ell^2$. On the left use $Z(P\delta_r)=F_r$ in trace $L^2$. On the right each $(da)(q_j)$ tends to $P_{q_j r}$. This replaces $B_e,d_{q_j e}$ in the display by $F_r,P_{q_j r}$. The empty product has trace one. The resulting recursion pairs the last letter with one earlier letter and puts its two remaining intervals in separate traces. Induction gives exactly the stated noncrossing pairing formula. All subsequential tracial moment laws thus have the same deterministic coordinates. Boundedness gives convergence in probability and in $L^1$ for each coordinate.

**For a fixed Wilson loop.** Let $n_l$ be the signed integral face chain of any finite plaquette filling of $l$. Then under the same periodic laws,

$$
 \beta[1-w(l)]\ \longrightarrow\ \tfrac12\|P n_l\|_2^2
 \quad\text{in probability and in }L^1. \tag{20}
$$

Write its holonomy as the product of the transported faces of that filling. Subtract the identity and divide by $i\epsilon$. In norm the result is $\sum_q n_l(q)F_q+O_l(\epsilon)$. Changing between the finitely many stems costs $O_l(\epsilon)$ on each $F_q$. Taking one half the squared trace norm gives $\beta(1-\operatorname{Re}w(l))$ and the claimed limit. For the imaginary part, every linear term $\tau(U_q^{\pm1}-I)$ is real by (2). The quadratic terms at order $\epsilon^2$ are traces of products of two self-adjoint $F$'s, hence real. All higher terms are $O_l(\epsilon^3)$. Finally two fillings have difference in $\ker d^*$ since their edge boundary is the same, so $P n_l$ is independent of the filling. Equation (20) leaves higher orders and the behavior at fixed $\beta$ undecided.

**Compact U(1) twin, PROVED.** Its limiting curvature has the same covariance and ordinary Gaussian moments. To see the difference, keep $N=1$ and take a periodic thermodynamic subsequence. Equation (2) gives $\Pr(|F_q|\ge t)\le2e^{-t^2/2}$. Equations (2) and (13) also bound $\Pr(\cos\theta_q<0)$ by $e^{-\beta}+2e^{-7\beta/32}$, splitting at $\cos\theta=-3/4$. Thus $\sqrt\beta\,|e^{i\theta_q}-1|$ has uniformly bounded moments of every fixed order on the large-$\beta$ tail. The scalar part of (16) gives $\mathbb E F_q^2\to1/2$ by the same cosine identity. For $M=\prod_{j=1}^n F_{q_j}$, scalar link integration by parts gives exactly

$$
 \mathbb E[M B_e]=\sum_{j=1}^n d_{q_j e}\,
  \mathbb E\left[\cos\theta_{q_j}\prod_{i\ne j}F_{q_i}\right].
$$

Take a joint weak limit of the $F_q$. The moment bounds permit passage of every product, and the cosines tend to one in every finite $L^k$. Apply the same isometry argument in ordinary probability $L^2$. The recursion for the limit now sums over all pairings, because each deleted pair leaves a single expectation. These are the moments of a centered Gaussian with covariance $P$, determined by its moments by the Gaussian exponential bound. The scalar analogue of (20) holds for the **mean** Wilson loop, by expanding the fixed product with the uniform moment bounds. The angle of one sample still fluctuates. The common leading Wilson coefficient and the different fourth-moment rules give a direct twin test.

**Normalization check on the plane.** In two dimensions the Fourier projection is the identity almost everywhere. For a simple loop enclosing $a$ faces, the independent free Gross–Witten plaquettes give $w(l)=[1-1/(2\beta)]^a$ for $\beta>1$. Hence $\beta[1-w(l)]\to a/2$, exactly the right-hand side of (20) with the two-dimensional projection. The scalar disk gives the same coefficient for the mean. In its one-angle integral scale $\theta=t/\sqrt\beta$. The bound $1-\cos\theta\ge2\theta^2/\pi^2$ gives Gaussian domination and the scaled quadratic moment tends to one. Independence then gives the result for $a$ faces. This checks the normalization by a different disk calculation.

## Ladder update

| Rung | Result in this note |
|---|---|
| PS8sel on $\mathbb Z^2$ | **PROVED.** For every $\beta>1$, (S) selects $\phi=0$ in the checked family. With (V), all placed loops have their Gross–Witten values, even with arbitrary remote boundary. |
| PS8sel / PS8w on $\mathbb Z^4$ | **PROVED reduction, fixed-coupling verdict OPEN.** The exact selected solutions are the fields attainable at cost $o(N^2)$. Their extrema are (8). The untilted periodic plaquette and every homogeneous selected plaquette have an empty spectral arc for every $\beta\ge2$. In the periodic theory the leading weak-coupling curvature is jointly semicircular with covariance $P$, and (20) fixes the leading coefficient for all loops. The bounds permit a positive width in (8) at finite coupling. |
| PS6 = GPU, LD5 → LD4 | **PROVED implication.** At any fixed coupling, uniqueness in the selected class suffices for the exterior-uniform local large-deviation estimate about the same planar centre at all sufficiently large ranks. It replaces the unrestricted exact-uniqueness input of Corollary U or the all-tracial bias input at step 3 of Lemma I′. The constants depend on how fast the local secants approach their derivatives. |
| THM-T | **PROVED implication, conditional on selected uniqueness.** This supplies the local deviation input to step 4 and the finite-rank floor in Corollary T′. Step 3 still needs control of the sourced connected response on good regions. The bad-region expansion and its costs also remain open. |

**LD proof.** Suppose the selected class consists of $W_\beta$. Its translates are selected, so it is translation invariant. Take any length bound $\ell_0$ and tolerance $\epsilon>0$. There are finitely many loop shapes at one root. For each shape and each of $A=\pm\operatorname{Re}w(l),\pm\operatorname{Im}w(l)$, let $u=\epsilon/\sqrt2$. Equation (8) gives some $t_A>0$ with $H(t_A,A)\le t_A[A(W_\beta)+u/4]$. Increase the collar radius, then the lower rank cutoff, so the finite-rank log integral divided by $N^2$ is at most $t_A[A(W_\beta)+u/2]$ for **all** boundaries. The finitely many shapes and signs permit one common radius and cutoff. Conditional Chernoff bounds each one-sided event by $e^{-cN^2}$, where $c=\min_A t_Au/2>0$. A collar that contains the test cube about each root permits this estimate throughout the central cube. If it contains $M$ placed test loops, the probability that the cube is bad is at most $4M e^{-cN^2}$. For $k$ separated cubes, the uniform conditional estimate of row 1717, Lemma D, gives its $k$th power. For $N^2\ge2\log(4M)/c$ this is at most $e^{-cN^2 k/2}$. Repeating the one-cube bound at half the tolerance and using $|w|\le1$ also gives the required finite-rank mean bias after increasing the rank cutoff. This proof tests the actual sourced Wilson integrals directly. It makes no assertion about arbitrary small-defect tracial functions. [LD ladder](ladders/LD.md) · [Row 1717, Lemmas D and I, Corollary U](gap-largen-ld-build-fable.md) · [Row 1722, §5.1](gap-largen-ps7-fable.md)

**THM-T scope.** Conditional on the same hypothesis, each boundary-conditioned loop mean differs from $W_\beta(l)$ by at most $\epsilon+2p_N$ if the one-cube exceptional probability is $p_N$. For bounded $G$ outside the collar, condition on those outside links and subtract the unconditional mean. This gives $|\operatorname{Cov}(\operatorname{tr}U_l,G)|\le2(\epsilon+2p_N)\|G\|_\infty$, the floor in Corollary T′. It does not give a bounded inverse of the linearized equation, the large-rank limit of $N^2\operatorname{Cov}$ with two insertions (RESP, T1-C/T6, PS9), a convergent expansion over bad regions (T3), or its rank count (T4). A floor-free clustering estimate would feed T5. There is no such estimate here. [THM-T ladder](ladders/THM-T.md) · [Row 1722, §§5.2–5.3](gap-largen-ps7-fable.md)

**U(1) twin.** The conditional probability product and the exponential Markov inequality apply verbatim to a scalar link. Its speed for a fixed loop is one. The scalar disk bridge gives a unique two-dimensional Gibbs law with nonzero local variance. A plaquette spectral arc, a deterministic loop centre at rate $N^2$, and a fixed-rank non-abelian response each require additional information. Neither this twin nor any computation discharges the four-dimensional uniqueness statement. The new arguments above are hand proofs. The new four-dimensional theorems await independent proof review and have no Lean certificate.

RESULT: PROVED full Gross–Witten selection on Z², exact selected extrema (8) on Z⁴, a plaquette spectral gap on even periodic limits and homogeneous selected fields for every β ≥ 2, and the periodic weak-coupling loop coefficient (20). Uniqueness or coexistence at fixed finite β ≥ 2 remains OPEN. The weak-branch LD and THM-T input is conditional.
