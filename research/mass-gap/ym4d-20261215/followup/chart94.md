# CH94. The noisy spatial chart with its entropy cost

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument. Independent check open. This extends the Gaussian comparison of [CB66 (2)](cubic66.md) to actual quaternion heat displays. The gauge of the noisy tree changes, including on every unobserved path to the root.

Use the ordinary pure SU(2) Wilson tori, tree gauges, scaled exponential coordinates and $P,Q$ of [TP65 §§1–2](pressure65.md) and [PN65 §1](pin65.md). Use the larger tiles of CB66, namely
$$
 J=\log(2\beta),\quad L=\lceil(\beta J)^{1/3}\rceil,\quad
 \epsilon_*=\beta^{-1/3}J^{2/3},\quad s\ge C\beta^{4/3}J^5
$$
with $s$ even and $\beta$ sufficiently large. Put $V=s^3$, $\lambda=\sqrt\beta$, physical period $u\ge4$. The internal edges are the spatial edges within complete tiles. On each of $k$ distinct rows heat **all** internal edges independently for time $\tau=h/\beta$, $1\le h$, $Lh/\beta\le c_0$ for a small absolute $c_0$. The generator is the unit round $\Delta$. On each heated tile row compute the tree chart again from the display. Write $x,x'$ for its clean and displayed lists of scaled principal logs on non-tree links, and
$$
             q=\Pi R x,\qquad q'=\Pi R x'
$$
for their transverse coordinates. Here $R$ extends by zero on the tree and $\Pi$ projects orthogonally off rooted gradients, as in TP65. In particular $\Pi R$ is a **bijection** onto the transverse space.

Keep the entire clean configuration in forest coordinates on both sides. Extend $P$ by the actual $q'$ and extend $Q$ by
$$
            q'=q+\zeta,\qquad \zeta\sim{\cal N}(0,2h I)
$$
in independent orthonormal transverse coordinates, independently of all clean variables. Denote the extensions by $P^+,Q^+$. Then
$$
 \boxed{\quad
 D(P^+\Vert Q^+)+E_P\sum_{\rm tiles}\log(J_I/J_O)
       \le C Vu\epsilon_*+ C k V L^2 h/\beta .\quad}                \tag{1}
$$
Here $J_I/J_O$ is the clean determinant ratio of TP65. No conditioning on a small winding or independent equilibrium of tiles is needed in the Wilson law. For $u=4d$, fixed $k$ and $h=td$ with $0<t<\infty$ fixed, the right side is $o(V/d^3)$ if $d^4\epsilon_*\to0$. The same comparison holds with different times satisfying the hypotheses, replacing $kh$ by their sum. One can include arbitrary additional clean rows.

## 1. Heat density in one chart

For $0<r\le c_0$, the density starting from identity against Haar probability at angle $0<\theta<\pi$ satisfies
$$
       k_r(\theta)\le 2\pi^2(4\pi r)^{-3/2}
                 e^{r-\theta^2/(4r)}\,\theta/\sin\theta.           \tag{2}
$$
For a derivation, multiply a radial heat solution by $\sin\theta$. The radial operator $\partial_\theta^2+2\cot\theta\,\partial_\theta$ becomes $\partial_\theta^2+1$ with zero endpoint values. Replace $\theta e^{-\theta^2/(4r)}$ in the numerator on the right by the sum of $(\theta+2\pi m)e^{-(\theta+2\pi m)^2/(4r)}$ over integers $m$. The result solves the equation by differentiating the periodized one-dimensional Gaussian. The odd symmetries give smoothness after division at both ends and the initial mass is a unit point, by the Haar radial density $2\sin^2\theta/\pi$ and the Gaussian integral. Uniqueness gives the heat kernel. Each pair $m,-m$ with $m>0$ contributes a nonpositive sum since $y e^{-y^2/(4r)}$ decreases for $y\ge\pi$.

Consequently $E\theta^4\le C r^2$ and $E\log(\theta/\sin\theta)\le C r$. For the latter use the quadratic bound up to $\pi/2$ and exponential decay times an integrable logarithm on the rest. Also $\sup k_r\le C r^{-3/2}$ by the semigroup and Cauchy at half time, bounding the diagonal by (2) at zero.

## 2. Pay for the random tree, then discard it

