# PC310. A single finite count record preserves the Wilson Dirichlet form to relative error

31 December 2026 UTC. Working proof with [exact checks](count310.py). Same-family analysis. No independent review or measured premises.

## 1. The observation

Use the ordinary isotropic four-dimensional Wilson SU(2) model with probability Haar, $\beta\ge2$, face cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face and periodic spatial side $s\ge4$. Write $N=3s^3$, $R$ for the transfer including both spatial half weights and integrated time links divided by the actual Perron value, $\Omega$ for the positive Haar unit Perron function, $\pi=\Omega^2\,dx$, $P$ for the Markov conjugate on $L^2(\pi)$. Let $Z_t=\operatorname{Tr}R^t$, $D_t=\log(Z_t^2/Z_{2t})$.

At **one temporal step** let $x,y$ be the lower spatial row and the upper row transported back by the actual time links. In the common frame define $X=\sqrt\beta(x+\mathbf1)$ and $Y=\sqrt\beta(y+\mathbf1)$, adding one to every quaternion coordinate. Given the crossing draw a vector $n$ of $4N$ independent Poisson counts with means $X_iY_i$, **conditioned jointly** on
$$
        |n|_1\le B=\lceil 24\beta N\rceil .
$$
Use fresh conditional randomness. The conditioning is at the given crossing. No Wilson field is rejected. The count alphabet has size at most $\binom{B+4N}{4N}=\exp(O(N\log(2+\beta)))$ by counting weak compositions. Its size is independent of any waiting time or desired gap. Put $\epsilon=e^{-6\beta N}$, $l=1-\epsilon$.

Let $C f=E[f(x)\mid n]$ in the stationary experiment, with the count space weighted by its true stationary law. For gauge-invariant $f$, the same prediction holds from the original upper row by symmetry. For $f$ on the full row space define $C$ with **independent Haar vertex randomization of each end before using $f$**, leaving the count generation in the common frame. Thus $C=C\Gamma$ where $\Gamma$ is the gauge projection. Define $K=C^* C$ and the finite stochastic matrix $H=C C^*$. The two operators are positive semidefinite with the same positive eigenvalues. They fix constants. Then for all $f$,
$$
 \boxed{\quad l^2\langle f,(I-K)f\rangle
       \le\langle f,(I-P)f\rangle
       \le l^{-2}\langle f,(I-K)f\rangle .\quad}                       \tag{1}
$$
The errors are **relative even on a direction of arbitrarily small energy or stationary mass**. Hence with the centered first Dirichlet levels $\gamma_P,\gamma_H$,
$$
 l^2\gamma_H\le\gamma_P\le l^{-2}\gamma_H,\qquad
 E\operatorname{Var}((P^M v)(x)\mid n)
 \le\frac{1-\|P^M v\|^2}{2M l^2}                                   \tag{2}
$$
for every stationary row unit $v$, $M\ge1$, including $v=P^u v_0/\|P^u v_0\|$ at every $u\ge0$ with nonzero denominator. The upper holds without any volume restriction. For the levels use the common centered nonzero spectrum of $K,H$, with a missing centered eigenvalue counted as zero. For the variance use (1) and $2M(1-x)x^{2M}\le1-x^{2M}$ on $[0,1]$. The Markov chain with matrix $H$ is an auxiliary resampling chain. No assertion that the observed stationary count sequence is Markov is needed.

On an ordinary even $t$-circle, $t\ge4$, draw the count records at two opposite crossings independently given the field. Let $p_{ij}$ denote their joint mass. Use the affinity $A=\sum_{i,i',j,j'}\sqrt{p_{ij}p_{i'j'}p_{ij'}p_{i'j}}$ of the independent pair against swapping the second answers. One has
$$
                \boxed{\quad |-\log A-D_t|\le -4\log l .\quad}       \tag{3}
$$
This holds for arbitrarily small $A$ without an earlier heat assumption. It replaces the $O(\log s)$ rows of [FB310](band310.md) by one step and uses extra randomness. Unlike the deterministic [EC310](code310.md), there is no erasure.

## 2. Positive tensor expansion on the true step

