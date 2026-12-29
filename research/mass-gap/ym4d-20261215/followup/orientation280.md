# OC280. The orientation of a Wilson row on the entire slow space

29 December 2026 UTC. Exploratory argument using the Wilson transfer of [OR263](orbit263.md) and the repeated-event method of [EX270 §2](swap270.md). [Checks](orientation280.py). No empirical input or independent verification.

## 1. A compression with no orientation signs

Use isotropic four-dimensional pure Wilson SU(2), probability Haar and cost $\beta(1-\mathrm{Re}\,U_p)$ once per face, with $\mathrm{Re}=\operatorname{Tr}/2$. Use the ordinary positive transfer $R=T/\|T\|$, both spatial half weights and integrated temporal links. On the periodic spatial cube of integer side $s$ put $V=s^3$. Fix a tree containing every straight open line in the first spatial direction from layer 0 to layer $s-1$, connected by a tree in layer 0. Use the $q=2V+1$ non-tree links in tree gauge as coordinates. Include the wraps. They are product Haar before weighting, by invariance conditional on the tree. Functions invariant under simultaneous conjugation give the physical row space.

Let $J$ invert every one of these $q$ coordinates individually, with no reversal of the label list. This Haar-preserving involution commutes with simultaneous conjugation. Put $P=(1+J)/2$. Write $F_i=r_i+v_i$ for the real and imaginary quaternion parts. On physical functions $P$ is precisely Haar conditioning onto
$$
        r_i,\qquad v_i\cdot v_a=r_i r_a-\mathrm{Re}(F_i F_a),
                \quad a\in\{1,2,3\},\quad a<i\le q .              \tag{1}
$$
The first three imaginary vectors span almost surely. Their Gram and the remaining coordinates in this basis determine the list up to $O(3)$. Conjugation is $SO(3)$ and $J$ adds $-I$. A measurable representative is given by triangular factorization. Thus (1) uses $4q-6$ continuous numbers without the orientation of the first triple. Pointwise this discards a sign even on generic orbits.

There are absolute $c,C,\beta_0>0$ such that for $\beta\ge\beta_0$, $s\ge C\sqrt{\beta\log\beta}$,
$$
 \boxed{\|R^{1/2}J R^{1/2}\|\le \epsilon
       =\exp[-c V/\sqrt{\beta\log\beta}].}                           \tag{2}
$$
Hence for every $v$ in $1_{[\rho,1]}(R)$, $0<\rho\le1$,
$$
 \left|2\|Pv\|^2-\|v\|^2\right|\le(\epsilon/\rho)\|v\|^2 .
                                                                        \tag{3}
$$
Use $R^{-1/2}$ on the band. This is simultaneous over all normalized survivors in the band after any wait, with any stationary mass or spatial momentum. It includes the Perron vector. On the entire row space $\|2RPR-R^2\|\le\epsilon$, even before imposing a band. Reversing the ordered products inside this proof, or treating $P$ as an exact projection commuting with $R$, would change the conclusion.

## 2. A conditional angular estimate

Use the original variables on a periodic space-time torus. When no two chosen links share a square, conditional on all others their laws are independent with densities proportional to $\exp(h_i\cdot U_i)$ on the unit three-sphere, $|h_i|\le6\beta$. Consider an ordered product of $D$ such links. Its law changes in total variation by at most
$$
                 \sqrt{3\beta/(2D)}\,|t|                              \tag{4}
$$
under either left or right multiplication by a quaternion of angle $|t|\le\pi$. Indeed factor out deterministic centers and commute them to the left by conjugating the remaining independent centered variables. They have densities proportional to $\exp(b_i\mathrm{Re}\,U_i)$, $0\le b_i\le6\beta$. For a unit imaginary $w$ set $g_l=\exp(ltw/D)$. Replace $U_l$ by $g_{l-1}^{-1} U_l g_l$. The product acquires the desired right shift. The relative entropy of the shifted list against the original is
$\sum_l b_l E\mathrm{Re}\,U_l(1-\cos(t/D))\le 3\beta t^2/D$
by rotational symmetry. Apply data processing and Pinsker. Left shifts follow from centrality after removing the fixed factor. Fixed outside multipliers or inversion of the product preserve the estimate.

Take $\tau=L\sqrt{\log\beta/\beta}$, $d=\sqrt\tau$, $a=1000d$ and $D=\lceil 10^6\beta a^2\rceil$, with $L$ a sufficiently large absolute constant chosen in §3. Increase $\beta_0$ so $a<1/2$. The following conditional probabilities are at most $1/64$, allowing arbitrary outside left and right factors and inversion on the variable product.
* For such a product $Y$, $|\operatorname{Im}Y|\le d$.
* For such a product $X$, fixed $Y$ with $|\operatorname{Im}Y|>d$ and fixed unit $W$, $|XYX^{-1}-W|\le\tau$.

