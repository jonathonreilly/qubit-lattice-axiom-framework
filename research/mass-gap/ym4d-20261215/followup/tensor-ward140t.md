# RW140. Summing the nonlinear Wilson frame errors as random tests

21 December 2026 UTC. Further same-family working derivation after [HG140](tensor140t.md) and [FH140](tensor-extra140t.md). This step needs separate review, especially (6)–(8) below. It does not enter the two earlier proofs. It uses their notation, normalization and finite ordinary local inputs, including [W10.6](ward10.md) in second norm. No physical identification or phase assumption.

## 1. Proposed strengthening

With $h$ sufficiently large dyadic, $L=\log(2h)$, take
$$
             65536 h\le\min(s,M),\qquad \beta\ge h^5 L^8 .
$$
Then for the projected and ordinary antipodes of HG140,
$$
 \boxed{\qquad
 I(X;Y)\le C_*[V h^{-3} L^3+\log(2+\beta)] .
 \qquad}                                                            \tag{1}
$$
In particular take a sufficiently small constant times $\min(s,M,(\beta/\log^8(2\beta))^{1/5})$, rounded down dyadically. This gives a coupling-limited power $3/5$ on the information per site with the logarithmic factor $\log^{39/5}(2\beta)$ plus the separate winding allowance. It also bounds the two lower quantities in HG140 (1). To prove this it suffices to extend FH140 (2) and (6) to the present range, and to replace the first estimate in HG140 (4) by
$$
                  E_Q\|\mathcal S+G_*\|^2\le C_* Vh^{-4} L^2 .        \tag{2}
$$
Indeed FH140 §§3–4 then cost $O(V(h^2L^3/\beta+h^{-15}))$ outside the $hL$ multiple of (2). All Jacobian arguments required only $\beta/h^4\gg\log(2+\beta)$. Here $\mathcal S$ is the full scaled left score of the row given the antipode, and $G_*$ uses HG140's actual faces, **before** affine replacement.

## 2. Finite fourth moments at this scale

We give the modifications to FH140 §2. All $O(h)$ lengths below have fixed constants and the patches fit in a common lift. Use ordinary elementary subgaussian face tails throughout. A loop made of straight segments whose sum of square roots of lengths is $O(\sqrt a)$ can be sorted at second norm cost $C_*a/\sqrt\beta$ by W10.6, and has a subgaussian chord at scale $C_*a^2/\sqrt\beta$ by elementary filling. Hence its fourth norm is at most
$$
                  C_*a^{3/2}L^{1/4}/\sqrt\beta .                   \tag{3}
$$
Truncate at $C_* a^2\sqrt L/\sqrt\beta$ and use the second moment and integrated subgaussian tail. The same bound with $L^{3/4}$ holds for the product with a single scaled face by first truncating the latter at $C_*\sqrt L$. The omitted tail is controlled by the crude filling moments and Hölder, with any fixed polynomial saving in $h$.

Use random shifted dyadic paths as in [WA67 §2](ward67.md) on **all four axes**, without folding in time. Choose a box of side a fixed dyadic multiple of $h$ containing the support and its collar, shifted by uniform independent integer offsets over a quarter of that side in each coordinate. Move from the lower corner to children in increasing coordinate order. Bring all colors to this one root. At a link $e$, write $a_e$ for the side of the least common cell of its ends. The comparison to a direct step has the segment bound in (3) by cancellation of prefixes, and
$$
 \Pr(a_e\ge a)\le C_*/a,\quad E_{\rm grid}a_e^{3/2}\le C_*\sqrt h .
$$
The grid is auxiliary, with all bounds in expectation over the same Wilson field. Different placements have different root colors. Scalar estimates in one common frame can be compared to a desired root by a common rotation, taking the three component norms first. Changing paths for a given test is allowed for paths with bounded sum of square roots $O(\sqrt h)$, since the change times a scaled face costs $C_*h^{3/2}L^{3/4}/\sqrt\beta\le C_*/h$ by (3). This suffices for all applications below. We do not need the assertion for arbitrary paths of length $O(h)$ in this larger coupling range.

