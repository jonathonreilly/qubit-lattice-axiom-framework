# RP278. A reciprocal comparison at one Wilson period

29 December 2026 UTC. Working argument on [DR275 §2](display275.md), [ST277 §§1–2](trace277.md) and [OR263 (1)](orbit263.md) for the conditional physical consequence. [Checks](reciprocal278.py). Same-family review only. No empirical or arithmetic premise.

## 1. The reciprocal read

Use pure four-dimensional isotropic Wilson SU(2) with probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face and $0<\beta<\infty$. On a periodic spatial cube take both spatial half actions, integrate the temporal links and put $R=T/\|T\|$, $Q=K^*PK$ for DR275's full Gaussian display. Here $(PK)(PK)^*=R$ and $K$ includes $\|T\|^{-1/2}$. For even $j$ put $d=j/2$, $Z=\operatorname{Tr}Q^j=\operatorname{Tr}R^j$. The opposite displays have law $\pi=h^2(p\otimes p)$ with
$$
 g(z)^2=Q^j(z,z),\quad p(dz)=g^2d\gamma/Z,\quad
 h(z,w)=\sqrt Z\,Q^d(z,w)/(g(z)g(w))
$$
using standard Gaussian $\gamma$.

Divide one half circle into $k$ arcs between marks, each a display or a spatial row, both ends displays. Use integer lengths between like marks and half-integers otherwise, each at least two. Let $\omega$ be the true law of those marks. Form $\mu$ by starting from $p$ and drawing each next mark from the true two-mark conditional given the preceding one using fresh independent randomness. Let $r$ be its endpoint density against $p\otimes p$. Then
$$
 \boxed{\quad Z^{-1-b/2}\le F_b:=E_\pi(h/r)^b\le Z^{-b/2}
                   \quad(0<b\le1/k).\quad}                             \tag{1}
$$
Both bounds survive a fixed mixture of partitions of at most $k$ arcs, averaging $r$ before inversion. The read at $b=1/(2k)$ has second moment at most one, independent of volume, cutoff and all stationary weights.

For sufficiently large $j\equiv4\bmod8$ use four equal arcs $j/8$ with alternating displays and rows. Equivalently sample the central display from $p$ and independently sample two rows conditional on it and one endpoint from each row. Then $r$ is the kernel of $U^2$ for the exact row redraw $U=M^*M$ of ST277. The integrated return $E_\mu h^2$ can be large for a gapped rare sector by [CR278 (3)](critic278.md). In (1) the pair is sampled from $\pi$. For $8\mid j$ take successive lengths $j/8-1/2,j/8+1/2,j/8+1/2,j/8-1/2$ to keep two identical arms.

## 2. Proof on one closed and one open path

At vertex $v$, $g_v^2$ is the diagonal of $R^j$ or $Q^j$. Use Haar or Gaussian measure respectively. Let $A_i$ be the kernel for length $a_i$ between consecutive marks and $L_i$ that for $j-a_i$ in the same direction. Use the appropriate power of $R$ or $Q$ for like marks, $R^{a_i-1/2}PK$ for row to display and the transpose for display to row, likewise for $L_i$. These kernels compose by length and have norm one. The length restriction separates the crossings. Integrating intervening rows gives the actual kernels since $KK^*=R_0$, $PR_0=R_0P=R$ as in DR275. At fixed cutoff each row power is bounded between positive constants by compactness. At each display leg one factors off $(K^*1)(z)$ in these bounds. Hence ratios below with matching degrees are bounded above and away from zero at each cutoff.

Write $x_0=z$, $x_k=w$. Set
$$
 d\lambda=Z^{-1}g(z)g(w)\prod_i A_i\prod_{v=0}^k dx_v,\qquad
 \ell_i=\frac{L_i(x_{i-1},x_i)}{g_{i-1}(x_{i-1})g_i(x_i)}.
