# Check of gap-su2-sheetk-astra62.md (FINISH row 1816)

Checker: Opus 5.5 (this file). Author of the checked note: gpt-6.2-astra max, row 1808.
Status: closed. Steps were appended as they finished. Not committed.

## Plan

1. Read the checked note in full. Read SU2.md rungs SW-c, SW-e, G-k.
2. Read row 1801 (sheets-fable) and its check 1806; row 1804 (necessity) and check 1807.
3. Read the Lean wells WellCert.lean and ChimneyCert.lean for the well data.
4. Check item 1: the mixed mark and the 1/19 activity bound. Recompute margins with exact rationals.
5. Check item 2: coarse sum 10/81 and the widths.
6. Check item 3: fixed bond width 4/25 fails the singleton test.
7. Check item 4: SW-e coverage, escape losses, Dirichlet comparison constant 1/576.
8. Check item 5: G-k mixed-Hessian failure, margin <= 3 - 2 beta.
9. Check item 6: U(1) circle-well barrier and the 5D statements.
10. Check item 7: RESULT against the body.
11. Write the verdict line.

Scripts live outside the clone, in a scratch directory. They are named in each step.

## Steps

### Step 1-2. Reading (done)

- Branch pulled; the checked note is at `9229c59df` of the lane branch (git log -1). I read the checked note in full (386 lines).
- I read the SU2 ladder rows SW-c, SW-e, G-k. I read row 1801 sections 3 to 6 (COUNT, E, CAP, RP-L, CBG, POS, T, SWAP, CAP', TE, PE, SHEET, 6.1). I read check 1806 sections on PE, SHEET, the coarse repair (threshold 9^6/10^7, root sum 10/81) and the 5D induction.
- The fine inputs the note uses are: TE with one-face weight below 1/56 at width 1/20 (check 1806, PROVED there); SWAP and CAP' (row 1801); COUNT with the parent-edge repair (check 1806).

### Step 3. Context for the kernel and for (G-k) (done)

- Row 1781 (6.3) defines the kernel on straight coarse paths, $W_c=U_{e_1}U_{e_2}U_{e_3}U_{e_4}$, with stiffness $4\alpha y=\alpha\beta=a$. Row 1794 Lemma KER restates it: given $U$, the $V_c$ are independent with density $e^{a\,c(\bar V_cW_c)}/z(a)$. The note's joint law matches this.
- Row 1751 §3.3 defines (G-k): for every $\Phi$, every $V$ and every exterior, $p_B$ is a lower Poincare constant, $q_{BB'}$ an upper operator-norm bound on mixed second derivatives, and $\gamma_k=\min_B(p_B-\sum q_{BB'}e^{\kappa_f d})>0$. So $p_B$ is an infimum and $q$ a supremum. The note's reading in item (5) matches this.
- Row 1804: the planar wells have $a=m v'/r$ (fixed example, about $2.6\beta$), $a\to m/2$ in the $t$ family (with $a> m/(2u)> m/2$), and $a=m/2$ in the fixed-stiffness case. In 4D $m=5$, so $a\ge 5\beta/2\ge5$ on $[2,8]$. The lower-point mismatch is $c(\bar V_iW_i)=C=2v^2-1$. The positive-trace chimney data ($\gamma,\sigma,H^{\rm bot}_i=\gamma-\sigma q_i$, far-link fields) were read from row 1804 lines 189-208.
- WellCert.lean: `interaction` has four faces $\operatorname{Re}(S_iB_iA_{i+1}\bar S_{i+1})$ and four signed edges $\pm\operatorname{Re}(A_iB_i)$ (last sign negative, coarse plaquette $-1$); `block` adds $\sum_l \langle\mathrm{staple}_l,U_l\rangle$. I use these definitions directly in the scripts below.

Scripts (outside the clone, `python3 -I`, standard library only, `fractions.Fraction`): `/private/tmp/claude-501/sheetk-check-1816/arith.py` (output `arith.out`, 64 PASS lines, one intended FAIL), `chimney.py` (output `chimney.out`), `wellpath.py` (reads `lean/well/WellCert.lean`; output `wellpath.out`). No sympy or mpmath was installed on this machine. I wrote my own polynomial, Sturm and quaternion code. Floats appear only where a line says "float".

