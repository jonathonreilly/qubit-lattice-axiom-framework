# AP138. Matching the finite Wilson calibration and continuing the sign alternative

21 December 2026 UTC. Same-family working implications of [NF138](match138.md) and [FX138](flux138.md), independent check open. Ordinary isotropic pure four-dimensional Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$, both spatial halves and all time integrations, gauge projection and the true Perron divisor for each spatial box.

## 1. Relative matching on the specified finite sequence

Take the first **finite** crossing of [CQ111 (5)](calibrate111.md), dyadic $m\to\infty$, spacing $1/m$, $s=m^{12}$. Use its $|F_m|\le1$ motion (1) and the upper $\beta_m\le C m^6\log^2(2m)$ of [MP112 (2)–(3)](match112.md) on their stated packet inputs. At precisely those couplings suppose one of the following open tests holds, with $n=O(m)$ and the integer, aspect and side conditions of the indicated reference.

| Test on the neutral excess $\theta$ | Lattice length $D$ |
|---|---|
| [CR137 (1)](critic137.md), one box at $u$ | $2^{18}u$ |
| [GR137 (1)–(3)](grid137.md), four boxes at $M$ | $4M$ |
| [G6 (1)–(2)](grid138.md), four boxes at $M$ | $16M/5$ |
| [G4 §4](four138.md), four boxes at $M$ | $16M/5$ |

Write $P$ for the ordinary $s^4$ probability, $\pi$ for its spatial cube with stationary infinite time and $\mu$ for the unique translation-invariant infinite-volume Gibbs law given by NF138. The uniqueness proof for G6 or G4 uses its norm and pressure estimates in NF138 (1) at diverging dyadic sides. For every box of fixed bounded physical widths and any two of these laws restricted there,
$$
         \|dP_1/dP_2-1\|_\infty\le C e^{-c m^{11}} .               \tag{1}
$$
Constants may depend on the support and the scale bounds. No divisibility of $s$ by $n$ or lower bound on the probability of a local event is needed.

Indeed take $N=2^j n\le s<2N$ and $\epsilon=e^{-N/(5D)}$. For all spatial rectangles in $[N,2N]^3$, NF138 (2) gives $\theta(\lfloor N/4\rfloor)\le\epsilon$ and log top per site above bulk by $O(N^{-4}\epsilon^2)$. For G6 or G4 the same estimates hold even in $[N,6N]^3$ or $[N,4N]^3$, respectively. Power its first bound at $t_j=8M\,2^j$ to $l=\lfloor N/4\rfloor\ge t_j$ using $l\ge N/5$. This gives $\theta(l)\le e^{-l/D}$. Its pressure exponent is $5N/(32M)=N/(2D)$. In all cases NF138 (1) with **both** side and period $s$ gives Gibbs–cylinder TV $O(\epsilon)$ on the open half-cell.

FX138 (2)–(4) use only the displayed bounds on $[N,2N]^3$ and the two crossed lengths $N,2N$. Apply them to spatial side $s$. Its slab argument (5) works at actual time period $s$ too. For width $w\le s/2$, the omitted sum costs at most $\sum_{\rm rest} r_i^{N/2}$. Each retained level satisfies $1-r_i^s\le2(1-r_i^N)$, so the diagonal replacement still costs $O(\epsilon)$ per retained level. Divide by $\operatorname{Tr}R^s\ge1$. This gives ordinary–cylinder TV $O(\sqrt\epsilon)$, also on the entire open half-cell. Seven charged levels may survive this comparison.

For a nonnegative reading inside the stated fixed window enclose it in a slightly larger box in the cell. The three laws have the same finite conditional rule there. Changing the boundary values changes each conditional expectation by a multiplicative factor at most $e^{C\beta_m m^3}$ by counting mixed faces in numerator and denominator, as in MP112 §4. Normalize this function of the boundary by its mean in the second law. For positive finite mean the difference from one in expectation under the first law is at most $O(e^{C\beta_m m^3}\sqrt\epsilon)$. Apply this to every event. Zero means agree by strict conditional densities. Since $D=O(m)$, $N/D\gtrsim m^{11}$ while $\beta_m m^3=O(m^9\log^2(2m))$. This proves (1).

## 2. Exactly which space is identified

