# Check 1952 of row 1948: library/gap-select-astra62.md (Opus)

Checker: Claude Opus 5.5. This is a cross-provider, line-by-line check of
the gpt-6.2-astra max-effort note of FINISH row 1948. It is research text.
This check grants no status.

Revision: branch `claude/ym4d-hard-route` at `d69a78238` after the pull.
Line numbers refer to `library/gap-select-astra62.md` at that revision.

## 0. What I read and how I checked

- In full: the target note (970 lines); `gap-middle-fable.md` (row 1915,
  Theorem TWIN); `gap-middle-fable-check-astra62.md` (row 1917);
  `gap-purity-crux-card.md`; `ym4d-term/GapChain/CubicSeed.lean` lines
  125-237.
- In part: `gap-solve9-astra62.md` (row 1161) lines 1-80 and 205-227 (sector
  comparison (3), bounds (4), basis additions (5), the explicit aspect
  lemma); `gap-solve9-check-opus.md` S12; `gap-term-repair-fable.md` §2
  (Theorem CP, Corollary CS); `lean/gapchain/GapChain/TheoremS.lean`
  (`PairWeight`, `TorusData`); `gap-flux-exercise.md` line 507 (Theorem
  S-w) and its check line 271; `gap-staple-interval-fable.md` §4.2 headers
  and its check; `gap-u1-audit-opus.md` lines 1-30;
  `lean/gapchain/GapChain/PurIo.lean` line 174 (release slope
  $11/(3\pi^2)$).
- Not re-derived: Lemma REG and Lemma COV (`gap-crux-fp.md`), Theorem S,
  Lemma FREE (row 1924), the Haar and pressure bounds (4), (7) of row 1921,
  the path multiplier estimate of row 1145. I checked only that their
  hypotheses hold for the weights of the note.
- Exact arithmetic: a short python3 script with `fractions` in my own
  scratch folder (not committed). It confirms every rational inequality
  quoted below, and the exact character expansion of $\psi_p$ for
  $p=7,20,41$ (all coefficients nonnegative, only odd indices, and
  $\sum(k+1)c_k=\psi_p(1)=1$). A float Monte Carlo (guide only) agrees with
  the commutator trace density $1-\arccos(x)/\pi$ to three digits. A float
  quadrature (guide only) gives $\int F_2U_2\,d\nu<0$ at $b=0.3,1,3$.

## 1. Section 3: the four-dimensional SU(2) counterexample to sufficiency

**Verdict: HOLDS WITH CORRECTION.** The first-order transition is proved for
every $p\ge p_0(b,d)$. The threshold $p_0$ and the constant $C_{b,d}$ in (6)
exist but the note does not compute them. So "every constant fixed" is not
met for $p$, $C_{b,d}$ and $J_p$. All other numerical constants are fixed and
correct. The proof of (9) also rests on cited lemmas (REG, Theorem S, Theorem
CP/D(b), TM-gen). I checked their hypotheses for (5). I found no false step.

### 1.1 Construction (lines 253-282) — HOLDS

- $\psi_p=2^{-p}[(1+x)^p-(1-x)^p]$ has only odd powers of $x$ with positive
  coefficients. With $x=U_1/2$ and $U_1U_k=U_{k+1}+U_{k-1}$, each odd power
  is a nonnegative sum of odd-index characters. $P_d$ is orthogonal
  projection onto $U_0,\dots,U_d$, and the $U_k$ are orthonormal for Haar.
  So $V_p=\sum_{k\ \mathrm{odd},\,k>d}c_kU_k$ with $c_k\ge0$. The exact
  expansion for three values of $p$ confirms this.
- $|U_k|\le k+1=U_k(1)$, so $|V_p|\le V_p(1)\le\psi_p(1)=1$. Correct.
- Positive type: $e^{bx}$ and $e^{JV_p}$ are exponential series of
  nonnegative character sums, and character products have nonnegative
  multiplicities. So $w_{p,J}$ has nonnegative character coefficients for
  $J\ge0$. Link-plane reflection positivity follows as in row 1917, item 2.
  Site-plane positivity holds for every nonnegative weight.
