# Fixed bits per site of a strip, up to three holonomies

20 December 2026 UTC. OpenAI Codex. Working proof after a692d0a, independent verification open. We bound the loss of pressure information on the ordinary Wilson circle using a finite message per strip. We do not assume any decay of that pressure. The inputs include the strip idea of [QS73](slabs73.md), the tree order of [CP110 §2](period110.md), the positive binary readings of [RP114 §2](period114.md) and the temporal attenuation of [KT27.1–2](decoded27.md). The code below is a block code. Individual transmitted bits may depend on the entire strip.

Use probability Haar, four-dimensional isotropic Wilson SU(2), $\beta>0$, spatial side $l\ge8$ even and $V=l^3$. Let $G_k=\log\operatorname{Tr}R^k$ with the same normalized transfer as in [the exchange note](hidden117i.md). Use even time period $2d$, two closed strips of half-width $w\ge1$ centered at opposite rows $X,Z$, $g=d-2w\ge2$. A strip uses all links with both endpoints inside it. There are separate randomized gauge-invariant messages $U,W$ from the two strips, each consisting of at most
$$
                 C[Vw+\log(2+\beta)]\quad\text{bits},                \tag{1}
$$
for absolute $C$. The last channel flips each bit independently with probability $1/4$. Then
$$
 \begin{split}
 I(X;Z)&\le I(U;W)+CV2^{-w},\\
 G_{2d}-CV2^{-w}&\le I(U;W)\le 2G_g-G_{2d}.                        \tag{2}
 \end{split}
