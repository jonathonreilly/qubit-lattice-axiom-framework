# IT102. Removing one reading by integrating its two Wilson links

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-family working argument. No independent verification, framework premise or empirical input.

Use [SD101](locality101.md) and [ES100 §5](entropy100.md) on the ordinary four-dimensional isotropic Wilson SU(2) torus with probability Haar, plaquette half trace, fixed $0<\beta<\infty$, even $s\ge8$, $V=s^3$, $N=3V$, even $B=2d\ge16$. Write $h_b=\log\operatorname{Tr}(T/\|T\|)^b$, $l=\lfloor d/2\rfloor$, $q=6(h_l-h_B)/(d-2-l)$. Put $Y=Z/\sqrt\beta=\sqrt\beta H+N_0$ for the opposite reading, $H=X+Y_{\rm arm}$ in the common frame and $N_0$ standard Gaussian. Keep the starting path $U_w=wA+W_w$, $G=U_\beta$. Retain each opposite link independently with probability $1-p$, independently of everything else. Write $R$ for the retained set, $M=(R,Y_R)$ and $F(p)=I(G;Y\mid U_u,M)$ at $0\le u\le\beta$. All logarithms in the probabilistic argument are natural.

## Result and remaining test

There is a vector $D$ of **bounded local functions**, one per retained link, defined below. Set
$$
 K_w=\operatorname{Cov}(D\mid U_w,M),\qquad
 J_T=\int_0^1\!\int_u^\beta E\sum_{\lambda_i(K_w)>T}\lambda_i(K_w)^2\,dw\,dp.
$$
For $0\le a<b\le p_0<1$, $T\ge1$, with constants depending only on $\beta,p_0$,
$$
 \begin{aligned}
 J_0&\le C V,\\
 F(b)-F(a)&\le C T\int_a^b(F(p)+q)\,dp+C\sqrt{(b-a)VJ_T}.
 \end{aligned} \tag{1}
$$
In particular at each fixed coupling, along arbitrarily small fixed $u>0$, it suffices to find $T_j\ge1$ such that
$$
 \sum_{j\ge1}\frac1{T_j}=\infty,\qquad
 \limsup_{B\to\infty}\limsup_{s\to\infty}J_{T_j}/V\le C16^{-j}.            \tag{2}
$$
For example $C\exp[-cT/\log(e+T)]$ for the limiting upper tail suffices by taking $T_j=C'j\log(e+j)$ with $C'$ sufficiently large. To prove the criterion, pass to a diagonal sequence approaching the iterated upper limit of $F(p_0)/V$ and respecting each of the countably many upper bounds eventually up to a vanishing error. Here $q/V\to0$ by ES100 §4. Since $0\le F'(p)\le2\beta N$ by the single-channel bound below, a subsequence gives a uniform limit $f$ of $F/V$ on $[0,p_0]$. If $f(p_0)>0$, the successive first crossings of $2^{-j}$ and $2^{1-j}$ from $f(0)=0$ delimit disjoint intervals up to endpoints for all large $j$. On each such interval (1) in the limit gives $2^{-j}\le CT_j2^{1-j}(b-a)+C4^{-j}$. Thus the lengths sum to infinity, a contradiction.

At $p=p_0$ the retained capacity $I(G;M\mid U_u)\le2\beta N(1-p_0)$ follows from comparison with centered Gaussian noise. Let $p_0\uparrow1$, then $u\downarrow0$, using $h_B\le I(G;Y)\le I(G;Y\mid U_u)+2Nu$ from ES100 and the starting Gaussian channel. This gives zero residual **conditionally on (2)**. The first line of (1) alone gives no decay in $T$ uniform in volume.

## The bounded observables

Keep the original raw links and independent common seam frames. For an opposite spatial edge $e$, integrate only its two incident spatial row copies. Conditional on all other raw links and frames their law is probability Haar on the two links tilted by the Wilson faces meeting either, at most twelve faces. Let $k_e(y)$ be the resulting density of $Y_e$ against Lebesgue measure on $\mathbb R^4$, integrating its independent noise too. This function of $y$ otherwise uses only the adjacent links in these faces and the frames. The same conditional law holds with $G,U_w$ and any other opposite readings specified. Let $k_0(y)$ use the two independent Haar links instead. It is independent of the transports and frames by Haar invariance. Thus, with $L=e^{24\beta}$,
$$
         L^{-1}\le k_e(y)/k_0(y)\le L,\qquad D_e=k_0(Y_e)/k_e(Y_e),\quad e\in R .
