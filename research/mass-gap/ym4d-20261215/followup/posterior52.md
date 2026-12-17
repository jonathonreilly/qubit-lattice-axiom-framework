# PO52. Information lost on a simultaneous set of Wilson links

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, posterior52. Same-family exploratory argument using [CR52](critic52.md), [LB51](labels51.md) and [HS51](static51.md) at [the starting revision](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/87c054eaa0e1a75cc97f428f22131e521826e6b7). This pays a local part of CR52 (2) on its actual tilted law. The fraction of total information in that part remains open. The [sharpening](postsharp52.md) below removes the temporal parity condition from (2), gives an explicit exponent and extends the estimate to both actual and private entries at a weaker rate.

## 1. The loss and the conditioning

Use CR52 §1, $\tau=0$, constant mark, $\beta\ge1$. Write $V=W_1$, $W=\sqrt\beta(X_0+\widehat X)$ for the occurrence next to the actual slice $X_0$ with its private opposite slice $\widehat X$. Use fresh $U=W+G/\sqrt2$ as in CR52. Select any set $S$ of spatial links with no two on a common spatial face. For instance use one direction and one parity of the sum of the two transverse coordinates, giving six sets covering the torus.

Construct an auxiliary law as follows.

* Draw the tilted expanded path, retaining its integer slices but **discard its endpoint label** $Y$ as a prediction target. Discard the old target before any redrawing. No additional transformed target is retained when moving the seam. For this marginal one can put the symmetry projection at a single seam away from the two steps touching $X_0$, since integrating out the target gives $K_{j-1}(X_1,X_0)$ along the complementary arc. Expand that arc into raw steps and the independent compact symmetry integral at the seam, with the whole circle normalized by $B_j$. The closed path weight in Haar coordinates uses full spatial factors $M^2$ at each slice by cancellation of the Perron functions.
* Draw $V$ and $\widehat X$ by [LB51 §2](labels51.md), adjoining the extra Perron neighbor of $\widehat X$ there. Retain as $Z$ the seam variable, $V$, the other integer slices, the extra neighbor and all links of $X_0,\widehat X$ outside $S$. In version A retain also all of $\widehat X$. In version B leave both sets of selected links free.
* Given $W$ draw a **new** $Y$ with law $R(dy\mid W)$ of CR52, independently of that lift, and draw $U$ independently given $W$. Thus the marginal of $(W,Y,U)$ is exact. Write $J_S^A,J_S^B$ for $I(W;Y\mid Z)$ in the respective experiments.

With numerical constants independent of volume, projection and period,
$$
  c_j\ \ge\ \mathcal L:=I_R(W;Y\mid U)
  \ \ge\ \frac{c}{1+\beta} J_S^B .                                  \tag{1}
$$
For **even** $j\ge4$ and projection onto all gauge invariants alone,
$$
       J_S^A\le 2\mathcal L+C |S| e^{-c\beta}.                       \tag{2}
$$
Here and below constants $c,C$ can change. The additive term is paid under the actual thermal law, without a lower bound on the probability of a particular endpoint or event. At fixed physical time $t=aj$, its price multiplied by $(t/L)^3$ is $O((t/a)^3e^{-c\beta})$. It vanishes for $\beta/\log(1/a)\to\infty$. A general logarithmic schedule need not pay this estimate.

Indeed, given $Z$ the free links are independent on $S^3$, with densities proportional to $e^{b\cdot x}$. The private link uses the field in LB51. The actual one uses
$$
 b_e=\beta\Big(\sum_{i=1}^4 s_{e,i}+X_{-1,e}\Big)+\sqrt\beta V_e,       \tag{3}
$$
where $s_{e,i}$ are the four spatial staples oriented toward $X_{0,e}$ and $X_{-1}$ is the preceding integer slice. Expanding the Gaussian density at $V$ cancels the $X_0,X_1$ interaction, leaving $\sqrt\beta V\cdot X_0$. The private normalization depends on $V$ alone. This proves the asserted product law. Independently redrawing the target is essential to
$$
 \mathcal L= I(Z;Y\mid U)+ I(W;Y\mid U,Z).
$$
Using the old target in this identity could introduce a negative term. The upper in (1) is CR52 (4).

## 2. Uniform estimate, including small fields

Use the log Sobolev convention $\operatorname{Ent}(f^2)\le 2A E|\nabla f|^2$. The laws $e^{b\cdot x}$ on the unit three-sphere have $A\le C$ uniformly in $k=|b|$. Here is an elementary radial estimate. In polar angle $x\in(0,\pi)$ the normalized density $p$ is proportional to $\sin^2 x\,e^{k\cos x}$. It is unimodal with mode $m$ satisfying $2\cos m=k\sin^2 m$. For $k\ge1$, $m\asymp k^{-1/2}$. For $m\le y\le x$,
$$
 \sqrt{p(x)/p(y)}\le (1+C\sqrt k(x-y)) e^{-k(x-y)^2/\pi^2},
