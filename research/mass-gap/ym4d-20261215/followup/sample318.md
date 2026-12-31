# EP318. Direct substitution of sampled moments fails on the full Wilson test

31 December 2026 UTC. Working obstruction to one implementation of [PR318 (1)](product318.md), with [exact finite checks](sample318.py). This bears on the test precisely because the entire span has to be kept. It is not a lower bound for all estimators.

Use PR318's ordinary isotropic four-dimensional Wilson SU(2) parameters, including probability Haar, both spatial half weights, integrated temporal links, and two disjoint windows. Take window pairs $(X_i,Y_i)$, one from each of $q\ge1$ independent ordinary circles. Put
$$
   \widehat P=q^{-1}\sum_i\delta_{(X_i,Y_i)},\qquad
   \widehat Q=\widehat P_X\otimes\widehat P_Y.
$$
Compute the symmetric block maximum there with these two raw empirical Grams, keeping the **same** target polynomial $h=V_-1\in[0,1]$. Use the full fixed-cutoff polynomial span with at least degree one allowed per link. Put $N=s\lfloor s/2\rfloor^2$. If $q\le 2^N$, then almost surely at every finite positive coupling
$$
 \boxed{\quad\widehat C=
       q^{-3/2}\sum_{i=1}^q h(X_i,Y_i)^2\le q^{-1/2}.\quad}           \tag{1}
$$
In particular for every $2\le q\le 2^N$ the empirical maximum *cannot* certify $.79^{1/4}$, regardless of the true rate. The cost of drawing the exact samples is excluded.

**Interpolation.** At the central row of either window use $N$ disjoint elementary spatial plaquettes in the first two spatial axes, based at even starts $0,2,\ldots,2\lfloor s/2\rfloor-2$ in those axes and all starts in the third. Write $z_i$ for each normalized fundamental trace. The $2^N$ square-free monomials in them are invariant and have degree at most one in each link. On assignments with $z_i=\pm1$ independently the sign table has orthogonal columns by sign cancellation. Such assignments exist by changing one private link per plaquette. Thus for any $q\le2^N$ one $q$-row evaluation minor is nonzero as a polynomial in the trace variables. It vanishes on a Lebesgue null set by iterated one-variable root counting. The trace arrays under independent Haar links have a density by disjointness and the single-coordinate density on the three-sphere. The finite Wilson law has strictly positive bounded density against all link Haar variables. Hence the evaluations on each of the two sampled lists separately have full row rank almost surely. No independence of the two lists is required. Products of the interpolants therefore prescribe arbitrary readings on the full $q$ by $q$ grid, regardless of their norms elsewhere.

**Block maximum.** The common null space of the evaluations drops out by block positivity. In grid coordinates the two forms are diagonal with weights $p_{ij}=1_{i=j}/q$ and $r_{ij}=1/q^2$. For the symmetric off-diagonal block the optimum on any target is given by the diagonal matrix of $\sqrt{p_{ij}r_{ij}}$. This matrix is feasible coordinatewise. For the upper enlarge both diagonals by $\delta I$, use UB318 (5) on these positive diagonals and let $\delta\downarrow0$. This proves (1).

Using the first empirical marginal for **both** factors instead gives zero whenever $2q\le 2^N$. The same interpolation now works on the combined $2q$ list by absolute continuity of the disjoint records. Both measures have disjoint grid support. Using the pooled marginal from all $2q$ windows gives one half of the value in (1). Separate fresh lists disjoint from the original pairs likewise give zero whenever the corresponding interpolation sizes fit.

**Opposite errors.** At $q=1$ in (1) the answer is $h^2$. Its mean is at least $(1-\epsilon)^2$ by PC317, also at the disjoint early lags of CP314. Thus it passes the compact threshold with probability at least $1-2\epsilon/(1-.79^{1/4})$, even when every true product comparison tends to zero exponentially on those same Wilson parameters. Conversely two or more samples as in (1) already reject a perfectly independent continuous product law with the same full-support trace arrays and $h=1$, whose population value is exactly one. An independent redraw transfer has centered norm zero. A hidden slow sign appended independently to those arrays is still rejected, without any distinction between its rate and full reset.

**Decision.** Retire raw substitution on that range of sample sizes. Keep the population inequality. A regularization or deletion of small directions needs a one-sided comparison to the full population minimum, especially for signs of small stationary mass. Neither (1) nor an apparent empirical loss estimates the physical spectral edge. Main and open PR searches for empirical Wilson Gram found no matching result. The proof uses only the explicit interpolation and block argument. Same-family exploration, no independent verification.
