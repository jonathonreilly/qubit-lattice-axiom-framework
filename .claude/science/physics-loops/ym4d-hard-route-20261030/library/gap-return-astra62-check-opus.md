# Check 1966 of return row 1963 (gap-return-astra62), cross-provider

Checker: Claude Opus 5.5 (laptop subagent). Target: `library/gap-return-astra62.md` (FINISH row 1963, gpt-6.2-astra max) and `ym4d-return-astra/PolarIdentities.lean`, both at `c0468cc6e`. Research text. This check grants no status.

Read in full: the note (778 lines), the Lean file (75 lines, SHA-256 prefix `7a819169474da6c3`, the same as in `ym4d-return-astra/RECEIPT-PolarIdentities.md`), the receipt. Read in part: row 1955 sections 3, 5 and 6.4 (`library/gap-gdt-fable.md`, the block map at L76-L86 and (GD-T-1) at L456-L475), row 1949 Theorem GD, (GD1) and Remark OPT (`library/gap-wpar-fable.md` L140-L150, L244-L250, L395-L410), the RESULT lines of rows 1953 and 1959 and of their checks 1958 and 1960. I read row 1962 (`library/gap-return-fable.md`) only after my own checks of items 1 to 5. Section 6 compares the two rows.

Method. I re-derived each step by hand. Independent data paths:

- **Exact symbolic (sympy).** I built the polar block (7) for $L=2$ from its definition, as a sum over the sixteen offsets with $G_t=A^{t_1}B^{t_2}$. Links: $A=\cos a+i\sin a$, $B=\cos b+j\sin b$, with the rational parametrisation $\cos a=(1-s^2)/(1+s^2)$, $\sin a=2s/(1+s^2)$ (and the same for $b$). Each identity below is an exact identity of rational functions.
- **Exact enumeration (Python `Fraction`).** The Schur row and column sums in (15) on the $4^4$ torus, and the free-link design of the Wilson probability bound.
- **Exact rational constants.** The numerical inequalities in the $\ell^3$ and $\ell^4$ tubes.
- **Float guides (not proof steps).** (15) on random perturbations, (8) at small $\theta$, and the derivative identity in (5) against the Bessel closed form.

The scripts are in the checker's scratch directory and are not committed.

## 1. The explicit return with noncommuting holonomies, the tubes, and Wilson mass (priority 1)

### 1.1 Homogeneous noncommuting sector (11), label (12), face estimate. HOLDS

