# PA122. A posterior on permutations detects the first Wilson level

21 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working proof on one lineage. Independent review, the physical estimate and interacting identification are open. No empirical or framework premise.

## 1. Keep the two lists of rows, forget their pairing

Use [NZ119 §1](neutral119.md)'s isotropic pure four-dimensional Wilson SU(2) with probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$, $\beta>0$, finite periodic spatial side $s\ge4$, both magnetic halves, all time links, actual Perron division. Use either ordinary or neutral throughout. In the latter case insert the spatial center average at **each** crossing before weighting. Write $R$ for this operator, $K_l$ for the kernel of $R^l$, $Z_l$ for its trace and $1=r_0>r_1\ge\cdots\ge0$ for the eigenvalues of $R$, including multiplicities. At an even integer $b\ge2$ use precisely the $2b$ circle. Set
$$
 z=Z_{2b},\qquad \mu(x)=K_{2b}(x,x)/z,\qquad
 P(x,y)=K_b(x,y)^2/z,\qquad J=P/(\mu\otimes\mu).
$$
These densities use spatial Haar. Two integrations over the temporal transports give the pointwise square for antipodal rows, even in the neutral version. All kernels are strictly positive, with bounds at each fixed cutoff. No uniform lower is used.

Take $n$ independent such circles. Uniformly scramble the list of second rows and forget the scrambling. Given just the resulting lists $X,Y$, let $A_{ij}$ be the posterior probability that $Y_j$ was paired with $X_i$. The weight of a possible permutation $\pi$ is proportional to
$$
                  \prod_i K_b(X_i,Y_{\pi(i)})^2 .
$$
Both arcs use the **same** pairing and separate interiors. Let $H_{ij}=\sqrt{A_{ij}/n}$ entrywise and write its singular values in decreasing order starting at $\sigma_0$, padded by zeros. The following estimate includes all levels at once. For any integer $2\le d\le b$, put $B=Z_d$, $\alpha=1-d/(2b)$. Pick $n$ uniformly from $1,\ldots,N$, independently of the fields. With an absolute constant,
$$
 E\sup_{j\ge0}|\sqrt z\,\sigma_j-r_j^b|^2
 \le C B(z/N)^\alpha\min\{1+\log N,1/(1-\alpha)\}.               \tag{1}
$$
The simpler choice $d=b$ costs $O(B^{3}\epsilon^{-4})$ circles for root mean square error $\epsilon$, since $z\le B$. The shorter trace is only an upper used in the proof. The sampling procedure in §4 uses no oracle for the Perron vector, return diagonal, partition function or pair probabilities. This test uses one conditional law on whole permutations. Its circle count can exceed the pin count of [TH119 §5](theta119.md), which uses separately queried pair weights.

## 2. Price of conditioning on the whole assignment

Relative to $\mu^{\otimes 2n}$ the true lists have density
$$
 L_n=\frac1{n!}\sum_{\pi}\prod_i J(X_i,Y_{\pi(i)}),\qquad
 D_n=E\log L_n\ge0,\qquad L_0=1,\quad D_0=0 .
$$
Deleting row $i$ and column $j$ gives $L_{n-1}^{-i,-j}$. For $a_{ij}=A_{ij}/n$,
$$
 a_{ij}=\frac{J_{ij}}{n^2}\frac{L_{n-1}^{-i,-j}}{L_n},\qquad
 E\sum_{ij}a_{ij}\log\frac{a_{ij}}{J_{ij}/n^2}=D_{n-1}-D_n.          \tag{2}
$$
Indeed picking $i,j$ with probability $a_{ij}$ amounts to choosing one true pair uniformly. The retained lists after that deletion have law $L_{n-1}$. Conditioning only on the chosen two rows would miss the quotient. Equivalently the expected relative entropy of $a$ against the uniform law on the $n^2$ cells, averaged over the random $n$, is $D_1-D_N/N$.

