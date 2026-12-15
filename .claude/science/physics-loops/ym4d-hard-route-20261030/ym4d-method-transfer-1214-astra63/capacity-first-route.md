## Closing the countable-support loophole at zero

**ARGUED.** There is an escape in (192). The masses that remain after the first \(k\) can be extremely small without their total weight falling fast enough to give a contradiction. Dividing a polynomial by its value at zero can destroy its usefulness. The way around that division is to test **two different invariant squares of the same amplitude**, just as B changed a configuration where one test had become too cheap. This time the amplitude is a commutator, its two squares are the incoming and outgoing ones on the vacuum side, and the external momentum is nonzero but very small. We will move polynomials from one side to the other without normalizing them at zero. The final incompatibility is geometrical.

### Theorem 25. Positive capacity even in the gapless case

**PROVED under the hypotheses of Theorem 24.** For the original spin-two test of (183), in one character let
\[
                 K_b=\{0\}\cup\operatorname{supp}\nu_b\ \subset[0,1]
\]
with \(\nu_b\) from (186). Use closed support in the indicated compact interval. If \(m=0\), **every** \(K_b\), \(b>0\), supports a probability of finite logarithmic energy. Together with (191) this says
\[
              \boxed{\quad b>2m\quad\Longrightarrow\quad
                          \operatorname{cap}(K_b)>0 .\quad}                  \tag{207}
\]
Here positivity of logarithmic capacity means exactly existence of that probability. Thus one can replace the exponential in (185), as a qualitative gap test, by **zero capacity of one low closed support**. In particular a closed countable support suffices, with *no* requirement at all on the rate of approach to zero or on the weights. This includes any sequence descending to zero. It does not include an arbitrary pure point measure with uncountable closure. It is the support of the **invariant mass squared**, not the support in energy at nonzero momentum, that must be tested. For the periodic measure the same implication holds with \(m=\inf_\xi m_\xi\).

**ARGUED.** The next proof is longer than the height argument. Its important points are the small but nonzero shift in (209), the fixed contour in (214), and the transfer of an annihilating polynomial **before** taking any state-dependent limit. The proof gives no lower bound on the density with respect to Lebesgue measure.

