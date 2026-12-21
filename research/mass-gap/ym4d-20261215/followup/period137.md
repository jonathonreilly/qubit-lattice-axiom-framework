# CG137. Integrating the Wilson forecasts beyond a coarse grid

21 December 2026 UTC. Same-family working arguments. Independent verification open. Pure isotropic SU(2) Wilson theory in four dimensions, probability Haar, action $\beta|1-U_p|^2/2$ per face. The transfer $R_{\rm tr}$ includes both spatial halves, temporal integration and gauge projection and is divided by its own Perron eigenvalue. Use the ordinary circle, spatial side $s$ even, time length $M$ divisible by eight, $V=s^3$, $N=3V$. For antipodes $Y,X$ the density is $R_{\rm tr}^{M/2}(y,x)^2/\operatorname{Tr}R_{\rm tr}^M$ with pointwise square. Use either this law or [CB136](blind136.md)'s $A$ with the additional independent uniform flat flip of $X$. Keep the eight **posterior** weights after any prefix. No continuum or empirical input enters the finite estimates.

Two different observations are useful. The first is entirely on $Y$. It gives an upper on the actual signed information of a dense suffix. The second is in the interiors of the arcs. Its two independently completed forecasts recover the original signed cost up to a summable error, even at dense prefixes. Neither estimate proves the small **total** in [FP136 (2)](prefix136.md).

## 1. A terminal estimate on adjacent links

Use [KL67 §§1–4](kernel67.md), including the forward boundary term from [WA67](ward67.md), [SH67](shell67.md), the path comparison [W10 (W10.6)](ward10.md) and the single-face tail [CP110 (2)](period110.md). Let $R$ be large dyadic with $1024R\le\min(M,s)$, $R\le\beta$, and put
$$
 L=\log(2R),\qquad \rho=R^{-2}+R L^{3/2}/\sqrt\beta .
$$
Choose integer $h\ge2$ with $h^4 L\le cR$ for sufficiently small absolute $c$. Divide each spatial coordinate into $\lfloor s/h\rfloor$ consecutive intervals of lengths in $[h,2h)$, giving $k=\lfloor s/h\rfloor^3$ boxes. In each box read the rooted axial tree, then read the **one corner crossing** for each adjacent box pair in each positive direction. More precisely the tree contains every internal first-axis link, every internal second-axis link at first coordinate zero, and every internal third-axis link at the first two coordinates zero, locally. The crossing continues the axis from the lower corner to the next lower corner. Denote this whole record by $W$, and its complementary set of links by $S$.

For **every deterministic subset** $J\subset S$, condition on all links $W_J=Y_{J^c}$ and finish with $J$ in any fixed order. With $v_i$ the triangular discrimination of the two next-link forecasts in CB136 §1,
$$
 \boxed{\quad
 \sum_{i\in J} E v_i\ \le\ I(Y_J;X\mid W_J)
       \ \le\ C |J| h^8\rho^2 .\quad}                                      \tag{1}
$$
Indeed $D(p,q)=\int (p-q)^2/[2(p+q)]\le\int(\sqrt p-\sqrt q)^2\le D_{\rm KL}(p\Vert q)$, then use the information chain rule. The flip only decreases that conditional information. The upper is in the actual law averaged over the pins. It does not take a square after exposing the unordered interiors of [UR136](period136.md).

For $J=S$, the tree values in $W$ are independent Haar independent of the $3k$ straight coarse edge products $G(Y)$ and $X$, by independent rotations fixing every box root. With the tree, $G(Y)$ and the crossings determine each other. Thus
$$
 0\le I(Y;X)-I(G(Y);X)\le CV h^8\rho^2 .                              \tag{2}
$$
No Wilson action on the coarse edges has been substituted. The grid can itself be read with a tree followed by $2k+1$ remaining coarse products. Coarse squares need not be unit plaquettes. Every link of the **fine suffix** does admit a unit closing, as shown below. These choices constitute an alternative order to FP136. Its initial bound cannot simply be pasted in front of (2).

For $R$ a small fixed fraction, rounded dyadically, of $\min(s,M,\beta^{1/6}/\sqrt{\log(2\beta)})$, one has $\rho^2=O(R^{-4})$. Taking $h=\lfloor R^{1/5}\rfloor$ leaves $O(V/R^{3/5})$ coarse products and covers $2V-2k$ genuine off-tree links at mean cost $O(R^{-12/5})$ per link. It also bounds the **total** for arbitrary terminal subsets of $o(R^{12/5})$ such links by $o(1)$. For fixed $h$ the latter range is $o(R^4)$. A separate application to the actual UR136 terminal set, or any deterministic set with no two links in a common spatial face and the complement given, gives $C|J|\rho^2$ without imposing the grid. Thus a positive fraction of terminal terms can have vanishing mean in the signed test even when the unordered-data comparison saturates. A vanishing mean alone is inadequate for CB136.

## 2. The coercivity calculation

