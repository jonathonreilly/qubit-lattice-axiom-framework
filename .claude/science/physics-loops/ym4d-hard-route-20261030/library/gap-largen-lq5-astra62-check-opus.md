# Check of row 1726 (gap-largen-lq5-astra62.md), FINISH row 1747

lead: anthropic/claude-opus-5-5 laptop subagent

Started Sat Nov 28 20:01:00 UTC 2026. Checked by Claude Opus 5.5; author of the checked file gpt-6.2-astra max.

## Plan

1. Read row 1714 (the base build) and its check, row 1725, in full.
2. Read row 1726 (the checked file) in full.
3. Check each item line by line: the two integrations on different squares;
   the insertion-link derivative and its commutator cost; the summation; the
   4D constants (recompute every rational exactly); the trace correction
   cancellation; the return integration; the finite-rank contraction; the
   large-rank cyclic source space; both obstructions and thresholds; the
   ARGUED exhaustion claim at b = 1/10.
4. Exact arithmetic with python3 -I and fractions or sympy as a guide only.
5. Give per-item verdicts and labels. End with a RESULT line.

## Progress

(appended as the check proceeds)
- Read in full: row 1726 (322 lines), row 1714 (267 lines), row 1725 (160 lines). Read row 1722 Theorem U1 and Lemma Z statements (gap-largen-ps7-fable.md, lines 41-60 and 133-150).
- No numpy or sympy on this machine. Exact guides use python3 -I with fractions only. Script: scratchpad `chk1747.py` (path given at the end).
- Hand derivations done before the script: two-shell incidence counts; the commutator identity on the insertion link; the non-backtracking recurrence and resolvent; the walk return sum R; the Schur-test bound and the k^2 formula; the 9k^2/16 identity; the multiplier cancellation; the matrix return multiplier and its derivative; (2), (3), (4); the pressure bounds (6); the GWW loop equation; both obstructions.
- Ran `chk1747.py` (exact fractions; brute-force walk counts are exact integers): every check passed. Log `chk1747.log`.
- Ran `guide1747.py` (floats, guide only): the 9k^2/16 identity, the allowed-column identity and the true stop weights. All agree with the file. Log `guide1747.log`.
- Theorem U1 of row 1722 was checked by gpt-6.2-astra in `gap-largen-ps7-fable-check-astra62.md` line 65 (HOLDS). I did not re-derive it.

## Conventions

I keep the file's notation. Action $Nb\sum_p s_p\operatorname{ReTr}U_p$, $D=6$, $c=N-1/N$, $r=N/c$, $a=br$, metric $|X|^2=-\operatorname{Tr}X^2$. Right-invariant frame $X_i:Q\mapsto T_iQ$.

## Item 1. Two integrations on different squares

**HOLDS. PROVED.**

- Integration at the spare side $h$ is row 1714, (3). The score is $Z=-Nb\,\mathrm{skew}(Q_hH_h)+iNbY_hI$. The skew part of one square $q$ gives $-(Nb/2)s_q(Q_hV_qQ_h-V_q^*)$ in place of $Q_h$. Both words have coefficient $1/2$. The factor after division by $c$ is $as_q$.
- $g\notin p$: $g$ is parallel to $h$ and differs from the opposite side of $h$ in $p$ (that would give $q=p$). The perpendicular sides of $p$ are not parallel to $h$. So $g\ne e,f$, and $g$ occurs once in each word.
- Counts. $M_1=4D$ (per square: $3\cdot\frac13+3\cdot2\cdot\frac12=4$). $C_1=\frac13+\frac12+\frac12$. $M_2=4D(D-1)$. For fixed $(e,g)$ there are at most two $h$. Parallel case: $g-e=v+w$, $w\ne-v$, at most two orders. Perpendicular case: $h$ starts at an endpoint of $e$ and has the longitudinal interval of $g$, so one $h$ per endpoint. Hence $C_2=2C_1=8/3$.
- Distance exactly two. I redid both cases. In the perpendicular case an endpoint of $g$ meets an endpoint of $e$ only if $w$ points into $p$, that is $q=p$.
- Assembly. I redid the algebra term by term. With $w=\sqrt r+aD/(N\delta)$: slot terms give $2\sqrt N b\sqrt r(k_1B_1+ak_2B_2)$. The Lemma 1 derivative terms give $2\sqrt N b\,(aD/(N\delta))(k_1B_1+ak_2B_2)$. The constant is $v=4Dba[1+m+(D-1)a(D+m)]$. All match the file.
- Large-rank test: $v\to24b^2+720b^3$, $u^2\to32b^2+320b^4$. So $56b^2+720b^3+320b^4<1/2$. At $b=1/15$ the left side is $0.46854$ (exact fraction). The coefficients $28D/3$, $4D^2(D-1)$, $32D(D-1)/3$ in the dimension remark are also right.

