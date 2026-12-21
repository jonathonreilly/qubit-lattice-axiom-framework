# RP123. A bounded phase on replicated Wilson tubes

21 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-lineage working argument. The variance estimates below are open. No empirical input, framework axiom or number-theoretic conclusion.

## 1. A finite information price without quantile oracles

Use the ordinary isotropic pure four-dimensional Wilson SU(2) law of [HB120](tensor120.md), probability Haar, face cost $\beta(1-\operatorname{ReTr}U_p/2)$, $\beta>0$, spatial side $s\ge4$, $V=s^3$, even period $L\ge 8$. Integrate all time links, include both magnetic halves and divide the transfer by its actual top eigenvalue. Write $G_L=\log\operatorname{Tr}R^L$. The argument also works throughout on the neutral law with a uniform independent spatial flat-center transport in the reference at each time crossing, included before weighting. Keep these discrete variables in the field.

For each of the $9V$ Hopf angles on row zero, in order, retain all earlier angles exactly. The parametrization $(\cos u\,e^{iv},\sin u\,e^{iw})$ uses $0\le u\le\pi/2$, $0\le v,w<2\pi$, with independent Haar coordinates of densities $\sin(2u),1/(2\pi),1/(2\pi)$. Null endpoints do not matter. Bisect the current conditional law randomly $J$ times. At each split, draw an odd number $h$ of independent angles from the actual conditional distribution inside the current interval, independently of the true field given the retained data. Split at their median and record the child $W\in\{0,1\}$ of the actual angle. For the next angle forget the random thresholds after disclosing this exact angle.

Choose a slot uniformly among the $D=9VJ$ splits. Let $F$ contain its index, earlier exact angles, thresholds through this split and earlier children on the current angle, with **no** value of the current child. Write $p=E_F W$, where the subscript conditions on $F$. For $1\le j\le L/2$ let $\mathcal E_j$ be the closed outer arc from row $j$ through row $L/2$ to row $L-j$, including its spatial endpoints and intervening temporal links and transports. Set
$$
 f_j=E[W-p\mid F,\mathcal E_j],\qquad v_j=E f_j^2 .
$$
Only the two boundary rows are needed besides $F$, by the face factorization. The $v_j$ decrease, with $v_1\le1/4$. Then
$$
 G_L\le 6D v_{L/2}+2D e^{-h/8}+C\beta V(3/4)^J .                 \tag{1}
$$

Indeed $G_L\le I(X_0;X_{L/2})$ by [HB120 §1](tensor120.md), since the affinity against independent rows is at most $e^{-G_L/2}$. In the chain rule the random splits carry no information until the children are disclosed. Given the exact angle the entire transcript is conditionally independent of the opposite row. The affinity argument needs only even period. The joint density is $K_{L/2}^2/e^{G_L}$ for the normalized unmarked kernel, whose operator norm is one, and the square root of the one-row marginal density has unit second norm. The probability coordinate of each median is the median of $h$ uniform draws by continuity and positivity. The chance $p\notin[1/4,3/4]$ is at most $2e^{-h/8}$ by the Bernoulli exponential bound. On that event charge $\log 2$, otherwise the binary relative entropy is bounded by the squared probability change divided by $p(1-p)$, giving the first two terms.

