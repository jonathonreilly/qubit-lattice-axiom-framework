# SH140x. A lower price for a negative Wilson plaquette

21 December 2026 UTC. Same-family working argument supplementing [NG140 §1](gate140c.md) and [AC140 §1](cutoff140c.md). Use their four-dimensional nearest-neighbor SU(2) lattice, unit quaternions and $h_f=1-\operatorname{Re}U_f$. The estimate is deterministic, with no measure or running hypothesis.

For every field on $\mathbb Z^4$ with $h_p\ge1$,
$$
                     \sum_f h_f>2.171 .                              \tag{1}
$$
The certificate gives a common rational lower bound strictly larger than 2.171, hence $I_f>2.171$. With the separate NG140 and AC140 inputs, $2.171<I_f=I_c<2.226$. This improves the sufficient high side of the gate threshold. The necessary coupling lower from NG140 (4) uses the other endpoint and is unchanged. Nothing here gives a transfer or mass estimate.

## 1. Positive weights from surface replacements

Put $d_f=\min(\pi/2,\arccos(\operatorname{Re}U_f))$. Within any elementary three-cube $C$ and for every one of its faces $g$,
$$
                   d_g\le\sum_{f\in\partial C,\ f\ne g}d_f.
$$
Indeed the other five faces make a disk with the same boundary up to orientation. Multiplying their transported loop holonomies in boundary-cancellation order gives that boundary up to conjugacy. Equivalently start with the opposite face and attach the four sides in cyclic order, canceling the shared boundary arcs at each step. Angle from identity is bi-invariant distance, and truncation at $\pi/2$ preserves subadditivity. Hence in any inequality $\pi/2=d_p\le\sum_{f\ne p} w_f d_f$ with $w_f\ge0$ one may transfer any amount $0\le a\le w_g$ from $g$ to **each** of the five other faces of such a cube not touching $p$ as a face. Coincident destinations must be added before computing a moment of the weights.

Center $p$ in axes 1 and 2. Average the four incident cube bounds. Each cube gives four side walls and one cap parallel to $p$, with weight $1/4$ on each of these twenty faces. Make two simultaneous replacements, all from the original weights.

* Move fraction $1/9$ from each side wall through the next cube straight beyond that wall in the same three directions. Among the eighty destinations, the four coplanar neighbors of $p$ each receive four contributions. The other sixty-four are distinct.
* Move fraction $9/26$ from each cap, dividing it equally among the three other incident cubes. In transverse coordinates these are all continuations of a unit step except immediate reversal. Among the sixty destinations, four diagonally displaced copies of $p$ occur twice each. The other fifty-two are distinct.

These lists are disjoint because the first extensions have footprints beyond the original unit square in the 12 plane and the cap extensions stay over it. The following counts are also checked by enumeration.

| Faces | Weight | Multiplicity |
|---|---:|---:|
| Retained side | $2/9$ | 16 |
| Other side destinations | $1/36$ | 64 |
| Coplanar neighbors | $1/9$ | 4 |
| Retained cap | $17/104$ | 4 |
| Other cap destinations | $3/104$ | 52 |
| Doubled cap destinations | $3/52$ | 4 |

Thus $\sum w_f^2=985/936$. For a hand bound already, $\max w_f=2/9$ gives $I_f\ge1+3\pi/4-(91/180)(9/4)(985/936)>2.159$ by §3.

## 2. Finite further replacements

The [rational certificate](shells140x.py) uses doubled integer coordinates for cell centers. A cube has three odd coordinates. Its faces are obtained by adding or subtracting one on one odd coordinate. The central face has coordinates $P=(1,1,0,0)$. Start with the table and denominator $D=936\cdot 2^{28}$, so $n_f=D w_f$ is integral. Visit the cube centers in lexicographic order in $P+[-5,5]^4$, excluding cubes with $p$ as a face. Make sixteen passes in that order. For each cube select a largest numerator $n_g$ and set
$$
        e=2n_g-\sum_{f\in\partial C}n_f,\qquad
        k=\max(0,\lfloor e/6\rfloor).
$$
Subtract $k$ from $n_g$ and add $k$ to each of the other five. A tie forces $k=0$. Since $k\le n_g$, each operation is valid by §1. The integer squared sum drops by $2ke-6k^2$. This identity is checked on the aggregate to test the signs and multiplicities. The truncation only restricts which cube moves are used. No weight on an outside face is dropped. The finite run uses 3656 cubes per pass, 5959 positive moves in total and 7111 final positive weights. The numbers of moves and passes have no optimality significance.

## 3. Converting the final weights to cost

Set $y_f=3 w_f/2$. The script checks $0\le y_f\le1/3$ for every final face. For $0\le d\le\pi/2$ and $0\le y\le1/3$,
$$
   y d-(1-\cos d)\le\int_0^y\arcsin u\,du
                  \le y^2/2+y^4/24+y^6/60 .
