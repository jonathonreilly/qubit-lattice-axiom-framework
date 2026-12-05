# Repo search

Row 1727. Codex cross-provider check of Claude Fable 5.2's row 1722 at `14e26ad35`. Queue designation `gpt-6.2-astra`, xhigh. Research text only. This check grants no status. Line numbers without a row number refer to `gap-largen-ps7-fable.md`.

The lead reports a search of main and PRs 10114, 10133, 10134 and 10141. The 8 November digest covers thirteen earlier tasks. It gives no PS7 hit. The task-specific prior note is absent. Row 1727 names no off-branch source. I checked the pinned registry and the adjacent lane texts. Row 1720 owns the 4D uniqueness problem. This file checks row 1722's claims about it.

The close sources are specific. Row 1708, lines 48–87 and 159–198, defines the edge equation, the linear estimate and Theorem T. Row 1715, §§4–7, distinguishes a lower bound from a solvable response equation. Row 1717, lines 128–207, gives the concentration argument and the conditional Corollary U. Its check (row 1719, §“Lemma I and Corollary U”) supplies the rank count. Row 1721, §§4 and 6, already checks the even and odd linear kernels in the weak twin. Row 1730, §§2.2 and 3.1, treats the finite-rank **response** of the centre row. I use these results where their hypotheses match.

I searched the outline chunk files, obligations and CA-I items 4.12–4.19 for the planar loop equation, master field, winding family, one-plaquette twin and metastability window. The nearby outline passage at 238–271 defines the SU(2) Wilson law. CA-I 42724–42740 fixes a compact matrix group and lattice conventions. Neither passage treats this large-rank uniqueness test. Credit for both texts belongs to Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, at `31a47c543775`.

I check the centre rotation, the winding and atom families, then the two consumers. The response and action claims require separate tests. PROVED marks a written argument, including an implication with its premises. CITED identifies a result taken from a named source. ARGUED and GUESSED retain their provisional meanings.

## 1. Centre equation (lines 20, 129–158, 273)

**HOLDS — PROVED.** Fix the exterior. Integrate $e$ and orient each of its six ordinary squares to traverse $e$ once positively. Write $w(q)=E\,\mathrm{tr}\,U_q$, with normalized trace. Put $h=2\pi/N$ and $A+iB=\sum_{p\ni e}w(p)$. Rotation by $e^{\pm ih}I$ preserves the bond Haar measure. For the real exponent $S$, the mean of $\exp(S\circ\tau-S)$ is one by substitution. Jensen gives $(\cos h-1)A\mp\sin h\,B\le0$. Thus $A\ge0$ and $|B|\le A\tan(\pi/N)\le6\tan(\pi/N)$ for $N\ge3$, $\beta>0$. This also proves the real-part sign at finite rank. At rank two all plaquette traces are real. This argument needs an integrated link. A fixed exterior link has no such rotation.

For real sources put $w_j=E_J\mathrm{tr}\,U_{l_j}$, $|c_j|=1$. The rotation acts by $e^{\pm iht_j}$, where $t_j$ is the **signed** number of passages. For either sign, expand each exponential to first order. The integral remainder gives $|e^{ix}-1-ix|\le x^2/2$ for all real $x$. Apply Jensen as above and divide by $hN^2$. This proves the stronger bound

$$
\left|\beta\sum_{p\ni e}\Im w_J(p)+\sum_j J_jt_j\Im(c_jw_j)\right|
\le {\pi\over N}\left(6\beta+\sum_j|J_j|t_j^2\right).
$$

Both displays in Lemma Z follow. At fixed sources of bounded total cost this gives the sourced centre equation in the planar limit. For U($N$) one can take an arbitrarily small angle at fixed $N$. The **sum including the source current** then vanishes exactly. Without sources, (C) cancels the last planar SU term. Lemma Z2 also holds. Conditional on the other links, left multiplication by the return word $U_C$ is Haar preserving. Jensen gives line 155 directly. Its derivation alone does not establish logical independence from every positive planar equation.

## 2. Exact test for the winding family

The test passes if coefficients obtained from a factored square root satisfy every tested row of (P) exactly and give the printed first moments. I also test positivity through size 22, the two perturbations at each printed winding point, and the atom example. Finite tests are computational cross-checks. The proof for every moment is below.

