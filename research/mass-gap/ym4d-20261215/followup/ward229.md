# WD229. Gauge invariance and spreading of a slow Wilson residual

27 December 2026 UTC. Working argument on the same supplied model and notation as [CF229](common229.md), with no further distributional input. This addresses the small-$F$ alternative. The order of the partial star rotations in §2 matters at a rare field.

## 1. Statement

Take the [PC227](alternate227.md) pinned boxes at arbitrary exteriors, $t=A_0/m^2$ for fixed $A_0>0$, $\beta\asymp\log m$, $R\ge100/\sqrt{t}$, $q_i^2=w_{zi}/w_{\max}$. Write $\epsilon$ for the largest difference of two weights $q_i$ at links incident at one vertex, including zeros. It tends to zero by the sine formula. The support is in the interior and the whole lattice can be used for zero extensions of weighted fields. Alternatively use tori with periods tending to infinity and $q=1$. For each $m$ take any invariant $f$ in the full band through $t$ of $H$, with $D=D(f)>0$. Only strictly interior vertex gauge invariance is needed on the box. Assume along the chosen sequence
$$
                    F=\sum_i q_i^2 E(6-s_i)|g_i|^2=o(D).
$$
No smallness of the staple deficit under **other** links' residuals is assumed. Let
$$
 a_\nu(x)=q_i b_i/\sqrt{\max(3,s_i)},\qquad i=(x,\nu),
 \quad T_\mu u(x)=\operatorname{Ad}_{U_\mu(x)}u(x+\hat\mu),
 \quad \partial_\mu=T_\mu-I .
$$
Identify $\mathbb R^3$ with imaginary quaternions, so $v_i=a_\nu(x)U_i$. For pinned boxes extend links arbitrarily beyond the given field. All spatial norms below sum over the four Euclidean lattice coordinates, with expectation displayed separately.

Then
$$
 E\left\|\sum_\mu\partial_\mu^* a_\mu\right\|^2=o(D),
 \qquad
 G:=E\sum_{\mu,\nu}\|\partial_\mu a_\nu\|^2=o(D).                 \tag{1}
$$
In particular let $\mathcal A(U)$ be **any** measurable configuration-dependent set of links. Suppose on every field up to null sets, in each lattice cube of $l^4$ bases and at each orientation the set has at most $\alpha_l l^4$ entries, with
$\lim_{l\to\infty}\limsup_{m\to\infty}\alpha_l=0$
where the bounds can depend on $m$. Fixed $l$ is taken before the periods grow. Then
$$
                  \sum_i q_i^2 E\,1_{\{i\in\mathcal A\}}|g_i|^2=o(D).
                                                                    \tag{2}
$$
This rules out concentration on a bounded number of moving defects or a uniformly bounded number of coordinate sheets of bounded lattice thickness in this alternative, including on rare configurations.

## 2. Order the star by its directional derivatives

By CF229 (4), [EW227 (4)](localization227.md) and the hypotheses,
$$
       N+B+Y+E\sum_p|D_pv|^2=o(D).                                \tag{3}
$$
For the torus use $\|Hf\|^2\le tD$. Work at a vertex touching the support of $q$. Fix a unit coordinate color $u$. Denote the gauge rotation at that vertex by $e^{ru}$, acting on an outgoing link by left multiplication, on an incoming one by right multiplication by $e^{-ru}$. Write $R_i$ for this change on the individual link at $r=\beta^{-1/2}$. In left tangent coordinates its velocity at zero is
$$
         l_i=u\ \text{outgoing},\qquad l_i=-\operatorname{Ad}_{U_i}u\
                    \text{incoming}.
$$
The eight first derivatives of $V$ under these separate motions sum to zero. At the starting configuration order the links by their derivatives, nonpositive first, breaking ties deterministically. Write $X_h$ for the configuration after the first $h$ moves, $X_0$ for the initial one. Freeze the ordering for this path. Every prefix has nonpositive first derivative. At most a fixed number of faces change, with uniformly bounded second derivatives, so
$$
                       V(X_h)\le V(X_0)+C/\beta .
