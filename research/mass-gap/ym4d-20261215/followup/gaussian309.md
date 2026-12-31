# GP309. The probability of a small cumulative prediction change controls Wilson heat in both directions

31 December 2026 UTC. Working argument on [N8](noise8.md), [L29 §1](lift29.md) and [HL268 §1](hell268.md). Same-family work. [Exact checks](gaussian309.py). No measured input or independent verification.

Take the ordinary four-dimensional isotropic Wilson SU(2) torus of spatial side $s\ge4$, even time $t\ge4$, probability Haar and face cost $\beta(1-\operatorname{Tr} U_p/2)$, $0<\beta<\infty$. The row transfer includes both spatial half weights and integrated time links. Use its actual Perron divisor in $R$ and set
$$
 Z_t=\operatorname{Tr} R^t,\qquad G=\log Z_t,\qquad D=\log(Z_t^2/Z_{2t}).
$$
Thus $G\le D\le 2G$. The tests below do not use the vacuum wave function to form the observations.

## 1. One true history

At the two opposite temporal crossings, independently given the Wilson field, record the Gaussian vectors of [N8](noise8.md). At each crossing let $h_e=x_e+u_e$ where $x_e$ is the lower spatial link and $u_e$ the upper one transported back by the incident temporal links. Use four real quaternion coordinates. Each vector is $\sqrt\beta\,h+\xi$ with independent standard normal entries. Call the two outputs $X,Y$, their joint law $P$ and their common marginal $\nu$. Put $Q=\nu\otimes\nu$.

Read $X$ first. Read the $12s^3$ scalars of $Y$ in any fixed order, running the following process on each scalar for duration $\beta$ before the next one. With independent standard Brownian motions, observe
$$
 Y_i(u)=u h_i+B_i(u),\qquad 0\le u\le\beta .
$$
The final value divided by $\sqrt\beta$ is the prescribed observation. The conditional bridges given those values are independent of the underlying field and $X$. Thus adding the paths does not alter density ratios or affinities. Here $u$ is observation precision, unrelated to physical time.

Let $H$ contain all earlier scalar observations and the current path up to $u$. Form
$$
 d_i(u)=E_P[h_i\mid X,H]-E_P[h_i\mid H],\qquad
 V=\tfrac12\sum_i\int_0^\beta d_i(u)^2\,du,\qquad
 F=-\log E_P e^{-3V/8}.
$$
The difference uses two predictions under the same physical law. Equivalently $d_i$ is four times the change in the conditional probability of a fresh bit whose conditional success chance given the field is $1/2+h_i/4$. Draw the bit independently of all observation noises given the field. We obtain
$$
             \boxed{\quad (2/9) F\le G\le 4 F .\quad}                 \tag{1}
$$
An upper on the mean of $V$ is unnecessary. For any $b\ge0$,
$$
             G\le \tfrac32 b+4\log(1/P(V\le b)).                       \tag{2}
$$
Conversely $P(V\le(8/3)(F+\log2))\ge e^{-F}/2$, by splitting the Laplace integral at that value. In particular the [GA30.5](activation30.md) log heat test at $t/m\sim C_*\log L$, $L=s/m\to\infty$, $0\le\delta<1$, is equivalent up to its $o(1)$ in the exponent to the existence of $b\le L^{\delta+o(1)}$ with $-\log P(V\le b)\le L^{\delta+o(1)}$. The event pays for **all** scalar questions on the same path. Separate small events per question do not suffice.

## 2. The crossing and the likelihood

In N8's normalization split one transfer as $R=C C^*$ with its Gaussian half kernels, gauge projection and normalization. The identity on a temporal link is
$$
 e^{-\beta |x-u|^2/2}=(2\beta/\pi)^2
 \int_{\mathbb R^4} e^{-\beta|x-w|^2-\beta|u-w|^2}\,dw.
$$
Thus $2\sqrt\beta w$ has the claimed conditional law. As in N8 the gauge projector can be inserted on both sides of each split because the intervening arcs each contain at least one full projected step. In the rescaled Gaussian coordinates let $K=C^*R^{t/2-1}C$. Its kernel is pointwise nonnegative, $K$ is positive semidefinite, $\|K\|=1$, $\operatorname{Tr}K^2=Z_t$ and $\operatorname{Tr}K^4=Z_{2t}$ by the common nonzero spectrum of $C C^*$ and $C^*C$. The density of $P$ is $K(x,y)^2/Z_t$. With $\psi$ a nonnegative unit top eigenfunction,
$$
 Z_t^{-3/2}\le A:=\operatorname{Aff}(P,Q)
   =\langle\sqrt\nu,K\sqrt\nu\rangle/\sqrt{Z_t}\le Z_t^{-1/2}.       \tag{3}
