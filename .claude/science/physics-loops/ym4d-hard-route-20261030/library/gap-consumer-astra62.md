# Repo search

Row 2137. Research at `d6e8a8cbc`. Paths beginning with `library/` or `ym4d-` refer to this lane. The designated `library/prior/gap-consumer-astra62.md` is absent. The five refs searched were `origin/main@8b11ae2bb`, `pr/10114@f76f6c649`, `pr/10133@89faef229`, `pr/10134@1e70c7211` and `pr/10141@c73ad7b17`.

- `Gibbs.mean contraction`, transported walk/kernel, selected-link covariance, vector-valued block response and four-colour heat-bath sweep returned no hits. Wilson strong-coupling expansion, exponential clustering and loop-network orthogonality located **(W-lat)** in `origin/main:research/mass-gap/library/gap-skeleton-max.md:49`. It poses exponential clustering in infinite volume at one large fixed coupling as a target. `research/mass-gap/library/prior/gap-lit.md:33` distinguishes Wilson-loop area bounds from connected local correlations. The C6, HK and SU(3) prior-work hits treat other settings.
- The November 8 digest, `library/prior/repo-search-2026-11-08.md`, points to `pr/10114:.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_LOCAL_BLOCK_ASTRA.md:106–149`. On a simple loop of length $b$ the product convolution has eigenvalue $r_f^b$. The resulting rank-one lower bound concerns a one-step witness. The present target requires an upper bound at all separations.
- Ihara–Bass, Bethe Hessian, inter-staple or staple overlap, and staple/Bessel pole searches on the five refs located one diagnostic in `docs/INDUCED_COMPOSITE_LINK_TRAJECTORY_COVARIANCE_INCREMENT_LAW_NON_AUTONOMY_BOUNDED_THEOREM_NOTE_2026-06-08.md:185`. It reports staple-overlap statistics for an induced matter-link candidate. Locally, row 1985, `library/gap-m1r-astra62.md` (13), gives the transported adjacency/nonbacktracking quadratic pencil, reused in rows 2120 and 2128. Row 1858, `library/gap-strong-typical-fable.md` §§4–5, identifies the missing signed response and proves persistence for star updates. It leaves the vector estimate open. Searches of `library/open-registry.md`, `library/open-core.md` and `library/l17c.md` found no second owner for this consumer. FINISH assigns the G2 check to 2136 and the consumer to 2137. A further five-ref search for SCHUR-LOOP and off-diagonal staple expansions returned no hits. The matching construction inside the lane is Neon's row below.

## Inputs and target

- **CITED.** Neon's row 2105 (`library/gap-newmech-neon.md:63–74,125–138`, SCHUR-LOOP) already identifies the normalized one-link response, the fifteen staple pairs, their Taylor expansion and the poles at squared field strengths $-j_{1,k}^2/\beta^2$. Its general absolute loop-coefficient row exceeds $219/208$ at $1/2$, with the norm charging a negative squared field strength. We use Neon's expansion. The question here is whether summing a whole degree under the actual **signed, centred Gibbs expectation** removes that obstruction for the local error of $rB_U$. The proof below determines this rate from the positive end of the physical support. `library/gap-ymcons-opus.md:339–345` also identifies the one-link poles in a complex external field.
- **CITED.** Rows 2116–2119 use the four-colour construction of Carbon (agy) and Neon (agy). On the two selected colours the conditional log weight, up to a constant, is $\beta\sum_{v\sim w}x_v\cdot R_{vw}x_w$ with $x_v\in S^3$, $R_{wv}=R_{vw}^{-1}$ and six neighbours per site. Each graph edge is counted once. Full KP holds through $7/10$ on all-even tori of periods at least six. Row 2128 §8.3 identifies the transported path sum. Claude Fable's row 2135, `library/gap-annealed-fable-2135.md` §§3–6, states the ten-step Gibbs-mean bound for $r^{10}B_U^{10}$ at $9/10$ and gives conditional damping on fresh links. The pair count belongs to check row 2136.
- **CITED.** The `library/sa-index/` README, the GL3/GL4 rows in chunk 02, the KP application in chunks 01–02 and the clustering entries in `obligations.md` locate different statements. In Ethan Sussman and Levent Alpoge's account with Claude and Codex, `YM4_sketch_500.tex:2195–2239` at `31a47c543775` proves the normalized fundamental convolution eigenvalue $r=I_2(\beta)/I_1(\beta)$. Lines 1357–1376 require “verifying” the activity bound in applying the abstract polymer theorem. `theorem_0_complete_account_raw_I.tex:2705–2710` explicitly excludes “uniqueness of $\Omega$ and clustering; a mass gap” from its stated conclusions. Balaban's background-field constructions are credited in `library/lit-balaban.md` §0. No estimate from his papers enters the falsifier.

