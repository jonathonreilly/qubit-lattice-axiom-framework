# SP203. Sparse spacetime products and an obstruction to matching

26 December 2026 UTC. Working argument on the isotropic pure four-dimensional Wilson SU(2) model. Probability Haar, action $\beta\sum_p(1-\tfrac12\operatorname{Tr}U_p)$, both spatial half weights and time-link integration before the actual Perron division. Take volume first at each cutoff on a **jointly translation-ergodic** law with the axial and diagonal reflections, cone and single-mark bound of [MT200 §§1–3](match200.md). They must all hold on the same law. This is a different test from the finite thermal bound [PH203 (3)](paths203.md). No exponential pressure or gap input is used.

Let $R$ denote unit time translation on the local reflected completion and $[h]$ a row reading. At inverse spacing $m$ take $t=\lfloor um\rfloor$, any fixed $u>0$. Allow the phase to change with $m$ under the uniform inputs just stated. At $\beta\asymp\log m$, if
$$
  r=o\big(\sqrt{\log m/\log\log m}\big),
$$
then **every** real gauge-invariant measurable function $F$, bounded by one, of the $r$ disjoint path products of PH203, at arbitrary lengths and positions on that row, satisfies
$$
                  \|R^t[F-EF]\|\longrightarrow0 .                  \tag{1}
$$
Here “disjoint” means the combined list uses each geometric link at most once. Arbitrary repeated uses of the resulting products in the function are permitted. The conclusion is uniform under a common bound on $r$ as above. This rules out a nonconstant separated signal from these readings even when their supports are disconnected on the physical scale. It says nothing about their unbuffered variances. A time-invariant label in a nonergodic mixture would invalidate the single-mark step.

## 1. A row product with arbitrary separations

Let $h$ be the product of at most $r$ bounded marks, modulus at most one, each invariant and supported in a spatial cube of integer radius $b\ge1$ on the same row. Put $N_t(h)=\|R^t[h-Eh]\|$. For a single such mark in a cube of radius $w$, the one-mark case of [MT200 (1)](match200.md) gives
$$
                    N_t(h)\le Cw/t\qquad(t>C_0 w).                  \tag{2}
$$
Indeed the invariant projection of a centered mark is zero on the stated phase. The squared norm of its buffered spectral projection through lattice energy $x$ is at most $C(wx)^2$ for $wx$ small and at most one otherwise. The translated reading in MT200 already has a time buffer of order $w$. Integrate the bound against the remaining exponential of twice the delay, using $t-O(w)\ge t/2$. This also handles complex marks by real and imaginary parts. Lattice energies are used here, taking $E=mx$ in MT200.

Sort the centers in each of the three spatial coordinates separately and list all positive consecutive gaps. There are at most $3(r-1)$. For $t/b$ sufficiently large choose $b\le a<d\le t$ with no listed gap in $(a,d)$ and
$$
             d/a\ \ge\ (t/b)^{1/(3r+1)}.
$$
Take a longest complementary interval in logarithmic coordinates, including the endpoints of the available range. Write $w=ra+2b$. Assume $w/d$ sufficiently small. We obtain
$$
              N_t(h)\le C r^{21/16}\,(w/d)^{1/64}.                     \tag{3}
$$
Constants can be enlarged to cover all $w/d$ by the trivial bound.

For clarity, make three successive partitions, one per axis. At stage $j=1,2,3$ use lag $t_j$ and available distance $d_j$, initially $t_1=t$ and $d_1=d$. Put $t_{j+1}=d_{j+1}=\lfloor d_j/16\rfloor$. Use the coordinate groups from the **original** sorted list in that axis, breaking at gaps at least $d$, and intersect them with the list still in use. Each group of remaining marks spans width at most $w$ in this axis including its supports. Even in a sublist consecutive nonempty groups are separated by at least $d-2b$ along that axis. Denote the products in increasing group order by $C_i$ and the later product by $D_i=\prod_{k>i} C_k$. After removing constants the product is the sum, projected off the vacuum, of
$$
              \left(\prod_{k<i}EC_k\right)g_i,\qquad
                        g_i=(C_i-EC_i)D_i.
$$
This is a telescoping identity and requires no independence. Bound the norm by the sum of the uncentered norms $\|R^{t_j}[g_i]\|$. The uncentered square equals the ordinary expectation of $\bar g_i\,\tau_{2t_j} g_i$. The time-zero portion contains only the current and later groups.

Let $x$ denote the spatial coordinate being used, $x_*$ its largest support value in $C_i$, $x_0$ the time coordinate. Reflect about
$$
                   x+x_0=x_*+\lfloor d_j/4\rfloor .
$$
This is a translated signed coordinate interchange. Only the factor $\overline{C_i-EC_i}$ is on the near side. All later groups are beyond the plane, and the time-shifted copy starts at $x+x_0\ge x_*-w+2t_j$. Diagonal reflection positivity and Cauchy now bound the square of the norm by at most twice the square root of the reflected pairing of the centered front factor. In that pairing the image of the front has time coordinate at least $\lfloor d_j/4\rfloor$. Axial reflection Cauchy at time $t_{j+1}$ therefore bounds the pairing by $2N_{t_{j+1}}(C_i)$, using the raw norm bound two on the image. The complex conjugate convention gives the same estimate. In particular
$$
               N_{t_j}(h_{\rm current})
                  \le C r\max_i N_{t_{j+1}}(C_i)^{1/4}.
$$
There is a square root from the diagonal pairing and another on returning from the norm squared. Iterating through the three coordinates leaves a product in a single cube of radius at most $w$. Applying (2) proves (3).
The constant absorbs the three fixed reductions of distance and the integer roundings. In particular the exponent loss here is independent of the number of marks.

