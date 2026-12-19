# SC78. Counting distant or scattered starting sites

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. [Search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round78.md). Working proof on [QJ78](join78.md), [PW78](power78.md), [TR78](trace78.md) and [two-slab][two] (500)–(504), (708). Compare the two-center construction in (698)–(701). Independent verification open.

## 1. A bound independent of diameter

Fix $\beta>0$ and an infinite translation-invariant Wilson Gibbs probability. Take any $k\ge1$ distinct spatial bases $S$ in plane zero, $A_S$ their outgoing spatial triples. Let $Y_R(S)$ be all links except the union over $x\in S$ of the internal links of the four-dimensional vertex cubes of radius $R$ about $(0,x)$. Allow readings between the cubes when disjoint. For $R\ge2$, with $\mathcal I$ the ordinary invariant field,
$$
 \boxed{\qquad I(A_S;Y_R(S)\mid\mathcal I)
      \le C_\beta k\exp(C_\beta k^3)\,
                    R^{-1/(512 k^6)} .\qquad}                    \tag{1}
$$
The fixed powers leave slack. At the cost of the displayed exponent, the positions are arbitrary. It suffices to prove the result in an ergodic component, with constants independent of the component, as in PW78.

In particular on an ergodic state for a fixed mask probability and any fixed target $Z\in L^2(X_0,\text{mask})$, an improvement by a fixed positive amount over the mean square error from the full starting observations alone requires at least
$$
                     c_\beta(\log |j|)^{1/9}                     \tag{2}
$$
sites on **each** plane for all sufficiently large $|j|$, when using subsets of the starting readings and the plane at time $j$. The lists may be chosen from the whole independent mask and additional independent coins. This statement concerns a bound on list size, with no restriction on the other plane. It does not cover locations selected adaptively from values of the field.

Indeed choose $c_\beta$ small enough that (1) vanishes uniformly at $R=\lfloor |j|/2\rfloor$ for $k\le 2c_\beta(\log |j|)^{1/9}$. For a small starting list add the fixed support of a bounded cylinder target to the list in (1), and keep the whole distant plane. For a small distant list use (1) on that plane against the entire starting plane. In both cases condition first on the mask and independent coins. The gain of the target from the distant data given the starting sublist is bounded in information by (1) by the chain rule. The same argument works given all starting readings in the second case. Pinsker applied to the posterior of a bounded target bounds the improvement in mean square by a constant times this information. Starting with just the sublist can only increase the error before improvement. Cylinder approximation and contraction prove (2) for fixed square integrable targets. The eventual threshold may depend on the target and the requested improvement. In particular a putative field of [LC77 (5)](local77.md) would require growing lists even if their radii were unlimited.

## 2. A short translation of a sparse record

First suppose $S$ is connected by steps of maximum norm at most $R^{1/64}$ between its sites. Its diameter is at most $kR^{1/64}$. We may suppose $k^3\le\log R$ and $R$ sufficiently large, since the single-link bound $36\beta k$ proves (1) outside this range upon enlarging the constants. We claim the stronger bound
$$
                I(A_S;Y_R(S))\le C_\beta e^{C_\beta k^3}R^{-1/512}.       \tag{3}
$$
The issue is to pay for the occupied sites in the inversion and for the diameter only in the raw return estimate.

Enclose each starting star in a spatial vertex box of radius one. While two boxes are at max-norm distance at most 30 replace them by the smallest coordinate rectangle containing both. Each merge increases the sum of the three side spans of the collection by at most 90, since the coordinate gaps are each at most 30. Thus at termination there are at most $k$ rectangles, with sum of their side spans $O(k)$ and mutual distances greater than 30. Enlarging each by ten layers leaves them disjoint with total number of vertices at most $Ck^3$. The boxes and their enlargements are within $o(R)$ of a fixed starting base.

For adjacent sides of a time reflection as in PW78 (2), we will use the following open-half estimate for reads at time one on the unenlarged rectangles, denoted by $P$. At an origin within the starting cluster use the **single** exterior of radius $\lfloor R/2\rfloor$ there for $Y^*$, with $X$ the whole reflecting plane. Then
$$
            I(P;Y^*\mid X)\le C_\beta e^{C_\beta k^3} R^{-1/24}.    \tag{4}
