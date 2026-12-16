# Uniform anisotropic continuous passing seed by exact chain bridges

16 December 2026, r21 continuous-transfer worker, OpenAI Codex same-lineage working argument. This advances [continuous20](continuous20.md) and [continuous20-adjoint](continuous20-adjoint.md) from infinitesimal perturbations at a fixed box to a uniform interacting interval with true Perron subtraction. The setting remains **anisotropic**. It does not prove passing at the isotropic SU(2) point, compare individual decoded magnetic sectors, construct a continuum limit, or claim general group results.

## CT21.1: statement and precise transfer

There are absolute constants \(A,c>0\), \(\beta_*>0\) such that for every even spatial side \(n\ge6\), write \(N=n^3\), \(L=\lceil A\beta\rceil\), \(\beta\ge\beta_*\). Consider either:

* SU(2): temporal coupling \(\beta\) and spatial Wilson coupling \(2\gamma\), where \(0\le\gamma\le c/\beta\), so the full spatial weight is \(W(x)=\exp(\gamma\sum_p\chi_1(x_p))\) up to an overall scalar;
* SO(3): temporal kernel is the positive even cosh Wilson kernel with temporal parameter \(\beta\); full spatial weight is \(W(x)=\prod_p\cosh(\zeta\operatorname{Re}x_p)\), \(0\le\zeta\le c/\sqrt{\beta}\). The real part is computed in either SU(2) plaquette lift (cosh makes the choice immaterial).

There are \(3N\) spatial links and \(3N\) spatial faces. On the **full** link Hilbert space with probability Haar, let \(C_\beta\) denote the product link convolution of the normalized temporal density and \(T=W^{1/2}C_\beta W^{1/2}\). The true gauge-projected transfer and its neutral restriction are restrictions of this operator: temporal vertex-gauge averaging acts as identity on gauge invariants; common flat-sign averaging restricts SU(2) to the neutral space. The full \(T\) is trace class and positive semidefinite with strictly positive integral kernel. Its simple Perron top \(r\) belongs to the gauge-invariant space, and for SU(2) to the flat-sign invariant space, since these symmetries commute with \(T\) and its positive Perron eigenfunction is unique up to scalar. Every restricted heat therefore has the same genuine top \(r\), and is bounded by the full normalized heat \(M(u)=\operatorname{Tr}(T^u)/r^u\). All omitted link-normalization and additive spatial-action scalars cancel, including in \(r\); no projected heat is compared to an improperly normalized unprojected one.

For every integer \(m\ge8\) and every integer \(u\ge mL\),
\[
 \boxed{0\le\log M(u)\le C_*Nm\,2^{-m/2}.}\tag{CT21.1}
\]
Here \(C_*>0\) is absolute. Thus there is a uniform finite-volume excitation edge \((\log2)/(2L)\) in lattice units, and actual short-aspect passing at \(\beta\asymp\log n\) for **any** fixed time/space aspect \(\eta>0\) along either anisotropic interval. This is an exact local-block linked expansion, not a perturbation monotonicity premise or expansion in the large temporal coupling.

## CT21.2: one-link block kernel is close to Haar uniformly

In [continuous20](continuous20.md), the one-link Fourier eigenvalues are \(c_l=I_{l+1}(\beta)/I_1(\beta)\), \(l\ge0\). For SO(3) use only even \(l\), with same values by sign symmetry. We need a bound for *all* degrees, not just fixed \(l\). The integral formula for \(I_j\) and integration by parts give for integer \(j\ge1\)
\[
 \frac{I_{j+1}}{I_j}=\frac{\int_{-1}^1 t e^{\beta t}(1-t^2)^{j-1/2}\,dt}
 {\int_{-1}^1 e^{\beta t}(1-t^2)^{j-1/2}\,dt}.
\]
Pair \(t\) and \(-t\): this is the expectation of \(x\tanh(\beta x)\) on \(0\le x\le1\) with positive density proportional to \(\cosh(\beta x)(1-x^2)^{j-1/2}\). Increasing \(j\) by one multiplies this density by the decreasing function \(1-x^2\). The covariance of an increasing and a decreasing function is nonpositive by the independent-two-draw difference identity. Consequently \(I_{j+1}/I_j\le I_2/I_1=c_1\), and each ratio is positive. Multiplication gives \(c_l\le c_1^l\). From CT20.1, \(\beta(1-c_1)\to3/2\), so \(c_1\le e^{-1/\beta}\) for all sufficiently large \(\beta\). This also establishes fixed-box trace class directly.

