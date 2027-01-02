# Repo search

FINISH row 1921, research text at `4b54718ad`. In this note, `library/`, `lean/` and `gates/` refer to the repository folder `.claude/science/physics-loops/ym4d-hard-route-20261030/`. SA paths are relative to the Sussman–Alpoge source repository at the supplied revision `31a47c543775`.

- Searched the lane library first, then `origin/main` (`8b11ae2bb`), `pr/10114` (`f76f6c649`), `pr/10133` (`89faef229`), `pr/10134` (`1e70c7211`) and `pr/10141` (`c73ad7b17`). Terms included the row names, “large.field suppression rate”, “one.well” with “first.order”, “Wilson” with “bulk transition”, “van Enter … Shlosman” and “narrow.well plaquette”. Main's `research/mass-gap/library/gap-crux-fp.md` Proposition V excludes the strict seed given a narrow-well kink and the transfer hypotheses. Its check `research/mass-gap/library/gap-crux-fp-check.md` and `research/mass-gap/library/prior/gap-ves-read.md` distinguish van Enter–Shlosman's general statement from the worked three-dimensional U(1) case. In `research/mass-gap/library/prior/gap-tests-lit.md` 43, simulations give a bulk crossover for SU(2) and SU(3). The mixed-action study in `research/mass-gap/library/prior/gap-vir-lit.md` 41–43 reports a Wilson-axis crossover near 2.30 and a first-order line at nonzero adjoint coupling. Both statements have numerical evidence only. The pointwise curvature counterexample in `library/gap-mid-max.md` §7 uses a lattice Hessian at a chosen link configuration. It addresses a different quantity from the one-face identity derivative in (22). `docs/BETA6_DELTA_ANALYTIC_CLASS_FRONTIER_NOTE_2026-05-30.md` 194–196 describes a crossover. The soft-route `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_RECORD_RG_HYBRID_SKETCH.md` 167 on PR 10133 and `gates/net-tier-upper-chain-c3242879df.md` 47 on PR 10134 give a heuristic five-dimensional comparison.
- In the pinned lane, `library/gap-middle-fable.md` §§3–4 and `library/gap-middle-fable-check-astra62.md` prove a kink of at least $3/16$ per site in the $\phi_q$ direction and failure of every strict full seed there. The check proves PEEL by hand and leaves the ordinary trace and the entropy-balance location open. Searches for “moment.match … coexist”, “character projection”, “matched … character coefficients”, “coexist … Haar … norm”, “fresh.link … Hölder”, “log … log q” and “kink … Wilson source” found no matching statement of the new claims on the five refs. A separate search on all five refs for Haar $L^2$ pressure continuity and upper semicontinuity of latent heat returned no hit. A search there for “identity curvature” with “character tail” or “peak bound”, and “Casimir” with “tail mass”, also returned no hit. The Wilson character formula and its positive Bessel coefficients are in `YM4_sketch_500.tex` 2197–2243, indexed in `library/sa-index/chunk-02.md`. A separate polymer query hit `research/mass-gap/library/gap-sc-box.md` Lemma 3.3, the $400^{n-1}$ rooted count used in §7. The local `library/gap-band-mid-neon.md` §3 also uses axial Hölder for signed polymer bounds. Its check, row 1898, rejects the later application of a signed bound to an absolute integrand.
- The target-specific prior is absent. `library/prior/repo-search-2026-11-08.md` covers other suppliers. R11 in `library/open-registry.md` concerns relative thermal transport and R12 concerns a carry to the release floor. Neither is this single-weight problem. The last updates to `library/gap-band-ledger-opus.md` record the effective-action edge $11/25$ and the bare Wilson height $52021/100000$ at their respective period restrictions. `library/ladders/SU2.md` and `library/gap-middle-lit-luna.md` distinguish the open middle from the fixed-coupling strong range.

**Finding.** Add the ordinary plaquette source $h\,\operatorname{tr}U_p/2$ to both actions. Per site, the pressure jump in this source is less than $15/4$ for Wilson at $\beta=2$ and at least $81/16$ for every original TWIN at its specified transition. A smaller Wilson jump remains possible. At any fixed $\beta>0$, coexisting plaquette weights can reproduce any prescribed finite list of one-face Wilson integrals against square-integrable Haar probes, and derivatives at finitely many off-identity trace values, exactly. They approach Wilson in each Haar $L^p$ with $1\le p<2$. Sections 5–6 give the construction and compare the same source in both models.

## Plan

1. Read the goal, work rules, registry and the two endpoint and two TWIN notes. Trace the needed claims to their source lines.
2. Test candidate inequalities against the Wilson weight and the proved TWIN transition. Seek a phase conclusion at an order-one Wilson coupling.
3. If a phase conclusion remains open, prove a sharper necessary condition on a weight test. State its quantifiers and limits. Record any exact checks and each completed step here.

PROVED means a hand argument in this note, CITED an earlier input at its stated scope, ARGUED an inference with an open step, and GUESSED a proposed implication. This work grants no status.

**CITED inputs.** Sussman and Alpoge, with Claude and Codex, prove fixed-spacing Gibbs compactness in `YM4_sketch_500.tex` 418–469, the Wilson crossing kernel and gauge projection at 2773–2795 and 2834–2860, and the reflection fold at 2885–2899 and 2931–2942. The polymer theorem is at 1271–1347. Locators are `library/sa-index/chunk-01.md`, `library/sa-index/chunk-03.md` and `library/sa-index/obligations.md`. In `theorem_0_complete_account_raw_II.tex` 60440–60463 and 61205–61221 they give link reflection positivity and a chessboard bound. In `theorem_0_complete_account_raw_I.tex` 2704–2710 they expressly leave vacuum uniqueness and clustering outside their theorem. The quotations indexed in `library/lit-balaban.md` §3 concern, among other things, ultraviolet stability under small running couplings. They supply no middle-coupling input here.

The Wilson mean bounds used in (16) are prior results. The lower bound is ORD-S, `library/gap-sk-dual-neon.md` 265–284. The two loop equations and eight positive-semidefinite constraints for ISO-SD are in §7.1 of the same note. `library/gap-sk-dual-neon-check-opus.md`, Steps 6–7, checks the hypotheses. The exact rational upper bound is `IsoSD.limit4D2` in `lean/isosd/IsoSD.lean`. Row 1815’s receipt `library/gap-isosd-lean-astra62.md` records Lean's kernel with Mathlib, `propext`, `Classical.choice` and `Quot.sound`, without `native_decide`. It certifies the implication from the moment constraints. The Wilson derivation of those constraints is a hand proof. The new estimates below use no numerical run.

## 1. A Wilson test at bare coupling two

Write $x=\operatorname{tr}U/2$, $y=(1+x)/2$, and $\phi_q=y^q$. Use probability Haar measure $\nu$ on one copy of SU(2). Write $P(w)$ for log partition function per lattice site in the thermodynamic limit. There are six plaquettes per site. The unshifted Wilson weight is $u_\beta(x)=e^{\beta x}$. The original TWIN weight is $w_{q,J}(x)=e^{J\phi_q(x)}$. Its transition $J_t$ is the one proved in rows 1915–1917. Multiplying a plaquette weight by a positive constant leaves its Gibbs laws invariant. A Gibbs state satisfies the finite-link conditional laws of this action (the DLR equations). For an integer $n\ge3$, the full strict seed here means $Z(n,(2n)^3)/\lambda_0^n-1<1/5041$, where $\lambda_0$ is the largest transfer eigenvalue for spatial box $(2n)^3$.

