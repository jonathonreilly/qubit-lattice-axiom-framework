> Row 2595. Author: Claude Opus 5.6 at max effort (one session, 2026-12-23). This is the one non-author check of row 2593 (Google Gemini 4 Carbon). Its section 8 holds the checker's own new arguments and is NOT CHECKED. Scripts and Lean files are in ym4d-carbon-speed/check-2595/.

# Check of row 2593 (`carbon-free-speed.md`): the one non-author check

Checker: Claude Opus 5.6, row 2595, 2026-12-23. No subagents. The author of NOTE is Google Gemini 4 Carbon.

LANE = `./.claude/science/physics-loops/ym4d-hard-route-20261030`. NOTE = `LANE/library/carbon-free-speed.md`. PLAN = `LANE/library/next-plan-2583-astra63.md`. All other files named here are in `LANE/library/` unless a path is given. "NOTE:357" means line 357. My scripts and Lean files are in `./check-2595/`.

**Labels.** PROVED: I wrote or re-derived the proof by hand. CHECKED: I went through the given proof line by line and found no gap. CITED: taken from the file and line named. ARGUED: reasons, no proof. GUESSED: a guess. A number marked "guide" is floating point and carries no proof step.

**Notation (NOTE's).** $B_D=(2D)^3$, $x_i=-D\log(\lambda_i/\lambda_0)$, $r_i=\lambda_i/\lambda_0$, $k_i=D\langle i,T'i\rangle/\lambda_i$, $S(t)=\sum_{i>0}e^{-(t/D)x_i}$, $w(t)=-\log S(t)$, $S_D=S(D)$, $\kappa=11/(3\pi^2)$, $1/\kappa=2.6917$. $\alpha$ is the matching power in (X) and (O) of PLAN.

---

## 0. Short answer

1. **The proofs hold.** I checked every claim that NOTE marks PROVED, except §5.1, which I was told to skip. Each one HOLDS as stated. I found no false step. Some are conditional, as NOTE says: Theorem III.3(2) and the continuum part of Theorem IV(3) on (X) and the construction, Proposition III.6 on its endpoints.
2. **One sentence claims a proof that is not there.** NOTE:11 says "We prove" that the orders $D^4$ and $D^2/\sqrt l$ are saturated by coexistence models. That is only argued. The first failing line is NOTE:65.
3. **The new target is not a new input.** $(\mathrm R_{\rm hyb})$ is the inequality (VIR_K) of row 708 on a thinner set of times and couplings. With any finite $K$ it already gives a lattice gap at every coupling. (H) can be dropped, but PLAN:63 already says that a bound on the whole sum needs no (H).
4. **The two obstructions are right but narrow.** Theorem I closes the last step of (Z5). Proposition I.4 closes the estimate (CE) for the raw block score. Neither closes the heat-bath method or the block-score method. Both miss Ward fields that do not vanish on the cut slices. Such fields change no speed and can remove exactly the matrix elements that make the two floors (8.3).
5. **The consumer as written does not close at a usable depth.** With NOTE's own rates and $\alpha<1/1310$, Theorem III.3 satisfies (O) only for $u\ge8064$ (or $u\ge4151$ with a finer estimate of the rate). Theorem IV never does. At the planned $u=18$ it needs $\kappa K<0.611$; the expected value is $0.88$.
6. **This can be repaired.** Keep the volume term in the inequality (my addition, 8.1). Then at $u=18$ condition (O) reads $\kappa K<1+\alpha$, up to a relative error below $10^{-7}$.
7. **No endpoint moves.** First unproved step: $(\mathrm R_{\rm hyb})$ on the set $w(t)=u$ with rates $K_k$ such that $\sum 1/K_k=\infty$.

**What to do with this.** Take over the consumer, the slope bound II.4 and the tail payment. Drop the last step of (Z5) and (CE) as written. Do not drop the heat-bath and block-score methods. If the plan moves to the new target, state it with the volume term, as $(\mathrm R_3)$ in 8.1.

---

## 1. Verdicts

| Part | Claim | Lines in NOTE | Verdict | Condition or remark |
|---|---|---|---|---|
| A | Theorem III.2, derivative of the trace at real times | 357–378 | **HOLDS** | True for all real $t\ge1$, by a shorter proof (2.A) |
| A | Theorem III.3(1), climb without (H) | 389–416 | **HOLDS** | Given $(\mathrm R_{\rm hyb})$, which is open |
| A | Theorem III.3(2), overlap (4.10) | 397–400, 418 | **HOLDS**, conditional | On (X) and the construction; not checked here |
| A | Proposition III.1, fixed time fails | 321–351 | **HOLDS** | Abstract matrices, energy-weighted right side only. The width even tends to 0 (8.4) |
| B | Lemma II.1 | 190–221 | **HOLDS** | |
| B | Lemma II.2 | 225–241 | **HOLDS** | |
| B | Theorem II | 245–267 | **HOLDS** | |
| B | Lemma II.3 | 275–291 | **HOLDS** | |
| B | Theorem II.4 (1), (2), (3) | 293–304 | **HOLDS** | |
| B | Lemma III.4 | 424–430 | **HOLDS** | |
| B | Corollary III.5 | 432–444 | **HOLDS** | Item 2 needs $K\ge1/\kappa$; see 3.7 |
| C | Theorem I (a), (b) | 85–113 | **HOLDS** | As an identity and a lower bound. The heading at NOTE:115 is too wide (3.2) |
| C | Proposition I.4 | 162–174 | **HOLDS** | The growth $24D^3/\beta^2$ at NOTE:176 is ARGUED |
| D | Theorem IV (1), (2), (3) | 474–505 | **HOLDS** | (3) is conditional like III.3; it does not help with (O) (6, Question 2) |
| E | Proposition I.2 | 128–135 | **HOLDS** | |
| E | Corollary I.3 | 137–156 | **HOLDS** | |
| E | Proposition III.6 | 455–464 | **HOLDS**, conditional | On endpoints I did not check. The U(1) citation needs a correction (3.8) |
| E | Lemma V.1 | 529–535 | **HOLDS** | |
| – | "We prove … saturated" | 11, 65 | **NOT PROVED** (ARGUED) | Corrected text in 3.1 |

All verdicts are CHECKED. Where section 2 gives a different derivation, they are also PROVED by me.

---

## 2. How I derived them

### 2.A The new way to use a speed limit

**Theorem III.2. PROVED, by another route.** Write $T=A^*A$ with $A=C_\beta^{1/2}VP_{\mathcal G}$. On one link $\sum_j(2j+1)^2c_j=c_\beta(1)=1$. The bound $c_j\le(\beta/2)^{2j}/(2j+1)!$ makes the differentiated series converge uniformly on compact sets of $\beta>0$. So $A$ is $C^1$ in Hilbert–Schmidt norm, $T$ is $C^1$ in trace norm, and $0\le T\le1$.

Let $t\ge1$ be real and $f(x)=x^t$. Take polynomials $p_n$ with $p_n(0)=0$ and $p_n'\to f'$ uniformly on $[0,1]$. By the product rule and cyclicity, $\operatorname{Tr}p_n(T)$ is $C^1$ with derivative $\operatorname{Tr}(p_n'(T)T')$. Since $|p_n(x)-f(x)|\le x\sup|p_n'-f'|$, the traces and their derivatives converge uniformly on compact sets of $\beta$. The errors are at most $\sup|p_n'-f'|\operatorname{Tr}T$ and $\sup|p_n'-f'|\,\|T'\|_1$. Hence (4.5) holds for all real $t\ge1$.

CHECKED: NOTE's own proof is complete too. The bounds $g_\mu\le m+1$ for $\mu\le1$ and $g_\mu\le(2m+1)/\mu$ for $\mu>1$ are right, and so is the factorization behind joint continuity. The one-link rotor agrees with (4.5) at five real times (guide, `guide_rotor.py`).

**Theorem III.3. PROVED given $(\mathrm R_{\rm hyb})$.** The steps:

1. Lemma E (CITED, `gap-crux-restate.md:188`) on three sides at the integer time $D_k$ gives the exponent $4^3=64$.
2. For $e^{-u}<1/5041$, $(1+e^{-u})^{64}-1\le64e^{-u}e^{64/5041}<71e^{-u}$. With $e^x\le1/(1-x)$ this is $64\cdot5041<71\cdot4977$ (Lean, `SharpE.c71`).
3. $\sum a_i^\theta\le(\sum a_i)^\theta$ for $\theta\ge1$ takes the time from $D'/2$ to $t_{\rm start}(D')$ and the depth from $u-\log71$ to $u$.
4. On the curve $\tau'=K\tau$ the derivative of $S(\tau(s);s)$ is $(\tau/D')$ times the difference of the two sides of $(\mathrm R_{\rm hyb})$. So $S$ cannot leave $[0,e^{-u}]$ through the shell.
5. $S_{D'}\le S(\tau)$ covers the couplings in between. Counting steps gives $\rho_*=K\log2/\log\gamma_{\max}(u)$ exactly.

No bound on $M_D(D/2)$ enters, because at the entry coupling step 1 supplies it. Item 2 is PLAN (15)–(18) with $\rho=\rho_*$ (PLAN:440–505). It depends on (X) and the construction.

**Proposition III.1. CHECKED.** I re-derived the three projections, the positive entries, the order $0<x_1<x_2$, both entry conditions, the cancellation of $\theta$ in $S_D'$, and the width (4.3). The numbers agree at $u=18$, $\gamma=1.5$ (guide, `guide_ambush.py`). Two limits on its scope:

- It is about abstract positive matrices, not about Wilson theory.
- It refutes only the right side $\sum x_ie^{-x_i}$ at fixed time. The signed inequality $S_D'\le K\,w\,S_D$ at fixed time $D$ gives the crossing width $\log\gamma/K$ at once, because $-(\log w)'=S_D'/(wS_D)$ (PROVED).

### 2.B What pays for the faint levels

**Lemma II.1. PROVED.** With $g=-\beta u'$ and $M=2m+1$, (3.4) gives $\beta g'=(M+g)(1-g\coth u)$. At a first zero of $\frac98u-g$ one needs $(24+9u)(3+10u^2)-81u(3+u^2)>0$. This equals $9u^3+240u^2-216u+72$, and $5(240u^2-216u+72)=3(20u-9)^2+117$ (Lean, `II1`, `II1_sq`). The series behind (3.5) has positive coefficients. The case $\beta<4$ follows from $u_m\ge\log(2(m+1)/\beta)$.

**Lemma II.2. CHECKED.** As quadratic forms $-c_\beta'\le\mu c_\beta$. Choosing the time axis inside a plaquette bounds its mean cost by $\mu(\beta)$. The trial function on caps of radius $\beta^{-1/2}$ loses $8E_s$ in the spatial action and $2E_s$ in the kernel. The constant is $10+\frac12\log(6\pi)<11.47$.

**Theorem II. PROVED.** The exact relation is
$$\tfrac{x_i}{D}+\log\tfrac{c_0^{E_s}}{\lambda_0}=\sum_{\mathbf j}w_{\mathbf j}\sum_e\Delta\eta_{j_e}+D_{KL}(w\|\tilde q)+\log\tfrac1{\|Vi\|^2}.$$
Dropping the two non-negative terms and using II.1 gives (3.7). No factor $1/r_i$ appears, because $\log\lambda_i$ enters and not $1/\lambda_i$. The constants 720 and 72 are right.

**Lemma II.3. PROVED.** The barrier leaves $M(M^2-6)u^3+(2M^2-3)u^4$ (Lean, `II3`), which is positive for $M\ge3$. The sum over $m\le M_*$ uses $3M_*(M_*+2)\le(2M_*+1)^2$ (Lean, `sq`) and gives $16/(15\beta)$.

**Theorem II.4. PROVED.** (1) is the relation above for $i$ and for $0$, subtracted. I checked the second formula of (3.12) by differentiating $\beta\log(c_0^{E_s}/\lambda_0)$. (2) The constant is $24\cdot\frac{27}{16}\cdot\frac{427}{30}=576.45<580$. (3) For U(1) at $m=0$ the barrier with constant 2 leaves $2u^3+3(u-1)^2$ (Lean, `U1`). The identity (3.12) agrees with the rotor to $7\cdot10^{-8}$, and the Bessel bounds were never violated (guide).

**Lemma III.4. PROVED.** The covariance on $S^3$ is at most $\frac14I$: the radial variance is $r_1'=(r_1/r)g_1<r_1/r\le\frac14$ and the transverse one is $r_1/r$. One changed neighbour moves the field by at most $2\beta$ and the law by at most $\beta/2$ in total variation. With 18 neighbours the row sum is $9\beta\le18/19$. The two tori have $24D^4$ and $48D^4$ plaquettes, so the constant is $48\cdot8\cdot\frac2{19}=\frac{768}{19}$.

**Corollary III.5. PROVED.** For $x_i\ge X_{\rm UV}$, (3.13) gives $k_i-k_0-Kx_i\le0$. The number $\sup_{\beta\ge2/19}\widetilde\Theta/\beta=19/(2\log38)<2.62$ is right.

### 2.C The obstructions

**Theorem I. PROVED.** Integrate by parts over the interior links at fixed end slices. A field that vanishes on the cut slices then has zero block kernel. A one-link conditional expectation inside the half does not change the block integral. So every polynomial with $p(0)=1$ leaves $K_{D/2}$ unchanged. Reflection and Cauchy–Schwarz give (2.4), and the eigenbasis gives (2.5). The lower bound (2.6) follows because (Z5) bounds the norm of one such observable from above. The hypothesis that carries everything is "strictly interior support" (NOTE:81).

**Proposition I.4. PROVED.** The kernel of $T^m$ is symmetric. So the score of $p_m(y|x)$ and the score of $p_m(x|y)$ differ by $2a(y)-2a(x)$. The second has conditional mean zero, hence (2.11). Jensen gives (2.12). The formula $a=\sum_j\langle j,T'0\rangle F_j/(\lambda_0(1-r_j))$ gives the spectral form and the limit (2.13).

### 2.D The split by electric flux

**Theorem IV. PROVED.** (1) A state odd in direction $\mu$ has odd total spin through each of the $2D$ cuts, and the cuts are disjoint. (2) The odd partition function is symmetric in the two axes of the flipped plane, and $\operatorname{Tr}B^2\le(\operatorname{Tr}B)^2$ for $B\ge0$ doubles each axis. Lemma X (CITED, `gap-crux-restate.md:182`) bounds the ratio of the ground values by $(1+s)^{32m}$. The constants are $768e^{64/5041}<780$ and $196608e^{128/5041}<202000$ (Lean, `c768`, `c196608`). (3) is the argument of III.3 in two sectors; $C_\mu$ does not depend on $\beta$, so III.2 applies in each.

### 2.E The rest

**Proposition I.2. CHECKED.** The powers of $q_i$ cancel on the diagonal for every block length $l$. The constant $(1+S_D)^{5/2}$ comes from $1-p_i\ge p_0$, the mean-zero relation and the change of weights.

**Corollary I.3. CHECKED.** The Schatten exponents satisfy $\frac2p+\frac2m=1$ and $p(\frac D2-\frac Dm)=D$. The replica identity follows by expanding the two swaps.

**Proposition III.6. CHECKED given its endpoints.** The crossings are disjoint, each costs $|I_k|\ge\log\gamma/\overline K_k$, and they fit into $(0,\beta_*)$. Part (b) is III.3 run up to $\beta_{\rm FS}$.

**Lemma V.1. CHECKED.** It is $\sum_i r_i^{D'/2}<71e^{-u}$ written with the normalized weights, and then Jensen.

---

## 3. What has to be corrected

**3.1 Saturation (NOTE:11, 65).** NOTE:65 uses $x_1=48\Delta u\,D^4(\beta_c-\beta)+O(1)$. This is not proved for any named model. *Corrected text:* "On a family whose endpoint has no cold box, the averaged window constants satisfy $\sum_k1/\overline K_k\le\beta_*/\log\gamma$ (Proposition III.6(a)), so they are unbounded. That they reach the orders $D^4$ and $D^2/\sqrt{l}$ is expected (ARGUED)."

**3.2 Reach of Theorem I (NOTE:115, "closes the single-half heat-bath route").** *Corrected text:* "Theorem I shows that the last step of (Z5), an $L^2$ bound of one half-period observable after any interior Ward subtraction and any filter with $p(0)=1$, cannot go below (2.6). At fixed $u,\gamma$ this floor does not depend on $D$ if $D\langle0,T'j\rangle/\lambda_0$ stays bounded. So it does not exclude a finite constant uniform in $D$. It excludes constants near $1/\kappa$ if that matrix element is of order one (ARGUED)."

**3.3 Reach of Proposition I.4 (NOTE:158, 176; `LANE/ym4d-carbon-speed/stop.md`).** It excludes (CE) with the raw score $M_{\rm proj}$. It does not exclude a block score with a transport field subtracted (8.3).

**3.4 "Hypothesis (H) completely eliminated", "automatic UV-tail payment" (NOTE:34–35).** Logically right. But a whole-sum bound never needed (H) (PLAN:63). Also, PLAN's own count (2) with (25) (PLAN:301, 602) already pays the levels above about $CD^3(1+\log(1+\beta))$ (ARGUED from those two lines). That threshold is lower than $X_{\rm UV}\sim D^4/(1+\beta)$ whenever $(1+\beta)(1+\log(1+\beta))\ll D$. The levels below $X_{\rm UV}$ are not paid. They are moved into the target.

**3.5 "Moving time is genuinely necessary" (NOTE:543).** Only for the energy-weighted right side (2.A).

**3.6 The constant of (R) (NOTE:11).** NOTE expects $K=\frac1\kappa(1+O(1/u))$. For the quadratic quantity with $w\sqrt{S_D}$ on the right the correction is $O(\log u/u)$: a factor 1.147 at $u=18$ and 1.049 at $u=100$ (guide, `guide_range.py`, ideal gas of one particle species).

**3.7 Corollary III.5 for small $K$.** Item 2 assumes $K\ge1/\kappa$. But (O) with the constant 71 and $\alpha<1/1310$ forces $K<1/\kappa$ for every $u<8064$. So as stated the corollary does not cover the case in which the consumer would be used. The repair is harmless: let $K$ depend on $\beta$, equal to $\max(K,1/\kappa)$ for $\beta\le\beta_{\min}(K)$ and $K$ above. This changes $D(\beta)$ by a constant factor (PROVED, 8.1).

**3.8 U(1) in Proposition III.6 (NOTE:35, 459).** NOTE takes $\inf_L m(L^3;\beta_{\rm FS})=0$ for the periodic Wilson theory from Fröhlich–Spencer and Guth. The record says these papers do not state it for periodic Wilson boxes (CITED, `gap-r11-tool-design-fable-check-astra62.md:38`). A proof for the periodic case is in `opus56-angle-bound-check.md:376–436`. Nobody but its author has checked it, and I have not. Cite that file and keep III.6(b) conditional on it.

**3.9 The assessment in `stop.md`.** "Every … reduction around (R) has now been carried to a sharp theorem or an exact obstruction" is too strong; see 3.2, 3.3 and section 8. The statement that no local integration by parts can work is ARGUED.

---

## 4. What I did not check

- NOTE §5.1 (told to skip).
- The endpoints used by III.6: the Coulomb phase of periodic U(1) (3.8), and Corollary V′ for the TWIN weights, which rests on Lemma REG and (TM-gen) (CITED, `gap-middle-fable.md:74`).
- (X), and the construction behind PLAN (15)–(18).
- The physical estimates of NOTE §1 and the five-dimensional remarks in §6.1(8). I used the rates of §1.1 as given.
- The matrix element $\langle0,T'1\rangle$ in 4D, which decides how strong the floor of Theorem I is.

---

## 5. What the results are worth for a mass gap

**5.1 No gap follows and no endpoint moves (CHECKED).** The unconditional results (II.4, III.2, III.4, I.2, IV(1) and (2), V.1) are about one finite box or one doubling step. The two consumers, III.3 and IV(3), wait for an open inequality.

**5.2 On the lattice the open inequality already contains the gap (PROVED).** Suppose $(\mathrm R_{\rm hyb})$ holds with some finite $K$. Then Theorem III.3(1) gives a box with $S_D<1/5041$ at every coupling. Corollary S3′ (CITED, `gap-crux-restate.md:217`) turns this into a positive lower bound on $m(L^3)$ for all large $L$. This gives (NOCRIT) of row 708 (`gap-mid-max.md:205`). So proving the target is at least as hard as proving a lattice gap at every coupling. NOTE:11 says the same about (R).

**5.3 In the continuum it needs the exact speed (ARGUED).** Each consumer that uses (X) with a power $\alpha$ needs $\kappa K<1+\alpha$. With $\alpha<1/1310$ this fixes the speed of the levels to 0.08% at all large couplings. That is asymptotic scaling with the right constant. A larger finite $K$ still gives the lattice gap, but this route then gives nothing in the continuum.

**5.4 Keep and drop.** Keep II.4 (slope bound at every coupling, no factor $1/r_i$), III.2 (real times), III.3(1) (the climb), III.4 (no shell at strong coupling), I.2 (block identity without loss on the diagonal), IV(1) and (2), and V.1. Drop the last step of (Z5), (CE) with the raw score, the energy-weighted inequality at fixed time, and IV(3) as a way to (O).

---

## 6. The five questions

### Question 1. Is the new target weaker, and is it new?

**It is not new. On the Wilson family nobody can rank it against (R) with (H) today.**

1. *Same inequality (CITED).* At one pair $(t,\beta)$ it is (VIR_K) on the box $(2D)^3$ (`gap-mid-max.md:52`). NOTE:448 says so. New is the set on which it is asked: $w(t)\in[u-\varepsilon_0,u]$ and $t\in[t_{\rm start},D]$.
2. *It is the price of the crossing, in differential form (PROVED).* Let $t_u(\beta)$ solve $S(t_u;B_D;\beta)=e^{-u}$. Then $t_u'/t_u=\partial_\beta S/(-t\,\partial_tS)$ at $t=t_u$. So on $w(t)=u$ the inequality says exactly $d\log t_u/d\beta\le K$. PLAN:458 warns about this case: "It would be circular to postulate the cost of each crossing itself and claim progress."
3. *The cut at $X_{\rm UV}$ gains nothing (PROVED).* Corollary III.5 leads from $(\mathrm R_{\rm hyb,trunc})$ with $K$ to $(\mathrm R_{\rm hyb})$ with $K$. The other direction also holds, with $K+\varepsilon$ and $D$ large, as long as $(1+\beta)(1+\log^+\beta)\le cD/K$, $c\approx0.17$ (8.4). The expected window $\beta\approx\kappa\log D$ lies well inside this range.
4. *Against (R) with (H) (PROVED).* At $t=D$ and $w(D)=u$, (R) for the whole sum gives the new inequality with the same $K$, by Cauchy–Schwarz. For $t<D/\gamma$ one has $w(D)\ge\frac Dtu>\gamma u$. Those points lie outside the window of (R), so (R) says nothing there. In the other direction, a signed linear inequality gives no bound on a sum of squares.
5. *On Wilson itself (ARGUED).* In the expected picture both hold. At $u=18$ the constants are $0.88/\kappa$ for the new target and $1.15/\kappa$ for (R) (guide). But either one with a finite $K$ implies a gap at every coupling. So nobody can prove today that they differ, or that they agree.

### Question 2. Can the consumers close?

**As written, not at any usable depth. With the volume term kept, yes.**

Take the rates of NOTE §1.1 literally. A glueball at rest moves at $x/\kappa$, so $K=1/\kappa$. Then III.3 needs $\log2/\log\gamma_{\max}(u)<1+\alpha$. The left side is above 1 for every $u$. With $\alpha<1/1310$ this needs $u\ge8064$. Theorem IV needs $2<1+\alpha$.

A finer estimate lowers the rate a little, because moving glueballs are slower (NOTE:56). For an ideal gas of one species it is
$$K_{\rm hyb}=\frac1\kappa\Big(1-\frac3{-t\,\partial_t\log S}\Big).$$
The numbers below are guides (`guide_range.py`, `guide_volcredit.py`). (O) asks for $\kappa\rho<1.00076$.

| $u$ | largest $\kappa K$ that III.3 allows | expected $\kappa K$ | $\kappa\rho$ in III.3 | $\kappa\rho$ for (R) with (H) | $\kappa\rho-1$ with the volume term (8.1) |
|---|---|---|---|---|---|
| 9 | 0.074 | 0.786 | 10.6 | 16.3 | $5\cdot10^{-4}$ |
| 12 | 0.367 | 0.833 | 2.27 | 3.23 | $2\cdot10^{-5}$ |
| 18 | 0.610 | 0.880 | 1.44 | 1.88 | $3\cdot10^{-8}$ |
| 35 | 0.813 | 0.931 | 1.145 | 1.352 | $<10^{-14}$ |
| 100 | 0.937 | 0.973 | 1.038 | 1.119 | $<10^{-14}$ |
| 1000 | 0.994 | 0.997 | 1.0032 | 1.0145 | $<10^{-14}$ |

Least $u$ at which each consumer closes with $\alpha=1/1310$ (guide):

| Consumer | with the finer rate | with $K=1/\kappa$ |
|---|---|---|
| (R) with (H) | 25,120 | none (its rate is above $1/\kappa$) |
| III.3 as written | 4151 | 8064 |
| III.3 with 8 in place of 71 (8.1, $\nu=0$) | 214 | 3934 |
| with the volume term (8.1, $\nu=3$) | – | about 10 |

- The best $\gamma$ is always $\gamma_{\max}(u)$. A smaller $\gamma$ only raises $\rho$.
- The power proved today is $\alpha=0$ (`plan-2583-X-carbon-check.md:236`). Then III.3 and (R) with (H) close for no $u$ in the expected picture.
- No choice of $u$ and $\gamma$ removes the condition $\kappa K<1+\alpha$ itself.
- *Theorem IV.* The expected odd rate is $1.87/\kappa$ at $u=18$ and tends to $2/\kappa$ (guide). So it needs $\alpha\ge0.87$ at $u=18$. It also assumes $K_{\rm odd}\ge1/\kappa$, so it cannot use a smaller rate. At the couplings the climb visits, the winding strings are expected at depth $w_{\rm odd}\approx65$ or more. The odd shell sits at depth $2u-\log780=29.3$, so they never reach it (guide, `guide_torelon.py`). If the odd inequality were asked only at those couplings, it would be empty in the expected picture. But then III.3 alone does the same job.

### Question 3. How far do the obstructions reach?

**Neither one excludes a method.** Theorem I closes one step inside the heat-bath method. Proposition I.4 closes one estimate inside the block-score method.

| Result | What it excludes | What it leaves open |
|---|---|---|
| Theorem I | One last step, for a family of choices: the $L^2$ norm of one half-period observable, after any Ward field strictly inside the half and any filter with $p(0)=1$ | A finite constant uniform in $D$ (3.2). The three-period form (2.7)–(2.10) and its $L^m$ version. The integrated test of PLAN §5.4. Ward fields that move the cut slices (8.3) |
| Proposition I.4 | One displayed estimate: (CE) with the raw block score, uniformly in the volume | The score after a transport field is taken off (8.3) |
| Proposition III.1 | One right side at fixed time, $\sum x_ie^{-x_i}$, for abstract matrices | $w\,S_D$ at fixed time (2.A), and moving time |
| Proposition III.6 | Every proof that applies word for word to its models, given their endpoints | Proofs that use something those models lack |
| NOTE:548 (no local integration by parts of finite order) | Nothing proved (ARGUED) | – |

### Question 4. Which step uses SU(2) in a way that fails for U(1)?

**None (CHECKED step by step).**

- II.1 and II.3 need another constant for U(1): 2 in place of 9/8 at $m=0$. Theorem II.4(3) supplies it.
- III.4 needs $\operatorname{Cov}\le I_2$ and a smaller range of $\beta$. Proposition III.6(b) uses that.
- IV uses only that $-1$ lies in the group.
- I, I.2, I.3, I.4, III.1, III.2, III.3 and V.1 use positivity, symmetry and compactness.

If the U(1) endpoint of III.6 holds, then $(\mathrm R_{\rm hyb})$ fails for U(1) with any constants $K_k$ such that $\sum1/K_k=\infty$. So whatever tells SU(2) from U(1) must sit in the proof of the open inequality. NOTE has no such step yet.

### Question 5. Is there a next step that nobody has tried?

**Yes, two. I see no step that would prove the full inequality.**

1. *Change the statement.* Ask for $(\mathrm R_3)$ at $u=18$ in place of $(\mathrm R_{\rm hyb,trunc})$ (8.1). This does not make the inequality easier. It makes the consumer close at $\kappa K<1+\alpha$.
2. *Prove a first lemma, (VT) of 8.3.* Move the vacuum along with the coupling, and look at two slices at distance $m\approx t/u$. The statement is that the remaining score of the pair has a second moment bounded uniformly in $D$. It is about the vacuum law of two slices. No excited eigenvector enters. The ingredients are on file; the statement itself I found nowhere in the lane. It passes its first test, at first order in the cubic vertex (8.3). The next cheap test is the order $\beta^{-4}$, also stated there.

---

## 7. What I would ask instead

1. **Ask for $(\mathrm R_3)$ at $u=18$, not for $(\mathrm R_{\rm hyb,trunc})$.** The cut costs nothing and gains nothing. The volume term decides whether the consumer closes.
2. **Ask for (X) at logarithmic accuracy, not at a power.** If the speed is known up to $O(1/\beta)$, an error $(\log d)^{-p}$ per link is enough (8.2).
3. **Ask which field moves the cut slices.** The last rounds asked which interior field and which filter to use. Both floors come from the motion of the vacuum with $\beta$. Only a field on the cut slices reaches that.
4. **For the lattice gap alone, ask for a lemma that is weaker than the gap.** $(\mathrm R_{\rm hyb})$ is not. (VT) by itself may be: without (CUB) I cannot derive a gap from it (ARGUED).

---

## 8. My own additions

Nobody else has checked this section.

### 8.1 The climb with the volume term

*Credits.* The exchange identity and the chain of doublings in Lemma A come from Grover's identity and Theorem OF (`cmtew-crux-fable-5-2.md:46, 65–94`, row 2431). The volume chain rule is (V2) of row 1517 (`gap-r11-tool-design-fable.md:120`). I found no earlier place that uses the volume term inside the climb.

**Lemma A (PROVED).** Let $D\ge3$ and $s=S(D;(2D)^3)\le\frac1{200}$. Then $S(D;(4D)^3)\le8s(1+18s)$.

*Proof.* Let $G(q)=\log Z$ on the four-torus with sides $q=(q_0,\dots,q_3)$. It is symmetric in the sides. Let $D_iq$ be $q$ with side $i$ doubled, and $d_i(q)=2G(q)-G(D_iq)$. With direction $i$ as time, and $S$, $S_2$ the thermal sums at times $q_i$, $2q_i$, we have $d_i(q)=2\log(1+S)-\log(1+S_2)\ge0$.

- *Exchange.* $d_i(D_jq)=2d_i(q)+d_j(D_iq)-2d_j(q)$. Both sides equal $2G(D_jq)-G(D_iD_jq)$.
- *Step.* If $z=d_i(q)\le\frac1{12}$, then $d_i(D_iq)\le\frac{11}{20}z^2$. First, $S_2\le S$ gives $1+S\le e^z$, so $S<0.09$. Then $S_2\le S^2$ gives $(1+S)^2/(1+S^2)\le e^z$, so $S\le0.523z$. Finally $d_i(D_iq)\le2S_2\le2S^2$.

Start at $q=(D;2D,2D,2D)$, time first. Here $l=d_0(q)\le2\log(1+s)\le2s$. Double the spatial sides one after the other. The exchange gives $d_0(D_jq')\le2d_0(q')+d_j(D_0q')$. In $D_0q'$ the sides $0$ and $j$ are both $2D$, so $d_j=d_0$ there and the step applies. Put $e_0=\frac{11}{20}l^2$, $e_1=\frac{11}{20}(2l+e_0)^2$, $e_2=\frac{11}{20}(4l+2e_0+e_1)^2$. After three doublings $b=d_0(D;4D,4D,4D)\le8l+4e_0+2e_1+e_2\le0.0816<\frac1{12}$. One more step gives $\log(1+S(D;(4D)^3))\le\frac b2+\frac{11}{40}b^2$. As series in $s$ all coefficients are non-negative. So the value at $s=\frac1{200}$ bounds the second-order part, and $S(D;(4D)^3)\le8s+144s^2$ (Lean, `Sharp8`). ∎

**Theorem C (PROVED).** Fix $\nu\in[0,3]$ and a continuous $K(\beta)>0$. Let $D_k=D_02^k$, $u_k\ge\log200$, $c_k=\log(1+18e^{-u_k})$, and choose $\delta_k\in(0,\log2)$ with
$$e^{\delta_k}\big[u_k-(3-\nu)\log2-c_k-\nu\delta_k\big]\ge u_{k+1}.$$
Put $h_k(t)=u_k-3\log2-c_k+\nu\log(2t/D)$. Suppose that for $k\ge k_0$, $D=D_{k+1}$, $t\in[D/2,e^{-\delta_k}D]$ and every $\beta$ with $w(t;B_D;\beta)=h_k(t)$,
$$\sum_{i>0}e^{-(t/D)x_i}(k_i-k_0)\ \le\ K(\beta)\sum_{i>0}\Big(x_i-\frac{\nu D}t\Big)e^{-(t/D)x_i}.\tag{$\mathrm R_\nu$}$$
This says $\partial_\beta S\le K(-t\,\partial_tS-\nu S)$. Then for every $\beta$ there is a $k\ge k_0$ with $S(D_k;B_{D_k};\beta)\le e^{-u_k}$ and
$$D_k\le2D_{k_0}\exp\Big(\int_0^\beta K+\sum_{k_0\le j<k}\delta_j\Big).$$

*Proof.* Let $S(D_k;B_{D_k};\beta_k)\le e^{-u_k}$ and $D=D_{k+1}$. Lemma A gives $w(D/2;B_D;\beta_k)\ge h_k(D/2)$. Take a continuous $K'>K$ and let $\tau'=K'\tau$ start at $\tau=D/2$. Compare $\varphi(\beta)=S(\tau(\beta);\beta)$ with $e^{-h_k(\tau(\beta))}$. Where they meet, the derivative of the difference is at most $-(K'-K)(-t\,\partial_tS-\nu S)$. This is negative, because $-t\,\partial_tS\ge wS=h_kS$ and $h_k>3\ge\nu$ (Lean, `contact`). So $\varphi\le e^{-h_k(\tau)}$ until $\tau=e^{-\delta_k}D$. At each coupling on the way put $x=\log(D/\tau)\ge\delta_k$. Then $S(D)\le S(\tau)^{D/\tau}$ gives $w(D)\ge e^x[u_k-3\log2-c_k+\nu(\log2-x)]$. This increases in $x$, so $w(D)\ge u_{k+1}$. One doubling uses $\int K'=\log2-\delta_k$. Add the doublings and let $K'\downarrow K$. ∎

**Consequences (PROVED).**

1. *$\nu=0$, constant $u$.* This is Theorem III.3 with 71 replaced by $8(1+18e^{-u})$, for every $u\ge\log200$. The inequality is needed only on a level set, not on a shell.
2. *$\nu=3$, constant $u$.* The condition on $\delta$ is $(1-e^{-\delta})u\ge c+3\delta$ with $c=\log(1+18e^{-u})$. The choice $e^{-\delta}=1-\frac{2c}{u-3}$ satisfies it for all $u\ge\log200$ (Lean, `root_at_five`, `slope`). The exponent is $\rho=K\log2/(\log2-\delta)$. At $u=18$ this is $K$ up to a factor $1+10^{-7}$. That is the repair promised in section 0.
3. *$\nu=3$, $u_k=2\log(k+k_1)$.* Then $\sum_{j<k}\delta_j\le\log\log k+C$, so $D(\beta)\le C\log\big(2+\int_0^\beta K\big)\exp\int_0^\beta K$. No power is lost.
4. *Finite band.* By (3.13) every term with $x_i\ge\big[\frac{580D^4}{1+\beta}+2\nu K\big]/\big(K-\frac{\widetilde\Theta(\beta)}\beta\big)$ is $\le0$. Lemma III.4 covers strong coupling.
5. *Comparison.* On its level set, $(\mathrm R_\nu)$ with $K$ implies the inequality of $(\mathrm R_{\rm hyb})$ with the same $K$. In the other direction, the inequality of $(\mathrm R_{\rm hyb})$ with $K$ gives that of $(\mathrm R_3)$ with $K\frac h{h-3}$, where $h\ge u-2.2$. So for "some finite $K$" the volume term gains nothing. For the sharp constant it gains everything.

*Why 3 (ARGUED).* Under scaling $S$ depends only on $t\,a(\beta)$ and on the side times $a(\beta)$. Then $\partial_\beta S=R\,(-t\,\partial_tS-L\,\partial_LS)$ with $R=-\frac{d\log a}{d\beta}=\frac1\kappa-\frac{51}{121\beta}+\dots$ In a cold box $S$ is a gas of single particles, proportional to the volume, so $L\,\partial_LS=3S$. The ideal gas gives 3.000000 at $u=18$ (guide, `guide_volcredit.py`). Winding strings change the constant $K$ by about $10^{-20}$ at $u=18$ and by $2\cdot10^{-5}$ at $u=10$ (guide, `guide_torelon.py`).

*Limits.* $(\mathrm R_3)$ is not easier to prove than $(\mathrm R_{\rm hyb})$. The warning in PLAN:458 applies to it too.

### 8.2 (X) at logarithmic accuracy

**PROVED, conditional.** Assume $(\mathrm R_3)$ with $K(\beta)\le\frac1\kappa+\frac c{1+\beta}$. Assume for the references of (X)
$$\beta_j\le\kappa\log d_j+\kappa c_2\log\log d_j+C.\tag{CAL}$$
Put $q=\max(c+c_2,0)$. Consequence 3 of 8.1 gives $D/F\le C(\log d_j)^q\,\log\log d_j\,/\,t$. PLAN needs only $D/F\to0$ (PLAN:465). So $d_j=\exp(t^a)$ with $aq<1$ is allowed, in place of $d_j\le t^{1/\alpha}$. With (X1) (PLAN:519) a mean squared error $C(\log d)^{-p}$ per observed link is then enough, for any $p>3/a$.

*What to expect (ARGUED).* Perturbation theory gives $c=-\frac{51}{121}$ and $c_2=+\frac{51}{121}$. So $q=0$, and any $p>0$ would do. This would survive the slow drift that `plan-2583-X-carbon-check.md:214` lists as fatal for every power. The price is on the side of the speed: it must be known up to $O(1/\beta)$, and (CAL) must hold. If only $\kappa K\le1+\delta$ is known, a power $\alpha>\delta$ is still needed. I did not check whether the scheme of run X reaches this accuracy.

### 8.3 Ward fields that move the cut slices

*Credits.*

- A commutator with $T$ changes no speed: row 1517, Lemma CONJ (`gap-r11-tool-design-fable.md:66`), `opus56-angle-bound.md:34`, PLAN:109.
- Vector fields that transport the vacuum: row 669 (`gap-skeleton-max.md:107, 240`), listed in `gap-r11-tool-design-fable.md:100`. There one asks for a one-sided bound on the strain of the field.
- The law of two slices, and a score with mean zero from both ends: row 1624 (`gap-vir-down-tool-astra62.md:23, 32, 65`). It gets the zero means by compression with $1-|0\rangle\langle0|$.
- The block score: `plan-2583-R-astra63.md:1505–1545`.

I found no earlier use of such fields against Theorem I or Proposition I.4, and no earlier form of (VT) and (CUB) below.

*Setting.* Let $\mathsf K=T/\lambda_0$, $\Omega$ its ground state, $\nu(dx)=\Omega^2dx$ and $F_i=i/\Omega$. Let $(X_0,X_m)$ be two slices at distance $m$ in the infinite cylinder. Their law is $\Omega(x)\mathsf K^m(x,y)\Omega(y)$. For a smooth vector field $b$ on one slice let $G_b=b\cdot\nabla+\frac12\operatorname{div}b$ and
$$N_b(x,y)=\frac{\big(\partial_\beta\mathsf K^m-[G_b,\mathsf K^m]\big)(x,y)}{\mathsf K^m(x,y)},\qquad\Gamma_v(x,y)=\sum_{i>0}r_i^vF_i(x)F_i(y).$$

**Proposition T (PROVED).**
(a) For every smooth $b$: $k_i-k_0=\frac D{m\,r_i^m}\,\mathbb E[N_bF_i(X_0)F_i(X_m)]$.
(b) If $b$ transports the vacuum, that is $\partial_\beta\nu=\operatorname{div}(b\nu)$, then $\mathbb E[N_b|X_0]=\mathbb E[N_b|X_m]=0$. Such a $b$ exists.
(c) $\partial_\beta S(t)=\frac tm\,\mathbb E[N_b\,\Gamma_{t-m}(X_0,X_m)]$, and $\mathbb E[\Gamma_v^2]=S(2v)+\iint\Gamma_m\Gamma_v^2\,d\nu\,d\nu$.

*Proof.* (a) $G_b$ is antisymmetric, so $[G_b,\mathsf K^m]$ has zero diagonal in the real eigenbasis. And $\langle i,\partial_\beta\mathsf K^mi\rangle=m\,r_i^m(k_i-k_0)/D$. (b) $\mathsf K^m\Omega=\Omega$ gives $(\partial_\beta\mathsf K^m-[G_b,\mathsf K^m])\Omega=(1-\mathsf K^m)(\partial_\beta\Omega-G_b\Omega)$. The transport equation says $\partial_\beta\Omega=G_b\Omega$. The kernel is symmetric, so the other end follows. For existence solve $\operatorname{div}(\nu\nabla f)=\partial_\beta\nu$ on the compact link manifold and put $b=\nabla f$. The right side has integral zero, and $f$ is unique up to a constant, so it is gauge and cubic invariant. (c) Sum (a) over $i$ with weights $r_i^t$. For the second formula use $\mathsf K^m(x,y)=\Omega(x)\Omega(y)(1+\Gamma_m(x,y))$. ∎

*What this does to the two floors (PROVED).* The floor (2.12) and the vacuum part of (2.6) consist of the elements $\langle0,T'j\rangle$ with $j>0$. By (b) the transported score of the full block has none of them. For a free mode $b=x/(2\beta)$ gives $N_b=0$, while the raw score gives the $24D^3/\beta^2$ of NOTE:176.

*Why transport and not compression (guide).* Compression removes the row and the column of the vacuum. It keeps the elements in which a hard pair appears next to a soft state, and their number grows with the volume. With $n$ hard spectator modes the second moments are

| $n$ | raw | compressed | transported |
|---|---|---|---|
| 10 | 4.1 | 3.0 | 1.56 |
| 100 | 26.6 | 16.0 | 1.56 |
| 1000 | 252 | 183 | 1.56 |

(`guide_compress.py`).

**Proposition U (PROVED).** Let $w(t)=u$ and $m=\lceil t/u\rceil\le t/2$, and let $b$ transport the vacuum. Suppose
$$\text{(VT)}\quad\mathbb E[N_b^2]\le C_1,\qquad\qquad\text{(CUB)}\quad\iint\Gamma_m\,\Gamma_{t-m}^2\,d\nu\,d\nu\le C_2\,S(t)^2.$$
Then the inequality of $(\mathrm R_{\rm hyb})$ holds at this $(t,\beta)$ with $K=C_1^{1/2}\,(e^{2+2u/t}+C_2)^{1/2}$.

*Proof.* Apply Cauchy–Schwarz in (c). Since $2t-2m\ge t$, $S(2t-2m)\le S(t)^{2-2m/t}=S(t)^2e^{2mu/t}$, and $mu/t\le1+u/t$. So $\partial_\beta S\le\frac tmKS(t)$. Finally $t/m\le u$ and $uS(t)\le-t\,\partial_tS$. ∎

**First test of (VT): passed.** Take three modes with $H=\frac12\sum_i(p_i^2+\omega_i^2x_i^2)+g\,v\,x_1x_2x_3$ and $\mathsf K^m=e^{-m(H-E_0)}$. Put $\Sigma=\omega_1+\omega_2+\omega_3$, $q=e^{-m\omega}$, $A=\frac{x-qy}{1-q^2}$ and $B=\frac{y-qx}{1-q^2}$ for each mode. To first order in $g$, and with $\{i,j,s\}=\{1,2,3\}$,
$$N_b=-(\partial_\beta g)\,v\sum_{s=1}^3\frac{4\omega_s(\omega_i+\omega_j)}{\Sigma^2}\cdot\frac{q_s-q_iq_j}{\omega_i+\omega_j-\omega_s}\,\big(A_iA_jB_s+B_iB_jA_s\big).$$
(PROVED: $\partial_g\log\mathsf K^m=-v\int_0^mx_1x_2x_3$ along the classical path $x_i(\tau)=A_ie^{-\omega_i\tau}+B_ie^{-\omega_i(m-\tau)}$, and the vacuum moves by $b_i=(\partial_\beta g)\,v\,x_jx_s/\Sigma^2$.)

- No term has all three amplitudes from one end. In the raw score those terms make the second moment grow with the volume.
- For a soft mode $s$ and a hard pair of momentum $k$ the coefficient is of size $\omega_s/k^2$. With a vertex $|v|^2\le Ck^2/L^3$ the sum over hard pairs converges like $\int d^3k/k^4$. The number of soft modes is at most $C(L/m)^3\le C'u^3$. All other triples carry a factor $e^{-cmk}$. With $g^2=4/\beta$ this gives $\mathbb E[N_b^2]\le C(u)\beta^{-3}$ at this order, uniformly in $D$ (PROVED for the sum over non-zero momenta).
- Guide (`guide_cubic.py`), with the vertex of transverse gluons and $u=6$: $\beta^3\,\mathbb E[N_b^2]=11.2$, $8.9$, $6.7$, $6.4$ at $D=6,12,24,48$, and $6.1$ in the continuum limit. The part that the transport removes is 63 at $D=6$ and 481 at $D=12$.
- For Wilson SU(2) this is ARGUED. The sum leaves out the constant modes, the quartic vertex, and the Gauss law beyond first order.

**The next step, stated exactly (OPEN).** For Wilson SU(2) and $u=18$ prove (VT) with one constant $C_1$, for all $D=D_02^k$ with $k\ge k_0$, all $t\in[D/2,D]$ and all $\beta$ with $w(t;B_D;\beta)=u$, where $b=\nabla f$ is the field of Proposition T. For a lattice gap $C_1(1+\log D)^2$ would do, together with (CUB) (8.4, item 2).

*Next cheap test.* Compute the order $\beta^{-4}$ of $\mathbb E[N_b^2]$. The running of the coupling predicts growth by the factor $1+3\kappa\log D/\beta$ (ARGUED). Any other growth with $D$ refutes (VT) as stated.

*Limits.*

- (VT) and (CUB) together still imply a lattice gap at every coupling. They are not a way around 5.2.
- They give a finite $K$, about $10/\kappa$ at $u=18$ in a free model (guide, `guide_vtcub.py`). That is far from $1/\kappa$, so it does not help in the continuum.
- Near a continuous transition (VT) must fail. In a free model whose mass closes like $(\beta_c-\beta)^2$, $\mathbb E[N_b^2]$ grows like $D$ (guide). At a first-order transition I expect (CUB) to fail (ARGUED).
- The field $b$ must transport the vacuum exactly. A field built to finite order in $1/\beta$ leaves an error that grows like $D^3$ (ARGUED).

### 8.4 Small additions (PROVED)

1. *Proposition III.1 is stronger than stated.* Keep both terms when integrating $z'\le-K(c_MW_-e^{z-W_0}+M)$ in NOTE's proof. This gives
$$\beta_1\le\frac1{KM}\Big[W_0-u+\log\Big(\frac M{c_MW_-}+e^{u-W_0}\Big)\Big]\ \longrightarrow\ 0\qquad(M\to\infty).$$
The bound (4.3) stops at $1/(K(2u-\log5041))$. At $u=18$, $\gamma=1.5$, $K=1$ the widths are 0.044, 0.0097 and 0.0020 for $M=200$, $1000$ and $5000$ (guide). The consumer needs 0.405.
2. *Theorem III.3 needs less.* The inequality is needed only on the level set $w(t)=u$, not on a shell: run the curve with $K'>K$ as in Theorem C. The constant may depend on the scale. For a lattice gap $\sum_k1/K_k=\infty$ is enough.
3. *A shorter band.* Put $\ell(\beta)=10+\log(\sqrt3\,\pi)+\frac32\log^+\beta$, $X_*=288D^3\ell(\beta)$, and let $D\ge12$, $\beta\ge\frac2{19}$. The proof of Lemma II.2 gives $-\log\lambda_0\le24D^3\ell$. The kernel of $T$ is at most 1, so $\sum_ir_i^2\le\lambda_0^{-2}\le e^{48D^3\ell}$. For $t\ge D/2$ we have $(t-2)/D\ge\frac13$, hence $e^{-(t/D)x_i}\le r_i^2e^{-x_i/3}$. By (3.13) the levels with $x_i\ge X_*$ then contribute at most $C_KD^4\ell\,e^{-48D^3\ell}$ to either side of $(\mathrm R_{\rm hyb})$. Since $\sum x_ie^{-(t/D)x_i}\ge(u-\varepsilon_0)e^{-u}$ on the shell, this costs any $\varepsilon>0$ in $K$ once $D$ is large. In the expected window $X_*$ is shorter than $X_{\rm UV}$ by almost a factor $D$.
4. *$(\mathrm R_{\rm hyb})$ with $K$ implies $(\mathrm R_{\rm hyb,trunc})$ with $K+\varepsilon$* for large $D$, if $(1+\beta)(1+\log^+\beta)\le cD/K$ with $c=580/(288\,\ell(1))\approx0.17$. Under this condition $X_{\rm UV}\ge X_*$, and item 3 bounds what is cut off.
5. *Theorem III.2 holds for all real $t\ge1$* (2.A).

### 8.5 Tried and dropped

- *A score centred by functions of one end only.* It is not blind to rotations. On NOTE's rotating two-level family, where all speeds are 0, its second moment is 0.30 at angle 0.4 and vanishes only at $\pi/4$ (guide, `guide_rot2.py`).
- *A start value 1/256 for the climb.* Row 2431 already has 1/200.

---

## 9. Receipts

**Lean 4.36.0**, core only, no `sorry`, no `native_decide`, one process at a time. All four files end with exit 0. The logs with the printed axioms are next to them.

| File | What it proves | Axioms |
|---|---|---|
| `Check2595.lean` | Polynomial identities of II.1, II.3 and the U(1) case; numerals behind 71, 64, 768, 196608 | identities: `propext`, `Classical.choice`, `Quot.sound`; numerals: none |
| `SharpE.lean` | $64\cdot5041<71\cdot4977$ (`c71`, used in 2.A); the rest belongs to the dropped start value 1/256 | none |
| `Sharp8.lean` | Numerals of Lemma A | none |
| `VolCredit.lean` | Numerals of Theorem C | none |

**Guides** (floating point, one process, never a proof step). Each `.py` has its output in a `.out` file.

| Script | What it tests |
|---|---|
| `guide_rotor` | (4.5), (3.12), (3.13) and the Bessel lemmas on a one-link rotor |
| `guide_ambush` | Proposition III.1 and the width of 8.4 |
| `guide_rates`, `guide_range` | The rates and ranges of Question 2 |
| `guide_volcredit`, `guide_torelon` | The volume term, and what winding strings do to it |
| `guide_cut` | Proposition T on a one-link rotor: (a) to $10^{-12}$; (b) to $10^{-11}$, and $6\cdot10^{-4}$ at $\beta=6$, where the transport equation is badly conditioned |
| `guide_compress`, `guide_vtcub`, `guide_cubic` | Compression against transport; (VT) and (CUB) in free models; the first test of (VT) |
| `guide_biscore`, `guide_rot2`, `guide_sharpE` | The variants dropped in 8.5 |

**Runs that went wrong.** The first `guide_vtcub.py` ran over four minutes. I stopped it and rewrote it in closed form. The first test of the score identity used finite differences and was off by 2%; exact perturbation derivatives replaced them. `guide_sharpE.py` crashed at large $u$ by underflow and was repaired. The first `guide_cubic.py` stopped at $D=24$, where the sum had not settled; the stored version goes to $D=48$ and to the continuum limit.

**Searches.** I searched `LANE/FINISH.md` and `LANE/library/` for: commutator, null directions, cut slice, vacuum transport, dilation generator, isospectral, volume term, volume derivative, block score, pair score, level set, variable depth, one-particle gas, logarithmic rate. "I found no earlier version" in section 8 means only that these searches gave none.

**Files.** I wrote only `check.md` and the files in `check-2595/`. Nothing in LANE was changed. Nothing was committed or sent.

RESULT: HOLDS as stated: every claim that NOTE marks PROVED outside its §5.1 (Theorems I, II, II.4, III.2, III.3, IV; Lemmas II.1–II.3, III.4, V.1; Propositions I.2, I.4, III.1, III.6; Corollaries I.3, III.5). III.3(2) and the continuum part of IV(3) are conditional on (X) and the construction, III.6 on endpoints I did not check. FAILS: no theorem; only the sentence "We prove … saturated" (NOTE:11, first failing line NOTE:65) has no proof. NOT CHECKED: §5.1, the endpoints of III.6, (X), the construction. REACH: Theorem I and Proposition I.4 exclude the last step of (Z5) and the raw estimate (CE), not the heat-bath or block-score methods. WORTH: (R_hyb) is (VIR_K) on a thinner set, no endpoint moves, and with α < 1/1310 and the expected rates the consumer closes (O) only for u ≥ 4151, or at u = 18 if the volume term is kept (8.1, unchecked by others). FIRST UNPROVED STEP: (R_hyb) on w(t) = u with rates K_k such that Σ 1/K_k = ∞, which already implies a lattice gap at every coupling.
