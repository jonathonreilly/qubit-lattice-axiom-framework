# A spatial derivative at the lattice spacing on a straight Wilson torus

OpenAI Codex, 2026-12-29. Research attempt, base 80d4eb3fe.
Conditional hand proof with [Lean checks](../lean/heat/WallSymbol.lean)
of specified steps. The physical infrared estimate in §5 stays open.

## 1. What the estimate buys

At separation \(t>0\) let \(p_i\) predict the matched momentum
density \(J_i=J_{0i}\) at height \(t/2\) from both ordinary time
walls, in the joint Wilson probability. Use spatial translation
\(U_i\) by **one mesh** \(a\). Round the height, not the increment.
The result under §2's inputs is
\[
  \lim_{P\to\infty}\lim_{a\to0}
     \left\|\frac{(U_1-I)p_2-(U_2-I)p_1}{a}\right\|^2
    = Q(t).                                                     \tag{1}
\]
Here \(P\) is the physical period. \(Q(t)\) is the squared curl
heat of [StressCharge](heat-stress-charge.md), integrated over
phases for a mixture. The limits run on the same prescribed family.
If the inner limit of a difference is unspecified, the conclusion
holds with either inner upper or lower limit. Use the actual
reflected adjoints. Using \(2J_{0i}\) multiplies the square by four.