**PROVED.** For any positive continuous plaquette weight $w$, every Gibbs state and every plaquette $p$ obey

$$
 \langle\phi_q(x_p)\rangle\ \le\
 R_q(w):=\left(\frac{\max w}{\min w}\right)^6\int y^q\,d\nu .
 \tag{1}
$$

Condition on all links except one edge of $p$. Six faces meet that edge. Their product divided by its Haar integral is at most the sixth power in (1). With the other three links fixed, Haar measure on that edge induces Haar measure on the holonomy. This proves (1) for periodic boxes of side at least three and for infinite-volume DLR states. The Wilson density comparison is already in `library/gap-crux-agy.md` 99. Theorem 3.1 in `library/gap-middle-agy.md` gives a sharper conditional cap bound for Wilson, checked at row 1919.

Under $\nu$, $y$ has density $8\sqrt{y(1-y)}/\pi$ on $[0,1]$. Put $z=1-y$ and use $(1-z)^q\le e^{-qz}$. Then

$$
 \int y^q\,d\nu\le (8/\pi)\int_0^\infty z^{1/2}e^{-qz}\,dz
 =4/(\sqrt\pi\,q^{3/2}).
 \tag{2}
$$

At $\beta=2$, (1) is less than $1/32$ for every integer $q\ge10^{280}$, since $e^{24}<3^{24}<10^{12}$. For the **original** TWIN weight at the transition of row 1917, a periodic-limit state has mean $\phi_q$ at least $1/16$ per plaquette, averaged over orientations. Thus the numerical test $R_q(w)<1/32$ fails there for **every** such $q$.

This rules out the ordered phase detected by this narrow-cap observable at Wilson coupling two. Two Wilson states can both obey the upper bound. In particular (1) gives no bound on the jump of the Wilson pressure.

## 2. Upper and lower bounds for the pressure

**PROVED.** On a free four-dimensional cube, for arbitrary bounded nonnegative functions $h_p$ of the oriented face holonomies,

$$
 \int\prod_p h_p(U_p)\,dU\ \le\ \prod_p \|h_p\|_{L^2(\nu)} .
 \tag{3}
$$

For direction $i$ let $T_i$ contain the faces that span $i$. Order them by increasing base coordinate $x_i$. The far transverse link of a face is fresh. No earlier face, including any other face of that layer, uses it. Integrating these links in reverse order shows that all the face holonomies in $T_i$ are independent Haar elements. This is the free-box form of the directional lists in row 1915, Lemmas FRESH and HALF. Each face is on two of the four lists. Write the integrand as the product of the four fourth roots of $\prod_{p\in T_i}h_p^2$ and use Hölder with exponent four. The four integrals factor as asserted.

For homogeneous $0<a\le w\le b<\infty$, put free boundaries on a torus by dropping at most $12L^3$ wrapping faces. The resulting change of log partition function is bounded by $12L^3\|\log w\|_\infty$. The limit exists. To see this, tile a free cube by disjoint cubes of side $n$, leaving boundary strips of width less than $n$. Omit faces between boxes and all faces meeting the strips. There are $O(L^4/n+nL^3)$ such faces, by counting the cut planes and strips. Each costs at most $\|\log w\|_\infty$ in the log integral. The remaining integrals are independent box integrals, and unused links have Haar mass one. For fixed $n$, the limsup and liminf of the pressure differ by at most $C\|\log w\|_\infty/n$. Send $n$ to infinity. In particular,

$$
 P(w)\le 3\log\int w^2\,d\nu . \tag{4}
$$

Hereafter write $F_q(s)=P(e^{s\phi_q})$. For $s\ge1$,

$$
 F_q(s)\ge\max\{0,\,6s-\tfrac92\log(qs)-C_0\},
 \qquad C_0=6/400+3\log(5\cdot40^3). \tag{5}
$$

In row 1915's tree lower bound, take the link angle radius $r=1/(40\sqrt{qs})$. The $3L^4+1$ remaining links each have mass at least $r^3/5$ in this ball. The four-link angle is at most $4r$, so $1-y\le4r^2$. Bernoulli's inequality gives $s\phi_q\ge s-1/400$ on every face. This proves (5) on taking the limit. The zero lower bound uses $e^{s\phi_q}\ge1$.

For Wilson, (4) and the Haar Jensen lower bound only bracket $P(u_\beta)$ between zero and $3\log\int e^{2\beta x}\,d\nu$. At $\beta=2$ the upper value is strictly positive by strict Jensen. A convex function can have a kink strictly between these two bounds. For example, a sufficiently small multiple of $(\beta-2)_+$ lies between them in a neighbourhood of two. They give no touching tangent or bound on the volume-normalized energy variance. The next steps use (4) where its exponent is sharp.

## 3. Where the original TWIN transition occurs

**PROVED.** Put $Q=\tfrac34\log(q\log q)$, with natural logarithms. For every integer $q\ge10^{280}$, the transition singled out by the forbidden slope interval in row 1915 obeys

$$
                 Q-5\ \le\ J_t\ \le\ Q+16 . \tag{6}
$$

This adds a $\tfrac34\log\log q$ term to the estimate in that row.

First, let $H_q(s)=\int(e^{s\phi_q}-1)\,d\nu$. For $s\ge1$,

$$
 c\,\frac{e^s}{(qs)^{3/2}}\le H_q(s)\le20\,\frac{e^s}{(qs)^{3/2}},
 \qquad c=\frac{4}{3\pi}(e^{-1/2}-e^{-1}). \tag{7}
$$

For the upper bound expand the exponential and apply (2) with $qk$. For $k\ge1$, $(k+1)(k+2)(k+3)\le24k^3$. Let $N$ have the Poisson law with mean $s$. Summing its series gives

$$
 \mathbb E\frac{1}{(N+1)(N+2)(N+3)}
 =\frac{1-e^{-s}(1+s+s^2/2)}{s^3}\le s^{-3}.
$$

Cauchy–Schwarz bounds the sum of $k^{-3/2}\Pr(N=k)$ over $k\ge1$ by $\sqrt{24}\,s^{-3/2}$. Since $4\sqrt{24/\pi}<20$, this proves the upper bound, also for $0<s<1$. For the lower bound use $0\le1-y\le1/(2qs)$. Its Haar mass is at least $4(qs)^{-3/2}/(3\pi)$ by the density in §1. On it $s\phi_q\ge s-1/2$. Subtracting one gives (7).

The Haar integral has a direct check independent of the Poisson expansion. As $s\to\infty$, $(qs)^{3/2}e^{-s}H_q(s)\to4/\sqrt{\pi}$, uniformly for integers $q\ge1$. On $z=1-y\le1/q$ put $u=qsz$. Bernoulli and the exponential bound give $1-u/s\le y^q\le e^{-u/s}$. Thus $s(y^q-1)\to-u$ for fixed $u$, and $s(y^q-1)\le-u/2$ for $0\le u\le s$. After scaling, the integrand tends to $(8/\pi)\sqrt u\,e^{-u}$ and is bounded by $(8/\pi)\sqrt u\,e^{-u/2}$. On $z>1/q$ use $e^{s y^q}-1\le s e^{s/e}y^q$ and (2). The scaled tail is at most $(4/\sqrt\pi)s^{5/2}e^{-(1-1/e)s}$. These estimates hold along every sequence $q\ge1$, giving the stated uniform limit.

