# Spatial windows and the remaining SU(2) gap estimate

The [mass gap problem](../../library/cmtev-contract-r8.md) remains open.
[Momentum.su2](Limit.lean) concerns the smeared scalar energy in the
same calibrated Wilson limit as [Excitation.su2](../Excitation/Final.lean).
It applies in every component of every canonical decomposition of
that limit. The underlying Lean construction is due to Ethan Sussman
and Levent Alpoge, with Claude and Codex credited on their release.

Two questions guide the proof.

* Can a positive decay estimate for spatially selected states persist
  through arbitrarily many time translations? Yes. The subspaces below
  are invariant. The proved rates tend to zero as the approximation improves.
* What estimate on **one tuple at a time** would suffice on the whole
  reconstructed space? It would suffice to bound one signed correlation
  at arbitrarily late ages, with a displacement selected at each such
  age. A common positive rate for this estimate is missing even in a
  single phase.

## The test in phase variables

Fix a component $\sigma$. Write $T(t)$ for Euclidean time evolution,
$U(a)$ for spatial translation by $(a,0,0)$ and $\Omega$ for the vacuum.
For a positive-time separated tuple $X$, write $x$ for its class with
the vacuum component subtracted. At integer age $k$, set

$$
C_X(k,a)=\operatorname{Re}\langle T(k)x,U(a)T(k)x\rangle.
$$

[read_correlation](Sparse.lean) expresses this as the expectation
of the reflected tuple joined to the tuple translated by $2k$ in time
and $(a,0,0)$ in space, minus the product of their one-point expectations. No cutoff or
phase average occurs here. Write

$$
r_N=1-\frac{1}{4+2N}, \qquad m_N=-\tfrac12\log r_N.
$$

For each integer $N\ge 0$, **Sparse** asks that

$$
\forall X\;\exists B_X\in\mathbb R\;\exists\text{ arbitrarily large } k\in\mathbb N
\;\exists a\in[-N,N]\quad C_X(k,a)\le B_X r_N^k.
$$

The estimate is one-sided. It allows different subsequences for
different tuples. The bound $N$ and the rate $m_N$ are common.
The zero displacement is allowed. [sparse_iff](Sparse.lean) proves
equivalence to $\|T(t)v\|\le e^{-m_Nt}\|v\|$ for every $t\ge0$ and
every $v\perp\Omega$. Since $r_N\to1$, existence of **one** such
$N$ is equivalent to a positive semigroup gap in this component.

In particular, failure of every positive gap would imply that for
each $N$ there is a **fixed tuple** $X_N$ for which

$$
\forall B\in\mathbb R\;\exists k_0\;\forall k\ge k_0\;\forall |a|\le N
\quad C_{X_N}(k,a)>B r_N^k .
$$

This is [obstruction](Sparse.lean). The tuple can change with $N$.
The phase theorem provides no witness for which alternative holds.

### Why individual tuples suffice

[Bridge](Bridge.lean) takes a joint projection measure for the energy
and the first spatial momentum from the component energy bound. The
coordinate pushforwards of this measure agree with the spectral measures
of the two generators by the one-dimensional uniqueness theorem.
Thus for any state $y$ there is a single finite positive measure $\mu_y$
of total mass $\|y\|^2$, carried by $E\ge |p|$, integrating $e^{-2E}$
to $\|T(1)y\|^2$ and $\cos(ap)$ to
$\operatorname{Re}\langle y,U(a)y\rangle$.

[Cost](Cost.lean) and [Decay](Decay.lean) yield, whenever $|a|\le N$,

$$
\|y\|^2-\operatorname{Re}\langle y,U(a)y\rangle
\le (2+N)(\|y\|^2-\|T(1)y\|^2).
$$

Indeed $1-\cos(ap)$ is bounded by both $2$ and $2NE$.
Multiplying by $1+2E$ gives an upper bound $(2+N)2E$.
Use $(1+2E)e^{-2E}\le1$ and integrate.

Let $D(k)=\|T(k)x\|^2$. If $D(k+1)\ge r_N D(k)$ then
$C_X(k,a)\ge D(k)/2$ throughout the displacement interval.
The sequence $D(k)/r_N^k$ has nonnegative second differences
by [curved](../Excitation/Orbit.lean). Any strictly positive
slope would persist and force linear growth, contradicting
the cofinal upper bound $2B_X$. [Recurrence](Recurrence.lean)
therefore gives $D(k)\le r_N^k D(0)$ for every $k$.

After this step each tuple has a bound at **all** ages. The triangle
inequality now gives a bound with a new constant on each finite
linear combination. The same slope argument removes that constant.
[Approximation](Approximation.lean) gives the span induction and
[TorusRedraw](../TorusRedraw/Transfer.lean) gives the passage from
one step to all times after using density. In the reverse direction
take $a=0$.

## What holds without the missing estimate

