# Round 168i. Angular moments, the two ends of a cylinder and signed pressure

22 December 2026 UTC. OpenAI Codex with the owner's assigned lead ID. [Contract](../../../../.claude/science/physics-loops/ym4d-gap-20261215/GOAL.md), [obligations and independent check requests](../../../../.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md), [prior search and selection](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round168i.md) 54e00ff13. [Incoming handoff](sources167i.md) 34e3fe4f5, lease f4bbc081c, main 8b11ae2bb95e641494fe75ed83d108ee712fa3a9. One integration writer. No framework input, formal audit, independent verdict or priority claim.

**The continuum mass gap remains open.** These are working proof arguments. A stronger upper on the full lattice heat rules out the previous slow power with a positive coefficient. It still allows a massless density proportional to $n^{-3}$. The signed difference proposed last round is of order $m^{-2}$ after the spectator limit in the short, weak window on the stated axial input. That window cannot settle the physical tail. All 13 obligations remain open, including total nontrivial continuum matching and vacuum uniqueness. [Jaffe and Witten §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) also require the indicated axiomatic construction and every compact simple group.

## 1. Full Wilson heat

Use the isotropic Wilson SU(2) transfer with probability Haar, gauge projection and actual Perron divisor. For every fixed $\beta>0$ and integer $n\ge4$, with space taken first,
$$
 0\le a_\beta(n)=\lim_{s\to\infty}\frac1{s^3}\log
           \operatorname{Tr}[(T_s/\|T_s\|)^n]
       \le C\log(1+\beta)n^{-p},\qquad 0.183321<p<0.183322 .
$$
Here $a=1-p$ solves $(7a-2)(5\,2^a-4-2\,2^{a/2})=8$ in the indicated interval. The same upper with $\min(n,s)$ holds before the limit at even $s,n\ge4$. In particular the scaled density at the previous exponent below $0.14852033$ tends to zero at each fixed coupling.

* [AT168i (1)–(5)](angular168i.md) e51dc9954. Cutting across the other diagonal turns the fourth moment of the positive angular kernel into one square with four unit side tests times the square of a trace. Tiling gives $Q_{i+1}\le R_i\le4Q_i/3+Cb$ at successive turns, where $Q,R$ are the bulk-subtracted first and second log moments per spectator site and $b=\log(1+\beta)$.
* [TM168i (1)–(4)](triangle168i.md) 8447c0960 **as corrected at 3bf018493**. The two consecutive moments see different lists of one triangle. Hölder gives $5Q_{i+2}\le4Q_i+2P_i+2Q_{i+1}+Cb$ with $P_i$ the excess log squared norm of the open square. A same-family challenge found an erroneous $4F$ in the bound on the hypotenuse second moment. It takes $2F$ for bulk log $F$ per square. The three factors then contribute $4F+2F+4F=10F$ before cancellation. Use only the corrected proof.
* [IH168i (1)–(8)](heat168i.md) bfb92f43c. A simultaneous induction in both orientations rounds the last circumference and controls the initial and rounding errors by a strict lower power correction. This first gives $0.1812977<p<0.1812978$.
* [ES168i (1)–(5)](split168i.md) 50d424761. Split the singular values of each end vector at its own fixed pins. The large part has bounded rank and the small part has bounded operator norm. Positivity controls their cross term. Balancing gives $7m A_h(2m)\le 2Q_h(m)+P_h(m,m)+Cb$ for the excess log transfer norm per spectator site in either frame. This yields the stronger exponent above and zero for the scaled angular limit in AT (4).

On the additional [HS167i](uniform167i.md) and [HP162i](powers162i.md) short-period inputs, IH (8) with ES gives $a_\beta(n)\le C_\eta[n^{-3}+(1+\beta)^{-3(1-p)/2+\eta}n^{-p}]$ for every $\eta>0$. The true integrated mean in [FR62 (7)](force62.md) on the noise interval $[0,\alpha n]$ is bounded after space first by $2a_\beta(n)/(3\alpha n)$ for even $n$. A power upper leaves the required physical exponential unresolved. At periods proportional to $\log s$ the finite bound can still allow log heat of order $s^3/(\log s)^p$.

## 2. Signed difference and failure of the unsigned approach

[SV168i (1)–(8)](signed168i.md) c4bc3daed. Write $d=2m$, $B=lN$ for spectator area, and $D_h(x;y)=2\log Z_h(x,y)-\log Z_h(2x,y)$. The exact changes of period give an axial lower $D_A(2d;2d)$ on the single tilted cost $D_D(d;2d)$. The two tilted costs satisfy $16B V_m=2D_D(d;d)+D_D(d;2d)$. The common odd-sector term $y_d$ cancels. These comparisons hold for all couplings.

