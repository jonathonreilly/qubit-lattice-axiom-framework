# VL87. A local vector field bounds the excess on the entire noisy plane

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [RV87](reverse87.md) at b611bfe335 and its inputs. Independent verification open.

Use the full-plane experiment and notation of RV87. In particular the infinite-volume law is fixed, $\beta>0$, $b=2m$, the observation time $t$ is unscaled, $e(t)=Z(t)-2t\mathcal A$, and $h(t)$ is the gain for $b$ from the entire forward half given the display. Spatial limits precede $t\downarrow0$. All norms and charges below are per spatial base unless specified.

Suppose $u_i=u_i(X,A)$ is a translation-covariant smooth local vector at each plane link, and $v_i(X)$ is a smooth local vector such that
$$
                 E[u_i\mid X]=m_i-v_i(X).                          \tag{1}
$$
The supports and all constants in the local expansions can depend on the coupling. No locality is presumed for $m$. With the cube sum over its plane links put
$$
 H_D=\sum_{i\in D}(\operatorname{div}_i u_i+F_i\cdot u_i),\qquad
 d_u=\lim_{L\to\infty}V^{-1}E H_D^2 .
$$
Then
$$
 \boxed{\begin{split}
 \int_0^t(e+h)(s)\,ds &\le 4d_u t^2+o(t^2),\\
 \limsup_{t\downarrow0} e(t)/t &\le16d_u,\\
 d_u &\le E\|D u_o\|_{\rm HS}^2+C(1+\beta) E|u_o|^2 .
 \end{split}}                                                     \tag{2}
$$
Here $D u_o$ is the full matrix of ordinary invariant frame derivatives with respect to the plane. In particular one can change $a$ by arbitrary local divergences in the hidden forward variables at fixed $X$ and subtract any local plane reading. The estimate will be applied with an explicit choice in [the half-space calculation](walk87.md).

## 1. The price of the vector field

Summands of $H_D$ have zero conditional mean given all other links off the differentiated link. The pair expectations therefore vanish beyond a fixed distance, giving the limit. Conditional on the other variables the log density on the varied links has covariant Hessian of operator norm at most $C\beta$ by bounded incidence. The weighted divergence identity used in [UC86](unequal86.md) gives
$$
 E H_D^2=E\left[\operatorname{tr}((\nabla u)^2)+2|u|^2-
                              u^\top\nabla^2\log p\,u\right] .
$$
Here $p$ is that conditional density, and only the cube links are varied. To check, integrate $H_D$ once against the divergence, commute the two covariant derivatives in the resulting gradient of the divergence, then integrate the second derivative once more. The two terms containing first derivatives of $\log p$ times $\nabla u$ cancel. The Ricci tensor of each unit sphere contributes twice its metric. In the cross trace, frame derivatives and the covariant ones differ only by a block diagonal connection. On each link the connection matrix for a fixed vector is skew, and the frame curl of an arbitrary $u$ need not vanish. Bounding the cross term crudely would give a factor two in front of the derivative square. Instead apply the same divergence computation with the full ordinary derivative matrix, or use the following observation. For a block's ordinary derivative matrix $B$ and skew correction $J$,
$$
 \operatorname{tr}((B+J)^2)=\|\operatorname{sym} B\|^2
                              -\|\operatorname{skew} B+J\|^2
                            \le\|B\|^2 .
$$
Off-diagonal blocks have no correction. This proves the third bound of (2).

## 2. The part visible in both halves

Write $\Gamma_{ij}=\operatorname{Cov}(u_i,a_j\mid X)$ and
$$
                        P_u=2\sum_j E\langle\Gamma_{oj},\Sigma_{oj}\rangle .
$$
Differentiating (1) on any finite set gives
$$
              Dm_o-Dv_o=E[D u_o\mid X]+\Gamma_{o,\cdot}.
$$
Indeed the conditional score contribution is the covariance with $a+c$, and $c$ belongs to the other half. This proves square summability since $\Gamma$ differs from $\Sigma$ only in finitely many columns per base, by EX86 (1). In the unwrapped convention of RV87 §3,
$$
       \lim_{l\to\infty}\lim_{L\to\infty} V^{-1} E[H_D K]=P_u .      \tag{3}
$$
To see this, first replace the grid test $K$ by
$K_\infty=2\sum_{i\in D}(a_i-m_i)\cdot(c_i-m_i)$.
Only the cross term $u\cdot c$ in $H_D$ survives, giving the series above by conditional independence and cube averaging. The two-sided hidden centering defining $K$ is also the orthogonal projection of $K_\infty$ on the corresponding doubly centered subspace. Its squared deficit per base tends to $4(\mathcal S-\mathcal S_l)$ by RV87 (7) and the limit of the full square. Use Cauchy–Schwarz and then increase $l$.

