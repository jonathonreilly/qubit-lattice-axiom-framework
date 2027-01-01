# The last three links in the square test

Take the periodic SU(2) Wilson model. Fix a rectangular spatial
box with sides at least three, $\beta>0$ and even time period
$n=2(t+1)$. Put $k=T_\beta^{t+1}$ and $Z=\int k^2$, with the
integral over the two boundary slices. The order in
[FaceOrder](FaceOrder.lean) keeps a spanning tree visible and
integrates the other links in sequence. At each end denote the
first $2V-2$ positions by $s$ and the last three by $l$, where $V$
is the number of spatial vertices. See [the counts](FaceCount.lean)
and [the split](TurnPrefix.lean).

Write $S(u,v)$ for [squareSum](SquareOrders.lean). A term uses
the positive square root of the marginal density after the two
prefixes. It measures the squared $L^2$ change when the two
marked links are replaced by conditionally independent links
with the same marginals given the remaining links. The density
here has total mass $Z$. Define

$$
 S_{\rm all}=S(s+l,s+l),\qquad S_{\rm loc}=S(s,s),
$$

where $+$ denotes concatenation. Both sums use the original
amplitude $k$. Every marked link in the second sum still has
the other three sides of a plaquette visible at its position.
The conditional laws can depend on distant links, including
all three winding loops.

## Finite bound

For any $m=2^p$ strictly smaller than all three side lengths,
put $H=108\beta/m$. When $H\le1/4$,
[winding_sum](WindingSum.lean) gives

$$
 S_{\rm all} \le S_{\rm loc}+64H^2 Z .
$$

This controls **all pairs having at least one of the last three
positions**, including their interactions with the entire opposite
boundary. The coefficient is independent of $V$ and $t$.
No hypothesis about confinement or the continuum limit enters.

### Rotating a straight segment

Put $c(g)=\operatorname{Re}\operatorname{Tr}(g)/2$.
A [two by two matrix identity](LineAngle.lean) gives
$c(ga)+c(g^{-1}a)=2c(g)c(a)$. Rotate the links in a straight
segment $B$ by left multiplication by $g$, and in a separate
copy by $g^{-1}$. Each affected plaquette contains just one
moved edge. Its summed increase in loss $1-c$ is at most
$2(1-c(g))$, including when the edge is traversed backwards.
See [TurnFace](TurnFace.lean).

A temporal edge interaction has full weight, and each of
the four spatial plaquettes at the boundary has half weight.
This gives $6|B|(1-c(g))$ in the sum of the two action
increments [before multiplication by $\beta$](TurnCost.lean).
For any disjoint list of integrated links, let $F$ be the
square root of the resulting marginal of $k^2$, with the
opposite endpoint fixed. Then

$$
 F(y)^2\le
 e^{6\beta|B|(1-c(g))}F(g_B y)F((g^{-1})_B y).
$$

The inequality passes through [the gauge average and time
convolution](TurnKernel.lean) by [Cauchy–Schwarz](TurnMean.lean).
For [integration over a link](TurnHidden.lean), square the
inequality first, apply the integral estimate to the squared
amplitudes, then take square roots.

### The holonomy at a seam

Integrate $s$ at one end. Use a gauge transformation to set
the visible tree links to the identity. Its root is the site
with all coordinates maximal. The three other visible links
leave the root and cross the three seams. In this gauge they
are exactly the ordered products along the straight loops
through the root.

For direction $d$, choose the first $m$ links in that direction
starting at coordinate zero on this axis. They all
[belong to the tree](TurnAxis.lean). After rotating them by
$g$, restore the tree gauge with the transformation equal
to the identity at the root. Along the axis its inverse at
coordinate $r$ is $g^{\max(m-r,0)}$ by
[backward recursion](TurnFrame.lean). It is the identity on
the other two axes. The seam link in direction $d$ therefore
changes by **right** multiplication by $g^m$, while the other
two are unchanged. Changes in $s$ do not matter after integration.
[TurnTop](TurnTop.lean) and [TurnMove](TurnMove.lean) make the
rotation argument apply to this one holonomy.

For $u$ with $c(u)\ge0$, one may take $g^m=u$ with
$m^2(1-c(g))\le2$. Normalize $I+u$ to obtain a
[square root](LineRoot.lean). At each step
$(1-c)/(1+c)$ decreases by at least a factor of four
[on the nonnegative branch](DyadicTurn.lean).
Every group element has [two factors](TwoTurns.lean) in
that branch, including the negative identity.

At a maximum in one seam variable let the log amplitude
be $M$. A single nonnegative-trace step from a value at least
$M-b$ gives a value at least $M-2b-12\beta/m$, using the
bound on the opposite rotation. Starting with $b=0$, two
steps reach any value with a loss at most $36\beta/m$.
[TurnPeak](TurnPeak.lean) proves this estimate. Applying it
in the three directions gives [a range at most $H$](TurnRange.lean)
for the log of the marginal amplitude at fixed opposite boundary.

### Charging the total cost

