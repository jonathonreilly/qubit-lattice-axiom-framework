# Extensive adjoint defect pressure via signed-crossing folds

R19 lead, December 16 2026 UTC. Working result for actual probability-Haar four-dimensional Wilson SU(2) and the unconstrained SO(3) cosh ensemble of [adjoint19](adjoint19.md). Conditional on H17.1 and the explicit orientation forest of [map19](map19.md). This goes beyond the global rare-defect event: it bounds the **raw pressure per cell**, including at fixed coupling and arbitrarily large periods, and the unrestricted adjoint Perron top. It does not bound the normalized thermal excess.

## Arbitrary frustration word, not just twists

Let periods $n_i\ge4$, $V=\prod_i n_i$, $n_{\min}=\min_i n_i$, $\beta\ge2$. For ANY binary face cochain $b$, not necessarily closed, let
$$
 Z_b(S)=\int \prod_{f\notin S}\exp[-\beta(1-(-1)^{b_f}\operatorname{Re}U_f)]\,dU .
$$
The set $S$ of deleted faces is arbitrary, not sampled under this integral. Write $Z_b=Z_b(\varnothing)$ and $Z_W=Z_0$. There is a simultaneous diamagnetic erasure bound
$$
 \boxed{Z_b(S)/Z_W\le[C\beta^{3/4+9/(2n_{\min})}]^{|S|}.}\tag{D19.1}
$$
In particular $Z_b\le Z_W$ for every frustration word. To derive it, choose ANY time direction $i$. Write a crossing layer as the positive product convolution (including temporal gauge averaging) $C_j$ with the unsigned couplings on that layer, followed by the unitary $U_j$ that flips each spatial link by the central sign of its corresponding crossing face. This is exact: a crossing trace sign can be absorbed by changing the corresponding spatial link at one endpoint, and the temporal Haar integral is unchanged. A separate sign on every link is allowed; it need not be flat. $U_j$ commutes with the full product convolution and with the vertex gauge projection (centrality). These identities hold with any zero couplings as well. Before and after this crossing there are the tangential signed spatial multipliers $M_j^{1/2},M_{j+1}^{1/2}$, each a positive multiplication operator. They need not commute with $U_j$.

The actual signed cyclic step is
$$
 M_j^{1/2}C_j^{1/2}U_j C_j^{1/2} M_{j+1}^{1/2}.
$$
Schatten Hölder over all $P=n_i$ steps and then over these two rectangular factors with the unitary between them gives exactly the right side of (S19.2) of [sharpen19](sharpen19.md), using $C_j$ instead of $K_j$. Each trace on that right side is a replicated signed-face model in which **all crossing signs in direction i have now been removed**, and one tangential layer, with its original signs and deletions, is replicated. Couplings are zero or $\beta$; the product convolution is PSD even if some factors have rank one, so the square root exists. All operations remain on the actual gauge-invariant Haar space. The integral of the signed weights is positive even though a mixed cyclic step need not be PSD. Hence absolute trace Hölder bounds this very integral; no signed path law or character coefficients are used.

Repeat in the other three directions, in any fixed order. Homogeneity in previously processed directions persists; the remaining negative signs in each orientation are all removed when its first incident axis is processed. The terminal ratios are therefore ordinary unsigned orientation deletions. The exact mean marked-orientation count remains $|S|/V$ as in map19; all signs were removed without a cost or independent choices of coupling marks. Apply (M19.1) and its geometric mean with zero cost for the undeleted terminal model. This proves D19.1, including the no-mark case. It is stronger than removing only flat closing twists. An arbitrary sign multiplier is NOT claimed to commute with the spatial magnetic multipliers.

## Defect-loop pressure

Let $D=db$ be the binary cube cochain, and define $F(D)$ to be the union of faces bounding the cubes in $D$. If $c\in D$, exact cube holonomy gives the signed product $-1$, so the signed action on its six faces sums to at least
$$
 \alpha=6(1-\cos(\pi/6))=6-3\sqrt3
$$
as in sharpen19. Every face is incident to four distinct cubes in dimension four. Therefore for all link fields, $\sum_{f\in F(D)} h_f^b\ge \alpha|D|/4$, and $|F(D)|\le6|D|$. Dropping those faces only after taking their exact cost yields
$$
 Z_b\le e^{-\alpha\beta |D|/4} Z_b(F(D)),\qquad
 \frac{Z_b}{Z_W}\le t^{|D|},\quad
 t=[C\beta^{3/4+9/(2n_{\min})}]^6 e^{-\alpha\beta/4}. \tag{D19.2}
$$
The bound includes $D=0$. Note that the sum of cube energies was divided by four, not assumed independent.