The comparator $J_{ij}/n^2$ need not sum to one. Its expected mass involves an uncontrolled order-two moment. Use $c_{ij}=(J_{ij}\wedge n)/n^2$ instead. From $(\sqrt a-\sqrt c)^2\le a\log(a/c)-a+c$ and (2), at fixed $n$,
$$
 E\|H-\sqrt c\|_{\rm HS}^2\le D_{n-1}-D_n+
 E_P\left[\log^+(J/n)+(J\wedge n)/n\right].                      \tag{3}
$$
The expected sum of $c$ over the nonmates is at most $1-1/n$, since after restoring the true order those rows have independent marginals. True mates give the last mass term. No independence between cells has been used.

Set $w(x)=K_b(x,x)/K_{2b}(x,x)$. Kernel Cauchy and log convexity on the diagonal give
$$
 J(x,y)\le z w(x)w(y),\qquad
 E_\mu w^{2\alpha}\le B/z,\qquad
 E_P J^\alpha\le B z^{\alpha-1}.
$$
For the second bound apply Hölder to the spectral sum at $b$ between $d$ and $2b$, with weight $1/(2\alpha)$ on $d$. For the third use Cauchy on the two marginals of $P$. Using $\log^+u\le u^\alpha/\alpha$ and $1\wedge u\le u^\alpha$, the bracket in (3) has mean at most $3B z^{\alpha-1}n^{-\alpha}$. Summing (3) over $n$ leaves $-D_N\le0$. This is the reason for the random size. There is no assertion of monotonicity of $D_n$.

## 3. Simultaneous spectral comparison

Use the feature $v_x=K_{b/2}(x,\cdot)/\sqrt{\mu(x)}$. Then
$$
 E_\mu v_x\otimes v_x=R^b,\qquad \|v_x\|^2=z w(x),\qquad
 \langle v_x,v_y\rangle=\sqrt{zJ(x,y)} .
$$
For analysis alone truncate to $u_x=v_x1_{\{w\le t\}}$, $t=\sqrt{n/z}$. The removed mass $p$ is at most $B z^{\alpha-1}n^{-\alpha}$. Write $F_{ij}=\langle u_{X_i},u_{Y_j}\rangle/n$. On two retained rows it equals $\sqrt{zc_{ij}}$. On the other entries the expected total squared error is at most $4zp$. Indeed the nonmates cost at most $zP(\text{one removed})\le2zp$ by integrating $J$ against the product law. On mates use the cap $n$ first and then their actual law.

Let $M=E_\mu u_x\otimes u_x$, and let $M_X,M_Y$ be the two empirical covariances with denominator $n$, without subtracting a mean. Then
$$
 \|M-R^b\|_{\rm HS}^2\le zp,\qquad
 E\|M_X-M\|_{\rm HS}^2\le n^{-1}z^2 t^{2-2\alpha}E_\mu w^{2\alpha}
 \le B(z/n)^\alpha .
$$
The first square integrates $zJ$ over two removed rows under product measure. The second uses independence within one list. The other list has the same estimate, though the two lists are dependent.

Write $e=\|M_X-M_Y\|$. The squared singular values of $F$ are the eigenvalues of $M_X^{1/2}M_Y M_X^{1/2}$, apart from padded zeros, by taking the two empirical feature maps. This operator lies between $M_X^2\pm e M_X$. The upper gives $\sigma_j(F)\le\lambda_j(M_X)+e$. For $\lambda_j(M_X)>e$ the lower on the first $j+1$ eigenvectors gives $\sigma_j(F)\ge\lambda_j(M_X)-e$, and otherwise this is automatic. Combine with the variational perturbation bounds, (3), and
$N^{-1}\sum_{n=1}^N n^{-\alpha}\le N^{-\alpha}\min(1+\log N,1/(1-\alpha))$
to obtain (1).

## 4. A finite cut on actual conditional partners