The target at $\beta=9/10$ is a common $m>0$ and, for each pair of fixed bounded local gauge-invariant observables $A,C$, a finite $K_{A,C}$ independent of the periods such that for every translate,
$$
|\operatorname{Cov}_{\mu_\Lambda}(A,\tau_x C)|
\le K_{A,C}\exp[-m\,d_\Lambda(\operatorname{supp}A,\operatorname{supp}\tau_x C)].
$$
Here $d_\Lambda$ is periodic lattice distance and all four periods are even and at least 26.

## The consumer and its falsifier, fixed before calculation

**GUESSED mechanism.** Use the exact conditional mean of a selected spin to split the directed-edge response into the first-harmonic nonbacktracking term $rB_U$ and a local vector error. Ten linear steps give precisely the transport in G2. To control the error, mark each off-diagonal inner product of two staples at its vertex. Expansion in these marks writes the error as loop networks with specified link occurrences, to which one could apply the fresh-link integration of row 2135. Sum all networks of each degree, take the connected Gibbs average, then test convergence. This puts the cancellation between networks ahead of any absolute value. The target is volume-uniform exponential clustering for bounded local gauge-invariant observables at $9/10$ on every all-even torus of periods at least 26.

**Pre-registered test.** Fix a physical link $v$. Write $S=\sum_{w\sim v} R_{vw}x_w$, $Q=|S|^2$, and $Y=Q-6$. Thus $Y$ is the sum of twice the fifteen distinct staple-pair inner products. Define $h_\beta(q)$ by $\mathbb E[x_v\mid\text{other links}]=h_\beta(Q)S$. Use its analytic germ at $q=6$. Let $a_n$ be the coefficient of $z^n$ in $(1+5r^2)h_\beta(6+z)-r$. For the signed connected response test on the physical Wilson law $\mu$ set
$$
L(\beta)=\limsup_{n\to\infty}
\left|a_n\,\operatorname{Cov}_\mu(QY^n,Q)\right|^{1/n}.
$$
The multiplier $Q$ comes from testing the vector error against the actual staple sum. The second observable $Q$ centres this test. Global clustering would allow bounds at overlapping supports as well. This is a necessary local test for the proposed expansion, with no implication from a pass alone to clustering.

Run the test on the six plaquettes incident to one link, with free boundary and their Wilson weight, and on the smallest admissible periodic box $(\mathbb Z/26)^4$. The first is the smallest complete support of the response. Seek bounds valid on the larger boxes as well. At $7/10,4/5,9/10$, pass for $L<1$ (geometric summability of this probe), fail for $L>1$ (terms fail to go to zero). Equality is inconclusive for convergence. A failure at $9/10$ kills this consumer by rule 13(g), K3. Report the largest pass in the specified set and the threshold if determined. Check the Haar coordinate moments and the zero-field normalization before evaluating $L$. No sampled arrays or floating-point values enter the test.

## The exact response and the ten-step kernel

