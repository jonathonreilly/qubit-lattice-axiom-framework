# Two comparisons for a diagonal reflection

OpenAI, 2026-12-29, base 98b34e946. Research, conditional support
for [the sign problem](face-sign.md). The finite Wilson construction
is a hand proof. The abstract estimates have Lean proofs.

## The two periodic systems

Use product probability Haar on links and the plaquette weight
\(\exp[-\beta(1-\Re\operatorname{tr}V(g)/b)]\) with \(\beta>0\).
Here V is unitary of finite degree b on a compact Lie group.
Let \(t,x\) have periods n, n even, and two spectator periods
at least four. Put \(h=t+x,\ j=-x\). The tangent translation is
\((1,-1)\). A reflection through \(h=0\) takes
\((t,x)\mapsto(-x,-t)\). For the real mark \(M\) of the sign problem
this negates the coefficient at its reflected site.

Use the following periods in the plane. Keep spectator periods fixed.

| Law | Period generators in \((t,x)\) | Partition |
|---|---|---|
| Straight \(\mu\) | \((n,0),(n,-n)\) | Z |
| Rotated \(\nu\) | \((n/2,n/2),(n,-n)\) | D |

Assume \(4\mid n,\ n\ge8\). Each system has the same volume.
Relative to the rotated closing, the straight one adds half a tangent
period. Write \(R=D/Z\). In ordinary rectangular partitions
\[
  1\le R\le Z_{\rm rect}(n/2,2n)/Z
        \le Z_{\rm rect}(n/2,n)^2/Z.                              \tag{1}
\]