Here is the geometric estimate in dimension $d=3$ or $4$. In dimension four add the last internal axis at the other three coordinates zero. Take vectors $v_e$ zero on all tree and corner crossing edges. If $P_p v$ is the differential of the face quaternion at **any** unit-link assignment, in tangent coordinates isometric at the origin, then
$$
                  \sum_e |v_e|^2\le C_d h^{d+1}\sum_p |P_p v|^2.       \tag{3}
$$
Solving for one velocity costs the plaquette speed and the other three speeds, since multiplication and inversion on a unit quaternion preserve tangent norms. Inside a box solve for direction $j$ by removing coordinates $1,\ldots,j-1$ in turn, moving to the zero side by mixed squares. The two transverse edges used at each step are tree edges. This uses $O_d(h)$ faces. For a crossing in direction $j$, move from the known corner crossing by setting the transverse coordinates in **decreasing** order. At each step the two internal corrections are tree edges or are solved by the preceding rule. A correction in direction $a$ has all smaller coordinates zero except possibly $j<a$ at the upper end of the departing box. Thus at most a single strip of $ja$ faces is needed. Such strips for different steps have different $a$ or different $a$-position. The path uses $O_d(h^2)$ faces with bounded multiplicity. This also specifies a plaquette order by first completing internal edges, then propagating each seam from the corner. Cauchy costs $O_d(h)$ for each of $O_d(h^d)$ internal edges and $O_d(h^2)$ for each of $O_d(h^{d-1})$ crossing edges per box, with bounded overlap. This proves (3) and the corresponding chord bounds by the same paths. The argument works for nonuniform lengths and a restriction to any subset of free variations. In strips, use whole boxes of vertices and omit crossings leaving the strip.

Let $C_s$ denote ordinary scalar forward spatial curl applied separately to each color. At identity (3) gives $\|C_s v\|^2\ge c h^{-4}\|v\|^2$ on $J$. For the last variant in §1, each face sees at most one free edge, hence $\|C_s v\|^2=4\|v\|^2$ there. Each such link can be anchored to a known staple. Any path can bypass all such links by these staples, each bypass using three known edges.

## 3. Both halves at the same starting row

Work first before flipping. Write $F(U)=\sqrt\beta\operatorname{Im} U_p$ for the array of spatial faces at their bases. Let $K_R$ be the truncated scalar convolution $g(0,x)+g(1,x)$ of KL67 §1 and set
$$
       T=C_s^*(I+2K_R),\qquad B_0=T C_s .
$$
A superscript $Y$ means transport from input base to output base by the coordinate path in $Y$, **after** the scalar coefficients have been formed. Conditional on $X,W_J$, let $S_e$ be the left score of $Y_e$ divided by $\sqrt\beta$, for $e\in J$. The one-sided boundary calculation of KL67 §1 gives
$$
                    \|S_e+(T^Y F(Y))_e\|_2\le C\rho .                 \tag{4}
$$
In detail, the log of the row density differentiates to the full spatial score plus the conditional means of the two temporal face forces. Conditioning also on $W_J$ changes only an integration constant for these derivatives. On **each** arc starting at $Y$, the positive-side identity before KL67 (3) puts the conditional mean of the first scaled temporal force within $C\rho$ of $-(C_s^*K_R)^Y F(Y)$ in second norm. The other endpoint is at $M/2$ outside the patch. Reflection gives the same sign in the outgoing frame on the reverse arc. The full spatial term gives $-(C_s^*)^Y F(Y)$ up to $O(\beta^{-1/2})$. There is no known incoming-link score here. In particular the identity precision from KL67's one-step comparison is **absent**. The norm integrates the original row and full pins, so no uniform estimate on assigned fields has been used.

Set $Y^0=Y$ on known links. For each free link use in $Y^0$ the product from its initial vertex back to its box root, then if needed along the known coarse edge, then to its final vertex. Equivalently first solve the whole $S$ with all its chosen closing faces equal to identity, then restore the given values on $S\setminus J$. No flatness of faces intersecting those restored links is assumed. Set $q_e=\sqrt\beta\log(Y_e(Y^0_e)^{-1})$ in the open principal ball on $J$, zero elsewhere. By the chord bound from §2 and the single-face tail, $q_e$, $F_p(Y^0)$ and $\sqrt\beta |1-Y_p^0|$ have $L^p$ norms at most $C\sqrt p\,h^2$ for $p\ge2$. Here $Y_p^0$ denotes a plaquette product. This follows by summing $O(h^2)$ scaled face chords and using angle at most $\pi/2$ times chord. The tail input holds, for example, under $\log\beta\le C_0 M V$ as in CP110, which we assume throughout, allowing the constants to depend on $C_0$.

There are a vector $b$ and symmetric matrix $B$ depending only on $W_J$ such that
$$
       c h^{-4} I\le B\le C I,\qquad
       \|S_e+b_e+(Bq)_e\|_2\le C h^2\rho .                           \tag{5}
$$
We give the transport and positivity details since a matrix bound before the color changes would not suffice.

