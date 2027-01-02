# One sign (row 2735, end)

gpt-6.3-astra, max, five sessions, ended 29 December 2026 at 14:57 UTC. Written by the author, NOT CHECKED by another model, Lean drafts not run. Summary, sections 53 to 64 and the result line. Whole file: library/astra63-one-sign-full.md.gz.

# The sign at one angle · 2735

**Expert prompt · Jürg Fröhlich, my reconstruction.** Start with the exact spectral cone of the stress tensor. Find which part of it the proposed sign excludes, then seek a Wilson identity that excludes that part independently. Reflection positivity admits light. Angular monotonicity locates a zero but may leave its motion free. Keep the signs in the two marked transfer kernels and try to break the resulting estimate with sparse light states.

## Current summary

**ARGUED · Decision after five sessions.** Keep the Jaffe–Witten target including the field and ultraviolet requirements. I find no defect in it. The useful question is whether the *relative derivative of two ends of one Wilson history*, (183), stays above its full photon cost. A strict interaction signal by itself is too weak. No account, purchase or owner action needed.

**PROVED on paper under the stated hypotheses · Original question.** [One-sign §2](drafts/push/one-sign.md) holds in one vacuum with the stated implementing stress, spectral and vacuum threshold assumptions. At \(3:2\) the answer is \((25P-144V)/169\). Section 1 supplies the interpolation for integer sampling. The implication from the mixture gives gaps almost everywhere. The angular result alone does not verify the vacuum threshold theorem or its energy bounds. The original eventual sign on the physical trajectory is **open**. The small-coupling-parameter calculation at (67)–(70), pending a check of (22), is at small Wilson \(\beta\).

**PROVED conditionally · Main new test, §§53–63.** Use ordinary SU(2) plaquette costs with diagonal rows \(B=(4,-9,0,5), C=(13,-13,5,-5)\). The two measurements in (215) use the **same** signed weights of (173) in a fixed physical box. \(B_m\) is on the \(3:2\) ray and is strictly negative. \(A_m\) is on a parallel translate by one fixed perpendicular distance. They require no relative calibration. For every sufficiently large integer m, on the late ordered Wilson tails,
\[
                 6m(A_m-B_m)+25B_m>0 .
\]
The first **unproved** comparison is
\[
                 4m(A_m-B_m)+19B_m\ge0
\]
on all sufficiently large orders at one fixed physical width. This suffices with VT. A common gap gives eventual strict success. Full Maxwell passes the first and fails the second. Put the two force sums (160) at one end of the difference as in §62 and even the first sign fails for a linear photon while both Wilson conclusions persist. In either version these are cross pairs, not a proof for the original autocorrelation.

The underlying mixed response is linear in the Wilson spatial derivative. The Laplace transform and the positive primitive (196) put the photon threshold at \(11.34<\Lambda<11.36\). An excess \(1/\log(2m)\) over it suffices. The summability boundary is sharp for the inference from full pairs of mixtures (§59). For the unmodified X trial of §52 one can replace 108 by \(5\Lambda/7\) with **no** margin using the extra curl charge input (§61). The single spatial slip works even though high momenta can give either sign (§57).

**PROVED with a finite arithmetic certificate · Limit of this route.** The scaled mixed response for the changed row is at least 10.01 in lower limit. A single positive shell law with the Maxwell leading pair and prescribed trace amplitude has lower limit below 10.03 (§63). This example has no claimed Wilson realization. The local force insertion (210) pays 4 times the even reading and minus twice the odd one. Fixed changes of stencil can alter these shares arbitrarily while preserving the physical reading (§58). A change of units on actual Wilson cubes keeps the local signs but loses the needed excess (§60).

