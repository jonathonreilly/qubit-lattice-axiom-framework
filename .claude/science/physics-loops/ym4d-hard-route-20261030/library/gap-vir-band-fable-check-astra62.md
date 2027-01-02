# Repo search

Codex cross-provider check of Claude Fable 5.2, FINISH rows 1890 and 1888, checkout `f82ff189c`. Research text only. The requested runner is gpt-6.2-astra, xhigh. [Text checked, row 1888](gap-vir-band-fable.md)

I searched the Markdown and TeX on `origin/main` (`8b11ae2bb`), `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141`. The exact-name pass found no hits for VIR-band, Lemma NOORD, Arithmetic TW, Corollary LD1 or the check name. Method searches used Schatten monotonicity, (LB), the integer-time derivative, Chernoff/action density, Borel–Carathéodory, positive transfer, and first-order bulk or mixed-action transitions. The relevant hits are below. Paths starting with `library/` are relative to this lane.

- `origin/main:research/mass-gap/library/gap-phys-seed-check.md` §1.1.5(i–ii) already gives the upper bound for **all** four integer sides at least $n$, and the lower bound for every rectangular torus. Its source is `gap-crux-restate.md` 31–41. This is the entire geometric input to LD. `gap-mid-max.md` 144–146 gives the three-spatial-side version. `gap-sh-astra.md` §20 uses it with each spatial side doubled.
- In the same main directory, `gap-mid-max.md` 110–140 proves the integer-time shift and Theorem TR. TR transports a bound at real-valued trace exponents along the characteristic if the upper right coupling derivative obeys the rate inequality there. `gap-zero-transport-check.md` 66 uses the estimate $2r/(R-r)$ for a centered analytic logarithm. `library/td-draft.md` 146–148 proves the half-radius version from Schwarz. Neither supplies a disc bound proportional to the thermal excess. The prior transfer construction and the cited measurements appear below at their point of use.
- `origin/main:research/mass-gap/library/prior/gap-tests-lit.md` §§(a)–(d) gives the actual evidence for all four twins. `gap-crux-fp.md` F15 calls it numerical. The five-dimensional observation in `pr/10134`'s `gates/net-tier-upper-chain-c3242879df.md` is also a numerical reading. Registry R11 at `library/open-registry.md` 1018 assigns the open transport problem to row 1517. The present target is the separate check of row 1888. I found no competing check. The target-specific prior file is absent. The 2026-11-08 repo digest concerns earlier UV and source obligations.
- I searched the outline index (chunks and obligations) for the named claims and their methods. Sussman and Alpoge, with Claude and Codex, give positive one-bond coefficients and the cubic trace identity in `YM4_sketch_500.tex` 2195–2231 and 2313–2335 (GL3, GL8, source `31a47c543775`). Their slab chessboard inequality AM6 at 2885–2911 uses height $2MH$. The arbitrary-side step here uses the rectangular transfer trace. CA-III, `theorem_0_complete_account_raw_III.tex` 79844–79863, assumes transfer positivity for a torus rotation result. It supplies no band rate. No target-label hit appeared in the index.

## Plan

Trace LD and LD1 to the two transfer bounds. Check the vacuum and disc arguments. Test the level-weight estimate, its constants, and the four twin readings. PROVED denotes a hand argument. CITED marks an input used as stated. ARGUED marks an interpretation with partial support. GUESSED marks an additional model assumption.

## Lemma LD — HOLDS

**PROVED given rectangular (TM).** Write $V=t b^3$, $F_\sigma=\log Z_\sigma$, and $q_\sigma(L)=F_\sigma(L)/|L|$. Here $3\le n\le\min(t,b)$. At any real coupling used in LD, hold three sides fixed. The transfer $T$ for that slice is the same at both lengths in the fourth direction. Its nonnegative eigenvalues give
$$
 (\operatorname{Tr}T^k)^{1/k}\le(\operatorname{Tr}T^n)^{1/n}
 \quad(k\ge n).