$$
Here and below $P$ can be restricted to the actual stars. To check this extension of QJ78, use its §§2–3 for this radius, depth one, half-width eight. The record shared for the joining is again an exterior at half the comparison radius. Use patches consisting of the union of the ten-layer enlargements over the internal time interval from $-7$ through $7$. Place these by common spatial translations in the middle of the comparison cube. There are $cR^3$ available translations since the diameter is $o(R)$. Each conflicts with at most $C k^6$ others at distance less than three by counting vertex differences of the enlarged sets. Greedy selection gives at least $cR^3/k^6$ mutually separated choices. The conditional product argument in (4)–(5) of QJ78 now gives one resampling of a whole translated union at TV cost $C_\beta k^3 R^{-1/4}$. Its shift stays within the margin needed for the translated shared exterior to contain $Y^*$.

For precision in using (500), take the spatial array $E$ to be the union of the internal link sets of the rectangles. Define the neighboring arrays by enlarging **each** rectangle by the indicated one or two layers, using the same time interval for all. A spatial square touching two edges of $E$ lies completely inside a single rectangle. This follows for adjacent edges by coordinate convexity of that rectangle and for opposite edges by the interval condition on their endpoints. The separations exclude edges in different rectangles. Therefore in (501)–(502) the removed factors have exactly the same forward product kernel, the internal spatial factor and the remaining exponents affine in one transported link each. Backward neighbors and normal links are included in the enlarged unions. Independent gauges on the new vertices, valid for the resampled marginal, undo the transport there. The density costs in those formulas are bounded by $e^{C_\beta k^3}$ by incident face count. The product projections and factorial bounds of (503)–(504) count only the links in the union, at most $Ck^3$, including the count $2^{l+|E|}$ at total degree $l$. Hence (500) holds for these arrays with $Ck^3$ in place of the box volume.

Take $\epsilon=1/4$ in (500). The initial signed norm is at most $C_\beta e^{C_\beta k^3} R^{-1/8}$ from resampling and the density bound. The norm at width three is at most $C_\beta e^{C_\beta k^3}$. Raising the first to $3/8$ and the second to $5/8$ gives TV cost at width two of at most $C_\beta e^{C_\beta k^3}R^{-3/64}$, including restoration of the joined law. Use QJ78 (8)–(9) with dimension loss $R^\delta e^{C_\delta k^3}$ for $0<\delta<3/64-1/24$ and the same Taylor error estimate. This proves (4).

On a common exterior $Y_R(S)$, now use (4) at each intervening time plane for $T=\lfloor R^{1/56}\rfloor$ even-stride translates as in PW78 (2)–(3). The required exterior is a sublist of $Y^*$ for every such placement by the time margin. The density cost on the actual record is at most $e^{C_\beta k}$. Thus the mean squared error from replacing the original posterior density by the translate average is bounded by
$$
                 C_\beta e^{C_\beta k^3} T^2 R^{-1/24}.
$$
The variance in PW78 (4) for each centered normalized function on the record costs $C(1+kR^{1/64})/T$ by enclosing the spatial support **only at this step**. The average density can be projected with dimension at most $C_\delta e^{C_\delta k}R^\delta$ at squared error $C_\beta e^{C_\beta k} R^{-1}$ by the same conditional Taylor argument on the $3k$ actual links. Since $1/24-2/56=1/168$ and $1/56-1/64=1/448$, take $\delta<1/448-1/512$. This proves (3).

## 3. Separate off the smaller group

Induct on $k$. In the connected case (3) suffices. Otherwise choose a smallest component $S_1$ for the preceding step graph, $h=|S_1|\le k/2$, $S_2=S\setminus S_1$. By the information chain,
$$
 \begin{split}
 I(A_S;Y_R(S))&\le I(A_{S_2};Y_R(S_2))\\
    &\quad+I(A_{S_1};Y_{R'}(S_1)),\qquad
                        R'=\lfloor R^{1/64}/2\rfloor .
 \end{split}
$$
Indeed the second exterior contains both the original one and all the links of $A_{S_2}$. No conditional mixing statement is needed. Bounded radii for which $R'<2$ are absorbed at the outset. The first term uses the **original** radius in the induction. In the second,
$$
       (R')^{-1/(512h^6)}
          \le 4^{1/(512h^6)}R^{-1/(512\cdot64 h^6)}
          \le 4^{1/(512h^6)}R^{-1/(512 k^6)}.
$$
The constant factor is absorbed by $e^{C_\beta(k^3-h^3)}$ with a common sufficiently large $C_\beta$. Add the two prefactors $h$ and $k-h$ to prove (1). Shrinking the radius on the larger group could lose a factor at each of $k-1$ successive removals.

The list-size obstruction is still consistent with the recovery on full cubes of [WD78](width78.md). In particular it gives no small upper for a positive density of starting readings in a linearly growing region. The physical exponent remains open.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
