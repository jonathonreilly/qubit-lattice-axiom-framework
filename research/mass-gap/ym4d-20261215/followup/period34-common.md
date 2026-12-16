# CP34. Compare the two ordinary periods before taking a pressure limit

16 December 2026 UTC. Exploratory follow-up to [CT34](collar34.md), [P34H](period34-high.md) and [UT34H](tensor34-high.md). Use their stated unseeded Wilson inputs, including [AN34 §3](scalar34.md) on time-odd sums. We do not use either asymptotic formula for the coefficient of the mean action. This calculation uses the same deterministic local coordinates at the two periods. It needs no equality in law of samples from them.

On the isotropic SU(2) torus with probability Haar, put $\lambda=\sqrt\beta$ and use the true transfer $\mathcal R$ divided by its Perron top. For every even $n,u\ge4$ and $\beta\ge2$ we obtain
$$
 \log\operatorname{Tr}\mathcal R^u
 \lesssim \left(\frac{n}{\min(n,u,\lambda^{21/40})}\right)^3 . \tag{1}
$$
Here and below $\lesssim$ includes fixed powers of $\log(2\lambda)$ or of the corresponding running parameter. Thus for $n,u\ge\beta^{21/80}$ the power is $n^3\beta^{-63/80}$. The upper bound also holds for the commuting flat-neutral projection. The new step is to keep the small conditional mean of an antisymmetric color contraction when squaring the residual. Direct Cauchy on an annular error against the entire residual would give a term of order $\lambda^{-1}w^{-2}$, too large for (1).

## 1. Two-period estimate

Use $z$ for the current square root of the coupling, and let
$$
 e_b(z)=\frac{z^2\mathbb E_{n^3\times b}H_W}{n^3b}.
$$
We claim that uniformly for every integer $q\ge1$, even $n,w$ with $n\ge w$ and $\sqrt z\le w\le z^{21/40}$, for sufficiently large $z$,
$$
 |e_w(z)-e_{qw}(z)|\lesssim w^{-4}+z^{-21/10}.                   \tag{2}
$$
Place the same marked orientation in each box. Use a dyadic radius $R\asymp c w$ with small fixed $c$, at a centered good offset as in QW21. The two boxes use identical templates and infinite Green kernels. Let $L$ be the dyadic floor of $z^{1/5}$. It is much smaller than $R$. All the working patches and lifts below fit in either torus. We can decrease fixed constants in the radii at will before fixing the lower threshold on $z$.

The following details explain how the estimates are applied below their original statement margins. In [CT34 §6](collar34.md), choose the reduced scale a small constant times $\sqrt z$ since all periods are at least $\sqrt z$. This yields the square-root rectangle cost for all required constant multiples of that reduced scale. Subdivide into a bounded number of pieces as necessary for embedded sides through $\min(\sqrt z,C R)$, choosing $C c<1/4$ for the fixed patch constant. No length-$\sqrt z$ loop is requested in a period too short for it. For sides $s\le C R$ the scaled chord cost is at most $\lesssim s$ by subdivision at that reduced scale, since $s^2 z^{-3/4}\lesssim s$ here. The large-shell calculation [UT34H §2](tensor34-high.md) uses only these moment bounds, the centered offsets and the embedding of the involved patches. For its inner radius take a dyadic $t\asymp c'\sqrt z\le R$, where $c'>0$ is fixed sufficiently small compared with $c$. The only use of the previous lower endpoint on $t$ there is its order of magnitude and the bound for the inner residual. We have $\alpha(t)\lesssim z^{-3/4}$ at any required fixed order by P34H (H3) with the reduced scale, and $\|A_i(t)\|_2\lesssim z^{-1}$ by CT34 (8) at this good offset. In particular $R\alpha(t)\lesssim z^{-9/40}$. This use of the one-shell proof does not assume the larger volume needed for the final tensor statement of UT34H.

In the actual outer frame write the residual (H2) as
$$
 A_i=C_i+N_i+E_i,\qquad C_i=A^{[L]},\qquad N_i=\langle q_R,F^G\rangle .
$$
Thus $C_i$ contains just the local terms at distances $1+|x-i|<L$, $N_i$ is the original annular linear term, and the error contains all other terms. The names are scalar for a fixed color. In each period,
$$
 \|C_i\|_2\lesssim z^{-1},\qquad
 \|E_i\|_2\lesssim z^{-11/10},\qquad
 \|N_i\|_2\lesssim R^{-2}+z^{-11/10}.                             \tag{3}