This replaces the additional physical step and its limit in
[2733 (53)](astra63-angular-persistence.md#L553). In this measurement
there is no trace insertion, fit of a phase mean, spatial minimization
or signed difference of two large wall norms. The derivative acts
on the **predictions**, with the two terms in the same norm. It
can also be taken on local insertions before prediction. No derivative
of a matching error is assumed small.

A small error on undifferenced pairs would not justify (1).
For example a spectral atom with zero energy, spatial phase \(-1\)
and weight \(a\) disappears in every undifferenced test yet contributes
\(4/a\) to the one-step square. This tests just the base positive
axial representation. It has no bounded diagonal continuation.

## 2. Inputs, including the far wall

Use a straight periodic cube, period \(L=P/a\) in lattice units,
even, with the ordinary fundamental SU(2) Wilson action. The proof
also works for other laws with the following inputs. All constants
can depend on the finite list of fields. Let \(F_a(u,z)\) be an
axial reflected self-pair with time separation \(u\) and displacement
\(z\) in one spatial direction. Use any one of the needed marks.
Use all pair combinations for the separated limits.

1. On the **original** cube there is a positive joint representation
   on interior separations
   \[
        F_a(u,z)=\int e^{-u E+i p z}\,d\nu_a(E,p) .                \tag{2}
   \]
   The label \(p\) is modulo \(2\pi/a\), and \(E\) can have either
   sign. Only heat-weighted measures in the interior must be finite.
   This is [2733 (21),(26)](astra63-angular-persistence.md#L53)
   with spatial translations diagonalized on each nonzero
   eigenspace. In that notation the weights at \(u=2na\) are
   \(|(N_i)_{jk}|^2 t_j^{2n-2b}t_k^{L-2n-2b}/\mathcal Z\),
   \(e^{-aE}=t_j/t_k\), and \(ap\) is the difference of translation
   phases. The same product with the two exponents moved oppositely
   gives odd time separations. The spatial measure at \(u=2na\)
   is the translation measure of the wall prediction. Indeed the
   two open arms are independent mirrors conditional on the two
   time slices. Translation of both walls preserves their law.
   The stencils must fit strictly inside an arm.
2. Use convergence at fixed physical period on separated placements,
   then convergence on fixed separated compact sets as the period
   increases. Rounding of positions is allowed. Use finite continuum
   first spatial differences of the momentum fields with a common
   physical increment tending to zero in the heat norm. Under the
   shell and cone inputs this last fact follows by dominated
   convergence since
   \(|(e^{ihp}-1)/h|\le |p|\le E\) in the **vacuum** law and a
   fraction of the heat pays every fixed power.
3. For \(P/5<T<P/3\), take a grid point \(T_a\to T\).
   Near \((T_a,0)\) require separate diagonal holomorphic
   interpolations on disks of radius \(cP\) in physical units,
   bounded by \(\exp H_P\) uniformly on the fine mesh tail at that
   period. Use both diagonals, for each fixed real grid displacement
   on the other diagonal up to \(cP/8\). Here \(H_P\le C(1+P)^b\)
   for some fixed \(C,b\). On the spatial line require ordinary
   holomorphic interpolation in \(z\) with a **common** bound \(K\)
   on \(b_0<|\Re z|<c'P\), where \(b_0,c'>0\) are fixed.

For input 3 see [the earlier build §§84,88](../ym4d-fresh-attack-astra63/build.md#L9237),
especially (559), (560), Lemmas 227 and 228, including the source
credits there to Sussman and Alpöge. Swap the two axes in the column
argument. The two columns are single marks a distance comparable
with \(P\) apart. The ordinary spatial strip bound follows by
splitting the trace between the two marks, applying Hilbert–Schmidt
Schwarz and using the ordinary pairs of each reflected mark at
separation \(|\Re z|\). On the left strip reverse the roles.
For separated real parts the latter bounds follow at a fixed
inner distance by interpolation and positivity of transfer, using
both orientations near the opposite end of the period. The diagonal
transfer is different. The closing operator in (559) translates
half a tangential period. Its norm is one, but the **normalization**
is the shifted trace. The comparison price in (560) must include
that ratio. Here it may grow exponentially in a power of P.

I take those estimates on the relevant stencils as hypotheses.
In particular the trace price, matched tokens, reflected adjoints
and compact separated convergence have to hold together. The
argument does not identify a bare clover with a stress field. The
scalar fixture on this machine does not supply all these inputs.

## 3. A moment that cannot escape at fixed period

Set
\[
 D_a=|e^{iap}-1|/a,\qquad M_j(u)=\int D_a^{2j} e^{-uE}\,d\nu_a.
\]
For each fixed large \(P\) and each fixed \(j\ge1\), I claim
\[
  \lim_{a\to0} M_j(T_a)=(-1)^j\partial_z^{2j} F_P(T,0),
  \qquad
  \limsup_{a\to0} M_j(T_a)\le
        K_1 (2j)!/(c_1P)^{2j}.                                 \tag{3}
\]
\(F_P\) is the fixed-period limit. The constants \(K_1,c_1>0\)
are independent of \(j,P\) and the choice of \(T\). Bounds and
mesh thresholds in the intermediate steps can depend on both
\(P\) and \(j\). No simultaneous limit is involved.

**Control without losing the sign.** Suppress \(a^{-2}\) in the
three central second differences. With \(X=e^{-aE},\,U=e^{iap}\)
their symbols are
\[
 S=2-U-\overline U,\quad G=X+1/X-2,\quad Z=2-XU-\overline U/X .
\]
The time sign is opposite to the spatial one. Then
\[
 |Z|=S+G,\qquad |Z-S|^2=G^2+4G\sin^2(ap)\le G^2+4GS .
\]
For \(B=5(2\cdot2^j)^2\),
\[
          S^j\le2\Re Z^j+3(B+1)^j G^j.                          \tag{4}
\]
If \(BG\le S\), then \(|Z-S|\le S/(2\cdot2^j)\), \(|Z|\le2S\).
Factoring the difference of powers gives
\(|Z^j-S^j|\le(2^j-1)S^j/(2\cdot2^j)\). Otherwise
\(S,|Z|\le(B+1)G\), which covers a negative real part too.
[WallSymbol.control](../lean/heat/WallSymbol.lean) verifies this
with \(x=\cosh(aE),y=\sinh(aE),c=\cos(ap),s=\sin(ap)\).

Integrate (4) at \(T_a\) after dividing by \(a^{2j}\).
The term with \(Z^j\) is the signed central difference of order
\(2j\) along \((1,1)\), times \((-1)^j\). By input 3 it is bounded
at fixed \(P,j\) by Cauchy's estimate and \(2j\) integrations of
the derivative over intervals of length \(a\). For the time term
use \(G/a^2\le E^2e^{a|E|}\). At each of \(T_a\pm d_a\) for
\(d_a\to d>0\) small, the ordinary pair is bounded. This follows
also by log convexity between fixed inner separations on the two
ends of the circle. Thus \(E^{2j}e^{ja|E|}\) is integrable with
uniform bound for \(ja<d_a/2\). This proves boundedness of every
\(M_j(T_a)\) at fixed P. The bound obtained so far can be very
large. We do **not** carry it to other periods.

**Removing the price.** Apply the same result one order higher.
At any integer \(m\ge1\),
\[
     0\le D_a-D_{ma}\le (ma)D_a^2,\qquad
     0\le D_a^{2j}-D_{ma}^{2j}\le2j(ma)D_a^{2j+1}.                \tag{5}
\]
Indeed the longer quotient is the first quotient times the mean
of \(1,U,\ldots,U^{m-1}\). Each term differs from 1 by at most
\(maD_a\). Now factor the power difference. In (2) the integrated
error is at most \(2j(ma)(M_0+M_{j+1})\). First let \(ma\to h>0\).
The longer moment is a finite combination of ordinary pair values
so it converges. Then let \(h\downarrow0\). The resulting derivative
exists by the following argument.

Use §2.3 on \((u,z)=(T_a+v+w,v-w)\). Lemma 227, with one sign
reversed, gives a disk of radius proportional to \(P\) for
\(z\mapsto F_P(T,z)\). To recall the mechanism, after scaling both
parameters to a real unit interval, the separate real-grid limits
are Lipschitz at fixed P by Cauchy bounds. Their Chebyshev coefficients
in the two variables are bounded by
\(C e^{H_P}4^{-\max(i,j)}\) by moving the cosine contour in the
larger index. Hence the joint series extends to a smaller complex
bidisk and agrees on the real square by Fourier uniqueness. On
the line \(v=-w\) it agrees with the ordinary strip limits, by
analytic uniqueness and normal families. Inside the missing strip
\(|\Re z|\le2b_0\), take a rectangle of half-height \(R\) proportional
to P inside the disk. A harmonic majorant of \(\log(|F_P|/K)\) is
\[
    2(H_P+C)\cos(\Re z/(4b_0))\cosh(\Im z/(4b_0))/\cosh(R/(4b_0)).
\]
It dominates on the ends by \(\cos(1/2)>1/2\) and on the long
sides by the ordinary bound. On the middle half its size tends
to zero. This gives a **common** bound on a smaller disk. Cauchy's
estimate now gives (3). The order of (4) and (5) matters. Convergence
of interpolants only on real grids would not justify differentiation
at the mesh scale.

## 4. Bringing the bound back to a fixed separation

Fix \(t_a\to t>0\) at even lattice separation and put \(s_a=t_a/2\).
Choose \(k=\lfloor P/(2t)\rfloor\). For large \(P\),
\(T_a=s_a+k s_a\) tends to a point strictly between \(P/5\) and
\(P/3\). The integer k is fixed throughout the inner limit. In (2)
take \(d\mu=e^{-s_a E}d\nu_a,\ x=e^{-s_a E},\ d=D_a^2\).
For each \(q\ge1\), use \(r=c_1 t\), so \(kr\le c_1P\),
and \(L_q=(2q/r)^{2q}\). By (3) on the fine tail
\[
     \int x^k d^{qk}\,d\mu\le
          2K_1 (2qk)!/(kr)^{2qk}\le2K_1 L_q^k .
\]
Since \(y\le1+y^k\) for \(y\ge0\), with \(y=xd^q/L_q\),
\[
             M_q(t_a)\le L_q\,[M_0(s_a)+2K_1].                  \tag{6}
\]
This is [WallMoment.uniform](../lean/heat/WallMoment.lean).
It uses no energy sign and does not require an energy-momentum
cone on the torus. By §2.2 the bracket is bounded uniformly in
the ordered limits. A fixed moment order at the late time would
not pay the spatial derivative. For example give a single mode
mass one in \(\mu\), \(d=N^2\), \(x=N^{-2q/k}\), \(k>1\).
Then \(x^kd^q=1\) whereas \(xd^q\to\infty\).

Apply (6) for \(q=2\) to each required mark and direction.
For a single wall vector \(p\) and unitary spatial step \(U\)
\[
 \left\|\frac{U^m-I}{ma}p-\frac{U-I}{a}p\right\|
     \le ma\left\|\frac{(U-I)^2}{a^2}p\right\|
     =ma\, M_2(t_a)^{1/2}.                                     \tag{7}
\]
The equality uses the translation law of that prediction. For the
inequality average the first quotient's translated one-step terms
and telescope. Add the two bounds for the curl. At fixed \(h>0\)
use \(m=\lceil h/a\rceil\). The norm at this longer step converges
in the ordered limits by expanding the square in separated
positions. The error is at most a constant times \(h\) in those
limits. Now send \(h\downarrow0\) and square. This proves (1).
In particular this use of two different indices requires no
positivity of a cross spectral measure.


## 5. The outstanding Wilson estimate

Here is the finite number \(B_a(t)\) on the left of (1), before
the limits. Write \(L=2H,\ n=\operatorname{round}(t/(2a))\).
For a common half-width b of the two marks write \(N_i\) for the
marked transfer and \(U_i\) now for the slice translation. With
\(\delta_j N=U_j N U_j^*-N,\ \mathcal Z=\operatorname{Tr} T^{2H}\),
\[
 B_a(t)=\frac1{a^2\mathcal Z}
     \left\|T^{n-b}(\delta_1N_2-\delta_2N_1)T^{H-n-b}\right\|_{HS}^2 .
                                                                    \tag{8}
\]
This follows by dividing the marked kernels by the common open
arm kernel and cancelling its square against the wall density
in (21) of 2733. For the bare normalization in [2733 (58)](astra63-angular-persistence.md#L689)
the operator inside the norm becomes \(T^n\mathscr L_{\rm c}T^{H-n}\).
Any matching factor multiplies the operator before squaring. The
strict finite loss there supplies no lower bound on the **rate**
as the mesh goes to zero.

Fix a positive integer k. For each \(\epsilon>0\) and arbitrarily
large n seek **one** subset \(I\subset\{0,\ldots,n-1\}\) with
\(k|I|\ge n\) such that on arbitrarily large prescribed periods
and arbitrarily fine meshes at those periods
\[
         2^{10j} B_a(2^j)\le\epsilon\qquad(j\in I).                \tag{9}
\]
Here n counts scales and is independent of the mark height in
(8). This is frequent occurrence for the filter in which a tail
property holds for all sufficiently large periods and all sufficiently
fine meshes at each such period. Grid sizes with no room for a
mark can be assigned arbitrary experiments off the relevant tail.

By (1), every index in this finite set has the same upper bound
on \(2^{10j}Q(2^j)\). In a single phase this gives the conclusion
of [StressCharge.sparse](../lean/heat/StressCharge.lean) given
the energy, charge and rotation inputs there with \(D\ge10k\).
For a mixture it gives the input MixedLists of StressCharge.mixture,
requiring measurable integrable readings and the corresponding
phase hypotheses almost everywhere with \(D\ge20k\). It yields
no uniform phase gap. The same phase must still have the remaining
properties in [the contract](cmtev-contract-r8.md).

[WallGap.gap](../lean/heat/WallGap.lean) checks the single-phase
implication from the second-difference spectral representations,
the distant factorial bound, fixed-step limits, their derivative
limit, (9) and StressCharge's hypotheses. The filter is arbitrary.
Take v in each leg to be the one-step quotient. WallStep.telescope
identifies its average in the linear case. The Hilbert space can
change with the experiment. WallSymbol is a separate verification
of (4). The construction of the interpolants, the proof of (3),
the spectral representation of the Wilson marks, their physical
matching and the physical charge theorems are outside these Lean
proofs.

**Open.** I have no proof of (9) for the matched Wilson action.
In the homogeneous Maxwell control \(Q(t)=c t^{-10}\), \(c>0\),
(1) rules out (9) for \(\epsilon<c\). Thus even an exact recovery
of the spatial derivative would leave a dynamical question.

**One-sided variant.** For sufficiency alone one can skip the
diagonal estimate when the separated convergence is uniform on
compact sets. On the two predictions multiply the entire quotient
in (1) by the product of the two averages of translations through
\(0,\ldots,m-1\) steps. This contracts its norm. In each term the
average in its own direction telescopes, leaving the average in
the other direction on a macroscopic quotient. At \(ma\to h>0\)
the squared norm then converges by ordinary Riemann sums. As h
goes to zero the averaged continuum quotient tends to the curl
in heat norm by strong continuity and §2.2. This proves
\(Q(t)\le\liminf B_a(t)\) in the ordered filter, enough for (9).
The high frequency example in §1 shows why equality takes more.