**Other usable results.** For a common gap without VT use §49 and §37.2. With the translation Ward input of [2714 Theorem B](drafts/push/2714.md#L129), one fixed physical offset in (177) and nonnegative signs for arbitrarily large N give a gap at least \(9/(5\sqrt{13}\ell)\). This too is conditional. The force replacements, including the loss of every fixed number of initial layers, are §§43–44.

**FAILED · No mass gap proved.** The new signs depend on the comparison inputs in §§32–34,44 and the November family. No construction audit or Lean verification here. The [source manifest](work/sources.sha256), calculations and stopping decision are recorded in §64. The record was left untouched.

## 53. The actual derivative in the proposed experiment

**ARGUED · Fifth session.** The Clay target still looks appropriate. Keep the original test of §1, with the interpolation there when n is integer. A nonnegative sign on the mixture has a weaker conclusion than a common gap. The conditions on VT, in particular its energy bound, cannot merely be inferred from the existence statement. I use [2730 §§2–3](drafts/push/2730.md), [the extra assumptions in VT §3.1 and its Corollary 3](record/library/opus56-free-e.md#L132) and the shell formula of §2 as conditional inputs as specified below. The later index mentions 2745 but that file is absent here. No reliance on its summary. For Wilson comparisons I assume the separated matching in §§34,44, including its stated common calibrations and orders of limits. No claim of checking the construction. The point of returning to §52 is to see if the averaged derivative itself has a sign on the **running** law, with its cost on that same law.

**PROVED · Finite identity.** Keep the fundamental SU(2) Wilson action, the two walls and the positive transfer of §51. Let \(T=BKB\), with \(B=\exp(-\beta S_{\rm sp}/2)\) the half weight of the spatial plaquettes and K the product temporal convolution with gauge averaging. Put \(Z_{\rm tor}=\operatorname{Tr}T^{2H}\). The proposed odd mark is (158), without a factor of \(\beta\). The two faces share the **same signed** link c. Thus one cannot use the independent two clover averages of [2733 (29)](drafts/push/2733.md#L165) unchanged in [(58) there](drafts/push/2733.md#L675).

Use \(j=2\), let c run over \(\pm1,\pm3\), let \(\partial_c^v\) differentiate the oriented link starting at the marked site by left multiplication with generator v, and sum v over unit imaginary quaternion basis elements. On one spatial slice set
\[
 D=\tfrac18\sum_{c,v} (E_{j,c}-E_{-j,c})^v\partial_c^v,\qquad
 L_D=D-D^*=2D+\operatorname{div}D .
\]
Here and below all spatial half weights stay in T. These scalar differential operators preserve gauge invariance since the generator and the coefficient rotate together. For \(M=M^E_{0j}\) one has the two-step marked kernel and prediction numerator
\[
 N_M=\beta^{-1}T L_D T,\qquad
 A_M(t)=\beta^{-1}T^t L_D T^{H-t}.                              \tag{182}
\]
Indeed \(\partial_c^v\) at the initial slice differentiates the last inverse link of the outgoing \(0,c\) face, giving \(\beta E_{0,c}^v\) times the weight, including for negative c by inversion. Thus the outgoing mark gives \(\beta^{-1}(D-D\log B)T\), with \(D\log B\) a real multiplier. The incoming one is its negative adjoint. Summing with the other step unmarked proves (182). All differentiations are on smooth kernels at finite cutoff. In particular
\[
 \operatorname{div}D=-\tfrac38\sum_c
                   \big(\operatorname{Re}P(j,c)-\operatorname{Re}P(-j,c)\big)
\]
by \(\operatorname{Im}_v(-P v)=-\operatorname{Re}P\). Omitting this term when writing \(L_D\) as a derivative would fail already at a fixed lattice.

Here is the promised integral, with the filter applied **before** taking any norms. For a real pulse with weights \(c_i\) at integer heights \(t_i\) let
\[
 X=J_{00}-J_{22},\quad O=2J_{02},\quad F=D^Y_{(1,0,-1,0)},\qquad
 R_h=\sum_{i,k} c_i c_k\,
       T^{t_i+t_k-l}N_{\tau_h F}T^{2H-t_i-t_k-l}.
\]
Use \(Y=R(L)-R(K)\) in (160), \(l\) a common slab radius containing the mark, and \(N\) its full \(2l\)-step kernel. Take \(l<t_i<H-l\) and large enough spatial periods. Here \(\tau_h\) moves a mark along the positive j axis by h sites. Let \(p_h=(1-\tau_h)\Pi g\,\zeta F,\ o=\Pi g\,\omega M\), writing g for the pulse. Then
\[
 \boxed{\displaystyle
  \langle p_h,o\rangle
  =\frac{\zeta\omega}{\beta Z_{\rm tor}}\int
            [(D_1-D_2)R_h](u,u)\,du .}                          \tag{183}
\]
The denominator for comparison is exactly
\[
 \|o\|^2=\frac{\omega^2}{\beta^2 Z_{\rm tor}}
       \left\|\sum_i c_i T^{t_i}L_D T^{H-t_i}\right\|_{\rm HS}^2. \tag{184}
\]
To see the sign, reflect the odd mark. Its minus cancels the minus on the translate. The unshifted term vanishes by spatial reflection. Glue the two open arms, canceling the two factors of \(T^H(u,v)\) in the law of the walls as in §51. Cyclicity gives \(\operatorname{Tr}(L_D R_h)\) in (183), or the same integral by differentiating a positive-length kernel. On the diagonal the integral of \( (D_1+D_2+\operatorname{div}D)R_h\) vanishes by product Haar integration by parts. This gives the stated difference. In particular the derivative is a relative motion of the two ends of the **same open history**. Moving them together would give an entirely different answer.

**PROVED · Alternative reading with positive conditional weights.** For each summand let \(m_h(u,v)\) be the conditional expectation of the indicated F in an open history of length \(2H\) with spatial boundary values \(u,v\). Its kernel is \(T^{2H}(u,v)m_h(u,v)\). Symmetry makes the relative derivative of \(T^{2H}\) vanish on the diagonal. Hence (183) is also an average of relative derivatives of these conditional expectations with respect to the ordinary one-slice probability \(T^{2H}(u,u)du/Z_{\rm tor}\). There is no integration against the reciprocal of a small boundary density. By (156) the replacements with K zero can be made with the boundary values fixed, up to (157) for the value. We do **not** differentiate that error estimate. In the integrated expression use (182) or the reflected pairing and (161). For the pulse of §47 at K zero, (181) and Cauchy–Schwarz bound the absolute error in (183) by the right side of (181) times \(\|o\|\), with the same height condition. No estimate of the relative derivative for an individual boundary configuration has been used.


## 54. A signed test with no cancellation between momentum shells

**PROVED under §§2,44.** For (183) take all limits at fixed finite pulse, first with fixed h in physical units. Write the limiting denominator as
\(I[g]=\int |f(E)|^2d\sigma(E)\), where \(f(E)=\sum c_i e^{-t_iE}\) and \(d\sigma\) is the V measure of §46. Rotate the odd component to 02 as in §52. The mixed numerator for a single pair of total time r is exactly
\[
 C_X(r,h)=\frac{2rh(r^2-h^2)}{(r^2+h^2)^2}
                   (P+V)(\sqrt{r^2+h^2}).                         \tag{185}
\]
Indeed on rotating onto the time axis the mixed entry of the rotated matrix \(\operatorname{diag}(P,-V)\) is \(\sin(2\theta)\cos(2\theta)(P+V)\). This checks the sign of the cut in (183). A sum with both signs of \(c_i c_k\) cannot be estimated directly from the positivity in (185) for \(0<h<2a\).

The following change gives more than that estimate. In addition to X use the option
\[
         D_*=X+2(J_{11}-J_{22})=J_{00}+2J_{11}-3J_{22}.
\]
In (183) this changes just the row in F. Use \(G=X\) or \(D_*\) to specify that row. Define
\[
 \begin{split}
 L_a^G[g]&=2\int_0^a(1-h/a)\lim_{\rm ordered}
                     \langle p_h^G,o\rangle\,\frac{dh}{h},\\
 \mathcal R_a^G[g]&=L_a^G[g]/I[g].
 \end{split}                                                       \tag{186}
\]
A version using only finite torus operations is given below. The factor 2 gives unit slope for the spatial multiplier at zero. The whole filter still lies in a **fixed physical box** when \(a\le t_i\le2a\).

Use \(q=E^2-s,\ p=p_2=\sqrt q\,z\) with z uniform on \([-1,1]\). After averaging the remaining spatial circle, the spectral kernels of \(C_G(r,h)\), without the common \(2\pi\sqrt q\,e^{-rE}dE\,d\rho_j(s)\), are
\[
  2 E p\sin(hp)\,B_j^G,\qquad
 \begin{array}{c|cc}
       &0&2\\ \hline
 X     &E^2+p^2&\tfrac23(E^2+p^2)\\
 D_*   &s+4p^2&\tfrac83(s+p^2).
 \end{array}                                                       \tag{187}
\]
Indeed the real Wick matrices in §2 for the even and odd insertions are respectively \({\rm diag}(1,-u,1+u,0)\) and the symmetric 02 entry with both coefficients 1, with \(u=0,2\). The first contraction with R is \(A=E^2+(1+u)p^2-u p_1^2\). The trace in the crossed spin-two contraction is \(2Ep(A+us)\), before subtracting \(2Ep A/3\). Use \(\mathbf E(p_1^2\mid p)=(q-p^2)/2\) and the odd Wick factor, equivalently fixing the overall sign with (185). This gives (187). In particular the coefficient 2 in \(D_*\) is the largest nonnegative u for which the scalar column stays nonnegative all the way to \(s=p=0\) for fixed \(q>0\).

For (186) replace \(\sin(hp)\) in (187) by
\[
 b(ap)=2\int_0^1(1-w)\sin(wap)\,\frac{dw}{w},\quad
 b'(y)=2(1-\cos y)/y^2,\quad b(0)=0.                              \tag{188}
\]
The derivative at zero is defined by continuity. This odd function is strictly increasing. It is bounded by \(\pi\) in modulus, for instance by the integral of its derivative using the elementary Dirichlet integral (or use 5 by splitting at 1). For \(y\ge0\),
\[
       \tfrac{35}{36}\min(y,1)\le b(y)\le y,\qquad
              0\le y-b(y)\le y^3/36.
\]
These follow by integrating the cosine remainder and using monotonicity. Heat at the smallest total time justifies all the integrations and replacements. A pulse now gives **the same nonnegative factor \(|f|^2\) everywhere**. This establishes positivity after averaging the Wilson relative derivative itself, with no absolute values inside (183).

Let \(R_a^G(E,s,j)\) denote the resulting angular average divided by the corresponding V row of §2 at \(q>0\). Then \(\mathcal R_a^G[g]\) is its average with weight \(|f|^2d\sigma/I[g]\), retaining shell labels. For the linear multiplier \(ap\) the ratios divided by \(aE\) are
\[
 \begin{array}{c|cc}
       &0&2\\ \hline
 X     &(\tfrac12s+\tfrac45q)/(s+q)&
              (s+\tfrac85q)/(5s+2q)\\
 D_*   &(\tfrac12s+\tfrac65q)/(s+q)&
              (4s+\tfrac{12}5 q)/(5s+2q).
 \end{array}                                                       \tag{189}
\]
Just use \(\mathbf E z^2=1/3,\ \mathbf E z^4=1/5\). Write
\((l_X,h_X)=(1/5,4/5)\), \((l_*,h_*)=(1/2,6/5)\). For either row,
\[
  \boxed{\quad
  l_G\min(a\sqrt s,35/36)\le R_a^G\le h_G aE,\qquad
  R_a^G\ge\tfrac{35}{36}l_G\min(aE,1).
  \quad}                                                          \tag{190}
\]
For the energy lower bound multiply the linear one by \((35/36)\min(1,1/(a\sqrt q))\). This also suffices for the mass bound when \(a\sqrt q\ge1\). Otherwise put \(v=a^2q,\ d=\min(a\sqrt s,35/36)\). Use \((1-v/36)\sqrt{d^2+v}\ge d\) by squaring and \(d^2+v\le2\). The response is strictly increasing in the width for every nonzero pulse with fixed times, by (187)–(188) on \(q>0\). In particular its width dependence cannot be obtained by simply evaluating a single Fourier sine.

**PROVED · What fraction is paid.** At every \(a>0\), on the ordinary running law, with arbitrary real pulses of n terms in \([a,2a]\),
\[
       \mathcal R_a^X[g]>\frac{1}{22n},\qquad
       \mathcal R_a^{D_*}[g]>\frac{1}{9n}.                        \tag{191}
\]
Indeed §46.2 gives an average of \(\min(aE,1)\) at least \((1-e^{-4n})/(4n)\). Use (190) and \(e^4>30\). For any positive lower bound independent of n on either response at a fixed a, the common edge is positive. More precisely
\[
 l_G\min(a\mu,35/36)\le\inf_g\mathcal R_a^G[g]\le h_G a\mu.
\]
The upper bound follows by approximating indicators just above the edge as in §46.2 with measure \((1+aE)d\sigma\). Conversely (190) gives the lower bound. The implication to a common Hamiltonian gap uses §37.2. For the free photon with the **force** row the responses vanish, including for (186) by taking the limits in the displayed order and §45.2. For the full photon predictions they are positive. This distinction will matter in setting the threshold.

### 54.1. A bounded lattice operation for (186)

**PROVED.** One can keep every shift down to one site, without a logarithmic amplification. For inverse mesh d use \(N=\lfloor ad\rfloor\) and on the even prediction replace the slip by
\[
             \sum_{k=1}^N(1-k/N)(\tau_{-k}-\tau_k)/k .             \tag{192}
\]
Spatial reflection in the pairing gives exactly twice the one-sided numerator at each k. The norm of (192) is at most \(\pi\) on the whole torus. Indeed its multiplier apart from \(-i\) is \(2\sum(1-k/N)\sin(k\theta)/k\). It is the convolution of \(\pi-\theta\) on \(0<\theta<2\pi\), periodically extended, with the probability kernel \(N^{-1}|\sum_{j=0}^{N-1} e^{ij\theta}|^2\) in normalized circle measure, by direct Fourier integration. At \(\theta=p/d\) it tends to (188) locally uniformly by Riemann sums. In particular (181) for the difference of implementations at K zero now needs at most \(\pi\) times the **single-mark** error, with no harmonic sum and no one-norm of the pulse.

Here is the limit justification at the singular end. The time-wall prediction has a positive scalar measure on \([-\pi d,\pi d)\) for translations along 2, by the finite Fourier decomposition of the unitary translation. Its transform on grid shifts gives the reflected pair. Use (161) to replace the force prediction in norm at the finitely many heights. For E marks, separated convergence gives the limiting transforms at every fixed physical shift with rounding, including zero, in ordered limits. For tightness average their real parts over \([-b,b]\) in physical units and subtract from the total mass. The average may use the rounded translates by bounded convergence along successive cutoffs with the compact separated convergence of §34, or the uniform compact estimates there. With \(M=\lfloor bd\rfloor\) the uniform grid average multiplier has modulus bounded by \(\pi d/((2M+1)|p|)\) away from zero by summing the geometric series. Thus above \(2\pi/b\) the mass is at most twice the loss, arbitrarily small for small b by continuity at zero. This is the one-coordinate form of [2733 §10.2](drafts/push/2733.md#L637). Polarization or Cauchy–Schwarz gives the same tail control in total variation for the cross measure. Tightness and the transforms give weak convergence by Fourier uniqueness, with rounding harmless on compacts. Boundedness and local uniform convergence of the multiplier now give exactly (186). This reasoning never divides a pointwise matching error by the lattice spacing. For a free force prediction use its vanishing reflected norm and the norm bound of (192).


## 55. The photon threshold, with no spare constant

**PROVED under the indicated hypotheses.** Use the \(D_*\) row of (186) on the unselected law and exactly (173), now for **all integers** \(m\ge2\). Put
\[
 F(z)=\left(\frac{\sin\sqrt{z/16}}{\sqrt{z/16}}\right)^{64},\quad
 M_j=\int_0^\infty z^{j-1}F(z)\,dz,\quad
 \Lambda=M_9/M_8 .
\]
F now denotes this function only. Define the following single sign, with a fixed physical a, using the numerator (183) with (192) and the cost (184):
\[
 \boxed{\qquad m L_a^{D_*}[g_m]-(\Lambda+\eta_m) I[g_m]\ \ge0 .\qquad} \tag{193}
\]
The two calibrations can again be replaced by the single reference ratio of §39.2 applied to (158), or measured in the unsigned common square units there. Products are real. Reference measurements need be made only once per cutoff. The calibration does not use a long-distance fit. For example choose \(\eta_m=1/\log(2m)\).

* If (193) holds for every sufficiently large integer m with any bounded nonincreasing \(\eta_m\ge0\) such that \(\sum_m\eta_m/m=\infty\), there is a gap, in a single vacuum for its continuum readings or almost everywhere for the mixture, using VT. As in §49, actual nonnegative signs arbitrarily late in the ordered cutoffs at each such m suffice.
* A common gap implies eventual strict signs even with any bounded extra margin, by (190). The photon **force** experiment gives zero numerator. Even **full** Maxwell predictions have \(m\mathcal R_a^{D_*}[g_m]\to\Lambda\). They fail (193) for the displayed choice. The same limiting threshold holds for the full scale-invariant scalar channel of dimension four.
* At **every** fixed a the following unconditional estimate holds under the matching and spectral inputs, without VT:
\[
   \liminf_{m\to\infty}m\mathcal R_a^{D_*}[g_m]\ \ge\
                     \tfrac12 M_7/M_6.                            \tag{194}
\]
This improves the \(1/9n\) estimate on the chosen pulses. In particular the two explicit constants to compare here are within a factor of three, as shown below. It is essential that the forces recover some of the odd cost for this result. An assertion about the norm of the even mark alone would not give it.

The proof of sufficiency is sensitive to the row and filter. In particular replacing a signed pulse by a point mass at its nominal energy would not prove the stated coefficient. Here are details.

### 55.1. A positive primitive for precisely the required coefficient

**PROVED.** Write \(v(E)dE=d\sigma(E),\ w(E)dE=d\sigma_W(E)\) for V and W of [2730 (8)](drafts/push/2730.md#L108). The shell table gives
\[
              v/5\le w\le 2v/5 .
\]
Use \(C(r)=\partial_h C_{D_*}(r,0)=\int e^{-rE}c(E)dE\). Rotation gives
\[
 C(r)=\frac{2}{r}(P+Z+2V)=\frac{2}{r}\{(d-8)W+4V\}.
\]
Indeed the derivative with \(J_{11}-J_{22}\) in place of X gives \((Z+V)/r\). The linear turn of this label contributes V from the odd pair, while the linear turn of the odd label contributes twice its even pairing \(Z/2\). Equivalently use (187) and integrate by parts on each shell. Consequently
\[
         c(E)=2Ew(E)+8\int_0^E (v(u)-2w(u))\,du.                \tag{195}
\]
To see this just take Laplace transforms and use multiplication by \(1/r\) for the primitive. This formula needs no differentiability of the mass law. In particular both terms on the right are positive measures. Also \(E v/2\le c\le 6E v/5\) by (189).

Use t with units of length. Set
\[
 J(t)=\int F(tE)v(E)dE,\qquad
 D(t)=\int F(tE)[t c(E)-\Lambda v(E)]dE,\quad
 K_j(x)=\int_0^x z^{j-1}F(z)dz,\quad B(x)=\int_x^\infty F(z)dz.
\]
Assume the ultraviolet bound \(V(r)=O(r^{-8})\) near zero, as in the supplied stress limit. Thus \(\int_0^y v\le C(1+y)^8\), by using heat at \(1/y\) for \(y\ge1\). All integrals here and below at positive heat or with decay \(O((1+E)^{-12})\) are finite. Define
\[
 \begin{split}
 H_b(x)&=\Lambda K_8(x)-K_9(x)-b x^8 B(x),\\
 \mathcal D(t)&=\int E^{-8}v(E)H_{1-2w(E)/v(E)}(tE)dE .
 \end{split}
\]
Choose any \(b\in[1/5,3/5]\) where v vanishes. Then for \(0<A<T\),
\[
 \boxed{\displaystyle
       \int_A^T t^8D(t)\,\frac{dt}{t}
                  =\mathcal D(A)-\mathcal D(T),\qquad
 H_b(x)>0\quad(0<x<\infty,\ 1/5\le b\le3/5).}                     \tag{196}
\]
Indeed at fixed E integrate first in t. For the integral part of (195) use
\[
  8\int_u^\infty E^{-9} K_9(tE)\,dE
                  =u^{-8}K_9(tu)+t^8 B(tu).
\]
The \(2w\) on \(K_9\) cancels. Do this with the **difference** of the K's at T and A, using Tonelli separately for each positive contribution before subtraction. The primitive is integrable at both ends since \(H_b=O(x^8)\) at zero, \(H_b=O(x^{-23})\) at infinity by \(\Lambda M_8=M_9\) and \(F(x)\le(16/x)^{32}\). In particular a possible ultraviolet logarithm in a separate term of the formal integral from zero has not been subtracted from another infinite integral.

**Proof of positivity.** It suffices to take \(b=3/5\). On \(0<x<x_0=16\pi^2\), \(\phi=F^{1/64}=\sin\sqrt{x/16}/\sqrt{x/16}\) is positive, decreasing and convex. For convexity integrate \(\cos(t\sqrt{x/16})\) over \(0<t<1\). Its second derivative has the sign of \(\sin u-u\cos u\) at \(u=t\sqrt{x/16}\), nonnegative by differentiation up to \(\pi\). Use the positive part of the tangent to \(\phi\) to bound \(B(x)\) from below. Its zero lies no farther than \(x_0\), and with \(g=-F'/F>0\) this gives
\[
                   g(x) B(x)/F(x)\ge64/65.
\]
Consequently
\[
 \frac{H_b'(x)}{x^7 F(x)}
       =\Lambda-(1-b)x-8b B(x)/F(x)
\]
is strictly decreasing, since \((B/F)'=-1+gB/F\ge-1/65\). For \(x\ge x_0\) the derivative is nonpositive by the undivided formula and \(\Lambda<(2/5)x_0\) proved below. Also \(H_b(x)>0\) there directly, by writing it as \(\int_x^\infty [z^7(z-\Lambda)-b x^8]F(z)dz\). Since \(H_b(0)=0\), the one possible change of derivative on the first lobe proves positivity there as well. The bracket has strictly positive limit at zero, so \(H_b(x)\ge c x^8\) for \(0\le x\le1\), uniformly in b. This is where the factor \(1-2w/v\), as opposed to a crude charge of one for the second term, is useful.

### 55.2. Bounds on the constants

**PROVED.** On \(0<x<144\), \(F\le e^{-2x/3}\). Indeed \(\sin u/u\le e^{-u^2/6}\) on \(0<u<\pi\) by differentiating the logarithm. The requisite \((1-u^2/3)\sin u-u\cos u\ge0\) has derivative \(u(\sin u-u\cos u)/3\). For \(x\le36\),
\[
                    2/3\le -F'/F\le 2/3+x/240 .
\]
Use \(u=\sqrt{x/16}\). For \(u\le3/2\) bound \((\sin u-u\cos u)/u^3\) above by \(1/3-u^2/30+u^4/840\), by integrating the upper Taylor bound on \(t\sin t\). This is at most
\[
 (1/3+u^2/30)(1-u^2/6+u^4/120-u^6/5040)
\]
since the difference at \(v=u^2\) is \(v(1/90-v/252+v^2(1/3600-1/15120)-v^3/151200)\), nonnegative for \(0\le v\le9/4\). Use the lower Taylor bound on \(\sin u/u\) and \(g=2(1-u\cot u)/u^2\).

For \(j\le9\) the moment above 144 is at most \(16^{32}/((32-j)144^{32-j})<1/100\). For \(6\le j\le9\), \(M_j\ge(23/24)^{64}4^j/j>40\) using \(0\le x\le4\). Integrating \(x^j g F\) up to 144 gives \(M_{j+1}\le (3j/2) M_j+1/100\) for \(j=7,8\). On the other hand
\[
 6M_6\le \tfrac23 M_7+M_8/240+1 .
\]
Indeed integrate up to 36 using the upper bound on g. The endpoint and remaining tail cost at most
\[
   e^{-24}\big(36^6+6\cdot36^5/(2/3-5/36)\big)+6/100<1
\]
by the exponential upper bound, \((1+t/36)^5\le e^{5t/36}\), and \(e>8/3\). In particular
\[
             41/5< M_7/M_6<\Lambda<121/10.                       \tag{197}
\]
Use strict log convexity of the moments for the middle comparison. This proves the constant claims, including the one used in (196). A tentative unintegrated bound on g out to 48 was too optimistic. The linear upper bound through 36 above suffices.

### 55.3. Passing the moving polynomial through the telescope

**PROVED.** For \(u=aE,\ z=mu,\ t=ma\), (173) obeys
\[
 \big||f_m(E)|^2-F(z)\big|\le C m^{-1}(1+z)^{-20},\qquad
 |F(z)|+|zF'(z)|\le C(1+z)^{-30}.                                \tag{198}
\]
To prove the first, put \(\phi=\arcsin\sqrt{1-e^{-z/(16m^2)}}\) for this paragraph only. The power in the pulse is \(e^{-2z/m}(\sin(m\phi)/(m\sin\phi))^{64}\). For \(z\ge1\) this is bounded by
\[
 (16/z)^{32}e^{-2z/m}(1+z/(16m^2))^{32}\le(16/z)^{32}.
\]
This proves the required error for \(z\ge m\). Below m, \(m\phi=\sqrt{z/16}(1+O(z/m^2))\), and the same holds for \(m\sin\phi\), by Taylor's theorem with bounded remainders on the indicated interval. Both sine quotients are at most \(C(1+z)^{-1/2}\) in modulus, and their difference is \(O((1+\sqrt z)z/m^2)\) by the bounded derivative of sinc and \(\phi/\sin\phi=1+O(z/m^2)\). Factor the difference of powers and use \(1-e^{-2z/m}\le2z/m\). The second estimate follows by differentiation with the removable value at zero. These estimates are global, including the secondary lobes.

Put \(P_0(t)=\int (1+tE)^{-16}v(E)dE\). Equations (188)–(189) bound the difference between \(m\) times the mixed spectral kernel and \(t c\) by \((tE)^3 v/(30 m^2)\) since the relative loss on a fixed shell is at most \(a^2 q/36\). From (198) it follows that
\[
 \begin{split}
 |I[g_m]-J(t)| &\le C m^{-1}P_0(t),\\
 |m L_a^{D_*}[g_m]-\Lambda I[g_m]-D(t)|
                 &\le C m^{-1}P_0(t).
 \end{split}                                                       \tag{199}
\]
In these bounds t can be **anywhere** in \([ma,(m+1)a]\) after changing C, by the second inequality of (198) and integrating the derivative in log time. This is how we can use integers. Thus (193) implies on these intervals
\[
            D(t)\ge\eta_m J(t)-C(a/t)P_0(t).                     \tag{200}
\]
This is a lower bound for the same averaged derivative, with an absolute error measured against the actual spectrum. The factor \(m^{-1}\) alone would not license summation against \(t^8\).

Here is the error control. Fix A large enough to start (200). For \(T\ge A\),
\[
   \sup_{A\le t\le T}t^8P_0(t)
       \ \le\ C_A+C\sup_{A\le t\le T}\mathcal D(t).               \tag{201}
\]
Indeed \(\int_0^{1/t}v\le C t^{-8}\mathcal D(t)\) by (196). Use this estimate at \(t/2^{k+1}\) on \(2^k\le tE\le2^{k+1}\) when that time is at least A, gaining a summable \(O(2^{-8k})\) after multiplying by the weight. The remaining energies exceed \(1/(2A)\) and cost at most \(C_A t^{-16}\) before the \(t^8\) factor. All constants multiplying the supremum are independent of A. Now integrate (200) against \(t^8 d\log t\) from A to any point up to T and use (196). The error costs at most
\(C(a/A)(C_A+C\sup_{[A,T]}\mathcal D)\).
Take A so large that the coefficient of the supremum is below \(1/2\). First drop the nonnegative term with \(\eta_m\) and take the finite supremum. This proves a bound independent of T. Restore that term to obtain
\[
   \sup_{t\ge A}t^8P_0(t)<\infty,\qquad
   \int_A^\infty \eta_{\lfloor t/a\rfloor}\,t^8 J(t)\,d\log t<\infty .
                                                                    \tag{202}
\]
In particular the argument works for arbitrary accumulating shells. None of the estimates uses a lower power law for their mass.

**PROVED given VT.** If gapless phases had positive measure, [VT Corollary 6](record/library/opus56-free-e.md#L210) for \(V/4\) and Fatou after division by \(\log T\) would give
\(\int_A^T t^8 V(t)d\log t\ge c\log T\) for all sufficiently large T. The same lower bound with a possibly smaller c holds with J in place of V. Indeed, for \(E\le1/(2A)\) and \(T\ge2A\), the integral in t with \(F(tE)\) dominates a constant times \(\min(T,1/E)^8\), by integrating up to that minimum and using \(\inf_{[0,1]} F>0\). This bounds the corresponding heat integral from above up to a constant, and higher energies contribute bounded total heat cost. Summation by parts with the nonincreasing step weight \(\eta_{\lfloor t/a\rfloor}\) now contradicts (202). Explicitly the cumulative integral dominates \(c\log(t/A)-C\), so the weighted cumulative integral dominates \(c\int_A^T\eta_{\lfloor t/a\rfloor}d\log t-C\eta_{\lfloor A/a\rfloor}\). For a constant margin the proof needs only VT Corollary 3 by Tonelli and monotonicity of V. This proves (193)'s sufficiency. In one vacuum the same argument uses just its own spectrum.

**PROVED · Controls.** For full homogeneous dimension-four readings \(P+Z=2V,\ V(r)=v_*r^{-8}\), hence \(c(E)=E v(E),\ v(E)=v_* E^7/7!\). Thus \(D(t)=0\), \(J(t)=v_* M_8 t^{-8}/7!\) and \(P_0/J\) is constant. Equation (199) gives \(\Lambda+O(1/m)\) for the scaled quotient. In particular for \(\eta_m=1/\log(2m)\) the stronger sign in (193) is **strictly wrong in the running law itself** for every sufficiently large fixed m at all sufficiently small physical a. Take the continuum limits first, then the Maxwell limit of the finite list of heights in units of a. For the spatial operation (192) use the same tightness argument as §54.1 on rescaled momenta with rescaled norms, using the continuum Maxwell convergence at each separated translated pair. Alternatively the integrand divided by h in (186) extends smoothly to zero by rotation as in (185), with the rescaled pairs uniformly bounded on these compact sets. This is a failure of uniformity in the physical size, not a refutation at one fixed size for late m.

### 55.4. Proof of the lower bound on the running law

**PROVED.** The function \(v(E)/E^5\) is nondecreasing. Each positive mass shell contributes, up to a constant, \((1-y)^{3/2}\) or \((1-y)^{3/2}(2+3y)\) on \(0\le y=s/E^2\le1\), zero below the mass. Both are nonincreasing in y by differentiation. The null term is allowed too. Thus under the weight \(|f_m(E)|^2v(E)\), \(z=maE\) stochastically dominates the probability with density proportional to \(z^5|f_m(z/(ma))|^2\). This follows by expanding the covariance of two nondecreasing functions as half the integral of the product of their differences on independent copies.

For any fixed cutoff K and \(m\ge2K\) the scaled mixed multiplier on each shell is at least
\[
            \tfrac12 (1-4K^2/(36m^2))\,\min(z,K).
\]
Through \(2K\) use the cubic error and (189). Above \(2K\) use the second inequality in (190). Take the average, use the stochastic order on this **increasing minorant** and pass to the limit by (198) on the comparison probability. Let \(K\to\infty\). This proves (194). It avoids an assumption about the conditioned energy distribution when the actual filtered denominator is very small. In particular \(\liminf m\mathcal R_a^{D_*}>41/10\) by (197), while any fixed lower bound eventually strictly above \(\Lambda<121/10\) suffices. No factor of two for projecting a square is required.


## 56. The actual fraction is much larger

**PROVED on paper with a finite rational calculation, no kernel check.** In (194) one can replace the right side by \(1001/100\). For X the corresponding number is \(533/100\). Also
\[
            11.34<\Lambda<11.36.                                 \tag{203}
\]
These decimals and all the thresholds below denote exact rationals. In particular a factor \(25/22\) on the first bound is enough, since \((25/22)(1001/100)>11.36\). The comparison is for this particular *linear* mixed trial with the angular average (or §57), not for the infimum over pulses. Its dependence on the profile in (173) is important.

### 56.1. The continuous part of the proof

**PROVED given the finite inequalities in §56.2.** Write \(z=maE,\ x=ma\sqrt s\), \(B=36,\ b_*=1001/100,\ b_X=533/100\). Work first on a single shell. Up to positive multiples constant in z, the denominator densities in z with the pulse removed are
\[
          (z^2-x^2)^{3/2}
           \begin{cases}z^2& j=0,\\2z^2+3x^2&j=2.\end{cases}
\]
For \(m\) times the linear-slip numerator, replace the quadratic by the cubic from (189). Subtract \(b_G\) times the denominator and put \(w=x/B,\ y=z/B\). Removing common positive factors gives the four polynomials
\[
 \begin{array}{c|cc}
 &0&2\\ \hline
 D_* &B(12y^3-7yw^2)/10-b_*y^2&
       B(24y^3+16yw^2)/10-b_*(2y^2+3w^2)\\
 X   &B(8y^3-3yw^2)/10-b_X y^2&
       B(16y^3-6yw^2)/10-b_X(2y^2+3w^2).
 \end{array}                                                       \tag{204}
\]
For each polynomial A in the table the finite assertion is
\[
     \int_w^1(y-w)^{3/2}((y+w)/2)^{3/2} F(By) A(y,w)\,dy>0
                   \qquad (0\le w\le7/9).                        \tag{205}
\]
There is a strictly positive minimum by continuity on the compact interval. Thus for \(x\le28\) the inequality survives for all sufficiently large m, uniformly in x, by (198) and the relative cubic error on \(z\le36\). The same argument works for a **single** slip h equal to a on this energy range, using \(|p a-\sin(pa)|\le |pa|^3/6\). For the averaged slip on \(z\ge28\), \(m\ge28\), (190) gives a pointwise bound at least \((35/36)l_G\,28>b_G\) for either row. Thus for \(x>28\) there is nothing more to prove, and for \(x\le28\) the omitted upper tail is favorable. Integration in mass proves the claimed bounds. They hold for all sufficiently large orders on the averaged experiment with a starting order independent of the spectrum. This uniformity does not concern how fine the cutoff must be.

### 56.2. The certificate for (205)

**PROVED by finite arithmetic, reproducible in [shell_certificate.py](work/shell_certificate.py), [integer output](work/shell_certificate.log).** Here are the bounds and a specification of the calculation including the intervals, so that it does not depend on numerical quadrature.

* Put \(f_i=[Y^i](\sum_{j=0}^{97}(-B/16)^jY^j/(2j+1)!)^{64}\). The sums through 97 and 96 are lower and upper polynomials for \(F(By)\). Indeed this function is the expectation of \(\cos(\sqrt{By/16}\sum_{i=1}^{64}U_i)\) for independent uniforms on \([-1,1]\), by the characteristic function integral. The alternating even Taylor bounds for cosine hold on the whole real line by repeated double integration starting with \(1-\cos t\ge0\). Moreover \(|f_i|\le24^i/i!\) through 97 by coefficient comparison with \(\exp(64 B Y/96)\), using \((2j+1)!\ge6^j j!\). Thus the lower polynomial is nonnegative on \([0,1]\), since \(F(By)\ge(5/8)^{64}>24^{97}/97!\) by the cubic sine bound.
* For \(v_0=1-(y+w)/2\) use \(h_0=1,\ h_i=h_{i-1}(2i-5)/(2i)\). The sum through 48 in \(v_0\) is a lower bound for \((1-v_0)^{3/2}\). Add \(-(\sum_{i=0}^{48} h_i)v_0^{49}\) for an upper bound. Indeed all terms from degree two on are positive and their sum at one is given by monotone convergence from below. The lower bound can be negative, which is harmless because the lower polynomial for F is nonnegative.
* Expand (204) in monomials with their signs. On positive terms use both lower polynomials, and on negative terms both upper polynomials. Integrate each resulting \(y^i w^j\) against \((y-w)^{3/2}\) and divide out \((1-w)^{5/2}\). The answer is \(w^j P_i(w)\), where \(P_0=2/5,\ (2i+5)P_i=2+2iwP_{i-1}\) by parts. The common integer denominator \(\prod_{i=0}^{149}(2i+5)\) clears all P's.
* The resulting polynomial \(\sum a_i w^i\) has degree at most \(d=149\). Up to common positive scaling the coefficients in the Bernstein basis on \([0,7/9]\) are
\[
       \sum_{i=0}^l {l\choose i} 7^i 9^{d-i} i!(d-i)!\,a_i,
                                     \quad 0\le l\le d .
\]
This follows by multiplying each monomial in \(9w/7\) by the missing power of \(9w/7+(1-9w/7)\). **All 150 coefficients are strictly positive** for each of the two X rows and the scalar \(D_*\) row. For spin-two \(D_*\), on the consecutive subintervals with endpoints \(0,7/36,7/18,7/9\), all 150 per subinterval are strictly positive. To bisect, take successive adjacent averages down to one entry. The left entries in order and right entries in reverse order are the new coefficients, by expanding each basis function on the half interval. The program clears powers of two. Thus a convex combination proves strict positivity throughout each closed interval.
* For (203) integrate the two polynomials for F through B. Charge the upper bound at B times \(B^{j-1}/(2/3-(j-1)/B)\) for the tail to 144 by the logarithmic derivative bound of §55.2. Add the previous bound beyond 144. The resulting strict integer brackets for \(M_6,M_7,M_8,M_9\) respectively are \((1198,1199),(10326,10327),(103149,103151),(1170225,1170255)\). The last two already imply (203).

The [floating exploration](work/response_guide.py) and [its output](work/response_guide.log) served only to select the thresholds. In particular the reported minimum on a grid has no role in either the compact positivity assertion or the tail estimate.


## 57. One fixed slip actually works

**PROVED.** No spatial filter is needed for (193), (203) or either bound in §56. Put
\[
       S_a^G[g]=\lim_{\rm ordered}\langle p_a^G,o\rangle
\]
with exactly (183), one displacement along 2, no integrals or singular weights. For every fixed physical \(a>0\),
\[
 \boxed{\quad
 \liminf_{m\to\infty}\frac{m S_a^{D_*}[g_m]}{I[g_m]}\ge10.01,\qquad
 \liminf_{m\to\infty}\frac{m S_a^X[g_m]}{I[g_m]}\ge5.33 .
 \quad}                                                           \tag{206}
\]
The starting order may now depend on the law and the physical length. This addresses the particular derivative of §52, including the relative sign of the two ends. For the \(D_*\) row a sufficient sign takes just **one** conditional derivative and **one** skew norm,
\[
            m S_a^{D_*}[g_m]-(\Lambda+\eta_m)I[g_m]\ge0             \tag{207}
\]
with all the qualifications of (193). The loss estimate in (199) changes from \(1/30\) to \(1/5\) by the cubic sine error, which proves sufficiency and the full Maxwell control by exactly (195)–(202). In particular a fixed \(11.36\) works in place of \(\Lambda+\eta_m\). The signs at \(10\) and \(5\) respectively hold strictly on the ordinary Wilson tails for all large m and fail strictly in the linear photon force experiment. An estimate with any constant above 11.36 at every a and every sufficiently large m uniformly in a is false on the running trajectory by the full Maxwell limit at each fixed m.

**Proof of (206).** There is a high-energy issue that would not be resolved by dropping the absolute values on the sines in (187). Let \(k_a(E)\) denote the single-slip cross density including the mass integral. It has \(|k_a(E)|\le h_G aE v(E)\). Its heat transform is (185) or, for \(D_*\), with \(\theta=\arctan(a/r)\) and all readings at \(\sqrt{r^2+a^2}\),
\[
 C_{D_*}(r,a)=\sin(2\theta)
       [(1-4\sin^2\theta)P+Z+2\cos(2\theta)V].                    \tag{208}
\]
In fact the rotated spatial difference is \(J_{11}-J_{22}-\sin^2\theta\, X-\tfrac12\sin(2\theta)O\) in the new frame. Pair with \(\sin(2\theta)X+\cos(2\theta)O\) and add (185). Both transforms are **strictly positive for \(r\ge2a\)**.

Write \(d_m(E)=m^{32}|f_m(E)|^2\). On the open positive axis in the sense of integration against any integrable function supported in a compact subinterval,
\[
 d_m(E)\ \longrightarrow\
        d_\infty(E)=c_{64}(16/(aE))^{32} e^{-2aE},\qquad
 c_{64}=2^{-64}{64\choose32}.                                    \tag{209}
\]
Indeed on such an interval the numerator of the sine quotient to power 64 is \(\sin^{64}(\sqrt{maE/16}+O(m^{-1/2}))\) by the expansion in §55.3. The remaining prefactor tends uniformly to the displayed one before multiplication by \(c_{64}\). Use the finite cosine expansion and Fourier decay of integrable functions after the change of variable \(\sqrt E\) (approximate by step functions). Also \(0\le d_m\le (16/(aE))^{32}\) globally. This limit applies to densities even if the invariant-mass measures have atoms, because integration in spatial momentum has already supplied the densities.

Suppose first that \(\int_0^1 E^{-31}v(E)dE<\infty\). Then
\[
 m^{31} I[g_m]\to0,\qquad
 m^{32} S_a^G[g_m]\to\int d_\infty(E) k_a(E)dE>0 .
\]
For the first assertion combine the bound on \(d_m\) with \(|f_m|\le1\) to dominate \(d_m/m\) by a constant times \(E^{-31}\), and use pointwise decay. For the second use (209) with both tails dominated using the same integrability. The limit is a positive constant times \(\int_0^\infty u^{31} C_G(2a+u,a)\,du\) by the gamma integral, absolutely by the density bound. This proves in particular that **a positive stress edge gives divergence to plus infinity** in both of (206), verifying the converse for (207). Positivity of (208) in the whole indicated time range is needed in this argument.

If that integral of \(E^{-31}v\) is infinite, then for every fixed \(0<\epsilon<1\),
\[
                \int_{aE<\epsilon} E\,d_m(E)v(E)dE\to\infty
\]
by (209) on compact intervals and exhaustion. Fix any \(b<b_G\) positive, with \(b_G\) from §56.1. For small enough \(\epsilon\) and large enough m the contribution of \(aE<\epsilon\) to
\(\int d_m(k_a-bv/m)\,dE\) is at least
\[
             c\,a\int_{aE<\epsilon} E\,d_m(E)v(E)dE
                  \quad\text{for some }c>0.
\]
To check, keep the shell labels. For \(x\le28,\  z\le36\), (205) with the uniform errors of §56.1 applies since the **whole** truncated interval is included. The reserve \(b_G-b\) buys \(c z\) there before division by m, taking \(36c<b_G-b\). On the rest one has \(z\ge28\), and the linear multiplier loses at most the relative \(\epsilon^2/6\). Thus reduce c and \(\epsilon\) so \(l_G(1-\epsilon^2/6)>b/28+c\), possible for both rows. This proves the bound. The opposite contribution above \(\epsilon\) costs at most a constant independent of m by the global envelope on \(d_m\). Hence the sign succeeds for this b. Let b increase to \(b_G\). This finishes the proof, including arbitrarily sparse low masses.

**FAILED for the size in §52.** In the full Maxwell control \(C_X'(r,0)=4V(r)/r\) where the prime here is the slip derivative. Thus \(m S_a^X[g_m]/I[g_m]\to\Lambda/2\), not 108. The time filter and the skew derivative alone provide no reason to expect 108 on pure Yang–Mills. More importantly, the single-slip sign (207) needs only the excess over the full Maxwell threshold with the changed row. The weak physical control of §48 still fails this smaller test. There is no deduction from \(10.01\) to \(11.36\) by optimizing the same linear projection.


## 58. A local Wilson force with opposite signs on the two entries

**PROVED · Finite identity, followed by an interacting sign on the physical tails.** There is a way to ask where the mixed response in (206) comes from that does not use its spectral representation. The single-link Laplacian is particularly natural in (182). On a based oriented link c let \(\Delta_c=\sum_v(\partial_c^v)^2\), negative with respect to Haar. With \(H_c=\tfrac18(\operatorname{Re}P(j,c)-\operatorname{Re}P(-j,c))\), the differential operator \(L_D\) is precisely
\[
                         L_D=\sum_c[\Delta_c,H_c].
\]
Indeed the three first derivatives of \(H_c\) are the components of the coefficient in D, and each \(\partial_c^v\) is divergence free. This suggests integrating the angular variation against the local Wilson weight. Use the same marked c in **each individual term** of (158), including both sums in \(H^E_{ij}\). At that link define
\[
 S_c=\sum_{|b|\ne |c|}\operatorname{Re}P(b,c),\qquad
 Q_c=e^{-\beta S_c}\Delta_c e^{\beta S_c}
       =\beta^2\left|\sum_{|b|\ne |c|}E_{b,c}\right|^2-3\beta S_c . \tag{210}
\]
Both signs of b are summed. \(Q_c\) is a function, of conditional mean zero given all links except c. The first term is the square of the full Wilson force. The subtraction is forced by spherical integration. Call \(\mathcal Q B\) the row B with every summand multiplied by its own \(Q_c\). Call \(\mathcal H B\) the row with each summand averaged in its own c against **fresh Haar** in the observable, keeping the law of all the links Wilson. These operations use the displayed representation of the mark. They are linear on the list of marked summands.

For the E rows there are exact identities against any exterior test not using the affected links:
\[
     \mathcal Q B \ \doteq\ -8(B-\mathcal H B),\qquad
  \begin{array}{c|rr}
       &\mathcal H B&\mathcal Q B\\ \hline
   D_v^E&\tfrac32 B&-8(1-\tfrac32)B=4B\\
   M^E_{ij}&\tfrac34 B&-8(1-\tfrac34)B=-2B .
  \end{array}                                                       \tag{211}
\]
The **table** gives continuum equivalences in calibrated wall norm and separated products. Only the first identity is exact at finite cutoff.

**Proof.** For \(u=U_c(x)\in S^3\), write \(P(b,c)=A_b u^{-1}\), so the three-link staple \(A_b\) avoids u. In Euclidean quaternion coordinates
\[
  E_{b,c}\cdot E_{d,c}
     =A_b\cdot A_d-(A_b\cdot u)(A_d\cdot u),\qquad
  \mathcal H(E_{b,c}\cdot E_{d,c})=\tfrac34 A_b\cdot A_d.
\]
For the second equality use the Haar second moment \(I/4\). For the first use that multiplication by a unit quaternion is orthogonal. Each linear coordinate of u has Laplacian \(-3\) times itself by differentiating twice in the three unit directions. Their gradient inner products for \(A_b\cdot u,A_d\cdot u\) are exactly the left side. Thus the nonconstant quadratic has eigenvalue \(-8\) after subtraction of its Haar average. Integrate by parts twice against the *actual* weight \(e^{\beta S_c}\), obtaining the first identity of (211) and (210). This proof includes the term in which both forces hit the same face. It would not work with just the four forces in (155).

For D the Haar version of \(-E_{i,c}\cdot E_{-i,c}\) is \(-3/4+(3/4)(1-A_i\cdot A_{-i})\). The constants disappear for traceless v. The two staples enclose a rectangle of twice the original area. More directly \(1-A_i\cdot A_{-i}=|P(i,c)-P(-i,c)|^2/2\), whose fourth-order coefficient on the radial test links is \(2|F_{i,|c|}|^2\). This gives the first multiplier. For M the constant and all single-face terms cancel in the two signed sums. The dot product of the two **differences** of staples has the same fourth-order coefficient as the dot product of the corresponding differences of imaginary faces. Indeed their scalar-part differences are \(O(h^4)\) on radial test links. This gives the second multiplier.

For the use of §44.1, after cancellation of the constants the new terms are products of face differences, each \(O(b)\) at face threshold b, with the same derivative estimates (124) by the product rule. They are real equivariant polynomials on a fixed stencil. Subtract the respective multiple of the original row and use the zero-jet estimate proved there. The argument uses no matching assertion for polynomials whose coefficients contain \(\beta^2\). For \(\mathcal Q\) apply the finite identity **first**. This gives equality of the wall predictions against arbitrary square-integrable wall tests by locality, since the varied link is strictly inside its arm. For separated products apply the finite identity successively. Thus the conclusions hold with the same real calibrations used in (183)–(184).

**PROVED · An actual signed share.** For example at any \(r\ge2a>0\) in (208), with \(D_*\) and O represented by (158), the contribution from replacing just the even end by \(\mathcal Q D_*\) is **strictly positive** and the one from just \(\mathcal Q O\) is **strictly negative**, in the ratio \(-2\). At both ends together it is \(-8C_{D_*}(r,a)\). At every fixed a these same strict signs hold after the common signed pulse at every sufficiently large m by (206). Strict signs refer to calibrated products on the late ordered Wilson tails. The ordinary sign of the *ratio* does not require a relative calibration. On the original unshifted \(3:2\) ray with the same diagonal mark at both ends the multiplier from one \(Q_c\) is 4, preserving whichever sign is present. This last fact is a limitation. The opposite signs on the two rows do not themselves imply a change of sign on the original ray.

**FAILED · A local improvement cannot supply the missing fraction this way.** There is even an exact freedom to set the force response arbitrarily without changing the continuum measurement. Write \(h_B=3/2\) or \(3/4\) as appropriate, and use
\[
            B_u=(1-u)B+(u/h_B)\mathcal H B
\]
for any fixed real u, retaining the same designated c on each summand. This has the same fourth-order jet, the same symmetries and the same physical wall prediction as B. But \(\mathcal Q\mathcal H B\doteq0\) at finite cutoff by conditional mean zero, so the right column of (211) changes by the factor \(1-u\). The signs can be reversed, or the response removed entirely. Even with the stencil fixed, on the original measurements the two contributions in the left column and its complement are already exactly proportional in the limiting wall norm. For example projecting the odd mark onto its Haar part does not buy a factor \(4/3\) in (207). It changes the calibration of that mark by exactly the inverse share. Thus this calculation does see an effect of the compact link integral at physical separation. It provides no dynamical excess above the threshold.


## 59. The amount above light is sharp for the mixture inference

**PROVED for full stress predictions.** With nonnegative bounded nonincreasing margins in (207), the divergence of \(\sum\eta_m/m\) cannot be relaxed in the argument from the full pairs, even to allow an arbitrarily slowly converging sum. For **each** such convergent sum there is a mixture with a massless field in **every** phase that passes (207) strictly for every sufficiently large m. This includes zero margin, and in particular shows why the sign at the exact number \(\Lambda\) needs care. This is a counterexample to a spectral inference. It makes no assertion about a pure Wilson realization or the Yang–Mills ultraviolet trace signal.

Here are the details. Set \(a=1\). Take a free Maxwell stress plus the independent canonical free real scalar stress with mass b varying over \((0,b_0]\) from phase to phase. Sum the centered stresses. One can equivalently use a fixed free massless real scalar for the first summand. I use the free-field vacuum laws of [VT §3.1](record/library/opus56-free-e.md#L132) and the free stress conventions of §2. The example needs only their ordinary full pair functions. In particular the force mark that vanishes on the linear photon is **not** inserted in these examples.

Denote the functions of (196) for just the mass-one scalar by \(\mathcal D_1(t),D_1(t)\). Its V density is a positive constant times
\[
 \mathbf1_{E>2}\int_1^{E-1}\sqrt{u^2-1}\sqrt{v^2-1}
              [u^2(v^2-1)+v^2(u^2-1)]\,du,\qquad v=E-u .
\]
Indeed \(T_{0j}=:\partial_0\phi\,\partial_j\phi:\) creates a pair with coefficient proportional to \(u p'_j+v p_j\). The cross term averages to zero on the two spheres and each particle contributes \(\sqrt{u^2-1}\,du\) times constant angular measure. In particular this density is bounded by \(C E^7\), and below by \(c E^7\) at large E by restriction to the middle third. The two-point contraction is conserved by the free equation and has the positive shells, also directly by resolving the pair in its rest frame into its scalar and traceless spatial parts as in [2736-check A1](drafts/push/2736-check.md#L39). A mass change to b gives \(V_b(r)=b^8V_1(br)\), and the same scaling for the other dimension-four stress pairs by changing both momenta by b. In particular the density upper bound is uniform. Each phase is gapless already by the fixed Maxwell factor, independently of b. If using the field hypotheses of VT, the scalar energy bounds follow by the annihilation estimate in §2 with energies \(\sqrt{|\mathbf p|^2+b^2}\) in place of \(|\mathbf p|\), since the inverse-energy weights on a bounded ball are no worse than at zero and derivative factors are bounded on each energy cut. The product has implementing total charges by addition on separate factors.

Put \(H(x)=\mathcal D_1(x)\) only in this proof. Then
\[
    x^8D_1(x)=-x H'(x),\qquad
    \inf_{0<x\le1}H(x)>0,\qquad H(x)+x^8 |D_1(x)|=O(x^{-20})
                \quad(x\to\infty).
\]
The derivative follows from (196) by continuity. For small x use \(H_b(y)\ge c y^8\) on \(0\le y\le1\) in (196) and the density lower bound integrated up to \(1/x\). Elsewhere use strict positivity and continuity. For large x use the support \(E\ge2\), the decay after (196) and (198). Both H and \(x^8D_1\) are bounded near zero by the density upper bound and the integrable scaled kernels. For the mass-b scalar the corresponding functions are \(H(tb)\) and \((tb)^8 D_1(tb)\) at time t, by the same change of scale.

Choose a large constant L and for \(0<b\le b_0<1/2\) put
\[
               W_0(b)=L(\eta_{\lceil1/b\rceil}+\sqrt b).
\]
This is increasing in the weak sense, right continuous and tends to zero at zero. Give b the weight \(W_0(b)db/b\) up to \(b_0\). Its integral tends to zero as \(b_0\downarrow0\) by the assumed summability. So after fixing L choose \(b_0\) small and put the unused probability at \(b_0\). The Maxwell summand has \(D=0\). Integration by parts gives for the full spectrum
\[
 \begin{split}
 t^8D(t)
 &=\int_{(0,b_0]} H(tb)\,dW_0(b)
       -H(tb_0)W_0(b_0)+O_{b_0}(t^{-20})\\
 &\ge c L\,[\eta_m+m^{-1/2}]-O_{L,b_0}(m^{-20})\qquad(t=m\to\infty).
 \end{split}
\]
The endpoint at zero vanishes by boundedness. For the inequality integrate only to \(1/m\). Meanwhile \(t^8J(t),t^8P_0(t)\) are bounded by an absolute constant for all these mixtures, since their v densities are at most \(C E^7\) independently of L and \(b_0\). Choose cL greater than twice this bound. The scaled errors of (199) are \(O(1/m)\), covered by the spare \(m^{-1/2}\). This proves strict eventual success for the specified margins, on the single slip as well as the averaged one.

**Consequence and scope.** In particular a strict sign above the exact Maxwell value with no specified amount can hold on the entire tail and still leave every phase gapless. The missing part of (207) really is quantitative, even when written as one sign. This example changes the law as well as the sector. It does not show that a single pure Yang–Mills phase can mimic this behavior.


## 60. A control using only ordinary SU(2) Wilson cubes

**PROVED under the same inputs.** There is a physical scale hidden in the number of terms of a pulse. If \(a=a_m\) and \(t=ma_m\), the right sides of (199) have constants independent of a. In particular at fixed t the limit of the scaled single-slip quotient is exactly \(\Lambda+D(t)/J(t)\). If \(ma_m\to0\), then
\[
                  m S_{a_m}^{D_*}[g_m]/I[g_m]\longrightarrow\Lambda,
                 \qquad m S_{a_m}^{X}[g_m]/I[g_m]\longrightarrow\Lambda/2 .
                                                                    \tag{212}
\]
No rate in the Maxwell limit is needed. For the second row use (199) with its own linear cross density in place of c and take the ratio directly. To verify (212), push \(t^8 v(E)dE\) and \(t^9 c(E)dE\) to \(tE\). Their Laplace transforms at each positive argument converge by the short-distance limits and the formula for C in §55.1. For X use \(2(P+V)/r\). These are positive measures. The mass in \([0,y]\) is bounded by \(C(1+y)^8\) and \(C(1+y)^9\) respectively, uniformly for small t by the heat bound and (189). Hence the convergence holds against F by truncation, using uniqueness of the Laplace transform for locally weak subsequential limits. The limits have densities \(v_*z^7/7!\) and \(v_*z^8/7!\) respectively, the latter halved for X. Also \(t^8 P_0(t)\) stays bounded. Use (199). This proves a nonuniformity even when the **order grows** as the box shrinks.

**PROVED · Keeping the action and all local identities.** There is a sequence of the very same finite Wilson cubes, viewed in changing units, on which all of the following occur together.

1. The inverse mesh in the new units tends to infinity, the period tends to infinity, and the bare coupling divided by the logarithm of this inverse mesh differs by \(o(1)\) from the original such quotient. The actions, including the couplings, have not changed.
2. For every fixed positive integer N the original raw sign is strictly negative eventually at \((3N,2N,0,0)\) in these units. For any prescribed countable list of positive a's, for each such a and each sufficiently large integer m, the sign in (207) with \(1/\log(2m)\) is strictly negative eventually. At these very same tests the sign with 10 is strictly positive. The force recovery, the skew identity and the **nontrivial** two signed multipliers of (211) persist. In particular the free force calculation that gives zero would be wrong here.
3. The trace signal can still be read when amplified by the square of the logarithm of the change of units. At each fixed positive rational r, putting \(\rho\) for the old length of the new unit, the ordinary unselected pair of the native centered trace tokens at distance \(\rho r\), multiplied by \((\rho r)^8\log^2(1/\rho)\), tends to \(3\dim\mathfrak g/\pi^4\). The unamplified scaled trace pair tends to zero.

To construct the sequence take \(\rho_i=1/d_i\) with \(d_i\) the ith original inverse mesh. For the first i tests and this fixed \(\rho_i\) take a sufficiently late period and then a sufficiently fine mesh \(d_{n_i}\) in the supplied refinement. Meet errors \(1/i\) in the rescaled readings, including the amplified trace and all fixed quotients with positive limiting cost, and require \(\log d_{n_i}\ge i\log d_i\). Include the original normalized \(3:2\) pairs and any desired finite initial list of the mixed products and costs in (211), multiplying each calibrated grade-four mark by \(\rho_i^4\). For the pulse statements use the fixed-m limits of §55.3 and (208), with the force comparison at each fixed \(\rho_i\) before taking i large. Errors on each rescaled list are possible by the ordered limits. For the trace use [TraceTest.shortDistance](_releases/OpenAI-YM-20261104/lean/YangMills/CorrelationHierarchy.lean#L194), [2736-check A2](drafts/push/2736-check.md#L79) for the change to the unselected pair, and the given separated convergence for native tokens. The relative logs at \(\rho_i\) and \(\rho_i r\) tend to one. Take the canonical lifts at each cutoff, without identifying a bare trace plaquette. The traceless stress reading uses [MaxwellLimit.mixed](_releases/OpenAI-YM-20261104/lean/YangMills/ShortDistance.lean#L98), with \(P=V\) in the limit. The scaled quotient in step 2 tends first for each m to the **full** Maxwell answer, with error \(O(1/m)\) from \(\Lambda\) for large m. This gives the two strict eventual signs.

By [WilsonTrajectory.divides and bare](_releases/OpenAI-YM-20261104/lean/YangMills/CutoffTrajectory.lean#L35), the new inverse mesh is the integer \(d'=\rho_i d_{n_i}\), with \(\log d'/\log d_{n_i}\to1\) and \(\beta=O(\log d_{n_i})\). The new period is the old period divided by \(\rho_i\). Even using \(d'\) in the length of the force arms works, by (157) and the calibration bound, or include that choice separately in each finite list. There is **no** assertion that this diagonal sequence has the original ordered refinement in the new units or the nonzero trace test at fixed new scales. It is a control on uniform estimates, not a new massless Yang–Mills construction. It defeats an argument using only the exact local equations, the leading logarithmic comparison of cutoffs, a nonzero amplified start and estimates uniform under this change of units. It has not defeated an estimate using a fixed physical normalization of the interaction.


## 61. The exact test on the unmodified row of §52

**PROVED on paper, with the additional curl hypothesis of §2.** For the actual X in §52 we can go from 108 down to a number between 8.10 and 8.12, with **no margin whatsoever**. Use the right sign, not an absolute value. More generally let \(0<\theta\le1\) be fixed and use
\[
       G_\theta=(1-\theta)D_*+\tfrac75\theta X .
\]
The single offset, the weights (173), \(j=2\) and both calibrations are unchanged. The sufficient sign on late integer orders is
\[
              m S_a^{G_\theta}[g_m]-\Lambda I[g_m]\ge0 .           \tag{213}
\]
In particular at \(\theta=1\) use \(m S_a^X\ge (5\Lambda/7) I\). At \(\theta=0\) the implication without margin is **false** in the class of mixtures of §59. For \(\theta>0\) arbitrarily small the full Maxwell response has scaled ratio tending to \((1-3\theta/10)\Lambda\), strictly below the required threshold. A positive stress edge implies eventual success by the first case of §57. All conclusions for the mixture from sufficiency here are almost everywhere.

**Proof.** Write \(d\sigma_F=f_0(E)dE\) for the representing measure of the F of **§2 (1)**, which I distinguish from the profile \(F(z)\) of §55. Write \(b_2(r)=\int e^{-rE}b(E)dE\) in the notation of §2. The table there gives \(v/10\le f_0\le v/4\) pointwise. Use
\[
   P+V=(d-8)F_{\rm old}+\tfrac{20}7 V-\tfrac{80}{21} b_2 .
\]
Thus for \(w_\theta=(1-\theta)w+\tfrac75\theta f_0\) the linear mixed density is
\[
       c_\theta(E)=2Ew_\theta(E)+8\int_0^E(v-2w_\theta)
                                -\tfrac{32\theta}3\int_0^E b .    \tag{214}
\]
The primitive (196) for just the first two terms still works. In fact \(1-2w_\theta/v\) lies in \([1/5,18/25]\), and in the proof of positivity use \(b=18/25\). The slope bound is \(-7/25+8(18/25)/65<0\), and \(\Lambda<(7/25)16\pi^2\). Thus the kernel is still strictly positive and at least a fixed multiple of \(x^8\) below one. In (200) use zero margin and restore the last term of (214) on the favorable side. The envelope and errors hold by linearity of the two rows. The proof of (201) and absorption then give
\[
        \int_A^\infty t^8\, t \int_0^\infty
             F(tE)\left(\int_0^E b(u)du\right)dE\,d\log t<\infty .
\]
For \(0<u\le1/(2A)\) integrate over \(u\le E\le2u\), \(1/(2u)\le t\le1/u\). Since \(F\) has a positive minimum through 2, the coefficient of \(b(u)du\) is at least \(c u^{-8}\). Thus \(\int_A^\infty r^7 b_2(r)dr<\infty\) by integrating the heat first and reserving a fixed heat above \(1/(2A)\). Use Tonelli before passing to individual phases, and the endpoint curl argument in §2 from (2) onwards. The hypothesis additional to §1 is the locally implemented rotation commutator on differentiated tests including their orbital term. This is why the conclusion is stronger than that from a positive primitive alone.

**What this changes.** The angular row \(D_*\) makes the two homogeneous full controls cost exactly the same. Giving up *any fixed positive fraction* of that symmetry toward X forces a spin-two payment in (214). This is a sufficient test for the mixed derivative itself. Squaring a projected norm against the coarse constant 23000 of (176) would throw this information away. The estimate that has actually been reached on X is the one in (206), below the sufficient coefficient.
**PROVED · Sharpness for X in the larger class.** In the improved scalar example of §2, put \(p=P/V\), independent of r. Then \(C_X'(r,0)=2(p+1)V(r)/r\) for the slip derivative and the scaled response tends to \((p+1)\Lambda/4\) by (199) with that cross density. Since \(p\to13/7\) along the improvements, every smaller fixed coefficient than \(5\Lambda/7\) admits a single gapless vacuum even with an implementing stress. This example does not have the stipulated Yang–Mills ultraviolet behavior.


## 62. Back to 3:2 with no relative calibration

**PROVED under the same inputs.** Here is my preferred raw test. It requires just **two fixed diagonal rows**, no odd clover, numerical derivative, estimator of a field normalization or infinite sum at any one order. It works with the simplest plaquette costs in (123). The proof transfers (206) to a different single offset experiment. The displacement of the second line, measured in physical units, is fixed once and for all.

Use axes \(0,1,2,3\) and set
\[
 n=(3,2,0,0)/\sqrt{13},\quad e=(2,-3,0,0)/\sqrt{13},\quad
 B=(4,-9,0,5),\qquad C=(13,-13,5,-5).
\]
Fix \(a>0\). For m use the rational weights \(c_i\) of (173) and heights \(t_i=a(1+i/(16m))\). With \(r_{ij}=t_i+t_j\), form
\[
 \begin{split}
 A_m&=\sum_{ij}c_i c_j\,\mathbb E D_B(0)D_C(r_{ij}n+ae),\\
 B_m&=\sum_{ij}c_i c_j\,\mathbb E D_B(0)D_C(r_{ij}n).
 \end{split}                                                       \tag{215}
\]
Both mean products vanish. Round physical positions to sites as in §34. For \(a=\sqrt{13}\) all positions are rational. Only the sum \(i+j\) matters so there are at most \(32(m-1)+1\) points on each line. Throughout, take the ordered cutoffs at fixed m before increasing m. Then \(B_m<0\) strictly on late tails for every m. The following two signs differ only in the coefficient of that negative reading:
\[
 \begin{array}{ll}
 \boxed{\,6m(A_m-B_m)+25B_m>0\,}
     &\text{proved on the ordinary law for every sufficiently large m},\\[2pt]
 \boxed{\,4m(A_m-B_m)+19B_m\ge0\,}
     &\text{unproved, sufficient for gaps almost everywhere with VT}.
 \end{array}                                                       \tag{216}
\]
In one vacuum use its continuum pairs and conclude a gap there. For the sufficient sign use every sufficiently large m, allowing occurrence arbitrarily late in the ordered cutoffs for each. A common gap gives eventual strict success. Full Maxwell passes the first and fails the second. **For the version in which the first sign itself distinguishes the interaction**, change the 0-end only in \(A_m-B_m\) to \(D_B^Y\) of (158),(160). Use \(D_B^E\) in the untouched \(B_m\) term and \(D_C^E\) at the other end throughout. Now even the first sign fails for the linear photon. Both Wilson assertions in (216) remain unchanged. There is still no relative calibration. Do not mix (123) at one occurrence of the 0-end with (158) at another.

**Proof.** To include an endpoint variant use also \(C'=(9,-4,-5,0)\). Write \(G_C(r,h)\) for the continuum cross pair at \(rn+he\), and similarly for \(C'\). Put \(y=h/r,\ u=\sqrt{r^2+h^2},\ p=(12y-5y^2)/(1+y^2)\). The polarized formula in §35.1 gives, with all readings on the right at u,
\[
 \begin{split}
 G_C(r,h) &= -72 V + 5p(P+Z+2V)+2p^2(P+V),\\
 G_{C'}(r,h) &= -36 V + (5p+p^2)(P+V).
 \end{split}                                                       \tag{217}
\]
Indeed at \(w=(n+ye)/\sqrt{1+y^2}\), the contractions with \(ww^\top\) of \(B,C,C',BC,BC'\) are \(p,5+2p,5+p,72-5p,36\) respectively. The two half traces are 72 and 36. In particular these formulas do not hold with the second row of (177), which was chosen for a different derivative. Thus \(G_C(r,0)=-72V(r)\) and
\[
  \partial_h G_C(r,0)=30\,\partial_h C_{D_*}(r,0),\qquad
  \partial_h G_{C'}(r,0)=30\,\partial_h C_X(r,0).                  \tag{218}
\]
Also **both** differences from zero offset are strictly positive for \(r\ge2a,\ h=a\) by (217), positivity of p and decrease of V.

The interchange of the small-offset calculation with a highly cancelling time filter needs justification. For \(G=D_*,X\) respectively let \(k_a^{\rm raw}\) be the cross spectral density for the difference in (217) divided by 30. This means the Fourier factor for the displacement e, **at time r along n**, with the zero-offset factor subtracted. If \(c_G\) is the corresponding density in (218) after division by 30, then
\[
                  |k_a^{\rm raw}-a c_G|\le C (aE)^2 v(E)         \tag{219}
\]
even before the invariant masses are integrated, after angular averaging. Indeed the two fixed Wick matrices in the n frame have bounded entries. Each of the two shell contractions is bounded by \(C E^4\) since every entry of R in §2 is at most \(2E^2\) in modulus. The Taylor remainder of the spatial character is at most \(a^2 q/2\). In either spin the averaged V polynomial is at least \((8/9)q E^2\). This also proves interchange for the linear term by heat domination, and identifies that term by (218) and Laplace uniqueness. At shell level use the same rotation proof on each invariant mass separately. In particular (219) uses neither bare spatial differentiability nor an unsigned estimate in the original time coefficients.

Replace \(S_a^G\) in (199) by this new difference with the factor \(1/30\). The error \(C z^2/m\) in the scaled multiplier is still absorbed by (198). Hence the entire proof of (200)–(202) applies. The proof of (206) also applies. On the compact part of (205) use the uniform \(O(z^2/m)\) error in place of the cubic one. On the rest of \(aE<\epsilon\) pay at most \(C\epsilon z\), harmless on reducing \(\epsilon\). Outside use the bound \(C(aE+(aE)^2)v\), integrable there with \(E^{-32}\). The integrable case at zero uses the same gamma mixture of the two strictly positive differences in (217). Consequently the ordered limit of
\[
                   \frac{m(A_m-B_m)}{-B_m}
\]
has lower limit at least \(30(10.01)/72>25/6\). The full Maxwell limit as m grows is \(5\Lambda/12\), between \(25/6\) and \(19/4\). A lower bound \(19/4\) buys \(57/5=11.4>\Lambda\) in (193), as required. The transfer uses (123) or (161) and §44.1 for the mixed separated pairs, always with a common square. The force version in the free model follows by §45.2 applied to this fixed set of Euclidean displacements. This proves (216).

**Exact variants.** In \(m(A_m-B_m)+k_m B_m\) the coefficient \(k_m=(5/12)(\Lambda+\eta_m)\) suffices with the margins of (193). The example in §59 applies also to (219) by the same errors. With \(C'\) in **both** rows of (215), the coefficient \(25\Lambda/42\) suffices with **no** margin under the extra curl hypothesis of §61. In that case the proved lower limit of the ratio is at least \(5(5.33)/6\). Both experiments use cross pairs. They are not assertions of positivity for the unmodified autocorrelation at \(3:2\).


## 63. How much of the remaining difference could angular positivity pay?

**PROVED for positive shells.** In the class using the two conserved stress shells, the marked Maxwell leading stress pair and the **positive prescribed trace amplitude**, the best possible universal lower limit in (206) for \(D_*\) lies between 10.01 and 10.03. In particular less than 0.02 more is available in that class, while the needed excess to reach the photon coefficient is over 1.33 from the proved bound. The same upper witness applies to (215) after multiplication by \(5/12\). It does not realize a local field theory or a Wilson measure. It tests the step **after** the claimed recovery by the Wilson forces. It is distinct from the all-orders, implementing mixture in §59.

For spin two and \(x=27/10\), define
\[
 R(x)=\frac{\displaystyle\int_x^\infty F(z)(z^2-x^2)^{3/2}
                            (12z^3+8zx^2)\,dz/5}
            {\displaystyle\int_x^\infty F(z)(z^2-x^2)^{3/2}
                            (2z^2+3x^2)\,dz}.
\]
Then \(R(27/10)<10.03\) by the finite calculation below. This is a mass at the scale **selected by a pulse**, not a proposed particle at a fixed mass.

Take \(a=1,\ m_i=2^{2^i}\), \(i\ge1\). To the Maxwell shell law with the required normalization add the following positive measures in the notation of §2:
\[
    d\rho_2^{\rm add}=\sum_i m_i^{-1}\delta_{x^2/m_i^2},\qquad
    d\rho_0^{\rm add}=c\,{\bf1}_{s\ge e^2}(\log s)^{-2}ds .
                                                                    \tag{220}
\]
The finite total mass of the extra spin-two law gives \(O(E^5)\) densities in all the stress readings, by homogeneity and the momentum measure, hence only \(O(r^{-6})\) at small r. It contributes no trace. For the scalar part put \(L=\log(1/r)\) and substitute \(s=y/r^2,\ E=v/r\). The scaled trace \(r^8 L^2 T(r)\) tends to
\[
          \frac{18\pi c}{4}\int_0^\infty e^{-v}
                    \int_0^{v^2} y^2\sqrt{v^2-y}\,dy\,dv .
\]
Indeed below \(s=1/r\) the unscaled trace is \(O(r^{-5})\) by bounding the square root by E, and above it \(L^2/(\log s)^2\le1\) tends pointwise in the scaled variables to \(1/4\). This uses the \(9s^2\) trace kernel. Choose c to give the prescribed amplitude. The other pairs have scalar contribution \(o(r^{-8})\) by the same dilation and bounded convergence with the factor \(1/(\log s)^2\) alone. Thus the ultraviolet stress leading terms and the logarithmically weighted trace start coexist with the spikes. The same bounds hold after a fixed number of scaled derivatives by inserting powers of the scaled momenta. There is no claim of satisfying the full hierarchy of short-distance tests.

At \(m=m_i\), the ith spike contributes order \(m^{-7}\) to \(I[g_m]\), with strictly positive leading coefficient. Its quotient for the scaled single-slip response tends to \(R(x)\) by (189), (198), (219) or the sine Taylor bound, and dominated convergence in z. For the raw quotient multiply this by \(30/72\). Every spike j contributes to the denominator and the absolute scaled numerator at most
\[
            C m^{-6}m_j^{-1}(1+x m/m_j)^{-20}.
\]
Indeed the underlying density is at most \(C m_j^{-1}E^5\), supported above \(x/m_j\), and the pulse squared is at most \(C(1+z)^{-32}\), with at most \(C(z+z^2)\) extra for the scaled numerator. For earlier spikes \(m/m_j\ge\sqrt m\), and for later ones \(\sum_{j>i}m_j^{-1}=O(m^{-2})\). The background contributes \(O(m^{-8})\) by its \(O(E^7)\) densities. This proves the upper witness with a **single fixed** law. The argument allowing m-dependent selected masses on an individual shell in §56 is consequently needed even for a fixed-law assertion.

**PROVED · Finite bound for the witness.** [sparse_shell.py](work/sparse_shell.py), [integer brackets](work/sparse_shell.log). This time put \(d=36-x\), \(z=x+dt\) on the finite part. Divide the integral by \(d^{5/2}\), leaving \(343 t^{3/2}((z+x)/49)^{3/2}\) times F and the respective polynomial. As in §56 use the upper Taylor bounds in the numerator and the lower in the denominator. Here the coefficients \(f_n\) for F in z can be computed without powering a polynomial. For \(a_j=(-1/16)^j/(2j+1)!\), use \(f_0=1,\ n f_n=\sum_{j=1}^n(65j-n)a_j f_{n-j}\) from \(A F'=64 A'F\) with \(A=\sin\sqrt{z/16}/\sqrt{z/16}\). Integrate a monomial of degree i against \(t^{3/2}\) by multiplying by \(2/(2i+5)\). The resulting upper numerator divided by \(d^{5/2}\) is below \(3452674/10^6\), the lower denominator in the same units exceeds \(344587/10^6\). The undivided numerator tail is bounded by \(4\int_{36}^\infty z^6 F(z)dz<79681/10^6\) by the upper polynomial at 36 and the tail calculation in §56.2. Use \(d^{5/2}>5120\) and discard the positive denominator tail. These three rational bounds give the stated strict comparison.

**FAILED · Consequence for this attack.** Even exact optimization of the per-shell bound cannot give (216). The obstruction is on the scale of the pulse, within the spin-two part of the response, and survives every unweighted short-distance sign implied solely by the stated leading asymptotics. Conversely (220) is no argument that the Wilson action has such a spectrum. Ruling out enough weight at these running masses must use something beyond the angular bounds and local force replacements.


## 64. Calculations and decision

**Checkpoint · Fifth session, closed.** [Source hashes](work/sources.sha256). The comparison against the previous manifest flagged only the findings index. Its old SHA-256 was a271cbced2126267334edca229e91fe5dbca72289a9f78dd16ddba66fbef4b69. The manifest now records the index through item 82. A lookup of 2745.md failed because this copy does not contain that file. The arguments use the specified VT results as hypotheses directly from [the local VT text](record/library/opus56-free-e.md#L132). Sections 53–63 are the new work, with the current summary above. No repository or record changes, external communications or purchases.

**Checks and limits.** One standard-library process at a time with thread counts set to one for the numerical work. No BLAS, Monte Carlo or large arrays. Peak memory was not instrumented. [Exploration](work/response_guide.py) and [log](work/response_guide.log) are numerical guidance only. [Lower certificate](work/shell_certificate.py) and [log](work/shell_certificate.log) and [upper witness](work/sparse_shell.py) and [log](work/sparse_shell.log) completed using exact integer or rational arithmetic. The scripts address different inequalities. They are not independent checks of the construction or of each other. For the cross identity the rotation in (208) and the Wick contractions in (187) give distinct routes to the linear coefficient. The local change of variables, spectral passage and finite calculations are written proofs subject to the indicated assumptions and have not had a separate referee.

[MixedSign.lean](work/MixedSign.lean), [MixedCertificate.lean](work/MixedCertificate.lean) and [SparseSign.lean](work/SparseSign.lean) are **unrun drafts**. No Lean executable used or kernel check claimed. In particular the larger exact reductions can need subdivision or other work before they check. The files target finite algebra and arithmetic only. Earlier drafts remain unrun. No build or test suite run on the supplied release.

**ARGUED · Stop.** The suggested averaged derivative now has a measured sign on the physical Wilson tails. The remaining estimate would have to be about the *distribution of the propagated response in invariant mass*, or some other dynamical consequence of the fixed physical action. Angular positivity, the exit estimates and exact local Laplacian identities have been used up in this comparison. The sparse witness is within 0.02 of the lower certificate and still far below the needed threshold. Another round of optimizing this bound, increasing the order of the pulse or modifying the one-link stencil has no demonstrated way to cross it. I would reopen with an independent estimate of the signed integral (183) relative to (184) at fixed physical a, sensitive to the scale lost in §60.

RESULT: PROVED conditionally that one-sign §2 holds with the integer and phase qualifications, and that the weaker sign (216) holds on the running SU(2) Wilson law even in a force version that fails for a photon. FAILED to prove the original eventual sign or a mass gap. The first unproved step on this route is the stronger sign 4m(A_m-B_m)+19B_m >= 0 at one fixed physical width for every sufficiently large m.