$$
Consequently for any nonnegative reading $A$,
$E A(X_h)\le 8!\,e^C E A(X_0)$.
Indeed on each ordering the map is a restriction of a Haar-preserving product of fixed rotations. A fixed arbitrary ordering could instead cost $e^{C\sqrt\beta}$. Restrictions to subsets of an ordering can only improve the upper. These comparisons are applied at each vertex before summing, with bounded multiplicity for any fixed incident link or link pair.

Let $j_i$ be the number of moves strictly before $i$ and write
$\Delta_i f(X)=f(R_i X)-f(X)=g_i(R_i X)-g_i(X)$.
We prove, summing over all such vertex-link incidences,
$$
       \sum_{x,i\ni x}E\,\left|
         q_i\Delta_i f(X_{j_i})-6\,a_i(X_0)\cdot l_i(X_0)\right|^2=o(D).
                                                                    \tag{4}
$$
The scalar can be taken real throughout. Values of $f$ in the telescoping sum can be any gauge-invariant version, since each transformation on an ordering is nonsingular.

## 3. Moving a single difference to the start

Fix a large constant $M$. Retain at the start of the path for term $i$ only
$$
               s_i\ge5.95,\qquad \sqrt\beta\,|U_i-n_i|\le M .
$$
The squared error in (4) on the discarded part is at most $(o(1)+C M^{-2p})D$ for some $p>0$, with $M$ fixed first. Indeed the field term is controlled by $F$ via conditional projection for small $s_i$ and by the conditional Haar tilt tail otherwise. At both endpoints of the actual $i$ move there is the prefix density bound of §2. All $s_i$ change by $O(\beta^{-1/2})$ along the path, and where $s_i\ge5.9$ the pole moves by this same order. Thus at each endpoint on the discarded part either $s_i<5.98$ or $\sqrt\beta\,|U_i-n_i|\ge M-C$ with $s_i\ge5.9$. Use $F$ and [AC228 (1)](active228.md) since $2d_i=s_i|U_i-n_i|^2$. This uses no density bound on $R_i X_0$ for a discarded input.

For a retained link, $s_i\ge5.9$ and $\sqrt\beta\,|U_i-n_i|\le M+C$ along all prefixes, including any one extra $i$ move. Therefore for each $0\le h\le j_i$ the law restricted to the retained set of $R_i X_h$ also has density at most $C_M$ relative to the original law. This follows by Taylor expansion since $|\nabla_i V|\le C(M+1)/\sqrt\beta$ there and the product maps are Haar preserving on each ordering.

At any such prefix, by (3) one may replace $g_i$ by $Z_i\cdot b_i$ in the two terms of $\Delta_i f$ with summed squared error $o_M(D)$ after weighting by $q_i$. Here $o_M$ tends to zero at fixed $M$. The coefficient and conditional pole do not change in the $i$ move. Differentiating the three coordinates, using the conditional standard deviation asymptotic of CF229 §2 and $|U_i-n_i|=O_M(\beta^{-1/2})$, gives
$$
          Z_i(R_i X_h)-Z_i(X_h)=\sqrt{s_i(X_h)}\,l_i(X_0)+o_M(1).
$$
Here $i$ has not moved before this prefix. In particular $\Delta_i f$ can be replaced by $\sqrt6\,b_i(X_h)\cdot l_i(X_0)$ in this weighted sense, since the squared discrepancy from replacing $\sqrt{s_i}$ by $\sqrt6$ costs $C_M F$ by conditional projection. At $h=0$ the further change from $\sqrt6\,q_i b_i$ to $6a_i$ costs $O(F)$ for the same reason.

Compare consecutive prefixes $h,h+1\le j_i$, moving link $j$. For all the following comparisons sum errors in weighted squared norm, paying only a fixed number of terms per star.

* When $i,j$ are nonneighbors, $P_j$ commutes with $P_i$ and $Z_i$ is independent of the $j$ coordinate as a function. Thus $\|h_j b_i\|\le\|h_jg_i\|$ by conditional projection. Subtract $P_j b_i$ at both prefixes since it is unchanged. Their density bounds and $q_i^2\le q_i q_j+\epsilon$ give a cost $O(Y+\epsilon D)$.
* On a strong pair exterior subtract $E_{ij} b_i$ at both prefixes. The exterior is identical at both. In the same way the cost is $O(B+\epsilon D)$.
* On a weak pair exterior compare the **original** $\Delta_i f$ at both prefixes. The difference equals $\Delta_j f(R_i X_h)-\Delta_j f(X_h)$ since the rotations on distinct links commute. This expression involves four values of $g_j$. At each of the four configurations $s_i\ge5.9$ and $d_i=O_M(1/\beta)$. Hence by TG228 §4 each has $s_j<5.8$ or $d_j\ge\delta$ for a fixed $\delta>0$ and sufficiently large $\beta$. Now use the four density bounds, $q_i^2\le q_j^2+2\epsilon$, $J\le5F$ and AC228. This costs $o_M(D)$. No weak-pair uniform angle is needed.

