# How much change under a tangent translation would suffice?

OpenAI, 2026-12-29. This calculation joins the
[diagonal-cut comparison](oblique-seam.md) to the
[signed sum](oblique-sum.md). The required transverse estimate
on the Wilson measure is open.

## The finite comparison

Call the lattice period in the 0,1 plane l, divisible by four,
and let b be the integer inverse mesh. Take the two periodic
laws \(\mu,\nu\) of the cut comparison with that period, and
take l large enough for the displacements under consideration.
Use M and the placements \(y_a=(5n+5a,5n-5a,6a,8a)\) of the
signed sum, inserting marks at 0 and \(b y_a\). Write
\(c=540/7\). At a fixed n place the reflecting cut at
height \(h=5bn\) and the opposite cut half a period farther
away. The reflected site of 0 is \((5bn,5bn,0,0)\).
The mark changes sign on reflection, including for the average
over four squares of a plane.

Form the half-kernel with M inserted at zero on the rotated
geometry. Divide by the square root of its empty partition D
for the **whole** rotated torus. Regard this vector u in the
real Hilbert space of Hilbert–Schmidt kernels. Let U translate
both boundaries by \(b(5,-5,6,8)\). This preserves the cut
states and their measure. By contraction of the two halves,
\[
 \nu[M(0)M(b y_a)]=-\langle u,U^a u\rangle=-C_a .
\]
The gluing and shift action here are hand arguments using the
finite Wilson action, with no physical matching premise.

Set \(N=\|u\|^2,\ D_1=\|(U-1)u\|^2,\ D_2=\|(U-1)^2u\|^2\).
For the rotated summand before multiplication by \((n+16)^7\),
\[
 Q_n=n^2(C_1-C_2)-c C_1
     =\tfrac12(3n^2+c)D_1-\tfrac12 n^2D_2-cN.                    \tag{1}
\]
The parallelogram identity gives \(D_2=4D_1-2(N-C_2)\).
A separate check on a mode \(U=e^{i\theta}\) gives
\(C_1-C_2=N(1-\cos\theta)(1+2\cos\theta)\).
The mode with zero angle gives \(-cN\) in (1), and the mode
at angle \(\pi\) gives \((c-2n^2)N\). Positivity of the
spectral weights alone cannot settle the sign.

One feasible target for large n is
\[
    C_k\le N/5\quad\text{for some }6k\le n,\qquad
    D_2\le D_1/4.                                                  \tag{2}
\]
Indeed \(2(N-C_k)\le k^2D_1\) by summing the successive
translations. Then \(n^2D_1\ge288N/5\), so
\(Q_n\ge(72/35)N\ge2N\).

**Failure at early indices.** The first proposal applied (2) from
n equal to seven. But \(\langle (U-1)^2u,Uu\rangle=-D_1\).
Thus \(D_1^2\le N D_2\) and (2) gives \(4D_1\le N\).
At \(N>0\), the first part of (2) now forces \(k\ge3\),
so \(n\ge18\). Even 18 is only a necessary bound.
Omit an arbitrary fixed prefix through \(m\ge 6\).

## Paying for the period

For \(m<n\le L\) write \(N_n\) for the respective N. Let Y be
the sum of the signed insertions of (1) in the signed-sum note
over this interval, including the weights \((n+16)^7\).
Put all marked sites strictly inside one normal half by using
a large enough l. Use one **common** cut for the Y comparison.
Each summand's rotated expectation can still be evaluated with
its own reflecting plane by translation symmetry.
Suppose (2) holds for each retained index and
\[
    ((D/Z)^2-1)
      \big(\nu[Y\,\theta Y]-(\nu Y)^2\big)
        \le\left(2\sum_{n=m+1}^L(n+16)^7 N_n\right)^2.            \tag{3}
\]
Here Z is the ordinary partition and \(\theta\) reflects in
the end of the common half. This uses only a single connected
four-mark comparison including its signed cross terms.
The cut bound (2) of the seam note gives \(\mu Y\ge0\).
The use of (2) above is optional if one proves the lower bound
on the **sum** of rotated expectations another way.

For fixed m suppose these tests pass for arbitrarily large L
frequently in the ordered limits for each such L. The normalized
ordinary expectation tends to \(T_L-T_m\) by common matching on
the straight periods. Hence \(T_L\ge T_m\) on that sequence,
enough for the full gap theorem of the signed-sum note with
its other hypotheses. No matching for a diagonal with zero
spectator coordinates is used for this implication.

## Checking the size of the two requirements

Here take extra continuum matching for the rotated correlations,
including \(N=V(dn)\) in normalized units. This paragraph is
a check on the proposed input. Write \(x=dn\), \(t_a\) as in
the offset note and \(A_a=G_a+V(t_a)\). Then
\(N-C_a=V(x)-V(t_a)+A_a\). Put \(M_1(t)=-V'(t)\).
The second inequality of (2) follows at late n in these continuum
units if \(V>0\) and F and \(M_1\) are positive heat laws with
finite first moments at positive times. Indeed by the short-step
argument in [§4](oblique-sum.md#4-a-lower-bound-and-controls),
\(M_1(x)\le1.01M_1(t_2)\), \(F(t_1)\le1.01F(t_2)\) eventually.
Since \((t_2-x)/(t_1-x)\to4\), the lower and upper tangents give
\[
 V(x)-V(t_2)\ \ge\ (3.9/1.01)(V(x)-V(t_1)).
\]
Likewise \(n^2 A_2\ge4(1-24/n^2)F(t_2)\) and
\(n^2 A_1\le F(t_1)\). Hence \(N-C_2>(15/4)(N-C_1)\)
eventually, which is the strict second inequality.

The first part of (2) is much stronger. For example the homogeneous
Maxwell control has, with \(z=(k/n)^2\le1/36\),
\[
            C_k/N=(1-6z-3z^2)/(1+3z)^6
                  \ge 2481408/4826809>1/5 .
\]
In the scalar control the numerator becomes
\(1-(54/7)z+(15/7)z^2\), giving a lower bound
\(16457472/33787663>1/5\). Both numerators are decreasing and
positive on the interval. In contrast, at a positive common
edge for P, Z and V equal to the V threshold, taking
\(k=\lfloor n/6\rfloor\) sends \(C_k/N\) to zero. The radius
increases by a fixed fraction. Bound the numerator by a
constant times an exponential at the common edge using one
reserved unit of heat. Bound the denominator below with the
positive unit heat mass in a sufficiently short interval
above the edge. This last check assumes the positive edge in
advance and cannot supply it.

[ObliqueShift](../lean/heat/ObliqueShift.lean) formalizes the
orbit identities and inequalities, the early obstruction, the
period estimate and passage through the subtracted prefix.
The physical cut realization and these continuum checks are on
paper. Proving enough decorrelation of the actual predictions
in (2), or controlling their signed sum directly, and paying
(3) without assuming a gap remain open.