$$
Indeed, divide the eigenvalues by their $\ell^n$ norm. The resulting numbers lie in $[0,1]$, so the sum of their $k$-th powers is at most one. Divide the logarithm by the common slice volume. At $\sigma=s+\lambda$ the four applications are
$$
 q(t,b,b,b)\le q(n,b,b,b)\le q(n,n,b,b)
 \le q(n,n,n,b)\le q(n,n,n,n).
$$
This displays the period being changed and keeps the other three fixed each time. The transfer changes *between* comparisons. No division of a period into blocks is used. This is the previously checked §1.1.5(i) argument cited above.

At $s$, $f(s)=\inf_L q_s(L)$ includes $L=(t,b,b,b)$. It also equals the limit on growing cubes by coordinate monotonicity. Thus $Z_s(L)\ge e^{Vf(s)}$ on precisely this torus. For $A\le6Vu_0$ and $\lambda\ge0$, $1\le e^{\lambda(6Vu_0-A)}$. Integration with the normalized law at $s$ now gives
$$
 P_s(A\le6Vu_0)\le e^{6V\lambda u_0}
 \frac{Z_{s+\lambda}(L)}{Z_s(L)}
 \le e^{-V J_n},\qquad
 J_n=f(s)-q_{s+\lambda}(n^4)-6\lambda u_0 .
$$
Both signs agree with row 1888, lines 77–84. The finite numerator requires the **shifted** coupling $s+\lambda$. The other input is a bulk lower bound at $s$. One small torus at $s$ alone does not provide these data.

## Corollary LD1 — HOLDS

**PROVED given Lemma 4.2.** Keep all LD hypotheses, including $b\ge n\ge3$, and integer $t\ge n$. Take $s\notin N_B$. Put $X=A/(6V)$, $W=\{X>u_0\}$, and $a=\bar a_{\infty,B}(s)$. Both $a$ and $X$ lie in $[0,2]$. Differentiating $F_s(L)-t\log\lambda_0(B,s)$ gives $6V(a-\mathbb E_s X)$ by row 708, Lemma 4.2. Split the expectation. Pointwise on $W^c$, $a-X\le2$. It follows that
$$
 \partial_sG\le 6V\mathbb E_s[(a-X)\mathbf1_W]+12V e^{-VJ_n}.
$$
This is a one-sided bound on a **signed action contribution**. It works also when $J_n\le0$, when the probability bound has no force. The event is defined on configurations. The spectral sum is defined on eigenstates. Row 1888, line 92, gives no operator identity or estimate that identifies this event with a single eigenlevel. A matching large-deviation lower bound and a metastable free-energy branch would each need proof. Even an exact action rate would still need that spectral identification. The estimate leaves the high-action expectation open and covers only integer times.

## Lemma NOORD — HOLDS

**PROVED.** Let $A,C$ be the two positive self-adjoint contractions in lines 65–71. If $A\le C$ and $A\psi=\psi$ for a unit vector, then
$$
 0\le\|(I-C)^{1/2}\psi\|^2
 =1-\langle\psi,C\psi\rangle\le1-\langle\psi,A\psi\rangle=0 .
$$
Thus $C\psi=\psi$. Simplicity of the top of $C$ identifies the vectors up to a phase. For the proposed $C=D^\theta$, $D=T_B(s)/\lambda_0(s)$ and $\theta=\exp(-\int K)>0$. Spectral calculus sends $1$ to $1$ and every $x\in[0,1)$ to $x^\theta<1$, including $x=0$. Hence $\ker(I-D^\theta)=\ker(I-D)$. This supplies precisely the simplicity needed. Min–max would then give the proposed ordered eigenvalue comparison. Its converse is unnecessary.

**Wilson application — HOLDS WITH CORRECTION.** The source compares $s=0$ with $s>0$. Nonconstant spatial action alone does not prove that $T(s)1$ varies. Here is a check for the actual transfer. Write $w=e^{-V_{\rm sp}/2}$ for the positive, nonconstant spatial multiplier, and $C_0$ for the product convolution. It is positive as an operator and preserves constants up to a scalar. Vertex averaging fixes $w$. On invariant functions $T=M_w C_0 M_w$. If $T1=k1$, then $C_0 w=k/w$ with $k>0$. With bars denoting Haar means,
$$
 0\le\langle w-\bar w,C_0(w-\bar w)\rangle
 = k\big(1-\bar w\,\overline{1/w}\big)<0 .
