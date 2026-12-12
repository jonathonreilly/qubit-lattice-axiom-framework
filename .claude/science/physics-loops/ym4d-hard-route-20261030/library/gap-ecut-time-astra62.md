# Repo search

**CITED.** Row 2098, research at `d316cbb11`. This note grants no status. I searched Markdown and TeX on `origin/main` (`8b11ae2bb`), `pr/10114` (`f76f6c649`), `pr/10133` (`89faef229`), `pr/10134` (`1e70c7211`) and `pr/10141` (`c73ad7b17`). Terms included electric component, whole-component erasure, excited-state weight, vacuum-neutral sector, ExpClusters, CUB-SEED, fixed thickness with thermal, and excited neutral eigenvalues. The narrow searches found no four-fifths Wilson estimate. The row-specific prior file is absent. The 8 November digest, §11, points to the following one-step witness.

- `pr/10114` and `pr/10133`, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_LOCAL_BLOCK_ASTRA.md` (11), give a **lower** bound on one centered plaquette correlation. At one step it is at least $e^{-68\beta}/[16(1+1/(4r_1^4))]$. The main-branch hit `research/mass-gap/library/gap-flux-exercise-check.md` credits the same witness.
- On main, `research/mass-gap/library/prior/gap-prior.md`, 168–172, points to `docs/CLUSTER_DECOMPOSITION_MASS_GAP_BRIDGE_THEOREM_NOTE_2026-05-09.md` (B.7)–(B.9). Its finite-dimensional bound on the excited population uses an input gap and the dimension. `docs/SIGNED_FOREST_FIXED_ORDER_REMAINDERS_AND_RESTRICTED_LOOP_SUMS_BOUNDED_THEOREM_NOTE_2026-09-15.md`, 1268–1287, 1545–1557, gives a footprint of size at most $3m$ for an integer current of mass $m$. The other electric-component hits concern Abelian fields.
- In this checkout, [row 1161](gap-solve9-astra62.md) (17)–(19) and [check 1162](gap-solve9-check-opus.md) S20–S25 count neutral plaquette states for $\beta\ge1$. At least $cn^3$ states have bounded energy. [Rows 1367](gap-seed-astra62.md) and [1369](gap-seed-check-opus.md) apply that count to fixed time and growing volume. Their coupling hypothesis excludes $4/5$.
- [Row 2096](gap-newmech-astra62.md) proves erasure (2), the full marked sum (E) on the elementary spatial cube for every thickness, and a charge below $761/1000$ for $10000(g-1)\le m$ on every free box. Its (5) bounds size at one cut. The lead replayed its arithmetic. Row 2097 owns the large-cycle-rank remainder. The registry search found no other owner of row 2098.
- Ethan Sussman and Levent Alpoge, with Claude and Codex, give the half-trace convention and the spin multipliers in `YM4_sketch_500.tex`, 238–271, 2195–2257. Lines 2315–2335 prove the positive transfer trace, (GL8). Lines 588–599 and 31871–31882 distinguish a mass gap from polynomial decay. CA-I, `theorem_0_complete_account_raw_I.tex`, 2705–2710, lists “uniqueness of $\Omega$ and clustering; a mass gap” under “Not asserted”. These sources are at `31a47c543775`, indexed in `library/sa-index/`, chunks 01, 02, 29 and `obligations.md`. Balaban's ultraviolet work is credited in [the local literature record](lit-balaban.md).

## Question

Use the untwisted Wilson tori $(\mathbb Z/L)^3\times\mathbb Z/h$ with integer $h\ge3$, even $L\ge2h$, and $\beta=4/5$. All plaquettes are present. Write $T$ for the positive transfer on the gauge-invariant spatial slice. Order its eigenvalues with multiplicity, $\lambda_0>\lambda_1\ge\cdots$. Write $S(h,L)=\sum_{j>0}(\lambda_j/\lambda_0)^h$. The excited fraction in the normalized thermal state is $S/(1+S)$. The seed threshold $1/5041$ for $S$ corresponds to $1/5042$ for this fraction.

**GUESSED (inequality under test).** Is there a fixed $h$ with $\sup_{L\ {\rm even},\ L\ge2h}S(h,L)<1/5041$? This would include the seed $S(h,2h)<1/5041$. The seed itself uses only one box. See [row 697](gap-crux-restate.md), §3.4, [check 699](gap-seed-check-astra.md), point 8, and `lean/gapchain/GapChain/TheoremS.lean`, 531–539. Rows 667 and 671 give the positive finite-volume transfer and its simple vacuum. Rows 1508 and 1525 supply the trace identity and the consumer `wilson_theoremS`.

## Falsifier criteria recorded before the run

Use the smallest seed torus, $L=6$, $h=3$. In the magnetic sandwich write $T=D K D$, with normalized one-link electric convolution and $D^2=\exp(\beta\sum_p\operatorname{tr}U_p/2)$. Common Wilson factors cancel in $S$. Truncate the central convolution to its all-zero spin projector. Enclose the full $S(3,6)$ with a certified truncation error. Reject this seed if its lower bound is at least $1/5041$. Accept this seed only if the full upper bound lies below $1/5041$. A straddling interval is inconclusive.

Also test the actual three-step weight on a specified subspace of small neutral loops. Take the $D^{-1}$-weighted differences of translated fundamental plaquette traces, independently in each orientation. Let $P$ be their orthogonal projector. Compute an enclosure for $R=\operatorname{Tr}[P(T/\lambda_0)^3]$ with all omitted electric labels charged to the error. $R$ is a lower test for $S$. A lower endpoint at or above the same threshold rejects the seed. An upper endpoint below it clears only these test vectors. Neither test assumes (E).

**ARGUED (first run).** The rational calculation returned these outward enclosures. The full interval crosses the threshold. The 645-dimensional neutral test lies below it. [Exact script](../ym4d-ecut-time/torus_test.py)

| Quantity on $6^3\times3$ | Enclosure |
|---|---|
| Unnormalized second moment of each unit test vector | $[2.079613,2.079614]\,10^{-6}$ |
| Three-step weight $R$ of all 645 test vectors | $[5.791812\,10^{-934},\ 4.804152\,10^{-7}]$ |
| Full vacuum-normalized excited thermal sum $S(3,6)$ | $[5.791812\,10^{-934},\ 3.218098\,10^{931}]$ |

The width of the last interval comes from the global magnetic maximum and the sum over unconstrained link spins. The small-torus test leaves the seed undecided.

### Certificate for the small torus

**PROVED (hand bounds for the decisions).** Write $b=648$ for both the number of spatial plaquettes and the number of spatial links. Put $W_p=\operatorname{tr}U_p/2$, $X=\sum_p W_p$, $M=D^2=e^{\beta X}$, and $r=I_2(\beta)/I_1(\beta)$. Haar measure has mass one. Multiplying each link $(x,i)$ by the central sign $(-1)^{\sum_{j<i} x_j}$ flips every spatial plaquette. Even periods make the sign periodic. Thus $X$ and $-X$ have the same Haar law. Distinct plaquette traces have zero Haar inner product by integration on an unmatched link. Each $2W_p$ has norm one. In electric coordinates the positive transfer is $A=K^{1/2} M K^{1/2}$. It has the same positive eigenvalues as $T$, since these are the two products of $D K^{1/2}$ and its adjoint. The constant trial vector gives

$$
 b_0:=1+\beta^2 b/8=1321/25\ \le\ \int\cosh(\beta X)=\int M
 \ \le\lambda_0\le\|M\|_\infty<3^b .
$$

Let $\phi$ range over linear combinations of the $2W_p$ whose coefficients sum to zero in each orientation. This space has dimension $b-3$. Translation invariance of the unique positive vacuum puts $u=D^{-1}\phi$ orthogonal to the vacuum of $T$. Each loop is neutral under spatial centre flips. It has four fundamental links, so $K\phi=r^4\phi$. Under the sign change above, $\phi$ changes sign and $M$ becomes $M^{-1}$. This gives

$$
 Tu=r^4D\phi,\qquad
 \frac{\|Tu\|^2}{\|u\|^2}=r^8\frac{\int M|\phi|^2}{\int M^{-1}|\phi|^2}=r^8 .
$$

With the central convolution in the three-step matrix element truncated to the constant projector, the numerator is $r^8|\int M\phi|^2=0$ by translation invariance. For the exact transfer put $U=T/\lambda_0$. Its spectrum lies in $[0,1]$. In a unit test vector the second moment is $r^8/\lambda_0^2$. Jensen's inequality for $y^{3/2}$ bounds its third moment below by $r^{12}/\lambda_0^3$. Spectral contraction bounds it above by the second moment. Summing over an orthonormal basis bounds the error from all omitted spins by the upper endpoint in

$$
 645\,r^{12}/3^{3b}\ \le R\le\ 645\,r^8/b_0^2
 < 645/(5^8\cdot 52^2)<10^{-6}<1/5041 .
$$

For the full trace the rank-one transfer $D|1\rangle\langle1|D$ has zero excited weight. To bound its error, use $A\le 3^b K$ in the min–max principle. The electric vacuum of $K$ is simple. Dropping the gauge constraint bounds the sum of the other cubed electric eigenvalues from above. Row 2096 gives $r_k=I_{k+1}/I_1\le5^{-k}$ and $(k+1)^2\le4^k$. The product over the $b$ links gives

$$
 R\ \le S(3,6)\le (3^b/b_0)^3\big[(125/121)^b-1\big].
$$

By hand $19/100<r<1/5$ (row 2096), so the lower certificate is below threshold. The full upper certificate exceeds one since $3^b>4b_0$ and $(125/121)^b>125/121$. For the tighter printed endpoints the script sums the positive GL3 series through index 12. For $I_k$ its tail is at most term 13 divided by $1- (2/5)^2/[14(14+k)]$. It rounds the final fractions out using integers.

## Fixed thickness on growing tori

**PROVED (explicit specialization of row 1161).** Let $S_0(h,L)$ be the part of $S(h,L)$ from states fixed by all three spatial centre flips. On every torus in the stated family,

$$
 S(h,L)\ \ge\ S_0(h,L)\ \ge\ (L/2)^3 B^{-h},
 \qquad B=2^{16}3^{18}.                                      \tag{1}
$$

The construction of the trial vectors and the inverse-convolution estimate are from row 1161 (17)–(18), checked in row 1162 S20–S22 for $\beta\ge1$. The next bounds give the constants at $4/5$.

1. **Independent local variations.** Choose the $12$-plaquette based at each site with all three coordinates even. Keep its positive direction-1 link. There are $m=(L/2)^3$ selected links. Two of them cannot lie in one plaquette. On one slice of a long periodic time cylinder, condition on every other link. Conditionally, the selected links are independent. Each $v\in S^3$ has density relative to Haar proportional to $e^{k\cdot v}$, with $|k|\le6\beta$. Its selected $W_p$ equals $a\cdot v$ for an exterior unit vector $a$. The density is at least $e^{-12\beta}>3^{-10}$. Taking the infimum of the conditional mean square about any constant gives $\operatorname{Var}(W_p\mid{\rm exterior})\ge g$, where $g=(4\cdot3^{10})^{-1}$. We used the Haar variance $1/4$. Total variance gives the same Gram lower bound $g I$ for all linear combinations. As the time period tends to infinity at fixed $L$, the normalized transfer powers converge in trace norm to the simple vacuum projector. Thus $V^*V\ge g I$ for the columns $V_p=f_p\Omega$, where $\|\Omega\|=1$ and $f_p=W_p-\langle\Omega,W_p\Omega\rangle$. These columns are gauge invariant, centre neutral and orthogonal to $\Omega$.

2. **Cost on four links.** Keep $U=T/\lambda_0$ and set $a=D\Omega\ge0$. Then $D^{-1}\Omega=Ka/\lambda_0$ and $\langle a,Ka\rangle=\lambda_0$. The inverse quadratic form gives

   $$
   \langle f_p\Omega,U^{-1} f_p\Omega\rangle
    =\lambda_0^{-1}\|K^{-1/2} f_p K a\|^2\le C_1,
    \qquad C_1=4\cdot72^4.                                  \tag{2}
   $$

   Here are the constants in row 1161's argument. On each of the four links the half-trace shifts the representation degree $\ell=2j$ by one. The constant in $f_p$ also permits no shift. All exterior degrees are preserved. For an allowed output degree $s$, GL4 gives

   $$
   r_\ell/r_s\le 6[1+\ell(\ell+2)].
   $$

   For $s=\ell+1$ use $I_{\ell+1}/I_{\ell+2}=2(\ell+2)/\beta+I_{\ell+3}/I_{\ell+2}<(5/2)\ell+6$. The other ratios are at most one. Each output block receives at most $3^4$ input blocks. Apply Cauchy–Schwarz to their sum in $K^{-1/2}f_pK^{1/2}v$, with $v=K^{1/2}a$. For a fixed input, sum the squared norms of its output projections. They total at most $\|f_p\|_\infty^2$ times its squared norm, with $\|f_p\|_\infty\le2$. The resulting upper bound on the squared norm is

   $$
   3^4\,6^4\cdot4\ \langle a,[\prod_{e\in p}(1-\Delta_e)]K a\rangle ,
   $$

   since $-\Delta$ on the unit $S^3$ has eigenvalue $\ell(\ell+2)$ in degree $\ell$. For one link write $z=x\cdot y$. The kernel ratio after applying $1-\Delta$ is $1-\beta^2(1-z^2)+3\beta z$, since $\Delta z=-3z$ and $|\nabla z|^2=1-z^2$. Its absolute value is at most $1+3\beta<4$ here. The four-link kernel is therefore bounded in absolute value by $4^4 K(x,y)$. Positivity of $a$ bounds the form by $4^4\lambda_0$. Multiplication gives (2). One may first sum finitely many degree blocks. The weighted input sum is finite by the smooth convolution kernel. The squared output norms then give the inverse form on its domain by passage to the limit.

3. **Count with multiplicity.** Set $G=V^*V$ and let $P_V$ project onto the columns. The normalized spectral measure of $U^{-1}$ on this span assigns mass $m^{-1}\operatorname{Tr}(P_V E(J))$ to each spectral set $J$. It is a probability measure. In the orthonormal frame $VG^{-1/2}$ its mean is $m^{-1}\operatorname{Tr}(G^{-1}V^*U^{-1}V)\le C_1/g$, by (2). Here $V^*U^{-1}V$ is the matrix of the inverse quadratic form. Jensen's inequality for the convex function $y\mapsto y^{-h}$ gives $\operatorname{Tr}(P_V U^h)\ge m(g/C_1)^h$. The neutral excited trace contains this contribution. Finally $C_1/g=16\cdot3^{10}72^4=2^{16}3^{18}$. This proves (1). The columns come from four-link insertions in the interacting vacuum. Their full electric expansions can contain larger components.

For each fixed $h$, take $L=2\max\{h,B^{\lceil h/3\rceil}\}$. Equation (1) gives $S_0(h,L)\ge1$, already above $1/5041$. For $h=3$ the choice is $L=50\,779\,978\,334\,208$. On the tested side six, (1) also improves the full lower endpoint to $27/B^3>1.64\,10^{-39}$. As $L$ increases at fixed $h$, the total excited fraction tends to one. At the actual seed aspect $L=2h$, the lower bound is $h^3/B^h$. It tends to zero and leaves the one-box seed open.

## Where successive cuts stop

**PROVED (a neutral return that the seed must control).** On the true seed cube $L=2h$, work in the electric coordinates $A$ above. Write $b=3L^3$, let $\omega$ be its unit top eigenvector, and take the orthonormal pair

$$
 \xi_0=1,\qquad \xi_1=b^{-1/2}\sum_p 2W_p .
$$

The first state has empty electric support. Each term of the second has one four-edge component. Both states have zero centre flux and zero spatial momentum. Their one-step matrix element satisfies

$$
 \langle\xi_0,A\xi_1\rangle =
 \frac{2r^2}{\sqrt b}\int X\sinh(\beta X)\,dU_{\rm Haar}>0 .          \tag{3}
$$

Indeed $K^{1/2}\xi_1=r^2\xi_1$. The sign change sends $X$ to $-X$, and $\int X^2=b/4>0$. Thus even an empty electric cut can carry a contribution after subtraction of the physical vacuum.

**ARGUED (kill rule for the seed).** Already on these two directions, a seed at some $h\ge3$ requires

$$
 \sum_{i=0}^1\left[
 \frac{\langle\xi_i,A^h\xi_i\rangle}{\lambda_0^h}
       - |\langle\xi_i,\omega\rangle|^2\right] < \frac1{5041},
 \qquad L=2h .                                                   \tag{4}
$$

Each summand is nonnegative by spectral resolution. Their sum is at most $S(h,2h)$. Equation (5) of row 2096 bounds a single-cut event through one edge with a cost in the **spatial size**. Even granting full (E) and its extension from free boxes to periodic cuts, the occupied endpoint in (3) has size four. In (4) every intermediate cut must be summed over. Row 2096 gives no estimate below $1/5041$ for this vacuum-subtracted return. The small-torus test used translation differences and excludes this invariant sum. For the other consumer, `lean/gapchain/GapChain/Stage0.lean`, 225–231, asks for exponential time decay for every positive-time test along the specified cutoffs. Equation (1) concerns a trace at fixed bare coupling and does not refute that decay.

**Verification.** [The saved run](../ym4d-ecut-time/torus-results.txt) uses Python fractions and integer rounding. It took less than one second with one BLAS thread. The threshold decisions and the counterexample have the hand bounds above. For a separate arithmetic check, put $x_k=I_{k+1}/I_k$. GL4 gives $x_k=2/[5(k+1)+2x_{k+1}]$. Start with $0<x_9<1$ and take eight decreasing steps. The two endpoints for $r=x_1$ are $57356280/294329063$ and $239599247/1229525727$. These also give the printed enclosures. [TorusArithmetic.lean](../ym4d-ecut-time/TorusArithmetic.lean) specifies five groups of integer comparisons for those endpoints, the full upper bound, the threshold and $B$. Its intended trusted base is the ordinary Lean 4.36.0 kernel with Init and `decide`. No Lean executable was available here. Kernel replay is pending. The operator estimates are hand arguments and have not had a cross-provider check.

**Yardstick.** [Rows 2016–2017](gap-crux-carbon3-check-a-astra62.md) give the wide-family strong endpoint $123/250=0.492$ and $1/2$ on the restricted planar family. The weak endpoint remains existential above $2^{2800}$. This row supplies no in-band gap lemma.

RESULT: Refuted at $\beta=4/5$ for every fixed time thickness on the stated periodic volumes. Local plaquette insertions give enough neutral excited weight to violate the proposed bound. The one-box Theorem S seed and ExpClusters remain open. The successive-cut conversion stops by the kill rule at the neutral return (4).
