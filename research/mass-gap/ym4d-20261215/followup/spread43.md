# SP43. A rectangle iteration with one auxiliary axis

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, spread43. Working argument on [FW43](fan43.md), [CW36](charge36.md), [FK36](fock36.md) and [AR28](arithmetic28.md). The starting comparison of spread and unit windings is Lead43's. Only the finite Wilson measure and its actual transfer are used here. No empirical or continuum input, independent review or formal verification.

## 1. Claims and assumptions

Use the ordinary periodic four-dimensional isotropic pure Wilson SU(2) law $Q$ at even side $n$, probability Haar, action $\beta\sum_p(1-\operatorname{Re}U_p)$ with half trace and quaternion chords. Let $Z_j$ denote the heat in FW43 §1, the trace of the physical transfer to power $j$ on the spatial $n^3$ cube divided by its Perron value to power $j$, with all flat charges. For the rectangle argument suppose $Z_{n/2}\le C_0$ for a fixed finite constant and $n\le\beta^2$. Set
$$
 a_k=\frac{k+2}{2(k+1)},\qquad t_k=\frac1{2a_k}=\frac{k+1}{k+2}
 \quad(k=0,1,\ldots).
$$
For each fixed $k$ and each fixed $\delta,\eta,q>0$, for all sufficiently large $\beta$, the following event has $Q$ probability at least $1-\beta^{-q}$. Simultaneously for all coordinate rectangles of positive integer sides with longer side $b\le\min(n/4,\beta^{t_k-\delta})$,
$$
                     |1-W|\le\beta^{-1/2+\eta} b^{a_k}.              \tag{1}
$$
Thus at each fixed exponent below one the straight rectangle chord has the perimeter square-root bound with arbitrarily small power loss. The required number of iterations is finite for fixed losses.

Consequently the conclusion of FW43 (1) extends to
$$
 \boxed{\displaystyle\liminf_{\beta,n\to\infty,\ n\ {\rm even},
       \ n\le\beta^{2-\epsilon}} Z_{n/2}\ge8}
                      \qquad(0<\epsilon<1).                        \tag{2}
$$
On bounded-heat sequences the stronger seven-sector statement of FW43 (10) also extends with the loss specified in §6 below. These statements give no neutral mass bound.

## 2. A transport estimate with bounded increments

In any axis take temporal gauge on the tested interval. Use the normalized ungauged transfer $R$ conjugated by its strictly positive Perron vector into a reversible Markov kernel with stationary law $\pi$. Its top eigenfunction before conjugation is gauge invariant by positivity and uniqueness. Closing a scalar gauge-invariant interval event of length $l\le n/2$ on $Q$ costs at most $C_0$ times the $L^2(\pi)$ operator norm of its restricted interval kernel. Indeed the remaining power with the gauge projector has trace norm $Z_{n-l}\le C_0$ by positivity, and $Z_n\ge1$ in the denominator. One may put all the gauge integration on the remaining arc, as in FW43 (2). A scalar event on the interval after this gauge choice need only be invariant under the residual simultaneous spatial gauge transformations. Bounds by unions of coordinate events can be used inside the positive kernel before closing.

Here is the numerical-radius argument used twice below. Let $K$ be positivity preserving and self-adjoint with norm at most one. Let $F$ be bounded real and $K_t=e^{-tF}Ke^{tF}$. If
$$
 |\langle h,K_t h\rangle|\le e^d\quad(\|h\|=1),\qquad d\ge0,
$$
then $|\langle h,K_t^j h\rangle|\le2 e^{jd}$ for each $j\ge1$. For $T=e^{-d}K_t$ and $|z|<1$ the inverse of $1-zT$ exists by similarity. With $v=(1-zT)^{-1}h$ the real part of $\langle h,v\rangle$ is at least $(1-|z|)\|v\|^2$. On $|z|=r$ its mean is one, so each Fourier coefficient has modulus at most one. Taking $r\uparrow1$ proves the bound as in CW36 §5. For either sign of $t>0$ with that same $d$, this controls the symmetric kernel of $K^j$ restricted to $|F_{\rm end}-F_{\rm start}|\ge u$ by $4\exp(jd-tu)$ in norm. Test on nonnegative unit vectors and bound the event by the sum of the two exponentials. In particular, when $|F'-F|\le H$ on the support of $K$, the quadratic form hypothesis holds with $d=t^2 H^2/2$ by symmetry, positivity and $\cosh x\le e^{x^2/2}$.