- $a_p=O_d(p^{-3/2})$: the density of $y=(1+x)/2$ is
  $(8/\pi)\sqrt{y(1-y)}$, so $\int y^p\,d\nu=(8/\pi)B(p+3/2,3/2)\sim
  (4/\sqrt\pi)p^{-3/2}$. The $d+1$ projection coefficients are at most
  $(k+1)\|\psi_p\|_1$. Their polynomials and derivatives are bounded for
  fixed $d$. Correct.
- Item 2 of the statement: $\log w_{p,J}=bx+JV_p$ is an odd polynomial, so
  $w(x)w(-x)=1$. Its coefficients on $U_0,\dots,U_d$ equal those of $bx$
  (zero constant). Correct. The release form $-\beta(1-x)$ differs by a
  constant per face. That constant cancels in $\Phi_q$ (it adds
  $6q^4N^4\log c$ to both terms), as line 85 says.

### 1.2 The contour bound (6) (lines 284-339) — HOLDS

- Jensen: each plaquette is Haar under product Haar, and $bx$, $V_p$ have
  zero Haar mean. So $Z_M\ge1$. Correct.
- Tree bound: with $r=1/(80\sqrt p)$, $1-x\le 8r^2=1/(800p)$ and
  $1-y\le1/(1600p)$. Then $\phi_p\ge1-1/1600$, the mirror term is at most
  $(1600p)^{-p}$, and $1-1/1600>399/400$ leaves room for $a_p$. So
  $\Gamma=6(399/400)$ is the TWIN value. $b(r)\ge r^3/5$ gives
  $c=1/(5\cdot80^3)=1/2560000$. Also $bx\ge0$ on this set. Correct.
- Numerator: $V_p\le\phi_p+a_p$ (drop $-\phi_p(-x)\le0$) and $bx\le b$. The
  extra factor per site is $e^{6b+6Ja_p}$, and $6Ja_p\le12a_p\log p\to0$.
  The negative cap only lowers the numerator. So the TWIN pattern bounds
  hold with the changed Haar constant.
- Exponents: with $h(k)=511(k+1)/4096$ and $g(k)=93k/736$, $h-g$ decreases
  in $k$, and its minimum over $1\le k\le23$ is $45/512$ at $k=23$. The fine
  patterns give $1533/512-93/32=45/512$. So
  $\delta\le C_{b,d}\,p^{-(3/2)(45/512)}=C_{b,d}\,p^{-135/1024}$. Exact.
- PAIR is a statement about $\delta$ only. With $u=6400\delta\to0$ it
  applies for large $p$, uniformly in even $M\ge4096$ and
  $0\le J\le2\log p$.

GUIDE (rough, not a proof step): with the worst pattern term repeated
$2^{25}$ times, $\delta<1.6\cdot10^{-8}$ needs roughly
$\log_{10}p\gtrsim294+20b$. This is of the same size as TWIN's $10^{280}$.

### 1.3 The bounds (7) and the forbidden window (lines 341-373) — HOLDS

- Tight face: $\phi_p\ge(1-2/p)^p\ge1/8$ (row 1917, item 2), so
  $V_p\ge1/8-(2/p)^p-a_p\ge1/9$ for large $p$. Loose face:
  $V_p\le\eta+a_p\le1/4000+a_p$. Correct.
- Fractions: a face lies in 4 cells and a cell has 24 faces, so the tight
  face fraction is at least $T$ and the loose face fraction at least $H$.
  The lower bound $E\ge T/9-(1-T)=(10/9)T-1$ uses $V_p\ge-1$ on every other
  face. The upper bound $E\le(1-H)+1/4000+a_p=T+B+1/4000+a_p$. Both are
  correct. The lower bound is weak, but the window argument needs only
  $H\ge1/30$.
- Window arithmetic (exact): $1/32-3/1000-1/4000>1/40$;
  $1-(9/10)(1+1/16+1/1000)-1/1000=0.04185>1/30$;
  $(1/40)(1/30)(1/2)=1/2400$. With $1000\delta\le1/2$, the limiting lower
  bound for $\mathbb E(TH)$ is $1/2400$. PAIR gives an upper bound that
  tends to zero. Contradiction. Correct.
