# AL134. Detecting a surviving signal with fewer conditional samples

21 December 2026 UTC. Working argument on [ST134 §§1–4](stopped134.md), pure isotropic four-dimensional Wilson SU(2) with probability Haar and the plaquette half trace. This changes the replication cost of testing the target. It supplies no small value of the test.

## 1. A bounded test

Use the ordinary period $n$ divisible by four on even spatial side $s$, the full transfer $R=T_s/\|T_s\|$ including temporal links and spatial half weights, and the true antipodal density $R^{n/2}(x,y)^2/\operatorname{Tr}R^n$ in kernel notation. Draw one history from that law, including every link in both rows. At its $N=3s^3$ second-row prefixes use the forecasts $f_i,h_i$ with and without the first row as in ST134. At each prefix write
$$
 q_i=(f_i+h_i)/2,\qquad d_i=(f_i-h_i)/(f_i+h_i),\qquad
 T=\sum_i\int q_i d_i^2,\qquad C_n=E[1\wedge T].
$$
Use the actual six-face normalizers. A sign of mean $d_i(u)$ is the fair source label conditioned on the proposed link $u$. This requires the integrated posterior, including cancellations between different strip assignments as in [SR134](signed134.md).

Fix $0<\epsilon<1/4$. Put $J=\lceil\log_2(N/\epsilon)\rceil$, $t_j=2^{-j}$ for $0\le j\le J$. Given the history use independent Poisson counts of means $2Nt_j$ at the different scales. In each trial

1. Choose a uniform index $i$ with replacement. Keep its actual prefix.
2. Draw a fresh $u$ from $q_i$. Given this pair, draw
   $k_j=\lceil (32/t_j)\log(8N/\epsilon)\rceil$ independent posterior signs at the **same** proposal.
3. Report an alarm if the absolute sample mean reaches $3\sqrt{t_j}/4$.

Use independent trials conditionally on the history. No trial changes any later prefix. For the unconditional probability $p_n$ of at least one alarm,
$$
 \boxed{\qquad
       (1-e^{-1}) C_n-2\epsilon\ \le\ p_n\ \le\ 16 C_n+\epsilon .
 \qquad}                                                        \tag{1}
$$

**Proof.** The sign mean error has tail at $\sqrt{t_j}/4$ at most $2\exp(-k_j t_j/32)$. Indeed the log moment generator of a centered sign has second derivative at most one by the variance under exponential tilt. Integrate twice and use the two exponential Markov bounds. The expected number of trials is at most $4N$, so the probability of even one error at or above this threshold is at most $\epsilon$.

Write $z=d_i(u)^2$ for a single random index and proposal at fixed history, with $E z=T/N$. The chance of no trial satisfying $z\ge t_j$ is
$\exp(-2N E\sum_j t_j\,1_{\{t_j\le z\}})$ by the generating function of each independent count. For $0\le z\le1$,
$$
 2\sum_{t_j\le z} t_j\ge z-t_J,\qquad
 2\sum_{t_j\le4z} t_j\le16z.
$$
The first follows already from the largest eligible scale when present. The second sums a geometric tail. Except on the error event the first kind of trial forces an alarm and any alarm requires the second kind, since $3/4-1/4=1/2$. The lower probability is therefore at least $1-\exp(-(T-\epsilon)_+)-\epsilon$ and the upper at most $\min(1,16T)+\epsilon$. Use the unit Lipschitz constant of $1-e^{-t}$ on the positive axis and its chord on $[0,1]$. Average over histories to get (1). There is no independence assumption on the true successive forecasts.

At $M/m\to A>0$ with $M$ divisible by four, side $s=2M$, take $\epsilon=10^{-5}$. The single estimate
$$
                            p_M\le 1/1000                            \tag{2}