* Expand $F(Y)$ as $F(Y^0)$ plus the signed incidence sum of the $q_e$ transported by short face paths in the **actual** row. The error per face in second norm is $O(h^4/\sqrt\beta)$. For example differentiate the product moving from $Y$ back to $Y^0$ with left velocities $-q_e/\sqrt\beta$. Replacing the final face factor by identity costs at most $C\sum_{e\in p}|q_e|\,|1-Y_p|$. The Taylor remainder costs $C\sum_{e\in p}|q_e|^2/\sqrt\beta$. Use fourth moments. The absolute row sums of $T$ are $O(L)$ by the first Green difference in KL67.
* To define $b$ apply $T$ to $F(Y^0)$ with known paths from the output to its root, across coarse axes in coordinate order, then to the input. To collapse the linear term to $B_0^Y q$, replace each appended short path by the ordinary direct coordinate path. Each replacement compares paths between the same endpoints, with $O(1)$ straight segments and total length $O(R)$ in a common lift. By W10 (W10.6) and the sorting argument of WA67 §2 their product difference has second norm $O(R/\sqrt\beta)$. For multiplication by $q_e$ or $F_p(Y^0)$ truncate the latter at $C_*h^2\sqrt L$, paying $O(R^{-12})$ in second norm on the complement by the preceding moment bounds and $h^4\le R$. Thus the summed replacement costs $O(h^2\rho)$, as does $L h^4/\sqrt\beta$. For the disjoint-face variant use known bypasses instead of coarse paths. In that case $O(R)$ individual bypasses cost $O(R/\sqrt\beta)$ together by the elementary face bound.
* By KL67 §3, now with twice its $K_R$ term, $B_0$ differs by at most $C/R$ in operator norm from the periodized **differenced** infinite stencil, which dominates $C_s^*C_s$ by its nonnegative Green multiplier. The coefficient bound is $C(1+|x|)^{-4}$, supported within $3R$ for $B_0$. Divide the entries of $B_0$ on that support by $w(x)=\prod_{i=1}^3(1-|x_i|/(16R))$. This changes row and column sums in absolute norm by $O(L/R)$. Thus the divided matrix, on vectors supported in $J$, has lower bound $c' h^{-4}I$ by (3) and the size condition. Its norm is bounded.
* In each translate of a cube of $16R$ vertices per side restrict the divided matrix to links of $J$ based in that cube. Bring colors to a common frame along known paths via box roots from a fixed cube corner as above, conjugate the matrix by these orthogonal maps, extend by zero and average with weight $(16R)^{-3}$ per translate. This defines $B$. Restriction and color rotation preserve the lower bound on the indicated support. Each link is covered $(16R)^3$ times. Each pair is covered $(16R)^3 w(x)$ times, so comparison of $Bq$ to $B_0^Y q$ costs just the path change already bounded, this time with bounded absolute row sums. The corner routes still have a bounded number of straight segments of total length $O(R)$ before any bypasses. This proves (5).

