# BX71. The full leading entropy of a closed Wilson box

19 December 2026 UTC. Input 1f7409bbb. OpenAI Codex, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof. The question and notation come from the [OpenAI two-slab work, (913)–(916)][grid]. The upper bound below uses only the ordinary positive Wilson weight, elementary entropy and the bulk pressure. The conclusions on the residual use additional results of that work. Independent verification open.

Fix the positive coupling of isotropic pure four-dimensional Wilson SU(2), with exponent $\beta$ times the sum of plaquette half traces, probability Haar per unoriented link, and any translation-invariant infinite Gibbs law. Use positive links with the inverse for the other orientation. Write $H$ for entropy against product Haar, $h_4$ for its bulk density, $h_i$ for the three-dimensional entropy density of the tangential plane normal to axis $i$. Let
$$
 D=\prod_{i=1}^4[0,L_i],\qquad V=\prod_i L_i,\quad A_i=V/L_i,\quad
 A=\sum_i A_i,\quad Q=\sum_{i<k}V/(L_i L_k),
$$
with integer lengths at least four. Include all links with both ends in the closed box $W$, and likewise on each face. Let $F_i$ be one of the two faces perpendicular to $i$. Then
$$
 \boxed{\quad H(W)\le h_4 V+\sum_i H(F_i)+C_\beta Q .\quad}        \tag{1}
$$
Together with the lower bound this gives, as $\min L_i\to\infty$,
$$
      H(W)=h_4 V+\sum_i h_i A_i+o(A),\qquad e(D)=o(A) .             \tag{2}
$$
In particular the possible order-$A$ interval for $e(D)$ in (913) collapses, at fixed mesh and with no bounded-aspect assumption. It is important that the sum in (1) uses only **one** face per axis.

## 1. A finite inequality for the cuts

Temporarily omit from the action every plaquette meeting a link lying in two or more of the box faces. Call those links the rim. Omit the rim variables too. There are at most $C Q$ such links and deleted plaquettes for a single box. The same convention is used periodically, on the grid with spacings $L_i$. A retained plaquette belongs to the closed boxes containing it. Split its exponent equally between those boxes. This includes plaquettes on a face and agrees on every adjacent copy. Let $K$ be the exponential of this assigned action on one box. Its face arguments $z_{i,\pm}$ are the tangential links on the indicated face off the rim. They are disjoint. All remaining arguments are integrated inside the box. There is no pairing at a corner. In particular a link leaving an edge in a direction tangent to just one face still belongs to that face.

For each $i$ take a bounded nonnegative function $\psi_i$ on this single face list, of unit norm in product Haar $L^2$, invariant under coordinate reflections within the face with the usual link inversions. Use it on both opposite faces by translation. Put
$$
       Z_*=\int K\prod_i\psi_i(z_{i,-})\psi_i(z_{i,+}) .
$$
If $f$ denotes the ordinary infinite-volume log partition function per site, then
$$
                         \log Z_*\le V f+C_\beta Q.                \tag{3}
$$
To prove this, tile a torus with $n$ copies in each direction, $n\ge4$ even. At each interface between adjacent boxes there are two possible rules. Identify the two face arguments and integrate once, or integrate the two arguments separately with $\psi_i$ on each. The second rule is insertion of the orthogonal projection $|\psi_i\rangle\langle\psi_i|$ in place of the identity. Apply the same rule throughout each direction. With every interface separated the integral is $Z_*^{n^4}$.

Restore identifications one direction at a time. At a step in axis $i$, each layer of boxes of thickness $L_i$ gives an integral operator $T$ between the two outer arrays of $i$-face arguments. Contract all other directions within the layer by their current rules. This makes a bounded kernel on a finite product of compact groups at the fixed sizes. It is real symmetric by reflecting the layer in its middle, since each transverse rule is invariant, and reflection exchanges the two outer arrays without changing their tangential coordinates. Thus $T$ is self-adjoint and Hilbert–Schmidt. All layers are identical. The separating operator on an entire array is a single rank-one projection onto the tensor product $\Psi$ of the face functions. Consequently the two integrals obey
$$
        \langle\Psi,T\Psi\rangle^n
             \ \le\ \|T\|_{\mathrm{op}}^n\ \le\ \operatorname{Tr} T^n .
$$
The trace identity is the cyclic kernel integral, by composing Hilbert–Schmidt kernels. Even $n$ suffices regardless of spectral signs. The remaining transverse rules have exactly the same reflection property at the next step. This proof would fail if the weights used at the two ends coupled several directions and the layer ceased to be symmetric.

The final integral is the periodic partition function with the indicated omissions. Restoring all rim variables with their probability Haar costs nothing before restoring the terms. The change in log weight is bounded by $C_\beta n^4 Q$ pointwise. Divide by $n^4$ and take the thermodynamic limit, with all $L_i$ still fixed. This proves (3).

## 2. Put the marginal on each separating face

Let $p_i$ be the true density of the single trimmed face. Use for $\psi_i$ the positive square root of its average over the at most eight reflections generated by its three coordinate reversals. These functions are bounded at every finite size. In fact each link conditional, even given all other variables, is bounded above and below by positive coupling-dependent constants by bounded incidence. Iteration gives finite marginal bounds. The symmetrization costs at most $\log 8$ in divergence since the average is at least $p_i/8$. Thus the true mean log contribution of the two face functions in axis $i$ is at least $-H(F_i^{\rm trim})-\log 8$. The law used in this comparison need not itself be assumed reflection invariant.

