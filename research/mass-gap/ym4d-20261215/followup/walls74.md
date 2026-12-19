# WS74. A sparse set of observations contains the entire low-energy space

19 December 2026 UTC. Input d7e9c25e. OpenAI Codex, owner-specified lane ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof, independent review open. Compare [SW56 §5](wall56.md), [QS73 §2](slabs73.md) and [LT74 §1](late74.md). Here even the walls have only finite precision with independent deletions. The estimate is for arbitrary local tests on the original field and uses no pin-uniform large-coupling expansion.

## 1. Statement on the infinite lattice

Fix $\beta>0$. Use the isotropic pure four-dimensional SU(2) Wilson Gibbs law with probability Haar and plaquette half trace. For the spectral assertions use a stationary law with the ordinary time joining and positive row transfer of [two-slab (708) and the paragraph before (710)][join]. Write $X_t$ for the spatial row at time $t$, $P$ for the positive self-adjoint contraction on $L^2(X_0)$ and $E=-\log P$ for lattice energy with $+\infty$ at zero. The ordinary joining identifies a positive-time word $f$ with $E_\mu(f\mid X_0)$ in the reflection space. No simplicity of the eigenvalue one is assumed.

Choose an integer $k\ge1024$. Partition the base sites into translates of $[0,k)^4$ by $k\mathbb Z^4$. Fix
$$
 b=\lceil12\log_2 k\rceil+60 .
$$
Observe a link only if **some** base coordinate modulo $k$ is in $[0,b)$ or $[k-b,k)$. At each of these links use [QS73](slabs73.md)'s cells of diameter at most $1/(512\sqrt{1+\beta})$ and independent missing probability $p\le1/8192$. All other links are unobserved. The fraction scheduled is $1-(1-2b/k)^4\le8b/k$.

Let $\mathcal V_k$ be the closed linear span in $L^2(X_0)$ of the conditional means given $X_0$ of bounded functions of **finite** such records in the closed time half $t\ge0$. Include constants. The independent reporting coins are averaged in the conditional mean. Then
$$
 \boxed{\qquad
 \mathbf1_{[0,(\log k)/k)}(E)\, L^2(X_0)\ \subseteq\ \mathcal V_k .
 \qquad}                                                         \tag{1}
$$
This includes the entire invariant space, point and continuous spectrum in the indicated band, with every multiplicity. In particular a state invisible to all those finite observations has energy at least $(\log k)/k$ in lattice units. This is a **lower bound on the invisible space only**. The space that can be seen includes the vacuum and may contain positive energies arbitrarily close to zero.

There is also a local, bounded version with a shrinking physical padding, in §4. We first give the finite comparison behind both results.

## 2. A conditional estimate for boxes of blocks

Use a finite union $\Lambda$ of the blocks above, with links assigned by base. Take any finite support $S$ of links in it. Suppose every block meeting $S$ is at block sup distance at least $R$ from the complement, $R\ge6$. Let $n_S$ be the number of blocks meeting $S$. Take any measurable $|f|\le1$ on $S$. Given the reports inside $\Lambda$, compute the expectation of $f$ in the **finite Wilson rule**, restricted to these reports, with arbitrary fixed outside links, for instance identity. Call the resulting table $D_f$. It has modulus at most one and uses no infinite-volume prior. Ignore null cells. Average its private report coins on the actual field to give $\widehat f$.

For every exterior distribution compatible with the finite rule,
$$
 \boxed{\displaystyle
 \left\|E_\mu[f-\widehat f\mid\text{all links outside }\Lambda]\right\|_\infty
                   \le 4 n_S k^{-(R-3)} .}                         \tag{2}
$$
This works also on a torus with room for the box and its incident faces. Missing data in unobserved interiors are deterministic. The sup is after averaging the independent deletions, not over those deletions.