For $N>0$ take the mean $A_N=N^{-1}\sum_{j=0}^{N-1}U(j)$,
$B_N=I-A_N-A_N^*$ and let $V_N$ be the kernel of the negative part
of $B_N$. The cutoff $P_N=(B_N)_+$ takes values in $V_N$. It need
not be a projection. All choices use only spatial shifts.

* [Window](Window.lean) and [Mean](Mean.lean) show that $V_N$
  is closed and preserved by every $T(t)$. On $V_N$ the sum of
  the two real mean correlations is at most $\|y\|^2$. The cost
  estimate applied to both signs gives $\|T(1)y\|^2\le r_N\|y\|^2$.
* [Time](Time.lean) extends the estimate to every real time with
  prefactor one. Iterate at integer times, fill in by contractivity,
  then use curvature at time step $t$ to remove the rounding factor.
  Thus $V_N$ is orthogonal to the vacuum for $N>0$.
* [Spatial](Spatial.lean) proves
  $\|x-P_Nx\|^2\le4\,\mathrm{size}(C,X,\|x\|^2)/N$ on each
  centered tuple. The error before taking the positive part
  bounds the error afterwards. For each mean, inverse-square
  clustering controls well separated pairs and Cauchy–Schwarz
  controls nearby pairs. Summability along a line gives the bound.
* [Application](Application.lean) proves convergence on all centered
  positive-time tests. These tests are dense in the vacuum complement
  after centering. A nonzero centered tuple from the construction
  ensures that $V_N$ is nonzero for every sufficiently large $N$.
  No nesting of the spaces is used.

A rate independent of $N$ on arbitrarily large windows would pass to
the whole vacuum complement. The rates proved for the windows are
$m_N\to0$. Substituting these into the density argument would give
only contractivity. This is where a uniform inference fails.

## A common window for arbitrarily many translates

[su2_uniform](Uniform.lean) uses one positive-time tuple $X$ for
each canonical decomposition. There are constants $\delta,K>0$
and an integer threshold such that the following holds for every
larger $N$, every component, every finite $s\subset\mathbb Z$ and
every choice of complex coefficients. Set

$$
v=\sum_{i\in s} c_i U(iN)x,\qquad w=P_N v,\qquad
Q=\sum_{i\in s}|c_i|^2.
$$

[Arrays](Arrays.lean) gives the simultaneous estimates

$$
\|v\|^2\le KQ,\qquad \|v-w\|^2\le\frac{4K}N Q,\qquad
\|w\|^2\ge\delta Q,\qquad
\|T(t)w\|\le e^{-m_N t}\|w\| \quad(t\ge0).
$$

The third bound prevents cancellation after filtering. In particular
the filtered translates are linearly independent since $P_N$ is
linear. Within each component, a **single** invariant space contains
arbitrarily large linearly independent families. All components
share the rate at fixed $N$. The norm bounds and threshold depend on the
chosen decomposition. The assertion is about the filtered sums.
It gives no all-time estimate at that rate on the original sums.

For the lower bound before filtering, the squared norm of $x$ is
a positive continuous function of the component. Compactness gives
a positive minimum. In the Gram estimate the off-diagonal error at
stride $N$ is at most a constant times $Q/N^2$. For the change
under filtering, [Blocks](Blocks.lean) writes $A_Nv$ as a sum over
the disjoint blocks $iN+j$ with $0\le j<N$. Each coefficient
$c_i/N$ occurs $N$ times, so the full-line upper bound gives
$\|A_Nv\|^2\le KQ/N$. The mean commutes with its adjoint because
the translations commute. [Normal](Normal.lean) therefore bounds
the error from the two means together by $4KQ/N$ in squared norm.
Choose the threshold so the error cannot exhaust the lower bound.

## Control case

[Comparison](Comparison.lean) uses the scalar kernel from
[Excitation.Example](../Excitation/Example.lean).
Along the axis it is $K(k,a)=1/((k+1)(k+2)+a^2/4)$.
It obeys the same displacement cost inequality on its diagonal
sequence, and its separated sums pass the earlier one-step test.
Yet for every fixed $N$ and $B$ it eventually exceeds $B r_N^k$
**simultaneously** for all $|a|\le N$. This checks the logical
limitation of those scalar inequalities. It makes no claim that this
kernel is a Wilson limit or a counterexample to the mass gap.

## Reproduce

Use the supplied Lean 4.33.1 runner with Mathlib and the November
construction on the search path. From this directory run

~~~sh
python3 verify.py "$(mktemp -d)/proof"
~~~

The script checks the digest of the [Excitation bundle](../Excitation/bundle.py),
appends the local bodies in order and writes Check.lean and Check.log
outside the checkout. It checks the Lean exit code, version and the
axiom report for every local theorem, rejecting unexpected output.
The permitted reports contain only propext, Classical.choice and
Quot.sound. The build uses the supplied imported libraries.
See the [work log](../../parts/gap--momentum.md) for receipts.

The full field content, axioms and short-distance identification
in the same theory and the other groups in the contract remain open.