## Item 2. The derivative on the insertion link and its commutator cost

**HOLDS. PROVED.** I re-derived the identity in full.

- $D_i=X_i-J_{T_i}/2$ is the Levi-Civita derivative in the right frame, since $\nabla_{X_S}X_T=\frac12[X_S,X_T]=-\frac12X_{[S,T]}$.
- $[D_i,D_j]=-X_{T_{ij}}+\frac14J_{T_{ij}}$ and $D_{T_{ij}}=X_{T_{ij}}-\frac12J_{T_{ij}}$. The sum is $-\frac14J_{T_{ij}}$.
- Casimirs: $\sum_iJ_{T_i}^2=-2N$ (the Ricci sum of row 1714). $\sum_{ij}f_{ijk}f_{ijl}=\sum_i\langle[T_i,T_k],[T_i,T_l]\rangle=2N\delta_{kl}$. So $\sum_{ij}|J_{T_{ij}}V|^2=4N^2|V|^2$.
- Integration by parts with $D_i^*=-D_i-X_iS$. The commutator terms give $-2N\sum_jE\langle v_j,J_{T_j}V\rangle$, with $\sum_i[T_i,T_{ij}]=-2NT_j$ and $\sum_j[T_j,T_{ij}]=2NT_i$. The $D_{T_{ij}}$ term gives $+2N\sum_kE\langle v_k,J_{T_k}V\rangle$, since $\sum_{ij}f_{ijk}J_{T_{ij}}=2NJ_{T_k}$. They cancel. The score terms combine to $-2\sum_jE\langle v_j,J_{[Z,T_j]}V\rangle$. This gives the displayed identity with the signs shown.
- First sum: the operator is $\sum_k\mathrm{ad}_k\otimes J_k$ on (frame index) $\otimes$ (matrix). Cauchy-Schwarz and the Casimir on each factor give $2N\sum_j|v_j|^2$.
- Second sum: $\|J_VJ_Z\|_{HS}^2\le\|J_V\|_{HS}^2\|J_Z\|_{op}^2=2N|V|^2\|J_Z\|_{op}^2$. The scalar part of $Z$ drops out. $\|Nb\,\mathrm{skew}(Q_eH)\|_{op}\le NbD$, so $\|J_Z\|_{op}\le2Nt$.
- $1\le4x^2+4\sqrt2tx$ gives $x\ge(\sqrt{1+2t^2}-\sqrt2t)/2$, so $x^2\ge\gamma(t)$. It holds at every $b\ge0$ and every $N\ge2$.
- Relative form: with $X=\sqrt NA$, $Y=B_{>0}$, the bound $(vX^2+2uXY)/(CX^2+Y^2)$ has maximum the root of $C\lambda^2-v\lambda-u^2=0$. The Witten bound $N(C-v-u^2)$ follows by $2\sqrt NuAB_{>0}\le B_{>0}^2+Nu^2A^2$.

## Item 3. Summing the integrations

**HOLDS. PROVED.**