### Step 4. Item (1): the mixed mark and the bound 1/19 (done)

Line-by-line.

- **Joint law, PROVED (I re-derived it).** At fixed $U$ the map $V_c\mapsto H_c=V_c^{-1}W_c(U)$ is a Haar bijection. The kernel density becomes $e^{a\,t(H_c)}/z_G(a)$ and does not depend on $U$. The $U$-marginal is exactly $\mu_\beta$ because each kernel factor integrates to 1. So $\mathbb P(P,J)=\mu_\beta(P)\,q_G^{|J|}$ for every face set $P$ and bond set $J$. The bound $q_G\le h_G(\delta)e^{-a(1-\delta)}/z_G(a)$ and $dq_G/da=\mathrm{Cov}(\mathbf 1_{\rm cap},t)\le0$ are correct.
- **Answer to the brief's question.** The kernel-bond part does **not** come from the chessboard or POS machinery. It is an exact factorization from Haar invariance, valid only in the joint law with the coarse links integrated. POS (row 1801, checked 1806) enters only through the fine-face factor. Scope: this is a bound on joint probabilities of the first bare Wilson step. It gives nothing conditional on a fixed $V$, which is the law that (G-k) and the fluctuation activities read.
- **Bond weights, PROVED.** The $S^3$ density of $u=1+t$ is $(2/\pi)\sqrt{2u-u^2}$. Inequality (2) follows from $\sqrt{1-u/2}\le1-u/4$. $4\sqrt2/(3\pi)=0.600211<601/1000$. $z_2(2)\ge19/12$ from the moments $1/4,1/8$ (all even terms are positive). Exact checks: the author's product is $0.004979<1/200$; with the same bounds my value is $0.004877$; a float quadrature of the exact $e^{1/10}q_2(2,4/25)$ gives $0.004281$. At width $1/32$, $e^{1/10}h_2(1/32)\le0.003647<1/200$ for every $a\ge0$. $q_2(a,4/25)$ decreases in $a$ (floats at $a=0,2,3,5,8,20$ agree with the covariance proof).
- **Counts, PROVED.** A face has $4(2d-3)=20$ face neighbours. It has at most one parallel edge per direction on a coarse line, since its two parallel edges differ by $e_j$ and $s\ge2$. So it has at most 2 bond neighbours. A coarse bond has at most $2(d-1)s\le24$ face neighbours and $4d-2=14$ bond neighbours. The tree recursion with these slot counts is the standard COUNT argument without the parent repair; it is conservative.
- **Inequalities (3), PROVED by exact rationals.** Left sides: $0.0523344\in(52334,52335)\cdot10^{-6}$ and $0.0241957\in(24195,24196)\cdot10^{-6}$, below $1/19$ and $1/40$. The one-face input $e^{1/10}w<1/56$ at width $1/20$ on all of $[2,8]$ is CITED from check 1806 (its uniform monotonicity step is PROVED there). Margins $11/152$ and $1/10$ below $1/8$ are exact.
- **Verdict (1): HOLDS.** The mixed activity is at most $1/19$ (face root) and $1/40$ (bond root) for every volume, $2\le\beta\le8$, $L_c=2,4$, with $\kappa_{\rm bad}=1/10$, $\delta_0=1/20$ and the strength-dependent $\delta_k$ of (1). The bound is for the joint law only.

### Step 5. Item (2): coarse sum 10/81 and the widths (done)

