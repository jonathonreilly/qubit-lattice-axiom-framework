# BC103i. Exponential moments and the signed cost of a box crossing

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof with [OA64](outside64.md), [BX64](boxes64.md) and [DG98](dyadic98.md). No framework premises. [Selection](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round103.md). Independent verification open.

Use the isotropic pure SU(2) Wilson torus of OA64, even spatial side $s\ge8(R+1)$, even period $B\ge4$, any $\beta>0$, probability Haar, $H(U)=1-\operatorname{Re}U$ for a unit quaternion. At $k$ specified time steps allow only the temporal faces erected on the internal edges of an axis-parallel spatial box with each side at most $R$ steps. Different locations, shapes and gaps are allowed. At all other steps allow every temporal face. **Keep all spatial plaquettes**. Let $F_*$ be this maximum set. Use
$$
   D(F_*)=2\log Z_B(F_*)-\log Z_{2B}(\text{both lifts of }F_*),
   \qquad d(A)=\sum_{U\subseteq A}(-1)^{|A|-|U|}D(U).
$$
For $L=R+1$, $J=\log(2L)$, there is an absolute $C$ such that with
$\gamma=\exp(-C L^5 J^2)$,
$$
     \boxed{\left|\sum_{A\subseteq F_*}d(A)\right|
          =|D(F_*)|\le 8 e^{-\gamma k}\qquad(\gamma k\ge10).}       \tag{1}
$$
A forest or empty crossing gives zero. This improves the exponent in the radius in BX64. The separate costs of typical and exceptional gauges matter.

## 1. A joint bound at an open end

Cut at the $k$ instants and first remove the allowed crossings too, giving independent normalized full Wilson slabs with open time ends, possibly a single row. For any subset $P$ of spatial plaquettes in one end row, under that isolated slab probability,
$$
        E\exp\left(\tfrac16\sum_{p\in P}\beta H(U_p)\right)
                                  \le e^{C|P|}.                   \tag{2}
$$
Here is a reflection argument including the uniformity in time depth. Fix one spatial orientation $i,j$ and use the $s^3$ bases of these plaquettes, one plaquette per cell. A cell is of width one between site planes in the two varying coordinates, and width one about a site between link planes in the remaining coordinate. Reflect across cell boundaries, including the antipodal planes. At site planes use the independent reflected halves given the planes. At link planes gauge the disjoint crossing edges to identity and use the positive convolution on opposite parallel links as in OA64 §2. The test factors are gauge invariant and supported on their closed cells. Thus for products of tests $1$ or $f=\exp(\beta H/2)$ on the cells, Cauchy–Schwarz bounds the mean by the geometric mean of the two patterns obtained by copying either half by reflection. Reversing a plaquette does not change the test.

For clarity this gives the bound $(E\prod_{\rm all} f)^{m/s^3}$ with $m$ marked cells for every even $s$. Divide the mean of each pattern by this expression. The reflected patterns' marked counts average to the original count. Either copy of a maximizing pattern is therefore maximizing. Starting at a layer in one direction, copy to extend a constant run of identical transverse layers. More precisely, at a run end choose the half containing up to $s/2$ successive layers of that run, making a run of at least $\min(2r,s)$ from length $r$. Repeat until constant in that direction. Repeating in each other direction preserves the previous equalities. A constant pattern has normalized mean one.

The all-marked mean is a partition ratio reducing just this orientation in the one row from $\beta$ to $\beta/2$. At all intermediate values $b$, the derivative in magnitude of the log partition is $\sum_p E_b H(U_p)\le Cs^3/\beta$ for the changed list. Indeed OA64 §2 applies at that face. The removed-weight central density is maximal at identity by the same link reflection, since the varied couplings retain spatial reflection symmetry. Its lower comparison with the maximum uses at most five other touching weights each of coupling at most $2b$, so $5\beta$ in that argument may be replaced by $10b$. Restoring the weight gives the same uniform exponential tail for $bH$. Integrate the derivative for the bound $e^{Cs^3}$. Apply Hölder to the three orientations to get (2). There was no independence assumption on neighboring plaquettes.

## 2. Two gauge estimates