On [SQ160i (1)](pressure160i.md) for axial tori only, at fixed $\epsilon>0$, $m\to\infty$, $\beta\ge m^{2+\epsilon}$ and $N\ge l\ge m$,
$$
          V_m\asymp_\epsilon B^{-1}D_D(2m;4m)
                    \asymp_\epsilon (\log\beta)/B + m^{-2}.
$$
This excludes uniform little-oh of $m^{-2}$ in that window even after sending both spectators to infinity first. At fixed active periods positive transfer along each unchanged spectator axis on the skew torus gives the spectator pressure limits. The asymptotic uses a twisted determinant average, restores the primed zero frequency explicitly and extends the large spectator lengths by positivity. See [Chinta, Jorgenson and Karlsson](https://arxiv.org/abs/0806.2014) for discrete torus background. No tilted determinant asymptotic was assumed. The input does not cover fixed coupling with unbounded $m$ or logarithmic bare running.

[LF168i (1)–(5)](faces168i.md) c4b37295d. All three one-list marginals of either triangle at arbitrary pins have largest normalized weight at most $\exp(-2c_\beta B)$ with $c_\beta=c\beta^4 e^{-C\beta}$. The local display loss over the entire FP mixture class is of order $\beta^4$ near zero and exponentially small in $\beta$ at large $\beta$. The upper uses anticorrelated truncated Gaussian fields. Realizability of that example under Wilson conditioning is unknown. Even after averaging all four pin arrays as in LF the unsigned numerator of ES has floor $2c_\beta$. Bounding it alone cannot prove the late exponential.

**Next test.** In LF (4) retain the joint density of the two opposite-list pairs under the squared square kernel. The mean purity there gives exactly the loss $J_m$ in $\Delta_m=2\bar P_m-J_m$. In the tilted frame $4V_m=\Delta_m-\Delta_{2m}/4$. Compare the two wirings with the same pins integrated before estimating either term. Test the scale difference of the loss against that of $2\bar P_m$ and the half-shift weights $x_d,x_{2d}$ of SV (3). The three separate one-list estimates do not control this opposite-list purity. A putative proof forcing uniform $o(m^{-2})$ in the SV window fails on its axial input. The needed test is at arbitrarily late periods for each fixed coupling and then on the same nontrivial matching with $\liminf m_\beta\min(\gamma_\beta,24\alpha)>0$ in FR62. The alternative [rare-return route](sources165i.md) retains the unrestricted conditional dependence.

## 3. Checks, failures and operations

Four separate diagnostics passed on Python 3.12.8 with assertions and warnings as errors. NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0 were available in the replay environment. Nice 10, one BLAS thread, new jobs below 100 MB reported or sampled resident memory. The finite tests do not establish Wilson estimates.

* [Arithmetic](checks168i/exponent.py) and [turns](checks168i/turns.py) a64e09092. Rational enclosures checked the endpoint signs and the transient. On ternary oriented edges with binary pins, four and eight cases detected reversal in the two turns. A negative-bulk scalar case rejects the uncorrected factor in TM.
* [Signed and end controls](checks168i/signed.py) 264c6c02f. The two tilted costs on binary examples were $(0.67776249,0.70379445)$ and $(0.69077812,0.69746539)$. The Fourier ratios to the predicted leading term by a Bessel integral were 1.016024992 at 16 and 1.000978057 at 64. The end inequalities and rational signs for ES passed.
* [Triangle cuts and four-square identity](checks168i/faces.py) c4b37295d. The initial adverse test failed because one axial plaquette gave the same answer for adjacent and opposite groupings. This blind case is retained. All 16 diamond choices distinguished them. With an explicit corner interaction the adjacent calculation gave 1.052332083 times the direct periodic sum. The opposite grouping matched. The small-field slope and sampled Gaussian tail checks passed.

Historical replay **failed comparison**. All 278 listed commands ran once. The driver found 861 inventory differences, all present at 34e3fe4f5. Fourteen reports differed, six only in Python version (saved 3.12.16) and eight also in numerical output. NumPy slogdet emitted divide-by-zero, overflow and invalid-value warnings in reverse26-bridge.py and gaussian8.py. Cause unresolved. No child assertion failure was reported. Child peak reported below 165 MB. The driver, its fixtures and inventory were left unchanged. The four new programs live outside its glob and were run separately.

The supplied checkout could not write FETCH_HEAD. A partial-object fetch there also failed. A writable temporary sparse clone pulled and pushed the assigned branch. All recent commits used the assigned lead ID. Doctor found matching rules and stale model rows. No settings changed. The first geometry timing wrapper failed on a denied system query. Later runs used a resident monitor and child usage reports. Numeric lock released. Same-family readers challenged AT, TM, IH, ES and SV. LF has had no separate reading. Check requests at b63909a12 and in this handoff remain open.