- **Residue order, PROVED (re-derived).** A face using the forward edge $(x,i)$ has base $x$ (same cell, not selected) or $x-e_\nu$. If $x-e_\nu$ is in another cell then $r_\nu=0$ and its residue sum is larger by $s-1\ge1$, also across the seam since $s\mid L$. So no later face uses that edge. For an upper edge $(x+e_j,i)$ with $r_j<s-1$, the out-of-cell base $x+e_j-e_\nu$ needs $r_\nu=0$ and has residue sum larger by $s$. Correct.
- **Bound (4), PROVED.** SWAP (row 1801) moves to the signed law; CAP' gives a density at most $D_G(2(d-1)\beta)$ on one free edge; the later indicators do not read it. Each selected face pays one full cap factor.
- **Bound (5), PROVED (re-derived).** The shifted factor $u_j'=P_{j-1}^{-1}e^{n\theta/k}P_j=\cos(\theta/k)u_j+\sin(\theta/k)P_{j-1}^{-1}nP_j$ is correct, and left translation keeps the fiber Haar measure. The $n$-average kills every sine term. Jensen inside the fiber gives the stated lower bound with $|t(g)|\le1$ and $|m_j|\le(2d-3)\beta$. No other plaquette holds two of the $k$ edges. Polar Haar coordinates around $g$, $1-\cos x\le x^2/2$, $\sin^2x\ge x^2-x^4/3$ on $[0,\sqrt3]$ and a negative tail beyond give $\sqrt{\pi/2}\,\lambda^{3/2}/(1-1/\lambda)$. The fractions $1,2(s-1),(s-1)^2$ over $s^2$ for $k=2,3,4$ are correct. Clipping after averaging is an upper bound since $\min$ is concave.
- **Table after (6), PROVED by exact rationals.** For each of the eight rows I recomputed $\bar B$ (rigorous square-root upper bounds, $\pi<3.14159265359$), $e^{u}$ (Taylor lower sums), $h_2(\delta_0)$ by (2), and
$x=4e^\kappa q+N\min(1,\bar Bh)/e^{u}$. All eight pass. My values of $x$: $0.05230,0.04938,0.04723,0.05101,0.05209,0.05293,0.05119,0.05119$. The author's certificate route gives $0.05250,0.05005,0.04740,0.05115,0.05217,0.05301,0.05133,0.05130$, each at most the printed entry. Every printed $\bar B$ is an upper bound and every printed $E$ a lower bound. The largest printed $x=531/10^4$ leaves exactly $441/10^7$ below $T=9^6/10^7$. The bond bound $8.42\cdot10^{-5}<10^{-4}$ for $a\ge5$ at width $4/25$ holds. The decrease in $\beta$ from each $\beta_*$ holds: $3/(2\beta_*)-2(1-\delta_0)<0$ in every row.
- **Root sum.** $T(10/9)^7=1/9$ and $(1/9)(10/9)=10/81$, exactly. This is the parent-edge repair of check 1806. CITED and correct.
- **Width 1/20 at side four and $\beta=2$.** The test gives $x\approx4.44$ (my run). The test fails there. The note says this case is undecided. That is correct: a failed sufficient test decides nothing.
- **Corner neighbours, PROVED.** Bond weights $1.62\cdot10^{-4}$ and $8.4\cdot10^{-5}$ are below $1/6000$. $x=0.00328$ (side 4), $0.00086$ (side 2), both below $7/2000<1/224$. $1/y_{80}=216.10<224$.
- **Verdict (2): HOLDS.** The face-neighbour coarse sum is at most $10/81$ on $[2,8]$ with widths $3/250$ ($s=2$), $1/500$ ($s=4$), and $1/20$ for $s=4$ from $\beta=53/10$ (or from 5 when $a\ge5$). These are bounds on joint probabilities of cell marks, as in item (1).

### Step 6. Item (3): fixed bond width 4/25 fails the singleton test (done)

- At $a=0$ the $H_c$ are independent Haar variables, independent of the fine field. A 4D cell has four assigned bonds, so $\mathbb P(\text{cell marked})\ge1-(1-h_2(4/25))^4$, exactly as a lower bound.
- Exact checks: rigorous $h_2(4/25)>0.03684>1/28$ (float exact $0.03748$); the author's chain gives $0.03611>1/28$; $1-(1-h)^4>0.1394>1/8$. The singleton term of the cluster sum is a true probability, so this is a real lower bound on the activity, not a failed sufficient test. Continuity in $a$ extends it to small $a>0$. 5D (five bonds) and the circle ($h_1\ge0.1801$) also pass the lower bound.
- Scope: the failure concerns the coarse cell sum. In the fine mixed sum of item (1), the bond singleton $e^{1/10}h_2(4/25)\approx0.041$ is below $1/8$.
- **Verdict (3): HOLDS.**

