# EA166i. The short arc entropy to leading order

22 December 2026 UTC. OpenAI Codex. Working argument pending checks. Keep the full link tensor product and all conventions of [SE166i](seam166i.md). Write $b=\log(1+\beta)$, $m=\min(j,n-j)\ge1$. Uniformly in the spectator periods, circumference and coupling,
$$
 3(1-1/B)b-C\ \le\ s_j\ \le\
               (3+3/(2B))b+Cm.                                      \tag{1}
$$
For adjacent arcs of lengths $x,y$ with $x+y<n$,
$$
 3(1-1/B)b-C\ \le\ s_x+s_y-s_{x+y}\ \le\
               (3+6/B)b+C(x+y).                                     \tag{2}
$$
Thus on every joint limit $\beta,B\to\infty$ with $x+y=o(b)$, both the explicit saving and the remaining charge of [JA166i (2)](joint166i.md) are $(3/4+o(1))b$ for equal halves. The $Cb$ corner bounds there may be as large. Neither statement evaluates the entropy of the maximal gauge-invariant subalgebra. The extensive error of (1) is significant on long arcs.

## 1. Energy of a trial Hamiltonian

By purity use the shorter arc, consisting of $3mB$ links. The marginal $\rho$ acts on functions invariant under all gauges at the $(m-1)B$ interior sites. Each gauge acts on this arc alone and fixes the original vector. Put $t=(1+\beta)^{-1}$. On this invariant subspace use
$$
             H=tK+W,\qquad K=-\sum_e\Delta_e,\qquad
             W=\beta\sum_{p\subset\text{arc}}h(U_p).
$$
Here $\Delta$ is the round unit three-sphere Laplacian. All spatial plaquettes whose four links lie in the arc enter $W$. By [SE §4](seam166i.md) for each orientation $\operatorname{Tr}\rho W\le CmB$.

For the kinetic term let $\mu$ be the full periodic law with an additional long transfer period. For each link the squared gradient integral of the square root of the one-row marginal density is at most
$$
  \tfrac14 E_\mu|\nabla_e\log\mu|^2
   =-\tfrac14 E_\mu\Delta_e\log\mu\ \le\ C\beta .
$$
Here $\mu$ inside logarithms is its density with respect to product Haar. Use conditional Cauchy, integration by parts and $\Delta u=-3u$ on each incident half trace $u$, linear in the unit quaternion, with at most six incident terms. The one-row densities converge in $L^1$ to the squared Perron vector by the normalized trace expansion. Hence their square roots converge in $L^2$. Lower semicontinuity gives this bound on each link of the actual unit vector. Taking a partial trace gives the same energy for the arc Hamiltonian, by spectral truncation of each nonnegative link energy. In particular $\operatorname{Tr}\rho H\le CmB$.

## 2. Trace on the interior singlets

The entropy bound in a Gibbs basis gives
$$
       B s_j\le \operatorname{Tr}\rho H+\log\operatorname{Tr}_{\rm inv}e^{-H}.
$$
Indeed taking the diagonal in the eigenbasis of $H$ increases entropy by concavity on the spectral probabilities. Apply the scalar entropy inequality against normalized Boltzmann weights on that diagonal. Use the [finite Golden–Thompson inequality (1.1)](https://arxiv.org/pdf/1408.2008#page=1) to obtain
$$
 \operatorname{Tr}_{\rm inv} e^{-H}
 \le\operatorname{Tr}\Pi e^{-tK}e^{-W},                              \tag{3}
$$
where $\Pi$ averages all interior gauges. For detail, compress both operators to the first full spectral bands of $K$ inside the invariant subspace. The ordered eigenvalues of the compressed sum decrease to those of $H$ by the variational principle since the union is a form core and $W$ bounded at fixed sizes. The left traces therefore converge by monotone convergence. The extended compressed potentials converge strongly and are uniformly bounded, hence their exponentials converge strongly. The heat factor converges in trace norm by summability, giving (3). Both full operators commute with $\Pi$.

Let $k_t$ be the single-link heat kernel. It has mass one, is nonnegative by the maximum principle and is bounded by $Ct^{-3/2}$ by summing $(l+1)^2 e^{-tl(l+2)}$ over $l\ge0$ using rotational invariance and Cauchy. Write the trace on the right of (3) as
$$
     \int dU\,e^{-W(U)}\int dg\ \prod_{e=ab} k_t(U_e,g_aU_e g_b^{-1}),
$$
with boundary gauges one. Reserve the $(m-1)B$ forward links entering interior sites and bound all remaining factors by the supremum. The reserved integrals equal one for each $U$ by integrating gauges from the last interior layer backwards. This leaves a factor $(Ct^{-3/2})^{(2m+1)B}$.

In the remaining configuration integral retain the $2(m-1)B$ mixed spatial faces between consecutive spectator arrays, and the spectator plaquettes on the initial slice except one. Condition on the forward links and integrate spectator arrays from the last inwards, giving $\kappa(\beta)$ per mixed face. On the initial two-torus the remaining $B-1$ plaquettes cost the same factor each. Choose a spanning tree of the dual graph rooted at the missing face. Integrate the link dual to a tree edge from the root outwards. It now belongs to just one surviving face and Haar invariance gives the stated factor. Therefore
$$
 \log\operatorname{Tr}_{\rm inv}e^{-H}
 \le CmB+\tfrac32\{(2m+1)B-[2(m-1)B+B-1]\}b
 = CmB+\tfrac32(2B+1)b .
$$
This proves the upper in (1). The lower bounds are [SE (1)](seam166i.md). Subtracting (1) at $x+y$ from the two upper bounds gives (2).

The two counts matter separately. Suppressing all interior gauges by a dimension estimate without also retaining the plaquettes would leave order $m b$ in the upper. Counting the mixed faces but discarding the initial torus would miss $3(1-1/B)b/2$ per spectator site. The estimate does not control the finite part uniformly as $m\to\infty$.
