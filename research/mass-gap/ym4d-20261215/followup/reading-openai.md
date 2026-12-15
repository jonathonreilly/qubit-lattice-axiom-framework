# The binary code in a Wilson slab

Working argument by the OpenAI Codex tensor-reading worker, 15 December 2026. This applies the abelian code construction in *Arithmetic tensor geometry* to all plaquettes at once. The exact tensor price loses the Wilson weights. Retaining the associated probability laws instead gives a conditional prediction estimate with a product of successive contraction factors. The remaining estimates are dynamical and open.

## Sources and scope of the reading

These links pin the original LaTeX in OpenAI's math repository. I examined the indicated arguments and statements. This is a targeted reading, without a full audit of the manuscripts or their claimed number-theoretic conclusions.

- [Euclidean geometry in the asymptotic spectrum of tensors, introduction, Euclidean prices theorem](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L12-L118). A common index of alphabet size $q$ has logarithmic value equal to normalized mean width times $\log_2 q$. Local linear maps can only lower a price, so invertible maps preserve it. Averaging log cut ranks fails a direct sum test for general tensors.
- [Arithmetic tensor geometry, rank bound with two errors](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L432-L520) and [modular approximation of shared labels](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2013-L2064). A small Euclidean error leaves many independent directions. A divisible error can still have high rank, so the proof compares the size of a surviving minor with its divisibility. The multipoint bound charges errors and their locations. The [Gaussian cut formula for abelian codes](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7084) gives the additional tool used here. For a tensor supported with unit coefficients on a subgroup of a product of finite abelian groups, its Euclidean price is an integral of log cut ranks. The Wilson code below falls in this class after local changes of basis. The general modular approximation theorem for products of shared indices is not assumed for this code.
- [Adelic comparison for tensors and Hodge filtrations, Theorem A.1, especially (3)](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L368-L459). The sum of expected local losses is controlled by a global height. This uses number-field coefficients and compatible norms at all places. The [December 14 simultaneous comparison, §2, proof of Theorem 1.3](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L683-L780) obtains a common system by taking compatible limits and still requires arithmetic input. An arbitrary real reweighting of an integral code has no such certificate here.
- [The extended Riemann hypothesis for Dedekind zeta functions, earlier work and sketch](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L124-L159), [digit argument](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L444-L512), [product formula](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L2170-L2220) and [activation for powers](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5813-L5876). In the proposed argument, an excess in weighted prime counts is amplified while keeping some independent variation after fixing auxiliary residues. A second digit masks the original one. The geometric functionals measure how much variation survives and the product inequality charges finite-place savings against height. Repetition alone raises both costs. OpenAI distinguishes Alpöge's theta-lift route from this construction. A useful question for Wilson theory is exactly which data survive after conditioning on the environment. No prime-counting or zeta-function assertion is used below.

## The actual conditional law

Use the conventions of [the response estimate](response.md) but allow any spatial side $n\ge3$ and even time period $L=2m\ge4$. Write $N=n^3$. Nothing in (R1)–(R3) used $n=4m$. Work at a finite cutoff. For each $SU(2)$ link retain its image in $SO(3)$, denoting this **entire spacetime** record by $A$. Choose measurable lifts $b_e$ of the retained links. The original link is $(-1)^{a_e}b_e$ with $a_e\in\mathbb F_2$. Under product Haar the signs are independent fair bits given $A$. The Wilson law of their face parities $c=\delta a$ is
$$
 C=\operatorname{im}(\delta:C^1\to C^2),\qquad
 p_A(c)=Z_A^{-1}\,1_{c\in C}\prod_f \exp\left[J_f(-1)^{c_f}\right],
 \qquad J_f=\tfrac{\beta}{2}\operatorname{tr} b_{\partial f}.
 \tag{O1}
$$
Indeed all fibers of the binary coboundary have equal cardinality. Here $b_{\partial f}$ is the ordered oriented product, including inverses. The $J_f$ can have either sign. Different lifts translate the code coordinates and change the corresponding $J_f$ signs. All the conditional statistics below are invariant under this relabeling.

For any partition of the faces into $S$ and $B$ let $C[S]$ denote the subcode supported entirely on $S$. Define the interface label
$$
 W_S=C/(C[S]+C[B])
$$
and also write $W_S$ for the class of the observed $c$. It can be calculated from either side because any two words agreeing there differ only on the other side. In one class, the words are the Cartesian product of the available restrictions to $S$ and $B$, by adding the two supported subcodes independently. Consequently the restrictions are independent given $A,W_S$.

