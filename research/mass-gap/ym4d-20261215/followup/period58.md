# PE58. Reduced Gaussian precision with a sparse extra record

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-period58. Exploratory work at [6e6dd664](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/6e6dd664ad162468ef556686133a095fddcb885f) with PE57 as a pending input. [PE56](period56.md) · [PE57](period57.md) · [BS56](bounded56.md) · [WA56](wallalt56.md) · [RC55](rare55.md). No framework or empirical input.

## 1. What changes in the Wilson upper

Consider ordinary pure isotropic four-dimensional Wilson SU(2) with Haar probability and $H_p=1-\frac12\operatorname{ReTr} U_p$, weight $e^{-\beta\sum H_p}$. Let $T$ be the symmetric transfer with temporal integrations and spatial half weights, $R=T/\|T\|$, $Z_j=\operatorname{Tr}T^j$. Take $\beta\ge 2$, even period $M\ge1024$, spatial side $n=4M$. The two separate records use the closed slabs on $[0,L]$ and $[M/2,M/2+L]$, $4\le L\le M/2-2$. Each slab includes **all** its spatial and internal temporal links, $r=(4L+3)n^3$ in number. Put $m=(10L+6)n^3$, counting links and closed faces. All expectations use the true thermal law at $M$.

Write $X,Y$ for the link arrays in the two slabs, using four real quaternion coordinates per link. Generate two independent Gaussian channels given the path, at the same precision $1\le S\le\beta$. The first observation is $D=S X+\sqrt S G$ with $G$ standard Gaussian. Write $E$ for the other. Each side also reports a finite word $W$ or $V$ computed from that side's input, observation and fresh local coins. Define
$$
 \begin{aligned}
 p&=\min\{1,C\exp(c_V/6-cS^2/\beta)\},\quad
 c_V=62+6\log\beta/(Mn^3),\\
 \omega&=C\beta n^3\exp[-c(L-2)\sqrt{S/\beta}],\quad
 \varepsilon=1/(\beta^2 m).
 \end{aligned}                                                       \tag{1}
$$
Here and below absolute $C,c>0$ may increase and decrease respectively. The expected number of failures forming each word is at most $mp$. Its entropy is at most $Cmp\log(e/(p\varepsilon))$. The following bounds use one period.
$$
 \boxed{\begin{aligned}
 \log\operatorname{Tr}R^M
 &\le \omega+C/\beta+I(D,W\,;\,E,V)\\
 &\le \omega+C/\beta+I(D;E)+Cmp\log(e/(p\varepsilon)),\\
 1-e^{2\omega}Z_{2M}/Z_M^2
 &\le \mathcal D(D,W\,;\,E,V)+C/\beta^2 .
 \end{aligned}}                                                       \tag{2}
$$
Here $\mathcal D$ is the mean square of the posterior sign for swapping the two whole second records of two independent thermal circles as in BS56 (1). The first information line and the sign inequality **retain** every sparse word.

For example, take $\log n=O(\beta)$, $S=A\sqrt{\beta\log\beta}$, $L=\lceil B\sqrt{\beta/S}\log(\beta n)\rceil$ with sufficiently large fixed $A,B$, provided $L\le M/2-2$. One can achieve $p\le\beta^{-20}$ and $\omega=o(1)$, with expected supplementary word entropy $o(n^3)$. The Gaussian precision is $o(\beta)$, with all holonomies present. The thicker record costs $r$ inputs per side, and $LS$ can **exceed** $\beta$. For $n$ exponential in $\beta$ the entropy upper for deleting the words is too large on the required absolute scale. For $n$ polynomial in $\beta$ one can make the deletion price $o(1)$ by increasing $A$ according to that polynomial. These are finite comparison regimes, with no identification as a matched trajectory.

## 2. Positive labels and curvature

We give the construction first with exact real values at disclosed links. Put $\delta=S/\beta$. For link $e$ with observation $d_e$ let $q_e=d_e/|d_e|$ for $d_e\ne0$ and choose any fixed unit value at zero. Use local coordinates $x_e=q_e\exp A_e$ with principal logarithm. A link passes if
$$
       S/2\le |d_e|\le 2S,\qquad
        A_e\in[-u\sqrt\delta,u\sqrt\delta]^3 .