**Winding family, lines 27–39 and 57–72. HOLDS — PROVED in the twin.** Put $u=\beta/2$, $s=\Im W_1$, $G=\sum_{k\ge1}W_k z^k$ and $b=1-i\beta s+u(z^{-1}-z)$. Summing the split convolution gives
$$
G^2+bG-u(z+W_1)=0,\qquad S=b+2G,\qquad S^2=b^2+4u(z+W_1).
$$
The constant term from $G/z$ is $W_1$. This fixes both the shift and the sign of the SU term. For a positive solution, $H=1+2G$ has positive real part in the disc.

Here is a factorization check independent of solving the moment recurrence. Fix $\beta>1$. Take $a=e^{i\phi}$, $c=\cos\phi$, $v=\sin\phi$, and put
$$
x=1-\frac{2}{\beta c},\quad s=v-\frac{v}{\beta c},\quad
R=c+\frac{(v/c)^2-1}{2\beta}.
$$
Direct multiplication, using $c^2+v^2=1$, gives
$$
z^2[b^2+4u(z+R+is)]
  =u^2(1+z/a)^2(1-2xaz+a^2z^2).
$$
For example the coefficient of $z$ on the right is $2u^2(a^{-1}-xa)=2u(1-i\beta s)$. The quadratic factor has two distinct roots on the circle for small $|\phi|$, since $-1<x<1$. Choose its square root with value one at zero. Thus $S=u(1+z/a)\sqrt{1-2xaz+a^2z^2}/z$ is single valued. Its pole cancels in $H=1+S-b$. The quadratic identity gives $H(0)=1$ and $H'(0)=2(R+is)$.

On $z=e^{it}$, $S^2=8u^2\cos^2((t-\phi)/2)[\cos(t+\phi)-x]$. Its positive arc contains $t=0$. The double zero $t=\pi+\phi$ stays in the other arc for small $|\phi|$. The sign of $S(1)$ is positive by continuation from $\phi=0$. Thus $\Re H=\Re S\ge0$ on the circle. $H$ is continuous there, including the arc ends. Its real part is the Poisson integral of its boundary values. The probability density $\Re H(e^{-it})/(2\pi)$ has moments $W_k$ with the convention $W_k=\int e^{ikt}d\rho(t)$. The reflection in this formula matters for $s\ne0$. This constructs all orders and gives tracial type by multiplication on $L^\infty(\rho)$. Since $s'(0)=1-1/\beta>0$, the curve passes through the Gross–Witten solution with nonzero odd tangent. Differentiating the quadratic at zero gives $\dot G=iu\dot s\,H/S$, in agreement with the odd kernel checked in row 1721, §4. A conditioned finite-rank realization and a large-deviation price for these states (line 66) remain GUESSED.

**Independent exact arithmetic, lines 84–121. HOLDS for the winding examples.** I used a new Python integer and fraction program. For $Q(y)=\sqrt{1-2xy+y^2}=\sum q_k y^k$, the derivative identity gives $q_0=1,\ q_1=-x$ and
$(k+1)q_{k+1}=(2k-1)xq_k+(2-k)q_{k-1}$.
The coefficient check uses $2W_k=u(q_{k+1}a^{k+1}+q_k a^{k-1}+\mathbf1_{k=1})$. I compared it with integer-scaled (P) for every $1\le k\le200$, at $\beta=2$. All coefficients agreed at both winding points and at $\phi=0$. Fraction-free elimination on the Hermitian Toeplitz matrix gave these results. The last two columns give the first nonpositive leading minor after shifting $R$ at fixed $s$.

| $\tan(\phi/2)$ | Exact $W_1$ | Unshifted minors through 22 | $+1/1000$ | $-1/1000$ |
|---|---|---|---:|---:|
| $1/10$ | $2931695/3959604+i\,970/9999$ | all positive | 6 | 11 |
| $1/4$ | $10763/15300+i\,52/255$ | all positive | 6 | 13 |

In the second row $W_2=18499/86700+i\,80938/975375$. The source-free Gross–Witten test also passed. The checks used CPython and exact arithmetic, without Lean or a compiled proof evaluator. No proof step relies on this run. The factorization and boundary signs prove positivity at every order.

