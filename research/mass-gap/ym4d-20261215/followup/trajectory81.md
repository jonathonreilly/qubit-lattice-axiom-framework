# TC81. A concentration bound simultaneous in the noise duration

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof using [FP81 (2)](path81.md). No independent check.

In [CI62](circle62.md) run a **single** four-row product heat path starting from the ordinary doubled circle. Use both short pairings on this path. In [FP81 §4](path81.md) put
$$
 H_t=\int_0^t v_s(Y_s)\,ds,\quad J_t=\int_0^t r_s(Y_s)\,ds,\quad
 I_t=H_t+J_t,\qquad
 C_t=\log\frac{\sqrt{P_tP'_t}}{A_0 U_t}(Y_t).
$$
Thus $I_t$ integrates the average of the two squared force differences from the ordinary long posterior. All four rows are noisy. The scalar $C_t$ is nonnegative by Cauchy for the heat channel applied to $\sqrt{P_0P'_0}$. It starts at zero and tends to $D_B=2G_B-G_{2B}$. It need not be increasing on a sample path.

## 1. Terminal and uniform bounds

For every $0<T\le\infty$ with $C_\infty=D_B$,
$$
 \boxed{\begin{gathered}
 E(I_T\mid Y_T)=C_T,\qquad
 \operatorname{Var}(I_T\mid Y_T)=2E(J_T\mid Y_T)\le 2 C_T,\\
 \Pr\{|\sqrt{I_T}-\sqrt{C_T}|\ge a\mid Y_T\}\le 2e^{-a^2/4}
                       \qquad(a>0).
 \end{gathered}}                                                    \tag{1}
$$
At infinity omit the conditioning. Moreover with probability at least $1-2e^{-u}$ for $u>0$, **simultaneously** at every $t\ge0$,
$$
         \boxed{\quad |I_t-C_t|\le 4\sqrt{D_B u}+8u.\quad}         \tag{2}
$$
These bounds have no short-noise restriction, prefactor in the number of links or mesh of observation times. For example if $D_B\to\infty$ along any family, the entire trajectory in (2) divided by $D_B$ has vanishing discrepancy in probability. This statement about the discrepancy does not say the integrals themselves are small. It concerns the symmetrized force test.

## 2. Proof

For finite $T$, (2) of FP81 holds also for every real $\lambda$. Indeed the same finite-time calculation uses a bounded potential of either sign, since the log densities are smooth and the geometry fixed. Carry the terminal test to get
$$
        E[\exp(\lambda I_T-\lambda^2 J_T)\mid Y_T]=e^{\lambda C_T}. \tag{3}
$$
At infinity all three densities tend exponentially to one in first derivatives and value at each fixed geometry. For instance use the product sphere heat expansion, whose positive first eigenvalue is three, and apply a fixed unit of heat to bound the first derivatives by the second norm on the compact product. This gives deterministic finite bounds on both integrals up to infinity at that geometry. Thus the unconditional formula passes to infinity for every real $\lambda$. Two derivatives of (3) at zero give the first line of (1). Since $0\le J_T\le I_T$, we have
$$
              E[e^{(\lambda-\lambda^2)I_T}\mid Y_T]\le e^{\lambda C_T}.
$$
For the upper tail at $b>C_T$ use $\lambda=(1-C_T/b)/2$ and Markov, obtaining $\exp[-(b-C_T)^2/(4b)]\le\exp[-(\sqrt b-\sqrt{C_T})^2/4]$. The same value of $\lambda$ is negative at $0<b<C_T$ and gives the lower tail there. Use a countable dense set of parameters and continuity for the random choice, and decrease $b$ to zero for an atom at zero. This proves (1).

For (2), first fix a finite $T$. Read the path **backwards** from $T$ and use the filtration of all readings from $T$ down to $t$. Then
$$
       Z_t=\exp\{\lambda(I_T-I_t+C_t-C_T)-\lambda^2(J_T-J_t)\}
$$
is a positive martingale starting at one. Indeed apply (3) at an earlier time $s<t$, separating off the potential from $s$ to $t$ and conditioning at $s$. The future after $s$ is conditionally independent of the past given $Y_s$, so the initial exponential through $s$ may be replaced by $e^{\lambda C_s}$ when conditioning on the path from $s$ onwards. Conditioning next on the readings from $t$ onwards gives precisely the formula at $t$. The deterministic-time identities prove the maximal inequality first on finite grids, then on the interval by continuity.

Use both signs of a deterministic $\lambda>0$. With probability at least $1-2e^{-u}$,
$$
 \big|I_T-I_t+C_t-C_T\big|\le\lambda (J_T-J_t)+u/\lambda
                              \quad(0\le t\le T).                 \tag{4}
$$
The same bound holds with $T=\infty$. Take integer $T$ tending to infinity. The event of success infinitely often has probability at least $1-2e^{-u}$, and convergence in (4) on this event suffices for every finite $t$. At $t=0$ this gives $I_\infty\le(D_B+u/\lambda)/(1-\lambda)$ for $0<\lambda<1$. Subtract (4)'s signed quantities at $0$ and $t$ and use $J_\infty\le I_\infty$. Thus
$$
            |I_t-C_t|\le 2(\lambda D_B+u/\lambda)/(1-\lambda).
$$
With $\lambda=1/(1+\sqrt{1+D_B/u})$ the right side is $4u(1+\sqrt{1+D_B/u})\le 4\sqrt{D_B u}+8u$. This proves (2).

## 3. What happens on one bridge

The same proof works conditional on the two fixed pins of FP81, with just **one** noisy intervening row, taking $C_\infty=-\log h(x,z)$ and the corresponding normalization $h$ at all times. On this path $E[\exp H_\infty\mid x,z]=1/h$. For the probability obtained by multiplying the conditional law by $h\exp H_\infty$, the chance of $H_\infty<-\log h-u$ is at most $e^{-u}$ by direct integration. The pin pairs where a large force integral is likely under the full weighting can be rare before weighting, as quantified in FP81 (5).

In the four-row case (2) leaves $C_t$ at intermediate noise uncontrolled in absolute size. Its expectation is the mean integrated force in CI62, and its exponential has mean $A_t/A_0$. A bound on the error between these **random** records at all times cannot replace a bound on their absolute levels or propagate a zero-noise derivative to positive noise.