If the split is at probability $a$ in an interval of length $l$, the expected retained length is at most $l\max(a,1-a)$. The uniform median has $E|a-1/2|\le1/4$ (its symmetric density increases toward the center, so the absolute deviation is stochastically bounded by the uniform one's). After $J$ levels the mean length is at most $2\pi(3/4)^J$. Two values in an interval of length $l$ change the link by at most $l$ and the action at fixed remaining coordinates by at most $6\beta l$. The normalized laws of the rest have likelihood ratios at most $e^{12\beta l}$, also against their mixture and after projection onto the opposite row. The exact angle thus adds at most $12\beta l$ nats conditionally. This proves (1). No uniform bound on all pin probabilities was used.

## 2. One scalar family, two buffer lengths

Use $K$ of [MB122 §2](match122.md) and $B_t=K U_{t-1}(K)/t$ of [GW122 (1)](gradient122.md) in the conditional law given $F$. Redraw all unpinned links given the auxiliaries, restricting the tested link to its parent interval and fixed coordinates. Hold the discrete transports fixed in this redraw. The conditional link product given the auxiliaries persists, since the restrictions are coordinatewise. Fixed center signs are absorbed in the oriented links on the corresponding faces. The score proof of GW122 on free links is unchanged, with constant $C_0$. Here all supports stay away from row zero. Use the sum of continuous round-sphere squared gradients over the free links, denoted by $\mathcal D$ after averaging over the actual joint law. Pins are parameters. Conditional variances include any discrete transports.

Take $j>t$, $j'=j+t+1\le L/2$. Put $u=B_t f_j$. Then
$$
 E[u\mid F,\mathcal E_{j'}]=f_{j'},\qquad E_F u=0,\qquad
 E u^2\le v_j,\qquad \mathcal D(u)\le C_0(1+\beta)v_j/t^2.          \tag{2}
$$
For the first equality apply each power by redrawing only links in the current support. A partial redraw preserves the conditional law, by conditioning first on the auxiliaries and all links outside that support. It leaves the farther exterior fixed, and each iteration enlarges the support by at most one face layer. This proves the identity against every farther test. The polynomial coefficients sum to one. The last two bounds are the conditional spectral calculation of GW122 integrated over $F$. In the special case $t=1$, $u=K f_j$ is bounded by one and the integrated score estimate gives
$$
 \mathcal D(u)\le C_0(1+\beta)(v_j-E u^2)
             \le C_0(1+\beta)(v_j-v_{j+2}).                     \tag{3}
$$

Set $Y=\operatorname{clip}_{[-16,16]}u$, $a_j=E\operatorname{Var}_F Y\le v_j$. For $N$ independent copies of the **joint** field and slot experiment use
$$
 P_N=\exp\left(i\sum_{i=1}^N Y_i/32\right),\qquad
 \mathcal V_N=E\operatorname{Var}(P_N\mid F_1,\ldots,F_N).
$$
Use modulus squared and sum gradients over all copies. With $b=E|E_F e^{iY/32}|^2$ we have
$$
 \mathcal V_N=1-b^N,\qquad
 a_j/2048\le 1-b\le a_j/1024,\qquad
 \mathcal D(P_N)=N\mathcal D(Y)/1024.                              \tag{4}
$$
Use two conditionally independent draws of $Y$ at the same $F$ and $x^2/4\le 1-\cos x\le x^2/2$ for $|x|\le1$. Independent pins across copies are essential in the power identity.

**Open test.** At each employed $j$ and powers of two $1\le N\le D$, require
$$
 \mathcal V_N\le A\,\frac{m^q}{1+\beta}\mathcal D(P_N)+\epsilon_m,
 \qquad \epsilon_m\to0 .                                        \tag{5}
$$
The bound is averaged over pins with one $A>0$ and a common defect. This is stronger than a bounded-test estimate on one copy with the same defect. No tensorization of a defective estimate is presumed. Choose $N$ the largest allowed power at most $\min(D,1/v_j)$, interpreting $1/0=\infty$. Since $N(1-b)\le1$, (4) gives
$$
 a_j\le 4A\,\frac{m^q}{1+\beta}\mathcal D(u)+8192\epsilon_m(v_j+D^{-1}).    \tag{6}
$$
The exact price of replication can also be stated on one copy. Choose the largest dyadic $N\le\min(D,1/a_j)$ in the same argument and retain $\mathcal D(Y)$. Absorb $8192\epsilon_m a_j$. Up to absolute changes of the constant, (5) is equivalent to $a_j\le A' m^q\mathcal D(Y)/(1+\beta)+o(1/D)$ uniformly over the employed tubes. For the converse use $\mathcal V_N\le N a_j/1024$. Replication makes this precision visible on bounded tests. There are two choices.

* For $q=2$ take $t=\lceil16\sqrt{AC_0}\,m\rceil$. By (2) the gradient term in (6) costs at most $v_j/64$. The clipping error paired with $f_{j'}$ costs at most $E u^2/16$ since $|f_{j'}|\le1$. Hence $v_{j'}\le\sqrt{a_j v_{j'}}+v_j/16\le (a_j+v_{j'})/2+v_j/16$. Eventually $v_{j'}\le v_j/4+8192\epsilon_m/D$.
* For $q=1$ take $t=1$, so the support uses just the three layers about each boundary. By (2)–(3), $v_{j+2}\le a_j$. With $H=4AC_0 m$ one gets eventually
$$
 v_{j+2}\le\left(1-\frac{1}{2(1+H)}\right)v_j+
                 \frac{8192\epsilon_m}{D(1+H)} .
$$

Start at $j=t+1$ and iterate in strides $t+1$ until the next step would pass $L/2$. Monotonicity covers the remainder. In either case (1) gives, for constants depending only on $A,C_0$,
$$
 \boxed{G_L\le C D e^{-c L/m}+C\epsilon_m+2D e^{-h/8}+C\beta V(3/4)^J.}       \tag{7}
$$
This needs (5) only on the specified sequence of pairs of tubes. It does not require control at every pin, on a full time history or on all bounded functions.

## 3. Consequence and controls

For dyadic $m$, $s=m^{12}$, $S=s/m$, and $\beta_m\le m^B$ for fixed $B>0$, take $h$ the next odd integer above $400\log m$ and $J=\lceil 10(B+40)\log m\rceil$. Then $D=S^{36/11+o(1)}$ and the two final terms in (7) vanish. In particular just (5) on the neutral circle at $L\sim C_*m\log S$ with $C_*>36/(11c)$ gives $Z_L^0\to1$. This supplies both prices of [TL122](lifts122.md) with $a=\delta=0$, $T=L$. An ordinary upper also suffices by trace domination. On **all** its other hypotheses take stationary volume limits at fixed cutoff, common fixed-window refinement of the bounded buffered completion, then arbitrary waits. TL122 gives simple vacuum and, for any centered nonzero survivor after wait $w\ge0$, the ratio at additional time $r>0$ at most $e^{-3r/C_*}$. No cutoff-dependent diverging wait before refinement is asserted. The interacting nontrivial total match is open.

The zero-deleted massless gas of [GA30](activation30.md) has $G_L\gtrsim (S/\log S)^3$ by the nonzero modes of energy $O(1/\log S)$. A two-level reset at physical energy $S^{-2}$ adds $\log(1+e^{-L/(mS^2)})\to\log2$, even with arbitrarily small positive stationary weight. Either violates the vanishing heat conclusion. A massive gas with mass $h_*>3/C_*$ passes that conclusion by the shell bound of TL122. These are comparisons, without a Wilson representation of those gases. The product strength in (5) is substantive. An ignored discrete bit of probability $1/D$ has single-copy variance tending to zero but its phase with $N$ of order $D$ has variance bounded below by (4) and zero continuous derivative. Duplicating one bit in every copy instead leaves phase variance $O(1/D)$.

## 4. Sampling and sources

In exact real arithmetic one prefix needs one true field and at most $Jh$ independent conditional fields, each costing at most $e^{12\beta LV}$ proposals in mean by rejection from restricted product Haar including the reference transports. Draw the current restricted Hopf coordinate directly by its Haar distribution. A second field conditional on that prefix uses the same restrictions. The probability of the transcript given a compatible actual angle is constant throughout the parent interval. Thus the conditional law requires no inverse probability of an observed threshold. A forecast $f_j$ is a difference of two conditional bit means, using independent rejection with and without the outer arc fixed. For a term $K^r f_j$ precede that difference by $r$ redraws, updating only the supporting links needed in reverse order of dependence. These are free links. For a spherical tilt of strength $a=|H_e|<1$ use Haar rejection at cost at most $e^2$ on average. Otherwise propose $z$ with gamma shape $3/2$ and rate $a$ (the squared length of three standard normals divided by $2a$). Accept for $z\le2$ with probability $\sqrt{1-z/2}$ and use axial coordinate $1-z$ and a uniform transverse direction. This gives density proportional to $e^{-az}\sqrt{z(2-z)}$ and uniformly positive acceptance by $z\le1$. Thus one power uses at most $O(tLV)$ expected local work before the forecast under exact real and Gaussian draws.

The sum of absolute polynomial coefficients is at most $3^t$ by the Chebyshev recurrence. Sample one power proportional to its absolute coefficient and multiply the signed read by the sum. Averaging $M$ such draws has root mean square error at most $3^t/\sqrt M$. Clipping and the phase are Lipschitz, so $M\ge 9^t N^2/\eta^2$ suffices for error at most $\eta$ in mean absolute phase, with two independent conditional phases estimating (4) by their real product with one conjugated, subtracted from one. The bounded outer average costs $O(1/(\eta^2\alpha))$ draws at error $O(\eta)$ and failure probability $\alpha$ by Chebyshev. These prices concern the variance only. They give no estimate for (5) or its gradient and no practical efficiency.

Used [the saved reading](reading-openai.md), [PA122 §7](tensor122.md), [HB120](tensor120.md), [GW122](gradient122.md) and [GA30](activation30.md). Targeted primary readings of OpenAI's preprints on main follow.

* [Euclidean geometry, intro.tex 91–118](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L91-L118) gives the direct-sum failure of an average of log ranks and the cost of alternatives. The [proof of Proposition 14.1, §14.2](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026) reserves replication coordinates on a common layout while local widths can vary. In (1) we average an actual uniform split, paying for $D$ possibilities, and in (4) we require independent fields on that layout.
* [Arithmetic tensor geometry, main.tex 441–482](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L441-L482) uses the Frobenius error on a selected identity block before comparing a minor to divisibility. Here the conditional squared errors are averaged over all slots without an integral minor.
* [Adelic comparison, Lemma A.11 and simultaneous selection](https://github.com/openai/math/tree/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026) uses sign averaging to remove distinct assignments and integer multiplicities before separation. [Simultaneous comparison, §13, (13.9) and the interpolation after (13.10)](https://github.com/openai/math/tree/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026) averages a diagonal gain over compositions and extracts multiple scalings with common degree. Our actual copies in (4) share a frequency, with independent pins and a separate derivative charge per copy.
* [Dedekind manuscript, main.tex 5808–5868](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5808-L5868) uses a common intercept increase before bounding a sum of activation rates and a common scale in the local test. Our defect is spent once on a product. There is no arithmetic input.

Default-branch and open-PR searches for Wilson Poincare gradient buffer, thermal purity swaps Wilson and permutation Hellinger Wilson returned no matches. The arithmetic passages are method comparisons only. [Finite controls](tensor123.py) address normalization, sampling identities and the scalar amplification. Independent verification remains open.
