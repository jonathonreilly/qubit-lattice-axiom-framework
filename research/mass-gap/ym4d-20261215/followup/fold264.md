# UF264. The cost of forgetting every replica label on a Wilson double cover

29 December 2026 UTC. Working proof using [ST227 (2)](tilt227.md) and the net argument [JC254 (4)](join254.md). [Finite tests](fold264.py). Same-lineage exploratory work.

## 1. Two distinct comparisons

Take pure isotropic four-dimensional Wilson SU(2), probability Haar, $H_p=\beta(1-\operatorname{Tr}U_p/2)$ once per positive face, periodic spatial side $s$, time $M$, both positive multiples of eight. Write $V=s^3$, $Q_j=\operatorname{Tr}T^j$, with integrated time links and both spatial half weights in $T$, and $Z_j=Q_j/\|T\|^j$. The target on $s=2M$ in [OR263 (1)](orbit263.md) is
$$
                  P=Q_{2M}/Q_M^2=Z_{2M}/Z_M^2\ge 41/50.
$$
It is an affinity on **opposite rows**, after both arcs have been integrated [HC262 §3](half262.md).

Try to obtain this lower by matching whole histories, allowing separate exchanges at every link. In law 0 take two independent ordinary $M$-circles. In law 1 cut one ordinary $2M$-circle into two sheets with their successors interchanged at closure. Retain the temporal links, indexed by their tails. Normalize the fields by $Q_M^2$ and $Q_{2M}$ respectively. At every base link, including every temporal link, retain just the unordered pair of SU(2) matrices. Let $p_0,p_1$ be the resulting densities relative to pushed-forward product Haar. Put $D=\int\min(p_0,p_1)$ and $A=\int\sqrt{p_0p_1}$. For all sufficiently large $\beta$,
$$
 \boxed{\quad e^{-CV}\beta^{-3(V+2)/2}
       \ \le D\le A\le MV e^{CV}\beta^{-3(V-1)/2}.\quad}             \tag{1}
$$
Constants are absolute. When $\log M=o(V\log\beta)$ and $s,\beta\to\infty$, both negative logs are $(3/2+o(1))V\log\beta$. At **fixed** sufficiently large $\beta$ and $M\asymp\log s$ they are at least $cV\log\beta$ eventually. Any configuration-dependent matching of these normalized laws by linkwise exchanges carries at most mass $D$ in a subcoupling. This includes a simultaneous search among exponentially many assignments. JC254 retained labeled temporal-gauge rows.

## 2. A reciprocal estimate on selected faces

Draw labeled histories conditionally independently given the common unordered record $z$, using each law's own posterior. Give $z$ the unnormalized density $\sqrt{p_0p_1}$, so the resulting measure $\Gamma$ has mass $A$. Almost surely no pair ties. Work on the infinite time lift. Let $a_e^0,a_e^1$ be the periodic ordinary matrices and let $b_e^0,b_e^1$ be the joined matrices on the two lifts, toggling sheets when time increases by $M$. At each lifted edge there is a bit $\sigma_e$ with
$$
            b_e^i=a_e^{i+\sigma_e},\qquad a_e^i=b_e^{i+\sigma_e}
            \qquad(i\bmod 2).
$$
The selector is anti-periodic in time and periodic in space. Use consecutive lifted coordinates on every face, also across the seam. The **same bits** give the two inverse assignments there.

Let $E$ specify local selector patterns on $k$ distinct base faces, with fixed lifts. Use sheet 0 in lifted coordinates on each. Write $H_0,H_1$ for the sums of the corresponding true face actions. On $E$ the other sum $H_{1-i}$ is a prescribed mixed sum $\widetilde H_{1-i}$ of the matrices of law $i$. Apply Cauchy to the two base densities and the conditional posterior product with mutually inverse factors $e^{\pm(H_0-H_1)/4}$. Dropping the event **after** the substitution gives
$$
 \Gamma(E)^2\le
 E_0 e^{(H_0-\widetilde H_1)/2}\ E_1 e^{(H_1-\widetilde H_0)/2}.        \tag{2}
$$
Both expectations now use their ordinary labeled laws. No Haar independence is assumed under the posterior on pairs.

At a corner where consecutive selected bits differ, rotate one lifted vertex on just one sheet by an independent Haar gauge. Exactly one factor of the mixed plaquette changes at that corner. The true actions stay fixed. The average of the negative mixed factor is
$$
        \int_{SU(2)}e^{-\beta(1-\operatorname{Tr}u/2)/2}\,du
                    \le C\beta^{-3/2}
$$
by three-dimensional Haar cap volume. This works also in law 1 since each base vertex has two distinct lifts. It applies successively if the faces can be ordered so each chosen corner projects to a vertex unused by the remaining faces. Introduce independent gauges at all chosen vertices, then integrate them in that order. After these integrations ST227 (2) bounds $E_i e^{H_i/2}\le e^{Ck}$, multiplying the two circle bounds in law 0. Thus
$$
                    \Gamma(E)\le(C\beta^{-3/2})^k .                    \tag{3}
$$
Taking just one of the two mixed estimates in (2) would halve the leading exponent.

## 3. Find a common connected witness

Choose one outgoing positive spatial direction $d(v)$ at every spatial vertex $v$. For $v$ other than the root $(s-1,s-1,s-1)$ take the first coordinate below $s-1$. Following these edges gives a tree toward the root. Choose any direction there. At spacetime site $(t,v)$ put $\eta(t,v)$ equal to the selector on this spatial edge. These bits are anti-periodic in time.

