# FC73. A positive residual in the finite face entropy tests

19 December 2026 UTC. OpenAI Codex, owner-specified identifier GPT-6.3-Astra/max gap-20261215-mini63. Input 7fcedbbc0. Working proof. The model is classical. The linear example of [Márton Borsi and Balázs Pozsgay, p. 8](https://arxiv.org/pdf/2201.07768#page=8) motivates using invertible local maps. We need four directions, generic projections and extra conditional draws. We prove the properties used here directly.

## 1. What this tests

Consider the following inputs with just the leading entropies retained.

1. Symmetry under translations, coordinate flips and permutations. Disjoint coplanar pieces have additive rank. The rank of a single face is its area in three-dimensional cells, in units where $s=1$.
2. A closed rectangular box in **four** dimensions has boundary rank the sum of **one** face area per axis. Adding any interior grid costs zero extra rank. A complete axial cut screens the two smaller boxes in conditional information. The information any face can have with distant faces is bounded by its rank.
3. For each axial or 45-degree reflection experiment in a finite box, allow arbitrarily many conditionally independent, identically distributed halves given a common cut. Require that the leading entropy of **every** list in any two distinct draws, reflecting one to its proper side, agrees with the original array. This includes correlations involving several listed faces from the same half. Allow homogeneous entropy inequalities on the extra draws, including non-Shannon inequalities, and the information bound by a face's rank with the cut. Different cuts need only give the same original entropy table.

These inputs permit $s=1$. There is an example even with zero information for **every two parallel records on disjoint spatial bases**. In the displaced test the conditional increments in the long-spectator limit can all lie in the last $t$ units of the first $T$ units of width, where the inner and outer temporal separations are $t,T$. Thus testing single displaced transmissions, or only the early increments, misses all the signal in this example.

This is an obstruction for **these entropy inputs**. In particular item 3 concerns the entropies that can enter by using the two-copy laws in such inequalities. The construction does not reproduce (708) as a distributional identity on one fixed measure for all cuts. It has hard constraints and a growing alphabet. No Wilson counterexample, finite-energy specification, ordinary thermal pressure or identification of a full infinite coplanar exterior with a tail is asserted.

## 2. A consistent rank on all finite diagrams

Put one scalar on each three-dimensional unit face of a rectangular array of four-dimensional cells. Neighbors use the same scalar on their common face. At each cell impose a generic four-dimensional linear subspace on its eight scalars. Explicitly write the four positive faces as a matrix times the four negative faces, using distinct indeterminates at every entry of every cell, over the rational function field. Every four coordinates are free, since all the relevant minors are nonzero polynomials. Use the dimension of the projection of the solution space onto the requested face coordinates as rank.

This is a simultaneous generic maximum. For each finite rectangle the projected coordinates are linear forms in the incoming boundary values, obtained by sweeping in increasing coordinate sum. A nonzero minor at **any** specialization of the forward matrices certifies the corresponding lower bound generically, even if that choice is bad for other orders. One can also solve from any corner, using the four entering directions in that order. This is a change of coordinates on the same solution space. The charts choosing different free coordinates for the local planes have rational inverses on their common open set. Hence the generic ranks respect all coordinate permutations and reflections, including those reversing ports. Relabelling cells gives translation invariance.

All incoming boundary coordinates are free, so the dimension of the entire space is
$$
                        \sum_i \prod_{j\ne i} L_j                 \tag{1}
$$
for side lengths $L_j$. Those inputs already lie on the boundary. On joining two boxes every solution on the first extends to the second, by using the interface as an input and choosing the other incoming values freely. Thus ranks restrict consistently to every subbox by successive extensions. At a cut the solution set at fixed interface values is a product of the two fibers. Uniform finite-field solutions therefore have conditional independence, and the corresponding rank identity holds. More explicitly the dimensions of joined projected records **including** the interface add with one subtraction of its dimension. Coplanar lists are free by taking the plane as one end of a box. This proves items 1 and 2, including arbitrary grid refinements.

For finite lists the ranks are entropies in units of $\log q$. Choose integer matrix entries avoiding zero for the finite product of required nonzero minors, possible by induction in the variables over an infinite field. Clear denominators when using other charts. Reduce modulo a sufficiently large prime $q$ avoiding all nonzero integer factors. Identically vanishing larger minors still vanish. Take uniform inputs. Each projection is uniform on its image. One can enlarge the finite family before doing this, with no single prime required to work forever. For the limits of [GR73](grid73.md) and [NP73](nested73.md) use the ranks divided by the stated areas, with no local noise subtraction. Boundedness and a diagonal subsequence suffice.

## 3. Conditional reflection experiments

Here is why ordinary directed streams as in [DR72 §2](rays72.md) are an inadequate comparison. Reflection can change which labels are shared. In the present example one can arrange the full two-draw entropy table at **each** reflection, not just its aligned values.

Take a symmetric rectangle large enough for a fixed experiment. Use either an axial plane of faces or a diagonal through the centers of cells with equal first two indices, after possible coordinate changes. For each cut we describe $m$ possible specifications for the same half. Each uses a separate collection of generic parameters. A half is sampled by choosing a specification uniformly and supplying independent uniform free inputs in addition to the common data $H$. All draws use this identical procedure, independently given $H$.

**Axial plane.** Use the interface variables as $H$, independent uniform scalars. In a half, choose the other entering variables from a corner with this interface incoming. For two different specifications, reflecting one half back gives exactly uniform solutions with generic parameters on the full rectangle. Indeed at fixed interface the two fibers are uniform, of constant size, and the two half parameter sets are disjoint.

**Diagonal plane.** Use for $H$ all spectator ports of the cells on the diagonal, one independent uniform scalar per distinct face, with shared faces counted once. There are four spectator ports per such cell, two in each of the other directions. They are free as a set of four at that cell. In each half use a generic two-by-four matrix taking these four inputs to the two ports toward the half. The two rows from a second, different specification supply the remaining two ports after reflection. The stacked matrix is a generic four-by-four matrix, since the parameters are disjoint. This uses exactly four dimensions in this construction.

For clarity, in the half $x>t$ process off-diagonal cells in increasing $x-t$. The two ports from smaller difference are known. Use the negative spectator ports as the other inputs, sweeping in increasing spectator sum within a layer. The free negative spectator boundary values at these cells complete the half sampling. The other half is the reflected construction. No extra matching at a corner is needed. Thus each full solution is parameterized once by $H$ and the two free lists, with uniform law on this space for fixed distinct specifications. In either case one may enlarge the rectangle to include all the finite records being tested.

For each $m$ make the finite-field choices of §2 **simultaneously for every distinct pair of specifications and every sublist**. This is possible by the nonzero product argument, even though many pairs reuse a specification. If a list includes $H$, keep the corresponding cut variables in the projection. Two independent specifications coincide with probability $1/m$. For a sublist of at most $C$ scalar ports the error in its two-draw entropy divided by $\log q$ from the desired rank is at most
$$
                      C/m+2\log(m)/\log q .                      \tag{2}
$$
Indeed condition on the choices and then pay at most their entropy. For any fixed number of draws take $m\to\infty$ and primes with $\log m=o(\log q)$. The order is at fixed rectangle first. An entire fixed finite set of experiments can use a common sequence of primes. All normalized entropies of the multiple draws are bounded and have simultaneous subsequential limits. Conditional independence of different draws given $H$ holds at each step. The two-draw marginals in entropy have the required limits, so every continuous homogeneous entropy inequality on the finite lists survives. For a larger size repeat this procedure before taking the area limit. This proves item 3. Independent choice of the local maps matters even in a single diagonal cell. Reusing an identical half map would give equal reflected port values where the generic two-port rank is two.

## 4. What one pair can see

Two parallel time faces on disjoint spatial bases have zero information. Specialize to straight passage in every direction. The two lists use disjoint free time inputs. This certifies the maximum rank for their union. For an aligned spatial base of dimensions $w,Y,Z$ at temporal separation $t$, define $g$ as excess rank of the pair over one end, divided by $YZ$. Then
$$
       \min(w,t)\le g(w,t)
            \le\min\{w,\ t(1+w/Y+w/Z)\}.                         \tag{3}
$$
The upper bound follows from (1). For the lower bound let the spectator inputs pass straight through. In every $x,t$ cell send the west input north and the south input east. Of the $w$ top outputs exactly $\min(w,t)$ per spectator site come from independent west inputs. Together with the bottom this certifies the bound. Thus the aligned profile with long spectators is $(1-t/w)_+$ per site. At fixed separation and all spatial lengths growing, the parallel information per site tends to one, even after subsequently increasing the separation.

The single left end $A_0$ in NP73 has zero information with the right pair $B_0,B_t$. Indeed the **entire** right-box solution can be chosen first. Use its interface and the left bottom face as free inputs of the left box with two spectator faces. Thus $\alpha=0$. For fixed spectator proportions (3) gives $1\le\lambda(b)\le1+2b$ in the units of NP73. The axial cut and monotonicity give $K(a,b)=1$ by taking $b\downarrow0$ first for the lower bound. The positive coefficient of the two displaced pairs persists at every fixed $N$ despite zero information for each of the four cross-pairs of single times.

## 5. A precise location for all the increments

In the long-spectator units of GR73 take a left interval of width $a\ge t$ and a right interval of width $b$ starting at the common cut. Let $X,Y_b$ be the paired records as in NP73, the left time interval $I$ of length $t$ contained in the right interval $J$ of length $T$. Then
$$
       \boxed{\qquad i(X;Y_b)=\big(\min(b,T)-(T-t)\big)_+ .\qquad} \tag{4}
$$
Use integer dimensions first with the spectator area divided out. The full common vertical side $V_J$ is free. The subside $V_I$ has rank $t$ and is contained in the span of $X$ up to a deficit at most $at(1/Y+1/Z)$ by (1), (3) on the left box over $I$. Similarly $i(Y_b;V_J)\ge \min(b,T)-bT(1/Y+1/Z)$ using (1), (3) on the right. Subtract the rank $T-t$ of the omitted wall part, then the deficit of $V_I$ given $X$. This proves the lower bound in the limit.

For the upper bound specialize the two spectator directions to straight passage. In the left box use the swap of §4, solving **from the common wall toward the left**, and take the full time span $J$. Take time forward on both sides and the spatial sweep **away from** the common wall. Below $I$ use straight passage in time, so the lower end of $X$ copies free bottom inputs from the start of $J$. Across $I$ the swap sends all $t$ wall inputs per spectator site to distinct positions of the upper end. Above $I$ extend freely. Thus $X$ has rank $a+t$ per site in this specialization and uses just its own free bottom and the inner wall.

Include also the $b$ free right bottom inputs. Route $\min(b,T-t)$ distinct west inputs from $J\setminus I$ to distinct top outputs on the right. At each chosen time go horizontally to the designated column and turn north there. Distinct rows and columns allow every other crossing to pass straight through. This gives a projected union rank at least
$$
                         a+t+b+\min(b,T-t)
$$
per spectator site. The chart with the wall and two independent sets of other boundary inputs is valid generically by §2. The witness need only evaluate the forward polynomials in that chart. By (3) the sum of the separate ranks is at most $a+t+b+\min(b,T)$ plus a vanishing error in the long-spectator units. Subtract to obtain (4). All terms scale linearly on dilation after dividing out the spectator area.

For $u=v=N$ the first $2Nt$ of right width can therefore give **zero** information. The next $t$ supplies the entire amount. Formula (4) is for the comparison family. On Wilson records the question remains whether the actual changes of likelihood can support this kind of joint transmission. The examples do not give a gap or a rate.