- Concentration at a differentiability point and the existence of the
  common limit $f$: as in row 1917. The period monotonicity needs a
  nonnegative transfer spectrum. Positive type gives it.

### 1.4 The two ends and the kink (8) (lines 375-398) — HOLDS

- Small $J$: conditional on all other links, one link of face $s$ meets six
  log weights of size at most $b+J_0$. Its density against Haar is at most
  $e^{12(b+J_0)}$, and $x_s$ is Haar under Haar on that link. So
  $|f_M'|\le6e^{12(b+J_0)}\|V_p\|_1=O(p^{-3/2})$. Correct.
- Large $J$: $f(2\log p)\ge2\Gamma\log p+3\log c-(9/2)\log p$ and
  $f(0)\le6b$. The secant is at least $\Gamma-9/4+o(1)$, and
  $\Gamma-9/4=3.735>3/8$ (exact). Correct.
- The supremum construction gives $f'_-(J_p)\le3/16<3/8\le f'_+(J_p)$ with
  $J_p<2\log p$, because the forbidden window covers all of $(0,2\log p)$.
  $J_p\to\infty$ because the small slope holds on every fixed $[0,J_0]$.
- Strict increase: $\psi_p'\ge0$ and $|(P_d\psi_p)'|\le a_p$, so
  $(\log w_p)'\ge b-J_pa_p>0$. Correct.

### 1.5 The cubic failure at every size (9) (lines 400-444) — HOLDS, given cited lemmas

- TM-gen for (5): the argument of row 1917 uses only positive type,
  continuity and strict positivity of the weight. All three hold for (5).
- REG: the observable is $V_p$, with $|V_p|\le1$. An insertion kernel is
  bounded in modulus by the positive kernel. These are the hypotheses that
  row 1917 checked for TWIN. So $s_N((2N)^3)\ge1/5041$ at $J_p$ for every
  $N\ge3$.
- Theorem D(b): I re-derived a stronger form for any positive-spectrum
  family. $\log(1+s)\le\log Z(N;(2N)^3)-\tfrac12\log Z_{(2N)^4}$ and
  $Z(N;(2N)^3)\le Z_{N^4}^8$ by the $\ell^a$ norm decrease three times. This
  gives $\log(1+s)\le\Phi_2(N)/2$. The abstract `TorusData` of
  `TheoremS.lean` needs only nonnegative ratios, permutation symmetry, log
  convexity and a linear lower bound. Jensen gives the lower bound with
  $d=0$.
- $p_{qN}\le p_{2N}$ for $q\ge2$ by the same norm decrease in each side.
  Then $\Phi_q(N)\ge(q^4/16)\log(1+1/5041)$.
- Exact: $\log(1+1/5041)\ge(1/5041)/(1+1/5041)=1/5042$, and
  $16(q-1)/(81q^4)<16/(81\cdot256^3)<1/5042$ for $q\ge256$. So
  $\Phi_q(N)>(q-1)/81$ strictly. `cubicDefect` in `CubicSeed.lean` is
  $q^4\log Z_N-\log Z_{qN}=\Phi_q(N)$, so this is the defect that
  `CubicSeedAlong` tests, with $w_p$ in place of the Wilson weight.

### 1.6 Does the family pass §§1-2 and match the Wilson log modes of §7? — HOLDS

- Pass: $S_F$ for $F=bx+J_pV_p$ is a finite set of odd indices. It
  contains 1 since $b>0$. By (3), $D_F>0$ almost surely on any finite torus
  with a strictly positive weight. The same holds at every $J$ on the path.
- Log modes: exact agreement through degree $d$ (1.1 above).
- §7 limits: I checked them in item 5 below. They hold, with the stated
  limits on which norms converge ($L^r$ for $r<2$ only for the weights).

## 2. Section 4: the neutral-purity test

**Verdict: HOLDS WITH CORRECTION.** The finite-volume part (10)-(12) is
correct and complete. Theorem (13) is a correct deduction, but its label
should be "PROVED GIVEN" the extensions of three cited results to the
general class. The extensions are sketched in bullets, not written out.

