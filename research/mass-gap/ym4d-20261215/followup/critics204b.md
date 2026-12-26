# CB204. Two diagonal reflections and the rank across a cut

26 December 2026 UTC. Same-family working proof for ordinary four-dimensional pure isotropic Wilson SU(2), probability Haar and action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$. No empirical input. Use **on the same jointly translation-ergodic Gibbs law at each fixed cutoff** the axial and diagonal reflections and the one-mark estimate of [MT200 §§1–3](match200.md), and the axial row Markov assertion of [PH70 §1](phase70.md). These are inputs in the volume-first order. The cylinder transfer includes the two spatial half weights, integrated time links and actual Perron divisor. No interacting heat upper is assumed.

## 1. A bound by the rank of the reading

Take $r\ge1$ local gauge-invariant records, each in a four-cube of side $b\ge1$ in lattice units, at arbitrary positions. Overlap is allowed. Let $F$ be a real Borel function of the records, bounded by one on the product of their alphabets. Suppose its matrix across **every** bipartition has real rank at most $K\ge1$, meaning the supremum over finite submatrices. Set $\alpha=\log_2(4/3)$. With $R$ the axial positive one-step contraction and the reading translated to start at zero, for any $0<\epsilon\le1/4$,
$$
 \|R^t[F-EF]\|\le\epsilon\quad\text{if}\quad
 \log(t/b)\ge C r^\alpha\log(2rK/\epsilon).                        \tag{1}
$$
Here and below the constants are uniform under the stated inputs. Any additional forward placement contracts. The result holds for either orientation.

For instance a product of arbitrary bounded local factors has $K=1$. Any bounded function of the **number** of positive signs among $r$ local bits has $K\le r+1$ since the rows depend only on the count on their side. Thus even a discontinuous threshold or a selection by the count loses its separated signal if $r^\alpha\log(2r)=o(\log(t/b))$. Neither independence of the sites nor any alphabet resolution bound enters (1).

**Splitting a reading.** For any split $A,B$, write $F=\sum_{j=1}^q 2 f_j(A)g_j(B)$, $q\le K$, both factors bounded by one, each inheriting the rank hypothesis on its own records. Indeed at the actual rank $q>0$ choose a $q$-minor of absolute determinant more than half the supremum. The selected rows span, since a failure at any further column gives a nonzero larger minor. Their expansion coefficients have magnitude at most two by replacing one row and using Cramer's rule. They are fixed linear combinations of sections on the selected columns. Divide them by two. Rank on each smaller cut is inherited by putting all variables evaluated or integrated out on one side, then taking linear combinations on that side. This also applies to
$$
 F_B(B)=\int F(A,B)\,d\mu_A(A)
$$
with the true marginal of $A$, which is still bounded by one. For an integral one may use the finite row span on any finite set of retained columns, which is closed. Thus
$F-F_B=2\sum_j(f_j-E f_j)g_j$.
The zero function needs no split. This is an algebraic identity on one field.

## 2. Two-sided endpoints and a narrow time interval

Write $\widehat H=H-EH$. Let $M(r,t)$ be the supremum of
$$
                      |E[U\widehat F V]|
$$
over at most $r$ records as above, and gauge-invariant past and future factors $U,V$ separated from the time span of the records on each side by at least $t$. One endpoint has raw second norm at most one and the other sup norm at most one, in either order. Keep $b,K$ fixed. Include all signed coordinate permutations. Then $M\le2$, and the left side of (1), written $N_t(F)$, is at most $M(r,t)$ by row duality. The same bound holds for the reversed word. We use the row assertion of PH70 throughout. Projection onto a row contracts both endpoint norms. Any bounded insertion of norm at most one over a time slab is a contraction on the row Hilbert space by ordinary Cauchy applied to the endpoint functions, including when the slab consists of one row.

If there is a temporal gap $g$ separating a terminal group $A$ of at most $r/2$ records from the rest $B$, removing $A$ by $F_B$ costs at most
$$
                       4 K M(\lfloor r/2\rfloor,\min(g,t)).          \tag{2}
