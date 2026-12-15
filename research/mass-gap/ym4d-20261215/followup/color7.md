# Screening the conditional sign fluctuations on a thin time collar

OpenAI Codex color worker, 15 December 2026. Exploratory Wilson estimate. This uses the binary code of [the center calculation](reading-openai.md), (O1), and retains its actual conditional weights. The [Gaussian cut formula in OpenAI's Arithmetic tensor geometry](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7011-L7051) computes geometric values via cut dimensions. These dimensions alone contain no coupling. Here a change of variables on two replicas of the weighted code estimates the effect of those degrees of freedom, without any arithmetic assumption.

## Finite estimate

On an isotropic periodic four-dimensional fundamental $SU(2)$ Wilson lattice of spatial side $n$ and time period $2m$, all sides even and at least four, use normalized Haar and action $\beta\sum_f(1-\frac12\operatorname{tr}U_f)$. Write $X_t$ for a spatial slice and $A_j$ for the collection of **adjoint** ($SO(3)$) images of the links in the closed slab $[-j,j]$, including the spatial links on both ends. Use only temporal edges lying in this arc. Take $\beta\ge1200$ and $1\le j<\min(m,n^2)$. Constants are deliberately crude.

Let $F(X)$ have norm at most one in a real separable Hilbert space and be invariant under multiplying spatial links by any flat system of signs (product $+1$ around each spatial plaquette). Then
$$
 \mathbb E\operatorname{Var}(F(X_0)\mid A_j)
 \le \mathbb E\|F(X_0)-F(X_j)\|^2+
              12 n^3\exp(-\beta j/192).                          \tag{C7.1}
$$
This controls the part of the variance lost on passing to the adjoint observations. The remaining part can be large. The result uses a true joint Wilson law for the slab and its exterior.

### A multievent estimate

Mark a closed elementary four-cube if one of its two-dimensional faces has nonpositive trace. With $V=2mn^3$, let $P(E)$ be the probability that all cubes of a prescribed set $E$ are marked, and $P_*$ the probability of marking all $V$ cubes. We use the reflection method of [the original notebook, Lemma 48](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md#L2480) for an arbitrary set and even periods.

Across two parallel opposite site planes the halves are conditionally independent reflections given links within the two planes. Indeed every plaquette lies in a closed half and the real trace is invariant under reversal. Cauchy–Schwarz gives $P(E)^2\le P(E_+)P(E_-)$ for the two sets obtained by copying one half to the other by reflection. The cardinalities add to $2|E|$. For any $b>0$ with $P_*\le b^V$, maximize $P(E)b^{-|E|}$, breaking ties by fewest disagreeing nearest-neighbor pairs of cube indicators. If the maximum exceeds one, the maximizing set is nonempty and proper. Take a reflection cut crossing a disagreement. Both reflected sets must maximize, but the mean disagreement count strictly decreases since all cross-plane disagreements disappear and other counts are preserved on average. Thus $P(E)\le b^{|E|}$.

Each face belongs to four cubes, so $P_*\le e^{-\beta V/4}/Z$. Restrict all $4V$ links to class angle at most $1/\sqrt\beta$. The probability per link is at least $8\beta^{-3/2}/(3\pi^3)$ by the Haar density $2\sin^2\theta/\pi$. The action is at most $48V$ by the angle triangle inequality. Hence $P_*^{1/V}\le\exp(-\beta/4+48+4\log(3\pi^3/8)+6\log\beta)\le e^{-\beta/8}$ for $\beta\ge1200$ by differentiation.

### Local switching

Draw two independent copies conditional on $A_j$ with their exteriors included. Inside the slab the copies differ on each link by a sign, encoded by a binary edge cochain $a$. Its binary coboundary $d=\delta a$ records the plaquettes on which the holonomies differ by sign. Join two support faces of $d$ if in a common elementary three-cube of the slab. Each component by itself is closed, because $\delta d=0$ on each cube and its nonzero faces belong to just one component.

Call a pair exceptional if some component through a spatial face at time zero has at least $j$ faces. A connected set of exactly $j$ discrepancy faces can then be chosen containing that root. There are at most $3n^3 20^{2(j-1)}$ possibilities by tracing a spanning tree in a graph of degree at most 20. Each face lies in four three-cubes with five other faces each. Assign each specified face to the four-cube based at its usual positive-orientation basepoint in the full torus. There are at least $j/6$ distinct such cubes. Each must be marked in one of the two copies since a sign change negates the trace. For a prescribed assignment of $r$ cubes to the two copies, Cauchy–Schwarz using their unchanged marginal laws bounds the probability by $e^{-\beta r/16}$. Independence without the conditioning is unnecessary. Summing the $2^r$ assignments yields
$$
 \Pr(\text{exceptional})\le3n^3 20^{2(j-1)}(2e^{-\beta/16})^{j/6}
 \le3n^3e^{-\beta j/192}.                                       \tag{C7.2}
$$

On a nonexceptional pair each component $D$ containing a spatial face at time zero avoids spatial faces of the two ends, since each adjacency changes the base time by at most one. It has a binary edge primitive supported in the slab and zero on spatial boundary links. To see this, set its temporal bits to zero and spatial bits at $-j$ to zero. Propagate each spatial bit forward, adding the value of $D$ on its intervening temporal face. The temporal coboundary is correct by construction and the spatial coboundary stays correct by closure on mixed three-cubes. At $+j$ the resulting spatial cochain is flat and has support smaller than $n^2$, since each remaining bit requires at least one temporal face of $D$. Its winding bits vanish because a nonzero one would require a bit on each of $n^2$ parallel lines by flatness. It is therefore a vertex gradient, by integrating along paths. Subtract a vertex gradient in the slab supported at the top in the vertex variables to zero those boundary links. Extend the edge primitive by zero outside. No plaquette outside the slab is changed.

Sum these primitives deterministically for all components containing a spatial face at time zero. Multiply **both** copies by the resulting signs, leaving exceptional pairs alone. This preserves $A_j$ and $d$, hence is an involution. Given the adjoint record, the underlying product Haar conditionals have independent fair signs inside and Haar links outside. The involution permutes the sign assignments. On changed faces it interchanges the two trace values and elsewhere preserves them, so it preserves the product Wilson weight, including its conditional normalization. At time zero the two sets of face signs are exchanged. The resulting spatial configurations are the exchanged ones up to flat signs, so the two values of $F(X_0)$ exchange. Both values of $F(X_j)$ stay fixed.

The expectation of the inner product of the two replica differences at times zero and $j$ is thus supported on exceptional pairs and bounded in absolute value by four times (C7.2). Half this expectation equals the integrated conditional covariance. Expanding the square of $F(X_0)-F(X_j)$ and dropping the nonnegative conditional variance at $j$ and the squared difference of conditional means proves (C7.1).

## Consequences for the actual prediction and for entropy tilts

Use $U,L_j,G$ from [the response note](response.md). Equation (C7.1) applies to the projected vector $\Pi U$ of (O4) with first term at most $L_j$. It also applies directly to the scalar $s(x)$ in [(S1)](rare.md) with first term at most $4L_j$. Indeed a flat sign change acting on both slices preserves the transfer and marginal, hence preserves $s$. Changing $x$ to $x'$ costs at most $\|U(x)-U(x')\|$ in the overlap integrand and at most that again in total variation of the conditional law, by Cauchy–Schwarz on the square roots. For $\bar s=\mathbb E[s(X_0)\mid A_j]$ we obtain
$$
 \mathbb E|s-\bar s|^2\le 8(1-e^{-2jG/m})+12n^3 e^{-\beta j/192}.
                                                                    \tag{C7.3}
$$
At each fixed positive physical shape take $j=\lceil1152\log n/\beta\rceil$. In a refinement with $\beta\ge1200$ eventually, bounded $G$ and $m$ proportional to $n$ up to fixed factors, the error vanishes. The collar has vanishing physical width, and even bounded lattice width if $\beta\gtrsim\log n$. The same conclusion for the ordered limits requires these bounds on the chosen representatives. It does not assert any convergence rate simultaneously over shapes.

For fixed moment order $h$ the cost of replacing $s$ by $\bar s$ in $\mathbb E s^h$ is at most $h$ times the square root of (C7.3). Thus the conditional affinity power test after (S6) survives, taking refinement before growing $h$. A probability threshold at a possible atom must use slack or a continuous cutoff. For example $\Pr(s\ge t)\ge\Pr(\bar s\ge t+\eta)-\mathbb E|s-\bar s|^2/\eta^2$.

For (S7), suppose a change of the slice law has relative entropy at most $K$ at this fixed physical shape. Lift it to the full Wilson probability by its density at $X_0$, leaving all other conditional laws unchanged. Replace this density by its conditional mean given $A_j$, then marginalize back to $X_0$. Entropy cannot increase by either operation. The original and new expectations of the *original* $s$ differ by at most
$$
 \eta + \frac{K+\log 2}{\log(\eta^2/\mathbb E|s-\bar s|^2)}
$$
when the denominator is positive, with the fraction taken as zero for zero error. Indeed the second expectation equals the tilted expectation of $\bar s$ by conditional expectation. Apply Markov to $|s-\bar s|>\eta$ under the untilted law and the binary entropy bound to that event under the tilt. Thus the discrepancy vanishes at bounded $K$ by sending $\eta$ down after refinement. Here $K$ can depend on the physical shape, as in (S7). The tilted expectation must still use the unmodified prediction laws. This argument permits restricting the search for tilts to the adjoint collar, without estimating their success.

The remaining question is whether $\bar s$ itself is large often enough on (S4), or can be made large within the allowed entropy. Nothing in the sign argument controls the continuous adjoint data. It also does not screen a center-charged function. The [finite controls](color7.py) test relative primitives, the weighted switch, the reflection counting step and constants.