### 2.1 The prescribed-pair argument (lines 446-541) — HOLDS

- $T\le Y\le T+B$ and $Y(1-Y)\le(T+B)(H+B)=TH+B$. Correct: the $(1,2)$ face
  based at $x$ lies in the cell based at $x$.
- The tuning point: at $J=0$, $\mathbb EY\le e^{12b}v(4/p)\to0$. At
  $J=2\log p$ the finite secant has limit at least
  $\Gamma-(3/4)(3+4096^{-4})>7/2$ (exact), so $\mathbb EE\ge7/12-o(1)$ and
  $\mathbb ET\ge7/12-\mathbb EB-1/4000-a_p>1/2$. Continuity in $J$ on a
  finite torus gives $J_{p,M}$.
- (10): $\operatorname{Var}Y=1/4-\mathbb EY(1-Y)>1/4-1/20=1/5$. Exact.
- (11): each $Z_z=\operatorname{Tr}(C_zT^M)$ is a positive integral and
  $Z_z\le Z_0$. The untwisted weight in the mixture is at least $1/8$. The
  law of total variance gives $>1/40$. Correct.
- (12): the three-term bound on the time-pair expectation is correct (mixed
  terms by the top row or column norm, the excited block by
  $\sum_ir_i^{M-h}\sum_j|A_{ij}|^2\le s_{M-h}$). $s_{ka}\le s_a^k$ holds for
  nonnegative $r_i$. With $M-h\ge256a$ the two small terms total at most
  $2^{-255}$. The geometric sum is $2a$, so
  $\operatorname{Var}Y\le4a/M+2^{-255}\le1/128+2^{-255}<1/40$. Exact.
- Purity: $\sum p_i^2\le\max p_i=1/(1+s_a)$. A pass at $457/625$ gives
  $s_a\le168/457<1/2$. Exact.
- CS for (5): Corollary CS uses Theorem CP and Lemma E' on an abstract
  `TorusData`. Those fields hold for (5) (see 1.5). With $M=2qN\ge512N$,
  (12) at $a=N$ contradicts (10). Correct. Note: the condition
  $M\ge4096$ excludes small pairs such as $N=3$, $q=256$ ($M=1536$). The
  note states this condition, so this is not an error.

### 2.2 Theorem (13): a kink excludes the neutral threshold (lines 543-667)

**HOLDS WITH CORRECTION (label).** The chain is: if $s^+_u\le1/2$ for one
$3\le u\le m/512$, the explicit-aspect lemma of row 1161 gives
$S_{\rm per}(m/2)<2^{-19}$ or $S_{\rm full}(m/2)<2^{-18}$. Both are below
$1/5041$. REG (periodic case) or its extension to the all-twist sum $W$
gives differentiability at $J_*$. This contradicts the kink. The logic is
correct. The quantifier is correct: (13) holds at every
$u\le\lfloor m/512\rfloor$, in particular at $u=\lfloor m/512\rfloor\ge3$.

What I checked in the extension:

- Positive twisted integrals: magnetic twists change only spatial faces, so
  they change only the multiplication factors $M(u)$ of the transfer. The
  crossing Gram kernel is unchanged. Temporal twists are centre flips by a
  change of link variables. This uses only that the weight is a class
  function. Correct.
- Fourier inversion $X_{m,q}\le X_{m,0}$ needs only positive twisted
  traces. The frame-change step and the compensated translations need
  isotropy and the same weight on every face. Both hold for (5) and for
  TWIN.
- $W$: summing the temporal bits gives $\sum_m\operatorname{Tr}(P_0T_m^D)$.
  The bound $Z^0/8\le W\le8e^{12B_JD^2}Z^0$ is correct (at most $6D^2$
  faces change, each by at most $2B_J$ in log weight). So $W$ and $Z^0$
  have the same pressure $f$.