$$
Indeed $\nu(x)=\|K(x,\cdot)\|_2^2/Z_t\ge\psi(x)^2/Z_t$ by Cauchy. Keep the top projection in the quadratic form for the lower.

We use the Gaussian part of the filtering argument of Jiantao Jiao, Kartik Venkat and Tsachy Weissman, [Theorem 3, (48)–(50), §IV (64), (67), (72)–(74)](https://arxiv.org/pdf/1704.05199#page=8). Their likelihood is on the observation filtration, with a deterministic energy bound in (64) to obtain a genuine martingale. Here the finite duration and $|h_i|\le2$ give that bound without jumps. The following direct derivation fixes the signs.

At the start of scalar $i$ the two priors for $h_i$ are its conditional laws with and without $X$, given the preceding answers. For either prior $\mu$ the likelihood relative to Brownian motion through time $u$ is
$$
        L_\mu(u,y)=\int e^{zy-u z^2/2}\,\mu(dz),\qquad y=Y_i(u).
$$
This follows by completing squares on increments. The logarithmic derivative in $y$ is the corresponding posterior mean $m_\mu$, and $\partial_u L_\mu=-\partial_y^2 L_\mu/2$. Hence the log likelihood differential is $m_\mu\,dY_i-m_\mu^2\,du/2$. Under $P$ subtract the true posterior drift from $dY_i$ to obtain $dW$. These concatenated increments give Brownian motion in the observed filtration including $X$. Indeed the compensated process is a continuous martingale by conditional expectation of the bounded drift and independence of future Brownian increments. Its quadratic variation is elapsed observation duration. Subtracting the two log likelihoods and summing gives
$$
 \Lambda=\log(dP/dQ)=M+V,\qquad M=\sum_i\int d_i(u)\,dW,
 \qquad E_P e^{cM-c^2 V}=1\quad(c\in\mathbb R).                      \tag{4}
$$
Here $\langle M\rangle=2V$ is deterministically bounded at each finite volume. In particular the stochastic exponential is a true martingale. No independence between $M$ and $V$ is used.

Set $J=e^{-\Lambda/2}$ and $U_c=e^{cM-c^2V}$. The two identities
$$
        e^{-3V/8}=J^{1/2}U_{1/2}^{1/2},\qquad
        J=U_{-3/4}^{2/3}(e^{-3V/8})^{1/3}
$$
give $e^{-2F}\le A\le e^{-F/3}$ by Cauchy and Hölder. Equation (3) proves (1). The mean $E_P V=I_P(X;Y)$ would give $G\le E_P V$ directly by Jensen. The advantage of (2) is the logarithmic cost of a rare favorable history.

## 3. Two ordinary copies for the partition ratio

Use $P^{\otimes2}$ and compare with the law swapping just the two $Y$ records. Condition on both true $X$ records first. On copy $j=1,2$ compare the prediction using its own $X_j$ with the prediction using $X_{3-j}$ and **the same** history of that copy. Use the two histories to sum the squared differences, including the factor $1/2$ as in §1, calling the total $V_\times$ and the corresponding negative log Laplace transform $F_\times$. All Gaussian conditional densities are strictly positive at finite cutoff. The wrong pairing here can be costly. Neither the histories nor the individual $X$ records are resampled as the precision changes.

The affinity of these two laws is exactly $\operatorname{Tr}K^4/Z_t^2=e^{-D}$ by composing four copies of the nonnegative kernel as in L29. The initial $X$ pair has the same law under both hypotheses. The proof of (4) and both Hölder identities therefore give
$$
                \boxed{\quad F_\times/3\le D\le 2 F_\times .\quad}    \tag{5}
$$
For [BR308](bulk308.md) these bounds persist after division by $s^3$ and a thermodynamic upper limit at fixed cutoff and period. For the compact collision test at $t=30n/64$, $s=n$, a strict limiting lower bound above $1/\sqrt2$ on $E e^{-3V_\times/8}$ suffices for the ratio below two. On [OR263 (1)](orbit263.md)'s ordinary cube $s=2t$, an upper $4F\le\log(10/9)$ suffices for its all-wait, full-complement conclusion. None of these upper inputs has been proved.

## 4. Discrimination and next test

For a bounded scalar channel with deterministic drifts $a,b$, $V=\beta(a-b)^2/2$ and $A=e^{-V/4}$ by Gaussian integration. If an initially known label of probability $p$ chooses identical drifts, and the remaining labels have $V=B$, the mean is $(1-p)B$ while $F\le-\log p$ and $A\ge p$. This example tests the filtering step only. A parity on independent fair signs measured through independent Gaussian noises is invisible on every proper sublist even given the parity label at the start. The last sign then depends on the label through the product of the earlier posterior means. At high precision the parity can be read with probability tending to one for a fixed list. Dropping that last conditional change would set the cost to zero.

For a spectral control let one extra level have physical energy $g$ so its weight at period $t$ is $r=e^{-g t/m}$. Then $D=\log((1+r)^2/(1+r^2))$. At $t/m\to\infty$ fixed $g>0$ gives zero in the limit, whereas $g t/m\to0$ gives $\log 2$. A disappearing projection of one chosen reading onto that level changes neither answer. Any fixed number of extra signs costs bounded log heat even when collapsing, so (1) at the early growing bound alone cannot give the vacuum or a cutoff contraction. These comparisons impose no Wilson law.

**Decision.** Seek one set of true paths with small cumulative squared prediction change and sufficient probability in (2). In the two-copy version keep both unmatched predictors on their actual histories. The physical Wilson bounds, unselected vacuum, interacting total match and full physical loss remain open. Main and open PR searches for Wilson Gaussian innovations likelihood quadratic variation returned no matches. No priority is claimed.

## 5. A Wilson bound through every edge of an initial forest

In (1) begin with all four coordinates of each edge of a fixed forest $T$ in the spatial graph, in any order. Write $V_T$ for just those summands. Uniformly over the size and even period above, for $\beta\ge2$,
$$
              E_P V_T\le C |T|/\beta .                               \tag{6}
$$
A spanning tree is allowed, with $s^3-1$ edges. In particular $-\log E_P e^{-3V_T/8}\le 3C|T|/(8\beta)$. This bound can still be extensive.

In fact $E_P V_T=I_P(X;Y_T)$ by (4) truncated at this prefix. Conditional on $X$ and the lengths $r_e=|h_e|$ of the chosen signals, their unit directions on a forest are independent Haar quaternions. To see this, make independent gauge changes at the vertices of the lower row of this crossing. They leave $X$ fixed and rotate both contributions to $h_e$ by the same left and right endpoint actions. On a forest the action on the tuple of unit directions is transitive, by recursively choosing the gauge from the root in each tree. Product Haar is invariant and hence is the orbit law. Zero radii can be assigned independent Haar directions. No such transitivity is assumed for a cycle.

Compare the conditional law of $Y_T$ given $X$ to a fixed law using the same Haar directions and replacing every radius by two. The mean divergence dominates the mutual information. Keeping the radii and directions as common latent data in this comparison, the divergence costs at most $\beta E\sum_{e\in T}(2-r_e)^2/2$ by Gaussian translation. The temporal face cost $c_e=1-x_e\cdot u_e$ satisfies $r_e=\sqrt{4-2c_e}$, so $2-r_e\le c_e$. [OM308 (2)](omit308.md) for one face gives $E c_e^2\le C/\beta^2$ on the finite torus by expanding the exponential. Its proof works before the infinite-time limit, using the positive link convolution comparison at half strength and trace Hölder. This proves (6). It applies to the actual unshifted prior in §1. It remains to compare the actual alternative predictors, which keep each copy's history and use the opposite $X$.

### Crossed predictors and cycles

For an initial edge set $J$ (all four scalars per edge), let $P_x$ be the law of $Y_J$ given $X=x$ and choose independent $x,x'$ of law $\nu$. Given these two inputs, take any measurable coupling of their two latent signal laws $h_J,h'_J$ and put $S=\sum_{e\in J}|h_e-h'_e|^2$. Then
$$
 E V_J\le \tfrac12 E V_{\times,J}
      = E\,\operatorname{KL}(P_x\Vert P_{x'})\le \tfrac\beta2 E S.    \tag{7}
$$
Indeed (4) applies to each truncated likelihood and its mean, the two crossed terms have the same expectation, and averaging the second law before divergence can only decrease it. Conditional on the coupled latents, a Gaussian translation costs $\beta S/2$ in divergence. Forgetting those latents only lowers the cost. The Gaussian affinity and Cauchy give the complementary bound
$$
 \operatorname{Aff}_{\times,J}
 =E_{x,x'}[\operatorname{Aff}(P_x,P_{x'})^2]
 \ge E_{x,x'}[(E[e^{-\beta S/8}\mid x,x'])^2]
 \ge (E e^{-\beta S/8})^2.                                         \tag{8}
