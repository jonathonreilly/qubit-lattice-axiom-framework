# PS103i. Parallel square paths with the spatial Wilson law

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof, no framework premises. Independent verification open. Use [RC103i](row103i.md) at 3a8fdfcb4, [SQ103i](squares103i.md) at 089568145 and [OA64](outside64.md). The estimates below include the deletion of individual loops at every crossing.

Use the ordinary pure Wilson SU(2) torus and $d(A)$ of [BC103i](blocks103i.md). Write $V=s^3$, $J=\log(2\beta)$, $\delta=\beta^{-1/5}J^{4/5}$, and take large $\beta$, even $s\ge4\lceil(\beta J)^{1/5}\rceil$ and sufficiently large even $B$. A label is a spatial unit square without sign. A letter is a set of one, two or three **vertex-disjoint** labels. The letters at different crossings can overlap freely. Write $D_{\bf L}$ for the signed sum of $d(A)$ with temporal faces exactly the walls of the specified letter $L_t$ at **every** crossing $t$. All spatial choices are included.

1. At each step supply any catalogue of **pairs**, with each label occurring in at most two pairs there. Between successive catalogues prescribe arbitrary transitions with at most $c/\delta$ predecessors and $c/\delta$ successors each, for a small absolute $c>0$. There need be no last-to-first test. Then
$$
                 {1\over V}\sum_{\bf L}|D_{\bf L}|
                       \le 36 (19/20)^B .                         \tag{1}
$$
For instance, partners can be the positive or negative translate by three lattice steps in a fixed direction. Each step may translate the whole pair to any of a growing set of positions. The partner rule may itself change with the step. All subfamilies of allowed words are included in this bound.

2. Without any partner or predecessor restriction, start with at most $A_0 V$ letters. One may take pairs with up to five arbitrary next pairs per history. One may also take triples with one arbitrary next triple per history. In either case
$$
                  {1\over V}\sum_{\bf L}|D_{\bf L}|
                       \le 4 A_0 (19/20)^B .                      \tag{2}
$$
The displacements have no upper bound. Constants in this note are independent of the catalogues and of the side, coupling and period in the indicated ranges.

## 1. Invert first

For a word and each choice of nonempty $I_t\subseteq L_t$ let $D[I]$ be the log defect on the maximum set consisting of all spatial plaquettes and the walls of the chosen squares. Then
$$
           D_{\bf L}=\sum_{I_t\ne\varnothing}
              (-1)^{\sum_t(|L_t|-|I_t|)}D[I].                    \tag{3}
$$
Indeed a proper subset of a circuit is a forest, and on a separate component its integrated kernel contributes only scalars which cancel out of the defect. If a support has a partial nonempty circuit, pairing the subsets in its inversion by toggling one of those edges gives zero. An empty crossing gives zero by OA64. This proves (3) by ordinary inclusion-exclusion. Retaining only the term $I_t=L_t$ would also count all surviving shorter words.

Use SQ103i's normalized positive kernel $K_\beta$, with feature $\phi$ of norm at most one. At a crossing the kernel is a product because the temporal vertex variables are disjoint. Put $\Phi_I=\bigotimes_{p\in I}\phi(r_p)$ in any fixed order within the letter. A row between $I$ and $H$ gives the operator
$M_{IH}=E\Phi_I\otimes\Phi_H$ from the space for $H$ to that for $I$, the expectation taken in the isolated three-dimensional Wilson law. Define
$$
 m_I=E\|\Phi_I\|^2,\quad
 v_I=E\|\Phi_I-E\Phi_I\|^2,\quad
 T_{IH}=M_{IH}-E\Phi_I\otimes E\Phi_H .
$$
As in SQ103i (4), with $Z,Z'$ the normalized single and doubled integrals,
$$
 |Z^2-Z'|\le 2\prod_{t}\sqrt{m_{I_t}m_{I_{t+1}}}\,
                            \|T_{I_t I_{t+1}}\|_{\rm HS}.          \tag{4}
$$
Here and below the product includes the closing transition. Use the exterior square of each rectangular operator, bounding its Hilbert–Schmidt norm by $\|M_{IH}\|_{\rm HS}\|T_{IH}\|_{\rm HS}$, and $\|M_{IH}\|_{\rm HS}\le\sqrt{m_I m_H}$. No absolute values of the individual $d(A)$ are taken.

## 2. A joint lower bound for the denominator

Write $a=(3/4)^{3/2}$. Uniformly for all these choices there is $\eta_\beta\downarrow0$ with
$$
                      Z\ge (a e^{-\eta_\beta})^{\sum_t|I_t|}.       \tag{5}
$$
Use independent copies of the coupling RC103i on the spatial rows. Denote its Gaussian triples by $X_{t,p}$ with component covariance $P$ in a row. Replace each kernel on a label by SQ103i (3) on the two Gaussian lengths. Equivalently use independent Haar rotations $R_{t,p}$ and average the product of
$$
             \exp[-|X_{t,p}-R_{t,p}X_{t+1,p}|^2/8] .
