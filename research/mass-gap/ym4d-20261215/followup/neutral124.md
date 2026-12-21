# NW124. No lift data in the neutral Wilson heat test

21 December 2026 UTC. Working proof, same family, separate contexts. No independent or formal verification. Only the supplied pure isotropic four-dimensional Wilson SU(2) law is used, with probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$ per face, all time transports and both spatial half-weights. This is a finite-size estimate at the physical test periods. The wall-information upper remains open.

## 1. Statement

Let $R$ be the transfer divided by its Perron eigenvalue and $P_0$ the flat spatial center average of [NZ119](neutral119.md). Write $Z_L^0=\operatorname{Tr}P_0R^L$, $Z_L=\operatorname{Tr}R^L$. Use dyadic inverse spacing $m$, spatial side $s=m^{12}$, $S=s/m$, $\beta\to\infty$, $\beta\le m^B$ for fixed $B>0$, and even period $L$ between $c m\log S$ and $s$ for fixed $c>0$. Choose $4\le b\le\sqrt m$ dividing $s$ with $b^6\le c_*\beta$ for sufficiently small $c_*>0$. Use the neutral circle with a uniformly averaged flat-center insertion **in each gap** between records, as below.

Take spatial grid walls as in [WS124](walls124.md) on two time intervals about the antipodes $0,L/2$. Each wall complex is the subdivided two-skeleton of a spatial cubical tiling of mesh $b$, times a closed interval, including the endpoint spatial links. The tilings may be translated independently. For any fixed $a>0$ take sufficiently large padding with wall half-width $O_{a,B}(b\log m)$. Thicken each wall complex by
$$
 k=\lceil C_{a,B}(1+\log m/\beta)\rceil
$$
in all four coordinates. Include every cell within maximum-norm distance $k$ of the complex and all its subcells. Record **only the adjoints** of the links in each thickening, denoted $C_0,C_1$. Then
$$
 \boxed{\quad \log Z_L^0\le I(C_0;C_1)+O(m^{-a}),\qquad
 (Z_L^0)^{-1/2}\ge \|\sqrt{p_{C_0C_1}}\|_{\rm op}-O(m^{-a}).\quad}       \tag{1}