- Theorem S-w holds in its check (`gap-flux-exercise-check.md`, line 271).
- The covariance bound for $W$: the second derivative of $D^{-4}\log W$ is
  the variance under the twist mixture. It equals the trace formula on the
  direct sum. The signed insertion preserves the neutral sector. The bound
  $|{\rm Cov}|\le1$ at distance at most one holds for $[-1,1]$-valued
  observables. $D^4\sigma_D\to0$ because $\sigma_D$ decays doubly
  exponentially in $i$. Correct.

What I did not re-derive: the basis-addition estimate (5) of row 1161 and
the full explicit-aspect lemma for a general weight. Row 1161's S12 check
(`gap-solve9-check-opus.md`, line 158) is for Wilson. I found no step in
the parts I read that uses a Wilson-specific multiplier (Bessel ratios
appear only in later sections of row 1161, which the lemma does not use).
So the label "PROVED" at line 545 should read "PROVED GIVEN the extension of
row 1161 (3)-(5) and its explicit-aspect lemma to the class, sketched in the
three bullets".

- TWIN: $F_0=0$, $V=\phi_q\in[0,1]$, positive type for $J\ge0$, and
  $J_t\ge1/48>0$. So (13) applies to TWIN at $J_t$ for every
  $q\ge10^{280}$. HOLDS, with the same label.
- The "necessary condition" paragraph (lines 669-680): HOLDS as an
  implication. Its hypothesis "positive type near $J=0$" must include
  negative $J$; the note states it that way.

## 3. Sections 1-2 and 5: the commutator displacement

### 3.1 Formula (2) for Wilson — HOLDS

For $F=\beta t$ the centered columns span the four coordinates. The Haar
covariance is $I/4$, so $D_F=\min_{|c|=1}|Rc-c|$. The map
$z\mapsto AzB^{-1}$ has rotation angles $|\alpha-\gamma|$ and
$\alpha+\gamma$. Since $\cos(\alpha-\gamma)-\cos(\alpha+\gamma)=
2\sin\alpha\sin\gamma\ge0$, the largest $c\cdot Rc$ is $\cos(\alpha-\gamma)$.
So $D_F=2|\sin((\alpha-\gamma)/2)|\ge|\cos\alpha-\cos\gamma|$. Correct.

### 3.2 The commutator density (lines 107-124) — HOLDS

$\operatorname{Re}[g,c]=1-2\sin^2a\,|c_\perp|^2$ is correct (conjugation
rotates $\operatorname{Im}c$ by $2a$). $|c_\perp|^2$ is uniform on $[0,1]$.
The density at $x$ is $(1/\pi)\,|\{a:\sin^2a\ge(1-x)/2\}|=1-\arccos(x)/\pi$.
I re-derived it by hand. A float Monte Carlo (guide) agrees.

### 3.3 The characterisation (3) (lines 133-192) — HOLDS

The closed range of the centered kernel is the sum of the matrix
coefficient spaces for $k\in S_F$. The loop action has eigenvalues
$e^{i(m\alpha+n\gamma)}$. Even $k$ has the weight $(0,0)$, so $D_F=0$ for
every pin. Finite odd $S_F$: $D_F=0$ only on finitely many lines, which
have measure zero. Infinite odd $S_F$: the points $2j\alpha+(\alpha+\gamma)$
are dense when $\alpha/\pi$ is irrational, so $D_F=0$ almost surely.
Correct. TWIN: $\phi_q$ has a nonconstant even part, so some even $k\ge2$
occurs and $D_F\equiv0$. Correct.

### 3.4 The size (4) (lines 202-229) — HOLDS

Cap mass $\ge8r^3/(3\pi^3)$ from $\sin a\ge2a/\pi$; weight on the cap
$\ge e^{|h|-1/2}$ with $r^2=1/(1+|h|)$. So the tilt density is at most
$M_\beta$. With the commutator trace density at most one under Haar, the
density of $\operatorname{Re}A$ is at most $M_\beta^2$, and (4) follows
from $D_F\ge|\operatorname{Re}A-\operatorname{Re}B|$. Correct.

### 3.5 The angle rectangle and (14) (lines 682-762) — HOLDS

