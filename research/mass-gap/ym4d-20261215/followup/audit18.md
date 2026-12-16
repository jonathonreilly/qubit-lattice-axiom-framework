# Neutral circle information upper bound and a finite adjoint certificate

OpenAI Codex audit worker, 15 December 2026 (same-lineage working derivation). This studies the missing short-aspect neutral heat seed. It is essential to use the *neutral antipodal law*, not the stationary two-slice law or the quotient of the ordinary antipodal law. We derive an entropy upper bound, a projected Wilson score bound and a finite-label certificate with polynomial per-link resolution. The certificate is not established at the required aspect/coupling.

## I18.1. The right pair law

Let spatial side \(n\ge4\), \(N=n^3\), time period \(2m\) with \(m\ge3\), Wilson coupling \(\beta\ge2\). Use probability Haar on all links. Realize the transfer, including gauge averaging, on full spatial Haar \(L^2\), zero on the nongauge-invariant complement. Let \(R\) be the transfer divided by its actual Perron top, \(\Pi\) the time-neutral flat-flip projection and
\[
 A=R^m\Pi,\qquad M=\operatorname{Tr}(\Pi R^{2m})=\|A\|_{\rm HS}^2,\qquad
 q(dx,dy)=A(x,y)^2\,dx\,dy/M .
\]
The symmetric kernel \(A\) is nonnegative because it averages eight flat translates of \(R^m\). It is a positive contraction with operator norm one because it fixes the Perron vector. Write \(\mu\) for the common \(q\) marginal. The product-marginal affinity obeys
\[
 a(q,\mu\otimes\mu)=M^{-1/2}\langle\sqrt{d\mu/dx},A\sqrt{d\mu/dx}\rangle
 \le M^{-1/2}.
\]
Jensen for the exponential gives the exact bound
\[
 \boxed{\log M\le -2\log a(q,\mu\otimes\mu)\le I_q(X;Y).} \tag{I18.1}
\]
No stationarity of \(\mu\) is assumed. The pair \(q\) results from summing positive Wilson weights with two twist indices, one on each arc, and normalizing once. Uniform index weights are used in the unnormalized integrals; their distribution in the normalized experiment is weighted by the conditional partitions. The arcs are conditionally independent given both endpoint slices (and their twist indices). A single twist on the closing step gives the right trace but not this pair, which is independently flat-invariant at each endpoint. The ordinary antipodal quotient averages squares of twisted amplitudes and is not this square of their average.

In fact total signed variation \(\delta=\|q-\mu\otimes\mu\|_{\rm var}<2\) gives \(M\le(1-\delta/2)^{-2}\), by affinity at least \(1-\delta/2\). Small variation of the **whole** pair would be an even stronger small-excess certificate; it is not derived from the local moments below. The rank-one case of the related shared-index estimates in [atg-shared](atg-shared.md) concerns an ordinary, rather than this projected, kernel.

## I18.2. Uniform projected plaquette moments and score

Retain the Wilson normalization of [heat17](heat17.md), \(h_p=1-\operatorname{Re}U_p\), and its (H17.3), \(\mathbb E e^{\beta h_p/2}\le C_0\) for every ordinary rectangle of periods at least four. Extend it to **signed** elementary actions in the full two-arc experiment for \(q\).

Let \(K\) be the unnormalized transfer, \(W\) the ordinary partition, \(W_0=\operatorname{Tr}(\Pi K^{2m})\). Moving a twist seam between time steps is a change of variables by its flat spatial sign on the layers between them, leaving temporal links alone. This changes exactly the mixed-face signs on those two steps and no spatial face action. Accumulate the two seams in one closing seam chosen away from a specified marked temporal plaquette \(p\). This preserves its *signed* action \(h_p^s=1-\operatorname{Re}(s_pU_p)\) under the change of variables. Spatial marks are unchanged by any seam move. Uniform averaging over the 64 pairs of twists now reduces to averaging over their eight possible total twists. The normalization is \(W_0\) in each form. This argument applies to the signed plaquette moment, not to arbitrary endpoint tests.

