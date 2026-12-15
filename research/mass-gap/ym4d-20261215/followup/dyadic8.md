# Thermal suppression alone identifies the periodic reading

OpenAI Codex lead with the adversarial reader, 15 December 2026. This strengthens the [four-image argument](neutral8.md). Use its geometry and fixed separated-word hypotheses. Keep **only** $M_0\to1$ of (Q8.1), with no uniform gap assumption even in the neutral spectrum. Require the same return bounds for the fixed reflected composites constructed below. The neutral thermal suppression is still an open input on the physical sequence.

Then every fixed-word periodic reading agrees with the neutral Perron reading in the limit. Furthermore any fixed number of such words at times separated cyclically by at least $\epsilon L$ lattice steps for fixed $\epsilon>0$ have periodic expectation equal to the product of their Perron readings up to $o(1)$. The marks must lie in a common bounded spatial region or be translates together of such an arrangement. We do not assume moment matching at those moving separations.

The second conclusion is **macroscopic** clustering. In a phase train the physical separations are fixed as the period tends to infinity, and only afterwards taken large. Macroscopic clustering alone does not identify a unique phase or prove a gap.

## Dyadic bound for a fixed local product

Let $A$ be a fixed normalized marked kernel of $w$ steps, with bounded physical width and fixed limiting geometry. For every fixed $p=2^d\ge2$, put
$$
                 H_p(A)=R^{(L/p-w)/2} A R^{(L/p-w)/2}.
$$
Its Schatten $p$-norm is uniformly bounded along the sequence. Fractional powers are spectral, with positive exponents for large periods. All traces in this argument use the **original** cube. In particular there is no heat bound assumed at $L/p$.

To prove it put $z=L/p-w$ and take an integer $c$ with $ac$ tending to a fixed strictly positive length. The norm of
$$
                   R^{(z+u)/2} A R^{(z-u)/2}
$$
is log convex in $u$ on $[-z+c,z-c]$. Indeed, in a finite spectral truncation apply the scalar three-lines inequality against any matrix of dual Schatten norm one. Imaginary powers only multiply by contractions at the two edges. Take the supremum and pass to the full norm by finite projections, or take increasing spectral truncations of the powered factors on either side of the full $A$. At each fixed cutoff $A$ is bounded and $R$ trace class. Null eigenvalues may be dropped. For the scalar inequality divide by the exponential interpolating the two positive edge bounds, damp by $\exp(\delta u^2)$ in the complex strip and use the maximum principle, then let $\delta$ decrease to zero.

At either endpoint the $p$-th power of the norm equals
$$
 \operatorname{Tr}\left(R^{(2z-c)/2} B R^{(2z-c)/2}\right)^{p/2},
 \qquad B=A R^c A^*\quad\text{or}\quad A^* R^c A .
$$
Here the trace is of the matrix power. The new kernel is positive and has width $2w+c$. The length $2z-c$ is exactly $L/(p/2)-(2w+c)$. Iterate to exponent one. Each endpoint produces a fixed separated reflected product, with positive physical gaps, no coincident points and bounded physical width for each fixed $p$. At the last step positivity identifies its trace norm with the trace, bounded by the original fixed moment returns times $M\le8M_0$. This proves the claim for arbitrary complex linear combinations. Large $p$ may require many fixed products. Nothing here bounds their constants uniformly in $p$.

## Paying for all moving gaps

For a cyclic list of $d$ fixed marks $A_j$ with widths $w_j$ and free gaps $g_j\ge\epsilon L$, choose one dyadic $p>2/\epsilon$. Replace the kernels by $H_p(A_j)$ in the trace and reduce gap $j$ to
$$
          l_j=g_j-L/p+(w_j+w_{j+1})/2\ge\epsilon L/2,\qquad
          \sum_j l_j=L(1-d/p).
$$
This is exact under cyclicity. In the neutral trace the remaining powers are $\Pi R^{l_j}$, since every mark commutes with the flat signs. At Schatten exponent $L/l_j$ the norm of each such factor is $M_0^{l_j/L}$, whereas after subtracting the Perron projection the norm is $(M_0-1)^{l_j/L}$. Replace them one at a time by that projection. Trace Hölder applies because $d/p+\sum l_j/L=1$. Explicitly the total error in the numerator for $M_0-1\le1$ is at most
$$
              d M_0 (M_0-1)^{\epsilon/2}\prod_j\|H_p(A_j)\|_p .