$$
The strict inequality is Cauchy–Schwarz for a nonconstant positive $w$. Thus the positive-coupling vacuum differs from the zero-coupling constant. [Lane transfer construction, §§1, 4–5](gap-transfer.md)

This also rules out the proposed operator order for **all pairs on an open interval**. Such an order would give a common positive unit vacuum $v$. The component of $T(s)v$ orthogonal to $v$ is real analytic in $s$ (bounded-action kernel on a finite box). Vanishing on an interval forces it to vanish at all real $s$. At zero, $T(0)v=\bar v\,1$ and $\bar v>0$. This forces $v$ constant, a contradiction. Pairwise distinct vacua at *every* two positive couplings do not follow from this argument. NOORD places a necessary condition on this operator order. Eigenvalue comparisons by other methods remain possible.

## Lemma BC — HOLDS

**PROVED.** Let $g$ be holomorphic in the open disc of radius $r$ about $s$, and $\Re g\le M$. For $0<R<r$, put $u(\alpha)=M-\Re g(s+Re^{i\alpha})\ge0$. Its mean is $M-\Re g(s)$. The Taylor series on that circle gives
$$
 \frac1{2\pi}\int_0^{2\pi}u(\alpha)e^{-i\alpha}\,d\alpha
 =-\frac R2 g'(s).
$$
The constant and the conjugate Taylor terms integrate to zero. Since $u\ge0$, the coefficient has modulus at most its mean. Let $R$ increase to $r$. This proves $|g'(s)|\le2(M-\Re g(s))/r$, including the zero-mean case. Sharpness follows by taking $h(z)=2d(z-s)/(r+z-s)$. It has $\Re h<d$, $h(s)=0$, and $h'(s)=2d/r$ for $d>0$. This is another derivation of the disc estimate cited above.

Apply the estimate to $G(t;B;\cdot)$ at the real center $s$, with integer $t\ge4$ and $M=C G(s)$. Then $\partial_sG\le 2(C-1)G(s)/r$. The given $K$ follows by division by $t\epsilon_t$. On a finite Wilson cube at $s>0$, $0<\rho_1<1$. Hence $\epsilon_t=\sum_{i\ge1} E_i\rho_i^t/(1+S)>0$ (zero eigenvalues contribute zero). In a rank-one example $G(s)=0$. The maximum principle then forces $G$ constant on the disc, and one takes $K=0$. [Wilson transfer, §5](gap-transfer.md)

**Loss and use — HOLDS WITH CORRECTION.** The theorem gives a pointwise estimate at an integer time. The ratio $2(C-1)/\log C$ in lines 105 and 125 uses the guide of an exponential with a specified slope and disc radius. It is not a universal relative error in $G'$. For example a positive constant $G$ has zero derivative and a positive BC upper bound. Only the sharp coefficient 2 above belongs to the general theorem. Neither existence of a sufficiently large disc nor a continuous $K$ within the integral budget at all real-valued times on the characteristic follows. Real analyticity at integer time supplies a local disc. Since $G(s)>0$, continuity gives $\Re G(z)<C G(s)$ on some smaller disc for every $C>1$, including at a bulk critical coupling. The bound $|Z(z)|\le Z(\Re z)$ leaves the vacuum term in line 107. Even a zero-free disc only gives a logarithm there. Line 103 further needs a quantitative bound on its real part.

## Arithmetic TW — HOLDS WITH CORRECTION

**PROVED in the stated one-level model.** Write $v=b^3$, $E_c=v\phi$, $S_c=e^{-tE_c}$. For the other levels set $D_p=\sum_p d_i e^{-tE_i}$ and $H_p=\sum_p E_i e^{-tE_i}$, where $d_i$ is the action deficit. Assume $D_p\le K_pH_p$, $H_p\ge m S_p$, $d_c\le12v$, and $K\ge K_p\ge0$. Cancel $t/(1+S)$ in the two thermal derivatives. The required inequality is
$$
 D_p+d_c S_c\le K(H_p+E_cS_c).
