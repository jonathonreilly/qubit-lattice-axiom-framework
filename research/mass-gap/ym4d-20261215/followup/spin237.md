# SN237. A fixed assignment of Wilson spins loses its nonstatic signal on connected support

28 December 2026 UTC. Working argument on the isotropic four-dimensional pure SU(2) Wilson law with probability Haar and positive-square cost $\beta(1-\operatorname{Tr}U_p/2)$. Includes mixtures. A fixed assignment allows arbitrary linear combinations of intertwiners and arbitrary normalization by the **actual** raw second norm. Coherent combinations across assignments remain open.

## 1. A one-link estimate after raw normalization

For a finite deterministic list $S$ of links, take one integer $d_i\ge2$ per link. Let $F$ be a scalar reading whose dependence on each listed link separately belongs to the span of the matrix entries of $\operatorname{Sym}^{d_i-1}\mathbb C^2$ at the link or its inverse. The coefficients can depend arbitrarily on the other links subject to finite raw second norm. Let $L$ be any square-integrable reading off the list. On any Wilson DLR law, or with exterior pins off the list and all incident squares present,
$$
 |E(FL)|\le\exp\left(-c\sum_{i\in S}
     \min\{1,d_i^4/(1+\beta)^2\}\right)\|F\|_2\|L\|_2 .       \tag{1}
$$
All constants are absolute. On a torus require sides at least four.

At a single link the conditional density is proportional to $\exp(t\cos\theta)$ after a quaternion rotation, $0\le t\le6\beta$, with $\cos\theta$ the scalar coordinate. Left translation preserves its entry space. Average further over conjugation. This preserves the mean and contracts the second norm. By irreducibility it leaves a multiple of
$$
 \chi_d(\theta)=\frac{\sin(d\theta)}{\sin\theta}
        =\sum_{h=0}^{d-1}e^{i(d-1-2h)\theta}.
$$
Indeed diagonal rotations give the displayed distinct weights and the two complexified off-diagonal generators connect successive weights in the homogeneous binary polynomials. Thus the representation is irreducible and averaging its matrix gives the scalar trace divided by $d$. The inverse has the same span by the invariant alternating form. The largest squared mean per squared norm is therefore $1-\operatorname{Var}_t(\chi_d)/E_t\chi_d^2$.

Put $s=(1+t)^{-1/2}$. The angle density is proportional to $e^{-t(1-\cos\theta)}\sin^2\theta$ on $[0,\pi]$. The integral is comparable to $s^3$ by Gaussian comparison and restriction to $[s,2s]$. On $[as,bs]$ with $0<a<b\le2$ fixed the density is bounded below by $c_{a,b}/s$. Also
$$
 E_t\chi_d^2\le C\min(d^2,s^{-2}),\qquad
 \frac{\operatorname{Var}_t(\chi_d)}{E_t\chi_d^2}
                 \ge c\min(1,d^4s^4).                            \tag{2}
$$
The first bound follows from $|\chi_d|\le d$ and integrating the squared numerator instead of $\sin^2\theta$. For the second, when $ds\le100$, compare angles in $[s/500,s/400]$ and $[s/200,s/150]$. All absolute frequency arguments are below one there. In each cosine difference use $\sin x\ge x/2$ for $0\le x\le1$, integrating the derivative between the two angles. Since $\sum_h(d-1-2h)^2=d(d^2-1)/3$, the character values differ by at least $c d^3 s^2$. Both intervals have fixed positive mass, so two independent draws bound the variance below by $c d^6 s^4$. When $ds>100$, on $[s,2s]$ both $\sin(d\theta)\ge1/2$ and $\sin(d\theta)\le-1/2$ hold on sets of length at least $c s$ by counting full periods. There $\sin\theta\le 2s$, giving variance at least $c/s^2$. This proves (2).

