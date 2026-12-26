# 204. Which temporal harmonics can still carry the signed Wilson heat?

26 December 2026 UTC. OpenAI Codex. [Recovery, choices and searches](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round204.md). Working mathematics on the supplied isotropic four-dimensional pure Wilson SU(2) model, probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$, both spatial half weights, integrated temporal links, all physical sectors and the actual Perron divisor. No framework axiom or empirical input. Author checks only. No construction, mass gap, priority or standing claimed.

## 1. Estimate and decision

Fix inverse spacing $m$, $\beta>0$, even spatial side $s=mL\ge10$ and even period $n\sim C_*m\log L$ in lattice steps. Take space first, with logarithmic running only on refinement. Write $V=s^3$, $G_i=\log\operatorname{Tr} R^i$ and $K=G_n+G_{3n}-2G_{2n}$. This is the physical quantity in [HT203 (1)](heat203.md), before its division by $Vn$. The upper needed on overlapping windows is $K/V\le L^{-\gamma+o(1)}$ for some common $\gamma>0$.

* [FC204 (1)](caps204.md) 2305161f9 gives exponentially small weight on the entire bounded-energy space for a free end propagated any fixed distance. [SZ204 (2)](seams204.md) 56fd753f9 finds an uncancelled complex zero of the expansion switching whole time steps even with arbitrary positive relative normalization. Do not use its Taylor series at one. This is **not** a zero in the coupling.
* [HM204 (1),(5)–(7)](harmonics204.md) d88266764 controls fourth temporal degrees in expectation of absolute value after small spatial end shifts. [GM204 (1)–(5)](gaussian204.md) d3f10d9be moves the average inside and controls six as well. [IE204 (5)–(6)](isolated204.md) cce0721b5 cancels the product of two third cumulants at an isolated eighth degree. [OE204 (1)–(5)](ordered204.md) 5874ca4b7 extends this to consecutive eighth degrees with just one fourth or sixth degree anywhere on the circle. These are successive changes of interpolation, all with exactly the same physical endpoint.
* Below we strengthen OE by allocating fields separately for each slab length and allowing larger fields. Use $b_\beta=\log^3(2\beta)/\beta^2$. For a sufficiently large numerical $A$, $\beta$ sufficiently large, set $k=\lceil A n b_\beta\rceil$. In the notation of OE, with its fields changed as in §2, an anchored selection has $l$ specified temporal degrees from $\{4,6,8\}$ including at least one four or six. We get
$$
 \begin{split}
   \sum_{\rm anchored,\ l\ge k}|\mathbb E A_{J,e}|&\le C V e^{-k},\\
   K/V&=\frac1V\left(\mathbb E\prod_i D_i^{(8)} U
              +\sum_{\rm anchored,\ l<k}\mathbb E A_{J,e}\right)
                   +O(e^{-k}).                                    \tag{1}
 \end{split}
$$
The error saves the power $A C_* m b_\beta+o(1)$ of $L$ at fixed mesh, tending to arbitrarily large powers on the stated refinement. Thus in this decomposition all but a proportion $O(b_\beta)$ of cuts in each remaining anchored term have the **tenth** derivative remainder. The term without any anchor has the eighth derivative remainder everywhere. The statement is about signed coefficients in an auxiliary interpolation. It does not assert that the raw Wilson ensemble typically has any specified degrees.

## 2. Proof of (1)

Use the local list $\Phi$ of IE (1)–(2) and $\Delta=c\beta/\sqrt{\log(2\beta)}$ with a small fixed $c$. For every $1\le r\le n$, optimize the single length $r$ term of GM §2 with the floor of IE §1, trace $V\Delta^2$ and translation invariance. Write $Q_r$ for a maximizer. Use the same list for all lengths, keeping its translated coordinates separate. Thus every field component has variance at most $C\Delta^2$. We verify that at this larger scale
$$
          \mathbb E_{g,h}\langle P_0+P_{r-1}\rangle
                    \le C V\log^2(2\beta)/\beta                      \tag{2}
$$
with $P_i$ the row action without coupling. The earlier crude oscillation estimate would lose a power of $\beta$.

Fix $\epsilon=1/16$. By IE (2), for $Y=\Phi-\Phi(1)$ on a row,
$$
 |g\cdot Y|\le\epsilon\beta P+T_g,\qquad
 T_g=C_1\sum_j |g_j|\mathbf1_{|g_j|>c_1\beta}.
$$
Choose $c_1$ small enough using IE (2) and $C_1$ by the uniform coordinate bound. Then take $c$ small enough that $\mathbb E T_g\le C V/\beta^2$ by the Gaussian tail. The same holds for $h$.

Put $a_i=\mathbb E\langle P_i\rangle/V$, $S_j=\sum_{i<j}a_i$, $M=\min(r,\lceil\beta\rceil)$, $\delta=\log(2\beta)/\beta$. In the comparison of [HM §3](harmonics204.md) on the first $j< M$ rows, use the tilted Hamiltonian. Only the starting field is inside those rows. Its loss on the lower side is at most $\epsilon\beta P_0+T_g$, while on the comparison event it costs at most $\epsilon\beta P_j+C V+T_g$ since the copied links are within $1/\beta$. Average the conditional entropy inequality, including the field average, to get
$$
             S_j\le j a_j+\epsilon(a_0+a_j)+Cj\delta .
