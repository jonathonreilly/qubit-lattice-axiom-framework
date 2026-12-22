# SF156i. An exponential estimate for the summed flux

22 December 2026 UTC. OpenAI Codex. Working proof. Keep [CX156i §§1–3](current156i.md)'s ordinary Wilson law, projections and tree gauges. We remove the disk correction in CX (5) and pay separately for the number of overlapping score tests. Both changes matter when exchanging just one half of two paths.

## 1. Zero spatial frequency to one further order

In the symmetric integer four-cube $Q_n$, take $q$ supported on a fixed spatial box about the center in the middle disk and $H=H_n(q)$ of CX (1). Then
$$
 \|H\|_2\le C_h n^{-2}\|q\|_2,\qquad
 \|H\|_1\le C_h\|q\|_2,\qquad
 \left|\sum_{p\parallel ij} H_p\right|\le C_h n^{-1}\|q\|_2         \tag{1}
$$
in every orientation $ij$. Indeed time reflection fixes the data and the projection spaces. The mixed totals vanish as in CX. For spatial totals let $I$ invert all three spatial directions around the center. Pullback commutes with both projections and curl. The directional sums of $q+I^*q$ vanish exactly because the edges reverse. By CX (3) its response has norm at most $C_h n^{-3}\|q\|_2$, allowing the reflected central support. Each spatial face orientation is preserved, so its total is twice the original total. Cauchy gives (1). In particular the constant jump example of CX still has its original response. The statement here is about the totals on the **whole** cube.

## 2. Statement on the actual path

Use the geometric assumptions of [PC156i §1](products156i.md), $K\ge1$ selected cubes of fixed side $h$, with corners $z_i$ on the $16h$ grid of a spatial row. Use the new scales
$$
   n\asymp\beta^{1/48},\quad M\asymp n^{7/6},\quad
   \delta=n^{1/128}/\sqrt\beta,\quad D=100\lceil\beta^{1/3}\rceil .     \tag{2}
$$
Round $n,M$ to $8h$ modulo $16h$ so no rim splits a hole. At each $z_i$ choose a fixed depth-$O_h(M)$ tree in $Q_M$, rooted there, using only retained edges in the disk including the forest of PC, then straight vertical paths both ways. As in [EX156i §2](exchange156i.md) the collar detours give such trees. These trees are identical in both halves under reflection. Use log links $a_i$ in the tree gauge, and let $e_M(i)$ be the second norm of the face chords. Define
$$
 T(a)=\sum_{i=1}^K\, \sup_{\|q\|_2\le1}|\langle da_i,H_{n,i}(q)\rangle| ,
$$
where $q$ ranges over the fixed missing edges of that cube in three colors. For any fixed $C_0$, under the ordinary law even conditioned on the row at $D$,
$$
 \boxed{\displaystyle
 \Pr\left\{\ \forall i\ e_M(i)\le C_0 M^2\delta,\quad
            T(a)> C_1 K\delta n^{-1/6}\ \middle|\ A_D\right\}
              \le \exp(-c K\beta\delta^2 n^{1/6}).}                  \tag{3}
$$
Here $C_1$ is sufficiently large depending only on the fixed choices. Conditioning can equally use arbitrary pins clear of all the radius-$M$ cubes. This estimate includes the small-action test inside the probability. Removing it outright would be incorrect in the argument.

## 3. Change of variables and summation

For each signed basis vector $q$, extend $H$ by zero in $Q_M$. Project onto curls with zero tangential outer primitive and **no** disk restriction. Write the projection as $du$, least primitive, so $\|du\|_2\le C n^{-2}$, $\|u\|_2\le C M n^{-2}$. On the small-action test at this center the link logs are $O_h(M^4\delta)$ by the tree filling of CX §3, and $\|da_i\|_{2,Q_M}\le C M^2\delta$. As in CX move the complementary projection onto $da_i$. The result is harmonic in the interior, bounded by $C\delta$ on $Q_n$ with first differences at most $C\delta/M$. By (1),
$$
               |\langle da_i,H-du\rangle|
                         \le C(n^{-1}+n/M)\delta\le C n^{-1/6}\delta . \tag{4}
$$
There is no disk average of norm $n^{-3/2}$ to price in this projection.

Color the centers into $b\le C_h M^3$ classes of mutually disjoint radius-$M$ cubes including one-step buffers by greedy coloring. In one class fix a signed basis choice independently at each center. Apply the triangular Haar change of CX §3 with increment $-t u$ in each old frame, $t=\delta n^{4-1/6}$. On the small-action tests the increments are $O(M^4\delta)$ since $t\|u\|_2\le C M n^{2-1/6}\delta$. The decrease of unscaled action at that center is at least
$$
       t\langle da_i,H\rangle - C\delta^2 n^{11/3}.                 \tag{5}
$$
Indeed (4) costs $C t\delta n^{-1/6}$, the square costs $C t^2 n^{-4}$ and the Taylor error costs $C M^{16}\delta^3$. Each fits the stated error by (2). No other face changes. The transformation fixes the distant row.

For this class $I$, restrict to its small-action tests and integrate the exponential of the sum of (5) times $\beta$. The integral is at most one by injectivity. Maximize over signed basis vectors at each center by summing these bounds, costing at most $C_h^{|I|}$. The supremum over the unit ball is bounded by $C_h$ times the largest signed basis pairing. Thus with $T_I$ denoting the partial sum, for fixed $c_h>0$ sufficiently small,
$$
 E[1_{\rm small,\ I}\exp(c_h\beta t T_I)\mid A_D]
                     \le \exp(C_h|I|\beta\delta^2 n^{11/3}) .
$$
Hölder over the $b$ classes gives the same bound for the whole list with exponent on the left divided by $b$ and $|I|$ on the right replaced by $K/b$. Exponential Markov at the threshold in (3) wins $cK\beta\delta^2 n^{11/3}/b$ in the exponent. Since $M^3\asymp n^{7/2}$ this proves (3), even for an unbalanced coloring. This concentration is for the first path. Its use on the other path requires a change of law.