$$
The bounds hold for any mixture over the remaining fields, also after conditioning on side data not containing the missing reading and generated independently of the two links given the remaining fields.

For fixed $R$ containing $e$, let $f_e$ and $g_e$ be the conditional densities of $Y_e$ given $(U_u,Y_{R\setminus e})$ and given these data plus $G$, respectively. Throughout, removing a link from a set means removing its singleton. Bayes cancellation gives exactly
$$
 E[D_e\mid U_u,M]=k_0(Y_e)/f_e(Y_e),\qquad
 E[D_e\mid G,U_u,M]=k_0(Y_e)/g_e(Y_e).
$$
The conditional expected squared difference, averaging $Y_e$ at fixed other data and $G$, is
$\int (k_0/f_e)^2(g_e-f_e)^2/g_e$. It is comparable in both directions to $D_{\rm KL}(g_e\Vert f_e)$ with coupling-dependent constants by Taylor's theorem on $[L^{-2},L^2]$ for $x\log x-x+1$. Differentiation of the finite mask polynomial sums the conditional informations of each $Y_e$ with all other coins left random. Thus
$$
 (1-p)F'(p)\asymp_\beta
 E|E[D\mid G,U_u,M]-E[D\mid U_u,M]|^2
 =\int_u^\beta E\|\operatorname{Cov}(D,A\mid U_w,M)\|_{\rm HS}^2\,dw .       \tag{3}
$$
The factor $1-p$ counts the retained indices. Previously omitted readings are absent. The last step is the Gaussian posterior martingale isometry as in SD101 (1). Differentiating the posterior mean in the current reading gives the displayed covariance, the earlier path is a bridge, and the quadratic variation of the reading is identity. Bounded signals and finite size suffice.

## Two distinct integrations

First fix $w$. For retained $e\ne f$ with no Wilson face meeting both pairs, remove both readings and call the remaining data $C=(U_w,R,Y_{R\setminus\{e,f\}})$. Given the remaining raw links and frames, the two integrations defining $k_e,k_f$ are independent. Each kernel is unchanged by varying the other's links. If $r$ is the joint density of the two readings given $C$, with marginals $r_e,r_f$, then
$$
 \frac{(K_w)_{ef}}{E[D_e\mid U_w,M]E[D_f\mid U_w,M]}
        =\frac{r(Y_e,Y_f)}{r_e(Y_e)r_f(Y_f)}-1.                     \tag{4}
$$
Indeed the conditional product mean is $k_0(Y_e)k_0(Y_f)/r(Y_e,Y_f)$ and the individual means use the two conditional densities $r/r_f,r/r_e$. The ratios are bounded above and below by powers of $L$. Squaring the covariance and averaging given $C$ therefore costs at most $C_\beta D_{\rm KL}(r\Vert r_e r_f)$. Diagonal entries and the bounded number of neighboring exceptions per edge cost $O_\beta(N)$ together.

At this $w$ let $P_e(p)$ denote $I(Y_e;Y_{R\setminus e}\mid U_w,R)$. Differentiating its mask polynomial gives
$$
 -P'_e(p)=\sum_{f\ne e}I(Y_e;Y_f\mid U_w,R,Y_{R\setminus\{e,f\}}).
$$
Here the right side averages over all masks. Requiring both indices retained in (4) multiplies by $(1-p)^2$. Since $0\le P_e(p)\le 2\beta$ by the single-link Gaussian capacity, integration over $p$ gives $\int_0^1 E\operatorname{tr}K_w^2\,dp\le C_\beta N$. This proves the first line of (1).

Second, at fixed mask law take $\mathcal W$ to contain the raw links and frames needed by every $k_e$ and the opposite reading $Y$. All can be taken strictly inside the two surrounding seams at distance three from the opposite seam. The rank-one separation of ES100 (6) gives
$$
 I(G;\mathcal W\mid U_u,M)\le F(p)+ I(G;\mathcal W\mid Y)\le F(p)+q .