$$
The unused term $K E_c S_c$ is nonnegative. Thus $12v S_c\le(K-K_p)m S_p$ suffices. This checks lines 43–45. The cited (F2) proves the trace identity at **integer** $t$. The arithmetic also works at real $t$ in a model where the thermal derivative identities hold. [Row 1522, (F2) and §2.2](gap-r11-thermal-solve-fable.md)

**First broken step, line 47.** A lower bound on the particle *mean energy* gives no lower bound on its *weight*. For levels of energies $0,1,2$, assign energy 1 to the collective level. Then the global gap is $m=1$, the particle mean is 2, and $S_p=e^{-2t}<e^{-tm}$. The stated sufficient condition (COLL) survives. With $m=E_1$ as in line 28, (COLL) itself implies $E_c>m$. The first excited level must then belong to the rest, so $S_p\ge e^{-tm}$. Equivalently, one may distinguish the particle minimum $m_p$ from the global gap and use the attained $m_p$ throughout this comparison.

Let $\delta=(K-K_p)m>0$. Once the particle of energy $m$ is available, it suffices that
$$
 t(E_c-m)\ge\log(12v/\delta).
$$
For $v=2^{60}$, $t\ge20$, $\delta\ge1$, and one collective level, $E_c\ge m+221/100$ implies this inequality. For $g$ such levels with the same energy and the same upper bound on the deficit, replace $12v$ by $12gv$. The choice $\delta\ge1$ uses actual room in the rate budget. The hypothesis of VIR-band supplies no such room by itself.

**Hand check of the strict decimal bound.** Integrating the geometric series gives $\log((1+x)/(1-x))=2\sum_{j\ge0}x^{2j+1}/(2j+1)$. For $\log2$ put $x=1/3$, retain the first term and bound the later denominators below by 3. This gives $\log2<2/3+1/36=25/36$. For $\log3$ put $x=1/2$, retain two terms and bound the later denominators below by 5. Then $\log3<1+1/12+1/60=11/10$. Hence
$$
 \log(12\cdot2^{60})=62\log2+\log3
 <62\frac{25}{36}+\frac{11}{10}
 =\frac{1987}{45}<\frac{1989}{45}=20\frac{221}{100}.
$$
This strict comparison discharges the constant by hand. It uses no floating point.

**Limits on the reading, lines 51–59 and 92.**

- With the defined global $m$, the case $v\phi<m$ is empty. With a separate $m_p$, $6\Delta u/\phi$ is the collective level's rate. The total rate averages the level rates with weights $E_i e^{-tE_i}$. Dominance in $S$ alone does not give the displayed equality.
- A seed of time $n$ on side $2n$ gives $\phi_{2n}>\log(1650)/(8n^4)$ **if** that box contains the postulated level. It bounds $\phi_b$ only with a comparison between sizes, for instance a common $\phi$. A volume-independent positive number can still be too small on a fixed cube. The sufficient size test is $n^4\le 2^{60}\log(1650)/(8(m+221/100))$. The estimate near 12,000 uses the guide $m+221/100=48.2$. At $n=2^{14}$ the right energy margin supplied by the seed is only $16\log(1650)/8<16$, since $\log(1650)<11\log2<8$. At $2^{14}$ this seed estimate falls short of the guide price 48.2. Neither the mass value nor a common $\phi$ is established.
- The last term of LD1 is in $\partial_sG$. The test in TW is in $(1+S)\partial_sG/t$. Even if the $W$ term had a particle estimate, comparing its error to the particle reserve would require $12v(1+S)e^{-tvJ_n}\le\delta S_p$. The spare $2/45$ in the hand bound more than covers $\log(1+S)<1/1000$ on the quoted cold band. This resolves the small normalization cost there. It does not supply the particle estimate on $W$ or a map from low-action configurations to the collective level.

## The first-order sign and the four twin readings

**First-order sign, line 99 — HOLDS. PROVED as an implication.** Let $h$ be the number of plaquettes per site. Suppose the pressure at $s_c$ has $-hu_2$ as a subgradient in the direction being tilted. For example, $u_2$ is the lower-action phase on the high-coupling side and $f'_+(s_c)=-hu_2$. For $\lambda\ge0$,
$$
 q_{s_c+\lambda}(n^d)\ge f(s_c+\lambda)
 \ge f(s_c)-h\lambda u_2,\qquad
 J_n\le h\lambda(u_2-u_0)\le0\quad(u_0\ge u_2).
