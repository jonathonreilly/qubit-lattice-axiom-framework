# NR294. Noisy observations at the rough Wilson sites

30 December 2026 UTC. Working argument on [RP294 §§1–3](attack294.md) and [AE293 §§1–2](adaptive293.md), same lineage. [Finite checks](noisy294.py). No empirical inputs.

## 1. Releasing every selected spin

Use the ordinary stationary isotropic SU(2) Wilson path, normalization, separated spatial columns $D$ and exterior flags of RP294. Work at fixed finite side $s\ge8$ and sufficiently large $\beta$, with stationary time first. At each flagged site with spin $x$ observe a unit quaternion $w$ of density
$$
                 \frac{\exp(9\beta\, w\cdot x)}
                       {\int\exp(9\beta\,z\cdot x)\,dz}
$$
against probability Haar. Take these observations independently given the actual path. Only $w$ is revealed, keeping its generating randomness private. The denominator is independent of $x$. Integration of the added observations returns exactly the original path law, with both spatial halves, temporal links and the true Perron normalization. The frequency of observations is unchanged from RP294 §3.

Let $C$ be prediction onto the full exterior and these observations, compressed to the original path by averaging out the observations on return. In form order
$$
 E_D\le C\le S_D,\qquad
 \boxed{\quad \langle g_h,(I-C)g_h\rangle
        \le \frac{2e(u)}{h(1-\rho_*)},\qquad \rho_*=\sqrt{19/20}.\quad}       \tag{1}
$$
Here $E_D,S_D$ are the whole exterior and exact-pin projections, $g_h=h^{-1}\sum_{t=0}^{h-1}u(X_t)$ and $e(u)=\langle u,(1-P)u\rangle$ as in RP294. The form order follows by conditioning first on the exterior and exact pins, then adding independent observation randomness. The upper in (1) needs a separate argument. Each finite collection of selected spins has full conditional support, even at flagged sites. The operation uses private information on the flagged sites, unlike erasure of entire columns.

At fixed record the conditional chains have the same bonds and field $f_i+9w_i$ at flagged sites, $f_i$ elsewhere, in transported frames. This follows from the finite-interval specification with pins since the flags are exterior-measurable. At fixed cutoff positive bond kernels forget distant pins uniformly by the finite cross-ratio argument of IC106 §2. Hence the infinite conditional law is the product of the indicated chains. No assumption of independent exterior data is involved.

## 2. A uniform conditional contraction

Use the two-parity construction of RP294 §2 first on any finite interval with arbitrary end pins, updating **all** spins inside. The local differentiation estimate RP294 (4) still holds uniformly for the enlarged range of conditional field lengths $31/20\le r\le15$. Its polar quantile proof only uses the positive lower bound and compact upper bound. At a flagged site $r\ge9-4-2=3$. Thus the first-stage root mean square speed per moving neighbor is at most $1/3+o(1)$ there, and $20/31+o(1)$ elsewhere.

At an unflagged second-stage site let $q$ count unflagged free neighbors. Except with probability $O(e^{-c\beta})$, each such first-stage output has component at least $-2/5$ along the current unit field by the chord condition and RP294 §2. All other neighbors have component at least $-1$. Thus the second-stage magnitude is at least
$$
        (r_0,r_1,r_2)=(31/20,43/20,11/4)
$$
according to $q$. As in RP294 use Cauchy against the first-stage second moment on the exception, where the unconditional lower $31/20$ still applies. Counting at most two moving inputs per first-stage site, the row sum of expected speed bounds for the two updates is at most
$$
    \frac{2}{r_q}\left(\frac{20q}{31}+\frac{2-q}{3}\right)+o(1)
        \le \frac{320}{341}+o(1).
$$
For a flagged second-stage site it is at most $80/93+o(1)$. All constants are independent of pins and interval length. For large $\beta$ these bounds are below $19/20$. As in RP294, integrate along geodesics changing one coordinate. The sum of separate Lipschitz constants contracts by $19/20$. Oscillation decay and the spectral theorem for the positive two-update operator on its first parity give centered norm at most $19/20$. Thus the maximal correlation of the two parity records is at most $\rho_*$. Pass to the infinite chain first for bounded continuous cylinder tests by pin forgetting and then by density. The same bound holds for finite products of columns by the same proof.