### Step 7. Item (4): SW-e coverage, escape losses, the comparison (8) (done)

**Coverage of the wells.**

- Row 1783 chimney: a frozen fine face at $-I$ has $t=-1$. Every width $\delta_0>0$ marks it. HOLDS (CITED geometry, row 1783 and check 1786).
- Row 1804 planar wells: at the lower point $c(\bar V_iW_i)=C=2v^2-1$, so $1+t=2v^2$. At $v=7/25$ this is $98/625<4/25=100/625$. In the $t$ family $v<1/4$ gives $2v^2<1/8$. The stiffness is $a\ge m\beta/2\ge5$ in 4D (and $7\beta/2$ in 5D), so the width $4/25$ of (1) applies. HOLDS.
- Row 1753 printed well, unmarked realization. From `WellCert.lean` (`unitTable = critical`, `fieldTable = staple`, both re-derived by my script): $\max|\langle U^*,\mathrm k\rangle|=200/339<3/5$; $\min t(U^*)=-0.1439>-1/6$; boundary $|f_{\mathrm k}|<3/100$; spokes $|f_{\mathrm k}|<1/50$, $f_0>2/25$; $\min$ strength $=1843/1000$. Mismatch traces $0.918220,0.867193,0.856644,0.862316$ and internal traces $0.946196,0.939499,0.954606,0.953036$ (floats of exact values; they match the note to the stated $10^{-6}$). Collar: $\max|w|=0.3195<1/3$, $\max|w_{\mathrm k}|=0.0069<1/100$, $\max|w_{\mathrm k}|/|w|=0.168\le1/4$, $\min|1-f_l|=0.683\ge67/100$ on the boundary, $\min\langle T^+,\mathrm k\rangle=0.949>7/8$ (floats). $4\arccos(7/8)<2\pi/3$ and $-(21+4\sqrt{15})/40=-0.9123>-37/40>-19/20$. The staple bookkeeping (one outward planar staple 1 plus four translates summing to $4w$) is correct. The face-by-face lattice enumeration of the collar I did **not** replay: UNVERIFIED at that level. The bounds it rests on hold.
- Row 1804 positive-trace chimney: every fine trace is at least $\gamma^2>0$ and every coarse path product is 1 (row 1804, checked 1807). It misses the mark. HOLDS.

**Escape loss $19\beta/200$ for the positive-trace chimney, PROVED (independent exact check).** `chimney.py` builds the row 1804 action from its words, pins and frozen rings, not from the note's (7). The gradient at the identity is exactly zero (this fixes the conventions). Along the path $B_i=1$, $A_i=c+pv_i$, $M_i=r+eb_i$ the action change $G(t)$ equals the note's expression (7) exactly at $t=1/7,1/3,1/2,3/5$. With the common denominator $(3+t^2)^2(18+t^2)^4$, a Sturm count gives no root of $G+19/200$ on $(0,3/5]$, and none of $G+9/100$. So the loss is below $9\beta/100<19\beta/200$. The sampled minimum is $G\approx-0.08838$ near $t=1/3$. $R(3/5)=274/12495$ exactly. The endpoint gain is $G(3/5)=0.01817>3/200$.