**CITED for method.** The logarithmic coordinates and the chain of squares used below are due to the argument of [Bros and Epstein, *Microcausality and Energy-Positivity in all frames imply Lorentz Invariance of dispersion laws*](https://arxiv.org/pdf/hep-th/0107240#page=12), pp. 9–13, `scratch/pdf-BE/009.txt` 19–35, `010.txt` 5–11 and 36–41, `011.txt` 1–9, `012.txt` 1–56 and `013.txt` 1–15. The paper uses an entire real spacelike coincidence region. Here the two cones have different vertices. Even a small translation loses part of that region at infinity. I give the compact continuation argument needed here, including the tube step. I do not apply their unshifted conclusion to a translated spectrum.

### Causal distributions and their two cuts

**PROVED.** Suppose \(m=0\) and \(K_b\) has zero capacity. Write \(K=b^2 K_b\), restoring units. The following two elementary facts will be used.

* \(K\) contains no interval, since the uniform probability on a nondegenerate interval has finite logarithmic energy. Affine rescaling costs a constant in this energy.
* There are real monic polynomials \(P_n\) of every degree \(n\ge1\), all roots in \(K\), with
\[
                 \sup_K |P_n|^{1/n}\longrightarrow 0.                     \tag{208}
\]
  Indeed \(K\) is infinite by Theorem 21. Maximize the product of the pair distances for \(n+1\) points of \(K\). The geometric means of those distances tend to zero, or the empirical-probability and truncated-kernel proof after (191), first rescaling to \([0,1]\), gives finite energy. Choose one of the maximizing points at which the product of distances to the other \(n\) points is at most the \(n\)-th power of that geometric mean. The other \(n\) points as roots work, by maximality under replacement of the chosen point. In particular all coefficient sums are at most \((1+b^2)^n\).

For **every** component of \(W\) on the vacuum and every real energy, the part of its measure with squared mass \(<b^2\) has squared mass in \(K\). Here and below this wording allows a zero measure. Indeed on any open invariant interval missed in the definition of \(K\), use the finite rotation and boost argument following (20) on every inner band \(0<E<b'<b\), with the invariant interval imposed throughout. This kills all the components there. Any positive timelike momentum of the missed mass can be boosted into the interior of such a band. The simultaneous vanishing transfers back to a neighborhood of that momentum. Use a countable cover. Null contributions were already excluded in Theorem 21. Conversely, as \(m=0\), among the component measures are timelike support points of arbitrarily small mass. Boosting them to rest, the **union** of the component supports has points \((M,\mathbf0)\) for \(M>0\) arbitrarily small. No atom at a rest vector is being asserted.

Use real Minkowski coordinates, \(q^2=q_0^2-|\mathbf q|^2\), and write \(p\) for the joint momentum on the external ket. A choice of signs of the three spatial generators fixes the pairing \(q\cdot x=q_0 x^0-\mathbf q\cdot\mathbf x\). Denote a component of \(W\) with the corresponding Wick factors by \(A\) or \(B\). Use the convention \(A(x)=e^{i p\cdot x} A(0)e^{-i p\cdot x}\) with the translation generators on the two legs. Consider
\[
 C^\vee(x)\psi
       =\langle\Omega,[A(x),B(0)]\psi\rangle,
       \qquad \psi\in\mathcal H_h=\mathbf1_{[0,h]}(H)\mathcal H ,
\]
and its Fourier distribution \(C(q)\) with inverse waves \(e^{-i q\cdot x}\), suppressing a common Fourier normalization. It takes values in the space of bounded linear functionals on \(\mathcal H_h\). Equivalently work weakly for all unit \(\psi\) with uniform bounds. Take \(h>0\) sufficiently small as specified below. In the two orders respectively the intermediate momenta are
\[
 \begin{array}{lll}
  L & q,   & q\in\overline V_+,\qquad s=q^2,\\
  R & p-q, & p-q\in\overline V_+,\qquad t=(p-q)^2.
 \end{array}                                                               \tag{209}
\]
Here \(C=L-R\). Each displayed squared mass, if below \(b^2\), must be in \(K\) in **its own order**. In particular \(C\) vanishes in any fixed compact spacelike region once \(h\) is small enough. If \(a^2\in(0,b^2)\setminus K\), it also vanishes in neighborhoods of fixed compact parts of **both** real sheets \(s=a^2\), for small enough \(h\).

Here are distributional details of (209). Use the unit energy decomposition of (101), with one endpoint the vacuum and the other below \(h\). Each product has at most polynomial growth in the intermediate energy index by (95), with the finite extra derivatives in \(W\). Real translations are unitary. Integrating by parts in the time of \(A\) gives arbitrary inverse powers of that index against a Schwartz test. Thus both are tempered distributions in the dual norm. On each bounded frequency region only a bounded intermediate range is needed, by the two formulas for the waves. More explicitly a smooth compact test of the intermediate and external momenta acts between the joint projections by expanding it into a Fourier series on a larger box with cutoffs. Each separated term uses just bounded spectral calculus and a bounded matrix. The series converges absolutely in norm, bounded by a fixed finite smooth seminorm times the matrix bounds, since the Fourier coefficients decay by integration by parts in the box. This also justifies the formula for a test of \(q\) by Fourier inversion of the translation unitaries. Terms on a product of spectral supports where the multiplier vanishes in a neighborhood are zero, by a partition of unity into smaller product boxes. In particular a smooth multiplier in \(q\) and the commuting **external** variables \(p\) can be placed on the right of \(C(q)\). The same action is obtained by expanding it in \(q\) and using spectral calculus in \(p\). In the \(R\) term a factor \(P_n(t)\) then acts exactly as \(P_n\) of the intermediate mass squared on the vacuum row. All these statements can first be made with bounded projections on every leg. They use no density for a distribution at a sharp external momentum.

By (146)–(148), \(C^\vee\) is supported in the closed double light cone. Indeed (148) identifies the two boundaries about nonzero purely spatial displacements. Real boosts and covariance of the real-time forms in that proof do this near every spacelike displacement, allowing a larger finite external ceiling for each fixed boost. For joint spatial testing one may use the common bounds for radii in a compact subinterval of \((0,\infty)\) in the Cauchy proof of (148), then integrate the equality. The boundary convergence after time smearing is uniform there by (101). This proves locality in exactly the sense needed here.


### Three analytic facts for the shifted problem

**PROVED, local crossing.** There are holomorphic functions \(F_\pm\) on \(\Im q\in\pm V_+\) whose boundary difference is \(C\). Split \(C^\vee=C_+^\vee-C_-^\vee\) into tempered distributions with support in the respective closed cones. For explicitness choose a smooth degree-zero angular cutoff off the origin equal to one about the future directions and zero about the past directions. Before multiplying a Schwartz test by it, subtract a fixed compactly cut off Taylor polynomial at zero of order greater by at least two than the local distribution order. The product extends with the needed finite derivatives at zero and the pairing is defined by smooth approximation in that norm. This gives the future part. Subtract \(C^\vee\) to give the past part. Contact ambiguities do not change the difference. The transforms with \(e^{i q\cdot x}\) give \(F_\pm\), by the same cone cutoff argument as in the proof of (19). They are polynomially bounded in the inverse distance of \(\Im q\) to the edge of its cone on bounded sets. Indeed on the supporting cone the exponential decays at least as \(e^{-c\,\mathrm{dist}(\Im q,\partial V)|x|}\), and a fixed-width smooth enlargement costs only a bounded factor on a bounded set. They have the indicated tempered boundary values along each strict timelike direction.

Across any real open region with \(C=0\) the two functions agree by holomorphic continuation, with a neighborhood size on interior boxes determined by geometry alone. Here is a proof including that uniformity. Smooth by real convolution in all four variables with compact approximate identities. On a smaller real box the smooth boundary functions agree. They are continuous to the edge in a fixed timelike approach by distributional convergence on compact families of translated tests. For fixed real spatial momentum they glue in the time variable, by integration over triangles cut by the real line. On a time disk of radius \(r\) centered in the box their common extension is bounded on the concentric half-disk uniformly in the smoothing. In fact on the outer circle the tube bound is \(C_r|\Im q_0|^{-N}\). Multiply by \((1-(q_0-q_0^*)^2/r^2)^N\) about its real center \(q_0^*\), use continuity for each smoothing at the crossings and the maximum principle, then divide on the half-disk. Dependence on the real spatial variables there is continuous by this same Cauchy formula. The Chebyshev argument in (148) now gives a joint neighborhood. To detail its multivariable use, take each real spatial increment of the form \(c r\cos\theta_j\) with \(c>0\) sufficiently small for the box and the strict tube at \(q_0^*+ir/20\). The joint Fourier coefficients are uniformly bounded on the time half-disk. On a small disk about that nonreal time they have an extra \(e^{-c'\sum|n_j|}\) by independently shifting the three angles. Three circles about that time propagate a positive fraction of the exponent to a disk about \(q_0^*\), as in (148). Sum the series and invert each cosine near \(\pi/2\). The resulting common neighborhood is independent of the smoothing. Local boundedness and Cauchy's formula give convergent subsequences on smaller compacts for each scalar evaluation, by equicontinuity and finite nets. Agreement in the tubes fixes the limit, with bounds uniform on unit external vectors. The limits are linear in the ket and holomorphic also in the dual norm, by the uniform Cauchy bounds and the local power series. This is the claimed crossing. The proof works after real linear rescalings preserving the two cones.

A consequence used several times is that an integral of \(C\) in a timelike variable between two real crossings is real analytic in the remaining real parameters, also with any holomorphic multiplier near the interval. The endpoints can vary real analytically inside the crossings. Indeed take the difference of the integrals just above and below the interval and join at the ends where the functions agree. This is, up to orientation, the integral of the common \(F\) around a contour in the tubes and the two crossing neighborhoods. Use boundary convergence after testing in the remaining real variables, with a smooth cutoff equal to one between the endpoint neighborhoods. The endpoint pieces converge by ordinary holomorphy. The fixed contour deforms locally with the parameters and proves analyticity. If every polynomial moment vanishes, the distribution on that interval is zero. After localization in the other variables it has compact support in the integration variable away from the endpoints, and the Fourier transform there is entire with all Taylor coefficients zero. Fourier uniqueness proves the assertion.

**PROVED, compact tube completion.** We need an elementary finite version of taking the convex hull of imaginary parts. Suppose \(B_0\subset\mathbb R^j\) is open connected and contains a base point \(y_0\). To continue from
\[
                     |\Re Z|_\infty<D,\qquad \Im Z\in B_0                    \tag{210}
\]
to any prescribed compact box of real parts and compact set of imaginary parts interior to \(\operatorname{conv} B_0\), it is enough to have \(D\) sufficiently large but finite. The conclusion is on a neighborhood of the target and agrees with the original function there on the original tube. One can include any prescribed compact connecting paths in the target. Only finitely many compact subsets of the base are needed. Additional holomorphic parameters can be kept on smaller compact neighborhoods.

To see this, first use the entire approximants for \(N\to\infty\)
\[
 (N/\pi)^{j/2}\int_{[-D',D']^j}
    F(X+i y_0)\exp\!\left[-N\sum_\ell(Z_\ell-X_\ell-i y_{0,\ell})^2\right]dX ,
                   \qquad D'<D .                                          \tag{211}
\]
On prescribed compact regions of the original tube, shift the integration box along paths from \(y_0\) to \(\Im Z\) in \(B_0\). The side integrals are exponentially small if the distance of the target real parts from the faces exceeds the largest imaginary displacement along those paths by at least one. This follows by taking real parts of the squares. The deformation formula follows from the vanishing exterior derivative of the holomorphic top form on the swept box. Finite paths and their small terminal extensions cover compact parameter sets. The shifted integral converges locally uniformly to \(F(Z)\) by the ordinary Gaussian approximate identity. Here one may use a bounded connected part of \(B_0\) containing all required paths, so the margin for \(D'\) can also ensure convergence on every compact subset over that part with the prescribed smaller real parts.

For an interior convex-hull point \(y\), choose finitely many points of \(B_0\) with \(y\) interior to their convex hull. There is a smooth closed curve in \(B_0\), parametrized on the unit circle, of mean \(y\). Indeed put plateaus at the selected points, joining them cyclically by smooth paths constant near their ends, using a small fixed fraction of the total parameter length for the paths. The residual mean required of the plateaus is still interior, so positive fractions can be assigned to them. Extend this imaginary boundary data to a holomorphic disk with prescribed real center, by the harmonic extension and its harmonic conjugate. Explicitly for Fourier coefficients \(c_k\) of the real boundary data take \(i c_0+2i\sum_{k>0}c_k \zeta^k\) plus the real center. Smoothness gives uniform convergence including the boundary. The real parts on the disk are bounded. Small translations give nearby centers with boundaries still in the original tube. Use finitely many such disks and their translates to cover the desired compact set. Choose \(D'\) sufficiently large for the preceding shifted-box estimate on their boundaries. The maximum principle applied to (211) gives local uniform bounds on the target, with only these finite choices of width. Taking a holomorphic subsequential limit gives the continuation. One can take the target connected with an open overlap with the original tube by enlarging the compact within the convex hull. This fixes the limit there. The construction works for linear functionals with uniform bounds just as in the local crossing proof. One may first shrink \(B_0\) to the bounded connected part needed for the vertices, paths, disks and desired overlaps. This proves the finite version.

**PROVED, picking a common contour.** Fix \(0<a<b\) with \(a^2\) in a gap of \(K\). Fix a spatial axis and initially put the other two momentum coordinates \(k'\) equal to zero. Write
\[
 \begin{split}
       U=q_0+q_1,\quad V=q_0-q_1,\qquad
       X=\log(U/a),\quad Y'=\log(V/a).
 \end{split}
\]
These temporary \(X,Y'\) are coordinates. In the logarithms the two tubes supply the open squares of imaginary parts
\[
 \begin{split}
 &(2j\pi,2j\pi+\pi)\ \times\ (-2j\pi,-2j\pi+\pi),\\
 &(2j\pi-\pi,2j\pi)\ \times\ (-2j\pi+\pi,-2j\pi+2\pi),
                                       \qquad j\in\mathbb Z .               \tag{212}
 \end{split}
\]
They join through open neighborhoods of their shared vertices \((l\pi,(1-l)\pi)\), where \(UV<0\) is real with the factors real of opposite signs. For any **finite** range of real logarithms and finitely many such vertices these neighborhoods can be taken of absolute fixed radius, provided \(h\) is sufficiently small for that range. Indeed rescale \(U,V\) independently by positive factors to their unit magnitudes there, rescaling the two transverse variables by the geometric mean. This preserves the cones. The normalized point has a fixed real spacelike box with room for the shift \(p\) if \(h\) is small. Apply local crossing in these coordinates and use the logarithms locally. Thus the connecting radius is fixed **before** choosing the large finite width in (210). Small complex \(k'\) are allowed after the finite compacts are chosen, by the strict margins in the tubes and crossing neighborhoods.

The convex hull of the squares with their small connections contains \(0<\Im X+\Im Y'<2\pi\). Indeed each parallel line in this strip meets the squares in translates arbitrarily far in both directions. Write \(w=X,\ z=UV\), so \(Y'=\log(z/a^2)-w\), with argument of \(z\) in \((0,2\pi)\). By (210) the common \(F\) is therefore holomorphic over any fixed compact part of
\[
                        w\in\mathbb C,\qquad z\notin[0,\infty),              \tag{213}
\]
for sufficiently small \(h\) and transverse neighborhood. This is a compact assertion, not a single choice of \(h\) on the whole cut plane. The Gaussian construction agrees on the needed parts of the original squares and their connections by using them in the target. The logarithm is kept on the specified branch in (213).

We need a neighborhood of the **whole circle** \(|z|=a^2\) for \(|w|\le5\), including its positive crossing. Here are the details to ensure that a finite choice of compacts suffices. About \(w=0,\ z=a^2\) there is a fixed complex product disk by real crossing in the gap of \(K\), for all sufficiently small \(h\). Take a smaller disk in \(z\) of radius \(4r\), \(0<4r<a^2\), and a smaller disk in \(w\) of radius \(r_0<1\). The Taylor coefficients \(c_j(z,k')\) in \(w\) are bounded by \(C r_0^{-j}\) there. On the part \(|z-a^2|\le3r,\ |\Im z|\ge\epsilon\), (213) for \(|w|\le12\) gives instead \(C_\epsilon 12^{-j}\) by Cauchy's formula. The functions agree near \(w=0\) by the tubes. For instance for \(\Im z>0\) take \(0<\Im w<\arg z\) small, and for \(\Im z<0\) use a small negative imaginary part in the second square of (212). At each \(|z-a^2|\le r/2\) apply the sub-mean inequality for the log modulus to the circle of radius \(r\) centered there. The fraction of that circle with \(|\Im z'|<\epsilon\) tends uniformly to zero as \(\epsilon/r\to0\), since the crossings have uniformly nonzero vertical speed. Choose \(\epsilon\) small enough that the geometric interpolation gives \(C' 7^{-j}\). Thus the series crosses the missing arc for \(|w|\le5\). Use a compact of (213) covering the rest of \(|z|=a^2\) and overlaps on both sides of this disk. Agreement on those overlaps follows by the series at \(w=0\) and the identity theorem. First fix the initial disk and \(\epsilon\), then the finite log widths, finally \(h\) small and a common transverse neighborhood. Bounds on the holomorphic functions may depend on the theory. Sizes of the neighborhoods used here need only the indicated real zero regions and cone geometry.

For integrations it is convenient to make the sliced variable strictly timelike. On this compact contour perturb the coordinates to
\[
       u=a e^w,\qquad v=z/u,\qquad
       q_0=(u+v)/2,\quad q_1=(u-v)/(2\lambda),\quad
       \mathbf q_\perp=k',\qquad \lambda>1\ \text{close to }1.              \tag{214}
\]
This means evaluate the function just constructed at the **actual** \(U,V\) of this point, choosing their logs near the previous ones. It is possible uniformly by compactness, using a slightly smaller \(w\)-region, say \(|w|\le 9/2\). On the two real slices
\[
                4/5<|u|/a< 11/5,\quad k'\ \text{small real}
\]
use \(w=\log(|u|/a)\) for \(u>0\) and \(w=\log(|u|/a)+i\pi\) for \(u<0\). At nonreal \(v\), the imaginary displacement now belongs strictly to the tube with the sign of \(\Im v\). Agreement with the original tube values on the contour follows directly from (212) off its real crossings. Indeed \(\Im U,\Im V\) then have the same sign as \(\Im v\), and the lifted arguments have sum in \((0,2\pi)\) away from the positive crossing. Near the crossings use the real neighborhoods and continuation from the two overlapping arcs. Equivalently, for a real positive product and negative \(u\), the physical arguments near the upper or lower side are the continuations through \(w=i\pi+\log(|u|/a)\). The negative-energy endpoint is also a real hole by (209). Choose the perturbation and \(k'\) sufficiently small throughout. This supplies the promised contour for either direction of the real slice, joined by holomorphy in \(w\).


### Transferring the smallness and forcing two incompatible supports

**PROVED.** In (214) let \(t=(p-q)^2\) as a polynomial in the commuting external generators, and fix \(j\ge0\). Choose \(R_0\) strictly larger than \(b^2+1\) and the maximum of \(|t|\) for the bounded external spectrum and the compact complex contour being used. Consider for \(|\zeta|=R_0\)
\[
        I_n(w,k',\zeta)=
          \oint_{|z|=a^2} F(q)\ v^j\,\frac{P_n(t)}{\zeta-t}\,\frac{dz}{u} . \tag{215}
\]
The multiplier acts on the right. These are holomorphic in \(w\) throughout the common neighborhood of the two slices and their connecting path, with norm at most \(C_j D^n\) on smaller compacts, by the root bound. On either real slice the integral is, up to a fixed nonzero sign or Fourier constant, the \(v\)-moment of \(C\) with the indicated multiplier on
\[
                                 |uv|<a^2 .                                 \tag{216}
\]
This follows by the timelike contour observation after local crossing. A fixed linear-coordinate Jacobian is immaterial. The rational weight is harmless also in the interior of this real slice by increasing \(R_0\) if needed. All the statements about integrating \(C\) apply to smooth functions of the external momentum by the same separated-series argument as for (209).

On the **negative** \(u\) slice all of (216) excludes \(L\). In fact \(q_0+q_1=u+O(\lambda-1)\) on this compact, strictly negative. In \(R\) the vacuum squared mass \(t\) is at most \(a^2+o(1)<b^2\), where the error can be made small by the choices of \(h,\lambda-1,|k'|\). At \(uv=a^2\) use the gap, and at \(uv=-a^2\) strict spacelikeness of both variables. The crossing margins are uniform on smaller compacts of the real parameters. We can therefore insert a smooth cutoff around the real integration interval with its transitions inside those margins. Formula (209) puts \(P_n(t)\) exactly on a bounded part of the vacuum row of \(B\) with squared mass in \(K\). To see the norm bound explicitly, insert a fixed intermediate energy projection high enough to contain all the frequencies in this compact, and its joint projection to squared mass less than \(b^2\). The norm of the row times \(P_n\) is at most its unmultiplied norm times \(\sup_K|P_n|\). The remaining multiplier has a fixed smooth seminorm bound independent of \(n\), uniformly on \(|\zeta|=R_0\), by the strict denominator margin. The Fourier-series estimate after (209) therefore gives a distribution bound for \(I_n\) in the real parameters \(u,k'\) by a fixed finite smooth seminorm times \(C_j\sup_K|P_n|\). No derivative has been taken of the small polynomial on \(K\).

Consequently on smaller real boxes on the negative slice
\[
                           \|I_n\|^{1/n}\longrightarrow0,                   \tag{217}
\]
uniformly in those parameters and in \(\zeta\). Indeed the holomorphic bound gives first derivatives at most \(C'_j D'^n\). A compact mollification at radius \(\delta\) thus costs error \(C'_j D'^n\delta\), and the mollified value is bounded by \(C''_j\delta^{-N_0}\sup_K|P_n|\) for a fixed positive \(N_0\). Choose \(\delta=(\sup_K|P_n|)^{1/(2N_0)}\) for large \(n\). This proves (217) by (208).

The same limit holds on the **positive** slice. For each real \(k'\) first propagate from the segment of \(w\) with imaginary part \(\pi\) to an open disk. For example use a rectangle on one side of a strictly smaller segment in the holomorphic domain. With horizontal coordinate \(x\) from its left edge and vertical distance \(y\) from that segment, width \(l\) and height \(d\), the harmonic function
\[
        \sin(\pi x/l)\sinh(\pi(d-y)/l)/\sinh(\pi d/l)
\]
lies between zero and one and vanishes on the other three edges. The maximum principle on log moduli thus retains a fixed positive fraction of the logarithmic improvement on an interior disk, relative to the bound \(C_jD^n\). Carry it by finitely many overlapping disks and three circles to compact parts of the positive segment. The fraction can be very small, but is independent of \(n\). All bounds hold uniformly by scalar evaluation on unit vectors. This proves the transfer without an estimate of \(P_n(0)^{-1}\).

Here is why it forces **support**, in spite of possible cancellations. On a positive real slice first integrate against any fixed smooth compact test in \(u,k'\), keeping the \(v^j\) weight. Denote by \(G(\zeta)\) the Cauchy transform in the additional real variable \(t\) of this functional on (216), meaning that the applied multiplier is \(1/(\zeta-t)\). More formally the associated compactly supported distribution of one real variable is obtained by applying a smooth test \(f\) as \(f(t(q,p))\) on the right. Use a real cutoff in the crossing margins as above. This construction and its finite order follow from (209). By polynomial division there is a vector of polynomial coefficients giving \(R_{n-1}\) of degree at most \(n-1\) such that, uniformly on \(|\zeta|=R_0\),
\[
              \| P_n(\zeta)G(\zeta)-R_{n-1}(\zeta)\|^{1/n}\longrightarrow0 . \tag{218}
\]
Indeed the difference is the transform with \(P_n(t)\), just estimated in (215)–(217). The numerators of the successive differences
\[
                       R_n/P_{n+1}-R_{n-1}/P_n
\]
over the denominator \(P_{n+1}P_n\) thus have the same superexponential bound on the circle, since both polynomials there cost at most an exponential. By the maximum principle so do the numerators in the disk. On each compact disjoint from \(K\) the denominator is bounded below by the distance to \(K\) to the power \(2n+1\). Thus the rational approximants converge locally uniformly off \(K\) inside the disk and agree with \(G\) there on both sides of the real line. For the last agreement one can run the estimates on a small closed annulus around \(R_0\) from the beginning, by its strict margin, and use the identity theorem on the upper and lower half-disks. Hence the one-variable distribution is supported on \(K\). Indeed the boundary difference of its Cauchy transform recovers it up to sign and \(2\pi i\), by convolution with \(\epsilon/(\pi(x^2+\epsilon^2))\), which tends to the identity on smooth tests with all derivatives locally. This also proves the assertion for dual-valued distributions.

The argument is valid for every \(j\) and every test in the other real variables. Polynomial moments in the remaining compact \(v\) variable determine the distribution, as above. Thus on the positive slice of (216), for any smooth \(f\) supported off \(K\),
\[
                  C(q)\, f\big((p-q)^2\big)=0 .                            \tag{219}
\]
In particular if \(t\) is in a gap of \(K\) at \((q_*,p_*)\), \(C\) vanishes near \(q_*\) on a small external spectral box about \(p_*\). Take \(f=1\) about that value and shrink the boxes. The statement uses no restriction of a distribution to an individual external momentum.

On this same slice **only** \(L\) is possible, since \(q_0+q_1\) is uniformly positive and greater than \(p_0+p_1\). Also \(s<b^2\) there. Consequently in addition to (219) we have the original condition \(s\in K\). I next show that these two simultaneous conditions force zero locally whenever the two mass variables have independent differentials and are both increasing in \(q_0\).

### Why the two support conditions annihilate the low cut

**PROVED.** Select an arbitrarily small timelike support point \(p_*=(M,\mathbf 0)\) found after (208), \(0<M<h/2\), and a spatial momentum \(\mathbf k_*=(a/2,0,0)\) in the chosen coordinates. We consider \(q=(q_0,\mathbf k)\) near the future cone over \(\mathbf k_*\), with \(s\) between zero and the low side of the gap at \(a^2\). All possible contributions there lie strictly in the positive part of (216). Indeed at zero transverse momentum and \(\lambda=1\), \(q_0\) lies between \(a/2\) and \(\sqrt{a^2+(a/2)^2}\), and \(u=q_0+a/2\) lies strictly between \(4a/5\) and \(11a/5\). The upper endpoint in \(s\) has a gap neighborhood. Thus all possible contributions have room in \(|uv|<a^2\) for small perturbations. Both \(q_0\) and \(q_0-M\) are positive. The differentials in \(q\) of \(s,t\) at \(p=p_*\) are independent because \(\mathbf k_*\ne0\).

Fix such a \(q_*\). If either variable is outside \(K\), zero in smaller boxes was already proved. Otherwise choose \(s_+\notin K\) just above \(s(q_*)\), and \(t_-\notin K\) just below \(t(q_*,p_*)\). These choices can be arbitrarily close by empty interior. In a small connected spatial ball about \(\mathbf k_*\) use the endpoints
\[
      Q_+(\mathbf k)=\sqrt{|\mathbf k|^2+s_+},\qquad
      Q_-(\mathbf k)=M+\sqrt{|\mathbf k|^2+t_-} .                            \tag{220}
\]
At \(\mathbf k_*\) they enclose \(q_{*0}\) strictly. They **cross** in the ball if the choices are close enough. In fact at the limiting choices the radial derivative of \(Q_+-Q_-\) equals
\[
                 |\mathbf k_*|\,(1/q_{*0}-1/(q_{*0}-M))\ne0 .
\]
First fix the ball small enough to keep the entire thin strip in the open slice, then choose the gaps close enough for a crossing. By (219) and \(s\in K\) both endpoints have zero neighborhoods for all \(\mathbf k\) in the smaller closed ball, on restricting the external leg to a sufficiently small spectral box about \(p_*\). For \(Q_-\) this uses that its formula is at the **fixed** \(p_*\), and nearby \(p\)'s keep \(t\) in the same open gap by compactness. The ball may be chosen with an interior crossing.

Integrate \(C\) with every polynomial in \(q_0\) between these two endpoints. The functions of \(\mathbf k\) are real analytic by local crossing, with the same external restriction. They are zero in a neighborhood of the crossing, since the whole little interval there lies in a zero neighborhood. They therefore vanish on the ball. Moment uniqueness kills \(C\) near \(q_*\). This use of **intersecting endpoints in two different gaps** avoids any assumption of absolute continuity of a matrix element along a mass hyperboloid.

Use compactness of the low time interval and finitely many boxes to obtain simultaneous vanishing for all the components, for \(\mathbf k\) near \(\mathbf k_*\) and the external momentum in one neighborhood of \(p_*\). The same proof applies near \(-\mathbf k_*\) by choosing the opposite axis. At these spatial momenta the low \(R\) term vanishes too. In detail, exchange \(A,B\) and replace \(q\) by \(p-q\). The waves in (209) give exactly the exchanged \(L\) term. On its possible support the exchanged spatial momentum is near \(-\mathbf k_*\), after shrinking the external box. The assertion with this moving argument follows by the separated-multiplier rule after (209), testing the already zero distribution with a smooth function of \(p-q\). There is room in the same mass gap at the high ends. No cancellation in the overlap of two cones at small momenta has been used.

Finally integrate with all polynomial time weights between the single pair of endpoints
\[
                  q_0=\pm\sqrt{|\mathbf k|^2+a^2}
\]
on a spatial ball \(|\mathbf k|<3a/4\). The gap gives the needed crossings uniformly, taking \(h\) small at the outset. On the negative endpoint \(t\) is within \(O(ah+h^2)\) of \(a^2\). Near \(\mathbf k_*\) any enclosed term is low as just proved, since \(s\le a^2\) and \(t\le a^2+O(ah+h^2)\) and the upper ends are in the gap. All the moments vanish there. By real analyticity and uniqueness they vanish throughout the ball. In particular, with the external restriction to a neighborhood of \(p_*\),
\[
                      C(q)=0\quad\text{near }q=0                           \tag{221}
\]
for every pair of components of \(W\).

This is impossible. Apply (204) to the tested component \(B\), between the vacuum and the indicated external box, using \(b=3\) for the derivative index in that formula. Use the smooth time average \(R^{-1}f(t/R)\) with support in \((-R/10,R/10)\) and integral one. Every commutator in the average tends to zero after integration with its charge weight. Indeed the Fourier tests are rescalings at scale \(1/R\) of Schwartz functions times a fixed power of \(R\), including the quadratic \(K_{bc}(\mathbf x,it)\). In view of (221) cut them off away from zero, where every fixed Schwartz seminorm tends to zero by arbitrary power decay. The commutator sign and Wick constants do not affect the zero. The jump identity now says that the time derivative of every component on the vacuum row is zero on that box. This is the original vacuum row times the energy, up to sign or a unit factor. Energy is bounded away from zero there, so **all** components have zero measure in a neighborhood of \(p_*\). This contradicts its selection. This proves (207) for the character.

For the periodic variant, a zero-capacity \(K_b\) carries the averaged measure. By the measure identity in the proof of (187), positivity and the countable complementary intervals, almost every individual measure is also supported there. Then (207) gives \(m_\xi\ge b/2\) almost everywhere, and openness and full support give this for every character.

**ARGUED.** This argument closes the escape in (192) when the *closed* support is polar. The earlier estimate retains quantitative information about weights and is useful even when the support is large. I have not shown that missing **one interval away from zero** in the vacuum spin-two mass measure suffices. It would give the contour but would give neither (208) nor (219). Nor do I have a Yang–Mills proof of a thin low support. A missing interval of unmarked **thermal transitions** in the setting of (173) has a different force, since there the use of many separated excitations is available.

