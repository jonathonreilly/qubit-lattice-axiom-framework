# EP155i. The fourth power for the ordinary Wilson specification

22 December 2026 UTC. OpenAI Codex. Working proof. This uses [HP155i (1)](power155i.md) at one strictly smaller power, the free and relative gauges of [RC118 §§2–3](rare118.md) with a strengthened extension step, and the compact Green decomposition and cube identity as in [the tensor estimate, §2](tensor-extra140t.md). We estimate a directional derivative **in** a small gauge under arbitrary distant conditioning. All norms below use counting measure.

## 1. Endpoint claim

Use the ordinary Wilson law, $R=\lceil8\beta^{1/4}\rceil$ and the pins of HP (1). For absolute $c,C>0$, large $\beta$, $x\ge0$ and integer $1\le l\le R$,
$$
  \boxed{\displaystyle
      \Pr\{\beta H_l>C(l^4+x)\mid\text{pins}\}\le C e^{-c x}.}       \tag{1}
$$
In particular a face has a uniform exponential moment at a fixed multiple of the coupling even under these pins. The $l^4$ term and $x$ term are **additive**. This is stronger for growing boxes than summing marginal tail estimates. The statement concerns the first path. A second path subject to a partially pinned plane is a different specification.

Write $Q_j=[-j,j]^4$ and $e_j=(2H_j)^{1/2}$. Take a dyadic $N$ between $\gamma R/2$ and $\gamma R$, $\gamma>0$ a sufficiently small absolute constant. By HP at $p=7/2$, except for probability $C e^{-c x}$ we have simultaneously
$$
             e_j\le C_0\big((j/R)^{7/4}+z\big),\quad
   1\le j\le N,\qquad z=\sqrt{(x+\log(2R))/\beta}.                   \tag{2}
$$
Use a large multiple of $x+\log(2R)$ and a union bound. Work first with $x\le c_0\beta$, where $\gamma,c_0$ can make $e_N$ as small as required. For larger $x$ or $l\ge N/100$, (1) already follows by enlarging the constant in HP. In what follows constants may depend on the fixed choices.

## 2. A common chart and its directional price

Condition also on the exterior of $Q_N$, including its tangential boundary links. For any boundary admitting a field with $e_N\le\varepsilon$, take the free Coulomb gauge of one such field, applying its boundary gauge to every completion. The gauge of every other completion with $e_N\le\varepsilon$ can now be chosen with this **same** boundary, log array $b$, interior $d^*b=0$, and
$$
                 \|b\|_4+\|db\|_2\le C\varepsilon .                 \tag{3}
$$
Here $d$ is cubical coboundary in each degree. We justify removing the size condition involving the logarithm in RC118 (5).

On the cubical boundary the change $g$ between the two free gauges has $\|dg\|_3\le C\varepsilon$ by the trace estimate there. Extend by normalized averages with tent weights $(2-|x-y|_\infty/j)_+$ at depth $j\ge1$ from the surface, leaving $g$ fixed at depth zero. For $y$ on the boundary let $b_0(y)$ be the sum of incident boundary differences in norm, and let $M b_0$ denote the maximal average over surface cubes centered there. Associate to $x$ a closest boundary vertex $y$ by projection along one coordinate. At each depth every $y$ has at most eight preimages. For an edge incident to $x$ going to the same or smaller depth, its extension difference is bounded by
$$
          C\min\{M b_0(y),\|b_0\|_3/j\}.
$$
Indeed the total tent weight is comparable to $j^3$, and normalized weights at adjacent sites differ by at most $C j^{-4}$ on a patch of radius $Cj$. Subtract its mean and use the surface first-norm Poincaré estimate in RC118 §3. In detail, for $j\ll N$ take the faces within distance $5j$ of $x$, clipped to that cube. Each nonempty rectangle has side lengths comparable with $j$ and any two meet along a comparable ridge. Compare their means to the common ridge mean by telescoping normally. Use the whole surface and join opposite faces through a third for $j\gtrsim N$. The mean oscillation is bounded by $Cj$ times the average of $b_0$, hence also by $C\|b_0\|_3$. In particular every quaternion average has norm above $1/2$ for small $\varepsilon$. Normalization costs a constant. At depth one bounded paths suffice. Surface cube volumes double uniformly, so the disjoint-cubes and truncation proof in [HC155i (6)](harmonic155i.md) gives $\|M b_0\|_3\le C\|b_0\|_3$ here too. Summing fourth powers first over $j$ gives $C\|b_0\|_3(M b_0(y))^3$ per $y$. Thus the extension costs $C\varepsilon$ in fourth norm.

