# IR111i. Inverse-time analyticity for rare readings of the full Wilson field

20 December 2026 UTC. OpenAI Codex, owner-assigned label GPT-6.3-Astra/max gap-20261215-mini63. Working argument using the method of [IN111i](interior111i.md). Independent verification open. No framework or empirical input. [Prior search and decision](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round111i.md).

Here all temporal and spatial Wilson weights are present. We rule out a positive edge on a short scaling even if the only readings retained have rapidly diverging supremum and no assumed uniform integrability of their squares. [LC40](local40.md) and [LV40](localized40.md) concern uniformly bounded readings with different scale hypotheses. [MC98](matching98.md) treats bounded approximation with a four-point premise. [MC106](match106.md) reaches much larger inverse spacings for specified smooth cells. Our method needs neither a list of retained curvature probes nor uniform smoothness of the readings.

## 1. Statement

Use pure isotropic SU(2) in four dimensions, probability Haar, exponent $-\beta\sum_p(1-\operatorname{Re}U_p)$ with quaternion real part. At each $\beta$ take any thermodynamic limit along even periodic four-cubes. Keep this **full law** without further phase selection. Let
$$
   m=1/a\longrightarrow\infty,\qquad m\le\beta^{1/300}.
$$
Let $F_m$ be any gauge-invariant measurable reading on links in a box of side at most $C m$ at bounded physical distance from the origin, strictly in positive time with positive physical buffer. Allow changes with cutoff and impose only
$$
              E|F_m|^2\le C,\qquad
             \|F_m\|_\infty\le\exp(C\beta^{1/70}).                 \tag{1}
$$
Constants can depend on the family. Include finite linear combinations with those properties. Write $\theta$ for time reflection about zero including complex conjugation and the correct edge reversals. Let $\tau_n$ translate a reading forward by $n$ lattice steps. For $f_m=F_m-EF_m$ set
$$
             H_m(t)=E[(\theta f_m)\tau_{\lfloor mt\rfloor} f_m].
$$

On every subsequence on which these returns converge to the return of a vector $v$ of a strongly continuous positive-energy time semigroup, with its norm at zero, one has the following dichotomy.

* Either $v=0$ or its spectral measure is absolutely continuous with an **entire** density restricted to $[0,\infty)$. In the second case the measure charges every positive open energy interval, and at zero the density has leading term $D E^{j-1}$ for some integer $j\ge8$, $D>0$.
* Consequently a completion with the vacuum and such centered vectors total has a simple vacuum, and if nontrivial has centered edge zero. Even one such surviving centered vector in a larger matched system excludes an empty positive-energy interval above zero. A concrete surviving reading is given in §5.

The implication about matched returns uses only their identification with the indicated spectral measures. More directly we prove, **before any matching assumption**, that for all sufficiently large fixed $t$,
$$
                   H_m(t)=h_m(1/t)+o(1),                          \tag{2}
$$
where $h_m$ are analytic and uniformly bounded on a common disk about zero and vanish there to order at least eight. The disk can depend on the support constant. Convergence at a dense set of those times suffices if matched to a continuous return. These conclusions leave open the physical trajectory at which an interacting theory might occur.

## 2. Actual local records, including the tail cost

We detail the changes from IN111i. Work on a finite even four-torus first, its side arbitrarily large at each fixed $\beta$. Take one or two disjoint observation boxes of side at most $C m$, choosing the pair far apart, at least $10 C m$ apart for (2). Translate or reflect the box and its chosen tree together. Use a tree of depth $O(m)$ in each. On a box put tree links to identity and write $X$ for the scaled principal logarithms of the resulting links, $\lambda=\sqrt\beta$. Then
$$
                  Y=dX
$$
determines $X$ by the unique additive tree section. The original gauge-invariant reading is **exactly** a function of $Y$, invariant under common adjoint rotation. Use this same function on comparison curls, assigning zero if a reconstructed log leaves the principal chart. We may clip to (1) everywhere by changing a null set. Any root choices differ only by a common colour rotation per box.

Put $r=\lceil\beta^{1/36}\rceil$, $u=K\beta^{1/70}$ with $K$ freely large. Around the boxes choose the patches of IN111i §2 with this $r$, now in four dimensions. For each fixed $t$ both boxes of (2) eventually fit in a single patch since $m/r\to0$. Include **both local trees** in the patch spanning tree along with a tree of the boundary surface. This can be done at depth $O(r)$ without making surface frames depend on the interior. For example contract each of the three given trees and take a shortest path tree from the contracted boundary, then restore them. A simple path in the contracted tree meets each contracted vertex at most once. Surface depth is $O(r)$ and each inserted tree has diameter $O(m)$. Thus local $Y$ in these frames has exactly the interpretation above. All links incident to interior vertices remain integrated with the same conditional Haar rule. The estimates apply as well to separated rectangular boxes of bounded aspect, by the path calculation of VS111i §3 in four directions.

