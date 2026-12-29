# One spatial Fourier coefficient on a growing torus

These are research proofs for the question in
[the log](../../parts/gap--separation.md). The continuum gap is open.
See [prior work](../../prior/separation.md). All files here use Mathlib.

## What fixed separations tell us

Let C(i) be a real two-point function on an axis of period 2n, even in
that coordinate. Its two insertions can be separated in time. Write
V(i) for the corresponding equal-time pair. The coefficient below
has no volume divisor. With δf(i) = f(i) − f(i+1), set

$$
 A_k(C)=\sum_{i=0}^{k-1}(-1)^i\delta C(i).
$$

At k=n this is the whole spatial Fourier sum at frequency π. Expand it
to get C(0), twice each interior term with alternating signs, and just
one copy of the antipodal term with sign $(-1)^n$. This is
`Separation.frequency`. Constants cancel. The physical spacing of
the samples is one. No zero-time contact at V(0) is used.

### Reflection input

Take identical, real, spatial-reflection-even local probes. They may
also be covariant translates of one reflection-symmetric pattern.
Suppose their half-width in this coordinate is less than 1/2.
For a pair of time translates take their sum and their difference,
each divided by $\sqrt 2$. Spatial translation and reflection
symmetry give self-pairs V+C and V−C. This uses the symmetric average
of the two time orderings if the two cross terms differ.

For either combination f put a copy at distance i/2 from a reflection
plane, then a second copy one step farther away. Reflect the difference
against itself. Its square has expectation
$f(i)-2f(i+1)+f(i+2)$ for the pair function f. Both copies fit into
the chosen half when $1\le i<n$ and $n\ge2$. Reflection of one
original probe at distance n/2 gives $V(n)\ge0$. Use both site and
bond reflections when required by the mesh. These are conditions on
the finite law and the probes. A spatially odd insertion, a changed
boundary law, a projection onto a phase or a different regulator
needs its own justification. We assume the specified squares. The
Lean theorem `fromSquares` derives `Mirrors` from the inequalities
and symmetry about the opposite point.

### Proof of the uniform bound

Write $g_i=\delta C(i)$ and $b_i=\delta V(i)$. The two squares give
$|g_i-g_{i+1}|\le b_i-b_{i+1}$ before the last slope. At the last
slope reflection gives $|g_{n-1}|\le b_{n-1}$. Backward induction
gives $|g_i|\le b_i$. For the same induction applied to the tail,
subtract $(-1)^i g_i$ from twice $A_n-A_i$. The result at i differs
from that at i+1 by $(-1)^i(g_i-g_{i+1})$. Its absolute value is
therefore at most $b_i$. This proves
$|A_n-A_i|\le b_i$. Since the b's decrease and are nonnegative,
$i b_i\le V(1)-V(i+1)\le V(1)$.

For a sequence of such tori assume $n_j\to\infty$, $V_j(1)\le B$
eventually and $C_j(i)\to C(i)$ at each fixed i. The estimates
above give $i|A_i(C)-A_k(C)|\le2B$ for $1\le i\le k$ by taking
the limit in a comparison with $A_{n_j}(C_j)$. Completeness gives
a limit D for the partial sums. Insert a fixed truncation, then take
it to infinity. This gives the same D for the full sums and
$i|D-A_i(C)|\le B$. See `Mirrors.tail`, `movingLimit` and
`noRate` in [Axial.lean](Axial.lean). No rate of local convergence
or summability of C is assumed.

### Control

Start with the identity covariance in dimension 2n. Remove the
orthogonal projection onto the vector with entries $(-1)^i$.
Its translation kernel becomes
$1_{i=0}-(-1)^i/(2n)$. Every fixed entry tends to the corresponding
identity entry. The whole coefficient vanishes for every n, while
the limiting kernel gives one. This also follows by applying the
projection to the alternating vector. Lean verifies the entries'
limit and the finite cancellation in `hole_fixed` and `hole_full`.
The control uses a different law and shows why convergence of
individual entries by itself would leave a gap in the argument.
