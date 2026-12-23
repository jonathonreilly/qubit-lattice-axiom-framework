# HM188i. Fifth moments for an endpoint prediction in the Wilson law

23 December 2026 UTC. OpenAI Codex. Working proof. [Prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round188i.md). We need a moment **above four** to square a conditional covariance of two scores. The second moments in [SF186i](signed186i.md) by themselves do not supply it.

Use the ordinary pure isotropic SU(2) tori of [OL188i §1](link188i.md), period $n$, spatial side $s$, even, probability Haar, plaquette half trace coefficient $\beta$. Let
$$
  L=\lceil R^{5/4}\rceil,\qquad
  R\ge2,\quad n\ge4R,\quad s\ge64L,\quad \beta\ge R^7,\quad
  \epsilon=\beta^{-1/2}.
$$
At time zero take the three-vector $F_*$ of the imaginary part of a forward temporal plaquette in units of $\epsilon$, based at the initial vertex of a fixed spatial link and traversing time first. Let $P,P'$ condition on any two lists of spatial rows, each including row zero, all other rows at circular distance at least $R$. We obtain
$$
                   \boxed{\ \|(P-P')F_*\|_5\le C R^{-2}.\ }           \tag{1}
$$
The norm is over all links. This also holds backwards. One can take one list to consist only of row zero. The factor $R^2$ in the prediction therefore allows a fifth moment uniformly even after an arbitrarily large spatial limit. No fifth moment at each prescribed pin is claimed.

## 1. Spatial sums and local changes of frame

Use the path conventions and score identity of [BF186i §§2–3](boundary186i.md). On the time cover rooted at the measured vertex take the signed time run first, then the signed spatial coordinate runs. Use these paths to transport every scaled face $F$ and scaled three-vector action derivative $S$ (left derivative of the negative log density times $\epsilon$) to the root. On a box of radius $H\le 4L$, using counting differences $d,d^*$,
$$
                 d^*F-S=O_p(\epsilon\sqrt H),\qquad
                 dF=O_p(\epsilon\sqrt H) .                           \tag{2}
$$
Here and throughout $O_p$ bounds the $L^p$ norm for each fixed finite $p$, componentwise. The errors of BF (3) have this strength since its simple word and plaquette estimates hold in all such moments, and the number of products per incidence is bounded. Even over many turns, neighboring paths completed by the joining edge differ by $O_p(\epsilon\sqrt H)$. Only a **unit** time step has to commute through the spatial runs, never a spatial step through the long time path. Each strip uses at most $C H$ simple spatial letters. For the crossing direction the simple word estimate uses one crossing irrespective of $H/n$. All paths here stay well within a spatial lift.

We use the following strengthening of the one-step argument in BF. For deterministic coefficients $a$ on the spatial links of one time step within radius $H$, the electric sum satisfies
$$
      \Big\|\sum a_e F_{0i}(e)\Big\|_p
           \le C_p(\|a\|_{\ell^2}+\epsilon\sqrt H\|a\|_{\ell^1}).    \tag{3}
$$
One plane at a time suffices. Remove the common time path by isometry. Use temporal gauge on that crossing, with rows $x,y$. In one component let the sum be $q=q_x(y)$, $q'=q_y(x)$, and $B=\|a\|_{\ell^2}$. Then $\|q+q'\|_p\le C_p\epsilon\sqrt H\|a\|_{\ell^1}$ by reversing the plaquettes and comparing the two spatial paths on each strip. The two variables have the same absolute moments. The linear polynomial $q_x$ has ambient derivative norm at most $B/\epsilon$ since only its measured letters are in the argument. Apply the positive feature pairing of BF §2 to $q_x^m$ for odd $m$. At derivative order $l\ge1$ each paired term after summation and scaling is bounded by $C_m B^{2l}|q q'|^{m-l}$. Hence
$$
 E q^m(q')^m\ge-C_m\sum_{l=1}^m B^{2l}\|q\|_{2m}^{2m-2l}.
$$
Replacing $q'$ by $-q$ costs at most $C_m\|q+q'\|_{2m}\|q\|_{2m}^{2m-1}$ by Hölder. Divide when $\|q\|_{2m}> B$ and increase $m$. This proves (3) for vector sums. The same proof uses either axis of any plane locally.

Here is a weak version of (2) with less growth in $H$. In a box of radius $C H$ (spatial margin as above) let $b$ be deterministic on edges or cubes, $|b|\le M$, first differences bounded by $C M/h$, $h$ dyadic comparable to $H^{1/3}$. Write $D(F,S)$ for either residual in (2). Then
$$
         \|\langle b,D(F,S)\rangle\|_p
               \le C_p M H^4\epsilon H^{1/6}.                       \tag{4}
$$
We provide details of the averaging that saves the power. Bounded sizes can always use (2).

Partition unity by products of linear hats of mesh $h$ on the four integer axes. There are $O((H/h)^4)$ relevant patches of radius $O(h)$, with finite differences $O(1/h)$. In each patch take new paths from its center in local coordinate order, preceded by the old path to that center. Denote the new arrays by $F',S'$. They obey (2) with $h$ in place of $H$ on the patch and its unit collar. At any base the old arrays equal the new ones multiplied by a rotation $I+A$ depending on the base. We have $\|\nabla A\|_p\le C_p\epsilon\sqrt H$ for each first difference by inserting a common joining edge, and $A=0$ at the center. This comparison is at the base, so it applies also to the scores. In the estimates below take $R$ large enough that these patches fit into a proper arc.

On every subcube of side $k\le C h$ and any deterministic weights bounded by one, sums of $F'$ or $S'$ have $p$-norm at most $C_p k^{5/2}$. Indeed, for a face plane choose one of its axes first on this subcube, with the same initial transport to the subcube center. For each of $O(k)$ crossings use (3) with $O(k^3)$ letters. Changing the paths costs at most $C_p k^4\epsilon k\sqrt H$ by joining paths stepwise. Both this and $C_p k^4\epsilon\sqrt k$ are $O_p(k^{5/2})$ since $k\le C H^{1/3}$, $H\le 4L$ and $\epsilon\le R^{-7/2}$. The score claim follows by moving $d^*$ to the weights on a unit collar and applying (2) locally.

It follows that sums with the same bounded deterministic weights on the patch of $AF'$ or $AS'$ cost at most $C_p h^4\epsilon\sqrt H$. To see this, enclose the patch in a dyadic box of side comparable to $h$, extending the local paths and weights by using a collar and zero weights where needed. Replace $A$ successively by values at representatives of dyadic subcubes down to singletons. The change at side $k$ has $2p$-norm at most $C_p k\epsilon\sqrt H$, also at the first level using the center. Multiply by the preceding subcube sum in $2p$-norm. The cost at that level is at most $C_p(h/k)^4 k\epsilon\sqrt H\, k^{5/2}$, summable since $\sum_{k=1,2,4,\ldots} k^{-1/2}<\infty$.

Now test the new residual against the cut $b$ on each patch. This costs $C_p M h^4\epsilon\sqrt h$ by (2). The face difference uses weights bounded by $C M/h$ by summation by parts, and so costs $C_p M h^4\epsilon\sqrt H/h$. The **undifferentiated** score difference has weights $M$ and needs a separate bound. On this patch its sum is bounded by $C_p M h^4\epsilon(\sqrt h+\sqrt H/h)$ as follows.


Omit the $O(h)$ time links on the original temporal root line at cost $C_p M h^2\epsilon\sqrt H$ by the pointwise bound on $A$ and the face moments. Split the rest by direction and base parity. Within one colour resample **only the links in this patch** given all others. In the difference of the two transports of each score use the primed paths keeping the original *untransported* derivative. This costs $C_p\epsilon\sqrt h$ per term in norm before weights. Indeed an old path meets only $O(h)$ active letters, with no repeated active time run. The new path has the same property separately on the prefix and the local part. Each letter replacement has norm $O_p(\epsilon)$ by comparison to a common staple. Conditional on all other links the letters are independent. The product changes in norm by at most $C_p\epsilon\sqrt h$ by revealing its letters in order as in BF §3. For the moment inequality here and below, a martingale difference of even norm $2m$ equal to $v$ changes the squared $2m$ norm of a real partial sum from $w^2$ to at most $w^2+C_m v^2$. Expand the power, drop the linear term by conditioning and bound the remaining monomials by the neighboring even powers using Hölder and arithmetic means. The product martingale differences are bounded by the separate resampling costs by Jensen. Apply this also to the primed product, and compare prefix and suffix separately.

Given the exterior and primes the retained raw derivatives are independent centered. Each term in the resulting martingale sum has unconditional $p$-norm at most $C_p M h\epsilon\sqrt H$ by the primed path comparison and Hölder. Thus the sum costs at most $C_p M h^3\epsilon\sqrt H$. This proves the stated patch bound. Summing all patches gives (4), since $\sqrt h+\sqrt H/h=O(H^{1/6})$.

## 2. A bulk average to fifth order

For any deterministic electric weights $a$ supported within radius $R$ with $|a|\le C R^{-4}$ we claim
$$
                           \|\langle a,F\rangle\|_5\le C R^{-2}.       \tag{5}
$$
Use the scalar positive lattice Laplacian $\Delta$ on the four-dimensional cover, acting componentwise. Its Green function is the integral of its heat kernel. Differences of orders $l=0,1,2$ are bounded by $C_l(1+|x|)^{-2-l}$ by integrating the estimates in BF §4. Cut the convolution of this Green function with $a$ by a smooth sampled cutoff at $L$, one to radius $L/2$, zero beyond $L$. Call the product $u$. For large $R$, $a-\Delta u$ is supported on the outer annulus, with absolute value at most $C L^{-4}$ by the difference product rule, and is still electric. For $H=R,2R,\ldots$ to scale $L$ the two arrays $d^*u,du$ on the corresponding shells are bounded by $C H^{-3}$ and their first differences by $C H^{-4}\log(2H)$. Use a ball for the first shell. This follows by summing the Green bounds against $a$, with at most logarithmic cost at order two. Use a smooth dyadic partition with differences $O(1/H)$ to test (4).

In $\langle\Delta u,F\rangle$ use $\Delta=dd^*+d^*d$ and sum by parts. The total cost from (4) is at most $C\epsilon L^{7/6}$. It remains to bound the score paired with $d^*u$ on each shell. The time links of the temporal root line cost $C_p H^{-2}$ by their count and the individual moments. All other scores in that shell together cost at most
$$
                     C_p H^{-2}(1+H/n)^{1/2}.                         \tag{6}
$$
Indeed condition on the temporal root line and off one colour as above. For spatial links the spatial coordinate paths in each row form a rooted tree. Reveal its active tree letters in increasing distance from the root and all other active links afterwards. At a tree edge oriented toward the root, the path to its base ends in its own inverse. Transport therefore turns a left derivative into a right derivative followed by an already known rotation. Both have zero conditional mean by Haar integration. All other paths to active bases use only already known letters. At nonroot time links no active time letter is needed in any coefficient. Combine all occurrences of one physical link before revealing it. Each of at most $C H^4$ occurrences has norm at most $C_p H^{-3}$ with weights, and the multiplicity is at most $C(1+H/n)$. Apply the martingale inequality and Cauchy over each multiplicity. This proves (6). Summing the shells costs $C R^{-2}$, and $\epsilon L^{7/6}\le C R^{-2}$ as well.

For the remaining electric weights of size $C L^{-4}$, (3) step by step costs $C(L^{-3/2}+\epsilon\sqrt L)$ in tenth norm. In **second** norm divide into time pieces of length at most $R$. The uncentered square sum of BF (4) applies on each piece. Its proof uses the quarter-period bound only on the time length of the piece. The spatial runs of length $O(L)$ contribute the displayed path cost with $\sqrt L$, and a common initial time transport is an isometry. If necessary split at the origin and use reversed time on the negative side, or translate the start of each piece. Thus the second norm is at most
$$
 C(1+L/R)\sqrt{R L^3}\, L^{-4}+C\epsilon\sqrt L
          \le C L^{-3/2}R^{-1/2}.
$$
Interpolation with exponents $1/4,3/4$ gives fifth norm at most $C L^{-3/2}R^{-1/8}\le C R^{-2}$. This proves (5). The extension to $L$ allowed us to leave the final average in a single plane while the score terms gained the full four-dimensional power.

## 3. Removal of the boundary singularity

Use relative cochains on the half space as in BF §3, omitting tangent cells on row zero. On electric components the Laplacian $\Delta_0$ is scalar with reflection about time index $-1/2$. Take the Green function from the measured plaquette (full Green plus its image) cut smoothly at radius $R/2$, equal to the uncut function through $R/4$. Denote the resulting electric array by $v$. The difference between the point source and $\Delta_0 v$ obeys the hypotheses of (5), by the Green bounds and a cutoff even about the reflection plane. The first differences occurring in $d_0 v$ and $d_0^*v$ have total absolute weight at most $C R$ by the order-one bound. No jump at the pin enters those relative differences.

Apply $P-P'$ to the testing identity for $\langle\Delta_0 v,F\rangle$. The omitted magnetic faces are functions of row zero in this frame, so their terms cancel. Every score used is free for both lists. Each has zero conditional expectation even given its entire exterior, since its path omits the link or ends in that inverse, with no repeated turns in this box. The remaining errors in (2) cost at most $C\epsilon R^{3/2}$ in fifth norm, including the two conditional contractions. The source difference costs $C R^{-2}$ by (5). This proves (1). Bounded $R$ throughout use the single-face estimate directly.

The restriction on spatial size concerns the proof of (5). Sending space to infinity first is allowed. At fixed coupling (1) stops improving at the last permitted $R$. The [finite incidence check](checks188i/moment.py) tests the relative boundary and the score correction in (4). The extra moment will be used to control the square of a **joint** two-row derivative.