Given the noisy record the two projections additionally retaining one parity therefore satisfy the conditional sum bound of RP294 §3. Given either parity, different released times are independent. The next row is available as a predictor for each released reading. Its unconditional squared error is $2e(u)$, and each time is released for just one of the two choices. Integration proves (1). In particular the $O(M^2)$ schedule comparison of RP294 §4 applies to these operations on a common segment. No fixed spatial or temporal subset of the selected column is forced to stay unchanged.

## 3. How much a noisy update moves at an arbitrary input

Let $B_0,B_1$ retain only the exterior and one of the two private parities on the original path, with no extra observation. As forms on path space,
$$
 \frac{(I-B_0)+(I-B_1)}{2(1+27\pi^2\beta)}
       \le I-C\le\frac{(I-B_0)+(I-B_1)}{1-\rho_*}.                 \tag{2}
$$
For the upper, apply the same two-projection bound as in §2 and discard noisy data from the two parity records on its right, which can only increase the losses.

For the lower, further reveal one parity. Given it and the exterior, the other spins are independent spheres with exponential linear tilts. Every such law $\mu$ satisfies
$\operatorname{Var}_\mu g\le\pi^2 E_\mu|\nabla g|^2$
for smooth $g$. Indeed the polar density $p(\theta)$ proportional to $\sin^2\theta\, e^{r\cos\theta}$, $r\ge0$, increases to one mode and decreases thereafter, by the sign of $2\cos\theta-r\sin^2\theta$. On each ray compare with the value at that mode. Cauchy along the arc and $p(t)\ge p(\theta)$ between the mode and $\theta$ bound the mean squared difference by $\pi^2 E|\partial_\theta g|^2$. This also bounds the variance of the mean over perpendicular directions by Jensen. The perpendicular unit is uniform on $S^2$. For its conditional variance apply Cauchy on the shortest geodesic between two independent uniform directions. Each fixed fractional position is uniform by rotations, and the speed is at most $\pi$. This costs at most $\pi^2$ times the mean squared directional gradient. The two gradient squares sum to at most the squared sphere gradient because $\sin\theta\le1$.

At a marked site put $g(x)=E[F(w)\mid x]$. Differentiating in a unit tangent direction $v$ gives $9\beta\operatorname{Cov}(v\cdot w,F\mid x)$. Since $E[|w-x|^2\mid x]\le3/(9\beta)$ by the polar mean bound, taking the supremum over $v$ gives
$$
 \operatorname{Var} g(x)\le27\pi^2\beta\,E\operatorname{Var}(F(w)\mid x).
$$
Bounded tests suffice by density. Total variance and adjunction show that the squared centered prediction norm from $x$ to $w$ is at most $1-1/(1+27\pi^2\beta)$. It is zero for an unobserved spin. Tensorize by expanding into constants and centered factors, first on finite sets, then by density. Integrate over the retained parity and exterior. The additional parity only lowered the original noisy loss. Averaging over the two choices proves (2). In particular the rough spins cannot stay exactly fixed under the noisy update. This argument still pays a coupling factor.

## 4. Finite records, including under rare tilts

For a fixed record write $K_d(a,b)$ for the integral of a single chain bridge between pins $a,b$ at distance $d\ge2$ with the intermediate fields fixed. Along unit speed geodesics in the pins,
$$
 |\partial_a\partial_b\log K_d|
 =\beta^2|\operatorname{Cov}(a'\cdot x_1,b'\cdot x_{d-1})|
 \le \frac{1200}{31}\beta\rho_*^{d-2}.                            \tag{3}
$$
Differentiate the finite integral. As in RP294 (5), the variance of each unit directional reading is at most $20$ times its mean variance given the opposite parity, hence at most $20\cdot3/(\beta\cdot31/20)$ by the polar bound. Use this also when $d=2$. Otherwise apply the parity estimate to each neighboring bond in this fixed-pin bridge and compose along the chain by conditional independence. The diameter $\pi$ gives a further factor $\pi^2$ for the log cross ratio.

For a common segment $I=[0,M-1]$ use the Hilbert space of AE293 §1. Denote the compression of $C$ by $C_\infty$. Keep the exterior on $I$ and read enough exterior fields, rails, flags and noisy values to specify each bridge out to pins at $-d,M-1+d$, excluding the private pins themselves. A neighboring layer of exterior fields suffices to decide a flag. Write $C_d$ for the compressed prediction on this finite record. For different choices of pins the normalized segment densities of each column have pointwise ratios between $e^{-\omega_d}$ and $e^{\omega_d}$ where
$$
             \omega_d=(2400/31)\pi^2\beta\rho_*^{d-2}.