$$
Information is in nats. Use the square root of the joint density against a product reference, as in [CR124](critic124.md). Both statements are uniform over the indicated periods at fixed constants. For $\beta\ge c'\log m$, $c'>0$, the thickening is bounded. The number of links per layer is $O_{a,B,c'}(s^3/b)$ there. The entire record can still cost more than one row. No SO(3) Wilson prescription for these adjoints is substituted.

## 2. The two seams

Insert independent uniform reference variables in the eight-element group of spatial flat signs at crossings near $L/4$ and $3L/4$, separated by exactly $L/2$ steps. In the respective time faces multiply the next spatial row by that sign before weighting. These signs need not be independent under the weighted law. Inserting either sign operator commutes with $R$. Consequently the two antipodal raw rows $X_0,X_1$ have density
$$
 \frac{(P_0 R^{L/2})(x,y)^2}{Z_L^0}.
$$
The kernel is nonnegative and has norm one. As in WS124 the row information is at least $\log Z_L^0$, and its square-root operator norm equals $(Z_L^0)^{-1/2}$.

For a local event $D$ in either seam-free band, compare its neutral and ordinary probabilities by
$$
                  \Pr_0(D)\le8\sqrt{\Pr_{\rm ord}(D)}.                \tag{2}
$$
Take a half-circle kernel $K_D$ containing the test well inside and put both insertions on the complementary side. For this marginal only, move a seam away from the support of $D$ within its gap by multiplying all intervening spatial rows by its flat sign. This is Haar preserving at fixed signs. It moves the exceptional crossing without changing the field on the support of $D$. Both seams can thus lie on the complementary half. Then $0\le K_D\le R^{L/2}$ entrywise, so $\|K_D\|_{\rm HS}^2\le Z_L\Pr_{\rm ord}(D)$. The closing kernel has Hilbert–Schmidt norm at most $\sqrt{Z_L}$. Apply Cauchy and $Z_L/Z_L^0\le8$, the latter from positivity of the eight twisted integrals. The same argument gives $E_0 f\le8(E_{\rm ord} f^2)^{1/2}$ for nonnegative local $f$, using Cauchy also on the fixed-end integrals.

Let $W_i$ denote the original SU(2) links on the unthickened wall complex. For either antipode and any opposite-band data $Y$ the proof of WS124 gives
$$
                       I(X_i;Y\mid W_i)\le m^{-A}                   \tag{3}
$$
for any desired fixed $A>0$ with sufficient padding. Here and below the data exclude the seam variables. To verify the change of law, for any specified $j$ padded failures in one tube-side list the ordinary marginal upper $(M e^{-D})^j$ of [CW124 (2),(4),(5)](tensor124.md) becomes at most $8(M e^{-D})^{j/2}$ by (2) applied to the **joint event**. The two-copy Cauchy step thus costs at most $8(M e^{-D})^{j/4}$ per assignment. With $\eta=\epsilon b^{-2}$, $D=\beta\eta^2/(16b)-bD_0$ still dominates $\log(2+\beta)$, as in CW124 §3. The same number of candidates up to constants suffices. Everything else in the paired exchange is internal to the seam-free band, with arbitrary exterior coupling allowed. The entropy comparison after cutting the two boundary layers is unchanged. Adding the last spatial wall links to use closed intervals is allowed. In the spatial-end version of WS124 §5, keep spare layers at both ends and condition on exactly these walls throughout. No extra pins enter the interior.

## 3. Removing the lifts

We claim also
$$
                       I(W_i;Y\mid C_i)\le m^{-A}.                  \tag{4}
$$
Condition on $C_i$ and take two independent copies $U,V$ of all other data. In the thickening their relative signs $V_e=(-1)^{z_e}U_e$ are a one-cochain over $\mathbb F_2$. As in [AC123](match123.md) mark faces with coboundary $Dz=1$, adjacent when in a common three-cube. This time the wall is periodic and need not bound a box.

Except on an event of probability at most $m^{-A'}$ for arbitrarily large fixed $A'$ after increasing $C_{a,B}$, every marked component meeting a wall face has fewer than $j=\lfloor k/10\rfloor$ faces. To see this take a prescribed connected set of $j$ faces in the thickening and put $J(U)=\sum |1-U_p|^2$ on it. By CW124 (3) and (2) here,
$$
 E_0 e^{\beta J(U)/32}\le 8 e^{D_0j/2}.
$$
On the marked event $J(U)+J(V)=4j$. Using Cauchy on the two marginal exponentials gives probability at most $8\exp((D_0/2-\beta/16)j)$. The number of rooted choices is at most a polynomial in $m$ times $C^j$, by walking a spanning tree in the bounded-degree graph. Any larger component supplies such a rooted set. Choose the constant so $j\ge1$ and $\beta j$ pays the polynomial and the requested power. The probability is averaged over the actual adjoints.

On success extend each such component by zero to the torus. It is closed since each incident three-cube is in the thickening and all its marked faces belong to that component. It lies strictly inside a small four-box in the thickening, using a local lift across any coordinate wrap. It is a relative two-cocycle of that box modulo its boundary. The relative second cohomology vanishes since collapsing the boundary gives the four-sphere. Thus it has a one-cochain primitive zero on the boundary, extendible by zero. Sum the primitives, even if their boxes overlap, to get $b_1$. Its coboundary is the union of the selected components exactly.

On the wall complex $z-b_1$ is closed. Its class comes from the three ordinary spatial flat signs since attaching the missing spatial three-cells cannot change first cohomology, subdivision has no effect and the interval retracts to a point. The three coordinate dual-plane flips evaluate as the coordinate basis on the three fundamental cycles. Subtract the appropriate spatial flat sign, constant in time on the whole arc between seams containing this wall. The remaining cochain on the wall is a vertex coboundary. Extend the vertex function by zero away from wall vertices and take its coboundary on the torus. Make all choices deterministically from $z$.

Multiply both fields by the sum in sign notation of these three corrections. For the flat part change spatial links only, and multiply **both seam variables of each copy** by the same spatial flat sign. This keeps every time face crossing either cut unchanged. The vertex part is a gauge change. Thus the only changed face holonomies are on the selected components, where the two values are exchanged. The raw walls exchange exactly, $C_i$ and $z$ stay fixed and the opposite band is untouched. In counting reference on lifts and uniform reference on seam variables this is an involution. Off the observed links it preserves Haar by translation. Both conditional denominators and the product of weights are unchanged. Use the identity on failure.

Consequently the law of $(C_i,W_i,Y)$ is within $m^{-A'}$ in total variation of the law generated by independent conditional draws of $W_i,Y$ given $C_i$. Use the same coupling as WS124. Cutting the time faces at the ends of a slab enclosing the entire thickening and missing both seams gives conditional independence in the cut law and log likelihood oscillation $O(\beta s^3)$ as in WS124 §3. The product Haar and sign reference still factor on cutting, with the two seam variables both in the exterior. This upgrades the TV error to (4) by choosing $A'$ sufficiently large. No such conclusion is asserted conditional on *every* adjoint record.

## 4. Composition and tests

Starting with $I(X_0;X_1)$, replace $X_1$ by $W_1$, then $C_1$, then replace $X_0$ by $W_0$, then $C_0$. Each upper costs at most $m^{-A}$ by (3) or (4) and the chain rule. For the other inequality in (1), at each replacement the former joint pair is within $O(m^{-A/2})$ in TV of the pair produced by the new one through a local conditional draw, by Pinsker. Errors add under composition. A product of local channels can only increase the optimized product affinity, and perturbing the joint law by TV $\epsilon$ changes it by at most $\sqrt{2\epsilon}$, by the square-root distance. Use $A>4a$ and the exact row norm. This argument makes no claim of conditional independence of $X_i$ and $Y$ given $C_i$ after adding the extra local information.

In [CR124 (1)–(3)](critic124.md) take the same two seam-free slabs and put $P_0$ on both gap kernels. Their densities in stationary coordinates are now those of $P_0R^r$. They still have mean one under independent endpoints, their squared norms are $Z_{2r}^0$, and their paired integral is $Z_{2(r+h)}^0$. Thus the converse there holds with neutral heat, including the $o(m)$ adjustment of period and the product of two independent stationary slab records. The latter can also be drawn on separate long **neutral** circles with seams outside the observed slabs under the strict margin. The stationary Perron law itself has no twists. This proves that at fixed $C_*$ on the same couplings, allowing an even period asymptotic to $C_*m\log S$, the strict heat margin is equivalent to an optimized affinity with liminf above $1/\sqrt2$. Passing to the log in the additive bound alone would fail at vanishing affinity.

For a finite alphabet partition each observed adjoint link into cells of quotient chord diameter $\alpha$. Two values of a record in the same product cell can be matched by nearest signs, preserving counting on lifts. With $N$ links across both records the action oscillation is at most $C\beta N\alpha$, including nearest changes on both sides. Consequently the density of the pair relative to the product quotient-Haar reference differs from its cell average by a factor between $e^{\pm C\beta N\alpha}$. The same holds for both marginals. Thus the information error is at most $3C\beta N\alpha$ by comparing the three log densities. The norm error is at most $e^{C\beta N\alpha/2}-1$ by the square-root norm. The cell-constant kernel has exactly the nonzero singular values of the entrywise square root of the probability table in normalized indicator bases. Choosing $\alpha=m^{-D}$ with $D$ sufficiently large costs $O_{a,B}(N\log m)$ bits for inverse-power precision. This does not bound the cost of obtaining the table.

The [finite diagnostic](neutral124.py) checks the two seams, a missing projection, and cohomology of the periodic walls. Main and open-PR searches for Wilson thermal Hellinger, Wilson transfer conditional mixing and Wilson mutual information antipodal returned no matching estimate. The other source inputs are in CW124, WS124, AC123, CR124 and NZ119. In particular WS124 (5) obstructs an unrestricted ordinary test and supplies no obstruction to (1). A massless neutral gas and a single arbitrarily rare slow neutral bit fail the strict heat margin as in CR124. Neither test of a comparison spectrum assigns Wilson walls to it. No estimate of the surviving common signal of these two adjoint records follows from small individual plaquette costs alone.