- **Block of a homogeneous field.** The block of a homogeneous field is homogeneous. Its conjugators are $1,A,B,AB$, so the averages $W_A,W_B$ are as displayed. Directions 3 and 4 return exactly $1$ (exact).
- **(13).** Both imaginary parts agree exactly with the block average. Real parts: $\cos2a$ and $\cos2b$ (exact). Here $\mathbf m\times\mathbf n=j\times i=-k$, and $R$ is the rotation through $a$ about $\mathbf n$.
- **Squared norms.** $|\operatorname{Im}W_A|^2=4u(1-u)(1-v)(1-uv)$ and $|\operatorname{Im}W_B|^2=4v(1-v)(1-u)$ hold exactly. So do $D_B^2=1-4uv(1-v)$ and $D_A^2=(1-2p)^2+4u^3v(1-v)$. The two output axes are exactly perpendicular. So (14) holds.
- **Bounds.** $D_B^2\ge1-u$ follows from $4v(1-v)\le1$. $D_A^2\ge(1-2u)^2$ holds because the dropped term is nonnegative.
- **Ratio.** $u'/v'=(u/v)(1-p)D_B^2/D_A^2$. With $D_B^2\le1$, $D_A^2\ge(1-2p)^2$, $p\le u\le h/y<1/2$ and $f'(p)=-(1-2p)(3-2p)/(1-p)^2<0$ (exact), we get $u'/v'\le h/\Phi_h(y)$. The edge cases $v=0$ and $v=1$ hold as stated.
- **Label identity.** $\Phi_h(y)=y-3h+h^2/(y-h)$ (exact). So $y'\ge y-3h$.
- **Face estimate (c).** $q([A,B])=2uv$ (exact), and the other five orientations cost zero. With $yu\le hv$, $yq\le2hv^2\le2h$ pointwise. So $s_0=1/2$, $c_0=h$ hold for every $W$.
- **Sharpness.** With $u=hv/y$, $v\uparrow1$, the exact ratio tends to $h/\Phi_h(y)$ (sympy limit, exact). The gauge invariants hold exactly: the rectangle ratios are $q([A^2,B])/q([A,B])=4(1-u)$ and $q([A,B^2])/q([A,B])=4(1-v)$. So the pair $(u',v')$ is gauge invariant whenever the face cost is positive, and no larger uniform label is possible. "Best uniform label" HOLDS.
- **Noncommuting holonomies.** At $b=\pi/3$, the commutator of $C=[A,B]$ and $ACA^{-1}$ has an exactly nonzero $i$-component, $-24s^3(s-1)(s+1)/(s^2+1)^4$, for $0<s<1$, that is $0<a<\pi/2$. The transverse part of $\operatorname{Im}C$ has squared length $3s^2/(s^2+1)^2=(\sin a\sin2b)^2$ (exact). Membership in (11) needs $a$ small, $yu\le\tfrac34h$. The text allows this, because every $a$ in the range works. HOLDS.
- **Curvature through $k$ steps.** At $a=0$, $v_j=\sin^2(2^j\pi/3)=3/4$, then continuity, then (14) with $u_j>0$. HOLDS.
- **(a) fails.** Every member has zero cost on every 34-face. Wilson gives positive mass to positive 34-cost. HOLDS. The note states this itself.

### 1.2 Lemma (15), one polar step after a gauge change. HOLDS

Step by step:
- Telescoping gives $|D_{z,t}-1|\le m_{z,t}\le4E$.
- $|\operatorname{pol}w-w|=|1-|w||\le|1-w|$. So $|g_z-1|\le2\bar m_z$, $\max|b|\le12E$ and $\overline{|b|}_z\le3\bar m_z$.
- $|\bar b_z|=\tfrac12\overline{|b|^2}_z$. This holds because $\bar P_z=g_z^{-1}\bar D_z=|\bar D_z|$ is real, and $2\operatorname{Re}b=-|b|^2$ for a unit $1+b$.
- The straight-segment replacement inside the conjugation is correct.
- The three error terms: linear with $T_c$, $6E$; linear with $H^0-T_c$, $\xi$; product, $xy\le6E(x+y)$ for $x,y\le12E$. They sum to $(\xi+12E)(\overline{|b|}_z+\overline{|b|}_{z'})\le3(\xi+12E)(\bar m_z+\bar m_{z'})$.
- The Schur test $R^{1-1/p}C^{1/p}$ is standard. Exact enumeration on the $4^4$ torus with $L=2$ gives these sums:
  - straight-segment matrix: every row sum $2$, every column sum $1/8$;
  - internal-path matrix: every row sum $2$, largest column sum $1/2$ (the note uses $\le1$, which is valid and loose);
  - endpoint map: every column sum $8$.

  So the coefficient is $2^{1-4/p}+3\cdot4\cdot2\,(\xi+12E)$, which is (15).
- The identity $|w-v|^2=(|w|-|v|)^2+|w||v||\operatorname{pol}w-\operatorname{pol}v|^2$ holds. The polar-output bound follows.

Float guide, 40 random trials (homogeneous references with $p=3$, pure-gauge flat references with $p=4$): the largest ratio of the left side of (15) to $A_pE$ was 0.23. The polar-output bound held in every trial.

### 1.3 The $\ell^3$ tube at $d/\sqrt y$. HOLDS