In the decomposition $w=dv+d^*b+\psi*w$ of FH140 §2 with deterministic $w$, the local $d^*F$ and $dF$ errors against the true score and zero have fourth norms averaged over this grid at most $C_* \sqrt h L^{3/4}/\sqrt\beta$ per cell by (3) and the cube calculation. The error after summation is at most $C_* h^{-1}\|w\|_1$. On the shell compare with coordinate paths using (3) at scale $h$ and retain the same FH140 (5) proof. The shell term is therefore still at most $C_* h^{-1}\|w\|_1$ in fourth norm.

For the vector-field calculation FH140 (3)–(4) use $C_*h^3 L^{1/2}\|v\|_2^2/\beta$ in place of $C_*h^2\|v\|_2^2/\beta$ by (3), with no averaging needed. Improve the derivative of the frames as follows. On a straight segment of length $l\le C_* h$ the sum of $|v_b|$ is at most
$$
                          C_*\sqrt l\,\|w\|_2 .
$$
Indeed the kernel $(1+|x|)^{-3}$ in four dimensions convolved with itself is at most $C_*(1+|x|)^{-2}$. Split at half the separation about either endpoint and then into outer dyadic annuli. Summing this latter bound over two points on the line segment gives $O(l)$, hence the estimate by Cauchy on the input. Summing over the straight segments of a path costs $O(\sqrt h)$. Thus the last term in FH140 (4) can be replaced by
$$
          C_* h^{3/2}\|w\|_1\|w\|_2/\sqrt\beta
             \le C_* h^{-1}\|w\|_1\|w\|_2 .
$$
All remaining terms are bounded by $C_*(\|w\|_2+h^{-1}\|w\|_1)^2$. This proves FH140 (2) for the indicated paths.

For FH140 (6), when sorting one rectangular side past the other, move one step through the entire other side before moving the next. Every intermediate monotone path has a bounded number of straight segments. In the telescoping product for the rectangle the product of all earlier face ratios is exactly the original path times the inverse of that intermediate path. Its chord therefore obeys (3) at $a=O(h)$. After subtracting the sum of imaginary linear terms, the fourth norm error is at most
$$
                  C_* n(1+h^{3/2}L^{3/4})/\beta
                       \le C_*\sqrt{n/\beta}
$$
for area $n\le C_* h^2$. Here the real part of one face costs $O(1/\beta)$, and for each product of a previous chord with the new face deviation use the truncated version of (3). The comparison paths of the individual terms have bounded segment count. This finishes the extension. In the remaining proof the rougher (3) will already suffice for the random tests.

## 3. A random coefficient calculation on the full torus

For a single output and one scalar component consider a random sum of scaled imaginary plaquettes, on a four-dimensional patch of size $O(h)$. Its coefficients are as follows.

* A term can be the difference of the same face transported to the output along two paths, paired with a fixed unit test color there.
* A term can instead be the cross product of two transported scaled faces divided by $\sqrt\beta$, paired with a fixed unit test color.

All these paths have length $O(h)$, bounded edge multiplicity and $O(L)$ straight segments. Assume the support and these paths lie within maximum distance $1536h$ of $o$ in a common lift, as for the application. They are fixed independently of the field. For each difference assume its comparison loop has sum of square roots of residual segment lengths at most $C_*\sqrt{a_i}$ after canceling any common path portions, $1\le a_i\le C_* h$. For a cross product put $a_i=1$. Let $i$ include placements of terms with the same plaquette and write $x_i$ for the base of the face tested linearly, treating the other factor of a cross product as part of its coefficient. Write $r_i=1+|x_i-o|$ about the output base $o$. Assume the deterministic scalar coefficients are bounded in modulus by $t_i$ with
$$
 \sum_{i:x_i=x} t_i\le C_*(1+|x-o|)^{-3},\qquad
 \sum_i t_i a_i^{3/2}\le C_* h^{3/2}L,\qquad
 B_2=\sum_x\Big(\sum_{i:x_i=x}t_i a_i\Big)^2 .
                                                                    \tag{4}
$$
When placements are averaged, we apply this calculation to individual placements or average the coefficient vectors before squaring using Cauchy as specified below. For a sum $Z$ of this kind the bound is
$$
                 \|Z\|_2\le C_*\big(\sqrt{B_2/\beta}+
                             \sqrt h\,L^3/\sqrt\beta\big).            \tag{5}