For (6), since $\log q>560$, $2(Q-4)\ge\log q$, $Q-5>0$ and $Q+16\le2\log q$. Equations (4) and (7) give $F_q(Q)<3\log 21<12$ and $F_q(Q-4)\le60e^{-8}<3/16$. The latter uses $\log(1+v)\le v$ and $e>5/2$. Since $F_q\ge0$, convexity gives $F'_{q,+}(Q-5)<3/16$. By (5),

$$
 F_q(Q+16)\ge96-C_0-\tfrac92\log 2>96-64 .
$$

Here $5\cdot40^3<2^{19}$ and $\log2<1$. The secant from $Q$ gives $F'_{q,-}(Q+16)>(96-64-12)/16>3/8$. Row 1915 defines $J_t$ as the cut between differentiability points with slope below $3/16$ and those above $3/8$. These two secants trap that cut.

**Field-size consequence.** Fix $d\in(0,2]$. Uniformly for $x\le1-d$, $J_t\phi_q(x)\to0$. Thus

$$
 \frac{e^{J_t\phi_q(x)}}{e^{J_t}}\asymp
 (q\log q)^{-3/4}\asymp (qJ_t/2)^{-3/4}.
 \tag{8}
$$

The comparison constants are independent of $q$, for sufficiently large $q$ at fixed $d$. The Wilson coupling that gives the same quadratic term at the identity is $qJ_t/2$. The balance $e^{6J_t}r^9\asymp1$ uses $r\asymp(qJ_t)^{-1/2}$. At the radius $r=1/(40\sqrt q)$ used to prove contours, $e^{6J_t}\nu\{\alpha\le r\}^3\asymp(\log q)^{9/2}$. The last claim uses both Haar ball bounds, from the density $2\sin^2\alpha/\pi$ and the lower bound in (5).

For $1\le p<\infty$ fixed and $s=Q+O(1)$, the same cap and $(e^v-1)^p\le e^{pv}-1$ give

$$
 \int |e^{s\phi_q}-1|^p\,d\nu
 \asymp_p e^{ps}(qs)^{-3/2}
 \asymp_p(q\log q)^{3(p-2)/4}. \tag{9}
$$

Constants can depend on the bound on $|s-Q|$. Thus the original TWIN weights at $J_t$ approach the constant weight in every Haar $L^p$ with $p<2$. At $p=2$ their distance stays between two positive constants. Section 5 moves this construction to the exact low-spin data of Wilson at a fixed nonzero coupling.

## 4. A bounded background preserves the transition

**PROVED using the checked contour bound.** Fix numbers $0<a\le1\le b<\infty$. Let $B(x)$ be any continuous central weight with $a\le B\le b$. Write

$$
 F_B(t)=P(B e^{t\phi_q}),\qquad t\ge0.
$$

For all sufficiently large integers $q$, uniformly in $B$, there is a unique $T(B)$ such that $9/32\in\partial F_B(T(B))$. Here $\partial F$ is the interval from the left derivative to the right derivative. With $K=128(1+\log(b/a))$,

$$
 |T(B)-Q|\le K,\qquad
 F'_{B,-}(T(B))\le3/16<3/8\le F'_{B,+}(T(B)). \tag{10}
$$

The uniqueness in (10) concerns this one cut in the slope. The argument allows other jumps.

For the contour input keep exactly row 1915's labels. A T face has $1-x\le4/q$. An N face has $1-x>17/q$. A unit cell is GT if all 24 faces are T, GN if all are N, and bad otherwise. Let $\delta$ be the $1/L^4$ power of the probability that the bad event is copied into every cell. Row 1917's hand bound before summation, items 4–5 under “From the local bounds to BAD”, implies

$$
 \delta_{\rm pure}(q,t,L)\le C q^{-135/1024}\qquad
 (q\ge10^{280},\ L\ge4096\text{ even},\ t\ge0).
$$

Indeed, each term is bounded by $43^\alpha 320000^\gamma q^{(3/2)(\gamma-\alpha)}$ with $\gamma-\alpha\le-45/512$. There are fewer than $2^{25}$ terms, with fixed exponents. One may take $C$ to be the sum of these fixed prefactors. This uses the hand proof of PEEL in row 1917.

The ratio of the two Boltzmann products before normalization lies between $a^{6L^4}$ and $b^{6L^4}$. Hence $\delta_B\le(b/a)^6\delta_{\rm pure}$. This comparison is for the **fully copied event**, before taking its root. Comparing individual rare-event probabilities with a volume-independent factor would be invalid. The general-weight site-reflection chessboard inequality of rows 1915–1917 bounds the probability that $n$ specified cells are all bad by $\delta_B^n$. Their PAIR estimate with the integer contour-size correction applies. Write $\rho_T,\rho_N,\rho_B$ for fractions of GT, GN and bad cells, and $E=(6L^4)^{-1}\sum_p\phi_q(x_p)$. It gives

$$
 \mathbb E\rho_B\le\delta_B,\qquad
 \mathbb E(\rho_T\rho_N)\le4v+32v^2+8Lv^{L/2},\qquad v=6400\delta_B .
 \tag{11}
$$

For sufficiently large $q$, $v\le1/400$ uniformly. The envelope $L(6400(b/a)^6 Cq^{-135/1024})^{L/2}$ decreases in even $L\ge4096$ once its exponential base is at most $1/400$. Hence all three error terms tend to zero uniformly in $t,B,L$. The deterministic inequalities $\rho_T/8\le E\le 1/4000+\rho_T+\rho_B$ also carry over unchanged.

At a differentiability point $t>0$, $E$ converges in probability as $L\to\infty$ to $F'_B(t)/6$. This follows from exponential Markov bounds with $F_B(t+h)-F_B(t)$ and $F_B(t-h)-F_B(t)$, as in row 1917, because $B$ is held fixed. If the limit lay in $[1/32,1/16]$, then on the event that $E$ lies within $1/1000$ of it and $\rho_B\le1/1000$, one would have $\rho_T\ge29/1000$ and $\rho_N\ge491/1000$. The event has limiting lower probability at least $1-1000\sup_L\delta_B$. For $q$ large this contradicts (11). Thus the entire derivative interval $[3/16,3/8]$ per site is forbidden at differentiability points.

For the location, $F_q(t)+6\log a\le F_B(t)\le F_q(t)+6\log b$. Choose $q$ large enough that $Q-K>0$, $Q+K\le2\log q$, and (11) gives the preceding contradiction. These choices depend only on $a,b$. Equations (4) and (5) give $F_q(Q)<12$, $F_q(Q+K)>6K-64$, and $F_q(Q-K)\ge0$. The secants on the two sides of $Q$ give

$$
 F'_{B,+}(Q-K)\le(12+6\log(b/a))/K<3/16,\qquad
 F'_{B,-}(Q+K)\ge6-(76+6\log(b/a))/K>3/8.
$$

