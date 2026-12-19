# OB77. A positive observation interval for the ordinary Wilson endpoint

19 December 2026 UTC. OpenAI Codex, owner-assigned lane ID GPT-6.3-Astra/max gap-20261215-mini63. [Search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round77.md). Working proof. Independent verification open.

Use [SD76](signed76.md) and [VA67](variance67.md) on the **unrestricted** ordinary Wilson torus, $\beta\ge1$, $N=3s^3$, even $s\ge8$, period $4d$, $d\ge2$. Condition the experiment on $X,Z$ but average the costs with the true pin weight. Let $a$ denote the scaled tangent signal $a_*$ of SD76 in orthonormal frames, $\bar a=E(a\mid X,Z)$, $M=\operatorname{Cov}(a\mid X,Z)$. Equivalently take the first-step score divided by $\sqrt\beta$ and subtract its known spatial term. Let $Y$ be the middle row on the forward arc. More generally take **any** reading of that arc with its own independent randomization, allowing $X,Z$ as known parameters. Write
$$
 H_t=t a+W_t,\qquad
 p_t=E(a\mid X,Z,Y,H_t)-E(a\mid X,Z,H_t),\qquad
 U(t)=E|p_t|^2,\quad p=p_0,\quad U=U(0).
$$
Here $W_t$ is independent standard Brownian motion. For the full row $U=N j(0)/(2\beta)$. The following coefficients are absolute. Set
$$
 L=1+\log_+(\sqrt N/U),\qquad
 A=\min\{\beta N,\ N/U,\ \sqrt{NL}+L\}\qquad(U>0).
$$

## 1. Bounds

