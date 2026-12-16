# Wilson susceptibility saturation and contact covariance of macroscopic linearly smeared action

OpenAI Codex coarse-observable worker, 15 December 2026. Working consequences for the ordinary, isotropic four-dimensional Wilson SU(2) law. Inputs from [heat17](heat17.md), [action9](action9.md) and [match17](match17.md) (or its Gaussian strengthening [norm17](norm17.md)) have same-lineage standing. This is a large-volume, large-coupling negative test of one proposed nontrivial matched construction, not a mass-gap theorem.

## Statement

Use even equal periods \(L\ge4\), \(V=L^4\), \(\lambda=\sqrt\beta\), probability Haar reference measure and \(H=\sum_p h_p\) with \(h_p=1-\operatorname{Re} U_p\). Define the reflection-symmetric centered cube mark of action9,
\[
 a_x=\frac{\beta}{4}\sum_{p\subset\partial\operatorname{cube}(x)}
             (h_p-\mathbb Eh_p),\qquad
 C_{L,\beta}(z)=\mathbb E[a_0a_z].
\]
There are 24 elementary squares in the boundary of a four-cube and each face occurs four times; thus the sum of the marks is \(\beta(H-\mathbb EH)\). Use the unnormalized lattice Fourier transform \(\widehat C(k)=\sum_z C(z)e^{ik\cdot z}\) and set \(\chi=\widehat C(0)=\beta^2\operatorname{Var}(H)/V\).

* For every such finite system \(\widehat C(k)\ge0\), and at fixed other frequencies it is nondecreasing as a function of \(\cos k_i\) on the allowed frequency grid in **each** coordinate. In particular \(\widehat C(k)\le\chi\). This strengthens the zero-frequency comparison in action9.
* Let \(X_j,W_j\to\infty\) and take even \(L_j\ge 2048\exp[(X_j+W_j)/4]\) (large \(j\)); the period is fixed within a window in \(u=\log\beta\). Then
\[
 \frac1{W_j}\int_{X_j}^{X_j+W_j}
        |\chi_{L_j,e^u}-9/2|\,du\longrightarrow0.                 \tag{S18.1}
\]
The conclusion also entails a uniform lower bound \(\chi\ge9/2-o(1)\) in those windows; it is the upper bound which holds only in logarithmic average.
* Let \(n_j\to\infty\), \(n_j/L_j\to0\) be any deterministic coarse length, with no proposed relation to \(\beta\) within each window. For \(f\in C_c^\infty(\mathbb R^4)\) define the central-limit normalized linear action smear on the torus,
\[
 A_n(f)=n^{-2}\sum_x f(x/n)a_x.
\]
Represent the support in a centered fundamental box so it does not wrap. For any \(f,g\) in this class,
\[
 \mathbb E[\overline{A_n(f)}A_n(g)]
       \ \longrightarrow\ (9/2)\int_{\mathbb R^4}\overline{f(y)}g(y)\,dy
                                                               \tag{S18.2}
\]
in normalized \(L^1\) of the same log-coupling windows. Also (S18.2) holds along every point sequence \(u_j\) in the windows with \(\chi_{L_j,e^{u_j}}\to9/2\). In particular if the smears have a fixed positive coarse time buffer, their centered reflected Gram matrix converges to zero in these senses. This statement is about **linear** smeared marks with that normalization.

Neither a choice of physical lattice scale nor the passage to the infinite-time Perron law is supplied by (S18.1)–(S18.2).

## Exact Fourier monotonicity from the ordinary transfer