Fix the mask and the reports. Compare two draws at two different exteriors as in QS73. Call a plaquette eligible if it lies in the free list and all its links have reports present. Absorb its constant and four one-link log terms using representatives from the cells. The remainder has absolute value at most $6\beta a^2$ where $a=1/(512\sqrt{1+\beta})$ by the six mixed differences of the quaternion product. With its lower constant removed the factor expands into one plus a nonnegative remainder. In each sample the corresponding mark is active with conditional probability at most $12\beta a^2$. Conditional on both fields these marks are independent over plaquettes and samples. All ineligible plaquettes are active. Use all plaquettes incident on free links, including those touching the fixed exterior.

If no link of $S$ connects to the exterior by plaquettes active in either copy, exchange the components meeting $S$ with their marks between the two samples. No incident active plaquette of an exchanged component is left out. Split one-link factors agree, the union of active sets is unchanged, and the product of weights is invariant. As in QS73 this bounds the variation of the entire law on $S$ by the connection probability. The variation is for joint readings, even if $f$ is a complicated function of the full interior.

Dominate this union by declaring every fully reported plaquette active independently with probability $24\beta a^2$ in addition to the deterministic activations. This follows by conditional sampling with uniform coins. Thus the dominating process uses just independent marks and the mask. Its connection probability bounds the worst comparison before averaging the mask. We bound the resulting unconditional probability next.

### Crossing a neighborhood

A block $B$ at sup distance at least three from the complement can be used as a starting block. Call it bad if there is an active path of links from it to outside its radius-one neighborhood of blocks. Stop at first exit, so its test can be made within radius two. A step via a common face changes base coordinates by at most one. In the coordinate of exit the path traverses a wall of a neighboring block. More precisely, in the positive direction with starting block coordinate interval $[0,k)$ it crosses the levels $k+1$ through $k+b-2$. Use the last visit to the first level before the first visit to the last. All incident faces of these steps have every base in $[k,k+b)$ in this coordinate. The negative exit uses $-2$ through $-b+1$. Other coordinates can be in any of the neighboring blocks. All these faces are inside the test neighborhood.

So some link in the radius-one neighborhood starts an active chain of length at least $b-3$ using only faces whose links are scheduled. Take a shortest chain in this restricted list between the two crossing links. Nonconsecutive faces do not share a link and there are at most $6\cdot20^{n-1}$ chains of length $n$ from a link. Keeping only odd faces gives a probability at most
$$
       (4p+24\beta a^2)^{\lceil n/2\rceil}\le40^{-n}
$$
since their link lists are disjoint. There are at most $4(3k)^4$ possible starting links. Summing over lengths gives
$$
 \Pr(B\text{ bad})\le u=4096\,k^4 2^{-b},
       \qquad q=9^4\sqrt u\le k^{-4}.                             \tag{3}
$$
Events for blocks at distance greater than four depend on disjoint masks and marks.

If a link of $S$ connects to the exterior, follow that path up to a block at distance three from the complement for the first time. Every visited block up to and including that one is bad, since the remaining path goes outside its radius-one neighborhood. These blocks contain a chain from the starting block to the last at block steps of at most one. In the same visited set choose a shortest chain allowing steps of sup length at most four. Consecutive terms may depend, but nonconsecutive ones have disjoint tests. A chain of $n$ blocks has probability at most $u^{\lceil n/2\rceil}$ of all being bad, and at most $(9^4)^{n-1}$ choices given the start. Its length satisfies $4(n-1)\ge R-3$. Summing over $n$ and the starting blocks gives at most $2n_S k^{-(R-3)}$ by (3). This argument treats uncontrolled propagation anywhere in a block interior as free.

The difference of expectations of $f$ costs at most twice this probability after averaging. For a fixed real exterior, disintegrate first over the independent mask and reports under that exterior and compare the two posterior expectations at the very same reports. This proves (2), without matching the probabilities of reports at the two boundaries.

## 3. Detecting a reducing spectral subspace

Let $\Pi$ project onto $\mathcal V_k$. It is invariant under a forward time shift of $k$ steps in the sense that $P^k\mathcal V_k\subseteq\mathcal V_k$, by the plane Markov rule and the periodic choice of links. Hence it reduces $P^k$ by self-adjointness and also $P$ by the positive $k$th root. This is why the positivity in the spectral assertion matters.

