# LS234. Long path products under the squared loss of any slow Wilson signal

28 December 2026 UTC. Isotropic pure SU(2) Wilson law in four dimensions, probability Haar, action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$, $\beta\ge1$. Use the ordinary tori or arbitrary pinned regions of [PC227](alternate227.md) with all incident faces. Write $P_i$ for conditional averaging at a free link, $h_i=1-P_i$, $H=\sum_i h_i$, $g_i=h_i f$, $D(f)=\sum_i\|g_i\|^2$.

Let $f$ belong to the **whole** spectral subspace $1_{[0,t]}(H)$, $0\le t\le1$, with $D(f)>0$. Sample the field and a link $i$ with joint weight $|g_i|^2/D(f)$ against the Wilson law and counting measure. For each $i$ specify a deterministic list of at most $r$ paths with at least $k$ free links each, using no free geometric link twice anywhere in this list. Signs, base points and all shared vertices are allowed. Write $Y$ for the path products and $E$ for the untraversed links. Then in total variation
$$
 \boxed{\quad
 \|\mathcal L(i,E,Y)-\mathcal L(i,E)\otimes{\rm Haar}^{\otimes r(i)}\|_{\rm TV}
              \le C r\,e^{-ck/\beta} . \quad}                       \tag{1}
$$
Here $r(i)$ is the actual number of products in the list, and the right-hand experiment retains the actual tilted marginal of $(i,E)$. The bound also holds with density $|f|^2/\|f\|^2$ and one fixed list. Constants are absolute. This is an average over the sampled link and exterior, with no lower cutoff on $D(f)$ and **no** relative conclusion at each rare individual exterior. In particular at $k\gtrsim m$ with $\beta\asymp\log m$ the error goes to zero faster than any inverse power of $m$ for polynomially many paths.

[PH203 (1)](paths203.md) controls the ordinary conditional law, and [CT230 (2)–(4)](charge230.md) treats charged products with a first-moment tail for the actual score endpoints. Here the loss may read all traversed links. We remove that tail for a spectral band and take the supremum over arbitrary bounded functions of the joint products, including tests with trivial net charge.

## 1. A local energy estimate with no boundary cost

Let $A=\sum_{j\in J}h_j$ for **any** subset of the links. The closed degree of the noncommutation graph is at most $d_*=19$ since distinct noncofacial updates commute. Put $C_*=2d_*^2$, $s=1/(8C_*)$. Then
$$
 \|e^{sA}e^{-2sH}\|_{\rm op}\le1,\qquad
 \sum_i\|e^{s A_i} h_i f\|^2
      \le \frac{e^{4st}}{(1-2C_*s)^2} D(f)                         \tag{2}
$$
where each $A_i$ uses its own arbitrary subset. The first estimate requires no restriction on $f$.

For the proof write $\operatorname{ad}_X Y=XY-YX$. In the expansion of $\operatorname{ad}_A^l h_i$ every next index must belong to the closed neighborhood of a previously chosen index including $i$, or its commutator vanishes. Thus at most $(2d_*)^l l!$ words per initial $i$ suffice. Each fixed leftmost or rightmost index can occur in at most $C_*^l l!$ words summed over $i$, because $i$ is within $l$ graph steps and hence has at most $d_*^l$ choices. Count absolute multiplicities. For $l\ge1$ a word in a quadratic pairing with $y$ costs at most $\|h_{\rm first}y\|\|h_{\rm last}y\|$. Thus
$$
 |\langle y,(e^{uA} H e^{-uA}-H)y\rangle|
              \le \frac{C_*u}{1-C_*u}\langle y,Hy\rangle
                        \qquad (0\le u\le s).
$$
For $y=e^{uA}e^{-2uH}x$ differentiate $\|y\|^2$. Since $A\le H$ and twice the fraction is at most one, this derivative is nonpositive. This proves the first assertion.

For $\operatorname{ad}_H^l h_i$ bound each word applied to $y$ by $\|h_{\rm last}y\|$. Cauchy at each initial index followed by the last-index count gives
$$
        \left(\sum_i\|(\operatorname{ad}_H^l h_i)y\|^2\right)^{1/2}
              \le C_*^l l!\sqrt{D(y)}
$$
including $l=0$. Apply the first assertion of (2) with $A_i$, then sum the series for $e^{2sH}h_i e^{-2sH}$ in this direct sum on $y=e^{2sH}f$. Now $D(y)\le e^{4st}D(f)$. This proves (2) without any common invariant subspace for individual projections. All expansions are at finite size.