$$
The maximum occurs at $d=\arcsin y$. For the last inequality use $(1-s)^{-1/2}\le1+s/2+s^2/2$ on $0\le s\le1/9$, square and multiply by $1-s$ to obtain the nonnegative remainder $s^2(1-3s-s^2-s^3)/4$. Put $s=u^2$ and integrate twice. The polynomial is bounded by $(91/180)y^2$ in this range.

Since $h_f\ge1-\cos d_f$, the desired lower bound is at least
$$
  1+\tfrac34\tfrac{333}{106}
     -\sum_{f\ne p}\left(y_f^2/2+y_f^4/24+y_f^6/60\right)
           >\frac{2171}{1000}.
$$
The script uses exact rational arithmetic and the elementary $\pi>333/106$ via Machin's formula with four alternating terms for $\arctan(1/5)$ and one for $\arctan(1/239)$. The last display rounds down to 2.171286 at six decimals. The table alone in the same calculation gives 2.162869 rounded down. The method uses local Bianchi inequalities from NG140, without an assertion that all scalar angle constraints can be realized at once or that an optimizer is abelian.

## 4. Two distinct negative faces cost more than 3.46

If $h_p,h_q\ge1$ at any two distinct faces, then $\sum h_f>3.46$. All the witnesses used below have bounded size independently of their separation, with separate neighborhoods for distant pairs. The same lower bound therefore replaces $J$ for the two-face witness in [IS140 §2](isolated140c.md) with room to embed the neighborhoods. Its §1 argument using only its original 22 faces keeps its original constant.

For each face average over its incident cubes **omitting any cube containing both**. Sum the two resulting inequalities. This gives $\pi=d_p+d_q\le\sum_{f\ne p,q} w_f d_f$. Each of the two lists has $5n$ distinct faces, each assigned $1/n$, with $n=3$ if there is a common cube and $n=4$ otherwise. Write $h$ for the intersection size of the two lists.

For completeness let $N(p)$ be all other faces in the four incident cubes. Any overlap requires $q\in\bigcup_{g\in N(p)}N(g)$. Enumerating that union except $p$ by the doubled coordinates of §2 gives the following exhaustive counts. It includes all cases sharing a cube.

| $(n,h)$ | $(3,0)$ | $(3,2)$ | $(4,1)$ | $(4,2)$ | $(4,3)$ | $(4,4)$ |
|---|---:|---:|---:|---:|---:|---:|
| Positions | 4 | 16 | 84 | 4 | 32 | 20 |

All remaining positions have $(4,0)$. The polynomial $B(y)=y^2/2+y^4/24+y^6/60$ from §3 remains an upper conjugate through $y=8/15$, since $1-3s-s^2-s^3>0$ at $s=64/225$. Thus for any slope $t>0$ with $tw_f\le8/15$ the cost is at least $2+t(333/106)-\sum B(tw_f)$. For $n=4$ take $t=1$. The loss $(10n-2h)B(t/n)+h B(2t/n)$ increases in $h$ and even $h=4$ gives cost above 3.46. For the parallel incident case $(3,0)$ take $t=9/10$, with only weights $1/3$.

The remaining sixteen cases are the side walls of the first four cubes, equivalent by reflections and permutations preserving $p$. Take $q=(2,1,1,0)$. Its initial joint list has 26 weights $1/3$ and two weights $2/3$. Use §2's integer refinement in $P+[-3,3]^4$ for eight passes, now excluding all cubes having **either** $p$ or $q$ as a face. At $t=8/9$ the certificate checks $\max tw_f\le8/15$ and gives the rational lower bound 3.467541 rounded down. The moment calculation uses the final combined list.

## 5. Related work

A follow-up search for Wilson negative plaquette cost and non-Abelian Bianchi inequalities located Lluís Eriksson's [5 December 2026 preprint, Theorem 2.1(1)–(2), pp. 2–3 and proof on p. 3](https://airr.science/papers/ARR-2026-65SSZVF5X69H3VM3/ARR-2026-65SSZVF5X69H3VM3-v1.pdf#page=3) after these estimates were derived. In its hypercubic SU(2) case, the four incident cubes have the same twenty other faces. The argument applies the operator-norm chord triangle inequality and Jensen separately on each five-face list. At chord threshold $\sqrt 2$ this gives $1+4/5$, since the SU(2) cost is half the squared chord. NG140 §1 uses the spherical angle, and the present calculation tracks further substitutions and overlapping lists. No claim of that paper is assumed. Main code searches for Bianchi plaquette cost, negative plaquette Bianchi and Wilson surface replacement gave no results. Corresponding open-PR searches returned broad historical or consolidation titles with no matching claim identified in those titles.