$$
Thus the **exponential suppression disappears** for those thresholds. LD and LD1 remain valid. For the ideal pressure expression, taking $\lambda=0$ gives supremum zero in this case. Thresholds below $u_2$ are unrestricted by this proof. The same sign argument at a supporting slope can also apply in a single phase.

**Pressure interpretation, lines 92–95 — NOT CHECKABLE AS WRITTEN.** The limiting Chernoff exponent is a transform of the equilibrium pressure. At a maximizer $\lambda_*=s_c-s$, its value is $h\int_s^{s_c}(u_{\rm eq}(\sigma)-u_0)\,d\sigma$, where $u_{\rm eq}=-f'/h$ almost everywhere. A free-energy difference between two branches involves their *two* slopes over that interval. Equality requires additional phase information. The finite-volume thermal gap needs still more. The resolution $18\eta^2/f''$ comes from optimizing $6\eta\lambda-f''\lambda^2/2$. It is a local quadratic estimate. A rigorous sufficient test can use an upper bound on $f''$ throughout the tilt interval and a bound on the total pressure error. The formula gives no general impossibility theorem about small-box data.

**CITED numerical evidence.** The estimates of transition locations come from simulations. The algebraic comparisons concern the transfer matrix at fixed finite volume. [Lane literature record, §§(a)–(d)](prior/gap-tests-lit.md)

| Twin | Disposition | Reading at its stated parameters |
|---|---|---|
| 4D compact Wilson $U(1)$ | **HOLDS WITH CORRECTION** | $1-\cos\theta_p$ lies in $[0,2]$, so LD/LD1 use $h=6$, and the one-level TW price still uses $12v$. Arnold et al. report first-order evidence at $\beta_T=1.011128(11)$. The sign of $J_n$ follows at a true kink with the stated slope. The quoted decimal is an estimate. The rigorous weak-coupling comparison for a Villain action does not locate this Wilson transition. |
| 5D Wilson $SU(2)$ | **HOLDS WITH CORRECTION** | Creutz reports $1.642\pm0.015$. Knechtli, Luz and Rago discuss the isotropic value near 1.64. Use $v=b^4$, $V=tv$, $n^5$, and five monotonicity steps. Now $h=\binom52=10$, the LD tilt costs $10\lambda u_0$, and LD1 has $20V e^{-VJ_n}$. TW uses $20v$, so its logarithm at $b=2^{20}$ is $\log(20\cdot2^{80})$. The 4D allowance 2.21 does not follow at $t=20$, $\delta=1$. |
| K7, 4D mixed $SU(2)$ | **HOLDS WITH CORRECTION** | Specify a path. At fixed $\beta_A\ge0$, tilting $\beta_F$ uses the fundamental action $A_F$ in the event and $Z(\beta_F+\lambda,\beta_A)$ in the numerator. The constants 6 and 12 stay. On a ray $(\beta_F,\beta_A)=s(c_F,c_A)$ with nonnegative coefficients, the conjugate action per plaquette is $c_F(1-x)+\frac43 c_A(1-x^2)$, $x=\operatorname{tr}U/2$. Its upper bound is $M=2c_F+4c_A/3$. The error prefactor is $6MV$ and the model deficit price is at most $6Mv$ under the corresponding deficit assumption. For a general path one cannot tilt an unspecified “mixed action.” The jump must be in the conjugate observable. Bhanot and Creutz report a numerical first-order line whose latent heats vanish at the endpoint. A later endpoint estimate differs. |
| 4D Wilson $SU(5)$ | **HOLDS WITH CORRECTION** | The log weight is affine in $\Re\operatorname{tr}U/5$. The group is simple in the Lie-algebra sense and simply connected. The real transfer and the bound $0\le1-\Re\operatorname{tr}U/5\le2$ give the same formal LD/LD1, NOORD, BC and one-level TW comparisons. Lucini–Teper–Wenger §10 and Table 16 report a **weak first-order bulk** transition. Creutz's $g_0^{-2}=1.66\pm0.03$ gives $\beta=2N/g_0^2=16.6\pm0.3$ for $N=5$, well outside the printed band ending at $11/5$. The evidence tests an all-coupling argument based on log-linearity in normalized real trace. It does not refute the same finite-band statement for that group, or a proof that uses the specific quaternion geometry of $SU(2)$. |

