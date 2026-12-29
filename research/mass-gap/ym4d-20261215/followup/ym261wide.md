# WG261. Removing the twists of the constrained three-cut spin

29 December 2026 UTC. Use the ordinary pure four-dimensional Wilson SU(2) model and the three **shared** outgoing fields of [CT260](triangle260.md). Take $V=s^3$, $s,h$ even, $h\ge4$, $b\ge2$ and $s\ge64\sqrt b$. Use probability Haar, both spatial half weights and $H_q=b(1-\operatorname{Tr}U_q/2)$. Use the normalized gauge of [DG98 §§1–3](dyadic98.md) on periodic rows. Its weak-field input is $E H_q\le C$ for each face on the ordinary tori, e.g. [H17.3](heat17.md). The function $B_s(w)$ is the orbit log at all identity links as in [WT261](ym261signed.md), now defined at every real $w\ge0$. For either $A=P,Q$,
$$
 0\le B_s(w)-G_A(w)\le CVw\log^3(2b)/b,\qquad w\ge0.                \tag{1}
$$
Thus the signed contribution through **any** $w=o(b/\log^3(2b))$ is $o(V)$, without analytically continuing the local series. This is still far above the required order-one error on most of this range. Compare [PR98 §3](period98.md) for another seam with a single O(4) bond and open ends. The present spins have a constraint at each site and the base tori are periodic.

## 1. Strip the twists by spatial trace Hölder

With the notation of CT260, at each vertex set $g_{ij}=k_j^{-1}k_i$ for the three pairs of the directed cycle. The spin is this **whole triple**, with the pushforward of the three independent Haar measures, independent between sites. For example $g_{31}g_{23}g_{12}=1$ in the forward cycle. Inverting the order of a noncommutative product here would alter the constraint. For $e=u\to v$ the wrong bond for $ij$ is
$$
 g_{ij,v}\cdot X_{j,e}^{-1} g_{ij,u} L_{i,e}.
$$
Thus the three exponentials together give $\exp(w\langle a_v,O_e a_u\rangle)$ for a triple $a$ in $\mathbb R^{12}$ and an orthogonal matrix $O_e$. The displayed formula follows by taking the real part of $g_{ij,u}L_{i,e}g_{ij,v}^{-1} X_{j,e}^{-1}$ and cycling its last factor to the front. No invariance of the spin measure under arbitrary $O_e$ is assumed.

For any fixed twists, split a spatial axis into its $s$ layers. The untwisted kernel between layers is a Gram kernel of vectors $p(x)$ by the exponential tensor series applied to the concatenated coordinates of the layer. A twisted kernel has the same features with an orthogonal map $U_i$ on one side, by acting on each tensor power. Let $W_i$ synthesize the features against layer functions with the square root of the positive within-layer weight included. These operators are Hilbert–Schmidt by boundedness at finite volume. The partition is the trace of a cyclic product of $W_{i+1}^* U_i W_i$. Schatten Hölder gives the upper
$$
 \prod_i\|W_i\|_{2s}^2=\prod_i\left(\operatorname{Tr}[(W_i^*W_i)^s]\right)^{1/s}.
$$
Each new trace has no twist in this axis and repeats one within-layer pattern. Its layer measure is still exactly the same constrained product over vertices. The orthogonal map acts on the ambient tensor features and is never used as a change of the spin variables. Repeat in the remaining axes. The bound is $e^{B_s(w)}$. This uses no pairing expansion for the constrained triple.