Mark bonds across which $\eta$ changes in the lift. The marks are periodic and sum to zero modulo two around each elementary square. Connect two marked bonds if they lie on a common elementary square. Each component separately has even sum around every square, since all marks on a square are connected. Its parity on a temporal column is therefore the same on all columns by summing around a strip between neighbors. Since the overall parity is odd, one connected component has odd parity on **every** temporal column. Write $L\ge V$ for its size. There are at most $4MV C^L$ possible such components of size $L$. Choose one initial bond and a walk of length $2(L-1)$ traversing a spanning tree in the bounded-degree adjacency graph. No time choice per column is charged.

For $L\le 6144V$ choose, for each nonroot $v$, the first temporal mark of that component on its column. In the temporal plaquette over its selected spatial edge, the lower and upper spatial selectors differ. The time edge at $v$ must differ from one of them. Use that corner and eliminate the faces in order of decreasing tree distance from the root. No later face uses that spatial vertex. The faces are distinct regardless of the times. Enumerating their patterns costs at most $16^{V-1}$. Equation (3) applies with $k=V-1$.

For larger $L$, every marked bond has a mixed face incident to an endpoint. The preceding argument covers temporal marks. For a spatial mark in direction $j$ from $v$ to $w$, fix a spatial direction $i\ne j$. Compare the selected spatial edge at $v$ to the $i$ edge there, then to the parallel $i$ edge at $w$, then to the selected edge at $w$. Skip identities. Each comparison lies on a single face and some comparison changes the bit. This uses at most three choices per mark. A face can serve at most $32$ marks by its four vertices and their incident bonds. Of the resulting distinct faces, choose a vertex-disjoint family greedily. Each choice removes at most $4\cdot24=96$ faces, including itself. This leaves $k\ge L/3072$ faces. Use (3) again, paying $C^L$ for all choices and patterns. Counting witnesses and summing the geometric series for $L>6144V$ gives at most $MV e^{CV}\beta^{-3V}$. The shorter components give the stated upper. No spatial or temporal mixing input entered.

## 4. Collision lower and discrimination

Identify the labeled coordinates directly using the time links on their own tails. Let $C_i$ be the action of the two closing sets of temporal plaquettes with gluing $i$. The likelihood ratio of law 1 to law 0 is $P^{-1}\exp(C_0-C_1)$ with $P\le1$ by the positive trace expansion.

On one ordinary circle require the initial spatial row action and the closing action each to be at most $C V$. By ST227 (2) this has probability at least $1/2$ for large fixed $C$. Quantize every spatial link at that row in a maximal $\beta^{-1/2}$-separated net of the unit three-sphere by nearest point. By JC254 (4) the number of possible codes on the event is at most $e^{C'V}\beta^{3(V+2)/2}$. Indeed a triangular ordering starts from $V+2$ free links. Every further net point lies within $4+\sqrt{2H_p}$ net units of the product predicted by the three known points of a distinct face. The sum of squares of the rounded radii is $O(V)$, so summing the three-dimensional packing bounds costs only $e^{O(V)}$ beyond the free choices.

Cauchy on the code subprobabilities gives at least a quarter of the reciprocal count for two independent good circles to have the same code. On that event each closing face changes one link by at most $2/\sqrt\beta$ in chord distance. Thus $C_1\le 2C_0+O(V)$, and the normalized likelihood is at least $e^{-O(V)}$. Integrating the smaller density and then forgetting labels proves (1).

Independent repetitions multiply affinities. If normalized likelihoods are available, the square-root likelihood under $p_0$ has mean $A$ and second moment one. Its independent sample mean requires $\lceil(A^{-2}-1)/\epsilon^2\rceil$ samples for relative root mean square error $\epsilon$. This excludes evaluation and sampling costs. Reusing one common record does not yield independent powers.

On [UV235](outside235.md) with $M/m$ fixed positive and $s=2M$ this rules out paying bounded matching cost by forgetting all local labels. It does **not** imply small $P$. An independent hidden bit of physical energy $g$ multiplies $P$ by $(1+e^{-2gM/m})/(1+e^{-gM/m})^2$ while the observed Wilson overlap stays fixed. That factor approaches $1/2$ for $g\to0$, even at arbitrarily small positive stationary weight of the bit. A fixed positive $g$ passes the single-factor test for sufficiently large fixed $M/m$. For the zero-mode-deleted even massless oscillator list in [OR263 §5](orbit263.md), $Z_M>10/9$, so $p=1/Z_M<9/10$ and $P\le\min(p,p^2+(1-p)^2)<41/50$.

**Decision.** Retire the proposed matching of raw unordered histories in this geometry. Keep the actual two-pair heat test after integrating the interior. A comparison changing link values or discarding interior data need not respect (1). The physical Wilson bound and interacting total match remain open.

**Prior scope.** [UR136 §2](period136.md) propagates a label on one strip with pins. [JC254](join254.md) computes a labeled seam cost. Alberto Gandolfi's [Theorem 3.1, (11)–(12)](https://arxiv.org/pdf/1804.04247#page=10) exchanges components disconnected by active hyperbonds of a symmetric Bernoulli representation conditioned on the two-copy sum. That finite-alphabet covariance inequality does not supply a Wilson double-cover coupling. Here the connected witness and both gauge integrals test the coupling itself. See [the search record](../../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round264.md). No empirical calibration, independent check or formal verification.
