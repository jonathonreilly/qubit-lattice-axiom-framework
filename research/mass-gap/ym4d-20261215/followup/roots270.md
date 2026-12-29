# RC270. A deterministic Wilson table with bounded bits per link on the physical sequence

29 December 2026 UTC. Working proof on ordinary four-dimensional isotropic pure Wilson SU(2), probability Haar, $H_p=\beta|1-U_p|^2/2$, integrated time links, both spatial half actions. [Rational controls](roots270.py). Same-family work. No empirical premise.

## 1. Simultaneous estimate

Let $V=s^3$, spatial period $s\ge4$, $2\le\beta$ with $\log\beta\le V$. Set $R=T/\lambda$, $\lambda=\|T\|$, and $Z(t)=\operatorname{Tr}R^t$. For every $D\ge1$ there are **at most $\exp(C_D V)$** row nodes with positive weights, chosen without $\lambda$, any large-time kernel, or spectral data. Use the one-step integral
$$
 B_{ij}=\sqrt{w_iw_j}\,T(x_i,x_j),\qquad C=B/\|B\|.
$$
The table is strictly positive entrywise and positive semidefinite. For the decreasing eigenvalues $r_j,c_j$ of $R,C$, padded by zeros,
$$
 \boxed{\quad
  \|r-c\|_{\ell^2}\le e^{-DV},\qquad
  \sum_j |r_j^t-c_j^t|\le t e^{-DV}\quad (t\in\mathbb N,\ t\ge2).
 \quad}                                                           \tag{1}
$$
This bounds the full heat including every multiplicity. One rule works simultaneously for all $t$. Compared with [CT216](cubature216.md) and [TI269](isometry269.md), the label length per link no longer grows like $\log\beta$ on this sequence. The rule is joint and uses a tree. No translation-character assertion or cost bound for finding the cubatures, storing their real coordinates or evaluating the time-link integrals.

## 2. A budget for all root cells