Write \(k_L(a,b)\) for the normalized one-link \(L\)-step convolution density. By Peter--Weyl and \(|\chi_l|\le l+1\) (omit odd \(l\) for SO(3)),
\[
 |k_L(a,b)-1|\le\sum_{l\ge1}(l+1)^2(e^{-L/\beta})^l
 \le32e^{-A}\quad(A\ge\log2).
 \tag{CT21.2}
\]
For the last inequality compare the quotient of the series by \(e^{-A}\) with its value 22 at \(e^{-A}=1/2\). Absolute convergence identifies this expansion with the continuous convolution density. In particular \(k_L>0\) uniformly. This is a bound on each *single-link* temporal block, not a whole-slice Doeblin estimate. The latter would carry an exponential volume loss.

## CT21.3: exact independent base variables, small local factors

Set the time period to \(mL\). Expand the trace of \(T^{mL}\) in link paths. Cyclicity assigns each microscopic spatial weight to its starting slice exactly once; no double weighting at block endpoints. For each spatial link \(e\) and coarse time \(j\in\mathbb Z/m\), introduce independent probability Haar endpoints \(x_{e,j}\). Given \(x_{e,j},x_{e,j+1}\), keep the \(L-1\) interior coordinates of the single-link path with normalized Markov-bridge density
\[
 \frac{\prod_{s=0}^{L-1} k_1(y_s,y_{s+1})}{k_L(x_{e,j},x_{e,j+1})},
 \qquad y_0=x_{e,j},\ y_L=x_{e,j+1}.
\]
This probability bridge can be generated by a separate independent seed \(z_{e,j}\) conditional on its endpoints. For example use an independent infinite sequence of product-Haar proposals and \([0,1]\) uniforms, accepting the first proposal against a finite upper envelope for this density (continuity, compactness, positive denominator, and normalization guarantee finite envelope and almost-sure termination). No efficiency is claimed. Seeds for different links/blocks are independent of each other and all endpoints **in the base measure**; the actual law after multiplication is correlated.

There are two kinds of factors indexed by \(j\):
\[
 1+f_{e,j}=k_L(x_{e,j},x_{e,j+1}),\quad
 1+f_{p,j}=\begin{cases}
   \exp[\gamma\sum_{s=0}^{L-1}\chi_1(y_{p,jL+s})], & SU(2),\\
   \prod_{s=0}^{L-1}\cosh[\zeta\operatorname{Re} y_{p,jL+s}],&SO(3).
 \end{cases}
\]
Here \(y_p\) is the ordered product of the four reconstructed link coordinates, with inverses when needed. The exact trace is
\[
 Z_m=\operatorname{Tr}T^{mL}=\mathbb E_{\rm base}\prod_{i\in I_m}(1+f_i),
 \qquad |I_m|=6Nm.\tag{CT21.3}
\]
Indeed the bridges restore the single-link microscopic product when multiplied by their \(k_L\), and the spatial factors restore precisely the ordinary path weight. Gauge restriction is not performed on these base variables; the upper domination for the actual restricted heat was proved above.

Each kinetic factor depends on at most two base variables, each spatial factor on at most twelve: its four edge endpoints at both coarse slice times and four seeds. Each endpoint belongs to at most ten factors (two kinetic and four adjacent plaquettes per each of two coarse blocks), and each seed to at most four. Join two distinct factor indices if they share a base variable: maximum degree at most 108; neighbors' coarse time indices differ by at most one on the circle. Use conservative \(D=144\), so degree plus one \(\le D\). Distinct connected components of a chosen factor support have disjoint base variables, hence their base moments factor *exactly*.