$$
In particular the second term is at most $C_* h^{-2}$ on the stated range.

**The decomposition.** Use a fresh shifted dyadic frame as in §2 for the entire patch including all paths and a convolution collar. For example use side $8192h$ with the lower corner in each axis shifted uniformly among $2048h$ consecutive sites centered at $o_i-4096h$. The patch then stays embedded, including every prefix used in (8). Write $G_x$ for its products, $F$ for the faces in that frame, and $w$ for the corresponding **random** coefficient array so $Z=\langle w,F\rangle$. This is a pointwise equality for every grid. For a path $P$ from $o$ to $x$, the coefficient transporting a fixed color $\xi$ into the frame at $x$ in this pairing is $\operatorname{Ad}_{G_x P^{-1}}\xi$. In the cross product case it is a signed rotation of a cross product with the second scaled face divided by $\sqrt\beta$. The following norms are uniform in this fresh grid,
$$
 \sum_x\|w_x\|_2^2\le C_* B_2/\beta,\qquad
 \sum_x\|w_x\|_4\le C_* h^{3/2}L^{5/4}/\sqrt\beta=:A .
$$
Use W10.6, (3) and the elementary face moments. Finite face and color multiplicities enter the constants.

Use $v=d^*(g*w), b=d(g*w)$ as in §2. For the shell term pair $w$ with the convolution of $F$ with the reflected $\psi$. The shell estimate in §2, with a point source, bounds the latter by $C_*/h$ in fourth norm **for each fixed fresh frame**, by comparison to coordinate paths. Thus its second norm contribution is at most $C_*A/h$. The coefficient lists of $v,b$ have fourth norms with sum at most $C_* h A$ and sum of squares at most $C_* A^2$, by the first-difference kernel bounds. More precisely the pointwise majorants are the convolution of $C_*(1+|x|)^{-3}$ on its support with the entrywise bounds $C_*\sum_{i:x_i=x}t_i a_i^{3/2} L^{1/4}/\sqrt\beta$, independent of the fresh grid. For the error replacing $dF$ by zero and $d^* F$ by minus the rotated full score, use Hölder and the average fourth norms in §2 against those deterministic majorants. This costs at most
$$
                  C_* h^{3/2} L^{3/4} A/\sqrt\beta
                   \le C_* \sqrt h\, L^3/\sqrt\beta .
$$
This estimate is for the second norm averaged over grids, which suffices by the pointwise equality for $Z$.

**The score term.** Let $\mathcal V$ be the product-sphere vector field with left generators $(\operatorname{Ad}_{G_x}^{-1}v_e)/\sqrt\beta$. In the next bounds $v$ is random throughout. With $\ell$ the full log density, the weighted divergence identity of [WA67 §1](ward67.md) gives
$$
 E|\mathcal V\ell|^2
 \le 2E|\operatorname{div}\mathcal V|^2+
 2 E\{\|\nabla\mathcal V\|_{\rm HS}^2
       +2|\mathcal V|^2-\nabla^2\ell(\mathcal V,\mathcal V)\}.        \tag{6}
$$
It follows by integrating the weighted divergence twice, bounding the trace of the squared covariant derivative by its squared Hilbert–Schmidt norm, and using $\operatorname{Ric}=2I$ on each unit sphere. This avoids differentiating the test twice.

The frozen Hessian bound used for FH140 (4), now **in first norm** with Hölder on all random coefficients, gives
$$
 E[-\nabla^2\ell(\mathcal V,\mathcal V)]
 \le C_*\left[
    B_2/\beta+(h^3L^{1/2}/\beta+\beta^{-1/2})A^2\right] .
$$
Indeed $E\|dv\|^2\le C_*E\|w\|^2$ by the bounded multiplier, and the incident frame errors have fourth norm $O(h^{3/2}L^{1/4}/\sqrt\beta)$. The geodesics with frozen left generators on the spheres give exactly this Hessian. The second term on the right is $O(hL^6/\beta)$.