Conversely, transform each pair $X_i,L_i$ by common vertex changes in that row, absorbing them by right translations of the $k_i$. In the untwisted spin measure use Jensen on the difference of exponents. This measure is invariant under $k_{i,x}\mapsto k_{i,x}u_i$ with one constant $u_i$ per row. Indeed $g_{ij,x}$ becomes $u_j^{-1}g_{ij,x}u_i$, preserving the ordered product relation by telescoping. In the twisted bond this conjugates $L_i$ by $u_i$ and $X_j$ by $u_j$. These are distinct indices even though other bonds also read them. Averaging the difference term by term, the expected twisted bond is the expected flat bond times $\operatorname{Re}L_i\operatorname{Re}X_j$. Since the flat expectation is at most one and $1-ab\le(1-a)+(1-b)$ for $a,b\le1$, the frozen log deficit is at most
$$
 \tfrac w2\sum_{i,e} (|1-X_{i,e}|^2+|1-L_{i,e}|^2)
$$
in **any** such frames. Also $|L_i-X_i|^2=2H_{i,e}/b$. Jensen once more on restoring the Wilson law reduces (1) to constructing gauges for a single incoming row $U$ with
$$
 E\sum_{e=x\to y}|g_x U_e-g_y|^2\le C V\log^3(2b)/b .                \tag{2}
$$
A randomized frame conditional on $U$ suffices.

## 2. Restore the ordinary row

Apply [DG98 §§1–3](dyadic98.md) to each incoming row separately, taking its spatial side $s$ and coupling $b$. It bounds the expected minimum squared chord sum in (2) by $CV(s^{-2}+\log^3(2b)/b)$, absorbing $s^{-2}$ here. The vertex gauges there act on the other side by inversion. In its convention $|f_x-U_e f_y|=|f_x^{-1}U_e-f_y^{-1}|$ for unit $f$, so take $g_x=f_x^{-1}$.

For the input to that construction one can also derive the needed rectangle order directly. For lengths $a,d\le s/4$ in the row, $\|1-U(a,d)\|_{L^2}\le C\sqrt{ad/b}$ by [R12's two cuts](reflection12.md). Cut through the midpoint and antipode of a doubled side. Given all links tangent to the cuts, the transported opposite paths are conditionally iid. Their mean squared difference is at most twice the mean squared distance from the middle path. Hence doubling costs at most $\sqrt2$ in chord norm. Start with a unit face, then divide arbitrary integer lengths into distinct dyadic lengths, using the triangle inequality on the resulting rectangles. The sum of square roots costs at most a constant times the square root of the length. Neither independence of rectangles nor interchange of periods is needed.

This is sufficient for DG98 (3)–(4) and §3. Its extended frame is normalized only after stopping on small scales where necessary and accounting for the changes of the stopping coefficients. The Gaussian projection there uses one common column over all vertices. We need no coupling between frames on different incoming rows. Each has the stated marginal since the two base tori are ordinary until after the orbit log is formed. Restore their joint law only once, as in §1. In particular no factorization of the three incoming rows was used. This proves (1).

**Decision.** The signed contribution through $w$ is bounded by the same right side since both log deficits are nonnegative. At $w=b$ even a constant per edge would still overwhelm [SW259 (4)](sweep259.md). Keep the [WA261](ym261all.md) cancellation on the small disk and the hidden-level control of WT261. The full order-one continuation and the physical gap remain open. The [controls](ym261wide.py) include the ordered noncommuting bond, the independent conjugations, a constrained sign cycle, the midpoint coupling, a two-angle normalization and reflection. Same-family working calculation.

**Prior scope.** Compare Afonso S. Bandeira, Amit Singer and Daniel A. Spielman, [Algorithm 2.3, Theorem 2.4 and Lemma 3.6 with its proof](https://arxiv.org/pdf/1204.3873#page=11). Their full unit-vector assignment for a connected weighted graph with orthogonal edge maps controls local normalization by charging vertices with small norms, paying the inverse second normalized graph Laplacian eigenvalue. On the spatial torus that factor grows like $s^2$ by Fourier modes. DG98 charges the scales where normalization fails. [ST138](stationary138.md) also uses a common quaternion Gaussian. Searches of main and open PRs for Wilson gauge interpolation multiscale, quaternion Gaussian rounding and twisted chord transfer yielded no matching proof. No external normalization result is assumed.