Set \(\epsilon_0=1/(100D^2)\), \(A=\log(32/\epsilon_0)\). Kinetic-factor norm is at most \(\epsilon_0\) by CT21.2. Spatial-factor bound is \(e^{2\gamma L}-1\) for SU(2), since \(|\chi_1|\le2\); it is \(e^{\zeta^2L/2}-1\) for SO(3) by \(0\le\log\cosh t\le t^2/2\) (integrate \(0\le\tanh t\le t\) for \(t\ge0\)). Since \(L\le(A+1)\beta\) for \(\beta\ge1\), take
\[
 c=\min\{\log(1+\epsilon_0)/(2(A+1)),\
            [2\log(1+\epsilon_0)/(A+1)]^{1/2}\}.
\]
Then \(\|f_i\|_\infty\le\epsilon_0\) throughout the indicated coupling ranges. This is a uniform nonperturbative interval, not a fixed-volume analytic neighborhood; \(c,A\) are deliberately poor but absolute.

## CT21.4: zero-free disk with no volume factor in smallness criterion

For any subset \(S\subset I_m\) form \(Z_S(z)=\mathbb E_{\rm base}\prod_{i\in S}(1+zf_i)\). For nonempty connected support \(B\), put \(w_B=\mathbb E_{\rm base}\prod_{i\in B}f_i\), so \(|w_B|\le\epsilon_0^{|B|}\). Expanding and factoring disconnected supports gives the polymer partition. For \(a\in S\), delete the component \(B\ni a\) of any chosen support containing \(a\); its remaining support is outside the closed graph neighborhood \(\mathcal N[B]\). Thus the exact recurrence is
\[
 Z_S(z)=Z_{S\setminus\{a\}}(z)+
 \sum_{\substack{B\subset S,\ a\in B\\B\ {\rm connected}}}
 z^{|B|}w_B Z_{S\setminus\mathcal N[B]}(z).\tag{CT21.4}
\]
Write \(\delta=1/(2D)\). Induct on \(|S|\) for \(|z|\le2\) to show \(Z_S\ne0\) and
\[
 |Z_S/Z_{S\setminus\{a\}}-1|\le\delta.
\]
For smaller domains the induction bounds deletion ratios, hence \(|Z_{S\setminus\mathcal N[B]}/Z_{S\setminus\{a\}}|\le(1-\delta)^{-D|B|}\le e^{|B|}\). The second inequality follows from \(-\log(1-\delta)\le\delta/(1-\delta)\). Number of connected supports of size \(k\) containing \(a\) at most \(D^{2(k-1)}\), by a length-\(2(k-1)\) traversal of a spanning tree; distinct supports have distinct visited sets. Dividing CT21.4 by \(Z_{S\setminus\{a\}}\) and summing bounds the error by
\[
 \sum_{k\ge1}(2e\epsilon_0)^kD^{2(k-1)}
 =\frac{2e\epsilon_0}{1-2e\epsilon_0D^2}<\delta .
\]
This closes induction from the empty polynomial 1, including nonvanishing. It uses actual base moments; factors need not be positive for complex \(z\). Each deletion ratio has analytic log of absolute value at most \(\delta/(1-\delta)\le2\delta\) in the disk. Telescope in any factor order for the branch \(F_m(z)=\log Z_{I_m}(z)\) with \(F_m(0)=0\):
\[
 |F_m(z)|\le2\delta|I_m|=12\delta Nm,\qquad |z|\le2.\tag{CT21.5}
\]
For \(z\in[0,1]\) the factors \(1+zf_i\) are real positive, so \(F_m(1)=\log Z_m\) is the ordinary real logarithm. Nonvanishing permits Cauchy's estimate at radius 2 (or the limit of radii below 2).

