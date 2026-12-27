# FB228. Uniformly finite conditional dimension at a charged Wilson link

27 December 2026 UTC. Same-family working consequence of [WS228](weak228.md) and [AC228](active228.md) on the pinned cubes and periodic tori of [PC227](alternate227.md). Use probability Haar and the actual normalized conditional densities of isotropic four-dimensional pure Wilson SU(2) with action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$, $\beta\ge1$.

Use a band $[0,t]$, $t\le1/2$, on which both moment bounds hold uniformly, in particular $t=A/m^2$ at $\beta\asymp\log m$ before volume and refinement limits. For every $0<\epsilon\le1$ there are conditional orthogonal projections $J_i$ of rank at most $C\epsilon^{-A_*}$ **in the updated coordinate**, with absolute $A_*<\infty$, satisfying
$$
       \sum_i\|(I-J_i)h_i f\|^2\le\epsilon D(f)
       \quad(f\in\operatorname{ran}1_{[0,t]}(H)).                    \tag{1}
$$
They can be chosen gauge covariantly, using only the local staple and coupling. Their ranges consist of conditionally centered functions. The rank bound is independent of the pin, size, $\beta$ and incoming state. The coefficients can still be arbitrary functions of the other links. This does not give a finite rank for the global low space.

## 1. A smooth approximation to actual residuals

Write $v_i(f)=h_i f$ and $j\sim i$ for distinct links sharing a plaquette. With $p$ of WS228, decreasing it if necessary,
$$
           \sum_i\sum_{j\sim i}\mathbb E\, s_j^{-p}|h_j v_i(f)|^2
                         \le C D(f).                               \tag{2}
$$
Indeed $h_j v_i=h_j f-h_j P_i f$. Split $P_i f=P_i P_j f+P_i h_j f$. The weighted squared norm of $h_j P_i P_j f$ is controlled by [WS228 (2)](weak228.md) with active link $j$ and neighbor $i$, at cost $C\|h_i P_j f\|^2\le C(\|v_i\|^2+\|v_j\|^2)$. On $h_j P_i h_j f$, $h_j$ contracts for this weight independent of link $j$, and $P_i$ costs a uniform factor by weighted Cauchy and WS228 (5). Use truncated weights first, then monotone convergence. Sum by bounded degree and WS228 (1).

Define
$$
 T_i=I+\sum_{j\ne i}h_j,\qquad
 k_i(f)=\sum_{j\sim i}(P_i h_j f-h_j P_i f).
$$
Commutation off the neighbors gives the exact identity
$$
                 T_i v_i(f)=v_i(H f)+k_i(f).                       \tag{3}
$$
For every input, $\sum_i(\|k_i\|^2+\beta^{-1}\|\nabla_i k_i\|^2)\le C D(f)$. For the norms use $h_j P_i f=h_j f-h_j v_i$. The $i$ derivative of $P_i h_j f$ is zero. The only derivative of $h_j P_i f$ comes from the conditional kernel in $P_j P_i f$, which has the prior-update bound [CS196 (3)](crit196.md) with the factor $\beta$ for the score. This works on every pair exterior.

For $0<\delta<1$ replace the neighbor terms $h_j$ of $T_i$ by $\chi(s_j/\delta)h_j$, with a fixed smooth cutoff in $[0,1]$ vanishing up to one and equal to one from two onwards. Call the result $T_{i,\delta}$ and its inverse $B_i$. The cutoff commutes with $h_j$ so $T_{i,\delta}\ge I$. By (2),
$$
 \sum_i\|(T_i-T_{i,\delta})v_i(f)\|^2\le C\delta^p D(f).
$$
Also $\|[\nabla_i,T_{i,\delta}]\|\le C\sqrt\beta/\delta$ in fixed round frames. The differentiated cutoff costs $C/\delta$ since only one shared face varies. A differentiated kernel applied to an arbitrary input is a conditional covariance with a linear score of coefficient at most $\beta$. Its operator norm on $s_j\ge\delta$ is at most $C\beta/\sqrt{1+\beta\delta}$ by the tilted Haar variance from CS196. Nonneighbors contribute zero. These formulas hold first on smooth inputs. For the inverse, $[\nabla_i,B_i]=-B_i[\nabla_i,T_{i,\delta}]B_i$. Indeed with link $i$ fixed the remaining operators act on a common product Haar space with smoothly varying conditional densities in the parameter. At fixed finite size the weighted norms are equivalent to that space, the inverse exists on every fiber and differentiation of the inverse follows by the resolvent identity. All norm estimates use the original measure.

For band inputs put
$$
 a_i(f)=\sum_{\ell\ge0} B_i^{\ell+1} k_i(H^\ell f).
$$
Since $D(H^\ell f)\le 4^{-\ell}D(f)$, iteration of (3) with $T_{i,\delta}$ gives
$$
 \sum_i\|v_i-a_i\|^2\le C\delta^p D(f),\qquad
 \sum_i\|\nabla_i a_i\|^2\le C\beta\delta^{-2}D(f).                   \tag{4}