- Only the sites $x_{-1},\dots,x_j$ and the new site carry letters parallel to $h$. A new site occurs once. So each integration is legal. Integrated links are never $e$ or $f$: a parallel insertion link is $x_{-1}$.
- The non-backtracking recurrence and $G=(1-a^2)(I-aT+(D-1)a^2)^{-1}$: I checked $(I-aT+5a^2)\sum a^nP_n=(1-a^2)I$ coefficient by coefficient.
- Live weight $\sum_j(D-1)^ja^j=T_0$. Parent stops: $T_0$. Return to $x_{-1}$: $a^{n-2}\nu_n/D$. Return to a later site: $(D-1)^ka^{k+n-1}(D-1)\nu_n/D$. The sum is $T_0(g-1)/(Da^2)$, using $1+(D-1)aT_0=T_0$. So $R=T_0(1+(g-1)/(Da^2))$.
- Schur test: $|\sum_fP_{ez,f}u_f|^2\le W_{ez}\sum_fP_{ez,f}u_f^2$. Symmetry makes $\sum_{ez}W_{ez}P_{ez,f}$ constant in $f$, equal to $k^2$. Correct.
- Columns. Parallel $z$: only $h$ opposite to $e$, so $x_{-1}=e$. This gives $(4/3)(G-I)\delta_e/a$. Perpendicular $z$: $x_{-1}=y$ for the walk from $x$. From $G\delta_x=A_x+aA_y$ and $G\delta_y=A_y+aA_x$ the allowed columns sum to $G(\delta_x+\delta_y)/(1+a)$. With the $D$ disjoint choices this gives the $k^2$ formula.
- $u=b(\sqrt r+a\ell/(2N))k$: matches item 1 with $\ell=2D/\delta$.
- Float guide: the allowed-column identity agrees to $2\cdot10^{-8}$ (depth-14 truncation). The true stop weights at $a=0.08501$ (parent $1.7314$, other $0.0495$, depth 8) lie below $T_0=1.7393$ and $R-T_0=0.0565$.

## Item 4. Four-dimensional constants

**HOLDS. PROVED (exact fractions; walk counts by exact enumeration).**

- Return moments $1,6,90,1860,44730$ from $\sum(2m)!/(i!j!l!)^2$. Recurrence: $\nu_4,\nu_6,\nu_8=24,360,6120$ on $\mathbb Z^3$. Brute-force enumeration agrees.
- Tori $L=5,\dots,9$, by enumeration: $\nu_5=6$ ($L=5$), $\nu_6=366$ ($L=6$), $\nu_7=360$ ($L=5$), $\nu_8=6624$ ($L=6$). The maxima are exactly the file's $24,6,366,360,6624$. The winding count $12(n-1)(n-2)$ at $n=L+2$ is right ($360$ and $504$). For $L\ge10$ there is no winding through length 8.
- $P_4^2=P_8+4P_6+20P_4+100P_2+750I$: exact polynomial identity in $T$. $[P_4^2]\le9318<10000$. Tail $\nu_n\le60000\cdot5^{n-9}$: correct.
- At $s=8501/100000$: $H=0.0014720<3/2000$; $H_1'=0.0064367<13/2000$; $T_0=1.73928<7/4$; $R\le1.79945<9/5$; $E-s^{-2}<0$; $E+(E-s^{-2})24s^4+13F/2000=19.658<315/16$, so $k^2<35$.
- I derived $9k^2/16=E+(E-s^{-2})h+Fh_1$ by hand from the two resolvent identities. Constant, $h$ and $h_1$ coefficients all match. Float guide on the $L=9$ torus: the definition and the identity agree to 8 digits ($k^2=34.756$ at $s$, $35.370$ at $s_2$).

## Item 5. Exact cancellation of the SU(N) trace correction

**HOLDS. PROVED.**

- With test $\Phi$ and a word $w$ linear in $Q_z$: $cE[\Phi w]=E[\sum_i(X_i\Phi)X_iw]+E[\Phi\cdot(\text{score})]$. The central part is $iNbY_zw$ (orientation $+$) or $-iNbY_zw$ (orientation $-$). With $\Phi=\Phi_0M_z$ the left side becomes $cE[\Phi_0M_z(1-i\sigma aY_z)w]=cE[\Phi_0w]$. Correct. $|M_z|\le1$ since $Y_z$ is real.
- $\nabla_z\operatorname{Im}\operatorname{tr}U_q=\pm N^{-1}\Pi(iU_q)$ with $\Pi$ the projection to $\mathfrak{su}(N)$. So its norm is at most $2/N$. $Y_h$ depends on $Q_z$ only for transverse neighbours $h$ of $z$, at most $D$. Total $\|\sum_i(X_iP)T_i\|_{op}\le4aD/N$.
- Assembly: $Nb\cdot4D\cdot T_0\cdot4aD/(Nc)=N\cdot4Dba\cdot4DT_0/(N^2-1)$. This is (1). Lemma 1 and $\delta>0$ are no longer used.

## Item 6. The return integration ((2), (3), (4))

**HOLDS. PROVED.**