The construction uses the discrete features of Valerii Likhosherstov, Krzysztof Choromanski, Avinava Dubey, Frederick Liu, Tamas Sarlos and Adrian Weller, [§3.2, (9)–(10) and §3.2.3](https://arxiv.org/pdf/2205.15317#page=5). They expand the Gaussian kernel coordinatewise, splitting each factorial and sampling weight between both ends, and shift both inputs by a common vector for positivity. Here zero coordinates are allowed with $0^0=1$. We sum the products with factorial weights and draw from the **conditional** count law. We do not use a variance assertion for an estimator sampled at a proposal law.

Write $V$ for the full spatial action, $\lambda$ for the actual Perron value. In this frame the one-step density in row Haar is
$$
 S(x,y)=\lambda^{-1}e^{-(V(x)+V(y))/2} e^{-|X-Y|^2/2}.
$$
Indeed $|X-Y|^2/2=\beta\sum_e(1-x_e\cdot y_e)$. The time-link change of variables is as in FB310 §2. Thus $R=\Gamma S\Gamma$, and the stationary pair in the common frame has density $\Omega(x)S(x,y)\Omega(y)$. Define
$$
 a_n(x)=\lambda^{-1/2}e^{-V(x)/2-|X|^2/2}
                       \prod_i X_i^{n_i}/\sqrt{n_i!}.
$$
Then
$$
 S(x,y)=\sum_{n\ge0}a_n(x)a_n(y),\qquad
 S_B(x,y)=\sum_{|n|_1\le B}a_n(x)a_n(y)=S(x,y)M(x,y),                 \tag{4}
$$
where $M$ is the probability of keeping the unconditioned count at that pair. All sums use nonnegative terms. The total count mean is at most $9\beta N$ by Cauchy and $|\mathbf1+x_e|\le3$. Exponential Markov at parameter one gives $1-M\le\exp[9\beta N(e-1)-B]\le\epsilon$. Hence $l\le M\le1$ **pointwise**. The subkernel for label $n$ under the actual observation is
$$
                  L_n(x,y)=a_n(x)a_n(y)/M(x,y).
$$
Forgetting the label restores $S$, not $S_B$. Common-frame gauge rotations change count probabilities, so project only when justified by the surrounding row factors.

In the stationary experiment the subdensity for each count is a product times $1/M$. Its log cross ratio has absolute value at most $-2\log l$ on its support. Integrating the ratio against an independent second pair gives domination above and below by $l^{\mp 2}$ times the product of its own conditional endpoint marginals. The two marginals coincide by symmetry. Independent vertex randomizations at the two ends preserve these bounds by integration. Forgetting the label after the randomizations gives the stationary joint measure of $P$. Using the product law within each label and averaging instead gives the stationary joint measure of $K$. Testing with $|f(x)-f(y)|^2/2$ proves (1). In particular no comparison between two small differences is made by subtracting approximations to the two large terms.

## 3. Opposite crossings

Put $T=R^{t/2-1}$. This is an integrated positive transfer power. The joint masses are
$$
       p_{ij}=Z_t^{-1}\operatorname{Tr}(L_i T L_j T).
$$
There is at least one projected step in each arc. The same masses with the two $L$'s replaced by their products $a_i\otimes a_i$ and $a_j\otimes a_j$ are
$$
           p^0_{ij}=\langle a_i,T a_j\rangle^2/Z_t .
$$
These are subprobabilities with $p^0_{ij}\le p_{ij}\le l^{-2}p^0_{ij}$. In the four-factor square root, the inner products have nonnegative sign. Thus its sum $A^0$ for the subprobabilities obeys
$$
 A^0=Z_t^{-2}\operatorname{Tr}[(S_B T)^4],\qquad
 l^4 e^{-D_t}\le A^0\le e^{-D_t}.
$$
For the last inequalities insert (4) in the ordinary positive multiple integral. Replacing all four $S_B$ by $S$ gives exactly $Z_{2t}$ as $S T=R^{t/2}$. The bounds $A^0\le A\le l^{-4}A^0$ prove (3). In particular the finite matrix with entries $\langle a_i,T a_j\rangle$ gives a fourth-power comparison before any rounding of the marginalized probabilities. A different choice of admissible multi-indices at different legs need not yield this identity.

## 4. Replication, controls and next estimate

The same choice of counts is made for every input. On $k$ independent pairs the affinity is $A^k$ and the absolute log error is at most $-4k\log l$. For $k$ independent **rows** run in parallel, tensor the stationary joint-law comparison to obtain $l^{2k}$ and $l^{-2k}$ in (1) on all functions of the product, even nonfactorized ones. Repeating counts conditionally on the same pair of endpoints instead shares the full endpoint law. The likelihood then contains $S^{1-k}$ in the common frame as well as the count products and $M^{-k}$. It cannot be assigned the independent-copy error. With exact masses the bounded mixture read in FB310 §4 has independent sample cost $\lceil1/(\zeta\delta^2 A)\rceil$ at relative error $\delta$ and failure probability $\zeta$. No exact sampler or economical evaluation of the table is supplied.

A two-state transfer with one nonconstant eigenratio $e^{-g/m}$ has physical energy $g$ and purity $(1+e^{-2gt/m})/(1+e^{-gt/m})^2$ irrespective of stationary masses. At $t/m\to A_0>0$ and $g\to0$ this tends to $1/2$. For fixed $g>0$ it exceeds $41/50$ at sufficiently large fixed $A_0$. A disappearing stationary mass does not protect the former case. For the nonzero massless Bose modes on spatial period $L=s/m$ the lower in FB310 §4 violates the GA30.5 upper at $t/m\sim C_*\log L$. Formula (3), whenever available, passes that failure to the finite count test. No Wilson channels are postulated for the comparison theories.

**Decision.** Use (1) to test a genuine lower $\gamma_H\ge c/m$ on every sufficiently large side $s\ge c_0m$ on the same interacting tuning, with stationary time first. It would give $\|P^M v\|\le \exp(-l^2 c M/m)$ for every centered unit including normalized survivors of arbitrary waits. Alternatively use (3) with $s=2t,\ t/m\to A_0>0$ and seek $-\log A\le\log(50/41)-\delta$ with fixed $\delta>0$ as in [OR263 (1)](orbit263.md). This latter table has no Perron input to its definition. Neither lower estimate, the nontrivial interacting total identification nor vacuum simplicity is established. A factor depending only on the labels could still be almost frozen.

## 5. A finite matrix with no unknown vacuum and no integrals left

The stationary $H$ uses the true vacuum. We now give a different matrix on a slightly larger count set, computing its entries by polynomial arithmetic alone. Its normalized losses have a relative comparison even at the smallest nonzero level. The cost is exponential in spatial volume. Compare [SG286](graph286.md) for a distinct sampled unweighted graph.

Use $B_*=\lceil40\beta N\rceil$, $l_*=1-e^{-22\beta N}$, and
$$
 \begin{split}
 z(x)&=6\beta N-(V(x)+|X|^2)/2,\qquad
 b_n(x)=\left(\sum_{j=0}^{B_*}z(x)^j/j!\right)\prod_i(1+x_i)^{n_i},\\
 w_n&=\beta^{|n|_1}/\prod_i n_i!,\qquad
 F_{nk}=w_k\langle b_n,\Gamma b_k\rangle,\quad |n|_1,|k|_1\le B_* .
 \end{split}                                                       \tag{5}
$$
For $V(x)$ count the $N$ spatial faces, so $0\le V\le 2\beta N$ and $0\le z\le6\beta N$. The gauge projection averages over one unit quaternion per vertex. Both link and vertex inversion are quaternion conjugation, and every entry is a polynomial integral over independent unit three-spheres. Replace each monomial having any odd exponent by zero, and on each sphere substitute
$$
        \prod_{i=1}^4 x_i^{2a_i}\ \longmapsto\
        \frac{\prod_i(1/2)_{a_i}}{(2)_{\sum_i a_i}}
$$
with rising factorials. This follows by separating radius and direction in four independent standard normals and using their even moments. Thus the entries are polynomials with rational coefficients in $\beta$ for fixed index and degree cutoffs. They are positive for the relevant $\beta$ because the integrands are positive off null sets. The matrix is similar to the symmetric Gram with factors $\sqrt{w_n}$.

Let $\theta_i$ be its descending eigenvalues divided by the largest, $\rho_i$ those of $R$, starting with $\theta_0=\rho_0=1$, padding by zeros. Then
$$
 \boxed{\ \sup_{i\ge1}
   \left|\frac{1-\theta_i}{1-\rho_i}-1\right|\le 6e^{-10\beta N},
 \qquad
 \left|\log\sum_i\theta_i^t-\log Z_t\right|\le-3t\log l_*
 \quad(t=1,2,\ldots).\ }                                           \tag{6}
$$
Indeed, with the **ordinary** divisor still in place, form
$$
       R_*=\lambda^{-1} e^{-12\beta N}
               \sum_{|n|_1\le B_*} w_n\,|\Gamma b_n\rangle\langle\Gamma b_n|.
$$
The count cutoff loses at most $e^{-22\beta N}$ by the same calculation as (4). Replacing $e^{z(x)}$ at either endpoint by its partial sum loses at most that relative amount as well, by the exponential moment of a Poisson variable of mean $z(x)$. Integrate the three pointwise comparisons over both endpoint gauges. Thus
$$
                     l_*^3 R(x,y)\le R_*(x,y)\le R(x,y).
$$
Consequently $\|R_*-R\|\le1-l_*^3$ by applying the absolute kernel bound to absolute input values. Min-max and testing the positive top put the top of $R_*$ in $[l_*^3,1]$ and every ordered level within $1-l_*^3$ of the corresponding true one. By Gram duality, dividing by that top gives the $\theta_i$, changing each by at most a further $1-l_*^3$. The crude universal bound $1-\rho_i\ge e^{-12\beta N}$ for $i\ge1$ in [EC310 §3](code310.md) now gives the first assertion. For the second, integrate the pointwise bounds in a cyclic product, using the diagonal at $t=1$, then divide by the top power in $[l_*^{3t},1]$. This establishes (6) without a positivity claim on the operator difference.

The list has at most $\binom{B_*+4N}{4N}$ elements. In particular (6) controls a vanishingly small loss even if one asks about a mode invisible in a predetermined packet. This is a comparison at every finite side. It yields **no** uniform lower of order $1/m$ on the matrix losses. The finite heat target on $s=2t$ is to bound $2\log\sum\theta_i^t-\log\sum\theta_i^{2t}$ by $\log(50/41)-\delta$ for one $\delta>0$ at fixed positive $t/m$ on the chosen tuning. The error in this difference is at most $-12t\log l_*$. For a transfer with many high levels a first-level comparison alone would not bound this heat.
