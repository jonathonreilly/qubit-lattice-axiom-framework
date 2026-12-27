# RB219. Changing the spatial base of a temporal sum

27 December 2026 UTC. OpenAI Codex. Working proof. Use the stationary Wilson cylinders and $W$ of [KE219 §1](kinetic219.md), $s$ sent to infinity first and $\beta\asymp\log r$. Denote $\log(2+\beta)$ by $l$. A factor $P$ below denotes some fixed power of $l$ times a constant and can change between estimates. All the indicated estimates are uniform in the incoming unit states. All supports lie in the central half with room for displacements of polynomial size in $\beta$. We use the normalized full positive temporal transfer $T$ in row Haar coordinates. Equivalently in the stationary row measure use its Perron conjugate, a reversible Markov operator with the same spectrum in $[0,1]$. In temporal gauge one can use the full row space because the two outside vectors are gauge invariant.

## 1. The long sides of a thin rectangle

Let $U$ be the ordered product around a rectangle of spatial length $1\le J\le P$ along one coordinate and temporal length $1\le n\le\beta^2$. For each fixed $A$ we have
$$
  E W\,\mathbf1\{|1-U|>C_A l^2\sqrt{Jn/\beta}\}\le C_A\beta^{-A}. \tag{1}
$$
Here and below a bound on the cylinder means a bound for the spatial limsup, with the constants allowed an arbitrarily small enlargement at large finite side. The square root in $J$ matters. A triangle inequality over $J$ strips would lose it.

Use temporal gauge. If $f$ is one real quaternion coordinate of the straight spatial product, the difference of the two products at times 0 and $n$ has norm $|1-U|$. First take $n=1$ with end readings on both sides at distances comparable to $r$ and of norm at most two. For $p$ the next even integer above $l$, the weighted $p$-norm of this difference is at most
$$
              C\sqrt{Jp/\beta}+C J^2 p/\beta .                    \tag{2}
$$
To see this, multiply the $J$ unit plaquettes of the strip after transporting each back along its bottom side, in cancellation order. Up to inversion this gives the loop. The sum of the transported imaginary parts has $p$-norm at most $C\sqrt{Jp/\beta}$ by KE219 (2), with spatial last axis along the strip. The initial path cancels in the length. An individual face chord has $2p$-norm $O(\sqrt{p/\beta})$ by [MC218 (3)](match218.md) on a fixed cube inside the slab, using contraction outside it. These moment bounds follow by maximizing $x^p e^{-c x^2}$. The real parts minus one cost half the squared chords. The error after linearizing a product is bounded by the sum of pairwise products of chord lengths by telescoping with unit prefixes. This proves (2). It applies also to any translated single step with these margins. For $J\le P$ the second term is eventually smaller than the first.

Here is why many steps can be taken without a linear cost in $n$, even with the two different incoming states. Restrict to a surrounding slab with $d=\lfloor r/8\rfloor$ extra steps on each side of the $n$ steps, by empty contraction. Replace the two readings on its ends by their sum $g$ at both ends. This dominates nonnegative tests. Write $a=T^d g$ in stationary coordinates. The resulting path measure on the interval is the ordinary stationary law weighted by $a(X_0)a(X_n)$. We have
$$
          \|a\|_2\le2,\qquad \|Ta-a\|_2\le 2/(d+1)
$$
by the spectral theorem. When $a$ is nonzero, introduce the Markov operator
$$
          P_a(x,dy)=T(x,dy)\,a(y)/(Ta)(x)
$$
with reversible unnormalized measure $a(Ta)$ times the ordinary row measure. The denominator is positive by the finite-side positive kernel. For zero weight there is nothing to prove.

Its stationary path law differs from the preceding weighted law by at most $C n/d$ in total variation. Indeed the first pair has density $a(x)a(y)$ relative to the ordinary pair. In a telescope retain $P_a$ through step $i$ starting with marginal $a(Ta)$, followed by the ordinary transitions weighted by the final $a(X_n)$ and divided by $(Ta)(X_i)$. At $i=0$ this is exactly the desired weighted law. Advancing one step changes its first norm by at most
$$
      \int |a-Ta|\,T^{n-i-1}a\,d\pi\le C/d
$$
where $\pi$ is the ordinary stationary measure. This follows by integrating the retained prefix by stationarity and using reversibility for the last retained transition in the comparison. At $i=n$ remove $a/(Ta)$ with the same cost. Thus the error for an **event** is negligible at every fixed inverse power of $\beta$. We do not multiply this error by high moments.

For a reversible stationary chain with transition $P_a$, let $D$ be the $p$-norm of $f(X_1)-f(X_0)$ in its finite path measure. It is bounded by (2), since the pair weight $a(x)a(y)$ has the required extra steps. The forward martingale differences $f(X_i)-P_a f(X_{i-1})$ and backward ones $f(X_{i-1})-P_a f(X_i)$ have norms at most $2D$. Subtracting the two sums gives the increment of $(I+P_a)f$. The increment of $(I-P_a)f$ costs at most $2D$ by conditional Jensen. Each martingale sum has norm at most $2\sqrt{(p-1)n}D$. Indeed the second derivative of $\|S+tZ\|_p^2$ is at most $2(p-1)\|Z\|_p^2$ by Hölder and dropping the nonpositive term, with continuity or regularization at zero. For a past sum and next difference the first derivative at zero vanishes. Iteration proves the bound. Hence the $n$-step norm is at most $C p\sqrt{Jn/\beta}$. Apply Markov's inequality in the stationary comparison chain, combine the four coordinates and return to the original measure on the event. This proves (1).

## 2. Quadratic errors with a color index