**(GPU) and Corollary U, lines 21, 68–72, 184, 298–300. HOLDS AFTER CORRECTION.** For a short-loop list containing $p$, choose a nonzero member and $0<\epsilon<|s|$. Its defect is zero for every cutoff and its distance at $p$ is at least $|s|$. This refutes the all-tolerances twin (GPU) at every $\beta>1$. It refutes the twin **uniqueness premise** of Corollary U. The assertion that Corollary U itself is false **FAILS**. Its actual statement is “if unique, then (LD)” on $\mathbb Z^4$ (row 1717, lines 206–207). A false premise in the twin gives neither a counterexample to the implication nor a second 4D solution.

## 3. Positive stability in the twin (lines 41–55, 74–82, 123–127, 160–184)

**Theorem U1 and Corollary U2. HOLDS — PROVED in both phases, including $\beta=1$.** Set $s=0$, $\zeta=z+z^{-1}$, $D=4u(u-W_1)$. Then $S^2=(1+u\zeta)^2-D$. A zero inside the punctured disc must have even order. For $D<0$ each nonreal value $\zeta=(-1\pm i\sqrt{-D})/u$ gives a simple interior zero. For $D=0$ the pole selects $S=1+u\zeta$. Thus $H=1+2uz$; its boundary real part is nonnegative exactly for $\beta\le1$.

For $D>0$, $(-1-\sqrt D)/u\ge-2$ is necessary by the same simple-zero test. Hence $\sqrt D\le\beta-1$ and $\beta>1$. Both $\zeta$-roots now lie in $[-2,2]$. On $(-1,0)$, $S$ has the negative sign of its pole. If $\sqrt D<\beta-1$, then $S(-1)<0$, violating positivity in a neighbourhood. Equality gives $W_1=1-1/(2\beta)$. The factorization in §2 with $a=1$ proves existence. It also fixes every higher moment. This recovers the Gross–Witten–Wadia field (bibliographic credit in row 1710, §“Gross–Witten and Douglas–Kazakov transitions”). Dropping positivity permits the full interval in line 55. In that interval the selected root is continuous up to the circle after pole subtraction, hence its coefficients are bounded. Outside it a simple interior branch point rules out bounded coefficients.

If the finite-test assertion failed, take $\ell_1=n,\delta=1/n$. Compactness of probability measures on the circle gives a weakly convergent subsequence. Take a further subsequence with the same failing $k\le\ell_0$. Each fixed moment and each finite polynomial residual passes to the limit. The limit solves the exact equations with $s=0$, yet its error is at least $\epsilon>0$. This contradicts U1. In §2.5 (P) includes the SU term, whereas §4 uses $F_0$. On the twin their residuals differ by at most $\beta|s|$, since $|W_k|\le1$. A factor of two in the tolerance makes the two tests equivalent for this compactness result.

**Proposition A, loss of a Lipschitz estimate. HOLDS — PROVED in the twin.** The sign of the atom, left ARGUED at line 82, can be fixed explicitly. Write $b_0=\beta-1>0$. For small $h>0$ put
$$
d=-2-h,\quad A=2-2/u+2h,\quad
D=(b_0+uh)(b_0+3uh),\qquad \alpha=h\sqrt{u(b_0+uh)/2}.
$$
Here $-2<A<2$. Multiplication gives
$$
[(1+u\zeta)^2-D](\zeta+2)-4\alpha^2
=u^2(\zeta-A)(\zeta-d)^2 .
$$
Select $S=u(\zeta-d)\sqrt{1-Az+z^2}/(1+z)$, with root one at zero. Its residue at $z=-1$ is $uh\sqrt{2+A}=2\alpha>0$. Subtract $\alpha(1-z)/(1+z)$ from $H=S-u(z^{-1}-z)$. The remainder is analytic inside and continuous on the circle. Its boundary real part is positive on $2\cos t>A$ and zero on the complement. Indeed the square-root ratio squared is $(\zeta-A)/(\zeta+2)$, and its sign on the occupied arc is fixed at $z=1$. The subtracted kernel is pure imaginary on the boundary away from its pole. The Poisson formula now gives the arc measure plus mass $\alpha$ at $-1$, of total mass $H(0)=1$. The arc density is integrable, so its moments tend to zero.

