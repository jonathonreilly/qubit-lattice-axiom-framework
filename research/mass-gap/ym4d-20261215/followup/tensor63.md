# TT63. A single unnoised Wilson force at one period

18 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-tensor63. Same-family working derivation from [8bcde9fa](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/tree/8bcde9fa). Self-check only. No framework or empirical premise.

The physical exponential rate of the pressure density in [FR62 (5)](force62.md) equals that of **one posterior force change** on the ordinary circle of period $B$. There is no auxiliary diffusion, geometric tilt or second period in the experiment. The price is conditioning on an exact prefix in one spatial row. A bound on both sides of each intermediate pair of rows gives (7) below. Its physical rate is open for Wilson.

## 1. One ensemble and a two-sided spectral comparison

Use the pure isotropic four-dimensional SU(2) Wilson torus of FR62, even side $s\ge8$, even period $B=2n\ge6$, $N=3s^3$, probability Haar and weight $\exp[-\beta\sum_p(1-\tfrac12\operatorname{ReTr}U_p)]$, $\beta>0$. Write $R=T/\|T\|$ for the full positive symmetric transfer with spatial half weights and temporal links integrated as in [GA30](activation30.md), $G_l=\log\operatorname{Tr}R^l$. Let $X,Y$ be opposite complete rows. Their joint density $P$ is the **pointwise** square of $K=e^{-G_B/2} R^n$. Write $h^2$ for the common marginal density. In nats, for $0<d<1,\ (1-d)B\ge2$,
$$
 G_B\le I_B=I(X;Y)\le
 \frac{G_{(1-d)B}-(1-d)G_B}{d}.                                      \tag{1}
$$

The lower is [I18.1](audit18.md) without the flat projection. Jensen bounds $I_B$ below by $-2\log\langle h,Kh\rangle$, and $\|h\|_2=1$. Here is a direct interpolation proof of the upper, also proposed in this form by gap-20261215-period63. Write the nonzero real orthonormal spectral expansion $K=\sum_i \sigma_i u_i\otimes u_i$. In a finite partial sum consider, for $0\le\Re z\le1$,
$$
 Q_z(x,y)=\frac{\sum_i \sigma_i^{1-d+(1+d)z}u_i(x)u_i(y)}
                  {(h(x)h(y))^z}.
