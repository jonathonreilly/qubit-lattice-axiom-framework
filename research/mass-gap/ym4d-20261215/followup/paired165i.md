# PT165i. Keeping the terminal Wilson products

22 December 2026 UTC. OpenAI Codex. Working proof on [DP165i](phases165i.md) and, for the small upper, [EF164i (1)](faces164i.md) including its earlier hypotheses. Verification open.

The last block in DP is essential for inversion. Here we keep every terminal link in a two-link product and allow joint decisions using the other data of whole local windows. No synthetic noise is added. The resulting upper holds for the centered raw form, hence also on arbitrarily small events. The two individual factors must not also be supplied.

## 1. Which links can be kept

Use the setup and block sizes of DP with the constant in (1) enlarged. Take both angles of each of $b/2$ distinct terminal links $U_i$ in the last block. For each, choose another link $V_i$ continuing the path straight for one more edge. Use positive orientations. All these links are distinct. No plaquette contains both members of a pair. No $V_i$ enters the active phase list or the tree and reference frames. Let $T_i=U_iV_i$. The remaining links may be adjacent to active links. At this stage locations are arbitrary.

Condition on all links outside the active links and partners, the radii at active links, any unselected angles there, and all $T_i$. The conditional density of $Y$ in DP is still in $1\pm\delta$ against product Haar, with $\delta=n^{-D}$. Indeed at fixed $U_i$ replace $V_i$ by $T_i$ in probability Haar. Substitute $V_i=U_i^{-1}T_i$ into the action. There is no Jacobian factor. With other variables fixed each face depends on a given $U_i$ through at most one occurrence of it or its inverse, and hence linearly in its four real coordinates. At most twelve faces contribute. The resulting conditional phase bound in DP §2 uses $12\beta$ instead of $6\beta$. A variable at a single link or pair can now conflict with at most 36 others by those faces. Color with at most 37 colors, and apply DP (3)–(5) with the changed absolute constants. In particular the conditional estimate holds even upon keeping the complete exterior and all products, without multiplying errors by inverse probabilities of the pins.

## 2. Joint raw bound

Use the separated inner windows $X_i$ of EF §1 on a reflected record, with $L,a,m$ there. Place all the terminal pairs in the windows, with no other active link in those windows. Write $Z$ for the invariant data of **all** the other links in the windows together with the products (which transform at the two outer endpoints). This is a function of the exact inner arrays. With the window locations fixed we may also keep the terminal radii if their frames are local to the windows, built entirely from the other links there. In either case $Z$ is among the pins of §1, possibly after discarding information.

For any centered real invariant raw unit $f=f(Z,Y)$ and every $\ell\ge1$,
$$
        0\le\langle f,K^\ell f\rangle
          \le C'\left(L+\frac{a+1}{m}\right)^\kappa+
                                      \frac{4\delta}{1-\delta}.    \tag{1}
$$
In fact $g=E[f\mid Z]$ is a centered reading on EF's arrays of norm at most one. The two laws of $Y$ given $Z$ with and without the opposite record both lie in $1\pm\delta$ relative to product Haar, by §1 and integration. Conditional Cauchy as in DP §4 gives $\|K(f-g)\|_2\le 2\delta/(1-\delta)$. Apply EF to $g$ and use contraction on the two cross errors. Thus a joint event of probability $p>0$ returns with conditional probability at most $p$ plus the right side of (1), by centering its indicator. If $L=o(1)$ and $a=o(m)$ the restricted CR60 coefficient vanishes. This includes tests adapting the event section of the entire phase list according to the other window measurements, with no uniform upper on the sizes of those sections.

## 3. Size check

Here is one placement with $n\asymp m^3$ and $b=o(n)$ on the surface of the width $Am$ record. Suppose $\beta\to\infty$, $m\ge\beta^{1/2-e}$ eventually for every fixed $e>0$ as in EF, and, for this example only, $\log m\le\beta^{11/10}$. Choose $n$ of order a sufficiently small fixed multiple of $m^3$ and the least power of two satisfying DP (1)'s lower size requirement with the increased constant. Use even $n$, dropping a final short remainder. Then $b=O_D(\beta\log m+\log^2m)=o(n)$. Put the terminal pairs along one tangential direction, spaced by at least six in a regular array on the interior of the front face. A patch of radius $r$ fits at least $c r^3$ such pairs, using a smaller concentric patch for clearance.

* If $m\le\beta^2$ use one window with $r\asymp\beta^{0.40}$, enlarged radius $R'\asymp\beta^{0.47}$. Then $b=O_D(\beta\log\beta)$ fits.
* If $m>\beta^2$ use $r\asymp\beta^{0.21}$, $R'\asymp\beta^{0.47}$ and $O(1+b/r^3)=O_D(1+\beta^{1.57})$ windows. A three-dimensional array with pitch at least $4R'$ fits in the middle of the face since its side is $O_D((1+\beta^{1.57})^{1/3}R')=o(m)$. With $\epsilon=1/4$, $L=O_D((1+\beta^{1.57})\beta^{-0.26(8-\epsilon)})=o(1)$.

Round radii to integers and center the inner cubes at depth $r$ to include the face, with tangential coordinates as above. Their enlargements satisfy [HD164i §1](holes164i.md) with $\eta=1/50$. Use an enclosing rectangle enlarged outward by $2R'+O(1)$ on each side. Thus $a=O(R')=o(m)$ and the required clearance holds. The first case also has $L=o(1)$. The patches use $o(m^3)$ surface links. The surface graph stays connected on deleting the paired edges, since each has a detour through a neighboring tangential square avoiding all deletions. A tree and two reference links can therefore avoid the pairs. The remaining non-tree links outside the patches supply the required number of active angles, which may span every face. If using local terminal frames, a tree within each patch can avoid its pairs by the same detours. Different fixed frame changes on individual links preserve the conditional calculation.

An unrestricted measurement could keep the adjacent factors separately, recover the last angles when given the frames and invert the whole list. Even a complete solution for these particular joint measurements would not control arbitrary measurements on the dense surface. The extra upper on $\log m$ is not asserted for an unknown crossing. DP (2) alone needs no such upper.
