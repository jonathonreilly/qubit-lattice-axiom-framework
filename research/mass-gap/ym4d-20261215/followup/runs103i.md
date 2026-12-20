# RU103i. Moving square runs with arbitrary intervening interactions

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working extension of [SQ103i](squares103i.md) at 089568145, [BC103i](blocks103i.md) and [MB103i](motion103i.md). Independent checks open.

Use SQ103i with the step-dependent lists of size at most $c/\delta$. A step is a match for a specified label if its temporal faces in the support $A$ are exactly the four sides of that unit square. A **run of length $k$** means $k$ consecutive matching steps with each successive label allowed by its predecessor. Allow wrap around the circle. A run of length $B$ here need only obey $B-1$ transitions. There are no conditions on the spatial plaquettes.

## 1. A long run anywhere

For $2\le k\le B$ and a fixed start let $D_{\mathbf p}^{[k]}$ be the sum of $d(A)$ for a specified run, unrestricted off the run. There are absolute $C,k_0$ such that for $k\ge k_0$,
$$
        V^{-1}\sum_{\mathbf p}|D_{\mathbf p}^{[k]}|
                                \le C\,2^{-k}.                     \tag{1}
$$
For $B/2+1\le k\le B$, let $\mathcal R_k$ be the event of at least one such run anywhere. Then
$$
    V^{-1}\left|\sum_{A\in\mathcal R_k}d(A)\right|
                        \le C(B+1)\,2^{-k} \quad(k\ge k_0).         \tag{2}
$$
In particular the other nearly half of the period can carry the full Wilson interactions. These estimates are for large $\beta$, every even $s\ge4l$ and even $B$.

For (1) the forest test and inversion again give one maximum mask per word. Cut at the $k$ matching steps. Besides the $k-1$ isolated rows there is one open full slab, possibly a single row. In the trace of SQ103i (4) this gives one factor $E\,\phi_{\rm in}\otimes\phi_{\rm out}$ using the two appropriate endpoint radii under the normalized slab law. This factor and its exterior square have Hilbert–Schmidt norms at most one. The partition factor of the slab cancels. For a lower bound on the single integral $Z$, still using the normalization SQ103i (2), restrict the two radii in this last slab to a large fixed compact interval, which has probability at least $1/2$ by OA64 (2). On all isolated rows repeat the truncation and Jensen argument of SQ103i §2. The two exceptional endpoint squares now cost an absolute constant in the exponent. Thus $Z\ge c_0 2^{-k}$ for an absolute $c_0>0$. This works even if the two ends are arbitrarily strongly dependent. The estimate of the normalized difference becomes
$$
           |1-Z'/Z^2|\le 8 c_0^{-2}
                   \prod_{i=1}^{k-1}4\|T_{p_{i-1},p_i}\|_{\rm HS}. \tag{3}
$$
Here $Z'$ uses both lifts. Bound each row sum by $1/2$. For $k$ large the log costs at most twice the right side, and summing from all $3V$ possible initial labels proves (1).

For (2) put $x_t=1$ when the two steps $t,t+1$ match some allowed transition. The two labels are then unique. The run event requires $k-1\ge B/2$ consecutive ones. Except for the all-one case there is at most one such maximal run of ones, since two would require at least two additional zeros. Its indicator is exactly
$$
   \prod_t x_t+\sum_{t\bmod B}(1-x_{t-1})\prod_{j=0}^{k-2}x_{t+j}.
$$
After expansion each term uses (1) at length $k$ or $k+1$, or SQ103i (1) for the closed word. For $k=B$ the term with predecessor included is the closed word. This proves (2). Strict minorities at unspecified locations can have several disjoint runs and are excluded from (2).

## 2. A positive density of separate exceptions

Here is a variant with gaps in a fixed order. Fix time zero as a match with arbitrary initial label. At each next time in order up to $B-1$ inspect the list of at most $D$ labels prescribed by the step and the last accepted label. Here $1\le D\le c/\delta$. Accept the actual square if present in that list and make it the last accepted label. Otherwise mark a miss, leave the last accepted label unchanged and continue. There is no terminal test. At a miss the temporal support can have any complexity. Write $\mathcal E_h$ for the event of at most $h$ misses.

