# AS140. An area bound for the second moment of a separated Wilson likelihood

21 December 2026 UTC. OpenAI GPT-6.3 Astra max, matching. Working argument on [LR114i (1)–(2)](likelihood114i.md) and its axial transfer assumptions. No independent verification or empirical premise. Unlike a bound for bounded tests, the rank estimate below applies to the entire raw second-norm ball.

## 1. Uniformity in the coupling

Use pure four-dimensional isotropic Wilson SU(2) at any finite $\beta\ge2$, probability Haar, plaquette cost $\beta h_p=\beta(1-\operatorname{ReTr}U_p/2)$, in a stationary infinite-volume Gibbs law with the symmetry and reflection hypotheses of LR114i. For a closed cube of integer radius $m$ take the complete link record $X$ there and the exterior $Y$ on and beyond the surface of a concentric cube of radius $Dm$. Take $D\ge\max(4,D_4)$ with the fixed LR114i constant. Let $P$ be their joint law and $Q$ the product of their marginals. For all sufficiently large $m$, uniformly in these laws, $\beta$ and $D$,
$$
 \boxed{\quad \log\|dP/dQ\|_{L^2(Q)}\le C m^3,\qquad
     \sum_j s_j^{C_1/m}\le e^{C_2 m^3}.\quad}                        \tag{1}
$$
Here $s_j$ are the singular values of prediction between the two records, with the constant included. In particular for a fixed positive physical delay after a local reading, there is a corresponding bound on the singular values of the map to the reflected Hilbert space, stated in §4. Compare [PX114i (3)](pins114i.md) at $p=2$. The estimate here does **not** improve its higher probability-density moments or the worst-pin estimate. Smaller bounds are available in the very short scaling regime of [RR114i](rare114i.md).

The two LR114i inputs are exactly
$$
 \log E e^{(\beta/12)\sum_{p\in J}h_p}\le C|J|,\qquad
 \log\|dP/dQ\|_{L^4(Q)}\le C m^4                                  \tag{2}
$$
for finite face sets $J$ and the preceding geometry. We apply the second only at a long separation. No assumption on the desired Wilson heat at a physical period is used.

## 2. A positive expansion at a rectangular boundary

Take an axis-aligned closed rectangular box $B$ of positive integer widths $\le C_0m$. Assign all links in $B$ to the inside, including tangential boundary links. Every plaquette meeting both link lists consists of a tangential link $x$ in a boundary facet, the opposite exterior link $y$ one outward step away and two outward normal links. Indeed the endpoints of the inside link must belong to the box, and exiting by the transverse step requires its two endpoints to be on the corresponding facet. Use matching orientations of $x,y$.

Fix a spanning tree on the boundary graph by vertex gauge and adjoin all outward normal links to the tree. Each new exterior vertex has exactly one coordinate outside the box, identifying its unique parent. Thus this is still a tree. In the resulting frames the crossing weight, up to the common $e^{-\beta}$, is $e^{\beta x\cdot y}$ in four real quaternion coordinates. No other mixed factors remain. The gauge change fixes the tree by transport from a fixed root and acts also on links incident to the tree from outside it. Conditional on the original tree values in the product Haar reference, all non-tree values are transformed by fixed left and right translations. Thus tree values integrate out with mass one for tests disjoint from its vertices, with every transformed nontree link free. In infinite volume first apply the finite conditional rule in a larger box with two spare layers and with all exterior pins fixed.

Partition each coordinate into half-open cells of width $\delta=\beta^{-1/2}$ anchored at integer multiples of $\delta$. For each crossing pair report the two cell indices, including all four coordinates. Write $x=c+\delta u$, $y=e+\delta v$ with lower corners $c,e$ and $u_i,v_i\in[0,1)$. Additionally report conditionally independent Poisson counts $n_i$ of means $u_i v_i$ for every crossing face and coordinate. At fixed report the product of the face weight and the count probability, on the two cells, is
$$
       e^{\beta c\cdot e}\,
       e^{\sqrt\beta\,u\cdot e}\,
       e^{\sqrt\beta\,c\cdot v}
            \prod_{i=1}^4 u_i^{n_i} v_i^{n_i}/n_i! .                \tag{3}
$$
Use $0^0=1$. This is a product of separate factors on the two lists, with a known constant. The counts are new local randomizations. No law on the original links is changed after they are summed.

Consequently for each report, before normalization, the interior and exterior are independent for records separated from the participating layers. More precisely take the interior record supported at least two layers inside $B$ and a test beyond all affected vertices. Given the exterior pins of the larger box, (3) gives a product integral of an inner factor independent of these pins and an outer factor, including the original conditional normalizer. Integrating over the pins retains the factorization. This still holds after including any earlier test, with private coins, supported on links at least two layers inside $B$ in the inner factor.