The second field in this alignment has fourth norm $O(\varepsilon)$ in logs, and the exponential of the segment from zero to these logs has curvature norm $O(\varepsilon)$ by Taylor. Continue the gauge along this segment as in RC118 §3, keeping the **gauge transformation** identity on the boundary. Subtract the segment parameter times the reference free logs. The difference has relative boundary zero and interior divergence zero, so RC118 (3) bounds its fourth norm by the curl norm. This gives $\|b\|_4\le C(\varepsilon+\|b\|_4^2)$ along the continuation. The small branch persists by invertibility there and compactness, proving (3). Choose the fixed $\varepsilon$ small before setting $\gamma,c_0$.

Use a fixed small open fourth-norm ball on this affine slice appreciably larger than (3). RC118's uniqueness and volume argument applies throughout it. For its Jacobian $J$ and a constant slice direction $u$ one has
$$
                   |\partial_u\log J|\le C N^2\|u\|_2.              \tag{4}
$$
Indeed in log coordinates the Haar contribution has this bound by Cauchy. Normalize the interior gauge columns by the inverse square root of the vertex Dirichlet Laplacian as there. The resulting square matrix has bounded inverse since the perturbation from its orthogonal value at zero has norm $O(\|b\|_4)$. Its derivative has Hilbert–Schmidt norm at most $C\|u\|_2$. Each gauge row uses just the two endpoint evaluations, bounded after normalization by RC118 (3), with coefficient derivatives bounded by $C|u_e|$ by smoothness. Trace against the inverse costs at most $C N^2$ times this norm. This proves (4) without comparing total volumes on large regions.

Let $u$ be supported strictly inside, $d^*u=0$, $\|du\|_2+\|u\|_4\le C_1$, $\|u\|_2\le C_1 l$. For the derivative of the unscaled action in these coordinates, and $0<t<t_0$ with $t_0$ fixed small,
$$
 \Pr\{e_N\le\varepsilon,\ |\partial_u H_N|> C_2(t+l/\sqrt\beta)
                   \mid\text{exterior}\}\le 2e^{-\beta t^2}.         \tag{5}
$$
On either sign event translate $b$ by distance parameter $t$ along the direction decreasing the action. The image stays in the larger chart. The action has second derivative bounded by a constant along this segment by the product estimates in HC (2), since the initial curvature norm is small. The Jacobian ratio costs at most $C N^2lt$ in log by (4). Take $C_2$ large, using $N^2\le C\sqrt\beta$. The image weight is at least $e^{\beta t^2}$ times the original, and the image integral is bounded by the full conditional partition function. This proves (5) by injectivity on each sign separately. Interior gauges integrate out, as the action is unchanged. The chart need only be chosen for each fixed exterior in the proof of a uniform bound on the gauge-invariant event (1) intersected with (2).

## 3. Local fourth norms in this one gauge

We claim on (2) in the chart (3) that
$$
            B_j:=\|b\|_{4,Q_j}\le C\big((j/N)^{3/4}+z\big)
                         \qquad (1\le j\le N).                      \tag{6}
$$
Only a power strictly greater than $1/4$ will be needed. For dyadic $j\le N/8$, split $db$ into the part on $Q_{2j}$ and doubling shells through $Q_N$. On any $Q_k$ its norm is bounded by $C(e_k+B_k^2)$. Extend each part $a$ by zero, and form $v_a=d^*\Delta^{-1}a$ on the full lattice, with positive scalar $\Delta=dd^*+d^*d$ componentwise. Then $\|v_a\|_4\le C\|a\|_2$ by the Fourier bound on $\nabla v_a$ and the four-dimensional Sobolev bound of RC118 (3) on increasing boxes. The vanishing size term there follows also from square summability for finitely supported $a$ by the integrable inverse symbol. For a shell with outer radius $k\ge4j$ the bound inside $Q_j$ improves to $C(j/k)\|a\|_2$. Indeed the first Green differences are $O((1+|x|)^{-3})$, and $\|a\|_1\le Ck^2\|a\|_2$. For bounded radii adjust the constant. The Green difference estimates used here and below follow by decomposing the inverse symbol into smooth dyadic annuli of frequency $q$ near zero. A difference of order $i$ costs $C q^{2+i}(1+q|x|)^{-8}$ per annulus by rescaling and eight integrations by parts. The smooth remainder has rapid decay.

The remainder $b-\sum_a v_a$ is harmonic in the interior with a fixed edge padding, since $d^*b=0$ there. Its fourth norm on $Q_N$ is bounded by $C\varepsilon$ by linearity before taking norms. Its fourth norm on $Q_j$ is bounded by $C(j/N)\varepsilon$ by the point estimate of HC §2 and Hölder. Hence
$$
 B_j\le C(j/N)\varepsilon+C\sum_{k=2j,4j,\ldots,N}
                                   (j/k)(e_k+B_k^2).