We claim the following comparison with $Y_*=(Pz)|_{\rm boxes}$ in four dimensions, where $P$ projects onto additive periodic curls and $z$ is standard in three colours. After discarding true mass $\le e^{-c u}$ the sublaw of $Y$ has density $\le1+C\beta^{-1/120}$ relative to $Y_*$ and at least $1-C\beta^{-1/120}$ except on comparison mass $\le e^{-c u}$. Here and below positive constants in the exponential are independent of large $K$ once the lower threshold on $\beta$ may depend on it.

1. OA64 §2 applies to every face by the same two-plane reflection and the five other faces at a link. The plane argument IN111i (3) also works, with a three-dimensional slice, since its norm and derivative constants use only prefix lengths. For the projection difference in IN111i (5) one now has $\|c\|_2\le C r^{-2}$, $\|c\|_1\le C$. The four-dimensional Green first differences are $O(r^{-3})$ on this shell. For example the dyadic Fourier pieces of frequency scale $b$ cost $C b^3(1+br)^{-6}$ by rescaling and integrating by parts, and sum to this bound. The cutoff derivative thus costs $C r^{-4}$ per site. There are still only $O(r)$ sheets in each orientation. The conditional mean per central face is bounded, except on probability $e^{-c u}$, by
$$
       C(u r^{-3/2}+u^2 r/\lambda+r^4 u/\lambda)
                           \le C u r^{-3/2}.                       \tag{3}
$$
   This follows by summing (3) of IN111i with odd order between $u$ and $u+2$, using the sheet Cauchy factor $C\sqrt r$. The face filling and prefix errors there are unchanged. The mean is fixed by the tangential boundary, even with the amended forest.

2. Select good exteriors by the same conditional Markov argument as IN111i §3. A typical curl list has norm bounded by $C r^2\sqrt u$ under both laws by the witness configuration and the Gaussian norm bound. The tree filling uses $O(r^2)$ squares, so the chart $\max |X_e|\le C_0 r^4\sqrt u$ omits at most $e^{-c u}$ in each conditional law. Its log density error after accounting for normalization is
$$
                         O(r^{16}u^{3/2}/\lambda).
$$
   Indeed this bounds $O(r^4)$ cubic errors and the smaller Haar errors. Including fixed tangential terms changes only the normalization.

3. The central covariance lower bound on the curl image is $c m^{-2}$, by extension from the box least-norm potentials as in IN111i (8). The trace of the covariance difference is $\le C m^4 r^{-4}$. The whitened deficit therefore costs at most $C m^6 r^{-4}$ in trace and the whitened mean norm at most $C m^3 u r^{-3/2}$. On a whitened ball of radius $C_2\sqrt u$, the log density error from changing these Gaussian parameters is at most
$$
             C[(1+u)m^6 r^{-4}+m^3 u^{3/2}r^{-3/2}
                                      +m^6 u^2 r^{-3}] .
$$
   The dimension is $O(m^4)=o(u)$. All displayed errors in steps 2 and 3 are $O(\beta^{-1/120})$. In particular $3/300+3/140-3/72<-1/120$. The two omitted Gaussian tails have mass at most $e^{-c u}$. Restrict the true law to good exteriors, the chart and this ball. For the lower density discard the comparison points where the conditional Gaussian chart loss integrated over good exteriors has relative density above $e^{-c u/2}$, as in IN111i §3. This proves the claim.

The same claim passes at fixed cutoff to the thermodynamic limit. On finitely many links the Wilson densities are uniformly bounded and equicontinuous relative to product Haar by conditioning on the rest. Only a fixed number of bounded smooth factors meet these links, with bounds depending on the cutoff. Hence weak convergence gives local total variation convergence by compactness. For the comparisons the finite covariance matrices converge by Fourier sums to the infinite lattice curl projection, with fixed image and the lower bound just proved. Thus Gaussian convergence is also in total variation. Equivalently pass the upper and lower integral comparisons for bounded functions with the indicated tail costs. A local reading with an essential bound can always use a representative with the same pointwise bound since local Wilson densities are strictly positive.