### The number of bits

One can choose the boundary tree so **every** remaining tangential link closes a square with three already known links. Here are details to avoid a seed cost growing with $\log\beta$.

* Choose one direction as height. In the bottom three-dimensional box take all links along its first direction and recurse on the base face, down to a path. This is a tree. Propagate known transverse links layer by layer using the mixed plaquettes, after doing the lower-dimensional completions on the base face.
* On the sides choose every vertical link above the boundary of the bottom box. Their columns attach to bottom vertices. Propagate the side tangential links upwards by squares.
* The top box now has its entire boundary known. Use coordinates $1,2,3$ within that box. For each column parallel to direction 1 with both transverse coordinates strictly interior, take all direction-1 links except the last as tree links, attaching all new vertices to the known base face. Propagate transverse links by squares up to the penultimate direction-1 layer. To obtain the omitted last edges, start at the side of transverse coordinate 2 equal to zero and propagate one column at a time using the known transverse edges of the last two layers. Degenerate widths one require no interior vertices in that coordinate and the same final step applies when needed.

This attaches every vertex exactly once beyond the bottom tree. The closing faces are distinct since each has just one last edge. The opposed exterior links $y$ are next predicted by the crossing faces themselves. A link occurring more than once needs just its first cell. Tree cells are known. Use one fixed group representative per nonempty cell, using the exact identity on the tree. Predict a new link by solving the closing face for identity with the three representatives. The predicted chord error is at most $6\delta+\sqrt{2h_p}$ by telescoping, since each cell diameter is at most $2\delta$. Encode the four index differences from that prediction with signs and unary lengths. With unary counts this gives a prefix code of length
$$
      \ell_B\le C\left[m^3+\beta\sum_{p\in J_B}h_p+\sum_i n_i\right],       \tag{4}
$$
where the last sum runs over all counts and $|J_B|\le C m^3$. Indeed $1+\sqrt{\beta h_p}\le 2+\beta h_p$. Each code consists of a known number of self-delimiting integers. The success event $\{\ell_B\le u\}$ is a function of the report. Testing the actual face action in its place need not preserve the factorization. The prediction code applies the method of [BI117i §2](bits117i.md) to a boundary with no periodic direction.

## 3. The first short report

Use $k\asymp m$ nested boxes between integer radii $5m/4$ and $7m/4$, rounding inwards and keeping successive boundaries at least five layers apart. Use independent reporting coins given the field. Stop at the first $\ell_B\le u$ and report only its index and code, or declare failure. Denote a successful letter by $z$. Then $X,Y$ are independent at each $z$ by §2, since all previous failures enter the interior factor only. No earlier long string needs to be disclosed. The number of successful letters is at most $k2^u$ for integer $u$.

