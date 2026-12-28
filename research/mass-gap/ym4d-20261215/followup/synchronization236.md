# LS236. Synchronization after erasing the order at every Wilson link

28 December 2026 UTC. Exploratory obstruction to a small-list version of [RC214](copies214.md). [SP235](shuffle235.md) studied unordered **whole rows**. Here even the grouping into rows of individual histories has been erased and all intermediate assignments are summed. The obstruction holds on typical displays from the supplied Wilson law. It concerns an auxiliary slow direction created by conditioning.

## 1. Estimate

Use isotropic pure SU(2) in four dimensions, unit quaternion chords, probability Haar and action $\sum_p H_p$ with $H_p=\beta(1-\operatorname{Tr}U_p/2)$. Take time stationary first on a periodic spatial cube of side $s$ divisible by eight. The row law uses the true positive Perron vector, both spatial half weights and integrated temporal links. Sample the temporal links as well. Take $N\ge2$ independent passages over $b$ bonds. Show the unordered list of $N$ values separately at each temporal and interior spatial link, collectively $B$. Give no other grouping. Keep labels even though the values within each list are almost surely distinct.

Let $q_B$ be the RC214 norm of conditional expectation between the first and last interior **assignment** rows in the label-difference space. Its tests include $2^{-1/2}(f_1-f_2)$ for a common reading of the indicated label, with coefficients allowed to depend on $B$. The posterior uses the original law, with all unlisted links integrated out. Under the joint face estimate [OL222 (5)](link222.md#a-stronger-prefactor-from-simultaneous-face-moments) there are absolute $c_0,c,C>0$ such that for all sufficiently large $\beta$,
$$
 2\le N\le c_0\sqrt{\beta/\log\beta},\qquad
 2\le w\le\min(s/2,b-1)
 \quad\Longrightarrow\quad
 \boxed{\quad E_B(1-q_B)\le C b w^3 e^{-c w^3}.\quad}              \tag{1}
$$
For $N\le\beta^{1/2-\kappa}$, $0<\kappa<1/2$ fixed, one can replace $c$ by $c_\kappa\log\beta$ at large enough $\beta$.

In particular at inverse spacing $m$, $\beta\asymp\log m$, $s\ge4m$ take $b=m,w=m-1$. A fixed loss $1-q_B\ge\delta>0$ then holds on probability at most $C m^4 e^{-c(m-1)^3}/\delta$. At fixed sufficiently large $\beta$ and permitted $N$, $w=s/2$, this persists over lengths $s\le b\le\exp(c s^3/16)$ as $s\to\infty$. These bounds apply separately at each length. They do not interchange an infinite wait on a fixed cylinder with spatial growth. The list law is that of all $N$ Wilson passages, distinct from RC214's Haar-insertion reference.

## 2. Comparing two assignments of one display

Draw two independent assignments conditional on the same $B$. Each draw alone, averaged over $B$, is distributed as the original $N$ independent histories on the displayed links. At a link $e$ let $\rho_e(i)$ be the label in the second draw occupying the slot of label $i$ in the first. Fix $i$. Use only faces with all four links listed. At threshold $u\in(0,1)$ declare a face bad if either of these happens.

* Some second-draw label gives a plaquette with chord from identity greater than $u$.
* Some tuple of first-draw labels on the four links, containing $i$ at least once and not constant, has plaquette chord at most $u$.

On every other face $\rho_e(i)$ agrees across all four edges. Indeed follow in the second draw the label occupying any one of the first draw's $i$ slots. Its face product has small chord, so the first-draw labels of its four slots must all be $i$.

For $k$ specified **vertex-disjoint** faces the probability of simultaneous badness satisfies
$$
     \Pr(\text{all bad})\le
     \left[(C N e^{-c\beta u^2})^{1/2}
                  +(C N^3 u^3)^{1/2}\right]^k .                       \tag{2}
$$
For any subset assigned to the first cause, pay $N$ choices per face. For each chosen label use OL222 (5), $E\exp(c'\sum H_p)\le\exp(C'|\{p\}|)$, on its subset and multiply across independent histories. This applies on ordinary time circles divisible by eight, then passes to stationary time at fixed spatial size for each finite collection. Use $H_p=\beta|1-U_p|^2/2$. For the other cause there are at most $4N^3$ tuples per face. Apply independent Haar gauge rotations at each vertex in each history, preserving the first-draw marginal. A nonconstant tuple switches labels at some vertex. One of its Haar rotations there occurs exactly once in the product and hence gives a Haar product after conditioning on the other rotations and original fields. Use different vertices off all other faces. A Haar ball of chord radius $u$ in the unit three-sphere has probability at most $C u^3$ by the polar volume formula. These estimates are unconditional in the lists. They cannot be multiplied across the two draws. Use Cauchy on the two events for each partition of the faces, then sum. This proves (2).

Use the open rectangular grid $[w]^3\times[H]$, $H=b-1$, anchoring the positive direction 1 link at each vertex inside a nonwrapping spatial box with room for one more step. For a positive neighboring step $j\ne1$ (including time), open its grid edge if the $1j$ plaquette there is good. For a step along 1 require the two consecutive $12$ plaquettes, which share a direction 2 link. Thus $\rho_e(i)$ on the anchors is constant within every open component. For any $k$ prescribed grid edges,
$$
                 \Pr(\text{all closed})\le p^k,                       \tag{3}
$$
with $p$ as small as any prescribed positive constant on choosing $c_0$ small and $\beta$ large. Indeed the one- or two-face tests have bounded overlap of vertex supports. Greedily keep at least $k/D$ mutually disjoint tests for an absolute $D$, choose one failing face in each and use (2). Take $u=A\sqrt{\log\beta/\beta}$ for a sufficiently large fixed $A$. At $N\le\beta^{1/2-\kappa}$ this gives $p\le\beta^{-c_\kappa}$. No independence of adjacent tests is asserted.

## 3. The boundary price

Write $n=w^3$. Except on a set of probability at most $C H n e^{-cn}$, one open component occupies strictly more than half of **each** end layer. We give details because counting all interfaces by independently choosing their heights would lose this bound.

Suppose no such component exists. Let $a_j,b_j$ be the fractions of the two layers belonging to component $j$. Then $\sum a_j b_j\le1/2$. If some $a_j>1/2$ use $b_j\le1/2$ and bound the remaining sum by $(1-a_j)(1-b_j)$. Otherwise use $\max a_j$. Color components independently by fair bits. Some choice separates at least a quarter of all ordered pairs from bottom to top. Its edge cut consists of closed edges.

Connect cut edges whenever they belong to one elementary square and split into connected parts. Each part separately is a cut. Every square meets the original cut in even cardinality, and all of its cut edges belong to the same part. Thus the parity integrated along a path is independent of the path, since in this open box a path can be reduced by interchanging adjacent steps in different coordinates across squares and canceling backtracks. The part is the cut of these vertex parities. Keep only the parts separating some bottom and top vertices. The retained union still meets every path for each of the separated pairs, by addition modulo two.

Choose independent uniform end vertices, ascend to a uniform layer, change the three spatial coordinates in order to the target and ascend to the top. Any given vertical edge is used with probability at most $1/n$ (the two possible height ranges are disjoint). For a horizontal edge the probability is at most $1/(H w^2)\le1/n$, since the two other coordinates are independently uniform. Consequently the retained union has size at least $n/4$. If a retained part meets no horizontal edge in either end layer, its parity is constant on each end and opposite between them. It must meet all $n$ straight vertical paths.

In the square adjacency graph the number of connected sets of $k$ edges containing a fixed root is at most $C_1^k$ by traversing a spanning tree twice in bounded degree. A closed part of size at least $n$ costs at most $4Hn\sum_{k\ge n}(C_1p)^k$. Otherwise every retained part has a root among at most $6n$ end edges. At total size $k\ge n/4$, choose the subset of roots, order it canonically, specify a positive composition of $k$, and count connected sets about those roots. Keep only disjoint choices before applying (3). The sum is bounded by
$$
         2^{6n}\sum_{k\ge n/4}(2 C_1p)^k .                            \tag{4}
$$
This proves the boundary estimate at small $p$, with exponent of order $n\log(1/p)$ as $p\to0$. No union bound over all bulk positions of small components enters.

## 4. A test in the required representation

Hold $B$ fixed and use the second draw as a fixed reference. At each end for first-draw label $i$, output $f_i$ equal to the coordinate vector of the strict majority reference label on the $n$ anchors, or zero if none exists. Denote the other end by $g_i$. Two distinct input labels cannot have the same nonzero majority at one end, since their matching slots are distinct at every anchor. Consequently $X=(f_1-f_2)/\sqrt2$ and $Y=(g_1-g_2)/\sqrt2$ have norms at most one. For fixed reference each scalar coordinate belongs to the required space, so the first-draw conditional mean of $X\cdot Y$ is at most $q_B$ by summing the norm inequalities and applying Cauchy. The reference may now be averaged. For either $i=1,2$ a majority component in §3 gives $f_i=g_i\ne0$. On joint success $X\cdot Y=1$, and it is always at least $-1$. The union bound proves (1). The reference reveals no extra information about the first draw conditional on the lists.

A sample of this lower test uses $N$ true independent passages and one independent posterior reconstruction on their common display. The planted assignments themselves are a draw given the lists. For absolute error $\eta$ at failure probability $\zeta$, $\lceil1/(\eta^2\zeta)\rceil$ independent batches suffice by the variance bound. This does not include computing the posterior or resolving an exponentially small deficit.

## 5. Discrimination and decision

For a control take independent Haar vertex frames $g_x$ and independent continuous link noises $D_{xy}$ in the ball of chord radius $u/8$ at identity, and put $U_{xy}=g_x D_{xy}g_y^{-1}$. Every plaquette chord is at most $u/2$ by the triangle inequality. The same proof uses only the mixed-tuple term in (2), and applies at fixed $N$ for small enough $u$. The spatial rows are independent in time. Their one-step centered norm is zero. A separate unobserved, independent stationary bit with nonconstant eigenvalue $\exp(-g/m)$ gives physical edge $g>0$, $g=2\pi/(s/m)$ gives a collapsing edge, and $g=0$ gives a second vacuum. Take the bit mass arbitrarily small but positive. All these controls have the same list experiment. Their true one-interval centered survival after any wait on that bit is $\exp(-2g)$. This tests a distinction between an auxiliary assignment and a physical state, with no inference from the control to the Wilson spectrum.

**Decision.** Discard typical-list contraction with these widths even at fixed physical stride. Erasing the grouping of links is insufficient. This does not reach RC214's sufficient widths for controlling the insertion price, which grow much faster. There one must bound the posterior on the centered endpoint image or on the full difference space, or avoid this conditioning. Continue testing the unconditioned fixed-interval loss of [SP235 (5)](shuffle235.md) at arbitrarily late waits. Neither (1) nor a small number of physical states proves [GA30.5](activation30.md#limits-and-discrimination), a physical gap, vacuum simplicity or a total interacting match.

[Finite checks](synchronization236.py) test square parity, path congestion, the mixed Haar variable and majority contrasts, including failures for discarded hypotheses. Same-family derivation and criticism. No independent or formal verification.

## 6. Proof comparisons

Read [RC214](copies214.md), [SP235](shuffle235.md), OL222 (5) and the recovered [CR59](critic59.md) and [MA59](match59.md). On main at de138ed5e845d9bce916d6c91d4e20b413fc55f6 and in open PRs, searches for Wilson permutation synchronization and posterior Wilson percolation returned no matching estimate. Compare Emmanuel Abbe, Laurent Massoulié, Andrea Montanari, Allan Sly and Nikhil Srivastava, [Group Synchronization on Grids](https://arxiv.org/pdf/1706.08561), (2.1), Theorem 3, proof at (6.8) and Appendix B (B.1)–(B.2). Their independent edge observations support block and percolation comparisons. Here the only product upper required is (3), derived after comparing two assignments. We use no independent observation theorem.

Reused the [OpenAI source record](reading-openai.md) and read the original [TeX at d8a83e9](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints), respective build directories. Euclidean intro.tex 62–94 distinguishes a common triangle index from three independent wires. Arithmetic main.tex 432–468 deletes inconsistent labels before obtaining identity blocks and separately requires arithmetic error hypotheses for rank stability. Adelic main.tex 415–453 subtracts a global product inequality from the sum of local norm prices. Simultaneous main.tex 949–980 balances opposite entries before repeating the interpolation. Dedekind main.tex 6085–6112 takes the minimizing clause after lowering and the maximizing facet before it, uniformly before choosing the common system. The concrete equal-index restriction in §2 uses only one distinguished incoming label. The cost is $4N^3$ per mixed test, with no deletion of the rare displays before taking the expectation. The common index survives across a component. Independent labels for adjacent faces would give no such conclusion. These real probability weights have no supplied height or divisibility comparison.

Separately read Levent Alpöge's [original outline](https://alpo.ge/remark.pdf) pp. 1 and 4, items 8–10, 12, 14–16 on iterated theta lifts, multiplicity at square-root depth, per-lift cost, the common Bessel period and averaging over integral structures. The [December Alpöge–Anonymous–Claude release](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's verification record](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) concern separate work. Following [the saved record](reading-alpoge.md), read the [unofficial project-zeros mirror at e4d4ff2](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P), M29208.lean 45–70 on Frobenius shares, M71675.lean 43–74 on metric and arithmetic constraints, and M62381.lean 55–74 on the admissible prime range after rounding the square-root scale. No archive comparison or Lean replay. In §4 averaging must use the same display at both ends, and the two assignments have only conditional independence. The square root in (1) arises from the three remaining free slots and the Haar ball volume, independently of any theta lift. No arithmetic theorem is a premise.