- **$\xi$.** $|A^2-1|=2\sqrt u$. $|AB^2A^{-1}-B^2|=|[A,B^2]-1|=2\sqrt u\,|\sin2b|$. So $\xi\le2\sqrt{h/y}\le2^{-13}$ for $h\le2^{-28}$ and $y\ge1$.
- **Constants (exact rationals).**
  - $(4/5)^3=64/125>1/2$.
  - $24\cdot13\cdot2^{-13}=39/1024<1/20$.
  - $A_3\le17/20$.
  - $1-2^{-13}-(17/20)2^{-13}\ge19/20$.
  - The output error is $\le(17/19)E\le d/\sqrt{\Phi_h(y)}$.
- **Nesting.** The classes decrease in the label, so a lower label is admissible in (b).
- **Face chord.** At most $(2\sqrt h+4d)/\sqrt y$. This gives $c_0=(2\sqrt h+4d)^2/4$.

### 1.4 The critical $\ell^4$ tube at $d_4/y$. HOLDS

- **Flat reference.** Flatness on the contractible cell paths gives $\xi=0$, and the blocked reference is flat. $A_4=1+288E\le2$.
- **Error budget.** $(1+288E)(1-290E)-(1-2E)=-83520E^2$ (exact). So $E'\le d_4/(y-290d_4)$, with positive denominators since $290\cdot2^{-13}<1$.
- **Face estimate.** $yq\le\min(2y,8d_4^2/y)\le4d_4$. This gives $c_0=2d_4$, and the loss $290d_4$ is additive.

### 1.5 Wilson probability of the two tubes, at most $2^{-N^4/16}$. HOLDS

- **Containment.** Both tubes lie in the event "every 34-face chord $\le4d/\sqrt y$". For the $\ell^3$ tube the reference 34-face is $1$. For the $\ell^4$ tube $d_4/y\le d/\sqrt y$ at $y\ge1$.
- **Free-link design.** I enumerated it exactly on $4^4$: there are 16 free links (the direction-3 links at all-even sites), and no face contains two of them.
- **Conditional law of one free link.** Six staples add to one quaternion $S$, so the density is $e^{-bq(ug^{-1})}/z_b$ with $b=y|S|\le6y$. This is correct.
- **Haar radial density.** It is $\propto r^2\sqrt{1-r^2/4}$; I re-derived it from $\sin^2\theta\,d\theta$.
- **Ball bound.** The ratio bound is $2e^{1/2}(4\sqrt6\,d)^3<4(12d)^3<1/2$ (exact).

### 1.6 Tail extension. HOLDS

- **(b).** The block maps the tube into the new tube. Also $y'M'\le yM$.
- **(c).** On the tube, (c) is pointwise. Off the tube, the contribution is $\le\zeta e^{-yM}e^{y|W|}\le\zeta$. So $c_0+\log(1+\zeta)$ works.
- **Wilson.** The class needs tube mass $\ge1-\zeta e^{-yM}$. By 1.5 Wilson has tube mass $\le2^{-N^4/16}$, so it is outside on every torus where the bound applies.

### 1.7 Answer to priority 1