In these comparisons the temporal factor is a positive kernel in the operator sense. For Wilson weights the exponential series has nonnegative coefficients in products of the fundamental and conjugate characters. With nonnegative adjoint coupling the same holds after including the adjoint character. Tensor products and Haar gauge averaging give the positive transfer as in (TM). The finite real Boltzmann kernel is strictly positive pointwise, giving a simple top. Thus NOORD and the BC implication apply on all four twins. LD needs the corresponding rectangular trace and LD1 the derivative in the chosen tilt direction. TW always needs a separately justified deficit bound and rate reserve.

**Finite-volume claims in lines 59, 107, 137–140 — FAILS as a categorical reading.** A first-order transition concerns a thermodynamic limit. At fixed box, simplicity prevents an exact second vacuum. Fix an integer $t\ge4$. On a finite Wilson cube the analytic numerator and strictly positive continuous $t\epsilon_t$ give a bounded ratio on a compact interval of positive couplings. Failure of a prescribed integral budget or radius as the volume grows differs from nonintegrability at a fixed coupling on this cube. In the idealized branch $\phi=h\Delta u(s_c-s)$, a constant jump $\Delta u>0$ gives a level rate $1/(s_c-s)$. Freezing the particle mass and allowance at $m_p$ and $c$ gives a one-sided window of width $(m_p+c)/(hv\Delta u)$. Use $h=10$ in 5D and the path-conjugate jump for K7. No such finite-box branch was established. A two-phase approximation can place Fisher zeros at distance of order $1/V$. Neither their distance on the specified box nor failure of **every** BC disc follows from a pressure kink. The finite-box local disc in the BC check gives the direct counterexample to the latter reading.

The finite-box distinction also holds for real $4\le t\le T_*<\infty$. On a compact interval of positive couplings the bounded-action kernel makes the normalized transfer Lipschitz in operator norm: $\lambda_0=\|T_B\|$ is Lipschitz and bounded away from zero. By min–max each $\rho_i$ has the same Lipschitz bound $L$. For $x,y\in[0,1]$, $|x^t-y^t|\le t|x-y|(x^{t-1}+y^{t-1})$. Summing at the two couplings bounds the Lipschitz constant of $S$ by $2T_* L\sup_s\sum_i\rho_i(s)^3$, which is finite by the rectangular trace at time 3. The same bound holds for $\log(1+S)$. On the compact rectangle $t\epsilon_t$ has a positive minimum by row 708, Lemma 4.1, and $0<\rho_1<1$. The positive part of the thermal rate is therefore bounded there, even using the upper right derivative. This argument makes no estimate that fits the prescribed integral budget.

**R4, lines 128–143 — HOLDS WITH CORRECTION as an ARGUED model test.** The twins test properties shared across models. They give no logical necessity for one numerical inequality involving $N=2$, $d=4$ and $\beta_A=0$ together. The numerical readings and the one-collective-level picture are guides. The inference from a small-box seed to a large-box level with the same density remains GUESSED for Wilson $SU(2)$.

## Exact arithmetic replay

**Line 30 — HOLDS WITH CORRECTION.** The exact budget is $\log(2^{19}/20)=19\log2-\log20$. The number 10.174 is rounded. Existence of a continuous rate with this budget is the open hypothesis. [Row 1867, lines 151–155](gap-band-mid-fable.md) For the side guide, with the price fixed at exactly 48.2, the cutoff from the *stated seed bound* is 12,199. Price 48.2 and the common-density assumption are inputs to that calculation.