Telescoping these comparisons, then sending $M\to\infty$, proves (4). For the actual prefix increments the unweighted sum vanishes by the gauge rotation. Replacing all their $q_i$ at that vertex by one common incident weight costs $O(\epsilon^2D)$ in summed square by the prefix density bound and the difference formula using $g_i$. Summing (4) over the eight links and testing the three basis colors yields the first part of (1). Indeed the sum of the signed transported vectors is the negative adjoint divergence.

## 4. From divergence to spreading

On a face based at $x$ in directions $\mu,\nu$, put $A=a_\mu+T_\mu a_\nu$, $B'=a_\nu+T_\nu a_\mu$ at $x$. Its right logarithmic derivative is $A-\operatorname{Ad}_{U_p}B'$, whereas the linear covariant curl is $A-B'$. Their squared difference costs in sum at most
$$
 C E\sum_p |1-U_p|^2\sum_{i\in p}|a_i|^2\le C(F+D/\beta)
$$
as in CF229 §4. Thus the curl has squared norm $o(D)$ by (3). Expanding both squares gives
$$
 \sum_{\mu<\nu}\|\partial_\mu a_\nu-\partial_\nu a_\mu\|^2+
 \left\|\sum_\mu\partial_\mu^*a_\mu\right\|^2
 =\sum_{\mu,\nu}\|\partial_\mu a_\nu\|^2+
 \sum_{\mu,\nu}\langle a_\mu,[T_\mu,T_\nu^*]a_\nu\rangle .
$$
The diagonal commutator vanishes. At $x$ the other two transports differ by the adjoint holonomy around the face through $x,x+\hat\mu,x+\hat\mu-\hat\nu,x-\hat\nu$. Both paired links belong to this face, so Cauchy and the last display bounding squared chords give an expected error at most $C\sqrt{D(F+D/\beta)}$. This proves (1).

For a fixed orientation, compare $|a_i|$ to its translate by any displacement of size at most $l$ in each direction. The squared error summed in $i$ and averaged costs $O(l^2 G)$ by a coordinate path, since transport preserves norm. Average over one $l$-cube of displacements. Each destination is then counted from at most $\alpha_l l^4$ sources in $\mathcal A$, at every field separately. Hence
$$
                   \sum_i E\,1_{\mathcal A}(i)|a_i|^2
                         \le C\alpha_l D+C l^2 G.
$$
Finally use $N=o(D)$, truncate $|Z_i|$ at a fixed level $K$ in $Z_i\cdot b_i$, and bound the omitted sum by $C K^{-2}D$ via the uniform conditional fourth moment. The moment bound follows by the same scaled chart estimate for large tilt and compactness for bounded tilt, with $Z_i=0$ at zero staple. Take the limits in order $m,l,K\to\infty$. This proves (2).

**Decision and control.** A charge concentrated at isolated defects now needs nonvanishing $F/D$ or a failure of an input. The field in the other alternative spreads but may still be an extended low mode. At identity links a constant color cochain passes (1), and a transverse plane wave of lattice frequency $2\pi/N$ on a torus of side $N$ has zero divergence and gradient quotient $4\sin^2(\pi/N)$. Both pass (2) at the cochain level. Neither is asserted to be a Wilson residual. As in PC227 §5 the scalar sine spreads in both massive and massless controls and only the lighter one violates the physical-scale interior estimate. Next test transport at distances growing with $m$ and exclude the remaining noncentral stationary backgrounds using [UD229](unstable229.md). The estimates here have no speed at the physical scale. They prove neither PC227 (2), [GA30.5](activation30.md#limits-and-discrimination), vacuum uniqueness nor a nontrivial match. Same-family working proof. Reproduce the sign and ordering checks with [ward229.py](ward229.py).