$$
Indeed the interior factors cancel, each incoming message contributes at most one log cross ratio to the oscillation, and normalization places zero between the extreme log ratios. The same comparison holds for all mixtures over the pins. With $n=|D|$, products give $n\omega_d$ in place of $\omega_d$, also for dependent mixtures. Thus
$$
 0\le C_\infty-C_d\le (e^{n\omega_d}-1)^2 (I-C_\infty).              \tag{4}
$$
For any segment test subtract its full-record conditional mean. The difference of the two conditional means is bounded by $e^{n\omega_d}-1$ times the full-record conditional standard deviation by Cauchy against the density ratio. Square and integrate, using nested prediction on the enlarged path. This proves (4) without bounding the test or dividing by its variance. For tolerance $1/a$, $a\ge1$, choose $d$ so $n\omega_d\le\log(1+a^{-1/2})$.

Alternatively use the increasing lower envelopes of AE293 §2 on the modified chains, with $a$ independent simulation seeds per column for integer $a\ge1$. The lower density mass at depth $d$ is at least $e^{-\omega_d}$ by the ratio bound, so each column's maximum query depth has tail at most $\min(1,a\omega_d)$ at $d\ge2$, apart from the neighboring exterior layer. This estimate is uniform even after tilting the full record, with fresh simulation seeds. The projected comparison of AE293 (1) follows by the same conditional iid argument given the full noisy record, keeping the observation coins private. For either construction AE293 (3) compares entire products at relative cost independent of their length. These form comparisons refer to the original stationary law.

A warning about dropping the factor $n$ in a general mixture comparison. Let one fair label choose either $\operatorname{Bernoulli}(3/5)$ or $\operatorname{Bernoulli}(2/5)$ at every site, independently given that label. The single-site density ratio is at most $3/2$. On strict majority the between-label variance divided by the mean within-label variance is below $(3/2-1)^2$ at eight sites but exceeds it at eleven, by the exact binomial sums in the checks. This does not preclude an improvement using Wilson structure.


### A square-root volume cost even for correlated hidden pins

The exponent $n\omega_d$ can be reduced in this form estimate. For each column the chi-squared divergence between *any two* normalized segment laws with fixed end pins is at most $(e^{\omega_d}-1)^2$ by the density ratio. For products the second moment of the density ratio multiplies. For two arbitrary mixtures of these products, couple their pin vectors in any way and apply pointwise Cauchy
$
   \frac{(E p-E q)^2}{E q}\le E\frac{(p-q)^2}{q}
$
to their component densities. Thus even when the missing continuation correlates the columns, in (4) one may replace the right coefficient by
$
                  \left(1+(e^{\omega_d}-1)^2\right)^n-1 .              \tag{5}
$
Use this direction with the finite record law in the numerator of the density ratio and the full record law in the denominator, and repeat the centered Cauchy step. It suffices that $\omega_d\le 1/\sqrt{8na}$ for form tolerance $1/a$, $a\ge1$, since $e^x-1\le2x$ on $[0,1/2]$ and $e^{1/(2a)}-1\le1/a$. In particular one can halve the leading coefficient of $\log n$ in this deterministic depth bound. The adaptive alternative still controls a separate mean per site.

The scale in (5) cannot be removed in the general mixture calculation. A fair sign choosing independent bits with success probabilities $1/2\pm u$, $0<u\le1/4$, gives per-site log ratio $\log((1+2u)/(1-2u))\asymp u$. For their sum, the ratio of between-sign to mean within-sign variance is exactly $n u^2/(1/4-u^2)$. At $u=c/\sqrt n$ this tends to $4c^2$. This is a test of the finite-record argument, not a Wilson lower.

**Decision.** Test the lower at $k=O(M^2)$ with this finite noisy record. For comparison, on the fixed-noise gapped Gaussian field of [CR294](critic294.md) with no flags the count is sufficient, while a collapsing energy defeats it. Full conditional support at each cutoff does not imply a uniform loss. A redundant signal in the exterior still survives the individual operation. Neither the uniform Wilson lower nor the nontrivial total match, simple vacuum or physical spectral edge follows here.