$$
This uses two independent conditional experiments for the square. Putting the same dependent latent pair across the two actual copies would change their joint law. At full $J$, (8) gives $D\le-2\log E e^{-\beta S/8}\le\beta E S/4$. In particular on the side $2t$ of OR263 a lower bound $E e^{-\beta S/8}\ge\sqrt{41/50}$ suffices for its physical loss if $t/m$ tends to a fixed positive value.

Here is a coupling through cycle closures. Start with a forest and successively add paths with already present ends (possibly the same vertex) and new internal vertices. Use edge-disjoint additions and write $l_b$ for the number of links in each. The graph is fixed before observing either field. Generate the fields independently given $x,x'$ and then use gauge transformations to align their unit directions on the forest. Give zero vectors arbitrary directions. For a path with oriented directions $a_i,b_i$ in the two fields, put $A_i=a_1\cdots a_i$, $B_i=b_1\cdots b_i$. The second-field endpoint gauges $g_0,g_l$ are fixed. Choose $C_i=A_i g_i B_i^{-1}$ along a shortest geodesic from $g_0$ to $A_l g_l B_l^{-1}$ at equal steps, using a fixed measurable choice in a tie. The geodesic distance between $a_i$ and $g_{i-1} b_i g_i^{-1}$ is $d(C_{i-1},C_i)\le\pi/l$. No previous edge changes. Now apply a **common fresh** independent Haar vertex gauge to both fields. This restores both conditional marginals, since given the original fields each resulting gauge on each field is Haar and $X$ is unaffected by this gauge group. The bound on $S$ is unchanged by the common gauge.