$$
For the first two use UT34H (3) on each dyadic shell with this $t$. The tail costs
$z^{-1}L^{-1/2}+z^{-9/8}+Rz^{-1}\alpha(t)$ up to logs. Include the real errors $O_{\log}(R/z^2)$. For $N_i$ the lower- and upper-path changes on the full annulus have the same estimate with $L$ replaced by $R$. On their symmetric average use AN34 (7) on the $O(R)$ rows, so the coefficient-norm contribution is $O(\sqrt R\,R^{-5/2})$. Within each row the angular difference is a difference of the two path changes. Use UT34H (3) with the row multiplied by $R$ and undo that factor before taking the squared sum. Its cost is at most the same annular bound times $O(R^{-1/2})$. Work on the actual period of each orientation, taking $c$ small enough for the twice-length test of AN34 (7). This proves (3).

## 2. The annular multiplier and the vanishing contraction

The annular term in its **original** frame does not see any raw edge in a small box about the mark, say radius $R/2048$ for large $R$. Indeed its face bases have distance at least $R/2$. In the bit-order tree of [W11.2](signed11.md), during a segment at bit scale $d\ge R/64$ each transverse coordinate lies on a seam of spacing $d$. Its distance from the corresponding central coordinate is at least $d/8$ by the good offset. During smaller bits every remaining displacement is less than $R/32$ in each coordinate, so a path ending on the annulus stays out of the central box there too. The bounded offsets from the elementary faces do not change this conclusion. In this argument the replacements by straight time trunks were used only for estimating the second norm. They need not avoid this box.

We show
$$
 |\mathbb E[C_i N_i]|\lesssim z^{-11/10}\|N_i\|_2 .             \tag{4}
$$
On the core, use the signed swaps in UT34H §4 to replace $z C_i$ by a quadratic polynomial in the outer framed scaled imaginary faces. Its absolute coefficient sum is $\lesssim L^2$, and its second-norm approximation error is $\lesssim L^4/z$. There are no constant terms. Every monomial group is a contraction of two color vectors by a cross product against the deterministic test color. In fact the derivative of $(\operatorname{Ad}_V-I)c_0$ is $2\,\operatorname{Im}V_{\rm lin}\times c_0$, and the derivative of $\operatorname{Ad}_V(c_0\times\operatorname{Im}U)$ is $c_0\times\operatorname{Im}U_{\rm lin}$. The linearized signed lists are identical for the three colors. The deterministic Wick contraction between the two factors is therefore **zero**, since the covariance is scalar in color. This is a statement about each row. Simply centering the final action would not remove its mixed term.

Apply UT34H (8) to the quadratic polynomial with $N_i$ as multiplier. Center the inner radius-$t$ row at the first face of each monomial. All varied links miss the support of $N_i$ by the preceding geometric observation, choosing $c'$ small and $L/R$ small. The two targets and the swap lists lie in a common outer dyadic cell of side $O(L)$ by the offset. The inner tree centered at the first face also has common suffix scales $O(L)$ for the two targets. The resulting second-norm error per monomial, before multiplying by $N_i$, is at most
$$
 O_{\log}(z^{-3/4}+z^{-1}\sqrt L).
$$
Indeed use the fourth norm of the inner residual times a fourth norm of the other face, the bounded Green path sums on the differentiated color, and the direct insertion estimate of UT34H (8). No derivative falls on $N_i$. Thus the mixed pairing for $z C_i$ costs at most
$$
 \lesssim [L^4/z+L^2(z^{-3/4}+z^{-1}\sqrt L)]\|N_i\|_2
 \lesssim z^{-1/10}\|N_i\|_2,
$$
as claimed. All identities are on finite compact spaces, and the estimates use ordinary unconditional moments. They also apply to bounded exterior multipliers, without any pointwise conditional claim.

## 3. Cancel the local terms

Since $R\gtrsim\sqrt z$, (3)–(4) imply
$$
 \mathbb E A_i^2 = \mathbb E C_i^2+O_{\log}(R^{-4}+z^{-21/10}).   \tag{5}
$$
In particular the square of the annular term costs $O_{\log}(R^{-4}+z^{-22/10})$, and the mixed term has the bound (4) even if $R\asymp\sqrt z$.

Write $B=z^2(1-\operatorname{Re}U_i)$ for an elementary action, now summing the three color rows in QW21.1. The exact mean formula is
$$
 z^2(\mathbb E B-3/4)
 =\tfrac12\sum_{\rm colors}
 [z^2\mathbb E A_i^2+z^2\mathbb E D_{ii}-z^2 a_R]
 +\tfrac12\mathbb E B^2 .