Select links sharing no squares with each other, retaining at least $1/19$ of the weight in (1) by coloring. Indeed there are at most 18 conflicting links per link. Condition on all unselected links. The selected links have product law. The joint entry constraint puts $F$ in the tensor product of those finite spaces, since the individual Haar projections commute and the conditional law is equivalent to product Haar with bounded density and reciprocal at every fixed finite list. Conditional integration therefore has norm at most the product of the single-link norms on that space. Apply (2), then conditional and ordinary Cauchy, proving (1).

For fixed $d\ge2$ the quotient in (2) is asymptotic to $(d^2-1)^2/(6t^2)$ as $t\to\infty$. Indeed $\sqrt t\,\theta$ converges with moments to the radius of a standard three-dimensional normal by the same Gaussian domination. The expansion $\chi_d/d=1-(d^2-1)\theta^2/6+O_d(\theta^4)$ and the variance six of the squared normal radius give the result. Thus a universal order $1/\beta$ squared loss is false in the scalar conditional comparison, already at six aligned staples. A unitary matrix contraction such as [CT230](charge230.md) uses a different norm.

## 2. A physical obstruction for connected supports

On the unselected volume-first inputs [MT200 §§1–4](match200.md) and [SH229 §§2–3](shell229.md), take a gauge-invariant $F$ of raw norm at most one whose **entire** nonconstant link support is a connected finite graph, with the entry condition on every one of its $N\ge1$ edges. Use physical buffer $u>0$, inverse spacing $m$, positive transfer $R$, and projection $P_0$ on the full kernel. For future placement with that buffer,
$$
 \|(1-P_0)[F]\|\le
 C_u\min\{N/m,\exp(-cN/(1+\beta)^2)\}
 \le C'_u (1+\beta)^2\log(2m)/m                              \tag{3}
$$
at all sufficiently large $m$. For the exponential use the reflected partner in (1), taking the square root. The exponential bound holds even on the invariant part. For the first term, the diameter in each coordinate is at most $N$. When $N$ is a small enough fraction of $um$ enclose the graph in a cube of radius $O(N)$ beginning at its earliest time. Apply MT200 (1) for a single mark with its own size parameter $N$ and integrate the bound $C(N E/m)^2$ against exponential damping at the remaining buffer. Centering can only decrease the raw norm, the invariant term has been removed, and higher energies cost at most one before damping. Otherwise the first bound follows by contraction with a larger constant. Split the minimum at $N=C(1+\beta)^2\log(2m)$ to obtain the last bound.

At $\beta\asymp\log m$, even a family of such connected readings in a linear combination has vanishing positive-energy norm whenever the sum of the absolute coefficients times their respective raw norms is $o(m/\log^3 m)$. In particular any simple Wilson loop (no geometric edge repeated) in any single nontrivial character, divided by its own raw norm, loses its nonstatic signal. The same estimate (3), up to constants, holds after subtracting the mean and dividing by the **centered** raw norm whenever nonzero. Indeed, for $N\le C(1+\beta)^2$ the single-mark argument applies directly to this normalized reading. For larger $N$, (1) with $L=1$ gives $|EF|\le\tfrac12\|F\|_2$ after taking $C$ large. Then the raw and centered norms differ by at most a fixed factor and the removed constant contributes no positive energy. It does not exclude a combination using many assignments, arbitrarily repeated links, or large cancellations. The collar construction of [PS237](polynomial237.md) allows those possibilities. Nor does (3) exclude a hidden invariant on a small support. A static label or a slow component with weight tending to zero can be missed by these restricted readings.

**Comparison.** Compared CT230, [SF203](shell203.md), [SP203](sparse203.md), [LS234](strings234.md), and John C. Baez, [Spin Network States in Gauge Theory, Lemma 3](https://arxiv.org/pdf/gr-qc/9411007#page=5). The entry constraint is the fixed-edge representation condition. The second moment in (2) uses the tilted measure. The default-branch and open PR searches for Wilson fixed spin variance, Wilson spin network gap, and SU2 zonal contraction returned no corresponding statement in the displayed results. Open #10133 concerns a conditional crossover and #10124 concerns records. No novelty claim. [Finite controls](spin237.py). Same-lineage work. The total matched physical rate and the unselected vacuum remain open.
