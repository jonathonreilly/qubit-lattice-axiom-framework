# CA304. Resolving a conditional Wilson angle without an inverse prior

30 December 2026 UTC. Working argument for [RC304](reveal304.md), [controls](channels304.py). No independent verification. This is an estimate on the normalized local operators at **arbitrary** histories. It does not give a global bound on the sum of the angles.

## 1. Common two-link operator

Use RC304 §1, including the stationary isotropic pure four-dimensional SU(2) Wilson law and the actual Perron divisor. Fix any $b\ge2$, two prefixes, and their next links. Use the continuous conditional Wilson integrals even at prescribed values of the links. Write $p(x,y)$ for the joint conditional density against product probability Haar, $p_X,p_Y$ for its marginals, and
$$
 a(x|y)=p(x,y)/p_Y(y),\quad b'(y|x)=p(x,y)/p_X(x),\qquad
 D(x,y)=\sqrt{a(x|y)b'(y|x)} .
$$
Multiplying the two conditional $L^2$ spaces by the square roots of their **own** marginal densities gives the Haar operator $D$. Its first singular pair consists of the two square roots, at value one. Its second singular value is $c_{ij}$, denoted by $c$ here.

Set $B=C(1+\beta)^{3/2}$ with an absolute constant large enough. Then
$$
   \boxed{\quad a,b',D\le B,\qquad
     1+\sum_{k\ge2}\sigma_k(D)^2=\|D\|_{\rm HS}^2\le B .\quad}        \tag{1}
$$
Indeed a single link conditioned on the rest has density
$$
             L_U(x)=\frac{e^{\beta x\cdot U}}
                        {\int e^{\beta z\cdot U} dz},\qquad |U|\le6
$$
for the six-staple sum $U$. Integrate the denominator on a ball of radius $(1+\beta)^{-1/2}$ at a maximizing unit quaternion. The exponent drops by at most three there, and the ball has Haar mass at least $c_0(1+\beta)^{-3/2}$. Mixing proves the density bounds. Integrate $D^2=a b'$ using just one supremum. Small conditional priors can make $p/(p_Xp_Y)$ much larger. The calculation uses a different measure and keeps both factors.

Consequently for the centered part $D_0=D-\sqrt{p_X}\otimes\sqrt{p_Y}$,
$$
 c^{2j}\le \operatorname{Tr}(D_0^*D_0)^j\le B c^{2j-2}\qquad (j\ge2).
$$
A cyclic power needs $2j$ kernels on one common history. At $c\ge\tau>0$ a relative factor $1+\delta$ on the $2j$-th root costs at most $\max(2,\lceil\log(B/\tau^2)/(2\log(1+\delta))\rceil)$ powers. Taking an uncentered tensor product instead leaves the largest centered singular value equal to $c$ for every number of independent copies, by taking the slow direction on just one copy. Forcing every coordinate into its centered subspace gives $c^j$ and loses that witness.

## 2. Simultaneous approximation of all singular values

For $0<\epsilon<1/4$ put $d=\lceil C_1(1+\beta)\log((2+\beta)/\epsilon)\rceil$. There are positive Haar quadrature weights $w_h$ summing to one at $N=O(d^3)$ nodes $z_h$, independent of the side, lag, prefixes and both marginal laws, for which
$$
   \boxed{\quad
    \sup_k |\sigma_k(D)-\sigma_k(Q)|\le\epsilon,\qquad
     Q_{hl}=\sqrt{w_hw_l}\,D(z_h,z_l).\quad}                         \tag{2}
$$
Extend the finite list by zeros. The same nodes integrate either conditional density as a function of its predicted link with absolute error at most $\epsilon$, uniformly in the other argument.

Write a unit quaternion in the usual three spherical angles with ranges $[0,\pi],[0,\pi],[0,2\pi]$. Their Haar weight is proportional to $\sin^2 t_1\sin t_2$. For example the first two quaternion coordinates are $\cos t_1,\sin t_1\cos t_2$, the last two are $\sin t_1\sin t_2(\cos t_3,\sin t_3)$. Extend the map periodically to all real angles and holomorphically to complex arguments. In a strip of imaginary widths $\eta=c_1/(1+\beta)$ the quaternion displacement from the point at the real parts is at most $C\eta$. Before normalizing, $p$ is a positive mixture of the exponentials in RC304 §3. Each complexified integrand divided by its value at the real parts differs from one by at most $1/4$ when $c_1$ is small, by bounded staples. The same holds after integration and for the two marginals separately. Thus $p/\sqrt{p_Xp_Y}$, using separate principal roots, is holomorphic there with modulus at most $2B$, including where either real marginal is extremely small. This also gives a $2B$ bound for $a,b'$.

Shift each periodic contour by $\eta/2$ in the favorable direction. The absolute Fourier coefficients are bounded by $2B e^{-\eta|k|_1/2}$, hence truncation to $|k|_\infty\le d$ costs at most $C B\eta^{-6}e^{-\eta d/2}$ uniformly for each kernel. Choose $C_1$ to make this at most $\epsilon/2$. This is the contour step of Bernstein approximation, compare Lloyd N. Trefethen, [*Approximation Theory and Approximation Practice*, Theorem 8.1 and proof](https://people.math.ethz.ch/~hiptmair/Seminars/RAP_22/TRE13.pdf#page=56), applied directly to periodic coordinates.

Use positive quadrature exact on products of a degree-$d$ Fourier mode and a conjugate mode in three variables. For each angle its vector of real sine and cosine moments through $2d$ lies in the convex hull of the evaluation vectors. Indeed approximate by finite sums, eliminating affine dependences by varying the weights until one vanishes, leaving at most $4d+1$ vectors. Compactness then gives the exact formula. Multiply the three rules. Evaluation with square-root weights is therefore isometric on the truncated spaces. The truncated kernel has the same singular list on the continuum and grid, by this isometry on both legs. Each truncation costs at most $\epsilon/2$ in Hilbert–Schmidt norm since both measures are probabilities. Singular value min-max gives (2). The integral assertion follows from the same uniform approximation.

## 3. Cost with independent pinned samples

Assume **exact independent conditional Wilson samples** and evaluation of each one-link normalizer. Given each $Y=z_l$ and the prefixes, make $J$ independent draws of the first link's staples $U$ from the true marginal with the first link integrated, equivalently by discarding that link after a full draw. Estimate every $a(z_h|z_l)$ from that list by the mean of $L_U(z_h)$. Reverse the roles with a second set of lists independent of the first. Use the same geometric mean in $Q$ for $\widehat Q$. Then
$$
                  E\|\widehat Q-Q\|_{\rm HS}^2\le 8B/J .            \tag{3}
$$
Indeed at each entry $E\widehat a=a$ and $E(\sqrt{\widehat a}-\sqrt a)^2\le\operatorname{Var}(\widehat a)/a\le B/J$. Use $\widehat b'$ in the first term of the two-term square-root product difference and $a$ in the second. By independence the expected squared difference before the quadrature weights is bounded by $2B(b'+a)/J$. Sum using the conditional integral bounds of (2). There is no independence requirement between different entries made from one list.

Take $J=\lceil64 B/\epsilon^2\rceil$ for failure probability at most $1/8$ at tolerance $2\epsilon$ on the second singular value, by (2)–(3). Repeat independently and take the median over an odd $k$ batches. The probability of at least half failing is at most $2^k8^{-k/2}$. Thus the sample count for failure at most $\zeta<1/2$ is
$$
        2NJk=O\left((1+\beta)^{9/2}\log^3((2+\beta)/\epsilon)
                            \epsilon^{-2}\log(1/\zeta)\right).       \tag{4}
$$
This is a per-history count of pinned Wilson draws. There are $O(N^2 J k)$ one-link density evaluations and $k$ matrix problems. Neither sampling at a pin nor exact real arithmetic comes free. Rejection from unconditioned Wilson histories is not the stated sampling hypothesis.

For the $n^2$ crossings of **one** actual row pair, take $\zeta=\xi/n^2$ and $2\epsilon=\delta$. The union bound needs no independence between histories. For example, mark a diagonal when a clipped estimate exceeds $a_d+\delta$. With probability $1-\xi$ or greater, the marked set contains the true violations of $a_d+2\delta$ and is contained in the true violations of $a_d$. Clip thresholds at one. In the RC304 target all $a_d\le\sqrt3/2$, so the additional angle sum costs $O(n\delta)$ for small $\delta$. The expected number of true violations at enlarged thresholds is bounded by the expected number of marked diagonals plus $(2n-1)\xi$. This works even at a prescribed entire starting row, since the inner samples are drawn from the **prefix** laws afresh. It neither computes the supremum in RC304 (2) nor estimates an arbitrarily small probability to relative accuracy. In particular $\delta=o(1/n)$ and $\xi=o(1/n)$ suffice for vanishing additive expenses at the stated target. The history count remains large.

## 4. Two uses of replication that fail

A rare binary label of prior $p$ with interval transition $r I+(1-r)\Pi$ has
$$
 D=\begin{pmatrix}
 1-(1-r)p &(1-r)\sqrt{p(1-p)}\\
 (1-r)\sqrt{p(1-p)}&r+(1-r)p
 \end{pmatrix}.
$$
Here the reference is counting measure. The two singular values are exactly $1,r$. With $J$ **unconditional** samples of the two ends the chance of seeing the rare label is at most $2Jp$. Distinguishing two fixed separated values of $r$ with small failure uniformly as $Jp\to0$ is impossible since both experiments then give the identical constant record with high probability. With draws at either prescribed label the conditional probabilities are ordinary Bernoulli means. The earlier estimate exploits precisely this change of experiment. Also, crossing two independent draws at the same current pin and multiplying their responses gives the product of their conditional means. Reusing one draw for two factors adds its conditional variance for equal tests. Cauchy permits bounds on shared draws but does not grant the product identity.

For a second test take the profile of [the separate December reading](reading-alpoge.md),
$$
 \Phi(x)=\int_0^1\!\!\int_0^1(1-uvx)_+^3\,du\,dv,\qquad
                       x=j^2(1-c^2).
$$
It is $3/4$-Lipschitz by integration. On replacing $c$ by its clipped estimate the error is at most $(3/2)j^2|\widehat c-c|$. Thus the bound (4) at fixed tolerance in this profile costs order $j^4$ up to logarithms at fixed coupling, with no optimality claim. For a gapped sign with fixed physical interval ratio below one the profile tends to zero as $j\to\infty$. It does so also for a collapsing sign at $c=\sqrt{1-1/j}$ by dominated convergence. In contrast (2) still returns the actual ratio to the stated additive error. In the massless control $c=e^{-2\pi b/s}$, $b/m$ fixed and $s/m\to\infty$, no angle bound strictly below $\pi/2$ survives on that diagonal without an exception. Increasing the depth of the profile does not replace testing a fixed interval.

## 5. Source comparison and decision

Continued [the OpenAI record](reading-openai.md), [the separate Alpöge record](reading-alpoge.md) and [RC303](sources303.md). Targeted readings only. No number-theory conclusion is used.

* OpenAI's [Euclidean introduction 55–123](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L55-L123) distinguishes one shared bit from independent edge indices under compatibility on a whole flat. The [arithmetic comparison 2031–2116](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2031-L2116) assumes a modular spectral flat for its two-error statement. The wire lemma uses $j$ repetitions of each prescribed distance to force $O(1/j)$ loss before an isometric limit. Here copying the channel at a common prefix leaves the first nontrivial norm unchanged. Restricting every copy to centered directions can manufacture loss even at $c=1-j^{-1/2}$. The cyclic contraction in §1 instead has the explicit trace price $B$.
* The [adelic comparison 446–514](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L446-L514) separates modular rank from actual loss and outlines tracing separately chosen approximants across embeddings. The [simultaneous proof 946–1020](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L946-L1020) balances opposite exterior-degree costs, then halves the off-diagonal weight by using an alternative bound in each sign after the large-size limit at each step. Our midpoint operation is the geometric mean of two conditional densities at the same pair of points. It cancels one marginal square root at each end. Equation (3) prices the two independently sampled conditionals. No divisibility, number-field height or general midpoint convexity is assumed.
* The [Dedekind application 5813–5889](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5813-L5889) accounts for placement entropy per rare occurrence, optimizing over sectors before a common limiting scale and differentiation. In (2) the same quadrature handles all directions before any comparison of levels. Sampling a rare tag only at its original frequency fails by §4. The Wilson upper must still include histories weighted by the squared signal.

Separately reopened Levent Alpöge's [original note](https://alpo.ge/remark.pdf), p. 3 footnote 4 and p. 4 items 8–10, 12, 14–16. The outline distinguishes square-root length of iterated theta lifts on totally definite unitary groups, multiplicity, norm and divisibility costs, the common Bessel period via seesaw and extra averaging across characters. The independent repeats in (4) buy confidence only.

For the later Alpöge–Anonymous–Claude project consulted the [December distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Sutherland check record](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). The Lean readings used the **unofficial Deicyde mirror** without archive comparison or replay. [M40988 1–end](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L1-L34) defines the fourth-power cutoff integrand and primitive giving §4 after division by $4x$, directly by integrating in $u$. [M62381 70–123](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L70-L123) squeezes the displaced second scale after square-root rounding and uses the bounds on Frobenius shares. [M71675 46–100](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M71675.lean#L46-L100) specifies additional size, independence and modular approximation requirements. None supplies the conditional samples.

**Decision.** Use (2) on high-angle prefixes before paying for the full interpolation in RC304 (5). At logarithmic running and $s\asymp m$, tolerance $s^{-4}$ gives only $O(\log^6 m)$ nodes per link, although (4) and the history count are still expensive. Bound the second singular value matrix by cancellation of its centered entries on all but the paid diagonals. No uniform interval loss, unselected vacuum or total match follows from reducing local dimensions. Main and open-PR searches for Wilson maximal correlation angular quadrature and Wilson paired conditional singular gave no matching result in the returned material.