$$
For fixed rotations write the concatenated difference vector as $Y$ and its covariance as $Q$. Integrating gives $\det(1+Q/4)^{-1/2}$ by diagonalizing, including zero eigenvalues. Its diagonal variances are $2\sigma^2\le4/3$ by RC103i (4), since the two rows are independent. Hadamard's determinant bound gives at least $a^{\sum |I_t|}$. This inequality permits all correlations within a row.

Tilt the coupled law by the product of the **averaged Gaussian kernels**, normalized to probability. Each one-row marginal has density at most an absolute constant relative to the original coupling. For fixed rotations split $Y=Y_0+Y_1$ into the contributions of the named row and the others. Integration in the others gives a constant times
$\exp[-Y_0^t(1+\operatorname{Cov}(Y_1)/4)^{-1}Y_0/8]$
by completing the square. Its mean after removing the constant is at least $\exp[-E|Y_0|^2/8]$ by Jensen. There are at most six occurrences of a triple from the named row, so this is bounded below absolutely. Mixing the normalized laws over rotations preserves the density bound.

Under this tilt, the expected absolute log difference between a true kernel and its Gaussian replacement is $o(1)$ uniformly per label. Both log magnitudes are bounded by $C(1+r^2+t^2)$ in their own arguments by [RU103i (6)](runs103i.md) and directional Jensen. The fourth moments of each radius are uniformly bounded under the tilt by the marginal bound, OA64 (2) and the Gaussian integral. Thus truncation to a fixed large compact set has uniformly small cost. On that compact use the uniform convergence SQ103i (3), positivity of the limit, uniform continuity and RC103i (1) with the same marginal bound. Jensen on the product of the kernel ratios now proves (5). This avoids multiplying an additive approximation by the inverse of a partition function that may be exponentially small.

## 3. Uniform constants for one, two and three surviving loops

Let $\widehat\Phi_I$ be the same tensor feature on the Gaussian lengths in one row, $G_I=\widehat\Phi_I-E\widehat\Phi_I$. By RC103i (1) and the Lipschitz bound in SQ103i,
$$
      E\|\Delta_I\|^2\le C\delta,\qquad
      \Delta_I=\Phi_I-E\Phi_I-G_I .                               \tag{6}
$$
For $d=|I|$ both for the true and Gaussian features,
$$
       m_I\le b_d+o(1),\qquad v_I\le b_d-a^d+o(1),
       \quad
       \begin{cases}
          b_1=t=3(1-\sqrt{3/5}),\\
          b_2=t^2+w/16,\quad w=9(2\sqrt{5/3}-\sqrt{7/3}-1)-t^2,\\
          b_3=(\log 2)^3 .
       \end{cases}                                                \tag{7}
$$
It suffices by coupling and bounded convergence on compact sets with uniform tails to prove this for the limiting kernel on the actual Gaussian triples. The squared mean is at least $a^d$ by the determinant proof of (5) on two independent rows. The diagonal kernel is
$f(r)=\int_0^1 e^{-x r^2/2}\,dx$.
For one Gaussian triple $E f\to t$, $\operatorname{Var} f\to w$, by integrating $(1+2x/3)^{-3/2}$ and $(1+2(x+y)/3)^{-3/2}$ on the unit interval and square respectively.

For two vertex-disjoint plaquettes $p,q$, the two-by-two principal submatrix of $P$ has minimum eigenvalue at least $1/2$. Indeed write $C$ for additive curl times its transpose. Each of the two columns of $C$ has diagonal four and twelve other entries of magnitude one. The two diagonal locations do not interact. They have at most four common neighbors. Any such square must share opposite edges with the two disjoint squares. Fix a common edge direction. In each of $p,q$ the two edges in that direction have bases of opposite parity. Only two of the four choices can be neighbors by parity, and each determines its square. There are at most two directions. Thus on vectors $z$ supported on the pair,
$$
             z^t C z=4|z|^2,\qquad \|Cz\|^2\le32|z|^2 .
$$
Since $PC=C$, Cauchy gives the claim. Hence $|P_{pq}|/\sigma^2\le1-1/(2\sigma^2)\le1/4$. Apply SQ103i (6) to the scalar even function $f$ to bound the extra second moment by $(w+o(1))/16$.

For three plaquettes, take a matrix $U$ with orthonormal columns spanning the periodic curls, $P=UU^t$. Put $x_p\in[0,1]$ on the selected list, zero off it. The Gaussian integral for the diagonal product is the integral in the selected $x_p$ of
$\det(U^t\operatorname{diag}(1+x_p)U)^{-3/2}$.
The determinant before the negative power is a weighted mean of products of $1+x_p$ by Cauchy–Binet. The weights are the squared maximal minors of $U$, summing to one. Inclusion of a given index has weight $P_{pp}$ by differentiation at zero. The weighted geometric mean thus bounds the determinant below by $\prod_p(1+x_p)^{\sigma^2}$. Integrate and use $\sigma^2\to2/3$ uniformly. This gives $b_3$ in (7).