- $M^{-1}=I+as_p\,\mathrm{skew}U-iaYI$ is $I$ plus a skew-Hermitian matrix, so $\|M\|\le1$. The integration by parts gives $cE\operatorname{Tr}(AQB)=E\operatorname{Tr}(A\sum_i(X_iM)T_iQB)-cE\operatorname{Tr}(AM\,a\,\mathrm{skew}(QH_{\rm other})QB)+$ slot terms. I checked this from $\sum_iX_i(T_iQ)=-cQ$.
- $X_iM$ and the two-term formula after $\sum_iT_iAT_i=-\operatorname{Tr}(A)I+A/N$: correct, including $r=N/c$ and the $1/(2Nc)$ term.
- $\|M-M_0\|\le a$ by the resolvent identity. So the return costs at most $ar(1+a+|\operatorname{tr}U|)/2+a/(Nc)$.
- Old matrix multipliers depend on a later fresh link only through $Y_h$. Their old parent plaquettes contain no later site. So the $4aD/(Nc)$ bound per node stays.
- (2): $0\le|W|-W\psi\le\epsilon$, $|d\psi|\le|dW|/\epsilon$, $|dW|\le1/\sqrt N$, $|d(u_e^2)|\le2u_e|\nabla\alpha_e|$. The constant $m_W$ is right. The spectator derivative is only nonzero at links of $p$; the file's per-node count is an overcount.
- (3): the parent stop is removed, so $R$ becomes $R_{\rm other}$, plus $T_0[\frac r2(1+a+m_W)+(1+4D)/(N^2-1)]$. The derivative remainder: outer weight $4DT_0$ per fixed index (both halves), inner weight $T_0$. The extra term $4DbarT_0^2\sqrt NAB/c\le e_N\langle\alpha,H_0\alpha\rangle$ by $B^2+NA^2/2\ge\sqrt{2N}AB$. Correct.
- (4): the sum of the two relative bounds. Correct.

## Item 7. Finite-rank contraction, the table and (5)

**HOLDS. PROVED (exact fractions).**

| Row | Exact checks (all pass) |
|---|---|
| $N\ge64$, $b\le1/12$ | $a\le0.083354<s$. $v_*=0.301783<302/1000$, $u_*^2=0.243115<2432/10000$. $C-v-u^2\ge0.0202>1/50$. $Cq^2-vq-u^2=0.00385>0$ at $q=49/50$. |
| $N\ge256$, $b\le17/200$ | $a\le0.0850013<s$ (narrow margin). $v_*=0.3122359<0.31224$, $u_*^2=0.2528789<0.25288$. $C-v-u^2\ge0.00028>1/4000$. $Cq^2-vq-u^2=7.5\cdot10^{-5}>0$ at $q=3999/4000$. |
| $N\ge1024$, $b\le23/250$ | $a\le0.0920001\le s_2$. $T_0=1.85202<1853/1000$. $R_{\rm other}\le0.076143<77/1000$. $R<193/100$. $k^2\le35.6413<713/20$. $m_W=0.180369<181/1000$. $v=0.255266<2553/10000$. $u^2=0.301742<3018/10000$. $e_N\le0.000487<1/2000$. $\gamma(0.552)>595/10000$, so $C>5595/10000$. $C(399/400)^2-v(399/400)-u^2=0.000244>0$. $q<499/500$; $(1-q)/2=1/1000$. |

- $C>2827/5000$: $\gamma(51/100)>327/5000$ by $(1-4x^2)^2>32t^2x^2$. Correct. The largest $t$ in rows 1 and 2 is $51/100$.
- $v_*$ uses $4DT_0\le42$. Correct. All losses increase with $b$ and decrease with $N$, so the corner values control each row.
- (5): $N^2\cdot\frac2{N(1-q)}\cdot\frac{l_Fl_G}N=\frac{2l_Fl_G}{1-q}$. Prefactors $100$, $8000$, $1000$. Correct.
- Volume limit by interpolation of the crossing squares: correct. All active squares have four active links. The file correctly says that fixed exterior fields are not covered.

## Item 8. Limit of the sufficient test at $b=1/10$

**HOLDS. PROVED.** $T_0=2$, $k(0)^2=\frac{16}9(6+12)=32$, $v\ge\frac{6}{25}$ (the $T_0r/2$ term alone), $u^2\ge\frac8{25}$. $\gamma(3/5)<3/50$, so $C<14/25\le v+u^2$. Then the root of $C\lambda^2-v\lambda-u^2$ is at least one. Comment: the same lower bounds hold at every rank ($a\ge b$, $r\ge1$), and all terms increase with $b$. So (4) fails for every $b\ge1/10$ and every $N$. "Even at infinite rank" is true but weaker than what holds.