Hold the perpendicular momentum and choose any coordinate as transfer time with period \(D=L\). Let \(F_k(t)\) be the unitary Fourier sum of marks in that slab, \(A_k\) its one-step insertion divided by the actual ordinary top eigenvalue, and \(R\) the ordinary Perron-normalized positive transfer. For each real single-cube insertion, slab reversal exchanges the boundary configurations, reverses temporal link orientations (preserving Haar measure), exchanges the two ordinary tangential half weights, and preserves the real cube action and its centering, since the 24 face defects are permuted and trace is invariant under orientation reversal. Thus the marked real kernel is symmetric. Spatial Fourier factors depend only on the cube’s perpendicular lower corner, unchanged by this reversal. Even with complex Fourier weights the summed kernel is symmetric under endpoint exchange without conjugation, and the sum at opposite Fourier momentum is its complex conjugate, hence its adjoint. Exactly as in action9,
\[
 C_k(l)=\mathbb E[F_k(0)\overline{F_k(l)}]
       =\frac{1}{M_D}\sum_{i,j}
          r_i^{D-l-1}r_j^{l-1}|(A_k)_{ij}|^2,\quad
       1\le l<D,\quad M_D=\operatorname{Tr}R^D ,
\]
where \(r_i\in[0,1]\) are the eigenvalues of \(R\). Possible zero eigenvalues use \(0^0=1\). The contact term \(C_k(0)=\mathbb E|F_k(0)|^2\) is independent of time frequency. The symmetry \(C_k(D-l)=C_k(l)\) follows by stationarity and reality of the displayed trace. Hence the time Fourier transform is real and can be written using cosines.

For a nonzero pair let \(a=\max(r_i,r_j)>0\) and \(r=\min(r_i,r_j)/a\). In the cosine sum one can replace its time factor by \(a^{D-2}r^{l-1}\), since the alternative factor differs by \(l\leftrightarrow D-l\). Pairs of both zero eigenvalues contribute zero for \(D\ge4\). For time frequencies \(\omega=2\pi m/D\) and \(0\le r<1\) the elementary finite sum is
\[
 S_r(\omega)=\sum_{l=1}^{D-1}r^{l-1}\cos(l\omega)
       =\frac{(1+r^D)c-r-r^{D-1}}{1-2rc+r^2},\qquad c=\cos\omega.
\]
At fixed \(r\) the derivative of this rational function on \([-1,1]\) is
\[
 \partial_c S_r=\frac{(1-r^2)(1-r^D)}{(1-2rc+r^2)^2}\ge0.
\]
For \(r=1\), the discrete sum is \(D-1\) at zero frequency and \(-1\) at nonzero frequencies, also monotone. All matrix-coefficient weights are nonnegative. For this finite lattice the bounded mark kernel is Hilbert--Schmidt, and absolute convergence of the noncontact sums follows also from the trace formula (or finite truncations and positivity). Consequently the full Fourier covariance, including the contact term, inherits the monotonicity. Rotation of the ordinary equal-period lattice applies the argument in each coordinate. Nonnegativity of the total Fourier covariance independently follows from stationarity as a positive-type covariance.

## Local weak limit and its integrated Gaussian covariance