$$
At a logarithm cut it fails. Here $u$ is a small absolute constant. For a face let $F(A)=U_p(A)-1$ as a real quaternion, $J=F'(0)$ and $B(A)=F(0)+JA_p$ on its four links. The face fails if any incident link fails or $|F(0)|>\sqrt\delta$. Otherwise it passes with probability
$$
   g_p=\exp\{-\beta K \delta^{-1}|A_p|^2 (|B(A)|-v\delta)_+^2\} ,        \tag{3}
$$
independently between eligible faces given the inputs and Gaussian fields. Choose $K$ sufficiently large, $v>0$ sufficiently small and then $u>0$ sufficiently small. Report the link and face failure masks and **all** links in a failed object, once each. A failed link can force neighboring face failures, with no recursive rule for a disclosed passing link.

Here is the reason for the random factor. On a passing chart $F=B+O(|A_p|^2)$ and $F'=J+O(|A_p|)$ by uniform bounds on derivatives of four unit quaternion products. Write $h=(|B|-v\delta)_+$. For any variation $a$ supported on those coordinates,
$$
 \begin{aligned}
 \partial_a^2 H_p
   &\ge \tfrac12|Ja|^2-C(|A_p|^2+v\delta+h)|a|^2,\\
 \partial_a^2(|A_p|^2 h^2)
   &\ge h^2 |a|^2-C |A_p|^2 |Ja|^2 .
 \end{aligned}                                                       \tag{4}
$$
The first inequality differentiates $|F|^2/2$. For the second, $h^2$ is convex with directional derivative bounded by $2h|Ja|$. Absorb the cross term into one of the two copies of $h^2 |a|^2$. All bounds are weak Hessian bounds, with Lipschitz first derivatives. Thus the negative part of the total curvature per passing face, counting (3), costs at most $C\beta\delta(u^2+v+1/K)|a|^2$. Indeed $Ch\le K h^2/\delta+C'/K\cdot\delta$, and $CKu^2$ is small. The same bound holds if the Wilson face has half weight. The full face Hessian has norm $O(\beta)$ because $h,|A_p|=O(\sqrt\delta)$, and the face derivative is $O(\beta)$.

Fix the labels including all disclosed values. All factors from failed objects depend only on these fixed values. The remaining conditions on hidden links are a product of rectangles, because every incident face of a hidden link passed, (3) is strictly positive on these rectangles and the center test is fixed. Passing disclosed links satisfy the same chart constraints. All claims are on feasible labels. Gaussian likelihood contributes $-|d_e|\cos |A_e|$ to the negative log density, with Hessian at least $S I/4$ on this small rectangle. The negative log Haar Jacobian $-2\log(\sin |A_e|/|A_e|)$ is convex there. Each link occurs in at most six faces. After fixing any remaining hidden spatial end variables, the negative log integrand $U$ of the free slab variables therefore satisfies
$$
           cS I\le U''\le C\beta I .                                 \tag{5}
$$
The upper bound holds also for derivatives involving undisclosed end variables. Mixed derivatives connect at most adjacent times, grouping each internal temporal link at its initial time. With no free coordinates the covariance below is zero. Fixing spacetime gauges or an exceptional thermal conditioning is unnecessary.

For the failure price, $|G_e|\le c_1 u\sqrt{S\delta}$ forces a link pass by normalization in the sphere chart. Its complement costs $C e^{-cS^2/\beta}$ by four independent normal tails. On the four link passes, if $|F(A)|\le v\delta/2$ then $|F(0)|\le\sqrt\delta$ and $h=0$ provided $Cu^2\le v/2$ and $u,v$ are sufficiently small. This ensures pass with certainty. By the single-face bound of RC55 §3,
$E\exp(\beta H_p/12)\le e^{c_V/6}$,
the contrary face event costs at most $\exp(c_V/6-cS^2/\beta)$. This proves the expected failure count in (1) by a union bound per object. No independence of the Wilson faces has been used. Summing the likelihoods of all labels restores exactly the original Wilson measure.