Consider $m$ consecutive identical blocks of length $s$ on an axis $x$, $ms\le n/2$. In each block take two unit transports $A,B$ along the block with the same endpoints on the axis. They may be functions of the block, equivariant at the endpoints. Require that reflected reversal replaces both by their inverses. For any $H>0$, replace $B$ by $A$ wherever $|A-B|>H$, calling the resulting transport $B_*$. Use the block kernel on slices with an auxiliary Haar unit quaternion $h$ advanced by
$$
                           h'=A^{-1}hB_* .
$$
It is a reversible Markov kernel for $\pi$ times Haar. Reversal of the stationary block reverses this update, and each fixed update preserves Haar. Since
$|\operatorname{Re}h'-\operatorname{Re}h|\le H$, apply the preceding argument to $F=\operatorname{Re}h$ and optimize in $t$. On a fixed path, writing $A_\Sigma,B_{*\Sigma}$ for the ordered products, the final scalar increment equals
$$
              \operatorname{Re}\big[h(B_{*\Sigma}A_\Sigma^{-1}-1)\big].
$$
Its modulus exceeds or equals half the chord with at least a fixed positive Haar probability by rotation invariance in $\mathbb R^4$. Test the lifted restricted kernel on functions constant in $h$ to bound the symmetric scalar kernel on the base. Closing the latter as above and discarding the clipped blocks by a union bound gives
$$
 Q\{|A_\Sigma-B_\Sigma|\ge u\}
 \le C C_0\exp[-c u^2/(mH^2)]
                  +\sum_{j=1}^m Q\{|A_j-B_j|>H\}.                 \tag{3}
$$
Only a scalar kernel is closed. In particular the additional Haar variable is never constrained to return to its starting value. The proof uses reversibility of the block rule, which an arbitrary fixed detour need not have.

## 3. Symmetric paths with few turns and the full derivative price

For a block of length $s$ in $x$ let its auxiliary transverse axis be $z$. All paths have nondecreasing $x$, zero starting and final height, nonnegative $z$ and no vertical edges at either end. For $s<4$ use the straight path. Otherwise let $D$ be the largest power of two at most $s/2$. Independently choose integers $h_d$ uniformly from $0,\ldots,d-1$ for each dyadic $1\le d\le D$. Start with height $h_1=0$. For $d=1,2,\ldots,D/2$ running over powers of two only, on $[d,2d]$ switch once from $h_d$ to $h_{2d}$ at a column uniform in $d,\ldots,2d-1$, independent of all other choices. Stay at height $h_D$ across $[D,s-D]$. Complete by reflected reversal of the first part. These instructions define an exact finite average. Each path is itself symmetric under reflected reversal, has $O(\log(2s))$ turns, length $O(s)$ and uses each link at most once.

Let $p_e$ be the path weight on link $e$. On $[d,2d)$ each horizontal edge has weight at most $1/d$ by the two uniform heights and independence of the switch. Each vertical edge has weight at most $1/d$ by the uniform column. The total expected edge count there is $O(d)$. The central horizontal part has length $O(D)$ with weights at most $1/D$. Hence
$$
                         \sum_e p_e^2\le C\log(2s).                \tag{4}
$$
The difference from the straight product $A$ costs the sum of $O(\log(2s))$ chords of coordinate rectangles of sides at most $s$. Insert a descent to zero and ascent back at each successive vertical change, cancelling any retracing. The resulting excursions over the horizontal runs compare separately to their straight bases by quaternion norm multiplicativity. The bound holds simultaneously for every path when (1) holds at that scale.