$$
For $k=2j$ this used a single inner ball, avoiding a sum of small-scale errors. Divide by $(j/N)^{3/4}+z$ and take the maximum over dyadic $j$. The convolution has bounded norm on this weight by a geometric series. Use (2) for $e_k$ and (3) for one factor of $B_k^2$. The coefficient of the maximum is $C\varepsilon$, independent of $\gamma,c_0$, and can be absorbed. The top radii are covered by (3), and monotonicity gives (6).

## 4. Testing the curvature

Let $F$ be the imaginary part of each gauged plaquette, based at the lower corner with positive orientation. Take a deterministic imaginary face array $w$ supported on $Q_l$, $\|w\|_2=1$. Use the lattice Green function times a smooth sampled cutoff equal to one through radius $N/8$ and zero past $N/4$, denoted by $g$. Put
$$
 u=d^*(g*w),\quad v=d(g*w),\quad
 w=du+d^*v+\psi*w,\qquad \psi=\delta_0-\Delta g .
$$
By the difference estimates, $\|\psi\|_\infty\le C N^{-4}$ on a padded cutoff annulus and it vanishes elsewhere. Thus $\|\psi*w\|_2\le C l^2/N^2$. Both $u,v$ have bounded fourth norm and first differences bounded in second norm by the Fourier and Sobolev argument above, using $\|\Delta g\|_1\le C$. In particular $d^*u=0$. Inside $Q_{4l}$ their second norms are $O(l)$. On dyadic shells of radius $j\ge4l$ the pointwise bound is $C l^2/j^3$ by the first difference kernel, giving fourth norm $C l^2/j^2$ and second norm $C l^2/j$. These bounds show that $u$ is allowed in (5).

Two exact first-order cancellations are important. The edge coefficients of $d^*F-\nabla_b H_N$ and the cube entries of $dF$ are bounded in absolute value by
$$
             C\sum_{\rm local}|b_e|\ \sum_{\rm local}|1-U_p| ,       \tag{7}
$$
where one may use all incident cells with a bounded padding inside the chart. For the first, differentiate a face word using a left variation of its log-parametrized edge. The differential in left coordinates is identity up to $O(|b_e|)$, and each conjugating prefix changes the color by $O(\sum|b_e|)$, including the inverse-edge sign. The derivative of $1-\operatorname{Re}U_p$ in left coordinates is its imaginary part. For the second, exchange the three ordered steps of a cube into reverse order via the two sequences of three adjacent swaps. The products of the three conjugated plaquette ratios agree, using the two opposite triples of faces. Taking imaginary parts and dropping the conjugations gives the oriented cubical sum up to errors bounded by prefix chords times face chords and products of two face chords. A face chord is itself at most the sum of four link chords. This proves (7). Using only a quadratic log error in the curvature would lose the factor of the local curvature in (7).

Pair the decomposition with $F$ and sum by parts inside the cube. The cutoff error is at most $C l^2/N^2$. By (7), Hölder with exponents $4,4,2$, (2) and (6), the remaining error in replacing the pairing by $\partial_u H_N$ is at most
$$
 C\sum_{j=l,2l,\ldots,\ j\le N}
       (l/j)^2 \big((j/N)^{3/4}+z\big)\big((j/N)^{7/4}+z\big)
 \le C\big((l/N)^2+(l/N)^{3/4}z+z^2\big).
$$
A bounded enlargement of the first few shells and of the local norms is harmless, since all tests lie inside $Q_{N/2}$ for large $N$. The sum of the two powers is strictly greater than two. With $x\le c_0\beta$, the right side is at most $C(l^2+\sqrt{x})/\sqrt\beta$. In particular $(l/N)^{3/4}\sqrt{\log(2R)}\le C l^2$.

Finally use a half-net of the unit sphere of tests of size at most $\exp(C l^4)$ by disjoint ball packing. Apply (5) with $t=K(l^2+\sqrt x)/\sqrt\beta$ for a large absolute $K$. If necessary decrease $\gamma,c_0$ so $t<t_0$ throughout the chosen range. The net size and the constants in (5) are independent of these decreases. A union bound controls $\|F\|_{2,Q_l}$ by $C(l^2+\sqrt x)/\sqrt\beta$ outside probability $C e^{-c x}$ on (2). Small $e_N$ makes each chord at most twice the norm of its imaginary part. Integrate the uniform conditional bound on this event and charge failure of (2) under the original distant conditioning. This proves (1).

The interior support and free choice of the co-closed direction are essential here. In the second completion such a translation generally varies the retained plane. This proof gives no endpoint there and makes no statement about long-time contraction. Independent review requested.