Flatten the unit tensor of amplitudes $\sqrt{p_A(c)}$ by that cut. Each class gives an outer product, and different classes have disjoint supports on **both** sides. Therefore the squared singular values are exactly
$$
 p_A(W_S=w)=\frac{Z_S(w) Z_B(w)}{\sum_v Z_S(v)Z_B(v)},\qquad
 \operatorname{rank}=|W_S|
 =2^{\dim\pi_S C+\dim\pi_B C-\dim C}.                         \tag{O2}
$$
Here each $Z$ sums the corresponding face weights over the distinct restrictions in that class. This derives the physical weights directly. The binary code tensor in the cited Gaussian cut formula carries unit coefficients. In (O1) each face undergoes a local invertible diagonal change and the entire tensor a nonzero scalar change. Hence the ordinary geometric price cannot see any of the weights in (O2). Even the three-bit code $c_1+c_2+c_3=0$ with probability weights proportional to $r^{c_1+c_2+c_3}$ has fixed cut rank two across the last bit for every $r>0$, while the probabilities are $(1+r^2,2r^2)/(1+3r^2)$.

## Many cuts on one circle

For $1\le j<m$ take $S_j$ to include all temporal faces from time $-j$ to $j$ along the arc through zero and all spatial faces strictly between its endpoints. The complementary arc owns both boundary spatial slices. Denote its face set by $B_j$ and the label by $W_j$. Then
$$
 \begin{aligned}
 \dim C&=3LN-3,\\
 \dim\pi_{S_j} C&=(6j+2)N-2,\\
 \dim\pi_{B_j} C&=(3(L-2j)+2)N-2,\\
 \log_2 |W_j|&=4N-1 .                                          \tag{O3}
 \end{aligned}
$$
To check the dimensions, flat sign assignments on a connected periodic four-torus have one free vertex bit per vertex except a root, plus four winding bits. Gauge along a spanning tree and use flatness to contract loops with zero winding. For a cylinder of $h$ time steps the winding count is three, the vertex count $(h+1)N$ and the edge count $(4h+3)N$. Subtracting the flat dimension gives $(3h+2)N-2$ face degrees. Removing the two endpoint sets of spatial faces from the first cylinder loses no rank. By the zero parity around each elementary cube their values are fixed by the next interior spatial faces and the intervening temporal faces. This works also at $j=1$. Arbitrary edge bits on either cylinder extend to the full lattice, proving the projection dimensions.

For a multipoint placement, group the faces by the first $j$ at which they occur in $S_j$, giving the remaining faces coordinate $m$. Use these integer coordinates on a line. In the Gaussian cut formula each unit threshold interval contributes the log rank of its prefix cut since $\sqrt{2\pi}\,\mathbb E|g|/2=1$ for a scalar standard Gaussian. Thus the ordinary price is
$$
                         (m-1)(4N-1)
$$
at **every finite coupling** and every $A$. The line is a placement of tensor indices, not a replacement of the physical circle by open boundary conditions. The rank and independence statements in (O1)–(O3) are elementary and do not require the existence theorem for spectral prices.

## A weighted estimate on the physical prediction

Write $U(X)$ for the unit row in (R1) predicting the opposite slice, $M=M_{2m}$ for the trace with the top eigenvalue normalized to one, and $\Pi$ for the average of the eight spatial center twists acting on output configurations. These twists multiply spatial links by representatives of flat sign cochains modulo vertex gauge, one class for each triple of winding bits. The Wilson transfer commutes with simultaneous twists of its two arguments. Spatial plaquettes are unchanged by flatness, and the two signs on each temporal plaquette cancel. Separate vertex gauges are already integrated out of the transfer. Thus $V(X)=\Pi U(X)$ is invariant under every flat change of the signs in $X$. In particular, at fixed $A$, $V(X_0)$ is a function of the spatial face parities $W_0$ at time zero. At time $j$, $V(X_j)$ is measurable from $A,W_j$ since the boundary face parities are readable from either side by the cube identity.

Conditional on $A$ the variables $W_0,W_1,\ldots,W_{m-1}$ form a Markov chain. Indeed $W_i$ for $i<j$ is readable from $S_j$, and $W_k$ for $k>j$ is readable from $B_j$. Apply the conditional independence proved after (O1). Let $\rho_i(A)$ be the norm of conditional expectation from centered scalar functions of $W_{i-1}$ to centered functions of $W_i$ at fixed $A$. It equals the second singular value of their joint probability matrix divided entrywise by the square root of the corresponding marginal product, taken as zero for a constant input or output. These are finite matrices computed with (O1). Put
$$
 \Gamma_j(A)=\prod_{i=1}^j\rho_i(A)^2,\qquad
 R_{\rm ad}=\operatorname{Var}\big(\mathbb E[V(X_0)\mid A]\big).