On a box $Q$ define
$$
  W_Q=\inf_{f_x\in SU(2)}\ \beta\sum_{xy\in Q}|f_x-U_{xy}f_y|^2.
$$
Use positive edges once. On the isolated end law we need
$$
   W_Q\le C L^2\sum_{p\subset Q}\beta H(U_p)
       \quad\text{pointwise},\qquad E W_Q\le C L^3 J^2 .           \tag{3}
$$

For the first bound choose a base point in $Q$ and use tree paths in coordinate order from that point. Edges of the last direction cost zero. Comparing an edge of the second direction uses a row of squares along the last coordinate. For an edge of the first direction first commute its step through the last-coordinate run, then through the second-coordinate run in the plane of the base point's last coordinate. Inverse steps and cancellations obey the same bound. The squared chord costs at most $C L$ times the sum of squared square chords used. For the first two types of strips, each square occurs at most $L$ times as the starting last coordinate varies. For strips in the base plane a square can occur for all starting last coordinates and at most $L$ starting second coordinates, but the base plane is uniform over those last coordinates. Thus the mean multiplicity is at most $L$ in this case too. Average the tree costs to get the claim, also for degenerate sides.

For the expectation in (3) enlarge to an open dyadic cube with $D$ steps per side, $R\le D<2R$. It fits a lift and $D\le s/4$. Any spatial square of side $h\le D$ in it has mean squared chord $\le C h^2/\beta$. Indeed use the separate convexity proof DG98 §1, with the uniform unit-face bound of OA64 §2 in place of the corridor assumption. Only spatial reflections are used. We give the local construction since a term $\beta/D^2$ at the largest scale would spoil uniformity.

Use the dyadic grids of this cube. For each dyadic scale $h$ let $e_h(x)$ be the maximum square chord at that scale within distance $A h$ of $x$ in maximum norm, for a sufficiently large **absolute** $A$. The grids include boundary faces. The number tested is bounded in terms of $A$ alone. Use the following fields with values in mutually orthogonal spaces of quaternion vectors.

* For $r<D$ dyadic start on the $r$ grid with distinct orthogonal unit vectors at the vertices. Use the transported multilinear averaging of DG98 §2 down to mesh one, giving $f^r$.
* At $r=D$ start with unit quaternions on the corners of the whole cube from a coarse coordinate tree. The coarse edge discrepancies are at most $C e_D(x)$ by path interchanges. Refine by the same rule.

All norms are at most one. For a fine edge at $x$ the discrepancies are bounded by
$$
 C\left(\mathbf 1_{r<D}/r+\sum_{h\le r}e_h(x)/h\right).
$$
At intermediate mesh $b\le r$ the same bound holds with the sum starting at $b$ and the whole right side multiplied by $b$, for edges within $10b$ of $x$. This follows by pairing the corner choices in the unsplit coordinates. Half the paths lead to the same parent vertex and half to the two ends of a parent edge, up to a bounded number of $b$ square interchanges, giving the factor $1/2$ on the previous discrepancy. The parent lies within $20b$. This is DG98 (3), with the initial term replaced on the top grid. Also
$$
           \sum_{h\le r} e_h(x)\le\epsilon
                     \ \Longrightarrow\ \|f^r_x\|\ge1/5            \tag{4}
$$
for small absolute $\epsilon$. For $r<D$ use DG98 (4) inside a containing cube, with $A$ increased by its fixed factor. The paths stay in that cube even at a boundary vertex. For $r=D$ go from a corner to $x$ through nearest vertices on successive grids. At most three edges per level and the intermediate bound give total norm loss $\le C\sum_h e_h(x)$ by geometric summation. There is no coarse mismatch term in this case.

Here is a choice of cutoffs costing two logarithms. Put $m=1+\log_2 D$. Majorize $e_h$ by the sum $E_h$ of square chords with individual weights one out to distance $Ah$, decreasing linearly to zero by $(A+1)h$. Set
$$
     b_h(x)=\min(1,\sqrt m\, E_h(x)/\epsilon),\quad
     S_r(x)=\sum_{h\le r}b_h(x)^2,\qquad
     \chi(t)=\max(0,\min(1,2-2t)).
