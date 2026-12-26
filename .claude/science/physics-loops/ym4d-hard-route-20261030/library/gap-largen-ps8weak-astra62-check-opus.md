# Check of row 1744: gap-largen-ps8weak-astra62.md (FINISH row 1748)

lead: anthropic/claude-opus-5-5 laptop subagent

Started Sat Nov 28 20:13:47 UTC 2026. Checked by Claude Opus 5.5; author of the checked file gpt-6.2-astra max.

## Plan

1. Read the checked file in full (298 lines), ladders/PS.md, and the context rows 1720 and 1722.
2. List every PROVED item. Check each one line by line.
3. Recompute the exact residual on the 16-step commutator and every rational constant with exact arithmetic (python3 -I, fractions or sympy). Guides only.
4. Decide whether the coexistence route (11) is well posed.
5. Give HOLDS / HOLDS AFTER CORRECTION / FAILS per item, then one RESULT line.

## Progress

- 20:20Z. Read the checked file in full (298 lines), ladders/PS.md, and the cited parts of rows 1720 (equations and cuts, force bound, selection, line 242) and 1722 (section 4, the (PS') definition). The (P) form in the checked file matches row 1720's F_0^e and row 1722's (PS'). The (PS') centre W_beta is translation invariant with W_beta(p) real (row 1722, section 4).
- Hand check of all PROVED items done in scratch; findings below. Exact guide script next.

- 20:45Z. Exact and float guides run with python3 -I (no sympy on this machine; fractions and hand factorisations, floats only as guides). Script and log are outside the repo, in the session scratchpad (ps8w/guide2.py, ps8w/guide.log). They are not proof.

## Method

I read every PROVED step and redid each derivation by hand. I did not reuse the author's intermediate lines. Where a step cites rows 1720 or 1722, I read the cited lines. The conventions match: (P) here is $w=F_0^e(w)$ of row 1720, and (PS') of row 1722 §4 has a translation-invariant centre $W_\beta$ with $W_\beta(p)$ real. This check is by a different provider, but it follows the same derivations. It is not an independent derivation in the sense of a different method or a compute or Lean check.

## Item by item

### 1. Flux trials (1)–(5) and the continuation obstruction. HOLDS

- (2), first identity. The plaquette current has symbols $|\hat b_\mu|^2=|t_\nu|^2$, $|\hat b_\nu|^2=|t_\mu|^2$. Lattice symmetry gives $\int|t_\mu|^2/\omega\,dm=1/4$. So $V_{b_p}=1/2$. Checked.
- (2), second identity. I summed the six faces that start along $e=(0,\mu)$. The summed symbol is $S_\lambda=\omega\delta_{\lambda\mu}-t_\mu\bar t_\lambda$. A closed current has $\sum_\lambda t_\lambda\hat j_\lambda=0$. So $\sum_pK(j,b_p)=\int\overline{\hat j_\mu}\,dm=j(e)$. Checked. The integrals converge since $1/\omega$ is integrable in four dimensions.
- Background. $a_\nu(x)=\phi\sum_{\mu<\nu}x_\mu$ has curl $\phi$ on every positive $(\mu,\nu)$ face. A translation adds a constant edge field, and its pairing with a closed current is zero. At each edge the three pairs of faces have angles $\pm\phi$ and the same damping $r=e^{-1/(4\beta c)}$. So (C) holds exactly and $|w_+(p)-w_-(p)|=2r\sin\phi$. Checked.
- (4). Insertion at a reverse visit also adds $+b_p$, so $\sum_x\sigma_x$ gives the factor $t$. The trace ratios are $re^{\mp iF_p\pm sk_p}$. The identity (4) is correct (float guide error $2\times10^{-12}$). The constant imaginary part cancels because $\sum_p\sin F_p=0$. The linear real part is $rt^2/n$ by (2). The leading split term is $1+(t^2-n)/n=t^2/n$. Checked.
- (5). Split cost $(n-1)sB\le hsB$; the bound $|K(j_1,j_2)|\le g\|j_1\|_1\|j_2\|_1\le gh^2/4$ is even smaller than $B$. The $1-r$ cost is at most $hs/4$. The factor $|w(l)|re^{s|k_p|}\le1$ follows from $|k_p|\le\sqrt{V_jV_b}\le(V_j+V_b)/2$. The deformation remainder is $\beta[cs^3M^3+3s^2M^2]=M^3/(\beta^2c^2)+3M^2/(\beta c^2)$, at most $(M^3+3M^2)/(\beta c^2)$ for $\beta\ge1$. So (5) holds.
- Consequence. Given fixed $(L,\ell_1,\delta)$, take $\beta\ge K(\ell_1,c)/\delta$ with $r\sin\phi>\epsilon$. Then $w_+$ passes every (P),(C) test of row 1722 §4, but $|w_+(p)-W_\beta(p)|\ge r\sin\phi>\epsilon$ because $W_\beta(p)$ is real. So the "real centre" sentence already gives the conclusion for one trial. The quantifier reading (tests may depend on $\beta$) is stated correctly.
- Wording only: "uniformly in the edge and the box" should read "uniformly in the edge and the loop position"; the trials live on $\mathbb Z^4$.

### 2. Two-face bound (6), the exact commutator residual, and the 1/(27β) rate. HOLDS

- Force identity: row 1720, "force bound", gives $\sum_{r\ni e}\operatorname{Re}w(r)=\beta\tau(Y_e^2)$. Read at the source. The singleton row of $q$ gives $w(q)=-i\beta\tau(Y_eQ)$; with $\tau(Y_e)=0$ and Cauchy–Schwarz, $|w(q)|^2\le6\beta(1-|w(q)|^2)$. Checked.
- Commutator row. I enumerated the 16 steps (guide script). The first edge of $p$ is visited at steps 0 and 11 with signs $+1,-1$, so $t=0$ and $j_l=0$. The two cuts give children with currents $b_q$ and $-b_q$; their traces are $\tau(PQP^*)=w(q)$ and $\overline{w(q)}$. Both cuts are at the start of $e$, so one $Y_e$ serves both. The deformation side is $-\tfrac{i\beta}2\tau(Y_e(u_l-u_{l'}))$ with $u_{l'}$ a unitary conjugate of $u_l$. Its modulus is at most $\beta x\|Y_e\|_2\le\sqrt{6\beta}\,x$. With $1-\operatorname{Re}w(l)=x^2/2$ the quadratic gives (6). Root checked (float guide error $3\times10^{-17}$).
- **Exact residual recomputed.** For a commuting trial $w(l)=1$, the product of split traces is $e^{-2V_{b_q}s}=e^{-s/2}$, and the deformation side is exactly zero (both cuts give the same currents $\pm b_r$ with opposite signs). The (P) residual is exactly $1-e^{-1/(2\beta c)}$. Agrees with the file.
- Rate. With $\delta\le1/8$: $\sqrt{1-\delta}-2\delta\ge\sqrt{7/8}-1/4\ge1/2$ (equivalent to $7/8\ge9/16$, exact). Then $1/4\le6\beta(9/8)\delta=(27/4)\beta\delta$, so $\delta\ge1/(27\beta)$. Exact. The Gaussian trial has residual of order $1/\beta$ on this row, so "sharp in order" is correct.

### 3. Spectral width (6a). HOLDS

- Power rows: $k$ cuts on $U^k$ give each split $j,k-j$ once after division by $k$; each rotation is $U^k$ again. So $m_k+\sum_{j=1}^{k-1}m_jm_{k-j}=-i\beta y_k$ and $H^2=1-2i\beta H_\nu$. Checked.
- $\nu$ is real because $\tau(1_EY_e1_E)$ is real; its total is $\tau(Y_e)=0$. $\operatorname{Re}H_\nu=\tau(K_zY_e)$ uses total zero. Weighted Cauchy–Schwarz gives $RJ^2\le\beta^2\tau(K_zY_e^2)$. The circle mean of $K_z$ is $1$ and of $\operatorname{Re}H^3=R^3-3RJ^2$ is $1$. So the mean of $R^3$ is at most $1+3\beta^2\|Y_e\|_2^2\le1+18\beta$. Bounded $L^3$ Poisson means give an $L^3$ density with the same bound. Hölder gives the arc bound. Checked.

### 4. SU(N)/U(N) pressure comparison. HOLDS

- The regular $N$-gon has inradius $\cos(\pi/N)$, so $ca$ is a convex combination of $N$-th roots of unity. Roots of unity are central in SU(N), so $V_e\mapsto z_eV_e$ keeps SU Haar measure. Four distinct links per face and independence give $E_zS(zV)=c^4S(aV)$. Jensen gives both inequalities, for either sign of $b$. The circle average of $aV$ is U Haar. The pressures are 1-Lipschitz. Checked.
- $4(1-c)-(1-c^4)=(1-c)(3-c-c^2-c^3)\ge0$ on $[0,1]$, and $1-\cos(\pi/N)\le\pi^2/(2N^2)$. So the bound $2\pi^2|\beta|/N^2$ holds.

### 5. Weak-side pressure bound (7). HOLDS

- Temporal gauge: the fixed temporal links form a forest; $m=(3+1/L)V$ links remain. Cap bound: $\theta=ax$ gives $a^N$, and $\sin(at)\ge a\sin t$ on $[0,\pi]$ (concavity) gives $a^{N(N-1)}$. With $a=1/(\pi\sqrt\beta)\le1$, each plaquette has $\|U_p-1\|\le4\beta^{-1/2}$, so $D(U_p)\le8/\beta$. Checked.
- Upper bound: the $m'=3(1-1/L)V$ kept temporal faces form $3V/L$ open chains of $L-1$ differences; integration from the end gives $z_N^{m'}$. With $1-\cos\theta\ge2\theta^2/\pi^2$, $|e^{ix}-e^{iy}|\le|x-y|$, scale $\beta^{-N^2/2}$ and $u\le e^u$, one gets the Gaussian $\exp[-(N+1)\sum y_i^2/\pi^2]$. Its integral over $N!(2\pi)^N$ is $\pi^{N/2}/(2^N(N+1)^{N/2}N!)\le(\sqrt\pi/2)^N/N!<1$. So $z_N\le(2\pi^2/\beta)^{N^2/2}$. Checked.
- Constants: $A=8+\tfrac12\log\pi\approx8.5724$, $B=\tfrac14\log(2\pi^2)\approx0.7457$. The limits $m/P,m'/P\to1/2$ give (7).

### 6. Slope bounds (8). HOLDS

- Secant: $[p(\beta)-p(\beta/2)]/(\beta/2)\ge1-D_0/\beta$ is an identity in the bounds of (7) (guide error $2\times10^{-15}$), with $D_0=2(A+B)+\tfrac12\log2\approx18.98$. Needs $\beta/2\ge1$, so $\beta\ge2$. Checked.
- Upper: at differentiability points the finite slopes are plaquette means, and they converge to the limit slope. The limit law is supported on exact solutions (item 7 below gives this directly; the file cites row 1720's sourced selection, which also gives it). Every exact solution has $\operatorname{Re}w(p)\le|w(p)|\le\sqrt{6\beta/(1+6\beta)}$ by (6). Right continuity of $p'_+$ finishes. So any jump is at most $D_0/\beta$. Checked.

### 7. Configuration-wise defect concentration, (9) and the tails. HOLDS

- (9): removing the central generator $iI/\sqrt N$ from the U Laplacian gives $-(t^2/N)f$ from the second derivative and $-iNtC_ef$ from the drift. Divided by $-Nn$ this is (9). Checked. The U form agrees with row 1720's $F_0^e$ (singleton case recomputed).
- $B_h$: parent plus splits cost $n^2/\sqrt N$, deformations $6\beta(h+4)/\sqrt N$, SU terms $h^2/\sqrt N$ and $6\beta(h+1)/\sqrt N$. The total $2h^2+6\beta(2h+5)\le2h^2+12\beta(h+4)$. Checked.
- The identity $E[H_fe^{sH_f}]=(s/Nn)E[e^{sH_f}\langle\nabla H_f,\nabla f\rangle]$ is correct, since $H_f$ is itself $-{\cal L}_ef/(Nn)$. The Herbst step gives $2\exp[-N^2x^2/(2B_h)]$. Centre shift: the gain is at least $N^2[C_e\sin d-6\beta(1-\cos d)]$ and its exponential has mean one. Checked. All bounds are conditional on the other links, so they hold for every exterior.

### 8. (PS') with M rows gives (LD) with cutoff N^2 of order log M. HOLDS as an implication

- $d\in[u,2u]$ exists since $2\pi/N\le u$. $d\le1$, $\sin d\ge d/2$, $1-\cos d\le d^2/2$, $6\beta u\le x/4$ give gain at least $dx/4\ge ux/4$. On the good event $|R|\le(\sqrt2+2)x\approx0.854\,\delta<\delta$. Six tails per row. $N^2a\ge2\log(6M)$ gives $6Me^{-aN^2}\le e^{-aN^2/2}$. Checked. The step to $k$ cubes is CITED (row 1717, Lemma D); I did not re-check it.

### 9. Weak limits and the two-interval and variance tests. HOLDS

- Compactness, positivity, unitarity, cyclicity and GNS pass to the limit. Each residual is a continuous function of finitely many coordinates, so the portmanteau bound with the tail gives zero residual almost surely. Conditioning on events of probability $e^{-o(N^2)}$ keeps the tails. Closed disjoint intervals keep their mass in the limit. A variance bounded below survives a subsequential limit. Checked.

### 10. The exact family (10). HOLDS

- Lattice symmetry of the periodic law makes all plaquette means equal to the finite slope; the finite slope is at least the finite secant, which converges. The filling inequality $1-\operatorname{Re}w(l)\le a_l\sum(1-\operatorname{Re}w(p_i))$ follows from $\|u-1\|_2^2=2(1-\operatorname{Re}\tau u)$, the triangle inequality and Cauchy–Schwarz. Markov on the weighted sum gives a solution in the full-measure set with sum at most $2D_0/\beta$. Checked.
- Note, not a correction: for the first enumerated plaquette the bound $8D_0/\beta$ is below 2 only for $\beta>4D_0\approx76$. On $[2,76]$ the statement is true but adds nothing to row 1720's existence. "Approaching the flat field" is a large-$\beta$ statement, and the file says so.
- Arc concentration of width $O_\eta(\beta^{-1/2})$: Markov with $1-\cos\theta\ge2\theta^2/\pi^2$. Checked.

### 11. Route (11): tilted measure gives two exact solutions. HOLDS as an implication (precision note)

- Separation: $v'=b-\sin\theta$ vanishes only at $\phi$ on the central arc; off it $v\le\pi b\approx0.308<1=v(0)$. The background $a_2=\phi x_1$ is periodic iff $64\mid L$ and puts the 12-faces at $\phi$ and all other faces at $0$. The convexity step: $F(\beta)=\log\int e^{-N\beta\sum{\rm Tr}\,d_p}$ is convex with $F(0)=0$, so $-F'(\beta)\le-F(\beta)/\beta\le N^2L^4[4\log(1/a)/\beta+6\eta]$. This gives the displayed bound. $12\eta/\kappa=3b/50$ is exact. $E\operatorname{Im}\operatorname{tr}U_p\ge3b/4-(1+3b/4)(3b/50)\approx0.686\,b>b/2$. Checked.
- Transfer: the identity parts of $f'$ cancel between the two incident 12-faces. The tilted-drift change is at most $\beta bT_e$. The integration by parts against $R_F$ gives $E_vR_F^2\le B_h/N^2+(h+6\beta)\beta bE_vT_e$. The phase integration by parts gives $E_vC_e^2\le6\beta/N^2+6\beta^2bE_vT_e$. Complex conjugation maps exact solutions to exact solutions. Checked.
- Precision note (wording, not a gap): (11) should state that the sequence runs on tori with $64\mid L$ and that $f$ is fixed once. The threshold on $\beta$ comes from a continuity choice of $a$; it is finite but not explicit. It can be made explicit from $\|d''\|_\infty$.
- Rank-one test: the second derivative is at most $6N\beta C_v$; the shift $t=s/(6C_v)$ gains $N\beta s^2/(12C_v)$; the $1/4$-net has at most $9^{2N}$ points and gives factor 2. Checked. Two-block example: $D_e=0$, loss $\xi d(\psi)$, leakage $\xi|f'(\psi)-1|^2$. Checked as a test.
- Power-row test: $H^2+2i\beta H_\nu$ is analytic, real on the boundary, and equals 1 at 0. The float guide at $\beta=4$ reproduces the power rows to $3\times10^{-16}$ and the mean of $y\rho$ to $4\times10^{-17}$. Energy bound at $\beta=1$: $((1+\sqrt{2\pi})^2-1)/3\approx3.77<6$, decreasing in $\beta$. Checked.

## Is the coexistence route (11) well posed?

Yes. (11) is a definite statement about one specified U(N) ensemble with a bounded smooth weight. The implication from (11) to two exact solutions is proved (item 11). It is not circular. It does not presuppose a pressure jump or factorization. It is not refuted by anything in rows 1720, 1722 or this file. Row 1720, line 242, says a translation-invariant *physical Wilson* limit has a real plaquette mean. The tilted law is not Wilson, and the selected solutions need not be Gibbs states. So no conflict arises. Facts the lead should keep in view:

1. **Direction of the outcome.** If (11) holds at some $\beta$, then (PS') fails at that $\beta$ for every $\epsilon<b/2$. The reason is that $W_\beta(p)$ is real and the selected solution has $\operatorname{Im}w(p_0)>b/2$. So (11) is a route to a *negative* answer for PS8w at that coupling, and so for the LD route through (PS') there. PROVED from the definition in row 1722 §4.
2. **What (11) asks.** Since $f'=1$ on $|\theta|\le\pi/2$ and $\int f'\,dm=0$, (11) says that the expected 12-plaquette spectral mass in $\{f'\ne1\}\subset\{|\theta|>\pi/2\}$ vanishes, with weight $|f'-1|^2$. It is a hard-edge (zero-leakage) condition in the tilted law. ARGUED by the checker, not checked in full: the separation and transfer steps only use $|f|\le\pi$, smoothness, and $f(\theta)=\theta$ on the central arc. So the arc where $f'=1$ can be widened to $|\theta|\le\pi-\varepsilon$, and (11) then needs only an empty neighbourhood of $\theta=\pi$. This is a weaker target worth stating.
3. **Open input.** Nothing in the file decides (11). The rank-one test and the power-row test show that single-link force bounds and single-plaquette power rows cannot decide it. GUESSED (checker's recollection, not read here): large-N lattice studies report a spectral gap at $\theta=\pi$ for small Wilson loops at weak coupling. That would be relevant to point 2, but only in the untilted Wilson ensemble and only from numerics. A literature reading row should confirm or drop this before anyone relies on it.

## Labels in the ladder table

The table rows match the proofs. "PS8w, exact weak-side solution": PROVED holds (content only at large $\beta$, see item 10). "Continuation": PROVED holds. "Coexistence": PROVED as an implication holds, and ARGUED as a route is the right label. "Planar pressure": PROVED holds; a nonzero jump stays GUESSED. "LD5/LD4 and PS9": PROVED as an implication holds, with row 1717 Lemma D CITED.

No step was checked in Lean or by a computation inside the repository. The guides are scratch checks and do not count as verification under the lane rules.

RESULT: HOLDS on every PROVED item of row 1744 (Claude Opus 5.5, line by line, same-route check). Recomputed: commuting-trial residual on the 16-step commutator is exactly 1-exp(-1/(2 beta c)); constants (5), (6), 1/(27 beta), A=8+log(pi)/2, B=log(2 pi^2)/4, D0~18.98, 3b/50, 0.686b>b/2, the LD cutoff and the SU/U bound 2 pi^2 beta/N^2 all check. Route (11) is well posed and proved as an implication. If it holds, (PS') fails at that beta for eps<b/2, so it is a negative route for PS8w. It is a zero-leakage (hard-edge) condition and remains open. Notes: state 64|L and a fixed f in (11); (10) adds content only for beta above about 76. No Lean or repo compute.