## 3. End comparison and finite words

For fixed exact labels let $K_0(x,y)$ be the slab integral between its two undisclosed spatial end arrays. Disclosed pins are inserted directly. Include the usual end half weights. We claim
$$
 \left|\log\frac{K_0(x,y)K_0(x',y')}{K_0(x,y')K_0(x',y)}\right|
 \le \omega                                                           \tag{6}
$$
for all allowed pins. The endpoint domains do not depend on each other. The covariance argument of WA56 §4 applies with different weights. Give a coordinate at time $i$ the weight $D_i=e^{\lambda i}$, $\lambda=c_2\sqrt{S/\beta}$. In the symmetric part of $D U'' D^{-1}$ the change costs $C\beta(\cosh\lambda-1)$ by (5) and the block range, hence the result is at least $cS I$ for small $c_2$. Consequently
$$
 |\operatorname{Cov}(f,g)|\le (C/S)\|D\nabla f\|_2\|D^{-1}\nabla g\|_2 .
$$
Indeed solve $\mathcal L z=f-E f$ for the weighted Neumann Laplacian $\mathcal L=-\Delta+\nabla U\cdot\nabla$. Testing against $\sum_i D_i^2(-\partial_{ii}+U_i\partial_i)z$ and integrating twice gives a nonnegative sum of squared second derivatives plus the weighted Hessian form on $D\nabla z$. Rectangular boundaries remove the face terms. As in WA56, positive bounded density at fixed labels gives a weak solution modulo constants, the Neumann Laplacian right side is in $L^2$, and product cosine truncations justify the identity through second derivatives. Cauchy and pairing with $g$ give the bound.

Interpolate both pairs of pins linearly in their rectangles. The mixed derivative of the log integral is a covariance of the two end scores since there is no direct mixed term. The scores have gradients in the free variables of norm at most $C\beta\sqrt{\delta n^3}$ by (5) with the diameter of the pins. The supports are within one step of the respective ends. Integrating the covariance inequality yields $C\beta^2\delta n^3 S^{-1} e^{-\lambda(L-2)}$, giving (6).

The hypotheses of the cyclic argument BS56 §2 now hold with one kernel per slab, both log costs $\omega$, and zero failures of the comparison itself. Use the disjoint union of the label reference spaces over masks, Gaussian reference for the fields and Haar for disclosed coordinates. In the cyclic integral each occurrence of the same record uses separate free integrations. Switching its two outgoing ends has relative cost at most $e^\omega$. The two resulting long circuits integrate to $Z_{kM}$ each after Cauchy at order $k$, since each slab labeling is normalized given its raw links. Thus for $Q$ the entrywise square root of the exact joint density,
$$
 \operatorname{Tr}(QQ^*)^k\le e^{k\omega} Z_{kM}/Z_M^k\quad(k\ge2).
$$
Take $k=2$ for the sign test. Take $k$th roots and $k\to\infty$ at fixed cutoff for the norm test, using $\|Q\|\ge e^{-I/2}$ by testing square roots of the marginal densities and Jensen. These give (2) with exact labels and no quantization charges.

To make a finite word, keep the masks and report only the grid cell of each disclosed link using a fixed partition of $S^3$ of chord diameter at most $\varepsilon$ and at most $(C/\varepsilon)^4$ cells, for example from ambient cubes. At most four links are disclosed per failure. Entropy subadditivity, the binary entropy bound and the expected count prove the stated word cost, using a constant bound per mask bit if $p>1/2$.