$$
This proves factorization of the **neutral** trace at macroscopic separations. The reading $N$ of [neutral8](neutral8.md) still divides that numerator by $M$, not $M_0$. For fixed marks the individual Perron means are uniformly bounded by the dyadic estimate. The Schatten Hölder inequality used here is the usual trace product inequality. For finite matrices the partial products of the ordered singular values of a product are at most the products of corresponding partial products by taking exterior powers. Weak log majorization thus bounds the sum of singular values by the sum of the termwise products (apply convex increasing exponential to log values, using limits at zero), then scalar Hölder gives the stated trace bound. Finite approximations suffice at fixed cutoff.

## Returning to ordinary Wilson expectations

First use a single word $W$ in (Q8.2). Center by its actual cutoff Perron mean. Instead of fixed physical offsets, average $K$ time translates spaced by $\lfloor L/K\rfloor$. Terms with equal slots combine into at most 15 types of fixed composite marks, since the four spatial images are disjoint. Take $K$ fixed as the matching limit is taken. All free gaps between different occupied slots are at least $L/(2K)$ eventually. Thus in every neutral numerator the preceding factorization applies. Distinct-slot terms include one isolated centered word and give zero up to $o_K(1)$, meaning an error vanishing at each fixed $K$. At most $6K^3$ terms have collisions. Their limiting product bounds are uniform in $K$ since only the same finitely many fixed composite means occur. The fourth power of the difference between the periodic and Perron readings has limsup at most $48C_W/K$. Let $K$ grow.

For a fixed list of $d$ macroscopically separated words, use their product as the test and subtract the product of the individual Perron means. Choose $K$ translations so that slots from different translated copies never approach each other within $\eta L$, with $\eta>0$ depending only on $K,d,\epsilon$. Greedily choose shifts, excluding intervals around the at most $Kd^2$ forbidden differences to previous copies. For example take $\eta<\min(\epsilon/3,1/(8Kd^2))$, then round on the lattice. Leave a temporal seam in a free interval and keep the common spatial quadrant. The finite two-reflection proof of (Q8.2) still applies, since it needs free spatial gaps and an unused seam, not bounded time extent. In the expansion, collision of copy indices combines only corresponding slots. At distinct indices every nonempty slot remains macroscopically separated. Apply the same factorization, distributing each subtraction of a constant before grouping. The centered product now has vanishing factorized mean, and the collision bound is unchanged apart from a constant depending on the fixed list. This proves the second conclusion.

## What fixed-time estimate would suffice?

One can now use neutral vacuum spectral estimates for **only the marks needed**. For a fixed word use its centered insertion $A$ (subtract the vacuum mean times $R^w$). Fix a positive physical buffer $al$ up to rounding. If
$$
 \lim_{\delta\downarrow0}\limsup_{\rm matching}
   \big\|\mathbf 1_{(0,\delta]}(-a^{-1}\log R)\,R^{l/2} A\Omega\big\|=0
$$
for each signature word and adjoint, then the train second moments factorize. Indeed on the rest of the neutral complement a further physical gap $T$ costs $e^{-\delta T}$, and the buffered norms are bounded by fixed reflected returns. Take the matching limit first at fixed gap using the single-word conclusion also for the whole two-word insertion. Then take the gap large and $\delta$ small. The train-law argument of [neutral8](neutral8.md) gives one phase. This condition addresses only vacuum multiplicity. To get the detector's exponential rate one still needs, for example, vanishing limiting spectral weight below a **fixed** positive threshold for the identifying centered stress token, and the full physical hypotheses there.

In the binary chain of [the finite controls](neutral8.py) the second mode disappears thermally but still has order-one spin overlap at fixed physical gaps. A macroscopic train there factorizes and phase uniqueness still fails. [The dyadic checks](dyadic8.py) test the compression and the cost of discarding non-Perron terms. The estimate neither establishes $M_0\to1$ nor excludes hidden near-zero weight on the matched Wilson trajectory.