$$
Indeed absorb $g_j$ in the endpoint on its side, which preserves the required bound there. The term from centering $(f_j-E f_j)g_j$ satisfies the same estimate by taking the two original endpoints constant. This works at either end. The retained $F_B$ has the original endpoint gaps at least $t$.

Next suppose the time width is $w$ and $1\le d\le k\le t/2$. Then
$$
 |E[U\widehat F V]|\le C k/t+C\sqrt{(1+w+d)/k}
                  +\max\{N_d(F),N_d(F^{\rm rev})\}.                \tag{3}
$$
To prove this, replace $\widehat F$ by the average of its forward shifts from zero to $k-1$. Shifting by $j$ changes the two empty powers from $R^t,R^t$ to $R^{t+j},R^{t-j}$ after projecting the endpoints to the nearest allowed rows. The insertion between them has norm at most two. The change costs $O(k/t)$ by $\sup_{0\le x\le1}x^{t-k}(1-x^k)\le C k/t$. The average against $UV$ costs at most its raw second norm, by the **mixed** endpoint hypothesis. In the squared norm, pairs at lag at most $w+2d$ cost at most four each. Every other raw covariance is bounded by the product of the two displayed $N_d$ by a cut in the empty interval. This proves (3). Two arbitrary second-norm endpoints would not justify this averaging step.

## 3. A spatial split and four images

Use time coordinate $u$. Place the word in $d\le u\le d+w$ and denote its time reflection about zero by a prime. In a signed spatial coordinate $x$, take $A$ supported in $a-d/4\le x\le a$ and $B$ in $x\ge a+4h$, with integers $8\le h\le d/8$ and $0\le w\le h$. For $A$ having at most $r/2$ records put $M_*=M(\lfloor r/2\rfloor,\lfloor h/4\rfloor)$. Then
$$
             N_d(F)\le N_d(F_B)+ C K M_*^{3/4}.                     \tag{4}
$$
In this formula keep the original placement for the retained term, or shift it back to start at $d$, which only enlarges the bound. Orthogonal projection off constants contracts. It suffices to bound the uncentered reflected norm of $H D$, where $H=f_j-E f_j$, $D=g_j$. Its square is $E[H D H'D']$.

Set $c=a-d+h$. Use the two perpendicular reflections $P,Q$ in $x-u=c$ and $x+u=c$. Only $H$ lies on the low side of $P$. Cauchy across $P$ bounds the square by
$$
       (E[H\,PH])^{1/2}\ (E[Y\,PY])^{1/2},\qquad Y=D H'D'.
$$
The image $PH$ has times $x-c\le d-h$. An axial cut between the two centered factors bounds the first square root by $M_*$. All reflected records have the same admissible form by the symmetry inputs.

In $Y\,PY$ only $H',PH'$ lie on the low side of $Q$. Indeed $P$ preserves $x+u$, and $D'$ has $x+u\ge a+4h-d-w>c$. Cauchy across $Q$ and the sup bounds on the $D$ factors bound the second square root by
$$
                 \big(E[H'\,PH'\,QH'\,PQH']\big)^{1/4}.
$$
The four time ranges, in chronological order $H',QH',PH',PQH'$, are contained respectively in
$$
 [-d-w,-d],\qquad[-d+h,-3d/4+h],\qquad
 [3d/4-h,d-h],\qquad[d,d+w].
$$
The first and last factors are centered, each isolated by at least $h$. Project those two onto rows $\lfloor h/4\rfloor$ steps in from the ends of their empty gaps. Both second norms are at most $M_*$. The middle product has sup norm at most four. The expectation is therefore at most $4M_*^2$ by the row Markov assertion and Cauchy. Taking the square root to return from the original norm squared proves (4). Merely bounding the second factor in the first Cauchy estimate by two would give exponent $1/2$.

## 4. Counting losses