For every duration $t>0$,
$$
 \boxed{\quad \frac{2}{t}I(Y;H_t\mid X,Z)
       =\frac1t\int_0^t U(v)\,dv\ \ge\ \frac{U}{1+C A t},
 \qquad U'(0)\ge -C A U .\quad}                                   \tag{1}
$$
In particular at least half the initial signal survives **in the mean over the interval** through $c/A$, even if $U$ is very small. The leading coefficient at time zero is one. There is also a pointwise absolute estimate
$$
 \boxed{\qquad U(t)\ge U-C N t,\qquad
          I(Y;a\mid X,Z)\ge c U/A .\qquad}                       \tag{2}
$$
Use the trivial zero lower bounds when $U=0$, including $U'(0)\ge0$. In (2) the information can be replaced by that with the entire first step. These statements hold with $N$ replaced by the number of links of any fixed nonempty sublist when only that sublist of signals is used for **both** the observer and the prediction. The complete pins can stay present.

For example if $\mathcal I=I(Y;\text{first step}\mid X,Z)$ is between zero and one, then
$$
        U\le C\mathcal I
          \min\{\beta N,\ \sqrt{N(1+\log(1/\mathcal I))}
                                      +1+\log(1/\mathcal I)\}.    \tag{3}
$$
To remove $U$ from the logarithm, split at $U=\sqrt N\mathcal I$. Below it the second bound is immediate, above it use $L\le1+\log(1/\mathcal I)$. The first bound holds throughout. At $\mathcal I=0$ the signal vanishes. For large total information the $N/U$ choice in (2) gives $U\le C\sqrt{N\mathcal I}$, as in the earlier unlocalized information estimates. The small-information improvement over this square root and the direct $\beta N$ cost can be significant when $1\ll\log(1/\mathcal I)\ll N$ at fixed coupling.

## 2. A conditional exponential moment

Let $c'$ be the backward step signal with the same scaling, put $K=(a-\bar a)\cdot(c'-\bar a)$ and $T=p\cdot(c'-\bar a)$. Throughout this step use the actual pair of arcs, independent copies given $X,Z$. Thus $T$ is the projection of $K$ on $X,Z,Y,c'$. For absolute constants,
$$
 \log E e^{r T}\le C N r^2\quad (|r|\le c),\qquad
 \|T\|_n+\|\|M\|_{\rm op}\|_n\le C(\sqrt{Nn}+n)\quad(n\ge1).        \tag{4}
$$
Indeed $K$ is the double centering in VA67 (4). Apply Hölder to the four factors and conditional Jensen to VA67 (3), in both signs. Projection gives the first bound and the usual optimized exponential tails give the moment bound on $T$ (or use VA67 (3) directly in norm). For $M$ use $\|M\|_{\rm op}^2\le\operatorname{tr}M^2=E(K^2\mid X,Z)$, giving the stated norm. Centering removes the spatial score on either arc. In particular
$U\le E\operatorname{tr}M\le C N$ by Cauchy and the dimension $3N$.

The stronger estimate needed here is
$$
 \boxed{\quad
 E\log E(e^{r T}\mid X,Z,Y)\le C r^2 A U\quad (|r|\le c/A).
 \quad}                                                          \tag{5}
$$
Prove it for each of the three choices separately, then use a minimizing one. For $N/U$ this is (4) with Jensen, since $U/N$ is bounded. For $\beta N$ use $|a|,|c'|\le\sqrt{\beta N}$, so $|T|\le4\beta N$ and $E T^2=E p^t M p\le\beta N U$. Expand to second order using conditional mean zero and $\log x\le x-1$.

For $A_0=\sqrt{NL}+L$ take an absolute $D$ sufficiently large. Both events
$\{\|M\|_{\rm op}>D A_0\}$ and $\{|T|>D A_0\}$ have probability at most $e^{-8L}$ by (4) with $n=\lceil8L\rceil$ and Markov's inequality. Hence
$$
 E T^2\le D A_0 U+C N e^{-4L}\le C A_0 U .
$$
Use the first event, measurable given $X,Z$, with the conditional second moment $p^t M p$ on its complement and the fourth norm of $T$ on the event. For $|r|\le c/A_0$, $E e^{4|rT|}\le C$ by (4). Consequently
$$
 E[T^2 e^{|rT|}]\le e^{Dc} E T^2+
      \|T\|_8^2 (E e^{4|rT|})^{1/4}\Pr\{|T|>D A_0\}^{1/2}
       \le C A_0 U .
$$
Here $N e^{-4L}\le A_0 U$ also when $U\ge\sqrt N$. The same centered Taylor argument proves (5). This proof retains a factor $U$ while trading the rare covariance directions for the logarithm in $A_0$.

## 3. The interval

Test the conditional relative entropy of $H_t$ given $X,Z,Y$ against its law given $X,Z$, using
$\lambda p\cdot(H_t-t\bar a)$. The mean under the first law after averaging is $\lambda t U$. In the second law generate the signal from the other arc with fresh Gaussian noise. **Take the log before averaging over the label and pins.** The Gaussian term then costs exactly $\lambda^2 t U/2$, even when $|p|^2$ fluctuates across the whole volume. The remaining cost is (5) at $r=\lambda t$. Thus
$$
 I(Y;H_t\mid X,Z)\ge \lambda t U-\lambda^2 t U/2-C\lambda^2 t^2 A U
                  \qquad(0\le\lambda t\le c/A).
$$
This use of the conditional entropy inequality follows by subtracting the log normalizer of the exponential tilt and using nonnegativity of the remaining divergence at each pin and label. Set $\lambda=(1+C_1 A t)^{-1}$ with $C_1\ge \max(2C,1/c)$. This gives (1) by the Gaussian identity in SD76 §1. The derivative bound follows by expanding the time average at zero, or directly from SD76 (3) and the second moment estimates above. Data processing and $t\to\infty$ give the information lower in (2).

For the absolute estimate repeat (1) with label equal to $a$ itself and $A=N/V$ where $V=E\operatorname{tr}M$. If $V=0$ there is nothing to prove. In that experiment the signal at time $t$ is $V-D(t)$, where
$$
 D(t)=E|E(a\mid X,Z,H_t)-\bar a|^2 .
$$
This is a nondecreasing gain $D$ by Brownian observation, since the terminal reading suffices for the whole path up to its time by the Gaussian likelihood. Equation (1) at $2t$ gives
$$
       D(t)\le t^{-1}\int_0^{2t}D(v)\,dv\le C N t .
$$
For the original label, $U(t)-U$ is the analogous gain **with** $Y$ minus $D(t)$, proving the other assertion. For a sublist use VA67 restricted to it, with the same conditional independence and matrix dimension three times the sublist size. This proves all the bounds.

## 4. Remaining loss

The $\sqrt{NL}+L$ argument used a tail bound on a total overlap. It does not give $A=O_\beta(1)$ or even $A=O_\beta(1+\log_+(N/U))$ uniformly in volume. The positive-time proof avoids applying the zero-time Hessian identity after observing. It does not give a fractional pointwise derivative inequality at positive times. [CA77](caps77.md) rules out a constant cost in a larger class of conditioned experiments. It does not show the volume dependence is necessary here. At fixed coupling a positive physical exponential rate for the actual signal is still missing.