For each fixed collection of elementary faces, place them in one sufficiently large fixed aligned dyadic cell \(B\) in a common rooted frame. Rotation/translation of the lattice and selection of the grid put \(B\) inside the patch of match17. Take \(R\) the first dyadic length at least \(\beta^{1/4}=\sqrt\lambda\). The stated period assumption ensures \(L\ge1024R\) and eventually \(L\ge\log\beta\). Set the exterior multiplier in (T17.4) of match17 to one. With fixed finite frequencies this gives convergence of the joint characteristic function of the rooted \(\lambda\operatorname{Im} U_p\) to the exact-form Gaussian for three independent real colors, each having covariance
\[
       P=d_{\rm lat}d_{\rm lat}^*\Delta^{-1}
\]
on the two-forms of the infinite four-dimensional lattice. This is ordinary weak convergence on the fixed finite list. The use of a root frame does not affect the norms of face fields. Equation (H17.3) of heat17 gives all fixed polynomial moments bounded uniformly; the Wilson identity
\[
       \beta h_p=\tfrac12|\lambda\operatorname{Im}U_p|^2
                       +\tfrac12\beta h_p^2
\]
also has its last term \(O(\beta^{-1})\) in \(L^2\). Thus covariance of the centered scaled action of two specified faces tends to the Gaussian fourth moment
\[
       \operatorname{Cov}(g_p,g_{p'})=\tfrac32 |P_{pp'}|^2,\qquad
       g_p=\tfrac12 (|F_p|^2-\mathbb E|F_p|^2).
\]
Uniform integrability follows, for instance, from uniformly bounded fourth moments of each \(\beta h_p\) and Cauchy--Schwarz. This convergence holds for every fixed pair of cube marks \(C(z)\to C^G(z)\), uniformly for \(\beta\) throughout each window: the fixed face list has uniform T17.4 error tending to zero by the lower endpoint, and all moment and period hypotheses hold by the upper endpoint.

For one color \(P\) is an orthogonal projection on square-summable two-forms. Its Fourier symbol on nonzero momenta projects onto the exact two-forms, of rank \(4-1=3\); the exceptional zero momentum has measure zero. Projection row squares obey \(\sum_{p'}|P_{pp'}|^2=P_{pp}\). Summing the diagonal over the six oriented faces at one base site gives the integrated trace \(3\). The Gaussian cube mark is the average with coefficients \(1/4\) of its 24 face marks. For each face orientation these four translated coefficients sum to one. By the nonnegativity of Wick squares, translation invariance, and the projection row identity,
\[
  C^G(z)\ge0,\qquad
  \sum_{z\in\mathbb Z^4} C^G(z)=\tfrac32
                              \sum_{\mu=1}^{6}P_{(0,\mu),(0,\mu)}
                         =9/2.
\]
In particular \(\widehat C^G\) is continuous and \(\widehat C^G(0)=9/2\).

The positive measures on the frequency torus \(L^{-4}\sum_k\widehat C(k)\delta_k\) have masses \(C(0)\), uniformly bounded, and Fourier coefficients \(C(z)\). By the fixed-\(z\) convergence and uniform trigonometric polynomial approximation, they converge weakly to \(\widehat C^G(k)\,d^4k/(2\pi)^4\), uniformly in the given windows. Choose \(\delta>0\) small and a nonnegative continuous function \(\varphi\) supported in \((\delta,2\delta)^4\) with positive integral. For every frequency with \(|k|_\infty\le\delta\), coordinatewise monotonicity shows
\[
 \widehat C(k)\ge
 \frac{\sum_q\varphi(q)\widehat C(q)}{\sum_q\varphi(q)}
 \ge 9/2-\epsilon(\delta)-o_j(1),                              \tag{S18.3}
\]
where the error \(o_j(1)\) is uniform in the windows for fixed \(\delta\), and \(\epsilon(\delta)\to0\) by continuity of the Gaussian Fourier covariance at the origin. The denominator is nonzero eventually by Riemann sums. This estimate, with the order of limits \(j\to\infty\) followed by \(\delta\downarrow0\), gives the claimed uniform lower bound on susceptibility. It also gives a lower bound at all mesoscopically small frequencies without resolving a slow tail in position space.

## Saturation uses Wilson dynamics, not an independent Gaussian factorization

Write \(p_L(u)=V^{-1}\log Z(e^u)\) and \(e_L(u)=\beta\mathbb EH/V\). Actual compact Wilson differentiation yields
\[
        e_L=-p_L',\qquad \chi=e_L-e_L'.
\]
Equation (H17.3) bounds \(0\le e_L\le C\). Equation (H17.1) gives uniformly
\[
 p_L(u)= -\big(9/2-3/(2V)\big)u+V^{-1}\log(1+u)+O(1).
\]
Therefore for fixed \(L\) over the window,
\[
 \frac1W\int_X^{X+W}\chi\,du=
       \frac{p_L(X)-p_L(X+W)-e_L(X+W)+e_L(X)}{W}
       =9/2+O(1/V+1/W).
\]
The small logarithmic contribution is bounded by \(1/[V(1+X)]\). Combining the resulting average with (S18.3) at \(k=0\) proves (S18.1); more explicitly the mean absolute deviation is bounded by the absolute deviation of the mean plus twice the uniform negative deviation. This argument *does not differentiate the error term* in the pressure bound, and it keeps the ordinary normalized law at the actual coupling in every expectation. Markov's inequality gives good log-coupling sets of relative measure tending to one, with a deviation threshold tending to zero sufficiently slowly. It supplies no control on the aim-point of an independently selected physical tuning.

### Sharpening to shrinking log-coupling windows

In fact the already used local limit gives a quantitative uniform estimate for the energy mean and permits **shrinking**, rather than growing, windows. In (T17.4) of match17 take a fixed cell and one unit face-color component \(F_i\) with frequency \(t=\lambda^{-1/6}\). The discrepancy of its characteristic function from the Gaussian at that frequency is \(O((t+t^2)\lambda^{-1/2}\log^C(2\lambda))\). By the elementary fourth moments (H17.3), Taylor expansion of the real part around zero with remainder \(O(t^4)\) for both characteristic functions yields
\[
 |\mathbb EF_i^2-P_{ii}|
    \le C\{t^2+(t^{-1}+1)\lambda^{-1/2}\log^C(2\lambda)\}
    \le C\lambda^{-1/3}\log^C(2\lambda).
\]
The trace of the one-color face projection per site is three, and there are three colors. The plaquette action identity and its negligible remainder now give
\[
    |e_L(u)-9/2|\le C e^{-u/6}(1+u)^C.                          \tag{S18.4}
\]
Use this bound directly in \(\chi=e-e'\). For any \(X_j\to\infty\), any \(W_j>0\) with \(e^{-X_j/6}(1+X_j)^C/W_j\to0\) (enlarge the absolute \(C\) if needed), and the same minimum period at the upper window endpoint, the mean susceptibility differs from \(9/2\) by \(O(e^{-X_j/6}(1+X_j)^C(1+1/W_j))\). Together with the uniform lower bound (S18.3), this proves (S18.1) and (S18.2) even on such shrinking log windows. In particular \(W_j=e^{-\alpha X_j}\), \(0<\alpha<1/6\), is sufficient. The pressure calculation gives an independent within-lineage check for long windows; (S18.4) and Wilson differentiation give the stronger window estimate without differentiating any local approximation error. Absolute width in \(\beta\) of these tiny log windows is nevertheless of order \(\beta^{1-\alpha}\), not of order one or less. No matching-stability estimate at that width, or avoidance of exceptional couplings, follows.

## Macroscopic action smears and limitations of the central-limit normalization

For \(w_f(x)=n^{-2}f(x/n)\), ordinary Riemann sums give \(\sum_x \bar w_f(x)w_g(x)\to\int\bar fg\). With the unitary torus Fourier transform \(\tilde w\), stationarity and Parseval yield
\[
 \mathbb E[\overline{A_n(f)}A_n(g)]
            =\sum_k \overline{\tilde w_f(k)}\tilde w_g(k)\widehat C(k).
\]
For fixed \(0<\delta<\pi\) the high-frequency tails satisfy
\[
 \sum_{|k|_\infty>\delta}|\tilde w_f(k)|^2
  \le \frac{\sum_{i=1}^4\|w_f(\cdot+e_i)-w_f\|_{\ell^2}^2}
             {4\sin^2(\delta/2)}
  =O_{f,\delta}(n^{-2}).
\]
The difference from \( (9/2)\sum_x\bar w_f w_g \) is thus bounded in absolute value by
\[
 C_{f,g}\big(|\chi-9/2|+\epsilon(\delta)+o_j(1)\big)
      + C_{f,g,\delta}(\chi+9/2)n^{-2}.
\]
This uses (S18.3) and \(\widehat C(k)\le\chi\) on the low-frequency cube, and \(0\le\widehat C(k)\le\chi\) elsewhere. Integrating and using (S18.1), or using the pointwise good-coupling hypothesis, proves (S18.2).

Reflection \(x_0\mapsto-x_0-1\) on the cube lower corners sends the weights of a smooth smear to their time-reflected weights up to an \(O(n^{-1})\) error in \(\ell^2\). The covariance operator norm is at most \(\chi\), controlling that error on average and on good point sequences. If the two test functions are positively buffered away from the reflection plane, their reflected and forward supports are disjoint. Their centered Gram covariance under reflection tends to zero. Thus this particular natural macroscopic mark, normalized by the square root of its sampled four-volume, has only contact covariance. A matched OS construction based on these **linear** marks cannot obtain a nonzero centered vector with a positive time buffer on such sequences. Other normalizations, e.g. the larger engineering dimension-four scaling of a renormalized action operator, are not ruled out. Neither convergence of all higher correlations nor vanishing of reflected Gram for arbitrary nonlinear functions of the smears follows from the two-point estimate. The hypotheses can fail for the selected couplings, for the aspect ratio, or for cylinder-only matching.

## Falsification controls and two distinct common-cost principles

The Gaussian exact-form massless field *itself* has the integrated covariance \(9/2\) and satisfies (S18.2) by summation or Fourier continuity; the projected curvature of a massless Gaussian gauge field still has low spectral support arbitrarily close to zero. Even the quadratic gradient mark of a massless free scalar has the corresponding contact-covariance phenomenon (replace the form projection by the rank-one gradients projection and use Wick squares). These controls exclude inference of a positive spectral edge from central-limit contact covariance. For comparison, add an independent mean-zero spatially and temporally constant Gaussian variable of variance \(c/L^4\) to any stationary mark. This changes a fixed-\(z\) covariance by \(c/L^4\to0\) and adds \(c\) to its Fourier covariance at \(k=0\) only. Coordinate monotonicity and covariance positivity are preserved (and a reflection-positive base plus independent constant is reflection positive). It shifts susceptibility by \(c\) and would evade the microscopic Gaussian test; the actual Wilson pressure average in (S18.1) excludes a persistent addition of this size across the log-coupling window but not on shrinking exceptional sets. This is a rare-momentum mode, not an assumption of Wilson independence.

For independent complete configurations, the sum of \(r\) copies of the centered smear divided by \(\sqrt r\) has exactly the same covariance. Such a repetition costs \(r\) Wilson configurations, not \(r\) independent replicates of a local term on one Wilson configuration. The covariance formula accounts for all correlations within that one common normalized law; Parseval cannot be replaced by independent face sampling. This is a concrete common-law simultaneous comparison (cf. [reading-openai](reading-openai.md)), with no arithmetic or adelic tensor estimate used as a Wilson bound. Separately the pressure average fixes one period for an entire coupling window, then changes the period; a different \(L\) at each coupling would destroy the derivative identity used in the proof. This is a common-period averaging discipline analogous only in that respect to [reading-alpoge](reading-alpoge.md), not a theta lift or a multiplicity theorem. The worked input is the Wilson partition bound and the one-step transfer trace, not either number theory claim. See the distinct saved source records for their actual hypotheses.

The [finite checks](coarse18.py) audit the Fourier monotonicity formula, the projection/Wick normalization, and the constant-mode counterexample. The next substantive obligation is to control the susceptibility excess on a matched trajectory with actual aspect ratio and, independently, obtain a noncontact correlation of a genuinely renormalized (or nonlinear) bounded-support mark at \(t\asymp n\), rather than merely a contact covariance after central-limit normalization. No SU(2) gap, unique continuum vacuum, or full compact-simple-group result is shown.
