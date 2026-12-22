# SE166i. Two information costs for one gauge alignment

22 December 2026 UTC. OpenAI Codex. Working proof pending checks. Use [JA166i §1](joint166i.md)'s full finite Wilson SU(2) transfer and complete link arcs, with $n\ge4$. No restriction on the relative sizes of the two spectators or on $\beta>0$. Entropies refer to the pure Perron vector in the ordinary tensor product over links. Measuring only the invariant algebra of each region changes the problem.

## 1. Bounds

For $h(U)=1-\operatorname{ReTr}(U)/2$ and probability Haar write $\kappa(t)=\int e^{-th}$ and
$$
 v=\max_{\text{two directions}}\ E h(U_p),\qquad
 k=\sup_{t\ge0}\{-t v-\log\kappa(t)\},\qquad
 d_B=2(1-1/B)k.
$$
Here $p$ is a spatial face using the circumference and a spectator direction and the expectation uses the squared unit Perron vector. I get
$$
 \begin{aligned}
 s_j &\ge d_B &&(1\le j<n),\\
 s_x+s_y-s_{x+y}&\ge d_B &&(x,y\ge1,\ x+y<n),\\
 k &\ge c\min(\beta^2,1)\log(2+\beta),\qquad
 k \ge \tfrac32\log(1+\beta)-C .                                  \tag{1}
 \end{aligned}
$$
All constants are absolute. In particular for equal halves the saving in [JA (2)](joint166i.md) is at least $d_B/4$ per spectator site in $L A(n)$, comparing the explicit terms before the $Cb$ allowances. The surviving $s_r/4$ is **also** at least $d_B/4$. By nonnegativity of $A$, minimizing this periodic right hand side divided by $L$ over all allowed cuts cannot give $o(1/n)$ at any fixed positive coupling, even with zero additional allowances and after the spectator limit. This obstruction concerns the separated periodic bound. It gives no lower on $A$, or on a minimum also using signed open rectangle terms.

## 2. A compact group estimate

Let a pure unit vector on three factors have coordinates
$$
 \psi(g,a,h',b',z)=F(g^{-1}h',a,b',z)
$$
for $g,h'$ in the same compact metrizable group $G$ with probability Haar. The first two factors are $(g,a)$ and $(h',b')$, the third is $z$. Use separable spaces for the extra coordinates. Let $p(q)=\|F(q,\cdot)\|_2^2$. For finite entropies and positive continuous $p$ one has
$$
           S_1+S_2-S_{12}\ \ge\ 2\int p\log p.                        \tag{2}
$$
Here $S$ is the full entropy in nats. The factor two uses the simultaneous symmetry of the **amplitude**. The diagonal measurement alone would give one copy of the divergence.

First suppose the vector is supported on $g^{-1}h'\in V$, with Haar volume $w$. Denote its two marginals by $\sigma_1,\sigma_2$. Let $E$ multiply by the indicator of this set and $P$ average simultaneous left translations. They commute. Then
$$
                \operatorname{Tr}[(\sigma_1\otimes\sigma_2)PE]\le w^2. \tag{3}
$$
To see it, trace out the extra coordinates in each marginal, obtaining kernels $K_i$ with diagonal one. With $f(q)=\sqrt{p(q)}$ the first satisfies
$$
 |K_1(g,g')|\le\int f(g^{-1}u)f((g')^{-1}u)\,du,\qquad
 \int |K_1(g,tg)|\,dt\le(\int f)^2\le w.