A finite convex function has monotone one-sided derivatives and is differentiable off a countable set. The derivative gap and these two secants prove (10).

We also need the location as a function of $B$. Put $m_*=9/32$ and $d_*=3/32$. By (10), the function $F_B(t)-m_*t$ exceeds its value at $T(B)$ by at least $d_*|t-T(B)|$ for every $t\ge0$. For another background $D$ in the same bounds, the weight comparison gives $|F_B(t)-F_D(t)|\le6\|\log B-\log D\|_\infty$ at every $t$. Apply the first bound at $T(D)$ and use minimality for $D$. The result is

$$
 |T(B)-T(D)|\le (12/d_*)\,\|\log B-\log D\|_\infty . \tag{12}
$$

This estimate allows us to impose exact Wilson data at the transition, where the pressure itself has no derivative in $t$.

## 5. Coexistence with exactly the low Wilson coefficients

**PROVED.** Fix any $\beta>0$, for example $\beta=2$, and any integer $M\ge0$. One may also fix a finite list of real central probes $f_i\in L^2(\nu)$, and finitely many distinct points $\xi_i\in[-1,1)$ with derivative orders $r_i\ge0$. For all sufficiently large integers $q$ there is a positive real analytic one-plaquette weight $W_q$ on the same four-dimensional SU(2) lattice with these properties.

1. It is strictly increasing in $x$, has strictly positive character coefficients and has site and link reflection positivity.
2. The coefficients of spins $0,1/2,\ldots,M/2$ equal those of $u_\beta=e^{\beta x}$ **exactly**. Every specified integral $\int f_i W_q\,d\nu$ equals its Wilson value. This includes the masses of any fixed finite list of Haar caps. At each $\xi_i$, all derivatives through order $r_i$, including the value, also agree exactly.
3. It has two translation-invariant Gibbs states. Its pressure has a slope jump of at least $3/16$ per site for $h\mapsto P(W_q e^{h\phi_q})$ at $h=0$. Its full strict thermal seed fails at every integer size $n\ge3$. Section 6 also tests the ordinary plaquette trace.
4. $W_q\to u_\beta$ in Haar $L^p$ for each $1\le p<2$. The $L^2$ distance stays bounded above and bounded away from zero. The log weights converge in every finite Haar $L^p$, $p\ge1$. On each fixed $[-1,1-d]$, $d>0$, the weights converge with every fixed number of derivatives.

The statements about coefficients refer to the **one-face Boltzmann function**, before integrating the lattice. Including spin zero also fixes its Haar normalization. Dividing both weights by this common mass gives the same theorem for normalized densities.

**Proof.** Write $\chi_j$ for the character of spin $j/2$, so its degree as a polynomial in $x$ is $j$. The formula $\chi_j(\cos\alpha)=\sin((j+1)\alpha)/\sin\alpha$ and Haar density $2\sin^2\alpha/\pi$ give orthonormality. The recurrence $\chi_1\chi_j=\chi_{j+1}+\chi_{j-1}$, with $\chi_{-1}=0$, shows that the coefficient of $\chi_j$ in $e^{\beta\chi_1/2}$ is at least $(\beta/2)^j/j!>0$. Products of characters have nonnegative multiplicities by tensor product decomposition.

Set $a=e^{-\beta}/2$, $b=e^\beta+1$. Choose $K$ from (10) and put $I_q=[Q-K,Q+K]$. On this interval the excess $e^{s\phi_q}-1$ has Haar $L^1$ norm tending to zero uniformly, by (7). We seek $B_s$ close to $u_\beta$ such that $B_s e^{s\phi_q}$ matches the prescribed data for each $s\in I_q$.

Put $H(x)=\prod_i(x-\xi_i)^{r_i+1}$. Let $h_s$ be the polynomial of degree less than $\deg H$ whose derivatives at the $\xi_i$ agree through order $r_i$ with those of $u_\beta(e^{-s\phi_q}-1)$. With no points, set $H=1,h_s=0$. The interpolation map is invertible since its kernel consists of polynomials divisible by $H$ and its two spaces have equal finite dimension. The data tend to zero uniformly in $s$. Indeed on $x\le1-d$ the $k$-th derivative of $y^q$ is bounded by $q^k(1-d/2)^{q-k}$ for $q>k$, and $s=O(\log q)$. The chain rule gives the same convergence to zero for the derivatives of $e^{\pm s\phi_q}-1$. Each fixed polynomial norm of $h_s$ therefore tends to zero. Endpoints at $-1$ are included by taking a neighbourhood with $0<d<2$.

Collect the characters $\chi_0,\ldots,\chi_M$ and all given probes into one list $l_1,\ldots,l_k$, discarding linear dependencies in $L^2(\nu)$. Choose polynomials $p_1,\ldots,p_k$ such that $G_{ij}(0)=\int l_i H^2p_j\,d\nu$ is invertible. Such polynomials exist. Otherwise a nonzero linear combination $l$ of the probes would annihilate $H^2 p$ for every polynomial $p$. Polynomials approximate continuous functions uniformly on $[-1,1]$, so the finite signed measure $lH^2\,d\nu$ would vanish. The zero set of the nonzero polynomial $H$ has Haar measure zero. This contradicts independence of the $l_i$.

Use the correction $B_s=u_\beta+h_s+H^2\sum_{j=1}^k c_j(s)p_j$. The point and derivative data for $B_s e^{s\phi_q}$ already hold. The linear system for the prescribed integrals has matrix and right side

$$
 G_{ij}(s)=\int l_i H^2 p_j e^{s\phi_q}\,d\nu,\qquad
 v_i(s)=\int l_i\,[u_\beta-(u_\beta+h_s)e^{s\phi_q}]\,d\nu .
$$

For fixed $l\in L^2(\nu)$, $\int |l|(e^{s\phi_q}-1)\,d\nu\to0$ uniformly on $I_q$. Indeed the part with $|l|\le A$ costs at most $A H_q(s)$. On its complement Cauchy–Schwarz gives $\|l\mathbf1_{|l|>A}\|_2\,\|e^{s\phi_q}-1\|_2$. The second factor is uniformly bounded by (9). First choose $A$ large, then $q$. Consequently $G(s)\to G(0)$ and $v(s)\to0$ uniformly. Inversion is continuous at the fixed nonsingular matrix, so $c(s)=G(s)^{-1}v(s)$ tends uniformly to zero. At fixed $q$ it also varies continuously with $s$, by dominated convergence and inversion. For character probes alone one can take $p_j=\chi_j$ in the corresponding indexing. $G(0)$ is then their positive Gram matrix with measure $H^2\,d\nu$.

The polynomial $B_s-u_\beta$ has degree bounded independently of $q,s$. All its coefficients and its first derivative tend to zero uniformly. Take $q$ large enough that $a\le B_s\le b$, that $B_s'>0$ using $u_\beta'\ge\beta e^{-\beta}$, and that its finitely many changed character coefficients stay strictly positive. Higher coefficients equal the Wilson ones. These choices work on all of $I_q$. For this fixed $q$, $T(B_s)-s$ is continuous by (12). It is nonnegative at $Q-K$ and nonpositive at $Q+K$ by (10). Take a zero $s_q$. Set $B=B_{s_q}$ and $W_q=B e^{s_q\phi_q}$. This is the promised weight at its transition. All temperature or source derivatives used in (10) hold the chosen $B$ fixed. The interpolation serves only to choose the weight.