$$
On the left boundary the $L^2$ norm is at most $(\sum_i\sigma_i^{2(1-d)})^{1/2}$. On the right the sup norm is at most one by Cauchy and $\sum_i \sigma_i^2 u_i(x)^2=h(x)^2$ a.e., by Parseval on the kernel section. All norms here use product Haar. At $\theta=d/(1+d)$ the interpolated exponent is $p=2(1+d)$. Indeed pair with a simple dual unit vector of $L^{p'}$, keeping its phase and raising its modulus to $p'(1+z)/2$, and apply three-lines. Raise the resulting estimate to $p$. A subsequence of the partial sums of $K$ converges a.e. by Hilbert–Schmidt convergence. Fatou gives
$$
 \int P\left(\frac{P}{h(x)^2 h(y)^2}\right)^d
       \le\sum_i\sigma_i^{2(1-d)}=\exp[G_{(1-d)B}-(1-d)G_B].
$$
Jensen proves (1). Only positive powers of nonzero eigenvalues were used. In particular the upper costs at most $(B/2)G_{B-2}$, even with arbitrarily many weak signals. Compare A. S. Holevo's [information bound](https://www.mathnet.ru/eng/ppi903). We do not require a continuous-outcome extension as a premise.

## 2. Predict just the next link

Fix **any** deterministic order of the $N$ links of $X$. Choose $i$ uniformly, independently. Write $A=(i,X_{<i})$, $D=(A,X_i)$. On the original spacetime history put
$$
 L=\nabla_{X_i}\log w,\qquad
 V_n=E|E(L\mid D,Y)-E(L\mid D)|^2
$$
in an invariant orthonormal frame on the round unit three-sphere, where $w$ is the Wilson weight. Let $p(v),q(v)$ be the densities of $X_i$ given $A$ and $(A,Y)$ respectively and $W=E\int(q-p)^2\,dv$. Set $a=e^{-12\beta}$ and $b=e^{6\beta}$. Then
$$
 \frac{W}{2b}\le\frac{I_B}{N}\le\frac{W}{2a},\qquad
 \frac{I_B}{N}\le\frac{b^2}{3a^2}V_n,\qquad V_n\le18\beta .             \tag{2}
$$
In the opposite direction, for each integer $k\ge1$,
$$
 V_n\le\frac2a\left[(k(k+2)+36\beta^2) W+
       \left(\frac{12\beta e^{6\beta}(6\beta)^k}{k!}\right)^2\right].   \tag{3}
$$

**Proof.** With other links fixed the six touching half traces sum to $c\cdot v$ on unit quaternions, $|c|\le6$. Hence both densities are posterior averages of the same local function
$$
 H(c,v)=e^{\beta c\cdot v}/\int e^{\beta c\cdot z}\,dz.
$$
The averaging histories retain their full Wilson weights, including the integration of this link. Jensen gives a denominator at least one, hence $a\le p,q\le b$. The chain rule gives $I_B/N=E\int q\log(q/p)$, so the first bounds follow by Taylor's formula for $u\log u$. The scores of $p,q$ evaluated at $X_i$ are exactly the two displayed conditional forces by differentiation. Thus $V_n=E\int q|\nabla\log(q/p)|^2$. For $r=q/p$, bound divergence by $\int p(r-1)^2$, then by $b$ times Haar variance using the best constant. Haar Poincaré costs $1/3$ since the first nonzero spherical eigenvalue is three. Now $|\nabla r|^2\le(b/a^2)q|\nabla\log r|^2$. Finally nested projection gives $V_n\le E|L|^2=-E\Delta_{X_i}\log w\le18\beta$ by integration by parts and eigenvalue three on each linear half trace.

For (3) use $q\nabla\log(q/p)=\nabla(q-p)-(q-p)\nabla\log p$, with $|\nabla\log p|\le6\beta$. In $H$ truncate only the numerator exponential at degree $k$. Its tangent derivative error is uniformly at most $6\beta e^{6\beta}(6\beta)^k/k!$ even after averaging over either posterior. The restriction of a degree-$k$ polynomial lies in harmonics through $k$. Above $k$ the gradient norm of $q-p$ is bounded by twice this error by orthogonality in Dirichlet energy. Through $k$ use eigenvalues at most $k(k+2)$. This proves (3) after averaging. The proof covers all prefixes, including very rare ones, without interchanging pinning with spatial rotation.

**Recovery correction, 19 December 2026.** If the next link joins distinct components and at least one is a tree, its two densities are Haar. Prescribe a gauge at the endpoint in that tree and propagate it uniquely along the tree, leaving every earlier pin fixed. An initial spanning tree therefore costs zero. A constant gauge on an arbitrary component conjugates the pins, so disconnected endpoints alone do not justify that step. See [PE63 §3](period63.md). Discarding the previous links for the other steps would incorrectly give zero for every link.

## 3. Physical rate and intermediate losses

At fixed $\beta$ write $v(B)=\limsup_{s\to\infty} V_n$ over even $s$. With $-\log 0=+\infty$,
$$
 \boxed{\displaystyle
 \limsup_{B\to\infty,\ B\ {\rm even}}\frac{-\log v(B)}{B}=g_\beta
 }                                                                   \tag{4}
$$
where $g_\beta$ uses $2G_B-G_{2B}$ per spatial site as in FR62. The same equality holds with $W$ in place of $V_n$. Indeed the doubled defect is between $G_B$ and $2G_B$. By (1)–(3) and $k=B$, the force is bounded above by $C_\beta(1+B)^3 G_{B-2}/s^3$ plus a superexponential remainder and bounds $G_B/s^3$ from above up to a fixed multiplier. For the reverse rate shift the good sequence of even periods forward by two. This also works for infinite rate. The constants need no uniformity in $\beta$ **in this order**. At simultaneous sizes use the explicit losses in (2)–(3) before invoking [TT62 (2)](tensor62.md).

Here is an upper that uses the intervening physical time steps. Let $Z_j$ consist of the two spatial rows at $\pm j$, using only one row at $j=n$. Set
$$
 f_j=E(L\mid D,Z_j)-E(L\mid D),\qquad V_j=E|f_j|^2,\quad 1\le j\le n .
$$
Cutting the true circle at those rows separates the six incident plaquettes from the outer part, including at $j=1$. Thus $E(f_i\mid D,Z_j)=f_j$ for $1\le i\le j$, by conditioning on the intervening cut. Put $d_j=V_j-V_{j+1}=E|f_j-f_{j+1}|^2$. Distinct differences are orthogonal. The three-component force and all projections use the **same** random prefix and history.

For $2\le j<n$, let $W_j$ be three smooth tangent fields in the variables $Z_j$ with finite indicated norms. Use the componentwise weighted adjoint $D_j^*$ of the row gradient in the **full path law**. In an invariant frame this is minus the sum of $D_\ell W_{j,\ell}+S_\ell W_{j,\ell}$ with $S_\ell=D_\ell\log w$ and $\ell$ running over row directions. Define
$$
 A_j=E\langle\nabla_j f_j,W_j\rangle,\qquad C_j=E|D_j^*W_j|^2,\qquad
 r_j=\frac{A_j^2}{C_j V_j}
$$
with zero for a zero denominator. As $f_{j-1},f_{j+1}$ have zero row derivative, the inner products of $D_j^*W_j$ with $f_j-f_{j-1}$ and $f_j-f_{j+1}$ both equal $A_j$. Thus Bessel gives
$$
 A_j^2(1/d_{j-1}+1/d_j)\le C_j.                                    \tag{5}
$$
A zero adjacent loss forces $A_j=0$ directly. For $V_n>0$ and positive losses write $l_i=\log(V_i/V_{i+1})$. Then
$$
 V_j(1/d_{j-1}+1/d_j)
 =\tfrac12[\coth(l_{j-1}/2)+\coth(l_j/2)]
 \ge\coth((l_{j-1}+l_j)/4).
$$
Consequently $4\operatorname{atanh}r_j\le l_{j-1}+l_j$ also for zero losses. Summing charges each $l_i$ at most twice.

A concrete choice $W_j=\nabla_j f_j$ uses just the incoming prediction and the local force. One can replace its $C_j$ by the upper
$$
 E\|\nabla_j^2 f_j\|_{\rm HS}^2+(2+18\beta)A_j .                   \tag{6}
$$
Indeed condition on the other spacetime links and integrate the weighted Bochner identity as in [CR58 §3](critic58.md). For each component the integrated generator square is the integrated Hessian square plus the Ricci and negative log density Hessian on its gradient. Ricci is two. Each spatial face costs at most $\beta$ times the square of the sum of the four tangent lengths by twice differentiating the quaternion product along geodesics. Four spatial incidences give $16\beta$. Each of the two temporal faces per link has only one selected link, giving $2\beta$. There is no shared face between the two rows. This direct conditional calculation needs no convexity of their marginal.

We get the physical upper, with $\operatorname{atanh}1=\infty$ and a trivial conclusion when $V_n=0$,
$$
 \boxed{\quad\frac{G_B}{s^3}\le
 \frac{b^2}{a^2}\,18\beta
 \exp\left[-2\sum_{j=2}^{n-1}\operatorname{atanh} r_j\right].\quad}      \tag{7}
$$
In all cases $r_j\le1$ by pairing with $f_j$. The new term in (5) compared with a single directional loss uses the *other* chronological neighbor on the same circle. No independent lower on the derivatives in (6) is known. In particular an upper on the Hessian by itself does not exclude a nearly constant posterior on each of several well separated regions.

Seek an unbounded sequence of even $B$ at each fixed coupling where the lower spatial limit of $2\sum\operatorname{atanh}r_j/B$ exceeds $\gamma_\beta>0$ with $\liminf m_\beta\gamma_\beta>0$ at a separately matched inverse spacing $m_\beta\to\infty$. By (7), FR62 (5)–(6), [CR62 §1](critic62.md) and the exterior assumptions there, this would bound the entire centered lattice edge on each indicated jointly ergodic volume-first law. On a nontrivial total matched reconstruction with fixed physical time Gram convergence and strong continuity, it gives a simple vacuum there and norm factor at most $e^{-g\tau}$ for every physical increment $\tau>0$ and $g=\liminf m_\beta\gamma_\beta$ finite, including after any previous wait. Apply the bound at the cutoffs, take the fixed-time limits and extend by density. This neither constructs such a limit nor identifies distinct phases.

## 4. Cost of independent histories

Use exact Haar, real operations, exponentials and uniforms as primitives. A history with **any** prescribed subset of links fixed costs at most
$$
 {\cal C}=C B s^3\exp\{C\beta s^2\min(s,B)[1+\log_+(B/s)]\}             \tag{8}
$$
in expected operations, $\log_+ x=\max(0,\log x)$. Split the box of base vertices along its longest side into nearly equal intervals. Keep the four outgoing links at each vertex together. Assign each plaquette to the first split separating its base vertices, retaining wrap faces. Generate the two child histories independently with just their assigned factors and descendants, then accept with the product of the shifted weights assigned at this split. On rejection regenerate **both** children. The leaf uses independent Haar on its free links. Induction gives exactly the required conditional law, using pins as constants.

At most $C$ times perpendicular area faces cross one split since every crossing base lies within unit distance of a cut or wrap. The mean number of trials is at most exponential in $2\beta$ times this count. This multiplies the expected work of a trial since reaching it depends only on previous trials. Sum the work of each vertex, split and face with the product of these bounds on its ancestral path. While a longer temporal side exceeds $s$ there are $O(1+\log_+(B/s))$ levels of area $s^3$. Once the maximum side $h$ is at most $s$, each area is at most $h^2\min(B,h)$. When time is the maximum this follows from $B\ge h$. Every four splits reduce a maximum $h\ge2$ to at most $\lceil h/2\rceil$. Summing the areas and counting the $O(Bs^3)$ original terms proves (8). References to subboxes and a preassigned array of links suffice without copying whole subtrees.

* For $V_j$, choose $i$ and one outer history. Draw one fresh completion at $(D,Z_j)$ and another independently at $D$, with forces $L_+,L_-$. Then $L\cdot(L_+-L_-)$ has the required mean by nested projection, magnitude at most $72\beta^2$ and mean work at most $3{\cal C}$. For example replacing $L_+$ by the original $L$ adds the conditional variance given $(D,Z_j)$.
* For $W$, draw the prefix and opposite row from one outer history, and independent Haar $v$. Form the difference of two $H(c,v)$ from fresh completions at $(A,Y)$ and at $A$. Multiply by an independent repeat of the difference conditional on the same displayed variables and $v$. To avoid a Bessel oracle replace each $H$ by $e^{\beta(c\cdot v-|c|)}$ times the first success index of independent Haar proposals $z$ accepted with $e^{\beta(c\cdot z-|c|)}$. Success probability is at least $e^{-6\beta}$ by Jensen. Thus the estimate is unbiased with second moment at most $64e^{24\beta}$ and mean work at most $5{\cal C}+C e^{6\beta}$. Sharing a success index across the two differences need not be unbiased.
* For gradient fields in (5), at fixed $(D,Z_j)$ write $\langle\cdot\rangle$ for a completion average. For $j\ge2$, $L$ has no explicit dependence on these rows. For one frame direction $D_\ell$,
$$
 D_\ell f_j=\operatorname{Cov}(L,S_\ell),\qquad
 D_\ell^2 f_j=\operatorname{Cov}(L,S_\ell^2+D_\ell S_\ell)
                         -2 D_\ell f_j\langle S_\ell\rangle .
$$
Differentiate the positive conditional density to get both identities. Each covariance uses $\langle(L-L')b\rangle$ with two independent completions and $b$ on the first. Use a third for the last scalar factor. Here $|S_\ell|,|D_\ell S_\ell|\le6\beta$. The gradient sample has norm at most $72\beta^2$, and the second derivative plus the **outer** $S_\ell D_\ell f_j$ has a sample of norm at most $72\beta^2+1728\beta^3$. For $A_j$ square by dotting independent gradient draws on one uniform direction and multiply by $6N$. For $C_j$ dot the two independent generator samples on independent uniform directions given the outer history and multiply by $(6N)^2$. The frame curves are geodesics. The mean cost per such replication is at most $7{\cal C}$.

For any one of these means with second moment bound $M_2$, independent repetitions numbering $\lceil M_2/(\eta\epsilon^2)\rceil$ suffice at absolute error $\epsilon$ and failure probability $\eta$ by Chebyshev. Allocate failure probabilities across several means. Ratios in (7) need one-sided bounds with the appropriate denominator control. No uniform relative precision, practical sampler or finite bit complexity follows.

## 5. Controls on physical scaling

Consider, outside Wilson, a scalar cyclic Gaussian with precision diagonal $2\cosh u$, nearest entries $-1$, $u>0$. Its transfer eigenvalue ratios are $e^{-ku}$, $k\ge0$. Indeed multiplying the symmetric kernel by the ground function $e^{-x^2\sinh(u)/2}$ at the target and dividing by it at the start gives after normalization a Gaussian update with mean $e^{-u}x$ and variance $e^{-u}$. The invariant normal has variance $1/(2\sinh u)$. Reversibility, triangular action on polynomials and Hermite completeness give the ratios.

Use $L= -2\cosh(u)X_0+X_{-1}+X_1$, $D=X_0$. Put $c_j=\sinh(u)/\sinh(ju)$. The centered conditional force $f_j$ is $c_j$ times $X_{-j}+X_j$ centered given $X_0$, counting $X_n$ twice in this sum. Indeed interpolate the two bridges by the precision difference equation. Given $X_0$ the covariance for $0<a\le b<B$ is
$$
 \frac{\sinh(au)\sinh((B-b)u)}{\sinh(u)\sinh(Bu)}
$$
by substitution in the tridiagonal inverse with zero endpoints. Hence
$$
 V_j=\frac{2\sinh(u)\cosh((n-j)u)}{\cosh(nu)\sinh(ju)} .
$$
For $2\le j<n$ the two rows share no precision entry. Using the actual gradient fields gives $A_j=2c_j^2$, $C_j=4\cosh(u)c_j^2$ by the score covariance, and
$$
 r_j=\tfrac12\tanh(u)\,[\coth(ju)+\tanh((n-j)u)] .
$$
For fixed $u$, $r_j$ tends to $\tanh u$ away from both ends and is at most $(1+\tanh u)/2<1$. Thus the exponent per period in (7) tends to $u$, exactly the rate of $-\log(1-e^{-Bu})$ and $V_n$. For $u=1/B$, $r_j\le 1/(2j)+1/B$ by $\coth x\le1+1/x$. The exponent per period is $O(\log B/B)$ and the log heat is constant. This checks the loss sum, without using the compact-link comparison (2) on Gaussian variables.

For the full three-dimensional massless Bose control remove the zero oscillator. At momenta $0<|2\pi k/s|\le1/B$ there are order $(s/B)^3$ contributions bounded below by $-\log(1-e^{-1})$ when $s/B$ grows. This rules out an exponential pressure density. For $\omega=\sqrt{g^2+|p|^2}$, $0<\epsilon<g$, use $\omega\ge g-\epsilon+c_\epsilon|p|$ and geometric sums for an upper $O_\epsilon(B^{-3}e^{-(g-\epsilon)B})$ after the spatial limit, as in GA30. One extra independent two-level factor with energy tending to zero adds at most $\log 2$ to log heat yet permits a unit limiting norm ratio after any wait. Spatial density does not exclude arbitrary extra sectors.

## 6. Sources and decision

Reused [the code calculation](reading-openai.md), [TT62 §§6–7](tensor62.md), [CI62](circle62.md) and the row variance comparisons of CR58. I inspected these primary passages of the OpenAI preprints at [d8a83e95](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints). They motivated tests on a common distribution and the following checks of what survives conditioning. All Wilson comparisons above are derived directly or use the named Wilson inputs.

* [Euclidean geometry, curvature.tex 95–162](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L95-L162). Norm rigidity compares both shifted crossing costs in one realization. A strict dual inequality would let one choose a shift and then a displacement saving linearly on both sides before increasing the power. Equation (5) requires both scores to be paired on a single law.
* [Arithmetic tensor geometry, Gaussian cut formula and segment extrusion, 6991–7178](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7178). The extrusion lower chains independent uniform words, takes successive differences by a bijection, triangularizes translations and cancels character factors. For nonuniform weights even two binary words with bias $p$ have conditional difference probabilities $p,1-p$ depending on the first word. Thus the independent variation used there cannot be presumed at a Wilson prefix.
* [Adelic comparison, Theorem A.1 and ideal lower bounds, 368–459](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L368-L459) and [14603–14695](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14603-L14695). The weighted total of local comparison gaps costs global height. The ideal shear proof preserves entropy after revealing external labels by bounding a kernel via the integral determinant. A determinant bound alone would not control a weighted posterior. Here the two-sided price uses (1) and the actual six staples.
* [Simultaneous comparison, proof of Theorem 1.3, 683–818](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L683-L818). The proof takes compatible restrictions, passes each finite prime sum before using nonnegativity, then dilates one sample for all scales. Here the order and the observed marks stay fixed through every row comparison. Neither an adelic height nor an identification of field limits is available for arbitrary Wilson weights.
* [Dedekind zeta application, activation for powers, 5813–6053](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5813-L6053). The sector bound charges choices of rare positions by a Vandermonde bound on the product of binomials. At a differentiability point a common intercept change on the same chosen sector identifies the sum of derivative shares, avoiding differentiation through the limit. Here the link index is independent and all score derivatives precede the spatial limit. No number-theoretic conclusion enters.

Searches of the default branch and open PRs used “Wilson Holevo”, “Wilson staple information” and “Wilson conditional erasure”. The last returned an unrelated records/Born PR. Literature screening included Holevo information, thermal transfer and Wilson pressure. No priority inference.

**Decision.** Use (4) at fixed coupling or test (7) using the displayed derivatives on one circle. In particular a physical lower on the average of the two-sided losses would suffice. The oscillator rules out replacing this by a merely positive loss at each finite size. Retain CI62 for a direct equality at the pressure itself. No required Wilson lower on the losses, nontrivial matching or continuum gap is established.

**Replay.** Run [tensor63.py](tensor63.py) with Python 3. [Output](TENSOR63.txt) compares a nonproduct two-letter transfer, a single spherical link with two opposite staple directions, and cyclic Gaussian precision inverses. Conditional probabilities and the small Gaussian inversions use rational arithmetic. Logarithms, spherical quadrature and the scaling examples use floating point without certified errors. These are algebra checks and control models.

## 7. Applying the recovered estimate to the sparse interval

19 December 2026 UTC. For the exact $4d$ experiment of [SE97a §1](signed97a.md), give each link a uniform priority. For a target with priority $q$ let $D$ contain its flag pattern, its earlier readings and its own value. For the two rows $R$ at $\pm d$ define
$$
 w(q)=E|E(L\mid D,R)-E(L\mid D)|^2 ,
$$
averaging a uniform target and the flags as above. In the same spatial-first limits at fixed coupling,
$$
 \limsup_d\limsup_s \int_0^p w(q)\,dq
 \le C_\beta p^{14/3}\log^{5/2}(2/p),\qquad 0<p\le1/12 .
$$
Indeed apply the reverse score bound of [PE63 (1)](period63.md) with truncation $4\log(2/q)$ to the conditional densities with and without $R$ at common previous readings. Its proof only uses mixtures of single-link tilts of length at most $6\beta$, which these both are. Average first over the remote rows and previous readings. The resulting divergence is exactly the raw-edge $g$ of SE97a, bounded in the upper limits by its (2). The force is bounded by $6\beta$, so bounded reverse Fatou and integration give the claim. There is no free second copy of the force difference. The two-sided conditional means in this formula can be estimated by the same independent histories as in §4. This removes the start of the random-priority score at arbitrarily small cost. It leaves the interval away from zero and its required late-time rate uncontrolled.