For a single coefficient stripped of its scalar weight, the norm of its array of first derivatives with respect to **all raw links** is bounded deterministically by $C_*\sqrt h$. This uses bounded path multiplicity and length, smooth rotations, and in the cross product case the second scaled face is divided by $\sqrt\beta$. Thus by (4) and the convolution estimate in §2, the derivative array of $v_e$ is bounded in norm by $C_*\sqrt h(1+|x-o|)^{-2}$ at a tail $x$. Summing squares on a four-dimensional ball costs $O(hL)$. Derivatives of $G_x$ have norm $O(\sqrt h)$, and the connection terms of the left trivialization cost a constant times the vector norm. Hence
$$
      E(\|\nabla\mathcal V\|_{\rm HS}^2+|\mathcal V|^2)
        \le C_*(hL+h A^2)/\beta .                                   \tag{7}
$$

**The ordinary divergence.** The path to $x$ from the fresh lower corner is increasing and excludes the outgoing edge at $x$. The left-invariant frame has zero Haar divergence. Consequently the only derivative in $\operatorname{div}\mathcal V$ is of $v_e$ at its own link, traced in the transported color basis. The convolution coefficients forming $v$ are scalar in color. In this trace the derivative of each placement coefficient in $w$ costs in second norm at most $C_*h^2/\sqrt\beta$ per occurrence of the differentiated link. Here is the cancellation.

For a transported color term, differentiation of $\operatorname{Ad}_{G_x P^{-1}}\xi$ at a path occurrence inserts an infinitesimal rotation of its **final vector**, up to sign. If the varied edge has tail $y$, vary it by $\operatorname{Ad}_{G_y}^{-1}e_b$ for a color basis element $e_b$. The inserted axis at the output is $\operatorname{Ad}_{H G_y^{-1}}e_b$, where $H$ is the prefix reaching that tail, including the inverse step in case of a reverse occurrence. This follows directly by differentiating the product or the inverse. With that axis replaced by $e_b$ the dot with $e_b$ vanishes by the cross product. The replacement costs at most a constant times the chord of $H G_y^{-1}$. In fresh coordinates this is a path product of $O(h)$ links each with second norm of its deviation at most $C_*h/\sqrt\beta$ by W10.6. This proves the cost. For a cross product, derivatives of rotations multiplying the second face have an extra factor of its unscaled imaginary part, of second norm $O(1/\sqrt\beta)$. When differentiating that imaginary part, transport both colors to the fresh frame at the first face. Replacing the varied axis by $e_b$ there again costs a prefix comparison of length $O(h)$. The final plaquette in its derivative can be replaced by identity with error $O(1/\sqrt\beta)$ in second norm. The main term is then the cross product of $\pm e_b$ with the transported fixed test, whose dot with $e_b$ vanishes. Equivalently express the coefficient as the imaginary part of a second plaquette transported from its base to the fresh root crossed with the fixed test transported there. Path derivatives in this expression have the same extra unscaled face factor.

Over all edges along any one of the paths for a coefficient, the sum of absolute values of the first-difference kernel from that coefficient site is at most $C_*L$ whenever the path is a concatenation of $O(L)$ straight segments. We impose this condition for (5), as holds in the application. It follows by summability on a straight line, including constant shifts of the kernel. Since $\sum_i t_i\le C_*h$, we obtain
$$
           \|\operatorname{div}\mathcal V\|_2
                \le C_* h^3 L/\beta
                \le C_* \sqrt h\,L/\sqrt\beta .                     \tag{8}
$$
Combining (6)–(8) and the other terms proves (5). Without the color trace cancellation this estimate would not follow from the Hilbert–Schmidt bound alone.

## 4. Application to the unconditioned row score

We detail the use of [KL67 §1](kernel67.md), [WG139 §2](gram139.md), WA67 and SH67, since replacing an already absolute-valued error by (5) would not work. Work on each of the two arms of the ordinary circle issuing from $Y$ toward $X$. Use $R=64h$, WG139's spatial autocorrelation bump and time cutoff, and its notation $H(t,x)=g(t,x)+g(t+1,x)$ for the tilted Green kernel. This $g$ is used for the boundary identity only. The auxiliary full-space decomposition of §3 used its own smooth radial cutoff. Fix a starting link of tail $o$, a unit color and one outward time direction. Use the shifted dyadic frames of WA67 §2 with time folded to the positive half, anchored at $o$ by prepending the inverse path to $o$. A physical boundary path at time zero stays on $Y$. For spatial axes the least-cell estimates use ordinary bisection. For two incident vertices across a time step use the bisection scale of the original nonnegative coordinates, as in WA67 (3). Folding does not increase lengths or the number of segments.