Let $Y$ be the weighted path average and set $B=Y/|Y|$ with $A$ at zero. Use the FW43 polynomial
$$
 U=Y\sum_{j=0}^{p-1}\binom{2j}{j}4^{-j}(1-|Y|^2)^j,
 \quad |U|\le1,\quad |U-B|\le(1-|Y|^2)^p .
$$
Here $p$ is a fixed positive integer. When all the paths are within $H_0$ of $A$, $|B-A|\le2H_0$ and $1-|Y|^2\le H_0^2$. The last bound uses the mean-square minimization property of $Y$. Both $B$ and $U$ have endpoint covariance, reversal symmetry and the same flat seam signs as $A$.

For $\beta\ge s$ the ambient quaternion derivative estimate sharpens FW43 (5) to
$$
 \sum_{\alpha\ne0}\frac{\beta^{-|\alpha|}}{\alpha!}
              |\partial^\alpha U|^2\le C_p\frac{\log(2s)}{\beta}.  \tag{5}
$$
In fact write $|Y|^2=Y\bar Y$ off the spheres as well and expand the fixed polynomial. This gives a bounded absolute coefficient sum depending only on $p$ times averages of words in at most $2p$ sampled paths and conjugates. Each link has multiplicity at most $2p$. In the square take two words with independent path draws, and let $J$ count the distinct unoriented links common to both. Any nonzero ordered derivative list of length $j$ in the paired term uses only the $4J$ common coordinates. For a specified list there are at most $(2p)^j$ choices of differentiated occurrences per word, each with norm at most one, using conjugation for reversal. After dividing by $j!$ for ordered lists and summing, the absolute paired nonempty cost is at most
$$
                \exp[4(2p)^2J/\beta]-1\le C_p J/\beta
$$
since $J\le C_p s$. Its average has $\mathbb E J\le(2p)^2\sum_e p_e^2$ by independent draws across the two words. This expectation is only over expansion indices at fixed unit links. Formula (4) proves (5). Estimating the squared norm on a single word before averaging would lose this gain.

## 4. Moving an averaged side across a rectangle

Let $1\le s\le b\le\min(n/4,\beta)$ and let $m\asymp b/s$ consecutive blocks partition a side of length $b$ in $x$, with lengths comparable to $s$. Use the preceding $U$ on each in the $xz$ plane. Let $F$ be a real coordinate of the product $\mathcal U$ of the $m$ polynomial transports. We will compare the product on two sides at distance $1\le l\le b$ in $y$. Use temporal gauge for $y$. All blocks are internal to a slice, with disjoint link sets since the vertical steps avoid the ends. For $L=\log(2\beta)$, (5) and AR28.1 with the rank-one return of FK36 §1 give
$$
 \left\|R(\Delta F)^2\right\|
       \le\exp[C_p m\log(2s)/\beta]-1
       \le C_p m L/\beta                                          \tag{6}
$$
when $mL/\beta=o(1)$, as will hold in the iteration. The notation is for the kernel with the indicated multiplicative mark, not the square of an operator. The product of the full derivative sums applies since each undifferentiated block has norm at most one and the coordinate projection can be taken last.

A different estimate suffices for a large single increment. For any real $r\ge2$,
$$
                \|R|\Delta F|^r\|^{1/r}
                            \le C_p m\sqrt{r s/\beta}.              \tag{7}
$$
Indeed a product telescopes, and the polynomial of one average has bounded derivative on the unit ball depending only on $p$. The resulting average of path increments satisfies FK36 (2) before summing the $m$ blocks, by convexity of the $r$th power and positivity. Total path lengths are $O(s)$. Equation (7) has the entire factor $m$, including possible correlation. With
$$
                     H=C'_p m L\sqrt{s/\beta},
