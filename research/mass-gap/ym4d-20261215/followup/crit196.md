# CS196. Differentiating a Wilson sweep through a neighboring update

26 December 2026 UTC. Working proof for ordinary isotropic four-dimensional Wilson SU(2) with probability Haar and action $\beta V$ as in [HR195](refresh195.md), $\beta\ge1$, periods at least four. No exteriors are discarded. No independence from other authors in this lineage is claimed.

Let $P_i$ average link $i$ conditionally on all others and $Q_i=I-P_i$. For a sweep $S$ of every link once, use the order in which operators act on functions. Write $D(S,f)=\|f\|^2-\|Sf\|^2$. For every deterministic order and every scalar $f\in L^2$ we obtain
$$
                  \boxed{\|\nabla S f\|^2\le C\beta D(S,f).}                \tag{1}
$$
This strengthens the $\beta^2$ cost in [round 195](sources195.md) without an invariance restriction, a second sweep or any parity assumption. In particular the scalar output is in the Sobolev form domain. For possibly different deterministic orders $S_1,\ldots,S_n$ put $f_0=f$, $f_j=S_j f_{j-1}$. Then
$$
          \sum_{j=1}^n\|\nabla f_j\|^2\le C\beta(\|f\|^2-\|f_n\|^2).        \tag{2}
$$
A lower on actual scalar loss is a separate problem.

## A single score

Condition on the exterior of neighboring links $x,y$ in the coordinates of [HR195 §1](refresh195.md). The conditional exponent is
$$
  \beta(x\cdot y+a\cdot x+b\cdot y),\qquad |a|,|b|\le5,\quad x,y\in S^3 .
$$
Write $s=|a+y|$, $\kappa=\beta s$. Take $Z$ the conditional centering given $y$ of any linear functional of $x$ with coefficient of norm at most one, allowed to depend on $y$ and the exterior. Put $B_x f=P_x(Z f)$. Then uniformly on each pair exterior,
$$
    \|P_y B_x f\|^2\le(C/\beta)\|Q_x f\|^2,\qquad
    \|B_x P_y f\|^2\le(C/\beta)\|Q_x P_y f\|^2 .                           \tag{3}
$$
The first order of operations permits arbitrary input before the score. The other requires an actual prior update or a function independent of $y$.

Set
$$
   W=\exp\left(\frac{\beta}{48}|\operatorname{proj}_{y^\perp}(b+x)|^2\right).
$$
We use the three bounds
$$
 P_y W\le C,\qquad P_x W^{-1}\le C(1+\kappa)/\beta,\qquad
                 P_x(|Z|^2 W^{-1})\le C/\beta .                            \tag{4}
$$
For a pole $p\in S^3$ write $\nu_\lambda$ for the probability tilt by $e^{\lambda p\cdot x}$ of round probability. The round integral of $e^{-\lambda(1-p\cdot x)}$ is comparable to $(1+\lambda)^{-3/2}$ by integration of $\sin^2\theta\,d\theta$ and $1-\cos\theta\asymp\theta^2$ on $[0,\pi]$. In $P_y$, take $r=|b+x|$, pole $p=(b+x)/r$ with an arbitrary pole at zero. Since $r\le6$, $\log W\le\beta r(1-p\cdot y)/4$. This proves the first bound and also
$$
       P_y(W1_{|y-p|>u})\le C\exp(-c\beta r u^2).                          \tag{5}
$$

In $P_x$ take pole $p=(a+y)/s$, arbitrary at zero. Project onto any two-plane orthogonal to both $p$ and $y$. The two-coordinate marginal under round probability is uniform on the unit disk. Indeed writing $x=(\rho e^{i\phi},\sqrt{1-\rho^2}e^{i\psi})$ in the plane and its complement gives volume $\rho\,d\rho\,d\phi\,d\psi$. Under $\nu_\kappa$ the fiber average of the unnormalized tilt is
$$
 \frac1{2\pi}\int_0^{2\pi}\exp(\kappa\sqrt{1-\rho^2}\cos\psi)\,d\psi
       \le C e^\kappa/\sqrt{1+\kappa}.