Use the difference of expectations $\Delta_t$ from RV87, evaluating $H_D$ at the displayed row. Retain a strip deep enough for the chosen local fields, and omit a fixed spatial border of terms when needed. Then
$$
           \lim_L V^{-1}\Delta_t H_D=tP_u+e(t)/4+o(t).              \tag{4}
$$
In fact all the terms except $u\cdot c$ use only one side. As in RV87 (6) the remaining difference per base is the expected conditional covariance, contracted over the output components, of the two predicted functions given $Y$. Before taking this covariance the clean inputs are $X,Y$, and we can add $v_o(Y)$ to the first function. Thus the two inputs to the covariance are, to error $O(t)$ in second norm,
$$
         m_o+(D m_o-\Gamma_{o,\cdot})\xi,\qquad
         m_o+(D m_o-\Sigma_{o,\cdot})\xi .
$$
The two differences multiplying $\xi$ have finite column supports. Use the cylinder approximation and local cross formula of RV87 §2. The answer is $Z(t)/4+2t(\sum_j E\langle\Gamma_{oj},\Sigma_{oj}\rangle-\mathcal A/4)+o(t)$. This proves (4). In particular the term involving the excess has coefficient independent of the choice of either local field.

## 3. A comparison that cancels the cross term

Use the strip $Q$ of RV87 with depth greater than $l$ and all fixed support depths. Take its initial tilt by $-tK$ with the same conditional normalization as in RV87 §4. Heat it for the **full** time $t$, giving $Q'_t$. In the resulting density make a change of variables by the plane flow with velocity $-2u$ for duration $t$, holding the other links fixed and including the Haar Jacobian. Call the resulting probability $\widetilde Q_t$. Cut $u$ off near the spatial seam. The score and divergence there are always taken for the actual periodic reference.

Here is the second-order accounting for the log test. Write $\log(Q'_t/Q_t)=-tK+t^2 B+O_l(Vt^3)$, with $B$ from RV87 (8). In clean local averages its second coefficient per base is $4\mathcal S_l/2$. Put $\mathcal D=-2u\cdot D$ on the varied links, so the weighted divergence is $-2H_D$ at zero noise. Then
$$
 \log(\widetilde Q_t/Q_t)
   =-t(K+2H_D)+t^2[B+\mathcal D(S-K)-\mathcal D H_D]+O_l(Vt^3).
$$
Indeed the log ratio for the initial $Q$ integrates its weighted divergence along the flow. Compose $t(S-K)$ with the same flow and expand to first order. The remaining quadratic local sums change by $O_l(Vt)$ before multiplication by $t^2$. The comparison for the zeroth order log heat remainder in RV87 (8) holds at every flow endpoint. No differentiation of that remainder is needed. All fixed flow derivatives of each local term used in Taylor's formula are uniformly bounded since the support enlarges by only a fixed radius per differentiation. The terminal factors have no plane derivative.

In the upper limit of spatial averages followed by small $t$, the linear term has $P_t$ expectation to order $t^2$ given by $-t^2 E[(K+2H_D)S]/V$. In the quadratic terms take clean expectations and use $E\mathcal D f=2E H_D f$ with unwrapped local sums as in RV87. In particular the $H_D S$ terms cancel. It follows by the entropy test against $\widetilde Q_t$ that
$$
 \frac{D(R_t\Vert Q_t)}V
 \ \ge\
 \frac{t\Delta_t(K+2H_D)}V
 -\frac{t^2}{2V}E[(K+2H_D)^2]+o_l(t^2)
$$
in the spatial limit. All square averages on the right are clean and unwrapped, by the local integration by parts calculation. The inequality uses a lower spatial limit for the left side.

By (3), (4) and RV87 (7), after subtracting $te(t)/2$ and dividing by $t^2$, the lower bound in the successive limits $L\to\infty,t\downarrow0,l\to\infty$ is
$$
       4\mathcal S+2P_u-\tfrac12(4\mathcal S+4P_u+4d_u)
                         =2\mathcal S-2d_u.
$$
Compare with RV87 (3)–(4). The depth-independent expressions there yield the first line of (2). Finally EX86 (6) expresses $e(t)$ as twice the upper spatial limit of an integral of a nonnegative function over $[0,t]$, up to $o(t)$. Consequently $e(s)\ge e(t)-o(t)$ uniformly for $t\le s\le2t$, and $e(s)\ge-o(s)$ near zero. Use the first line at $2t$ and $h\ge0$ to obtain the second.

This is a spatial-first estimate. Constants in the remainders can depend on the finite vector field, law and coupling. No claim of uniformity at a varying positive noise level follows.