## 5. Removing the coupling factor at a measured exceptional cost

The lower in (2) can be sharpened on the original path. Let $F$ be a test on a finite segment, $L_j$ deterministic bounds on its oscillation on changing the one spacetime link $j$ of a selected column, zero outside the segment. For $\beta\ge1$ sufficiently large, with absolute $c>0$,
$$
 \boxed{\ \langle F,(I-C)F\rangle\ \ge\
 c\left[\sum_{a=0,1}\langle F,(I-B_a)F\rangle
 - \beta^{12}e^{-11(\beta-1)/2}\sum_j L_j^2\right].\ }               \tag{6}
$$
This also holds for the compressed finite operators in §4 since discarding observations only increases the loss. On [UV235](outside235.md), $\beta/\log m\to11/(3\pi^2)$, the coefficient of the error is $m^{-121/(6\pi^2)+o(1)}=o(m^{-2})$. Thus for $\sum L_j^2\le m^{o(1)}$ the error remains negligible even after multiplying by $O(m^2)$. For $F=g_h$ the sum is at most $1/h$ times the corresponding sum on $u$. This is a bound on forms on the same input. Products of operators are not ordered by (6).

**Sharper one-spin inequality.** For the exponential tilt of §3 with parameter $r\ge1$,
$$
                    \operatorname{Var} g\le (K/r) E|\nabla g|^2
$$
with absolute $K$. Under the polar density $p$ split at $a=1/\sqrt r$. For $0<\theta\le a$, $\int_0^\theta p\le e^{1/2} a p(\theta)$ by monotonicity of sine and $r(1-\cos a)\le1/2$. For $a\le\theta<\pi$,
$$
 \frac{\int_\theta^\pi p(t)\,dt}{p(\theta)}
 \le\int_0^\infty (1+\sqrt r\,u)^2 e^{-2r u^2/\pi^2}\,du=K_0/\sqrt r.
$$
Indeed $\sin t/\sin\theta\le t/\theta$ for $t\ge\theta$, and $\cos\theta-\cos t\ge 1-\cos(t-\theta)\ge2(t-\theta)^2/\pi^2$. Along a ray integrate the derivative of $(g(\theta)-g(a))^2$ from $a$ and use these two cumulative bounds after exchanging integrals. The result is at most $2\max(e^{1/2},K_0)E[|g-g(a)|\,|\partial_\theta g|]/\sqrt r$ in the radial expectation, giving the radial variance bound by Cauchy. For the variance in perpendicular direction of the radial mean use the uniform sphere bound of §3 and
$$
 |\nabla_\omega E_\theta g|^2\le
 E_\theta\sin^2\theta\ E_\theta\frac{|\nabla_\omega g|^2}{\sin^2\theta},
 \qquad E_\theta\sin^2\theta\le 3/r.
$$
Total variance proves the assertion. This proof uses the product of the polar law and uniform perpendicular direction.

**Apply before summing over the released parity.** Condition as in §3. At each released site $j$ the conditional parameter has length $r=\beta |b_j|$ with $b_j$ the sum of all six staples in a common frame, known from the retained data. If $|b_j|\ge1/2$, the derivative estimate of §3 now bounds the squared centered channel norm by $54K/(1+54K)$ or less. On the conditional product expand in orthogonal centered components. Each component involving at least one such site loses a fixed fraction, since the observation channels tensorize. The sum of squared norms of the other nonconstant components is at most the sum of the single-site conditional variance costs over sites with $|b_j|<1/2$, by counting each component at least once. This is at most $\sum_{j:\,|b_j|<1/2}L_j^2$.

At any such site the six incident positive faces have total action $\beta(6-b_j\cdot x_j)>11\beta/2$ regardless of its value. All contain one axis. [TM138 (1)](tails138.md) at $1-1/\beta$ gives the claimed six-face probability bound. Integrate and average over parities, absorbing the factor two in $c$. This proves (6). No extra support-volume bound or independence of these events is used.

**Remaining test.** Estimate the actual losses on averaged surviving predictions under independent parity redraws. For (6) to help there, control the sensitivity cost on those inputs or bound the conditional variance on the small-resultant sites directly. A rare normalized direction can violate the stated small-error regime. The comparison gives no physical lower by itself.
