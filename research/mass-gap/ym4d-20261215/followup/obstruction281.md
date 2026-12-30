# OB281. A lower bound on the actual cost of independent sign projections

30 December 2026 UTC. Working argument on ordinary isotropic Wilson SU(2) with [SC280 §§1–2](signs280.md), [M19.3](map19.md) and [UV235](outside235.md). [Diagnostics](obstruction281.py). Same-family work. No independent verification.

## 1. The failed estimate

Use the spatial cube of side $s=2M$, $V=s^3$, even time period $M=2n$, $M/m\to A_0\in(0,\infty)$ and $\beta\sim 11\log m/(3\pi^2)$. Write $R=T/\|T\|$, $Z_M=\operatorname{Tr}R^M$. At each of a deterministic list $I\subset\{1,\ldots,n-1\}$ of junctions between the $n$ consecutive copies of $R$, insert $|H_t|P_{\chi_t}=\sum_{z\in H_t}\chi_t(z)U_z$. Each $H_t$ is an arbitrary fixed linear complement to the three flat bits in the sign group modulo vertex signs. Draw its character independently and uniformly at each junction. Call the product $B$, with mean $R^n$.

For all large $m$, on these exact Wilson inputs,
$$
  \frac{\mathbb E\|B-R^n\|_2^2}{Z_M}
       \ \ge\ 3V (|I|-8)_+ \exp[-2(4+1.37)\beta].                         \tag{1}
$$
In particular for $|I|\asymp M$ the relative second moment diverges, since $4-2(4+1.37)11/(3\pi^2)>0$. The failure includes one independent projection every fixed number of rows. This concerns the mean square of the linear product before normalizing each sample. It gives no failure probability, no general obstruction for correlated choices, and no lower on any mass gap.

Character orthogonality writes the numerator as the sum of squared Hilbert–Schmidt norms of the word products other than the all-zero word. Keep just single nonzero insertions at $4\le t\le n-4$. For each of the $3V$ spatial links $e$ take the unique representative in $H_t$ of its sign modulo flats. These representatives are distinct because the four changed spatial faces determine $e$. The corresponding squared norm divided by $Z_M$ is exactly
$$
  \operatorname{Tr}(R^{2t}U_e R^{M-2t}U_e)/Z_M .                         \tag{2}
$$
Indeed the extra flat commutes with $R$ and the sign group, hence cancels. We lower bound this ratio on the actual gauge fields, including the Haar measure, uniformly in the two separations at least eight.

## 2. A localized trial field for one seam

By SC280 §1 one seam deletes the four spatial faces incident to $e$, costs exactly $4\beta$ and flips the sign of the outgoing temporal plaquette on $e$. All other faces have ordinary Wilson cost. Construct first a deterministic field in a diagonal circle, writing $h(x)=1-\cos x$ for its angle cost before multiplying by $\beta$. Use $\mathbb Z^3$ and the real square-summable cochains on positive edges and faces, counting each once. Let $P$ project onto the closed span of gradients of finitely supported potentials, $D$ be spatial curl, $L=D^*D$, and $e$ also denote the unit edge cochain. Put
$$
 v=(1-P)e,\quad w=Le,\quad d=\|v\|^2=v_e=2/3,\quad
 a=7/20,\quad b=-1/40,\quad f=av+bw.
$$
The projection at momentum $k$ is onto the vector of forward differences $p_i=e^{ik_i}-1$ almost everywhere. Indeed the orthogonal complement to the gradients is the kernel of the adjoint difference, pointwise in Fourier space. The multiplier of $L$ is $|p|^2(1-P)$ by expanding the three curls. Thus the diagonal of $P$ is $1/3$ by permutation symmetry and
$$
  \langle e,L^j e\rangle
    =\tfrac23\int(6-2\textstyle\sum_{i=1}^3\cos k_i)^j\,dk/(2\pi)^3
    =4,28,216\quad (j=1,2,3)
$$
respectively. Here the three cosines have zero mean, second moment $1/2$ and zero third moment.

Use temporal gauge. At the seam row put $\pi e/2$ on the incoming side. The outgoing sign makes this equivalent to $-\pi e/2$ there. On the two neighboring rows put $\pm(\pi Pe/2+f)$ and from distance two onwards $\pm\pi Pe/2$, positive before and negative after. The row at the seam pays zero outside the four deleted faces. On either side the remaining spatial angles are $\pm Df$ at the first neighbor only. The temporal angles on each side, up to overall signs, are $q v-bw$ and $f$, with $q=\pi/2-a$.

Use $h(x)\le x^2/2$ except at the first temporal plaquette on $e$ on each side, where the common angle in modulus is $c=qd-4b$. The total additional cost is at most
$$
 \begin{aligned}
  \|qv-bw\|^2+\|f\|^2+\|Df\|^2-[c^2-2h(c)]
   &=d(q^2+a^2)+8b(a-q)+56b^2+4a^2+56ab+216b^2-[c^2-2h(c)]\\
   &<1.365 .
 \end{aligned}\tag{3}
$$
For a rational bound use $3.14<\pi<22/7$ and $c^2-2h(c)\ge c^4/12-c^6/360$ increasing on $[0,1]$ on the right. The quadratic upper bounds alone would miss the needed threshold.