- **Additive decrement.** The returns are correct, and the additive decrement is achieved: $3h$ on (11) and the $\ell^3$ tube, $290d_4$ on the $\ell^4$ tube.
- **Wilson mass.** Every returned class carries negligible Wilson mass. The homogeneous sector has Wilson mass zero. The two tubes have mass at most $2^{-N^4/16}$, since their radii are totals over the whole torus. The tail class excludes Wilson. So none of them is a return in the sense of (GD-T-1) with (a), and the note says so ("(GD-T-1) for the Wilson law remains open").
- **Context.** A return with additive (even zero) decrement on a Wilson-null class is not progress by itself. The class of laws on flat fields returns with $\delta_2=0$ and $c_0=0$, because the polar block maps flat fields to flat fields (the note's own 1.4 argument). So the content of 1.1 to 1.4 is the following: an explicit nonlinear return with noncommuting curvature and a sharp label, plus the $\ell^p$ step lemma (15), with $p=4$ as the critical exponent (linear coefficient exactly 1).
- **Correction (wording).** The Summary and the FINISH RESULT say the $\ell^3$ tube "permits variations in all four dimensions at amplitude $d/\sqrt y$". That amplitude is a total $\ell^3$ norm over the torus, not a per-link amplitude. The body says this (L563-L564); the Summary should say it too.

## 2. Bound (5) for the bare Wilson law. HOLDS

- **First inequality.** Single-link order: $I_{j+1}(b)/I_1(b)$ is a product of ratios $I_{l+1}/I_l$. Each ratio is positive and increasing, because it is the mean of $u$ under $e^{bu}(1-u^2)^{l-1/2}$, and its derivative is a variance. So $0\le C_b\le C_y$ for $b\le y$. The reflection step works: crossing links set to one, Cauchy–Schwarz for the positive form $C_X$, then $C_X\le C_y^{\otimes X}$. The fewest-entries-below-$y$ maximiser argument is correct: every plaquette crosses some reflection plane, and the count of entries below $y$ strictly drops. So $Z^*(b)\le Z^*(y)$.
- **Second inequality.** Integration by parts gives $\frac{d}{db}\log(b^{3/2}z_b)=\frac1{2b}\mathbb E_b\frac q{2-q}$; I re-derived it, and the endpoint terms vanish. Float guide, a different path: at $b=0.3,1,5,20$ it agrees to 15 digits with the closed form $-1+I_0(b)/I_1(b)-1/(2b)$ from $z_b=2e^{-b}I_1(b)/b$. The lower bound $e^{-2y}/(4y)$ uses $P_b(q\ge1)\ge e^{-2b}/2$ and $z_b\le1$. Correct.
- **Comparison.** (5) is stronger than (GD1) of row 1949: exponent $3/2$ in place of $2$, and an extra factor $e^{-\kappa_y\sum t_p}$. My greps of the library found no earlier all-profile statement with exponent $3/2$. That search was narrow.
- **Remark.** The "room to spare" is $\kappa_y=e^{-2y}/4$. It is uniform in the volume but exponentially small in $y$, so $\tau_y$ in (6) is also exponentially small in $y$. This is correct as written; it is a note on weight only.
- **Stability (6).** HOLDS. The case $Q\ge1$ uses $(1+2\tau_y)e^{-d_y}\le1$. The case $Q\le1$ uses the zero-mass difference, $e^X-1\le(e^{2y}-1)Q$ by convexity, and the spare $(1-e^{-\kappa_y})Q$ by concavity. The stated $\tau_y$ suffices.

## 3. Failure of return for classes determined by marginal data (priority 3)

### 3.1 Replacement of marginals, (1) to (4). HOLDS

- $R_A\le(JK)^{|A|}\mu$ follows from the conditional lower bound.
- The pairing cancellation of $D_S$ on $T$ for $S\not\subset T$ is correct. The marginal of $R_A$ on $T$ is $\eta_{A\cap T}\otimes\mu_{T\setminus A}$, so the terms for $A$ and $A\cup\{i\}$ agree on $T$.
- Möbius inversion gives $\sum_{S\subset T}D_S=R_T$. $P_m$ has mass one.
- The bounds (1) and (3) hold.
- $K=e^{12y}$: there are six faces per link, each of cost at most 2, and the normaliser is $\le1$.

### 3.2 The obstruction (9). HOLDS

- **(8).** The derivation is correct: conjugations cancel at first order, and the commutator identity holds. Float guide at $\theta=10^{-2}$: $q/\theta^4=2.000,\ 31.99,\ 510.9$ at $k=0,1,2$, against $2,\ 2\cdot2^4,\ 2\cdot2^8$. The blocked field stayed homogeneous.
- **Product law.** The ball bound $e^{-3a\rho^2/8}/H(B_{\rho/2})$ holds. $(1-p_*)^n\ge e^{-\lambda n/8}$.
- **(10).** By the chord on $[0,6]$, $\sum_ew_e=4Q$, and $\tfrac23\cdot\tfrac38<\tfrac14$.
- **Combinatorics.** The choices of $x$ and $\alpha$ give $\log C_{n,m}\le\lambda n/4$. TV $\le\tau_ye^{-\lambda n/4}$.
- **Averaging.** Averaging over site gauges, the space group and flat central signs preserves the matched marginals, (6) and positivity, as stated. The identity term retains a fraction $1/[2^4\cdot2^4\,4!\,N^4]$.
- **Final count.** $\lambda n(1-\tfrac18-\tfrac14-\tfrac14)+\log\tau_y-O(\log n)>0$.
- **Relative entropy.** $f\ge1-\tau_ye^{-\lambda n/4}$, $\|\log f\|_\infty=O_y(n)$, Jensen. Both bounds hold.
- **Schwinger–Dyson.** The Schwinger–Dyson and restricted-reflection agreements are correct. The count is one link plus six three-link staples, 19 links.
- **Logic.** The consequence for $(H_y)$ is valid. Labels $y_j\ge y-j\delta\ge y_a$, and $q\ge0$ gives monotonicity in the label.
- **Additional fact.** $\nu_N$ also satisfies (GD1) of row 1949, since $(1-t)^{-3/2}\le(1-t)^{-2}$.

### 3.3 Weight and novelty

- **Tolerance clause.** The exclusion of entry rules "with an additional fixed positive tolerance in total variation or either relative entropy" needs no marginal matching. It is the case $m=0$ of the note's own construction. Then $P_0=\mu$ and $\nu=(1-\epsilon)\mu+\epsilon\eta$, and the same count gives (9) for large $N$. The reason: exponential moments of extensive sums are not continuous in total variation. So the new content is the exact matching of all joint marginals on $\lfloor\alpha n\rfloor$ links, together with analyticity, positivity, the symmetries and the small-set Schwinger–Dyson and reflection identities. This content is correct.
- **Against row 1962's Theorem BUMP.** This is a different construction with a different excluded class. BUMP's law is one gauge orbit of an abelian field. It is singular with respect to Haar, at TV distance one from Wilson, and has (GD1), TG and (AREA-TG). Row 1963's law is TV-close to Wilson and matches its marginals. It is not shown to satisfy TG or (AREA-TG). The mechanism is the same: a coherent field with small fine diagonal cost and large blocked cost. But the growth differs. For the noncommuting constant connection the blocked cost grows like $L^{4k}$ at fixed fine cost ($yq\approx1/2$ per fine face). For BUMP's abelian flux it grows like $l^2/y$. Neither result excludes the conjunction "(GD1) + TG + (AREA-TG) + matched $o(n)$ marginals". That stays GAP (not claimed by either row).
- **Against rows 1953 and 1959.** Those rows exclude classes of effective actions: a head plus a remainder, fixed range, finite lists of shapes. Row 1963 excludes classes of laws certified by marginal data. The objects differ. The conclusions agree: a returning $(H_y)$ must be global. My search for "replacement of marginals" found no match in the library files I opened. The other hits were unrelated uses of "Möbius". The author reports the same.

Verdict for priority 3: HOLDS, and new relative to BUMP and rows 1953/1959. The TV and relative-entropy tolerance clause is elementary (the $m=0$ case).

## 4. Marginals, the noncommuting polar step, conventions (priority 4). HOLDS

- $q(g)=1-\operatorname{Re}g=|1-g|^2/2$.
- The block in the conventions section matches row 1955's cell-averaged block (`library/gap-gdt-fable.md` L78-L84) with $t\in\{0,\dots,L-1\}^4$.
- Exact joint marginals: see 3.1.
- The noncommuting field under the polar step: see 3.2. The input cost $2\sin^4\theta$ holds exactly. The persistence of the bounds under a period-independent radius $\rho$ holds by finite dependence and continuity, with $k$ fixed before $y$.

## 5. PolarIdentities.lean (priority 5). HOLDS WITH CORRECTION (scope)

I read the file. I did not rerun it, because there is no Lean on the laptop. The receipt records a lead rerun on the Mac mini: toolchain v4.33.1 with its pinned Mathlib, exit 0, axioms `propext`, `Classical.choice`, `Quot.sound`. The SHA prefix of the file matches the receipt.

The file states, and correctly encodes:
- the two forms of $D_A^2$ (`normA_identity`);
- $D_B^2=(1-2v)^2+|\operatorname{Im}W_B|^2=1-4uv(1-v)$ (`normB_identity`);
- the numerator identity behind $u'/v'$ (`ratio_identity`);
- the monotonicity of $f$ in cross-multiplied form, and the combined bound $(1-2t)^2(1-p)D_B^2\le D_A^2(1-t)$ (`factor_decreases_cross`, `sharp_factor`). These give (12) at $t=h/y$;
- the label identity (12) (`label_identity`);
- the $\ell^4$ budget (`critical_error_budget`).

It does not state:
- (13), the quaternion computation;
- the step from (13) to the squared norms in (14). `imagASq` and `imagBSq` are definitions, not derived;
- $D_A^2\ge(1-2u)^2$;
- (15) itself (the Schur bounds and the endpoint expansion);
- the $\ell^3$ constants.

My exact sympy check in 1.1 covers (13) and (14) from the block definition, by a different data path. The Schur sums and constants are covered by exact enumeration and rational arithmetic in 1.2 and 1.3.

Corrections:
- The note's "checks polynomial identities used in (12)–(15)" should name these limits.
- The sentence "The lead-side kernel run is pending" (L774-L775) is stale; the receipt supersedes it.

## 6. Agreement and conflict with row 1962

I found no conflict.

- Both rows leave (GD-T-1) (b) open for the Wilson law, and neither moves a band endpoint.
- Row 1962's Lemma MAX says the whole content is the additive decrement on the Wilson orbit. Row 1963 achieves an additive decrement only on Wilson-null classes (1.7). This agrees with Lemma MAX: such returns do not touch the Wilson orbit.
- Corollary NO (1962) and the marginal obstruction (1963) are complementary exclusions with one mechanism (3.3).
- Row 1962's Theorem WN (abelian twin, $y'=L^{D-4}y$) and row 1963's SU(2) restricted classes (additive loss $3h$ or $290d_4$) are consistent.
- Row 1963 adds (5) with exponent $3/2$ and a strictly positive spare. Row 1962 uses only (GD1).