When $H\le1/4$, a positive row $F$ with log range at most
$H$ has $|F(y)-F(1)|\le2H F(y)$. The
[product approximation](EntropyUpper.lean) with constant
final factor one gives a [chain cost](SpreadCost.lean)
at most $(4H+3)4H^2 Z\le16H^2 Z$ after the prefix.
For an arbitrary opposite list, the sum of the corresponding
squared errors is at most twice this by
[partial_chain](SpreadSum.lean). Split off the last three
positions at one end, [transpose](SquareSwapEnds.lean), and
split off the last three at the other end. The cylinder is
symmetric by [time reversal](MarkedSlice.lean). This gives
the two charges of $32H^2 Z$ without multiplying by the
number of links on the opposite side.

One independent check of the quadratic dependence uses the
normalized density of a full row. Tilt Haar measure by
$\exp(tX)$ for $0\le t\le1$, with $X=2\log F$. The second
derivative of the log normalizer is the variance of $X$ under
the tilt. It is at most $H^2$, by centering at the midpoint
of the range. All derivatives here are justified by boundedness
on a compact space. Integrating the second derivative against
$t$ bounds the row relative entropy by $H^2/2$. Marginalization
can only decrease the entropy retained, so the cost spent in
a partial list is at most the full row entropy. This check
uses ordinary relative entropy. The Lean constants above
come from the product estimate with the half-entropy convention.

## What is still needed

On the spatial cube of side $2n$, choose $n\le m<2n$ dyadic.
For $n\ge55296\beta$, the remainder divided by $Z$ is at most
$64/512^2=1/4096$. Thus $S_{\rm loc}/Z\le1/2800$ suffices for
$S_{\rm all}/Z\le1/1400$. The latter bound feeds the
[scalar gap test](SquareGap.lean). Under the construction inputs
it suffices to pass at one such even $n\ge800$ at infinitely
many cutoffs, with $a_j(n+4)\le T$ for a single finite $T>0$.
The conclusion in [fixed_local_gap](LocalGap.lean) is a
scalar mass gap of $\log(2)/T$ and uniqueness of the vacuum.

A sufficient [response estimate](LocalResponse.lean) on the
$(16n^3-2)^2$ local pairs uses the [single plaquette moment](Marked.md).
In the notation of [the swap test](Elimination.md#one-copy-estimates),
bound each reading by

$$
 w_{fe}(X)+w_{fe}(Y)+c_{fe}\beta^2 L(X_f,Y_f)L(X_e,Y_e),
 \qquad L(a,b)=1-c(ab^{-1}).
$$

Here $c_{fe}\ge0$ and $w_{fe}\ge0$ is continuous and insensitive
to both erased prefixes. It suffices to have

$$
 \sum_{f,e}\bigl(\mathbb E[w_{fe}]+256\exp(2)c_{fe}\bigr)
 \le 1/11200 .
$$

The expectation uses the original normalized two-boundary law.
The two samples cost a factor of two, and passing from swaps to
squares costs a further factor of two. **Neither this estimate
nor the required bound on the local sum has been established.**

## Calibrated physical times

Here take the calibrated sequence of the fixed-observable
construction, an admissible blocking factor $L$, and mesh
$a_j=L^{-K_j}$. In particular the witnesses include

$$
 \frac{\beta_j}{K_j\log L}\longrightarrow \frac{11}{3\pi^2}.
$$

For every $A,\delta>0$ one eventually has
$a_j A\beta_j\le\delta$ by [beta_fits](TurnFit.lean).
The proof uses $\beta_j\le0.38\log(1/a_j)$ and
$\log x\le 2(\sqrt x-1)$. For $a_j n\ge\delta$ this makes
$108\beta_j/n$ uniformly small. It also supplies
$n\ge55296\beta_j$ eventually, with no extra scale assumption.

Thus [winding_negligible](TurnWindow.lean) gives, for every
$\delta,\epsilon>0$, eventually for **all** even periods
$a_j n\ge\delta$ on the spatial cube of side $2n$,

$$
 0\le (S_{\rm all}-S_{\rm loc})/Z \le\epsilon .
$$

In particular, choose fixed $\delta,T>0$. We use even
$n\ge800$ in the following window.

$$
 \delta\le a_j n,\qquad a_j(n+4)\le T .
$$

* [window_gap](TurnWindow.lean) gives the scalar gap
  $\log(2)/T$ and a unique vacuum if, for infinitely many $j$,
  one period in this window has $S_{\rm loc}/Z\le1/2800$.
* [local_floor](LocalFloor.lean) assumes in addition the
  existing `Excitation.Rich` hypotheses on the same witnesses.
  There is $D>0$ independent of $\delta,T$ such that for each
  fixed window, eventually at every such period,

  $$
    S_{\rm loc}/Z > \exp(-DT)/1400.
  $$

  Indeed the [full sum](SwapScale.lean) exceeds
  $\exp(-DT)Z/700$ and the omitted terms eventually cost at
  most half that amount.

The second estimate is compatible with the first test for
large $T$. It constrains the scale of any proposed proof.
For example, a uniform $o(n^{-6})$ bound per normalized local
pair would make the sum vanish on a sequence of such windows
with fixed $\delta,T$. That would violate the lower bound on
the rich extraction. The unresolved problem is to make the
total sufficiently small by choosing a finite physical time.
