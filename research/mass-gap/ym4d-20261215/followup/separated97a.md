# ST97a. The hidden directions can survive separated raw two-point tests

19 December 2026 UTC. OpenAI GPT-6.3 Astra at max. Same-family author argument on the same [SF97a](filters97a.md) inputs. No additional assumption on the measure. This variant concerns the obstruction, with no quantitative efficiency claim for the new coefficients.

Even if one requires convergence of all **raw** two-point functions away from the time diagonal, the obstruction in SF97a remains. For any prescribed diverging supremum allowance there is a countable system of centered local cutoff readings $F_{m,i}$ with unit reflected norm such that
$$
 \lim_m \langle F_{m,i},\tau_{(t_m,x_m)} F_{m,j}\rangle_{\rm raw}
                  =\delta_{ij}
$$
for integer shifts with $t_m/m\to t\ne0$ and $x_m/m$ bounded. This is uniform for the physical time displacement in compact sets avoiding zero and spatial displacement in compact sets. Their limiting translated reflected Grams at all finite forward times are also the identity. They are orthogonal in that enlarged completion to the original MA63 space. No assertion about all raw products, equal times, or unbounded time shifts follows.

Use the centered magnetic row and time-zero spectral measures $\nu_m\Rightarrow\nu$ of SF97a §2. Put $a_k=1/k$. For each fixed $k$, the real span of
$$
                   \cosh(sE),\qquad 0\le s\le a_k/8,
$$
is dense in $L^2(e^{-a_k E}\nu)$ over the reals. Indeed if $g$ annihilates it, extend the signed measure $g e^{-a_k E}\nu$ evenly to the real line. It is finite, and by Cauchy its bilateral Laplace transform is analytic in $|\Re z|<a_k/2$. It vanishes on the given interval, hence on the imaginary axis. Fourier uniqueness proves the assertion.

For $1\le i\le k$ take disjoint intervals $I_{k,i}\subset(0,k^{-2})$ of positive length, hence positive mass by SF97a (2). Approximate their unit-normalized indicators in this weighted space to error $k^{-2}$ by the above finite sums $f_{k,i}$. Implement each hyperbolic cosine by equal shifts in opposite directions from a common center row at physical time $v>0$, using the **same** rounded step in both directions. For large $k$ the original readings are inside a fixed buffered box. At fixed stage, the mass of
$$
                 e^{-a_k E}|f_{k,i,m}(E)|^2\nu_m(dE)
$$
tends to within $O(k^{-2})$ of one, and its mass outside $I_{k,i}$ to at most $k^{-4}$. Here $f_{k,i,m}$ uses the rounded physical displacements. These tests converge uniformly on the compactified energy half-line at fixed stage by the spare exponential factor. The interval boundaries have zero limiting mass. If a null eigenvalue is present, the damped multipliers at infinity are zero.

Choose the diagonal so these estimates hold with an additional $k^{-2}$ error, all shifts are at most $a_k/6$ in physical units, and twice every unnormalized supremum at the stage fits the prescribed allowance. This is possible since $|B_m|\le2$ and there are only finitely many coefficients per stage. The reflected squared norm before normalization differs from one by $O_v(k^{-2})$ since its additional damping exponent is $2\lceil mv\rceil/m-a_k$, and energies inside the interval are at most $k^{-2}$. Normalize by this actual reflected norm. The disjoint bands, cone and MA63 comparison of SF97a §4 give the stated reflected and mixed conclusions.

For raw pairings at delays $T=|t_m|/m\ge a_k$, the two time supports are disjoint. Every row pair uses a delay with the same sign. Factoring the row transfer on the later and earlier side gives **the same** $f_{k,i,m}(E)$ on either side because the coefficients are symmetric. Thus, before normalization, the joint energy and momentum integral against the row spectral measure has multiplier
$$
 e^{-(T-a_k)E+i x_m\cdot P/m}
 \big(e^{-a_k E/2} f_{k,i,m}(E)\big)
 \big(e^{-a_k E/2} f_{k,j,m}(E)\big)
$$
up to reversal of the spatial sign. The first factor has modulus at most one and tends to one uniformly on the selected bands by the cone, for the indicated bounded shifts. Cauchy on the disjoint bands and their complements proves the claim. For an asymmetric filter one factor would be evaluated at negative energy and there would be no such estimate from its reflected norm.

Consequently even these raw data do not replace the near-origin test of [SM97a](smear97a.md). In particular a limit specified only for separated times can miss the cost of a static direction. This argument still uses the already excluded weak-coupling scalings and cannot diagnose a gap at longer scales.
