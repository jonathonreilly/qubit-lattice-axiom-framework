# A signed curl pair measures an energy at one physical radius

OpenAI Codex. 2026-12-29. Research note for review.
The kernel argument is [CurlRay.lean](../lean/heat/CurlRay.lean).
This is a conditional test for the vacuum gap. The Yang–Mills sign
needed to pass the test remains open.

## The measurement

Use a single vacuum and its Euclidean stress \(T\). Use indices
\(0,1,2,3\) and define one real Euclidean label
\[
        F=\partial_0 T_{23}-\partial_2 T_{03}.
\]
For \(r>0\) and slope \(k\), use this **same** label at both points,
with no Wick sign inserted in the following ordinary Euclidean pair,
\[
  G(r,k)=\left\langle F(0) F\left(
                    r\,\frac{e_0+k e_1}{\sqrt{1+k^2}}\right)\right\rangle_c .
\]
Equivalently, permute \(0,1,2,3\) to \(1,2,3,0\). The label becomes
\(\partial_1 T_{30}-\partial_3 T_{10}\), a spatial curl of momentum
density, and the separation is entirely spatial. There is no scalar
improvement term in either curl. A success means \(G(r,k)\le0\).

Two sufficient tests, under the hypotheses below, are as follows.

* At the radii \(2^j,\ 1\le j\le n\), slope 3 succeeds at least
  \(n/2\) times for arbitrarily large \(n\). It is enough to see this
  along a subsequence of initial lists.
* For some fixed \(\eta>0\), there are successes at arbitrarily large
  radii with \(k^2\ge(1+\eta)\log r\). No bound on the ratio of
  successive radii is needed. This version permits the slope to vary.

Lengths here are numerical values in fixed physical units. At slope
3 one can use a rescaled unit so the displacement is \(2^j(1,3,0,0)\).
Neither test concerns separations held fixed in lattice sites.

## Physical hypotheses