$$
In particular when $\log(2+\beta)=O(Vw)$ the bit count per strip site is bounded. The estimate on loss in (2) is uniform even at arbitrarily large coupling. For this output one may sum bounded binary prediction costs without an exceptional-string convention. If $p_i,p'_i$ are the probabilities of the next bit of $W$ given its preceding bits, respectively without and with $U$, then
$$
             2\sum_i E(p_i-p'_i)^2\le I(U;W)
                       \le \tfrac{16}{3}\sum_i E(p_i-p'_i)^2 .     \tag{3}
$$
Indeed the strings have full support, the probabilities lie in $[1/4,3/4]$, and the information chain uses the same previous bits in both predictions. Apply Pinsker and the binary $\chi^2$ bound. Nothing here estimates the sum in (3) by a small number.

## 1. Screening with every read in a small cell

For one strip choose a spanning tree made of a spatial tree in its first row and **all** time links in the strip. Set tree links to identity by transport from a root and quantize each remaining link by the four coordinate floors with mesh
$$
                       a=1/(512\sqrt{1+\beta}).
$$
Let $Q$ be this array. Temporarily give also the original tree values $T$. At fixed $T,Q$ these are independent restrictions in the original product Haar reference, one per link. Given the tree, each gauged link is a fixed two-sided translation of the corresponding original link. Every link in the strip now ranges in a set of chord diameter at most $2a$, singleton on the tree. The actual conditional law still has the Wilson weight.

Let $F$ be any reading supported away from the strip on the complementary arc, allowing independent randomization. Given $T,Q$ and exact consistent end rows of this strip, the interior has just the restricted Wilson law. The same holds if the earlier links of the center row in any fixed order have also been pinned. Here is a direct comparison for two different end assignments with those earlier values fixed. In a one-link conditional the oscillation of the change of log weight when one neighbor is altered is at most $\beta(2a)^2$ per incident common face. Indeed the mixed difference is bounded by $\beta$ times the product of the two chord changes by multilinearity. Normalization therefore gives log ratio within that oscillation and one-neighbor variation at most $e^{\beta(2a)^2}-1$ per incidence, by telescoping or changing one face at a time. The full influence row sum is at most
$$
                      \lambda=18(e^{4\beta a^2}-1)<1/4.
$$
Use a coupled uniform single-link resampling of the two conditional laws with maximal agreement at the chosen link. If there are $N$ free links the vector of disagreement probabilities after a step is bounded by $[(1-1/N)I+M/N]v+b/N$. Here $M$ bounds interior influences and $b$ sums influences from boundary pins, with combined row sums at most $\lambda$. Start in the respective stationary laws, which are preserved as marginals. Iterating bounds the one-link marginal variation by the corresponding entry of $\sum_{k\ge0} M^k b$. A path from the center spatial link to a spatial end row needs at least $w$ incidences, since a common plaquette changes the base time by at most one. Thus the variation is at most $\lambda^w/(1-\lambda)$. A fixed link needs no bound.

The ratio of any two one-link conditional densities in the cell is at most $e^{72\beta a^2}$ by changing **all** neighbors. Both the variation and ratio bounds pass to arbitrary mixtures over ends for the same center prefix. Bound the divergence by the sum of the two directed divergences, integrating the log ratio against the signed difference. This costs at most $144\beta a^2\lambda^w/(1-\lambda)$ per link. Keeping the mixed oscillation here avoids the factor $\beta$ of a full-range energy comparison. Chain over the center row to obtain
$$
                        I(X;F\mid T,Q)\le CV2^{-w}.                \tag{4}
$$

Tree values are independent of the triple $(Q,\bar X,F)$, where $\bar X$ denotes the center row modulo vertex gauges. Indeed vertex rotations on strip vertices excluding the root send the tree transitively to all assignments, leaving $Q,\bar X,F$ fixed. Averaging over the rotations gives product Haar on the tree. We use $F$ only on the disjoint other strip. Thus (4) also bounds $I(\bar X;F\mid Q)$. A fresh independent Haar conjugation of all the gauged links of a strip before quantization gives a gauge-invariant observation kernel. This preserves the joint law with $\bar X,F$ by the simultaneous root-frame rotation on that strip. Use independent such choices.

As $I(X;Z)=I(\bar X;\bar Z)$ by separate marginal gauge symmetries of the pair, two applications, first with $F=\bar Z$ and then on the other strip with $F=Q$, give
$$
                  I(X;Z)\le I(Q;Q')+CV2^{-w}.                     \tag{5}
$$
Here $Q'$ is the opposite array. The lower $G_{2d}\le I(X;Z)$ and the upper for any two strip readings $I(Q;Q')\le2G_g-G_{2d}$ are the affinity and two empty gap bounds of [AR92 §2](arc92.md). They use the ordinary period throughout.

## 2. Compression on histories of high probability

Use the spatial tree and three wrap seeds of CP110 in the first row. To recall the construction in each dimension, take all nonwrapping links in the first direction and recurse on the base layer. With the transverse links of that layer known, propagate them along the first direction by plaquettes. Propagate the first-direction wrap seed over the base tree by wrap plaquettes. Begin in dimension one with the ordinary path and its wrap. After the three seeds each remaining first-row link closes a plaquette with three already given links. Now propagate **all** spatial links to every successive row using the time plaquettes and the tree. All closing faces are distinct since each has just one last edge.

Write the seed cells with $O(\log(2+\beta))$ bits. At each remaining step predict the current link by solving for identity holonomy using fixed group representatives of the three earlier cells. Write its four integer cell-index differences from the prediction with a sign and unary absolute value per coordinate. This is uniquely parseable at a fixed known number of links. The chord error of the prediction is at most $6a+\sqrt{2h_p}$ for the closing face by the triangle inequality. Thus the total length $L$ obeys
$$
         L\le C_1\left[M+\sum_{p\in S}\beta h_p\right],
         \qquad M=Vw+\log(2+\beta) ,
$$
where $S$ is the deterministic list of closing faces. Indeed each integer difference costs at most $C(1+\sqrt{\beta h_p})$ bits, since $h_p\le2$.

For completeness the joint ordinary moment is
$$
              E\exp\left(\tfrac14\sum_{p\in S}\beta h_p\right)
                        \le 2^{3|S|/4}.                           \tag{6}
$$
Use four-axis Hölder. In each axis halve the couplings of all listed faces incident to that direction. At each crossing layer the tensor convolution comparison of KT27 costs $2^{3/2}$ per marked face in positive order. The gauges and spatial half factors preserve it. Apply Schatten Hölder at the corresponding circumference and eigenvalue comparison as in [the column note](column117i.md). Each face occurs twice with weight $1/4$, proving (6).

Consequently $\Pr(L>u)\le e^{-cu}$ for $u\ge C_2 M$ with absolute constants. Raise the constant in an integer cutoff $K=\lceil C_3 M\rceil$ as needed. A source word of at most $K$ bits is represented exactly, otherwise send an overflow symbol. The alphabet has size at most $2^{K+2}$. The conditional entropy of the original array given this finite record is at most $C e^{-cK}$. Indeed on overflow the code is prefix-free, so its conditional entropy is at most the conditional mean length times $\log 2$ by Kraft and the log sum inequality. Multiply by the overflow probability and sum the exponential tail. This argument permits $\beta$ to grow independently of $V$.

## 3. Positive binary readings

Assign the finite records independent fair binary codewords of length $m=C_4(K+2)$ rounded up. Under independent flips of probability $1/4$, the affinity between two outputs is $(\sqrt3/2)^D$ where $D$ is codeword Hamming distance. Its codebook expectation is $[(1+\sqrt3/2)/2]^m$. Choose $C_4$ large enough that the sum over ordered distinct records is at most $e^{-K}$ in expectation. Fix a deterministic code attaining this upper bound. If desired choose successive bits by minimizing that conditional expectation, since every undetermined pair-coordinate factor has known mean. Comparing each likelihood to all competitors bounds the maximum likelihood error for **each record** by that same sum. Thus the conditional record entropy after transmission is $O((1+K)e^{-K})$ by the binary error flag and the log alphabet on error. Together with §2 this bounds $H(Q\mid U)$ and $H(Q'\mid W)$ by $C2^{-w}$ after increasing constants. The independent postprocessings lose at most their sum in (5), proving (1)–(3).

This counts the **total** bits, including coding for the three winding seeds. The tree can be long, no spatial locality of the individual bits is claimed, and both lists include information from the temporal links. The length saving alone does not imply independence of the two messages.