This uses the connected-commutator count of Itai Arad, Tomotaka Kuwahara and Zeph Landau, [Theorem 2.1 and §3, (19)–(21)](https://arxiv.org/pdf/1406.3898). Their local-interaction estimate uses an operator norm and the summed strength of the touching terms. The two end indices above pay the full energy form even when the subset boundary is extensive. Only projections and bounded noncommutation degree were used here.

## 2. Common refreshed links

First select a set $J$ of private links, no two cofacial, with at least $l$ in each path. For general lists one may take $l\ge c_0 k$ when $r e^{-c_0 k}$ is sufficiently small. Indeed give links independent continuous uniform priorities and take the strict local minima in their closed neighborhoods. In each path greedily extract at least $k/d_*^2$ links with disjoint closed neighborhoods. Their selection events are independent of one another with probabilities at least $1/d_*$. The chance of fewer than half the guaranteed mean is exponentially small in $k$ by applying Markov to the exponential of minus the count. A union bound suffices, allowing smaller $c_0$. Otherwise (1) follows trivially by increasing $C$. The selections can be fixed before seeing the field.

Condition on all links off $J$. The private links now have independent Haar tilts with different poles and strengths $\xi\le6\beta$. Their inverses have the same form. If $j$ private links of one product are freshly integrated, its law differs from Haar in total variation by at most $C e^{-j/(1+4\beta)}$, uniformly in every fixed intervening factor. Here are details. In dimension $d\ge2$ the Fourier scalar at identity pole is $I_d(\xi)/I_1(\xi)$ by the radial character integral, where $I_d$ is the modified Bessel function. Indeed integrate $\sin\theta\sin(d\theta)e^{\xi\cos\theta}$ by parts to get $d\int \cos(d\theta)e^{\xi\cos\theta}d\theta/\xi$ on $[0,\pi]$. The tilt zero gives zero. For $\xi>0$,
$$
 \frac{I_{\nu+1}(\xi)}{I_\nu(\xi)}
    = E_\nu x,\qquad d\mu_\nu(x)\propto e^{\xi x}(1-x^2)^{\nu-1/2}dx,\quad -1<x<1.
$$
For example the cosine integral divided by $\pi$ has series $\sum_{h\ge0}(\xi/2)^{2h+\nu}/(h!(h+\nu)!)$ by expanding the two exponentials in $e^{\pm i\theta}$. Expanding the normalizer and integrating even powers by the beta integral gives a constant times $\xi^{-\nu}I_\nu$, whose logarithmic derivative is the ratio. As $\nu$ increases by one, the expectation of $|x|\tanh(\xi|x|)$ decreases by the decreasing reweighting $1-x^2$. At $\nu=1$ integration by parts gives $3E_1x=\xi E_1(1-x^2)\le2\xi(1-E_1x)$. Thus each ratio for integer $\nu\ge1$ is at most $4\beta/(1+4\beta)$. Multiplication by fixed matrices of the representation preserves norms. By the SU(2) character expansion the density error in supremum is at most
$$
                \sum_{d\ge2}d^2 e^{-(d-1)j/(1+4\beta)} .
$$
Equivalently, move all fixed factors to one side using centrality of the pole-removed laws and use the sine series in the radial variable. For $j\ge1+4\beta$ sum the geometric tail with quadratic coefficients. For smaller $j$ bound total variation by one.

For a bounded test $F$ of $(E,Y)$ let $\bar F$ denote its average over independent Haar products at fixed $E$. A decisive point is that the two sides below each have the same conditional law. With $A=\sum_{i\in J}h_i$ and $p=1-e^{-s}$, independently choose two Bernoulli-$p$ subsets $R,S$ of $J$. Then $e^{-sA}=E P_R$ since the updates commute on $J$. Denote multiplication by $M$. For $I=R\cap S$,
$$
   P_R M_F P_S=P_{R\setminus I}\, M_{P_I F}\,P_I P_{S\setminus I}.
$$
Each path has at least $l$ trials for simultaneous refresh, each of probability $p^2$. With $\|F\|_\infty\le1$, average the product total variation bound over the trials to obtain
$$
 \|e^{-sA}M_{F-\bar F}e^{-sA}\|
      \le Cr(1-p^2(1-e^{-1/(1+4\beta)}))^l\le Cr e^{-cl/\beta}.
                                                                    \tag{3}
$$
For a product of event indicators with $E_j$ depending only on the $j$th product and exterior, if the Haar probabilities are at most $q_j$ uniformly over the exterior, independence of private variables and masks across distinct products gives the sharper order
$$
 0\le e^{-sA} M_{\prod_j 1_{E_j}} e^{-sA},\qquad
 \|e^{-sA} M_{\prod_j 1_{E_j}} e^{-sA}\|
       \le \prod_j \min(1,q_j+C e^{-cl_j/\beta}).                   \tag{4}
$$
Here $l_j$ counts the private links in path $j$. Apply (3) between $e^{sA_i}g_i$ on both sides at each endpoint, then sum (2). For $f$ itself use $\|e^{sA}f\|\le e^{2st}\|f\|$. This proves (1). The same reasoning gives (4)'s product bound times an absolute prefactor under either weighting.

For [CT230 (4)](charge230.md)'s score endpoints, the same exponential moment (2) holds up to bounded factors when the chosen links in $A_i$ are off the endpoint and its cofacial neighbors. The score map commutes with these updates and is a contraction by conditional orthonormality. This holds on direct sums with bounded endpoint multiplicity, also when the subset varies with the endpoint. CT230 §1's plane argument works with $s$ in place of one since $e^{-2sA_r}\le(1+2s A_r)^{-1}\le1-[2s/(1+2s)]h_j$ in that argument. Its single block loss still exceeds $c_s/\beta$ by the two projection inequalities there. Consequently sandwiching its selected product with the two exponential weights removes the additive polynomial tail in CT230 §2 for **band** inputs. This uses $D(f)$ normalization. A first spectral moment alone was not used.

## 3. What this rules out at physical sizes

On an $n^4$ torus take all $n^3$ straight windings of one orientation. Choose private links as above. If the squared product distance to the set of flat fields is at most $\epsilon n^2$, their half traces $x_j$ satisfy
$$
                  \sum_j |x_j-x_*|^2\le\epsilon n^3
$$
for one common $x_*\in[-1,1]$. Indeed parallel windings on a flat field are conjugate, and telescoping products and Cauchy cost at most $n$ times the squared link distances. Haar half trace has density at most $2/\pi$. Use a fixed net of narrow intervals so at least half the traces lie in one interval of Haar mass below $1/32$ when $\epsilon>0$ is sufficiently small. For $n/\beta$ sufficiently large (4) costs at most $(1/16)^{n^3/2}$ for each specified half, paying at most $2^{n^3}$ choices. Thus this tube has probability at most $C e^{-c n^3}$ under either weighting. This excludes concentration on the narrow regular toron tubes of [TC234b](toron234b.md) when the side grows at least proportionally to $m$ at logarithmic running. The flat connection used for comparison can depend on the field.

There is a stronger local exclusion. In any prescribed four-cube of side length $R$ with all links free, choose $L\ge cR^4$ disjoint elementary squares with a private edge each, no two private edges cofacial. Use separated translates at pitch four, for sufficiently large $R$. For every prescribed background, the probability under either weighting of squared distance on these links to its **gauge orbit** below $\epsilon R^4/\beta$ satisfies
$$
                             \Pr\le C e^{-c R^4}.                    \tag{5}
$$
To see this, use the angle $\theta\in[0,\pi]$ of each face product. Given a refreshed private edge its density in $\theta$ is at most $C\sqrt\beta$ uniformly in the pole. In detail for $a=1+\xi$ the density on the sphere with pole $y_0$ is bounded by $C a^{3/2}e^{-ca|y-y_0|^2}$ by integrating a cap of radius $1/\sqrt a$ for the normalizer. At polar angle $\theta$ write $u=\sin\theta$, $u_0=\sin\theta_0$. Integrating over directions bounds the angle density by
$$
        C a^{3/2} e^{-ca(u-u_0)^2}\frac{u^2}{1+a u u_0}.
$$
Indeed the angular integral on the unit two-sphere uses uniform cosine. Split $u\le2u_0$ and its complement to get $C\sqrt a$. Thus a prescribed angle window of radius $\eta/\sqrt\beta$ costs at most $1/2$ on refresh for small constant $\eta$. Let $N$ count the failures to hit their prescribed windows. Instead of a union bound, sandwich the product $2^{-N}$ as in (4). Each private edge contributes at most $1-p^2/4$, by conditioning on its simultaneous refresh. Hence $E2^{-N}\le C(1-p^2/4)^L$. The angle is distance to the identity on the unit sphere and is gauge invariant, so on the event in (5), $N\le4\epsilon R^4/\eta^2$ by telescoping on the disjoint squares. Choose $\epsilon$ small and apply Markov's inequality. The result permits a union over $\exp(cR^4/2)$ prescribed orbits. Conditional on arbitrary pins the backgrounds may be selected using the pins.

The $g_i$ versions of both exclusions pass qualitatively to [RG233 (3)](resolvent233.md)'s resolvent velocities. Omit any squares or windings containing the sampled link $i$ before counting successes, losing at most one product. Distance to a common background still implies the remaining test. The resulting event omits $i$, so $|b_i|^2\le P_i|g_i|^2$ for the score coefficient transfers the upper to $q_i b_i/\sqrt6$. RG233 (8) then gives $o(W)$ on the event for $v$, at $X\ge cD(f)$ and $F=o(X)$. This does **not** transfer the exponential rate or control the signed Hessian after multiplication by $\beta$.

## 4. Covariant variation under the actual resolvent

In fact for these $v$ one has
$$
 E\sum_{x,\mu,\nu}|\operatorname{Ad}_{U_\mu(x)}v_{x+\hat\mu,\nu}
                                  -v_{x,\nu}|^2\ge c'X/\beta .       \tag{6}
$$
Here $c'>0$ may depend on the fixed interior share, and zero extension is used in the box. [CT230 (5)](charge230.md)'s proof for the conditional score uses independence from the very link varied. This independence is unavailable for the resolvent, and its approximation error need not be $o(X/\beta)$.

For $i=(x,\nu)$ of positive weight place $M$ fixed pairs of squares within distance $O(M)$, avoiding $i$, with one private edge per square as above. Each pair has a common base and uses two disjoint coordinate planes. Choose the private edges opposite that base, one in each square, so they are noncofacial. Translate the pairs at pitch four along a positive coordinate starting four units from $x$. For a pair with imaginary holonomy parts $a,b$, call it good if both have distance at least $\epsilon/\sqrt\beta$ from the line of the other. For two simultaneous private refreshes the failure probability is at most $C\epsilon$. Given the other holonomy choose one imaginary unit perpendicular to its imaginary part and to the tilt pole's imaginary part. The scalar projection of the first quaternion on that unit has density bounded by $C\sqrt\beta$. Indeed apply the angle-density proof above with this unit as the polar axis and use $|d\cos\theta/d\theta|$ bounded below around zero projection. Exchange the pair and use a union bound. Zero imaginary part has probability zero. Fix $\epsilon$ so success probability is at least $1/2$.

Consequently the event $E_i$ of no good pair costs at most $C(1-p^4/2)^M D(f)$ after summing the $|g_i|^2$ weights by the same two-mask argument. Since $E_i$ omits $i$, take $M$ sufficiently large but fixed to leave at least $W/2$ outside $E_i$ under $|v_i|^2$ summed over $i$, using the score comparison above. These neighborhoods fit eventually.

For any color $w$ at a good base the two squared adjoint changes sum to $4(|a\times w|^2+|b\times w|^2)\ge2\epsilon^2|w|^2/\beta$. The smaller nonzero eigenvalue of $aa^*+bb^*$ is at least $|a\times b|^2/(|a|^2+|b|^2)$ by determinant over trace on their span. Use $w$ equal to $v_i$ transported from $x$ to that base. Telescope each resulting loop with its outgoing and returning stem by isometries. The sum of the two squared changes is bounded by $C_M$ times the sum of the same-orientation squared differences in this fixed neighborhood. Each difference occurs in only boundedly many neighborhoods at fixed $M$. Summation proves (6).

## 5. A matching exclusion and its limitation

At finite spatial side first take stationary time for the true Wilson kernel $K$ with both spatial half weights and time links integrated. The transition is $K(x,y)\psi(y)/(\lambda_0\psi(x))$ against probability Haar and the marginal is $\psi^2$ for its positive unit Perron function. On one row use $r$ disjoint-link paths as above. If $\epsilon=C r e^{-ck/\beta}$ is sufficiently small, their product law given both adjacent rows and all nonprivate links of the intervening slab has density $1+O(\epsilon)$ against product Haar. This follows from the private-link proof above with every private link refreshed, multiplying the density bounds, since $\prod_j(1+Ce^{-cl_j/\beta})\le\exp(\sum_j Ce^{-cl_j/\beta})$. Restore the time links when conditioning so the Perron factors telescope at the outer rows and the two half weights give the full middle action. Integrating out the extra conditioning leaves the same bound given just one adjacent row, and also unconditionally.

Thus **every** centered function $F(Y)$ of stationary second norm one satisfies
$$
                         \|T F\|_\infty\le C\epsilon                 \tag{7}
$$
for this normalized transfer. Subtract the unconditional density inside the conditional integral and use Cauchy with the unconditional lower density. All angular resolutions are allowed. The estimate applies to all simultaneous parallel windings when their count obeys the error bound. At logarithmic running, local lists of polynomially many disjoint unsmeared paths each of fixed positive physical length therefore cannot give a nonstatic match from bounded raw row norms, even allowing arbitrary nonlinear readings of the list. The bounds are local in the listed paths and survive taking spatial size large first. Repeated use of the products after they are formed is free. Two paths may not use the same private rotation as independent labels.

Small overlaps remain decisive. As a control take a stationary fair sign with next-sign conditional mean $\rho S$, and at each step draw a fresh SU(2) mark given the sign with density $1+\epsilon S h(y)$, $h=\operatorname{sign}\operatorname{Tr}y$. The joint transfer on the sign and mark is reversible and positive semidefinite. The mark has Haar law and conditional density within $\epsilon$ even given every sign. Yet $T^w h=\epsilon\rho^w S$ for $w\ge1$. The ratio over another $m$ steps is $e^{-4}$ for $\rho=e^{-4/m}$ and tends to one for $\rho=e^{-1/m^2}$, however small $\epsilon>0$ is. Thus (7) alone fails the required discrimination. In particular it gives no loss ratio after normalizing a surviving vector. Nothing here settles [GA30.5](activation30.md), an unselected simple vacuum or a nonzero total match.

## 6. Common labels and costs

Reused [the two source records](reading228.md). In the [OpenAI build texts](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints) read Euclidean intro.tex 76–125 on common labels and the square direct sum, Arithmetic main.tex 2023–2070 on fractions of corrections and their entropy, Adelic main.tex 412–460 on summing local gaps against a height and Simultaneous main.tex 959–1006 on opposite corrections before taking a midpoint limit. In the Dedekind zeta application main.tex 6080–6136 the clause selected after lowering can differ from the active one before lowering. Uniform errors precede the pressure supremum. Here (3) allows the maximizing bounded test to change at every loss label and exterior. The two masks enter through their common intersection. Sharing the two refresh masks would replace $p^2$ by $p$ and change the operator. There is no modular flat, divisible error or height estimate used here.

Separately [Levent Alpöge's outline](https://alpo.ge/remark.pdf) p. 3 note 4 and p. 4 items 8–10, 12, 14–16 distinguish the iterated theta chain, multiplicity, costs and the common Bessel period with further averaging. The [December source distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [verification record](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) concern the separate Alpöge–Anonymous–Claude work. Read [unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P) M62381 lines 36–86 on the integer range, M98999 lines 46–80 on the positive tail and M71675 lines 45–62 on the arithmetic and finite-alphabet hypotheses. No archive comparison, Lean replay or use of an arithmetic conclusion. The Wilson common averaging in (4) really multiplies uniform bounds over disjoint private labels on the same field, at cost $l_j$ links and two independent masks per product. For a repeated label $Y,Y^{-1}$ the product is exactly one. On $a$ independent stationary replicas, (7) tensorizes to $(C\epsilon)^a$ in second norm on the product of the centered path spaces, with Perron divisor $\lambda_0^a$. Arbitrary jointly centered inputs can still use only one slot. For bounded reads of modulus at most one, estimating the mean of an $a$-fold product to absolute error $\delta$ and failure probability $\eta$ takes at most $\lceil1/(\delta^2\eta)\rceil$ independent trials with $a$ exact replicas each by Chebyshev. At a nonzero mean $\mu$ replace $\delta$ by $\delta|\mu|$ for relative error. This neither supplies exact samples nor estimates a supremum by testing one chosen mark.

**Decision.** The true low band cannot concentrate its update loss in the narrow tubes of TC234b at physical sizes. Long unsmeared disjoint products are also poor matching coordinates. Neither fact excludes the same local cancellation in fields with typical short-distance noise. Test the signed term on the complement of (5), retaining any order-$1/\beta$ error under the actual resolvent. For matching, retain genuinely overlapping paths or smoothed observables and test normalized returns after the surviving component is selected. Searches on main de138ed5e845d9bce916d6c91d4e20b413fc55f6 and open PRs on Wilson imaginary time, loop laws and heat-bath Hessians found no further input. [Finite controls](strings234.py). Same-family derivation and adversarial reading, no independent verification.
