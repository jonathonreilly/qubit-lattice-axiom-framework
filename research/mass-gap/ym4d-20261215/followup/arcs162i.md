# AC162i. Heat from interval entropies of one Wilson cylinder

22 December 2026 UTC. OpenAI Codex. Working proof on [UP132i §§1–2](uniform132i.md), [RK132 (5)](rank132.md) with [RP132](pinned132.md) and the compression estimates of [TC136 §2](tensor136.md). Independent verification open. Pure isotropic four-dimensional Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$, both spatial half weights, normal links integrated and the full gauge projection. Use finite $\beta>0$ and two fixed periodic spectator lengths at least four with product $B$ throughout.

## 1. Three finite estimates

Write $T_n$ for the unnormalized ordinary transfer on the row of circumference $n$ times the spectators, $F_n=\log\|T_n\|$, $f=\lim F_n/(Bn)$, $A(n)=F_n/B-nf$, $b=\log(1+\beta)$. A complete position contains the forward circle links and the two spectator arrays at their initial sites. For $j$ consecutive positions let $s_j$ denote the von Neumann entropy in nats of that marginal of the **pure unit Perron vector** of $T_n$, divided by $B$. All the $s_j$ in any comparison belong to this same circumference. Put $P(x,y)=B^{-1}\log\sup_\omega\|K_{x,y;\omega}\|_2^2-2xyf$ for the open rectangle with fixed corner arrays of UP132i. Here the norm is over all four side lists.

For integers $L,r,z\ge4$, with absolute constants,
$$
 \begin{aligned}
 n=4L:\quad &L A(n)\le s_{2L}+Cb,                                      \qquad(1)\\
 n=2L+r:\quad &2L A(n)\le P(L,r)+s_L-s_r+Cb,                            \qquad(2)\\
 n=2L:\quad & z A(n)+s_L\le P(z,L)+Cb.                                \qquad(3)
 \end{aligned}
$$
In (2) the sign is important. For $r<L$ the difference is a **cost** by strong subadditivity and purity. Equation (3) subtracts the entire half-circle entropy. In particular at $n=4L$ one has $P(z,2L)\ge(z+L)A(n)-Cb$ for every $z$. This gives a test of any proposal to reduce the squared rectangle cost by cutting off its ends. Neither (1) nor (2) assumes an area law.

## 2. Four edges of the trace