$$
choosing $r$ of order $L^2$ and $C'_p$ sufficiently large bounds the norm of $R$ restricted to $|\Delta F|>H$ by $C e^{-c L^2}$. Let $K$ keep only the other steps. It is symmetric and positivity preserving with norm at most one. For $|t|\le H^{-1}$, symmetry, $\cosh(t\Delta F)\le1+C t^2(\Delta F)^2$ on the retained support and (6) bound the absolute quadratic form of $e^{-tF}K e^{tF}$ on unit vectors by
$$
                   1+C_p t^2 m L/\beta.
$$
Use §2 with $t=H^{-1}$ and both signs. We have $l t^2 m L/\beta\le C_p b/(msL)\le C_p/L$. The norm of the interval kernel with $|F_{\rm end}-F_{\rm start}|\ge H L^2$ is thus at most $C e^{-c L^2}$ on the retained steps. The sum over positions of a discarded step costs at most $C b e^{-c L^2}$ by the one-step norm and the unmarked contractions. This latter comparison is an entrywise union bound. There is no requirement that the restriction for one coordinate commute with a gauge projector.

Writing $\mathcal U_l$ and $\mathcal U_0$ in the same temporal gauge, sum over four coordinates and close the scalar interval event. This gives, for each fixed $q>0$ and sufficiently large $\beta$,
$$
 Q\left\{|\mathcal U_l-\mathcal U_0|>
                 C_p L^3 b/\sqrt{s\beta}\right\}\le\beta^{-q}.      \tag{8}
$$
The two end rails are restored when leaving temporal gauge. The estimate uses the small second moment for typical increments and a coarser bound only for clipping. Applying an untruncated exponential estimate directly to this polynomial product would require an additional argument.

## 5. Proof of (1)

There are at most $C n^6\le C\beta^{12}$ rectangles, including all orientations. Arbitrarily high fixed powers in a failure bound can therefore be spent in a union bound. At $k=0$ the endpoint tail in CW36 (8), closed as in FW43 (2), costs at most $C C_0\exp(-c\beta u^2/b^2)$ per chord threshold $u$ since the longer side is at most $\beta$. This gives the assertion.

Suppose (1) holds at $k$. For a target rectangle at $k+1$ call its longer axis $x$ and the other $y$, and choose an auxiliary axis $z$ distinct from both. Put
$$
       s=b^{t_k},\qquad m=\lfloor b/s\rfloor\ge1 .
$$
Here $s$ denotes a real scale. Use a consecutive run of blocks of length $\lfloor b/m\rfloor$ and one of length $\lceil b/m\rceil$, choosing counts to sum exactly to $b$ and omitting an empty run. Thus lengths lie in $[s/2,3s]$ and are at most $b$. We have $m\asymp b/s$ and $m L/\beta=o(1)$. Since
$$
 b\le\beta^{t_{k+1}-\delta},\qquad
 3s\le3\beta^{t_k(t_{k+1}-\delta)},