Replace $Pe$ everywhere, including in $v$, by a single gradient of a finitely supported real potential approximating it in norm. The bound before expansion in (3) is continuous in this substitution because $D$ is bounded. Fix an approximation with cost below $1.367$. On both half lines outside the seam row use a time-independent diagonal vertex gauge, of opposite signs, removing the pure gradient there. This changes temporal links only on the two crossings incident to the seam. The field is now exactly identity outside finitely many spatial sites and the three central rows, with the same corrected plaquette costs. This fixed template fits at all sufficiently large spatial sides. Two translated copies fit disjointly on the time circle at the separations in (2).

## 3. A lower bound with Haar measure

Use a fixed contractible rectangular box around each template with a collar of identity links, for example the time levels $-3$ through $3$ relative to each seam. Include every face incident to a changed link. On the ordinary Wilson torus, with probability tending to one all untwisted face costs $h$ inside the two boxes are at most $\beta^{-1/2}$, by [M19.3](map19.md) and a union bound over a fixed number of faces. This estimate is uniform in their positions and the allowed separations.

In each box choose a spanning tree containing a spanning tree of the boundary, rooted on that boundary. Gauge the template along it to make all tree links identity. Its boundary links stay identity. Use the same tree prescription on the ordinary background. On the good event every tree-gauged background link in the box is $o(1)$ from identity, uniformly. Otherwise take a compact limit. It is flat on every box face, hence path independent by commuting elementary steps and cancelling backtracks in the rectangle. The tree then fixes every link to identity.

In these coordinates multiply each nontree background link by the corresponding fixed template link, then undo the background tree gauge. This is an exact Haar-preserving bijection, since the transformation conditional on the unchanged tree links is a product of left or right Haar translations. It preserves all boundary and exterior links. Every face outside the boxes is unchanged, while each corrected face inside converges uniformly on the good event to the template value. The twist is central and the deleted set fixed, so both operations respect these gauges. The original costs inside are nonnegative. Integrating over the image of the good event bounds (2) below by
$$
 (1-o(1))\exp[-2\beta(4+1.367+o(1))]\ \ge\ \exp[-2\beta(4+1.37)]
$$
for all sufficiently large parameters. This proves (1) without estimating the entropy of an individual point configuration.

The distinction matters at physical running. The paired insertions in (2) do not imply divergence for one common location, or for a sublinear number of locations below the exponent in (1). The result concerns the unmodified Wilson complement including all flat labels. A matched nontrivial interacting construction, an unselected simple vacuum and a positive physical edge remain separate open inputs.

## 4. Divergence already in the scalar component for a standard complement

In fact (1) has a strengthening with an absolute constant $c_*>0$. Write $p=\exp[-2(4+1.37)\beta]$. Then
$$
  \mathbb E\|B-R^n\|_2^2/Z_M
       \ge (1+p)^{c_*V(|I|-8)_+}-1.                               \tag{4}
$$
Select a subset of the allowed interior junctions at pairwise distances at least eight by greedy packing. This keeps a fixed fraction. At each selected junction choose at least $cV$ links with the boxes of §3 disjoint by a fixed spatial spacing and one orientation. Their reflections in the other half are disjoint from them and each other. Select any subcollection of these link and time pairs. At each time add the corresponding signs modulo flats and use the representative in $H_t$. Different subcollections give different words because the changed four-face sets at a fixed time are disjoint. All extra flat factors cancel in the squared norm. Thus the contribution of a subcollection of size $r$ is a ratio with $2r$ translated templates.

Apply the product of the Haar-preserving bijections of §3 and Jensen's inequality to the ordinary expectation of the exponential of minus the change of action. In each box the expected change divided by $\beta$ is at most $4+1.367+o(1)$ uniformly. Indeed §3 applies on its own good event and the finite number of bounded costs bounds the contribution on the complement. There is no simultaneous good-event requirement. The sum of the expectations is therefore at most $2r(4+1.37)$ in these units. The ratio is at least $p^r$. Summing over nonempty subcollections proves (4).

For the particular complement given by vanishing sign sums on three fixed straight coordinate cycles, set
$$
  X=\operatorname{Tr}(R^n B)/Z_M .
$$
The three cycle tests are independent on flats, hence give a complement. Omit their at most $3s$ links from the packing. The selected words now have no extra flats at all. The coefficient of each subcollection in $X$ is a single-circle ratio with $r$ templates, at least $p^{r/2}$ by the same argument. Orthogonality gives
$$
    \operatorname{Var}(X)\ge (1+p)^{c_*V(|I|-8)_+}-1
$$
after reducing the constant. Thus even the component parallel to $R^n$ has divergent second moment in the stated dense regime. The result leaves open what happens to the orthogonal part after a sample-dependent normalization.

**Further checks across time.** Allow a subspace $K$ of codimension $d_0$ in $\bigoplus_{t\in I}H_t$ and replace the product expansion by its restriction to $K$ with a uniform character there. Orthogonality again keeps precisely the squared word norms in $K$. Intersect $K$ with the packed subspace of dimension $N\ge c_*V(|I|-8)_+$. The intersection has codimension $d'\le d_0$ there. As in SC280 §3 its weight enumerator at $p$ is
$$
  2^{-d'}\sum_{y\in (K\cap\mathrm{pack})^\perp}
          (1+p)^{N-|y|}(1-p)^{|y|}\ge 2^{-d_0}(1+p)^N
$$
with dual taken inside the packed coordinates. Subtract one for the zero word. Thus vanishing relative mean square in this class requires $d_0\ge N\log_2(1+p)-o(1)$, even allowing linear checks shared by distinct times.