$$
The discarded terms in the direct sum of link spaces have norms bounded by $C\delta^{p/2}2^{-\ell}\sqrt{D(f)}$. The final remainder tends to zero by contraction. For the second bound differentiate each inverse factor and $k_i$, costing $C(\ell+2)2^{-\ell}\sqrt{\beta D(f)}/\delta$ in that sum. Both series converge. No bound on a derivative of the incoming $f$ was used.

## 2. Conditional projection

Choose $r>0$ small and $K$ large so the sum of actual squared residuals on $s_i<r$ or $\beta d_i>K$ costs at most $\epsilon D(f)/16$ by the two moment bounds. Here $d_i=s_i-x\cdot S_i$ for staple vector $S_i$ and updated link $x$. Where retained, $|x-S_i/s_i|\le R/\sqrt\beta$ for $R=\sqrt{2K/r}$. Set the projection to zero when $s_i<r$.

Take $R\ge1$. For $\beta\ge 16R^2$ take graph coordinates over an orthonormal frame at the pole $S_i/s_i$ on its forward hemisphere. The tangent cube $[-R/\sqrt\beta,R/\sqrt\beta]^3$ in that chart contains the cap. Split it into $n^3$ equal cubes. On the whole chart cube the metric and conditional density relative to flat volume, up to an overall scalar, are bounded above and below by constants depending only on $R$, since the exponent drop there is at most $18R^2$. For $\beta<16R^2$ instead use the eight faces of $[-1,1]^4$ radially projected to $S^3$ and subdivide each into $n^3$ cubes. They have bounded metric distortion and density ratios bounded in terms of $R$.

Take $n\ge R^2$. On each individual cell the density ratio is then bounded by an **absolute** constant. Indeed on the tangent cube the exponent has gradient bounded by $CR\sqrt\beta$, and the cell diameter is $O(R/(n\sqrt\beta))$. The graph Jacobian is bounded and bounded away from zero there. On the radial atlas the exponent has gradient at most $C\beta\le CR^2$ in face coordinates and the cell diameter is $O(1/n)$. The metric and Jacobian bounds for these faces are absolute.

Let $J_i'$ project to functions constant on each cell and zero off the covered region. Inside those cells approximate $v_i$ by the cell averages of $a_i$ and use the ordinary cube Poincaré inequality, comparing densities and metrics. The error summed over links there is at most
$$
           2\sum_i\|v_i-a_i\|^2+
             {CR^2\over \beta n^2}\sum_i\|\nabla_i a_i\|^2 .
$$
For the radial atlas use $1\le16R^2/\beta$. Off the cells charge the actual residual using the tail above. By (4) choose $\delta$ small, then $n$ large, giving total squared error at most $\epsilon D(f)/2$ uniformly in the frame choices. All parameters can be chosen polynomial in $1/\epsilon$ or its reciprocal. Indeed if $p_*$ is a common smaller moment exponent, take $r=c\epsilon^{1/p_*}$, $K=C\epsilon^{-1/p_*}$, $\delta=c\epsilon^{1/p}$ and $n=\lceil C(R^2+R\delta^{-1}\epsilon^{-1/2})\rceil$ with suitable fixed constants.

For gauge covariance, average $J_i'$ over all tangent frames with uniform orthogonal measure, using the pole as fourth axis in either atlas. Compress the resulting positive contraction by $h_i$ on both sides on that fiber. Its trace is at most $8n^3$, and the expected quadratic loss on the centered $v_i$ is unchanged by compression. Take $J_i$ to be its spectral projection from $1/2$ through one, of rank at most $16n^3$. The omitted square costs at most twice that quadratic loss. These are measurable projections by Borel functional calculus, for example after conjugating the conditional density into Haar space. The frame average respects simultaneous orthogonal transformations of link and staple, hence in particular the gauge action. This proves (1).

**Use and limits.** In PC227 (2) one may now test $\sum_i w_{zi}\|J_i h_i f\|^2$ with a fixed smaller $\gamma$, since the missed sum costs at most $\epsilon\max_i w_{zi}D(f)$ and $M\max_i w_{zi}/W=O(1)$. The remaining bound on the projected core still needs the correlations among its exterior-dependent coefficients. In both Gaussian controls of WS228 the lowest sine has exactly one conditional direction per link, the centered innovation. Even zero approximation error there allows a massless mode. No conditional dimension bound on its own ensures contraction after arbitrary waits, vacuum uniqueness or a nonzero match.

The prior comparison [PA120 §1](pair120.md) uses one moving neighbor to bound resampling by gradients. Here (4) buys smooth approximants on a low space. Inputs and search as in WS228. No external regularity theorem beyond the elementary cube estimate is used.

[Exact sign-model checks](bins228.py) test (3) on a basis and solve the cutoff system by row operations, with controls reversing the sign and omitting the cutoff error. They do not test the continuous group bounds.