$$
In addition to $f^r$ use a first row of orthogonal site vectors $f^*$, separate from all other spaces. Take the direct sum of the fields with coefficients
$$
        a_*=b_1,\qquad
        a_r=b_{2r}\chi(S_r)\ (r<D),\qquad
        a_D=\chi(S_D).
$$
If $a_r>0$, $S_r<1$, so Cauchy gives the premise of (4). The squared coefficient norm lies between $1/2$ and $3$. Indeed the terms before and including the first crossing of $1/2$ by the partial sums contribute their full squared increments. If there is no crossing the last term is one. The total before the final term is at most two because all increments are at most one and stop after reaching one.

The coefficient vector is Lipschitz in the vector of $b_h$ with an absolute constant. Differentiate along a line segment in the unit cube. The direct terms have derivative norm at most the input speed. Wherever $\chi'$ contributes, $|S_r'|\le2\|\dot b\|$ and the sum of the squared next factors is at most two by the same stopping rule, plus at most one for the last term. Integrating proves the assertion. For neighboring sites,
$$
 E\sum_h |b_h(x)-b_h(y)|^2\le C m^2/\beta,\qquad
 E b_h(x)^2\le C m h^2/\beta .
$$
Use the square moment, bounded overlap and weight slope $1/h$. The first bound pays for changing coefficients. At fixed coefficients the squared field discrepancy has mean $\le C m^2/\beta$ by the fine edge inequality, since
$E(a_*^2+\sum_{r<D} a_r^2/r^2)\le C m^2/\beta$
and $E(\sum_h e_h/h)^2\le C m^2/\beta$. The direct sum rows have norm bounded below by (4). Normalize, project with one common standard Gaussian quaternion column and normalize again as in DG98 §3. More explicitly, the discrepancy after the first normalization has bounded factor cost. After projection each individual row is standard Gaussian in four real dimensions and the projected difference has standard deviation bounded by the coefficient discrepancy. The squared final error is at most four times the squared projected difference divided by the first projected squared length. Hölder with exponents $3,3/2$ costs an absolute factor by the finite inverse third moment. The infimum is bounded by this mean. Summing over the edges proves (3).

## 3. Apply the two costs under the correct law

At a box crossing normalize its kernel by the forest factor as in OA64 §3. Then
$$
       1\ge K_Q(x,y)\ge
         \exp[-C(L^3+W_Q(x)+W_Q(y))].                              \tag{5}
$$
Use minimizing gauges independently on both sides. Leave one temporal vertex variable free and require the others within chord $(1+\beta)^{-1/2}$ of it. The Haar mass per constrained vertex divided by the single forest integral $\int e^{-\beta H}$ is bounded below absolutely by the radial integral. Bounding each face chord by the two gauged chords and twice that radius gives (5). A nonempty box is connected. For a forest the normalized kernel is identically one.

Use the independent pairs of isolated slabs and the two pairings $a_i,b_i$ of OA64 (4). The denominator $E\prod_i(a_i+b_i)$ is at least $2^k\exp[-C k L^3 J^2]$ by (5), the expectation in (3), and Jensen for each swap pattern. For the numerator estimate call a slab pair bad when any of its four endpoint box energies exceeds $T=C_0 L^5 J^2$. By the deterministic part of (3) and (2) its isolated probability is at most
$$
                4\exp[C L^3-c C_0 L^3 J^2] .
$$
Under the denominator tilt the probability that at least $k/4$ pairs are bad is at most $e^{-k}$ for $C_0$ sufficiently large. Use independence **before** the tilt, a $2^k$ subset count, $a_i+b_i\le2$, and the preceding denominator lower bound. On the remaining event at least $k/2$ crossings have all four endpoint energies bounded. There $|a_i-b_i|/(a_i+b_i)\le1-e^{-C T}$ by (5). Thus the absolute ratio in OA64 (4) is at most $e^{-k}+\exp[-k e^{-C T}/2]$. Converting the ratio to the log defect proves (1) with a sufficiently large absolute exponent constant.

This calculation treats an open end by itself in (2)–(3). It makes no assertion that the isolated estimates remain valid unchanged under the full circuit tilt.