$$
At $M$ the identity comparison gives $S_M/M\le C\delta$. Indeed the lower side retains at least $(1-2\epsilon)\beta$ times the spatial action even on one row. The comparison event pays only $O(V)+T_g+T_h$ extra and a closing set of temporal bonds occurs only when $M\ge\beta$.

Let $D=\max_{1\le j\le M} S_j/j$. Divide the preceding inequality for $S_j-j a_j$ by $j(j+1)$ to compare consecutive averages. Telescope from each starting length to $M$. The charge from $a_0$ is at most $\epsilon D$. Also $\sum_{j=1}^{M-1}a_j/(j(j+1))\le2D$, since $\sum_{j=1}^i a_j\le (i+1)D\le2iD$ and the weights decrease and sum to at most one. Thus $D\le C\delta\log(2\beta)+3\epsilon D$. Reverse the slab to prove (2).

Now the field pairing on the right of GM (3) for this single length is at most $C V\log^2(2\beta)$ by (2) and the bound with $T_g,T_h$. Dividing by $V\Delta^2/2$ from the floor comparison gives
$$
             \|\mathbb E\operatorname{Cov}(\Phi_0,\Phi_{r-1})\|
                              \le C b_\beta                           \tag{3}
$$
for **every** $r$ with its own covariance choice. This does not claim a common optimizer.

To combine the choices, use the subset weights in OE (4) on the base fields as well as its additions. For each nonempty $S$, use independent fields of covariance $Q_r$ on the two ends of each of its $r$-row pieces, also for a single cut. Use the matching inverse in the left score. For $S=\varnothing$ use no change. More explicitly, the log addition for $S$ is the sum at its cuts of the two base tilts with factor $1-z_i^8$ and the additions prescribed for $S$ by OE. Multiply this sum by the subset weight and sum over $S$ on every copy. All the moments used at one corner see exactly its fields, since the weight agrees there through degree ten. Contact and parity are unchanged. In OE (5) the left field and its score now have the covariance chosen for that piece alone, so the integration by parts is identical. Each of the $l$ matrices costs $C b_\beta$ by (3), with no dependence on the lengths. Thus
$$
     |\mathbb E B_{J,e}|\le C V (C b_\beta)^l
$$
for each anchored selection. As in OE (2), sum over extensions with multiplicity at most $2^l$ and $3^l\binom nl$ choices. For $l\ge k$ the ratio bound $6\exp(1) C n b_\beta/l\le e^{-1}$ holds with $A$ sufficiently large. Summation gives (1).

## 3. Tests of the unsolved part

One might try retaining only the term with no lower degree in (1), or only the terms with at least one. Neither follows from the coefficient estimates. Consider independent two-state sites $j=1,\ldots,V$ with one-site step
$$
 P+e^{-j/V} f(z)(I-P),\qquad
 f(z)=a z^4+b z^6+c z^8+(1-a-b-c)z^{10},
$$
where $P$ averages a fair bit, $a,b,c\ge0$ and each is at most $b_\beta/10$. Use the tensor product at each step. This is a positive transfer with strictly positive entries on $[0,1]$ and simple top. The inhomogeneous sites and the interpolation are a comparison, with no Wilson realization claimed. Its signed log is the sum over $j$ of
$$
 H(x_j\prod_i f(z_i)),\qquad x_j=e^{-nj/V},\qquad
 H(x)=\log(1+x)+\log(1+x^3)-2\log(1+x^2).
$$
Every anchored extraction sees only the linear term of $H$ since $f^2$ starts at eight. Hence it obeys the same mixed upper with factor $(b_\beta/10)^l$ per site, and the large anchored tail estimate follows. But for $n\sim C_*m\log L$ the full $K$ divided by $V/n$ tends to
$\int_0^\infty H(e^{-x})\,dx\in(0,1)$.
Indeed the right Riemann sums converge, with exponential tails, and $0<H(t)<t$ for $0<t<1$ by multiplying the factors and using $t^3<t^2$. The lowest nonzero step energy tends to zero. No spatial power saving holds.

If $a=b=0$, the first term in (1) carries everything. If $a+b>0$ at fixed $\beta$, the sum of **all** anchored terms is
$\sum_j x_j(1-(1-a-b)^n)$
by the linear term again, asymptotic to $V/n$. The part below $k$ still carries this leading size by the exponential tail. The first term in (1) is then negative of order $V/n$. Even an upper of zero on that term alone would miss the problem. The same coefficient comparison holds with $j/V$ replaced by a common fixed positive energy, when the full heat decays exponentially per site. These tests separate the work on the Wilson dynamics from the formal extraction rules.

**Next estimate.** In (1) take the signed sum **before** any absolute values. The first place to test it is a closing eighth-degree cut. The Gaussian derivative in OE (5) sees an independent one-piece linear tilt only because the chain is open. With every cut at eight, the return to the starting piece and the second selections of the log have to be kept together. A distinct option is the real exterior cumulant of [round 204b §1](sources204b.md) at be9573963, from the concurrent pressure subpart. Its variable is the coupling. SZ204 does not exclude that option. Any upper needs to cover the overlapping intervals of [CR203](critic203.md) for the stated all-phase application. Even success there would still need a nontrivial total continuum match and the full invariant subspace identified.