## CT21.5: finite period minus true Perron bulk cancels through order \(m/2\)

Introduce a separate formal variable for each factor, expanding \(\log\mathbb E_{\rm base}\prod_i(1+z_i f_i)\) at zero. Coefficient of a monomial of total degree \(k\) depends only on moments from its support (set other variables to zero). If that support disconnects in the factor graph, the partition splits and the log is a sum, so the coefficient vanishes. Every nonzero coefficient of degree \(k\ge1\) therefore has connected support of size at most \(k\).

Fix the spatial box and parameters. Let \(m'\ge m\ge8\). For \(1\le k<m/2\), a connected support with root at coarse time zero and at most \(k\) vertices lifts uniquely via its edges to the infinite temporal line, with root zero. Each edge changes time by at most one; a spanning tree assigns time coordinates in \([-k+1,k-1]\). For every further support edge the cycle completed by its tree path has length at most \(k<m\), so signed time displacements sum to zero on the line. The full support diameter on this tree is at most \(k-1\); with \(k<m/2\), no endpoint coordinate or seed identity can be accidentally aliased modulo either \(m\) or \(m'\) (local endpoint times differ from the support's times by at most one). Conversely each such rooted support and its multiplicities projects to each time circle. The functions of its base variables are identical under this identification: each bridge reads only its own endpoints and independent seed. In particular all its moments and coefficient are identical. Spatial winding is harmless since the spatial box is unchanged between periods.

Let \(a_{m,k}\) be the univariate coefficient of \(z^k\) in \(F_m(z)\). To sum monomials per coarse time without overcounting, mark one positive-exponent index \(i\) of each \(\prod_i z_i^{s_i}\) with weight \(s_i/k\); these weights sum to one. Temporal shift invariance gives that the sum rooted at time zero is exactly \(a_{m,k}/m\). The rooted bijection above, including all multiplicities and weights, proves
\[
 \frac{a_{m,k}}m=\frac{a_{m',k}}{m'}\quad(1\le k<m/2).\tag{CT21.6}
\]
By CT21.5 and Cauchy, \(|a_{m,k}|\le12\delta Nm\,2^{-k}\). At \(z=1\) the low coefficients cancel; the remaining tails give
\[
 \left|\frac{\log Z_m}m-\frac{\log Z_{m'}}{m'}\right|
 \le24\delta N\sum_{k\ge\lceil m/2\rceil}2^{-k}
 \le48\delta N\,2^{-m/2}.\tag{CT21.7}
\]
This uses exact common-period local coefficients, not independent time blocks in the actual interacting law.

Now keep the spatial cutoff, \(\beta,L,\gamma\) or \(\zeta\) fixed. Send \(m'\to\infty\). Compact positive \(T\) has simple \(r>0\); \(\operatorname{Tr} T^{m'L}/r^{m'L}\to1\) by summability of the trace eigenvalues. Hence \(\lim_{m'\to\infty}(\log Z_{m'})/m'=L\log r\). This is the actual stationary normalization, not the kinetic reference or a different temperature. CT21.7 yields CT21.1 at \(u=mL\); for \(u\ge mL\) use monotonicity of spectral powers of \(T/r\) (not monotonicity in either coupling). No long-probe rarity premise, Euclidean aspect restriction, or order-of-limits exchange enters the fixed-cutoff passage.

Every excited eigenvalue \(r'>0\) obeys \((r'/r)^{mL}\le M(mL)-1\le\exp(C_*Nm2^{-m/2})-1\). Taking the \(mL\)th root at fixed cutoff gives \(r'/r\le2^{-1/(2L)}\). Zero eigenvalues only increase excitation energy. In the \(\beta\asymp\log n,\ u=\lfloor\eta n\rfloor\) application take \(m=\lfloor u/L\rfloor\): for each fixed \(\eta>0\), \(Nm2^{-m/2}\to0\). The entropy factor \(N\) is paid once with an exponentially small correction in the number of coarse temporal blocks.

## Controls, provenance and precise failure at isotropy

A two-state independent base chain is an exact negative control on the cancellation order: factors \(1+z\epsilon x_jx_{j+1}\) with independent fair \(x_j=\pm1\) give \(Z_m(z)=1+(z\epsilon)^m\). Its log coefficients below order \(m\) are zero, but the order \(m\) coefficient is not shared with a longer circle. Extending CT21.6 past wrapping would be false. For \(\epsilon=1\) these factors are nonnegative but not uniformly small and \(Z_m(1)=2\) for every \(m\), a degenerate zero-cost mode; dropping smallness in CT21.1 would be false. A massless Gaussian oscillator on a spatial torus with frequency \(2\pi/n\) has even-sector normalized heat \((1-e^{-4\pi u/n})^{-1}\). At fixed \(u/n=\eta\) this does not tend to 1; for sufficiently small fixed \(\eta\) it fails the short-aspect test. It is not covered by the small-factor product-base hypothesis. A noncompact free zero mode needs a separate regulator, not an implicitly normalized vacuum.

At isotropy SU(2) has \(\gamma=\beta/2\), SO(3) cosh has \(\zeta=\beta\). Worst-case spatial factors then have norm at least \(e^{\beta L}-1\) or \(\cosh(\beta)^L-1\), exceeding the threshold dramatically. Identically flat bridge trajectories attain those values, with arbitrarily close trajectories of positive base probability at fixed cutoff. Thus the sup-smallness proof cannot be invoked there, nor does positivity justify monotone extrapolation (actual local obstructions in CT20.7 and CTA20.2). Next obligation: replace the Haar-independent bridge base by a spatially interacting coarse reference with controlled connected-cluster cost **and** temporal wrapping tails after its genuine top subtraction. Enlarging the time block alone makes the spatial-factor bound worse. This is not a no-go for a different linked expansion or for isotropic Yang--Mills.

The finite [diagnostic](continuous21.py) checks Bessel ratio/kernel tail bounds at sampled \(\beta\), exact finite two-track transfer-polynomial common-period cancellation and its wrapping failure, the deletion bound constants, and massless versus anisotropic aspect behavior. These are finite observations, not independent proof verification; no independent provider or formal check here.

Scoped literature lookup (anisotropic spatial strong-coupling expansion with exact temporal dynamics; linked-cluster finite-size coefficients): read Tomboulis, [Cluster expansions and chiral symmetry at large density](https://pos.sissa.it/251/187/pdf), sec. 2, p. 2. There the temporal propagators are kept while expanding spatial fermion hopping terms at large chemical potential; that is an analogous decomposition, not a pure-gauge Wilson gap theorem. The connected-monomial argument here is elementary and derived explicitly without importing a convergence theorem. Existing [continuous20](continuous20.md) records Münster's glueball perturbation expansion and distinction from arbitrary weak temporal coupling. A scoped grep of the current follow-up index and R20 continuous notes found no existing uniform temporal-bridge interval estimate; no priority assertion.

The separate [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) saved reading records (exact primary pins and mirror limitations recorded there and in [flux20](flux20.md)) motivate retaining compatible common endpoint variables, weighting the cost and comparing the same periodic amplitudes before division. The new device is an elementary product-base factor graph: connected label support is local, and log coefficients survive identically across periods **only before they can wind**. This is not the Euclidean price or arithmetic adelic comparison theorem, nor a theta lift, nor an inference from Dedekind ERH. Here the measure has positive real continuously weighted factors, not compatible number-field coefficient norms. The arithmetic/multiplicity hypotheses and the November versus December source distinctions remain as recorded. Each complete period uses \(3Nm\) independent Haar endpoints and \(3Nm\) independent bridge seeds in the exact base model. Independent full replicas multiply raw partitions and add log normalization and finite-period error costs; reusing one actual interacting chain is not independent replication. Continuum matching, unique limiting vacuum, physical lower-edge, and requested general-group obligations remain open.
