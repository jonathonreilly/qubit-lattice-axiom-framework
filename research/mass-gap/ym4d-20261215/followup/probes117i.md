# Strict spatial readings for the residual, first step

20 December 2026 UTC. OpenAI Codex. Working proof after 0dde69e, independent verification open. Use a stationary infinite isotropic four-dimensional Wilson SU(2) Gibbs measure at fixed $0<\beta<\infty$, probability Haar, with the working inputs of [two-slab][two] (463)–(464), (708), (721)–(724), (733), (1068), (1070), (1206). No continuum assumption. This note proves an estimate for replacing a whole list of tied cells with tests supported strictly to one side. [AT91](atoms91.md) bounded the discrete entropy of the prediction left after omitting ties without supplementary tests.

## 1. Cells and assertion

Let $X_j$ consist of all spatial links at time $j$. Tile the spatial bases by translates of one finite cell of size $v$ along a rectangular sublattice of index $v$. The cell can be staggered, with one representative of each class. At each base use all three positive spatial links. Take $W$ for the origin cell at zero time and $P$ for the cells at that time with strictly earlier sublattice index in lexicographic order. Require the graph of links of $P$ on their endpoints to be connected, containing two fixed plaquette loops on disjoint squares joined to a common root by tree paths. It suffices to use a full left half-space for the loops. All applications here have one. Use completed fields, natural logs, the full four-dimensional exterior $E_r$ off a cube of radius $r$, and
$$
 C=\bigcap_r(P\vee E_r),\quad F=\mathcal L(W\mid C),\quad
 b=v h_3(X_0),\quad a=v\lim_{j\to\infty}J_\eta(j).
$$
Here $J_\eta(j)$ is information between complete time slices per spatial site.

Fix two adjacent spatial planes perpendicular to $x$, arbitrarily far to the left of the cell and inside the full earlier half-space. Fix **any** infinite set $T$ of integer times, $S=(T-T)\setminus\{0\}$. Use translated strict pasts $P_u$ at $u\in S$, $|u|\ge R$. Supplement them by strips on those two planes starting one step after $u$, with time length at most $\lfloor|u|/2\rfloor$. Include links between the planes and time links, with both endpoints in the strip. Write $A_R$ for these data joined with $P$. Then
$$
                  F\ \text{is measurable on }\ \bigcap_R A_R .
                                                                    \tag{1}
$$
One can even restrict the strips to **negative** $u$ (or, reversing time, use only positive $u$ and backward strips). The strict pasts can use both signs. No tied cell is needed at the sampled times for the construction. The extra tests can use normal time links. This does **not** prove lossless recovery from the sparse raw strict pasts alone. For a fixed test and accuracy the proof uses just one bounded scalar per earlier sample in addition to the strict pasts, with a fixed finite strip size independent of spacings.

## 2. The entropy available to all the probes

At $n$ times $t_1<\cdots<t_n$ in $T$ with gaps greater than $2r$, write $W_i,P_i,C_i,F_i$ in this section for the corresponding translates by $t_i$. Set
$$
     V=(W_i)_i,\quad B=\bigvee_i P_i,\quad Z=(F_i)_i,\qquad
     \epsilon_r=b-a-H(W\mid P,E_r).
$$
Take $r$ beyond the whole cell. We have
$$
 \begin{split}
   H(W\mid P)&=b,\quad H(W\mid C)=b-a,\quad \epsilon_r\downarrow0,\\
   H(V\mid B)&=nb-v\sum_{i<n} J_\eta(t_{i+1}-t_i)\le n(b-a)+a .
 \end{split}                                                       \tag{2}
$$
For the staggered extension, the entropy per sublattice index of any fixed list of rows is $v$ times its usual spatial rate. In boxes the changed bases are in a collar of bounded width, at bounded cost per link by finite Gibbs bounds. The same holds when conditioning on a whole extra row. The entropy chain in lexicographic order gives the one-cell conditional using the whole strict past, by first retaining any bounded neighborhood and then increasing it. Use (723) and screening by (708) to expand the rate of the row list in time order. This gives the last line and $H(W\mid P,X_j)=b-vJ_\eta(j)$. For clarity on the exterior limit, revealing time-zero links outside a growing box in addition to $P$ gives the same limiting entropy as erasing the interior with its full spatial complement given, per cell. In the conditional entropy chain of a large box given its complement, the conditioning at each cell lies between the strict past joined with the spatial exterior of a fixed radius (away from the fringe) and the strict past joined with its relative tail. The latter inclusion holds since the complement misses only finitely many sites. Increase the radius after the box. The erasure rate is $h_3(X_0)-s$ per site by (737), $s=a/v$. The bounded collar argument still applies, since adding a link to an erased set changes the conditional entropy by its entropy given the new complement. Use (1070) for the four-dimensional exterior. This proves (2), including the cell extension of (1068). Conditional densities in these limits lie between $e^{-36\beta v}$ and $e^{36\beta v}$ by the Gibbs rule, so projection convergence suffices for entropy convergence.

Each $F_i$ is measurable on its own row by (1070). In addition, for **every** $i$,
$$
     B\vee\sigma(Z,V_{\ne i})\ \subset\ P_i\vee E_r^{(i)},
     \qquad I(V;Z\mid B)\le a+n\epsilon_r .                         \tag{3}
$$
Here $E_r^{(i)}$ is centered at $t_i$. For the inclusion each other prediction can be represented using its own earlier cells and an exterior taken so large that it avoids the indicated box. For the inequality expand the conditional entropy of $V$ given $B,Z$ by cells and subtract from (2). In particular the total budget covers the **whole vector** of predictions.

## 3. Transfer to a different spatial support