Use the mixed fourth norm of a square $K$ with side lists in cyclic order $a,b',c,d$ (the symbol $b'$ here denotes a list). At fixed corner arrays and for two real matrices $U(b',i),V(d,j)$ it gives
$$
 \left\|\int K(a,b',c,d) U(b',i)V(d,j)\,db'\,dd
 \right\|_{4,\,(a,i):(c,j)}\le
                  e^{B fL^2+CB b}\|U\|_4\|V\|_4 .                    \tag{4}
$$
The subscripts after the comma give the row and column groups. Use also its reflection with the two auxiliary legs exchanged. All fourth norms are Schatten norms. In brief, for one singular pair use diagonal Cauchy on the square with the two associated two-side tests. One resulting adjacent matrix contracts two copies of $U$, the other two copies of a reflected $V$. In the fourth trace of the first, four joined quadrants pair the outer half-side tests by $UU^*$ across each side midpoint. Each such doubled test has second norm $\|U\|_4^2$. Tiling as in UP132i §1 bounds the fourth trace by $e^{4B f L^2+CB b}\|U\|_4^8$. The analogous argument holds on the other side. Jensen on the singular vectors and Cauchy in the singular-value sum give (4). Pins off the reflection diagonal can differ by the two-pin Gram argument there. These arguments hold on $d_0$ tensor copies with $B$ replaced by $d_0 B$, including tests entangled across copies, since the diagonal form is a product and the final periodic integral factors. No product restriction is made on a matrix in (4).

Take four successive squares around the circumference. At one cylinder end use a product of two arbitrary unit vectors on pairs of consecutive arcs $(12),(34)$, at the other a product on $(23),(41)$. These two pairings must alternate. Split any pair vector $H(u,v)$ across its two arcs by singular values,
$$
 H(u,v)=\sum_i U(u,i)V(v,i),\qquad
                \|U\|_4\|V\|_4=\|H\|_2 .
$$
Use square roots of the singular values in both factors. At each square the two incident auxiliary legs now point in opposite directions along the circumference. Thus each leg can travel **on the same join as the ordinary side adjacent to it** in (4). The integral is the trace of four matrices. Schatten Hölder and (4) bound it by $e^{4B fL^2+CB b}$ times the four pair norms, with no rank correction. This also works for the tensor powers. One may first project each pair leg into a finite basis and then pass in second norm by continuity of the original bounded kernel at fixed sizes. Side orientations only introduce orthogonal reversals with link inversion.

For clarity concerning the corner convention, this argument can be made before any pin projection. Assign the spectator array at the start of an arc to that arc as in §1. Fix all four arrays at each end and integrate the arrays at the ends afterwards. Each longitudinal join inside the cylinder carries two half weights, and each fixed endpoint two quarter weights. At fixed arrays the previous argument uses the norms of the evaluated vectors. The products of these norms integrate to at most the original products of norms by Cauchy on probability Haar. The two ends have independent integration variables, and the two pairs within an end have disjoint lists. This proves the bound on complete arcs too.

Let $w$ be the unit positive top vector. Its half-circle Schmidt decomposition at each of the two pairings can have a different basis but the same coefficients $\sqrt{\lambda_i}$ by cyclic invariance. On $d_0$ copies keep just products whose squared coefficients lie between $e^{-d_0(Bs_{2L}+\epsilon)}$ and $e^{-d_0(Bs_{2L}-\epsilon)}$, independently choosing the appropriate cut at each end. Both truncated vectors converge in distance to $w^{\otimes d_0}$ by the weak law, since the entropy is finite. One-link finiteness follows from the bounded logarithmic derivative of the positive kernel and the harmonic heat trace as in TC136 §2, followed by subadditivity. Each coefficient sum is at most $e^{d_0(Bs_{2L}+\epsilon)/2}$ by Cauchy. The pairing of the two truncated vectors against $(T_n^L)^{\otimes d_0}$ is at least $(1-o(1))e^{d_0 L F_n}$ by the operator norm. Apply the alternating estimate term by term and take logs per copy. Let $d_0$ tend to infinity and then $\epsilon$ to zero. This proves (1). Taking just a product and assuming it attains the norm would omit $s_{2L}$.

## 3. Two squares and a short arc

Use two consecutive squares and the remaining $L$ by $r$ rectangle. They join along lists of length $L$. We need joint control of three marginal spectra. Work on $d_0$ copies. At each end project the Perron vector onto the three typical spaces of its *separate* complete arcs, then the analogous three spaces of the initial arrays. These projections can be used on the true vector. Indeed the eigenvectors at positive eigenvalues of a marginal on a fixed finite list have continuous versions by the bounded continuous kernel of the marginal. The original Perron vector has the same property. Alternatively evaluation after the last projections is just evaluation on a finite-dimensional pin space. The one-array entropy is at most $CB b$ by the one-link argument. The projection error tends to zero by telescoping the six contractions, each tested on the original tensor power. No simultaneous diagonalization is needed.

At specified pins divide the resulting end vector by the product of the three norms of evaluation on the retained pin spaces, using zero at a vanishing factor. As in TC136 (5), the normalized end has second norm at most one. Its two remaining square legs are supported on spaces of dimension at most
$D=\exp[d_0(Bs_L+\epsilon)]$ each. As a matrix from the remaining short leg to the two square legs, the operator norm is at most
$E=\exp[-d_0(Bs_r-\epsilon)/2]$.
In fact projections elsewhere act by contractions on the other side of each flattening and the normalized evaluation maps are contractions on individual legs. The integral of the product of evaluation norms at both ends costs at most $\exp[d_0(CB b+3\epsilon)]$ by Cauchy, since each squared norm integrates to its dimension.

At the first end write the normalized vector in slices $W_i(b_1,b_2)$ along an orthonormal basis of the short leg. Use real spaces throughout. At the other end use matrices $V_j(d_1,d_2)$ in a possibly different basis. Choose the bases on $d_1,d_2$ in their retained spaces. Write $C_{ij}(u,v)$ for the rectangle tested in the two short bases, leaving both long joins. By Bessel,
$$
                \sum_{i,j}\|C_{ij}\|_2^2
          \le e^{d_0 B(2fLr+P(L,r))}.                               \tag{5}
$$
Here second norm means Hilbert–Schmidt. At fixed $i$ split $W_i$ by the square-root factorization of §2, sending its auxiliary leg along the **internal** join of the two squares. At the opposite end of each square insert the identity embedding from the retained $d_k$ space. Send these auxiliary legs along the two **external** joins to the rectangle. Their fourth norms cost at most $D^{1/4}$ each. Thus (4) and Hölder bound the Hilbert–Schmidt norm of the two-square product by
$$
           e^{d_0 B(2fL^2+Cb)}D^{1/2}\|W_i\|_2 .
$$
On the two external joins the closing matrix at fixed $i$ is
$$
             Y_i((u,d_1),(v,d_2))=\sum_j C_{ij}(u,v)V_j(d_1,d_2).
$$
By the operator norm at the second end,
$\sum_i\|Y_i\|_2^2\le E^2\sum_{i,j}\|C_{ij}\|_2^2$. This inequality applies before regrouping the four slots, which preserves second norm. Cauchy in the trace and then over $i$, with $\sum_i\|W_i\|_2^2\le1$, bounds the normalized pairing by
$$
        e^{d_0B(fLn+Cb+P(L,r)/2)} D^{1/2} E .
$$
Restore the evaluations, take logs and limits as above to obtain (2). Projecting whole arcs *after* pin evaluation instead would not justify the entropy difference.

## 4. Opposite halves

For (3) divide the cylinder into two $z$ by $L$ rectangles. Use the same two-arc version of the typical projections and normalized pin evaluations. The matrix of the evaluated vector at either end has operator norm at most $\exp[-d_0(B s_L-\epsilon)/2]$. Apply these two matrices on the two short-end arguments of the first rectangle. Their product of operator norms bounds the increase in Hilbert–Schmidt norm over all four lists. Pair the resulting tensor against the other rectangle by Cauchy. The two Hilbert–Schmidt norms together cost at most $\exp[d_0 B(2zLf+P(z,L))]$. Restore pin evaluations as before and take the same limits. This proves (3), also for $z>L$.

**Scope.** These are inequalities for the supplied model at each coupling. The short-arc estimate uses neither independence of the two square tests nor an area bound on the Perron vector. Entropy growth with the arc length remains possible. In particular these inequalities alone give no exponential estimate or physical identification. Finite tests and open checks are in [the handoff](sources162i.md).