Exact checks: $|\gamma-\alpha|>\pi/2-\pi/6-\pi/48=5\pi/16$, so
$D_F\ge5/8>1/2$ for Wilson. For odd $k\ge3$ the weight $(3,-1)$ gives
$D_F\le|3\alpha-\gamma|<\pi/24<1/4$ (with $\pi<16/5$). On the two intervals
the angle density is at least $(30/96)(79/96)$ and $(94/96)(47/96)$, both
above $1/8$. The mass of each interval is then above $\pi/384$. With joint
density at least $(1-\eta)^4\ge1/2$, (14) follows. The selection of links
(alternate links on one side, complementary parities on the two slices)
gives no plaquette with two selected links. With $\beta=O(\log N)$ and
$m\approx N/16$, $\eta\to0$. The release slope $11/(3\pi^2)$ is in
`PurIo.lean` line 174. Correct.

The total-variation comparison for $w_p$ (lines 781-794) is correct: any
Haar factor in a path makes the holonomy Haar, so the error is at most
$4(1-\epsilon)^m$. The formula for $\partial_\beta\Phi_q(N)$ is correct.

### 3.6 Scope of these tests — HOLDS WITH CORRECTION (wording)

- The test (1) reads the log interaction $F$, which is the action. Check
  1917 already recorded that "$\log w$ is affine in $x$" distinguishes
  Wilson from TWIN (`gap-middle-fable-check-astra62.md`, line 156). The
  quantitative test of §5 is that statement in probabilistic form: the
  event has positive probability if and only if $S_F=\{1\}$. It gives no
  information about the law beyond $F$.
- The U(1) separation uses only that commutators are trivial in an abelian
  group. Under the twin test of the crux card (§3), this reads the
  operation, not the law. The math is correct.
- The note's own lines 781-794 show that at physical loop size the raw
  holonomy laws of $w_p$ and of Wilson are both within a vanishing total
  variation of Haar. So the ARGUED sentence at line 962 ("The angle window
  identifies the microscopic Wilson interaction at physical loop size")
  should say that the window identifies $F$ given $F$; the physical-size
  law does not separate $w_p$ from Wilson by these paths.

## 4. Section 6: one spin integral creates an even mode — HOLDS

- $e^F=e^c(\cosh P+\sinh P)$; the even part $e^c\cosh P$ is nonconstant
  for nonzero odd $P$. Correct.
- $F_2(t)=\log Z(b\sqrt{2+2t})$. Integration by parts with
  $d(1-x^2)^{3/2}=-3x(1-x^2)^{1/2}dx$ gives $A(s)/s=(1-\mathbb E_sx^2)/3$.
  $d\mathbb E_sx^2/ds={\rm Cov}'(y^2,y\tanh(sy))>0$ for $s>0$ (both
  increasing in $y=|x|$). So $F_2'=b^2A(s)/s$ decreases strictly.
- By hand: $[(1-t^2)^{5/2}]''=-5(1-t^2)^{3/2}+15t^2(1-t^2)^{1/2}
  =5(1-t^2)^{1/2}(4t^2-1)$. With $d\nu=(2/\pi)(1-t^2)^{1/2}dt$, two
  integrations by parts give $\int F_2U_2\,d\nu=(2/(5\pi))\int
  (1-t^2)^{5/2}F_2''\,dt<0$. The endpoint terms vanish, and $F_2$ is smooth
  at $t=-1$ since $\log Z$ is a function of $s^2$. A float quadrature
  (guide) gives negative values at $b=0.3,1,3$.
- The slab placement needs a special pin where four fixed fields cancel.
  The note says this. The continuity extension to a neighbourhood is
  correct. The conclusion "rules out propagation by demanding absence of
  every nonconstant even mode" is an interpretation of this fact. It is
  fair as stated.

## 5. Section 7 limits — HOLDS (given rows 1921 and 1924)

- $\|\psi_p\|_r=O(p^{-3/(2r)})$ and $J_p\le2\log p$ give $\log w_p\to bx$
  in $L^r$.