$$
Closing the path gives $d\omega=(h/\sqrt Z)d\lambda$. Each edge has marginal density $A_iL_i/Z$. Multiplication of the conditionals gives $d\mu=(\prod_i\ell_i)d\lambda$. Consequently
$$
 W=h\,d\mu/d\omega=\sqrt Z\prod_i\ell_i,\qquad E_\omega[W\mid z,w]=r/h,\qquad
 E_\omega\ell_i^{-1}=\langle g_{i-1},A_i g_i\rangle/Z\le1.            \tag{2}
$$
The last step uses $\int g_v^2=Z$ and the norm. Conditional Jensen for the inverse power and Hölder with $kb\le1$ prove the upper, including mixtures by convexity.

For the other direction take the positive unit Perron vector $e$ of $Q$ and $p_*=e^2d\gamma$. Use the stationary open half path with endpoint law $d\nu=e(z)Q^d(z,w)e(w)d\gamma(z)d\gamma(w)$. Both marginals are $p_*$. Write $D$ for relative entropy, $I_*=D(\nu\Vert p_*\otimes p_*)$, $\mu_E=r(p\otimes p)$. Division gives
$$
 D(\nu\Vert\pi)=\log Z-I_*,\quad
 E_\nu\log(r/h)=\tfrac12\log Z+D(p_*\Vert p)-D(\nu\Vert\mu_E).
$$
Indeed $r/h=\sqrt Z\,(d\mu_E/d\nu)\prod_{v=0,k}(dp_*/dp)(x_v)^{1/2}$. Integrability follows from the finite kernel bounds and $Qe=e$. Changing measure to $\nu$ and using Jensen gives
$$
 \log F_b\ge -(1+b/2)\log Z+I_*+
             b[D(\nu\Vert\mu_E)-D(p_*\Vert p)].                        \tag{3}
$$
The bracket is nonnegative by marginalization. This lower holds for any $b>0$ and any positive endpoint density with these marginals and finite logarithms. The upper needs the path mechanism. Replacing the endpoint law by independent displays gives $r=1$, $E_\pi h^b\ge1$ by Jensen, violating it when $Z>1$.

Both bounds hold with $r/h$ replaced by $E_\omega[W\mid\mathcal F]$ for any retained subset of marks including both endpoints. In (3) extend $\nu$ to the open path with density $e(z)e(w)\prod_i A_i$. Its conditional interior given the ends agrees with $\omega$ so the first entropy is unchanged. The last divergence is between the two retained laws. Finer resolution increases the read in expectation by convexity. In particular **one true circle suffices**, evaluating only the two-mark kernels and normalization in (2), without the endpoint convolution. With raw kernels $W=\sqrt{\operatorname{Tr}T^j}\prod_i\ell_i^{\rm raw}$ since the arc lengths sum to $j/2$. Perron data are needed only for the proof.

## 3. Costs and hostile controls

For four arcs the sufficient test is
$$
             E_\omega W^{-1/8}\ge(9/10)^{1/16}.                        \tag{4}
$$
The coarser $F_{1/8}$ at this threshold suffices too. With exact normalizations, densities and independent true circles, $\lceil1/(\zeta\epsilon^2)\rceil$ trials suffice for absolute accuracy $\epsilon$ at failure probability $\zeta$ by (1) at $b=1/4$ and Chebyshev. Clipping the read above $B$ costs at most $1/B$ in mean. This leaves the cost of exact sampling and marginalized kernels open. Substituting noisy denominators is unjustified. Independent replication multiplies $F_b$ and $Z$. A shared trajectory gives one trial. At depth $k\asymp\sqrt j$ with $b=1/(2k)$ the sufficient threshold is within order $1/k$ of one, costing order $k^2/\zeta$ trials at that resolution. The available range of $b$ is a guarantee, without an optimality claim.

