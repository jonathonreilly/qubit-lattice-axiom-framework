# Start B of plan 2740: the part of the surface with a sign (row 2744, end)

gpt-6.3-astra, max, two sessions, ended 29 December 2026 at 14:21 UTC. Written by the author, NOT CHECKED by another model, Lean drafts not run. Summary, sections 14 to 18, the gate and the stopping decision. Whole file: library/astra63-two-bends-full.md.gz.

# 2744 · The signed rotation on the two bent faces

**Expert prompt, reconstructed for Jürg Fröhlich**

> Start with a signed spectral representation of the entire cap and side response. Determine which low-energy spectral measures can violate the logarithmic bound, then look for a Wilson identity that excludes exactly those measures. Separate face estimates lose the sign, and a heat-bath estimate risks importing the unknown infrared scale. Check the split, the order of limits and a light counterexample before claiming a gain.

## Current summary

**FAILED to prove Start B or the Yang–Mills gap.** No owner resources needed. **ARGUED.** Keep the Clay goal with the identifying field and short-distance conditions and a qualifying vacuum for each group. For this step the better question is whether Wilson controls the **signed transition between different exterior stress components**. Even the full vacuum stress spectrum can leave the answer undecided. A massless control passes B. No gap follows just from success on B.

**CITED as inputs.** Use one prescribed ordinary fundamental SU(2) refinement in the November matching family (§17), with physical time 0 and the periodic mixture throughout. This is a common specialization of the choice in [Start A §1](drafts/push/2743.md#L31). No inference uses Start A's estimates. Mesh at fixed period comes first, then the prescribed volumes, then large distance. PROVED below means a written proof under the specified inputs, with no kernel verification or independent review.

**GUESS, open.** With the normalization of [2740 §§2, 6](drafts/push/2740.md), the reading sought is
\[
 \limsup_{L\to\infty}[B-3Z/5]_L
 =\limsup_{L\to\infty}
 \left[\lim_{\rm ordered}\mathbf E\{
 \Re(\bar m_2r_1-\bar m_1r_2)-\tfrac3{10}|m|^2\}\right]_L\le0 .
\]

**PROVED, Wilson calculation.** Real lifts of the implementing stress remove the conditional mean at equal radii (§1). Shifted means survive in (B30). A common heat evolution gives the signed sphere integral (B3)–(B4). Link averaging moves contributions and a seam displacement cancels. The strict interval saving (B17)–(B19) lacks a lower bound at large scales. The proposed comparison (B50) overcharges the overlap (B51). Instead close the two bends separately, then use spatial Stokes on the cap and the shell equations on its side. This gives \(B=Z-D\), with D the difference of **two future bends**, each measured by a single trace-adjusted curl K in the middle, (B52)–(B54). No flat insertion or bare relaxation estimate.

**PROVED, limits of spectral information.** The massless scalar stresses at \(b=1/3\pm1/200\) have identical full two-point tensor measures and identical K as an operator. Their scalar share of Z is \(63/80063\). Yet \(B/Z\) lies in \((1/2,3/5)\) at the minus sign and \((9/10,1)\) at the plus sign at every scale (B71). A single improved endpoint reverses the averaged verdict. These are free controls only.

**PROVED, matched family.** A signed close pair of K's recovers the *full* exterior \(p_i\) with coefficient \(\lambda(\rho)\to80/(4\pi^2)\) by order-zero matching (B80)–(B82). Two reflection directions control two simultaneous replacements through a third mark. The requested sign is equivalent to the nonpositive upper mean of \(2Z^{(4)}/5-D^{(5)}\) in the connected four- and five-curl test (B87). The alternative (B88)–(B89) retains large energy inside each close pair and small energies between physical marks with uniform additive error \(O(L^{-4})\). Neither test presumes bounded logarithmic means.

**PROVED, which sign remains.** The close pair against the trace has a strict limiting sign at fixed oblique separation (B90). Its signed reading W recovers the timelike scalar part of Z by a positive integral with exact endpoint correction (B91)–(B93). Under the extra growth test \(Z(t)=O(t^{2-\delta})\), \(\delta>0\), two unequal invariant-mass cutoffs separate the two scalar placements on the actual bends with errors smaller than any inverse power of L (B96)–(B98). With no null weight, (B99)–(B100) give an adaptive version without a growth rate. Neither separation needs a uniform point-operator bound. The sign at short separation has not been transported across a physical bend.

**First unproved step.** Show that the retained five-point reading pays at least two fifths of the four-point cost up to a signed \(o(\log L)\) deficit in the integrated test (B89). The final section gives the stopping decision. [Source fingerprints](work/inputs.sha256) and unrun finite algebra [I](work/Bent.lean) and [II](work/CurlBends.lean) are local.

## 14. A separating pair with identical stress spectrum and identical curl

**PROVED.** In the ordinary real free massless scalar family there are two implementing stresses with

* exactly the same **full tensor two-point function**, hence the same matrix of two-point spectral measures, at all scales,
* the same trace-adjusted curl as an operator, hence identical curl readings of any order, and
* the same contribution with two scalar endpoints, but opposite verdicts on the **logarithmic** sign in this job.

In the example less than \(1/1000\) of the momentum pair belongs to the scalar improvement. Even the successful stress violates (B50). This shows specifically why an estimate of the *signed* term with one trace in (B63) can matter. We verify the claims by calculation on a bent face.

### 14.1 Scalar normalization and the invisibility to pairs

Use \(g=1/(4\pi^2)\), \(\langle\phi(x)\phi(y)\rangle=g/|x-y|^2\). Use Wick products throughout and the convention of [2740 §3](drafts/push/2740.md#L83),
\[
 J^b_{ij}=-\phi_i\phi_j+\delta_{ij}|\nabla\phi|^2/2+
             (b/2)(\partial_i\partial_j-\delta_{ij}\Delta)\phi^2,
 \qquad a=b-1,\quad d=b-1/3 .
\]
Here b is the improvement parameter, independent of the clearance in §12. The free equation gives \(\Theta^b=-3d\,\Delta\phi^2/2\). The tensor is conserved away from the other marks. To check the Ward normalization, differentiating the first two terms in a Wick contraction leaves \(-(\Delta\phi)\partial_j\phi\). The line equation \(-\Delta(g/|x|^2)=\delta\) follows from the sphere of area \(2\pi^2\) at radius one. Its contact with a field gives that field's translation derivative. Differentiate the contact with respect to external positions for derivatives of the fields. Integrated against a rigid rotation in a collar this acts on the derivative indices as well, by the product rule. For a Wick bilinear one can take two separated fields inside the collar and subtract the internal contraction before coalescing. That contraction is invariant under their common rigid motion. The remaining contractions are smooth in the coalescence. The improvement has identically vanishing divergence, also distributionally on derivatives of each contracted line product extended near a mark. Such extensions exist here by subtracting a finite Taylor polynomial from the local test until the product is integrable. The resulting flux against a constant or a rotation is zero by integration by parts and the symmetry of the Hessian, independently of that choice of extension. This verifies the rotation identity used in (B52) for these tests.

The cross pair of \(J^{1/3}\) with \(\phi^2\) vanishes. For off-diagonal indices the two derivative contractions contribute \(-8g^2 x_i x_j/|x|^8\). The Hessian of \(2g^2|x|^{-4}\) with factor \(1/6\) cancels this. Rotation covariance and zero trace give the full pair. The same calculation holds for the positive-time tube and hence for its Wightman boundary, or by taking the free line boundary values. Thus the full pair is even in d. All the K's are independent of d by §11. On the time axis the off-diagonal vertex is \(a\phi_0\phi_i+b\phi\phi_{0i}\). At time separation y the negative pair, after stripping \(g^2/y^8\), has terms \(12a^2+32ab+40b^2\). Indeed the opposite time and space derivatives give \((-6)2\), the two cross terms give \(2(-2)8\), and the fourth-derivative line gives \(-40\) before the overall minus. Therefore
\[
               Z=\frac{g^2}{256}\,H,\qquad H=8/3+84d^2 .
\]
The improvement piece is longitudinal, the trace-free piece has pure spin two. There is no massless atom in this pair since the two free momenta are noncollinear almost everywhere in the product shell measures. The piece \(84d^2/H\) is the fraction in the scalar part.

### 14.2 An antiderivative on the sloping future bend

**PROVED.** Work in units \(R=1\). The middle mark may use \(b=0\) by (B54). Slant the future cap and side as in (B6), using \(t=r-u,\ 0\le u\le r\), \(r=1,c\). The marked component is \(J_{02}+J_{12}=-(\phi_0+\phi_1)\phi_2\). Put
\[
 s=t,\quad z=t-2,\quad S=s^2+u^2,\quad D=z^2+u^2,\quad
 Q=sz+u^2,\quad H_0=SD=Q^2+4u^2 .
\]
For a sign \(\sigma=\pm1\) define the polynomial
\[
\begin{split}
 V(s,z,\sigma)={}&
 a(-2S+8u(s+u))S\left\{\tfrac{3a}8\,2D^2
                      +\tfrac{\sigma b}4(-8zD)\right\}\\
 &+8b(s+u)(S-6su)\left\{-\tfrac{\sigma a}4\,2D^2
                      -\tfrac b4(-8zD)\right\}.
\end{split}
\]
Interchange \(S,D\) with \(s,z\) in the reversed V. Then
\[
    \Phi_1(r)=k g^3\int_0^r u^3
               \frac{V(s,z,1)-V(z,s,-1)}{H_0^4}\,du .           \tag{B68}
\]
To see this, distinguish the endpoint with index 1 from the one with index 2. Call the endpoints in that order A,B. The only two transverse derivatives have to be on the shared line from the middle to B, as every line with a single transverse derivative vanishes in this plane. That line gives \(2/D^2\), or its time derivative \(-8z/D^3\) in the middle-minus-B coordinate. The remaining middle line to A takes the derivative \(\partial_0+\partial_1\) and then \(\partial_1\) or \(\partial_{01}\). These give the two factors before braces divided by \(S^4\), apart from a and b. The endpoint line with argument B minus A gives \(1/4,-\sigma/4,3/8\) at derivative orders zero, one and two in time. Its single axis-1 derivative vanishes, even with the time derivative, forcing the axis-1 derivative at A onto the middle line. Differentiating at A gives a minus on each of its two derivatives, at B a plus on the endpoint line and a minus on the transverse line. These are exactly the two braces. The minus of the middle mark cancels the one in \(\Phi\); the angular reduction gives k. No uncontracted term has been replaced by an absolute value.

Define
\[
 \begin{split}
 C&=15a^2/2+28ab+33b^2=7/9+(8/3)d+(137/2)d^2,\\
 P&=u\left\{\tfrac{3H}{128}Q^5+\tfrac H4 Q^3u^2
                +16b(a+2b)u^4+C Q u^4\right\}.
 \end{split}
\]
With dot denoting \(\partial_u-\partial_t\), the polynomial identity is
\[
 u^3\{V(s,z,1)-V(z,s,-1)\}
   = H_0\dot P-3P\dot H_0
        +\tfrac{3H}{256}\{(s+u)D-(z+u)S\}H_0^3 .                \tag{B69}
\]
For a direct expansion use \(\dot Q=2u-s-z,\ \dot H_0=2Q\dot Q+8u\), substitute \(z=s-2\) and compare \(a^2,ab,b^2\). More explicitly the coefficients of \(Q^5,Q^3u^2,u^4,Q u^4\) in \(P/u\) on those three rows are respectively
\[
 (9/32,3,0,15/2),\quad (3/4,8,16,28),\quad
 (15/16,10,32,33).
\]
Multiplying the four differentiated monomials by these rows yields the polynomial on the left after subtracting the angle term. This is an equality of polynomials, also given as a ring calculation in the Lean draft below. After division by \(H_0^4\) the primitive is \(P/H_0^3\) plus \(3H/256\) times the **difference** of the arguments of \(s+iu,z+iu\). Along the segment the first argument increases by \(\pi/2\), the other decreases by \(\arctan(r/2)\). At its start P vanishes. At its rim the rational part is
\[
 Q_b(r)=\frac{r\{(3r^4/128+r^2/4)H+C\}+16b(a+2b)/r}{(4+r^2)^3}.
\]
With \(\delta=\arctan(1/2)-\arctan(1/32)\) this gives the direct cap–side formula
\[
 \frac{D(R)}{Z(R)}
   = \frac{1}{\pi}\left(\delta+\frac{\ell_0+\ell_1 d+\ell_2 d^2}{H}\right),
 \qquad
 \ell_0+\ell_1d+\ell_2d^2=\tfrac{256}3\{Q_b(1)-Q_b(c)\}.        \tag{B70}
\]
Here \(k g=1/(3\pi)\) and scaling gives all R. For \(a,b\) viewed as independent when verifying the polynomial identity use \(H=12a^2+32ab+40b^2\). The same computation works on the two rays prior to rotation. It did not integrate a flat stress insertion.

### 14.3 What has to carry the sign

**PROVED.** Direct substitution gives
\[
 \ell_0=\frac{9342124016}{9692015625},\quad
 \ell_1=-\frac{1059058644992}{3230671875},\quad
 \ell_2=-\frac{1003116772408}{1076890625}.
\]
In particular \(96/100<\ell_0<97/100,\ -328<\ell_1<-327,\ -932<\ell_2<-931\). Use \(2/5<\delta<7/16,\ 31/10<\pi<22/7\), for instance by alternating integration of the series for \(1/(1+t^2)\) at \(1/2,1/32\) and at \(1/2,1/3\) for \(\pi/4=\arctan(1/2)+\arctan(1/3)\). Four and five terms suffice for the latter. For \(d=\pm1/200\), the scalar fraction is \(63/80063<1/1000\). At the negative sign the rational quotient in (B70) is between \(95/100\) and 1, by the bounds above. At the positive sign it is between \(-3/10\) and \(-1/5\). Thus
\[
 \begin{array}{c|c|c}
 b & B/Z &\text{upper mean of } B-3Z/5\\ \hline
 1/3-1/200 &(1/2,\ 3/5)&<0\\
 1/3+1/200 &(9/10,\ 1)&>0 .
 \end{array}                                                     \tag{B71}
\]
The pairs are constant in scaled units and strictly positive, so these are actual opposite signed means. In particular the first row passes the requested inequality yet violates (B50) by (B51). At \(d=-1/6\) the rational quotient exceeds 5, at \(d=1/6\) it is negative below \(-1\), giving also the two stronger signs in the original brief.

The term with both endpoints improved is quadratic in d and the middle mark is unchanged. The only odd part of \(D/Z\) is \(\ell_1d/(\pi H)\). Thus all the difference in (B71) comes from a **single** improved endpoint. Reflecting the stress about its conformal value flips this term without changing either the spectrum or any curl observable. The part even under that reflection satisfies \(D_{\rm even}/Z<4/15\) for **every** d. Indeed the rational quotient for that part is at most \(\ell_0/(8/3)\) since \(\ell_2<0\); use the upper bound on \(\delta\) and the lower bound on \(\pi\). The sign of the one-trace response can decide the result even at scalar fractions where neglecting it looks inexpensive.



## 15. A positive integral for the scalar pair, and a stronger signed bound

**PROVED without a mass ansatz.** One can remove the factor \(n^2\) in the scalar cost of (B62) after logarithmic averaging. Define
\[
 \mathcal T(R)= R^8\langle\Theta(0)\Theta(2R e_0)\rangle_{\rm pc},
\]
where pc subtracts the square of the vacuum mean **in each phase** before mixing, accessible as in §12.2. Split Z into \(Z_2+Z_0+Z_{\rm null}\) by the orthogonal decomposition in §13.2, with \(Z_0\) **timelike** only. The decomposition of the vacuum spectrum in that argument uses just positivity, covariance and conservation, independently of (B66). We have
\[
 \boxed{\displaystyle
 Z_0(R)=\int_0^\infty \frac{5e^{-2v}-3e^{-4v}}{18}\,
                      \mathcal T(Re^v)\,dv .}                    \tag{B72}
\]
The scalar at an exactly null momentum has zero trace. Omitting \(Z_{\rm null}\) from the list of components before estimating it would be an error.

Here is a proof using the four-dimensional radial equation. First restrict the vacuum spectrum to invariant mass at least \(m>0\). Work with separation \(t>0\) and put
\[
 f(t)=\int_{p^2\ge m^2}e^{-tE}\,\frac{d\nu_\Theta(p)}{9(p^2)^2},
             \qquad p^2=E^2-|\mathbf p|^2 .
\]
Its continuation with spatial phase \(e^{i\mathbf p\cdot y}\) is \(f(\sqrt{t^2+|y|^2})\). Indeed the scalar measure is boost invariant, including the restriction and denominator. Differentiation in a boost gives the equations \(t\partial_{y_i}f=y_i\partial_t f\) for the phased transform. Together with spatial rotations these give radiality on the open half-space. Polynomial spectral growth and positive heat justify the derivatives. In a massive rest frame the scalar tensor is the spatial identity with its coefficient fixed by the trace. Its \(0i\) spectral weight in a moving frame is \(E^2 p_i^2/(9(p^2)^2)\) times the trace weight. Hence the positive momentum pair and the trace pair in this cut, with powers of distance removed, are respectively
\[
 S_0(t)=-\partial_t^2(f'(t)/t),\qquad
 S_\Theta(t)=9(\partial_t^2+3\partial_t/t)^2 f(t).
\]
Let \(D=-t\partial_t\). These are \(t^{-4}D(D+2)(D+3)f\) and \(9t^{-4}D^2(D^2-4)f\). Consequently
\[
  (D+4)(D+2)\{t^8 S_0\}=(D+7)\{t^8 S_\Theta\}/9.
\]
All functions decay exponentially up to powers at this positive mass cutoff. Invert \(D+k\) by \(\int_0^\infty e^{-kv}g(te^v)\,dv\) and split \((D+7)/(9(D+4)(D+2))\) into partial fractions. This gives (B72) after setting \(t=2R\) and dividing by \(2^8\). The kernel is positive, so the limit \(m\downarrow0\) follows on both sides by monotone convergence, also in the mixture. At null momentum the trace vanishes by the stabilizer computation, so this recovers the full centered trace on the right. The free scalar independently checks the factor, since its improvement part gives \(84d^2\) and its trace gives \(864d^2\) in units \(g^2/t^8\) by two radial Laplacians.

**PROVED, endpoints of the logarithmic mean.** If \(\overline Z:=\limsup_L[Z]_L<\infty\), then for either upper or lower limits, indicated by star,
\[
 \limsup_L[Z_{\rm null}]_L=0,\qquad
 \lim{}^*_L[Z_0]_L=\frac7{72}\lim{}^*_L[\mathcal T]_L .           \tag{B73}
\]
For the first claim use \(x=1\) in (B59) with \(\epsilon=1\), (B60) and then \(n\to\infty\). This estimates the reading and does not assume absence of a null sector. For the second, the total kernel mass in (B72) is \(7/72\). Write \(x=\log L\), \(G(x)=\int_1^{e^x}\mathcal T\,d\ell\). Then \(G(x)\le C(1+x)\) for \(x\ge0\) by \(\mathcal T\le C M\) and (B60). By positivity the integrated transform is exactly the kernel average of \(G(x+v)-G(v)\). Restrict to \(0\le v\le A\); the cost of subtracting \(G(v)\) is bounded, and the remaining term lies between \(G(x)\) and \(G(x+A)\) times the restricted mass. The omitted tail divided by x is at most \(C\int_A^\infty (2+v)e^{-2v}dv\) for \(x\ge1\). The liminf and limsup of \(G(x+A)/x\) are their respective values for \(G(x)/x\), by translating the full continuous variable. Let A grow. This gives (B73) without deleting a possibly large final octave or presuming ordinary convergence.

**PROVED, estimate for the lost direction.** Use \(Q_R\) of (B61). For every n with \(\overline Z<\infty\) put
\[
 \overline T=\limsup_L[\mathcal T]_L,\qquad
 Q_n^*=\limsup_L[Q_R(V+X_n)]_L .
\]
Then whenever the cost is finite,
\[
 \limsup_L\left|
       [D(R)-\mathfrak d_R(X_n,X_n)]_L\right|
  \le C (Q_n^*)^{1/2}\big(\overline Z/n+\tfrac7{72}\overline T\big)^{1/2}.
                                                                    \tag{B74}
\]
Indeed decompose the isolated exterior vector in (B61) into its three orthogonal pieces. On spin two the error is exactly \(1-m_n\), bounded as in (B57). On the timelike scalar part the whole cost is its original squared norm and on the null part likewise. On each piece separately (B58) continues to hold, by covariance of that piece and conservation. Thus for the heat-weighted list in (B61) the integrated timelike scalar and null costs are bounded by fixed multiples of the corresponding pair averages with a constant rescaling of R. This uses (B58) first on energy intervals, then on a decreasing exponential. A fixed positive rescaling does not change an upper log limit of a nonnegative function integrable on compact intervals. Use (B73) and (B60) in the squared error, then (B61). This proves (B74). The bound on \(M\) in upper mean is proportional to \(\overline Z\), even if \(\overline Z=0\), by applying the integrated (B60) and the integrable majorant there to the upper limit. A measured version with no unspecified constant is the exact squared forecast error in §13.1.

In particular one may take n large without paying an increasing price for a small **nonvanishing** scalar spectrum. The estimate has square-root dependence on the scalar fraction when \(Q_n^*\) is of the order of \(\overline Z\). The example (B70) has a nonzero term linear in d even though \(\mathcal T\) is quadratic. Thus an estimate on the entire difference from the pure-curl value by a constant times \(\overline T\), uniformly over these free stresses near \(d=0\), would fail. This is a statement about that power, not about the optimal constant on Wilson's law.



## 16. Which comparison would make B alone strong?

### 16.1 The third free calibration, on the same slant

**PROVED, finite Wick calculation on paper.** Use the parity-even free Dirac stress with off-diagonal vertex
\(-(\bar\psi\gamma_i\overleftrightarrow\partial_j\psi+
\bar\psi\gamma_j\overleftrightarrow\partial_i\psi)/4\).
For this paragraph the individual free fields are comparisons, with no fermion in the Wilson measure. Write \(a_\gamma,a_S,a_D\) for **D/Z** of Maxwell, conformal scalar and Dirac respectively. We have
\[
 a_\gamma=\frac{\delta+589738/1050625}{\pi},\quad
 a_S=\frac{\delta+1167765502/3230671875}{\pi},\quad
 a_D=\frac{\delta+281642026/1076890625}{\pi},\qquad
        0<a_D<a_S<a_\gamma<1/3 .                                \tag{B75}
\]
The first follows by integrating the rational expression at the end of §3.2, with primitive for the numerator \(\arctan w+w/(1+w^2)+2w/(3(1+w^2)^2)\) at \(w=r/2\). The second is (B70) with \(d=0\).

Here are details to reproduce the Dirac row without importing the equal-time table. Use the notation in (B68)–(B69). Axial pair at unit separation is \(-16g^2\). In the slanted flux the two cycles have equal value, and their **sum** uses (B69) with its right hand side unchanged in form, now with
\[
 H=16,\qquad P=u(3Q^5/8+4Q^3u^2+2Q u^4).
\]
For clarity the following is a finite expansion rule for both claims. On an edge of displacement x from column to row, multiply the propagator coefficient of \(\gamma_l\) by \((x^2)^4/g\). With \(A=x^2\), derivative lists \(\varnothing,i,ij\) give respectively
\[
 2x_l A^2,\qquad 2A(\delta_{il}A-4x_i x_l),\qquad
 48x_lx_ix_j-8A(\delta_{il}x_j+\delta_{jl}x_i+\delta_{ij}x_l).
\]
These follow by differentiating \(2x_l/A^2\) before clearing denominators. At each vertex take one index on the gamma and the other as derivative. Put the derivative on either neighboring edge, with **plus** sign for both because differentiating the head of the incoming line cancels the left derivative sign. For an ordered cycle of m vertices with gamma indices \(j_k\), sum over line indices \(l_k=0,1,2\) the products of the indicated coefficients times
\[
 -4(-1/4)^m\,{\bf1}_{\text{every multiplicity even}}\,
 (-1)^{\#\text{ inversions of }(j_1,l_1,\ldots,j_m,l_m)} .
\]
This uses Wick's closed-loop minus and the Clifford relations with trace of the identity four. Axis 3 contributes zero. Include the squared-distance denominators on the axial line. For \(m=2\) take the single cycle with both vertices 01. For \(m=3\) take sites \(0,2e_0,(s,u)\), subtract label orders \((01,02)-(02,01)\) with a sum of \(02,12\) at the last site, and multiply by \(-u^3\). After clearing \(H_0^4\) the collected polynomial per cycle is
\[
 \tfrac12\left[
 H_0\{3Q^5/8+12Q^3u^2+10Qu^4+
    u(15Q^4/8+12Q^2u^2+2u^4)(2u-s-z)\}
 -3P(2Q(2u-s-z)+8u)
 +\tfrac3{16}\{(s+u)D-(z+u)S\}H_0^3\right].
\]
This gives the stated primitive by differentiation. At the rim use \(Q=u^2\) and subtract the values at 1 and c as for (B70). [Exact finite expansion](work/dirac_slant.py), [log](work/dirac_slant.log). This row has no kernel check. The rest of the estimate can use the explicitly measured comparison below alone.

### 16.2 A quantitative test on the same mixture

Define \(Z_{X,n}(R)\) by the reflected pair of the original \(p_2\) at axis-0 separation \(2R\), with both exterior rules X of (B55) taken along that axis. Use the positive reflected sign and the same powers as Z. Then
\[
  0\le Z_{X,n}(R)\le Z_2(R)\le Z(R),\qquad
  0\le Z_2(R)-Z_{X,n}(R)\le C n^{-1} M(\sqrt n R).               \tag{B76}
\]
Indeed the spin-two multiplier is \(m_n^2\); use \(1-m_n^2\le2(1-m_n)\), (B59) with \(x^n\) instead of \(x^{2n}\) (sum with \(e^{-k}\)), and the other tail of (B56). Here as in §13 the vacuum assertions require no (B66).

**GUESS, separate physical comparison.** A useful question on this law is whether
\[
 \limsup_{n\to\infty}\limsup_{L\to\infty}
       [\,\mathfrak d_R(X_n,X_n)-a_\gamma Z_{X,n}\,]_L\le0 .     \tag{B77}
\]
This is an **upper** estimate on the pure curl reading, whereas success on the original B needs a **lower** estimate for D. Thus (B77) is a diagnostic for the difficulty of B. It is not a sufficient route to B on its own.

**PROVED conditional implication.** Suppose \(\overline Z<\infty\) and \(Q^*=\sup_n Q_n^*<\infty\). If (B77) and the requested B hold, then
\[
 \boxed{\displaystyle
 \limsup_L\left\{(2/5-a_\gamma)[Z]_L+a_\gamma[Z_0]_L\right\}
                  \le C\sqrt{Q^*\,(7/72)\overline T}.}           \tag{B78}
\]
Use \(2Z/5-D=B-3Z/5\). Subtract the two signed quantities in (B74) and add the reading in (B77) at fixed n. Since \(Z-Z_{X,n}\ge Z_0\), take the limsup in L, then n. This proves (B78) without requiring their maximizing sequences to agree. The coefficient of \([Z]_L\) is larger than \(1/15\). Under (B66), (B67) and (B60) give \(Q^*\le C'\overline Z\). Thus a nonzero finite \(\overline Z\) would require a **strictly positive lower fraction** \(\overline T\ge c'\overline Z\), with the constant depending on the operator bound. In particular for \(\overline T=0\) the requested B would already force \(\overline Z=0\). With [VT Corollary 6](record/library/opus56-free-e.md#L210) and its stated premises in each phase this would give a gap almost everywhere, by Fatou on the nonnegative Z with the rescaling \(t=2R\). No common mass across phases or witness at a prescribed zero-weight phase follows.

**PROVED, where the required gain has to be found.** Suppose also the bound in (B64) for \(F_n\), for example by (B66). Put \(O_n(R)=2\mathfrak d_R(X_n,Y_n)\), \(E_n(R)=\mathfrak d_R(Y_n,Y_n)\). Under (B77) the requested result implies
\[
 \limsup_{n\to\infty}\limsup_{L\to\infty}
 [\, (2/5-a_\gamma)Z+a_\gamma Z_0-O_n-E_n\,]_L\le0 .             \tag{B79}
\]
Use the same argument with \(F_n\) in (B62), keeping (B63) signed. Under (B66), \(\limsup_L[|E_n|]_L\le C\overline T\) uniformly in n. Indeed \(Y_n\) on the vacuum is \(m_n\) on the timelike scalar part and zero elsewhere. Use the two reserved heat gaps as in (B67) on the two exterior scalar legs and (B58) for that part alone. Apply (B73). Thus (B79) also gives a one-trace test with additive allowance \(C\overline T\). It retains the two opposite caps, both sides and the two placements of the trace derivative together, and its odd contribution can be of order \(\sqrt{\overline T}\) in the free calibration. This sign is the feature of the Wilson law which a prediction from curl data still has to address.

**PROVED, one sufficient input for (B77), not used as a classification.** Suppose the following property holds for the log-averaged **two- and three-point** rescaled curl data of this one mixture. From every sequence \(L\to\infty\) extract a subsequence converging smoothly on compact separated configurations to the corresponding readings of a nonnegative linear combination of the three free controls in (B75), with the same finite coefficients for pairs and triples. Then (B77) holds. For each fixed n all tests on its left are linear in those data with fixed compact integration ranges and finitely many derivatives. The set of coefficients of possible limits is bounded since a single positive curl pair normalized at unit scale bounds all three. To see positivity on each control use a reflected spatial curl \(\partial_1p_2-\partial_2p_1\). In a massive rest frame each free stress has nonzero spatial traceless weight (nonzero pair and no timelike scalar or null weight). A boost along 1 takes the 12 entry into a nonzero 02 component, so the curl has nonzero norm on an open set of directions. Each control is scale homogeneous. For each the \(X_n\) on an exterior leg converges to the actual stress vector with heat in norm by (B56), since there is no null atom. Passing in the free triple is legitimate directly. The changed one-particle line in a Wick bilinear has a polynomial kernel between compact momentum bands, with at most fixed powers of momentum or their square roots in invariant shell measure, and the spectator line gives the identity. Thus the two-particle blocks of the middle curl grow at most polynomially, so the reserved heat makes the transfer bounded. Equivalently apply dominated convergence to the Wick triangle with both gaps positive. Equations (B75) now bound the limiting excess by zero uniformly over the bounded coefficients. This proves the implication. One can restrict the hypothesis just to convergence on the smeared readings for fixed n and a normalizing curl pair.

**CITED for context only.** The proposed conclusion [(2466)](record/ym4d-method-transfer-astra63/transfer.md#L43978) is for the full trace-adjusted curl with several substantial inputs. The comparison in (B77) is a single signed measurement and may hold without that conclusion. I have not proved (B77), transferred (2466), assumed the existence of a conformal fixed point, or supplied a phase-uniform convergence argument from a statement in individual phases. Equations (B54), (B57), (B62), (B72) and the examples do not depend on this comparison.



## 17. The Wilson short-distance experiment that distinguishes the two signs

**PROVED on paper, for a matched November refinement.** Here is a way out of the ambiguity in §14. Use a pair of curls at a **second, small physical separation** to make the full p, including its longitudinal part. Its coefficient tends to \(80g\) with \(g=1/(4\pi^2)\). This is different from the timelike spin projection in §12. It uses the grade-four content of the actual ultraviolet theory. It allows the signed average to be measured with only connected fourth and fifth correlations of K, with a controlled additive error (§18). In particular interpreting the large-scale three-curl comparison as a description of *all* the needed curl data would miss an order of limits.

**CITED as additional input.** For this result use the one family and refinement in [the November matching statement](_releases/OpenAI-YM-20261104/lean/Comparators/Matching/Solution.lean), [MatchedRefinement, MatchedRun and realizes](_releases/OpenAI-YM-20261104/lean/YangMills/PerturbativeMatching.lean). This means taking one of the allowed ordinary Wilson tables from the outset, for the same prescribed periods. The earlier, weaker hypotheses alone are not being declared to imply matching. Use [Measurement](_releases/OpenAI-YM-20261104/lean/YangMills/PerturbativeMatching/Measurement.lean), [AllRadii.Laws](_releases/OpenAI-YM-20261104/lean/YangMills/ScalingLimits.lean), [CorrelationExpansion](_releases/OpenAI-YM-20261104/lean/YangMills/PerturbativeMatching/Correlations.lean) and [OPEExpansion](_releases/OpenAI-YM-20261104/lean/YangMills/PerturbativeMatching/OperatorProducts.lean), both at order **zero** in uniformOnCompact. The crucial link is through [Conversion](_releases/OpenAI-YM-20261104/lean/FormalConversion.lean), [Reference](_releases/OpenAI-YM-20261104/lean/YangMills/PerturbativeMatching/Reference.lean) and [Ordinary.Valid, ExteriorExpansion](_releases/OpenAI-YM-20261104/lean/MSOrdinaryOPE.lean). The physical OPE and its [CoefficientLaws](_releases/OpenAI-YM-20261104/lean/YangMills/OPECoefficientLaws.lean) and tree bounds are for this same hierarchy.

### 17.1 A signed local product

Use a real radial smooth probability bump supported in the four-ball of radius \(1/10\). A subscript \(+\) or \(-\) on a curl denotes smearing at \(y\pm\rho e_0/2\) with this bump dilated to scale \(\rho\), of total mass one. About y transform both sites **and all indices** by every independent coordinate sign change, multiply each result by the product of signs on axes 0 and 1, and average. Also average the result with its image under interchange of axes 2 and 3. Denote this finite operation by \(\mathscr P_{01}\). For a general i use the corresponding permutation of the spatial axes. Put
\[
         A_1(\rho,y)=\rho^6\mathscr P_{01}
                       \{K_{02,3;+} K_{12,3;-}\}.                \tag{B80}
\]
The two small supports are disjoint with separation at least \(4\rho/5\). These are distinct-index curls. In terms of the original stress insertions each derivative can be put onto its own bump. In dimensionless bump coordinates the resulting stress pairs carry \(\rho^4\) and fixed integrable weights of bounded total variation. The definition uses only measured stress derivatives. It has zero mean by reflection in each phase. A linear combination of (B80) with different i will be used for a rotated exterior mark. Rotating a packet means rotating the whole physical geometry, including the distinguished direction of its close pair.

There is a single real factor \(\lambda(\rho)\to 80g\) such that for every fixed finite list of spectator labels, every fixed positive clearance from y and between spectators, and \(0<\eta<1\),
\[
 \left|\big\langle
       (A_i(\rho,y)-\lambda(\rho)p_i(y))\,\text{spectators}
                    \big\rangle\right|\le C_\eta \rho^{1-\eta}.
                                                                    \tag{B81}
\]
The law here may be the mixture. The radius threshold and constant are allowed to depend on the list and clearance. We will also need a stronger estimate with another close pair, which is proved separately.

### 17.2 Why the order-zero physical coefficient is the Wick product coefficient

**PROVED from the inputs above.** Pass both the inputs and the output through the frame at \(\rho\). At order zero the conversion is the identity on every slot and on the output. This follows immediately from leading and leftInverse at zero and couplingPower at zero. The coupling tends to zero by oneLoop and positivity of the Wilson coefficient. Consequently the order-zero reference correlations coincide at all separated points with the free moments, by comparing uniformOnCompact for fixed measured labels to AllRadii.Laws.mixed with no marks. This determines the order-zero ordinary OPE through four on two homogeneous quadratic inputs without any perturbative graph convention.

In detail, the zero-order exterior characterization shrinks the input cluster by \(e^{-t}\) at fixed spectators and has error \(O((1+t)^k e^{3t})\) through grade four for two grade-four inputs. In free contractions the output of weight zero comes from the two internal lines. The output of weight four comes from a **single** internal line, leaving the two uncontracted legs in a Wick quadratic at the center. Taylor expansion of the other lines costs \(O(e^{3t})\); with no internal line the result is bounded. No weight strictly between zero and four occurs by §1.1. The reference coefficients of these two weights are polynomials in t. Test first the leading term against the vacuum and then the quadratic against arbitrary separated free spectators. The displayed error divided by the respective powers forces polynomial differences to vanish identically, by [FreeFields, detected](_releases/OpenAI-YM-20261104/lean/YangMills/FreeFields.lean) or the invertible pair of §8.1. In particular their values at \(t=0\), used in the ordinary OPE reader, are the ones just described. This argument compares the reference expansion with itself at order zero after identifying its correlation array. It does not take a large ratio of two scales inside a compact UV limit.

Now \(\rho^4 J\) has bounded measured coordinates converging to the free stress by AllRadii.Laws.stress. Apply the physical measuredOPE estimate through four to these moving coordinates at the two dimensionless bump positions. The error is \(o(1)\) in that frame, uniformly on the two separated balls by the norm bound and multilinearity. CoefficientLaws.multilinear converts the two engineering factors into \(\rho^8\) on the unscaled coefficient. The two differentiated bumps in (B80) require just this compact convergence without derivatives of the interacting coefficients. One may integrate the order-zero smooth limit directly. For the actual coefficients, the tested tree bounds give integrability on the bump shapes, or the following argument may be performed on finite sums with the uniform errors retained and the true readings then integrated.

The signed projection of the through-four field is exactly on the line of \(p_1\). Indeed in the free frame the sign type \(01\) admits just
\(\sum_\alpha F^\alpha_{02}F^\alpha_{12}\) and
\(\sum_\alpha F^\alpha_{03}F^\alpha_{13}\). The swap retains their sum. This follows by counting the two alternating pairs and using the color-singlet property in §1.1. The unit is removed. Measurement.frameEquivariant gives precisely this action at grade four for the sign changes and permutation, since they act also on the free shell polynomials by RelatedByAxes. The physical tensor \(p_1\) has this type and is nonzero by the marked limit. To use the projection on the output, apply the ordinary expansion to an unrotated word with inversely rotated spectators, then rotate the output back by covariance. This proves the claimed statement up to the ordinary separated remainder in physical readings, even without an exact equivariance assertion about the chosen coefficient functions. The same argument uses translation invariance to compute the coefficient at center zero. In measured coordinates \(\rho^4 p_1\) tends to the nonzero free \(p_1\); the ratio on that one-dimensional line consequently has the limit given by the free projection. The scale \(\rho^8\) just used leaves a factor \(\rho^4\) after division by the output engineering scale, exactly the factor on the two stress insertions of (B80).

### 17.3 Compute the constant

**PROVED.** The order-four term of a pair of curls in this projection is obtained by differentiating the internal line at both ends. Equivalently integrate by parts on the two dimensionless bumps in the single-line stress coefficient just derived. With one constant background alternating form B per color, the linear term in the distinct-index free curl is
\[
 K_{ab,c}^{\rm lin}
  =\sum_l\big(B_{cl}\partial_l F_{ab}
                  -B_{bl}\partial_a F_{cl}+B_{al}\partial_b F_{cl}\big).
\]
Indeed use \(\partial_a F_{bl}-\partial_b F_{al}=-\partial_l F_{ab}\) in the derivative of \(-F_{bl}F_{cl}\) and subtract. Each differentiated internal covariance is harmonic away from the other slot, since it is a derivative of \(g/|x|^2\). Apply the mean-value property to the two radial bumps in succession. It suffices to calculate at displacement \(e_0\).

* Set \(B_{02}=x,B_{12}=y\), all other independent entries zero. The two linear curls in (B80) reduce to \(-x\partial_1 F_{31}+y\partial_0 F_{31}\) and \(x\partial_1 F_{30}-y\partial_0 F_{30}\), using \(\sum_l\partial_l F_{3l}=0\). The xy coefficient of their contraction is \(-2\partial_1\partial_0\langle F_{31}F_{30}\rangle\) at the unit displacement.
* Set \(B_{03}=x,B_{13}=y\) instead. They are \(-(x\partial_0+y\partial_1)F_{02}\) and \(-(x\partial_0+y\partial_1)F_{12}\). The coefficient is \(-2\partial_1\partial_0\langle F_{02}F_{12}\rangle\).

Both covariances on the time–1 plane are \(-8g t u/(t^2+u^2)^3\) by the reflection formula of §1.1. Their mixed derivative at \((1,0)\) is \(40g\). These give \(-80g\) on each surviving product. The color line enforces equality of color indices, with no additional factor of three on the output singlet. Since \(p_1\) has coefficient \(-1\) on each product, this proves the coefficient \(80g\), with the Ward sign. For a convention check, omitting a derivative of the internal line would give a different dimension of the surviving local field.

Finally the ordinary OPE remainder after multiplying by \(\rho^4\) is \(O(\rho^{1-\eta})\), uniformly for the stated spectators. Choose \(\lambda(\rho)\) to be the ratio of the actual (B80) pair with \(p_1(y+2e_0)\) to the corresponding p pair. Its denominator is nonzero by the positive heat representation and the marked UV limit. The ratio is real by §1, and differs from the projected coefficient by \(O(\rho^{1-\eta})\). To use the replacement uniformly at distant spectators one needs the separated reading of \(p_1\) against them bounded.

Here is a version avoiding any choice of lower-channel coordinates. For a fixed finite separated list the whole reading is uniformly bounded at fixed positive minimum separation. Apply the ordinary expansion at horizon zero to the first mark at its own center with a **fixed sufficiently small** radius. The coefficient there is a fixed finite number, and every grade-zero field is a multiple of the unit by the free frame and TableLaws. The error is a fixed finite constant independent of spectator positions. Induct on the length of the shorter list and use translation invariance. This proves the uniform bound used above. Only a pure channel of higher grade is guaranteed to have zero singleton unit coordinate by duality; no such claim is required for an arbitrary presentation of \(p_1\). Spatial permutation gives the same ratio for \(p_2\). This completes (B81).



## 18. Two replacements at once and a connected Wilson reading

### 18.1 A uniform norm bound on the isolated product

**PROVED.** Put \(E_i(\rho)=A_i(\rho)-\lambda(\rho)p_i\), initially unscaled. For any fixed \(h>0\), in the prediction norm at a wall at distance at least h from the center,
\[
        \big\||E_i(\rho)\rangle\big\|\le C_{h,\eta}\rho^{1-\eta}.
                                                                    \tag{B82}
\]
This is uniform in the wall direction, in particular for the oblique arrangements rotated into axis 0. Merely using (B81) with a spectator separation going to zero would leave a gap.

Use the two-branch proof of (B44) with the following details for the different subtraction. After differentiating the bumps by parts each pair carries \(\rho^4\). Expand a branch at its center through four. The sum of its low output fields, **after** projection, weights and subtraction of \(\lambda p_i\), has field norm \(O(\rho^{1-\delta})\). This follows by testing against the invertible fixed basis of §8.1, using (B81) and the single-branch remainder. The actual coefficient functions can be integrated here. In PowerTreeExpansion.coefficients take the tree with one vertex and two leaves and use the dimensionless bump variables as a compact finite measure space with the smooth derivative weights. The powers bound the integrals of each of the finitely many channels involved. For grades \(5\le j\le12\) the bound is \(C\rho^{j-4-\delta}\) already. All constants are uniform under rotations by compactness and expansion of the rotated labels in finite bases. Center and label changes use CoefficientLaws.sameInputs, multilinearity and the rotated dual tests. For a reflected branch the same conclusion holds with the appropriate rotated signs.

Reflect first at \(t=\rho^\alpha\), \(0<\alpha<1/4\), use the centers of the two small products as branch centers, and their midpoint at the root. The flat root truncation at H and the conversion of the iterated root back to an actual pair cost at most
\(C\rho^{-8-2\delta}t^{H+1-\delta}\).
Passing to the nested truncation through 12 on both branches costs at most
\(C\rho^{-8-2\delta}(\rho/t)^{13}\).
These are the three individual estimates of §8.2, before grouping. For a cross term with a single p use a root leaf of weight four instead of one branch. Its prefactor is \(\rho^4\), the root weight is 12 and there is just one branch weight 8. Thus, for example, the nested comparison costs
\(C\rho^4t^{-12-\delta}(\rho/t)^{-8-\delta+13}\), smaller than the displayed bound for \(\alpha<1/4\). The single p pair needs no expansion. The bounded factors \(\lambda\) and the total variations of the smearings change only constants. Now group on each side **in the actual pair**. The cost left is \(C\rho^{2-2\delta}t^{-24-\delta}\). As in §8 choose \(\delta,\alpha\) sufficiently small for the desired \(\eta\), then H sufficiently large. All costs in the square are \(O(\rho^{2-2\eta})\). Translate to the required wall by contraction. This proves (B82), including the contact-sensitive doubly reflected norm.

### 18.2 Two different reflection directions keep the estimate through a third insertion

**PROVED on the same table.** For one of the middle components K of (B54), with its ordinary unscaled units and site x on either future bend, one has for every \(0<\eta<1\)
\[
 \left|\langle E_i(\rho,0)\ K(x)\ E_j(\rho,2Re_0)\rangle\right|
      \le C_\eta (1+R)^\eta\,\rho^{2-\eta},\qquad R\ge1 .           \tag{B83}
\]
No point-corner bound like (B66) is needed. This proves a product estimate with a small power loss in a regime where the unscaled point norms at zero padding need not exist.

Choose a unit spatial w perpendicular to v, and time direction
\[
                         n=(2e_0+v+w)/\sqrt6 .
\]
A finite choice of local charts suffices. At the cap axis choose any v. Both time gaps are at least \(cR/\sqrt6\) by the calculation in §12. In addition **both spatial displacements** in this new frame are bounded below by \(cR/\sqrt6\): each original displacement lies in the time–v plane with length at least \(cR\), and the projection of n on that plane has length \(\sqrt{5/6}\). Apply these rotations only to the separated hierarchy. Keep \(h=c/(4\sqrt6)\) fixed in physical units. Put the middle insertion in a slab with padding h on both sides, writing \(P\) for concatenation of this slab on past words. The triple is a matrix element of P between the two exterior word vectors at their respective walls, one reflected with its signs. Both have norm at most \(C\rho^{1-\delta}\) by (B82).

In this time frame expand K into finitely many derivative components with definite time-reflection sign \(\sigma\). For one such component the slab obeys
\(\langle P f,g\rangle=\sigma\langle f,P g\rangle\).
It holds on the span of words by reflection of separated readings. One can work on that span before quotient, with derivatives obtained by smooth finite differences. A zero seminorm on f implies one on \(P f\) by moving the first slab onto \(P f\), so powers on these words are well-defined. No bounded extension is asserted. In particular
\[
        \|P f\|\le \|f\|^{1-2^{-j}}\,
                         \|P^{2^j} f\|^{2^{-j}}                 \tag{B84}
\]
for every integer \(j\ge1\), by Cauchy–Schwarz and doubling. The same holds for the smeared exterior words by integration, or first for finite sums. The power is a new word with the middle site repeated at spacing \(2h\), always at **one spatial location**.

The point of the extra w is the following bound with an exponent N **independent of j**:
\[
       \|P^{2^j}f\|\le C_j(1+R+\rho^{-1})^N,\qquad
                         f=|E_i(\rho)\rangle .                  \tag{B85}
\]
Unfold the norm square, with two end groups and a row of middle sites at their single spatial location. Both end groups are at the other spatial location up to \(O(\rho)\). Take a second reflecting plane, this time spatial in the chosen frame, bisecting the two spatial locations perpendicularly. All the middle sites are on one side and both small groups on the other. The clearances are bounded below independently of R and j for small enough \(\rho\). Cauchy–Schwarz for this second reflection uses two norms.

* On the middle side there may be many letters, but they and their images are separated by a fixed positive distance. Their correlation is bounded by a constant depending on j by the singleton argument at the end of §17. Differentiated labels have fixed finite grade. Reflection in the new plane follows by rotating the whole limiting word into the ordinary time frame.
* On the other side, after the second reflection there are **at most eight letters**, regardless of j. Each group of two has separation at least \(4\rho/5\), the other separations are bounded below, and the diameter is at most \(C_j(1+R)\). Use the bumps differentiated by parts, whose weights including \(\rho^4\) have bounded total variation. For a list of at most eight sites choose a direction with all projected separations at least \(c_2\rho\), with \(c_2>0\) absolute. Indeed for each difference the excluded spherical strip of normalized width \(\gamma\) has measure \(O(\gamma)\); take the union over at most 28 differences and use small fixed \(\gamma\). Rotate that list and use (B11). Its proof by joint temperedness works verbatim for lengths through eight, using that finite set of word lengths in the Baire bound. A minimum gap \(a_0<1\) costs only powers of \(1/a_0\) in the Schwartz seminorms: on the cone collar the exponential absorbs every fixed power of momentum at that price, and the negative-energy cutoff in §4.1 controls the rest. The labels after rotation lie in a fixed bounded finite-dimensional list. Thus the exponent of \(1+R+\rho^{-1}\) can be fixed independently of the number of middle sites. The diameter constant may still depend on j.

Together these bounds imply (B85). All auxiliary reflections are statements about continuum Gram matrices inferred from the given Wilson law in its original orientation. No extra symmetry of a stencil or lattice torus was used. Take j so \(N2^{-j}<\eta/4\) and \(2^{-j}<\eta/4\). Use \(1+R+\rho^{-1}\le 2(1+R)/\rho\) for \(\rho\le1\), then choose \(\delta<\eta/8\) in the two uses of (B82). The norm of the other end times (B84) proves (B83). This interpolation is for a fixed j followed by the physical limits, without sending a number of mesh insertions to infinity.

### 18.3 The resulting fully specified sign test

**PROVED.** Use (B54) on the two future bends and replace each endpoint \(p_i\) by \(A_i(\rho)\). In the pair defining Z do the same. Define \(Z^{(4)}_\rho,D^{(5)}_\rho\) by using just the **connected** four- and five-point correlations of the individual K's in these readings. Keep all powers and signs in (B52), the negative sign in Z, the factors \(\rho^6\) in both close pairs and all their projections. Connected means cumulant on the mixture, obtained by subtracting products of moments on proper partitions. The following is an additive estimate for the actual ordered Wilson values:
\[
 \begin{split}
 &|Z^{(4)}_\rho(R)-\lambda(\rho)^2Z(R)|
       +|D^{(5)}_\rho(R)-\lambda(\rho)^2D(R)|\\
 &\hspace{24mm}\le C_\eta (1+R)^{13+\eta}\rho^{1-\eta}
                    \qquad (R\ge1,\ 0<\rho<\rho_\eta).           \tag{B86}
 \end{split}
\]
For full words the single errors are (B81) with spectator lists of length one or two. The two errors together use (B82) at the pair and (B83) on each of the two integrated bends. The middle weights in physical units have total variation \(O(R^5)\); the two outside factors contribute \(R^8\).

To pass to cumulants, the one-point curl means vanish. A partition of type \(2+2\) or \(2+3\) containing a whole small pair as a separate block gives zero after that pair's signed projection. If the two ends are both split between blocks, the readings within each block have fixed positive clearance and the total is \(O(\rho^{12})\) before the large R factors, by the singleton bound. In the remaining type \(2+3\) one block contains the middle letter with one member of a small pair. The other block contains the remaining member and a complete projected pair. Apply (B81) to this latter pair with its single spectator, which is uniformly clear. The other two-mark correlation is uniformly bounded. There is still the explicit \(\rho^6\) of the split pair with the original curl smearings, so this costs \(O(\rho^6)\). This exhausts the partitions even for the mixture. It proves (B86).

Take one **common** small physical radius \(\rho=L^{-20}\) on the entire interval \([1,L]\), in the units whose lower cutoff is one. With \(\eta=1/8\), (B86) implies
\[
 \boxed{\displaystyle
 [\,\tfrac25 Z^{(4)}_{L^{-20}}-D^{(5)}_{L^{-20}}\,]_L
       =\lambda(L^{-20})^2[\,B-\tfrac35 Z\,]_L+O(L^{-4}).}        \tag{B87}
\]
Here \(13+1/8-20(1-1/8)=-35/8<-4\). Thus nonpositive limsup on the left is **equivalent** to the requested sign on this matched refinement, with no boundedness assumption on the original log means. The real prefactor tends to \((80g)^2>0\). It may be kept or omitted for the sign. Replacing it within a signed average by an uncontrolled R-dependent relative error would have been unsafe. For each L, take mesh first at fixed period, then the selected volumes, then remove any difference steps and quadratures as above. Only then let L increase. The product support has many lattice sites even at the closest separation in this prescription.

This conclusion differs from the K-only test in (B62) with \(U=X\). In (B87) the full scalar interference can be present. A fixed-shape limit for curl triangles, even if correct, does not compute this mixed short- and long-distance five-point limit. This route uses the matching theorem on the same ordinary law, with no assertion about a bare clover or any relative smallness of the trace. **FAILED** so far to prove that the connected five-point response pays two fifths of the connected four-point reading in this limit.



## No-Go Discipline Gate

**ARGUED, limits of the negative claim.** I reject two proposed inferences, not the Wilson inequality.

1. **N1.** Attempted conditional link averaging, a joint edge displacement, shifted prediction squares, linear curl reconstruction and nonlinear fusion. The first two preserve the total (§2), the tested square overcharges the overlap (§10), and linear reconstruction leaves the odd scalar placement (§14). Nonlinear fusion succeeds at reconstructing the marks (§§17–19). Its remaining test has an open sign.
2. **N2.** There is one target. (B87) and (B89) are equivalent tests under matching. (B98) separates measured contributions with extra control of the null boundary. They are not independent unsolved requirements. (B50) is only sufficient. (B77) is a diagnostic with the opposite direction of comparison for D.
3. **N3.** The matching input is identified in §17. The norms use the periodic mixture, with phase-centered quantities explicitly identified. The optional uses of (B64), (B66), VT, (B77), (B94) and absence of null weight are local to the indicated implications. None supplies a sign on the matched family.
4. **N4.** The witness (B71) is computed in the same normalization and for the actual logarithmic test, at both signs. It refutes determining the verdict in that free class from stress pairs and K alone. It also refutes necessity of (B50) there. It has no SU(2) Wilson-law premise.
5. **N5.** A strict sign at each fixed R in (B90) gives no uniform integrated saving. A small timelike scalar share in Z does not by itself estimate the odd response. Neither observation proves failure of B on the Wilson average.
6. **N6.** The equal-time complex mean issue has a resolution by a choice of lifts (§1), and the scalar reconstruction ambiguity has a resolution using the order-zero Wilson coefficient (§17). It would be incorrect to list either as an extra physical axiom. The asymmetry of the cuts in §21 also removes the proposed need for a uniform bound on every middle insertion for the decomposition.
7. **N7.** The strongest objection to stopping on the free pair alone is that the matching data pick out a particular stress, and the information on widely separated curl products could constrain the five-point reading. Sections 17–21 pursue precisely this objection. What is still missing is a comparison of the transition with its sign at separation of order R. None of the examples places an upper limit on the strength of such a Wilson estimate.
8. **N8.** The closest local inputs are [2740 §§6, 9](drafts/push/2740.md#L265), [2745 §6.1](drafts/push/2745.md#L356), and the proposed transfer to curl data discussed at the end of §16. Only the stabilizer argument is taken up in the proof, with the details given in §13. [Start A §1](drafts/push/2743.md#L31) permits the very same table by MatchedRun.realizes. I checked its choice of table, without auditing that job or using its sign claims.


## Evidence and stopping decision

**CITED for reproducibility.** [Input fingerprints](work/inputs.sha256) include the sources of both sessions. The first session's checks and the failed timing wrapper are recorded in §9. The second session used serial standard-library integer and rational arithmetic with one numerical thread. The first polynomial ansatz for the scalar primitive failed the span test ([log](work/scalar_slant.log)). Using the even dependence about the time midpoint gave [these coefficients](work/scalar_even.log) with [the corrected script](work/scalar_slant.py). The [rim calculation](work/rim_cost.py) gives [the rational terms](work/rim_cost.log). The [Dirac calculation](work/dirac_slant.py) gives [the two cycle and primitive data](work/dirac_slant.log). The scripts share algebraic routines. They are aids to the written identities, with no claim of independent verification or measured peak memory. [Bent.lean](work/Bent.lean) and [CurlBends.lean](work/CurlBends.lean) cover selected finite steps only and are **unrun**. No release replay, kernel check, outside review, external action or record change.

**ARGUED, stop this job.** The two-wall and seam calculations have been used through their full signed sums. The spectral and short-distance alternatives now recover both the scalar cost and the implementing exterior labels. Further accuracy on those replacements would only shrink already vanishing errors. I have no mechanism in this attack for transporting the sign of a close contraction to the retained transition across a bend. I would end this calculation here. A new attack would need an estimate on that transition itself.

RESULT: PROVED on paper under the stated November inputs the signed Wilson and bend reductions, the separating free pair, the matched four- and five-curl test with additive error, and the positive scalar transform. FAILED to prove Start B or a Yang–Mills gap. The first unproved step is limsup of [2 Z^band/5 − D^band]_L ≤ 0 in (B89) on the prescribed matched Wilson mixture. Lean unrun.

