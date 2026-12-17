# OB52. A finite-support obstruction on the diagonal Wilson step

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, oblique52. Same-family exploratory proof, starting from [87c054ea](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/87c054eaa0e1a75cc97f428f22131e521826e6b7). No empirical premises or independent verification. Compare [CU52 §2](continuum52.md) and the split plaquette of [AD48 §2](adverse48.md).

## 1. What fails

Fix $0<\beta<\infty$. Use $h=x_0+x_1$, $z=x_1$, temporal gauge along $e_0$ on an open tube, probability Haar, and write $(u,a)$ and $(v,b)$ for successive rows. The first variables are transverse links and the second are positive 1-links. Suppressing positive row weights, the one-level kernel is
$$
 T((u,a),(v,b))=B_a(u,v)C(a,b),\qquad
 B_a=\exp\left(\beta\sum_{z,\ell}u_{z,\ell}\cdot
 (v_{z,\ell}+R_{z,\ell}(a)v_{z+1,\ell})\right),\qquad
 C=\exp\left(\beta\sum_x a_x\cdot b_x\right).
$$
Here $\ell$ is a fixed oriented transverse edge in the remaining two coordinates. The 0-transverse faces give the unshifted term. A 1-transverse face gives left multiplication by the 1-link at one endpoint and right multiplication by the inverse at the other. Thus $R$ is orthogonal and polynomial. The 01 faces give $C$. Transverse plaquettes are row weights.

Let $g$ be the half trace of any one transverse plaquette in $v$. For **every fixed finite set** of active input links including arbitrary $a$'s, on every sufficiently large row,
$$
         T M_g = J T + T[E]                                               \tag{1}
$$
with $J$ a bounded operator on those input links tensored with identity elsewhere requires a strictly positive lower bound on $\|E\|_\infty$. Here $T[E]$ has kernel $TE$. A strictly positive lower bound also holds for its local relative error in Haar $L^1$ and for a local error averaged by any Wilson DLR law in the corresponding finite gauge chart. Bounds depend on the set and coupling. One can allow the input operator to depend measurably on all unchanged input links.

The identity is tested on the full temporal-gauge row kernel. The signed densities below need not be gauge invariant. It leaves an identity required only after physical projection open. This rules out the fixed-support, arbitrary-accuracy move of CU52 (2) on this step, even with mixing of longitudinal links. It does not exclude errors tending to zero as support grows, an argument using both sides of a cut together, or diagonal reflection positivity of a Gibbs state.

## 2. An exact smooth kernel

On a finite interval with $L\ge1$ input links $s_0,\ldots,s_{L-1}$ and $L+1$ output links $w_0,\ldots,w_L$, all on $S^3$, consider
$$
 (Kp)(s)=\int p(w)\exp\left(\beta\sum_{i=0}^{L-1}s_i\cdot(w_i+w_{i+1})\right)dw .
$$
Write $d(N)=(N+1)(N+2)(2N+3)/6$ for the dimension of spherical polynomials of degree at most $N$, by summing the harmonic dimensions $(k+1)^2$ (or reducing one coordinate squared by the sphere relation). There is a nonzero real polynomial in the kernel, of separate degrees at most $N$, whenever
$$
          d(N)^{L+1}> 2^{L+1}d(6N)^L.                                    \tag{2}
$$
In particular such $N$ exists for every $L$.

Indeed put $h_i=s_{i-1}+s_i$ with absent terms zero and $q_i=|h_i|^2$. For one output define
$F(|h|^2)=\int e^{\beta h\cdot w}dw$.
Applying the four-dimensional Laplacian gives $4qF''+8F'=\beta^2 F$. Every moment through degree $N$ is obtained by differentiating in $h$ and dividing by powers of $\beta$. After multiplication by $q^N$ each is
$P(h)F(q)+Q(h)F'(q)$ with polynomial degrees at most $3N$. For one further derivative at denominator $q^r$ the new numerator terms come from $q\partial P$, $-2r h_j P$, $2q h_j P$ and the same differentiations on $Q$, using the displayed equation for $F''$. The maximum degree rises by at most three. Padding the denominator to $N$ respects the bound. Consequently multiplying $Kp$ by $\prod q_i^N$ puts it in a sum of at most $2^{L+1}$ fixed radial products times polynomials in the $s$'s of separate degrees at most $6N$. Multiplication is injective on continuous outputs because the nonzero set is dense. Rank-nullity proves (2).

