# ER102. The same obstruction on the original link sums

20 December 2026 UTC. Same-lineage working argument pending independent review. Use the **nonlocal** spatial action of [EC102](criticism102.md) and the observation scheme of [WS102 (4)](wilson102.md). No auxiliary labels enter the functions or the observations in this test. Labels will be used only in the proof.

Write $H$ for the opposite raw sum, $R$ the retained set of density $q=1-p$, $Y_t=\sqrt t H+N_0$ and $M_t=(R,(Y_t)_R)$. Put $D_t=(M_t,(Y_\beta)_{R^c})$, with independent noises on distinct links. Use the exact posterior covariances
$$
 P_{w,t}=\operatorname{Cov}(H_R\mid U_w,M_t),\qquad
 K_{w,t}=\operatorname{Cov}(E[H_R\mid U_w,D_t]\mid U_w,M_t).
$$
For a matrix $K$ put $\mathcal E_T(K)=\sum_{\lambda_i(K)>T}\lambda_i(K)^2$. There are $0<t_0<\beta$ and $c>0$ such that one sequence of EC102 weights works for both initial $u$ of that note, all fixed $t\in[t_0,\beta]$ and every fixed finite $T\ge1$, with
$$
 \liminf_{B\to\infty}\liminf_{4\mid s,\ s\to\infty}
 \int_0^1\int_u^\beta E\,\mathcal E_T(K_{w,t})\,dw\,dp/V\ge c .       \tag{1}
$$
Use even periods and the same fixed coupling. This also holds for $P_{w,t}\succeq K_{w,t}$. On additionally integrating in $t$ the lower bound acquires a factor $\beta-t_0$ by Fatou. Yet the full integral with $T=0$ including $t$ is at most $12(\beta-u)$ for either matrix by WS102 (4). That upper is an average in precision.

## Precision derivative

Let $J_w(q,t)$ denote the EC102 fair-sign information with opposite precision $t$. Choose $t_0<\beta$ close enough that $J_0(1,t_0)>r$, also true on an open neighborhood of $[t_0,\beta]$. For fixed $w$ in a countable dense subset of $[0,\beta]$ including both initial values, one has
$$
 I(G;M_t\mid U_w)/n\ \longrightarrow\
 [r-J_w(0,t)]_+-[r-J_w(q,t)]_+,\qquad n=V/64.                       \tag{2}
$$
Indeed include rational $t$ in that neighborhood in the countable selection of EC102 (5). Extend its label entropy conclusion by monotonicity in $t$ and continuity, as for $q$. The product comparison holds also just above $\beta$ by applying the channel to the raw stationary comparison in NL99 (5). Inserting the label $L$ changes the right-hand information calculation from $I(L;M_t\mid U_w)$ by at most $H(L\mid G)+I(G;M_t\mid L)=o(n)$ in the iterated sense. For $D_t$ in place of $M_t$ the limiting information is the first term alone, since every opposite link has at least a common precision that decodes the label.

At any strict side of the threshold the derivative in $t$ also converges. For detail, write the information as the difference of the conditional differential entropies of the retained readings given $(R,U_w)$ and $(R,G)$, including the complement readings among both conditioning lists for $D_t$, and add the constant information of the complement in that case. The complement term has a limit after normalization by (2) with retention $1-q$ and precision $\beta$. Each entropy is concave in $t$ by the Gaussian mean-square derivative and degradation. The second entropy divided by $n$ has the stationary conditional entropy limit by the argument for $A_G$ in EC102. With complement readings subtract their entropy from that of the joint list. The stationary limit is differentiable since it averages finitely many bounded-signal Gaussian channels and their conditional mean-square derivatives are continuous. Consequently both concave functions have differentiable limits at the stated points. Trapping each derivative between fixed secants proves the claim.

Set $S_w(t)=E|E[H_R\mid G,M_t]-E[H_R\mid U_w,M_t]|^2$. By the Gaussian information derivative this is twice the derivative on the left of (2) before division by $n$. Thus $S_w(t)/V$ tends to $\partial_t J_w(q,t)/32$ below the threshold $J_w(q,t)<r$ and to zero above. For $D_t$ the analogous square divided by $V$ tends to zero at each such precision, with no threshold restriction. In particular the starting-channel isometry yields
$$
 \int_u^\beta E\|\operatorname{Cov}(H_R,A\mid U_w,D_t)\|_{\rm HS}^2\,dw/V\ \longrightarrow\ 0 .     \tag{3}
$$

## Removing the full predictor

Choose a compact positive-length interval of small positive $q$ with $J_u(q,t)<r<J_\beta(q,t)$ uniformly for both initial values. As in [ET102](criticism102-spectral.md) there is a unique crossing in $w$. On this rectangle $\partial_t J_w(q,t)$ is uniformly positive for $0\le w\le\beta$. Indeed with probability $q^8$ the entire cell is retained. Both signs have positive conditional probabilities given the starting reading. Their full opposite laws are distinct and smooth, so the mean relative Fisher information against the mixture is strictly positive. Divide by $2t$ for the derivative. Other masks contribute nonnegatively. Continuity on the compact parameter set follows from bounded signals and Gaussian domination in noise units.

Take $a,b$ in the dense set on opposite sides, arbitrarily close to the crossing. As in ET102,
$$
 S_a(t)-S_b(t)=\int_a^b E\|\operatorname{Cov}(H_R,A\mid U_w,M_t)\|_{\rm HS}^2\,dw .
$$
Its normalized lower limit is bounded below uniformly. By total covariance the matrix is the sum of the conditional average of the matrix in (3) and the covariance of $E[H_R\mid U_w,D_t]$ with $A$ given $U_w,M_t$. The first term costs $o(V)$ in the squared integral by Jensen. The second therefore retains a positive normalized lower bound by the triangle inequality. Its squared integral is at most
$$
 4NT(b-a)+2\sqrt{N\int_u^\beta E\,\mathcal E_T(K_{w,t})\,dw},\qquad N=3V,
$$
by the split of ET102 (2). Choose the width sufficiently small at each fixed $T$ and apply Fatou in $p$ as there. This proves (1), including at the original retained precision. This is a control on the posterior comparison. The ordinary Wilson spatial law remains open. The EC102 finite checks do not test these limits.

At $t=\beta$ the second covariance is precisely $J_w$ from WS102 (1), by projection on the full opposite reading. Its integrated square over each crossing bracket $[a,b]$ has lower limit at least $cV$ in the normalized sense just proved, with $c$ independent of the small bracket width. For $R_w$ of WS102 (6), use $\operatorname{tr}D_w\le4N=12V$ and Jensen on that bracket to get
$$
 \liminf_B\liminf_s M_\theta(p)
     \ge \frac{b-a}{\beta-u}\exp\left(\frac{\theta c}{12(b-a)}\right).
$$
Arbitrarily small brackets therefore force divergence for each fixed $p$ in this interval and each fixed $\theta>0$. This uses the ratio of the actual prediction covariances, even without replacing it by the operator norm.