$$
For this upper, pair opposite angles, use monotonicity of $\cosh$ on the positive axis and the circle cap estimate. Thus the projected probability density is bounded by $C(1+\kappa)$. Integrating $W^{-1}$ costs at most the integral of a translated two-dimensional Gaussian of width $\beta^{-1/2}$ times that density bound. Finally $|Z|^2\,d\nu_\kappa\le C(1+\kappa)^{-1}d\nu_{\kappa/2}$, by subtracting the pole value first, using $|x-p|^2=2(1-p\cdot x)$ and the two normalizers. This proves (4). Cauchy with weights $W,W^{-1}$ gives
$$
       |B_x g|^2\le (C/\beta)P_x(W|g|^2).                                  \tag{6}
$$
For $g=Q_x f$, $B_xg=B_x f$ is a function of $y$ alone on the pair. Use conditional Cauchy again and (4) to get
$$
 \|P_y B_x f\|^2\le \int(P_y W)\,P_y(W^{-1}|B_x f|^2)
   \le C\int (P_xW^{-1})|B_x f|^2
   \le (C/\beta)\|Q_x f\|^2 .
$$
In the last step $P_x|Z|^2\le C/(1+\kappa)$ and ordinary conditional Cauchy suffice. This proves the first part of (3).

## The cost of a prior update

Let $g=P_y f$ after subtracting its conditional pair mean, $h=P_x g$ and $D=\|g-h\|^2$. A rough polynomial estimate is
$$
                 \|g\|^2\le C\beta^{11}D .                                 \tag{7}
$$
For completeness use the two-link scalar generator $A=A_x+A_y$ with sign chosen nonnegative. By [HR195 (4)](refresh195.md) its nonconstant spectrum is at least $c\beta^{-10}$. For $u=A^{-1}g$ on that complement,
$$
  \|A_xu\|^2+\|A_yu\|^2\le\|Au\|^2+\beta\|\nabla u\|^2.
$$
Indeed the integrated Bochner identities for the full operator and each factor cancel the Ricci and same-coordinate terms. The off-diagonal second derivative squares are nonnegative, and the off-diagonal action Hessian has norm at most one before multiplication by $\beta$. Equivalently, integrate $\langle A_xu,A_yu\rangle$ once in each variable. It gives the squared mixed derivative plus the mixed drift Hessian pairing. Now $\langle g,Au\rangle=\langle Q_xg,A_xu\rangle$ since $Q_y g=0$. This proves (7), first for smooth data and then by density.

For fixed small absolute $d_0>0$, let $T(d)=\int 1_{s\le d}|g|^2$. Choose $n=\lceil40\log_2(2+\beta)\rceil$ and $\Delta=d_0/(n+1)$. Uniformly for $d_0\le d\le2d_0$,
$$
 P_y(W1_{s\le d})\le C P_y(1_{s\le d+\Delta})+C_{d_0}\beta^{-30}.           \tag{8}
$$
If $r\le\beta^{-1/2}$ the weight is bounded. Otherwise use (5) at $u=\Delta/3$. If $|a+p|\le d+\Delta/2$, the enlarged event has conditional probability at least $1/2$ for sufficiently large $\beta$. If $|a+p|>d+\Delta/2$, the original event only meets the tail. The exponential $\exp(-c\sqrt\beta\Delta^2)$ is bounded by $C_{d_0}\beta^{-30}$. Bounded $\beta$ can be covered by increasing the error constant.

Since $g$ reads only $x$, (8) bounds $\int 1_{s\le d} W|g|^2$ by $CT(d+\Delta)+C_{d_0}\beta^{-30}\|g\|^2$. Also $|h|^2\le(P_xW^{-1})P_x(W|g|^2)$. Consequently
$$
 T(d)\le2D+C(d+\beta^{-1})T(d+\Delta)+C_{d_0}\beta^{-30}\|g\|^2 .