## 2. Passing to a bounded, possibly discontinuous, joint reading

Use the sharp truncation in [PH203 §2](paths203.md), with
$$
         A=C_1 (r+1)\log(2+\beta)
$$
for a sufficiently large absolute $C_1$. Then $A=o(\beta)$, and the conditional tail times $1+\|F_A\|_\infty$ tends to zero by PH203 (1), with its Fourier coefficient count. Apply the same estimate as PH203 (4) to the ordinary stationary return at time $2t$, where the second row is exterior to the first path list. Removing constants only reduces the squared norm. Thus $N_t(F-F_A)=o(1)$.

Every term of $F_A$ is a product of at most $r$ matrix entries of paths of length at most $\beta A$. The sum of absolute coefficients is at most $\exp(Cr\log(2+\beta))$ by the matrix count in PH203. To use (3), average each term over independent Haar gauges at its vertices. The sum is unchanged by endpoint gauge invariance. This averaging factors over the vertex-connected components of the used paths. Each component gives an invariant mark of modulus at most one, supported in a cube of radius $b=\lceil r\beta A\rceil+1$, even for paths with repeated vertices. No factorization of the Wilson probability has been used.

Now $\log b=O(\log\log m)$ in this range. The log loss from the count and prefactors is $O(r\log\log m)$, while (3) saves at least $c\log m/r$ in the logarithm by the choice of the empty interval. The latter dominates since $r^2\log\log m=o(\log m)$. This proves (1). The same proof works below a sufficiently small fixed multiple of the displayed square-root threshold, with the constants tracked.

## 3. A spacetime extension

In fact (1) also holds for such a list of paths in the entire future half-space, with no common bound on their time span. Use the full axial and diagonal reflection hypotheses of MT200 for words, including its one-mark bound at all widths and forward placements. The reflected norm is now that of the future word. In the truncation step use the reflected word across time $-t$ as the bounded exterior function. Its paths are disjoint from the original ones. For the individual matrix products, group by vertex-connected components as before, now in four dimensions. Each component has diameter at most $b$ in all coordinates. Make two changes to the product proof.

1. Include time among the sorted coordinates. Take one point of each support as center. Now $d/a\ge(t/b)^{1/(4r+1)}$. Group first in time and telescope from **latest to earliest**. For the centered latest remaining group $C$ let $z$ be its earliest support time. In the norm square of the corresponding telescoping term, the axial plane at $z-\lfloor d/4\rfloor$ separates $C$ from the earlier groups and the entire copy reflected across $-t$. The latter copy lies at times at most $-2t$. Cauchy bounds this square by twice $N_{\lfloor d/4\rfloor}(\tau_{-z} C)$. Each resulting group translated to start at zero has time width at most $w$. This step costs at most $C r$ and one additional square root.
2. For the spatial steps start with $t_1=d_1=\lfloor d/4\rfloor$ (monotonicity allows a shorter delay), retaining the original spatial groups. Work with the ordinary pairing of $g_i$ with its conjugate reflection across $-t_j$. The plane now used is $x-x_0=x_*+\lfloor d_j/4\rfloor$. The front lies below it, later spatial groups have $x-x_0\ge x_*+d-2b-w$, and the reflected copy has $x-x_0\ge x_*-w+2t_j$. The diagonal image of the front has time $x-x_*-\lfloor d_j/4\rfloor\le-\lfloor d_j/4\rfloor$. Axial Cauchy at $-t_{j+1}$ gives the same recursion. At the end the word is supported in a four-cube of side $O(w)$. The buffered one-mark argument for (2) applies at the remaining delay, since the buffer needed to center this box and place it forward is $O(w)$.

The resulting product bound has prefactor at most $C r^{1+21/32}$ and exponent $1/128$ on $w/d$. The same count is absorbed. This extension uses no identification of unbuffered raw vectors between cutoffs.

## 4. What sharing changes

There is another consequence of [PH203 §1](paths203.md) allowing genuine overlaps. Order any finite list of paths. In path $i$ suppose $k_i\ge\beta$ links occur exactly once in it and do not occur in **earlier** paths. They may be used in later paths. At fixed exterior to the entire list, the distance of the joint law from product Haar in total variation is at most
$$
                     C\sum_i e^{-c k_i/\beta}.                       \tag{4}
$$
To see this, for a given $i$ fix all but these $k_i$ links. Apply the prefix shift only at those occurrences, each by $1/k_i$ of the total angle. The unshifted factors, including repeated links, are held fixed. The prefix cancellation still gives the full left rotation. The triangular map preserves Haar in the varied links and (2) of PH203 charges only those links. Its single-path density bound holds uniformly with $p_i$ replaced by $k_i$. Condition down to earlier products and the fixed exterior. Telescoping the successive kernels against Haar gives (4). No independence of the original paths or independence after disclosing later products is required. A path followed by its inverse as a second reading violates the new-link hypothesis and is a counterexample to removing it.

[Finite controls](sparse203.py) test ordering, reflection margins, the two square roots and a common vertex. The controls in MT200 §6 allow a Gaussian power tail with or without a physical edge. Neither (1) nor (4) tests a general hidden slow state. **Decision.** At logarithmic running target growing networks beyond (1), without the ordered supply of fresh links in (4), or unbounded normalizations with separately controlled reflected norms. Maintain the full heat test on the same candidate limit. This does not give nontrivial matching, full vacuum uniqueness or a mass gap. Same-family working proof only.
