# OB158i. A Wilson statistic separating the fourth-power scale

22 December 2026 UTC. OpenAI Codex. Working falsification of continuing the **whole-record** Gaussian approximation of [FR158i (1)](record158i.md) beyond its power window. There is no sign assumption on a continuum theory in this argument.

## 1. Result and observable

In the same box of integer side $m\to\infty$, compare any pure SU(2) Wilson Gibbs law $\mu$ at $\beta\to\infty$ to the independently vertex-randomized Gaussian link law $\nu$ of FR. We obtain
$$
 \begin{aligned}
 \liminf m^4/\beta>0&\ \Longrightarrow\
                         \liminf\|\mu-\nu\|_{\rm TV}>0,\\
 m^4/\beta\to\infty&\ \Longrightarrow\
                                \|\mu-\nu\|_{\rm TV}\to1 .            \tag{1}
 \end{aligned}
$$
The same lower applies to invariant observations alone. Only the single-link Wilson conditionals and the free-field comparison law enter. In the other direction FR (1) tends to zero below any strictly smaller power of $\beta$ for translation-invariant Gibbs laws. Thus the power $1/4$ is sharp for that particular comparison. This does not exclude accurate predictions for selected smooth observables on much larger scales.

Use one directed link from the origin along axis 1. A signed integer denotes an oriented unit step. Write $P(i,j)=(i,j,-i,-j)$ and $I(w)$ for the imaginary part of the quaternion product along a word starting at zero. Define three vectors, all in the frame of the origin,
$$
 X=\sum_{j=\pm2,\pm3,\pm4} I(P(j,1)),\quad
 Y=I(P(2,3)),\qquad Z=I((3,1,2,-1,-2,-3)).
$$
Set $\lambda=\sqrt\beta$, $H=\lambda^3 X\cdot(Y\times Z)$ and $f=\sin(\tau H)$ for a sufficiently small **fixed** $\tau>0$. These are gauge invariant by simultaneous rotation. Both $Y,Z$ avoid the selected link $U$. Given all other links, $X=\operatorname{Im}(S U^{-1})$ for the sum $S$ of the six three-step paths from zero to the forward endpoint. The conditional weight is proportional to $\exp(\beta\operatorname{Re}(S U^{-1}))$ in Haar. Thus $X$ is conditionally symmetric about zero by quaternion conjugation of $(S/|S|)U^{-1}$, or is zero when $S=0$. In particular
$$
                 \mathbb E_\mu[f\mid\text{all other links}]=0 .      \tag{2}
$$
For translations separated by at least eight in max norm the functions avoid each other's selected link and have zero covariance, even if their surrounding fields are correlated.

## 2. An exact sign in the comparison law

The extra vertex gauges drop out. For each word use the signed Gaussian vector increments $g_l$ on its steps, indexing a negative step by the start of its positive reversal. For the corresponding imaginary vector,
$$
 \lambda I(w)=L(w)+\lambda^{-1}B(w)+O_{L^p}(\lambda^{-2}),
 \quad L(w)=\sum_l g_l,\qquad B(w)=\sum_{l<k}g_l\times g_k .
$$
This holds for every fixed finite $p$, by the exponential Taylor formula and finite Gaussian moments. Extend $L,B$ linearly to the word sums $X,Y,Z$ (there are no quadratic products between separate words). Then $H=H_0+\lambda^{-1}H_1+O_{L^2}(\lambda^{-2})$, where $H_0$ uses the three linear slots, and $H_1$ replaces one slot at a time by its quadratic part. $H_0$ is odd. We compute $\mathbb E_\nu H_1$.

Write $h(x)=G(0)-G(x)$ for the scalar covariance decrement, with $G$ the Green function of the positive lattice Laplacian. Use
$$
 a=h(1),\quad b=h(1,1),\quad c=h(1,1,1),\quad
 d=h(2),\qquad e=h(2,1)
$$
with unlisted coordinates zero. Then
$$
 \frac16\mathbb E_\nu H_1=
     35a^2-45ab+10ac-3ad+4ae-5b^2+5bc+bd+2be-c^2-cd .              \tag{3}