$$
Fix $d_0$ small, then $\beta$ large enough for the coefficient to be at most $1/2$. Start at $d_0+\Delta$ and iterate $n$ times. Equation (7) gives $T(d_0+\Delta)\le CD$. Bounded $\beta$ follows directly from (7). On $s\le d_0$ now use (6) and (8). On $s>d_0$ use $P_x |Z|^2\le C/(1+\beta s)$ against $P_x|g-h|^2$. This proves the second estimate of (3). The input may have vanishingly small support on rare exteriors. No uniform bound is needed on its supremum or the probability of that support.

## From scores to the full scalar derivative

For smooth data in fixed multiplication frames, after the reset at $j$ the only new derivative terms at $j$ are $-\beta B_i f_{i-1}$ from later neighbors $i$ in [round 195 (2)](sources195.md), followed by all remaining projections. Here $f_{i-1}$ denotes the state immediately before updating $i$. Each component uses the single common face, hence the coefficient bound in (3).

First consider an order made up of disjoint adjacent pairs updated consecutively. Such orders exist at all allowed periods by pairing outgoing directions $(1,2)$ and $(3,4)$ at each vertex. The second link in any pair uses the prior-update bound of (3). A score from the first link either vanishes at the subsequent reset of $j$ or undergoes the next projection of the pair and uses the other bound.

For any order orient the link adjacency graph from earlier to later update, where adjacency means sharing a face. Call an index a sink if it has no later neighbor. Sinks are pairwise nonadjacent. Every sink $i$ has a latest neighbor $y$, which is a nonsink. Keep the nonsinks in their original relative order. Insert each group of sinks with the same latest neighbor $y$ immediately after $y$. This preserves the order of every adjacent pair and therefore the product $S$ itself. Indeed each sink only passes commuting projections. All losses below use this one reordered sequence. Write $f^{[k]}$ for the state after update $k$, $f^{[k-]}$ for its immediate input and $\ell_k=\|Q_k f^{[k-]}\|^2$.

* For a nonsink $i$, take the earliest later neighbor $y$. Every intervening projection $P_k$ commutes with $Q_i$ and with $B_i$. Indeed $k$ shares no face with $i$, and the centered score uses just the shared face through $i,j$ and the staples of $i$, all omitting $k$. Move $B_i$ through the intervening product and use the first estimate in (3). The bound on the squared norm before the factor $\beta^2$ is $C\ell_i/\beta$, since the intervening product contracts $Q_i f^{[i-]}$.
* For a sink $i$ inserted after $y$, any intervening updates are other sinks of that same group $G_y$. Commute their projections past $B_i$ and apply the second estimate of (3) to $f^{[y]}$. This bounds the squared norm before the factor $\beta^2$ by
$$
               (C/\beta)\|Q_i f^{[y]}\|^2
                   \le (C/\beta)\sum_{k\in G_y}\ell_k .                    \tag{9}
$$
The projections in $G_y$ commute. Their product projects into the range of $P_i$ and the group loss is telescoping. Each group has at most 18 elements.

There are at most 18 contributions per derivative, three frame axes and at most 18 affected links per score. Cauchy, contraction and $\sum_i\ell_i=D(S,f)$ prove (1). Approximate $L^2$ data by smooth data on the compact product, using (1) on differences. Telescoping proves (2).

The score in a Haar conditional at zero staple still has variance $1/4$ for a unit linear coefficient. There is no contradiction because (3) includes one additional projection, and its proof uses the actual neighboring conditional law. The estimates apply also to the full invariant space including states selected after any prior wait. They do not make the equivariant array estimate [HR195 (8)](refresh195.md) into a scalar contraction. The lower on scalar displacement at the physical number of sweeps, a matched nontrivial continuum construction and its vacuum uniqueness remain open. Working derivation only. Independent and formal checks remain open.

[Finite diagnostics](crit196.py) test the sink reordering on even and odd Wilson graphs, a missing-score control and weighted Cauchy on discrete pair laws. They do not verify the uniform estimate on the continuous group.