$$
all needed rectangles for individual paths fit (1) at $k$ with some fixed positive slack in the exponent of $\beta$. This uses $t_{k+1}<1$. If $t_{k+1}-\delta<0$ the claim is vacuous. Use the preceding assertion with a sufficiently small loss $\eta'>0$ satisfying $2\eta'<\eta$ and $2\eta'<(1-t_{k+1})/4$, and an arbitrarily large failure exponent. Outside the resulting exceptional set every path on each side differs from its straight block by at most
$$
           H_0=C_k L\beta^{-1/2+\eta'}s^{a_k}
                       = C_k L\beta^{-1/2+\eta'}\sqrt b .
$$
In particular $H_0\le\beta^{-c_k}$ for some fixed $c_k>0$ eventually. Choose the fixed integer $p$ so large that $m H_0^{2p}\le\beta^{-2}$ uniformly, using $m\le\beta$. The distance of the polynomial product from the unit product is then at most $\beta^{-2}$ on either side.

Use (3) with $H=2H_0$ in each of the at most two runs and on both sides. The local clipped events are contained in the exceptional set just bounded, and the exponential term at $u=2H_0\sqrt m L$ is superpolynomially small. By telescoping the two runs the straight product differs from the unit product by at most $4H_0\sqrt m L$ on each side except with arbitrarily small inverse power probability. Apply (8) to the polynomial product across the rectangle. In $y$ temporal gauge the distance of the straight products is the chord in (1). The comparisons in $x$ are scalar chord events and thus remain valid in this gauge. The final price is bounded by
$$
 C_{k,p}\big[
    L^2\beta^{-1/2+\eta'}\sqrt{mb}+\beta^{-2}
                           +L^3 b/\sqrt{s\beta}\big]
               \le\beta^{-1/2+\eta}b^{a_{k+1}},
$$
since $\sqrt{mb}\le b/\sqrt s$ and $1-t_k/2=a_{k+1}$. Spending a larger failure exponent in the preceding assertion, in (3) and in (8) pays for all blocks and all rectangles. This proves (1). No comparison across different probability laws or different torus sizes has been made.

## 6. Applying the estimate to the winds

Fix $0<\epsilon<1$, $n\le\beta^{2-\epsilon}$ with $n,\beta\to\infty$, and first assume $Z_{n/2}\le C_0$. Choose the FW43 width instead as
$$
           w=\lfloor\min(n/8,\beta^{1-\epsilon/2})\rfloor .
$$
Partition the half winding into lengths in $[w,2w]$ with the reflected second half, using the symmetric paths of §3 on the indicated one-sided plane in FW43 §5. Fix $k$ with $t_k>1-\epsilon/2$. For sufficiently small fixed $\delta,\eta>0$ we have $2w\le\beta^{t_k-\delta}$ and
$$
          \log(2w)\beta^{-1/2+\eta}(2w)^{a_k}
                                      \le\beta^{-c_\epsilon}
$$
eventually for some $c_\epsilon>0$. Hence (1) and the horizontal-run comparison in §3 bound the distance of all paths from their individual straight blocks by $C_k\beta^{-c_\epsilon}$ except with arbitrarily small inverse power probability. Choose $p$ large enough that $(n/w)(C_k\beta^{-c_\epsilon})^{2p}=o(1)$. Thus FW43 (4), the comparison between the entire unit and polynomial windings in $Q$ and then $\pi$, still holds. The half-trace derivative cost replacing FW43 (6) is
$$
 D_*=\exp[C_p(n/w)\log(2w)/\beta]-1,\qquad
 D_*\log n=o(1).
$$
Indeed (5) multiplies over disjoint blocks, with $n/w=O(1+\beta^{1-\epsilon/2})$. The proof from FW43 §§4–5 now applies verbatim with $D_*$ in the estimates. In particular the remaining transverse spatial direction has disjoint translated supports, and the one-sided geometry permits the reflected square insertion in the triple lower bound. The normalized loss in FW43 (10) is at most $2304D_*/n$ on the seven-dimensional trial space, with all waits allowed. This gives (2) on bounded-heat sequences. Any sequence violating (2) has a bounded-heat subsequence doing so, yielding the full assertion. Removing the hypothesis this way concerns the heat lower bound only.

## 7. Scope and sources

At $n$ of order $\beta^2$ the choices $w=o(\beta)$ no longer make this derivative upper bound small. This is a failure of the estimate. An iteration count growing with $\beta$ would also require uniformity in the moment degree and constants that was never used or shown. Bounded heat above and control of the neutral complement at a prescribed tuning remain separate questions.

The numerical-radius proof is from CW36 §5 and the power estimate for open paths is FK36 §1. The dyadic construction here uses the path normalization of FW43 and a separate two-word estimate for its repeated links. Main and open-PR searches for “Wilson” and “smearing” gave no matching hit. A targeted literature search for lower bounds with smeared paths and perimeter estimates returned, among other material, [Pure Perimeter Laws for Wilson Lines Observables, Theorem 1.1](https://link.springer.com/article/10.1007/s10955-026-03648-5) on finite cyclic groups with positive Higgs coupling. That statement plays no role here. See [finite tests](spread43.py) and [log](SPREAD43.txt) for deterministic checks of the geometry, reversal, scalar extraction and power balances. They do not estimate Wilson expectations.