Use the three-dimensional version of [PL220x §5](critic220x-length.md#5-uniform-verification-of-the-face-input-on-arbitrary-rectangular-periods). Fix to identity the tree of links in direction $i$ with later coordinates zero and $x_i<s-1$. Conditional on the tree, gauge transporting all other links preserves their product Haar. Integrated time links give separate gauge invariance at the two ends, hence the reduced kernel has precisely the original nonzero spectrum by pullback and integration over the discarded tree. Residual common conjugation need not be divided out. Retain the three winding seeds. Write $q=2V+1$ for the remaining links and $S$ for the total spatial face cost. For any fixed $a>0$,
$$
             \int e^{-aS}\le e^{C_a V}\beta^{-3(q-3)/2}.             \tag{2}
$$
Indeed keep only $q-3$ triangular plaquettes. Process directions in order, first the wraps with later coordinates zero, in increasing earlier coordinate sum. Use the square stepping back in the largest positive earlier coordinate, with the axis wrap through the origin already given. Next for links with a positive later coordinate step back in the largest such coordinate, in order of increasing later sum. The two transverse links in this case are tree links. In both cases the remaining parallel link is known and the new link enters once. These distinct squares give independent Haar variables by translation and inversion. Each costs at most $C_a\beta^{-3/2}$ after integration by the sphere radial density.

Use the eight ratio charts of TI269 §2 with $\lceil2\sqrt\beta\rceil$ equal intervals per coordinate. Product roots $b$ have centers $x_b$, masses $p_b$ between $e^{\pm C V}\beta^{-3q/2}$ by bounded chart Jacobians and link diameters $O(\beta^{-1/2})$. Assign null ties arbitrarily. Write $S_b=S(x_b)$. Chord triangle on each face gives $S_b\ge S(x)/2-CV$ throughout the closed cell. Thus
$$
 \sum_b p_b e^{-aS_b}\le e^{C_a V}\beta^{-3(q-3)/2},\qquad
 \#\{b:S_b\le LV\}\le e^{C_{a,L}V}\beta^{9/2}.                     \tag{3}
$$
The first bound with $a/2$ also bounds its tail at $S_b>LV$ with the additional factor $e^{-aLV/2}$. These are unconditioned sums. A severe pointwise conditioning can select a discarded cell.

## 3. Local polynomial approximation with a common degree

For two roots $b,b'$ and $x,y$ in their closures interpolate every remaining quaternion coordinate along the line from its center to its value, with the **same** complex parameter $z$ on both rows. Extend inversion by quaternion conjugation linear over the complex scalars, and extend the squared chord by the bilinear sum of squares of the four components. This agrees with the action at real unit quaternions. Extending only $1-\operatorname{Tr}U_p/2$ off the unit sphere need not have the same bound.

On $|z|\le2$ the change of every face word has complex Euclidean norm $O(\beta^{-1/2})$ by multilinearity, including any real temporal pins. For real $u$ and complex perturbation $v$,
$\operatorname{Re}[(u+v)\cdot(u+v)]\ge |u|^2/2-|v|^2$.
Hence each extended real part costs at least half its center cost minus a constant. Integrate the time links retaining just temporal faces over a spatial spanning tree. Leaf integration costs at most $(C\beta^{-3/2})^{V-1}$ for any centers. The [CL216 (1) trial](close216.md) gives $\lambda\ge e^{-CV}\beta^{-3(q+V-1)/2}$ by using the identity balls on the $q$ links and allowing all temporal transports within $\beta^{-1/2}$ of one common root transport. Consequently the analytic normalized kernel is bounded on the disk by
$$
            F_{bb'}=e^{C V}\beta^{3q/2}
                  \exp[-(S_b+S_{b'})/4].                            \tag{4}
$$
Cauchy's estimate gives error at most $2^{-N}F_{bb'}$ at $z=1$ for the Taylor polynomial through $N$. Each coefficient of order $j$ is homogeneous of degree $j$ in the coordinate increments, by expansion of the analytic exponential and integration. Use this polynomial only between roots with $S_b,S_{b'}\le LV$, and zero elsewhere. Symmetrize by averaging with its transpose. Call the resulting kernel $A$.

On each retained root choose **any** positive cubature of mass $p_b$ in its closure exact through degree $2N$ in the $4q$ coordinates. Keep tags on boundary nodes. Such rules with at most $1+\binom{4q+2N}{4q}$ nodes exist by the convex-hull argument of CT216 §1. Do not redistribute the omitted mass. Weighted evaluation is an isometry on the direct sum of these cell polynomial spaces through degree $N$, by exactness on products. Thus $A$ and its weighted table $A_g$ have identical nonzero spectra. Positivity of $B$ as a quadratic form follows by approximating any finite point combination by Haar densities on shrinking neighborhoods, using continuity and positivity of $T$.

From (3)–(4) the squared norm of the envelope under product Haar is at most $e^{CV}\beta^9$, and the part touching any bad root costs an extra factor $2e^{-LV/4}$ after increasing $C$. The same full upper holds for the grid since every retained mass is preserved. Therefore for arbitrary $E>0$ first taking $L$ sufficiently large, then $N=\lceil C_E V\rceil$ sufficiently large, gives
$$
          \|R-A\|_{\rm HS}+\|B/\lambda-A_g\|_{\rm HS}\le e^{-EV}.      \tag{5}
$$
Here and in the size estimate use $\log\beta\le V$. In particular for the projection $Q$ onto the retained polynomial space,
$\|(1-Q)1_{[\rho,1]}(R)\|\le e^{-EV}/\rho$ for every $0<\rho\le1$, by writing a band unit as $R f$ with $\|f\|\le1/\rho$. This is uniform for normalized survivors on the band after arbitrary waits. Neither rarity nor band dimension enters.

## 4. Divisor, heat and tests

The $\ell^2$ distance of ordered positive lists is at most the Hilbert–Schmidt perturbation. For comparison of a positive operator with a self-adjoint one, expand the cross trace in eigenbases, drop the negative part of the second list for an upper bound and use the decreasing rearrangement inequality on the positive lists. Indeed the squared overlaps have row and column sums at most one, hence mass at most $\min(k,l)$ on every initial $k$ by $l$ rectangle. Sum the successive differences of the two lists against these rectangle sums. Expanding the squared distance proves the claim, also by monotone approximation for infinite positive lists. Apply twice in (5). In particular $|\|B\|/\lambda-1|\le e^{-EV}$. Both lists for $R,B/\lambda$ have second norm at most $e^{C V}$ by (4) with $C$ independent of $E$. Dividing the table by its own norm costs at most another $2e^{CV-EV}$ in second norm. For $0\le r,c\le1$, $|r^t-c^t|\le t(r+c)|r-c|$ at $t\ge2$. Cauchy and increasing $E$ prove (1).

On [UV235](outside235.md), take $8\mid M$, $s=2M$, $M/m\to A_0>0$. Use the Perron unit and $C^{M/2}$ in [KL269 (1)–(4)](stationary269.md), revealing the two root addresses then the two within-root node indices. The full cumulative cost bound $1/20$ with limiting probability at least $49/50$ would imply the ordinary $10/9$ test of [OR263 (1)](orbit263.md) via (1). This uses the table's own stationary law. Closeness of the two stationary eigenvectors is neither needed nor inferred. For $k$ independent copies the log heat error is at most $kt e^{-DV}$ since both heats are at least one. The label lengths add. Sampling an exact success indicator with additive error $\epsilon$ at failure probability $\zeta$ costs at most $\lceil1/(4\zeta\epsilon^2)\rceil$ independent paths once the conditional laws are available. Repeated contraction of the deterministic table gives no independent paths.

A static bit doubles both heats if retained, and an eigenratio $e^{-1/m^2}$ would force both heats above the target at this aspect. A single extra ratio $e^{-g/m}$ with $g>0$ contributes $e^{-gA_0}$ in the limit. The six zero-mode-deleted massless oscillators in [CR266 §1](crit266.md) violate $10/9$ even by themselves. No approximation with (1) could hide that obstruction. This is a transfer of the test, without a noncompact cubature claim.

**Decision.** Use bounded bits when testing the complete root and node costs. No small bound on their sum follows from sparse support. Challenge proposals that sample the triangular plaquettes independently before using any estimate of sample count. The absolute Wilson heat upper, nontrivial interacting total match, unselected simplicity and physical edge remain open.