The insertion \(e^{\beta h_p^s/2}\) halves the marked coupling including the constant term. For a spatial mark the ordinary insertion is \(\operatorname{Tr}(K^{2m}D)\), where \(D\) is the bounded positive multiplication by the insertion, and the neutral version is \(\operatorname{Tr}(\Pi K^{2m}D)\). For a mixed mark it replaces one crossing by \(\widetilde K\), leaving other crossing and spatial couplings unchanged. The ordinary and projected numerators are \(\operatorname{Tr}(K^{2m-1}\widetilde K)\) and \(\operatorname{Tr}(\Pi K^{2m-1}\widetilde K)\). The modified step is positive by the expansion at nonidentical positive crossing couplings and gauge averaging used in (H17.3). The insertions commute with the flat flips. Cyclically place half the ordinary powers on either side of the insertion. Then \(0\le\Pi\le1\) and its commutation with \(K\) give the projected numerator at most the ordinary numerator; no commutation between the two different steps is needed. Also \(W_0\ge W/8\) by [joint9](joint9.md)'s positive twisted-integral identity. Hence in the *normalized* two-arc law,
\[
 \mathbb E_0e^{\beta h_p^s/2}\le8C_0,\qquad
 \mathbb E_0|\operatorname{Im}U_p|^2\le C/\beta. \tag{I18.2}
\]
The second follows from \(|\operatorname{Im}U_p|^2\le2h_p^s\). For spatial faces the sign is \(+1\). Their probability of nonpositive trace is \(\le p_*=8C_0 e^{-\beta/2}\). This proof specifically checks the projection and normalization; it does not assume every ordinary-law estimate automatically holds for the new law.

In the round \(S^3\) metric a unit left-invariant derivative \(D_e\) of the log Wilson weight \(w\) at raw endpoint link \(e\) obeys
\[
 |D_e\log w|^2\le6\beta^2\sum_{p\ni e}|\operatorname{Im}U_p|^2 .
\]
The expected square under the full two-arc law is therefore at most \(C\beta\). Condition other links and twist indices, then differentiate the normalized density in the varied link. Averaging over hidden links and indices replaces the score by its conditional expectation; the Fisher information is convex under mixtures. Consequently the unconditional average conditional Fisher in any one varied link conditioned on any measurements of *other* links is \(\le C\beta\). In particular the whole endpoint \(X\), conditioned on any measurement of \(Y\), satisfies
\[
 \mathbb E_0\mathcal F(q_{X\mid Y})\le C\beta N.
\]
This remains true for the adjoint record \(SO(3)^{3N}\) by pushing forward via the locally isometric twofold covering \(S^3\to SO(3)\), applying mixture convexity to the lifts, and conditioning on the other endpoint's record instead. At fixed cutoff the kernel is smooth and positive. These are *integrated* Fisher bounds, not uniform conditional ones.

## I18.3. Remove binary ambiguity without binary dynamics

Let \(B_X,B_Y\) be the complete adjoint endpoint slices. Choose arbitrary measurable lifts of every adjoint value, and record the face parities \(C_X,C_Y\) of the actual link signs. For fixed \(B,C\) the remaining signs form one spatial flat-cochain orbit. Since \(A\) is separately flat-invariant at each endpoint (including exact signs from vertex central gauges), Haar disintegrates uniformly along fibers and the two residual sign choices are independent uniform given the recorded quotient. Therefore
\[
 I_q(X;Y)=I_q((B_X,C_X);(B_Y,C_Y)).
\]
Predict each face bit by making the lifted face real part nonnegative, whether or not the predicted vector is jointly a valid codeword. The error is exactly a negative original face trace except on a Haar-null set. For sufficiently large \(\beta\) with \(p_*\le1/2\), the binary entropy chain and Jensen from (I18.2) yield
\[
 H_q(C_X\mid B_X),H_q(C_Y\mid B_Y)\le3N h(p_*),
 \quad h(p)=-p\log p-(1-p)\log(1-p).
\]
Expand the displayed information by the chain rule, bounding the two extra conditional information terms by these entropies. By (I18.1),
\[
 \boxed{\log M\le I_q(B_X;B_Y)+6Nh(p_*).}\tag{I18.3}
\]
No additive \(\log8\) remains from flat labels: the kernel itself is projected independently at each endpoint. Contrast the *lower* bound for cylinder information in [adjoint17](adjoint17.md), and the simultaneous path compression in [compress18](compress18.md). The error here is \(\le C N(1+\beta)e^{-\beta/2}\). Absolute smallness requires a size condition, not just the necessary lower bound on \(n\) in passing16.