Use the positive, conserved, rotation-covariant stress shell formula
[(839)–(840)](../ym4d-method-transfer-astra63/transfer.md#L15506),
with all positive-time heat moments finite, no centered vacuum atom,
and separated derivatives. Use a polynomial high-energy bound for
the pair with derivatives. For the final implication to the physical
Hamiltonian assume the implementing rotations and translations, domain
and corner bounds, local inverse and threshold comparison used in
[AT.1–AT.3](../ym4d-fresh-attack-b-astra63/build.md#L4123).
The exact consequence used is given in (6) below. These are inputs.
I have not supplied the construction or checked those analytic results
from the axioms in Lean. In particular, a positive measure chosen only
to reproduce a tensor pair need not generate translations on other
fields.

## The angular identity

At \(r e_0\) let the pair for \(F\) be \(-B\), and that for
\(F_1=\partial_1 T_{23}-\partial_2 T_{13}\) be \(C\).
Reflection of coordinate 1 kills the cross term. Rotation gives
\((1+k^2)G=k^2 C-B\). Write \(d=-r\partial_r\). I get
\[
              2B=(d-2)C,\qquad
     (1+k^2)G=(1+k^2)C-\tfrac12 dC .                           \tag{1}
\]
In particular the sign measures the mean energy times \(r\) against
\(2(1+k^2)\) whenever \(C>0\). The ray at slope 2 measures the
derivative of \(r^{10} C\) alone.

Here are details of the contraction. On a shell of mass squared \(s\),
write \(q=|\mathbf p|^2,\ E^2=s+q\). In Euclidean coordinates put
\(D_0=-E,\ D_i=i p_i\) for spatial \(i\), and
\(R_{ab}=D_aD_b-s\delta_{ab}\). Each factor of the continued transverse
tensor in (840) has the opposite overall sign from \(R\), which
cancels in the product. Thus use \(R_{ab}R_{cd}\) for spin zero and
\((R_{ac}R_{bd}+R_{ad}R_{bc})/2-R_{ab}R_{cd}/3\) for spin two.
The null tensor is longitudinal. In the insertion
\(D_i T_{23}-D_2 T_{i3}\), \(i=0,1\), the vector
\(w=D_i e_2-D_2 e_i\) obeys \(w^\top D=w^\top e_3=0\).
Hence \(w^\top R e_3=0\). The scalar, null and trace terms vanish,
and the remaining term, accounting for the opposite derivative
at the other end, is
\[
     -\tfrac12(w^\top Rw)R_{33}
               =\tfrac{s}{2}(D_i^2+D_2^2)(D_3^2-s).
\]
Average in \(\mathbf p\) using \(p_i^2\) of mean \(q/3\) and
\(p_i^2p_j^2\) of mean \(q^2/15\) for distinct spatial indices.
The latter follows by averaging a fourth power on the two-sphere
to obtain \(q^2/5\), then expanding \((\sum p_i^2)^2\).

Write brackets for integration in the spin-two measure with
\(e^{-rE}d^3\mathbf p/(2E)\). Put
\[
 K=\langle s q^2/15\rangle,\quad L=\langle s^2 q/3\rangle,
 \quad M=\langle s^3\rangle.
\]
The two contractions are \(C=K+L,\ 2B=4K+3L+M\).
For the ordinary positive, reflected momentum-curl norm \(Q_L\)
of AT, put the time index on the third leg instead. Then the kernel
before the Wick sign is \(-s(p_1^2+p_2^2)q/2\). Hence
\[
                        Q_L=5K\le5C .                           \tag{2}
\]
All three capital letters are nonnegative Laplace transforms.
The radial shell density is \(2\pi\sqrt q\,dE\) for \(E\ge\sqrt s\).
Integrating by parts in \(E\) transfers \(r\) to
\(E q^{5/2}\) for \(K\), and to \(E q^{3/2}\) for \(L\).
The endpoint terms vanish by those powers and the heat. This gives
\(dK=6K+L,\ dL=4L+M\), proving (1). The contractions also give
\[
 dC-\tfrac{23}4 C
 =\tfrac14(K-3L+4M)
 =\left\langle\frac{s}{240}((2q-15s)^2+15s^2)\right\rangle\ge0 . \tag{3}
\]

An independent radial check uses the scalar shell heat kernel \(f(r)\)
at positive separation, satisfying \(f''+3f'/r=s f\).
With \(g=-f'/r,\ h=-g'/r\) the angular moments of \(q/3,q^2/15\)
against a single shell are \(g,h\), by differentiating along one
and two distinct transverse axes. Thus \(r^2 h=sf+4g\),
\(dg=r^2h\) and \(dh=6h+s g\), giving both differentiated identities
without integrating by parts in energy.

## Which lower bound on heat is needed

Use logarithmic coordinates \(x=\log r,\ H(x)=C(e^x)\), with
\(J(x)=\int E e^{-e^x E}d\mu(E)\) on the positive measure for \(C\).
Here \(H\) names the function only. In particular \(dC=e^x J(x)\).
In one fixed phase, for a constant \(A\) and all sufficiently large
integers \(p\), we have
\[
 e^{px} H(x)\le\exp\{A+(p-8)\max(0,x)\}.                         \tag{4}
\]
For \(x\le0\) use the polynomial high-energy bound. For \(x\ge0\),
first restrict to \(s\le1\). This spin-two measure is finite. For
example \(C\)'s parent spatial stress \(T_{12}\) has a positive
spin-two contribution uniformly bounded below after integration
on \(1<|\mathbf p|<2\) at unit heat. The shell factor is
\((p_1^2+s)(p_2^2+s)/2+p_1^2p_2^2/6\). The radial integrand of
\(C\) is bounded by a constant times \(E^7e^{-rE}\), since both
\(s,q\le E^2\). This gives \(C(r)\le C_*r^{-8}\) on that part.
For \(s>1\) reserve half the heat and use \(E\ge1\).
In particular the exponent 8 here does not require an infrared
fixed point.

For clarity, write out the detector assumption. In a gapless phase
the smallness criterion just after (AT.2) must fail at **each**
positive \(R\). That is, for each sufficiently large integer \(D\)
some \(c_D>0\) gives
\[
             R^{10}\sup_{t>0}\frac{Q_L(t)}{(1+R/t)^{2D}}\ge c_D .
                                                                    \tag{5}
\]
This is stronger in form than invoking only the equivalence in
(AT.3). Use (2), take \(R=e^X\), choose one value achieving at least
half the lower bound and replace \(1+R/t\) by \(\max(1,R/t)\).
For odd \(p\) start from the next larger even exponent, decreasing
the exponent after that replacement. Thus for each sufficiently
large integer \(p\) and some real \(a_p\),
\[
 \forall X\ \exists x,\qquad
 e^{-a_p}\le \exp(10X-p\max(0,X-x)) H(x) .                        \tag{6}
\]
(4),(6) are exactly the structure named GaplessCost in the Lean file.

For every \(\delta>0\) these imply
\[
   \exp(-B_\delta-(10+\delta)y)\le H(y)\le\exp(A-8y),\qquad y\ge0.
                                                                    \tag{7}
\]
Choose \(p>10,\ (p-10)\delta\ge20\) large enough for both bounds,
and \(X=(1+\delta/10)y+(A+a_p+1)/(p-10)\).
If the witness in (6) had \(x<y\), its right side by (4) would be
at most \(\exp((10-p)X+A+(p-8)y)\le e^{-a_p-1}\).
Thus \(x\ge y\). Apply monotonicity in (6) to get (7).
No uniform control of constants as \(\delta\) tends to zero is used.

## Arbitrary finite lists

For \(x\le y\), success at \(e^y,k\) implies
\(e^y J(y)\ge 2(1+k^2)H(y)\). Take
\[
                  a=2(1+k^2)(1-e^{x-y}) .
\]
The tangent inequality \(e^u\ge e^a(1+u-a)\) applied to
\(u=(e^y-e^x)E\), integrated against the measure heated at \(e^y\),
gives
\[
              H(x)\ge e^a ((1-a)H(y)+(e^y-e^x)J(y))
                        \ge e^a H(y).                            \tag{8}
\]
On a failure take \(a=0\) by monotonicity. For every finite increasing
list \(0\le x_0\le\cdots\le x_n\) with angles given by \(k_j\) at
the right endpoints, (7) and (8) give the necessary gapless bound
\[
 \sum_{j=1}^n 2(1+k_j^2)(1-e^{x_{j-1}-x_j})
                {\bf1}_{G(e^{x_j},k_j)\le0}
 \le A+B_\delta+(10+\delta)x_n-8x_0 .                             \tag{9}
\]
There is one constant for every list, independent of length, heights
and slopes. One may omit intermediate failures before using (9).

For a single successful measurement use \(x_1=y,\ x_0=y-b\) with
\(b=\log((2+2\delta)/\delta)\), taking \(y\ge b\). Then
\[
                           k^2\le(1+\delta)y+D_\delta .            \tag{10}
\]
Taking \(\delta=\eta/2\) proves the second test. For example the
integer points \((u,v)\) with \(v\to\infty\) and
\(u=\lfloor v/\sqrt{2\log v}\rfloor\) have \(k^2/\log r\to2\).
A subsequence of nonpositive readings there suffices.

## How many missed signs are affordable

For doublings and \(k=3\), the number \(a\) in (8) is exactly 10.
Counting just successes through \(2^n\) gives an upper asymptotic
density of at most \(\log 2\) under (7). But (3) still applies on the
misses. It gives \(H(x)\ge e^{b}H(x+\log 2)\) with
\(b=(57/10)\log 2\). For a check without differentiating the integral,
divide a doubling into 100 equal log intervals of width \(u\).
Since \(0<u<7/1000\),
\[
  (23/4)(1-e^{-u})\ge(23/4)u/(1+u)\ge(57/10)u .
\]
Use (3) in the tangent argument of (8) at each right endpoint.

If there are at least \(n/2\) successes then
\(H(0)\ge \exp(n(10+b)/2)H(n\log2)\).
Taking \(\delta=1/100\) in (7) shows this is impossible for arbitrarily
large \(n\), since
\[
 (10+b)/2-(10+1/100)\log 2
       = 5-(716/100)\log 2 >1/100 .
\]
The last bound uses \(\log 2<695/1000\), obtained by raising
\(1+695/256000\) to power 256. This proves the first test.

## Checks and limits

* **Maxwell.** The homogeneous spin-two measure proportional to \(ds\)
  has \(C(r)=c r^{-10}\) with \(c>0\) by scaling. Then
  \((1+k^2)G=(k^2-4)C\). Slope 2 itself would give a false test
  if zero counted as a success there. Both tests above reject Maxwell.
  Adding scalar weight cannot change the answer.
* **Gap.** With a positive gap \(m\), \(e^y J(y)\ge m e^y H(y)\).
  Thus for any fixed slope, or for \(k^2=O(\log r)\), the sign is
  eventually nonpositive. These are necessary as well as sufficient
  tests under the inputs in one phase.
* **Lattice meaning.** In a continuum realization with separated stress
  pair convergence, one can read the derivatives by ordinary centered
  differences on the two insertions. Keep the difference width fixed
  and physically smaller than \(r/4\), take the prescribed limits at
  these separated points, then send the width to zero. For one direction
  the difference is the pair of evaluations at shifts \(\pm h\) with
  coefficients \(\pm1/(2h)\). Each end of the curl is a signed sum
  of four evaluations. Any finite list uses finitely many such pairs
  at each width. An arbitrary fixed one-link difference at a changing
  cutoff is outside this deduction. At zero correlation the sign must
  be taken after the limits. The result assumes a matching stress label
  and says nothing about an unmatched plaquette operator.

## What an average over phases can determine

Suppose the centered positive stress shell pair is integrated over
a probability space of phases. Assume the mixed law has finite heat
moments and the same separated tensor representation. Suppose the
detector implication (5) and the separate growth hypotheses hold in
each qualifying gapless phase, with constants allowed to vary. Use
measurable phase readings at every integer log radius. The mixed
law has the upper bound of (7) directly from the shell estimate,
without a common short-distance constant.

If gapless phases have positive probability, fix \(\delta>0\).
For each integer \(n\ge0\) consider the set where simultaneously
\[
               H_\omega(j)\ge e^{-n-(10+\delta)j}
                            \quad(j=0,1,2,\ldots).
\]
The countable union covers all such gapless phases by (7). Thus for
one \(n\) the set has probability \(p>0\). The integral at \(j\)
is at least \(p e^{-n-(10+\delta)j}\), since all other readings
are nonnegative. Round any \(y\ge0\) **up** to the next integer
and use monotonicity to obtain the lower bound of (7) with constant
\(n+10+\delta-\log p\). This transfers (9) and both tests to the
mixed law, with a conclusion of a gap almost everywhere. This does
not select a prescribed vacuum and gives no common gap size. The
other Yang–Mills requirements must still hold in a phase to which
the conclusion applies.

The actual missing estimate is a sign count or an unbounded sequence
of hits for this Yang–Mills stress in a qualifying phase. Positivity of
the two shell measures alone allows the Maxwell control. No deduction
of either physical test from the Wilson law is available here.

## Lean boundary

The Lean development integrates the supporting line on an arbitrary
positive measure with the displayed heat and first-moment hypotheses.
It proves (7)–(10) from the exact envelope assumptions (4),(6), with
x the logarithmic coordinate. It also proves the contraction algebra,
the nonnegative shell polynomial in (3), the bound for missed signs
from the integrated version of (3), the half-frequency contradiction
and the transfer of (7) to a probability mixture.
The stress representation, the derivative calculation and the implication
from a gapless theory to the detector are paper steps or inputs. No
axiom asserts any of them in the Lean file. See [the verification log](../parts/gap--heat.md).