Apply the one-box lower comparison to $|F_m|^2$ choosing $K$ large compared with the constant in (1). The comparison function now has bounded **Gaussian** second norm, even if the family concentrates on rare values. For the pair, the Gaussian expectation of the absolute product is bounded by Cauchy from the two one-box bounds, without any independence. The exceptional masses in both laws times $\exp(2C\beta^{1/70})$ vanish by the choice of $K$. The density error on the rest tends to zero times the bounded absolute moment. Therefore $H_m(t)$ equals, up to $o(1)$, the centered Gaussian covariance of the two tree functions. The latter means may be taken in their Gaussian marginals by the one-box comparison. The pair was put in common patch frames, but the local functions discard the two root rotations. The functions themselves are fixed for all separations by using translated trees.

## 3. A uniform analytic kernel in inverse separation

For one colour the Gaussian first-degree pairing of face tests $f,g$ is
$$
   \langle f,Pg\rangle = \langle d^* f,(-\Delta)^{-1}d^*g\rangle ,
$$
where $-\Delta$ is the positive nearest-neighbour scalar Laplacian acting on each edge direction. This follows at each nonzero Fourier mode by exterior multiplication. Write $j=d^* f$ and give these local currents precisely this negative Sobolev norm. Null currents are removed. Each directional component has sum zero. Use independent copies for the colours.

We give the norm estimate needed when the number of variables diverges. For a unit current in a box and any array $a$ on a slightly enlarged box,
$$
 |\langle j,a\rangle|\le C m\,(\sup|a|+m\sup|\nabla a|).
$$
Indeed multiply $a$ by a cutoff equal to one on the box, supported on the enlargement with first differences at most $C/m$. Apply Fourier Cauchy against the gradient norm of that product, using $O(m^4)$ sites. Thus for a cross kernel $K(x,y)$ on the enlarged boxes, between unit currents the cost is at most
$$
 C m^2\sum_{i,j=0}^1 m^{i+j}
                   \sup|\nabla_x^i\nabla_y^j K(x,y)|.              \tag{4}
$$
Apply the single-current estimate twice, also to the differences. Reflections and translations of the boxes just permute the edge components, signs and positions with their usual reflected bases.

Let $G$ denote the scalar lattice Green kernel. Away from the origin,
$$
 \nabla^j\left[G(x)-(4\pi^2|x|^2)^{-1}\right]
                        =O(|x|^{-4-j}),\qquad 0\le j\le 2 .       \tag{5}
$$
Here differences are lattice differences on both terms for large $|x|$. For detail, subtract the multiplier $\chi(k)/|k|^2$ near zero from $1/(4\sum_a\sin^2(k_a/2))$, with a smooth cutoff one near zero and supported inside the frequency cube. On a dyadic shell $|k|\asymp b$ the remaining symbol after $j$ differences has derivatives of order $l$ bounded by $C_l b^{j-l}$ by Taylor expansion. Integrating by parts eight times after rescaling gives $C b^{4+j}(1+b|x|)^{-8}$ per shell, summable to (5). The smooth torus remainder decays faster. The continuum multiplier $1/|k|^2$ gives $(4\pi^2|x|^2)^{-1}$ by integrating the heat kernel in time. Its discarded high frequencies decay arbitrarily fast away from zero by dyadic integration by parts on scales $b\ge c$, also at finitely many neighbouring arguments. This proves (5).

For large fixed $t$, (4),(5) permit replacing $G(x-y+\lfloor mt\rfloor e_0)$ by the continuum kernel at displacement $x-y+mt e_0$ in operator norm with error $O_t(1/m)$, including the rounding by the first derivative bound. The coordinates $x,y$ here include the reflected positions but omit the long translation. With $w=1/t$ the replacement is the analytic array
$$
       \frac{w^2}{4\pi^2m^2}
       \left[1+2w(x_0-y_0)/m+w^2 |x-y|^2/m^2\right]^{-1}.
$$
On a fixed small disk the denominator stays away from zero, including on the enlarged boxes, and each difference adds a factor $O(1/m)$ to the bound. Thus by (4) the induced cross operator $C_m(w)$ is analytic in operator norm with uniform bounds. The coefficients of $w^2$ and $w^3$ vanish between two currents, by their zero sums separately in every component. Cauchy's bound on a smaller disk gives
$$
                       \|C_m(w)\|\le C |w|^4 .                   \tag{6}
$$
This bypasses any dimension factor from using individual plaquette errors for general nonlinear tests.

## 4. From all Gaussian degrees to the spectral density