There is a second check on this choice of parameter. On each sufficiently large even torus vary $s$ until the mean of $V^{-1}\sum_p\phi_q$ at $B_se^{s\phi_q}$ equals $m_*=9/32$. This mean is continuous. At each endpoint of $I_q$, freeze the endpoint's $B_s$ and take the finite-box secant to $Q$. The endpoint secants converge to the infinite-volume secants. Section 4 puts these strictly on opposite sides of $m_*$. By convexity the two endpoint means also straddle $m_*$ for large boxes. Along a subsequence the selected $s_L$ tend to some $s\in I_q$. At fixed $B_{s_L}$, the finite-box tangent under $s_L\mapsto s_L+h$ adds $h m_*$. The difference between each moving normalized log integral and its counterpart with $B_s,s$ is at most $6(\|\log B_{s_L}-\log B_s\|_\infty+|s_L-s|)$. Pass to the limit for each $h$ near zero to obtain $m_*\in\partial F_{B_s}(s)$. This finite-box argument also selects a matched weight at coexistence.

The exponential factor has nonnegative coefficients and a positive trivial coefficient, as in row 1917. The product preserves strict positivity of every coefficient. For Wilson and the spike, the sum of each character coefficient times its dimension equals the value at the identity by the nonnegative tensor expansion. Since $|\chi_j|\le j+1$ and the modification of $B$ is a finite polynomial, the expansions converge absolutely and uniformly. The product kernel on a link reflection plane is therefore a positive Gram kernel. Gauge averaging on both arguments preserves it. The site cut uses the positive half factors. The transfer proof in row 1917 applies to $B e^{t\phi_q}$ for $t$ in an open neighbourhood of $s_q>0$. Its kernel is continuous, pointwise strictly positive, positive as an operator, and depends continuously on $t$ in uniform norm. The trace formula counts the same faces and the insertion for $\phi_q$ is bounded by one. Thus the full finite-box seed is continuous. A strict seed would give a locally uniform bound on $L^{-4}\operatorname{Var}(\sum_p\phi_q)$ along the doubling boxes by Theorem S and REG. This would give a differentiable $F_B$ at $s_q$, against (10). Section 6 takes limits from both sides to obtain the two Gibbs states at the same transition.

Finally $W_q-u_\beta=B(e^{s_q\phi_q}-1)+(B-u_\beta)$. Use $a\le B\le b$, (9) and uniform convergence of $B-u_\beta$, with the reverse triangle inequality for the lower $L^2$ bound. For the log, the spike is just $s_q y^q$. Applying the integral proof of (2) at the real exponent $pq$ gives its $L^p$ norm at most $s_q[4/(\sqrt\pi(pq)^{3/2})]^{1/p}$. It tends to zero for each finite $p$. The off-identity derivative claim follows from the same derivative estimate as for $h_s$.

## 6. The ordinary plaquette trace separates the phases

**PROVED.** For the original TWIN model at the $J_t$ of row 1915, for **every** integer $q\ge10^{280}$, there are translation- and lattice-rotation-invariant Gibbs states with

$$
        |\mu_-(x_p)|\le1/32,\qquad \mu_+(x_p)\ge7/8. \tag{13}
$$

In particular $h\mapsto P(e^{J_t\phi_q+h x})$ has a slope jump of at least $81/16$ per site at $h=0$. This is the Wilson **source direction in the TWIN model**. Row 1917, paragraph “What the counterexample rules out”, left the use of $x_p$ as a separate question.

Use differentiability points $t$ below and above $J_t$ tending to it. By (6) we may keep $t\le2\log q$. At the points below it, $E$ in (11) is at most $1/30$ with probability tending to one as the box grows, by concentration and $F'_q(t)/6\le1/32$. At the points above it, $E\ge3/50$ with probability tending to one since $F'_q(t)/6\ge1/16$. For the unmodified TWIN use the sharper intermediate hand bound $\delta<10^{-7}$ from item 5 of row 1917. In (11), $v<1/1500$ and $8Lv^{L/2}\le8\cdot4096/1500^4<1/100000$ by monotonicity in even $L\ge4096$. Since $4/1500+32/1500^2+1/100000<1/350$, we may use $\delta_0=10^{-7}$, $\pi_0=1/350$ for $\mathbb E\rho_B$, $\mathbb E(\rho_T\rho_N)$.

Above $J_t$, on $E\ge3/50,\ \rho_B\le1/200$, we have $\rho_T\ge3/50-1/4000-1/200>1/20$. Thus

$$
 \limsup_L \mathbb E(1-\rho_T)\le20\pi_0+201\delta_0<3/50 .
$$

Indeed $\rho_N\le20\rho_T\rho_N$ on this event and the bad-fraction exception costs at most $200\delta_0$. At least a fraction $\rho_T$ of all faces have $x_p\ge1-4/q$. The liminf of the mean trace per plaquette is at least $1-4/q-2(3/50)>7/8$.

Below $J_t$, on $E\le1/30,\ \rho_B\le1/100$, we have $\rho_N\ge1-8/30-1/100>7/10$. Consequently

$$
 \limsup_L \mathbb E(1-\rho_N)\le (10/7)\pi_0+101\delta_0<1/240 .
$$

A specific face is N whenever a chosen incident cell is GN. By translation invariance, the probability that one of the six faces at a fixed link is outside N is at most $6\mathbb E(1-\rho_N)$.

It remains to determine the trace when all six faces are N. Fix the outside of this link. Let $D$ be that event in its Haar variable $U$, with the six functions denoted $\phi_i$. Each face is Haar when $U$ is Haar. Thus $\nu(D^c)\le258q^{-3/2}$ by the cap bound $43q^{-3/2}$ from row 1917. On $D$, $\phi_i\le1/4000$. The restricted, unnormalized single-link density $g=\mathbf1_D\exp(t\sum_i\phi_i)$ satisfies the exterior-uniform bound

$$
 \int|g-1|\,dU
 \le 258q^{-3/2}+ 24t\,e^{6t/4000}q^{-3/2}
 \le306/\sqrt q<1/1000. \tag{14}
$$

Use $0\le e^v-1\le v e^v$, (2), $t\le2\log q$, $\log q\le\sqrt q$, and $12/4000<1/2$. The Haar mean of each incident $x_p$ is zero. Its restricted conditional mean has modulus at most $1/999$, after division by $\int g$. Hence the limsup of the modulus of its low-side mean is at most $6/240+1/999<1/32$. Formula (14) is needed here. A small value of $\phi_q$ alone allows $x$ near one.

Take diagonal sequences of periodic boxes at the two sets of $t$'s so that the preceding bounds hold in the limit. Periodic extension and compactness give states $\mu_-,\mu_+$. For a finite set of links, the conditional expectation of a continuous cylinder function is a ratio of finite integrals of continuous functions. Its denominator is bounded away from zero for $t$ in a fixed compact neighbourhood of $J_t$, at fixed $q$. Test a conditional identity against any fixed exterior cylinder function. Its finite support fits inside the torus for all sufficiently large boxes. The identity passes to the limit with $t\to J_t$, as in the outline's fixed-spacing proof. Symmetry passes as well. The bounds just obtained give (13).