## Item 9. The large-rank cyclic space and the local source

**HOLDS. PROVED.**

- $\|z_{F,N}\|\le N\sqrt{2/N}\,l_F/\sqrt N=\sqrt2l_F$. Diagonal Gram selection, the induced self-adjoint $K$ with norm at most $q$, and the uniform tail $2l_Fl_Gq^{m+1}/(1-q)$: correct. Only subsequential limits are claimed. Correct.
- Local source: $E|W|\le m_W<1/5$; $N\|dW\|^2=4(1-E|W|^2)>16/5$; $\langle dW,H_0dW\rangle\le18$; $\|z_W\|^2>(16/5)^2/18=128/225$; $(I-K)^{-1}\ge I/(1+q)$; $N^2\operatorname{Var}W>64/225$. All exact.

## Item 10. The open Wilson line (charged obstruction)

**HOLDS. PROVED.** Scope remark below.

- $-LQ_e=cQ_e-ZQ_e$. $w=(I-K)z=H_0^{-1/2}d(-LF)$. $K\le I$ from $H_1=dd_\mu^*+d_\mu^*d$. The Chebyshev covariance step: correct.
- Components: $\sum_idf_i\otimes df_i$ is the metric on link $e$; $\sum|df_i|^2=N^2-1$; Bochner gives $\sum|\nabla df_i|^2=(c-N/2)(N^2-1)$; $\|z\|^2=c(N^2-1)$; $\langle z,Kz\rangle=E\Delta_eS=-cN^2bDp_b$. So the quotient is $-\frac{N^2}{N^2-1}bDp_b$. Correct.
- Pressure bounds (6). Lower: temporal gauge on a free box (a forest); $B\ge|1\rangle\langle1|$ by the positive-definite kernel and $B1=1$; $T\ge|v\rangle\langle v|$; Jensen gives $\ge(\int A)^h$; induction gives $Z\ge z^{|P|}$. Upper: Hölder with exponent $d$ and $\sum_\mu|P_\mu|=2|P|$. Both correct. The seam error $O(t/L)$: correct.
- Secant: with $\lambda=1-\sqrt{1-2/d}$ I verified by hand that $(1/4-d\lambda^2/8)/(1-\lambda)=1/(2(1+\sqrt{1-2/d}))$ and $d\lambda b/2=b/(1+\sqrt{1-2/d})\le1$. Float guide agrees for $d=3,4,5,8$.
- Threshold: $3b^2/(1+1/\sqrt2)=1$ gives $b_{\rm ch}=\sqrt{(1+1/\sqrt2)/3}=0.754344\ldots$. At $b=1$: $3/(1+1/\sqrt2)=6-3\sqrt2>7/4$ ($289/16>18$). Correct.
- Scope remark (already stated in the file): the quotient is negative. The test meets the lower spectral edge of $K$. It rules out $\|K\|<1$ uniformly, not a damped iteration.

## Item 11. Closed loops with a fixed exterior (threshold $b=1/4$)

**HOLDS AFTER CORRECTION. PROVED; Theorem U1 CITED (checked by gpt-6.2-astra).**

- Clock and shift words span the complex matrices. Phases put them in SU(N). Correct.
- Centre-rotation tail: the bracket is at least $\sqrt{1+y^2}-1\ge2y^2/5$ at $\theta=\arctan y$. The rounding loss is at most $\frac12\sqrt2(\pi/N)^2<8/N^2$, since the second derivative is at most $\sqrt{1+y^2}$. So $P(|Y|\ge y)\le2e^{8t-2N^2ty^2/5}$. Correct.
- Loop equation: I re-derived $\Delta W_j$ from $\sum_iT_iQ^mT_i=-\operatorname{Tr}(Q^m)+Q^m/N$ and the score term $\operatorname{tr}(ZQ^j)$. The displayed $A_{N,j}$ is exact. $E|A_{N,j}|^2=O(N^{-2})$. Correct.
- Quotient $-rtE\operatorname{Re}W_1\to-(t-\frac12)$ for $t\ge1$. At $t=3/2$, $b=1/4$. A weighted average below $-1$ gives one component below $-1$. Correct.
- **Correction (scope).** This quotient is negative too. So this obstruction is also at the lower spectral edge of $K$. It rules out a rank-uniform absolute contraction in the fixed-exterior class. It does not rule out a damped iteration. The file says this for the charged test (lines 262 and 320) but not here. The Result paragraph (line 13) and the ladder update (line 318) should say it for both obstructions.