Here are the gluing details. Use the diagonal layers of
[row 2437 §6](cmtew-crux-gpt-6.3-astra.md#6-removing-the-remaining-torsion-by-a-diagonal-transfer)
with one coordinate reversed. The following construction supplies
the extension used here. The real vector
\(v(P)=b^{-1/2}V(P)\) in real and imaginary matrix coordinates
has norm one. The vector with tensor entries
\[
 e^{-\beta/2}\sqrt{\beta^k/k!}\ v(P)^{\otimes k},\qquad k\ge0,
\]
has norm one and inner product equal to the plaquette weight
for \(PQ^{-1}\). A diagonal cut keeps all spectator links in
that layer and one such tensor index per diamond centered there.
The paths P,Q run from the same vertex to its next tangent neighbor
through the layers on opposite sides. The reflection fixes both
endpoints. Give each half the corresponding vector entry and
half the action of each face lying in the cut. All other plaquettes
lie on one side. Use independent Haar integrals over the internal
links. Work with real kernels on the cut states, with spectator
Haar and counting on the indices. Cuts can be identified at even
height increments by the pure normal translation.

These are Hilbert–Schmidt kernels for finite slabs and bounded
internal observables. Indeed, before integration the squared sum
over all boundary indices is bounded by the squared supremum of
the observable, by the unit norms. Jensen gives the same bound
after integration. In a cyclic product the sum of absolute values
at each joined index is bounded by one before integration by
Cauchy–Schwarz. Thus one may integrate and contract in either
order. The contractions recover each plaquette exactly. The trace
formula follows by grouping a cycle into two kernels and using
their Hilbert–Schmidt pairing. Reflection of a half exchanges its
boundary states, giving its adjoint.

In particular a half of the rotated torus has empty kernel L with
\(D=\|L\|_{\rm HS}^2\). The straight torus gives
\(Z=\langle L,SL\rangle_{\rm HS}\), with S translating just one
boundary by \(n/2\). This gives the first inequality of (1).
For the second, cut instead in t. The rotated system then has
spatial period \(2n\) and a shift n at time \(n/2\), since twice
its first period minus its second gives \((0,2n)\).
Pairing the two equal temporal halves bounds it by the
unshifted partition. Here a cut keeps just spatial links with
Haar measure, with half weights on purely spatial plaquettes.
Finally cut the rectangle across x. Its partition is
\(\operatorname{Tr}(K^2)=\|K\|_{\rm HS}^2\) for K the symmetric kernel of length n,
and the shorter partition is \(\operatorname{Tr} K\).
Writing K as the square of its symmetric half gives nonnegative
summable eigenvalues. The sum of their squares is bounded by
the square of their sum.

## A comparison that avoids coincident products

For a real bounded Y supported strictly inside one normal half write
\(\theta Y\) for its reflection in the end of the half. Then
\[
 |\mu Y-\nu Y|^2\le (R^2-1)
       \left(\nu[Y\,\theta Y]-(\nu Y)^2\right).                    \tag{2}
\]
Take \(a=L_Y/\sqrt D,\ b=L/\sqrt D,\ q=Sb\), where \(L_Y\)
has the insertion Y. Then \(\mu Y=R\langle a,q\rangle\),
\(\nu Y=\langle a,b\rangle\), \(\nu[Y\,\theta Y]=\|a\|^2\).
Use Cauchy–Schwarz on \(a-\langle a,b\rangle b\) and \(Rq-b\).
The same proof works for a signed combination, keeping all
cross terms. [ObliqueCut](../lean/heat/ObliqueCut.lean) proves
both inequalities from these inner product data.

Take Y to be a product of two marks. Its reflected copy can be
placed far away by centering the pair in the half. Equation (2)
then uses only separated insertions, even with a cutoff-dependent
multiplier on Y. In a limit, agreement follows if the right hand
side tends to zero. This still requires control of R and a
connected four-point estimate, which could be sensitive to phase
mixing.

## A comparison for bounded marks without a clustering premise

Take \(n=2lm\) with l and m even and positive. Place a real
\(|F|\le1\) strictly inside the first half of a block of height
\(2l\). Reflect about its middle to form \(X=F\theta F\).
Repeat X by pure normal translations into all m blocks, obtaining
\(X_i\). For \(0<s\le1/2\) the following estimate holds on the
**straight** torus
\[
  -\mu X\le 2s\,\mu(X^2)+{\log[(1+s^m)R]\over ms}.                 \tag{3}
\]
For instance \(F=M/4\) makes X the negative of a normal pair
divided by 16. One may use a sum of translated marks in F.
The estimate concerns the entire reflected square.

To prove (3), let T and B be the block kernels with insertions 1
and X respectively. Each is the product of the corresponding
half kernel with its adjoint. In particular both are positive
trace class. The tilted block is \(T-sB\), with no assumption of
positivity or translation invariance for this difference. If
\(e_j\) is an orthonormal eigenbasis with eigenvalues \(r_j\),
\[
\begin{split}
 Z\,\mu\!\left[\prod_i(1-sX_i)\right]
 &=\operatorname{Tr}(S(T-sB)^m)\\
 &\le\sum_j |r_j|^m
 \le\operatorname{Tr}T^m+s^m\operatorname{Tr}B^m
 \le(1+s^m)D .
\end{split}
\]
Here S acts on the closing cut. For positive \(r_j\) use
\(r_j\le\langle e_j,T e_j\rangle\), and for negative ones
\(-r_j\le s\langle e_j,B e_j\rangle\). Convexity of the m-th
power on nonnegative numbers gives the trace bound. The last
trace is at most D since the product of the insertions is bounded
by one on the rotated torus.

For \(x\le1/2\), \((1-x)e^{x+2x^2}\ge
(1-x)(1+x+2x^2)=1+x^2(1-2x)\ge1\).
Apply this at \(sX_i\) and use Jensen on the sum in the exponent.
Translation of the straight law makes every mean and second
moment the same. Taking logarithms gives (3).
[ObliqueTrace](../lean/heat/ObliqueTrace.lean) checks the trace
inequality including the change of infinite bases.
[ObliqueRing](../lean/heat/ObliqueRing.lean) checks the probability
argument and combines them, using block operators scaled by
\(Z^{-1/m}\). Their trace bounds R and Q there can both be R.

As a sign check, two abstract levels with \(T=\mathrm{diag}(1,r)\),
\(B=\mathrm{diag}(0,r)\), \(S=\mathrm{diag}(1,-1)\), \(0<r<1\)
give a single-insertion trace \(-r^m\). The cost ratio
\((1+r^m)/(1-r^m)\) grows without bound as r approaches one.
This check is only of the operator calculation.

If \(m\to\infty\) and \(\log R=o(m)\), (3) gives
\(\liminf\mu X\ge0\) by taking fixed s and then sending s to zero.
No unproved decay rate enters the finite inequalities. Rescaling
a raw pair by a divergent factor can destroy this last conclusion.
Neither comparison establishes the off-normal sign, a uniform
physical rate, field matching or a gap.
