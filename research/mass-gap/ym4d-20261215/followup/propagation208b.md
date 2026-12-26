# WP208b. A test on successive spatial walls for the slowest surviving state

26 December 2026 UTC. Same ordinary four-dimensional isotropic Wilson SU(2) action as [SV208b](survivor208b.md), with the actual Perron normalization. Working proof on the specified inputs. The artificial time below counts conditional resamplings. Spatial volume does not occur in the error, including for functions of the entire row and selected conditional unit directions.

## 1. Two applications of one estimate

Use a spatial torus tiled by cubes of mesh $r+1$ as in SV208b. Either use the stationary infinite-time cylinder at this fixed finite side, or the even circle **conditional on the two displays** $Z$ of [PC207](poisson207.md), at the actual fixed clocks and shifts. Use layers as in [CH208b](cheb208b.md). In the stationary case omit $Z$ everywhere. Choose an integer
$$
                     \ell\ge C_0\exp(C_0 r^6),\quad \beta\ge 1 .
$$
We will use $\ell=\lceil m^{1/3}\rceil$, $r+1$ the largest dyadic at most $(c_0\log m)^{1/6}$ with $c_0$ small. The following positive contraction $K$ keeps only grid walls and specified exceptional cells in each spatial update. For functions $f,h$ supported on time intervals separated by distance $b$ in lattice steps (cyclic distance on the circle), at every integer $n\ge1$,
$$
 \left|\langle f,h\rangle-\langle K^n f,h\rangle\right|
   \le C\|f\|_2\|h\|_2
           \left(e^{-c b/\ell}+e^{-c b^2/(n\ell^2)}\right).          \tag{1}
$$
The observation circle here has $B\ge 8\ell+8$. All norms and pairings there are **conditional** on $Z$. This estimate allows dependence on $Z$ without charging rare records. On the stationary cylinder use ordinary norms.

**Fixed physical increment, including any previous wait.** Set $b=\lceil hm\rceil$ for fixed $h>0$, and $n=\lfloor\alpha b^2/\ell^2\rfloor$ with any fixed $\alpha>0$. With $P$ the true stationary Wilson row transfer and $v_j=v(X_j)$, for every centered unit row function $v$,
$$
  \langle v,P^b v\rangle\le
   \langle v_0,K^n v_0\rangle^{1/2}
                   +C(e^{-c b/\ell}+e^{-c/\alpha}).                 \tag{2}
$$
Use (1) followed by Cauchy and $0\le K^{2n}\le K^n$. Thus if the first term is bounded by $1-\eta$ uniformly over the indicated units and sizes and $C e^{-c/\alpha}<\eta/3$, a uniform loss follows at physical interval $h$. A family with $\langle v,P^b v\rangle\to1$ must pass arbitrarily many spatial resamplings with return arbitrarily near one as $\alpha\downarrow0$ after taking the lower limit. There is no normalization penalty for choosing $v$ after any number of waits. These assertions are about the full finite-side transfer, a stronger target than a density estimate. A uniform bound on all centered units would pass through centered fixed-time Gram convergence on a total matched completion. It would not construct that completion. No bound away from one for the retained term is proved here.

**Weighted posterior pair.** On the circle use $n=\lceil m B/\ell^2\rceil$, $f,h$ the two centered factors of CH208b (2). In the test $J_4$ replace the signed covariance by
$$
 \langle K^n {\bf1}_{[1-\ell^2/m^2,1]}(K) f,h\rangle
$$
before squaring, writing $\widehat J_4$ for the result. The difference between the square roots is at most
$$
               C\beta e^{-cB/m}.                                  \tag{3}
$$
Indeed $b\ge B/2-2$, the omitted operator norm is at most $e^{-B/m}$, and the weights after the spatial mean have bounded mass as in CH208b. This is a two-sided test with $L\to\infty$ first at each sufficiently large $m$, $B\sim C_*m\log L$, $s=mL$ dyadic and $\beta(m)\asymp\log m$. On the separate [massless diagonal](offset207.md) on its own assumptions, $B/m\asymp(\log m)^2$ and $\beta$ is at most polynomial in $m$, so the power lower survives (3). For that comparison the spatial step retains all spatial rows, while private transports and frames at the two observed crossings may still change. A parity update can be included. There is no claim of sparse exceptional data on the power trajectory.

## 2. What the projections reveal