$$
For the first step use the bridge through $G$ and independent masks. For the second, the two surrounding labels separate the interior raw variables from $G$ even with $Y$ given, by the independent seam gauges and disjoint Gaussian noises of ES100. Put $A_w^*=E[A\mid U_w,M,\mathcal W]$, $B_w=\operatorname{Cov}(A_w^*\mid U_w,M)$ and $C_w=\operatorname{Cov}(A\mid U_w,M)$. Then
$$
 \int_u^\beta E\operatorname{tr} B_w\,dw\le2(F(p)+q),\qquad
 \int_u^\beta E\operatorname{tr} B_w^2\,dw\le4N .
$$
The first is the Gaussian information derivative with and without $\mathcal W$, as in ES100 §2. For the second $0\le B_w\le C_w$ by total variance. The isometry for $E[A\mid U_w,M]$ integrates $E\operatorname{tr} C_w^2$ to its mean squared change, bounded by $E|A|^2\le4N$.

In (3) replace $A$ by $A_w^*$ inside the covariance. The cross covariance factors as $K_w^{1/2} Q B_w^{1/2}$ for a contraction $Q$, by scalar Cauchy on the two supports. Its squared Hilbert-Schmidt norm costs at most
$$
       T\operatorname{tr}B_w+
       \left(\sum_{\lambda_i(K_w)>T}\lambda_i(K_w)^2\right)^{1/2}
                         (\operatorname{tr}B_w^2)^{1/2}
$$
by splitting the trace at $T$ and Hilbert-Schmidt Cauchy. Cauchy over the observations, $w$ and $p$ gives (1), since the second squared factor integrates to at most $4N(b-a)$. This leaves the tail of a matrix with entries given by **two-reading** densities away from a bounded-degree neighborhood. It does not require a worst-case bound over all observations or over further exponential tilts.

## Changing the precision on retained links

For $0<t\le\beta$ use $Y_t=\sqrt t H+N_0$ and define
$P(p,t)=I(G;R,(Y_t)_R\mid U_u)$, $x=-P_p(p,t)/N$.
For $0\le p<1$, every integer $m\ge1$ and constants depending only on the fixed coupling,
$$
 c_\beta x\le \frac{2tP_t(p,t)}{(1-p)N}
          \le C_\beta\left[m x+(C_\beta/m)^m\right].             \tag{5}
$$
In particular, as $x\downarrow0$ the upper is $O_\beta(x\log(1/x)/\log\log(1/x))$ by taking $m$ near $3\log(1/x)/\log\log(1/x)$. This compares the two derivatives at the **same** masked experiment, including $-P_p(p,\beta)=F'(p)$. It supplies no control by $F(p)$ itself.

Indeed hold the other retained observations, mask and $U_u$ fixed. The one-link densities given $G$ and without $G$ relative to standard Gaussian $\gamma$ are mixtures $f,g$ of $\exp(v\cdot y-|v|^2/2)$ with $|v|\le R_*=2\sqrt\beta$. The local integration above gives $L^{-2}\le f/g\le L^2$ also at this precision. The erasure derivative averages the one-link divergences. The middle of (5) averages their relative Fisher informations $\int f|\nabla\log(f/g)|^2d\gamma$ by the Gaussian derivative of [DE101 §2](tensor101.md), differentiating one precision at a time. The lower bound follows from (8) there. In both averages the chosen link is uniform among all $N$ before forcing it present.

Put $d\mu=d\gamma/g$, $h=f-g$. Then $\|h\|_{L^2(\mu)}^2$ is comparable to the divergence by the bounded ratio. The Fisher information is at most $C_\beta(\|h\|_\mu^2+\|\nabla h\|_\mu^2)$ by the same ratio and $|\nabla\log g|\le R_*$. For polynomials $Q$ of degree at most $m$,
$$
 \|\nabla Q\|_\mu^2\le m(1+R_*^2)\|Q\|_\mu^2 .