At **any** chosen $j$ some kernel polynomial $p$ of separate degrees at most $2N$ satisfies $K(w_{j,0}p)\ne0$, with subscript 0 the scalar coordinate. To see this, start with a nonzero polynomial in (2). Integrate all $w$ except $w_j$, omitting its exponential. For some $s$ the resulting polynomial in $w_j$ is nonzero. Indeed, for fixed $w_j$ the remaining two chains are injective. On the left, vary $s_{j-1}$, which now tests $w_{j-1}$ alone, invert that one-link convolution, and remove its known neighboring factor. Repeat to the left, and use the reversed order on the right. An empty chain costs nothing. One-link injectivity follows by expanding the exponential quadratic form into positively weighted squared polynomial moments and using density. At that $s$ multiply the starting polynomial by the resulting polynomial in $w_j$ itself. The full integral is strictly positive by the square. At least one monomial through degree $N$ works. Stop just before its first factor taking the product out of the kernel. A common orthogonal rotation makes that factor the scalar coordinate, as claimed.

## 3. Restoring the actual links and the cost

Enlarge the active input set so that on one line through $g$ it contains a consecutive interval of $L$ links covering the target position, with all other active links on that line included. Include also each input transverse link whose shifted term is changed by an active 1-link. No new active 1-links are needed. All omitted factors now depend only on unchanged inputs and outputs and cancel in the relative error. Retain all four links of $g$ as output variables even if some no longer occur in the reduced kernel. Work on the finite remaining links, holding the unchanged inputs fixed. In particular all $L+1$ target output links occur only in this line of the reduced kernel.

Take $Q_0=I$, $Q_{i+1}=Q_i R_i(a)$, $s_i=Q_i u_i$ and $w_i=Q_i v_i$ along this line. Its kernel is precisely $K$ above. Set $p_a(v)=p((Q_i v_i)_i)$. This is polynomial in all active 1-links, of degree at most $D=2N(L+1)$ in each, since a given 1-link occurs in at most one $R_i$ on the line. Invert the product convolution on just these finite polynomial spaces to obtain a continuous density $f(v,b)$ with
$$
            \int C(a,b) f(v,b)\,db=p_a(v).
$$
Only active factors of $C$ are used. Convolution preserves the polynomial spaces by radial differentiation at $|a|=1$, and injectivity gives invertibility. Dependence on fixed input parameters is continuous. If $r$ longitudinal links are active and $c_D$ is the smallest eigenvalue of the one-link convolution through degree $D$, then
$\|f\|_2\le c_D^{-r}\|p\|_2$ by Haar invariance. Thus the inverse here is finite. Neither $c_D$ nor the resulting separation is claimed uniform. In fact the one-link kernel is compact, whence $c_D\downarrow0$.

For the reduced kernel $T_0$, $T_0 f=0$ by the line integral. Yet $T_0(g f)$ is nonzero for some parameters. To see this multiply $f$ first by a continuous nonnegative bump of integral one on the **other** three output plaquette links, supported close to identity. This preserves the zero. At all 1-links equal to identity, in the limit of narrowing the bump the signal is $K(w_{j,0}p)$ times a strictly positive factor from the other lines, as the other three plaquette links belong to different lines. Inversion of the target link preserves its scalar coordinate. Choose one sufficiently narrow bump and retain it in $f$. By continuity the signal remains nonzero on an open set of the fixed parameters and active inputs.

For clarity, average over fixed local input parameters and active inputs with Haar, and over the output links of the reduced kernel with Haar. If $T_0\le M$ and $A=\int |T_0(g f)|$ over the inputs, then $A>0$ and
$$
                  \int |E| \ \ge \ A/(M\|f\|_\infty).               \tag{3}
$$
Indeed applying (1) after cancelling the common factors to $f$ kills $J T_0 f$ exactly. This works fiberwise for almost all unchanged parameters. Positive row weights can also be cancelled, conjugating the input operator by just the row factors touching its active links. The remaining input and output variables are finite in number. For a local error on this chart the DLR comparison further costs at most $e^{2\beta P}$ where $P$ counts plaquettes touching its original finite link set. Temporal gauge can be rooted at the lower row and Haar on the original local links pushes to independent Haar on the chart links by conditioning on the temporal links. The DLR lower bound follows from oscillation before gauge fixing. No infinite product density is invoked.

**Unbounded transverse changes with only finitely many longitudinal positions.** The supremum obstruction is uniform if, on even one transverse line of the plaquette, at most $m_0$ positions $i$ have $R_i$ affected by longitudinal changes. This refinement is due to obreview52. On an embedded interval containing the active links and the tested position, split precisely at those $m\le m_0$ junctions. On every other edge impose
$$
       v_{i+1}=-R_i^{\mathsf T}v_i .
$$
Thus every unchanged-rotation edge contributes 1 for **every** input $u_i$ and every allowed change of input. On segment $k$ write $v_i=W_i x_k$ with $W_{\rm start}=I$ and $W_{i+1}=-R_i^{\mathsf T}W_i$. Each junction uses $W_i^{\mathsf T}u_i$ and $W_i^{\mathsf T} R_i W_{i+1}$, so the resulting kernel is exactly the length-$m$ calculation of §§2–3 after transport by $Q$. At most $r\le2m$ active longitudinal links enter. Freeze all other outputs at identity. The unused factors are a common positive factor of the input, which multiplies the zero and cancels from the error estimate.