Set $a_\beta^*=a e^{-\eta_\beta}$ and
$$
       W_{IH}={\sqrt{m_I m_H}\,\|T_{IH}\|_{\rm HS}
                       \over (a_\beta^*)^{|I|+|H|}},\qquad
       g_1=.043,\quad g_2=.097,\quad g_3=.263 .
$$
In (7) the bounds $b_d(b_d-a^d)/a^{2d}<g_d$ are strict. For example enclose the positive square roots within $10^{-8}$ by integer squaring and use $\log 2<.693148$ from the series $2\sum_{k\ge0}3^{-2k-1}/(2k+1)$. Thus for large $\beta$, by Cauchy
$W_{IH}\le\sqrt{g_{|I|}g_{|H|}}$. Equations (4)–(5) imply $|1-Z'/Z^2|\le2\prod W_{I_t I_{t+1}}$, below $1/2$ at the indicated periods. So
$$
                    |D[I]|\le4\prod_t W_{I_t I_{t+1}} .            \tag{8}
$$
After (3), the factor per pair is at most $2g_1+g_2=.183$, and per triple at most $3g_1+3g_2+g_3=.683$. This proves (2), since $5\cdot.183<.95$.

## 4. Summing pairs with many destinations

Use one index for each pair in a catalogue and each of its three nonempty subsets $I$. Repeated subsets from different pairs count separately. For $i=|I|,j=|H|\le2$ put
$$
       u_{IH}=\|P_{II}^{-1/2}P_{IH}P_{HH}^{-1/2}\|_{\rm op},
             \qquad
       \|E G_I\otimes G_H\|_{\rm HS}
             \le u_{IH}^2 \sqrt{E\|G_I\|^2 E\|G_H\|^2}.             \tag{9}
$$
Whiten each list of triples. Use separate orthogonal changes on the two lists to diagonalize their rectangular cross covariance by singular values, each at most one. Only equal Hermite indices in paired coordinates contribute, with factors the products of the corresponding powers of singular values as in SQ103i (6). Unpaired coordinates must have degree zero. The total degrees zero and one vanish by centering and joint evenness. Cauchy over the two coefficient lists proves (9), including common labels.

For fixed $I$, summing over the whole next catalogue,
$$
          \sum_{H:\,|H|=j}u_{IH}^2\le {2i\over\lambda_j},
                  \qquad \lambda_1=\sigma^2,\quad\lambda_2=1/2.   \tag{10}
$$
Indeed replace the operator norm by the Hilbert–Schmidt norm and bound the last inverse. At each size every label occurs at most twice. The sum over all individual labels of the squared column lengths of $P_{II}^{-1/2}P_{I,\cdot}$ is $i$ by $P^2=P$. The reverse estimate holds too.

The Gaussian part of $W$ obtained by substituting $E G_I\otimes G_H$ for $T_{IH}$ is bounded by $\sqrt{g_i g_j}u_{IH}^2$ by the same strict slack in (7). With weights $h_i=i\sqrt{g_i}$, (10) gives a weighted row sum divided by $h_i$ at most
$$
         2(g_1/\sigma^2+2g_2/\lambda_2)\ \longrightarrow\ .905 .
$$
The transpose has the same bound. Applying weighted Cauchy to each row and then the column bound gives operator norm at most $.91$ for large $\beta$. This still holds with any forbidden transitions zeroed.

For clarity the true-law errors are small in **operator norm on the catalogue**. For any centered Hilbert-valued $F$ on the coupling, (9)–(10) imply
$$
            \sum_H\|E F\otimes G_H\|_{\rm HS}^2\le C E\|F\|^2 .
$$
Use SQ103i (7)'s adjoint proof within the single catalogue. The block covariance has bounded row and column sums of block norms by (9)–(10), hence bounded operator norm. For $F=\Delta_I$ the right side is $C\delta$. If at most $D$ predecessors and successors per pair are allowed, the matrix of these mixed norms on allowed transitions has operator norm at most $C\sqrt{D\delta}$. Indeed apply row Cauchy to its action on a vector and then count each squared input at most $3D$ times. For the reversed mixed error use the transpose. The double error entries are $O(\delta)$ by Cauchy, giving norm $O(D\delta)$. All normalizing factors of $W$ are bounded here. By the triangle inequality and entrywise domination, for $D\le c/\delta$ with sufficiently small $c$ the allowed matrix of $W$ has norm at most $.95$.

There are at most $3V$ pairs per catalogue and at most $9V$ indices. Use the scalar bound $\sqrt{g_i g_j}\le .097$ for the closing edge, so the last-to-first test can be dropped. Sum (8) over the $B-1$ remaining transitions using the two all-ones vectors of norms at most $\sqrt{9V}$. Equation (3) gives (1).

**Limit.** This is a signed estimate for two simultaneous circuits even when their separation varies and the spatial plaquettes connect them. It does not sum all $O(V^2)$ starting pairs, arbitrary many companions, or all simultaneous loops. At fixed coupling it still restricts the number of predecessors and successors in (1). The late upper on the whole pressure is open.
