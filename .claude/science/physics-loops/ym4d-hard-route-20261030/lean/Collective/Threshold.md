# A spectral test for correlations on the walls

[The box argument](Boxes.md) keeps a thin spatial set observed
throughout time. This note specifies one signed estimate on that set
which would suffice for the gap of a **given** continuum phase.
It can be imposed on individual generating vectors. The lag tests
do not need uniform control on their whole span. The estimate is
still open. It is equivalent to lower spectral exclusion under the
stated convergence and detection assumptions, so this is a precise
form of a remaining problem.

## Data

Choose a physical time unit $\tau>0$. In one phase suppose the
Hamiltonian H is nonnegative and the spectral measures $\mu_i$
of $\tau H$ in finite-norm vectors $v_i$ detect its spectrum S.
Detection means that an open set misses S exactly when every
$\mu_i$ gives it zero mass. Under the spectral theorem this holds
for a total family. Indeed the spectral projection of an open set
with all these masses zero annihilates every $v_i$, hence is zero
on the closed span by boundedness. The support of the spectral
resolution is the spectrum. Obtaining this Hamiltonian and total
family in the required theory is **an input**.

Set $x=e^{-E}$ for dimensionless energy E. Use

$$
 C_i(k)=\int x^k\,d\mu_i,\qquad
 D_i(k)=C_i(k)-C_i(k+1)=\int x^k(1-x)\,d\mu_i .
$$

Let $f_i(k,j)$ denote real approximating correlations, k the
integer lag and j the refinement index. Require only

$$
 f_i(k,j)-f_i(k+1,j)\longrightarrow D_i(k)
           \quad\text{for each fixed }i,k .                   \tag{L1}
$$

Let $r_i(k,j)$ be other readings with
$|f_i(k,j)-r_i(k,j)|\le e_i(k,j)\to0$ for every fixed i,k.
The initial errors may be arbitrary. Write
$d_i(k,j)=r_i(k,j)-r_i(k+1,j)$. An additive constant in f and r
independent of k can depend on j, even without a finite limit.

## How the walls enter

For the application requiring (B1), write $a_j$ for the spacing,
$n_j$ for the side in sites and $b_j$ for that argument's box
scale $\lfloor\beta_j^{1/80}\rfloor$. For k positive take the
number of steps $t_j(k)=k\lfloor\tau/a_j\rfloor$. Suppose that
vacuum transfer representatives $u_{ij}$ exist for the required
family, with

$$
 f_i(k,j)=\operatorname{Re}\langle u_{ij},P_j^{t_j(k)}u_{ij}\rangle
$$

and (L1) along the **same** sequence. A possible choice is
$r_i(0,j)=f_i(0,j)$ and, at positive k,

$$
 r_i(k,j)=\operatorname{Re}\langle L_{0,j,k}u_{ij},
                                         L_{t_j(k),j,k}u_{ij}\rangle .
$$

Here the two conditional means use the same wall history within
that lag and vanish on the failed event of (B1). Different lags
may use different histories. By the operator bound the error at
positive k is at most

$$
 3n_j^3\|u_{ij}\|^2 \exp(-t_j(k)/(800 b_j^2)) .               \tag{L2}
$$

One must satisfy (B1)'s window hypotheses and have this cost
tend to zero. For example this holds if $\beta_j\to\infty$,
$\beta_j=O(\log(1/a_j))$, the side tends to infinity in physical
units with $n_j$ polynomially bounded in $1/a_j$, and the norms
grow at most polynomially for each i. Indeed every window scale
is then at most a power of $\log(1/a_j)$, and the decay in (L2)
beats every power of $a_j$. For the smallness condition in (B1)
use the same bound on $M r^k$ there, with that formula's k
denoting its window count. These rates alone supply no convergence
of the field correlations. No existence of representatives on
such a sequence is asserted.

## The exact missing tests

Seek a common $m>0$ and put $q=e^{-m}$. The tests on the
predictors are