**Escape loss $7\beta/80$ for the row 1753 point.** I re-derived the identity $F(\theta)-F(0)=\tfrac\Delta2(1-\cos\theta)-[Q(d)-Q(b)]\sin^2\theta+L\sin\theta(1-\cos\theta)$ from the quadratic-plus-linear form, stationarity and $b_j\perp u_j$. `wellpath.py` builds the physical 12-link action from `WellCert.lean` directly. Exact: $\Delta=0.021285>1/50$; $m_j\perp d_j$; the reduced endpoint scalars $6391795/8571849$ and $975517/1115707$; table $M,D$ within $5.0\cdot10^{-6}$ of $m,d$. Floats: $Q(d)-Q(b)=0.092855<97/1000$, $|L|=1.8\cdot10^{-4}$, and a 20,001-point scan of the full path gives a largest loss of $0.0823$ (sign $+$) or $0.0827$ (sign $-$), below $7/80=0.0875$. The completed-square bound $0.087258<7/80$ is exact. The author's rational certificate for the four corner energy terms I did not replay digit by digit. My float value of $Q(d)-Q(b)$ agrees with the author's $92840\cdot10^{-6}$ plus the stated error terms. Status: HOLDS (author's hand proof; my check is a separate float implementation from the Lean data).

**The comparison (8).**

- Derivation, PROVED (re-derived). Left translation keeps unit speed. Cauchy-Schwarz along the path, Haar invariance, $\inf F\ge F_0-h-K\rho$ on the translated balls, Jensen on the left, and $\mu(A)\le|D|e^{\beta(F_0+K\rho)}/Z$ give $\mu(A)(\bar f_B-\bar f_A)^2\le\ell^2e^{\beta(h+2K\rho)}\mathcal E(f)$. Constants: $\ell<16$ ($24\pi/5$ for row 1753; below $3/2$ for the chimney, speed $\sqrt{56}/3$); $K\le100$ (row 1753: $16+8+4$; chimney: $28+12\cdot4=76$, 5D lift $28+12\cdot6=100$); $h+2K\rho<1/10$ in every case; $e^{4/5}<9/4$. So $\operatorname{cap}(A,B)/\mu(A)>e^{-\beta/10}/256>1/576$ on $[2,8]$. HOLDS as a stated inequality.
- **It is not a Poincare inequality.** It bounds the Dirichlet energy only of functions that equal 1 on one ball of radius $10^{-5}$ and 0 on another. For such small balls in 36 real dimensions the true ratio $\operatorname{cap}(A,B)/\mu(A)$ grows like $\rho^{-2}$ as $\rho\to0$ (the cost of leaving the ball). So (8) is far from sharp and says nothing about the quantity that limits a gap, the basin ratio $\operatorname{cap}(W,B)/\mu(W)$ for the whole well $W$. Since $\mu(A)/\mu(W)\to0$, nothing transfers from $A$ to $W$. ARGUED (standard capacity scaling; not written out here).
- **What it gives for a global gap: nothing.** The substantive fact is the path bound itself: each unmarked well has a barrier below $0.1\beta$. A lower bound on the block or global Poincare constant needs a basin-level or functional estimate. Item (5) shows the raw twelve-link (G-k) criterion fails regardless. The note's body says this ("Extending it to the conditional variance of a whole basin ... requires additional estimates").
- **Verdict (4): HOLDS AFTER CORRECTION.** Coverage HOLDS: rows 1783 and 1804-planar are marked; row 1753 (realization) and row 1804 positive-trace chimney are unmarked and have escape losses below $7\beta/80$ and $19\beta/200$ (the chimney bound I proved independently, even $9\beta/100$). Correction: (8) is a true but very weak two-ball capacity bound, not a Poincare-type gap comparison. The ladder phrases "SW-e, PROVED" and "Equation (8) absorbs both losses" must become "every listed well is marked or has an explicit escape path with loss below $0.1\beta$; no gap statement follows".

### Step 8. Item (5): failure of the raw (G-k) criterion (done)

- (G-k) as defined in row 1751 §3.3 takes $p_B$ as an infimum over all $\Phi,V$ and exteriors, and $q_{BB'}$ as a supremum. So the Rayleigh test and the derivative test may use different configurations. Correct reading.
- Rayleigh test, PROVED. At a zero-staple exterior (W1 of row 1753; CHIM-DISJOINT of row 1783, both CITED) a gauge rotation at a block-path midpoint (planar) or a middle vertex (chimney) keeps the conditional action. An incident link then has Haar marginal. Its scalar coordinate has variance $1/4$ and mean squared gradient $3/4$ on $S^3$. So $p_B\le3$. On $S^1$: $1/2$ and $1/2$, ratio 1.
- Derivative test, PROVED. At the flat field exactly one Wilson plaquette holds $e$ and a given parallel translate. Its mixed entry in a common unit tangent is $\partial_s\partial_t\cos(s-t)=1$ times $\beta$. Orthogonal tangents give zero. A straight kernel path holds at most one of them. The row norm over $j$ translates in one block is $\sqrt j\,\beta$, and $\sum_{B'}\sqrt{j_{B'}}\ge\sqrt m$. With $m=2(d-2)$: $2\beta$ in 4D, $\sqrt6\,\beta$ in 5D. The chimney translates ($\pm e_4$, $-e_1$, $-e_2$ of the bottom vertical at corner $(1,1)$) are outside the block. Correct.
- Margin $p_B-\sum q e^{\kappa_fd}\le3-2\beta\le-1$ on $[2,8]$; circle $1-2\beta$; 5D $3-\sqrt6\,\beta$. Exact.
- Scope: this kills only the raw sufficient criterion for covers that use one of these twelve-link blocks. It says nothing about the true block or global gap. The note says so.
- **Verdict (5): HOLDS.**

### Step 9. Item (6): U(1) circle barrier and the 5D statements (done)

- **Circle barrier, PROVED (my own argument, stronger than printed).** With zero pins and $a=\beta$ the action is $\beta\sum_{k=1}^8\cos\theta_k$, with $\theta_k$ the four face angles and the four negated mismatch angles. On continuous real lifts of the link angles $\sum_k\theta_k=\pi$ holds identically (the spokes telescope; the four $V_i=e^{i\pi/4}$ give $-\pi$). One global component has all $\theta_k=\pi/8$. The other has all $\theta_k\equiv-\pi/8$, so its lift is $-\pi/8+2\pi n_k$ with $\sum n_k=1$. Along any path some $\theta_k$ crosses $\pi$, where the action is at most $6\beta$. So the barrier is at least $(8\cos(\pi/8)-6)\beta=1.391\beta>2(\sqrt2-1)\beta=0.828\beta$. The printed bound HOLDS (it is not sharp). The collar for this circle well (all fine and kernel tests pass) I did not replay: UNVERIFIED in detail; the ring traces $\cos(\pi/8)$ are correct.
- Interpretation: the circle well is one of two global components, not a strict non-global maximum. It shows that a twin can carry a barrier of order $\beta$ without a mark. ARGUED, and fair.
- **5D and U(1) cluster sums, PROVED by exact rationals** (`arith.py`). U(1): bond weights $0.0031$ and $0.00121$ below $1/200$; $z_1(4)\ge9$; $\pi e^{1/2}\sqrt7=13.70<14$; $x=0.02939<7/200<T$; $D_1(48)$ bound $35.89<37$; fine factor: $(D_1h)^3<(48/200)^8$ exact. 5D: $D_2(64)$ bound $649.3<660$; fine factor: $\epsilon^3<(48/200)^{10}$ exact; $B_{2,5}(2)=38.07<39$; $x=0.03426<7/200<9^9/10^{10}$, which gives root sum $1/9$ without the parent repair; $(33/32)^{50}=4.658<5$, so the common mixed tree bound $1/32$ holds. The 5D POS input is CITED from check 1806 (PROVED there).
- 5D escape paths: the extra-loss arithmetic ($8\xi[(1-c)+(1-r)]<24\cdot10^{-5}$, and $8(3/10)/1500$) is correct. I did not rebuild the 5D lifted actions. UNVERIFIED beyond the arithmetic.
- **Verdict (6): HOLDS** (barrier bound true and not sharp; 5D lifted escape paths UNVERIFIED beyond arithmetic).

### Step 10. Item (7): RESULT against the body, and other sections (done)

Other sections, briefly.

- Third mark $t(V_P)\le-1+10^{-60}e^{-2a}$: the greedy edge choice, the factor $D_G(a)\le e^a$ on a non-witness coarse edge, and the extra term $\binom d2e^{1/10}10^{-30/d}$ ($<10^{-6}$ in 4D, $<1/80000$ in 5D) are correct. HOLDS. Its neighbourhood is microscopic, so it covers exact centres only. Its claim to cover the hash-only `adv3.json` geometry rests on a reported coarse centre that is not on file: UNVERIFIED.
- Planar barrier (7a), the $3\beta/40$ path and its 1,028 norm tests: not checked here. The note labels the $3\beta/40$ bound ARGUED with a computation gap. That label is correct.
- "Nearby certified exteriors": the constants $10^{-4}$ per link and $1/5000$ in sup norm come with "after shrinking the neighbourhood" and no explicit radius. ARGUED, not PROVED as labelled. The qualitative persistence is standard.
- The repo-search CITED lines (main, PRs 10114 and 10141, the outline index) I did not open: UNVERIFIED, not needed for any verdict above.

RESULT line of the note against the body.

- "PROVED mixed fine and coarse probability bounds below 1/8 on [2,8], with explicit strength-dependent widths." HOLDS. It should say "joint law with the coarse links integrated, first bare Wilson step".
- "Every fully specified SU(2) well listed is marked or has the local capacity bound (8)." True as worded. But (8) carries no gap content (step 7). The substantive statement is the explicit escape path with loss below $0.1\beta$.
- "Global gap absorption and the hash-only endpoint remain open." HOLDS.
- Omission: the RESULT does not state the negative result of item (5). It should.
- Over-claims outside the RESULT line: the heading "a local gap comparison that spends the barrier", the ladder line "SW-e, PROVED for the fully specified SU(2) wells" (SW-e is the necessity rung, REFUTED by row 1804; what is proved here is coverage), and "Equation (8) absorbs both losses".
- **Verdict (7): HOLDS AFTER CORRECTION.** The RESULT line does not claim more than the body proves. The ladder update and one heading do. Suggested SW-e ladder text: "coverage PROVED for rows 1753, 1783, 1804: marked (1783 fine face; 1804 planar kernel bonds) or an explicit escape path with loss below $7\beta/80$ (1753) and $19\beta/200$ (1804 chimney); the two-ball bound (8) is not a Poincare inequality and gives no gap; raw (G-k) fails for these twelve-link covers".

Status: closed. Checker labels: PROVED = re-derived or exactly recomputed here; CITED = taken from a checked row; ARGUED = reasoning without full proof; UNVERIFIED = not checked here.

RESULT: (1) HOLDS: joint-law factorization re-derived (kernel part is exact Haar independence, not POS; valid only with coarse links integrated, not at fixed V), bond weights 0.00488 and 0.00365 < 1/200, (3) left sides 0.052334 and 0.024196 exact, mixed activity <= 1/19 on [2,8] at L_c = 2, 4; (2) HOLDS: residue order and the k-edge rotation bound (5) re-derived, all eight table rows recomputed exactly (largest x 0.05293 < 9^6/10^7), root sum 10/81, corner x < 7/2000, width 1/20 at side 4 and beta = 2 correctly left undecided (test gives x about 4.4); (3) HOLDS: h_2(4/25) > 0.0368 > 1/28 gives singleton probability > 0.139 > 1/8 at a = 0, a true lower bound; (4) HOLDS AFTER CORRECTION: rows 1783 and 1804-planar marked, row 1753 realization and 1804 chimney unmarked, 19 beta/200 proved independently by exact Sturm count (even 9 beta/100), 7 beta/80 reproduced by a separate float implementation from WellCert.lean (Q(d)-Q(b) = 0.0929, scan max loss 0.083), collar bounds hold but face enumeration UNVERIFIED; (8) is a correct two-small-ball capacity bound, not a Poincare inequality, its true ratio grows like rho^-2, and it gives nothing for a global or block gap, so "SW-e PROVED" and "(8) absorbs both losses" must be withdrawn; (5) HOLDS: p_B <= 3 and sum q >= 2 beta give margin <= 3 - 2 beta (circle 1 - 2 beta, 5D 3 - sqrt6 beta), a failure of the raw criterion only; (6) HOLDS: circle barrier is in fact >= (8 cos(pi/8) - 6) beta = 1.391 beta > 2(sqrt2 - 1) beta, U(1) and 5D cluster sums recomputed exactly, 5D lifted escape paths UNVERIFIED beyond arithmetic; (7) HOLDS AFTER CORRECTION: the RESULT line stays within the body but should name the joint law and the (G-k) failure; the ladder update and the heading of (8) over-claim.