## I18.4. Finite-label certificate with polynomial per-link alphabet

For \(SO(3)=S^3/\{\pm1\}\), partition into four charts by largest absolute quaternion coordinate (deterministic tie rule), choosing the representative with that coordinate positive. The ratios \(r\) of the other three coordinates to it lie in \([-1,1]^3\); the representative is \((1,r)/\sqrt{1+|r|^2}\) with permuted coordinates. The Haar density is proportional to \((1+|r|^2)^{-2}\) and the chart metric is uniformly comparable to Euclidean. Subdivide each chart cube into \(k^3\) equal boxes of side \(2/k\). Each chart-box label has at most \(4k^3\) values. Raw SU(2) uses eight signed charts instead.

There is a uniform entropy cost, rather than an unjustified drop of information by binning. For a positive smooth \(f\) on an interval of length \(h\) and its normalized uniform measure \(v\),
\[
 \operatorname{Ent}_v(f^2)\le C h^2\int |f'|^2\,dv .
\]
For length one and \(\int f^2=1\), there is a point where \(f=1\). If \(E=\int|f'|^2\le1/4\), then \(\sup|f-1|\le\sqrt E\); use \(x\log x-x+1\le C(x-1)^2\) for \(x=f^2\) in the resulting range. This bounds entropy by \(CE\). For \(E>1/4\), use \(\sup f\le1+\sqrt E\), hence entropy \(\le2\log(1+\sqrt E)\le CE\). General length and normalization follow by scaling. Tensorize on three-dimensional boxes using the entropy chain rule and Cauchy--Schwarz for the derivative of the square root of an integrated \(f^2\). Compare to normalized Haar on a single chart box using its bounded density ratio: the nonnegative integrand in
\[
 \operatorname{Ent}_v(g)=\inf_{c>0}\int[g\log(g/c)-g+c]\,dv
\]
controls the entropy comparison, while the reverse density bound controls the energy comparison. Metric comparability thus gives the same \(Ck^{-2}\) for Haar on the box. Tensorize these weighted **single-link** cell estimates; comparing densities on a whole product box at once would cost an exponential in \(N\).

For conditional density \(p\) of endpoint adjoint record \(B\) relative to probability Haar \(\lambda_H\), and \(F\) the tuple of chart-box labels, the Haar entropy loss on quantization is exactly
\[
 \begin{aligned}
 D(p\lambda_H\Vert\lambda_H)-D(p_F\Vert(\lambda_H)_F)
 &=\sum_c \Pr_p(F=c)D(p(\cdot\mid c)\Vert\lambda_H(\cdot\mid c))\\
 &\le C k^{-2}\mathcal F(p).
 \end{aligned}
\]
Apply the product cell estimate to \(\sqrt p\) with its cell normalization; Fisher equals \(4\int|\nabla\sqrt p|^2\). For any opposite record \(D_1\), \(I(B;D_1)-I(F;D_1)\) is the averaged conditional Haar entropy loss minus the marginal Haar entropy loss, the latter nonnegative. Use (I18.2)'s averaged score bound, and quantize the two endpoints in succession. The result is
\[
 \boxed{\log\operatorname{Tr}(\Pi R^{2m})
 \le I_q(F_X;F_Y)+C\beta N/k^2+6Nh(p_*).}\tag{I18.4}
\]
If using different resolutions \(k_e\) per link, replace \(N/k^2\) by a constant times \(\sum_e k_e^{-2}\). The raw SU(2) chart-bin version obtained directly from (I18.1) has at most \(8k^3\) symbols per link and **no** sign-tail term; it does not require large \(\beta\). The adjoint test is useful to isolate which variables must be estimated.

The constants are independent of \(m,n,\beta,k\). For (J9.1) one needs \(2m\ge6\), \(2m\le\eta n\) and \(I_q(F_X;F_Y)\) strictly below \(\log(5/4)\) with slack paying the displayed costs. Taking \(k\gg\sqrt{\beta N}\) makes the quantization cost small; the full adjoint record still has up to \((4k^3)^{3N}\) values, not a polynomial-sized total alphabet. No bound on its actual information at short aspect has been established, nor an efficient sampling algorithm.

### I18.4a. A simultaneous finite matrix approximation at the chosen time

The same actual score estimates yield a direct spectral-cost result, not just an information test. Use **raw** SU(2) endpoint charts and let \(P_k\) be orthogonal projection in spatial probability Haar \(L^2\) onto functions constant on product chart boxes. We do not require it to commute with the neutral or gauge projection. The Fisher bound for the joint density \(q(x,y)=A(x,y)^2/M\) in each endpoint (condition on the entire other endpoint) gives
\[
 \int (|\nabla_x A|^2+|\nabla_y A|^2)\,dx\,dy
   =\frac{M}{4}\int \frac{|\nabla_x q|^2+|\nabla_y q|^2}{q}\,dx\,dy
   \le C\beta N M .
\]
Use the Poincaré bound with constant \(Ck^{-2}\) on the normalized Haar of each chart box; for example linearize the proved cell LSI at the constant function. Tensorize the single-link cell variance estimates over both endpoints, then sum with their Haar cell masses. The projection of the amplitude \(A(x,y)\) onto these pairwise constant functions is exactly the integral kernel of \(P_k A P_k\), an orthogonal Hilbert--Schmidt projection. Therefore
\[
 \begin{split}
 \|A-P_kAP_k\|_{\rm HS}^2&\le\epsilon_k M,\quad
 \epsilon_k=C\beta N/k^2,\\
 0\le M-\operatorname{Tr}[(P_kAP_k)^2]
 &=\|A-P_kAP_k\|_{\rm HS}^2\le\epsilon_k M .
 \end{split}\tag{I18.4a}
\]
The positive finite matrix on the normalized Haar box indicators is the actual compression of \(A=(R\Pi)^m\); its rank is at most \((8k^3)^{3N}\). In particular when \(\epsilon_k<1\), its trace of the square divided by \(1-\epsilon_k\) is an upper bound on the normalized physical heat \(M\). This finite spectral comparison is not the operator \((P_kR\Pi P_k)^m\), which would impose extra projections between every step and has not been estimated here. Replacing \(A\) by a self-normalized discretized transfer is also unjustified: if \(r_k=\|P_kAP_k\|\), then \(1-\sqrt{\epsilon_k M}\le r_k\le1\), from the operator-norm bound by HS error. This controls the cost of dividing by \(r_k\) only on bounded-heat sequences with \(\epsilon_k\to0\) (or a bound on the compressed heat and \(\epsilon_k<1\) that implies such boundedness). Min-max gives \(0\le\tilde\lambda_i\le\lambda_i\) for the eigenvalues of \(P_kAP_k,A\) in decreasing order, padded by zeros. Their sum of squared-weight differences is at most \(\epsilon_k M\), which controls any fixed nonzero thermal spectral weight on bounded-heat sequences. For an eigenvalue bounded away from zero at time \(m\) the logarithmic energy in units \(1/m\) is correspondingly approximated, but only with these same norm and normalization qualifications. The enormous matrix dimension and the absence of any bound on its actual heat at the seed aspect preclude a mass-gap inference.

### I18.4b. Symmetry-preserving Casimir compression, with a smaller rank budget

A stronger cutoff avoids the additional \(\log N\) per-link logarithmic price of uniform fine bins. On the full spatial product set \(L=\sum_e(-\Delta_e)\), the sum of the round unit \(S^3\) Casimirs. On each link the eigenvalues are \(l(l+2)\), multiplicity \((l+1)^2\) for integers \(l\ge0\); these follow from the homogeneous harmonic polynomials restricted to \(S^3\) as in [info17](info17.md). Let \(P_\Lambda=1_{[0,\Lambda]}(L)\). It commutes with every vertex gauge operation and every flat sign, since they act by fixed left/right isometries individually on each link. In the Hilbert–Schmidt coefficient basis of this form, the amplitude energy bound controls the sum of squared coefficients weighted by the sum of both endpoint Casimirs. A coefficient deleted by \(A\mapsto P_\Lambda A P_\Lambda\) has at least one endpoint eigenvalue exceeding \(\Lambda\). Consequently, for \(\Lambda>0\),
\[
 \|A-P_\Lambda A P_\Lambda\|_{\rm HS}^2
 \le C\beta N M/\Lambda.
 \tag{I18.4b}
\]
All the trace square, min-max, and conditional top-normalization comparisons of (I18.4a) apply with \(\epsilon_\Lambda=C\beta N/\Lambda\). This cutoff, unlike the uniform raw bins, stays inside the actual gauge and neutral Hilbert space when applied to \(A\).

To bound its rank **on that range**, choose a spatial spanning tree. Integrating probability Haar in tree gauge yields an isometry from the gauge invariant subspace into \(L^2\) of \(3N-(N-1)=2N+1\) independent non-tree Haar links, with residual global root conjugation invariance. This is the unweighted reference change of coordinates, not independence under the Wilson action. When varying a non-tree link with the tree fixed, its transformed coordinate varies by left/right rotations of the same length and the other transformed coordinates stay fixed. Thus the non-tree terms of the form of \(L\) equal exactly the product Casimir form on these \(2N+1\) reduced coordinates; the omitted tree terms in the original derivative form are nonnegative. The entire gauge-invariant spectral subspace below \(\Lambda\), mapped via this isometry, is therefore a subspace of the reduced form domain with all Rayleigh quotients at most \(\Lambda\). Min-max bounds its dimension by the counting function of the reduced product Casimir. Dropping the residual conjugation and flat-sign restrictions only increases that upper bound. There is no derivative cost for variations of a reduced non-tree coordinate; estimating tree derivatives in the reverse direction would be an unnecessary and generally different assertion.

For \(t\in(0,1]\) the counting function of this product is at most
\[
 e^{t\Lambda}\left[\sum_{l\ge0}(l+1)^2 e^{-t l(l+2)}\right]^{2N+1}
 \le e^{t\Lambda}(Ct^{-3/2})^{2N+1}.
\]
Choose \(0<\varepsilon\le1\), \(\Lambda=C_1\beta N/\varepsilon\) with fixed \(C_1\) exceeding the energy constant, and \(t=\varepsilon/\beta\). Then the projected squared-weight loss is at most \(\varepsilon M\) and
\[
 \operatorname{rank}(P_\Lambda A P_\Lambda)
 \le [C_2(\beta/\varepsilon)^{3/2}]^{\,2N+1}.
 \tag{I18.4c}
\]
All constants are independent of the periods. This is a finite spectral-weight approximation by the *same* ambient Casimir across both endpoints; it gives an extensive logarithmic rank price without the \(\log N\) from the raw bin dimension. Neither rank counting nor the low Casimir cutoff controls how many of those eigenvalues have large Wilson transfer weight. In particular the approximation at fixed physical aspect cannot be identified with dropping high-Casimir modes after every time step. The finite-dimensional problem still has exponentially growing rank and the same normalized heat obligation.

## I18.5. Conditional variation and exact adversarial controls

For an arbitrary ordering of raw or adjoint links \(B_e\), set
\[
 \delta_e=\mathbb E_0\|q(B_e\mid B_{<e},Y)-q(B_e\mid B_{<e})\|_{\rm var}.
\]
Use info17's Haar heat smoothing and entropy modulus per link, with the measured score bound from (I18.2). For \(0<\delta_e\le1/2\) use smoothing time \(t=\delta_e/\beta\) rather than fixed \(\beta^{-2}\). The entropy loss is at most \(C\delta_e\); the heat density bound costs \(C\delta_e\log(C\beta/\delta_e)\) in the entropy modulus. The corresponding heat bound holds on \(SO(3)\) by summing the lifted kernel. If \(\delta_e>1/2\) use \(t=1/\beta\), costing \(O(1+\log\beta)\), bounded by the same expression with a larger constant since \(\delta_e\le2\). At \(\delta_e=0\) conditional information is zero. Sum by the chain rule. This is a logarithmic entropy upper bound with actual same-law conditionals, although if the **sum** of the variations is already small, direct TV telescoping of the conditional factors and (I18.1)'s affinity test are stronger. Neither controls the conditionals after revealing adjacent links; sparse microscopic exterior estimates cannot simply be chained densely.

Independent replicas with independent per-copy neutral projections multiply \(M\) and add mutual information and quantization costs exactly. Independently drawing endpoint slices instead gives zero information by construction and is not \(q\). A *diagonal* projection on copies allows extra charged combinations and is not the tensor of separate projections. These are the only arithmetic-tensor analogies here: the weighted common tensor and activation cost in the [OpenAI reading](reading-openai.md), and, separately, the common periods, multiplicities and auxiliary character averaging in the [Alpöge reading](reading-alpoge.md). We reuse these line-specific records, not claim another primary-text audit. Neither arithmetic divisibility, adelic heights, iterated theta lifts nor zeta conclusions supply our missing estimate.

Exact control of the **stationary** law: take the two-state reversible chain specified by stationary weights \((1-p,p)\) and normalized transfer \(R=vv^{\mathsf T}+rww^{\mathsf T}\) where \(v=(\sqrt{1-p},\sqrt p)\), \(w=(-\sqrt p,\sqrt{1-p})\), \(0<p,r<1\). The stationary endpoint probabilities are \(v_i (R^m)_{ij}v_j\); their information is bounded by \(h(p)\to0\). With \(r^m=s\in(0,1)\) fixed, neutral heat remains \(1+s^2\) (all states neutral). The genuine antipodal probabilities are the squared entries of \(R^m\) divided by \(1+s^2\). As \(p\to0\) they become a perfectly correlated diagonal pair with normalized weights proportional to \(1,s^2\). The nonzero entropy in (I18.1) survives the stationary rarity, and the stationary substitute would be false.

A massless oscillator of frequency \(\omega=2\pi/n\) at fixed positive aspect \(m/n\) (with the spatial constant mode removed) has antipodal Gaussian correlation \(\rho=1/\cosh(\omega m)\) by the periodic Green inverse of \(-\partial_t^2+\omega^2\). Thus \(I_q=-\frac12\log(1-\rho^2)=-\log\tanh(\omega m)\), while \(M=(1-e^{-2\omega m})^{-1}\). Their difference is \(I_q-\log M=\log(1+e^{-2\omega m})\ge0\). These survive at small aspect. Restricting to oscillator-even states gives heat \((1-e^{-4\omega m})^{-1}\), still too large for the short-aspect seed. Arbitrarily fine finite records approach the actual information, not an artificially independent pair. The [finite diagnostics](audit18.py) exercise these identities and explicit finite-channel cost accounting, not the Wilson moment dependency or a continuum theorem.

## Audit scope and next obligation

Same-lineage checked the volume translation/partition-ratio factors in heat17 and the integrated local score and conditional averaging in norm17/info17; no new blocking error identified. The seam count, bounded-multiplicity face rows, degree-two Hermite HS bound and Gaussian contraction in norm17 do not require independent-field input. Info17's Haar heat scale and integrated rather than pointwise conditional moments are important. Phase17's contraction and ordinary-to-stationary passages require its matched-limit premises. Entropy16 and joint9 require conditional packet and seed premises; we did not independently rederive their full chains. Audit17 caveats remain. We additionally checked compress18's insertion/compression, normalization, min-max and subspace weight bounds, sign-group and Haar-fiber factors, and nonflat preferred-cochain counterexample; found no blocking error there. Its finite checks are not independent certification. Our new score/entropy bound depends on heat17's ordinary moment proof, not a formal checker.

The next concrete obligation is to estimate the **actual joint finite adjoint record information of the neutral antipodal law**, at one sufficiently short physical aspect with total error small, or a different heat-tail mechanism. The score and chart bounds control binning loss and binary ambiguity, not the retained information. Small local microscopic exterior dependence does not control the dense record's information. This estimate alone fails even on the exact massless oscillator control. No nontrivial matched construction, unique continuum vacuum or strictly positive physical lower spectral edge for SU(2), let alone for general compact simple groups, follows.