Put $M'=HH^\top$, $\lambda=\sigma_0^2$, let $f$ be its positive unit Perron vector and define
$$
 q_{ik}=\frac{f_i f_k}{n\lambda}\sum_j\sqrt{A_{ij} A_{kj}},\qquad
 \Phi=\min_{0<\sum_{i\in C} f_i^2\le1/2}
 \frac{\sum_{i\in C,k\notin C} q_{ik}}{\sum_{i\in C} f_i^2}.
$$
Use $\Phi=1$ at $n=1$. Here $q$ has both marginals $f_i^2$. The entries compare the candidate mate laws of two rows while the **same two complete lists** are given. The sum in $q$ is the affinity of the two mate laws. A single permutation gives distinct rows different mates with certainty. The finite Cheeger estimate yields
$$
            \Phi^2/2\le 1-(\sigma_1/\sigma_0)^2\le2\Phi .          \tag{4}
$$
Indeed the reversible transition $q_{ik}/f_i^2$ is similar to $M'/\lambda$. Use a centered indicator for the upper. For the lower take a second eigenfunction, choose its sign so its positive part $g$ has mass of support at most a half, and test against $g$. Monotonicity and the unit Lipschitz bound of the positive part give
$\frac12\sum q_{ik}(g_i-g_k)^2\le [1-(\sigma_1/\sigma_0)^2]\sum f_i^2 g_i^2$.
Integrating cuts of $g^2$ gives $\Phi\sum f_i^2 g_i^2\le\frac12\sum q_{ik}|g_i^2-g_k^2|$. Cauchy gives (4).

At $s=m^{12}$, $S=s/m$, suppose the early neutral estimate $Z_d\le B_0$ with $d/m\sim C_*\log S$, $\log B_0\le S^{\delta+o(1)}$, $0\le\delta<1$. Use even $b\asymp m S^a$ for $0<a<1-\delta$ and $N=\lceil B_0^3\log^4(2S)\rceil$. Then (1) gives $\sigma_1/\sigma_0-r_1^b\to0$ in probability, by applying (1) with its trace index set to $b$, since $z\le Z_b\le Z_d\le B_0$. One may instead save copies by using the actual $d$ in (1), with
$$
 N=\left\lceil B_0^{1+1/\alpha}(1+\log(B_0 S))^{2/\alpha}\right\rceil .
$$
Indeed $B(z/N)^\alpha\le(1+\log(B_0 S))^{-2}$ and $\log N=O(1+\log(B_0 S))$. Here $1+1/\alpha\to2$ for $a>0$. Both choices retain the random size. Consequently a fixed $\kappa>0$ with
$$
                \liminf\Pr(\Phi\ge\kappa)>0                         \tag{5}
$$
suffices for $-m\log r_1\ge c S^{-a}$, $c>0$. Conversely such a rate implies (5) for some fixed $\kappa$ with probability tending to one. In particular for $a>0$ the cut at one late physical scale avoids requiring $Z_{2b}$ close to one. A constant physical lower at $a=0$ can be tested with (1) at $b\asymp m$ using its own trace budget, or allow a small positive exponent slack. Keep the other inputs of NZ119 for any conclusion about matched observables. No part proves the early heat estimate.

**Next test.** Show on a positive fraction of these list pairs that no subset of Perron mass at most a half sends almost all its weight to itself under $q$. One sufficient trial is a common nonnegative symmetric array $l_{ik}\le\sum_j\sqrt{A_{ij}A_{kj}}$ retaining the cut bound after replacing the sum by $l_{ik}$, with the original $\lambda,f$. For example use only the part $\sum_j\min(A_{ij},A_{kj})$ given by the largest agreement probability under a coupling of the two conditional mate laws. This uses the common mass at each index, followed by disjoint residuals. Independent draws instead give the dot product. Check the loss in this replacement before trying a uniform minorization. A bound for a typical fixed subset chosen before seeing the lists does not cover the minimum.

