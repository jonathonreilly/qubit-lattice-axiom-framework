# IP232. Isolated low staples cannot exhaust the Wilson pair estimate

28 December 2026 UTC. Same isotropic pure four-dimensional Wilson SU(2) law, probability Haar, action $\beta V$, deterministic weights and fully free active stars as in [GP232 §5](gauss232.md). Use [CP232 (3)](cap232.md) at its stated sizes. The negative coefficient in GP232 (10) at an individual link can be removed where **at most one** staple length in its closed cofacial neighborhood lies below $11/2$, even if the one small staple is the link itself.

Write $u_i=\max(119/100,s_i)$, $\xi_i=g_i-Z_i\cdot b_i$ in [RP231](critical231c.md) notation, so $P_i|\xi_i|^2=\mathcal N_i$. For $q_i>0$ let $J_i$ comprise the distinct cofacial neighbors $j$ with $q_j>0$. Set
$$
       C_i=u_i^{-1/3}\sum_{j\in J_i}u_j^{-5/3},\qquad
       E_i=\{\text{at least two of the }s_j,\ j\in J_i\cup\{i\},
                                     \text{ are below }11/2\}.
$$
For fixed $\sigma>0$ at sufficiently large $\beta$, GP232 (10) holds with its entire signed non-score term replaced by
$$
                     \sum_{i:q_i>0} q_i^2 E[(1-\sigma-C_i)|\xi_i|^2] .    \tag{1}
$$
Here and below the parentheses on the coefficient mean the product is inside the expectation. In particular with $\sigma=1/500$ this gives
$$
\begin{split}
 E\operatorname{Hess}V[v,v]+Y+\frac{X}{3\beta}+\frac N{200}
 \le\ &\|H_q f\|^2+ 13\sum_{i:q_i>0} q_i^2 E\,1_{E_i}|\xi_i|^2\\
 &+C\left(F/\beta+X/\beta^2+\eta^2D+\|H f\|^2+e^{-c\beta^{1/3}}D\right).
                                                                    \tag{2}
\end{split}
$$
No smallness of the probability of $E_i$ is asserted.

**Proof.** Use GP232 §4 with $z=(\lambda/\mu)^{2/3}$, in a fixed compact interval of positive prices. This gives the endpoint coefficient $\lambda^{-1/3}\mu^{-5/3}$ at $i$ before the half, with the reversed coefficient at $j$, up to the arbitrarily small fixed slack. The choices are reciprocal under reversal. The first is uniformly close to $u_i^{-1/3}u_j^{-5/3}$ on the caps as their fixed radius is decreased, by $|s_i-\lambda|\le|y-y_*|$, the reversed estimate and $\lambda,\mu\ge119/100$. Keep the original cap centers and thresholds of CP232, decreasing its fixed force tolerance as in GP232 §5.

The pair bill $n_i$ is the integral of $|\xi_i|^2$ on the full pair. One must make the replacement in that integral since $s_j$ can read link $i$. On discarded exteriors and where $y$ lies outside its cap, the integral of $|\xi_i|^2$ is bounded by the corresponding integral of $|g_i|^2$ by conditional projection. For $y$ inside and $x$ outside, use $|\xi_i|^2\le2|g_i|^2+2|Z_i|^2 |b_i|^2$. The exit probability conditional on $y$ is exponentially small. On these fibers $|Z_i|^2\le C\beta$ by $s_i\ge119/100-\mathrm{radius}>1$ and the conditional score variance of RP231 §2. Thus the additional bill is exponentially small times the pair squared norm. Sum by CP232 (3). The remaining summation, including the weight discrepancy $\eta^2D$, is exactly GP232 §5. This proves (1). Replacing $|\xi_i|^2$ by its conditional mean after inserting $C_i$ would not have this justification.

Put $l=119/100$, $h=11/2$. Off $E_i$, if the center is below $h$, $C_i\le18 l^{-1/3}h^{-5/3}$. Otherwise $C_i\le17/h^2+h^{-1/3}l^{-5/3}$, including a possible single small neighbor. Both bounds are below $124/125$ by cubing positive quantities. Everywhere $C_i\le18/l^2<13$. Since $1-1/500-124/125>1/200$, the claimed (2) follows.

**Adverse checks and next step.** At two low adjacent entries $l,l$ and seventeen other entries $h$, the center coefficient $l^{-2}+17l^{-1/3}h^{-5/3}$ exceeds one. This is a control on the algebra of the bound, not a demonstrated stationary configuration. By contrast a lone low entry $l$ with the rest $h$ defeats the unweighted count $18/(lh)$ and the single-endpoint count $18/l^2$ but passes (1). [Rational checks](isolated232.py). No independent or formal verification.

On the logarithmic WD229 band with $X\ge c_*D>0$, $F=o(X)$, test the actual integral on $E_i$ in (2) for an $o(X/\beta)$ bound. More precisely only the region $C_i>1-1/500-1/200$ can cause that loss. Use the near-stationarity and second-instability exclusions of [EA232](agmon232.md). Even with this input the Hessian plus $Y$ and the positive residual terms must still be bounded strictly above $-X/(3\beta)$ on this scale. The light Gaussian of PC227 has zero non-score cost yet survives arbitrarily long waits with vanishing physical attenuation. Neither a physical edge nor vacuum simplicity nor a nonzero interacting match is implied. Use GP232's searches and its alternative pricing when the nearby small entries can be charged more cheaply to themselves.