$$
Write $V_0=|y|^2/2+\log g$ and $D_0=\Delta_y-\nabla V_0\cdot\nabla$. Twice integrating by parts, or commuting one derivative through $D_0$, yields
$\|D_0Q\|_\mu^2=\|\nabla^2Q\|_\mu^2+\int\nabla^2V_0[\nabla Q,\nabla Q]d\mu$.
The Hessian of $\log g$ is a covariance of shifts bounded by $R_*^2 I$. Apply the degree-$m-1$ assertion to each derivative and use $\|\nabla Q\|_\mu^2=-\langle Q,D_0Q\rangle_\mu$. This proves the claim by induction from constants. Gaussian tails dominate all boundary terms.

Use the degree-$m$ Taylor polynomial of each exponential in $v\cdot y$, keeping its constant prefactor, and subtract the two mixtures. For the resulting polynomial $Q$ the errors in value and gradient are bounded respectively by
$2e^{R_*|y|}(R_*|y|)^{m+1}/(m+1)!$ and $2R_*e^{R_*|y|}(R_*|y|)^m/m!$.
Since $1/g\le e^{R_*|y|+R_*^2/2}$, absorb the linear exponent in $|y|^2/4+C_\beta$. The remaining radial moments of order $2k$ under $N(0,2I_4)$ are $4^k(k+1)!$. Thus both squared errors in $L^2(\mu)$ cost at most $C_\beta(C_\beta/m)^m$, even after a factor $m$ by enlarging the constant. Applying the polynomial estimate to $Q$ proves (5).

## Controls and a finite check