At $s=1$ each plaquette has Haar mean action 1 before reweighting, so Jensen gives $f(1)\ge-6$. For the upper guide in line 96, integrate one independent link at a time. Hölder with exponent 6 applies to the six plaquette factors containing that link. After all links are integrated, each factor contributes its Haar $L^6$ norm. There are six plaquettes per site, so the pressure upper bound is $\log(2I_1(6)/6)-6$. The one-plaquette Haar integral follows from the spin-zero coefficient in GL3. The series for $I_1(6)/3$ has term $9^j/(j!(j+1)!)$. The bracket width is about 3.02 per site, sufficient only as a guide here.

The script below uses exact integers and rational intervals. For the Bessel tail the ratio after term 13 is at most $9/(14\cdot15)$. For logarithms the geometric tail bounds the sum of all omitted terms. All assertions passed. The extra decimal places, side cutoff, and guide interval are an arithmetic replay, with no Lean kernel check. If used as computer proofs, their formal check remains open. The only numerical bound needed for TW is proved by hand above. No external evaluator, compiled decision procedure or numerical library enters that proof.

```python
from fractions import Fraction as Q
from math import factorial

def unit_log(x):
    # 1 <= x <= 2. Bound the omitted positive series by a geometric tail.
    z = (x - 1) / (x + 1)
    terms = 12
    lower = 2 * sum(z**(2*j + 1) / (2*j + 1) for j in range(terms))
    tail = 2 * z**(2*terms + 1) / ((2*terms + 1) * (1 - z*z))
    return lower, lower + tail

lo2, hi2 = unit_log(Q(2))
def log_bounds(value):
    x = Q(value)
    assert x >= 1
    k = 0
    while x > 2:
        x /= 2
        k += 1
    lo, hi = unit_log(x)
    return k*lo2 + lo, k*hi2 + hi

lo, hi = log_bounds(12 * 2**60)
assert Q("2.20368") < lo/20 <= hi/20 < Q("2.20369") < Q("2.21")
assert 62*Q(25,36) + Q(11,10) == Q(1987,45)
log20_lo, log20_hi = log_bounds(20)
assert Q("10.1740") < 19*lo2 - log20_hi <= 19*hi2 - log20_lo < Q("10.1741")

lo, hi = log_bounds(1650)
assert Q("0.9260") < lo/8 <= hi/8 < Q("0.9261")
price = Q("48.2")  # The author's guide input, not a bound on the Wilson mass.
assert price * 12199**4 < 2**60 * lo/8
assert 2**60 * hi/8 < price * 12200**4
lo5, hi5 = log_bounds(20 * 2**80)
assert Q("2.92") < lo5/20 <= hi5/20 < Q("2.93")
assert 4 * 3**4 == 324

def term(j):
    return Q(9**j, factorial(j) * factorial(j+1))
b_lo = sum(term(j) for j in range(13))
b_hi = b_lo + term(13)/(1 - Q(9,14*15))
assert Q("-2.9822") < log_bounds(b_lo)[0] - 6
assert log_bounds(b_hi)[1] - 6 < Q("-2.9821")
print("All rational comparisons passed.")
```

## Consequence for VIR-band

**CITED consumer, row 708 and row 1522.** Theorem TR with Remark CH compares $G$ along $t(s)=20\exp(\int_{\beta_0}^s K)$. Remark BAND only needs a derivative estimate where $5.05\times10^{-4}\le G<10^{-3}$ to prevent the first exit. It does not produce the derivative estimate at those points. The upper bound in row 1522 has a term $c_s t b^3/\log(1/S)$ at integer time. Comparing its size at one coupling to the budget 10.174 compares a point value to an integral. Neither this comparison nor the seed conclusion proves equivalence to a rate bound.

**R1–R3, transfer to the Wilson model — NOT CHECKABLE AS WRITTEN.** LD1 leaves the signed term on $W$. TW requires control of the other states, a rate reserve, and a level comparison across boxes if one uses a small-box seed. No identity in row 1888 equates the remaining term to a lattice beta function. The proposed two-family description is ARGUED. VIR-band, the collective-level estimate for Wilson $SU(2)$, and any change to the strong-coupling endpoint remain open in this check.

VERDICT: HOLDS WITH CORRECTIONS — the four finite-box lemmas and the one-level 2.21 bound survive, but the particle-weight step needs the gap ordering and the low-action estimate does not identify a collective level.