Use orthonormal Gaussian chaos coordinates on each box with the first degree norm above. For centered Gaussian square-integrable functions the cross expectation is the sum of pairings of their degree-$j$ coefficients through the $j$th symmetric tensor power of the first-degree cross operator. Indeed apply the Gaussian exponential generating function to two linear forms, then compare coefficients and extend by Hermite density. Use complex bilinear extension in the cross kernel, conjugating the fixed test coefficients on the reflected side as appropriate. With the standard isometric chaos normalization there is no extra factorial. The sums of squared coefficient norms are bounded by §2. Degree one vanishes by simultaneous colour invariance of each tree function, and centering removes degree zero.

Choose the disk so (6) is below $1/2$. Use $C_m(w)$ in this expansion for $h_m$. It is uniformly analytic there, with $|h_m(w)|\le C |w|^8$ by Cauchy–Schwarz. At real large $t$ the true Gaussian cross operator differs by $O_t(1/m)$ and eventually has norm below $3/4$. The tensor power error is at most $j(3/4)^{j-1}$ times the operator error, uniformly bounded in degree. This proves (2), including when the test functions vary arbitrarily with cutoff.

By extracting the Taylor coefficients using the uniform bounds we obtain a convergent series $\sum_{j\ge8} a_j t^{-j}$ equal to the matched return at all sufficiently large $t$. The coefficients satisfy $|a_j|\le C B_0^j$ for a finite $B_0$. Put
$$
                 g(E)=\sum_{j\ge8} a_j E^{j-1}/(j-1)! .          \tag{7}
$$
This is entire and grows at most exponentially on the positive axis. For large $t$ its Laplace transform is the return by absolute integration. Multiplying both measures by $e^{-t_0 E}$ at a sufficiently large $t_0$ gives finite measures agreeing on all powers of $e^{-E}$, hence equal by polynomial density on $[0,1]$ after pushforward. The spectral measure is therefore $g(E)dE$, including at zero. Positivity and continuity make $g$ real and nonnegative there and on the positive axis. If $v\ne0$, $g$ cannot vanish identically or on any interval. The first nonzero coefficient is positive. This proves the dichotomy and the assertion about the invariant subspace by density.

## 5. A surviving vector with the stated normalization

Choose a real nonnegative smooth bump $\psi$ of positive integral supported strictly inside a fixed positive-time box with a buffer. In its tree chart form the bounded gauge-invariant real reading
$$
     F_m=\exp(-|Z_m|^2),\qquad
     Z_m=m^{-2}\sum_x \psi(x/m) Y_{12}(x).
$$
Use a box and tree of depth $O(m)$ as above. The indices 1 and 2 are spatial. Reflect the complete prescription for the other box. Their boxes can be chosen with time gap greater than ten times their side already at $t=0$ by moving the bump forward. The comparison thus holds at every fixed $t\ge0$. For this example one can use the exponential of the same linear form everywhere on the Gaussian image. The extension outside the principal chart is immaterial, because there the retained comparison density is zero and the comparison exceptional mass tends to zero.

The Gaussian variance per colour tends to
$$
 V=\int_{\mathbb R^4}\frac{k_1^2+k_2^2}{|k|^2}|\widehat\psi(k)|^2
                                  \frac{d^4 k}{(2\pi)^4}>0 .
$$
Indeed after scaling momenta by $m$, the sampled smooth transform $m^{-4}\sum_x\psi(x/m)e^{-ik\cdot x/m}$ converges pointwise, with arbitrary polynomial decay uniform on $[-\pi m,\pi m]^4$ by summation by parts. The curl multiplier is bounded by one. The same argument with the reflected bump gives the limiting cross covariance
$$
 c(t)=\int_{\mathbb R^3} e^{-t|p|}
   \frac{p_1^2+p_2^2}{2|p|}
   \left|\int \psi(x)e^{-|p|x_0-i p\cdot\mathbf x}\,d^4x\right|^2
                                   \frac{d^3 p}{(2\pi)^3} .
$$
This follows by integrating the scalar time frequency, whose inverse transform at separation $u>0$ is $e^{-u|p|}/(2|p|)$ by the one-dimensional Green equation. Reflection does not reverse either spatial direction. Thus $c(0)>0$ and $c(t)\sim c_* t^{-4}$ with $c_*>0$ by scaling and dominated convergence. The centered reflected return tends to
$$
          [(1+2V)^2-4c(t)^2]^{-3/2}-(1+2V)^{-3}.
$$
This Gaussian integral is positive at zero and asymptotic to a positive multiple of $t^{-8}$. Its power series in $c(t)^2$ has positive coefficients, so the return itself is the Laplace transform of a finite positive measure by convolution. It defines a nonzero centered cyclic time representation. The example is a short-scale obstruction on the original Wilson law. Constructing an interacting continuum theory with a different calibration and proving a gap there remain separate problems.