**Sampling price.** With $M_*$ conditionally independent full permutations on the given lists, use their edge frequencies in $H$. The expected squared Hilbert–Schmidt change given the lists is at most $n/M_*$, since $(\sqrt{p'}-\sqrt p)^2\le(p'-p)^2/p$ for $p>0$. Thus $M_*/(N B_0)\to\infty$ suffices for the spectral ratio at the above scales. This does not estimate each small cut relatively. Repeating the forgotten original matching gives a scaled permutation matrix with ratio one for $n\ge2$. For exact posterior draws propose a uniform permutation, two independent reference bridges with the specified ends at each edge, including all internal Haar variables and any neutral center choices, and accept with the raw Wilson weight. There are $12bns^3$ plaquette units with halves counted, so expected proposals are at most $\exp(24\beta bns^3)$. This prices one full permutation. For the outer lists one ordinary or neutral circle at a time costs at most $\exp(24\beta b s^3)$ proposals in expectation. No efficiency is claimed.

## 5. Controls and scope

The zero-deleted massless Bose gas violates the early estimate by [GA30](activation30.md), since at period $C_*\log S$ in physical units there are order $(S/\log S)^3$ nonzero modes with bounded thermal energy. A positive binary reset at physical energy $S^{-2}$ has bounded heat and $r_1^b\to1$ here, so $\Phi\to0$ in probability, even when its stationary rare mass vanishes arbitrarily fast. Conversely a binary reset with fixed physical rate passes the late test. For independent pairs unrelated to the opposite row, the posterior is uniform and $H$ has rank one regardless of the physical transfer. Replacing the true list law that way would erase the hidden state.

To see why a second moment of $J$ cannot simply be charged to $B$, fix even $b$ and for each $k$ take a diagonal matrix with entries $1,k^{-1/b}$, the latter $k$ times. With its own antipodal law, $Z_b=2$ and $E_{\mu\otimes\mu}J^2=k+1$, by exact agreement of the two labels. Add a sufficiently small positive constant to every entry and divide by the top eigenvalue. By finite-dimensional continuity this gives strictly positive definite, entrywise positive transfers with $Z_b\le3$ and moment at least $k$. This tests the method outside Wilson.

## 6. A finite range of relative weights suffices for every split

The minimum at equal priors in §4 might lose too much. Here is a test with a controlled loss, without the weights $f_i$. For any $t\in\mathbb R$ and $T>0$ form
$$
 L_{ik}(t)=\sum_j\min(e^t A_{ij},e^{-t}A_{kj}),\qquad
 W_T=\frac1{2n}\int_{-T}^{T} L(t)\,dt.
$$
Use the same lists for all $i,k,t$. Each entry of $L$ is the unnormalized Bayes error for deciding which of two left rows supplied the observed mate index, with prior weights $e^t,e^{-t}$. Splitting at the intersection of the two exponentials gives $\frac12\int_{\mathbb R}\min(e^t a,e^{-t}c)dt=\sqrt{ac}$. The two tails cost at most $e^{-T}(a+c)/2$. Consequently $W_T$ is symmetric nonnegative entrywise and $\|W_T-M'\|\le e^{-T}$ by absolute row sums. No positive semidefinite order is needed.

Let $\Lambda_T$ denote the largest eigenvalue of $W_T$, and $D_T$ the maximum over all partitions of the indices into two classes of the smaller of the two largest eigenvalues of their principal submatrices, using zero for the empty class. At $n\ge2$,
$$
 \frac{\lambda-\sigma_1^2}2-2 e^{-T}
       \le \Lambda_T-D_T
       \le \lambda-\sigma_1^2+2e^{-T}.                             \tag{6}
$$
Indeed in $M'$ the two nodal sets of a real second eigenvector have compressions of norm at least $\sigma_1^2$ by entrywise positivity. Add zero coordinates arbitrarily. For any split the sum of the two compressed top eigenvalues is at most $\lambda+\sigma_1^2$, by expanding two orthogonal supported unit vectors in an eigenbasis. The norm error applies to **every** principal submatrix at once. A class contributing at least $\lambda/2$ to the top of its $W_T$ compression must contain at least $n\lambda/2$ rows, since $W_T\le M'$ entrywise and $M'$ has diagonal $1/n$. This count is valid even if stationary mass tends to zero.

At the scales of (5) set $T=\log(B_0\log(2S))$. Since $z\lambda\to1$ in probability, $e^{-T}=o_{\Pr}(\lambda)$. Thus the same rate is equivalent up to constants to a fixed positive fractional gap $(\Lambda_T-D_T)/\Lambda_T$ with probability bounded below. In particular one can attack just this finite interval of posterior decision costs, ruling out two disjoint classes of size at least $n/(4B_0)$ both retaining $(1-\epsilon)\Lambda_T$ for one small fixed $\epsilon>0$. At a mesh of width $\eta$ on this interval, replacing each integrand by its midpoint changes every entry by factors in $[e^{-\eta},e^\eta]$. By nonnegative top eigenvectors the same is true of every compressed top value. A small fixed mesh therefore suffices for a fixed margin. Small additive errors per individual decision would require separate accounting.

## 7. Sources and boundaries

Used the [saved OpenAI reading](reading-openai.md) and [TM121 §5](transfer121.md), then read the following primary passages in OpenAI's dated preprints. These are targeted comparisons. No result about arithmetic, validated proofs or the zeta function is assumed or audited. The first, third and fourth passages were read via the indexed full manuscript texts, the other two via the original raw build sources on main. No unofficial mirror used.

* [Euclidean geometry in the asymptotic spectrum of tensors, §10.4 before and through (10.1)](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026). The routing sum exposes each permutation tag and charges all discarded selectors on common ports. In (2) forgetting the permutation requires the whole sum over the remaining assignments. Repetition of the original assignment would give the wrong test.
* [Arithmetic tensor geometry, build/main.tex 445–482](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L445-L482). The Frobenius loss on a perturbed identity controls the size of a surviving minor before using divisibility. Here the size estimate concerns the full singular list after the entrywise square root. Real Wilson weights have no supplied divisible error.
* [Adelic comparison for tensors and Hodge filtrations, §A8, “Simultaneous selection” before §A9](https://github.com/openai/math/tree/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026). Integer multiplicities in one product test lead to nonnegative combinations and a common family of measures by separation. Separate optimizers for every requested split would not certify (6).
* [Simultaneous adelic comparison and arithmetic tensor geometry, §2.1, proof of Theorem 1.3](https://github.com/openai/math/tree/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026). Compatibility is closed on the product of the restricted levels. After diagonal extraction, a common scale-one law is dilated to every scale. In (6) the deterministic norm estimate works for all subsets and every prior range on a single list pair. There are no finite places or arithmetic integrality assertions here.
* [The extended Riemann hypothesis for Dedekind zeta functions, build/main.tex 5797–5830, 5844–5868](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5797-L5868). Shifting all intercepts for one signal controls a sum of activation rates without summing separate envelope errors. The next proof uses one choice of scale on all signals. Our common truncation at $T$ costs one operator error, with no factor for the number of partitions.

For related permutation-mixture comparisons see Yanjun Han and Jonathan Niles-Weed, [Approximate independence of permutation mixtures, pp. 1–2 and 41–42](https://arxiv.org/pdf/2408.09341). Their mixture and independent counterpart share one-coordinate laws. Equation (2) instead deletes one true matched pair from two lists and keeps the likelihood of both remaining lists. The finite spectral and cut bounds above are proved directly. Searched the working gap record at 4a2064b3, related assignments and thermal pin tests [TP117](tensor117.md), [GP117](tensor117plus.md), [TH119](theta119.md), [L29](lift29.md), and open PRs with this branch as head for “permutation” and “posterior” (no returned PR). No priority inference.

[Finite enumeration](tensor122.py) with Python 3.12.16 checked (2)–(4), (6), all splits through four copies, the two unequal-mass binary resets and the rank-one control, and small positive perturbations of the diagonal example in floating point. It printed “PA122 finite enumeration passes.” These diagnostics test no Wilson integral or scaling hypothesis.
