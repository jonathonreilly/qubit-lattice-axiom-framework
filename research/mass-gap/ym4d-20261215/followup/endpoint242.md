# EP242. An obstruction for all velocities confined to one Wilson gauge parity

28 December 2026 UTC. Keep [CF242](causal242.md)'s Wilson SU(2) assumptions and [GI242](inverse242.md)'s free stationary path, star coordinates, row weights $W_j$, pair scores and notation. This removes **both** the adaptedness and the moment requirements of CF242. Consider arbitrary square-integrable velocities acting only by gauge changes at one spatial vertex parity, allowed to depend on the whole path. Require their divergence to represent the fluctuation $S_*=(I-P_*)R$, meaning for every smooth path test $F$
$$
        E[S_* F]=E\sum_{j,v}D_{j,v}\cdot \partial_{j,v} F .        \tag{1}
$$
Here $v$ ranges over the stars at the chosen parity, $g_jD_{j,v}$ is the body velocity and $\partial$ the corresponding derivative. For sufficiently large $m$, uniformly on the logarithmic schedule $N=1+\lfloor m/\sqrt\beta\rfloor$, $0<E\le1/m$,
$$
            \boxed{\frac6V\sum_{j,v}E|D_{j,v}|^2/W_j
                       \ \ge\ c q/C_r .}                           \tag{2}
$$
In particular at $\beta q/C_r\asymp1$, no such construction can reach cost $O(\beta^{-2})$ per $V$. This remains a restricted class of velocities in the inverse of [PB241 (9)](pin241.md). Their gradients are taken with respect to star spins. Variations of the representatives are excluded.

## 1. Use a single product of increments with only two derivatives

Fix a star, suppress its index and condition on the entire path of representative rows. Then the increments $h_i=\bar g_i g_{i+1}Q_i=(s_i,u_i)$ are independent with laws $\nu_{\beta\kappa_i}$, also across stars. Write $z_i=E_{\nu_{\beta\kappa_i}}s_i$. For a window $j\le i<k$, let
$$
  B_j=1,\qquad B_{i+1}=Q_i B_i,\qquad
  Y_{jk}=\operatorname{Im}(\bar g_j g_k B_k)
        =\operatorname{Im}\prod_{i=j}^{k-1}( \bar B_i h_i B_i ).
$$
The product is in increasing order, by cancellation of consecutive $B$ factors. In particular all interior spin derivatives vanish. Both endpoint derivatives have operator norm at most one. Other stars do not occur.

At $\kappa_i>0$, put
$$
  b_i=(a_i^+ b_i^++a_i^- b_i^-)/\kappa_i,\qquad
  M_{jk}=\sum_{i=j}^{k-1}\operatorname{Ad}(\bar B_i)b_i.
$$
The zero events are null as in GI242. For the test $Y_{jk}$ the vector of conditional pairings with the source equals
$$
                E[S_*Y_{jk}\mid\text{representatives}]
                        =\left(\prod_{i=j}^{k-1}z_i\right) M_{jk}. \tag{3}
$$
Indeed every other factor has real mean $z_i$, the centered real score gives a real contribution only, and the imaginary part uses $\beta E(u_{i,1}^2)=z_i/\kappa_i$ by rotation integration by parts. Other bonds and stars vanish by conditional centering. Equation (1) applies conditionally to this test. In the smooth global coordinates given by the first outgoing link and the other links in that frame, first use arbitrary smooth representative multipliers times the coordinate functions of $\bar g_jg_k$. The derivatives annihilate these multipliers. Disintegrate and take bounded measurable linear combinations depending on the representatives to insert $B_k$. Thus no derivative of $Q$ is charged **in this restricted problem**. Conditional Jensen and the endpoint derivative bounds give
$$
     2E(|D_j|^2+|D_k|^2)\ge E\left[(\prod z_i)^2|M_{jk}|^2\right]. \tag{4}
$$

## 2. The transported sum has to grow in second moment