The squared difference of two signals is their squared radius difference plus the product of the radii times the squared directional chord. Thus by (7),
$$
 E V_{\times,J}\le 2\beta\sum_{e\in J}\operatorname{Var}(r_e)
                 +4\pi^2\beta\sum_b l_b^{-1}
      \le C|J|/\beta+4\pi^2\beta\sum_b l_b^{-1}.                     \tag{9}
$$
This includes spanning forests and long winding loops, with $O(|J|/\beta)$ total whenever the added paths all have length at least $\beta$. Short closures on a dense lattice remain expensive. Applying (8) on a prefix gives only an affinity for that prefix. It cannot be substituted for the full affinity.

A genuine massless Bose comparison with zero oscillator removed, spatial period $L$, physical energies $2\pi|j|/L$, violates the required early heat upper. At $t/m\sim C_*\log L$ the cube $0<|j|_\infty\le L/(12t/m)$ contributes a positive constant per mode to $G$, hence $G\gtrsim (L/\log L)^3$. This tests the decisive heat implication. It does not assert a Wilson Gaussian channel for that control. A sufficiently large fixed mass $g$ instead gives $G\le C (1+L/(t/m))^3 e^{-gt/(\sqrt2 m)}$ by $\sqrt{g^2+z^2}\ge(g+z)/\sqrt2$ and summing lattice exponentials.

## 6. Comparisons

