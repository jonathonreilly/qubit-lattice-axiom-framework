# SW214. A mixed return on thin spatial walls

26 December 2026 UTC. Working argument. Open passages under the stationary Wilson law can be joined before controlling the exceptional cells. This prices every repeated **real** resampling by one error in log heat, without the arbitrary-pin input of [CR214 §§1–5](critic214.md). The surviving wall heat remains open.

## 1. A family of real passages

Use four-dimensional isotropic Wilson SU(2) with probability Haar and action $\beta\sum_p(1-\operatorname{Tr} U_p/2)$. The spatial side is $s\ge4(r+1)$ divisible by $r+1$, $r\ge2$. Write $\pi$ for the infinite-time stationary law, $\mu$ for its row marginal and $P$ for the normalized row transfer. Use a cubic grid of mesh $r+1$. In each closed cell the private spatial links have at least one strictly interior endpoint and the private temporal links are based at interior vertices. All remaining links form the walls. For a spatial grid translate $g$, write $W_g$ for the raw wall links in a time interval $[0,h]$, including spatial wall links at both ends and temporal wall links with both endpoints inside. This retains an $O(1/r)$ fraction of the links.

For full spatial rows $X=X_0,Y=X_h$ define the kernel $V_g$ against $\mu$ by
$$
 \mu(dx)V_g(x,y)\mu(dy)
   =\int\pi_{W_g}(dw)\,\pi(dx\mid W_g=w)\,\pi(dy\mid W_g=w).       \tag{1}
$$
This is the actual passage after independent conditional redraw of the two ends given the walls. Equivalently draw two whole histories independently given that same wall reading and take an end from each. It is a stationary Markov contraction, using the **open** stationary law in all three factors. In particular $V_g$ and its adjoint preserve constants. Work on the full row space, where temporal gauge integration kills the noninvariant complement of $P$. Write $\operatorname{Tr}_c$ for the trace on the orthogonal complement of one constant. All statements concern normalized transfers.

Use [TM138 (1)](tails138.md) on an ordinary periodic lattice, [SV208b §§2–3](survivor208b.md)'s pinned cell moment and frame bound, and the two-assignment calculation of [CR214 §2](critic214.md). For $\beta\ge2$, $h\ge C\beta^2$, $h\exp(-Cr^6)\ge C$, put
$$
       \delta_h=C s^3\exp[-c h\exp(-C r^6)]
$$
with sufficiently large absolute constants in the hypotheses and bound. For every integer $q\ge2$ and every word $F_1,\ldots,F_q$ of $V_g,V_g^*$ or $P^h$,
$$
 e^{-q\delta_h}\operatorname{Tr}P^{qh}
   \le \operatorname{Tr}(F_1\cdots F_q)
   \le e^{q\delta_h}\operatorname{Tr}P^{qh}.                       \tag{2}
$$
This compares full traces. The centered trace of an arbitrary word need not be nonnegative. No asserted uniform control at fixed endpoint pins enters (2).

Given any grid distribution, define $\mathcal T(C)=E_g V_g^* C V_g$ on bounded centered row operators. For every integer $p\ge1$ each of
$$
 1+\operatorname{Tr}_c\mathcal T^p(I),\qquad
 1+E_g\operatorname{Tr}_c |V_g|^{2p},\qquad
 1+\operatorname{Tr}_c|E_g V_g|^{2p}                               \tag{3}
$$
is within factors $e^{\pm2p\delta_h}$ of $\operatorname{Tr}P^{2ph}$. Indeed the first average is the squared Hilbert–Schmidt norm averaged over products of $p$ independent passages, with their labels reversed on the adjoint side. The second repeats one grid. The third averages each of the $2p$ factors independently. They need not agree. Each is covered word by word. This differs from [PQ213x (2)](quadrature213x.md), which concerns complex deformations of a prescribed local sweep.

## 2. The likelihood on one passage

In the middle third of an interval use $n=\lfloor h/4\rfloor$ consecutive steps. At fixed walls call a cell good if a completion there, allowing both private end rows to vary, has total action at most $A_0 n r^3$ in the closed cell strip. Count wall faces too. Use large absolute $A_0$. Let $\mathcal B(w)$ be the failing cells.

