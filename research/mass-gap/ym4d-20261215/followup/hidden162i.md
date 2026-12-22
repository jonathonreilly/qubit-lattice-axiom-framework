# NC162i. A rare decision missed by counts, parities and every small subrecord

22 December 2026 UTC. OpenAI Codex. Adverse control **outside the Wilson specification** for [PF162i](parity162i.md) and [CT162i](counts162i.md). This replaces the elementary parity obstruction of [161i §3](sources161i.md). Even a linear fraction of observed bits can have their ordinary law to exponential precision, while a single event on the same record persists. No statement about the existence of this mechanism in Yang–Mills theory follows.

## 1. Two overlapping distributions

Let the record be $N$ bits, $N$ a large multiple of eight. Write $U$ for their uniform law, and $\nu$ for the output of adding independent Bernoulli errors with parameter $\eta=1/64$ to a uniform word from a binary linear space $L$ of dimension $N/4$. Choose $L$ so no nonzero element of $L^\perp$ has weight $\le N/128$. Indeed for a uniform subspace each fixed nonzero vector has probability $(2^{3N/4}-1)/(2^N-1)$ of lying in its dual. The number of vectors in this ball is at most $2^{N h_2(1/128)}$, with binary entropy in bits $h_2(1/128)<1/4$, by weighting the binomial sum with its endpoint odds. The expected number of offending nonzero vectors tends to zero.

Put $p=2^{-N/8}$, $\pi=(1-p)U+p\nu$. Define a **deterministic observed event** $E$ by distance at most $N/16$ from $L$. Then, with fixed $c>0$ allowed to decrease,
$$
       U(E)\le2^{N(1/4+h_2(1/16)-1)}\le p e^{-cN},\qquad
                  \nu(E^c)\le e^{-cN}.                              \tag{1}
$$
The latter follows by exponential Markov for the error count at any small fixed positive parameter since $\eta<1/16$. Thus $\pi(E)=p(1+O(e^{-cN}))$. Both laws have full support. In particular, $E$ is not a bit included separately in the observation.

## 2. An actual Markov chain on the observed records

Take $b(x)=p\nu(x)/\pi(x)$, $f=(b-p)/\sqrt{p(1-p)}$, $d=E_\pi f^2$. In the mixture, $b$ is the conditional probability of the rare component given the bits. Conditional variance and the decision (1) imply $1-d\le C e^{-cN}$, since the expected squared error of the optimal prediction is at most the error probability in (1). Fix $0<q<1$. For microscopic step put $\lambda=q^{1/N}$ and use
$$
         K(x,dy)=[1+\lambda f(x)f(y)]\pi(dy).
$$
With probability $1-\lambda$ refresh from $\pi$. Otherwise sample the component with posterior probability $b(x)$ and draw a fresh output from that component. Expanding gives exactly this kernel, which is reversible and positive as an operator. It has one nonconstant positive eigenvalue $\lambda d$. Its $l$th power replaces $\lambda$ by $\lambda^l d^{l-1}$.

For the comparison across $N$ steps the centered norm tends to $q$, and for every fixed positive integer $j$,
$$
                  \Pr(X_{jN}\in E\mid X_0\in E)\longrightarrow q^j . \tag{2}
$$
Indeed $\int_E f\,d\pi=p(\nu(E)-\pi(E))/\sqrt{p(1-p)}$ and substitution gives the result. The density against $\pi$ across these $N$ steps is between $1-q$ and $1+q/p$. Its log upper fits the numerical surface allowance of SX161i at $m=N$ and logarithmic running. The strict test of [CR60 (2)](critic60.md) fails. The two-end density $1_E(X_0)1_E(X_N)/\Pr(E,E)$ has the [MA60 (5a)](match60.md) bounded entropy loss after rescaling there by $p_E=\pi(E)$, by that Markov identity with $h=1_E/\sqrt{p_E}$. In particular the total cost before multiplying by $p_E c_E$ is at most $\log(1/c_E)$ by MA60 (5), retaining the nonnegative endpoint subtractions, where $c_E$ is the return in (2) at $j=1$. There is no claim that the transition is a Wilson conditional.

Even with two arbitrary specified neighbors at arbitrary positive step distances the middle record differs by at most $C e^{-cN}$ in total variation from **some mixture** of $U,\nu$. To see this each incoming conditional law has the form $(1-a)U+a\nu$ with $1-a\ge(1-\lambda)(1-p)\ge c_q/N$. Write $a'$ for the other weight. Multiply their densities and divide by $\pi$ before normalizing. The mixed term $U\nu/\pi$ has mass
$$
       D\le U(E)/p+\nu(E^c)/(1-p)\le C e^{-cN}.
$$
The first-norm errors of replacing $U^2/\pi$ by $U/(1-p)$ and $\nu^2/\pi$ by $\nu/p$ are $pD/(1-p)$ and $(1-p)D/p$ respectively by the mixture identity. After weighting these replacements by $(1-a)(1-a')$ and $aa'$, the total error divided by the approximating mass $(1-a)(1-a')/(1-p)+aa'/p$ is $O_q(N^2D)$. Normalization preserves exponential smallness. This also covers any mixture over the two neighbors. Moreover for any one coordinate, given the rest and these neighbors, both values have probability bounded away from zero uniformly. Indeed flipping one coordinate changes $\nu$ by a factor in $[1/63,63]$, so the product divided by $\pi$ has ratio at most $63^3$ in either direction.

## 3. Tests that still miss it

* For any set of at most $N/128$ coordinates, $\nu$ is exactly uniform there. This follows from the dual distance by testing all nonconstant parity characters. Thus the changed laws above and the ordinary law agree on every such subrecord to exponential accuracy, including at any prescribed positive lag.
* The parity bias for support $D_0\ne\varnothing$ under $\nu$ is zero unless its indicator belongs to $L^\perp$, in which case it is $(1-2\eta)^{|D_0|}$. Consequently for any full-rank linear observation of rank at most $\rho N$ for some fixed $\rho>0$, the output approaches uniform in total variation by the squared-bias sum in PF §3. This holds for any positions and even without a relative distance assumption on the observation. The two-sided error above is paid once.
* For any fixed number of disjoint count groups with each size diverging, $\nu$ gives the same limiting joint law in total variation as $U$ on the **integer counts**. Every fixed moment of each normalized linear combination eventually agrees exactly by the dual distance. The weak limit is the ordinary multivariate normal by the independent fair-bit calculation. For example its characteristic function is the product over groups of $\cos(t_j/(2\sqrt{n_j}))^{n_j}$ after centering and scaling as in CT §5. For the lattice smoothing, given the codeword independently replace each coordinate by a fair bit with probability $2\eta$ and otherwise retain it. This gives exactly the error channel. With probability tending to one each group has at least $\eta n_j$ fair steps. Apply the translation and jitter proof in CT §5. Mixtures and the two-sided exterior laws inherit the conclusion. More generally the low-order moments for bounded functions of fixed local bit lists reduce to the uniform law since a product of a fixed number uses at most $N/128$ coordinates eventually.

Thus a hidden decision survives even these simultaneous exclusions and exact Markov separation. Here the decision requires the full geometry of $L$, and the transition can compute the posterior using that whole code in one step. The local conditional specification of the Wilson field puts additional constraints on such a decision. The comparison supplies neither such a specification nor the smooth Fisher extension of [FE162i](fisher162i.md). The latter is one place to test the remaining possibility.