1. For every i, there are arbitrarily large k such that for every
   $\epsilon>0$ there are arbitrarily large j satisfying
   $d_i(k+1,j)-q d_i(k,j)\le\epsilon$.
2. For one i and one $w>0$ there are arbitrarily large j with
   $d_i(1,j)\ge w$.

The first test takes the cutoff limit at each selected k before
taking k large. One sequence of isolated pairs $(k_j,j)$ with
both indices increasing would not meet it. There is no division
by a vanishing drop. For $M_*=\sup\{t>0:S\cap(0,t)=\varnothing\}$,
the inputs above imply

$$
 S\cap(0,m)=\varnothing,\qquad
 0<m\le M_*\le\log(D_i(0)/D_i(1))<\infty                     \tag{L3}
$$

using the witness in test 2. The physical mass in these conventions
is $M_*/\tau$. The test makes no assertion about the multiplicity
of zero or an atom at the threshold.

## Proof and formal scope

At fixed i,k, (L1) and the vanishing errors imply
$d_i(k,j)\to D_i(k)$. Thus test 1 gives
$D_i(k+1)\le q D_i(k)$ for arbitrarily large k.
For $0\le x\le1$,

$$
 k q^k(1-x)(x-q)_+^2
 \le q(x^{k+1}-q x^k)(1-x)+q^{k+1}.
$$

Indeed for $x\ge q$ use $k q^k(x-q)\le q(x^k-q^k)$
by the tangent inequality. For $x<q$ the product
$(x^k-q^k)(x-q)$ is nonnegative. In either case use
$(q-x)(1-x)\le1$. Integration at a passing lag gives

$$
 k\int(1-x)(x-q)_+^2\,d\mu_i \le q\,\mu_i(\mathbb R).
$$

Along arbitrarily large passing lags the nonnegative integrand
must vanish almost everywhere. Hence $x=1$ or $x\le q$, exactly
$E=0$ or $E\ge m$. Conversely this support condition implies the
ratio inequality for **every** k by integration. Detection now
gives spectral exclusion. For the witness, every admitted t
satisfies $0<w\le D_i(1)\le e^{-t}D_i(0)$, proving the upper
bound. This handles continuous as well as discrete spectrum.

The theorem `Collective.spectrumFromWalls` in
[SpectrumLink.lean](SpectrumLink.lean) combines the bounds via
[WallLimit.lean](WallLimit.lean), [Physical.lean](Physical.lean),
[Threshold.lean](Threshold.lean) and [Lag.lean](Lag.lean).
It checks the conclusion for an abstract set S and a family of
finite positive measures satisfying the displayed assumptions.
Its hypotheses include detection, the convergence and error
inputs and the two tests. See also the distinct
[redraw criterion](../TorusRedraw/Spectrum.lean) for a sandwich
of higher differences in a measure on the unit interval.

I cannot derive the two tests on Wilson walls. In particular an
error tending to zero at each fixed k only identifies the
limiting correlation. It does not compare successive drops.
The vacuum and total family for (L1), their joint Yang–Mills
identification and the short-distance assertions in the
[contract](../../library/cmtev-contract-r8.md) are additional
open inputs.

## Check of the order of limits

Take the abstract measure $e^{-E}\,dE$ on $[0,\infty)$, so that
$C(k)=1/(k+1)$ and $D(k)=1/((k+1)(k+2))$ by direct integration.
Use $r(k,j)=f(k,j)=C(k)$ exactly. The errors vanish and test 2
holds. For every fixed $q<1$ the ratio $(k+1)/(k+3)$ eventually
exceeds q, so test 1 fails, as required by the support. Yet on
**any** diagonal $k_j\to\infty$ the absolute excess
$D(k_j+1)-qD(k_j)$ tends to zero. This is why small absolute
prediction errors at increasing times cannot supply test 1 by
themselves. This measure is only a check of the abstract criterion.