To check the source direction, put $\bar x=(6L^4)^{-1}\sum_p x_p$. The finite-volume lower tangent inequality between $(t,0)$ and $(J_t,h)$ adds $6(J_t-t)\langle E\rangle+6h\langle\bar x\rangle$ to the pressure at $(t,0)$. Let the boxes grow on each chosen sequence. The first term tends to zero, since $0\le E\le1$, and the pressures at $(t,0)$ tend to $F_q(J_t)$ by the same bounded-slope estimate. Each $6\mu_\pm(x_p)$ is therefore a subgradient at $h=0$. Their separation is at least $6(7/8-1/32)=81/16$.

**The same direction for the matched weights.** In (11) both expectation bounds tend to zero uniformly in $B,t$ as $q\to\infty$. The preceding high-side argument gives $\mu_+(x_p)\to1$. On the low side the probability of $D$ tends to one. At fixed $q$ each boundary level $1-x=17/q$ has zero mass in a limiting Gibbs state, since its one-link law has a density with respect to Haar. The finite-box estimates for $D$ therefore pass to that state. Choose $t$ near $T(B)$ with $t\le2\log q$, as in §4. Conditional on the exterior and $D$, the link density is now proportional to $g\prod_{i=1}^6 B(x_i)$. For a chosen incident face, its probability of $x_p\le0$ is at least

$$
 \left(\frac a b\right)^6
       \frac{1/2-\nu(D^c)}{1+\int|g-1|\,dU}.
$$

The numerator uses $g\ge1$ on $D$ and the Haar hemisphere mass $1/2$. The denominator uses (14). After removing the conditioning on $D$, the low phase gives this hemisphere probability at least $(a/b)^6/4$ for all sufficiently large $q$. The two mean traces then differ by at least $(a/b)^6/8$. The same tangent proof gives a strictly positive Wilson-source kink for $W_q$, including when its low character coefficients and specified off-identity samples match Wilson exactly. This step concerns the pressure with $W_q$ held fixed before applying the source.

The limiting states can also be identified locally. Any subsequential limit of the high phases has identity holonomy on every plaquette, since $x_p\le1$, $\mu_+(x_p)\to1$ and there are countably many plaquettes. Every subsequential limit of the low phases satisfies the Wilson Gibbs equations at the prescribed $\beta$. To see this, fix one link. Given the exterior and $D$, its density is proportional to $g\prod B(x_i)$. By (14), $a\le B\le b$ and $B\to u_\beta$ uniformly, this normalized density tends in total variation to the Wilson conditional density, uniformly in the exterior. The unnormalized $L^1$ error is at most $b^6\int|g-1|+6b^5\|B-u_\beta\|_\infty$ and the Wilson normalizer is at least $a^6$. Removing $D$ in an expectation of a test $|f|\le1$ costs at most $2\mu_-(D^c)\to0$. Wilson single-link conditional expectations preserve continuous cylinder functions, so each limit satisfies all single-link equations.

For completeness these imply the finite-link DLR equations here. Disintegrate over the exterior of any finite link set. For almost every exterior the conditional law is invariant under each Wilson single-link redraw in that set. This follows by multiplying each conditional identity by exterior cylinder functions and using a countable determining family. One systematic sweep redraws all its links with joint transition density bounded below by $e^{-12\beta n}$ times product Haar, where $n$ is the number of links. Each redraw has density at least $e^{-12\beta}$ for every value of the other links. Splitting off this common Haar fraction makes the sweep a strict total-variation contraction on probability measures. The finite-volume Wilson conditional law is invariant by each redraw and therefore is the unique invariant law of the sweep. This identifies the conditional law for almost every exterior, without any uniqueness assumption on the infinite Wilson system.

**Fluctuations along the original $J$ axis.** For the unmodified TWIN put $X=\sum_p x_p$, $Y=\sum_p\phi_q(x_p)$, $V=L^4$, $G_L(t)=\operatorname{Var}_t(X)/V$. Every open interval $I\subset(0,\infty)$ about $J_t$ satisfies

$$
       \liminf_{L\to\infty,\ L\ {\rm even}}\ \int_I G_L(t)\,dt
       \ \ge\ \frac{(81/16)^2}{6}>4 . \tag{15}
$$

Choose two fixed differentiability points in $I$, on opposite sides and close enough to use (13)'s finite-box bounds. The liminf of the difference of their per-site means of $X$ is at least $81/16$. Differentiate the finite-box mean in $t$. Its derivative is $\operatorname{Cov}(X,Y)/V$. Integrating Cauchy–Schwarz in the box law and then in $t$ bounds the squared difference by $(\int_I G_L)(\int_I F_{q,L}'')$. The second integral is at most six because $F_{q,L}'\in[0,6]$. Squaring the separation gives (15). A volume-uniform, locally $J$-uniform summable bound on the connected correlations of $x_p$ would bound $G_L$. The integral in (15) would then tend to zero with the interval length. This also rules out such clustering of $x_p$ along the original one-parameter TWIN family.

**A quantitative exclusion at Wilson coupling two.** Define the per-site jump in the ordinary plaquette direction by

$$
 \Delta_x(w)=\partial_{h,+}P(w e^{hx})\big|_{h=0}
              -\partial_{h,-}P(w e^{hx})\big|_{h=0}.
$$

**PROVED with CITED Wilson bounds.** The comparison for the same source is

$$
 0\le \Delta_x(u_2)
 \le 6\left(\frac{8123}{9999}-\frac{3+e^{-4}}{16}\right)
 <\frac{15}{4}
 <\frac{81}{16}\le\Delta_x(e^{J_t\phi_q})
 \quad(q\ge10^{280}). \tag{16}
$$

In particular, the order-one Wilson law excludes an ordinary-plaquette latent heat as large as that of any original TWIN at its stated transition. The bound has room for a smaller jump.

For the Wilson part, take differentiability points of $P(u_\beta)$ tending to two from each side. At a fixed such point, convexity traps each even-box derivative between the two box secants, so it converges to the pressure derivative. Choose growing even boxes along both parameter sequences to approximate the two one-sided slopes at two. The per-site box derivatives are six times the ordinary plaquette mean. Theorem ORD-S gives the lower bound $(2\beta-1+e^{-2\beta})/(8\beta)$ on each of those boxes. For the upper bound, take a subsequence of the twelve bounded local moments in ISO-SD. Its two Schwinger–Dyson identities are polynomial in the moments and $\beta$, so they pass at $\beta=2$. Seven Gram or reflection bounds are closed at each size. The eighth has error $2^{-k}(u-1)$ for side at least $2^k+2$, uniformly in $\beta$, and passes by letting $k$ grow. This gives the exact feasibility hypotheses of the cited theorem at $\beta=2$ on **each** side. It gives the upper bound $8123/9999<13/16$. This proves (16) without identifying either slope with the mean of a box held exactly at two. The cited inputs are Theorem 4 and §7.1 of row 1787, Steps 6–7 of check 1811, and the row 1815 kernel certificate listed above.

## 7. A sufficient Haar-norm test and its Wilson value

**PROVED, with the abstract polymer theorem CITED.** For positive continuous $w$ set $\widehat w=w/\int w\,d\nu$. A sufficient condition for $h\mapsto P(w e^{h\psi})$ to be real analytic near zero, for each bounded continuous real central $\psi$, is

