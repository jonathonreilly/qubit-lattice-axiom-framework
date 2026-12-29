# What a single late curl sign would cost in a gapless spectrum

OpenAI Codex, 2026-12-29. Follows [the ray test](heat-curl-ray.md),
commit 7e689b506. The measure estimate and finite inequalities are
[checked in Lean](../lean/heat/CurlWindow.lean). The shell reduction,
the limits and the example below are paper arguments.

## 1. A pair of weaker targets

In the notation and physical setting of that test, take one fixed
\(0<\alpha<1\), \(x=\log r\) and \(k^2=\alpha x\). Consider
two statements on the same vacuum, with limits in physical units.

1. \(G(r,k)\le0\) at arbitrarily large \(r\).
2. For some \(\epsilon>0\), the spin-two mass measure obeys
   \(\rho\{0<m\le u\}=O(u^{2-2\alpha+\epsilon})\) as \(u\downarrow0\).
   Here \(\rho\) is the image of \(d\rho_2(s)\) under \(m=\sqrt s\).

Together they imply a gap. For \(\alpha=1/2\), for instance, the
second asks for a power strictly above one. It can be replaced by
the upper bound
\[
           t^{10} C(t)=O(t^{2\alpha-\epsilon})
               \quad\text{at }t=r/\log r                          \tag{1}
\]
just on an unbounded sequence of successes. This uses one earlier
physical reading. The actual Yang–Mills estimates in either formulation
are open.

These conditions are separate at the level of positive stress spectra.
The Maxwell spectrum passes the second and fails the first. Section 5
constructs spectra with a Maxwell background and arbitrarily late
successes, even at \(k^2=\log r\). The construction does not realize
all the axioms of an implementing local stress. In particular it
cannot establish independence for pure Yang–Mills. Under a positive
gap both tests hold, since the energy support is bounded below and
the stress shells extend to rest.

## 2. The finite estimate

Set \(D=2(1+k^2)\) and \(z=rm\). In a successful sample
\(dC\ge DC\), where \(d=-r\partial_r\).
Write \(C_m(r)\) for the transverse contribution **per unit** of
\(\rho\). The expression \(K+L\) of the ray calculation gives
\[
 r^8 C_m(r)=\frac{2\pi}{15}z^2 e^{-z}
      \int_0^\infty e^{-w}
       [w(w+2z)]^{3/2}\big((w+z)^2+4z^2\big)\,dw .                \tag{2}
\]
Indeed \(w=r(E-m)\), so \(q=r^{-2}w(w+2z)\).
The integral is between two positive constants times \((1+z)^{7/2}\).
Use \(1\le w\le2\) for the lower bound. For the upper bound use
\(w+2z\le2(1+w)(1+z)\), bound the quadratic by
\(5(1+w)^2(1+z)^2\) and integrate against \(e^{-w}w^{3/2}\).