There is an absolute $\epsilon>0$ such that
$$
    h\le \epsilon B/\log(2+D)
        \quad\Longrightarrow\quad
      V^{-1}\left|\sum_{A\in\mathcal E_h}d(A)\right|
                                   \le e^{-c_2 B}                  \tag{4}
$$
for all sufficiently large even $B$, with $c_2>0$ absolute. In particular one can use all nearest changes at each acceptance and a fixed positive fraction of misses, simultaneously at large coupling.

To prove it fix the miss positions and accepted labels, then expand each miss indicator as one minus the sum of the matching indicators in its prescribed list. Inserted negative matches **do not update** the recorded list. With $j\le h$ misses there are at most $(1+D)^j$ such choices given the accepted word. Every monomial gives a maximum mask by inversion as before. Call consecutive originally accepted steps not separated by a miss regular neighbors, in linear order only. There are $g\ge B-1-2j$ regular transitions. Use the isolated-row bound (5) of SQ103i there. Between all the specified squares, including any inserted ones, there are at most $2j+1$ other slab factors, including the closing one even if it is an isolated row. Each has norm at most one, and in the Jensen lower bound loses at most an absolute factor as in §1. Consequently (3) holds with a prefactor at most $C_3^{2j+1}$ and the product over regular transitions. This bounds the ratio by $1/2$ for the indicated small $\epsilon$ and large $B$ before taking the logarithm.

When summing accepted labels a regular transition costs at most $1/2$ and the first acceptance after each nonempty gap has at most $D$ choices. No new uniform choice over the spatial volume occurs. The total after division by $V$ is bounded by
$$
      C_4 \sum_{j\le h}\binom{B-1}{j}
        (C_4 D(1+D))^j\,2^{-(B-1-2j)} .
$$
The binomial entropy bound gives (4), since $H_2(\epsilon/\log(2+D))$ tends to zero uniformly in $D\ge1$ with $\epsilon$, as does $\epsilon\log(C_4D(1+D))/\log(2+D)$. Increasing $D$ with $\beta$ reduces the guaranteed fraction.

## 3. Endpoint cost independent of the length of the intervening chain

A direct restriction to good boxes throughout a complementary interval would cost an exponential in its length. The following bound avoids this loss. Take an open chain of $n\ge1$ independent full open slabs with the normalized box kernels of BC103i between them, then tilt to probability by their product. Boxes may differ and have side at most $R$ steps. At an outer end test any single square radius $r$ there. Put $L=R+1$, $J=\log(2L)$. Under this tilted law,
$$
                 \Pr\{r^2>C_8 L^5 J^2\}\le 1/8                  \tag{5}
$$
with an absolute constant, independent of $n$ and the radii and locations of the intervening boxes.

Call a slab ordinary when each of its at most two incident box energies is at most $T_0=C_0 L^3 J^2$. Its isolated probability is at least $1/2$ for large absolute $C_0$ by BC103i (3). Call it good when they are at most $T_1=C_1 L^5 J^2$. Its isolated failure probability is bounded by
$\delta_1=2\exp(C L^3-c C_1 L^3 J^2)$
by BC103i (2)–(3). Constants in those inputs are absolute. Between ordinary slabs the normalized kernel costs at most $C T_0$ in negative log, and between an ordinary and a good slab it costs at most $C T_1$ by BC103i (5).

Number slabs from the tested end. Group by the first good slab **after slab one**, say at $j+1$, $1\le j<n$. Given all slabs after $j$ with slab $j+1$ good, the conditional normalizer on the prefix of length $j$ is at least $\exp[-C_9 j T_0-C_9 T_1]$ by requiring that prefix ordinary. The numerator for $r^2>u$ with slabs $2,\ldots,j$ bad is at most $C e^{-c u}\delta_1^{j-1}$, by dropping the kernels, independence of the isolated slabs and the single-face tail OA64 (2) with angle to chord comparison. Integrate this ratio over those suffixes using the true tilted suffix marginal. For the case of no subsequent good slab use $j=n$, with no boundary kernel and the same estimates. Thus the probability is at most
$$
 C e^{-c u+C_9(T_0+T_1)}
                \sum_{j=1}^n (\delta_1 e^{C_9 T_0})^{j-1}.