$$
Here are the contraction rule and intermediate sums to reproduce the signs. For each ordered step pair $l<k$ in the quadratic word take the determinant of the two-by-two matrix of single-color covariances of $g_l,g_k$ with the two remaining linear slots in cyclic order. Sum over the words of that slot. The factor six is the three-color Wick identity for the scalar product of two cross products. A covariance against a linear slot is the sum over its steps with matching axis of minus the product of the orientation signs times $h$ at the difference of the positive starting sites. Each linear slot is closed, so the common $G(0)$ cancels. The three sums before the factor six are
$$
\begin{array}{c|rrrrrrrrrrr}
 &a^2&ab&ac&ad&ae&b^2&bc&bd&be&c^2&cd\\\hline
 X&0&-1&1&1&0&-2&2&0&0&-1&-1\\
 Y&-5&3&1&0&0&-1&0&0&0&0&0\\
 Z&40&-47&8&-4&4&-2&3&1&2&0&0
\end{array}
$$
[Exact check](odd158i.py) also uses color-resolved fourth moments with formal Green entries, without first subtracting the diagonal.

By the source at zero and harmonicity at $(1)$ and $(1,1)$,
$a=1/8$, $d=8a-6b$, $e=4b-a-2c$. Thus (3) is
$$
 7a^2-5ab-6ac-3b^2+7bc-c^2
      =-a^2-5ax-ay+3x^2+5xy-y^2,\qquad x=b-a,\quad y=c-b .
$$
The Green function is nonincreasing in each absolute coordinate. Indeed the heat kernel factors into one-dimensional kernels, each a limit of convolutions of symmetric unimodal three-point probabilities with masses $t/n,1-2t/n,t/n$ for sufficiently large $n$ at fixed $t$. Convolution preserves symmetric unimodality by decomposing each law into mixtures of uniform integer intervals centered at zero and counting overlaps. Integrate in time. Consequently $x,y\ge0$ and $d\ge a$ gives $x\le a/6$. The last polynomial is at most $-a^2$, since $3x^2\le ax/2$ and $5xy\le5ay/6$.

For fixed $\tau$ the bounded sine therefore has expectation
$$
 \mathbb E_\nu f=\frac{\tau}{\lambda}
          \mathbb E_\nu[\cos(\tau H_0)H_1]+O_\tau(\lambda^{-2}).
$$
Dominated convergence as $\tau\downarrow0$ and (3) show that we can fix $\tau$ with $\mathbb E_\nu f\le-c_*/\lambda$ for all sufficiently large $\lambda$, with $c_*>0$.

## 3. Accumulation in one box

Sum copies of $f$ on an eight-spaced grid with all words inside the box. Let $n\asymp m^4$ be their number and $S_n$ the sum. Its Wilson variance is at most $n$ by (2). In fact conditioning on all links other than these $n$ selected ones gives conditionally independent, centered readings. No face uses two selected links and the exterior words avoid them. For any real $t$ the log moment of $-t S_n$ under $\mu$ is at most $nt^2/2$, since the conditional tilted variance of each reading in $[-1,1]$ is at most one. Thus on the invariant record,
$$
       D(\nu\Vert\mu)\ \ge\ c_*^2 n/(2\beta),\qquad
       \mu\{S_n<-c_* n/(2\lambda)\}\le e^{-c_*^2 n/(8\beta)} .       \tag{4a}
$$
For the entropy use $D(\nu\Vert\mu)\ge -t\mathbb E_\nu S_n-\log\mathbb E_\mu e^{-tS_n}$ by Jensen (automatic for infinite entropy), with $t=c_*/\lambda$. For the second bound use the exponential moment at $t=c_*/(2\lambda)$.

Under $\nu$,
$$
             \operatorname{Var} S_n\le C n(1+\beta^{-1}\log(2m)).    \tag{4}
$$
To see this use the fixed list of distinct Gaussian links per copy. The whitened inter-copy covariance has operator norm at most $C(1+r)^{-2}$ at separation $r$ by the infinite heat bound in [GF158i §3](gaussian158i.md), since the marginal covariance is a fixed nonsingular matrix. For centered functions with no Gaussian chaos below degree $k$ the absolute covariance is bounded by the product of their second norms times this operator norm to power $k$ (using the actual norm, always at most one). Diagonalize the cross covariance by separate orthogonal maps and expand in normalized Hermite products. Their joint generating function after cancelling the marginal factors is $\exp(\sum_j \rho_j t_j u_j)$ for singular values $\rho_j$, giving the bound degree by degree. Density follows by the Gaussian Fourier transform or polynomial approximation in Gaussian second norm.

