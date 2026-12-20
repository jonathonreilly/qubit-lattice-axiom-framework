# PA116. One amplitude factor in the capped prediction estimate

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, critic116. Same-family working argument extending [CR116](critic116.md), [QT115 (2)–(3)](quantile115.md), [CR115 (1)](critic115.md) and [TT62 §§2–4](tensor62.md). No empirical or framework input. Independent verification open.

## 1. Statement

Keep the isotropic four-dimensional pure SU(2) Wilson laws and the two unproved estimates [CR116 (1)](critic116.md) at the same coupling. Let $\kappa\ge0$ satisfy $\rho+2\kappa<3$. Include constants and every gauge-invariant future family of fixed bounded physical support and positive physical buffer with bounded raw second norm and sup norm $\le S^{\kappa+o(1)}$. The $o(1)$ may depend on the family. Then on this matched reflected completion the edge on the whole complement of the simple vacuum is at least
$$
                       (3-\rho-2\kappa)/C .                        \tag{1}
$$
The moving reading of CQ111 (1) at the same coupling gives a nonzero member under its separate inputs. This extends the bounded case even at $\kappa=0$. It does not give an edge on all bounded-raw-second-norm families without an amplitude or tail condition.

Center under the ordinary $s^4$ law, take real and imaginary parts separately, and rescale by a fixed constant so the raw second norms are $\le1$ for both that law and the stationary cylinder. This is possible by CR116 (2), since even the sup norm squared times $\theta$ tends to zero. Take $B\ge2$ with $B=S^{\kappa+o(1)}$ and $|F|\le B/2$ after centering. Use independent private signs $X_i$ of means $F_i/B$ at the translated sites. Predict $F_i$ from earlier signs, equivalently predict $B X_i$.

## 2. Enlarging the blank intervals

Use the grid in CR116 §2 with the single change
$$
     a=\left\lceil A T\log S/(mD)\right\rceil,\qquad
     v=\lfloor A T\log S\rfloor ,
$$
where $A$ is a sufficiently large fixed constant. Thus $a^2=O_A(m/\log^2 S)=o(m)$ and $n=M^3=S^{3+o(1)}$ as before. Consecutive chunks are separated by at least $v$ links including allowance for mark widths. The total array width remains less than $s/4$ in each axis. With $q<1$ such that $Z_T-1\le q$ eventually, choose $A$ so $2A|\log q|>2\kappa+1$. Each transverse split on its own stationary cylinder has information at most
$$
             \log Z_{2v}\le q^{2v/T},\qquad B^2 q^{2v/T}=o(1).
$$
The information bound uses the stationary squared kernel and the trace bound uses the power estimate. This uses the long stationary continuation in a spatial direction. No second observation circle is required. Entropy chain and binary Pinsker bound the sum of squared predictor changes in each string by twice $B^2$ times that information. Transferring the averaged estimates to stationary time via the ordinary cube costs $O(B^2\theta)$ by the bounded predictor comparison applied after dividing by $B$.

Inside a block write $l$ for the predictor of $F_i$ from its earlier block signs, and $A_l$ for its mean over the private coins at fixed field. Under stationary time both have second norm at most one by conditional contraction. Both are bounded by $B$. Thus $f(t)=E_\pi[A_l\tau_{mt}F_i]$ obeys $f(0)=E_\pi l^2$. For both chronological orders the holomorphic half-plane bounds are one by raw contraction, also for reflected or reversed marks by stationary reversibility. At $\Re t=W+\sqrt{\log S}$ they are $o(1)$ by CR116 (3) with $O(B^2\theta)$ in place of $O(\theta)$. Indeed CR113 (1) applies both to $F_i$ and its reversal in $[0,mW]$, since ordinary centering, second norm and sup bound are preserved by that reversal and $B^2\theta\le S^{-16}$ eventually.

