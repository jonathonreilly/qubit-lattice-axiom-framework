# Testing for one massive phase

The question here is whether **one** component of the calibrated SU(2)
smeared plaquette-energy limit has a gap. See [the construction and the
test for all phases](../Excitation/README.md). The estimate giving a
positive gap is still open. The [full problem](../../library/cmtev-contract-r8.md)
also requires the prescribed fields, short-distance predictions and
axioms for each group.

## One phase per test

Write $A_x$ for the components of a canonical decomposition of the
centred functional $\sigma$. Use all finite complex linear combinations
$Z$ of separated positive-time tuples. For a component, write $T_x(t)$
for its time translations and set

$$
D_x(Z,k)=\|T_x(k)(1-T_x(2))[Z]_x\|^2,\qquad
F_x(Z,k)=D_x(Z,k+1)-rD_x(Z,k).
$$

$D$ is the second difference of a reflected correlation with times
$2k,2k+2,2k+4$ in physical units. $F$ uses four times in total.
For $m>0$, put $r=\exp(-2m)$. [Selection](Selection.lean) gives

$$
(\exists x\ \mathrm{HasMassGap}(A_x,m))
\ \longleftrightarrow\
(\forall Z\ \exists x\ F_x(Z,0)\le0).
$$

In particular the phase on the right can be chosen after the coefficients
of the whole linear combination. Testing each basis element in its own
phase would lose information. No quotient by a potentially zero $D_x(Z,0)$
occurs. The fixed-phase implication to a gap uses the simplicity of the
time vacuum and density of the range of $1-T_x(2)$ on its complement.

Suppose the left side fails. Positive initial defects are an open cover
of the compact phase space. [Amplify](Amplify.lean) takes a finite
subcover with tests $Z_i$ and finds a **common** integer $k$ at which
$\sum_i F_x(Z_i,k)>0$ for every $x$. Indeed, writing $d_i(k)=F_x(Z_i,k)/r^k$,
the semigroup square in [Orbit](../Excitation/Orbit.lean) gives increasing
$d_i$. The discrete tangent and secant inequalities give

$$
k\sum_i d_i(0)_+
\le \sum_i rD_x(Z_i,k)/r^k
\le \sum_i rD_x(Z_i,0) + k\sum_i d_i(k).
$$

The first sum of positive parts has positive minimum, and the sum of
initial norms has finite maximum. Take $k$ sufficiently large.

At fixed $k$, [Mixing](Mixing.lean) and [Combine](Combine.lean) replace
the sum by one test, with arbitrarily small loss uniformly over phases.
Translate one summand far out in space. The mixed terms in $D$ are
differences of pairings whose disconnected terms cancel, even when
the component changes with the translation. The inverse-square
constants are common. Repeat this for finitely many summands. Finally
[Shift](Shift.lean) translates the resulting test forward in time by
$k$. Its initial defect is bounded below by some $\delta>0$ everywhere.

A separate way to check the key estimate uses the scalar spectral
measure of $T_x(1)^2$ on the moved vector. The variable $s$ lies in
$[0,1]$ and $d_i(k)$ integrates $(s-r)(s/r)^k$. The positive part
integrates to at least $d_i(0)_+$. On $[0,r]$ the absolute value of
the negative part is at most $r/(k+1)$ since
$(1-u)(1+u+\cdots+u^k)\le1$ for $u=s/r$. This gives the same eventual
strict sign uniformly, including continuous spectrum at $r$.

## A test in the original mixture

[Moments](Moments.lean) forms the four-time word $W$ with
$\mathop{\rm Re} A_x(W)=f(x)=F_x(Z,0)$. Starting with products at
iterated infinite separation in $\sigma$, it computes

$$
M_Z(b,n)=\int(b-f(x))^n\,dA(x).
$$

Here $A$ denotes the decomposition law. The definition of $M_Z$ on
the left uses only $\sigma$. The equality uses the canonical product
identity term by term in a finite expansion. The continuum limit is
taken *before* the iterated separations. No interchange of limits or
uniform estimates on increasing word lengths are assumed.

[Powers](Powers.lean) detects $\min f\le0$ by requiring, for every
$\epsilon>0$ and all sufficiently large real $b$, some integer $p\ge1$
with $M_Z(b,p)>(b-\epsilon)^p$. For large $b$, $b-f$ is nonnegative.
If the minimum is positive, take it as $\epsilon$. Otherwise full
support gives positive weight to $f<\epsilon/2$. Large powers detect
this weight, even if the minimizing set has probability zero.

## What is missing

[Optimum](Optimum.lean) minimizes the squared contraction factor over
the compact set of pairs $(x,q)$ with $0\le q\le1$ satisfying every
one-step inequality. The common excitation ensures $q>0$ at the
minimum. A gap exists in a phase exactly when **$q<1$**. The best
factor is determined by the mixture, since the moment test passes
for all $Z$ precisely at rates $m>0$ with $q\le\exp(-2m)$.

[Uniform](Uniform.lean) carries the result back to the calibrated
Wilson sequence. For every $0<r<q$ one finite test and one $\delta>0$
give $F_x(Z,k)\ge\delta r^k$ simultaneously for every phase and every
$k$. For each fixed $k$, the corresponding finite-torus defect is
eventually larger than $\delta r^k/2$. The cutoff threshold can
depend on $k$. Ruling out these witnesses at a single $r<1$ would
suffice. A power-law upper bound alone permits them. An exceptional
minimizer also need not enjoy properties established only almost
everywhere.

## Verification

Run `python3 verify.py "$(mktemp -d)/proof"` here with the Lean 4.33.1
environment of the [base proof](../Excitation/README.md). This checks
the pinned combined source and all listed theorem dependencies against
the supplied compiled imports. It does not rebuild the imported
construction. The proof log and exact combined source stay in the new
directory. See [the work log](../../parts/gap--infrared.md) for the
verification record and open obligations.