Take $l=\lfloor\beta\rfloor$, $k=j+l$, and windows inside the middle third of the path. Use $A_0=EN^2$, so $a_i^+\asymp A_0$ and $|a_i^-|\le K A_0/N$. Truncate $b_i$ to $\widetilde b_i=1_{\kappa_i\ge1/200} b_i$ and write $\widetilde M$ for the corresponding sum. Then
$$
                        E\sum_v|\widetilde M_{jk}|^2
                       \ge c l A_0^2 q/\beta .                     \tag{5}
$$
Indeed reveal the representative rows successively from $x_j$ to $x_k$. Let $G_i(x_i)$ be the expected remaining truncated sum from $i$ to $k$ expressed in row $i$'s frame, $G_k=0$. By the representative Markov property
$$
        G_i(x)=E[\widetilde b_i(x,y)+O_i^t G_{i+1}(y)\mid x].
$$
These are square-integrable adjoint row fields in representative frames. Each term transforms by the common first-neighbor conjugation on its star, and the chain is invariant under the induced transformations. Equivariant versions follow by gauge averaging. The martingale difference on revealing $x_{i+1}$ is
$$
 \operatorname{Ad}(\bar B_i)
   [\widetilde b_i(x_i,x_{i+1})+O_i^tG_{i+1}(x_{i+1})-G_i(x_i)] .
$$
Its squared norm summed over stars and integrated is at least $c A_0^2 q/\beta$. Restrict each star to $\kappa_i\ge1/200$ and apply [CF242 (6)](causal242.md) with $U=-G_i$, $G=-G_{i+1}$ and $a=a_i^+$. The minus contribution in norm is at most $K A_0\sqrt q/N$ by the coefficient bound in GI242 §2. It is absorbed as $\sqrt\beta/N\to0$. Orthogonality of the martingale differences proves (5). The same representative chain is used before and after the truncation.

For each star separately, on the event that every $\kappa_i$ in its window is at least $1/200$, $\prod z_i\ge(1-K/\beta)^l\ge c$ and the truncation changes nothing. Discarding the complementary event in (5) costs at most
$$
                      K l^3 A_0^2 e^{-c\beta}q .
$$
Indeed the truncated square is at most $K l A_0^2\sum_{i=j}^{k}T_{x_i}$ per star, with $T$ the squared star gradient of GI242. Any one weak bond has conditional probability at most $K e^{-c\beta}$ given **any one** representative row, by GI242's two-rotation estimate given either end and the Markov property toward that bond. Use a union bound over the $l$ bonds before summing the star gradients. No union over spatial volume is needed.

Consequently (4) after summing over stars costs at least $c A_0^2 q$ per window. There are order $N$ such sliding windows and each row is an endpoint at most twice. As $W_j\le N^2$, the sum on the left in (2) before division by $V$ is at least $c E^2 N^3 q$. Use $V\asymp EN^3$ and $C_r\asymp1/E$ to conclude.

## 3. What the obstruction covers

The loss of a common endpoint observable through the $l$ bonds costs the **product** of the $z_i$. Choosing a window of order $\beta$ keeps this bounded below on retained stars. Sliding windows need no independence. On independent copies the conditional pairing uses the actual product transfer with one Perron divisor per copy. A copied sequence of increments would not give (3). A pure difference on a reversible chain telescopes and evades the linear growth in (5). This is why the Wilson neighbor-rotation estimate is needed. The gapped and gapless flat linear controls of PB241 both have zero residual, without this gauge estimate. [Finite diagnostics](endpoint242.py) check noncommuting product order, angular pairing and a telescoping control.

**Decision.** Retire the one-parity restriction for the full fluctuation near row saturation, including noncausal redistributions. Next allow both parities or physical variations. In that case the twists $B_k$ depend on active variables. Estimate the derivatives of the transported test with respect to those variables and its covariance with the remaining source, before attempting the upper for the complete inverse. The comparison is specific to a component and a metric. It yields neither a lower on the unrestricted inverse by (2) nor a Wilson physical edge, simple limiting vacuum or nontrivial match.

This uses the simultaneous moment and rotation arguments of CF242 and GI242 and their source comparisons. The endpoint product retains a common observable as the multiplicity varies. No arithmetic or theta-lift theorem is a premise. Same-family working argument.