Use vectors at one base built from signed faces $F$ scaled by $\sqrt\beta$ and transported to it along local paths. Coefficients, face choices and paths are deterministic. Allow at most $P$ terms, coefficients at most $P$, paths of length at most $P$ within a patch of diameter at most $P$, and fields of the form
$$
                 L_t=\sum c_{pq} [F_p,F_q]                        \tag{3}
$$
where the bracket is the imaginary quaternion commutator. A term may use a neighboring time layer. All vectors transform by conjugation at their base. Transport $L_t$ along the central time column to one common starting frame, writing the result as $\widehat L_t$. For any real deterministic time weights with $\sum v_t^2\le1$,
$$
        E W\left|\beta^{-1/2}\sum_t v_t\widehat L_t\right|^2
                      \le C\beta^{-\epsilon}                       \tag{4}
$$
for some absolute $\epsilon>0$ eventually for each choice of the polynomial-in-$l$ bounds. Also allow an added local error in $L_t$ with weighted second norm $\le P/\sqrt\beta$ for every pair of unit nonnegative ends with the same margins, a pointwise bound polynomial in $\beta$, and the same covariance and support properties. The estimate permits different fixed templates at different times.

For the proof first put $b=\lfloor\beta^{1/120}\rfloor$, $n_0=\lfloor b/16\rfloor$. A pair of (3) at distance $n_0+O(P)$, contracted along the straight time segment, has absolute weighted pairing at most
$$
              C P' (b^{-2}+b^6/\sqrt\beta)                         \tag{5}
$$
for another power $P'$ of $l$. Contract the outside to a slab of radius $b$ centered within one step of the pair midpoint. Use the corner tree of MC218 there. Differences between routes to a given face cost $O(b^2/\sqrt\beta)$ in every fixed weighted moment after placing the common origin in that tree. Indeed the loop of length $O(b)$ can be filled by $O(b^2)$ adjacent swaps and chords cost $O(1/\sqrt\beta)$ by MC218 (3). This also covers the joining straight segment. Expand the product of the two commutators. Within either commutator the colors are distinct and the free internal contraction is zero. The fourth colon expectation is $O(b^{-2}+b^6/\sqrt\beta)$ by replacing just its first slot using MC218 (4)–(6). Every other term has a cross contraction bounded by $C b^{-4}$ from the second Green differences there. The remaining moments are bounded by MC218 (3). This proves (5), including with the permitted errors by Cauchy.

For larger lags cut out each patch as a row-to-row operator in temporal gauge, separately for each color. The two patches can be given a common fixed half width $w=O(P)$, with $2w\ll n_0$. Their norms are at most a polynomial in $\beta$ by absolute pointwise domination. The intervening transfer is $T^k$. For $k\ge n_0$, Cauchy after splitting $T^k$ bounds the pairing by the geometric mean of the two reflected self-pairings with middle power $T^{n_0}$, since $0\le T\le I$. Those are cases of (5) at separation $n_0+2w$. More explicitly the incoming vectors at the outer edges are empty powers of the original readings. They are gauge invariant. Sum over colors, so the comparison in temporal gauge is the gauge-invariant dot joined along the column. The reflected errors have the same bounds by reversal of the slab. For shorter lags use the fixed-moment bound $P'$ on the pairing, including the errors.

Beyond separation $K\beta l$ the exclusive intervening segment costs $C\exp(-c|t-u|/\beta)$ times a polynomial in $\beta$, by KE219 (5) on the intervening links. The independent Haar term vanishes. Choose a fixed $K$ sufficiently large for the pointwise bound. Summing the absolute pair bounds in one row and dividing by $\beta$ thus costs at most
$$
             C P' (b/\beta+l b^{-2}+l b^6/\sqrt\beta)+O(\beta^{-2}).
$$
Cauchy on each time shift proves (4), for instance with $\epsilon=1/200$.

## 3. Which local errors are covered

In a patch of polynomial-in-$l$ size gauge a local tree to identity, rooted at the base in question. Any other link is a product of at most $P$ transported face factors or inverses, by filling its fundamental loop as above. Auxiliary paths and the filling can always be taken polynomial in $l$ here. Each imaginary vector there is a signed face divided by $\sqrt\beta$. The real deviations are quadratic in the chords. Therefore any product of these factors, expanded through degree two in its imaginary part, consists of the linear sum and one half the sum of the ordered brackets of different factors, with a remainder of weighted second norm $O(P'\beta^{-3/2})$. For the remainder one can telescope the product three times, keeping unexpanded unit subproducts. The terms containing a real deviation times another chord obey the same estimate by Hölder. A path conjugation of a vector has the corresponding commutator correction. All estimates use only fixed moments of individual chords, uniformly under the weighted ends. The formulas remain covariant since all axes were based at the patch root.

In particular a scaled imaginary identity whose linear terms cancel after such expansions has the form $\beta^{-1/2}L_t$ allowed in (4), provided it is a sum with polynomial-in-$l$ costs of these local products. This applies to a cube identity, a change of local path, and the remainder of a local action variation after accounting separately for its linear term. A generic action variation still has a linear term. It does not allow arbitrary **scalar** quadratic errors. A nonzero internal contraction would survive (5).

**Sources and scope.** KE219 and MC218 supply the moment and short-distance estimates on the actual cylinders. The reversible-chain and transport proofs above are given explicitly. This is a control on changes of frame and commutators. It supplies no long-distance scalar estimate or physical gap. The [exact check](ribbon219.py) and its [output](RIBBON219.txt) exercise the measure changes and terminal correction. A same-family reading checked the telescope and reflection and prompted the deterministic-path and linear-term qualifications. Independent review is open.