### Interior links and cubes

In KL67's positive-side identity the test arrays are the positive-side restrictions of $d^*H,dH$ with $H$ in the chosen temporal face direction. Their coefficients are bounded by $C_*(1+|x-o|)^{-3}$ including the last cutoff annulus, by first Green differences. This use of $x$ includes time. On all interior links subtract the weighted Haar divergence of WA67 §3 before conditioning on $X,Y$, which costs zero in conditional mean. The following terms remain in that identity.

1. For the action derivative, the error from each incident face is its imaginary part transported along the short face path from the varied link rather than the transport to the face base directly, times its scalar coefficient and sign. Both paths start at $o$ and use the common grid. This is a difference in §3, with scale bounded by a constant times the largest least-cell side of the $O(1)$ involved steps. Indeed cancel common prefixes of the tree paths in their loop. Each comparison at an adjacent step has segment square-root sum $O(\sqrt{a_e})$, and a bounded number of these comparisons suffices by telescoping. If intermediate conjugations are present one can also compare the two paths directly after deleting their common prefix, using the least cell containing the whole face and its nearby vertices. This side has the same $C_*/a$ tail by a union bound.
2. The divergence of the unscaled single-color varying frame in WA67 is supported only on links of the paths to $o$ or to the varied tail, with derivative bounded per occurrence. In the latter increasing path its outgoing link is absent. The path to $o$ has $O(L)$ straight segments with bounded multiplicity. Thus summing the coefficient on this set costs at most $C_* L/\sqrt\beta$ after scaling. This term is distinct from (8).
3. For a cube, the equality of the two three-swap products expresses its linear incidence error as short transport differences of the preceding kind and cross products in §3. In detail multiply the quaternion factors $r_i+f_i$, where $f_i$ is the transported imaginary part and $1-r_i$ is half the squared chord. Subtract the two imaginary sums. The quadratic imaginary terms are the oriented $f_i\times f_j$. Everything else includes a real defect times an imaginary part or at least three imaginary factors. After multiplying by $\sqrt\beta$ its second norm is $O(1/\beta)$ per cube by the elementary moments. Its summed cost is $O(h/\beta)$. All concatenations here have bounded multiplicity and $O(L)$ segments.

The second condition of (4) holds at **every grid**. At scale $a$ the bases in a ball of radius $r\ge1$ for which the indicated local cell has this side lie in $O(1)$ families of thickened grid planes, numbering at most $C_*r^3(1+r/a)$ sites. This uses unfolded nonnegative coordinates for the boundary vertices. With coefficient $O(r^{-3})$, summation over dyadic $r\lesssim h$ costs $O(L+h/a)$, and summing after multiplication by $a^{3/2}$ gives $O(h^{3/2}L)$. Also $E_{\rm grid} B_2\le C_*h$ because the squared scalar coefficients are summable in four dimensions and $E_{\rm grid} a_i^2\le C_* h$. Thus (5), followed by averaging, gives a second norm at most $C_*\sqrt h L^3/\sqrt\beta$ for these errors. Only the resulting full sum is conditioned on $X,Y$.

### Temporal shell

For WG139's shell $\psi=\delta_0-\Delta g$ one has
$$
 |\psi(z)|\le C_*h^{-2}(1+|z|)^{-2},\quad
 \sum_t\|\psi_t\|_2^2\le C_*L/h^4,\quad
 \sup_t\|\psi_t\|_1\le C_*/h,\quad
 \|D_s\psi_0\|_1\le C_*L/h^2 .
$$
Change the positive-time grid transports of the shell to the paired paths in [SH67 (1)–(2)](shell67.md), including the individual incoming step for the earlier of each pair. These differences in §3 can all use $a_i=C_* h$ by the dyadic and coordinate segment lengths. Their coefficients are bounded by the sum of bounded shifts of $|\psi|$, with first norm $O(1)$, so (4) holds and $B_2\le C_*L/h^2$. Use (5) for this change. Now SH67 (1) applied with the actual squared sum over time costs
$$
 C_*\left(\sqrt L/h^2+
        \frac{h}{\sqrt\beta}\left(\sum_t\|\psi_t\|_1^2\right)^{1/2}\right)
 \le C_*(\sqrt L/h^2+\sqrt h/\sqrt\beta).