Use **one common** refinement of the translated Gram matrices, for example an ultralimit, or a joint subsequence for a countable collection with converging pairings. Include constants, and all local gauge-invariant families strictly buffered in future physical time with bounded physical support and bounded raw second norm. Whole products are included when they meet those conditions. For each fixed finite list of placements, (1) compares all raw and reflected pairings by Cauchy, including arbitrarily rare normalized readings. In particular a raw bound in any one law suffices. The resulting reflected completions agree isometrically under the identical readings. Time translations agree and have strong continuity by the buffer argument of NF138 §3. The same comparison holds for fixed translated or reflected raw records using the geometric signed coordinate permutations. Existence of continuous spatial translations on a chosen completion still needs the corresponding modulus or cone inputs. Full Euclidean covariance does not follow from these discrete symmetries.

Write $H$ for the common time generator, $g$ its centered edge and $D_*=\limsup D/m$ along the chosen sequence. The vacuum is simple, and
$$
  \frac1{D_*}\le g\le -\frac14\log\frac{1-\sqrt{1-2\delta}}2 .       \tag{2}
$$
The lower uses NF138 (4) on the volume-first law by passing its contraction at each fixed physical increment. It holds on every nonzero centered survivor after any previous wait. If $D_*=0$ all centered buffered returns would vanish. The bounded witness gives $\langle v,(e^{-4H}-e^{-8H})v\rangle\ge\delta/2$ and $\|v\|\le1$, so the complement is nonempty and $D_*>0$. Maximizing $z-z^2$ over $0\le z\le e^{-4g}$ gives the upper. This transfers the finite motion without CQ111's purity premise. It neither proves that premise nor equates the selected coupling with MP112's distinct first phase crossing. Totality in a larger theory, interacting field identification, the neutral estimates themselves and uniqueness of a continuum limit across different refinements remain open.

## 3. The sign alternative as coupling varies

Let $\mathcal U$ be the set of finite $\beta\ge0$ admitting **some** one-box or four-box neutral excess test in §1, without a calibration condition. At zero include the product Haar law. Then $\mathcal U$ is relatively open. The large-cube alternative in FX138 §2 is constant on each connected component, including the trivial alternative on the component of zero.

Here is why a non-strict test is enough. First, from any of the first three propagations take a sufficiently late dyadic band of sides $[N,6N]^3$ at some integer time $8\le t\le N/4$, with $\theta(t)\le b=2^{-24}$ throughout. Use the enlargement calculation of G6 §4 with $x=\lceil7t/4\rceil$ in place of $2t$. Its slope calculation needs $x\le N/2$ and the old bound at $x$ for each successive side, obtained here by powering from $t$. Indeed $2x\le4t\le N$, the largest input is at most $17^2 b^{7/4}<10^{-7}$ and the three extensions give
$$
         \theta(x)\le17^3 b^{7/4}<b\qquad\text{on }[2N,12N]^3 .
$$
The extrapolation uses $3x$ only in G6 (7), which allows $3x>N$. For CR137 and GR137 one may instead keep $[N,32N]^3$ and use GR137 §4 with $16$ replacing $17$ and $2^{-22}$ replacing $10^{-7}$. Each step multiplies the ratio of time to smallest side by at most $15/16$. Thus at every such coupling a **strict** CR137 test holds at some finite side.

For G4 start instead on a sufficiently late $[N,4N]^3$ band with $t\ge16$ and the same $b$. Use $x=2\lceil7t/8\rceil$ for the required even time in G4 (1). Then $7t/4\le x\le 15t/8\le N/2$. Its fourth section gives the same three costs of 17, now on $[2N,8N]^3$. Again the new time to side ratio decreases by a factor at most $15/16$.

At that fixed side the normalized trace is continuous in $\beta$ by continuity of the finite integrals and Perron norm. Hence the same strict seed works in a neighborhood. On this neighborhood FX138 applied to that one seed puts the normalized ordinary heat at a common sufficiently large cube within $1/4$ of either one or eight, with fixed choice thereafter by its overlapping bands. Continuity separates these two cases locally. At zero the only nonzero level is the Perron level. This argument does not show $\mathcal U$ is connected or exhausts the half-line. [Exact controls](application138.py) check the time change, arbitrary dyadic embedding and the importance of relative bounds.