For the first event average a right shift over $0\le t\le a$. The target is the union of two geodesic caps of radius $\arcsin d\le2d$, so the time spent is at most $8d$. For the second shift $X$ on the right with $w$ perpendicular to $\operatorname{Im}Y$. Two shifted conjugates are chord distance $2|\operatorname{Im}Y|\,|\sin(t-t')|$ apart. The time spent is at most $\pi\tau/(2d)$. Divide by $a$ and add (4) at $a$. Neither statement assumes that the product has reached Haar.

## 3. A separating event and its repeated cost

Use disjoint two-by-two sets of vertices in each transverse plane, for example bases $(2i,2j)$ with $0\le i,j<\lfloor s/2\rfloor$. Test the elementary transverse square in each such set at every layer $z=D,\ldots,s-1$. For $s\ge4D$ there are at least $V/20$ tests. Let $E$ be the row event that at least $7/8$ of them have chord to the identity at most $\tau$. We show for $B=E^c$ and $B=J(E)$,
$$
                \|1_B R^{1/2}\|\le \exp(-c V/D).                    \tag{5}
$$
Here $1_B$ denotes multiplication. On a time circle of length $2n$ require $B$ at each even row. Its probability is $\operatorname{Tr}(1_B R^2 1_B)^n/Z_{2n}$ with $Z_t=\operatorname{Tr}R^t$. A bound $\exp(-cn V/D)$ therefore suffices. Indeed $Z_{2n}^{1/n}\to1$ at each fixed cutoff, then $\|R1_B\|^2=\|1_B R^2 1_B\|$ and $\|1_B R^{1/2}\|^2=\|1_B R1_B\|\le\|R1_B\|$. All operators used in this trace have the required summability by boundedness of the finite-cutoff kernel.

For $E^c$ the raw weight is at most $\exp(-nV\beta\tau^2/320)$ since the face cost is half the squared chord times $\beta$. The partition is at least $\exp(-C_0 nV\log\beta)$ by putting all links within $\beta^{-1/2}$ of one, since each such Haar ball has mass at least $c\beta^{-3/2}$. Take $L^2>640C_0$.

For $J(E)$ fix the four directed raw transverse links $h_i$ around a tested square in cyclic order. Denote the tree paths to its vertices by $G_i$. The directed tree-gauge links are $A_i=G_i h_iG_{i+1}^{-1}$, cyclically. They are non-tree since $z>0$. The chord after $J$ is that of
$$
 A_4A_3A_2A_1=G_4h_4 X Y X^{-1} h_1 G_2^{-1},
 \qquad X=G_1^{-1}G_3,\quad Y=h_3G_4^{-1}G_2h_2 .                  \tag{6}
$$
Indeed the inverted product has the same chord as its inverse. No gauge factors have been integrated out in the sampling law.

For each required row some residue of $z$ modulo $D$ has success fraction at least $7/8$. In it either at least $7/16$ have $|\operatorname{Im}Y|\le d$ or at least $7/16$ have $|\operatorname{Im}Y|>d$ and satisfy the chord test in (6). Choose a residue and one of these two types on each even row, at most $(2D)^n$ choices. Every chosen residue contains at least $c V/D$ tests.

For a fixed choice expose all raw links except the $D$ final longitudinal links into each chosen vertex 2 for the first type, or vertex 1 for the second. With the same vertex numbering by translation, these links share no plaquette. Different transverse blocks have the selected columns at least two steps apart even across the wrap. Consecutive longitudinal links on the same line do not share a square. Selected times are nonadjacent. The segments on a line have disjoint links. Thus their conditional law is product. Reveal them in order of increasing $z$ on each line. The earlier prefix is known, the new segment is fresh, and all unselected columns and the transverse tree in layer zero are fixed. In the first case only $G_2$ in $Y$ needs revealing. In the second only $G_1$ varies, hence $Y$ and the target $W=(G_4h_4)^{-1}G_2 h_1^{-1}$ are fixed. Section 2 bounds each indicated success conditionally by $1/64$ even given the past.

With $N$ tests in total, a union over success subsets costs at most $2^N 64^{-7N/16}$. This argument conditions only after fixing the choices and never conditions on their being successful. Since $N\ge cnV/D$, summing over choices proves (5). Finally insert $1_{E^c}+1_E$ to the right of $J$ in (2). The first term costs (5) and $J1_E=1_{J(E)}J$ costs the other (5). Absorb constants.

## 4. A heat estimate at physical aspect

Let $K=2PRP$ on the range of $P$. This positive operator has the same nonzero eigenvalues as $A=2R^{1/2}PR^{1/2}$ by the two orders of multiplication. In particular $\|A-R\|\le\epsilon$ and $0\le A\le2R$. If $\lambda_i$ are the decreasing ordinary eigenvalues and $a_i$ the decreasing new ones with multiplicity, the variational principle gives $|a_i-\lambda_i|\le\epsilon$ and $a_i\le2\lambda_i$. For integers $j\ge3$ and $\epsilon<1/16$,
$$
 \left|\frac{\operatorname{Tr}(K/\|K\|)^j}{Z_j}-1\right|
 \le e^{4j\sqrt\epsilon}-1+
        5e^{2j\epsilon}(2\sqrt\epsilon)^{j-2}Z_2 .                 \tag{7}
$$
For $\lambda_i\ge\sqrt\epsilon$ both the individual eigenratio and leading divisor have total log error at most $4\sqrt\epsilon$. The lower tail uses $a_i^2\le4\lambda_i^2$, the absolute upper $2\sqrt\epsilon$ and $Z_j\ge1$. The same Haar trial as in §3 gives $\log Z_2\le C V\log\beta$ since $T\le1$ pointwise and its norm is at least its constant-vector trial. On [UV235](outside235.md), $j=M$, $s=2M$, $M/m\to A_0>0$, the error tends to zero. Neither the ordinary Perron divisor nor the discarded signs need be known to define the left compressed heat. For example, any fixed upper strictly below $10/9$ for this compressed heat would suffice by [OR263 (1)](orbit263.md) for uniform relative loss on every larger cube and every wait. The factor two in $K$ cancels in its normalized heat. It is essential in (3) and in the approximation to $R^2$.

**Discrimination and decision.** A hidden independent sign of ratio $e^{-1/m^2}$ retained in the record multiplies both heats by $1+e^{-M/m^2}$, whereas one of ratio $e^{-\mu/m}$, $\mu>0$, contributes $1+e^{-\mu A_0}+o(1)$. It preserves (2) with $J$ acting trivially there. Thus orientation suppression alone cannot exclude a slow or a second unit. Dropping the extra sign from that extended record is not conditioning by $(1+J)/2$. Retain all ordered chord labels and all wraps. Test the actual normalized heat on (1), keeping the alternatives of the two orientations inside every conditional kernel. There is no estimate here of that remaining upper, of a total interacting match or of a physical lower edge.

## 5. Primary comparisons and verification

Read J. Watson, [Solution of the SU(2) Mandelstam constraints, §2 (7)–(18) and (21)–(23)](https://arxiv.org/pdf/hep-th/9311126). Watson uses two reference vectors, dot products and the sides of their plane. A third reference in (1) keeps relative sides, leaving the single common reflection. The determinant sign is distinct from a center flux. [EX270 §2](swap270.md) uses an alternating replacement and a repeated event. Here all non-tree links are inverted together and the four transverse ordered factors in (6) are essential.

The reason to test that lost sign was the comparison of $O(N)$ and $SO(N)$ bosons in Byoungjoon Ahn, Robert de Mello Koch, Vatsal Garg, Antal Jevicki and Junggi Yoon, [Beyond the Fock Vacuum in Finite-N Bilocal Algebras of Vector Models, §§2, 3 and 4.1.1, (4)–(5), (18)–(25), (34)–(35)](https://arxiv.org/abs/2610.30572). Their finite-mode setup assumes multiplicity-free Howe decomposition. The normal-subgroup argument retains one-dimensional characters, and antisymmetry needs at least $N$ distinct bosonic modes to realize the determinant. This suggests a missing sign in the pair algebra. It supplies no symmetry of the Wilson transfer. In particular the suppression in (2) was proved on the Wilson law, without an oscillator decomposition.

Compared the target record through 19d48fa5, including [UV235](outside235.md), [HM273](match273.md), [EX270](swap270.md) and [NG270](grid270.md). Searches of default code and open PRs for Wilson bilocal Fock, Wilson color determinant, Wilson Mandelstam and Wilson gauge pivot returned no matching result. Public searches on gauge fixing, long holonomy, angular shifts and gauge invariant signs supplied no applicable heat bound. The finite runner checks (6) on noncommuting rational quaternions, a wrong order, constants, a finite cyclic sign example and product transfers. No claim of priority or independent check.