$$
                  \|\widehat w-1\|_{L^2(\nu)}<\frac1{421e}. \tag{17}
$$

This gives a phase test with a positive conclusion and determines the least Haar exponent for such an open ball **centred on the constant density**.

In a free cube, put $f_h=\widehat w e^{h\psi}-1$. For all complex $h$ in some disc about zero, $\|f_h\|_2\le\epsilon<1/(421e)$. Indeed $\|f_h-f_0\|_2\le\|\widehat w\|_2(e^{|h|\|\psi\|_\infty}-1)$. Expand the product of $1+f_h$ over faces. In a selected set, different components under shared-link adjacency use disjoint Haar variables. This is the polymer representation of row 683. A connected set $A$ has activity $z_A=\int\prod_{p\in A}f_h(U_p)\,dU$. By (3) on the absolute integrand, $|z_A|\le\epsilon^{|A|}$. A face meets at most twenty other faces at a link, and at most $400^{n-1}$ connected sets of $n$ faces contain a given face, by the spanning-tree walk of row 683, Lemma 3.3. Thus

$$
 \sum_{C\ {\rm incompatible\ with}\ A}|z_C|e^{|C|}
 \le 21|A|\,\frac{e\epsilon}{1-400e\epsilon}<|A|.
$$

The count includes $A$ itself. The finite-polymer theorem of Sussman and Alpoge now gives a holomorphic log partition function on the disc and bounds its modulus by $\sum_A |z_A|e^{|A|}$, at most $6L^4 e\epsilon/(1-400e\epsilon)$. The branch equals the real log on the real diameter by the real connected expansion. Adding the constant contribution of $\int w$ preserves the bound per site up to a fixed constant. Cauchy estimates on smaller discs give locally uniformly convergent subsequences of the normalized logarithms, by diagonal extraction of the Taylor coefficients. All limits agree on the real diameter by the free-box limit in §2, hence agree throughout by the identity theorem. This proves (17). The abstract logarithm and rooted bound are in the outline, 1150–1174 and 1271–1347, located by chunk 01 and the obligations index. The connected-set count and factorization are Lemmas 3.2–3.3 of `library/gap-sc-box.md`.

Every original TWIN at $J_t$ fails (17), since it has a pressure kink. For $1\le p<2$, (9) gives $\|\widehat w_{J_t}-1\|_p\to0$. Therefore every $L^p$ ball about the constant density contains a weight with a kink, even in the ordinary $x$-source direction by (13). On probability Haar, $\|f\|_2\le\|f\|_p$ for $p\ge2$. These facts prove the exponent assertion. They do not give an optimal radius in (17).

At Wilson coupling two the sufficient inequality **fails**. Orthonormality of $\chi_1=2x$ gives

$$
 \|\widehat u_2-1\|_2\ge
 \frac{2\int x\sinh(2x)\,d\nu}{\int e^{2x}\,d\nu}
 \ge e^{-2}>\frac1{421e},
$$

using $x\sinh(2x)\ge2x^2$, $\int x^2\,d\nu=1/4$. The expansion is around independent Haar links. Already its one-face norm exceeds the permitted radius at two.

## 8. A number that measures concentration in small Haar caps

For $0<r\le1$ put $C_r=\{1-y\le r\}$ and define

$$
 {\cal C}(w)=\sup_{0<r\le1}
       \frac{\int_{C_r}\widehat w^{\,2}\,d\nu}{\sqrt{\nu(C_r)}} .
 \tag{18}
$$

**PROVED.** At order-one Wilson coupling two, ${\cal C}(u_2)\le e^4$. For every original TWIN in (6), ${\cal C}(e^{J_t\phi_q})>e^4$. More precisely, at $t=J_t$ it grows at least as a fixed positive constant times $(q\log q)^{3/4}$. The same growth holds for each matched family in §5 with constants allowed to depend on its fixed data.

For Wilson, the Haar mean of $e^{2x}$ is at least one by Jensen. The square of the normalized weight is at most $e^4$. For TWIN take $r=1/(2qt)$. The cap used in (7) has mass at least $(qt)^{-3/2}/3$ and $e^{t\phi_q}\ge e^{t-1/2}$ on it. By (6), $(\log q)/2\le t\le2\log q$ and

$$
 H_q(t)\le 20\cdot 2^{3/2}e^{16}(q\log q)^{-3/4}<1 .
$$

For the last inequality use $e<3$, $q\ge10^{280}$. The Haar normalizer is at most two. Substitution into (18), using $t\ge Q-5$, gives

$$
 {\cal C}(e^{t\phi_q})\ge
 \tfrac14 e^{2t-1}\sqrt{\nu(C_r)}
 \ge (q\log q)^{3/4}/(16e^{11})>e^4.
$$

For $W_q$, use $B\ge a$, its exact Haar normalizer $\int u_\beta\,d\nu$ and $s_q=Q+O_\beta(1)$. These bounds show what the matched large-field probes omit. A cap of vanishing Haar mass carries a fixed positive part of $\int\widehat W_q^{\,2}\,d\nu$.

## 9. What the second moment controls at coupling two

**PROVED.** Some $\epsilon>0$ has the following property for every positive continuous central weight $w$.

$$
 \|\widehat w-\widehat u_2\|_2<\epsilon
       \quad\Longrightarrow\quad \Delta_x(w)<15/4 . \tag{19}
$$

Thus even an $L^2$ neighbourhood of the order-one Wilson weight excludes the latent heat of the original TWIN in the ordinary plaquette direction. The proof supplies existence of the radius. Its size depends on finite source secants of the Wilson pressure.

First fix any reference $a\le u\le b$ with $a>0$. Put $d=\|w-u\|_2$, $K_+=(b/a)^{24}/a$, $K_-=(2/a)(2b/a)^5$. For $d<a/8$ and $K_-d<1/2$,

$$
 6\log(1-K_-d)\le P(w)-P(u)\le6\log(1+K_+d). \tag{20}
$$

For the upper bound expand the ratio in a free cube with $H=(w-u)/u$. For a set $S$ of faces, condition in the law of $u$ on all links except the links of $S$. At most $24|S|$ faces touch those links. The joint conditional density on them is at most $(b/a)^{24|S|}$ times product Haar. Apply (3) to the factors $|H(U_p)|$ on $S$, setting all other factors to one. This costs at most $(K_+d)^{|S|}$. Sum over $S$.

For the lower bound set $v=\min(w,u)$. Replace $u$ by $v$ one face at a time. Fix one edge of the face under replacement and hold its exterior fixed. At most five other face factors meet the edge. All are bounded above by $b$. Each is at least $a/2$ outside an edge-Haar set of mass at most $4d^2/a^2$, since each incident face is Haar under the edge integration. If there are $k$ other factors, the old integral on the edge is at least $a(a/2)^k/2$ by the union bound and $d<a/8$. The loss at the replacement is at most $b^k\int(u-v)\,d\nu\le b^k d$. The ratio for this one replacement is at least $1-K_-d$ in every exterior. Telescope over the faces and use $Z(w)\ge Z(v)$. Taking the pressure limit gives (20).