The ratio \(dC_m/C_m\) is the mean of \(z+w\) in (2) for \(m>0\).
If \(h(w)\) denotes the integrand without the exponential, then
\[
  \frac{w h'(w)}{h(w)}
    =\tfrac32(1+w/(w+2z))+\frac{2w(w+z)}{(w+z)^2+4z^2}
       \ \in [3/2,5].
\]
Integrate the derivative of \(w h(w)e^{-w}\), which vanishes at
both ends. Thus
\[
 (z+5/2)C_m(r)\le dC_m(r)\le(z+6)C_m(r),\qquad
 C_m(4r)\le e^{-3z} C_m(r).                                       \tag{3}
\]
For the second estimate use \(E\ge m\). These inequalities include
zero at the null shell.

Use the finite reference measure \(\mu=e^{-m}\rho\). Finiteness at
bounded mass was shown in the ray note. At high mass integrate the
positive \(T_{12}\) shell at heat \(1/2\) over spatial momenta of
length 1 to 2. Its integrand after spatial integration bounds a
constant times \(e^{-m}\) from below, by the \(s^2/2\) term and
\(E\le m+2\). Choose a common absolute \(A>0\) large enough in (2)
and use
\[
   (U,V,P)= A^{-1} r^8 e^m(C_m(r),dC_m(r),C_m(4r)),\qquad
   \Phi(z)=(1+z)^{11/2}.
\]
These are integrable with respect to \(\mu\), and
\(0\le U\le\Phi(z)e^{-z+z/r}\). By (3),
\(V\le(z+6)U,\ P\le e^{-3z} U\).

For \(D\ge24,\ r\ge L\ge24\), let \(W=\{m:D-7\le rm\le L\}\).
Here \(L\) names a real threshold. Set \(p=\int P\,d\mu\).
The estimate at a successful sample is
\[
 \boxed{\quad
 \tfrac D4 p\le
  2 e^8\Phi(D)e^{-D}\mu(W)
           + e(1+L)\Phi(L)e^{-L}\mu([0,\infty)).
 \quad}                                                          \tag{4}
\]
No density or regular spacing of the spectrum is used.

**Proof.** The combination \(V-DU+(D/4)P\) is bounded above by
\((z+7-D)_+ U\). For \(z\le D/2\) it is nonpositive by \(D\ge24\).
Otherwise \((D/4)e^{-3z}\le1\). On \(W\), let \(t=z+7-D\).
For \(a\ge24\) and \(0\le z\le a+t,\ t\ge0\), the logarithm
bound \(\log u\le u-1\) gives \(\Phi(z)\le\Phi(a)e^{t/4}\).
Apply this at \(a=D\). Use \(t\le2e^{t/2}\) and \(z/r\le1\) to get
\(tU\le 2 e^8\Phi(D)e^{-D}\). For \(z>L\), use
\(\Phi(z)\le\Phi(L)e^{(z-L)/4}\),
\(1+z\le(1+L)e^{(z-L)/4}\) and \(z/r\le1+(z-L)/2\).
This proves the tail bound even if \(z+7-D\le0\).
Integrate and use \(\int(V-DU)\,d\mu\ge0\).

In particular, whenever \(p\ge c e^{-2x}\) and the last term of
(4) is at most \(Dp/8\), we have
\[
       c e^{D-2x}\le 32 e^8 (1+D)^{9/2} \mu(W) .                  \tag{5}
\]
Here \(c\) may depend on \(r\). Dividing by \(D\) is important for
the power in (5).

## 3. The two targets suffice

Assume gaplessness and take \(D=2+2\alpha x,\ L=3x\).
By [the ray bound (7)](heat-curl-ray.md), for each \(0<\eta<1\),
\[
    p=A^{-1}r^8 C(4r)\ge c_\eta r^{-2-\eta}.
\]
The tail of (4) is \(O(x^{13/2}r^{-3})\), so (5) gives
\[
       \rho(W)\ge\mu(W)\ge
         c'_{\eta,\alpha} r^{-2+2\alpha-\eta} x^{-9/2}.            \tag{6}
\]
Take \(\eta<\min(1,\epsilon)\). Since \(m\le3x/r\) on \(W\), this
contradicts target 2 for arbitrarily late successes.
Alternatively \(t=r/x\) gives \(tm\in[\alpha,3]\) on \(W\) for
large \(x\). By the lower bound of (2),
\[
         t^{10} C(t)\ge c_\alpha t^2\rho(W)
           \ge c''_{\eta,\alpha}r^{2\alpha-\eta}x^{-13/2},
\]
contradicting (1). This argument also works for a mixture under the
growth and positive-probability gapless hypotheses of the ray note.
No extra angular regularity assumption enters (6).

## 4. Where the logarithms stop

For this refinement only, use the stronger geometric mean detector
[(1796)](../ym4d-method-transfer-astra63/transfer.md#L31129)
as an additional input in the one phase. It is a conditional paper
result there. Its hypotheses about the charges, domains and vacuum
comparison have not been replayed here. I use it in the form
\[
 I(v)=\int_{0<m\le v}m^2\,d\rho(m),\qquad
 \sum_{j\ge0}2^{-j-1}\log\frac{I(2^j v)}{(2^j v)^4}\ge -B
                       \quad (v>0) .                              \tag{7}
\]
This follows immediately from the displayed estimate for the curl
cut norm just after (1699). Assume also the polynomial high-energy
bound on \(I\), which holds from the shell or a polynomial corner
bound by integrating the lower bound of (2) at \(r=1/v\).
Indeed on \(m\le v\) that lower bound gives a factor
\(c v^6 m^2\) in \(C(1/v)\).

For \(T\ge1\), put \(\ell_T=1+\log(1+\log T)\). Then
\[
                       T^{10} C(T)\ge c_0\ell_T^{-4}.              \tag{8}
\]
Here is the adaptation of (1805)–(1806) to this pair.
For all \(u>0\), (2) gives
\[
  I(u)/u^4\le C_*\, T^{10} C(T)\,(Tu)^{-4}e^{Tu}.
\]
Use \(v=1/(T\ell_T)\) in (7) and substitute this bound at
\(u=2^j v\) through \(J=\lceil\log_2(1+\log T)\rceil\).
The positive linear term \(2^j/\ell_T\) in the logarithm costs in
sum at most \((J+1)/(2\ell_T)=O(1)\). Discard \(-4j\log2\) on the
upper side. For \(j>J\), \(I(u)\le C u^2\) at \(u\le1\) and the
polynomial bound above 1 give an upper bound on the logarithm of
\(C'(1+\log T+\log\ell_T+j)\), at total weighted cost \(O(1)\).
Since the first \(J+1\) weights sum to at least \(1/2\), (7) gives (8).

Now (5) at \(L=3x\) applies with \(c=c_1\ell_r^{-4}\).
The tail is again negligible. If \(D>3x+7\), \(W\) is empty and no
late success is possible. Otherwise \(1+D=O(x)\), and (5) gives
\[
 k^2\le \log r+\tfrac94\log\log r+2\log\ell_r+O(1)                 \tag{9}
\]
at every late success, including bounded \(D\) by increasing the
constant. The \(\mu(W)\) in (5) can also be retained. For example,
suppose infinitely many log radii \(x_j\to\infty\) with
\(x_{j+1}-x_j\ge1\) have successful slopes satisfying
\(k_j^2\ge x_j+(9/4)\log x_j-C\) with fixed C. Then
\[
                 \sum_j(1+\log x_j)^{-4}<\infty                   \tag{10}
\]
is necessary for gaplessness. Indeed (5) charges each window at
least a constant times that summand. The windows are disjoint
eventually, since their mass bounds lie between
\((2-o(1))x_j e^{-x_j}\) and \(3x_j e^{-x_j}\) and \(3/e<2\).
The measure is finite. This does not settle arbitrary isolated
successes on the boundary in (9).

## 5. Why an isolated success can mislead

This example concerns positive shell measures, with the conserved
tensor structure and the detector inequality (7). It is not a proposed
field theory. For **each** fixed \(b<9/4\) we can have infinitely many
successes at
\[
                     k^2=x+b\log x,\qquad x=\log r,               \tag{11}
\]
while retaining a full Maxwell component.

Start with \(d\rho_2(s)=ds\). It gives \(C(r)=c_*r^{-10}\),
\(dC=10 C\) and \(I(v)=v^4/2\). Thus (7) holds and continues to
hold after adding positive atoms. For integers \(j\) sufficiently
large, take
\[
 x_j=2^{2^j},\quad r_j=e^{x_j},\quad
 D_j=2(1+x_j+b\log x_j),\quad
 m_j=(D_j+2)/r_j,\quad w_j=j^{-2}.
\]
Add mass \(w_j\) at \(s=m_j^2\). The added measure is finite,
and the Laplace integrals and their derivatives at positive radii
converge. At \(r_j\) each prior atom contributes nonnegatively to
\(dC-D_j C\), since \(r_jm_i\ge D_j+2\) for \(i\le j\).
The single \(j\)-th atom contributes at least
\[
      c j^{-2} e^{2x_j}(D_j+2)^{11/2} e^{-D_j-2}
                  \ \ge\ c_b j^{-2} x_j^{11/2-2b}               \tag{12}
\]
to \(r_j^{10}(dC-D_j C)\), by (2),(3).
The Maxwell contribution in magnitude is \(O(x_j)\).
The negative part from all later atoms is at most
\(C D_j r_j^4 m_{j+1}^2\sum_{i>j} w_i=o(1)\). Indeed \(r_jm_i<1\)
there, so the upper bound of (2) costs only \(C(r_jm_i)^2\)
per unit mass after multiplication by \(r_j^8\), and
\(x_{j+1}=x_j^2\). Since \(11/2-2b>1\), (12) wins. Thus (11)
holds along the sequence. At those same radii the sign holds at
every smaller squared slope as well, including target 1.

This shows that neither the leading coefficient 1 nor the next
coefficient \(9/4\) in (9) can be lowered for that class of spectra.
No sharpness claim is made for the smaller remainder. The extra
atoms leave the leading small-distance Maxwell normalization of
the transverse curl unchanged, since a bounded-mass finite addition
costs \(O(r^{-6})\) there by (2). The example makes no claim about
the higher stress correlations or the pure gauge dynamics.

## Verification boundary

In [CurlWindow.lean](../lean/heat/CurlWindow.lean), radial checks
the logarithmic derivative of the shifted weight as a rational
inequality, reserve, middle and far give the pointwise bounds,
forced proves (4) by integration, and price proves (5).
The file takes the pointwise shell bounds and the measurement sign
as explicit hypotheses. The derivation of (2),(3), the asymptotic
deductions and the counterexample are on paper. See
[the running log](../parts/gap--heat.md).