For a translate $a$ of the grid, condition on all its wall links through all times, and the starting-frame Haar variables based on its wall at observed crossings. On the circle partition the steps in **each** of the two unobserved arcs between crossing steps into consecutive strips of lengths in $[\ell,2\ell]$, possible by the length assumption. In infinite time use consecutive strips of length $\ell$. In each strip and cell apply the existence test of SV208b §1 with its actual length $w$, total action threshold $Awr^3$ and the same fixed $A$. This is a function only of the observed walls. If $\beta>w$ declare that strip and cell exceptional as well. In each exceptional cell-strip also reveal the private links in the closed strip, including both spatial end rows. Call this sigma algebra $\mathcal G_a$ and its conditional expectation $P_a$. At logarithmic running, [TM138 (1)](tails138.md) bounds the probability that a given cell-strip is exceptional by $C e^{-c\ell r^3}$ under the original law, hence averaged over the actual displays. No union bound over spatial size or number of updates is needed. These exceptional readings are never omitted.

Take $K$ to be the uniform average of $P_a$ over all grid translates. One may mix with the parity operator of CH208b, for example half of each, keeping the same conclusions. Each term is an orthogonal projection, or an average thereof. The posterior update includes the full likelihood, including survival factors. For a spatial update the remaining law is a product across cells. Each private face and each nonconstant display factor involves private data of only one cell after the wall readings. For infinite time at finite side use [SV208b §4](survivor208b.md) to obtain the conditional product first with all walls given, then reveal the extra records within cells. Conditioning a product law on separate readings preserves the product. The choice of which extra records to take was fixed by the walls.

## 3. Uniform time locality of these projections

Let $I$ be one temporal interval, $f$ supported there, and $\mathcal O$ contain the layers at distance at least $d$ from $I$, taking the empty case as trivial. For $d\ge C\ell$ the maximal correlation of the $I$ and $\mathcal O$ variables given $\mathcal G_a$ is bounded by
$$
                        C e^{-cd/\ell}                              \tag{4}
$$
almost surely, with the statement conditional on $Z$ on a circle. Here $\mathcal O$ denotes just this exterior sigma algebra. On the infinite line first take finite exterior subintervals and pass by density. This is a bound on the conditional law itself, not its average.

To prove it work in one private tube. On each of the two separating arcs leave at least two spare layers at the ends. A fixed private spatial row inside the remaining arc is a separator, cutting that arc exactly. In particular a fully contained exceptional strip cuts the arc. Otherwise select consecutive whole ordinary strips of total length at least $c'd$ in the arc. This is possible by discarding the incomplete end strips and breaking at the at most two observed crossings. If an endpoint is pinned, use the pin instead, or discard one more whole strip there. At every selected strip, even after arbitrary end pins and exterior data, its total action has the exponential bound [SV208b (4)](survivor208b.md) with $n=w$. Consecutive strip integrals factor given all their spatial end rows. Thus also conditionally on the disclosed record, for the paired-sign calculation of SV208b §3 the sum $S$ of the absolute Ising couplings over the two selected stretches satisfies
$$
       E[\exp(c S/r^3)\mid\mathcal G_a]\le \exp(C d r^3).
$$
Select stretches of length at most $d$ on each side. Extra layers of a longer arc can be ignored by grouping with an endpoint. The conditional law of the switches is taken *before* fixing any switched private rows. The further conditioning justifies the moment only.

More explicitly split the paired paths at all interfaces in the chosen stretches and use the identity-boundary axial gauge of SV208b (5). Group all other layers with the inner or exterior block. If one arc has a fixed separating row the matching of the two sides across that pin costs zero, so that arc has sign product zero. This follows by factoring the raw weights given the row, using a cut inside a strip away from displays. With both arcs cut the functions are conditionally independent. Otherwise the two surviving endpoint signs have correlation $\theta$ given by [TB208b §3](tube208b.md), with a zero product on any cut arc. On $S\le A' d r^6$ its magnitude is at most $2\exp[-c d e^{-Cr^6}]$, and always $(1-|\theta|)^{-1}\le\exp(CS/d)$ by the smallest interface cost on each uncut arc. The exponential moment gives probability at most $\exp(-c d r^3)$ for the exceptional action, and the squared reciprocal has moment at most $\exp(Cr^6)$ by Jensen. Use [TB208b (6), proof](tube208b.md), namely the bound $4E[\theta^2/(1-|\theta|)\mid\mathcal G_a]$ for squared maximal correlation. This yields (4) by Cauchy, since $\ell\ge C_0 e^{C_0 r^6}$. The same paired argument on the infinite-time tube follows from the finite-buffer conditional law with both exterior halves grouped as one block, or by fixing far endpoints first and using the one-dimensional contraction in SV208b §4. All comparisons use interior stretches with spare layers, so the inverse temporal changes never alter an endpoint observable. Finally tensorize (4) by the **maximum**, using the centered summands in SV208b §4. The bound does not grow with the number of cells.

Consequently for $h$ supported on $\mathcal O$,
$$
 |\langle(1-P_a)f,h\rangle|\le C e^{-cd/\ell}\|f\|_2\|h\|_2.
