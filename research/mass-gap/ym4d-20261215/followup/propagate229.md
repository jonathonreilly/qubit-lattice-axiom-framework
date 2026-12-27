# NC229. A charged deficit needs noncentral faces in every direction

27 December 2026 UTC. Same four-dimensional isotropic Wilson SU(2) law and hypotheses as the sharpened [UD229 (1)](unstable229.md) at $n=\lceil\beta^{1/8}\rceil$, $\beta\asymp\log m$, $t=A_0/m^2$. Test an interior core link $i$ in [PC227](alternate227.md) or a torus link. Translate its base to zero. Put $b_p=|\operatorname{Im} U_p|$ in unit quaternions. This vanishes at **both** centers. For any of the eight signed coordinate directions call its coordinate $h$ and the other three coordinates transverse. Write $B_h(L)$ for the largest $b_p$ over tangential faces in slice $h$ and crossing faces from $h$ to $h+1$ with all transverse vertex coordinates of magnitude at most $L$.

For every fixed $0<\eta\le6$ there is $d_\eta>0$ such that, except on a set of link-field pairs of total $\sum_i E\,1_{\rm exception}|h_i f|^2$ at most $C\beta^{-1/16}D(f)$,
$$
 6-s_i\ge\eta\ \Longrightarrow\
 B_h(4h+16)\ \ge\ \tfrac12 d_\eta\,21^{-h-3}
 \quad\left(4\le h\le\left\lfloor\frac{\log n}{2\log21}\right\rfloor-3\right)
                                                                    \tag{1}
$$
simultaneously in every signed direction, for sufficiently large $m$ depending on $\eta$. Finite empty ranges are harmless. This excludes a fixed defect surrounded by a thick enough layer with uniformly negligible noncentral components. The lower still allows exponential decay.

Remove only the UD229 exceptional pairs. Throughout the tested neighborhood every link force is at most $1/n$, and no principal Hessian block there has second eigenvalue at most $-1/n$. Since the six incident face deficits sum to $6-s_i+d_i$, one is at least $\eta/6$. Adjoin an elementary three-cube containing this face. Some face of that cube must have $b_p\ge d_\eta$. Indeed if all are arbitrarily close to the center set the marked face must be near $-I$, and UD229 §4 gives a second eigenvalue at most $-1/64$ on the cube and one translated link. All required links are free and within distance $n$. This argument is uniform by compactness. The six faces lie within the layers $-3$ through $3$.

One layer step satisfies
$$
                  B_{k-1}(L-2)\le21 B_k(L)+4/n .
$$
For a tangential link at level $k$, the force in one common frame is a sum of the six signed transported imaginary face parts. This follows by varying that link on a unit geodesic. The four tangential terms and the forward crossing term are bounded by $B_k(L)$ away from the lateral edge, so the backward crossing term is at most $5B_k(L)+1/n$. To bound a tangential face at $k-1$, multiply the other five faces of its elementary cube after transport to one base point with suitable orientations. This gives its holonomy up to inversion or conjugation, by canceling the shared links successively along the patch of five faces. For two unit quaternions $|\operatorname{Im}(xy)|\le|\operatorname{Im}x|+|\operatorname{Im}y|$, by splitting $y$ into its real and imaginary parts. Thus the cost is one tangential and four crossing bounds. The two units of lateral margin cover all these uses.

Iterating from $h$ as far as $-3$ gives $d_\eta\le21^{h+3}(B_h(4h+16)+1/(5n))$. All intermediate coordinates fit the UD229 neighborhood for large $n$. The stated range gives (1).

**Scale check and next estimate.** At the largest displayed $h$ the requisite face has action at least $\beta d_\eta^2/(8n)$ since $1-\operatorname{Re}U\ge b_p^2/2$. On ordinary tori satisfying [ST227 (2)](tilt227.md) the probability of that layer event for a fixed base is at most $C(1+h)^3\exp(-\beta d_\eta^2/(16n))$ by the one-face moment at $1/2$ and a union bound. This estimate is **not** under the update loss or arbitrary pins. Establish its vanishing under the actual weighted loss for this layer, or produce the required noncentral tails there. Vanishing for each fixed $\eta$ would give $F=o(D)$ by boundedness and send every violating sequence to [WD229](ward229.md). An extended light Gaussian wave already passes the small-deficit alternative. No physical rate follows. Same-lineage analytic argument, no independent or formal verification.
