# CN138. A finite label at lower precision for a Wilson crossing

21 December 2026 UTC. Working argument for [the finite strip test](finite138.md), on the Wilson tree estimates of [CG137 §§4–5](period137.md). This supplies a local channel and its estimates. The removal of the auxiliary exceptions uses the separate two-copy argument there. The required separation of the two observed records remains open.

## 1. One label per corner

Use CG137 (8)'s $h,t,\delta$ on the same four-dimensional tree, with a common small-angle cap of radius $\delta=C_1h^2t$. For any $\beta/h\le\gamma\le\beta$, including $\gamma=\beta/h$, put $r=\gamma^{-1/2}$. Use a maximal $r/10$-separated set of unit quaternions $n_i$ in chord distance. Greedy inclusion of antipodal pairs gives an antipodally closed choice by testing against both signs. Given the rooted corner product $U$, report the index $j$ with probability
$$
 p_j(U)=\frac{e^{\gamma n_j\cdot U}}{\sum_i e^{\gamma n_i\cdot U}} .                \tag{1}
$$
The randomness is independent over all corners conditional on the field. The same node $n_j$ centers **all** crossings on its seam, including the corner. Interior links have center one.

The alphabet has $O(\gamma^{3/2})$ elements. For a random node $N$ from (1), uniformly in $U$ and $a\ge0$,
$$
 \Pr(|N-U|>a\mid U)\le C e^{-c\gamma a^2},
 \qquad c/\gamma\le\operatorname{Var}(N\cdot v\mid U)\le C/\gamma
 \quad (v\perp U,\ |v|=1).                                     \tag{2}
$$
Indeed a chord ball of radius $s\le1$ has area comparable to $s^3$ by integrating $\sin^2\theta$ to $2\arcsin(s/2)$. Disjoint balls of radius $r/20$ give the count and at most $C(k+1)^3$ nodes within $(k+1)r$ of $U$. Divide (1) above and below by $e^\gamma$. The denominator is bounded below by $e^{-1/200}$ by covering and above by a constant by summing shells with weights $e^{-k^2/2}$. This proves the tail, hence the upper variance by integration. Nodes within $r/10$ of $U\cos r\pm v\sin r$ each have probability at least an absolute constant. Their $v$ components differ by at least $r$ for $0<r\le1$. The variance is half the expected squared difference of two independent draws, proving (2).

In the tangent chart $U(\xi)=n_j\sqrt{1-|\xi|^2}+\xi$, $\xi\perp n_j$, $|\xi|\le1/2$, the Hessian of $-\log p_j$ on $w$ is
$$
 \gamma^2\operatorname{Var}(N\cdot DUw\mid U)
 +\gamma(E[N\mid U]-n_j)\cdot D^2 U[w,w] .                        \tag{3}
$$
This follows by differentiating the finite sum twice. Since $DUw\perp U$ and $|w|\le|DUw|\le2|w|$, the first term is between $c\gamma|w|^2$ and $C\gamma|w|^2$. The second is nonnegative since $D^2U[w,w]$ is a nonpositive multiple of $n_j$, and costs at most $C\gamma|w|^2$. The chart gradient costs $C\gamma$. The normalizer in (1) can vary with $U$ and is included throughout. The probability of an angular error exceeding $\sqrt h\,t$ is $O(\beta^{-a_0})$ for any prescribed $a_0$ by increasing the constant of $t$. The bound multiplies on distinct corners by conditional independence. Since $\sqrt h\,t\le h^2t$, the CG137 path bound still places the whole seam inside its cap when these errors and the nearby face chords pass their tests.

## 2. Let the corner move

Let $P_p$ be the face differential at the ordinary centers, and $D$ the set of corners. Extend variations by zero on pins and the tree. Use the two-copy collar of the finite strip test. Every face meeting a free variable is capped and accepted in both copies. Use ordinary centers even on pins, including on any failed corner. For a face of pins alone these formal centers only define the differential on a zero variation, so no chart at an out-of-cap value is needed. On this restriction,
$$
 \sum_e |v_e|^2\le C h^4\sum_p |P_p v|^2+C h^3\sum_{d\in D}|v_d|^2 .   \tag{4}
$$
The internal-edge proof of CG137 (6) is unchanged. On an ordinary seam change one box frame by a constant to make all its crossings centered at identity. The two-box loop in CG137 (7) now pairs with $v$ as $v_e-v_d$, in those frames, for the corner $d$ on that seam. The other path edges are tree edges. Thus $|v_e-v_d|^2\le Ch\sum_{p\text{ in the pair}}|P_p v|^2$. Sum $|v_e|^2\le2|v_e-v_d|^2+2|v_d|^2$ over at most $8h^3$ crossings per seam and use bounded overlap. Additional zero variations on later pins preserve (4), with their original centers retained. The power $h^3$ on the last term is necessary for this inequality. At identity take the gradient of a scalar potential constant on each box, changing on one whole box. Its curl vanishes, while each nonzero corner represents $h^3$ identical velocities for equal side $h$.

By (3) and (4), the face curvature and the display penalties together yield $c\beta h^{-4}I$ before the errors in [AC116 §2](affine116.md). Indeed $\gamma\ge\beta/h$. The $C\beta(t+\delta^2)+C$ error is absorbed as in CG137 (9), decreasing the prefactor of $h$ if necessary. No off-diagonal interaction is introduced by (1) in the tree frame. At fixed labels a corner is one variable and its penalty depends only on that variable. The mixed derivative estimates on **jointly capped** boundary pins therefore use the same constants up to absolute factors. A failed core need never be interpolated.

## 3. What the finite test reveals

The record per strip consists of $O(VW/h^4)$ indices with alphabet size $O((\beta/h)^{3/2})$ at the lower precision. The indices are computed from the actual rooted products. Rotations fixing every box root leave those products unchanged and act transitively on the tree values, with incident exterior links rotated as in [RR137 §2](records137.md). Thus the same independent Haar tree channel restores the original rows. A finite net need not transform under independent rotations of the roots. No invariance of the record sigma field under those rotations is assumed. The two-copy exchange at a fixed label swaps assignments of the fields in its likelihood. It neither swaps electric sectors nor replaces the two averaging seams on the projected circle.

Once the separate strip comparison holds, reveal the first label list and then the second under the joint law and its marginal product. For each conditional forecast integrate all unreported cap events, face decisions, pin values, electric labels and fields in the appropriate law. The auxiliary flags occur only in the proof of the comparison. Revealing them to the forecaster changes the test. One may instead round each coordinate of the **emitted node** to a mesh $r/50$ and reveal its integer codes one bit at a time. This is injective by separation, since two nodes with the same code differ by at most $2r/50$. The final affinity is unchanged. For the clipped sum use the conditional forecasts of the chosen order, including all previously revealed bits. All label tuples have positive probability by (1), so both laws have identical support also at partial codes. A many-to-one encoding can raise affinity, even to one for a constant label, and requires a new error bound.

The covariance calculation is the finite-sum instance of [Martin J. Wainwright and Michael I. Jordan, §3.5, (3.41b)](https://people.eecs.berkeley.edu/~jordan/sail/readings/wainwright-jordan-fnt.pdf#page=67), with the chart term in (3). Targeted searches of main for Wilson categorical curvature net and open PRs for Wilson spherical net returned no matches. [Rational controls](critic138.py) compare two curvature calculations, test the seam mode and distinguish lossless from collapsed labels. No estimate of the actual joint record affinity or physical gap is supplied.