In CR116 (4) expand $l/B$ and use $F_i/B$ as the displaced mark. Every group now has sup norm at most one. The tilted comparison errors per term are still $O(\theta)$ before taking the eighth root, which is absorbed for every degree $k\le m d_0/10$ by (2) there. Restore $B^2$ after the polynomial construction per term. The total log bound is $L=O(1+a^2+\log B)=o(m)$ with $\log(2+L)=O(\log S)$. The vertical error $\exp(L+O(1)-c m\sqrt{\log S})$ and horizontal log contribution $O((1+L)e^{-c'(\log S)^{3/2}})$ in that proof both tend to zero. This yields $\max E_\pi l^2=o(1)$. Together with the two transverse changes, the full predictors $p_i=E_\pi[F_i\mid X_{<i}]$ satisfy $\sum_i E_\pi p_i^2/n=o(1)$.

## 3. Condition the reverse moment on the opposite endpoint

Put $P_i$ equal to the coin average of $p_i$ at fixed field, $D_i=F_i-P_i$, and $U^2=\sum_i|D_i^{\rm opp}|^2/n$ on the reflected record across the time gap $d$. By Jensen and conditional projection,
$$
 E_\pi D_i^2\le E_\pi(F_i-p_i)^2=E_\pi F_i^2-E_\pi p_i^2\le1,
 \qquad E_\pi U^2\le1 .
$$
Let $P_d,Q_d$ be the stationary and ordinary $T$-periodic endpoint laws at lag $d$, with the same separate stationary exterior channels attached as in QT115. Let $Y$ be the endpoint producing the opposite record. Write $\Gamma=dP_d/dQ_d$ on the augmented law including endpoints. Then
$$
   E_{P_d}[\Gamma\mid Y]\le Z_T,\qquad
   E_{Q_d}[\Gamma^2 U^2]=E_{P_d}[\Gamma U^2]\le Z_T .               \tag{2}
$$
Indeed, extend the stationary path starting at $Y$ to duration $T/2$. The half-path likelihood relative to the circle is $Z_T/k_{T/2}(Y,Z)$, with $Z$ the new endpoint. The stationary conditional mean of $1/k_{T/2}(Y,Z)$ is one by strict positivity. Conditional on both endpoints at lag $d$, the mean of $k_{T/2}(Y,Z)$ is $k_{T-d}(Y,X)$. Jensen and $\Gamma=Z_T/k_{T-d}(Y,X)$ give the first bound. Given $Y$, the opposite exterior is conditionally independent of $X$ under $P_d$, which proves the second. This estimate would not follow from an unconditional second moment alone.

For the changes of **plus probabilities** after adding the opposite record, keeping the same earlier signs, write $J$ for the sum of the squares. QT115 §2 gives $J\le\min(n,(L_d)_+)+W_0$ with $E_{P_d}W_0\le6+\log Z_T$. Change law on the first summand only and use (2). Cauchy on each summand gives
$$
 E_{P_d}[\sqrt{J/n}\,U]\le
   \sqrt{Z_T A_n(d)/n}+\sqrt{(6+\log Z_T)/n}.                       \tag{3}
$$
The stationary reflection identity, conditioning on earlier signs and the opposite record, now yields
$$
 \frac1n\sum_i\langle V(D_i),R^dV(D_i)\rangle
 =\frac1n\sum_i E_{P_d}[(B X_i-p_i)D_i^{\rm opp}]
 \le 2B E_{P_d}[\sqrt{J/n}\,U].
$$
Here $2B$ converts the probability change to the mean change for $B X_i$. The second moment in (2) saves the further factor $B$ that a sup bound on $U$ would charge. Since $\sum_i\|V(P_i)\|^2/n=o(1)$, the direct-sum triangle inequality and (3) give
$$
 \|\mathbf1_{[0,E]}(-m\log R)V(F)\|
 \le o(1)+O\!\left((B^2 e^{2dE/m}(1+A_n(d))/n)^{1/4}\right).
$$
This tends to zero for $CE<3-\rho-2\kappa$ by WT115 (2). As in CR116 take a common countable subsequence or free ultralimit, passing fixed-delay products first. The volume comparisons cost $O(B^2\sqrt\theta)=o(1)$ by FT112 §5, and the buffer gives time continuity. Applying the spectral theorem after refinement proves (1), including any normalized nonzero survivor after a wait within that completion.

One may also include families approximable in raw second norm by this amplitude class on the common laws. This follows by reflected contraction and density. A rare normalized event of probability $e^{-m}$ would cost order $e^{m/2}$ in amplitude before clipping, so no such approximation follows from a bounded second moment alone. The independent massless oscillator comparison still violates the early power, and the sign of energy $m^{-1/2}$ still passes the two costs but fails CR116 (3) if visible locally. Test the conditional reverse moment before extending (3) to side records using both endpoints.

**Why the conditioning and the amplitude matter.** Take a symmetric two-state chain with nontrivial eigenvalue $r\in(0,1)$. Replacing the opposite-only weight by $U^2=2\,1_{\{X\ne Y\}}/(1-r^d)$ on the endpoint pair still gives $E_P U^2=1$, but $E_Q\Gamma^2 U^2=Z_T/(1-r^{T-d})>Z_T$. The opposite-only requirement in (2) cannot be discarded.

For a transfer comparison take $N=S^3$ independent stationary Bernoulli coordinates of parameter $p=e^{-m^{1/4}}$ with one-step kernel $\Pi_p+e^{-g/m}(I-\Pi_p)$ for fixed $g>0$, written in symmetric Perron coordinates. Here $\Pi_p$ averages with the stationary weights. Then $Z_T=(1+e^{-gT/m})^N\to1$. The ordinary rare probability per bit is $(p+(1-p)e^{-gT/m})/(1+e^{-gT/m})$. Hence every raw deficit is at most the mutual information and in turn at most $N$ times the binary entropy of that probability, which tends to zero. The centered standardized bit has stationary norm one, energy $g$ and amplitude of order $e^{m^{1/4}/2}$. Even its ordinary second norm tends to one. A fixed buffer just damps it by a fixed factor. Choosing $g<3/C$ defeats the raw extension based on these scalar tests alone. This example has no Wilson four-axis comparison. It identifies a missing implication, without supplying a Wilson counterexample.