Fix $0<\epsilon\le1/4$. Use
$$
 k=\lfloor c_1\epsilon t\rfloor,\quad d=\lfloor c_2\epsilon^2 k\rfloor,
 \quad a_0=c_3\epsilon d,\qquad w_0=a_0/(1000r).
$$
Choose the absolute $c_i$ successively sufficiently small. Require $t\ge C b r^2\epsilon^{-4}$ with $C$ sufficiently large, so $w_0/r\gg b+1$ and all roundings below are harmless.

* While the time width exceeds $w_0$, sort one representative point per support. A consecutive gap of at least $(w_0-2b)/r$ exists. Split there, taking the smaller terminal group, and use (2) at the actual support gap, at least $w_0/(2r)$. Retain the other group with the same endpoint gaps. There are at most $r$ removals.
* Apply (3) on the remainder, with the first two errors together at most $\epsilon/4$. For each resulting orientation keep delay $d$ while removing spatial groups. If a spatial span exceeds $a_0$, take the extreme representatives along that coordinate. The two intervals of length $a_0/4$ inward from them are disjoint. Choose the end with at most half the records in its interval, reversing the axis if needed. Within this interval some open subinterval of length at least $a_0/(4(r+1))$ has no representative. Split there. The extreme group is nonempty, within width $a_0/4+2b<d/4$ and separated by at least $a_0/(10r)$ after subtracting $2b$. Hence (4) applies with $h=\lfloor a_0/(50r)\rfloor$. Keep the smaller group only in its error bound. Repeat on the rest, at most $r$ times. The last word fits in a cube of side $O(a_0)$, so $N_d\le C a_0/d\le\epsilon/4$ by [MT200 (1)](match200.md) for a single spacetime mark. Integrate its squared projection bound against the remaining exponential after allowing the cube buffer as in [SP203 (2)](sparse203.md). This step uses ergodicity.

By monotonicity in the allowed gap and $M\le2$, for $r\ge2$ this gives
$$
 M(r,t)\le\epsilon/2+C r K\,
 M\big(\lfloor r/2\rfloor,\lfloor c\epsilon^4 t/r^2\rfloor\big)^{3/4}. \tag{5}
$$
For $r=1$ the two removals are absent and the same size requirement gives $M\le\epsilon/2$. Iterate with $r_{j+1}=\lfloor r_j/2\rfloor$, $\epsilon_{j+1}=(\epsilon_j/(2C r_j K))^{4/3}$. Writing $L=\log(2rK/\epsilon)$ gives $\log(1/\epsilon_j)\le C'(4/3)^j L$ by the geometric sum. The loss of log delay per level including rounding and the final size requirement is at most $C''(4/3)^j L$. Summing up to $\lfloor\log_2 r\rfloor$ gives $O(r^\alpha L)$, proving (1) and its two-sided form.

## 5. The vacuum for separated boxes

There is a positive consequence at the larger support scale. Allow a lattice reading $F_m$ of amplitude $A_m$ on the product alphabets, with at most a fixed $r$ records and possibly varying $b_m,K_m$. Write $\nu=1/(C r^\alpha)$ with $C$ as in (1), enlarged to be at least one. For any integer $t\ge1$,
$$
             N_t(F_m)\le 8r A_m K_m(b_m/t)^\nu .
$$
Indeed apply (1) to the normalized reading with $\epsilon=2rK_m(b_m/t)^\nu$ when this is at most $1/4$, and use raw contraction otherwise.

Suppose the means and reflected Gram entries at fixed physical delays match on a common completion with strongly continuous $e^{-TH}$, $H\ge0$ self-adjoint and constant unit vacuum $\Omega$. Assume the centered readings span a dense subspace of $\Omega^\perp$ and satisfy
$$
                   \sup_m A_m K_m(b_m/m)^\nu<\infty .