Let $f=f(P,W)$ be a real continuous gauge-invariant cylinder, $|f|\le1$. For every $\rho>0$ there is a bounded real test $G$ with both endpoints of every read in the two chosen planes and at times $1,\ldots,L$ for some finite $L$, such that
$$
                \|E[G\mid X_0]-f\|_2\le\rho .
$$
Indeed use [IR90 §1](range90.md) and (463)–(464). The time-reflection norm of a forward test is the second norm of its projection by (708). To approximate $f$ first move it off the row in time by the positive Wilson convolution inversion in IR90, then use the translated two-plane density. The resulting supremum norm may be arbitrarily large. By (733) choose $r$ large enough that
$$
        \|E[G\mid X_0,\mathcal A_r^+]-f\|_2\le 2\rho ,
$$
where $\mathcal A_r^+$ contains the complete future from time $r$. Increasing $r$ keeps this bound, and we take $r>2L$.

Translate the test to each $t_i$. Make a bit $M_i$ of conditional mean $1/2+\delta G_i$ with fresh independent randomness, taking $0<\delta\le1/(4(1+\|G\|_\infty))$. Put $A_i=B\vee\sigma(M_{<i})$, $D_i=A_i\vee\sigma(Z,V)$. All of $D_i$ is measurable on the sampled rows and the preceding tests and coins. On adjoining $X_{t_i}$, the whole past through $t_i$ with earlier coins, and the whole future from $t_i+r$, it is still the case that
$$
 \|E[M_i\mid D_i]-(1/2+\delta f_i)\|_2\le 2\delta\rho .
$$
Indeed $f_i$ is already $D_i$-measurable. On the enlarged field the past drops out by (708), and the last display before the bit construction applies. The current coin is independent. In particular no uniform projection claim about a growing product of signed tests is required.

Use the chain rule and binary relative entropy bounded above by $\chi^2$, with comparison probability $1/2+\delta f_i$ in $[1/4,3/4]$. Replacing the true conditional mean given $A_i,V$ by this comparison can only increase the expected divergence. Thus
$$
 \begin{split}
   \sum_i I(M_i;Z\mid A_i)
    &= I(M;Z\mid B)\le I(V;Z\mid B)+I(M;Z\mid B,V)\\
    &\le a+n\epsilon_r+24 n\delta^2\rho^2 .
 \end{split}                                                       \tag{4}
$$
Since $A_i\vee\sigma(Z)\subset P_i\vee E_r^{(i)}$ with independent previous coins adjoined, conditional entropy subtraction and Pinsker give
$$
 \| E[f_i\mid A_i,Z]-F_i(f_i)\|_2\le\sqrt{2\epsilon_r}.
$$
Here $F_i(f_i)$ integrates the cell, holding its past fixed. Indeed the field includes $P_i,F_i$, whose conditional entropy for the cell is $b-a$. Project the bit estimate down to $A_i,Z$, then compare the bit means with and without $Z$ by binary Pinsker. The triangle inequality in the averaged second norm gives
$$
 \left(\frac1n\sum_i\|F_i(f_i)-(E[M_i\mid A_i]-1/2)/\delta\|_2^2\right)^{1/2}
 \le \sqrt{2\epsilon_r}+2\rho+
      \sqrt{(a+n\epsilon_r)/(2n\delta^2)+12\rho^2}.                  \tag{5}
$$
Choose $\rho$ first, then $G,L,\delta$, then $r$ and $n$ as large as needed. This order absorbs even an extremely small fixed $\delta$. Recenter at an index with error no larger than the right side. With $2r>R$ the strict readings and earlier strip data used there are in $A_R$ after recentering. Independent coins give no prediction advantage given the actual strip data, by projecting over them. For fixed $R$ the distance of $F(f)$ to that field is therefore zero. Reverse time by reflection to obtain the other orientation.

## 4. From invariant cylinders to the raw cell

Here are details because the approximations only apply to invariant functions. Under a gauge transformation at any finite set of vertices outside the endpoints of $P$, the field $C$ is fixed pointwise modulo null sets. One can take the defining exterior beyond the changed links. Invariance of the Gibbs law implies that $F$ averages freely over the gauges at the vertices of $W$ untouched by $P$. More explicitly integrate the translated conditional identities over those compact gauges, using Fubini on a countable determining family. Hence it suffices to determine the law after these gauges are averaged.

For every remaining vertex of $W$ fix a path in $P$ from the root. Regard its transport as an identification with the root frame. At the free vertices use the independent Haar identifications just described. Replace each link by transport from the root to its source, across it and back from its target. The two based loops in $P$ have nonparallel imaginary quaternion parts almost surely by finite-link Haar equivalence (take distinct independent closing edges). Their normalized first direction, the normalized perpendicular part of the second and their cross product give an oriented frame for the imaginary coordinates. This frame rotates equivariantly under conjugation at the root. In it, continuous functions of the transported real and imaginary coordinates averaged over the free identifications are invariant functions of finitely many links of $P,W$. They are approximated in second norm by continuous invariant cylinders, cutting off near zero frame denominators by a continuous invariant factor tending to one. Bounded conditional expectations contract that error. Thus the result of §3 gives the conditional integrals of a countable determining family for the framed law. The paths and frame are known from $P$. Undoing them gives the original conditional law by free gauge averaging. This proves (1).

A common hidden bit would obstruct replacing exact ties by no readings in an arbitrary process. Equation (5) uses both the fixed-cutoff projection on the left strip and its conditional accuracy after disclosing all other rows. It says nothing about the cost of taking $\beta$ to infinity or about decay in the sample gaps.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/9f97b86bdde41ba7352009d42af7f1f573307fc2/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