**PROVED by hand.** For normalized Haar measure on unit quaternions the first coordinate $t$ has density $2\sqrt{1-t^2}/\pi$ on $[-1,1]$. This follows by slicing $S^3$ at polar angle $\theta$, whose surface element is proportional to $\sin^2\theta\,d\theta$. Integrate the derivative of $t^{2k-1}(1-t^2)^{3/2}$ to obtain $M_{2k}/M_{2k-2}=(2k-1)/(2k+2)$ for its even moments. From $M_0=1$ the first five are $1/4,1/8,5/64,7/128,21/512$. The character $2t$ has dimension two at the identity and squared Haar norm one. Odd moments vanish. Thus the one-link normalizer is the entire function
$$
H(z)=\int e^{\sqrt z\,t}\,dg
=\sum_{k\ge0}\frac{z^k}{4^k k!(k+1)!}.
$$
The equality follows from the moments and absolute convergence on bounded sets. In a real field $S$ the conditional density is proportional to $\exp(\beta x_v\cdot S)$. Differentiating its normalizer $H(\beta^2 Q)$ with respect to $S$ gives
$$
h_\beta(Q)=2\beta\frac{H'(\beta^2 Q)}{H(\beta^2 Q)}.
$$
At zero field $h_\beta(0)=\beta/4$, also the directional susceptibility from $M_2$. At $Q=1$ the mean has coefficient $h_\beta(1)=r$, the normalized GL3 eigenvalue. The six staples give $Q=36$ when aligned and $Q=0$ with three aligned and three opposite. These check both the six self terms and the factor two in the fifteen pair terms.

On a target torus use the terminal fibre of each arc, as in row 2120 and its cited row 1985 (13). Set
$$
m_{uv}=x_v-rR_{vu}x_u,\qquad
(B_Um)_{uv}=\sum_{w\sim v,\ w\ne u}R_{vw}m_{vw}.
$$
Substitution, using the five permitted successors and $R_{vw}R_{wv}=I$, gives the exact identity
$$
m_{uv}-r(B_Um)_{uv}=D_v,\qquad D_v=(1+5r^2)x_v-rS_v.
$$
Write $(\iota D)_{uv}=D_v$. Iterating ten times before averaging gives
$$
m=(rB_U)^{10}m+\sum_{j=0}^{9}(rB_U)^j\iota D.
$$
For fixed complementary links $U$ write $\mu_U$ for the conditional selected-spin law. For any bounded scalar source $G$, put $c_{uv}=\operatorname{Cov}_{\mu_U}(m_{uv},G)$ and $d_v=\operatorname{Cov}_{\mu_U}(D_v,G)$ componentwise. Taking the covariance with $B_U$ fixed gives
$$
c=(rB_U)^{10}c+\sum_{j=0}^9(rB_U)^j\iota d.
$$
At a site where $G$ omits $x_v$, conditional expectation replaces $D_v$ inside $d_v$ by $[(1+5r^2)h_\beta(Q)-r]S_v$. This identifies the local vector error attached to the actual transported kernel. The term $j=0$ already requires that error in the proposed ordering.

In fact $F=x_v\cdot S_v$ is the sum of the six incident plaquette half-traces. Both $F$ and $Q$ are bounded local gauge invariants, since the six oriented staples transform by the same left and right factors as $x_v$. The Gibbs projection gives
$$
\operatorname{Cov}_\mu(D_v\cdot S_v,Q)
=(1+5r^2)\operatorname{Cov}_\mu(F,Q)-r\operatorname{Var}_\mu(Q)
=\operatorname{Cov}_\mu\!\left(Q[(1+5r^2)h_\beta(Q)-r],Q\right).
$$
$S_v$ and $Q$ are functions of the links outside $v$. For each $U$ the simultaneous sign reversal of all selected spins preserves the law and gives $\mathbb E_{\mu_U}D_v=0$. Thus the displayed connected test is also the sum over four components of the Gibbs averages of $d_v$ for the component sources $G=(Q-\mathbb E_\mu Q)(S_v)_i$, pairing component $i$ with source $i$.

Give each pair term in $Y$ a mark and set all the marks to $t$. The coefficient of $t^n$ in the projected error is exactly $Q a_n Y^n$ when the final contraction with $S_v$ is left unmarked. This specialization sums every ordering, pair label and sign of degree $n$. Convergence of the vector series in $L^2(\mu)$ implies convergence after pairing it with the bounded vector $(Q-\mathbb E Q)S_v$, by Cauchy–Schwarz. If the terms of this scalar series fail to vanish, even this weak form of convergence fails.

## Exact rate in the Wilson law

**PROVED by hand.** Put $\bar Q=\mathbb E_\mu Q$. Then $0<\bar Q<36$ and $\mu(Q>q)>0$ for every $q<36$. On the free six-plaquette cell the three-link staples have disjoint links. On the torus the same support statement holds even after fixing the two complementary colours arbitrarily. The six neighbours are distinct. For any unit quaternion $e$, setting $x_w=R_{wv}e$ for these six neighbours gives $Q=36$. Reversing three signs gives $Q=0$. Open neighbourhoods have positive conditional probability because the finite Wilson density is continuous and strictly positive relative to product Haar measure. Integrating the conditional statement gives the claim for the full Gibbs law.

In particular the **signed connected** moments obey
$$
\lim_{n\to\infty}|\operatorname{Cov}_\mu(QY^n,Q)|^{1/n}=30.
$$
The upper bound follows from $|Q-6|\le30$ and $0\le Q\le36$. For the lower bound write the integrand as $Q(Q-\bar Q)(Q-6)^n$. On $Q\le\max(6,\bar Q)$ its absolute integral is at most $36^2 b^n$, with $b=\max(6,\bar Q-6)<30$. Above that set it is nonnegative for **both** parities of $n$. For any $\max(\bar Q,6+b)<q<36$, the part on $Q>q$ gives at least $\mu(Q>q)q(q-\bar Q)(q-6)^n$. This dominates the possible negative part as $n$ tends to infinity. Send $q$ up to 36. The size of the neighbourhood need not be uniform in the torus. The resulting rate is exact on each torus.

Let $\alpha$ be the smallest positive number with $H(-\alpha)=0$. Existence and rational bounds are proved below. Every zero of $H$ is on the negative real axis. Indeed if $H(z)=0$, the series gives $f(s)=H(zs^2)$, $f(0)=1$, $f(1)=0$ and $(s^3 f')'=zs^3 f$. Multiply by $\bar f$ and integrate from zero to one. Both boundary terms vanish. Thus $z\int_0^1s^3|f|^2\,ds=-\int_0^1s^3|f'|^2\,ds<0$. At each zero the logarithmic derivative $H'/H$ has a pole, with residue its positive multiplicity. Consequently the nearest pole to the origin in the variable $y$ of $(1+5r^2)h_\beta(6+y)-r$ is $y=-(6+\alpha/\beta^2)$. Its coefficient growth is exactly $(6+\alpha/\beta^2)^{-1}$ in the limsup of $n$th roots. Cauchy's coefficient bound gives the upper estimate on every smaller circle. A smaller limsup would make the series analytic across the pole.

Combining this coefficient rate with the *limit* for the connected moments gives
$$
\boxed{\displaystyle L(\beta)=\frac{30\beta^2}{6\beta^2+\alpha}.}
$$
This evaluation holds for the six-plaquette cell, the smallest rectangular open box containing it (two sites along the central link and three along each transverse coordinate), and every torus in the brief.

## Rational evaluation and decision

**PROVED by hand.** The first zero satisfies $14<\alpha<15$. Write $P(u)=H(-4u)$ and let $P_d$ denote its Taylor polynomial of degree $d$. On $0\le u\le 15/4$ the terms of $P$ decrease in magnitude starting at index one, since the next-term ratio is $u/((k+1)(k+2))$. The corresponding ratio for $-P'$ is $u/((k+1)(k+3))$. Pairing its alternating tail after degree three gives
$$
-P'(u)\ \ge\ \tfrac12-\tfrac u6+\tfrac{u^2}{48}(1-u/15)
\ \ge\ \tfrac12-\tfrac u6+\tfrac{u^2}{64}
=\tfrac1{64}(u-16/3)^2+\tfrac1{18}>0.
$$
The lower alternating sum at $7/2$ is positive. Its terms through degree three give $-31/1152$. Its next two add $(2401/46080)(1-7/60)>(1/20)(4/5)=1/25>31/1152$. At $15/4$ the upper alternating sum gives
$$
P(15/4)\le P_4(15/4)=19/64-375/1024+1125/16384=-11/16384.
$$
Since $P(0)=1$, monotonicity and these signs locate the *first* positive zero of $P$ between $7/2$ and $15/4$. Multiplication by four gives the claimed interval for $\alpha$.

| $\beta$ | Strict lower bound for $L$ | Strict upper bound for $L$ | Local test |
|---|---:|---:|---|
| $7/10$ | $245/299$ | $105/121$ | Pass |
| $4/5$ | $160/157$ | $240/223$ | Fail |
| $9/10$ | $405/331$ | $1215/943$ | Fail |

Each entry is $30\beta^2/(6\beta^2+15)$ or $30\beta^2/(6\beta^2+14)$. The pass can also be checked directly from $24(7/10)^2<14$. Both failures follow from $24(9/10)^2>24(4/5)^2=384/25>15$. The largest passing **tested** coupling is $7/10$. The exact supremum for the strict local test is $\sqrt{\alpha/24}=j_{1,1}/\sqrt{24}$, since $H(-x^2)=2J_1(x)/x$ by the power series. At equality the registered root test gives one.

**Binding step, K3.** At $9/10$ the terms of the staple-pair expansion of the zero-step insertion fail to tend to zero, even after summing a whole degree and taking its signed connected Gibbs expectation. Hence the attempted expansion cannot provide the vector response to which the ten-step G2 estimate would be applied. The same failure already occurs at $4/5$. The pole in the normalized response and the support of the *selected* spins suffice for this conclusion at every complementary field.

**ARGUED scope.** This K3 concerns expanding the normalized response by total degree in the fifteen pair marks at fixed Wilson law. The tested centre is $Q=6$. Summation in a different polynomial basis, retaining the response as one function, or combining it with its Gibbs normalizer before expanding all lie outside the test. In particular $h_\beta(Q)H(\beta^2Q)=2\beta H'(\beta^2Q)$ is entire in $Q$.

**Verification and scope.** The hand proof gives the decisions without a computational premise. The exact-fraction replay and its aggregate output are [certificate.py](../ym4d-consumer/certificate.py) and [certificate.out](../ym4d-consumer/certificate.out). The run completed in under a second with thread counts set to one. [LocalResponseBounds.lean](../ym4d-consumer/LocalResponseBounds.lean) targets Lean 4.36.0, using only Init and ordinary kernel reduction. It specifies the integer identities for the two Haar moments, the two alternating partial sums and the three interval comparisons. Local kernel replay and its memory measurement are pending because Lean is unavailable on the command path. The lead can replay from the lane with
`lean -M 1024 ym4d-consumer/LocalResponseBounds.lean`. The integral and complex-analytic arguments are written proofs. This author result awaits a cross-provider check. It grants no status to this row or to G2.

**CITED, concurrent check after the pin.** Row 2136 arrived during verification. Its report, `library/gap-annealed-check-astra62.md` at `e6919e8c6`, reproduces the strict G2 estimate at $9/10$ for both first-arc classes. Under “First failed proof step for row 2137” it identifies the missing kernel certificate for the count from the graph (row 2136's K2). The hand proof of the local K3 above is independent of both counts. FINISH records an existential weak endpoint and no proved gap-chain lemma inside the band.

RESULT: Killed by the rule at beta = 9/10 (K3, the local staple-pair expansion of the normalized response). Volume-uniform exponential clustering remains open there. The local test passes only at 7/10 among the three couplings, on the six-plaquette cell and every all-even four-torus of periods at least 26. The previously certified strong endpoint is 7/10, full KP on every all-even four-torus of periods at least 6 (rows 2116–2119).