$$
Moreover $P_a f$ has an approximation supported in $I$ enlarged by $d+3\ell+4$ layers on either side, within $C e^{-cd/\ell}\|f\|_2$ in second norm. Take $E[f\mid \mathcal G_a,\mathcal O]$. Its difference from $P_a f$ is bounded by (4) via the norm of conditional prediction. Given the raw exterior, the finite inside conditional density uses only the neighboring layers, the wall and exceptional records meeting the inside and the prescribed $Z$. Which records meet it is decided by wall tests extending at most $2\ell$ steps beyond its ends. This proves the support assertion by the nearest-neighbor action. No decay of the wall distribution is assumed. Both conclusions apply to $K$ by averaging, including the optional exact parity terms.

## 4. Propagation with a summable error

The last approximation, at successively larger integer multiples of $\ell$, gives a decomposition $K f=\sum_{j\ge0}f_j$ with $f_j$ supported on $I$ enlarged by $j\ell$ layers and $\|f_j\|_2\le C e^{-c j}\|f\|_2$. Use zero at the first finitely many radii and take differences of successive approximants thereafter. On the circle one may end with the whole space. For small fixed $\lambda>0$ the sum of the costs weighted by $e^{\lambda j}$ is at most $M_0\|f\|_2$ for an absolute $M_0$. Iterate, adding the radii and multiplying this bound at each step. By the pairing bound of §3, or just contraction when supports meet,
$$
   |\langle(1-K)K^k f,h\rangle|
       \le C M_0^k e^{-\lambda b/\ell}\|f\|_2\|h\|_2 .
$$
Telescope to compare $K^k$ with identity. The coefficient sum in absolute value of $T_j(2x-1)$ is at most $7^j$ by the Chebyshev recurrence, and its value at one is one. Thus the comparison for this polynomial costs at most $C e^{-c b/\ell}$, times the norms, whenever $j\le c' b/\ell$ for small enough $c'$. For larger $j$ the bound two times the norms holds by the spectral theorem. Average at $j$ equal to the absolute value of half the sum of $2n$ fair signs as in [CH208b (1)](cheb208b.md). The tail is at most $2e^{-c b^2/(n\ell^2)}$. This proves (1).

## 5. What is left

The passage from one spatial update to order $(m/\ell)^2$ at fixed physical time requires (4) for arbitrary conditional units. Applying a fixed-band bound successively on nested supports would lose the available distance. Now seek a strict upper on the first term of (2) for small $\alpha$, or on the signed slow part in (3). The conditional expectation for a spatial update redraws all private paths from their true conditional laws. Iterating on the **same** display is essential. If sampled, use independent posterior starts and update choices for each of the two paired differences and repeat independently to square, as in CH208b. Each spatial step retains $O(1/r)$ of raw links on the grid plus an expected $O(e^{-c\ell r^3})$ fraction in exceptional strips under the original logarithmic-running law. It still requires a conditional draw across the remaining volume, with no efficiency claim.

As a control, for independent site paths with no exceptional strips and the spatial projection keeping only wall sites, every nonconstant product component involving a specified site is retained on at most a $3/(r+1)$ fraction of translates. Hence for spatial updates alone $\langle v_0,K^n v_0\rangle\le (3/(r+1))^n$ on centered row units there. For uniform temporal locality (4) one can use independent time samples at each site. A common static sign copied onto every wall defeats (2)'s required loss while having zero private conditional correlation. A slowly changing common bit can do the same in a limit with a simple top at every cutoff. These controls are outside Wilson theory. 
**Crossing variables on the massless power control.** When $\beta>2\ell$ the exceptional rule discloses every unobserved strip. It is important to distinguish the identity on spatial row functions from the update on the whole posterior. The private temporal links at the two observed steps and their private auxiliary frames have not been disclosed. Let $U$ be all spatial rows and all variables outside these two crossings. Given $U$ the two remaining groups are independent, since every remaining factor belongs to just one of the two groups at fixed $Z$. Each spatial projection conditions additionally on subsets of these two groups separately, namely their own wall transports and frames. Hence, for the mixture of spatial projections alone,
$
              \langle K^n f,h\rangle=\langle f,h\rangle
                  \qquad(n=0,1,\ldots)
$
for the two factors of (3). Indeed after every step the first function still depends only on $U$ and its own crossing, and its conditional expectation given $U$ is unchanged. The second function depends only on $U$ and the other crossing. Thus on this control there is no loss at all in the signed pairing under purely spatial iteration. Mixing with the exact parity step gives a test that changes the spatial rows as well, still with the lower from (3). No empirical inference or unconditional solution of the Wilson test follows. See [finite checks](propagation208b.py). Independent mathematical verification is open.