The defect series is $-\alpha^2/(\zeta+2)=-\alpha^2z/(1+z)^2$. Its coefficients are $d_k=(-1)^k k\alpha^2$, with $s=0$. The first moment moves by $b_0h+3uh^2/4$ in absolute value. This is order $\alpha$. For $\beta=2,\ h=1/8$, the formulas give $D=99/64,\ A=1/4,\ \alpha=3/32,\ W_1=157/256$. The exact program found positive leading minors through 22. At the same $W_1$ with zero defects the first failing order was 5. For any fixed head of length $K$, the defect is $K\alpha^2$. This excludes a linear modulus on these positive measures. It gives a **lower** obstruction on the worst error. A matching square-root upper bound in line 162 is GUESSED. For the rate form at line 176, choose $\ell_1$ proportional to $\log(1/\alpha)$ with a large enough constant to make the length tail $o(\alpha)$. Then $(\ell_1\alpha^2)^\theta=o(\alpha)$ if $\theta>1/2$.

**(PS′) as a 4D hypothesis. HOLDS as a formulation, truth open.** It tests every tracial state, including states with arbitrary boundary data. Exact uniqueness implies the local test by the compactness argument in row 1719. Extend missing link generators by identities, translate a failing short loop to the origin, and take a subsequential tracial limit. The collar exhausts every fixed equation, including (C). Conversely, local stability at every tolerance forces two full-lattice solutions to agree on every short loop. This qualitative reformulation gives no 4D rate.

## 4. Does (PS′) feed Lemma I? (lines 186–197)

**HOLDS — PROVED as an implication, with the printed constants.** Take $0<\delta,\epsilon\le1,\ \ell_1\ge\ell_0\ge1$. Write $q=\delta/4,\ M=8(3L+3)^4 8^{\ell_1}$. Use row 1717's **displayed** threshold
$$
N_I^2(q)={2\over q}\left[\ell_1+
{192M^2\ell_1(\ell_1+6\beta)\over q\epsilon}\right].
$$
Fix the exterior of $\Delta^+$ and a signed real or imaginary component $F_j$ of a target loop. List four signed components of every word through length $\ell_1$ in the closure. Pad the source count to $M$ if needed. The choice of good source may depend on $j$.