$$
The deterministic $a_R$ is identical in both periods. Truncate $D_{ii}$ to the core for $O_{\log}(L^{-1})$ in these scaled units by UT34H §1. Use (5) and replace the remaining expression, except the deterministic $a_R$, by the same degree-four polynomial as in UT34H §4. Its absolute coefficient sum is $\lesssim L^4$. The replacement errors are $\lesssim L^4/z+L^3/z+z^{-2}$ in first norm. In the squared core term use $\|z C_i\|_2\lesssim1$ before multiplying the error by the sum of the two factors.

For the polynomial's **expectation**, UT34H (8) can use the stronger inner second norm from CT34 (8) at $t$. At each contraction the other factor is a monomial of degree at most three, bounded in second norm by H17.3. Thus the first bracket of that identity costs $\lesssim z^{-1}$ in the pairing, the second $\lesssim\sqrt L/z$. Iterate only the deterministic contractions, with at most four factors. Summation costs $\lesssim L^4\sqrt L/z\lesssim z^{-1/10}$. The resulting deterministic Gaussian expectations agree in both periods, including orientations and all finite signed lists. Subtract the formulas, divide by $z^2$ and sum over the six orientations. This proves (2). No rate of convergence of the individual coefficients or pressure derivatives is required.

**More general subtraction.** The same proof of (2) compares any two tori with all even periods at least $w$, using the same $R$ and centered templates, since neither the marked calculation nor the subtracted coefficients use the aspect ratios. In particular one torus may be chosen with very large equal periods. Taking the largest available even $w$ at most $z^{21/40}$ gives an error $\lesssim p^{-4}+z^{-21/10}$ when the shorter side $p$ of the smaller torus is at least $2\sqrt z$. For $p\le 2\sqrt z$ CT34 (9) directly bounds the difference from $9/2$ of its summed mean by $O(\log^C(2p)p^{-4})$ for growing $p$, and $1/z^2$ is itself $O(p^{-4})$. The latter logarithms can be taken at the reduced scale since the proof of CT34 (9) uses only fixed orders, the scales and the powers of logarithms up to that point. Thus with UT34H (10) on the larger torus one gets
$$
 e=9/2+d/\beta+
 O\!\left(\log^C(2\min(p,\sqrt\lambda))\,[p^{-4}+\lambda^{-21/10}]\right) .  \tag{6}
$$
Here we restored $z=\lambda$ and $e=\beta\mathbb E H_W/|\Lambda|$. Bounded smaller sides are covered by H17.3. This corollary uses the action coefficient in UT34H. The heat result does not.

## 4. Integrate and test the scale

Let $b_*=\min(n,u,\lambda^{21/40})$ and take $w$ to be the largest even integer at most $b_*$. If $w<\sqrt\lambda$ use CT34 (0), since rounding can lose only a fixed factor here. Otherwise integrate at fixed $n,w$ up to $z'=w^2$ in square-root coupling units. For every $z\in[\lambda,z']$ one has $\sqrt z\le w\le z^{21/40}$. As in [P34 §5](period34.md),
$$
 \partial_{\log(z^2)}\big[\log\mathcal Z_w(z)-q^{-1}\log\mathcal Z_{qw}(z)\big]
 = n^3w(e_{qw}(z)-e_w(z))
$$
for the unnormalized Wilson partitions. Integrate (2) first, then let $q\to\infty$ at fixed cutoffs and use normalized heat monotonicity. At $z'$ apply CT34 (0) with $\sqrt{z'}=w$. This gives
$$
 \log Z_u(\lambda)\lesssim n^3(w^{-3}+w\lambda^{-21/10})
                  \lesssim n^3 w^{-3}.
$$
The $w^{-4}$ integration costs at most another logarithm. The last inequality uses exactly $w^4\le\lambda^{21/10}$. Bounded couplings are covered by H17.2's proof. This proves (1).

The massless scalar nonzero oscillators of P34 obey the stronger $\log Z_u\lesssim(n/u)^3$ already. The possible normalized heat, rank and independent-circle cost here are still exponential in spatial volume at fixed coupling after undoing the logarithm, as in P34 §6. In particular small per-site errors are insufficient for a growing physical period. A next problem is to keep cancellation when both terms in the covariance are on outer annuli, or to compare the two periods without first bounding the whole squared annular term.

[Diagnostic](period34-common.py) and [output](PERIOD34-COMMON.txt) test the color contraction, path exclusion and powers. The integrating lead wrote this extension. The source and search scope is as in [CT34](collar34.md), [UT34H](tensor34-high.md) and [the primary readings](sources34.md). OpenAI GPT-6.3 Astra at max throughout the research. Same-family arguments and finite tests only. No independent verification, matched construction, vacuum uniqueness or positive physical edge.

The common-period researcher checked the two-period argument, annular support, cancellation and scales in the same model family. The lead ran the linked diagnostic. The finite checks are separate from this review.