At fixed Gaussian fields the likelihood ratio of the exact joint law to its two marginal laws has log oscillation at most $C\beta m\varepsilon$ in each product of such cells with masks fixed. To see this, factor out **before comparison** every purely local term depending only on disclosed values, the fields and masks. In particular the failed-face likelihoods, which can approach zero, and arbitrarily large Gaussian fields at failed links cancel in the ratio. All compatible disclosed values give the same domains for the hidden integrations. The remaining terms involving a disclosed value are Wilson faces and passing factors (3) on charts. Their log variation is at most $C\beta\varepsilon$ per incident factor by (4), the derivative bound and uniform local Lipschitz continuity of the logarithm chart. Outside the slab only ordinary Wilson factors occur. Apply this pointwise comparison inside each positive joint or marginal integral. This proves the oscillation assertion on common support. The coarse likelihood ratio is the fine one averaged under the reference product given the coarse records, so the lost information is at most $C\beta m\varepsilon$. In the two assignments the four marginal densities cancel. The log odds vary by at most $C\beta m\varepsilon$ on the displayed fiber. Since the posterior sign is the hyperbolic tangent of half the log odds, its projection to the finite words loses at most $C(\beta m\varepsilon)^2$ in mean square. The entropy chain rule and the chosen mesh give (2).

## 4. The outstanding response and the replica costs

Let $D_s=sX+\sqrt s G$ and $E_t=tY+\sqrt t G'$ with independent noises. Write
$$
 J=\frac12\int_0^S\int_0^S \mathbb E\|\operatorname{Cov}(X,Y\mid D_s,E_t)\|_F^2\,ds\,dt .
                                                                    \tag{7}
$$
PE57 (3) gives $J=I(D;E)$ exactly. A sharper charge for the sparse words in (2) is
$$
 \begin{aligned}
 I(D,W\,;\,E,V)-J={}&
 \tfrac12\int_0^S \mathbb E|\mathbb E[Y\mid D,W,E_t]-\mathbb E[Y\mid D,E_t]|^2dt\\
 &+\tfrac12\int_0^S \mathbb E|\mathbb E[X\mid E,V,D_s]-\mathbb E[X\mid E,D_s]|^2ds\\
 &+I(W;V\mid D,E).
 \end{aligned}                                                       \tag{8}
$$
This follows by expanding mutual information and differentiating the channels on the opposite side one at a time as in PE56 §1. The word stays paired with its **final** local field. Conditioning on a word made using the noise in the channel being differentiated would invalidate that calculation. The last term is a finite conditional comparison with the Gaussian fields common to both inputs. It cannot be dropped for being rare. For example reveal a shared uniform bit at one common uniformly chosen location among $m$. Each site is used with probability $1/m$, yet at least $\log2$ is retained.

For (7), given the two fields take four independent whole posterior draws. Dot the two $X$ differences on disjoint pairs, and multiply by the dot product of the corresponding two $Y$ differences. Divide by eight including the half in (7). Its conditional expectation is the integrand. Uniform independent $s,t$ give absolute score at most $2r^2 S^2$ after the area multiplier. The two squared differences of means in (8) each use two independent pairs of posterior draws at the respective conditioning levels, at fixed outer data, and uniform precision. Each score after its half and length multiplier is bounded by $2r S$. This leaves the last conditional information. A separate bounded test avoids estimating it.

Specifically replace a word by an overflow symbol when its failure count exceeds $k=\lceil m\sqrt p\rceil$. Retain the Gaussian fields. Write $\mathcal D_k$ for the sign score on these displays. Conditional variance bounds the additional loss by the probability of any overflow in the four words, at most $4\sqrt p$. Hence
$$
       1-e^{2\omega} Z_{2M}/Z_M^2
          \le\mathcal D_k+4\sqrt p+C/\beta^2 .                       \tag{9}
$$
The original sign times one independent posterior sign on the same coarsened display has expectation $\mathcal D_k$ and absolute value one. Copying the hidden completion would give one even at independence. For any score bound $b$, $\lceil b^2/(\eta\rho^2)\rceil$ independent trials suffice by Chebyshev at additive tolerance $\rho$ and failure probability $\eta$. These are exact-draw costs.

Here is a finite implementation price in the unit real, normal, uniform and Haar draw convention of PE57. For (9) the alphabet per slab has size at most
$$
      H=1+\sum_{i=0}^{k}\binom mi (C/\varepsilon)^{16 i}.