$$
The bound and $r$ can depend on the reading. The boxes may drift arbitrarily far from one another. In particular bounded products on finitely many boxes of bounded physical width qualify. The criterion also allows growing amplitudes or ranks for shrinking boxes. For a limiting centered vector in this list the norm after delay $T\ge1$ is $O(T^{-\nu})$, by taking $t=\lfloor mT\rfloor$ and refining first. The projection onto time invariants therefore vanishes on each vector. By density the time vacuum is simple on this completion. No bound uniform over the list is needed. If the weighted product instead tends to zero then the centered vector vanishes, by every fixed positive delay followed by strong continuity. This does not produce the required nonzero vector or show totality.

## 6. Arbitrary path readings and limits

At inverse spacing $m\to\infty$, $\beta\asymp\log m$, take $t=\lfloor vm\rfloor$ for fixed $v>0$. For a gauge-invariant bounded reading of $r$ link-disjoint paths in the entire future as in [SP203 §3](sparse203.md), its centered reflected norm after $t$ tends to zero if
$$
                   r^{1+\alpha}\log\log m=o(\log m).                \tag{6}
$$
Thus the power of $\log m/\log\log m$ available in that obstruction improves from $1/2$ to $1/(1+\alpha)$. This uses PH70 as above.

First integrate paths longer than $\beta^2$ against independent Haar by [PH203 (1)](paths203.md). Against any bounded function off those paths the error is $o(1)$ since $r e^{-c\beta}\to0$. Partition each remaining product group into Haar cells of diameter $\rho=\beta^{-4}$, at most $C\rho^{-4}$ by the ambient quaternion grid. Replace the function by its product Haar cell averages. This again has error $o(1)$ against every unit bounded exterior function. Indeed freeze all but one link on each remaining path. Changing variables from the free links to the corresponding products preserves Haar. Within a product cell the log density oscillates by at most $C r\beta\rho$ by the six incident faces, even for adjacent paths. Subtracting the cellwise constant approximation of the density costs at most $2(e^{Cr\beta\rho}-1)$. Null cells are immaterial.

Average this last reading over vertex gauges. Against invariant exterior tests the estimate persists by gauge invariance. The averaging factors over vertex-connected components of the remaining paths. Use as each invariant local record its vector of probabilities of the joint cell labels in that component under these gauges. The new function is the expectation of the bounded cell table against the product of these probability vectors. On the full product of simplices it is bounded by one with every cut rank at most $(C\rho^{-4})^r$. Each component fits in side $b=O(1+r\beta^2)$. Apply (1) and (6). The replacements control means and reflected squares by changing one copy at a time, since at a positive buffer the opposite copy is exterior. No one-row approximation in raw second norm is needed.

These conclusions concern absolute signal, uniformly also after any further wait by contraction. They do not give a relative loss on the surviving norm. For example the returns $m^{-1}e^{-s/m}$ in physical time $s$ obey vanishing absolute bounds at fixed times but have ratio tending to one across any fixed increment after every wait. This is only a spectral control. A static sign in a mixture defeats the terminal centered estimate. No nontrivial total match, vacuum simplicity on an enlarged completion, or positive physical edge follows.

**Search and decision.** Compare the explicit cut rank in OpenAI's [Arithmetic tensor geometry, lines 6991–7048](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7048), the maximal-minor method of S. A. Goreinov, E. E. Tyrtyshnikov and N. L. Zamarashkin, [A theory of pseudoskeleton approximations](https://doi.org/10.1016/S0024-3795(96)00301-1), and Marek Biskup's [§5.3, Theorem 5.8](https://www.math.ucla.edu/~biskup/PDFs/private/2008-2010/Biskup-LNM08.pdf#page=49). Here rank prices bounded sections on one real field, with no abelian or arithmetic hypothesis. Main code searches for sparse spacetime, reflection positivity displacement and maximal correlation returned no hits. The corresponding open PR searches returned campaign or records consolidation titles for the last two. Continue with networks of higher cut rank or many more marks, or normalized unbounded probes. [Finite diagnostics](critics204b.py) only. Independent and formal verification open.