A different attempted transfer used Pietro Caputo and Justin Salez, [Entropy factorization via curvature, Theorem 2, (23), proof of Proposition 1, (46), and Proposition 2, (47)](https://arxiv.org/pdf/2407.13457#page=9). The logarithmic predictor in (46) uses an almost sure distance bound on a coupling of the adjoint kernels. The subsequent step uses a first Wasserstein bound for the forward kernels together with their weights. The theorem also assumes Lipschitz regularization. An average displacement under one Wilson history cannot replace the first coupling. No such uniform coupling was obtained here. The observation likelihood in §2 avoids it.

For comparison with the separate [tensor](reading-openai.md) and [lift](reading-alpoge.md) readings, see OpenAI's [simultaneous comparison, lines 957–995](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L957-L995). Its interpolation uses two alternative bounds on off-diagonal entries, grouped copies and normalized coefficients. Our two Hölder comparisons require the **same** prediction cost and the actual exponential moments in (4). [Levent Alpöge's November outline, p. 4, items 8–10, 12, 14–16](https://alpo.ge/remark.pdf) instead tracks the multiplicity, norm cost and common period of iterated theta lifts. The separate December [unofficial mirror M62381, lines 48–126](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L48-L126) includes rounding and comparison of a common auxiliary scale. No source archive comparison or Lean replay was made. Here the common physical period is fixed before any Gaussian observations, and the affinity in (5) is an identity on that period. Neither arithmetic method supplies the missing Wilson upper.

## 7. Exact elimination of a spanning tree and a finite precision for all remaining links

There is another experiment that eliminates the forest charge of (6). Use the **raw** opposite spatial rows $X,Y$ on the same ordinary torus, keeping the symbols $P,Q,\nu$ of §1 for their laws in this experiment. The square root kernel is now $K=R^{t/2}$ in spatial Haar coordinates, since the two arcs are independent given these rows. Thus (3) and the exact two-copy affinity in §3 hold without introducing a half step.

Reveal $X$ and a fixed spanning tree of $Y$ exactly. The latter is independent product Haar even given $X$, by the vertex action in §5. Hence this information has identical law under $P$ and $Q$. The same holds initially for the two-copy swap with both trees known. There remain $r=2s^3+1$ links per copy. Observe **all** of them in parallel by independent four-dimensional Brownian motions with drifts the raw unit quaternions $y_e$, through precision $U$. Use (4) in vector form, with the prediction difference conditioned on the trees and all chords observed up to the current precision. Each predictor also sees its assigned opposite row, except for the product predictor in the single-copy case. The likelihood formula follows by replacing $zy$ by a dot product and $z^2$ by the squared norm. Write $F_U,F_{\times,U}$ for the corresponding costs as in §§1,3. They increase with $U$ on this common experiment.

For any $U>0$ put
$$
         \eta=288 r\beta^2/U.
$$
Then
$$
 \boxed{\quad \tfrac29 F_U\le G\le 4 F_U+2\eta,\qquad
    F_{\times,U}/3\le D\le 2F_{\times,U}+2\eta .\quad}                 \tag{10}
$$
Thus $U/(\beta^2s^3)\to\infty$ makes the additive price vanish even for exponentially small affinities. Both costs have finite limits at each fixed cutoff and volume by the lower inequalities. Sending $U$ to infinity gives the same two-sided criteria with no price. The entire tree costs zero in this formulation.

**Proof.** Replace the chords one at a time by $z=\sqrt U\,y+\xi$ with standard four-dimensional normal noise. The full paths add only independent bridges as in §1. Hold the other exact or noisy coordinates fixed and call the two current joint densities as functions of this link $p(y),q(y)$. Each log density is $6\beta$-Lipschitz in chord distance. Indeed only six faces involve this raw edge, and each exponent varies by at most $\beta|y-y'|$. Integrating all remaining variables with the same positive factors preserves the ratio bound, also for the independent and swapped laws.

Write $f=\log(p/q)$, $\hat y=z/|z|$ outside the null event $z=0$, and $p',q'$ for the two densities after this channel. The arithmetic-geometric mean inequality gives
$$
 \sqrt{p'(z)q'(z)}\le
 \tfrac12[p'(z)e^{-f(\hat y)/2}+q'(z)e^{f(\hat y)/2}].
$$
Integrating the right side first over the channel yields
$$
 \int \sqrt{p(y)q(y)}\,E_\xi\cosh((f(y)-f(\hat y))/2)\,dy.
$$
Here $dy$ is probability Haar. The distance $|y-\hat y|$ is at most $2|\xi|/\sqrt U$ by nearest-point projection. Consequently the expectation of the hyperbolic cosine is at most
$$
 E\cosh(a|\xi|)=\sum_{k\ge0}\frac{2^k(k+1)!\,a^{2k}}{(2k)!}
              \le e^{2a^2},\qquad a=12\beta/\sqrt U .
$$
Use the moments of a chi square with four degrees of freedom and $\binom{2k}k\ge k+1$. Integrate in the other coordinates and iterate. The noisy affinity is at least the raw affinity by Cauchy and at most $e^\eta$ times the raw one for a single copy, $e^{2\eta}$ for two. Apply the two Hölder comparisons after (4) at finite $U$ and (3) or the swap identity at full precision to obtain (10).

For contrast, in the Gaussian **crossing** experiment of §3 one could first couple latent signals. Given $X=x,X'=x'$, let $h,h'$ have any coupling of their respective conditional laws on the other crossings. By Gaussian integration and Cauchy the affinity between $P(Y\mid x)$ and $P(Y\mid x')$ is at least the conditional mean of $e^{-\beta\|h-h'\|^2/8}$. The mean square of the actual conditional affinity over independent $x,x'$ is the swap affinity. Thus a large mean of this exponential would suffice. Any failure of that coupling lower bound supplies no lower bound on $G$. The predictors in (10) compare mixtures directly.

Main and open PR searches for Wilson Gaussian noisy affinity Hellinger spanning tree returned no matches. The remaining task is to control the cumulative prediction changes on all cycles. The finite-precision price alone gives no heat upper at physical scale.