## 7. Summary of item verdicts

| Item | Verdict |
|---|---|
| (11)-(14), label $(y-2h)^2/(y-h)$, sharpness, $c_0=h$ | HOLDS (exact) |
| Noncommuting holonomies; curvature through $k$ steps; (a) fails | HOLDS (exact) |
| Lemma (15) | HOLDS (exact Schur sums; float guide) |
| $\ell^3$ tube, $y_a=1$ | HOLDS; Summary wording: total $\ell^3$ norm, not per link |
| $\ell^4$ tube at $d_4/y$ | HOLDS (exact budget) |
| Wilson probability $\le2^{-N^4/16}$ | HOLDS (exact constants and design) |
| Tail extension | HOLDS; excludes Wilson |
| Is it a (GD-T-1) return relevant to Wilson? | No: only Wilson-null or Wilson-negligible classes; the additive decrement is achieved there only |
| (5) and (6) | HOLDS; spare $\kappa_y=e^{-2y}/4$ |
| (1)-(4), obstruction (9), consequence for $(H_y)$ | HOLDS; new vs BUMP and rows 1953/1959; TV/relative-entropy clause is the elementary $m=0$ case |
| Conventions; polar step (7)-(8) | HOLDS |
| PolarIdentities.lean | HOLDS WITH CORRECTION (scope narrower than "(12)–(15)"; "pending" text stale) |

VERDICT: HOLDS WITH CORRECTION. Every PROVED item checks: the restricted returns (11)-(15), the $\ell^3$ and $\ell^4$ tubes, the Wilson bound $2^{-N^4/16}$, (5), (6) and the marginal-matching obstruction (9). Each returned class has zero or exponentially small Wilson mass, so this is no Wilson return and no endpoint moves. Corrections are wording and scope only: the tube amplitude is a total norm, the Lean file does not state (13)-(15), the pending-run text is stale, and the TV-tolerance clause is the elementary $m=0$ case.