Work at fixed clean configuration in its tree gauge. Isotropy leaves independent left increments $\exp(\eta_e/\lambda)$ with $\eta_e$ the scaled principal heat logs at time $\tau$. The displayed non-tree logs are unchanged by passing to this frame, as the clean gauge is identity at the root. Let $S_v=\exp(a_v/\lambda)$ be the tree product of the increments from root to $v$, $a_v$ its scaled principal log, $a_{\rm root}=0$. For each oriented edge $e=(v,w)$ write $x_e=x'_e=0$ on the tree and use those symbols for the other entries without extension signs. Then
$$
    \exp(x'_e/\lambda)=S_v\exp(\eta_e/\lambda)
                      \exp(x_e/\lambda)S_w^{-1}.
$$
All internal tree edges are oriented away from the root. Define a full edge array by
$$
                  b_e=x'_e-x_e+a_w-a_v .                          \tag{3}
$$
This choice gives $\Pi b=q'-q$ exactly. The linear map from $(a,x')$ to $b$ has absolute Jacobian one by triangular elimination on tree edges, independently for the three colours. At group level the map from increments to tree products and displayed non-tree links also preserves product Haar, by successive translations. Thus a density calculation in **all** coordinates, before transverse projection, avoids any determinant of the badly conditioned inverse of $\Pi R$.

In fact against Lebesgue on $b$ the conditional density has the product of the heat densities at the reconstructed increments, times one factor $(2\pi^2\lambda^3)^{-1}(\sin y/y)^2$ per edge for the logs of the tree products and the other displayed links, with $y$ the corresponding unscaled angle. This holds on the principal domain, with density zero off it. Divide by the independent centered Gaussian densities with covariance $2h I$ per edge. By (2) and the sign of the sine factors, the mean conditional divergence after averaging the clean law is at most
$$
        \sum_e \left(C\tau+
                 \frac{E(|b_e|^2-|\eta_e|^2)}{4h}\right).         \tag{4}
$$
No conditional density of an unobserved frame given its own noisy reading has been dropped in (4).

## 3. Cancellation of the mixed quadratic term

The fourth norms of $a_v,a_w,\eta_e,x_e$ are at most $C\sqrt{Lh}$. For tree products this follows from (2), using heat time at most $3L\tau$ by convolution, taking $c_0$ small. For the clean non-tree log use [JT65 (4)](joint65.md) at the size of CB66 §2. Its requirement $J\sqrt{J/s}+\beta^{-2}\le C/L^2$ holds. The fundamental loop sorts one edge through later tree runs, a bounded number of width-one rectangles of length at most $L$. The principal angle is at most $\pi/2$ times the chord.

For a non-tree edge take the ordered list $z=(a_v,\eta_e,x_e,-a_w)$. For a tree edge use instead $S_w=S_v\exp(\eta_e/\lambda)$ and $z=(a_v,\eta_e)$. With $M_e=\sum|z_i|$ both cases give
$$
 \begin{split}
   |b_e-\eta_e|&\le C M_e^2/\lambda,\\
   \left| b_e-\eta_e-\lambda^{-1}
                       \sum_{i<j} z_i\times z_j\right|
                     &\le C M_e^3/\lambda^2 .
 \end{split}                                                       \tag{5}
$$
Near zero these follow by expanding the ordered product and the principal log, using quaternion multiplication. For $M_e$ above a small absolute multiple of $\lambda$ they follow by enlarging the constants since every log has norm at most $\pi\lambda$ and there are at most four factors.

In the scalar product with $\eta_e$, every cross product containing $\eta_e$ vanishes. On a non-tree edge all other cross products have zero mean scalar product with $\eta_e$, since it is centered and independent of the tree increments and the clean configuration. The two-term expansion on the tree avoids using false independence of $a_w$ there. Expanding the square via (5) and using the fourth moments gives
$$
 \left|E(|b_e|^2-|\eta_e|^2)\right|\le C (Lh)^2/\beta .
$$
The first-order term in the divergence would have cost too much by absolute values. Now (4) costs at most $C k V L^2 h/\beta$. Projecting and adding the clean cost of CB66 (2) by the chain rule proves (1).

## 4. Which observations this covers

For information **between spatial rows** measured internally it suffices to keep the displayed $q'$ on any heated row. Indeed the raw display is equivariant. Independent vertex gauges on that row, identity at its tile roots, leave all other observed rows and the root temporal links unchanged. They act transitively on the missing displayed tree frames at fixed $q'$. The frames are therefore independent Haar in the corresponding vertex coordinates even after conditioning on the other observed rows and root temporal links. This assertion is not used after conditioning on the entire clean configuration in (1).

Omitted displayed links across cuts or in the fringe can add at most
$C V(1/L+L/s)\log(2\beta)$ to a mutual information per heated row. Given all the true rows their independent conditional display densities against Haar are bounded by $C\tau^{-3/2}$ per link by §1. Compare with product Haar, conditioning first on any retained observations on distinct links, then use data processing. Here $\tau\ge1/\beta$. At zero time use the full clean row in the clean comparison, including the unused spatial links of PN65. Thus one never bounds the entropy of an exact observation of a continuous variable given itself.