$$
The second has absolute value at most one by Cauchy. Expand the trace by integrating the simultaneous translation $t$ and the two original coordinates. It is bounded by the integral of
$\mathbf1_V(g^{-1}h')|K_1(g,tg)K_2(h',th')|$.
This costs $w$ for the relative coordinate and $w$ for the translation. These kernel formulas follow by expanding the two reduced densities in rank-one terms and integrating the scalar products. Cauchy with the two diagonal densities bounds the sums of absolute products. Equivalently the reduced kernels are Gram integrals of translates of $F$, continuous as inner products in $L^2$ even with the cutoff. No condition on the shape or product structure of $V$ is needed.

For (2) take $m$ independent copies of the original vector, with $D=\int p\log p$. Restrict to $V=\{p^{\otimes m}\ge e^{m(D-\epsilon)}\}$ in $G^m$ and normalize. Its volume is at most $e^{-m(D-\epsilon)}$ and the discarded squared norm tends to zero by the weak law. Write $\tau$ for the new joint density on 12, $\sigma_i$ for its single marginals, and $\rho_J^{\otimes m}$ for the original densities. They differ in trace norm by $o(1)$ on each indicated subsystem by the norm approximation of purifications.

On the original vector first project 12 onto the eigenvalues of $\rho_{12}^{\otimes m}$ at most $e^{-m(S_{12}-\epsilon)}$. Next project each of 1 and 2 onto eigenvalues of **$\sigma_i$** at least $e^{-m(S_i+2\epsilon)}$, writing these last two projections as $Q_i$. Each loses $o(1)$ in squared norm on the original vector. Indeed the original typical projection of rank at most $e^{m(S_i+\epsilon)}$ has weight $1-o(1)$ also under $\sigma_i$. Its trace against the part below the new threshold is at most $e^{-m\epsilon}$. Transfer the resulting high weight back by trace norm. The usual typical claims here just apply the weak law to minus log spectral probability.

The unnormalized resulting joint density $R$ has $\operatorname{Tr}RPE=1-o(1)$ since successive contractions change the vector by $o(1)$ and the restricted vector is in both projection ranges. In positive order,
$$
 R\le e^{-m(S_{12}-\epsilon)}Q_1\otimes Q_2
 \le e^{m(S_1+S_2-S_{12}+5\epsilon)}\sigma_1\otimes\sigma_2 .
$$
Apply (3), then let $m$ grow and $\epsilon$ decrease to zero. No bound on the entropy change of the restricted state was used. The factor two is optimal. Take the normalized constant function on the diagonal of a finite group, zero elsewhere. Its Schmidt probabilities are uniform and both sides equal twice the log group order. The proof works unchanged with zeros by taking typical values on the support.

## 3. The seam coordinates

Choose a rooted spanning tree on a spectator torus. At the cut from the last position of the first arc to the first position of the second, write $U_i$ for the forward link at site $i$. On an oriented tree edge $ij$ let $X_{ij}$ be the preceding spectator link and $Y_{ij}$ its counterpart on the next slice. Use the two tree arrays
$$
                  U_i^{-1}X_{ij}U_j=g_i g_j^{-1},\qquad
                  Y_{ij}=h_i' (h_j')^{-1}.
$$
Both roots are one. The first array belongs to the first arc, the second to the second. The gauge group at the nonroot vertices of the interface acts by simultaneous left multiplication on these two sets of coordinates. All incident links are on these two arcs. The plaquette half trace is the real quaternion part of $q_i q_j^{-1}$ for $q_i=g_i^{-1}h_i'$ up to cyclic order or inversion.

These are group coordinates in (2) with $G=\mathrm{SU}(2)^{B-1}$. In either arc one may save the tree coordinates and transform the entire arc by their inverse at the interface, keeping the resulting representative. This map has an inverse by the saved transformation. Under product Haar the saved coordinates are Haar independent of the representative by invariance under arbitrary left translations, separately in each factor. At a bipartition use both interfaces at once, with independent rooted transformations and the order of the two arrays reversed at the other seam. The transported tree is invariant under gauges at its source, so the choices commute even if an arc has length one. In this case use $G$ with twice as many factors.

Gauge invariance gives exactly the form of the amplitude in §2. The vector is continuous, strictly positive and has finite arc entropies by [TC136 §2](tensor136.md). Under Haar on $q$ all tree differences are independent Haar by integrating from the leaves. Test the divergence in (2) with minus $t$ times the sum of the tree face costs. Jensen after the change of probability gives $D\ge (B-1) k$ per seam, with the same test on both when there are two. The single seam gives the second inequality in (1). For the bipartition $S_{12}=0$, $S_1=S_2=B s_j$ and there are two seams. This gives the first.

## 4. Uniform moment in the transfer limit

For fixed finite spatial sizes take a periodic normal length $N\to\infty$ before varying the coupling. Spatial expectations converge to the squared Perron law by the trace formula and the simple positive eigenvector. By [CF132i (2)](floor132i.md), rotating the chosen pair of axes, $1-v\ge\beta e^{-12\beta}/4$. Using $\kappa(t)\le e^{-t+t^2/2}$ and $t=1-v$ suffices for bounded couplings.

For large coupling use the argument of [VR123 §6](variance123.md) with just **one** long period. For volume $V_0=NnB$, $b=\log(1+\beta)$,
$$
 -C V_0-\tfrac32(3V_0+1)b
 \le\log Z_\beta\le C V_0-\tfrac32\,3V_0(1-1/N)b.
$$
For the lower, fix a spanning tree and restrict all other links to radius $(1+\beta)^{-1/2}$ about identity. For the upper keep only faces using the normal direction without wrapping, condition on normal links and integrate each spatial chain from its end at cost $\kappa(\beta)$ per retained face. Haar has $h$ density proportional to $\sqrt{h(2-h)}$ on $[0,2]$, giving $\kappa(\beta)\le C(1+\beta)^{-3/2}$. By Jensen the mean sum of all unscaled costs times $\beta/2$ is at most $\log Z_{\beta/2}-\log Z_\beta$. Divide by $V_0$ and take $N\to\infty$ at fixed $\beta$. Each orientation is nonnegative and translation invariant. Thus $v\le C/\beta$ uniformly in all spatial sizes. Now take $t=\beta$ in $k$. This proves (1).

For context see [Donnelly](https://arxiv.org/abs/1109.0036) on boundary representations and [Radičević](https://arxiv.org/abs/1509.08478) on weak coupling. Neither decomposition nor a continuum entropy formula is assumed.