1. In the sourced edge identity a source occurrence gives a joined trace and a trace product. Both have modulus at most one. Summing over passages and dividing by $n_e(l)$ costs at most $2\eta_e$, with $\eta_e=\sum_h|J_h|n_e(l_h)$. The split covariances cost at most $\ell_1v$, the plaquette products $6\beta v$, and the finite-rank term $\ell_1/N^2$. Here $v$ is the largest complex variance of a listed trace. These are precisely the rows needed for (P). See row 1708, lines 58–64, and row 1717, lines 197–200.
2. Put $\lambda=q/(12\ell_1)=\delta/(48\ell_1)$, $\lambda_1=\lambda\epsilon/(4M)$. Integrating the diagonal pressure Hessian on $2\lambda e_j+[0,\lambda_1]^M$ gives a point $J'$ with $v\le16M^2/(\lambda\epsilon N^2)$ (row 1717, Lemma F). The listed real variances include both components. At this point $\eta_e\le3\lambda\ell_1=\delta/16$ for every edge. By the threshold $N_I(q)$, the original $F$-defect is at most $q$.
3. Apply the sourced centre bound from §1. Since $|t_h|\le n_e(l_h)\le\ell_1$, we have $\sum_h|J'_h|t_h^2\le\ell_1\eta_e$. The unsourced expression $|\beta\sum\Im w_{J'}(p)|$ is at most $\eta_e+\pi(6\beta+\ell_1\eta_e)/N$. For $N\ge8\pi(6\beta+\ell_1)/\delta$ this is at most $3\delta/16<q$. Row 1722's extra cutoff $N^2\ge64\pi^2\beta/\delta$ is harmless. The discarded SU product term has modulus at most this centre defect, since $|w_{J'}(l)t_e(l)/n_e(l)|\le1$. The $F_0$-defect is at most $2q$. The normalized matrix trace integrated against the tilted law is tracial. Thus both tests of (PS′) apply and $E_{J'}F_j\le W_j+\epsilon$.
4. Row 1717's secant bound (Lemma C) costs $2M\lambda_1/\lambda=\epsilon/2$ at $\lambda e_j$. Convexity gives the same upper bound throughout the segment from zero. Integrate the derivative, then use Chernoff at $3\epsilon$. Its exponent is $(3/2)\lambda\epsilon N^2=\delta\epsilon N^2/(32\ell_1)$. The four signs and $n=2(L+1)^4 8^{\ell_0}$ possible words give the stated $p=4n\exp[-\delta\epsilon N^2/(32\ell_1)]$, at modulus threshold $3\sqrt2\epsilon$. If $N^2\ge64\ell_1\log(4n)/(\delta\epsilon)$, then $p\le e^{-cN^2}$ with $c=\delta\epsilon/(64\ell_1)$. Conditioning on the exterior of each collar in turn gives $p^k$ for $k$ separated bad cubes (row 1717, Lemma D).

The U($N$) version uses the exact **sourced** identity in step 3. The unsourced expression at $J'$ can be as large as $\eta_e$. A bound on values at each source suffices here. This proof never differentiates the centre error.

## 5. The floor and Theorem T (lines 199–214)

**Corollary T′(a,b). HOLDS — PROVED as an implication.** Let $X=\mathrm{tr}\,U_l$, $\mathcal B$ be the exterior of $\Delta^+$, and $b_N=3\sqrt2\epsilon+2p$. The event bound gives $|E[X\mid\mathcal B]-W_\beta(l)|\le b_N$ for every admissible exterior: on the bad event $|X-W_\beta(l)|\le2$. The Wilson conditional density has the same interior plaquettes as the fixed-boundary law. Averaging proves (a) in larger volumes. For bounded exterior $G$, subtract $EX$ from the conditional mean and integrate against $G$ (or $\overline G$ for sesquilinear covariance). This gives $2b_N\|G\|_\infty$, as claimed.

Line 213 **HOLDS AFTER CORRECTION**. For each accuracy first choose its collar and tests, then take rank sufficiently large. Exact uniqueness therefore yields boundary-independent planar means along volumes with the loop's distance to the exterior tending to infinity. A loop next to a fixed exterior lies outside this conclusion. For a rate one must choose $\delta,\ell_1,\epsilon$ as functions of $L$ and keep $p$ small. In particular $N_I$ contains $M\sqrt{\ell_1(\ell_1+6\beta)}/(\delta\sqrt\epsilon)$ up to constant factors. The shorthand rank at line 213 drops the last factors. For example, if the stated rate form holds with fixed constants, choose $\delta=e^{-mL/\theta}$, $\ell_1\ge\ell_0+mL/\log a$ and $\epsilon=3\kappa e^{-mL}$ for large $L$. Impose all rank cutoffs and $p\le e^{-mL}$. This gives an explicit $O(e^{-mL})$ floor at each such scale. At fixed rank the admissible range of $L$ is finite.

**“Theorem T step 3 fails in a weak phase.” HOLDS AFTER CORRECTION.** In the weak **twin** the original all-bounded lower bound fails. Row 1721, §4, already gives an exact bounded even kernel. The atom family above also approaches the master field on every fixed good list. Its first-loop error can exceed $\alpha$ (at $\beta=2$ the limiting ratio is $\sqrt2$). Use a tolerance above the actual moment errors. At each fixed row the quadratic remainder in the difference of the two fields is $O_k(\alpha^2)$. The finite-head obstruction therefore persists even on positive approximate solutions. For a fixed exponential weight $B^{-k}$, $B>1$, choose $B^{-1}<r<1$. The analytic formula in §3 on $|z|=r$ gives $|\Delta W_k|\le C_r\alpha r^{-k}$ by Cauchy's bound. The weighted convolution remainder is at most $C_r^2\alpha^2\sup_k k(Br)^{-k}$. The weighted defect has the same order, while the first-loop error is of order $\alpha$.

The asserted 4D failure **FAILS as an inference**. The one-square twin supplies neither the six-plaquette residual vector nor a sourced Wilson response on a good 4D region. It disproves an unrestricted dimension-independent inverse that must apply to this twin. It does not disprove Theorem T conditional on its own (PS), or a restricted inverse on physical responses. At finite rank the event of an eigenvalue exactly at $-1$ has Wilson probability zero; a macroscopic atom also has infinite logarithmic self-energy. A price $\exp(-c\alpha N^2)$ for a **neighbourhood** needs a neighbourhood size and a separate estimate. The good-source argument replaces the concentration step only. The cutoff equation, response to an insertion, and expansion across good regions remain obligations of a floor-free proof (row 1715, §6).

## 6. What (RESP) would estimate (lines 215–227)

**HOLDS AFTER CORRECTION as an open hypothesis for a differentiable planar family.** Fix a source word $h$, a phase $|c|=1$, and the tilt $\lambda N^2\Re(c\,\mathrm{tr}\,U_h)$. At fixed $N,\Lambda,b$, differentiation under the integral gives
$$
w_N'(l;0)=N^2\operatorname{Cov}_N(\mathrm{tr}\,U_l,\Re(c\,\mathrm{tr}\,U_h)).
$$
For the next equation, assume a planar family $W_\lambda$ near zero that satisfies the exact **sourced, factorized** equations and is differentiable there. Write $\chi=\partial_\lambda W_\lambda|_0$, $W=W_0$. At a passage $x$ of $l$, let $A_x$ be the loop read from the generator insertion. Define $B_y$ likewise for a passage $y$ of $h$ at the same edge. The signs $\epsilon_x,\epsilon_y$ record orientation. The two rows are
$$
\begin{split}
\chi(l)-DF_0^e(W)\chi(l)
 &=\frac{1}{2n_e(l)}\sum_{x,y}\epsilon_x\epsilon_y
   [\bar c\,W(A_xB_y^{-1})-c\,W(A_xB_y)],\\
\beta\sum_{p\ni e}\Im\chi(p)&=-t_e(h)\Im(cW(h)).
\end{split}
$$
Indeed the SU trace-product term of the sourced equation is proportional to $t_e(l)W_\lambda(l)$ times the **total** sourced centre row. That row vanishes before differentiation. The remaining joined traces follow from row 1708, eq. (4), applied to each pair. The source is supported on the edges of $h$. There are $n_e(l)n_e(h)$ pairs, so the bound on total coefficients is $n_e(h)$. Line 220's extra division by $n_e(l)$ **FAILS**. For example take $l=h=p^k,\ c=1$ in the even twin. The row is $k(1-W_{2k})/2$, which exceeds one for large $k$ since the arc density is integrable. Also the second row can have zero forcing, even on $h$.

A decay hypothesis can now specify $m>0,\kappa<\infty$, loop factors $C(l),C(h)$ uniform for translates, and the requirements on the exterior if present. It bounds each compatible Hermitian tracial response, with $\chi(1)=0$, continuous in the $C^*$-seminorm of $W$, by $\kappa C(l)C(h)e^{-m\,\mathrm{dist}(l,h)}$. A bound on all solutions allows an empty solution set. Application requires existence and membership for the physical derivative. In the weak twin there is a direct injectivity check on this class. A homogeneous solution has $\Im\chi_1=0$. Differentiating the quadratic with zero source gives
$$
\sum_{k\ge1}\chi_k z^k={u\chi_1\over S}
 ={\chi_1 z\over(1+z)\sqrt{1-2xz+z^2}},\qquad x=1-2/\beta .
$$
A continuous Hermitian functional on the spectral arc is a finite signed measure there. Its moment transform is analytic near $-1$, since the arc misses $-1$. The displayed pole forces $\chi_1=0$, hence all coefficients vanish. This proves injectivity. It gives neither a bounded right inverse nor a 4D spatial estimate.

**Identification with the planar limit of $N^2\mathrm{Cov}$ — FAILS on the stated inputs.** An $O(N^{-1})$ error uniform on real source values need not have a small derivative at zero. The functions $N^{-1}\sin(N\lambda)$ have derivative one there. Row 1730, §2.2 and §3.1 (CITED), gives the finite-rank centre defect. In its odd-source twin the proposed second row would require $\beta N^2 E[(\Im\,\mathrm{tr}\,V)^2]=E\Re\,\mathrm{tr}\,V$. At rank two the left side vanishes. The right side is positive for $\beta>0$, since the Haar mean is zero and its derivative in $\beta$ is a positive variance times $N^2$. Row 1730 also distinguishes fixed-rank weak coupling from the open fixed-$\beta$, large-rank question. Neither fixed-rank example answers that limit. One needs convergence of the derivatives, or a separate estimate on the differentiated defect. Short-loop (LD) at fixed accuracy does not bound the norm of the scaled derivative on the arc algebra. A single outlying eigenvalue can change every normalized power trace by at most $2/N$. Its proposed cost and the proposed Coulomb behaviour remain GUESSED. Uniform finite-rank clustering would require further control beyond this planar response.

## 7. Choice of action (lines 229–247)

**Wilson metastability. HOLDS AFTER CORRECTION as a conditional obstruction.** Suppose two restrictions have limits that factorize, satisfy the same loop and centre equations, and differ on a fixed loop. Restrictions of these limits to a ball violate (PS′) at a sufficiently small tolerance. Long-lived phases in simulations alone do not supply those hypotheses. For a restriction to $E$, integration by parts has a boundary term. For a centre rotation, the exponential change-of-variables average under the restriction is $\mu(\tau E)/\mu(E)$. The Jensen proof in §1 needs both signs, for example $\log[\mu(\tau^{\pm1}E)/\mu(E)]=o(N)$. Small **absolute** boundary probability can be large relative to a rare basin. Separation on a short loop and concentration within each basin also need proof. The 4D window, its endpoints and a third unstable solution at each coupling are GUESSED here. A failed certificate does not locate a spinodal. Keeping Wilson at a specified coupling is a choice of target.

**Lemma M. HOLDS at the equation level; the real-coupling interpretation HOLDS AFTER CORRECTION.** For one plaquette write $T=\mathrm{Tr}\,U_p$. Differentiate $N\beta\Re T+\gamma T\overline T$. The coefficients of $\mathrm{Tr}(T_aU_p)$ and $-\mathrm{Tr}(T_aU_p^{-1})$ are $N(\beta+2\gamma\,\mathrm{tr}\,U_p^{-1})/2$ and $N(\beta+2\gamma\,\mathrm{tr}\,U_p)/2$. This gives the two conjugate deformation coefficients in line 237 after factorization, with division by $n_e(l)$ in the normalized map. The trace-projection terms from the two $\gamma$ factors cancel even before expectation. The mixed part is invariant under a centre rotation of a link. Thus Lemma Z remains valid for $\beta>0$. A complex $W(p)$ requires **two conjugate** coefficients. One real local coupling requires real plaquette values. One scalar $\beta'$ for all plaquettes also requires common plaquette means. The result is a self-consistency equation for Wilson *solutions*. Identifying a selected Gibbs branch or comparing free energies requires more.

**Mixed twin and bulk claim. HOLDS AFTER CORRECTION.** With (C), $\beta>0$ makes $W_1$ real. Write $B=\beta'$, $w(B)=B/2$ on $0\le B\le1$, and $w(B)=1-1/(2B)$ for $B\ge1$. Extend $w$ oddly by $V\mapsto -V$ in the planar moment system. At $B=0$ the recursion selects Haar moments. Then
$$
\beta=f(B)=B-2\gamma w(B).
$$
For $\gamma\le0$, $f$ is strictly increasing onto $\mathbb R$, so the twin with (C) has one solution. For $\gamma>1$, $f(B)=(1-\gamma)B\le0$ on $[0,1]$, and $f(B)=B-2\gamma+\gamma/B$ on $[1,\infty)$. Its minimum there is $2\sqrt\gamma-2\gamma<0$. Thus for **every positive bare** $\beta$ there is exactly one positive $B$. On the full signed continuation, $0<\beta<2\gamma-2\sqrt\gamma$ also has negative effective roots. These are positive-type measures with negative $W_1$. They violate the additional unsourced Jensen sign $W_1\ge0$ of the mixed Wilson twin. At $\gamma=2,\beta=1$, for instance, $B=-1,-2$ and $B=(5+\sqrt{17})/2$ solve the scalar equation. Only the last passes the Jensen sign. Multiple stationary solutions do not establish an equilibrium first-order transition.

In 4D, **if** a full branch is parametrized by a single real plaquette value $w$, its slope becomes $d\beta/dw=dB/dw+2|\gamma|$ for $\gamma<0$. The stated slope condition removes a fold on that branch. It says nothing about other branches, phase selection, or a transfer gap. Removal of a 4D bulk transition is GUESSED. For reflection through sites the plaquette weight factors between the two halves conditional on the common slice, with a positive slice weight. For reflection-symmetric geometry and data this gives a squared conditional amplitude. Positivity of a one-step transfer operator at $\gamma<0$ is a separate open input here. Neither choice transfers this large-rank calculation to the SU(2) Wilson target.

## 8. Certificate proposal and ladder update (lines 249–300)

**HOLDS AFTER CORRECTION as a proposed sufficient test.** A verified upper and lower bound over a relaxation that contains **every** admissible tracial tuple would bound each short component. Leave room for both components in the complex error. Allow semidefinite Gram matrices, including singular ones. A relaxed split product must contain each true product. Enclose any nonrational input constants. A dual proof must apply weak duality with the stated errors and multiplier norms. One such proof covers only its stated accuracy and ball.

Adding Z2 as a constraint narrows the feasible set. Its Jensen proof covers Wilson means. (PS′) quantifies over all tracial solutions of (P),(C), including approximate ones. No argument here derives Z2 for that entire class. A certificate using Z2 alone as an extra filter therefore cannot yet certify (PS′). There is a narrower consumer. For the tilted Wilson mean, the same conditional substitution as in Z2 changes each affected source observable by at most two. Thus $\beta\sum_p\Re[w_{J'}(Cp)-w_{J'}(p)]\le2\sum_{j:n_e(l_j)>0}|J'_j|\le2\eta_e$. A certificate allowing this slack, with the other bounds of §4, could serve Lemma I′ directly. None has been supplied.

**The claimed length-16 enclosure FAILS as a certified bound.** Rejecting dyadic points does not exclude the intervening intervals. At $\beta=9/10,\ K=16$ the printed rejected offsets have magnitude $2^{-13}$. My exact test also accepted both offsets $\pm2^{-14}$ there. All 17 leading minors were positive. Each nonconstant moment then has modulus strictly below one by its two-by-two Gram minor. Continuity indicates a feasible neighbourhood of those points by continuity. At $K=24$ the order-18 minor rejected both. The reported weak-coupling test at $\beta=2,\ K=16$ rejected both offsets $\pm2^{-14}$. The displayed finite grid tests are guides, including those that passed. The qualitative all-tolerance result in §3 stands by compactness. The guesses on free entropy and on a 4D winding family supply no new proof.

The independent symbolic check set $t=\tan(\phi/2)$ and compared the two quartics in §2 over the rational-function field in $t,\beta$ with $i^2=-1$. All five coefficient differences simplified exactly to zero. The decimal diagnostics in lines 104–119 also matched the rounding shown. The exact scripts and logs are in scratch directory `/tmp/sa-gap-largen-ps7-fable-check-astra62.93dWkY` (files `twin.py`, `pivots.py`, `grid.py`, `family_identity.py` and their corresponding logs). SymPy and CPython provided cross-checks only. No Lean computation is claimed.

**Ladder disposition.** PS7a and the positive twin results of PS7/PS7b/PS7c hold with the qualifications above. For PS6, keep the implication to large deviations and the exterior covariance floor. For PS8, a certificate must cover the claimed class. For PS9, specify which derivative it bounds. For PS10, keep the equation-level mixed-action result and leave phase selection open.

RESULT: (C), the exact weak winding family, twin (PS′) in both phases, Lemma I′ and the conditional floor HOLD. The winding family refutes twin (GPU) and Corollary U’s twin uniqueness premise. Corollary U survives. The unrestricted weak-twin inverse fails. Its 4D counterpart, the physical scaled response, the metastability window and a fixed-rank gap remain open.
