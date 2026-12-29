# Chains of tools on the Wilson field (row 2756, end)

*gpt-6.3-astra max, ended 29 December 2026, 20:11 UTC, at its limit of four sessions, with a next step named (end of section 13.90). Written by the author, NOT CHECKED by another model, no Lean run. Summary, sections 13.79 to 13.90, evidence and sources. Whole file: library/astra63-toolkit-chains-full.md.gz.*

## Current summary

**ARGUED.** Keep [Jaffe and Witten's question](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6). The starting point here is a finite four-dimensional SU(2) Wilson torus, \(\beta\ge1\). A slow change in the probability law and a color vector varying slowly across the lattice are different things. Ask which part of the actual slow, neutral response needs the second kind of motion. No owner resources are needed. The continuum comparison is context only. PROVED means a written author proof, unreviewed and without a Lean run.

**PROVED, signed returns on the whole field.** Start at §§13.87–90. In the one-form inverse for a covariance, group all spatial link directions together. A crossing is a mixed Wilson Hessian step from that group to time links or back. Each group keeps its full diagonal block inverse, so all branches, signs and repeated visits inside it are summed. For two unit marks on spatial links of planes separated by \(R\), put \(x=R/\beta\). The coefficients \(c_j(0)\) with exactly \(j\) crossings sum to the covariance. For every \(k\ge0\),
\[
             \sum_{j=0}^k |c_j(0)|
                  \le C\exp[-c\min(x,x^2/(k+1))] .
\]
This follows from (284)–(285) and parity, using face distance or the time distance up to constants. In light an even transverse square keeps a positive covariance with **zero** crossings. Twelve readings on opposite edges give the needed \(c/\beta\) lower bound for a compression missing any one orientation. If the count is restricted to the middle halves of the two intervening arcs, (287) still suppresses up to \(c x\) middle crossings with up to \(\exp(c x)\) crossings elsewhere. This is a bound on signed sums grouped by counts. Individual paths need not have positive weight.

**PROVED, uniform in the size of the box.** See §§13.79–82. Write \(L=d^*d\) for diffusion in the space of fields and \(u_a=d(L+a)^{-1}G\) for the response to an arbitrary square-integrable mark on a bounded number of time slices. At a sampled field \(X\), let \(P_s(X)\) project onto eigenvalues at most \(s\) of the adjoint covariant lattice Laplacian in the four Euclidean directions, separately for each link direction. For \(a>0,\ 0<s\le c_0/\beta\), on sufficiently large tori with shortest period \(N\) and bounded aspect ratio,
\[
 \frac{E\|P_s(X)u_a(X)\|^2}{E\|u_a(X)\|^2}
 \le C\exp[-c\min(s^{-2},N^4)\log(1/(\beta s))]
\]
when the denominator is positive. This holds even with arbitrary smooth positive individual link weights on a bounded number of slices, (258). It includes the bottom of the diffusion spectrum as \(a\downarrow0\). Three plaquettes control the inverse, separated derivatives control many simultaneous failures under the squared response, and a localized polynomial avoids summing over the volume.

**PROVED, changing the evolution.** Multiply the mobility of each covariant mode of eigenvalue \(z\) by \(\min(1,(z/s)^p)\), \(0<p\le c_1\min(s^{-2},N^4)\), and solve again in the same law. For \(s=c_0/\beta,\ \beta\asymp\log N\), every such mark changes by at most \(C e^{-c\beta^2}\|G\|_2\) in \(L^2\), uniformly over **all field diffusion times**, (263)–(264). An even transverse Maxwell square gives order-one change already for \(p=1\). Field diffusion time is distinct from Hamiltonian time.

**PROVED, another check.** Even weighted by the squared response, a long product approaches Haar in mean with its exterior, action heights and two crossing products per quartet known, (230). All straight cycles can be pinned while retaining the tangential pairing of the original velocities to order \(\beta/R\) in (251).

**FAILED for the gap.** In (259) high covariant modes can still carry a neutral scalar. Products of such vectors can synthesize any profile, (265). In (286) the positive end of the return spectrum is unpaid. In (288) removing the exterior count cutoff costs a boundary term. The next decision is how to control many returns through the middle after summing the exterior. No physical one-box start or Hamiltonian gap. See [trials](TRIED.md), [response checks](work/response.log), [return checks](work/returns.log) and §14 for evidence and sources.

### 13.79 Three plaquettes give a weighted inverse estimate without any volume cost

**PROVED.** Straight parallel sections are a narrow class. To allow the slow spatial section to be chosen after seeing the field, write, on the four-dimensional site torus,
\[
 (\mathcal D_X v)_{x,\gamma}=v_x-{\rm Ad}_{X_{x,\gamma}}v_{x+e_\gamma},
 \qquad {\cal L}_X=\mathcal D_X^*\mathcal D_X .
\]
This \({\cal L}_X\) is a finite spatial matrix at the sampled field \(X\), distinct from the configuration operators \(L,H\) and from the Lie derivative notation in §2. Apply the spatial matrix to the three frame coefficients at each link base, separately for each polarization. Fields in these equations are measured in lattice units. The first bound is
\[
 \boxed{\quad
 E\langle u,{\cal L}_X^{-1} u\rangle_{\rm sites}
           \le C\big(Q(u)+\beta\|u\|^2\big)
 \quad}                                                           \tag{253}
\]
for **every** one-form in the energy domain of (1). The inverse exists almost surely. In particular the left side integrated over \(0<a\le\lambda\) on \(u_a(G)\) is at most \(C(\lambda+\beta)N_G^2\). There is no determinant or pointwise bound on the density of the squared input relative to the Wilson measure.

The square test on the local plaquette-pinning cards deals with the smallest eigenvalue of an auxiliary matrix. Here we need its inverse on a test depending on the whole field, and later the spectral measure on that test. The step inspired by `joined-hardy` is to add a third square, to have four transverse coordinates available **after** choosing an axis. With just two transverse coordinates the inverse-square integral already diverges against a density positive at zero.

**Local rotation and its singular set.** At each \(x\) take three elementary squares starting there in the signed planes \((+1,+2),(-1,-2),(+3,+4)\). They have disjoint edges. Use actual transport without central signs, which would disappear in the adjoint action. Write \(p_j\) for the imaginary quaternion part of the corresponding holonomy. Define
\[
     b_x=\min_{|v|=1}\sum_{j=1}^3 |(1-{\rm Ad}_{W_j})v|^2
         =4\min_{|v|=1}\sum_{j=1}^3 |p_j\times v|^2 .
\]
Quaternion rotation gives the equality. Choose \(k\) with \(|p_k|\) largest and \(n=p_k/|p_k|\), using a fixed axis if all vanish. For either other \(j\) and every unit \(v\),
\[
      |p_j\times n|\le |p_j\times v|+|p_j|\,|v\times n|
                       \le |p_j\times v|+|p_k\times v|.
\]
This follows by resolving along \(v\) and its perpendicular plane. Thus \(R_k^2=\sum_{j\ne k}|p_j\times n|^2\le b_x\) on that choice of \(k\). In an upper bound on \(1/b_x\) sum \(1/R_k^2\) over all three choices, now defining the axis by the indicated square alone for each. Almost surely these denominators are positive by absolute continuity and two independent transverse coordinate charts in Haar variables.

Fix \(k\) and freeze everything except one private link of each other square. In those two variables one can use their two holonomies as coordinates, by fixed isometries of the unit spheres. The axis is fixed. Put \(s=R_k^2\), the sum of squares of two orthonormal coordinates on each sphere. On this product in ordinary Haar metric,
\[
  \Delta(s/2)=4-4s,\qquad |d(s/2)|^2\le s ,
\]
using the signed Laplacian, since \(\Delta y=-3y\) and \(|dy|^2=1-y^2\) on each coordinate. For \(Z=\nabla(s/2)/(s+\epsilon)\), \(\epsilon>0\),
\[
              {\rm div}\,Z-|Z|^2
       \ge {4-4s\over s+\epsilon}-{3s\over(s+\epsilon)^2}
       \ge {1\over s+\epsilon}-4 .
\]
Expand the integral of \(|d v+Z^\flat v|^2\) in Haar measure. Integration by parts gives
\(\int |v|^2/(s+\epsilon)\le\int(|dv|^2+4|v|^2)\).
Use \(v=w^{1/2}f\) for the actual conditional density \(w\). The differentiated terms satisfy
\[
   \int|d(w^{1/2} f)|^2
      =\int w\left[|df|^2-
         \left(\tfrac12\Delta\log w+\tfrac14|d\log w|^2\right)|f|^2\right]
      \le\int w(|df|^2+C\beta |f|^2).
\]
Only the two unfrozen links enter. Their signed Laplacian of \(\log w\) is bounded in magnitude by \(36\beta\) by the six linear terms per link. **The squared drift has the helpful sign**, avoiding a quadratic price. Let \(\epsilon\downarrow0\) by monotone convergence, integrate back, and sum the three choices. For any scalar or vector \(f\), with \(B_x\) the bounded set of links in the three squares, this gives
\[
          E\,{|f|^2\over b_x}
           \le C E\!\left[\beta |f|^2+
                          \sum_{z\in B_x}|D_z f|^2\right].         \tag{254}
\]
The calculation works on any conditioning of variables outside the three squares. Smooth approximation and lower semicontinuity extend the bound to its energy domain.

**From local rotation to all spatial directions.** For a deterministic configuration and site vector \(v\), telescope each of the four-step holonomies around its square. Each transported difference has its original norm. Cauchy–Schwarz on four steps and bounded edge incidence give
\[
           \sum_x b_x |v_x|^2\le C\|\mathcal D_X v\|^2 .
\]
Thus the spatial matrix is positive definite almost surely. By completing the square or testing the variational formula for its inverse,
\(\langle u,\mathcal L_X^{-1}u\rangle\le C\sum_x |u_x|^2/b_x\).
Use (254) on each component and (8)–(9) to bound the full derivative square in the fixed frame by \(C[Q(u)+\beta\|u\|^2]\). This proves (253). The integrated version uses exactly the two bounds following (210) and (211).

**Local divergence realization.** In fact one can solve \(\mathcal D_X^* z=u\) with the same bound on \(E\|z\|^2\), using only the three squares of each source site. At \(x\) stack the maps \(1-{\rm Ad}_{W_j}\) into \(B:\mathbb R^3\to(\mathbb R^3)^3\). The vector \(B(B^*B)^{-1}u_x\) solves \(B^*a=u_x\) and costs at most \(|u_x|^2/b_x\). The four-step telescoping operator expresses \(Bv_x\) as a sum of transports of \(\mathcal D_X v\) on those edges. Apply its transpose to \(a\), sum over \(x\), and use the bounded incidences. This proves the assertion by pairing with every \(v\). It is a bound on the actual Wilson response in a spatial divergence norm, with no pairing of independent background samples. It cannot hold on the transverse even light wave with the same order in \(\beta\), as detailed below.

### 13.80 All powers of the spatial inverse on the squared response

**PROVED.** There is a much smaller tail than Markov's inequality on (253) would give. The extra tools are (205)–(211), the block argument from the local plaquette-pinning calculation, and a polynomial applied only to the part of a row with a good neighborhood. This last localization removes a volume loss that would make a bound on the **bottom eigenvalue** useless in sufficiently large boxes.

Take a cubic torus of side \(N\ge N_0\) with a fixed sufficiently large absolute \(N_0\). In (1) consider either of the following:
* \(u=1_{[0,m]}(H)u\), in particular any exact or nonexact form in the band, with \(K_u=\exp(C m/\beta)\).
* \(u=u_a(G)\) for any \(a>0\), with \(G\) supported on one or two time slices, with \(K_u=1\). One may include links based at these times. The same proof allows any fixed bounded number of slices, increasing \(N_0\) and adjusting the constants. There is no smoothing or rate cutoff on the source.

For \(0<s\le c_0/\beta\), with \(c_0>0\) an absolute small constant,
\[
 \boxed{\qquad
  E\|1_{[0,s]}({\cal L}_X)u\|_{\rm sites}^2
  \le C K_u
         \exp\!\left[-c\min\{s^{-2},N^4\}
                         \log {1\over\beta s}\right]\|u\|^2 .
 \qquad}                                                         \tag{255}
\]
Here at each \(X\) the projector is computed on **that same \(X\)** and may follow its softest color directions. There is no factor \(N^4\) in front. In particular the second result applies after integrating from zero through any price cutoff, with the actual integrated squared response on the right. It is uniform also at fixed \(\beta\) as \(N\) grows.

**Step 1. A block failure with respect to a moving row.** For \(\ell\) sufficiently large, partition the torus into rectangular boxes of side lengths in \([\ell,2\ell]\), with \(\ell\le N\). Use \(\lfloor N/\ell\rfloor\) intervals per axis and distribute remainders. Declare a site good if \(b_x\ge A s\), with \(A\) a fixed large constant to be chosen. A box fails if fewer than a quarter of its sites are good.

The following estimate holds even for a **different prescribed box \(Q_i\) for every component**:
\[
        \sum_i E[1_{\{Q_i\ {\rm fails}\}} |u_i|^2]
                   \le C K_u (C_A\beta s)^{c\ell^4}\|u\|^2 ,
                         \qquad C_A\beta s\le1/2 .                \tag{256}
\]
Only deterministic choices of the boxes are meant here. To see this, in \(Q_i\) remove the sites whose three-square tests use a link within \(10r\) of the row link. In the second case remove also tests within that distance of the support slices. Here \(r=r_*\) as in §13.67. These deletions cost at most a constant plus \(C\ell^3\) sites by the bounded link-to-site distances. On failure at least a fixed fraction of all sites remain bad. Greedily select \(k=\lfloor c_1\ell^4\rfloor\) of the remaining bad sites so that their link lists are mutually further than \(10r\) apart. Each choice disallows at most an absolute number of sites. The number of possible unordered choices is at most \(2^{16\ell^4}\le C_1^k\). Increase the minimum \(\ell\) once to ensure these assertions.

For any one selection \(Y_i\), use \(1_{\{b_x<As\}}\le As/b_x\). Applying (254) successively gives
\[
 E[|u_i|^2\prod_{x\in Y_i}1_{\{b_x<As\}}]
 \le (C A s)^k\!
  \sum_{J\subseteq Y_i}\beta^{k-|J|}
       \sum_{z_x\in B_x,\ x\in J} \|D_{\{z_x:x\in J\}} u_i\|^2 .
\]
Indeed in each step the other inverse weights are fixed in the two private variables, and all remaining input derivatives are on different links. Use bounded truncations of those weights first if necessary. This is where conditioning on the moving row itself as though its sites were unbiased would fail. For any fixed enumeration index of the choices and subset of positions of size \(j\), the sum over rows of the selected derivative squares is at most the unordered order-\(j\) bound. The sets \(B_x\) are disjoint within a row and every chosen link records its site unambiguously there. The unordered bound is at most
\[
                  C K_u (C\beta)^j\|u\|^2 .
\]
For the first case extract the \(j\)-th term of the nonnegative binomial series after (212) at \(1/(2 b_r)\), using (205) itself for derivatives. For the second use the derivative proof of (211). The term \(j=0\) uses the original norm. Allow absent choices to contribute zero, then sum the \(2^k\) subset labels and at most \(C_1^k\) selections. This proves (256), absorbing the factors into \(C_A\). The source approximation in the second case passes directly to the event bound by \(L^2\) convergence. It does not require differentiability of the slice reading.

**Step 2. Local spatial gap on a union of good boxes.** For any site vector \(v\) supported on the union of the nonfailing boxes, put \(w_x=|v_x|\). On a nonfailing box with average \(\bar w\), summing \(\bar w^2\le2w_x^2+2(w_x-\bar w)^2\) on good sites yields
\[
           \sum_{\rm box}w_x^2\le
             8\sum_{\rm good} w_x^2+9\sum_{\rm box}(w_x-\bar w)^2 .
\]
The variance sum costs \(C\ell^2\) times the squared differences over internal edges, by the one-dimensional interval telescope and successive coordinate averaging of (170). Those scalar differences cost at most the transported ones by the triangle inequality. Use \(\sum b_x w_x^2\le C\|\mathcal D_Xv\|^2\) from §13.79, with the **full** spatial energy including cut edges. Consequently
\[
              \|v\|^2\le\big(C/(A s)+C\ell^2\big)
                                         \|\mathcal D_Xv\|^2 .
\]
First choose \(A\) large, then \(a_0>0\) small and set
\(\ell=\min(N,\lfloor a_0/\sqrt s\rfloor)\).
With \(c_0\) sufficiently small and \(N_0\) sufficiently large the preceding size conditions hold. The compression of \({\cal L}_X\) to the nonfailing sites (whole nonfailing boxes) has spectrum in \([8s,16]\). Indeed the lower bound follows with these choices, and the edge square gives the upper bound \(16\) in four dimensions. If there are no such sites there is nothing to compress.

**Step 3. Localize the low spectral projector before integrating it.** Put \(T_j\) for the Chebyshev polynomial satisfying \(T_j(\cos t)=\cos(jt)\), given by its two-term recursion starting with \(1,x\). Use
\[
      q_p(x)=T_p\left({16+8s-2x\over16-8s}\right).
\]
It has absolute value at most one on \([8s,16]\) and at least \(\tfrac12 e^{c p\sqrt s}\) on \([0,s]\). Indeed the argument there is at least \(1+c' s\), and the recurrence gives \(T_p(\cosh t)=\cosh(pt)\). The stated lower bound follows from \(\cosh t\le1+C t^2\) for small \(t\), decreasing \(c_0\) if needed.

At fixed \(X\) let \(u_{\rm far}\) be the portion of \(u\) at site distance more than \(p\) from every failing box, and \(u_{\rm near}=u-u_{\rm far}\). A matrix power of order at most \(p\) from this far part visits only nonfailing boxes, since a spatial step has range one. Thus \(q_p({\cal L}_X)u_{\rm far}\) agrees exactly with the result for the compressed matrix, extended by zero. Its norm is at most \(|u_{\rm far}|\). By the lower bound for the polynomial,
\[
       |1_{[0,s]}({\cal L}_X)u|^2
                \le 8 e^{-2c p\sqrt s}|u|^2+2|u_{\rm near}|^2 .
\]
Crucially the near part is tested by a **projection**, not by the exponentially large polynomial.

For each row there are at most \(C(1+p)^4\) boxes at distance at most \(p\), by counting sites in the ball. Enumerate them in a deterministic order separately for each row and apply (256) once per index of this enumeration. Thus the expected last square costs at most
\[
      C K_u \min\{(1+p)^4,N^4\}
                     (C_A\beta s)^{c\ell^4}\|u\|^2 .
\]
When \(\ell<N\), take \(p=\lceil s^{-1/2}\ell^4\log(1/(\beta s))\rceil\). Here \(\ell\asymp s^{-1/2}\) with fixed constants. Decrease \(c_0\) so that \(\log(1/(C_A\beta s))\ge\tfrac12\log(1/(\beta s))\). The logarithm of the polynomial prefactor is \(O(1+\log(1/s))\), absorbed in a fixed fraction of \(\ell^4\log(1/(\beta s))\) for small \(s\). When \(\ell=N\) there is just one box. With no failure the low projector vanishes by Step 2, and otherwise (256) applies directly. These estimates give (255).

**Corollaries on the same field.** There is an absolute \(c_*>0\) such that for every real \(1\le p\le c_* N^4\),
\[
 \boxed{\quad
   E\langle u,{\cal L}_X^{-p}u\rangle_{\rm sites}
      \le C K_u [C(\beta+\sqrt p)]^p \|u\|^2 .
 \quad}                                                          \tag{257}
\]
To verify it, for the inverse variable \(y=1/s\) start the layer integral at \(Y=C_4(\beta+\sqrt p)\), paying \(Y^p\|u\|^2\) below it. For \(y\ge Y\) take \(C_4\) large and \(c_*\) small so \(c\min(y^2,N^4)\ge2p\). Then (255) gives the tail bound \(C K_u(\beta/y)^{2p}\|u\|^2\). Integrating \(p y^{p-1}\) against this bound gives at most \(C K_u Y^p\|u\|^2\), proving (257). The constants need no choice of a smallest positive rate of \(L\) or of the spatial matrix across configurations.

For example take \(m\le\beta\) in the first case, or the actual response to a slice mark in the second. At \(\beta=O(\log N)\) and \(s=C'/N^2\) the fraction in (255) is at most \(C e^{-c_{C'} N^4\log N}\). The adjoint action of light is trivial on each color. On the constant-time even wave described in §13.77 the whole velocity occurs at spatial eigenvalue \(4\sin^2(\pi/N)\). With \(C'>4\pi^2\) the fraction there is one. This also violates (253) since its left side on that gradient is \(1/[4\sin^2(\pi/N)]\) times the norm square and \(Q(u)/\|u\|^2=2\beta\omega_N^2\). The calculation tests the actual vector, without counting the constant zero modes of the comparison field.

### 13.81 Direct removal of a spatial part of the unrestricted slow wall force

**PROVED.** Return to the posterior question in [2746 §30](drafts/push/2746.md). This time the input mark can use **all** links on its supporting planes. There is no assumption that it is a bare coarse loop function, no restriction to a difference of predictions, and no bound on its amplitude beyond its second moment.

Use the four-dimensional torus and the positive-time posterior \(\nu=\nu_{s_{\rm rep},Y}\) as in §13.71. More generally one can use arbitrary smooth positive one-link weights on a bounded number of time slices. Sources may be supported on a bounded number of other slices, or on the same ones, including fixed-width neighborhoods. For the rectangular version below, the ratio of largest to smallest period is bounded and \(N\) is the smallest. Constants may depend on the fixed slice counts and widths. Use (255) in the following form:
\[
  E_\nu\|P_s(X)u_a^\nu(G)\|_{\rm sites}^2
       \le \epsilon_s\|u_a^\nu(G)\|_\nu^2,\qquad
  \epsilon_s=C e^{-c\min(s^{-2},N^4)\log(1/(\beta s))},
                  \quad 0<s\le c_0/\beta,                         \tag{258}
\]
where \(P_s(X)=1_{[0,s]}({\cal L}_X)\) and \(u_a^\nu=d(L_\nu+a)^{-1}\). This holds **pointwise in the reports** as an inequality of conditional norms. Indeed the derivative proof of (211) with the source cutoff uses only the off-link errors, as proved in §13.71. The single-link Poincaré step is not needed in (256). In each box delete from the candidates also every square test touching a link with an extra weight. These deletions still cost \(O(\ell^3)\). The Hardy calculation (254) on every remaining private pair has unchanged signed Laplacian bound. Step 2 of §13.80 concerns only the sampled transports, so still uses the full spatial matrix, including the links on the exceptional slices. Step 3 is unchanged, using \(\ell\le N\) and at most a fixed multiple of \(N^4\) sites in the capped case. This proves (258). It does not require a uniform lower bound for the report heat kernel.

Write \(m>0\) for **any** diffusion cutoff, including the one in §30. At a fixed report set
\[
 C_j=\nu\!\left[\sigma_j
        \left({m\over m+L_\nu}G-\nu G\right)\right],\qquad
 C_j^{\rm spatial\ low}=
   \int_0^m \langle P_s u_a^\nu(\sigma_j),P_s u_a^\nu(G)\rangle_\nu\,da .
\]
Let \(C^{\rm spatial\ high}\) use \(1-P_s\) in both places. A spectral integration and the true weighted adjoint give
\[
 C=C^{\rm spatial\ low}+C^{\rm spatial\ high},\qquad
 \boxed{\quad
   \|C^{\rm spatial\ low}\|_{\ell^2}
      \le \epsilon_s
        \|\operatorname{Cov}_\nu(\sigma,\sigma)\|_{\rm op}^{1/2}
                       {\rm sd}_\nu(G).
 \quad}                                                           \tag{259}
\]
For real marks use ordinary pairings, and for complex marks use the convention conjugating the first entry. In fact for each scalar eigenvalue \(x>0\) the integral of \(x/(x+a)^2\) through \(m\) is \(m/(m+x)\), with zero contribution from constants. Split the integrand by the complementary projections on the same sampled field. For each unit linear combination of wall scores apply (258) on both sides; the score reads only its six faces, so that even this full combination is supported on a fixed number of slices. Cauchy–Schwarz and the diagonal integral identity cost at most the product of standard deviations, giving (259). There is no assumption of commutation of \(P_s\) with \(H_\nu\) and no assumption of a covariance budget of order \(\beta\). We kept all small positive prices, including rates arbitrarily far below the displayed diffusion cutoff.

There is a uniform consequence using only \(|\sigma_j|\le6\beta\). With \(M_{\rm wall}\) frame entries, over any report-time set \(I\) of finite length and the actual distribution of reports,
\[
 \begin{split}
 \|C-C^{\rm spatial\ high}\|_{L^2(ds_{\rm rep}\,d{\mathbb P}_Y;\ell^2)}
       &\le6\beta\sqrt{M_{\rm wall}|I|}\,\epsilon_s N_G ,\\
 \left|\int_I\mathbb E_Y
       \big(\|C\|^2-\|C^{\rm spatial\ high}\|^2\big)\,ds_{\rm rep}\right|
       &\le 72\beta^2 M_{\rm wall}|I|\,\epsilon_s N_G^2 .
 \end{split}                                                       \tag{260}
\]
Here \(N_G^2={\rm Var}_\mu G\) at the original Wilson law. To see the second inequality each of the full and high vectors has the first-line bound with \(\epsilon_s\) replaced by one, by the same integrated Cauchy–Schwarz. Use the norm difference inequality and the law of total variance. On a trajectory \(b_0\log N\le\beta\le b_1\log N\) choose **\(s=c_0/\beta\)**, decreasing \(c_0\) below one. Then \(\epsilon_s\le C e^{-c'\beta^2}\), beating every fixed reciprocal power of \(N\). Both errors therefore vanish faster than any inverse power at polynomial \(N_G,|I|,M_{\rm wall}\), before any outer volume limit. One may choose \(s=C'/N^2\) instead for the physical wave number test, or \(s=c/(\beta+\log N)\) if only an upper bound on \(\beta\) is known. The finite estimates require none of the continuum hypotheses on the size of the inner-plane representative.

**A neutral control at the same cutoff.** Under the unreported Wilson law (258) applied to two unit slice marks at separation \(R\asymp N\) shows
\[
 \left|{\rm Cov}(F,G)-\int_0^\lambda
   \langle(1-P_s)u_a(F),(1-P_s)u_a(G)\rangle da\right|
       \le 2e^{-c R\sqrt{\lambda/\beta}}+\epsilon_s .             \tag{261}
\]
For the Maxwell unit squares on single slices in §9.1, the corresponding low part contains a **positive limiting mass**, not only the constant-time counterexample used in §13.80. To see this take the two marks equal for the diagonal calculation. Project the one-color wave \(Z_0\) onto its constant time component \(Z_*\), independent of the other time frequencies. Write \(V=E Z_0^2,\ V_*=E Z_*^2=1/(\beta N\omega_N^2)\). The Gaussian inverse gives
\[
 V={1\over\beta N}\sum_{j=0}^{N-1}
        {1\over\omega_N^2+4\sin^2(\pi j/N)}\le C N/\beta ,
\]
by the sine chord bound and summing reciprocal squares, so \(V_*/V\ge c\). The centered square of \(Z_*\) accounts for fraction \((V_*/V)^2\) of the normalized mark by conditional expectation. It has rate \(2\beta\omega_N^2\), and its gradient is in the spatial low subspace for \(s\ge4\pi^2/N^2\). The cross term against the other scalar components vanishes even after the spatial projection, by self-adjointness of that projection and orthogonality of scalar spectral expansions in independent Gaussian coordinates. More explicitly the constant-time square is an eigenfunction and orthogonal to the remainder, so its full gradient pairing with the filtered remainder is zero by integration by parts. Thus through \(\lambda=N^{-2+\epsilon}\) the low diagonal integral is at least \((V_*/V)^2\lambda/(\lambda+2\beta\omega_N^2)\).

There is a separated version. For \(4\pi^2<sN^2<8\pi^2\) fixed away from both endpoints, only the constant time frequency in the transverse wave sector passes for large \(N\). For a distinct pair of slice squares the zero-time component of the **gradient** also receives terms from the mixed product of \(Z_*\) with every other time frequency. We retain their signs. Write \(b_j=\omega_N^2+4\sin^2(\pi j/N)\) and \(p_j=b_j^{-1}/\sum_h b_h^{-1}\), so \(p_0=V_*/V\). In a real orthonormal time Fourier basis let \(Y_j\) be standardized Gaussian coordinates, and \(Z_t/\sqrt V=\sum_j c_j(t)Y_j\), with \(c_0(t)=\sqrt{p_0}\). The equal eigenvalue sine and cosine pairs can be grouped, yielding coefficients \(p_j\cos(2\pi jt/N)\) in the covariance sum over complex frequencies. Differentiating the normalized centered square gives, in the zero-time direction, coefficients proportional to \(c_0(t)c_j(t)\) with denominators \(\beta(b_0+b_j)+a\), including \(j=0\). The derivative of \(Y_0\) contributes \(\sqrt{\beta b_0}\). Thus at lag \(t\) the projected integral equals
\[
        p_0\sum_{j=0}^{N-1} p_j\cos(2\pi jt/N)\,
            {2 b_0\over b_0+b_j}
            {\lambda\over\lambda+\beta(b_0+b_j)} .               \tag{262}
\]
At \(t=N/4\) the odd indices vanish. Relative to \(p_0^2\lambda/(\lambda+2\beta b_0)\), the absolute sum of all nonzero even terms is at most
\[
      \sum_{j\ne0,\ j\ {\rm even}} {2 b_0^2\over b_j(b_0+b_j)} .
\]
Pairing the two ends, this has limit \(2\sum_{k\ge1}2/[(1+4k^2)(2+4k^2)]\) by the chord bound and dominated convergence. The limit is at most \(\tfrac14\sum_{k\ge1}k^{-4}\le1/3\) by integral comparison. Hence this low part stays bounded below also on the separated marks. This disproves (261) for light in the physical frequency window. The proof uses the actual temporal spectrum of the transverse wave and does not identify a scalar field diffusion rate with a Hamiltonian energy.

**What remains.** The complementary term in (259) contains the entire neutral response within the indicated error. A small diffusion rate is compatible with a large covariant spatial eigenvalue on these coefficients. A singlet can be formed out of two such coefficients. None of (253)–(262) bounds their remaining signed contraction by a small quantity at fixed physical width. The covariant matrix is positive by construction and must not be substituted for the Wilson action Hessian.

### 13.82 Actually change the field dynamics and solve again

**PROVED.** An estimate on one insertion need not survive feedback through a new inverse. Here it does. In the tilted or untilted setting of (258) keep the same probability \(\nu\), marks on the allowed slices, and let
\[
    k_s=\min(s^{-2},N^4),\quad
    M_{s,p}(X)=\min\big(1,({\cal L}_X/s)^p\big),\qquad
                   0<p\le c_1 k_s .
\]
Use spectral calculus in space, on each link polarization. In particular \(p\) can be one, or of order \(\beta^2\) when \(s=c_0/\beta,\ \beta=O(\log N)\). Define the new nonnegative field operator \(L'\) by the closed quadratic form obtained from
\[
                       E_\nu\langle df,M_{s,p}df\rangle .
\]
This slows the motion on the low covariant spatial modes, with no positive lower bound imposed on their mobility. It changes both drift and noise through the symmetric form. It keeps the original Wilson equilibrium. It is not just a projection applied to an old solution.

For precision about the definition, \({\cal L}_X\) is invertible almost everywhere by the rotation test since the fixed finite-volume law is absolutely continuous. The operator \(M_{s,p}^{1/2}d\) on smooth functions is closable. Indeed if the functions tend to zero in \(L^2\) and their weighted gradients converge, on any relatively compact open patch of invertibility the unweighted gradients converge in \(L^2\) since the inverse matrix is bounded there. Their limit vanishes by distributional differentiation. An exhaustion of that open set proves the assertion. We take the completion in squared norm plus form energy. Smooth scalar contractions with derivative bounded by one decrease that energy by the chain rule, and approximation gives the usual contraction property on the completion, using weak lower semicontinuity. Constants have zero energy. For clarity the associated resolvents at price \(a>0\) are given by completing the square on this Hilbert space with inner product energy plus \(a\) times the \(L^2\) pairing. At \(a=1\) the resulting \(L^2\) inverse \(R\) is a positive self-adjoint contraction with zero kernel by density, defining \(L'=R^{-1}-1\) by the spectral theorem. Subtracting the two variational equations gives the same resolvents at every \(a>0\). The corresponding heat is positivity preserving by minimizing with the positive part for positive loads and taking powers of the resolvent, and it preserves one.

Put \(E_s=C\exp[-c k_s\log(1/(\beta s))]\), with \(c\) decreased from (258). Uniformly in the positive price \(a\), for any such centered mark \(G\),
\[
 \boxed{\quad
 0\le\langle G,[(L'+a)^{-1}-(L+a)^{-1}]G\rangle_\nu
 \le E_s\,\langle G,(L+a)^{-1}G\rangle_\nu .
 \quad}                                                           \tag{263}
\]
Even the **whole heat evolution**, at any field diffusion time, satisfies
\[
 \boxed{\quad
        \sup_{t\ge0}\|(e^{-tL'}-e^{-tL})G\|_\nu
                       \le C E_s^{1/14}\|G\|_\nu .
 \quad}                                                           \tag{264}
\]
The comparison holds for all \(M\) between \(M_{s,p}\) and identity in quadratic form order in place of \(M_{s,p}\), for measurable such \(M\) with the same closed-form construction. Pointwise bounds on the open invertibility patches still give closability. In particular any subset of the low modes can be slowed by the stated amount. The estimate permits the minimizing field or heat solution to depend on the modification.

**Proof of the relative estimate.** The velocity \(u=d(L+a)^{-1}G\) is the one of (258). Spectral layer integration yields
\[
 E_\nu\langle u,(M_{s,p}^{-1}-I)u\rangle
   \le \|u\|_\nu^2\int_0^s p(s/y)^p\,\epsilon_y\,{dy\over y}
   \le E_s\|u\|_\nu^2 .
\]
Indeed \(\epsilon_y\le C(\beta s)^{c k_s}(y/s)^{c k_s}\) for \(y\le s\). Take \(c_1\le c/2\). For the lower bound in (263) use \(M\le I\) in the variational supremum. For the upper bound put \(h=(L+a)^{-1}G\) and pair the identity
\(\langle G,v\rangle=\langle u,dv\rangle+a\langle h,v\rangle\)
with arbitrary smooth \(v\). Cauchy–Schwarz in \(M\) and the scalar term gives
\[
 2\operatorname{Re}\langle G,v\rangle-E_\nu\langle dv,M dv\rangle-a\|v\|^2
       \le E_\nu\langle u,M^{-1}u\rangle+a\|h\|^2 .
\]
The supremum over smooth \(v\) is the new inverse pairing by the completion just described. Subtract the original value \(\|u\|^2+a\|h\|^2\) and use the layer estimate. This proves (263), including the limit of inverse quadratic forms as \(a\downarrow0\) by monotone convergence. No spectral gap for the modified generator was used.

**From real prices to all times.** On all \(L^2\) inputs, \(a[(L'+a)^{-1}-(L+a)^{-1}]\) is positive by form order and bounded above by one. Thus its squared norm on this \(G\) is at most \(E_s\|G\|^2\). For unit \(G\) define
\[
      V(z)=z[(L'+z)^{-1}-(L+z)^{-1}]G .
\]
It is analytic for \(|\arg z|<\pi\), bounded by an absolute constant on \(|\arg z|\le7\pi/8\) by the scalar spectral multipliers. On the positive axis its norm is at most \(\sqrt{E_s}\). Apply the strip bound to \(\langle h,V(e^\zeta)\rangle\) with unit \(h\) and \(0\le\operatorname{Im}\zeta\le7\pi/8\), and on the reflected strip. To verify the bound, divide by the exponential of an affine analytic function whose real part interpolates the logs of the two boundary bounds. Multiply by \(e^{\delta\zeta^2}\), apply the maximum principle on rectangles extending to infinity in the real direction and let \(\delta\downarrow0\). Taking the supremum over \(h\) gives \(\|V(z)\|\le C E_s^{1/14}\) on the two rays \(|\arg z|=3\pi/4\).

For \(t>0\) use the scalar function \(F_t(w)=e^{-tw}-(1+tw)^{-1}\) on the sector \(|\arg w|\le\pi/4\). It vanishes at zero, is \(O(t|w|)\) near zero and \(O((t|w|)^{-1})\) at infinity in that sector. Cauchy's formula on its two boundary rays represents \(F_t(x)\) for \(x>0\) by the integral of \(F_t(w)/(w-x)\) with the usual positive orientation and \(1/(2\pi i)\). The circular ends vanish. At \(x=0\) the same follows by dominated convergence. Apply the spectral theorem, using \(|w-x|^{-1}\le C/|w|\) on the rays. On subtraction the inverse difference on \(G\) costs \(C E_s^{1/14}/|w|\) by the preceding estimate at \(-w\), and \(\int |F_t(w)|\,|dw|/|w|\) is bounded uniformly by scaling. Add the real resolvent comparison at \(a=1/t\), using the trivial heat contraction when \(E_s\ge1\). This proves (264). At \(t=0\) the difference is zero. The argument gets the time-uniform conclusion without multiplying a one-step error by the number of time steps.

**A direct failure for light at a finite time.** For the Maxwell square on the single slice of (262) take \(s=c_0/\beta,\ p=1,\ \beta\asymp\log N\). On the constant-time square of unit norm the two field rates are \(2\beta\omega_N^2\) and \(2\beta\omega_N^2\min(1,\omega_N^2/s)\), since the spatial matrix is the ordinary torus Laplacian and the Gaussian precision preserves the transverse mode. This also follows by applying the two generators to the centered square. The overlap with the single-slice square is \(V_*/V\ge c\). Testing the heat difference at \(t=(2\beta\omega_N^2)^{-1}\) against that unit square gives absolute value
\[
            (V_*/V)\left|e^{-\min(1,\omega_N^2/s)}-e^{-1}\right| ,
\]
bounded below, whereas (264) tends to zero. This is a neutral signal originally on one slice. Neither product pins nor special loop words are required for this distinction.

**Limit.** The new heat still runs on the field, not in Euclidean time of the physical transfer. It may have arbitrarily small rates carried by the complementary spatial directions. One may replace the filter in §30 of 2746 by the new one with error at most \(\sqrt{E_s}{\rm sd}_\nu(G)\) in scalar norm by (263), hence at most \(6\beta\sqrt{M_{\rm wall} E_s}\,{\rm sd}_\nu(G)\) in the wall vector. This proves stability of the actual filtered force under the change, without a small upper bound for that force itself.

### 13.83 The surviving singlet and the next decision

**PROVED, a limitation on the spatial argument.** Even on every fixed \(X\), after removing the entire low covariant band through \(s\le1\), **any** real site profile \(b(x)\) can be synthesized as a sum of local scalar products of retained vectors, at bounded total cost. This includes profiles constant in three directions and slowly varying in the fourth. This is a useful obstruction to iterating (259) after the two color indices have already been contracted.

Write \(P=P_s(X),\ Q=1-P\) on one polarization. For the lazy walk \(K=1-{\cal L}_X/16\), the diagonal of \(K^2\) is \((1/4+8/256) I_3=(9/32)I_3\), since the eight moving steps have mutually distinct endpoints and a reversal has identity transport. Spectral calculus gives \(P\le (16/15)^2 K^2\). Thus \(Q_{xx}\ge(17/25)I_3\). For the scalar symmetric matrix \(B_{xy}=\|Q_{xy}\|_{\rm HS}^2\), projection gives
\[
  B_{xx}={\rm tr}\, Q_{xx}^2,\qquad
  \sum_y B_{xy}={\rm tr}\, Q_{xx},\qquad
  2B_{xx}-\sum_y B_{xy}\ge (9/25){\rm tr}\,Q_{xx}>1/2 .
\]
Testing at an entry of maximum magnitude gives \(\|B a\|_\infty\ge\|a\|_\infty/2\). Thus \(B\) is invertible and \(\|B^{-1}\|_{1\to1}\le2\) by symmetry. Put \(a=B^{-1}b\). For every site \(y\) and color \(c\) take
\[
  f_{yc}=\sqrt{|a_y|}\,Q e_{yc},\qquad
  g_{yc}=\operatorname{sign}(a_y) f_{yc} .
\]
Then
\[
 \sum_{y,c} f_{yc}(x)\cdot g_{yc}(x)=b(x),\qquad
 \sum_{y,c}\|f_{yc}\|^2=\sum_{y,c}\|g_{yc}\|^2\le6\|b\|_1 .       \tag{265}
\]
This is exact and works measurably in the field, even for a varying scalar profile. The basis colors are summed, so the synthesized profile does not depend on the choice of frame. The construction does not produce solutions of the two forced equations with specified, separated sources. Those equations still matter.

**ARGUED, checks against items 82 and 83.** The sign reweighting in [2732 §4.9](drafts/push/2732.md) changes conditional laws in the interior of a large cell even when the local marginal is identical. In particular the finite-range identity used in (207) and the independent one-link laws in (222) are assertions with the entire complementary field fixed. A sign weight that is discontinuous across a cell threshold cannot be differentiated there by the smooth Wilson calculation. The hidden photon construction depends on whole-cell variables. In contrast, the local Hardy estimate by itself is compatible with bounded changes of a local conditional density by comparison. Even missing faces need not spoil a three-square estimate if the underlying links still have smooth densities with bounded conditional Laplacian. The smallness of a spatial sector alone is not a test excluding all those worlds. The improvement example of [2744 (B71)](drafts/push/2744.md) concerns identical two-point stress data. Those data do not determine the selected joint conditional laws, or the signed pairing after the field-dependent projection in (259). No claim that the new estimates refute either construction in full is needed.

**FAILED for the gap so far.** With the actual posterior and all its wall directions, the first unpaid term is \(C^{\rm spatial\ high}\) of (259), in the squared norm and physical normalization of [2746 §30](drafts/push/2746.md). Equations (258)–(264) permit discarding an entire part of the slow response and changing its dynamics. They do not shrink the complementary singlet by a fixed amount when the physical distance increases. Equation (265) rules out using support in the retained spatial band alone for that inference. Neither the one-box start nor a Hamiltonian mass gap has been proved.

**GUESS for continuation.** Work before the contraction in (265). In two copies of the one-form equation keep the two base sites distinct and use the spatial transport on both indices. At coincidence the tensor of two adjoint rotations has a one-dimensional invariant tensor, the identity matrix. Scalar contraction reads exactly this tensor. The first calculation would be a bound on the rate of return to this component from distinct sites, with the sign of the two Wilson Hessian insertions and the local curl identities retained. Test it first at one and two steps off the diagonal against the synthesis (265). A comparison that uses only the two separate spectral tails has already lost this information. This is a proposed calculation, not an implication or a claimed return estimate.

### 13.84 A signed two-step return and a longer calculation with the actual Hessian

**PROVED.** The first off-diagonal calculation proposed above can be done for the mixed-face matrices, including returns with many intervening turns. We keep the full three-dimensional matrices. This concerns words at **one and the same configuration**, a qualification explained below.

For different links \(i,j\) sharing the face \(p\), put
\[
           M_{ji}(X)=\beta^{-1}\nabla_j\nabla_i S .
\]
The block maps the frame at \(i\) to that at \(j\) and is real, with \(M_{ij}=M_{ji}^{\mathsf T}\). Write \(H_p=\operatorname{Re}P_p\), including any fixed central sign. Exactly
\[
            |M_{ji}v|^2=|v|^2-|D_{i,v}H_p|^2,\qquad
            {\rm tr}(M_{ij}M_{ji})=2+H_p^2 .                     \tag{266}
\]
Indeed with the other two links fixed the trace height is \(X_j\cdot O X_i\) in real four-space for an orthogonal map \(O\), since quaternion conjugation, left and right translations are orthogonal. Its derivative in the incoming tangent \(v X_i\) is a height of amplitude \(|v|\) in \(X_j\). Its outgoing gradient is the tangent projection of the corresponding ambient vector. The orthogonal complement of the tangent is the line of \(X_j\), giving the first equality with the Wilson minus sign squared. Summing in the three input axes uses \(|d_i H_p|^2=1-H_p^2\). Importantly, for a unit \(v\) fixed independently of one particular link of \(p\), \(D_{i,v}H_p\) is a linear coordinate of amplitude one in **any** of the four links, even \(i\) by the frame convention. The other action terms do not enter the off-diagonal block.

For a singlet tensor \(I_3/\sqrt3\) at one site, project the common hop \(M_{ji}\otimes M_{ji}\) onto the singlet in the frame at the other site. The signed coefficient is \(1-(1-H_p^2)/3\). With both hops retraced **before** taking the singlet component it is \((2+H_p^4)/3\), since \(M_{ij}M_{ji}\) is the identity minus a rank-one square and has eigenvalues \(1,1,H_p^2\). In particular the possible common return cannot be estimated by simply multiplying the two projected coefficients. Their difference for a retraced pair is \(2(1-H_p^2)^2/9\).

There is a lower loss under all form inputs \(u\) from the band \(H\le\beta\). Let the face \(p_i\) vary arbitrarily but deterministically with the measured row \(i\). Then
\[
           \sum_i E[(1-H_{p_i}^2)|u_i|^2]\ge c\beta^{-1}\|u\|^2 .
                                                                    \tag{267}
\]
For a single face take one link of it in holonomy coordinates. Put \(s=1-H_p^2\), the sum of three squared coordinates. In the proof of (254) now \(\Delta(s/2)=3-4s\). Use \(Z=\tfrac12\nabla(s/2)/(s+\epsilon)\). Then \({\rm div}\,Z-|Z|^2\ge1/[4(s+\epsilon)]-2\). The same weighted identity, with one differentiated link, gives
\[
        E[|f|^2/(1-H_p^2)]\le C(\beta\|f\|^2+\|D_z f\|^2)
\]
for any of its links \(z\). Sum over rows, using the full first derivative bound from (8), then apply Cauchy–Schwarz to \(\sum_i E|u_i|^2\) to obtain (267). For the original price response of a unit mark, integrating before Cauchy–Schwarz gives the lower bound \(c M_0^2/(\beta M_0+\lambda)\) instead, where \(M_0=\int_0^\lambda\|u_a\|^2 da\). It is of order at least \(c_b/\beta\) when this diagonal mass stays above a fixed \(b>0\). This is a one-step loss on the scalar return itself. The next estimate does not require reinserting singlet projections along the path.

### 13.85 Many Hessian steps, with the direction and path selected in the field

**PROVED.** Fix \(\gamma>0\). A walk \(\pi=(i_0,\ldots,i_q)\) has different neighboring links sharing a face, but may revisit links, and may close. Put
\[
       M_\pi=M_{i_q i_{q-1}}\cdots M_{i_1 i_0}.
\]
At each starting link \(i\) let \(Z_i(k)\) be the supremum of \(\|M_\pi\|_{\rm op}\) over **all** walks from \(i\) of any length \(q\ge k\) for which the union of the traversed faces contains at least \(\gamma q\) different links. Use zero for an empty family. Every walk with at least \(\gamma q\) distinct visited links qualifies. A closed walk going a distance \(D\) and back in at most \(C D\) steps qualifies with a suitable \(\gamma\). For the Wilson law of (1),
\[
 \boxed{\quad
       \sum_i E\big[ Z_i(k)^2 |u_i|^2\big]
           \le C_\gamma e^{-c_\gamma k/\beta}\|u\|^2
              \qquad (u=1_{[0,\beta]}(H)u).
 \quad}                                                           \tag{268}
\]
Here \(i\) denotes the link and \(|u_i|\) the norm of its three entries. The supremum is **inside** the expectation. The geometric direction, the length, the path and the incoming color may all depend on the Wilson configuration. For \(u_a(G)\) without a band projection the same estimate holds if the count \(\gamma q\) is required of different links further than \(10r\) from the source. With the original count and no support condition, integration through \(\lambda\) costs
\[
             C_\gamma\big(e^{-c_\gamma k/\beta}
                        +\lambda/\beta\big){\rm Var}(G),          \tag{269}
\]
by the spectral split of §13.77. These bounds concern the full matrix product, so in a pair of walks starting and ending together they also bound passage in and out of a singlet. For example
\[
 \left|\tfrac13{\rm tr}(M_{\pi'}^{\mathsf T}M_\pi)\right|
                  \le Z_i(k)^2
\]
when both paths qualify. The other arm may instead be arbitrary at the cost of \(Z_i(k)\), with the integrated bound then by Cauchy–Schwarz. This does not require independent samples for the two arms.

**The weak point is the conditional direction.** At a new face input the vector may already be an arbitrary function of everything seen along the walk. A small probability at a fixed axis would not suffice. We use a weighted slab estimate and process the selected times in reverse, as suggested by the predictable-crossings calculation.

For a unit ambient linear coordinate \(y\) on a selected sphere and any \(0<\delta<1/4\), there is a uniform conditional estimate
\[
   E_z[1_{\{|y|\le\delta/\sqrt\beta\}} |f|^2]
        \le C\delta\,E_z[|f|^2+\beta^{-1}|D_z f|^2].              \tag{270}
\]
The coordinate axis may depend arbitrarily on the complementary variables. To verify (270) work first under Haar on \(S^3\) with test \(g\). For each transverse angle integrate on \(|y|\le b=1/(2\sqrt\beta)\). On this interval Haar height density is bounded above and below and the metric controls \(|\partial_y g|^2\) by a constant times the full energy. The fundamental theorem and Cauchy–Schwarz, averaging the starting point over the interval, give the supremum bound \(C b^{-1}\int |g|^2+C b\int|\partial_y g|^2\) on that interval. Multiply by the small interval length \(2\delta/\sqrt\beta\), then integrate over the angles. For \(g=f\sqrt w\) use the last weighted calculation of §13.79 on one link to obtain (270).

Fix the word and one unit starting vector chosen from the three basis vectors. Select first appearances of links in its faces. A step introduces at most four links. Drop those within distance \(10r\) of the measured row and greedily thin to mutually separated positions at distance \(>10r\), keeping at most one per step. For all \(q\ge C_\gamma\) this leaves at least \(l=\lfloor c'_\gamma q\rfloor\) positions by bounded ball volume. Use a deterministic choice of exactly \(l\), then order them in the walk. At a retained step the unit direction is the output of the preceding prefix normalized to length one, using a fixed unit vector if that output vanishes. This direction is independent **as a function** of the chosen link of this step and all later chosen links. In (266) the resulting scalar is a coordinate as in (270). Call the step small if its absolute value is at most \(\delta/\sqrt\beta\).

For any specified \(b\) of those steps the integrated squared row weight of their simultaneous smallness, summed over starting rows with one specified walk and subset per row, is bounded by
\[
                              (C\delta)^b\|u\|^2 .                \tag{271}
\]
In fact apply (270) at the latest chosen step first. All earlier indicators omit its link. The result is bounded by \(C\delta\) times the integrals with those indicators and with either \(u_i\) unchanged or \(\beta^{-1/2}D_z u_i\) in its place. Iterate in reverse. At a subset of \(j\) differentiated positions the squared cost is bounded by \(\beta^{-j}\) times the unordered derivative sum of order \(j\). Use (205) with \(m=\beta\) or the derivative assertion before (211) for the source-separated case. This costs \(C^j\|u\|^2\) after summing the rows, even though each row chose different indices. Sum the subsets. This proves (271). No previously used indicator is differentiated.

Each nonsmall step, provided the incoming output has not vanished, contracts its squared norm by at least the relative loss \(\delta^2/\beta\) by (266). All other steps are contractions. If at least half the selected steps are nonsmall, the squared output is at most \(\exp(-l\delta^2/(2\beta))\). For the operator norm use the sum of the three squared basis outputs. If no basis input has more than half the steps small, the squared norm is bounded by three times the displayed exponential. This avoids a direction net that might cost powers of \(\beta\).

For fixed \(q\) each starting row has at most \(18^q\) words. Enumerate them separately in each row, using zero for missing labels, as in (256). Choose \(\lceil l/2\rceil\) witnesses in at most \(2^l\) ways and a basis direction in three ways. By (271) the exceptional squared input weight at length \(q\) is at most
\[
                 3\cdot18^q\,2^l(C\delta)^{\lceil l/2\rceil}
                                               \|u\|^2 .
\]
Fix \(\delta>0\) sufficiently small depending on \(\gamma\), so the factor is at most \(C_\gamma e^{-q}\). Sum these exceptional bounds for \(q\ge k\). On their complement take the **supremum** of the contracting factors for \(q\ge k\), without summing them. This proves (268) after increasing the constant for small \(k\). For (269) the upper band costs only its integrated squared norm since \(Z_i\le1\). This completes the calculation for paths selected with knowledge of the field.

**Control and break.** In the noncompact Maxwell quadratic action every off-link mixed face block after division by \(\beta\) is \(\pm I\) in color coordinates, so all these words have norm one and identical arms return with coefficient one. For example on \(\mathbb Z_N^4\) take a row and successive parallel copies translated in a transverse direction without wrapping, then retrace them. The number of distinct links is at least half the length. Taking \(k\) of order \(N\) violates (268) at logarithmic coupling on the even slow gradient. In Wilson, unlimited repetition of **one** pair gives the opposite obstruction. Each power of \(M_{ij}M_{ji}\) has norm one by (266), and its singlet coefficient is \((2+H_p^{2h})/3\ge2/3\) at power \(h\). This is exact on every configuration. The positive fraction of different links in (268) cannot simply be dropped.

**FAILED conversion to a bound on the remaining force.** The normalized entries in (268) are actual off-diagonal blocks of the field operator. A time expansion of an inverse would also have diagonal evolutions, which change the configuration, a time integral, factors of \(\beta\), and a sum over paths. The supremum bound controls convex averages of the absolute normalized products on one configuration. It is not a bound on that time expansion or on the sum of its absolute coefficients. A repeated local return must be resummed with its diagonal term before testing the next new link. The calculation in §§13.84–85 resolves the fixed-configuration two-step question in §13.83 and reaches macroscopic excursions with a positive fraction of new links. The first unanswered question on this route is the signed return after the actual diagonal evolutions, including excursions dominated by repeated links.

### 13.86 Restore the actual diagonal evolutions, even on repeated links

**PROVED.** There are two ways to go past the repetition obstruction in §13.85. Both use the actual matrix entries of \(H\) at the Wilson law. Write \(D_i^{\rm diag}\) for the diagonal compression of \(H\) to the three frame components at link \(i\), acting on functions of **all** links. In this subsection write \(A_i=D_i^{\rm diag}\), \(K_{ji}=\beta M_{ji}\). The off-block entries are just \(K_{ji}\) by (8). First, every neighboring hop, with the true diagonal evolution before it, obeys
\[
 \boxed{\qquad
        \| M_{ji} e^{-t A_i}\|^2
                  \le 1-c\min(t,1/\beta),\qquad t\ge0 .
 \qquad}                                                          \tag{272}
\]
These are operator norms on the full conditional-function spaces in the original Wilson law. All previous and future hops may use these same links. In particular the bound multiplies on a word with arbitrary nonnegative holding times. The scalar factor \(\beta\) removed per hop in (272) will be put back in (275).

**The directional cost.** For any vector row \(v_i\) and a neighbor \(j\), both choices
\(R v_i=M_{ji}v_i\) and \(R v_i=(d_i H_p)v_i\) satisfy
\[
              \|v_i\|^2\le C\beta\|R v_i\|^2+C\|D_j v_i\|^2 .    \tag{273}
\]
Here \(D_j v_i\) is the ordinary derivative array at link \(j\). Condition on all links except \(j\). The second moment of the unit sphere point in **every** unit ambient direction is at least \(c/(1+t_j)\). For the three coordinates orthogonal to the tilt use \(E(1-x^2)\ge3/(4+t_j)\) from (227), divided by three. On the tilt axis \(E x^2\ge1/4\), since the distribution of \(|x|\) is weighted from Haar by the nondecreasing function \(\cosh(t_j|x|)\) and the covariance of increasing functions is nonnegative by the independent-copy formula. Cross terms vanish by symmetry. For a constant unit input the scalar reading in (266) is one unit coordinate in this variable, and the squared matrix reading is the sum of the other three coordinate squares. This proves the lower estimate on the conditional mean vector \(E_j v_i\). Replace it by \(v_i\) using \(\|R\|\le1\) pointwise and
\((1+t_j)E_j|v_i-E_jv_i|^2\le C E_j|D_j v_i|^2\).
This proves (273) after integration.

The energy of \(A_i\) dominates \(\sum_{j\ne i}\|D_j v_i\|^2\), since the remaining terms are the nonnegative one-link form energy at \(i\). This follows also from the cross-link curls of a form supported at \(i\). With \(v_i=e^{-tA_i}h\), spectral calculus gives
\(\|h\|^2-\|v_i\|^2\ge2t\langle v_i,A_i v_i\rangle\).
Add the exact second loss \(\|(d_iH_p)v_i\|^2\) in (266). By (273) the total loss is at least \(c\min(t,1/\beta)\|v_i\|^2\), hence at least that multiple of the squared output. Dividing and decreasing \(c\) proves (272). In the Maxwell model the diagonal evolution in this formula already has damping, so the comparison with light in §13.85 pertains specifically to the mixed matrix without this evolution.

**The unnormalized hop at every price.** We prove a relative bound for the pair compression first. For a form \(u\) supported on neighboring \(i,j\), choose a link \(z\) parallel to \(i\) one unit transverse step away so it shares a face with \(i\) and none with \(j\). Take the transverse axis outside the plane of the given face. For a perpendicular \(j\) this translate is disjoint from \(j\), and for a parallel \(j\) its transverse difference from \(j\) has two nonzero coordinates. The period condition in §2 suffices. Use the analogous choice from \(j\). Denote \(q=Q(u)\), \(N=\|u\|\). Then
\[
       \|D_z u_i\|^2\le q,\qquad
       \|K_{zi}u_i\|^2
              = Q(u,v),\quad v_z=K_{zi}u_i,\quad v_{\ne z}=0 ,
\]
using real pairings or the corresponding Hermitian convention. The first inequality is a curl term, and the second follows from the single off-block entry. The full first derivative of \(u\) costs \(C(q+\beta N^2)\) in square by (8) and the bounded connection. The multiplier \(K_{zi}\) and its whole gradient have norm at most \(C\beta\) by the single plaquette. Consequently \(Q(v)\le C\beta^2(q+\beta N^2)\) by (8). Use Cauchy–Schwarz in \(Q\), then (273) with the **matrix** choice. The result for the two links together is
\[
              N^2\le C\left(q+\sqrt{q(q+\beta N^2)}\right).
\]
If \(q<N^2\) this implies \(q\ge c N^2/\beta\), also true if \(q\ge N^2\). This proof includes the case with only one nonzero component. In particular every \(A_i\) is invertible at finite volume with this bound. The arguments extend by form closure from smooth inputs.

Write \(d_0=\langle u_i,A_i u_i\rangle+\langle u_j,A_j u_j\rangle\). By the off-block bound \(d_0\le q+\beta N^2\). The preceding estimate now proves
\[
                  Q(u)+a N^2\ge {c\over\beta^2}(d_0+a N^2),
                             \qquad a\ge0 .                       \tag{274}
\]
Change the sign or phase on one component to make the cross term maximally negative, and normalize the two separate diagonal energies to one. This gives
\[
 \boxed{\qquad
     \| (A_j+a)^{-1/2}K_{ji}(A_i+a)^{-1/2}\|
                     \le 1-c/\beta^2,\qquad a\ge0 .
 \qquad}                                                          \tag{275}
\]
For any specified walk of length \(q\), multiplying the \(q\) estimates gives \(e^{-cq/\beta^2}\) in operator norm, with the **full diagonal inverse** \((A_i+a)^{-1}\) at each interior visit and half inverses at the ends. No separation, new-link count, or positive price floor occurs here. In particular the two-step return operator after these insertions has norm at most \((1-c/\beta^2)^2\). Its whole geometric series including the identity costs at most \(C\beta^2\), with all \(\beta\)'s of the actual mixed steps included. This addresses the specific repeated-edge obstruction without assuming absolute convergence of a walk expansion for the full operator.

**First unpaid sum.** There can be eighteen possible neighbors at a step. The estimates of individual normalized words do not control the norm or sign of their full sum. For comparison in the quadratic noncompact model on constant coefficient rows, with a small positive regulator, the magnitude of a single normalized neighbor entry at price zero is \(1/(6+\mu^2)\), and the full operator still has arbitrarily small transverse rates. Thus (275) alone is not a nonabelian separation. The simultaneous signed sum of competing returns remains the next target.

### 13.87 Sum all competing returns while a direction is missing

**PROVED.** There is a larger compression for which the loss in (274) holds with the **same power** of \(\beta\). In particular all the competitors staying within three directions can be summed with their signs. The following proof improves the unspecified power for one round in (2) when the witnesses are opposite. The other two edges of the witnessing square may both be active, with cancellation between their amplitudes.

Let \(B\) be a set of active links. For each \(i\in B\) assume there is one incident square whose two sides perpendicular to \(i\) lie outside \(B\). Write \(H_B\) for the compression in the component index only, keeping arbitrary field dependence. Then
\[
                        H_B\ \ge\ c/\beta .                       \tag{276}
\]
Any subset omitting one coordinate direction meets this hypothesis throughout the torus. In particular its size and diameter are unrestricted. The law is (1).

**Three derivatives suffice.** Use (6) with both input links outside \(B\). Only take the four choices of \(q\) but just the **three tangent** choices of \(r\). The missing real coordinate, after the orthogonal changes on both sides, subtracts at most \((|x|+|y|)^2\) from the squared sum. Indeed it is the squared norm of the transpose of the map \(q\mapsto xq+qy\) applied to a unit vector. Thus the remaining twelve readings have squared norm at least \(2(|x|^2+|y|^2)\), including on flat squares. Their left inverse by the Gram matrix has bounded derivatives of every fixed order, by the uniform lower bound and bounded derivatives of the original matrix. Getting the fourth \(q\) uses a repeated derivative on the first input. No reading has order exceeding three.

First take a smooth one-form \(u\) supported on \(B\) in the component index. For every input \(X\) used above, \(i_Xu=0\) identically, so \({\cal L}_X u=i_Xdu\). Expand the commutators in §2.3 of order \(h=2,3\). On dividing by \(\beta\), every term for the reconstructed component is a bounded smooth multiplier times one of
\[
 \beta^{-1}D_1\cdots D_h\,\delta u,\qquad
 \beta^{-1}D_1\cdots D_b\,\delta
              {\cal L}_{Y_1}\cdots{\cal L}_{Y_j} i_Xdu,\qquad
                       b+j+1=h.                                  \tag{277}
\]
Here the \(D\)'s denote the appropriate scalar Killing derivatives. Indeed in each term with at least one derivative to the right of the divergence, use the displayed Cartan identity on the innermost one. There is no error from subtracting input components, both being zero. Every face occurs with bounded multiplicity.

**The power in testing (277).** Test against \(z=1_{[0,\beta]}(H)u\). Up through order three, \(\|J_l z\|\le C\beta^{l/2}\|z\|\). The proof of (11) on this band replaces just the first \(A_r\) inside the brackets by \(\beta A_r\), and the induction with the same majorant works. The tests may include the bounded smooth local reconstruction coefficients. Each extra adjoint frame derivative costs \(C\sqrt\beta\) in these bounds, including when free derivative indices are summed. Here are the details to avoid a spurious full power from the drift. For one fixed index
\[
             \|D_b^* f\|^2=\|D_b f\|^2+E[(D_b^2 S)|f|^2].
\]
Commute the free derivatives past \(D_b^*\) before this estimate. A commutator with \(D_c\) gives a same-link first derivative with bounded coefficients and \(D_c D_b S\), supported in the bounded neighbor list of \(b\), with all derivatives of fixed order \(O(\beta)\). Thus every such commutator of two derivatives costs at most \(C\beta\), also after summing the free indices hitting its coefficients. Iteration proves the assertion for a total of at most three derivatives, counting both free and adjoint ones. The bracket matrices in the Lie derivatives cost only bounded terms. Fixed input indices may vary by tested row since the underlying bounds use the full derivative arrays.

For the first term of (277) collect the last adjoints as one divergence as in §3.3. The test array before that divergence costs \(C\beta^{(h-1)/2}\|z\|\), its full first derivative \(C\beta^{h/2}\|z\|\). Use (8) on the array. For the second term move the divergence onto the scalar test as one full derivative and then move the \(j\) Lie derivatives onto that array. The squared sum of the input contractions \(i_X du\) costs only \(C\|du\|^2\) by bounded incidence. In both cases the net cost including the division is at most \(C\beta^{h/2-1}\). Hence
\[
       \|z\|^2=\langle u,z\rangle
               \le C\sqrt\beta\,Q(u)^{1/2}\|z\| .
\]
The remaining squared norm is at most \(Q(u)/\beta\), proving (276). Smooth approximation in the supported subspace follows from the ordinary first derivative norm equivalence at finite volume by (8).

**All returns on this support.** For an arbitrary partition \(B=B_1\sqcup B_2\) put \(A_j=H_{B_j}+a,\ a\ge0\), and let \(K_{21}\) be the entire off-block Hessian. It costs at most \(C\beta\) by row and column sums. As in (274), the separate energies sum to at most the full energy plus \(C\beta\|u\|^2\). Equation (276) therefore gives
\[
  T=A_2^{-1/2}K_{21} A_1^{-1/2},\qquad
  \|T\|\le1-c/\beta^2,\qquad
  \left\|\sum_{l\ge k}(T^*T)^l\right\|
                      \le C\beta^2 e^{-ck/\beta^2}.               \tag{278}
\]
This is the actual block inverse series, by eliminating \(B_2\) in the two equations. It includes arbitrary motion inside each group between successive visits, arbitrary changes of link and all choices at a visit, summed **before** estimating. For example \(B_1\) can be all links of one direction and \(B_2\) all links of two others. At fixed \(\beta\) the suppression survives every further excursion. Taking \(B\) to include all four directions without witnesses in its complement would remove the premise used in (277).

### 13.88 The full signed sum up to a given number of direction changes

**PROVED.** Now restore every direction. Split the four coordinate directions into two nonempty groups, for example time against space. More generally take any two link sets partitioning all links such that **each** meets the condition on \(B\) in §13.87. The split is deterministic. Write
\[
 D=\operatorname{diag}(H_{B_1},H_{B_2}),\quad K=H-D,\quad
 U=1_{B_1}-1_{B_2},\quad H_+=H,\quad H_-=UHU .
\]
Thus \(H_\pm=D\pm K\). For a nonnegative price \(a\) put \(D_a=D+a,\ S_a=-D_a^{-1/2}K D_a^{-1/2}\). For centered unit \(L^2\) marks \(F,G\) at face distance at least \(R\), define
\[
      c_j(a)=\langle D_a^{-1/2}dF,\ S_a^j D_a^{-1/2}dG\rangle .
\]
The coefficient is a signed sum with exactly \(j\) crossings of the partition, including the **entire** inverse in either group between crossings. No bound on the number of visits to a link, number of branches or duration within a group is imposed. Uniformly in \(a\ge0,\ k\ge0\) integer in the latter variable,
\[
 \boxed{\quad
 \left|\sum_{j=0}^k c_j(a)\right|
 \le C\exp\!\left[-c\min\left\{{R\over\beta},
                        {R^2\over\beta^2(k+1)}\right\}\right].
 \quad}                                                           \tag{279}
\]
At \(a=0\) the sum to infinity is precisely \({\rm Cov}(F,G)\). In particular the entire signed contribution up to \(\lfloor \eta R^2/\beta^2\rfloor\) crossings is at most \(C e^{-c'/\eta}\) for \(R/\beta\) sufficiently large depending on \(0<\eta<1\). There is no factor growing with \(R\) here. Unlike the insertions in (43), these are actual mixed Hessian steps on the original four directions.

**Spectral identities.** Work first with smooth marks. At fixed finite volume \(H\) has no zero mode. Indeed a smooth closed one-form is a gradient on the simply connected product of three-spheres by path integration, and zero divergence then forces its potential to be constant by integration by parts. Compact ellipticity gives smoothness and a positive bottom at this particular volume. No value of that bottom enters the estimate. Since \(H_-\) is unitarily equivalent to \(H\) and \(K\) is bounded, \(D_a\le C_{\rm vol}(H_\pm+a)\) in forms. Thus \(\|S_a\|<1\) here, with no uniform strict inequality used. Set
\[
 V_a F=(I-S_a)^{-1/2} D_a^{-1/2}dF .
\]
By the inverse form identity and \(Hd=dL\),
\[
 \langle V_a F,V_a G\rangle
 =\langle dF,(H+a)^{-1}dG\rangle
 =\langle F,L(L+a)^{-1}G\rangle .                                \tag{280}
\]
At zero use the centered inverse. In particular \(V_a\) is a contraction, an isometry at zero. The partial sum equals
\(\langle V_a F,(I-S_a^{k+1})V_a G\rangle\), of modulus at most two. These identities extend by density, including for rough marks, with smooth approximations on just their supporting links.

**A weighted estimate beyond the unit circle.** For \(z\) off the two real rays from \(1\) and \(-1\) pointing outwards, consider
\[
 A(z)=D_a+zK={1+z\over2}(H_++a)+{1-z\over2}(H_-+a),\qquad
 f(z)=\langle dF,A(z)^{-1}dG\rangle .
\]
Equivalently the middle inverse in normalized variables is \((I-zS_a)^{-1}\). This proves analyticity there and Taylor coefficients \(c_j(a)\) at zero. On a contour with \(|z|\le4\) and angle between \(1+z,1-z\) at most \(\pi-\epsilon\), put \(\rho=\min(|1-z|,|1+z|,1)\). With constants depending only on the fixed angle margin,
\[
                   |f(z)|\le {C\over |1+z|}
                                e^{-c R\sqrt\rho/\beta}.          \tag{281}
\]
Here and below the complex pairing is linear in its second argument.

To prove it use \(\phi\) equal to the component distance from the support of \(G\), truncated at \(R\). It is independent of the field and jumps by at most one per neighboring pair. Conjugate by \(W=e^{\theta\phi}\). For either \(J=H_\pm+a\) write \(q_J(v)=\langle v,Jv\rangle\). Then for \(|\theta|\le1\)
\[
 |\langle v,(WJW^{-1}-J)v\rangle|
 \le C|\theta|\sqrt{\beta q_J(v)}\|v\|+
                               C\beta\theta^2\|v\|^2.             \tag{282}
\]
Only off-diagonal entries change. The second-order remainder is bounded as stated by the neighbor row sums. For the first commutator, the nonnegative function
\(\langle v,e^{it\phi}J e^{-it\phi}v\rangle\)
has second derivative bounded by \(C\beta\|v\|^2\) for **all** real \(t\) by the same row sums. Minimize its quadratic upper bound at zero to control the first derivative there. This is why the cost is quadratic after absorption even for complex \(z\).

Rotate the form of \(A(z)\) by minus the bisecting angle. Its real part dominates a constant times
\[
       E_z(v)=|1+z|q_{H_++a}(v)+|1-z|q_{H_-+a}(v)
            \ge 2\rho\langle v,D_a v\rangle
            \ge c\rho\|v\|^2/\beta .
\]
The last inequality uses (276) on **both** groups. The weighted errors (282) cost at most \(C|\theta|\sqrt{\beta E_z(v)}\|v\|+C\beta\theta^2\|v\|^2\). Take \(\theta=c'\sqrt{\rho}/\beta\) with small \(c'\). The rotated lower bound persists. Apply it to \(v=W A(z)^{-1}dG\). On the support of \(dG\) the weight is one, and \(|\langle dG,v\rangle|\le\|G\|\sqrt{q_{H_++a}(v)}\) by adjunction. On the support of \(dF\) it is \(e^{\theta R}\). Use the same inequality with \(F\) to obtain (281). Component weights preserve the form domain since the diagonal part is unchanged and the off-diagonal entries are bounded.

**Avoiding a logarithmic loss in the partial sum.** Use the Cauchy formula for the \(k\)-th coefficient of \(f(z)/(1-z)\). With \(0<d\le1/4\), take the four segments
\[
                   z=\pm(1-d+y)\ \pm i y,\qquad 0\le y\le1 ,
\]
joined across the top and bottom at imaginary part \(\pm1\). This polygon encloses zero and excludes the two rays. On its sides \(\rho\ge c(d+y)\), \(|1-z||1+z|\ge c(d+y)\), and \(\log|z|\ge c y-Cd\). For the angle condition, on the upper right the argument of \(1-z\) has magnitude at most \(3\pi/4\), and that of \(1+z\) at most \(\arctan(4/7)\), with the other sides obtained by reflection. The horizontal segments are in a fixed compact set away from the rays with \(\rho=1,\ |z|\ge1\). Thus with \(x=R/\beta,\ n=k+1\) the contour estimate is
\[
 C e^{-c x}+
      C e^{Cnd-c x\sqrt d}\int_0^1 {e^{-cny}\over d+y}\,dy .
\]
If \(x\ge\sqrt n\) take \(\sqrt d=\alpha\min(1,x/n)\) with a sufficiently small absolute \(\alpha\). Then \(nd\ge\alpha^2\), the integral is bounded by \(C/\alpha^2\), and \(Cnd\le c x\sqrt d/2\). Otherwise use the bound two after (280). This proves (279) including the sharp truncation at \(k\).

**Failure for light and exact residual.** Use §9.1's Gaussian with the quadratic gauge completion there, and partition time against space. The entire transverse wave subspace is reducing, including all time frequencies, with coefficients on polarization 2 only. The scalar generator acts on the field dependence without changing this row subspace. On it the Hessian acts as the transverse precision from §9.1, so \(K\) vanishes there. Consequently \(c_0(0)=\rho_n(n/4)^2\) on the two normalized slice squares, bounded below as \(n\to\infty\), and every higher coefficient vanishes. This contradicts even \(k=0\) in (279) for logarithmic coupling. It tests the actual signed sum.

On the Wilson law the exact remainder after \(k\) is
\[
                    \langle V_a F,S_a^{k+1} V_a G\rangle .        \tag{283}
\]
For example at \(a=0\) a covariance of size \(b>0\) requires a remainder of size at least \(b/2\) at \(k=\lfloor\eta R^2/\beta^2\rfloor\) for sufficiently small fixed \(\eta=\eta(b)\) and large \(R/\beta\), for **every** direction split. This does not say individual paths have positive weights. It leaves the two ends of the spectrum of \(S_a\) to examine.

### 13.89 Absolute summation by consecutive pairs and the remaining positive part

**PROVED.** Put \(b_l=c_{2l}(a)+c_{2l+1}(a)\) for \(l\ge0\). Each is a positive semidefinite kernel in the two marks, and
\[
 \begin{split}
 b_l&=\langle V_a F,(I-S_a^2)S_a^{2l}V_a G\rangle,\\
 |b_l|&\le {C\over l+1}\exp\!\left[-c\min\left\{{R\over\beta},
                    {R^2\over\beta^2(l+1)}\right\}\right].
 \end{split}                                                       \tag{284}
\]
Moreover for \(R/\beta=x\ge1\)
\[
         \sum_{l<L}|b_l|
            \le C e^{-c\min(x,x^2/L)},\qquad L\ge1 .               \tag{285}
\]
For marks depending on just one common group of links this is an **absolute** bound on the individual crossing coefficients through \(2L-1\), since all odd coefficients vanish by the off-block rule. This includes spatial marks on whole time slices. If the two marks each use only one group and the groups differ, all even coefficients vanish instead. This removes a possible cancellation between high and low counts in interpreting (279).

Indeed the first line follows by (280). It gives \(1/(l+1)\) by maximizing \((1-y)y^l\) for \(0\le y\le1\). For the additional distance factor take coefficient \(2l+1\) in \((1+z)f(z)\). In (281) the prefactor cancels everywhere on the contour. Thus the side integral is at most \(C/n\) times the exponential from §13.88, \(n=2l+2\). For the horizontal edges one can improve the direct modulus estimate by using a height of **two** for the contour. Extend the four sides to \(y=2\) and join there. Then \(|z|\le\sqrt{13}<4\), the opposite small argument is at most \(\arctan(8/15)<\pi/4\), the angle margin persists and the horizontal term is at most \(C2^{-n}e^{-cx}\). This proves (284) by the same choice of \(d\). The sum through \(l+1\le x\) costs at most \(C\log(2+x)e^{-cx}\). For \(x<l+1\le L\le x^2\) take dyadic intervals with upper ends \(L2^{-j}\). Their costs are at most \(C\exp(-c2^j x^2/L)\). For \(L>x^2\) use Cauchy–Schwarz over the positive kernels whose sum on a diagonal unit mark is at most one by (280). This proves (285).

**The negative end can be removed.** For arbitrary marks average the two remainders (283) with powers \(2L\) and \(2L+1\). The negative spectrum then costs at most \(C/L\), since \((1+y)|y|^{2L}\le 1/(2L+1)\) on \([-1,0]\). On \([0,1]\) changing the multiplier from \(y^{2L}(1+y)/2\) to \(y^{2L}\) costs at most \(C/L\) by the same argument. Therefore
\[
 \left|\langle F,L_{\rm field}(L_{\rm field}+a)^{-1}G\rangle
      -\langle V_a F,1_{[0,1]}(S_a) S_a^{2L}V_a G\rangle\right|
       \le C e^{-c\min(x,x^2/L)}+C/L .                            \tag{286}
\]
Here \(L_{\rm field}=d^*d\) to distinguish the operator from the positive integer in (285). Zero price on centered marks is allowed. This estimate includes the signed part with arbitrarily many switches near the negative end. Another description of the surviving term is the sum of the positive-spectrum parts of (284) for \(l\ge L\). There is no summable bound from \(C/(l+1)\) alone.

**FAILED at the positive end.** In normalized coordinates \(w=D_a^{1/2}u\) the spectral deficit of \(S_a\) is exactly
\[
              {\langle w,(I-S_a)w\rangle\over\|w\|^2}
                  ={Q(u)+a\|u\|^2\over \langle u,D_a u\rangle}.
\]
Either compression alone has a strict loss. At \(a=0\) their signed coupling can still nearly saturate the two energies if \(Q(u)\) is small. A crude uniform improvement of \(S_0\le I\) by a fixed amount would itself imply \(H\ge c/\beta\) by (276). The present proof does not assume that. A more selective next calculation is to localize the direction changes to the middle part of a crossing. If only a strip of time links is assigned to one group, (276) still applies on that group but need not apply to the entire complement. The unproved step is a lower bound on the mass in the middle of that strip by the two compression energies, in the direction \(E_z(v)\ge c\rho\|1_{\rm middle}v\|^2/\beta\) of (281), without a norm of \(v\) outside. Merely cutting off \(v\) incurs an uncontrolled boundary term. This is an open local question about the actual operator.

### 13.90 Direction changes in the middle, with exponentially many allowed elsewhere

**PROVED.** The open localization after (286) can be achieved with a small price on the exterior count. The following estimate is on actual signed coefficients at **zero** field price, as well as at any positive price. On the periodic time circle place the marks on two planes, with both intervening arcs of length at least \(R\). Use spatial links of those planes. In each arc designate the middle half as an observation interval, rounding to whole layers. Call the union \(I\). Let \(j\) count crossings between space and time using a time link based in \(I\), \(l\) the number using a time link based outside \(I\). This counts the two interfaces of each visit to the time group separately. Let \(c_{jl}(a)\) denote the corresponding signed coefficient, summing over all possible orders. There are constants \(c_*,C_*>0\) such that, for \(0<h\le1/2\), \(Y=R\sqrt h/\beta\ge C_*\log(2+R/\beta)\), and marks of unit \(L^2\) norm,
\[
 \boxed{\quad
  \sum_{\substack{j\le c_* R/(\beta\sqrt h)\\
                  l\le \exp(c_* Y)}} |c_{jl}(a)|
     \ \le\ C_* e^{-c_*Y},\qquad a\ge0 .
 \quad}                                                           \tag{287}
\]
The logarithmic condition absorbs the count of interior indices. The estimate for an individual \(j,l\) below needs only a large constant lower bound on \(Y\).

For fixed \(h\) this excludes a small linear number of middle changes even if the number elsewhere is exponentially larger. Taking \(x=R/\beta\) large and \(\sqrt h=A\log(2+x)/x\) permits \(c_*x^2/(A\log(2+x))\) middle changes and any prescribed power of \(x\) elsewhere, with arbitrarily high inverse-power saving by choosing a sufficiently large **fixed** \(A\). The sum is of absolute values after grouping by the two counts. It does not take absolute values of individual paths.

**The generating operator.** In the time versus space split of §13.88 put
\[
                   A(z,w)=D_a+zK_I+wK_o,\qquad K_I+K_o=K .
\]
The two mixed blocks are sorted by the base time of the temporal link. Two time links sharing a face necessarily have the same base time. Consequently the time compression in \(D_a\), including its inverse and inverse square root, never changes this label. For each of the four sign choices \(A(\pm1,\pm1)\) is a unitary conjugate of \(H+a\) by multiplying time rows in the respective sets by those signs. In particular all four forms are nonnegative. For \(|z|,|w|<1\) the real part \(E(v)=\operatorname{Re}\langle v,A(z,w)v\rangle\) satisfies
\[
    E(v)\ge \delta\langle v,D_a v\rangle,\qquad
    \delta=1-\max(|z|,|w|).
\]
Indeed normalize the two real coefficients by \(1-\delta\) and use the convex hull of the sign choices, with the zero case immediate. The normalized inverse is analytic by coercivity and the bounded perturbation formula. Equivalently the normalized sum of the two mixed steps has norm at most \(\max(|z|,|w|)\). Its time output parts have orthogonal ranges and its space output is the adjoint of the time output for conjugate parameters. Use \(\|S_a\|\le1\). This proves directly that the \((j,l)\) Taylor coefficient of \(\langle dF,A(z,w)^{-1}dG\rangle\) is the stated signed sum. At each total degree \(n\) their sum is \(c_n(a)\). No assertion about absolute convergence of the bivariate series at the corner is required.

**Interior energy with the price.** Use \(|z|=1-h\) and \(|w|=1-e^{-\kappa Y}\) for a small absolute \(\kappa>0\). Write \(\Omega\) for the middle quarter of each arc. Distances for this argument are in the time coordinate of the base of the link, regardless of orientation. For \(v\) supported at least two time units inside \(I\), the mixed exterior term vanishes and \(E(v)\ge h\langle v,D_a v\rangle\ge c h\|v\|^2/\beta\) by (276).

Here is the needed localization. Let \(\chi=\sin\alpha,\ \psi=\cos\alpha\), with \(0\le\alpha\le1\) equal to one on \(\Omega\), vanishing within two time units of the exterior of \(I\) and outside. Take \(\alpha=e^{-\tau d(t,\Omega)}\) until this last cutoff, then zero, where \(\tau=b\sqrt h/\beta\), for small fixed \(b\). The cut is at distance at least \(cR\) from \(\Omega\) for large \(R\). Only neighboring blocks contribute to
\(E(\chi v)+E(\psi v)-E(v)\).
Their coefficient change has absolute value at most \(C\beta\) times the squared angle difference since the inner product of the two cutoff pairs is the cosine of that difference. Adjacent times differ by at most one, and \(\sin\alpha\ge\alpha/2\). Away from the last cutoff the angle differences are at most \(C\tau\alpha\) at either endpoint. At the last cutoff they are at most \(C e^{-c\tau R}\). Nonnegativity of \(E(\psi v)\) thus gives
\[
    c h\|\chi v\|^2/\beta \le
        E(v)+ C\beta\tau^2\|\chi v\|^2+
                         C\beta e^{-c\tau R}\|v\|^2 .
\]
To avoid paying a factor \(\beta^2\) at this last cutoff, taper the exponential to zero in the final \(\lceil1/\tau\rceil\) layers instead of jumping. More explicitly multiply it by \(\min(1,\tau(d(t,I^c)-2)_+)\) inside \(I\). For \(Y\) large this extra taper is disjoint from \(\Omega\), and the last error is now \(C\beta\tau^2 e^{-c\tau R}\|v\|^2\). This follows by the product rule for differences, bounding the exponential on the taper and its immediate neighbors by \(C e^{-c\tau R}\). Absorb the first error by choosing \(b\) small and the last by \(E(v)\ge c\delta\|v\|^2/\beta\), using \(h e^{-c b Y}\le C\min(h,e^{-\kappa Y})e^{-c b Y/2}\) for small enough \(\kappa\). We obtain
\[
                    E(v)\ge c h\|1_\Omega v\|^2/\beta .            \tag{288}
\]

**Transport through the observed region.** Choose a real component weight \(\phi\) depending only on base time, equal to zero at the source \(G\), equal to at least \(cR\) at \(F\), changing by at most one per time unit and changing only with both ends strictly inside \(\Omega\). Use ramps of the same height on the two arcs going from \(G\) to \(F\). Take the real forms \(J_\pm=A(\pm1,\operatorname{Re} w)\), both nonnegative. In (282) for these forms replace \(\|v\|\) on the right by \(\|1_\Omega v\|\), since every changed entry has both ends there. The first commutator uses this same smaller norm by the second derivative proof. The commutator of \(K_o\) is zero, so the changed part of \(A(z,w)\) is the combination with coefficients \((1\pm z)/2\) of the changed parts of \(J_\pm\). Since
\[
   |1\pm z|^2\le2(1\pm\operatorname{Re} z),\qquad
   E(v)=\tfrac12\sum_\pm(1\pm\operatorname{Re} z)\langle v,J_\pm v\rangle ,
\]
the error in real part is at most
\(C|\theta|\sqrt{\beta E(v)}\|1_\Omega v\|+C\beta\theta^2\|1_\Omega v\|^2\).
Use (288) with \(\theta=b'\sqrt h/\beta\) small. Half the real lower bound persists.

Because the marks use only spatial links, the test bound \(|\langle dG,v\rangle|\le\sqrt{E(v)}\) costs **no exterior price**. It holds for each signed conjugate separately since the sign leaves \(dG\) fixed, hence by averaging. The same is true at \(F\). Testing the conjugated solution as in (281) proves
\[
          |\langle dF,A(z,w)^{-1}dG\rangle|\le C e^{-c' Y}.
\]
The constant \(c'>0\) is independent of decreasing \(\kappa\) further. Bivariate Cauchy extraction gives
\[
            |c_{jl}(a)|\le C e^{-c'Y+2hj+2 e^{-\kappa Y}l}
\]
once \(e^{-\kappa Y}\le1/2\). Take \(c_*\) small compared to both \(c'\) and \(\kappa\). Then \(h j\le c_*Y\), and the cardinality of the \(l\) range costs only \(C e^{c_*Y}\). Finally \(R/(\beta\sqrt h)=x^2/Y\), which gives (287) under the stated logarithmic condition. Smooth approximation again gives all the indicated marks. In light the coefficient at \((0,0)\) already violates (287).

**First remaining issue.** At \(|w|=1\) the last absorption in (288) no longer follows. The calculation cannot discard the sector with arbitrarily many exterior changes and very few interior changes. Even proving that discard would leave the returns with many changes inside and outside. These distinctions matter because the true spectral rate of an observable can be much smaller than any inverse power used for the price.

## 14. Evidence, scope and sources

**Evidence status.** PROVED in this file means an author proof on paper under the stated finite-law hypotheses. The controls in §§9, 13.20 and 13.23 test different implications. Neither a second model nor a proof checker has certified the argument. No result here relies on floating point, a fitted exponent, or Monte Carlo. I did not run a continuum comparator, a simulation or a repository test suite. I used the local physics-loop and no-go-discipline guidance for keeping the claims and controls separate. No repository workflow was run. The local job files are the only outputs.

[grid.py](work/grid.py) enumerated all squares independently of the coordinate-sum proof for four-cubes of sides 1 through 6, and explicitly checked the intersections and cardinalities of the modular families for odd moduli 3 through 13. [The log](work/grid.log) records the results. These are exact finite examples, with no implication for untested sizes. [Sparse.lean](work/Sparse.lean) contains only finite algebra, including the central signs, power sum, radial and angular algebra, part of the pole comparison, the scalar product calculation and several cancellations in §11. **Unrun** because Lean is unavailable. It does not formalize the analytic estimates, the geometric rank argument or the lattice proof. [sources.sha256](work/sources.sha256) gives the fingerprints of the principal local inputs. The TSV was queried for the inputs and outputs of the calculations, without a separate sweep of the newest entries.

[star.py](work/star.py) independently enumerates actual faces and the adjacent-link sets used at (98)–(100). On each of periods 8, 9 and 12 it tested 120 ordered choices with 96 alternative paths, found 1,512 terms beyond distance two in the counted first sum and checked 48 outer-vertex incidences. [Exact log](work/star.log). [grow.py](work/grow.py) enumerates both closure rules simultaneously without using the coordinate-order proof of §13.21. The [log](work/grow.log) gives full coverage in 3, 8, 13 and 18 rounds on cubes of radii 1 through 4. The integer checks are finite examples only. [Interaction.lean](work/Interaction.lean) supplies additional finite scalar algebra for (68), the contrast, cutoff cost, (100), (111)–(116), the growth rounds and absorption. **Unrun.** It does not certify the differential module, the finite stencil existence argument, spectral estimates or field claims. The local physics-loop repository checklist was absent here. No repository workflow or review was undertaken.

### Directly read for statements and context

* Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), §4, p. 6, problem statement and mass gap. Read the relevant passage. The opening prompt is my own reconstruction, not a quotation or endorsement by the named experts.
* OpenAI, [Wilson Yang–Mills comparators](./_releases/OpenAI-YM-20261104/README.md), “What the comparators verify”, lines 1–15. Read the local description of the scope, including the explicit gap and uniqueness exclusions. I have not certified the claims of the release.
* Local research sessions, [Found by the parallel sessions](drafts/push/README.md), items 1, 56, 61, 62, 78, 82–87, for problem selection and provenance. The following links identify the authors by the local session records, with no inferred human attribution. I read the indicated passages, not the entire long files.
* Session 2719, [What can be bounded before exponential decay?](drafts/push/2719.md), §§2.1–2.4 including (5), (8)–(10), §3.2 (15), §6.1 (30) on predictions of two moving walls, §14 (57). Session 2722, [Check of the one-form bound (57) of 2719.md](drafts/push/2722.md), §§3, 7. Mixed differentiation, divergence bookkeeping and the fixed-box control. The mixed word argument for growing lists and the scalar estimate in this file give their own proofs.
* Session 2746, [The sign and the saving](drafts/push/2746.md), §§25–27, §28 including (120) and §28.1 (121), §30. The report model, heat images, force and slow mark define the target. The exceptional score calculation in (120) is cited as motivation only. The heat and force identities used in the proof are derived here.
* Session 2732, [An input that fails for a photon and in a fixed box, and what it gives](drafts/push/2732.md), §§4.9–4.10. Session 2744, [The signed rotation on the two bent faces](drafts/push/2744.md), §§14.1 and 14.3 including (B71). Used as controls in §§1 and 9.3. No theorem about either model is needed in §11.
* Context for the alternatives only. Session 2723, [One physical length of the signed forcing](drafts/push/2723.md), §21. Session 2743, [The flat ring](drafts/push/2743.md), §4. Session 2735, [The sign at one angle](drafts/push/2735.md), §62 and (216). Session 2753, [What survives integration over the links?](drafts/push/2753.md), §§1 and 12. I used none of their proposed continuum or gap inferences.

### Library leads and their origins

I read the local cards linked below. For the named outside works in this subsection I know the mathematical content used here **only through the cards**. Bibliographic metadata or an authorship note is not a reading of the paper. No quantitative theorem from the underlying papers is assumed. Some paper links were unavailable in the browsing interface. Titles and locations follow the cards, with author metadata checked separately where needed.

* [Plaquette lines](./_math-tools/tools/plaquette-lines.md), statement and limitations. Zain Khan, with the mathematical text credited to Claude in the [project attribution](https://github.com/zainkhan20078-spec/yang-mills-mass-gap-attempt/tree/1d284b2a4f3fb6a4ffd0407a2b10fc3101ee3d98#who), [Reducing the Four-Dimensional SU(2) Yang–Mills Mass Gap to a Finite-Box Inequality](https://github.com/zainkhan20078-spec/yang-mills-mass-gap-attempt/blob/1d284b2a4f3fb6a4ffd0407a2b10fc3101ee3d98/Zain-Khan-Yang-Mills-paper.pdf), §3, Lemma 3.4 and Theorem 3.5, pp. 4–5. Tested the number of available inputs.
* [Skew flux](./_math-tools/tools/skew-flux.md), cancellation of the highest derivative. OpenAI, [The critical dimension for one-phase Bernoulli minimizers](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026.pdf), §§3–5, 7.1–7.3. The OpenAI preprints here and below have the [collection's attribution](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2).
* [Modular ODE](./_math-tools/tools/modular-ode.md), growth histories. Mark Gladden, [Positive preimages and terminal-noise obstructions for quantum Gibbs states](https://hexagonmath.org/2612.07494v1), §3 and Appendix A. [Port metric](./_math-tools/tools/port-metric.md), word count compared after the calculation. Mark Gladden, [Sparse-port rigidity of calibrated nonlinear diffusions](https://hexagonmath.org/2612.07493v1), §§2–3.
* [Stopped square tilt](./_math-tools/tools/stopped-square-tilt.md), terminal variance budget. OpenAI, [A spectral gap throughout the high-temperature Sherrington–Kirkpatrick phase](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/A-spectral-gap-throughout-the-high-temperature-Sherrington-Kirkpatrick-phase-September-24-2026/main.pdf), §2. [Invariant localization](./_math-tools/tools/invariant-localization.md), conditional covariance budget. Afonso S. Bandeira, Yuansi Chen and Almut Rödder, [Mixing of Symmetry-Aware Markov Chains](https://arxiv.org/pdf/2612.35953#page=10), Lemma 2.6 and Proposition 3.11.
* [Common strip](./_math-tools/tools/common-strip.md), simultaneous damping and continuation. OpenAI, [Uniform quasipolynomial-time trace reconstruction](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Uniform-quasipolynomial-time-trace-reconstruction-October-5-2026/uniform-trace-reconstruction.pdf), §4, and OpenAI, [A latest-anchor induction with spectrally compact masks for worst-case trace reconstruction](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/A-latest-anchor-induction-with-spectrally-compact-masks-for-worst-case-trace-reconstruction-October-5-2026/paper.pdf), “Selection and interpolation at the stopping stage”, (8)–(9).
* [Nonbacktracking compression](./_math-tools/tools/nonbacktracking-compression.md), compressed operator sum. OpenAI, [Ordinary two-point correlations of multiplicative functions](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf), Part I §8 transfer lemma and §5 trace construction. [Frustration parity](./_math-tools/tools/frustration-parity.md), endpoint records and limits of complementary sign pairing. Yan Ru Pei, [Gaussian fluctuations of free and ground-state energies in two-dimensional disordered quantum spins](https://hexagonmath.org/2612.05715v1), §4 “Cost of frustration”.
* Two local results used directly as design leads. The Codex library entries [Conditional variance from a finite list of rotation angles](./_math-tools/tools/axis-quadrature.md), “Statement” and “Why it works”, lines 13–26, and [Fixed and random circle redraws under a linear tilt on SU(2)](./_math-tools/tools/circle-redraw-2026-12-24-b00.md), lines 13–35, “A fixed triple and its large-tilt limit” and “Limits”, lines 64–96. Each entry identifies its rotation or Wilson calculation as a separate local derivation. I used those local questions about angles and axes, not results from the chemistry or topology works listed as their background. The half-turn minorization, circle bound and simultaneous products here are proved in §§4, 7 and 11.


### Additional sources for §13

I read the local cards listed here, and the attributed works are leads through the record. I consulted the arXiv title and abstract pages for author metadata and the scalar QED repository description. I did not use any unverified estimate from the papers. The formulae for the Wilson law, the mixed upper and lower bounds and the conjugated Gaussian calculation are derived in this file.

* [Exterior response](./_math-tools/tools/exterior-response.md), “Statement” and “Limits”. Matthias Schlottbom, [Convergence of diffusion synthetic acceleration in several space dimensions](https://arxiv.org/abs/2612.40690), Lemmas 3.1–3.2, 3.7 and Theorems 2.5, 3.9. I tested the comparison of a restricted response with the minimum exterior energy in §13.1.
* [Smoothing inverse](./_math-tools/tools/smoothing-inverse.md), “Why it works”, finite-power variant. Zhong Tan, Yucong Wang and Yunshun Wu, [Global well-posedness for the no-slip Navier–Stokes equations in a half-plane with measure-valued initial vorticity](https://arxiv.org/pdf/2612.40261v1#page=13), §3, Lemmas 3.2–3.3 and (3.13), pp. 13–15. The iteration at (70) uses a finite expansion only.
* [Exterior primitive](./_math-tools/tools/exterior-primitive.md), the zero-moment correction in “Why it works”. OpenAI, [Quantitative Near-Kerr Evolution and Generic C² Future Inextendibility](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Quantitative-Near-Kerr-Evolution-and-Generic-C2-Future-Inextendibility-September-23-2026/paper.pdf), Appendix D, exterior right inverse and §9, protected correction. Context for local primitives. The coordinate integral in §13.4 has no asserted gain of a derivative.
* [Averaged end flux](./_math-tools/tools/averaged-end-flux.md), “Why it works”, integration of a cutoff error. Žan Bajuk, [Area formula and uniqueness for non-compact curve shortening flow](https://arxiv.org/pdf/2612.41310#page=15), §5, Proposition 5.2, Lemma 5.3, Theorem 5.4 and Appendix B, Proposition B.2. Context for integrating a leakage estimate. The positive energies in (85)–(89) supply their own bounds.
* [Determinant tour](./_math-tools/tools/determinant-tour.md), “Statement” and “Limits”. M. Goldstein and A. Guevara, [The mass gap of the three-dimensional Higgs models](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/paper/mass_gap_abelian_higgs_3d.pdf#page=34), Lemma 8.3, p. 34, and [repository attribution](https://github.com/marikgoldstein/qed3-mass-gap). Used the question about summation over separated changes, without the determinant formula or its inverse decay assumption.
* [Extreme layer](./_math-tools/tools/extreme-layer.md), “Why it works” and the Yang–Mills warning on coincident characters. Z. C. Tu, [Absence of Finite-Range Additive Conserved Quantities in the Three-Dimensional Ising Transfer Matrix: A Lorentz-Geometric Approach](https://arxiv.org/pdf/2612.32158#page=6), Theorem 1 and Lemmas 3–6. The exterior subtraction motivated (98). The competing-path derivative, four-row completion, row curl and third radial derivative here are separate Wilson calculations.

### Continuation through §13.61

**Evidence status.** The extended strip, higher-order, vertex, conditional angle and response arguments are author proofs. No independent review, Lean execution or claim of a verified continuum limit. [strip.py](work/strip.py) checked the sixteen actual quaternion maps and 72 transported contractions for \(r=2,3,4,6\) using exact rationals. It evaluates the directional derivatives of the scalar product defining \(T_t\) by polynomial differences before transporting the results, independently of the insertion formula. In each length all nine normal contractions were nonzero in these examples. It also constructed one inverse row of each minimal inclusion system for \(h=0,\ldots,5\) by alternating subset weights, a separate check from the squared norm argument. [Full log](work/strip.log). These finite examples do not prove any uniform estimate. [Radius.lean](work/Radius.lean) is an **unrun** Lean draft for the transported sum, end coefficients, harmonic selection, inclusion-kernel algebra, radial count, radius iteration, variation, rotation order, chord identities, turn error, three-link scalar deficits, tilt coefficients, rational margins, the last scalar step of the pass estimate and the marginalization identity only. It is not a formalization of these field estimates. [angles.py](work/angles.py) checked the numerical inequalities of §§13.58 and 13.60 in rational arithmetic. [Exact margins](work/angles.log). This checks substitutions only.

The [manifest](work/sources.sha256) was extended, including cards inspected but not used. Two local context files had changed since the previous manifest. The former SHA-256 values for [the index](drafts/push/README.md) and [2753](drafts/push/2753.md) were respectively `32d02dff893a51bf94561e452ca7db5d19ae46c06b142fa89deb64e799e2379b` and `e79bb7e95e16095983780e2587f4c93bf3c1cfaa7a59e8be7643300dd8e9755b`. The earlier reading note for 2753 refers to the earlier version. In this continuation I read the current index entries on the controls and recent estimates, the current 2753 summary, the opening of §12 and §46, especially (245)–(246), for comparison only. The missing relative normalization noted after (246) is relevant to choosing the unit-variance statement here. No result of 2753 is a premise. I checked [Jaffe and Witten, §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) directly and read the local comparator scope, both listed above. No work was sent to a repository. The repository-specific freshness checklist for the local workflow was absent. I used its general evidence and counterexample guidance only.

* The time-face weakening question in §§13.55–56 was taken from [the index, item 86(b)](drafts/push/README.md#L193), session 2753, (2) as reported there. I used the index account of this part. The reflection proof needed here is included in full. The area comparison, conditional cap argument and path estimates in §§13.57–61 use the earlier calculations in this file. I used no external assertion about the size of any path angle or of a spectral gap.
* Local cards [Patch variation](./_math-tools/tools/patch-variation.md), abstract statement and limits, and [Overlap projections](./_math-tools/tools/overlap-projections.md), Hilbert refinement and limits. I read those cards. The underlying works are known here via the record, apart from attribution. OpenAI, [Bounded scalar curvature and smooth extension of four-dimensional Ricci flow](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Bounded-scalar-curvature-and-smooth-extension-of-four-dimensional-Ricci-flow-September-24-2026/paper.pdf), §6, patchwise variation. Claude (Anthropic), [VP ≠ VNP over every field](https://github.com/anthropics/formal-math/blob/main/vp-vnp/paper.pdf), Appendix F.2–F.3, Lemmas F.4–5 and Theorem F.6, pp. 39–41, [project attribution](https://github.com/anthropics/formal-math/tree/main/vp-vnp). The direct PDF fetch failed. I use neither a geometric compactness result nor an imported contraction.
* [Extreme layer](./_math-tools/tools/extreme-layer.md) and Tu as above, used again for comparison. [Exterior telescope](./_math-tools/tools/exterior-telescope.md), “Why it works”. Haibo Chen, Yang Chen, Xiaoling Liao and Yucai Su, [Central extensions and positive-energy representations of the Lie algebra of generalized Jacobi matrices](https://arxiv.org/pdf/2612.40246v1#page=5), §2, Lemma 2.3, (2.1) and the exterior power argument, pp. 5–6, followed by Proposition 2.4. I read the card, the passage around (2.1) and the statement of Proposition 2.4 directly. I used the idea of testing an interior term after summing shifts. The tangent transport, side variation and the alternating solution of (129) were calculated here.
* [Block Green holes](./_math-tools/tools/block-green-holes.md), statement and weight test in “Why it works”. Scott Armstrong, director, with Claude and Codex credited by the [project](https://github.com/scottnarmstrong/balaban-lean), [Balaban's low-temperature renormalization group for O(N) spin models, in Lean 4](https://github.com/scottnarmstrong/balaban-lean/blob/493e9eb97292ebf6070c1c217a09bcf1adc23857/Balaban/Green/TranslationInvariant.lean#L80-L112), oneScale_blockDecay_fun, and Green/OneScaleDecay.lean lines 178–183. Read the card and project attribution only. The pinned source was unavailable in the browsing tool. The block-penalty question is used here, not its free-field constants.
* [Infrared filter](./_math-tools/tools/infrared-filter.md), statement and limits. OpenAI, [The Gaussian free field limit of the balanced six-vertex model with variance multiplier 1 over arcsin(c/2)](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026.pdf), [§5, normalization, from line 173](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026/build/sections/05-normalization.tex#L173). Read via the card only. The filter and its direction in (161) are proved here without a real-time assumption.
* [Boundary resistance](./_math-tools/tools/boundary-resistance.md), “Statement” and “Why it works”. Noema Nicolussi and Miloš Puđa, [Spectral estimates for Dirichlet-to-Neumann operators on the Royden boundary of infinite graphs](https://arxiv.org/abs/2612.02731), (1.2), Theorem 6.9 and Proposition 6.12 per the card. Read the card and author metadata, with the mathematics of the paper known only through the card. The finite spatial-cube proof in (170) does not invoke any infinite-graph result.

### Continuation through §13.90

**Evidence and checkpoint.** Equations (205)–(288) are new paper arguments in this continuation, with earlier dependencies identified in the text. No independent review or kernel check. No simulation, comparator run or repository test suite. [Slow.lean](work/Slow.lean) is an **unrun** draft for finite algebra, including the common mask, group words, angular estimates, Hardy numerator, the signed two-step defect, deletion of one real coordinate, pairing, averaging and sign weights. It supplies no analytic proof. The current [input fingerprints](work/sources.sha256) were generated by [sources.py](work/sources.py). The index changed since the previous manifest, whose value for it was `2e82fd4104fe47f6bf3f98fd4017bd4b2d67ec7368ae151a4cbe20a395ed23a0`. This file's summary and the end of §13.90 record the current mathematical stopping point. The next decision concerns returns with many switches, including the boundary absorption in (288).

* [response.py](work/response.py) checked the two factors of the biased three-link mask by direct conditional averaging. It used 27 draws, eight pointwise products and sixteen conditional costs. It also checked incidence and cost for fifteen local divergence lifts on five rational configurations and the time-circle inverse by two calculations at periods 4, 8, 12 and 16 with spatial squared frequency two and the integral through infinity. [Full log](work/response.log).
* [returns.py](work/returns.py) inserted quaternion perturbations directly into the trace and evaluated the Gram characteristic polynomial of the twelve readings in §13.87 at seven integers on each of five rational fields. It checked 120 bivariate coefficients through degree 14 by a word recursion against a determinant and cofactor computation on a four-row positive matrix. The first attempt failed at the input norm check on two proposed unit quaternions. I replaced those inputs by exact unit vectors. [Initial log](work/returns-initial.log) and [completed log](work/returns.log). The matrix illustrates the counting algebra only. All these checks are finite examples using integers and rational numbers.

**Sources read directly for this continuation.** The Clay statement and the local release description are identified in “Directly read for statements and context” above. I read Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), §4, p. 6, and OpenAI, [Wilson Yang–Mills comparators](./_releases/OpenAI-YM-20261104/README.md#L1-L15), lines 1–15. The latter was used for scope only. The prompt is my own, with no attribution of its wording to Tom Spencer. The [local session index](drafts/push/README.md#L184-L211), items 82–104, supplied control descriptions and context on concurrent projects. In particular the nearby transported shift and column results of session 2755 were seen in the index, items 99 and 103. I did not take a hypothesis or theorem from those results. The exact local places used in the controls or wall question were session 2732, [An input that fails for a photon and in a fixed box, and what it gives](drafts/push/2732.md#L284-L314), §4.9, session 2744, [The signed rotation on the two bent faces](drafts/push/2744.md), the discussion of (B71) in §14.3 and its index description, and session 2746, [The sign and the saving](drafts/push/2746.md#L532-L634), §§25.2–26.1 and [§§29–30](drafts/push/2746.md#L888). Only these passages and the earlier locations above were consulted. This continuation used the current text of the earlier derivations in this file at the indicated anchors.

**Tool sources.** The following local library cards were read at the indicated places. Authorship of the local calculations is credited to their library contributors, with no personal bylines inferred. External mathematical works in the next list are known through the cards only, apart from bibliographic information. The proof here uses no quantitative assertion from an unread paper.

* [Protected blocks of predictable crossing levels](./_math-tools/tools/predictable-crossings.md), statement, explanation and limits. OpenAI, [Stretched exponential barriers for typical SK initial states](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Stretched-exponential-barriers-for-typical-SK-initial-states-September-24-2026/paper.pdf), §§7–8, backwards searches and predictable thresholds. [Depth-independent compression of inherited projection products](./_math-tools/tools/inherited-projections.md), statement and explanation. OpenAI, [An L3 bound for the trilinear Hilbert transform](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/An-L3-bound-for-the-trilinear-Hilbert-transform-October-5-2026/paper.pdf), §3, columns through compression. The order of selection in §§13.63–66 matters. The angular and norm estimates were derived here.
* [Vertical flux compensation in a Hardy inequality](./_math-tools/tools/joined-hardy.md), statement and explanation. OpenAI, [Positive scalar curvature and uniform codimension two width](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Positive-scalar-curvature-and-uniform-codimension-two-width-September-23-2026/build/appendices/shield-local.tex#L495-L613), shield-local.tex, [lines 178–267](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Positive-scalar-curvature-and-uniform-codimension-two-width-September-23-2026/build/appendices/shield-local.tex#L178-L267) and 495–613. A lead on compensated divergence. The quaternion vector fields and the weighted identities in §§13.79 and 13.84 are computed in this file.
* [Bethe convexity from fractional covers by frustrated squares](./_math-tools/tools/frustrated-squares.md), limits, and [Block pinning of an adjoint covariant Laplacian](./_math-tools/tools/plaquette-pinning-2026-12-25-b32.md#L39-L59), local SU(2) argument “Uniform cap without a net”, “Many good sites” and limits. Background credited by the cards to Yusuke Watanabe, [When Belief Propagation Converges to the Wrong Decision: Face closure and marginal probabilities in Ising graph covers](https://hexagonmath.org/2612.07532v1), §2, Theorem 2.1, pp. 4–6, and requirebuzz, [All-direction projections of planar Liouville quantum gravity: Absolute continuity and the sharp Hölder exponent](https://hexagonmath.org/2612.07530v1), §§3, 5. I used the local block calculation. See also [Controlling a covariant Laplacian under determinant weighting](./_math-tools/tools/plaquette-pinning-2026-12-25-b25.md#L42-L55), parts 1–2 on the detected axis and the spectral bound, and [A divergence lift for the skew part of a unitary commutator](./_math-tools/tools/plaquette-commutator.md#L26-L51), lattice version and flat-link limits. The new weight in (255) is the squared Wilson response.
* [Compressing an ordered product of independent random unitaries](./_math-tools/tools/damped-unitaries.md#L13-L39), local conditional extension and high-degree limit, and [Crossed products after freezing complementary variables](./_math-tools/tools/crossed-blocks.md#L13-L32), statement, packet choice and limits. The latter distinguishes its own crossing argument from the filter attributed to Lorenzo Baldi, Khazhgali Kozhasov and Lucas Slot, [Positive polynomials on the sphere: average-case degree bounds for sum-of-squares representations](https://arxiv.org/abs/2612.39852), §3.2, Lemma 3.5. That paper's filter is not used here.
* Local library contributors, [SU(2) commutator contraction with separate endpoint data](./_math-tools/tools/staple-commutator.md#L36-L44), radial mean calculation and limits, and [Summable spin bounds for products of tilted SU(2) commutators](./_math-tools/tools/staple-commutator-openai-b12.md#L36-L81), harmonic deficit, inverse moment and “grouping first”. Also [Summing spins along a conditionally independent line](./_math-tools/tools/line-holonomy.md), parts 1–3 and limits. In particular [Uniform holonomy bounds with shared interleaved products](./_math-tools/tools/line-holonomy-2026-12-25-b02.md#L36-L49), parts 4–5, [their proof and limits](./_math-tools/tools/line-holonomy-2026-12-25-b02.md#L107-L153), is the direct antecedent of retaining the two interleaved products. The common erased links under **both full responses**, the action-height records and the exact constraints were addressed in §§13.67–78. I used the local SU(2) derivations on these cards. The unrelated background works motivating their contributors were not sources for this calculation.
* The earlier entries for [Determinant tour](./_math-tools/tools/determinant-tour.md) and [Overlap projections](./_math-tools/tools/overlap-projections.md) identify the places consulted for separated changes and products. Sections 13.86–90 use (3), (6), (8), the opposite-side test and the weighted response arguments of this file. The two-sided contour, paired sums and localization with two independent counting variables are derived here.

## Table of trials: Combinations tested on the SU(2) Wilson law

The names in backticks are cards under [_math-tools/tools](_math-tools/tools/). The numbered sections and equations refer to [attack.md](attack.md). PROVED means a written author proof for the stated finite laws. There was no Lean run or independent review. The card leads and the new calculations are distinguished in the source notes of the attack.

| Tool or combination | What was calculated | Outcome and first break |
|---|---|---|
| `stopped-square-tilt`, `invariant-localization`, 2746 §28 | Compared a proposed uniform order-β conditional score covariance budget with the one-link calculation in (120) of 2746. | FAILED as proposed, §1. At s of order 1/β the reported trace can have order β². That input was not rederived and says nothing by itself about overlap with a slow signal. |
| `plaquette-lines` and 2719 §2 | Counted the legs in a mixed face derivative on the period-two cover. | FAILED directly, §2. One input on each square leaves six staples in the first derivative. |
| `skew-flux`, 2719 §2 and SU(2) brackets | Took two Killing derivatives of weighted divergence on adjacent legs, then the bracket of the three recovered relative rotations. | PROVED (3)–(5). The common rotation disappears at (4) and reappears with the same sign on both legs in (5). Abelian brackets fail there. |
| Opposite legs and quaternion completeness | Included second derivatives to test all four quaternion directions, then summed the 16 powers. | PROVED (6). The inverse is a quarter transpose, independent of the face value. |
| `modular-ode` growth counts, 2719 divergence test and a posterior comparison with `port-metric` | Composed the identities first and estimated all adjoint words on a fixed low band, collecting the scalar error before summing. | PROVED (7)–(12) and (2). Summing scalar errors separately gives a volume loss in §3.3. The polynomial rank test on the last card is not used. |
| Cell filling and modular placements | Grew four axes from time links, filled by coordinate sum, then packed disjoint copies using four residues. | PROVED (13), (42). Odd modulus is used for disjointness. Thickening the lists in §11 can lose disjointness. |
| `axis-quadrature`, angular one-forms and radial integration | Projected the angular form onto both first-harmonic triples and integrated the radial derivative under the true conditional tilt. | PROVED (14)–(18). A single exact harmonic shows the order of the one-link price cannot be removed by this test. A scalar at fixed angle was still invisible here. |
| 2746 heat images and weighted form energy | Rescaled the opposite pole to a radial log-sinh function and compared the radial and tangential Hessians. Used one mixed step for larger noise and conditioned for smaller noise. | PROVED (19)–(28), uniformly in the reports. Iterating the pinned derivative bound through every cell would lose uniformity in (7). |
| Sparse projections, spatial exponential weights and 2746 wall force | Integrated the derivative in the projection price, tested the original score Jacobian and localized the actual Poisson gradient. | PROVED (29)–(34). The overlap at prices near zero survives. Summing single wall score variances in (32) would cost the area. |
| `circle-redraw-2026-12-24-b00` and seven classes | Compared the class divergence to the simultaneous conditional squared scalar change, then integrated along the true field diffusion. | PROVED (35)–(41) on all time intervals. The endpoint error telescopes. A spatial reading before diffusion is blind to the update. |
| `common-strip` and disjoint grids | Decreased one radius and increased the others, then summed the absolute values of whole count groups. | PROVED (43)–(45). Every list must occur many times in the surviving groups at physical distance. The real-part reserve vanishes at all radii one. |
| `nonbacktracking-compression` and the positive insertions | Tested the compressed sum on a small-energy vector. | FAILED to get contraction uniform in the low rates, end of §8.3. Its Rayleigh quotient can approach one even if the individual insertions are small. |
| `frustration-parity` as a prompt to retain order, and the compressed sum | Recorded ordered insertions by arbitrary transitive permutations and bounded their mean-zero energy. | PROVED (46)–(47). Complementary probabilities of signed Wilson words are unavailable. The common state mean is exactly the unresolved covariance divided by the number of states. |
| Phase rotation and positivity under imaginary spatial weights | Bounded the imaginary first-order commutator by a small energy cost, then used Fourier inversion for a single count and a residue class. | PROVED (48)–(49). A common rotation does not give the same square-root gain for opposite phases. The number of high counts is uncontrolled. |
| Abelian and neutral gapless controls | Computed the covariance and time-link velocity of an even transverse Maxwell wave. Tested the count estimates on a massive Gaussian circle with mass 1/n. | PROVED §9.1–2. Maxwell fails even the scalar loss. The circle passes the count and order tests with positive limiting covariance. |
| Items 82 and 83 | Tested conditional cell signs, a missing face and identical stress pairs against the information used in the local derivative identity. | ARGUED §9.3. The signs change the conditional law and a missing face kills the mixed reading. Stress pairs do not supply the bracket. |
| `axis-quadrature` on scalars plus neighboring gradient curls | Tested fixed-angle changes on the center and ten time neighbors. Compared tangential mixed derivatives to recover a common radial coefficient. | PROVED §11.1 through (53). A function of the whole action defeats any direct comparison of the two redraws without the diffusion error. |
| Rotation harmonics and two compensating time links | Applied the third plus first rotation derivative to the squared Wilson drift. Took nine mixed derivatives at fixed action, canceling the angular nuisance terms. | PROVED (54)–(55). Without the compensators the two tangent planes yield only four readings. The nonzero sphere Laplace eigenvalue removes the last radial coefficient. |
| Local polynomial interpolation and conditional Haar cutoff | Bounded concentration of the test form at the zeros of all the local divisions, even with all spatial links fixed. | PROVED (56)–(57). An exceptional probability by itself would leave the test amplitude unbounded. |
| Seven angular classes and frozen walls | Controlled the full low-rate Dirichlet energy by one simultaneous fixed-action scalar loss and the squared scalar generator. | PROVED (50), (58) and the analogues of (39)–(41). The lower bound scales with the unknown rate, so yields no positive lower bound for that rate. |
| Conditional orthogonal increments and fiber Hodge decomposition | Assigned the scalar change to individual components in any chosen order, bounding the non-gradient remainder by the curl. | PROVED (59)–(61). The unweighted full loss of the Poisson scalar again costs an inverse moment. Its weighted version after earlier directions are averaged remains open in §12.2. |
| Orthogonal subset decomposition of each angular class | Minimized the spatially weighted cost of the scalar redraw over all orders without enumerating subsets. | PROVED (62)–(63). Furthest first is optimal. A term involving any outside direction is suppressed in weight, but its unweighted norm is still unknown. |
| `exterior-response` and the cutoff in (34) | Restricted the observed form to a larger band and computed its energy. | FAILED directly, §13.1. Restriction gives a neighboring Hessian term, with no estimate on the size outside the band. |
| Cleared angular identities and a local polynomial moment projection | Recovered a weak norm of the patch multiplied by a polynomial. Split every exterior coefficient by the curl and reproduced its constant term on boxes of width comparable to the inverse coupling. | PROVED (67)–(69). Using Haar instead of the true weight on a whole patch can cost exponentially in the coupling. |
| `smoothing-inverse`, polynomial sublevels and inward iteration | Iterated the patch equation a fixed number of times before dividing, then gained one order per spatial layer. | PROVED (64), (70)–(73). No outside norm remains. Changes involving both a middle and a distant angle still count. |
| Local derivative commutators with exact shell integration | Kept the two boundary factors in the scalar generator and commuted only specified interior derivatives. Recomputed the Poisson solution after integration. | PROVED (74)–(76), uniformly in arbitrary smooth end potentials. The derivative bound would lose this uniformity if applied globally. |
| Signed cutoff, projection of predictions and Hilbert space duality | Paired the cut divergence with the difference of the two end predictors. Tested on all scalar loads, removing the entire near-end component from the interior errors. | PROVED (77)–(81). The near prediction is exact and the angular forcing costs only the variance drop. The source is small but its scalar inverse can be large. |
| Moving spatial walls of 2719 §6.1 and disjoint divergences | Summed squares of the wall pairing divided by each variance drop, paying a single simultaneous angular observation for the union. | PROVED (82)–(84). Squared costs for averaged forecasts gain two powers of the number of layers. The photon has zero temporal reading and violates the estimate. |
| Spatial partition in the form energy plus the angular subset decomposition | Counted pairs of far directions and integrated the unmodified heat response from a late time to infinity. | PROVED (85)–(86). Large-diameter angular subsets have small total contribution. The exterior and staple angles can still influence the surviving terms. |
| Conditional diffusion with a frozen ball and locally ordered angular averages | Counted the possible first links of each subset by the number of far directions. Charged them to exterior gradient energy. | PROVED (87)–(91). This controls the fast exterior part even for a slow mark. The conditional constant and slow exterior spectrum remain. |
| `determinant-tour` as a question about summing mixed changes, conditional form energies and shrinking support margins | Commuted the true diffusion through separated derivative slots and paid the spare derivative outside their supports. | PROVED (92)–(96). This handles all orders and arbitrarily large conditional blocks. Additive dependence can survive every mixed upper bound. |
| `extreme-layer` and the two-step Wilson commutator | Tried to leave only the common neighbors after taking two derivatives of the scalar equation. | FAILED at (98). Terms three steps from the other endpoint survive. The finite incidence check is in `work/star.log`. |
| `extreme-layer`, quaternion completion, exact rows and vertex gauge rotations | Differentiated at the intermediate link, completed four ambient rows, compared three neighbors, then used the curl of each row. | PROVED (97)–(100). Each slow invariant gradient must respond jointly at pairs sharing no face. The proof does not need division by a small face value. |
| Matching colors and the conditional exterior rate test | Counted each subset having a complete pair once and put the slow rate restriction on the outside of each contributing pair. | PROVED (101)–(105). Full-link pairs with a time endpoint suffice, but this redraw can change the action. |
| Two angular differences, three distant sites and the common radial derivative | Computed the twice-radial commutator, then acted by the third radial derivative minus identity. | PROVED (106)–(117). The two-site equations leave a common term. The third site gives three times the sphere eigenvalue times that term, killing it. |
| Neutral late diffusion and a three-color Maxwell control | Measured the integrated pair loss at fixed action and bounded the full mixed loss of a transverse Gaussian square, even allowing all orientations and times. | PROVED (118)–(121). A nonvanishing Wilson prediction forces inverse-polynomial loss in beta, whereas the photon pays at most order 1/(beta n^3). This leaves the total slow Wilson prediction open. |
| Vertex conservation, expanding axes and clearing denominators before smoothing | Grew a finite witness cube from one star, including all variables used in its polynomial tests, then applied (68). | PROVED (122)–(123). One bounded stencil per four-dimensional cell suffices. It requires an invariant gradient. |
| Inward cutoff, frozen exterior diffusion and the two-angle source | Iterated a bound across successive neighborhoods and represented the exact forecast by doubly centered sources with a bounded terminal error. | PROVED (124)–(125). The remainder is exponentially small in source norm. An inverse may amplify it, and the additive slow terms in (124) have no small upper bound. |
| Independent auxiliary half-turns, conjugation of a Gaussian diffusion and conditional Hermite degrees | Rotated a Gaussian residual at each even site by two separate local directions and computed the fraction of its linear chaos retained by both subtractions. | PROVED (126). The retained fraction is (8/9)^2 and an even wave remains gapless. A lower bound on joint angular loss alone cannot imply a gap for general local diffusions. |
| `patch-variation` and `overlap-projections` | Differentiated a conditional primitive at a ball boundary. | FAILED directly, §13.25. The covariance with the boundary score can involve the entire exterior. The component calculation (154) below replaces this primitive. |
| `extreme-layer` and two-ended transport of tangent matrices | Commuted the generator through two spatial readings and varied a joining quaternion at a gap in the shifted intervals. | PROVED (129)–(131). All different columns vanish modulo larger spans and source errors. A sum of alternating strip scalars survives the same-column equation exactly. |
| `exterior-telescope` and the Wilson drift on a transverse face | Transported all shorter-span terms to the ends of an alternating sum, then differentiated its other three spatial links. | PROVED (132)–(134). Contraction with the normal kills every interior insertion but adds the two end projections with equal sign. No inverse of a face matrix is needed. |
| Vertex rotations, two harmonic projections and the last time layer | Projected the differentiated equation to degree two on both opposite time links. | PROVED §13.28. Only the square of the common face trace contributes. The bracket removes the remaining constant gradient. |
| Adjoint words and conditional resampling in separated slabs | Eliminated all spans below a prescribed s. Charged the error to pairs of span between s and a constant times s. | PROVED (127), (135). The cost is exponential in a constant times s squared times log of the scale and coupling. A projected gradient need not itself be a low gradient. |
| Separated derivative slots, the strip subtraction and decreasing separations | Followed the exact passive commutator through both span equations and repeated the split. | PROVED (136)–(138). The new commutator shifts one slot but never erases one. Successive shifts use up spatial room. |
| Boolean inclusion sums and radial commutators | Converted p angular slots to one full and p minus one angular slots with all passive slots kept as full derivatives. | PROVED (139)–(145). Each radial stage contributes (2m−1) times the sphere eigenvalue sum. Carrying an angular slot passively would lose its centering in the commutator. |
| Grid stars, the three-slot identity and the exterior rate filter | Withheld boundedly many links far away for each nearby angular contrast, leaving all other links revealed. | PROVED (146)–(150). A definite part of the late response is lost at logarithmically growing distances. The exterior constant at the much larger cutoff may still see every withheld link. |
| Nested predictions, marginal Haar polynomials and the original component equation | Tested predicted gradients with a local frequency cutoff, charged the boundary to the next orthogonal increment and iterated on finite balls. | PROVED (151)–(156). No norm outside the larger ball enters. The displayed contraction factors have positive infinite product at fixed coupling. |
| Elongated Maxwell torus and the conjugated Gaussian | Compared local predictions of a squared zero-spatial-frequency wave with its variance and computed the order of mixed changes after conjugation. | PROVED §13.40. Even light violates the radius step. Three separated regions kill the mixed contrast of the control that passes (126). |
| `block-green-holes`, gauge brackets and a penalty on remote angle changes | Extended the strip argument to invariant forms, recovered the vertex error from the curl and applied the spatial exponential weight. | PROVED (158)–(160). Only sparsely placed changes distant from the measured component are needed. The inverse at very small added prices is not uniformly bounded. |
| `infrared-filter` and the positive inverse subtraction | Used the variance bound on the price integral to remove ordinary rates above m from each of the two sources. | PROVED (161)–(163). For surviving prediction the tiny price interval still carries order-one weight. It need not shrink in integral when its length shrinks. |
| Multiscale grid placement, a connected coordinate mesh and the many-direction test | Moved each derivative to a successively finer grid, charged later drift to the preceding collar and routed the necessary angular comparisons on the mesh. | PROVED (164) and §13.44. Every measured link can be restricted to one set of vanishing density for each fixed order. The coefficients may depend on the rest of the lattice. |
| Successive annuli and commuting conditional omissions | Kept a single price equation and forced simultaneous loss on several omitted lists at decreasing time distances. | PROVED (165)–(169). The best sum of predictions each missing one list has a strict loss. Its size can shrink, and the exterior constant can still pay it. |
| A Gaussian circle and independent signs | Compared the price integral for the joint part with the price integral obtained when charging only that part. | PROVED §13.46. The first can tend to zero while the second tends to one. This checks the inference from the operator estimates alone. |
| `boundary-resistance`, remote single-link erasure and the separated derivative estimate | Translated all omission locations together and bounded both the sum of losses and the sum of their squared spatial differences. | PROVED (170). Dyadic cubes in three spatial dimensions avoid a power loss in the point estimate. The polarized bound still costs the geometric mean of the two diagonal budgets. |
| Finite vertex motions, a quaternion commutator and the common part of the two projections | Subtracted the best additive prediction at each pair before taking absolute values of the change in placement. | PROVED (171)–(173). A strict fraction is shared already for arbitrary invariant signals on one conditional star. An even photon violates (171). |
| Ordering by the action derivative and a variable completion of the square on a tilted sphere | Chose four possible orientations of the commutator and ordered the other rotations so that all evaluation points cost bounded density ratios. | PROVED (174)–(176). The original fourth inverse power of beta improves to the second with an extra factor of one plus the tilt. |
| A flat exterior and relative quaternions on opposite links | Used a third variable to approximate the reading by two additive parts and computed its one-link variance. | PROVED (177). The weighted order is sharp, and restricting the partners to perpendicular links fails exactly. |
| Collinear orthogonal increments and the vertex inequality | Averaged out the next straight link first and summed the resulting losses across a whole line. | PROVED (178)–(179). No length factor on the bend sum. The first bend may still occur immediately. |
| Disk marginal of two Wilson links, log concavity of the spherical normalizer and a weighted chord estimate | Computed the conditional overlap of any two links sharing a face at arbitrary exterior. | PROVED (180)–(183). The squared correlation deficit is at least c/beta, sharp in order. The angular fiber and the nearly zero conditional tilt have to be controlled together. |
| Alternating projections and the exact line increments | Replaced each true joint projection by a finite number of ordinary conditional subtractions. | PROVED (184). Order beta log(2+beta) per turn suffices for relative error one half with no dependence on line length. A next turn involves an intersection, beyond the two pure tilts. |
| Three-link intersection and the phase of a projected quaternion | Chose actual exterior staples leaving a circle of maximizers. The third variable supplies an additive representation of a signed angular difference except on a set of exponentially small probability. | PROVED (185)–(186). The conditional squared angle can be exponentially close to one. A polynomial deficit uniform in the whole exterior fails. |
| Two conditional score estimates and complementary projections | Bounded the three-link angle when the three exterior staples have large norms. | PROVED (187)–(189). The squared norm is at most 64/125 on good paths. On other paths a general signal still pays its conditional squared norm. |
| Item 86, site reflection and positive kernels at two midpoint cuts | Maximized the modified partition integral over deletion patterns and counted witnesses to bad paths. | PROVED (190)–(191). Connected sets of failed three-link tests have exponentially small probability at sufficiently large beta. Weighting by a slow signal and composing successive bends remain open. |
| Slice replacement, short heat smoothing and the joint face tail | Dominated the square of the unmodified resolvent velocity integrated down to zero price by an area cost times the square root of an event probability. | PROVED (192)–(196). At most a fraction of order exp(−c beta) plus inverse longest period and a logarithmic term in the mean can be blocked. This allows a sparse set of bad locations. |
| Aligned staples, score variance conditioned in reverse and the sum of the single-link means | The minimum concentration alone gives a squared correlation bound above 1/4. Conditioning on the argument of the singular vector controls its weight on the exceptional cap. | PROVED (197)–(199). Neighbor correlation at most 12/25 gives a squared contraction of 25/26 for an entire pass in an admissible path exterior. The common intersection remains. |
| Full path projections and spatial averaging under the actual squared response | Applied the exterior test to every overlapping turn on one translated staircase. Counted bad translates before integrating all positive prices through the cutoff. | PROVED (200). A growing path works in mean over translates. Selecting the first bend by its innovation can bias the location, and no relative bound on the transmitted joint part follows. |
| Polar differentiation of the radial eigenfunction, angular comparison and a linear score | Calculated the lower bound max(3, t − 2/3) on the single-link spectral gap and the upper bound min(1/4, 1/(t + 3/2)) on the covariance. | PROVED (201)–(202). The pass bound holds for every exterior through beta = 24 sqrt(3)/25 and for admissible exteriors at all beta ≥ 1. The high-beta angle obstruction still applies to arbitrary exteriors. |
| Complementary projection angles and two directions of Markov conditioning | Integrated one neighbor at a time using two simultaneous variance inequalities. | PROVED (203)–(204). Conditional covariance across d path edges loses a factor (3/4)^d. The covariance on the exterior remains, and light can also have conditional decay. |
| `inherited-projections`, supported derivative slots and deleting a displaced slot | Reused the same spacing for every order in the mixed derivative identity. | PROVED (205)–(209). The ordered cost at stage j grows linearly in j. The spare derivative must remain separated from the others when the component moves. |
| Support cutoff, exact gradients and conditional one-link variance | Kept the source out of the mixed test and interchanged its first two slots on the resolvent. | PROVED (210)–(212). Products of conditional subtractions on separated links are summable at exponential weights for the original response, uniformly down to zero price. The allowance requires a margin from the source. |
| `predictable-crossings`, exponential weighting and orthogonal first turns | Transported the weight through each subtraction and normalized the sum on the first actual turns. | PROVED (213)–(221). The whole first pass is small on long fresh continuations assigned to the histories. It does not pay for a sum over all unassigned continuations or for the averaging part. |
| `damped-unitaries`, `crossed-blocks` and coupled random omissions | Used anticorrelated amplitudes on a common erased set, with both first moments and the product moment equal to one. | PROVED (222)–(225). Both squared costs are controlled by the separated derivative estimate. Independent erasures need not leave the same links free in the two inputs. |
| `line-holonomy-2026-12-25-b02`, `staple-commutator`, `staple-commutator-openai-b12` and height conditioning | Calculated a Haar component of a four-packet product after retaining the action and both interleaved products. | PROVED (226)–(232). Even under the squared response the mean error is exponentially small in length divided by beta. A commutator is identically one in light. Uniformity at a prescribed rare record does not follow. |
| Likelihood ratios, truncation of rare reports and the conditional score | Estimated the best prediction gained by revealing the extra product, allowing unbounded square-integrable readings and wall weights. | PROVED (233)–(238). Applies to the smooth slow wall force on this sector. Centering already removes the unfiltered score and this alone does not cover the whole mark. |
| `line-holonomy`, simultaneous omissions and raw loop arrays | Charged the extra product on any nonempty subarray before summing, and compared ordinary products with Haar at their own variance. | PROVED (239)–(241). Bare coarse measurements need not approximate a local mark normalized to unit variance. |
| Two reserved links, dyadic trace estimates and simultaneous rare masks | Evaluated original low modes on exact product constraints with arbitrary prescribed values. | PROVED (242)–(247). The cost of exceptional masks is paid even when many constraints are imposed. A trace at a point needs additional regularity on the reserved links. |
| Transported velocity sums and tangential restriction | Projected away coherent motion of disjoint long products, including all four families of straight cycles. | PROVED (248)–(252). The physical covariance survives restriction of the original velocities to all fixed cycles with order beta over distance error in the stated regime. The Maxwell wave can be entirely normal. The inverse intrinsic to the constrained field remains unknown. |
| `joined-hardy`, `plaquette-commutator` and three independent square rotations | Obtained a weighted inverse estimate and a local divergence lift at the sampled connection. | PROVED (253)–(254). Four transverse coordinates control the singular set. This inverse acts on adjoint color, and a scalar can survive the contraction. |
| `frustrated-squares`, `plaquette-pinning-2026-12-25-b32`, `plaquette-pinning-2026-12-25-b25`, separated derivatives and polynomial localization | Controlled a moving covariant spectral projector under the squared actual response and allowed the color axis to depend on the sample. | PROVED (255)–(258). The low spectral tail has no volume prefactor. Estimating just the bottom eigenvalue would count too many distant bad boxes. |
| Full posterior score, spatial projection and the time-circle Gaussian inverse | Split the entire slow wall pairing, testing the discarded piece against a separated pair of even slice squares. | PROVED (259)–(262). The low spatial piece is negligible with the stated normalizations and is positive at physical separation in light. The high spatial piece is open. |
| Inverse moments, change of mobility and an energy comparison of the two evolutions | Re-solved the field diffusion after slowing all low covariant modes by a power, including powers growing with the coupling. | PROVED (263)–(264). Relative inverse stability and absolute heat stability hold for all field diffusion times. Light already fails for power one. There is no corresponding comparison with Hamiltonian time. |
| Lazy spatial walk and the Gram matrix of a projector | Realized an arbitrary scalar profile by products of high covariant modes of the same field. | PROVED obstruction (265). A bound on the two separate spectra cannot rule out a slow singlet. The construction does not solve the forced equations. |
| Exact quaternion Hessian, singlet return and a fresh-coordinate slab estimate | Computed the lost direction of a mixed Wilson step and summed over paths chosen after sampling the field. | PROVED (266)–(271) for the stated band and distinct-link fraction. Repeating one face with no diagonal evolution can have norm one. |
| Conditional linear coordinate and diagonal one-form evolution | Restored holding times and actual diagonal inverses even on repetitions at price zero. | PROVED (272)–(275). Every specified return contracts. Absolute summation of individual path bounds fails against the number of choices. |
| Opposite input derivatives, three tangent readings on the second link and a block inverse | Used twelve readings to control arbitrary components missing one orientation and summed all signed returns on such a support. | PROVED (276)–(278). The compression is at least c over beta and the full block return loses order inverse beta squared. The witness is missing on unrestricted support. |
| Signed changes of direction, positive phase conjugation and a contour around both spectral ends | Counted transitions between two complete groups of directions with all internal motion retained. | PROVED (279)–(283). The partial sum through k crossings at distance R costs an exponential in the smaller of R over beta and its square over k plus one. A transverse photon retains positive covariance with zero crossings. |
| Adjacent coefficient pairs and spectral averaging | Summed absolute values by consecutive pairs and removed even arbitrarily long returns at the negative spectral end. | PROVED (284)–(286). For spatial-slice marks the odd terms vanish. The positive return operator can still have spectrum near one. |
| Independent time-layer signs, tapered cutoffs and two counting parameters | Counted direction changes in the middle of both time arcs separately from changes anywhere else. | PROVED (287)–(288). Few middle changes give exponential suppression even with exponentially many exterior changes. At unrestricted exterior count the last boundary absorption fails. Many changes everywhere still require a new estimate. |