For one rare bit of [CR278 (4)](critic278.md), $u=t^j\to0$, stationary rare mass $u^2$, the true rare probability is $u+O(u^2)$ and both pair laws put $O(u^2)$ on mixed labels. On the common pair $h=1+u/2+O(u^2)$, $r=1+O(u^2)$. On the rare pair $h/r=O(\sqrt u)$. To control the mixed contribution use fixed equal arcs and the explicit mixed entries. Indeed for fixed $t<1$, both mixed pair probabilities are asymptotic to a positive constant times $u^2$ by CR278's formula for $c_s$, so $r$ is of order $u$ and $h=O(\sqrt u)$. Hence for fixed $t<1$, $k\ge2$ and equal arcs,
$$
        F_b=1-(1+b/2)u+o(u)\qquad(0<b\le1/(2k)).
$$
This sharpens the lower-power test. For any number $N$ of independent rare bits with $Nu\to0$, (1) forces $F_b\to1$, including **both** growing multiplicities of CR278 (4) that defeat the root or the logarithmic read.

At the other end take $n$ independent fair signs with $t^j=1/n$ and $k\ge2$ fixed equal arcs. The resampled one-sign correlation is
$$
 c=\left[(t^{j/(2k)}+t^{j-j/(2k)})/(1+t^j)\right]^k
   =t^{j/2}+o(t^{j/2}).
$$
For endpoint sign product $\sigma$, $h=(1+t^{j/2}\sigma)/\sqrt{1+t^j}$ and $r=1+c\sigma$. Since $E_\pi\sigma=O(t^{j/2})$, Taylor expansion gives $F_b=(1+t^j)^{-b/2}(1+o(t^j))$ per factor. The product tends to $e^{-b/2}$. The two powers in (1) are therefore sharp for the endpoint read over this positive transfer class in the indicated common range.

## 4. Physical test and decision

Use $j=M$, $8\mid M$, spatial cube of side $2M$, $M/m\to A_0\in(0,\infty)$ on [UV235](outside235.md). A hidden factor of ratio $e^{-1/m^2}$ multiplies $Z$ by $2-o(1)$ regardless of its stationary weights. A second unit gives at least two by direct sum, illustrated by the limit of the positive bit. The massless scalar of [CR278 §3](critic278.md) fails (4) even after removal of the spatial zero mode and restriction to the even transfer. The quadratic products on the first six shells alone contribute more than $1/9$ to the excess. For the even transfer average simultaneous sign reversal in the half factor before forming the laws. The finite-mode Gaussian log ratios are integrable by the quadratic bounds for Gaussian densities and their two-sign mixtures. For mass $\lambda/m$ with $\lambda>0$, the scalar heat tends to one in the mesh then large-aspect limits by the same summable bound as in CR278. Thus (4) passes at sufficiently large fixed aspect there. On the **Wilson** inputs of [CW277 (2)](crit277.md), (1) already forces the left side of (4) to be at most $e^{-g(A_0,q)/16}<1$ eventually for a fixed sufficiently late stage $q$. A vanishing deficit at fixed aspect is untenable.

**Decision.** Use (4) at one sufficiently large fixed aspect. This tolerates arbitrary gapped rare multiplicity when the same-period heat tends to one and preserves sensitivity to slow states even when packet overlaps vanish. It would give $Z_M\le10/9$. On OR263 this implies $\|R_l^n v\|\le e^{-cn/M}\|v\|$ on the entire Perron complement for $l\ge2M$ and all $n\ge0$, including after arbitrary waits. First take the stationary spatial limit with each cylinder's own Perron normalization, then the mesh limit with $n=\lfloor mT\rfloor$ on a total translated Gram match including the constant. The resulting bound would be $e^{-cT/A_0}$ and give a simple vacuum there. [GA30](activation30.md#limits-and-discrimination) alone leaves a static sector. The decisive missing step is a Wilson lower in (4), for instance by bounding the moderate values of the four-edge read. The nontrivial total interacting construction, unselected simplicity, physical edge and general compact simple groups are open.