Write $a$ for the mean Wilson exponent per bulk site. Before deletion the true mean assigned action is $V a$ exactly, by translation invariance and counting one copy of each plaquette per period cell. Deletion costs $O_\beta(Q)$. Apply the entropy lower bound on $\log Z_*$ with the true marginal of $W$ off the rim. Adding or removing any of the omitted links changes entropy by at most a constant per link by the conditional bounds just used. Hence
$$
            H(W)+V a-\sum_i H(F_i)-C_\beta Q
                           \le \log Z_*\le V f+C_\beta Q .
$$
Finally $f=h_4+a$. Indeed the log density of the Gibbs marginal on a large cube against the periodic weight normalized to mass one differs from zero by at most a constant times the boundary area, after using the same list of links. This follows by comparing each exterior-conditioned density and normalizer to the periodic ones, keeping all common interior plaquettes, and then mixing. Divide the mean log identity by the volume. This proves (1).

For clarity, the lower bound of (913) follows by taking closed-box entropy in one length at a time. Its increments decrease because the new slice with its incident links is conditioned on increasing lists after translation. The entropy is therefore at least the zero-length face entropy plus the length times the limiting slope. Iterate on the rate term, taking limits in earlier axes first. These rates commute by subadditivity on half-open base lists in the growing axes, since a terminal face in those axes costs vanishing rate. Each face contribution is at least $h_i A_i$ up to $O_\beta(Q)$ in total by the same subadditivity after discarding edge extras. The final bulk term is $h_4 V$. For the upper, $H(F_i)=h_i A_i+o(A_i)$ by tiling and $Q=o(A)$. This proves (2).

## 3. Residual consequences

Keep the [two-slab notation][grid]. Let $B$ be the union of all faces, $s_i$ the limiting information per site of distant parallel planes in direction $i$ in the given state, and $S=\sum_i s_i A_i$. With (913) and (914) we now have
$$
 \boxed{\quad 2\sum_i h_i A_i-H(B)=S+o(A),\qquad
                  I(W;E)=I(B;E)=S+o(A).\quad}                     \tag{4}
$$
Only the second assertion requires bounded aspect ratios and the specified exterior or separating shell $E$ with growing clearance and bounded enlargement. For equal $s_i=s$ on a cube, both leading terms are $4sL^3$.

There is also a restriction on how much of the first term must be carried by just one parallel pair. Give the link overlaps to single faces, losing $O_\beta(Q)$ in finite entropy formulas. Denote the two trimmed $i$-faces together by $P_i$, their internal mutual information by $I_i$, and the remaining faces by $C_i$. Let $\mathrm{TC}(C_i)$ denote the sum of the six separate entropies minus their joint entropy. By (4),
$$
    I_i+\mathrm{TC}(C_i)+I(P_i;C_i)=S+o(A).
$$
The last two terms together are at most $2\sum_{k\ne i}s_k A_k+o(A)$. Indeed $H(C_i\mid P_i)$ is bounded below by $2\sum_{k\ne i}(h_k-s_k)A_k-o(A)$ by the lower-bound tiling in (915). Keep fixed small cubes on each face away from crossings, condition also on its whole remaining plane and the distant exterior in the entropy chain, then use (824) first at growing clearance and then at growing small-cube size. Each opposite face has growing distance. The discarded edge area has vanishing fraction. Thus
$$
     s_i A_i-\sum_{k\ne i}s_k A_k-o(A)
                \ \le\ I_i\ \le\ s_i A_i+o(A).                   \tag{5}
$$
The upper uses the same conditional tiling on a single face. For equal $s_i=s$, spatial side $L$ and time $j$ with $j/L\to\alpha\in(0,1/3)$ the lower limit for the temporal pair per spatial site is at least $s(1-3\alpha)$. The statement is about actual growing records within the infinite state. Unlike a bare constant times $j/L$ error, the leading loss is proportional to the possible residual.

These formulas are consistent with a nonzero $s$. For instance the arithmetic choice $I_i=s_i A_i$ and zero total correlation among the four pairs satisfies (4)'s face budget and (5). This is no example of a Wilson state. Establishing a vanishing density or an exponential upper on the heat decrease remains a separate problem.

## 4. Why the joint boundary substitution fails

It is tempting to replace the product in (3) by the square root of the **joint** density of the boundary. Its expected log would gain half the total correlation, exactly what could force a zero residual. There is no such inequality from symmetry and positivity alone, even for the leading eigenvalue normalization at fixed block size.

Take a square vertex model with an independent binary link variable on each edge under uniform reference. With $a,b$ the left and right arguments and $c,d$ the bottom and top ones, take the weight $4M_{ab}M_{cd}$, with $M$ the symmetric stochastic matrix having diagonal $0.9$ and off-diagonal $0.1$. Every line is a separate chain. On an $n$ by $n$ torus the partition function is $(1+0.8^n)^{2n}$ and the limiting log per site vanishes. In the stationary limit the one-vertex boundary density against the reference is the weight itself. The single edge tests are one. The proposed joint integral instead equals
$$
               2(0.9^{3/2}+0.1^{3/2})^2=1.568>1.
$$
This refutes the unrestricted finite projection step. The small model has no persistent density and says nothing against a possible large-box estimate with subarea error for Wilson theory.

[Finite controls](face71.py) and [output](FACE71.txt) check the incidence count on two four-dimensional grids and a separate cyclic contraction with nontrivial face reversals. For the role of symmetry take the entrywise positive matrix with rows $(1,16)$ and $(1,1)$. Its quadratic form on the normalized constant vector squared is $90.25$ while the trace of its square is $34$.

[grid]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/06bd3e33e39249e5ae1ed3067dc115c6438695eb/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md#face-grid