$$
by $\sin x/\sin y\le x/y$ and $\cos y-\cos x\ge 2(x-y)^2/\pi^2$. On $x\le y\le m$ use the bound one and interval length $m$. For $k<1$ use unimodality on both intervals. Normalize $\int |f'|^2p=1$ and put $g=f-f(m)$. Then
$$
  \int g^2 p\le C/(1+k),\qquad g(x)^2\le\pi/p(x).
$$
For the first bound write $g\sqrt p$ as the integral of $f'\sqrt p$ with the displayed kernel on the interval from the mode. Both kernel row and column integrals are $O((1+k)^{-1/2})$, so Cauchy and integration suffice. The second bound follows by Cauchy and unimodality. Thus $\int g^2\log^+(g^2)p\le C$ since $\log^+(\pi/p)\le C+2k+2|\log\sin x|$ and $|\log\sin x|$ is integrable against $dx$. If $|f(m)|\le1$ this gives $\operatorname{Ent}(f^2)\le C$ directly. Otherwise use $f(m)^2$ as trial mean in $E[f^2\log(f^2/a)-f^2+a]$ and the elementary bound
$u\log u-u+1\le C z^2(1+\log^+ z^2)$ at $u=(1+z)^2$, $z=g/f(m)$, by Taylor near zero and growth away. This proves the radial inequality. Split entropy over radius and independent uniform two-sphere direction, using the ordinary sphere log Sobolev inequality and $\sin x\le1$ for angular gradients. This proves the claim.

Tensorization and the $\sqrt{2\beta}$ Lipschitz bound on the sum give $A\le C\beta$ for $W\mid Z$ in version B. For a law with constant $A$, fresh Gaussian convolution of variance $v$ retains at most $A/(A+v)$ of mutual information with any target drawn from the input. Indeed the constant after variance $u$ is at most $A+u$ by the product argument of HS51 §3. Differentiating the output KL for each target by the two forward heat equations gives minus half its relative Fisher information, hence at most minus KL divided by $A+u$ by testing the square root density. Integrate from positive $u$ to $v$ and use data processing at $u\downarrow0$. Here each fixed-cutoff input is compact with conditional target densities bounded above and away from zero, so the smoothed integration by parts has Gaussian tails. Apply at $v=1/2$ and average to prove (1). No factor depending on the number of links enters.

## 3. A thermal estimate for version A

For the full gauge projection the integer marginal is the isotropic Wilson torus in temporal gauge. Indeed, changing spatial links by successive products of temporal links removes the temporal links except at the seam, whose remaining product integrates over independent vertex Haar variables. The spatial plaquettes and the scalar products at the two steps by $X_0$ are therefore ordinary plaquette half traces.

For any fixed $\epsilon>0$, the probability at any specified plaquette of half trace below $1-\epsilon$ is at most $C_\epsilon e^{-c_\epsilon\beta}$. For clarity, index the $D=n^3j$ unit four-cubes, reflect the chosen face event from one cube into all others by alternating coordinate parity. Let $P(F)$ be the probability of imposing it on cubes in $F$. For a cut by two opposite vertex planes, condition on the links in the planes. The two halves are independent reflected copies as every action term belongs to a closed half. Thus $P(F)^2\le P(F_+)P(F_-)$ by Cauchy, where each half pattern is doubled by reflection. Among nonempty patterns maximizing $P(F)^{1/|F|}$ choose one with most occupied cubes. If the halves have unequal counts, the larger doubled pattern is another maximizer, impossible. Hence all cuts balance. Among these largest maximizers minimize the number of neighboring unlike pairs. A cut across any unlike pair produces two largest maximizers whose average number of disagreements strictly decreases, since interior disagreements are duplicated and cross-cut ones disappear. This forces the full pattern. The case of zero maximum is immediate.

The full event forces at least $D/4$ distinct bad faces. Normalize each action factor to $e^{-\beta(1-\mathrm{tr}/2)}$. Restricting all $4D$ links to a Haar cap of radius $\beta^{-1/2}$ at identity gives partition function at least $(c\beta^{-6})^D$ by the triangle inequality around each face. The full-event probability is at most $(C\beta^6 e^{-\epsilon\beta/4})^D$, proving the claimed estimate after taking the root.

In (3), $V_e=\sqrt\beta(X_{0,e}+X_{1,e})+G^V_e$ given the integer path with independent standard noise. Taking the dot product with $X_{0,e}$ shows that $k_e=|b_e|\ge 4\beta$ unless one of six plaquettes is below $3/4$ or $|G^V_e|>\sqrt\beta$. Thus the expected number of weak fields is $O(|S|e^{-c\beta})$.