Take any bounded local function $f$ of the row at zero, of modulus at most one. Translate by $jk$ to the future. Surround the translated support by a block box from time block 1 to time block $2j$, with spatial margins at least $j$. All zero-row links are outside it, and $R\ge j$. Its record table gives a vector in $\mathcal V_k$. Project (2) onto $X_0$ to get
$$
            \|(I-\Pi)P^{jk} f\|_2\le4 n_S k^{-(j-3)}
                 \qquad(j\ge6).                                   \tag{4}
$$
Here $n_S$ stays fixed as $j$ increases. Because $\Pi$ commutes with $P$, a nonzero component of $(I-\Pi)f$ in $P\ge z>k^{-1/k}$ would give a lower bound equal to its norm times $z^{jk}$. This contradicts (4). Bounded local row functions are dense, which proves (1) including all continuous spectral components by increasing the closed bands. This step needs neither an eigenbasis nor an exchange between time and spatial size.

The statement is made for the raw row space. If only gauge-invariant vectors are wanted, project the conclusion onto that space. For a finite positive-time word the projection of its conditional mean is obtained by averaging the word over vertex gauges on its support, by invariance of the law. The independent averages off the row do not affect the conditional mean. A projected word need not itself be a function of the readings in a single fixed gauge.

## 4. Uniform local replacement under refinement

Let $m\to\infty$ be the number of steps per physical unit along **any** sequence of the stated laws and positive couplings. Choose $k=\lfloor m/\log(2+m)\rfloor$ once large enough. Use the same grid for all the words at that cutoff. Its scheduled fraction is $O((\log m)^2/m)$, and the invisible energy lower in physical units from (1) grows as $(\log m)^2$. The number of symbols per scheduled link can be $O((1+\beta)^{3/2})$ including the missing symbol, by the spherical net in QS73. The assertion is about how many links are read. It does not bound the bit cost uniformly in $\beta$.

For any bounded word $|f|\le1$ in a fixed physical box a positive physical distance inside the open time half, take all the blocks meeting its bounding box and pad by a fixed $R\ge6$ block layers on each side. There are $O((1+m/k)^4)$ blocks, the padding including rounding costs $O((R+1)k/m)$ in physical units and the number of scheduled links is $O_R(m^3(\log m)^2)$. By (2) the reflection norm of the difference is at most
$$
                   C (1+m/k)^4 k^{-(R-3)} .                        \tag{5}
$$
In particular it is $O(m^{-D})$ for any prescribed finite $D$ by taking a sufficiently large **fixed** $R$. Polynomial growth of the sup norm can likewise be absorbed by increasing $R$. One can use the finite comparison directly for tests against any bounded exterior word on a large torus as well. This does not require an infinite-volume time joining on a finite circle.

In (5) the vector representing the approximation is the conditional mean of the recorded table, or equivalently of its channel average on the true field. If desired on invariant inputs, gauge-average this approximation by the contraction in §3. Subsequent time translations in the reflection space are contractions, so the same error applies after every wait. For any finite collection of bounded vectors, expanding the difference of pairings then gives the same limiting reflected Grams. Take a whole product inside a box as one word when the supports overlap. In particular, on a scaling limit formed from such local words, all their limiting vectors can be represented with this sparse family, with no need to start with the same support size or an a priori upper on the number of spatial sites. The converse inclusion for the unprojected tables uses that their channel averages are themselves bounded local raw words. This statement about a generating list does not assert existence of the limit or that its specified physical observables form a total system.

A slow signal can live in the observed subspace throughout. The estimate gives no decay there. In particular a single common invariant signal in the readings would be compatible with (1). Neither the rate in the visible subspace nor the continuum existence and matching problem has been settled.

[join]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/fea0e6055af1de82dc7fcbf9d55b955fda17c80e/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md#L12624-L12635