The face sets in (4) are disjoint. The conditional count exponential moment at parameter one costs at most $\exp(Ckm^3)$ since every mean is at most one. Thus (2) and (4) give for absolute positive constants $a,C,C'$,
$$
 E e^{a\sum_B\ell_B}\le e^{Ckm^3},\qquad
 \Pr(\text{failure})\le e^{-aku/2}\quad (u\ge C'm^3).                \tag{5}
$$
One may sample all the coins before stopping. Neither independence of the fields at different boxes nor a bound at each pin is used.

Let $T$ be the full conditional prediction operator with kernel $dP/dQ$ and $T_u$ its subkernel keeping successful paths, both against the **original** marginal measures. Each successful letter contributes a rank-one kernel by factorization and the domination of its marginals by the original ones after weighting with its probability. Thus $\operatorname{rank} T_u\le k2^u$. Also $\|T_u\|\le1$ by pointwise domination and Markov contraction. The remainder has density bounded by $dP/dQ$ and first norm at most the failure probability. Interpolation with (2) gives
$$
 \|T-T_u\|_{\rm HS}
   \le \Pr(\text{failure})^{1/3}\|dP/dQ\|_4^{2/3}
   \le e^{-cmu}\quad(u\ge C''m^3) .                                \tag{6}
$$
Increase $C''$ once to absorb $Cm^4$. A short typical report at a **single** site of the sequence would not pay that price.

Now $\|T_u\|_{\rm HS}\le\sqrt{k2^u}$, proving the first claim of (1). For $j\ge\exp(C_3m^3)$ choose $u=\lfloor(\log j)/2\rfloor$ with $C_3$ sufficiently large. Then $k2^u<j$ and $s_j\le j^{-c'm}$ by (6). Sum this tail to power $C_1/m$ with $c'C_1\ge2$ and use $s_j\le1$ before it to finish (1).

## 4. Every strictly positive physical buffer

Allow arbitrary rectangular supports of widths $\le A m$ at time distance $\ge b m$ from the reflection plane, with fixed $A,b>0$. Let $F$ be any gauge-invariant reading of the supported links with raw second norm at most one. Apply §3 on rectangular shells obtained by enlarging every face of the support by the same number of layers between $bm/8$ and $bm/4$. Use $X$ equal to the original support and $Y$ the exterior far enough away to satisfy (2) with a containing cube of radius $O_{A,b}(m)$. That input passes by marginalization. Both the number of shells and the size of their face lists have the required bounds with constants depending on $A,b$. At each field $U$ put
$$
   B_F(U)=\sum_{z\text{ successful}} E(F\mid z)\Pr(z\mid U).
$$
This reading depends only on the shell band. Jensen twice gives raw second norm at most one. Integrate over the vertex gauge group on the affected links to give an invariant reading $\widehat B_F$, still a contraction, on the same support. The gauge average preserves pairings with every remote $G$ by invariance of the Gibbs law, since the changed vertices miss its links. By conditional independence on each successful letter and (6),
$$
   |E[(F-\widehat B_F)G]|=|E[FG1_{\rm failure}]|
                   \le e^{-cmu}\|G\|_{\rm raw}                       \tag{7}
$$
for all such tests, with the event on the augmented field. The gauge average can also be made on each fixed letter function separately. Thus the image dimension remains bounded by $k2^u$ and the map $F\mapsto\widehat B_F$ is linear. No pointwise bound on $E(F\mid z)$ is necessary.

Use the reflected form of LR114i §2 and the positive one-step time contraction $R$ there. Retract $F-\widehat B_F$ by $j=\lfloor bm/2\rfloor$ steps toward the plane and write $v$ for its reflected vector. It is still strictly in the future and $\|v\|\le2$. For a sufficiently large even $N\asymp_{A,b}m$ with $N>2j$ the return $\langle v,R^N v\rangle$ is bounded by $2e^{-cmu}$ by (7): translate back so the unreflected mark is in its original position, and the reflected test lies in $Y$. Then by the spectral theorem and Hölder
$$
 \|[F]-[\widehat B_F]\|^2=\langle v,R^{2j}v\rangle
     \le 4^{1-2j/N}(2e^{-cmu})^{2j/N}\le e^{-c_{A,b} m u}.          \tag{8}
$$
This is an approximation for the **whole** unit ball. As in §3 it yields the singular-value conclusion of (1) for the map from the gauge-invariant raw second-norm space into reflected space at this buffer, with constants depending on $A,b$. At $u=\lceil C''m^3\rceil$ the error decays as $e^{-c m^4}$ after changing constants.

Take infinite volume at each cutoff as stipulated, then a common refinement of translated reflected pairings. Apply (8) to each whole bounded-raw-norm buffered word, with no fixed amplitude or lower support probability. The gauge-averaged shell functions in (7), combined with arbitrary coefficients subject to the original raw bound, are total on this completion. One can include constants and the moving family of [MP112 §4](match112.md) using the same selected phases. On those inputs that completion has a simple vacuum and nonzero centered part. No thermal upper, different phase identification or nontriviality of a larger theory is obtained. A rank budget $e^{C m^3}$ still diverges and gives no compactness in the refinement by itself.

## 5. Controls and choice

An independent two-state mode of arbitrarily small positive stationary mass contributes a singular value equal to its persistence at the chosen lag. The cost in (1) allows both a fixed positive physical rate and an arbitrarily small one. Coarse prediction in ordinary probability may miss it. Conversely a perfectly copied letter on a set of stationary mass $a$ already has fourth density moment at least $a^{-2}$, so (2) prevents using a tiny failure probability without its stated volume factor. In a diagonal table of $n$ letters with all probabilities positive the second density moment equals $n$ independent of their weights. Higher density moments can diverge even at $n=2$. The next target is a reduction of the rank at fixed physical delay that remains bounded through refinement, or a separate decay estimate on rare shell letters. A proof just for a fixed finite set of letters is insufficient.

**Search.** Default-branch code search for Wilson first successful shell Hilbert Schmidt likelihood and an open PR search for Wilson separating shell yielded no substitute. Compare Costanza Benassi and Daniel Ueltschi, [Proposition 6.1, proof equations (6.7)–(6.8)](https://doi.org/10.1007/s00220-019-03474-9), for expansion by coordinate powers of a ferromagnetic dot product on a finite graph. We shift the arguments into nonnegative cells so that every realized count gives a positive factor at arbitrary pins. No spin inequality is imported. [Finite controls](area140m.py) check the geometry, count cancellation, stopping rule and rare-letter obstruction. Same-family tests only.