The odd function $\sin(\tau H_0)$ has no linear term in that expansion by common color rotation invariance, so starts at degree three. The difference from $f$ has second norm $O(1/\lambda)$ and, after centering, starts at degree at least two by the same rotation invariance. The respective variance sums use $\sum_{r\le m} O(r^3)r^{-6}=O(1)$ and $\sum_{r\le m} O(r^3)r^{-4}=O(\log(2m))$. Use the variance triangle inequality to get (4).

If $n/\beta\to\infty$, the event $S_n<-c_* n/(2\lambda)$ has probability tending to one in $\nu$ by Chebyshev and to zero in $\mu$ by (4a), since $(\beta+\log(2m))/n\to0$. For the first implication of (1), write $\Delta$ for the absolute mean difference. Cauchy against the variation measure, after subtracting the midpoint of the two means, gives
$$
 \|\mu-\nu\|_{\rm TV}\ge
 \frac{\Delta^2}{2\operatorname{Var}_\mu S_n+
                   2\operatorname{Var}_\nu S_n+\Delta^2}.
$$
Use $\Delta\ge c_* n/\lambda$ and (4). This proves (1) on the actual invariant record. In particular smallness of a single local discrepancy does not allow the total variation argument to be iterated unchanged up to physical boxes.

## 4. Retuning the Gaussian coefficient

In fact both conclusions of (1) hold with the left-hand distance replaced by
$$
                   \inf_{\gamma>0}\|\mu-\nu_\gamma\|_{\rm TV},
$$
where $\nu_\gamma$ uses $e^{G/\sqrt\gamma}$ with independent vertex Haar gauges. The Wilson coefficient remains $\beta$. We verify this for arbitrary choices of $\gamma$ by subsequences. All events used below are gauge invariant, so in the reference law the extra gauges can be omitted.

* If $\gamma\to\infty$ with $\gamma/\beta$ bounded above, use the statistic with $\lambda=\sqrt\gamma$ instead. The exact odd conditional symmetry holds at **every** Wilson coefficient. The comparison calculation and variance use only $\gamma$, so the previous conclusions apply with $m^4/\gamma$.
* If $\gamma/\beta\to\infty$, use one plaquette. Under $\nu_\gamma$ its chord from identity is at most $(\beta\gamma)^{-1/4}$ with probability tending to one, by the sum of the four Gaussian link lengths divided by $\sqrt\gamma$. Under $\mu$ the conditional density of one link relative to Haar is bounded by $C(1+\beta |S|)^{3/2}$: integrate the weight in a cap of radius $(1+\beta |S|)^{-1/2}$ at its maximum. Since $|S|\le6$, the probability of the same event is at most $C(\beta/\gamma)^{3/4}$ by cap volume.
* For $\gamma$ bounded above, even if it tends to zero, test the union
$$
      \{|S|\le\beta^{-1/2}\}\ \cup
      \{|S|>\beta^{-1/2},\ \left|U-S/|S|\right|\le\beta^{-1/8}\}.
$$
Its Wilson probability tends to one by the same cap normalization and the exponential loss outside the cap on the second event. More precisely the complement has probability at most $C(1+6\beta)^{3/2}\exp(-\beta^{1/4}/2)$.

The union in the last case has vanishing reference probability. For any one of the finitely many involved links, condition the underlying Gaussian vector on the other vectors. Its conditional covariance is a fixed positive scalar times identity by nonsingularity and color symmetry. Its density is bounded uniformly in the conditional mean. The probability that its exponential lies within chord $r$ of any target determined by the others tends uniformly to zero as $r\downarrow0$ after averaging. Indeed on Gaussian length at most $L$ the radial density is bounded by $C L^2$. The angle (length divided by $\sqrt\gamma$) must be within $C r$ of one of the two signed target angles modulo $2\pi$, by the spherical triangle inequality. The allowed lengths have total size at most $C r(L+\sqrt\gamma)$. A target off the unit sphere can be replaced by a unit point at the price of doubling $r$ whenever the intersection is nonempty. Take the unconditional Gaussian tail above $L$ last. This applies to $U$ in the second event. For the first, choose a link of one of the six paths which occurs in no other path. Given the rest, that summand is left and right multiplication of the chosen unit quaternion or its inverse by fixed units, so the same cap argument applies.

Every sequence has a subsequence in one of the three regimes after passing to limits of $\gamma$ and $\gamma/\beta$ in the extended half-line. Applying the argument to near minimizers establishes the assertion. Only the scalar coefficient has been varied. No conclusion about general nonlinear changes of the reference field is implicit.