$$
would imply $C_M\le 1/550$ by (1), then [ST134 (3)](stopped134.md) on all its inputs, for every prior wait. The zero-deleted massless gas and a single collapsing binary level fail (2) by that same implication. For $M=A m\log m+O(m)$ one may instead use $\epsilon=m^{-b}$ and seek $p_M=O(m^{-b})$ for fixed $b>0$. Neither bound is proved. At identical forecasts $p_n\le\epsilon$. Even if every error is concentrated on exceptional true histories, a set of those histories costs only its probability.

## 2. What the test costs

The expected total number of signs is at most
$$
        4N+64N(J+1)\log(8N/\epsilon).                              \tag{3}
$$
The expectation uses all trials, even after an alarm. By [ST134 §4](stopped134.md) take one conditional field draw per proposal and at most $25(1+6\beta)^{3/2}$ conditional field draws **in mean per sign**, averaging the proposal. This latter factor multiplies (3). Conditional draws themselves may still have exponential rejection cost. The estimate counts one history. Independent histories for measuring $p_n$ carry a separate cost, for instance at least $\lceil\log(2/\eta)/(2a^2)\rceil$ independent repetitions suffice for additive precision $a$ with failure probability at most $\eta$ by the same exponential argument on bits. Such measurements would not prove a uniform bound.

Here are two limits of this improvement.

* In the abstract sign experiment with a fixed proposal at each site and arbitrary unknown means $d_i$, consider any exactly unbiased estimate of $1-\prod_i(1-d_i^2)$ from fixed numbers $k_i$ of independent signs, valid for every vector of means. Each $k_i\ge2$ by degree. Given the counts of plus signs the conditional expectation must be $1-\prod_i A_i$ of ST134 (5) with these $k_i$. Indeed the conditional distribution of orderings is parameter-free. The products of binomial count probabilities are linearly independent as functions of the parameters. Divide by the product of the all-minus probabilities and compare monomials in the odds. Thus at zero means the variance is at least
$$
                 \prod_i(1+2/[k_i(k_i-1)])-1 .
$$
  Bounded variance forces $\sum_i k_i^{-2}=O(1)$, hence $\sum_i k_i\gtrsim N^{3/2}$ by convexity. The improvement in (3) uses a two-sided comparison with additive error and random counts.
* Even allowing adaptive sampling, distinguishing zero means from one uniformly hidden site of unit mean with constant probability separation costs $\Omega(N)$ expected sign queries under the null. Couple the records until that site is requested. Its chance of appearing under the null equals the expected number of distinct requested sites divided by $N$. One may also supply a fair random proposal $u=\pm1$ with mean sign $u$ at the hidden site, preserving zero mean before conditioning on the proposal. Replacing $u$ by $u/2$ keeps both densities positive and still gives a constant separation for small $\epsilon$ by (1). This latter sign experiment occurs at a fixed history in a product transfer control. All ordinary antipodal pairs are independent fair bits except one with joint mass matrix $\frac1{16}\bigl(\begin{smallmatrix}11&1\\1&3\end{smallmatrix}\bigr)$ in row order. At first bit one the conditional probability of second bit one is $3/4$ and the unconditioned one is $1/4$. Hence the proposal is fair. The entrywise square root matrix is positive definite and has positive entries. Its positive fractional power $2/n$ also has positive entries since the slope of the interpolation of this increasing power on the two eigenvalues is positive. Normalize the power by its Perron value. The antipodal formula recovers the specified joint mass. Use the all-ones first row as a common history, without inferring any uniform lower on its probability. These are bounds in an observation model with access to proposals and signs only. They impose no lower cost on an algorithm using the Wilson action directly.

[Exact diagnostic](alarms134.py) checks the scale inequalities through their jumps, a sparse hidden site, binomial second moments and the sufficient threshold. **Decision.** The sampling bottleneck for this bounded comparison has moved to exact conditional Wilson fields and the signed response itself. To prove (2), bound the chance of any large posterior sign mean over the random scales under the ordinary law. Revealing the strip before averaging would change the experiment.