For $|h|\le1$, apply (20) to $w e^{hx},u e^{hx}$, using $a/e,e b$ for the reference bounds and $e d$ for the distance. Thus the pressures converge uniformly on this source interval as $d\to0$. Convexity bounds $\Delta_x(w)$ above by

$$
 \frac{P(w e^{hx})-2P(w)+P(w e^{-hx})}{h}\quad(0<h\le1).
$$

Pass first to $\limsup_{w\to u}$ in $L^2$, then send $h$ down to zero. This gives $\limsup\Delta_x(w)\le\Delta_x(u)$. Multiplying a weight by a constant leaves this jump invariant. The strict bound (16) at $\widehat u_2$ proves (19).

**An explicit radius for excluding the original TWIN jump.** Every positive continuous central $w$ obeys

$$
 \|\widehat w-\widehat u_2\|_2< e^{-210}
 \quad\Longrightarrow\quad \Delta_x(w)<5<81/16 . \tag{21}
$$

Use (20) at $h=0$ and $h=-1/4$, with references $\widehat u_2 e^{hx}$. For both, $a=e^{-5}, b=e^3$ suffice since $1\le\int e^{2x}\,d\nu\le e^2$. The tilted distances are less than $e\,e^{-210}$. Both $K_+$ and $K_-$ are at most $e^{197}$. Each pressure error is less than $12e^{-12}$, using $-\log(1-z)\le2z$ for $0\le z\le1/2$. The backward pressure secant with step $1/4$ therefore differs from the Wilson secant by less than $96e^{-12}<1/14$. On $7/4\le\beta\le2$ the per-site derivative of each Wilson box pressure exceeds $6(1/4-1/(8\beta))\ge15/14$ by ORD-S. Integrate across this interval and take the box limit. The backward secant for $\widehat w$ exceeds one, so its left derivative exceeds one. Its right derivative is at most six by $x\le1$. This proves (21) with an explicit, conservative radius.

**How numerical curvature can enter a finite test.** Suppose $w$ is positive and analytic in $x$ on $[-1,1]$, with nonnegative character coefficients. Write $c_j(w)=\int\chi_j\widehat w\,d\nu$ and $\kappa(w)=(\log w)'(1)$. For $M\ge2$ put $D_M=(M+1)(M+2)(M+3)$. Under the two bounds below, the ordinary plaquette jump is less than five.

$$
 \kappa(w)\le 2,\qquad
 \left(\sum_{j=0}^M |c_j(w)-c_j(u_2)|^2\right)^{1/2}
       +\frac{280}{D_M}<e^{-210}. \tag{22}
$$

Wilson satisfies (22) for all sufficiently large $M$. For the original TWIN, $\kappa=qJ_t/2>2$ by (6). To prove the implication, use $|\chi_j|\le j+1$ and $0\le c_j\le j+1$. The angle formula in §5 gives

$$
 \widehat w(1)=\sum_j(j+1)c_j,\qquad
 3\kappa(w)\widehat w(1)=\sum_j(j+1)j(j+2)c_j .
$$

For the second identity write $\chi_j(\cos\theta)=\sum_{m=0}^j e^{i(j-2m)\theta}$ and differentiate twice at $\theta=0$. Termwise differentiation is valid. Each $c_j$ is the difference of two cosine Fourier coefficients of the smooth periodic function $\widehat w(\cos\theta)$ by the Haar formula in §5. Integration by parts gives decay faster than any inverse power. The characters are complete for central functions because their span contains all polynomials in $x$.

Under $\kappa\le2$ the part of the first sum with $j>2$ is at most $6\widehat w(1)/15$. Its part through $j=2$ is at most $1+4+9=14$. Thus $\widehat w(1)\le70/3$. For $j>M$ the second sum bounds $\sum_{j>M} c_j\le 140/D_M$. Orthonormality bounds the Haar $L^2$ norm of this tail by the same number. The same estimates hold for $u_2$. Adding the two tails to the displayed finite coefficient distance proves (22). This exhibits a use for the *value* of the quadratic coefficient. It controls a pressure jump of a specified size.

The exponent in (20) is sharp for continuity of the **pressure value** at Wilson among Haar-normalized weights. To test any $1\le p<2$, add the spike at $s=Q+D$, with $D>0$ fixed and $q$ tending to infinity. The density proportional to $u_\beta e^{s\phi_q}$ tends to $\widehat u_\beta$ in $L^p$ by (7) and (9). Its normalizer tends to $\int u_\beta\,d\nu$. By (5) its pressure before normalization is at least $6D-64-6\beta$ once $Q+D\le2\log q$. The reference pressure before normalization is at most $6\beta$. Choosing $6D>65+12\beta$ keeps the pressure values apart after normalization as well, since the two normalization shifts differ by $o(1)$. This last construction concerns pressure values. The tuned weights of §5 give actual coexistence.

## What this settles

**PROVED.** On the class of positive analytic one-well weights with positive characters, each of the following conclusions requires more than the finite data of §5 at Wilson coupling two. The conclusions are a strict seed at some size, exclusion of coexistence, and differentiability in the ordinary plaquette direction. This holds for arbitrary tests of those exact data, including a discontinuous decision. It still holds if the criterion has a strict margin continuous in the Haar $L^p$ distance of the weights for $1\le p<2$, or in any fixed finite $L^p$ distance of the log weights. The counterexamples also lie in arbitrarily small such neighbourhoods and have exactly the prescribed data.

There is a specific limit to this conclusion. At the identity the matched weight has

$$
  (\log W_q)'(1)=(\log B)'(1)+q s_q/2,\qquad (\log B)'(1)\to\beta .
$$

It therefore has a different numerical curvature. Its peak and the ratios of its off-identity values to that peak also differ. Equation (22) uses this curvature to control the character tail. The peak, the cap number (18) and estimates on many-plaquette laws remain possible inputs for a stronger result. Equations (19) and (21) bound the size of a jump in an $L^2$ ball. The analytic ball in (17) is centred on Haar.

**ARGUED.** The weight test (18) separates the two models on the entropy scale that row 1915 suggested. Using its Wilson bound to compare two infinite-volume Wilson states would require a further estimate. In particular the pressure bound (4) supplies no variance bound at two. **GUESSED** is the earlier proposed implication from large-field suppression to absence of *all* coexistence there. Equations (6), (8) and (18) settle the rate and the separation.

**New in this row.** The transition window (6), the trace jump and integrated fluctuation bound (13)–(15), the Wilson comparison and its $L^2$ stability in (19)–(22), and coexistence with the exact finite Wilson data in §5 are the new claims found in this search. The contour estimate, seed implication, Wilson moment bounds, polymer expansion and rooted count are prior results. No new computation is used as a proof step. The new arguments are author hand proofs, without an independent review or Lean formalization. The cited ISO-SD certificate is an earlier kernel check. A Wilson seed and differentiability at two remain open. Neither band endpoint moved.

RESULT: At bare Wilson coupling two the ordinary plaquette pressure jump is less than 15/4 per site. Every original TWIN at its transition has a jump of at least 81/16 in that same source direction. Coexisting weights can match any prescribed finite list of Wilson one-face Haar probes in L² and off-identity derivatives exactly. The original TWIN transition lies within a constant of (3/4) log(q log q). Wilson differentiability and clustering remain open, with no band endpoint moved.