$$
Choose $C_1$ after $C_0,C_9$ to make the ratio at most $1/2$, then $C_8$ sufficiently large. This proves (5), also in reverse order. No assertion about a product law after conditioning on the tilted suffix is needed.

The square kernel SQ103i (2) has the global lower bound
$$
                 K_\beta(r,t)\ge e^{-C(1+r^2+t^2)}                \tag{6}
$$
for actual principal radii. In each holonomy frame gauge three sides to identity. In the kernel normalized by three forest integrals, keep one temporal root free and take the other three within $(1+\beta)^{-1/2}$ of it, as in BC103i (5). The cost in the remaining chord estimate uses just the two specified square angles. The normalization in SQ103i divides this kernel by its value at two identity holonomies, which is at most one by the forest bound. This proves (6).

## 4. Simultaneous subtraction from the named complement

Use $\mathcal M=\mathcal U\cup\mathcal T$ of MB103i with $\delta_R$ decreased if needed. For $B/2+1\le k\le B$, large $\beta$, sides satisfying both sets of hypotheses, and sufficiently large $B$ at fixed $R$ or along $L^5J^2=o(\log B)$, I obtain
$$
       V^{-1}\left|\sum_{A\in\mathcal R_k\setminus\mathcal M}d(A)\right|
                                          \le e^{-c_5 B} .         \tag{7}
$$
Here $c_5>0$ is absolute. Thus the union of the three families is negligible at an exponential rate for fixed $R$. The residual signed sum outside this union still has the coefficient in MB103i (3) on its growing-period window.

Intersect each run term in §1 with the stationary or moving polynomials of MB103i. At a specified square time a box test either admits the square or kills the term, by the forest test. The other steps have full interactions or temporal restrictions to single boxes of width at most $R$, including intersections. A forest makes the entire term zero. For the other terms cut at all specified squares and normalize the outside chain between the last and first squares to **one probability** as in §3. Its partition factor cancels, since there are two separate copies in the double cover cut there. The exterior contributes just one operator of Hilbert–Schmidt norm at most one by integrating the two endpoint features as in §1. In the single-integral lower bound use (5) at both ends of this chain. Their joint good probability is at least $3/4$. Use (6) for the two square kernels incident to it and the same compact restriction and Jensen bound on the interior of the run. This gives
$$
                  Z\ge 2^{-k}\exp[-C_{10} L^5 J^2].
$$
The same proof allows a single outside slab. Thus the price in (1) increases by at most $C\exp[C_{11}L^5 J^2]$ uniformly in positions. The ratio-to-log conversion remains valid word by word by (3) with that increased constant.

Count the other polynomials **relative to the word**. Any stationary cube qualifying for a majority must intersect one of the run squares. There are at most $C B L^3$ anchor origins for it and at most $2^M$ collections relative to an anchor, $M=(2R+1)^3$, as in MB103i. The coefficient price includes $P^M$ there. For a moving path its first origin must be within $m+O(L)$ of the first specified square in the word, by the motion budget $m=\lfloor\delta_R B\rfloor$ whether or not the run wraps. This gives $C(m+L)^3$ possible origins instead of $V$. The remaining coefficient price is at most $8\,4^m\binom{3B+m}{m}$ by MB103i §2. Use their product for the joint event. As before all pruning is on support indicators before expansion. The compatible choices can depend on the word. Bound their number and coefficient sum uniformly and retain the product of regular transition norms of that word.

The logarithm of the total extra price, including the endpoint estimate and possible run starts, is bounded by
$$
 O(L^5 J^2+M\log(2B)) + B\big[
       M(H_2(\delta_R)+\delta_R\log2)
           +\delta_R\log(4e(3+\delta_R)/\delta_R)\big] .
$$
Choose $\delta_R$ to make the bracket smaller than $(\log 2)/10$ as well as meeting MB103i. The first term is $o(B)$ in both regimes. Since $k>B/2$ the $2^{-k}$ wins by a fixed exponential margin. This proves (7) by inclusion-exclusion.

In (4) the many misses are handled without also imposing $\mathcal M$. In (7) a full unrestricted arc is permitted, with the box constraints needed only for the intersections. Unrestricted temporal graphs **at every time**, including several simultaneous loops, are still outside this estimate. All bounds here concern a signed part of the pressure and leave its physical exponential upper open.