Given the walls, private path integrals between the two end rows factor by cell, apart from factors of a single end. Each plaquette meets at most one private cell. For each such bridge kernel $H$ and any private endpoints write
$$
 Q=H(u,v)H(u',v'),\qquad Q'=H(u,v')H(u',v).
$$
Always $|\log(Q/Q')|\le C\beta r^3$ by exchanging the two tails across one interface. Only $O(r^3)$ temporal faces can change, each by at most $2\beta$.

On a good cell [SV208b (4)](survivor208b.md) bounds the conditional moment of the strip action $S$ by $E e^{S/2}\le e^{C n r^3}$ uniformly in the two private strip end rows. In temporal gauge the upper at half coupling drops all but the incoming temporal plaquettes of the $n-1$ free spatial rows, each retained link integral costing $O(\beta^{-3/2})$. The denominator confines those same links to caps of radius $\beta^{-1/2}$ near the gauged witness. The powers of $\beta$ cancel, and the changed pins cost $O(\beta r^3)$ in the log. Here $n\ge\beta$.

As in CR214 §2 fix the initial order in two copies and allow either terminal assignment with weights $Q,Q'$. Use reference orders independent of the terminal assignment. Translating the temporal links by the adjacent axial frames preserves conditional Haar. Split at the $n$ strip interfaces, assigning the translated temporal links to the earlier block. Given unordered block pairs the relative signs have independent increments, with means $\tanh K_j$ where $2K_j$ is the log ratio of the aligned to crossed pair of interface weights. Consequently $(Q-Q')/(Q+Q')=E\prod_j\tanh K_j$. The frame estimate [SV208b (5)](survivor208b.md) and the squared chord triangle bound give $\sum_j|K_j|\le Cr^3(S_1+S_2)$. The preceding moment applies after conditioning on strip ends in either terminal assignment. Except on probability $e^{-cnr^3}$ at least half the couplings have magnitude $\le Cr^6$. Thus the odds satisfy
$$
 |\log(Q/Q')|\le C\exp[-c h e^{-C r^6}]
$$
on good cells, using the period hypothesis so the absolute mean product is below $1/2$. Coincident endpoints give log odds zero directly.

Call $\rho_g$ the density ratio on $(X,W_g,Y)$ of the resampling in (1) to the original law. For a fixed $w$, the ambient variables at the ends are the private links compatible with the fixed spatial walls. Normalize two columns of the conditional endpoint kernel. Their ratio lies within the exponentials of the absolute log cross-ratio bound, since the ratio integrates to one against the denominator column. Mixture against the terminal marginal compares each conditional column to the initial marginal. Pure endpoint factors, including both Perron weights, cancel in cross ratios. Multiplying the cell estimates gives
$$
 |\log\rho_g|\le C s^3 e^{-c h e^{-C r^6}}+C\beta r^3|\mathcal B(W_g)|. \tag{4}
$$
In particular $V_g/(P^h)$ as a pointwise kernel ratio is the original conditional expectation of $\rho_g$ given $X,Y$. All these kernels are bounded at fixed parameters by (4) and continuity and positivity of the original stationary kernel on compact row space. Products of at least two are trace class. Time reversal gives the adjoint version and $P^h$ itself uses ratio one.

## 3. Sew before bounding

Write $T$ for the unnormalized transfer with both spatial half weights and all temporal integrations, $\lambda$ for its Perron value and $\psi>0$ for its unit Perron vector in row Haar. Thus $\mu(dx)=\psi^2(x)\,dx$ and
$$
 P^h(x,y)=\frac{T^h(x,y)}{\lambda^h\psi(x)\psi(y)}
$$
for the kernel against $\mu$. In the cyclic integral of $q$ such factors the powers of $\psi$ cancel against the $q$ marginal densities. The spatial halves make one full action at each join. Conditional on the joined rows, all open paths have the original Wilson bridge laws independently. Hence normalizing by $\operatorname{Tr}P^{qh}$ gives exactly the ordinary periodic Wilson law of period $qh$, with
$$
 \frac{\operatorname{Tr}(F_1\cdots F_q)}{\operatorname{Tr}P^{qh}}
      =E_{\rm circle}\prod_{j=1}^q \rho_j .                        \tag{5}
$$
Each ratio uses its own interval, orientation and wall choice in the open law. No thermal posterior is substituted into (1).

Take any set $I$ of distinct cell and strip pairs over the whole word. On simultaneous failure the action in the union of their faces is at least $c A_0 n r^3 |I|$ by bounded multiplicity, and the union has at most $C n r^3 |I|$ faces. The middle strips of distinct passages are disjoint even when the grids differ. Apply TM138 (1) with $u=1/4$ and Markov on this very circle. For $A_0$ large the probability is $\le e^{-cnr^3|I|}$. Thus for the total number $B_*$ of bad pairs
$$
 E_{\rm circle}e^{C\beta r^3 B_*}
 \le (1+(e^{C\beta r^3}-1)e^{-cnr^3})^{q s^3}.
$$
Expand the product over subsets of pairs. This uses no independence and incurs no moment order growing with $q$. By (4), increasing the lower bound on $h$ if needed, $E_{\rm circle}e^{\sum_j|\log\rho_j|}\le e^{q\delta_h}$. Apply (5) and $E e^{-Z}\ge1/E e^Z$ to prove (2).

## 4. Two short observations, a larger mesh and scale choice

There is also a comparison requiring no long product. With $d>2h$ use $X=X_0,Y=X_d$, walls $A,B$ in $[0,h]$ and $[d-h,d]$, with possibly different grid translates. Put
$$
 R(dx,dy)=\int\pi_{AB}(da,db)\pi(dx\mid A=a)\pi(dy\mid B=b),
 \qquad H_t^2=\operatorname{Tr}_c P^{2t}.
$$
Then
$$
 e^{-4\delta_h}(1+H_d^2)\le\|R\|_2^2
   \le 1+\chi^2(\pi_{AB}\Vert\pi_A\otimes\pi_B)
   \le 1+H_{d-2h}^2 .                                              \tag{6}
$$
The kernel of $R$ is taken relative to the two row marginals. In operator order from the left reading to the right, this is a resampled passage of length $h$, an ordinary one of length $d-2h$, and another resampled passage of length $h$, by the row Markov property at the two interior joins. Apply (5) to the path and its adjoint, allowing the two extra ordinary pieces of arbitrary positive integer length with ratio one. The total thermal period is $2d$, with four marked strips. For the upper bounds, the resampling factors through conditional expectation between $A,B$, which itself factors through $P^{d-2h}$, with contractions on both sides. This needs only the elementary factorizations of CR214 §1, without the exceptional-event estimates there.

Optionally add the [WS208b](wider208b.md) paired frame estimate as a working input. Then $r^6$ in the scale and exponent of $\delta_h$ can be replaced by $r^5$ if also $h\ge C\beta r$. Require the action on each of the two axial spatial end faces through the strip to be $\le A_0 n r^2$. Simultaneous failures now cost $e^{-cnr^2|I|}$. Assign each failed cell one of its three failure types. Some type occurs on at least a third of the cells. Use the union of those faces as in §3 and absorb the choices. The paired frame estimate gives $\sum|K_j|\le C r^2(S_1+S_2)+C_{A_0}n r^5$ using the two fixed end-face costs. Its auxiliary choice depends only on the unordered raw row pair, so the sign summation remains valid. The further lower bound on $h$ absorbs the crude cost $C\beta r^3$ per bad cell.

Let $L=s/m$, $\beta\asymp\log m$, $m$ the inverse spacing. Choose $p=\lceil m^\alpha\rceil$ for fixed $0<\alpha<1$ and $h$ rounded so $2ph\sim C_* m\log L$. Take $r$ of order $(c_0\log m)^{1/6}$, or the fifth root with the extra input, $c_0$ sufficiently small depending on $\alpha$. Then $C r^6\le(1-\alpha)(\log m)/2$ in the first case, and likewise with the fifth power in the second. At each sufficiently large fixed $m$ take the spatial limit along admissible sides first. For every prescribed $J>0$, $p\delta_h=O_m(L^{-J})$ for all sufficiently large $m$. For (6) one can take $d=ph$ with the same $h$. It follows that an absolute centered squared upper $L^{-\gamma+o(1)}$ in any of (3), after subtracting one, or on the chi-square in (6), gives the same upper for the true centered heat by taking $J>\gamma$. The largest ratio then gives norm at most $e^{-\gamma T/C_*}$ after every fixed physical increment $T$ in the iterated limit, including on normalized states after any wait. The logarithmic criterion of [GA30](activation30.md) transfers separately, with its matching and vacuum qualifications.

The cost in (2) is extensive at fixed $h$ and fixed cutoff. In particular setting $h\asymp m$ and letting $p$ grow like $\log L$ does not give a small error by this estimate. The comparison permits grid translations to be changed at the joins. An absolute upper must still exclude information shared by these wall readings. An independent sign of energy $L^{-2}$ in physical units adds $e^{-2ph/(mL^2)}$ in its own centered heat. Keeping it on every wall makes the upper fail and deleting it invalidates the good-cell mechanism. A soft Bose cube fails the weaker log test as in GA30. None of these controls is a Wilson phase.

Next test the mixed return for grids shifted independently at each join, retaining the actual posterior on joined rows. Reverse this choice if a shared wall statistic retains norm one asymptotically on the physical scale or if its paired cost is no smaller than the two-observation bound. No absolute upper, nontrivial matched continuum or simple physical vacuum is obtained. [Exact diagnostic](sewn214.py) compares open conditional resampling with a cyclic enumeration at nonconstant Perron density and tests the effect of repeating a label.