$$
Use SH67 (2) at zero with the added half spatial score. Removing that half score by the final-step sorting calculation of KL67 §1 costs $O(\|D_s\psi_0\|_1+h\|\psi_0\|_1/\sqrt\beta)$. The shell total is therefore $O(L/h^2)$ in second norm. This argument does not require a fourth-moment sum over different times.

### Boundary and the actual common precision

The remaining bottom-face term in the positive-side sum is $+\langle C_s H(0),F_{\rm spatial}(0)\rangle$ in the folded frames, as in KL67 §1. It moves with a minus sign into the prediction. Use both arms, and use the ordinary local incidence for the full spatial score. Before color transports the combined coefficients are exactly the negative of the scalar stencil in HG140 §3. The outer adjoint curl differentiates the full product of the output bump and the convolution. The input bump remains inside that convolution. We compare the transports **directly** to those of $G_*$ without estimating their differences from an absolute coordinate stencil separately.

For a given input face and output, split the coefficient according to the placements in HG140 (3). Each scalar entry there is independent of the field, and the sum of absolute values at separation $r=1+|x-o|$ is at most $C_*r^{-3}$, now in three dimensions. This uses the sum of differentiated absolute stencil bounds in WG139 §3, including bounded local contributions. One need only compare the folded transport with that in each placement. For the local spatial score the exact short face path can be used in place of the folded one. The two appearances of each nonlocal stencil have the same sign, so allocate one half to each arm. All the comparison paths have the multiplicities and segment bound of §3. The first two conditions of (4) follow even taking $a_i=C_*h$, since the total weight is $O(L)$ in three dimensions.

For fixed displacement, the folded paths from $o$ to the input have comparison scale equal to the side of their least common cell, with squared mean at most $C_*hr$ over the folded grid. Indeed at dyadic size $a$ the chance of separation is at most $\min(1,C_*r/a)$ and the maximal side is $O(h)$. In the HG140 frame use the least common interior tile-cell scale if the two bases are in the same tile and $C_*h$ otherwise. The same squared estimate holds **averaging over all output bases** at fixed displacement, since the fraction separated by interval boundaries of spacing comparable to $a$ is at most $\min(1,C_*r/a)$ on the torus. Inside one tile the entire path back to that tile root cancels between bases before comparing the residual paths, irrespective of which placement contributes. In different tiles the fixed coarse paths cost $O(\sqrt h)$ in summed square roots. Include the displacement length and both scales in $a_i$ up to an absolute factor. These choices work simultaneously for all placements of the pair. Consequently
$$
        V^{-1}\sum_o E_{\rm grid} B_2(o)
          \le C_* \sum_{r\ {\rm dyadic}\lesssim h} r^3 r^{-6}h r
          \le C_*h .
$$
All grid averages here are of bounds for the **same original field**. By (5) the squared cost of the boundary change summed over outputs is at most $C_* Vh L^6/\beta$. Adding the interior and shell estimates gives (2), proving (1) via the earlier sections.

## 5. Scope

The larger range in (1) still allows the gapless gas and a hidden neutral bit in HG140 §8, as well as its gapped control. At fixed aspect and $m^5\log^8(2m)\lesssim\beta\lesssim m^6\log^2(2m)$ it gives at most $O(\log^3(2m))$ for the total. Neither this interval nor the actual small excess at the AP138 crossing has been established. At $\beta$ of order $\log m$ the allowance is still nearly a full spatial volume. The inverse cube in the period alone cannot give GA30.5. No matter how many times one reuses the fresh grid in (5), that operation is deterministic averaging conditional on the same field and buys no independent-sampling gain. The next issue on this route is cancellation across distinct period-size cells, including the coarse readings, before the absolute entropy estimates. The nontrivial matched construction and the zero sector are still open. The targeted source contacts and searches are in HG140 §9. [Finite tests](tensor-ward140t.py) exercise the color trace, need for the transported prefix, the fourth-power budget and the grid averages. They do not certify the argument.