$$
Given just the displayed Gaussian fields, sample the sign and the paired paths jointly using PE57 §3. The observation potentials here are only unary. Cut at one unobserved crossing in each gap. Propose a fair wiring and four independent open paths in displayed order, then restore the four seams with the tree proposal. Both wirings have identical products of open normalizers. A unary Haar tilt in the proposal absorbs all field magnitudes. Bisecting the spatial sides twice before all coordinates gives a descending charge below $(13/2)n^3$ faces, by $18M(n^2+n^2/4)+24(27/19)M^3$. At a node redraw all children until the crossing faces accept, with each modified Wilson weight in $[e^{-2\beta},1]$. This gives expected work $O(Mn^3)e^{13\beta n^3}$ per open path. The four restored crossings cost at most $e^{8\beta(2n^3+1)}$ attempts by [SC56 §1](cost56.md), since tree integrals use the same normalizer for each tilted temporal link. The joint Gaussian-only draw therefore costs at most $O(Mn^3)e^{30\beta n^3}$ in expectation, uniformly in the fields.

Generate the four words and reject unless they match the displayed coarsened words. At fixed Gaussian fields average the inverse success probabilities over the **actual conditional word law**. Their mean is at most $H^4$ by cancellation of each positive probability against its own reciprocal. Restart independently after failure. Expected total work per trial including outer draws is thus $O(Mn^3)e^{30\beta n^3} H^4$. This argument permits dependence of a proposal's cost on its output by restarting with fresh randomness. In the example after (2), $\log H\le Ck\log(e m/(k\varepsilon))=o(\beta n^3)$. This remains a very large cost. The one-circle redraws for (7) use no word rejection, and those for the first two terms of (8) with untruncated words can use the same argument with $k=m$ and one word.

## 5. Limits, hostile tests and the missing upper

For $aM\le D_0<\infty$ and $\beta\to\infty$ in the regime following (2), either of the strict limiting upper bounds
$$
  \limsup \mathcal D_k<2b/(1+b)^2,\qquad
  \limsup I(D,W\,;\,E,V)<\log(1+b),\qquad b=1/\sqrt{44},
$$
suffices for $\operatorname{Tr}R^{2M}-1\le1/44$ eventually by [FI56 §1](fixed56.md). For the sign implication use the purity bound in (9). For the information implication square the excited heat upper. Under [HD54](hard54.md), [PE55](period55.md) and [PB55 §5](pinned55.md), first enlarge at each fixed coupling, then use convergence of means and reflected Grams on one nontrivial total matched algebra and strong continuity. The resulting vacuum would be simple and the norm factor at physical increment $\tau>0$ would be at most $e^{-\tau(\log44-3.775)/(2D_0)}$ on its entire complement, including vectors normalized after any wait. Neither input upper nor matching is proved. The open estimate is on transmission between the two slabs at precisions **only through $S$** with the sparse costs present. For instance bound (7) plus all three terms of (8) below $\log(1+b)$, keeping the joint conditioning.

As an adverse control on any proposed comparison, an extra level with scaled energy $g\to0$ forces $Z_{2M}/Z_M^2\le(1+e^{-g})^{-1}$ from the maximal normalized weight alone. A single oscillator of frequency $1/n$ gives purity $\tanh(1/8)$ on this shape. Both force failure of the sign upper when all comparison errors vanish. Outside Wilson the complete opposite readings of a reversible bit at rare stationary mass tending to zero and half-period eigenvalue $e^{-g/2}$ have limiting score $2e^{-g}/(1+e^{-g})^2$ by the four distinct-end assignments. They pass for $g=5$ and fail for $g\downarrow0$. A stationary bounded-sign estimate alone can go to zero in either case. These controls concern the required implication, without assuming the specific chart construction for other laws.

In testing PE57 I obtained the same sign curvature. At bias $u$ let $F$ be the old posterior sign mean and $v=u/(1+uF)$. The first conditional mean shifts by $v a$, the second by $v b$. Expanding the new covariance and its squared norm with weight $1+uF$ leaves quadratic coefficient $\|K_1\|_F^2-2a^\top C b$, with the symbols of PE57 (5). The separate observation marginals are fixed only because the **whole** assignment is permuted. I found no sign or normalization counterexample there. Directly shortening its two-cut precision leaves the factor $e^{(\beta-s)P\cdot Q}$ in each crossing. Even per link the extreme log cross ratio is $4(\beta-s)$ before gauge integration. Treating that factor as a separated kernel would lose the argument. The present construction pays for a whole interval and retains the additional labels.