View $D$ as a dual edge set. Closure $dD=0$ makes it Eulerian, hence every connected nonempty component contains a cycle of length at least four (periods at least four). A component of size $s$ meeting a fixed edge has at most $A^s$ choices with an absolute $A$, by the usual bounded-degree depth-first traversal. With at most $4V$ dual edges, the sum over all *Eulerian* $D$, even relaxing the global exactness condition $D\in\operatorname{im}d$, is at most the product of $1+t^{|\gamma|}$ over all possible nonempty connected Eulerian components. Compatibility is relaxed only for this upper bound. For all sufficiently large $\beta$, uniformly $n_{\min}\ge4$, $At<1/2$. Thus
$$
 \sum_{D\in\operatorname{im}d}t^{|D|}
 \le\exp(4V\sum_{s\ge4}(At)^s)\le\exp(CVt^4).\tag{D19.3}
$$
For each achievable $D$ the solutions $b$ form a translate of closed cochains; modulo exact two-cochains there are precisely 64 solutions. All exact changes of $b$ are absorbed by the corresponding sign changes of links, preserving $Z_b$. The augmented adjoint sum has uniform face bits and is exactly
$$
 Z_{\rm ad}=2^{-(3V+3)}\sum_{[b]\,\mathrm{mod}\,B^2}Z_b,
 \qquad Q(C_0)=\frac{\sum_{[b]\in C_0/B^2}Z_b}{\sum_{[b]\,\mathrm{mod}\,B^2}Z_b}.
$$
The numerator contains $Z_W$, so D19.2–3 imply
$$
 \boxed{0\le -\log Q(C_0)\le\log64+CVt^4.}\tag{D19.4}
$$
This is a deterministic partition sum argument, not reliance on the event that there are absolutely no defects with high probability. The cost per cell is at most $Ct^4+\log64/V$, where $t^4=C'\beta^{18+108/n_{\min}}e^{-\alpha\beta}$. No assumption that every defect can be locally filled is used; winding and nonexact components were included in the upper bound. The constant 64 cannot just be omitted at short finite volume.

## What this gives for the actual unrestricted top and what it does not give

For spatial side $n$, $N=n^3$ and temporal period $P$, adjoint19 gives exactly $Q(C_0)=2^{-3NP}W_0(P)/Z_{\rm ad}(P)$. Fix $n,\beta$ first and send $P\to\infty$, using compact positive transfers and positive leading eigenvalues $\lambda_{\rm ad}$ (unrestricted) and $\lambda_0$ (Wilson neutral). Uniformly in $P\ge4$, use $n_{\min}\ge\min(n,4)=4$; for large $P$ use $n_{\min}=n$. Obtain
$$
 0\le\frac1N\log\frac{\lambda_{\rm ad}}{2^{-3N}\lambda_0}
 \le C\beta^{18+108/n}e^{-\alpha\beta}.\tag{D19.5}
$$
Both tops are those of the actual operators; the scalar $2^{-3N}$ is not optional. This bound has no long-probe rarity restriction and holds at fixed coupling for arbitrarily large volumes. It is per spatial cell, not per excitation. In particular, let $p_P=-\log Q_P(C_0)$ at fixed $n,\beta$, $f=\log(\lambda_{\rm ad}/(2^{-3N}\lambda_0))$. If $M_{\rm ad},M_0$ are the actual normalized heats,
$$
 \log(M_{\rm ad}(u)/M_0(u))=p_u-uf.
$$
D19.4 and D19.5 do not control the **difference** when $u N t^4$ is large; they control each extensive piece. Also $K_{\rm ad}$ is unrestricted, not the $G K_{\rm ad}G$ magnetic-sector-selected model of adjoint19. The other magnetic sectors can contribute to heat. No claim of spectra matching, or commuting limits, follows. At the one-loop *hypothetical* scale $\log n\sim (3\pi^2/11)\beta$ this estimate of the global extensive terms is far too large. We have not constructed that matching or assumed it. A connected defect pressure which is linear in time with a controlled residual, including spatial magnetic classes and the continuous low modes, is the next concrete estimate. If achieved, it would remove the slow accumulated normalization loss rather than carry a new large extensive term.

S19 and D19 are applications of simultaneous cost accounting with the actual common period and all six orientation marks. In the exact augmented factor, different bits are conditionally independent given the common adjoint field, but neither the cube defects nor the Wilson constrained bits are independent. D19.3 is a counting bound over all allowed labels, not sampling. For independent replicated whole path experiments the log ratios add, while repeated constraints on one field do not create independent samples. A sign-free massless Gaussian has this pressure penalty identically zero and still fails the short-aspect neutral seed. The separate primary source reading, pin and mirror limitations are recorded in map19 and the two source records. No arithmetic or theta-lift theorem substitutes for the signed-crossing positivity. Finite [diagnostics](defect19.py) check the signed matrix trace fold and the exact defect quotient cost; these are same-lineage and do not independently certify the analytic argument.