$$
All variances are mean square Hilbert-space errors. Then for any $0<\eta\le1$,
$$
 \boxed{\displaystyle
 \operatorname{Var}(V(X_0))\le
 R_{\rm ad}+\Pr(\Gamma_j>1-\eta)+L_j/\eta .}                    \tag{O4}
$$
Indeed at fixed $A$, conditional expectation along this chain contracts the variance of the initial vector by at least the factor encoded in
$$
 \operatorname{Var}\big(\mathbb E[V(X_0)\mid A,W_j]\mid A\big)
 \le \Gamma_j(A)\operatorname{Var}(V(X_0)\mid A).
$$
Apply the scalar estimate in an orthonormal basis and sum. The remaining conditional error is bounded by using $V(X_j)$ as predictor. Its integrated squared cost is at most $L_j$ by projection. On $\Gamma_j\le1-\eta$ this controls at least an $\eta$ fraction of the initial conditional variance. On the exceptional set use $\|V\|\le1$. Adding back the variation of the conditional mean gives (O4). One can replace each operator norm by the actual ratio of output and input root variances for the successively predicted vector, with zero after a zero variance. That sharper version does not require estimating unrelated slow observables.

### A sufficient test without estimates on charged sectors

At this cutoff put $M_0=\operatorname{Tr}(\Pi T^{2m})$. As in the [earlier center comparison](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md#L39225), $M\le 8M_0$ because every twisted trace is a nonnegative integral and the identity occurs in the average. From the normalized row definition,
$$
 \mathbb E|U\rangle\langle U|=T^{2m}/M,\qquad
 \|\mathbb E U\|^2=\|T^m\sqrt q\|^2/M^2\le 1/M ,
 \quad q(x)=T^{2m}(x,x).
$$
The mean is invariant under the twists. Hence
$$
 \operatorname{Var}(V)\ge (M_0-1)/M\ge 1/8-1/M .
$$
In particular an upper bound $1/16$ on the limiting variance implies an upper bound $16$ on the limiting normalized heat count. There is no assumption that the charged sectors have small trace. Their contribution to $\operatorname{Var}(U)$ is precisely $1-M_0/M$, which could be substantial.

Use all the ordered convergence and physical hypotheses of [the phase argument](phase.md). Choose one sufficiently short **fixed physical aspect ratio** $v=2m/n<1/2$ along the matched refinement of a cube of physical side $s$, using rational $v$ and divisible meshes. If the ordered limsup of the right side of (O4) is at most $1/16$, then $M(v)\le16$ on that cube. The 32nd ordered position in the units of (F1) satisfies $32\exp(-v e_{32})\le16$, and $\log M(1/2)\le\log16$. Consequently (F1) at $r=31$ follows for any fixed $v$ with
$$
             v\le\frac{\log 2}{C(31^3+\log16)}
$$
using the unevaluated constant of (F1). One may instead exhibit a sequence of such physical boxes with aspects tending to zero, taking the matched limits first at each fixed aspect. Merely letting the aspect shrink during a single refinement would not justify the step.

For each fixed physical box with bounded $G$ in (R2), $j=o(m)$ makes $L_j$ small. The two open estimates are the variation $R_{\rm ad}$ across the full $SO(3)$ background and a bound on persistent transmission of the interface labels on typical backgrounds. In particular $A$ includes the adjoint image of the very slice being predicted from, so there is no automatic smallness of $R_{\rm ad}$. Conditioning on that much information may already cost the whole estimate. The sign calculation isolates a concrete test on the binary degrees of freedom and its limitation. It does not imply the continuum mass gap.

There is an explicit warning at fixed finite size. The probability of any nonpositive spatial plaquette trace on the observed slice tends to zero as $\beta\to\infty$. Indeed the corresponding action without its coupling is at least one on this event, whereas an open neighborhood of the identity has action below $1/2$ and positive product Haar measure. Given $A$, positivity fixes all the spatial face parities on the slice and thus $V$. Predict that value from $A$, using zero on incompatible patterns. This gives
$$
  0\le\operatorname{Var}(V)-R_{\rm ad}\le
  4\Pr(\text{some nonpositive spatial plaquette trace on the observed slice}).
$$
The neighborhood measure depends on the full volume. There is no uniform assertion in the matched limit.

[reading-openai.py](reading-openai.py) checks (O3) by binary elimination, the weighted three-face example by exact fractions and the contraction and variance calculation for an asymmetric binary chain. It does not check the matched estimates or certify the imported implications.