## 6. Sources used and limits of the analogy

Read Levent Alpöge's [November account with Claude](https://alpo.ge/remark.pdf), p. 1, p. 3 esp. footnote 4 and p. 4 items 7–10, 12, 14–16. In the proposed Stepanov analogy, a chain of lifts between definite unitary groups contributes multiplicity $m$ at a desired length of order $\sqrt X$. The note separates the level and norm costs, divisibility, a seesaw yielding a Bessel period independent of the Hecke characters, and further averaging with approximate orthogonality. It signals a barrier at $2/3$ before the extra gain. This is a sketch with express caveats. Here the common quantity is a thermal cyclic trace after all labels have been integrated. The power $k$ in §3 charges the likelihood comparison $k$ times before its root. The sparse-label price in §4 is a separate actual probability calculation.

The distinct December Alpöge–Anonymous–Claude [source distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) identify Lean 4.34.1 and Mathlib d13f23b7 and report the comparison for ExtendedRiemannHypothesisProvedB. The following source readings extend [the saved trail](reading-alpoge.md) and PE57 §5 through the **unofficial Deicyde mirror**, commit e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92, without an archive comparison or Lean replay.

* [M71675, 18–48](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M71675.lean#L18-L48), w354439, requires simultaneous metric and weighted prime-ideal bounds for the same input. In [M93714, 74–144](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M93714.lean#L74-L144), v467792 uses the joint input hypothesis to move the supports together, applies w427813 and pulls the result back using equivariance. [M95758, 28–82](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M95758.lean#L28-L82) needs disjoint coordinates and combines the next two results.
* [M22467, 37–62, 87–105, 123–178](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M22467.lean#L37-L178), w780291, chooses $G_p$ on support disjoint from the **union** of the repeated supports, proving independence from the entire joint input. Its square-sum comparison w890687 gives $\sqrt N\,\zeta$ on the sum of the targets. The same auxiliary term $r_p(G_p)$ enters the local tests of each $y_i$ and the combined $x_p$. The latter is allowed norm $3N\varrho_p$ but must land within $\varrho_p$ of $\nu.n(p)$. Independence between the different $G_p$ is not used in this step.
* [M35944, 18–103](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M35944.lean#L18-L103), w923185, invokes w858911 with $E=4N\delta$. It uses the actual bound on the norm of the sum to pay the change to $\nu$, and the separate $3N\varrho_p$ bound to price $4N\delta$ of error. The combined budget is $16N^2\delta\varrho_p$ before M95758 enlarges it. The corresponding distinction in (9) is between a uniform cost for an arbitrary pin and an averaged cost for the number of reported words. The arithmetic lemmas, their dependencies and their hypotheses have no role as Wilson premises.

For the covariance calculation compare Eric Carlen, Dario Cordero-Erausquin and Elliott Lieb, [§2](https://arxiv.org/pdf/1106.0709#page=4), and for the information Hessian Miquel Payaró and Daniel Palomar, [Theorem 5 and Corollary 2](https://arxiv.org/pdf/0903.1945#page=11). The former treats smooth densities on Euclidean space. The rectangular boundary and time weights are addressed directly above. Repository default-branch and open PR searches for “adaptive pinning” and “convexity correction” found no matches. Broader “conditional Gaussian Wilson” and “Gaussian crossing precision” searches returned PRs 10114, 10124 and 10172 in aggregate, with no matching estimate evident in the returned search material. No claim of exhaustive comparison.

[Diagnostics](period58.py) · [output](PERIOD58.txt). Run with Python 3 and NumPy. The diagnostics test one SU(2) commutator direction, sign replication, and the Gaussian length scale. For two correlated fair signs each extra word reveals the local sign with a probability depending on the final local Gaussian field. Direct information quadrature at order 64 gives about 0.07562019, versus 0.04272321 in (7) alone. Including all three terms of (8) reduces the numerical discrepancy below $10^{-12}$. These are floating tests, without a simulated matched Wilson limit.