For fixed unchanged inputs this is a singular test in the output. To justify it take the inequality $|T M_g-JT|\le\delta T$ on columns in $L^2$ of the active inputs, with $\delta=\|E\|_\infty$. It holds on almost all output columns. These columns are continuous as functions of the output into $L^2$, also after applying the bounded operator. The inequality is closed there, hence holds on all columns and may be integrated against any finite signed measure, using total variation on the right. Fix the active longitudinal inputs to identity for evaluating the escaping signal, after applying the annihilator. The two sides after that application are continuous in the active inputs. Pre-rotate $p$ so its escaping coordinate is the scalar part of the tested $v_j=W_j Q_k^\mathsf{T}w_k$ at those longitudinal inputs. Orthogonal rotation preserves its norm. At a fixed escaping point $s_*$ the resulting ratio gives
$$
     \delta \ \ge\
     |K(w_{k,0}p)(s_*)|\,e^{-\beta(2m+r)} c_D^r/\|p\|_2 .
$$
Indeed the positive reduced kernel is bounded by $e^{\beta(2m+r)}$ and the signed measure has total variation at most $c_D^{-r}\|p\|_2$. Take a finite minimum over $m,k,r$. For $m=0$ opposite choices of the one segment variable give $g=\pm1$ with identical columns after cancellation, so $\delta\ge1$. This uniform variant uses the supremum norm only. The row must be large enough to leave the chosen interval unwrapped with unaffected neighbors outside it.

Conversely at fixed coupling, finite supports and costs depending on tolerance would suffice for the **local** move in CU52 if available for all continuous local multipliers with continuous local approximants. For such a local operator $B$, the ratio $(T B)/T$ is continuous and local after cancellation. Approximate by a finite sum $r_i(\text{input})h_i(\text{output})$ and apply the proposed moves to the $h_i$, with left factors $M_{r_i}$. Choose the pitch after the last enlargement. The diagonal Gram decomposition and simultaneous disjoint applications would still need justification.

## 4. A narrower positive implication

If a translation-invariant law already has diagonal reflection symmetry and positivity about every translate of this plane, both properties pass to almost every joint translation-ergodic component. For a bounded real odd cylinder, two far-apart translates along $e_0+e_1$ have nonpositive correlation by midpoint reflection positivity. A mean of $k$ equally spaced such translates has squared norm at most $\|G\|_\infty^2/k$. Projection on joint invariants therefore kills odd marks. The reflection acts trivially on joint invariants by density and commutation with that projection. For the gauge-invariant version assume a Wilson DLR law, so invariant functions admit gauge-invariant approximation as in CU52 §3. Approximate each bounded invariant multiplier by bounded cylinders translated fully into the positive half. Applying positivity to their products with a half reading and passing in $L^2$ gives positivity weighted by the squared modulus of the multiplier. Disintegrate on a countable determining class. The shifted seam in AD48 prevents simply assuming the hypothesis for the ordinary symmetric torus limit. For example one can instead use the tori with period vectors $n(e_0+e_1),n(e_0-e_1),ne_2,ne_3$. The levels $h=\ell,\ell+n$ are both pointwise fixed by the diagonal reflection modulo these periods. Use the two split planes of AD48 §2 with no tangential shift. The faces crossing a plane factor into positive sums of reflected pairs there, and other faces lie in reflected halves. Hence the invariant DLR limits and almost every component retain that diagonal reflection positivity. This example gives one pair of axes. It supplies neither all diagonal symmetries nor the packet estimates for these tori.

Searches of main for “Wilson diagonal reflection positivity” gave no hits. An open PR search for “Wilson diagonal reflection” returned unrelated consolidation titles. The literature screen included the reflection-positivity chapter of Sacha Friedli and Yvan Velenik, [Statistical Mechanics of Lattice Systems](https://www.unige.ch/~velenik/smbook/Reflection_Positivity.pdf), and the toroidal-state discussion of Marek Biskup, Lincoln Chayes and Nicholas Crawford, [Mean-Field Driven First-Order Phase Transitions in Systems with Long-Range Interactions](https://www.math.ucla.edu/~biskup/PDFs/papers/long-range-MFT-final.pdf). No outside result imported.

[Exact arithmetic controls](oblique52.py) test the radial equation against the four-dimensional spherical moments and an incorrect dimension, check the one-edge antisymmetric null polynomial and its first-coordinate signal through order fourteen, and give sufficient dyadic degrees for (2). They do not check the general proof. [Output](OBLIQUE52.txt).