Conditionally on $Z$, flag each strong link outside the cap of angle $\pi/3$ about $b_e$. Its probability is at most $Ce^{-c\beta}$ by comparison with the cap of angle $\pi/6$. The total conditional entropy of flags is at most $C|S|e^{-c\beta}$. On the unflagged strong links the product law after conditioning on the flags has sphere log Sobolev constant at most $2/k_e$ per link. Indeed in normal coordinates on the Euclidean ball of radius $\pi/3$ the potential is $-k_e\cos r-2\log(\sin r/r)$ with Hessian at least $k_e/2$ (the second term is increasing convex), and the exponential map is 1-Lipschitz. For this curvature bound the Neumann diffusion gives the inequality directly. The Fisher information derivative for a positive density $f$ evolving under $\Delta-\nabla V\cdot\nabla$ is at most
$-2\int f(\|\nabla^2\log f\|^2+\nabla^2V[\nabla\log f,\nabla\log f])\,d\mu$
by integration by parts, the omitted boundary term being nonpositive by convexity. Integrate decay to equilibrium on the compact ball using entropy derivative minus Fisher information. The same argument without boundary and with Ricci in place of the potential Hessian gives the uniform two-sphere input above.

After scaling, the good links have $A\le1/2$. Give the flags and the noisy readings on all bad links (weak or flagged) to the predictor first. Those readings cost at most $\beta$ nats per bad link by comparing their conditional Gaussian laws to the noise centered at the known private shift. The remaining good input law stays product even given these readings by conditional independence. Its fresh observation retains at most half the remaining input information by §2. Formally, with $H$ the flags and bad readings,
$$
 I(Y;U\mid Z)\le I(Y;H\mid Z)+\tfrac12 I(Y;W\mid H,Z),\qquad
 I(Y;H\mid Z)\le C |S| e^{-c\beta}.
$$
Since $H$ comes from $W,Z$ with private noise, subtract from $J_S^A$ to obtain (2).

## 4. Scope and tests

The new estimate uses the simultaneous conditional entropy, without a sum over single-link informations. Under the hypotheses of (2), if the full information exceeds $2\alpha j\mathcal L+e$ then every version A lift retains $I(Z;Y)>(2\alpha j-2)\mathcal L+e-C|S|e^{-c\beta}$. A slow common sector can survive every local update. A deterministic global bit in the exterior with arbitrarily small positive mass has zero conditional entropy here even if it is fully predictive. Product Gaussian inputs with unit variance and target equal to a noisy copy pass the full conditional test for constant exterior by the same convolution proof. At variance $2x/(1-x)$ for $x=e^{-aE}$ the loss fraction guaranteed by that proof is $(1-x)/(1+3x)$, order $a$ at fixed $E>0$ and smaller when $E$ collapses. The massless gas in [BP51 §3](bridge51.md) still contradicts a global strict contraction with vanishing scaled charge. Neither a global entropy estimate nor a spectral bound follows from (1) or (2) alone.

Multiple blocks in the same color are already free simultaneously. For the six different colors one can take the maximum of their lower bounds. Summing them without a factor is unsafe even for independent fair bits, since their parity has one bit of entropy left given the exterior of **each** color. Reversing time gives the same **local lower** for the opposite occurrence. On the same even-period tilt the direct norm argument at that occurrence instead has upper $\log[B_{j+1}(B_{j-2}+B_{j-1})/(2B_j^2)]$ by CR52 (3) with the arcs exchanged. Do not reuse $c_j$ there. Swapping the private and actual entries while holding the lift fixed does not give (2) for both. Given $V$ the private entry has only its one-end law, while the real entry also sees the complementary arc. The torus bad-plaquette estimate applies to the latter.

**Primary methods.** The targeted search after the round 52 digest was for heat contraction and chessboard estimates.

* Bo'az Klartag and Or Ordentlich, [arXiv:2406.03427v1, p. 8, Theorem 1.6 (34)](https://arxiv.org/pdf/2406.03427v1#page=8). The KL upper bound applies to any probability measure and positive Gaussian variance, with (13) on p. 4 giving the convention. The extra log concavity and Conjecture 4.2 pertain to the lower (35). Their proof on p. 27 points to Theorem 1.11, whose proof at [(84), pp. 25–26](https://arxiv.org/pdf/2406.03427v1#page=25) uses the entropy differential and subadditivity for power divergences. Section 2 here works directly with the bounded likelihood ratios.
* Marek Biskup, [§5.3, pp. 49–50, Theorem 5.8 (5.34)–(5.36)](https://www.math.ucla.edu/~biskup/PDFs/private/2008-2010/Biskup-LNM08.pdf#page=50). His setup takes blocks sharing sites, even side-to-block ratio, reflection positivity across all neighboring block boundaries and events at distinct block indices. Section 3 above proves the one-pattern version on the rectangular torus with link variables directly.

[Finite checks](posterior52.py) test the conditioning, radial estimate, Gaussian controls and numerical inequalities in the addendum. [Output](POSTERIOR52.txt). No independent check or field simulation.