- Location (15): $f(Q)\le C_1$ from row 1921's $P(e^{Q\phi_p})\le3\log21$
  and $V_p\le\phi_p+a_p$. The lower bound $f(J)\ge6J-(9/2)\log(pJ)-C_2$
  uses the tree with $r=1/(80\sqrt{pJ})$ and Bernoulli
  ($J\phi_p\ge J-1/1600$). Then
  $f(Q+C)\ge6C-C_2-(9/2)\log2$ because $Q+C\le2\log p$ makes
  $(9/2)\log(p(Q+C))\le6Q+(9/2)\log2$. The secants give
  $J_p\in[Q-C,Q+C]$. Correct.
- $|e^{J\psi_p}-1|\le g$ (both signs of $\psi_p$ checked). $(e^z-1)^r\le
  e^{rz}-1$. $\|g\|_r^r\le2^rH_p(rJ)\to0$ for $r<2$ because
  $e^{rQ}/(pQ)^{3/2}\asymp(p\log p)^{3r/4-3/2}$. At $r=2$ the cap estimate
  gives a positive lower bound. Correct.
- The free-box bound: with at least $(s+1)/2$ Haar factors and $v_1\le
  v_\infty$, $v_1^kv_\infty^{s-k}\le\sqrt{v_1/v_\infty}(v_1v_\infty)^{s/2}$.
  Correct given Lemma FREE, which I did not re-derive.

## 6. Summary and RESULT

**Verdict: HOLDS WITH CORRECTION.**

- Claims beyond proof: (a) "PROVED" for (13) should be "PROVED GIVEN" the
  class extension of row 1161 (item 2.2). (b) The ARGUED line 962 overstates
  what the angle window reads (item 3.6). (c) "One fixed coexistence
  weight" exists for every $p\ge p_0(b,d)$; $p_0$ is not computed. No
  mathematical claim is false.
- Novelty relative to TWIN (row 1915): the counterexample is a variant of
  TWIN. The contour proof is TWIN's, with one Haar constant changed
  ($1/320000\to1/2560000$) and the same margin $45/512$. The cubic failure
  at every $N\ge3$ already follows for TWIN itself from check 1917
  ($S(a;(2a)^3;J_t)\ge1/5041$ for every $a\ge3$) by the argument of (9).
  What is new: (i) the odd, projected weight with Wilson background, so the
  counterexample also passes the sign test (3), $w(x)w(-x)=1$, exact low log
  modes and the open tests of §7; (ii) Theorem (13), which carries the
  kink obstruction from the full thermal seed to the neutral purity entry
  of (PUR-io), for (5) and for TWIN; (iii) the §7 location and closeness
  estimates. The mechanism is not new.
- The RESULT line agrees with the proofs, with the three corrections above.
  It correctly states that neither (PUR-io) nor (CUB-SEED) is proved for
  Wilson.

| Item | Disposition |
|---|---|
| §3 construction, (6), (7), window, (8) | HOLDS |
| §3 (9), cubic failure at every $N\ge3$, $q\ge256$ | HOLDS, given REG, Theorem S, CP/D(b), TM-gen (hypotheses checked) |
| §3 "every constant fixed" | GAP: $p_0(b,d)$, $C_{b,d}$, $J_p$ not explicit |
| §4 (10)-(12), prescribed pair | HOLDS |
| §4 (13) and the TWIN application | HOLDS WITH CORRECTION: label PROVED GIVEN the class extension of row 1161 |
| §§1-2 (2), (3), (4) | HOLDS |
| §5 rectangle, (14), TV comparison | HOLDS |
| §5 and Summary reading of the window | HOLDS WITH CORRECTION: reads $F$, not the physical-size law |
| §6 even mode | HOLDS |
| §7 limits and (15) | HOLDS, given rows 1921 and 1924 |
| Novelty | Variant of TWIN; new: odd projected family, neutral-purity theorem (13), §7 closeness |

VERDICT: HOLDS WITH CORRECTION — the four-dimensional SU(2) counterexample is a correct variant of TWIN (kink proved for every p ≥ p_0(b,d), p_0 not computed; cubic defect fails at every N ≥ 3, q ≥ 256); (13) is correct but is PROVED GIVEN the sketched class extension of row 1161; the angle test reads the action F, not the physical-size law; nothing is proved for Wilson.