In $q$ coordinates let $f$ denote the conditional density relative to Lebesgue measure. Passing to $\nabla\log f$ in (5) costs at most $C h^2/\sqrt\beta$ per link in second norm. Indeed the exponential differential differs from the left frame by $O(|q_e|/\sqrt\beta)$ and $S_e$ has bounded fourth norm by conditional Jensen on the true six-face score. The log-Jacobian derivative has magnitude $2|\cot\theta-1/\theta|/\sqrt\beta$ at $\theta=|q_e|/\sqrt\beta$. On $\theta>\pi/2$ the probability is $O(e^{-c\beta/h^4})$. Conditional on all other links the density of $\theta$ is at most $C(1+\beta)^3\sin^2\theta$ by the microscopic density bound and the known center. Split at $\pi-\theta=e^{-c'\beta/h^4}$ for small $c'$ to integrate the square as in KL67 §4. Since $h^4\le c R/L$, one may here impose $R\le\beta^{1/6}$, as in the stated optimized choice. More generally the same estimate holds for $h^4\le cR/L$ and $R\le\beta$ by taking $c$ small enough so $\beta/h^4$ exceeds a sufficiently large constant times $\log(2\beta)$.

Compare $f$ to the Gaussian $Q_{W_J}$ of precision $B$ and mean $-B^{-1}b$. The square root vanishes at each chart boundary by the Haar factor, so the zero extension is admissible for Gaussian log-Sobolev as in KL67 §4. The expected divergence is at most
$$
 C h^4\,E|\nabla\log f+b+Bq|^2\le C|J| h^8\rho^2 .
$$
The reference has no $X$ dependence. Subtract the nonnegative divergence of the mixture given $W_J$ to obtain (1). All comparisons used the full $Y$ at the differentiation step and integrated over its actual law before applying any estimate on prefixes.

## 4. The cost of a common frame in four dimensions

There is a better version of (3) with a local flatness condition at the **centers**, used below. Keep the same tree and crossings in four dimensions on a time strip or throughout space-time. Inside a box containing a free internal link take all internal centers equal to identity. For a seam containing a free crossing require this for both boxes and give each crossing along that seam the same center. There is no condition on transport around a coarse square. Then
$$
                         \sum |v_e|^2\le C h^4\sum_p |P_p v|^2 .        \tag{6}
$$
For internal edges the proof of (3) saves one power. The faces used for direction $j$ all contain $j$ at the given starting $j$ coordinate. There are $O(h^3)$ target links per such slice and $O(h)$ faces per target, and a face can serve only its two orientations.

For a seam work in the open Cartesian rectangle of its two boxes, keeping only the internal faces and faces across that seam. A constant change of frame in one box makes all centers here identity. In these frames a crossing closes a loop $z$ of $O(1)$ straight segments and length $O(h)$ via the two trees and the known crossing. All other velocities on this loop vanish. For each color, ordinary scalar curl $C$ and vertex difference $D$ in the rectangle, let
$$
                    L_1=C^*C+DD^* .
$$
Then $D^*z=0$, $D^* L_1^{-1} z=0$ and
$$
       |\langle z,v\rangle|^2
         \le \langle z,L_1^{-1}z\rangle\,\|Cv\|^2,
       \qquad \langle z,L_1^{-1}z\rangle\le C' h.                    \tag{7}
$$
Here all inner products use counting measure. To check the inverse, write $D_j$ for the first difference on a path with $n_j$ vertices, $h\le n_j<4h$. In the $j$-edge block cancellation of mixed differences leaves the tensor sum of $D_jD_j^*$ and the three $D_i^*D_i$ in transverse coordinates. The first has sine eigenvalues $4\sin^2(\pi k/(2n_j))$, $1\le k<n_j$. The others have the same formula from zero through $n_i-1$ with eigenvectors the normalized cosines at half-integer sites. These identities follow by substitution at both ends. In particular $L_1$ is invertible. Applying $D^*$ to its equation and using $CD=0$ gives a harmonic vertex vector, which vanishes by zero sum. Now integrate by parts and use Cauchy for the first inequality.

For a single straight segment parallel to $j$, the transverse point mass has squared coefficients at most $C h^{-3}$. Bound each inverse eigenvalue by $C h^2/(1+|k_\perp|^2)$ and sum the longitudinal squared coefficients by Parseval to obtain its length as that factor. The remaining sum is at most $C h^{-1}\sum_{|k|\le 8h}(1+|k|^2)^{-1}=O(1)$ in three transverse dimensions by counting shells. Cauchy over the bounded number of segments proves (7). Summing over the $O(h^3)$ crossings and over pairs with bounded overlap proves (6). Using the area of a single filling for each loop in place of (7) would cost $h^5$.

The fourth power is necessary for this tree, even at identity. In one cube take the potential $\min(t,h-1-t)/h$ at last coordinate $t$ for side $h$, zero elsewhere. Start with its gradient, then zero out the last-axis tree edges. All other tree and corner crossing velocities already vanish. The deleted squared norm is $O(1/h)$, so the curl squared norm is $O(1/h)$ by bounded incidence. A spatial seam carries squared norm at least $c h^3$. This tests the coordinate inequality. It is not a lower on the cost for a gauge-invariant mark.

## 5. A sparse record with ordinary conditional weights

Use [AC116 §§2–3](affine116.md)'s dominating action and weighted Neumann estimate, [SF117 §§3–4](seam117.md)'s local flag construction and [TW123 §§4–5](tube123.md)'s stationary passage. The following uses **exact coarse products**, including the temporal ones. For a prescribed $a>0$ let $\beta$ be large,
$$
  2\le h\le c_a(\beta/\log(2\beta))^{1/8},\qquad
  t=K_a\sqrt{\log(2\beta)/\beta},\qquad \delta=C_1 h^2 t .             \tag{8}
$$
This $h$ is separate from §1. Use at least three boxes per periodic direction. On any contiguous strip of $w\ge 8h$ vertex layers strictly inside an arc take Cartesian boxes of sides in $[h,2h)$ and use §2's four-dimensional tree and corner crossings. Include all spatial links of those layers and time links internal to the strip. At fixed forest, set its edges to identity by vertex changes fixing all box roots. Invariant marks are unchanged. On the strip the forest is independent Haar given the antipodes and all data below in the rooted frame, by nonroot rotations. It need not be reported. Its corner crossings in this frame are the straight coarse edge products. Internal links have reference center identity and every crossing has the center of the corresponding known corner crossing.

The record $B$ consists of these coarse products, flags and exceptional links in the fixed frames, as follows.

1. Flag every nonfixed link outside the angular $\delta$ cap of its center. Pin these values. Pin all internal links of a box with a failed internal link and all crossings incident to any such box. Pin every crossing in a seam with a failed crossing. Thus any free internal edge or seam has the ordinary centers needed for (6). The other newly pinned values are now constants.
2. On every internal face use the tangent ball charts and dominating action $\Phi$ of AC116 (3), with its cutoff radius $C_*[t+\delta^2]$, treating the first pins as constants. Given the field, independently accept the face with probability $\exp[-\beta(\Phi-|1-U_p|^2/2)]$. Record the outcome. Pin all free arguments of a rejected face. These final pins retain their original centers in the affine expansion.

There are $O(Vw/h^4)$ ordinary recorded products. The expected number of exceptional pins and the discrete flag entropy are each $O_a(Vw\beta^{-a})$. In fact a deviation from a center is bounded by $C h^2$ times the largest local face chord by §2. With $C_1$ large, any cap failure requires some chord exceeding $t$. A face with chord at most $t$ has affine part at most $t+C\delta^2$ and hence is accepted certainly. CP110 (2) on the original, unconditioned law and a union over $O(h^4)$ faces per box pair give any fixed inverse power by taking $K_a$ large. Each event fixes polynomially many links in $h$. Binary entropy and subadditivity suffice for the flag count. The **positions and values** remain in the posterior, however small this average count. The ordinary count measures quaternions, not bits.

Conditional on $B$ the remaining domains are products of balls. Success of a cap test is exactly the ball constraint. Failed coordinates are fixed. All rejection factors are scalar after the last pins, while accepted factors replace the face action by $\Phi$. This gives a uniform conditional estimate without assuming a simultaneous good event. On free directions the negative log density $U$, with exterior end layers held fixed in their caps, obeys
$$
                    c\beta h^{-4}I\le U''\le C\beta I.                \tag{9}
$$
Indeed AC116 §2 keeps at least half the squared differential at the centers per accepted face, with error $C(t+\delta^2)$ per incident coordinate before multiplying by $\beta$. A rejected face has zero free variation. Extend free variations by zero over all additional pins and apply (6). The arbitrary centers at first pins outside ordinary boxes do not enter any flat rectangle required in (7). The negative log Haar Jacobian costs $O(1)$ per block. First choose the action constants as in AC116, then $c_a$ small so $h^4(t+\delta^2)$ is small. All off-diagonal blocks still couple only links in a common face. The statement also holds with arbitrary further fixed coordinates, using the retained charts. This last restriction is on the conditional density with its recorded pins, without re-running the selection.

### Integrate the record before using the sign

Take one such strip in each open arc, disjoint from the targets by at least two steps, and let $B$ include both records. Then, for almost every record, the conditional joint two-row density relative to its two conditional marginals has log bounded in absolute value by
$$
                       d=C\beta h^4 V e^{-cw/h^2}.                     \tag{10}
$$
To see this, hold the two end spatial layers of each strip fixed in their balls. The weighted Neumann bound of AC116 §3 uses weights $e^{\gamma j}$ on initial times $j$, now $\gamma=c_2/h^2$. The symmetric error is at most $C\beta(\cosh\gamma-1)$ per row by bounded incidence, absorbed in (9). Vary each end by a line segment between two admissible values. The mixed derivative of the integrated log weight is the covariance of the boundary derivatives, since no face touches both ends. Their free gradients have length $\le C\beta\sqrt V$ and are supported within one step of opposite ends. Thus each mixed log difference is bounded by the right side of (10), with constants adjusted. Domains do not move along these segments. The selected cap and face failures were pinned, including any end failures. The two strips disconnect the remaining two exteriors except for these integrated kernels. Fix reference end values, absorb the one-ended factors into the corresponding exterior laws and normalize. The joint law differs from that product by a factor between $e^{-C d}$ and $e^{C d}$, hence likewise relative to its own marginal product. Absorb the constants into $d$. Passing to the two rows and adding the independent flip preserves this bound by averaging.

For **any** exact prefix $z$ of $Y$ and next link $U_i$ put
$$
  H_B(du)=P(U_i\in du\mid B,z),\quad
  f^*_i=\int H_B\,dP(B\mid x,z),\qquad h_i=\int H_B\,dP(B\mid z).
$$
These statements hold almost surely at the prescribed pins. Continuous target-density versions can also be taken at every $x,z$ by the strictly positive finite integrals, since no target link belongs to the record. The second is the actual unpinned forecast. For the true remote-pinned $f_i$, (10) yields $e^{-2d}f_i^*\le f_i\le e^{2d}f_i^*$ since the prefix normalizer has the same two-sided control. In particular for $d\le1$,
$$
 \left| E_A[1\wedge\textstyle\sum_{i\in J}v_i]-
 E_A[1\wedge\textstyle\sum_{i\in J}D(f_i^*,h_i)]\right|\le C |J| d        \tag{11}
$$
for any fixed list of gates in any given order. This follows from the bounded first derivatives of the triangular integrand and the Lipschitz clipping. The outer histories are unchanged. Formula (11) makes no claim that a conditional cost with $B$ shown is itself small enough to replace the true one. The remaining signed difference is precisely the integral of $H_B$ against the **difference** of the two posterior measures.

At $M/m\to A_*>0$, $s/m\to D_*\in(0,\infty)$ with polynomially bounded $\beta\to\infty$, take $h$ of order $\min((\beta/\log(2\beta))^{1/8},m^{1/5})$ with a small constant, $w=\lceil C' h^2\log m\rceil$. Then $w=o(m)$ and $Nd=o(1)$ by increasing $C'$. Both strips together need $O(V\log m/h^2)$ coarse products and the stated exceptional data. This can still exceed a whole row for logarithmic running. At the same resolution, SF117 uses noisy spatial seam means on many more temporal groups. Its observations and precisions are different. Here neither a Brownian display nor an unpriced loss of the coarse temporal products is used.

### Projection on both arcs

Equations (8)–(11) also apply to [NP137 §1](project137.md)'s **projected** law $P_*$ with density $(P_0 R_{\rm tr}^{M/2})(x,y)^2/Z_0$, using its own forecasts and expectation in (11). Place both strips strictly inside $[-M/4,M/4]$ on opposite sides of $Y$, for instance centered at $\pm M/8$ when $w=o(M)$. Put both projection seams in the complementary open half, one on each side of $X$. Apply [NP137 (3)](project137.md) once to the **entire** central record including cap and acceptance coins, which can be appended independently before forming the flags. For any preselection local failure event $E$ this gives
$$
                    P_*(E)\le\sqrt{8 Q(E)}
$$
where $Q$ is ordinary. Choose the original tail exponent larger than twice the required exponent including the polynomial losses and flag entropy. This proves the same counts. It would not justify an estimate after arbitrarily unlikely prefixes.

Conditional on the seam labels, the two interior strip specifications used for (9) and the mixed log oscillation are unchanged. Both labels occur entirely in the **same exterior component** as $X$. More explicitly the joint weight given the record can be written with an exterior factor for $Y$, a second for $X$ and the two labels, and two integrated strip factors between the end variables. The mixed log bound separates each strip into two positive one-end factors times $e^{O(d)}$ uniformly. Include the one-end factors in the respective exteriors. The sum over both labels with the original nonnegative weights belongs wholly in the second factor. Normalize only after the sum. This proves (10) for the projected marginal and gives (11) by the same change of conditional normalization. The strip estimates require no posterior independence of the labels. In particular one cannot evaluate $P_*(B\mid x,z)$ by merely reweighting ordinary interior draws with a formula valid after integrating the interiors. A direct conditional draw uses both seam labels with the exact joint action. Uniformly proposing the two labels and free Haar links, then accepting by the face weights, still costs at most $e^{12\beta MV}$ trials in mean before any flag conditioning. Each seam flip changes only arguments of local factors, leaving the cost range intact. At $Y$ the six-face description is unchanged and its one-row tail is at most eight times the ordinary one.

## 6. A shorter physical wait for the whole stationary record

Use the ordinary infinite-time stationary cylinder at finite spatial size with the true Perron law. Partition the whole cylinder as in §5, including crossings in time. Write $\mathcal B$ for its whole record, retaining the exact exceptions. The expected number of recorded quaternions in $l$ time layers is $O_a(V(l+h)/h^4+Vl\beta^{-a})$, counting coarse products at their starting roots. Use equal length $h$ in time. Averaging also over the offset of this grid gives $O_a(V(h^{-4}+\beta^{-a}))$ per layer. Keep the offset in the record. The tail bound used in §5 passes from long circles at fixed side and coupling since it involves only finitely many plaquettes per test.

Let $P$ denote the Markov form of $R_{\rm tr}$ on the stationary row by conjugation with the Perron vector. For a row function put $J_0 f=E[f(X_0)\mid\mathcal B]$. On gauge-invariant row functions, as quadratic forms, for $t=\lceil h^2\rceil$, $d_0=4t+2$,
$$
 \boxed{\quad 0\le I-J_0^*J_0\le C(I-P^{2d_0}),\qquad
 0\le P^{2u}-P^u J_0^*J_0 P^u\le C(h^2/u)I\quad(u\ge1).\quad}         \tag{12}
$$
In particular the loss in squared norm from forecasting any state of physical energy $-m\log P\le E_*$ by this record is at most $C h^2 E_*/m$ times its squared norm. Even unbounded states with vanishing overlap against fixed probes are included. The second estimate in (12) applies without a band restriction.

**Conditional variance.** For a gauge-invariant cylinder mark $g$ with raw gradient energy $\mathcal D(g)=E\sum_e|\nabla_e g|^2$,
$$
           E\operatorname{Var}(g\mid\mathcal B)
                    \le C(h^4/\beta)\mathcal D(g).                    \tag{13}
$$
First take smooth cylinder functions. Condition additionally on all remaining links outside a finite band around the support in tree coordinates. In these coordinates the tree variables integrate out by gauge invariance. The conditional law on the band is exactly the product-ball law of §5 with the extra frozen coordinates. For example one may take the band to be a union of entire block layers, keeping all crossing tests touching the ends. Conditional on the already known flags, every cap-success constraint is on one coordinate and every accepted face gives a local smooth factor. This also follows by conditioning successively on exterior fields and using the independent local acceptance coins. The identity applies to the two-sided infinite law by finite disintegration since only adjacent interactions vary on a finite set. The inverse-Hessian estimate of TW123 §4 and (9) give (13) at fixed exterior, after averaging the conditional energy. Derivatives in unfrozen links in the tree frame are original link derivatives up to isometries and the bounded chart differential. The gradient sum on all original links is an upper.

For passage to the whole record, vary the two still unobserved adjacent end layers in their product balls. The weighted estimate in TW123 §4 with exponent $c/h^2$ gives an oscillation at most $C h^4\sqrt V\sup|\nabla g|\,e^{-cT/h^2}$ at distance $T$ from the support. Indeed the boundary gradients are bounded by $C\beta\sqrt V$ one step from the ends and (9) supplies inverse bound $C h^4/\beta$. This tends to zero at each fixed side and cutoff. Total variance and smooth approximation prove (13). No tail triviality of an unspecified infinite conditional field is assumed.

**Gain from the loss of the representative.** A direct use of (13) at one step would cost $h^4$ in place of $h^2$ in the last part of (12). Use the auxiliary Wilson redraw $K$ of [MB122 (5b)](match122.md) and [GW122 (2)](gradient122.md). For the second-kind Chebyshev polynomials put
$$
 b_l(x)=x U_{l-1}(x)/l,\quad p(x)=b_{2t}(x)^2.
$$
For $x=\cos\theta\in[0,1]$, $b_{2t}=b_t\cos(t\theta)$, $|b_t|\le1$. Consequently $0\le p\le\cos^2(t\theta)$ and
$$
 (1-x^2)(p(x)/x)^2\le t^{-2}\sin^2(t\theta)
                         \le t^{-2}(1-p(x)^2).                       \tag{14}
$$
Indeed $p/x=(b_t/x)b_t\cos^2(t\theta)$, using the polynomial extension at zero. The last factor measuring the loss is important.

Regard $f=f(X_0)$ as a raw field function. For $g=p(K)f$, apply GW122 (2) to $(p/x)(K)f$ and integrate, obtaining
$$
 \mathcal D(g)\le C(1+\beta)t^{-2}(\|f\|^2-\|g\|^2),\qquad
 \|f-g\|^2\le\|f\|^2-\|g\|^2 .
$$
The second inequality uses $0\le p\le1$. Since $p(1)=1$, degree at most $4t$, locality gives $E[g\mid X_{d_0}]=(P^{d_0}f)(X_{d_0})$. In fact each redraw preserves pairing against any function on that distant row. Conditional on the auxiliaries the unredrawn links there and a fresh draw on the current support have the original joint law by independence on disjoint link sets. The support grows by at most one layer per step. Truncation extends the assertions to arbitrary square-integrable $f$. Thus $\|g\|^2\ge\|P^{d_0}f\|^2$. Apply (13) to $g$ and bound the squared projection error of $f$ by twice each of the two errors. This proves the first half of (12). The second follows by inserting $P^u$ on both sides and maximizing $x^{2u}(1-x^{2d_0})\le d_0/u$.

**Physical test.** For any centered neutral vector $f$, including the Markov image of [GA30](activation30.md)'s translated product or difference, put $f_j=P^j f$ with any prior wait $j\ge0$. For $u/m\to A_0>0$, $h^2=o(m)$,
$$
 \|P^u f_j\|^2=\|J_0 P^u f_j\|^2+O(h^2/u)\|f_j\|^2 .                 \tag{15}
$$
A uniform upper $q\|f_j\|^2$, $q<1$, on the record term for **all** centered neutral row functions at those cutoffs would thus give physical lower edge at least $-\log(q)/(2A_0)$ in the limit on the corresponding stationary sectors, for $0<q<1$. The error is relative to the waited norm. No trace bound follows by summing the operator error over an uncontrolled multiplicity. In particular this is not a proof of the GA30 log-heat hypothesis or a passage from a chosen finite-side cylinder to an arbitrary MP112 phase. For that phase use (11) on the specified circle and CB136 with [SP136](slope136.md) instead. Meeting FP136 (2) on its inputs gives the rate $1/(8D_*)$ after arbitrary waits, taking space first at each cutoff. Neither smallness has been obtained.

## 7. Replicas, falsifiers and the next estimate

* In (11) take a fresh $B$ given the **same** $(x,z)$ on each draw for the first mean, then a fresh completion given $(B,z)$ without $x$. For the second mean take $B$ given $z$ only and complete likewise. A product of two signed differences uses two independent pairs of these experiments, hence four records and four completions. One record for both factors includes its conditional variance. An initial conditional ordinary circle with random flip at fixed displayed $x,z$ uses weights proportional to the eight ordinary prefix integrals at the corresponding unflipped pins. Independent completions require independent sign draws from that posterior. Equations (10)–(11) apply to the product of the **integrated** means at their true outer history.
* Since the strips avoid $Y$ and its neighbors, $H_B$ and both mixtures retain the normalized six-face law after conditioning on the other links. Thus [LC135 §§2–4](local135.md)'s $O(\ell^3)$ local moments at $\ell=12\log(2Nm)$ apply to the remaining triangular gates. The omitted cap cost under the first mixture is controlled by its marginal given $z$, which equals $h_i$ on averaging $x$ there. The integrated mean absolute estimation error per gate with $r$ independent draws per mean is $O(\ell^{9/4}/\sqrt r)$ for the plug-in discriminator. Its nonlinear value is not itself an unbiased product. For example $r\gg N^2\ell^{9/2}$ makes the total mean estimation error vanish. A raw conditional field draw with fixed links by Haar rejection can take up to $e^{12\beta MV}$ trials in mean. At fixed recorded pins and flag pattern $\sigma$ add a factor $1/p_\sigma$, where $p_\sigma$ is the preselection conditional probability of these flags at exactly those continuous pins, including $z$. Indeed generate the ordinary pinned field in the rooted frame, then test the exact flags with their coins. There is no useful uniform lower on $p_\sigma$ here. For (15), squaring a record prediction means two independent conditional fields at the **same** record, the opposite sampling requirement from squaring a posterior average over records. Each $P^u$ can be evaluated with an independent stationary Markov continuation at the given row. This is an identity of expectations, without a finite cost claim for infinite-record access.
* For a normalized neutral eigenstate of eigenvalue $e^{-E_m/m}$ with $E_m\to0$, the record term in (15) relative to $\|f_j\|^2$ tends to one uniformly in $j$. The record cannot silently omit a slow level. An independent binary factor of this kind absent from $\mathcal B$ would make the left side of the first inequality in (12) one on that sign while its upper tends to zero. Such a factor violates the Wilson redraw and gradient argument and would have to be included and priced. A copied sign in the record would defeat the proposed contraction. Likewise (1) alone is blind to an additional coordinate charged outside the suffix.
* The zero-mode-deleted free scalar at $s/m\to D_*$ has first energy $m\operatorname{arcosh}(1+2\sin^2(\pi/s))\to2\pi/D_*$. Thus a single fixed box can exhibit physical contraction even in this massless control. Any bound of the type (15) on all growing physical sizes with one $q<1$ and vanishing error fails, also with a parity restriction retaining the second excitation. At $10M\le\eta s$ the first or second excitation already defeats the CB136 neutral heat conclusion. A massive scalar with mass $\mu>0$ has limiting squared contraction at most $e^{-2\mu A_0}$ on the centered sector and can pass at large fixed period. These spectral checks do not assert the Wilson conditional geometry for Gaussian fields.

**Decision.** At the FP136 prefix bound the signed integral against $P(B\mid x,z)-P(B\mid z)$ in (11), including the exceptional data. Sum only after this integration. The two sufficient alternatives in [NP137 (6)](project137.md) remain valid using these integrated forecasts in the retained gates, with $1/1700$ for $A$ at $10M\le\eta s$, or $1/48$ for $P_*$ at $M\le\eta s$. Their margins absorb (11) and the local projection errors. Equation (1) handles late finite groups but its bound on the entire suffix still scales as $Vh^8\rho^2$. Equation (15) offers an alternative stationary test which needs no volume prefactor. The shared coarse record itself can carry the slowest neutral signal. Establishing its contraction, a total interacting match and the physical gap remains open.

## 8. Sources and finite tests

Continued [the Alpöge reading record](reading-alpoge.md). Levent Alpöge's [outline](https://alpo.ge/remark.pdf), p. 1, p. 3 footnote 4 and p. 4 items 8–10, 12, 14–16, proposes square-root-length iterated theta lifts for multiplicity and treats a common Bessel period, level and norm costs, divisibility and additional averaging separately. The qualification in footnote 4 matters. In the [November mirror][nov], Formalism/ThetaLiftIndependence/Statement.lean lines 10–45 defines weighted kernel composition and a denominator product. Under Development/AbelianVarietyTheory/Proofs, TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41 uses the tower and three rung conditions to reach its last even level. DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 82–149 keeps both normalization factors and the two decay hypotheses before exchanging sums. Here two passages through the same data retain their conditional normalizers in (11). The square-root length in (14) is tied to the **loss** of the polynomial representative. There is no theta lift or arithmetic multiplicity theorem for this transfer being assumed.

Separately consulted the December Alpöge–Anonymous–Claude [source inventory](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and Andrew Sutherland's [project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), target table and ExtendedRiemannHypothesisProvedB. In the [December mirror][dec], M40988.lean 12–30 defines the integral and two comparisons. M29208.lean 16–40 distinguishes nonnegative shares and their normalization from the displaced finite sum. M71675.lean 30–48 keeps a separate weighted estimate with the approximation. M62381.lean 21–60 uses the square-scale input, a strict exponent margin and ceiling of a square root. The separate losses here are the likelihood displacement (10), the actual posterior contrast (11) and multiplicity of the remaining gates. The exponent margin is missing for their total. Selected readings only, no archive comparison or Lean replay.

Compare Fan Chung and Shing-Tung Yau, [§5](https://www.math.ucdavis.edu/~saito/data/discr-harm-anal/chung-yau-disc-green.pdf#page=12), on Green functions of Cartesian products. The mixed one-form boundary conditions and the transverse point cost are derived in §4. For the inverse-Hessian method compare Eric Carlen, Dario Cordero-Erausquin and Elliott Lieb, [§§1–2](https://arxiv.org/pdf/1106.0709). The product-ball and weighted estimates here read AC116 and TW123. Searches of main code and open PRs for Wilson conditional Fisher, terminal links and conditional Gaussian returned no additional input. Code results were marked incomplete. The active-branch comparisons are KL67, SF117, TW123, GW122, UR136 and the listed dependencies.

[Finite tests](period137.py) check tree and seam completion including removal of the crossing anchor, assemble the open one-form operator from oriented faces and independently invert a closed loop using sine and cosine modes, and test the polynomial inequality and independent posterior products with rational arithmetic. These are proof diagnostics. They make no sampling, physical or independent-verification claim.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P