## Item 12. The ARGUED claim that the method exhausts by $b=1/10$

**HOLDS. ARGUED (label correct).** The PROVED part is item 8. The three named terms are exactly the three lower bounds that item 8 uses: the parent term $T_0r/2$, the slot cost $k(0)^2b^2$ and the allowance $C$. So to pass $1/10$ the test must improve at least one of them. Note: the exact threshold of (4) lies between $23/250$ and $1/10$. So the margin left in this method is less than 9 per cent in $b$.

## Item 13. Group, dimension and SU(2)

**HOLDS. PROVED.** U(1): the parallel form $d\theta_e$ and the source $\sin\phi_p$ are correct. SU(2): $Y=0$, so (1) has no multiplier term. $a=br=23/250$; $\frac43(69/1000)^2(24\cdot\frac{193}{100}+\frac{713}{20})=0.52035<53/100<5595/10000$. So $\beta=4b\le69/250$. Comment: this is now above the in-lane SU(2) Theorem A range $\beta<1/4$ of `gap-mixed-opus.md`. Row 1725 noted that the old row 1714 range ($\sqrt{3/88}\approx0.185$) was below it.

## Not checked

- The repo search and the outline line citations (no web access).
- Lean verification. No proof step here uses floats.
- Theorem U1: relied on its astra check, not re-derived.

## Summary

| Item | Verdict |
|---|---|
| 1 Two integrations, counts $M_j,C_j$, $56b^2+720b^3+320b^4$ | HOLDS |
| 2 Insertion-link commutator, $\gamma(t)$, $C=1/2+\gamma$ | HOLDS |
| 3 Walk sums, $R$, Schur test, $k^2$ formula | HOLDS |
| 4 4D constants ($R<9/5$, $k^2<35$, $T_0<7/4$; torus counts) | HOLDS |
| 5 Exact trace cancellation, (1) | HOLDS |
| 6 Return integration, (2), (3), (4) | HOLDS |
| 7 Table ($49/50$, $3999/4000$, $499/500$; $v<2553/10000$, $u^2<3018/10000$), (5), volume limit | HOLDS |
| 8 (4) fails at $b=1/10$ | HOLDS (in fact at every rank) |
| 9 Large-rank cyclic space; $N^2\operatorname{Var}W>64/225$ | HOLDS |
| 10 Charged obstruction, (6), $b_{\rm ch}$ | HOLDS |
| 11 Fixed-exterior closed loops, $b=1/4$ | HOLDS AFTER CORRECTION: negative-edge obstruction only; say so |
| 12 ARGUED exhaustion | HOLDS (ARGUED) |
| 13 U(1), dimension, SU(2) $\beta\le69/250$ | HOLDS |

What was checked: every display and every rational in the file, by hand, by Claude Opus 5.5. Exact guides: `/private/tmp/claude-501/-Users-jonreilly-Projects-Physics--claude-worktrees-peaceful-heisenberg-e2d2a0/b3f5c21a-8638-4944-b69d-c639619895d6/scratchpad/chk1747.py` (log `chk1747.log`). Float guide: `guide1747.py` (log `guide1747.log`) in the same folder. This is one cross-provider reader. It is not an independent derivation.

RESULT: Row 1726 HOLDS, no FAILS, checked line by line by Claude Opus 5.5. Two integrations, insertion-link commutator (gamma), walk sums R and k^2, exact trace cancellation, return integration (2)-(4), and all constants hold. Every rational was recomputed exactly: 23/250, 499/500, 49/50, 3999/4000, v < 2553/10000, u^2 < 3018/10000, e_N < 1/2000, C > 5595/10000. Torus walk counts were confirmed by enumeration. Both obstructions hold: b_ch = sqrt((1+1/sqrt2)/3), and the fixed exterior at b = 1/4. One correction: both are negative-edge obstructions, so they exclude absolute contraction only. The file should say so for the fixed-exterior test and in the Result. (4) fails at b = 1/10 at every rank. SU(2) beta <= 69/250 now exceeds Theorem A.