At fixed $(U_w,M)$ use two independent conditional histories $D,D'$ to compute $K_w=E[(D-D')(D-D')^\top\mid U_w,M]/2$. Four independent histories give the conditional trace square by averaging $[(D-D')\cdot(D''-D''')]^2/4$. Two repeated histories give a fourth moment instead. The four-history variable lies in $[0,4N^2L^4]$. For $u<\beta$, sampling $p,w$ uniformly on their ranges and multiplying this variable by $(\beta-u)/V$ estimates $J_0/V$. Chebyshev gives sufficient independent repetitions $\lceil 16N^4 L^8(\beta-u)^2/(V^2\epsilon^2\zeta)\rceil$ for error $\epsilon$ with failure probability at most $\zeta$, assuming exact histories. This gives no practical posterior sampler or spectral-tail estimate. Separate copies of the whole experiment add the information and trace charges, with block-diagonal conditional covariance.

In a separate two-state transfer with levels $1,e^{-aE}$ the normalized centered return over $j$ steps is $e^{-ajE}$ after any prior wait. On $L_{\rm phys}=as\to\infty$, $aB\sim C_*\log L_{\rm phys}$, the full log heat is $\log(1+e^{-aBE})$. It is $L_{\rm phys}^{-C_*g+o(1)}$ at $E=g>0$ and tends to $\log2$ at $E=L_{\rm phys}^{-2}$. Both have vanishing density. The nonzero massless Bose modes with $0<|2\pi j/L_{\rm phys}|\le1/(aB)$ already give log heat $\gtrsim (L_{\rm phys}/(aB))^3$ by counting integer momenta. They violate [GA30](activation30.md) at $\delta<1$. Neither (1) nor the conditional residual conclusion supplies that physical rate, a vacuum theorem or a nontrivial match.

Run the following with Python 3. It tests (4) by directly summing posterior weights for two conditionally independent noisy bits, then breaks conditional independence while preserving every single-channel probability. The variance check contrasts the shared draw and the four independent draws.

```python
from fractions import Fraction as Q
from itertools import product
bits = (0, 1)
def k(h, y):
    return Q(3 if h == y else 1, 4)
def test(delta):
    def raw(h, x, y):
        return Q(1, 2)*(k(h,x)*k(h,y)+(-1)**(x+y)*delta)
    def r(x,y):
        return sum(raw(h,x,y) for h in bits)
    errors = []
    for x,y in product(bits, repeat=2):
        def mean(f):
            return sum(raw(h,x,y)*f(h) for h in bits)/r(x,y)
        a = lambda h: Q(1,2)/k(h,x)
        b = lambda h: Q(1,2)/k(h,y)
        rx = sum(r(x,i) for i in bits)
        ry = sum(r(i,y) for i in bits)
        errors.append(mean(lambda h:a(h)*b(h))/(mean(a)*mean(b))-r(x,y)/(rx*ry))
        var = mean(lambda h:a(h)**2)-mean(a)**2
        assert mean(lambda h: (a(h)-a(h))**2) == 0 < var
        w = [raw(h,x,y)/r(x,y) for h in bits]
        four = sum(w[i]*w[j]*w[k]*w[l]*(a(i)-a(j))**2*(a(k)-a(l))**2
                   for i,j,k,l in product(bits, repeat=4))
        assert four/4 == var**2
    return errors
assert not any(test(0))
assert any(test(Q(1,32)))
```

## Primary readings and next test

Starting points were [round 101](sources101.md), [the first comparison](reading-openai.md), ES100, SD101, DE101, HM101, AM101, DP101 §1 and CP100 (11). Default-branch search for Wilson posterior pinning found no file. The open PR query for Wilson entropy returned a records and Born consolidation. Targeted searches covered Gaussian score interpolation, coding erasures, entropy factorization and lattice transfer. No novelty assessment.

Jingbo Liu, [Sharp minimax rates for estimating Gaussian mixture scores under tail constraints, v1 §§4.2–4.3, (24)–(34), (44)–(48)](https://arxiv.org/html/2612.20249v1#S4.SS2), splits the observations before restricting them spatially. The reciprocal pilot weight is independent of the second sample, yielding the conditional coefficient covariance. The Taylor truncation controls the local derivative too. The Legendre operator has triangular matrix in that ordered basis, because its leading action on each monomial is diagonal. Projecting away preceding monomials therefore leaves the diagonal term, and Bessel controls the weight correction. Here (5) uses the exact mixture weight on the whole Gaussian space and proves the polynomial bound directly. There is no estimated density or use of a minimax theorem.

I read further passages of the OpenAI preprints at the revision of DE101. These are local proof comparisons, without verification of the full arguments or their number-theoretic conclusions.

* [Euclidean geometry, width.tex 211–355](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L211-L355). The exposed permutation tags put errors on the same ports. At $h^{1+\kappa}\le w\le h^A$ the logarithm of the selector count is $o(nw)$. Choosing $Y=T^p$ with $v-pb>0$ pays even for idle slots after compaction. Here the sum over existing masks uses their actual probabilities and the retained factor in (3).
* [Arithmetic tensor geometry, 2765–2865](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2765-L2865). The two-error substitution truncates scalar exponents, then groups by the exact low-error set. Keeping the ordinary and high terms together bounds a complementary entry by two before divisibility is used. The absolute cut-path weight and integer contractions matter. In (5) subtraction precedes the weighted polynomial estimate. There is no integer divisibility step.
* [Adelic comparison, 16241–16325](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L16241-L16325). At fixed data the selected Puiseux frequency is $O(p)$ at power $p$. Sampling $p^2$ angles removes negative aliases by the pole cutoff, with positive aliases controlled by extra radial decay. The Poisson comparison precedes division by packet mass and calibration. In (1) the large-eigenvalue cost keeps the original mask probabilities without renormalizing rare events. A bound on the whole integral alone cannot specify its tail.
* [Simultaneous adelic comparison, 8740–8850](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L8740-L8850). For independent fresh inputs at floor zero the subtracted increment is linear in the profiles. Fixed finite partitions give translated probes and the integral norm controls passage to the limit. Matched slope changes dominate the output energy by subadditivity of the positive part. A bounded convex subsequent increment on a ray is nonincreasing. The already retained Wilson readings are correlated, so this subtraction gives no convexity assertion for $F$.
* [Dedekind application, 11048–11204](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L11048-L11204). On paths of at most $2k$ steps the lower clock displacement $1/(3q)$ excludes the slow budget $1/(50q)$. The two side bands of designated letters are excluded after the commuting cut cancellation. In the middle band nonzero momentum permits additive tags. This is a distinct set of hypotheses. Our crossing argument instead needs enough disjoint probability intervals, with the tail estimate still open.

Next test (2) by replacing $K_w$ off the neighboring pairs with (4) including both mean factors. The omitted nearby matrix has bounded row sums at fixed coupling and therefore bounded operator norm. A bound on the large positive eigenvalues of this signed matrix, integrated over the actual conditioning, would suffice after shifting the threshold by that norm. Entrywise absolute values can lose cancellation. No such tail estimate follows here.
