## Repo search

**CITED.** Pin `ebfddd6ef0d9`, FINISH row 1868. Research text, author only. I searched `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141` for “bare Gaussian increment”, “ternary Wilson block”, “minimizing response” with “Jacobian”, “constrained determinant”, “coarse coarea” and “Wilson Hessian” with “current” or “average”. A broader “physical response” search also returned unrelated projects. No hit in these searches evaluates this ternary block. The row-specific prior file is absent.

- On PR 10114, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/PROOF.md`, lines 459–470, gives the soft-pin coefficient as $b_N=N^2 C_L(\kappa)-B_L(\kappa)$. It keeps the constrained determinant and Haar factors. It bounds the neutral part for small positive $\kappa$ and leaves the charged bound and the sign open. The search also hit its registry, handoff, session report and the copies on PR 10133.
- On main and PR 10141, `research/ym4d/library/pr-lay.md`, lines 72–78, uses the Wilson Hessian, gauge form and current paired with the actual quadratic average. It imports the rows and branches. The flat comparison in `research/ym4d/library/fp1.md` on PR 10141, lines 142–168, identifies two fibre minima and bounds the minimum between $\|da\|^2$ and $256\|da\|^2$. The prior search records the distinction between this fact and a completed Hessian. [Prior search, §12](prior/repo-search-2026-11-08.md)
- Row 1770 gives a checked enclosure for a dyadic straight pin. Row 1855 shows how a change of coarse coordinate can change the transverse Hessian. Row 1860 fixes the normalized quaternion path mean, the root-fixed orbit measure and a flat covariance bound of $15/y$. Its table leaves the full first Gaussian trace open. The registry gives `C-one-loop` and `OL-TRANSFER` to the account's cumulative law and `B3-NONLINEAR` to the nonlinear errors. The registry search found no separate owner for this quaternion mean. [Straight pin](gap-floor-fl2b-astra62.md) · [Coarse-coordinate test, §5](gap-weak-smeared-astra62.md) · [Row 1860](gap-weak-tool-astra62.md) · [Registry](open-registry.md)

**CITED.** Sussman and Alpoge, with Claude and Codex, use a logarithmic contour average in QC3. RF11a requires the true background response. RF12 uses two determinants, and the constrained Lagrangian supplies the current term. CA-I quotes Bałaban for a bound on partial sums. CA-II reserves the sign of each increment. CA-III proves convergence under stationarity and bounded-offset hypotheses and gives the two differentiated form traces and the Jacobian derivative. None supplies a $1/16$ first-step error for the quaternion mean. I used the on-file Bałaban quotations. [Outline, QC3](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L7976-L7987) · [RF10–RF12](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20348-L20433) · [Saddle and current](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L21094-L21122) · [CA-I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L3898-L3932) · [CA-II](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L27108-L27118) · [CA-III](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L36809-L36860) · [Bałaban source record](lit-balaban.md)

**Result at this pin.** The regular bare coefficient exists and is independent of the positive Wilson coupling. The true lift and the two measure factors give a coarse Jacobian contribution of $-4/9$ in tree coordinates. The complete neutral colour lies in $[239/1296,20/81]$ in the bulk. The two charged colours must therefore supply more than $1/12$ for the Wilson test to pass. This note evaluates full conditional and periodic subcases. The absolute bulk charged trace remains open.

## Plan

1. Read the owner rules, the prior-work map, row 1860, the band ledger and the ladder. Use the outline index to locate each source object.
2. State the bare Gaussian link with its measure, response, two Jacobians and error budget. Check which parts already have proofs.
3. Compute the remaining terms with proved bounds or an exact small instance. Record enough exact arithmetic to repeat the calculation.
4. Test the result against the proposed floors. Give the U(1), five-dimensional SU(2) and K7 readings. Record the band endpoints and the result.

## The first Gaussian step on the actual torus

**PROVED by hand, finite volume.** Use unit quaternion metrics on fine and coarse bonds. Let $A=\sum_P(1-\tfrac12\operatorname{tr}U_P)$ have coefficient one. At the regular minimum $U(V)$ near the identity put $F(U)=\log(M(U)V^{-1})$ and $Q=dF$. Write $D$ for the fine gauge derivative with the coarse root values fixed to one. Put $A_s=D^*D$. Use the multiplier convention $dA=Q^*\lambda$. In geodesic bond coordinates set
$$
 H=\nabla^2(A-\langle\lambda,F\rangle),\qquad
 K=\ker Q\cap(\operatorname{im}D)^\perp,\qquad
 S=\begin{pmatrix}H+DD^*&Q^*\\Q&0\end{pmatrix}.
$$
The Gaussian part $G(V)$ of the child **negative** log density, with its value at one subtracted, is
$$
 G=\left[\tfrac12\log\det(H|_K)+
          \tfrac12\log\det(QQ^*)-\tfrac12\log\det A_s\right]_1^V
  =\left[\tfrac12\log|\det S|-\log\det A_s\right]_1^V.                 \tag{1}
$$
Here $H|_K$ denotes the form compressed to $K$ in orthonormal coordinates. Coarea gives $1/\sqrt{\det QQ^*}$ in the density. Integrating root-fixed gauge Haar in orthonormal orbit volume gives $\sqrt{\det A_s}$. The stabilizer of this subgroup is trivial, since a gauge fixing a bond field propagates from each fixed root. Fine and coarse Haar densities in moving orthonormal exponential frames have the same value at each frame origin. Both frame Jacobians are thus accounted for. Using a chart based at the identity throughout would require its Haar density on each side. Gauge invariance of the Lagrangian and its zero gradient at the saddle give $HD=0$. Split off $(\ker Q)^\perp$ in the bordered determinant. This gives $|\det S|=\det(QQ^*)\det A_s\det H|_K$, proving the second form of (1). This uses the finite saddle formula of the outline and the orbit convention of row 1860.

At one, a fine link crossing the face between two cells occurs only in the corresponding coarse row. There are $n=3^{d-1}$ such links per face. Each has coefficient $1/n$. Internal path segments stay in one cell. The $n$ columns per row alone give $QQ^*\ge I/n$ at one. On the horizontal fibre the positive flat gap is row 1860, (5). Fix a local root-gauge slice at one. These rank and positivity facts give a unique smooth constrained minimum near one on that slice by the finite-dimensional implicit function theorem. In this text a Gaussian always refers to this branch. Its real fluctuation dimension for $m$ colours is $k=m(d-1)(V_f-V_c)$, where $V_f,V_c$ are fine and coarse site counts.

**PROVED, dependence on the coupling.** Multiplication of the bare action by $y>0$ multiplies its multiplier and horizontal Hessian by $y$. The minimum, $Q$ and $D$ are fixed. The $k\log y/2$ in the child negative logarithm cancels in (1). The parent Gaussian function is zero. Thus the bare decrement is $b^0=-\mathcal B(G)$, the same number for every $y>0$ whenever the two limits exist. If $|b^0-11\log(3)/(3\pi^2)|\le1/16$, the infimum of admissible positive $y$ for this link alone is zero. If it fails, its admissible set is empty. The chart radius and the two proposed repeat prices do not enter this test.

**Twins.** Equations (1) and the cancellation hold with $m=1$ for U(1) and $m=3$ in five dimensions. For K7 write $q=1-\tfrac12\operatorname{tr}U_P$, $Y=\beta_F+8\beta_A/3>0$ and $\alpha=4\beta_A/(3Y)$. The normalized plaquette action is $q-\alpha q^2$. The same cancellation holds along a ray of fixed $\alpha$. The value of $\alpha$ can enter the Gaussian coefficient.

## Exact minimizing response to the two probes

**PROVED.** Write $z=e^{ip}$, $s=|z-1|^2$ and $v_j=z^j$ for a coarse wave in direction 2 varying in coordinate 1. Take real and imaginary parts separately. In the flat divergence-free gauge its fine lift has only component 2, with value $w_i T$ at $x_1=i$. The first variation of the coarse constraint is
$$ w_{3j-1}+w_{3j}+w_{3j+1}=v_j. $$
Indeed the internal out-and-back paths give a coarse gradient. Their mean on this lift vanishes by reversing the sign of offset 2. The straight segment supplies the displayed cell sum. Conversely, a multiplier in direction 2 constant in $x_2$ pairs to zero with every coarse gradient. Its adjoint row has the same direction and is constant throughout each fine cell, with factor $1/n$. Thus the following scalar solution satisfies the **full** link and multiplier equations. The flat fibre gap fixes its horizontal representative.

Let $B_j=w_{3j+2}-w_{3j+1}$ be the outgoing fine difference and let $\ell_j=(B_{j-1}-B_j)/3$. The exact solution is
$$
 B_j={3(z-1)v_j\over 27-4s},\qquad
 \ell_j={s v_j\over27-4s},\qquad w_{3j}={v_j+\ell_j\over3},
 \qquad \lambda_{j,2}=n\ell_j .                                          \tag{2}
$$
The two interior forward differences, in order, are $(2B_{j-1}+B_j)/3$ and $(B_{j-1}+2B_j)/3$. To check this result, the scalar Euler equation says that the backward difference minus the forward difference of $w$ is $\ell_j$ at each of the three sites. The cell sum fixes the middle value. Taking its difference between consecutive cells gives $4B_{j-1}+19B_j+4B_{j+1}=3(v_{j+1}-v_j)$. Its Fourier denominator is $27-4s\ge11$. At $p=\pi$ the fine amplitudes are exactly $(3,5,3)v_j/11$. As $p\to0$, all three fine differences divided by $(z-1)v_j$ tend to $1/9$.

Conjugations fixing $T$ preserve the data and the flat slice. Uniqueness puts the real minimizing branch in the circle generated by $T$. A conjugation taking $T$ to $-T$ reverses the wave. Its fine bond logarithms and its multiplier in the circle are odd in its real amplitude. Their second derivatives vanish at zero. For U(1), complex conjugation gives the same result. Equation (2) therefore supplies all saddle jets through second order. Pairing the multiplier with the wave gives the tree stiffness $n/(27-4s)$ after the prescribed division. The limit is one in 4D SU(2) and U(1), and three in 5D SU(2). K7 has exactly the same lift and stiffness $Y$ in 4D before dividing out the bare coefficient. Its quartic term starts beyond the lift equations.

## Both measure factors on the full block

**PROVED, tree coordinates.** Fix a rooted spanning tree inside each cell. Tree gauge gives a product of root-fixed gauge Haar factors and Haar on the other bonds. Remove the leaves in order. Multiplication by the value at the parent takes the child variable to its tree transport and preserves Haar. All other incident links change by left or right translation, also of determinant one for Haar. The site Jacobian is therefore exactly one in these coordinates.

Choose the face-crossing link on each straight root-to-root segment as the pivot for that coarse link. Only paths with zero transverse offset use it. All such paths reduce by backtracking to the same straight transport $u$. Their combined weight is $1/n$. Write the unnormalized quaternion mean as $u/n+Z=rv$, with $v=M(U)$. No pivot occurs in $Z$ or in another row. Variation of the pivot takes its tangent isometrically to $T_u S^m$ by the two fixed end transports. Normalization projects onto $T_v S^m$ and divides by $r$. The common $m-1$ tangent directions have singular value one. Projection of the remaining tangent direction has length $|u\cdot v|$, giving that absolute determinant. This also holds on the circle. The exact pivot determinant is
$$
 J_c=(nr)^{-m}|u\cdot v| .
$$
Delta integration against coarse Haar gives $J_c^{-1}$. In independent nonpivot Haar coordinates let $E h$ extend the free variations by zero on trees and by $-Q_{\rm piv}^{-1}Q_{\rm free}h$ on pivots. Put $T=E^*HE$ in this chart. The alternative form of the *same* complete answer is
$$
 G=\left[\tfrac12\log\det T+\sum_c\log J_c\right]_1^V .                  \tag{3}
$$
The second derivative of the implicit pivot graph contributes exactly the multiplier term in $H$. This follows by taking two derivatives of $F=0$ and using $dA=Q^*\lambda$. Tree gauge and pivot elimination are exact changes of variables before the Gaussian integral. In (3) the form determinant uses the independent bond coordinates. Adding the horizontal orbit determinant in (1) to (3) would count the same measure twice.

**PROVED, actual magnetic price.** For one direction let $L_\gamma$ be the complex first angle of a path on the lift (2). Its real and imaginary parts refer to the two probes. Let $L_0$ be the angle of the straight path and $\bar L$ the path mean. Expansion of the quaternion norm and of the scalar product with the straight path gives the sum of the two derivatives of $\log J_c$ as
$$
 m\,\mathbb E|L_\gamma-\bar L|^2-|L_0-\bar L|^2.                          \tag{4}
$$
Root-fixed gauge leaves each path between roots invariant. We may use the simple lift of (2) before fixing the trees.

In direction 2, $L_\gamma=3w_{3j+t_1}$, $\bar L=v_j$, and $L_0-\bar L=\ell_j$. In direction 1 a path has angle $t_2(1-z)w_{3j+a}$, where $a=t_1$ if step 1 precedes step 2 on the internal path, and $a=0$ otherwise. Set the angle to zero for $t_2=0$. Its mean and straight angle are zero. In each other direction all angles vanish. These formulas follow by translating the return path. Divide the variances by $s=|1-z|^2$. In direction 2 the limit is $\mathbb E(t_1/3)^2=2/27$ by (2). In direction 1 it is $\mathbb E(t_2/3)^2=2/27$. The straight-path error $|\ell_j|^2/s$ tends to zero. There is one bond of each direction per coarse site. Hence
$$
 \mathcal B\!\left(\sum_c\log J_c\right)=4m/27,\qquad
 b^0=b_{\rm form}-4m/27,\qquad b_{\rm form}=-\mathcal B(\tfrac12\log\det T). \tag{5}
$$
This is a calculation on the full torus. For fixed compatible $p$ the same cell values recur on every box. The Jacobian part of the infinite-volume limit needs no estimate. At $p=\pi$ equation (4) also gives the exact finite-momentum price $(136m-36)/1089$ after division by four. In direction 2 the variance is $8/121$ and the squared straight-path error is $16/121$. In direction 1, given $t_2\ne0$, the relative weights for $a=0,-1,1$ are $2/3,1/6,1/6$. Its variance is $472/1089$.

**Twins and pass interval.** The site and pivot terms in tree coordinates contribute $-4/27$ to the decrement in 4D U(1), $-4/9$ for 5D SU(2), and $-4/9$ for K7 near its identity well. The tree rescaling in five dimensions is separate. For 4D Wilson SU(2) the precise test left in (3) is
$$  c+4/9-1/16\ \le b_{\rm form}\le\ c+4/9+1/16,\qquad c=11\log(3)/(3\pi^2). $$
The determinant of $T$ can have either sign of logarithmic curvature. Dropping it would change the test.

**PROVED, comparison of the site convention.** In the orthogonal convention of (1), row 1860's fine-site magnetic coefficient $G_s$ now pulls back to $3^{d-4}G_s$. Pair the positive and negative 2-steps of each lifted closed walk. Formula (2) bounds every fine forward difference of $w$ by $3|z-1|/11$. The modulus of its circulation divided by $|z-1|$ is at most $3hv/44$, for $h,v$ horizontal and vertical step counts. For each fixed walk the quotient tends in modulus to $|\mathrm{area}_{12}|/9$. The killed-walk tail of row 1860, (2), sums the squared bound. At fixed $p$ it also discards the winding walks in the large-box limit. The square contributes $1/81$ and the volumes give $3^d$. Thus the horizontal site term alone contributes at least $77/38880$ to the 4D SU(2) decrement. In U(1) it is zero. In 5D it is at least $3(1-4/243)/1200$. At K7 it equals the Wilson site term. These numbers apply within (1). [Fine-site coefficient and square bound](gap-weak-tool-astra62.md)

## An exact difference of complete bulk increments

**PROVED.** Keep the full fibre, both Jacobians and the two probes. Compare two normalized plaquette actions $q$ and $q-\alpha q^2$ near one. Denote their Gaussian decrements by $b^0(0)$ and $b^0(\alpha)$. The difference of their regulated decrements has the limit
$$
 b^0(\alpha)-b^0(0)=
 \alpha(m+2)\,3^{d-4}\,{2\over d}(1-3^{-d}).                              \tag{6}
$$
Here $m=1$ for the circle and $m=3$ for SU(2). One can take this difference before taking either limit.

To see this, write $D_1$ for flat curl on one colour and $K_0$ for the flat horizontal fibre. In the metric of (1) the matrix
$$ P=D_1|_{K_0}\big((D_1|_{K_0})^*D_1|_{K_0}\big)^{-1}(D_1|_{K_0})^* $$
is an orthogonal projection on plaquettes. Its trace is its rank, $(d-1)(V_f-V_c)$. Coordinate permutations preserve the cube, the path weights, the flat slice and curl. On cubic tori each of the $\binom d2$ orientations thus has the same sum of diagonal entries. The mean diagonal in the 12 orientation is $(2/d)(1-3^{-d})$. On rectangular boxes the same mean holds in the thermodynamic limit because the flat operators are periodic by cells and have a volume-uniform inverse on the constrained fibre. Equivalently, the limit is the integral of the projection's continuous cell Fourier symbol. A justification of this inverse is given below.

For fine background tangent $a$ and test variation $h$, the fourth-order part of $q^2$ is $|D_1 a|^4/4$ in exponential variables. At background $ta$, its Hessian in $h$ starts with
$$ t^2\big(|D_1a|^2|D_1h|^2+2\langle D_1a,D_1h\rangle^2\big) $$
at each plaquette. The two actions have the same saddle and multiplier jets through degree two by (2) and oddness. Thus their Jacobian jets, first form jets and the square-of-first-derivative trace agree. Only this fourth-order insertion survives in the difference. In (1) it contributes $-\alpha(m+2)$ times the weighted projection diagonal to the second derivative of the child action. The colour along $T$ has weight three and each other colour weight one. The sign reverses for the decrement. For the two probes the weight is the squared fine forward difference in (2), nonzero only on 12 plaquettes. Dividing by $|z-1|^2$ makes it tend to $1/81$ on every cell residue. The ratio of volumes is $3^d$. This proves (6). It also proves the formula for two smooth local actions whose difference has the displayed quartic jet.

**Twins.** At matched $Y$ the full 4D K7 decrement exceeds the full Wilson decrement by $200\alpha/81$. At the ladder's guide pair $(3/2,9/10)$, $Y=39/10$, $\alpha=4/13$ and the difference is exactly $800/1053$. It exceeds the width $1/8$ of the Wilson test. Thus these two identity-well Gaussian coefficients cannot both lie in that interval. This statement uses the specified pair of weights and requires no phase assignment there. For 4D U(1) the shift is $40\alpha/27$. For 5D SU(2) it is $484\alpha/81$ in coarse units. At the same block, compare Wilson with the local geodesic action $\theta^2/2$, $q=1-\cos\theta$. Since $\theta^2/2=q+q^2/6+O(q^3)$, the Wilson decrement exceeds the geodesic decrement by $100/243$ in 4D SU(2), by $20/81$ in 4D U(1), and by $242/243$ in 5D SU(2). The corresponding 4D K7 excess above the geodesic action is $100/243+200\alpha/81$. The geodesic action is only used through its derivatives at the identity.

## A complete small fibre with an exact answer

**PROVED, conditional on a specified exterior.** This instance uses the actual path mean and Wilson plaquettes on any admitted torus. Fix tree gauge inside the cells. Set every non-tree bond to one except two face-crossing links per coarse bond. On a face normal to $\mu$, use transverse offset zero for the first. For the second use $+1$ in every transverse coordinate except the cyclic successor of $\mu$, where the offset is zero. A primary link's end residues have just one nonzero coordinate. A secondary link's end residues have just one zero coordinate, which identifies its normal through the cyclic rule. Thus free links of distinct directions never meet. Two parallel free links cannot be opposite in a plaquette, since their allowed transverse residues differ in $d-2\ge2$ coordinates or coincide modulo three. Each plaquette meets at most one free link. After conditioning on these tree-coordinate data, integrate both free group elements on every face.

Let $k_0=2(d-1)$ and $a=n-2$. A single face has independent Haar variables $X,Y$. Its Wilson action is $k_0(q(X)+q(Y))$ and its coarse field is $v=\operatorname{unit}(a+X+Y)$. All other coarse faces have the same law independently. For $v=e^{tT}$ near one the regular minimum has $X=Y=e^{\theta T}$. Exchange and the stabilizer of $T$ fix the unique branch. The constraint gives
$$ \theta=t+\arcsin((a/2)\sin t),\quad C=\cos(\theta-t),\quad R=a\cos t+2C. $$
In particular $\theta'(0)=n/2$. Coarea on the pair of spheres gives $J_M=(\sqrt2/R)^m C$ by the tangent projection used in (4). The root gauge Haar factors have already integrated to one. To get the constrained form exactly, put $A_-=(X-Y)/2$. Then $|Rv-a|^2=4(1-|A_-|^2)$, and on the fibre the action is $k_0(n-R\cos t)$. Its positive-root solution is $R=a\cos t+\sqrt{4C^2-4|A_-|^2}$. In a unit relative tangent $(h,-h)/\sqrt2$ this gives the form $k_0\cos(t)I/C$. In particular the minimizing response and the curvature of the constraint both enter the form.

With the flat value subtracted, the complete Gaussian negative log density per face and its derivative are
$$
 G_{\rm face}(t)=\tfrac m2\log(\cos t/C)+\log C-m\log(R/n),\qquad
 G_{\rm face}''(0)=-m/2+(m/2-1)a^2/4+ma/2 .                             \tag{7}
$$
For direct replay use $(\log C)''(0)=-a^2/4$ and $R''(0)/n=-a/2$. For K7 the fourth-order insertion shifts (7) by $-\alpha(m+2)(n/2)^2$, because each free link occurs in $k_0$ plaquettes and the flat relative mode splits equally between the two links. The factor $k_0$ cancels against its covariance.

| Weight | Full $G_{\rm face}''(0)$ | Conditional decrement on the $p=\pi$ probe |
|---|---:|---:|
| 4D SU(2) Wilson | $913/8$ | $-913/32$ |
| 4D U(1) Wilson | $-529/8$ | $529/32$ |
| 5D SU(2) Wilson | $7177/8$ | $-7177/32$ |
| 4D K7 at $(3/2,9/10)$ | $913/8-3645/13$ | $-913/32+3645/52$ |

Here the first period is a multiple of six and at least twelve. The real probe alternates and the sine probe is zero, so the divisor per coarse site is four. Equation (7) evaluates the entire normal integral of this conditional law, including the charged directions. Freezing the other links changes the law. The table by itself gives no inequality on the unrestricted trace in (5).

## A finite check inside the unrestricted determinant

**PROVED.** On a torus tiled by periods $(6,3,\ldots,3)$ use the alternating wave and write its coarse amplitude as $11t$. There is a reducing neutral subspace of the full constrained problem. Its fine fields are $T h_i$ on 2-bonds, $i=x_1\bmod6$, constant in the transverse directions. Its two coarse rows are the 2-bonds at each parity. Neutral gauge variations are orthogonal to these fields by summation in direction 2. Only the 12 curl acts on this subspace. Taking its weighted divergence at the Cartan wave again gives a field in direction 2. The neutral differential of the coarse row is a path sum with weights proportional to the cosine of the path's angle relative to the coarse angle. On 2-rows these weights depend only on $t_1$ (the first offset). Summing over coarse transverse positions cancels the outgoing and translated return paths and gives a fine field of the stated form. On the stated fine subspace, every 1-row vanishes by reversing offset 2. All other rows vanish as well. The multiplier has only component 2. Pairing its second constraint variation with one such $h$ gives another path sum with weights depending only on $t_1$, since the 2-row path on $h$ reads $3h_{3j+t_1}$. The same cancellation applies. These facts prove the reduction through the derivative order used below. Self-adjointness separates the orthogonal complement.

After constant volume factors the reduced action is the Wilson action on the six differences of $h$ around the circle. The two constraints are the arguments of the sums of $e^{3ih_i}$ in their three-site cells. Use wings $L=u+v$, $R=u-v$ for variations in the first cell and translation parity $\eta=\pm1$ for the second cell. The three fine bond angles are $(3,5,3)t$ and their negatives, by (2). The constraint differentials, in wing, middle, wing order, are $(1+2t^2,1-4t^2,1+2t^2)+O(t^4)$. Thus the middle variation is $-2(1+6t^2)u+O(t^4)$. The multipliers in this six-site normalization are $\pm4t+O(t^3)$.

For a hand replay, the two interior bonds have cosine weight $1-2t^2$, and the outgoing bond has weight $1-18t^2$, to second order. The multiplier correction on a flat fibre adds $t^2[-24(L^2+R^2)+48(-2u)^2]$. This follows by differentiating the cubic term $-\mathbb E(3h_i-\sum h)^3/6$ of the three-angle mean. The resulting four form entries, up to $O(t^4)$ and constant basis factors, are
$$
 \begin{array}{c|cc}
 \eta&u&v\\ \hline
 +1&18+252t^2&6-124t^2\\
 -1&22+180t^2&2-52t^2 .
 \end{array}
$$
The two middle pivots give a second log derivative of $-16$. The whole six-variable factor has
$$
 G''(0)=252/18-124/6+180/22-52/2-16=-1336/33.
$$
The curvature for coarse amplitude one is $-1336/3993$. This is a true summand before division by the full coarse volume and by four. It is one neutral summand in SU(2), and the same one in U(1) and 5D SU(2). For K7, the four additional quadratic coefficients in the array are $-3\alpha(72,152,216,8)t^2$, by inserting the squared fine background differences $(4,4,36)t^2$ in each cell. This subtracts $1424\alpha/11$ from the displayed $G''$ in the $11t$ convention.

## The unrestricted form trace

**PROVED, exact finite formula.** The following entries specify the full form trace by analytic differentiation. They also give a check independent of the midpoint-to-pivot graph in (3). Work in tree gauge, allowing each tree edge to equal its value at the chosen background. This is a Haar translation of the tree slice. Near the saddle use symmetric link coordinates $e^{ta_eT/2}e^{x_e}e^{ta_eT/2}$. For a coarse row of first angle $v$, impose the three imaginary components of $e^{-tvT/2}M_{\rm raw}e^{-tvT/2}$, with no division by its length $r$. Use one component for the circle. The delta for the unit mean supplies $r^m$ in the weight. Write $S_r$ for the saddle matrix on the non-tree bonds and these raw rows. Then
$$
 G=\left[\tfrac12\log|\det S_r|-m\sum_c\log r_c\right]_1^V .
$$
Use $H$ from the Lagrangian with the raw row. Its multiplier has the same first jet as in (2). In the following real-amplitude formulas $a_e,v,\lambda'$ are the real wave data, before multiplication by $t$.

For an ordered path, let $s_i=\pm1$ be the sign of occurrence $i$, $a_i$ its unsigned bond's background angle, $f=\sum_i s_i a_i$, and $d_i=2\sum_{j<i}s_j a_j+s_i a_i$. Put $l=\sum_i s_i e_i$ on the non-tree bonds. Here $e_i$ is the coordinate of that bond, or zero on a tree. Keep the tree angles in $f,d_i$. For a coarse path put $D=f-v$. Use the actual path weights in every average.

- The flat form is $\sum_P l l^*$. The flat raw row is $\mathbb E l$. Write $X=S_r(0)^{-1}$. Both charged colours share this real matrix with the neutral colour.
- A Wilson plaquette contributes $-f^2 l l^*$ to the neutral second form derivative. In the charged Hermitian form its diagonal contribution per occurrence is $-f^2$. For $i<j$ its first derivative is $i\,s_i s_j(d_j-d_i-f)$ and its second derivative is $-s_i s_j(d_j-d_i-f)^2$. Enter the conjugates in reverse order. Add coincident entries with multiplicity.
- The neutral second row derivative is $-\mathbb E[D^2 l]$. In the charged row, occurrence $i$ contributes $i\,s_i(d_i-f)$ and $-s_i(d_i-f)^2$ to the first and second derivatives. The neutral first derivative is zero.
- The constrained current adds $2\lambda'\mathbb E[D l l^*]$ to the neutral second form derivative. In the charged form the second diagonal gets $2\lambda' D$ per occurrence. For $i<j$ the first entry gets $i\lambda's_i s_j$ and the second entry gets $-2\lambda's_i s_j(d_j-d_i-D)$. Average these contributions over paths. Complete the Hermitian matrix.
- Write the full charged first derivative, with the rows and their adjoints, as $iB$. It has $B$ real and skew. Write $N_2,C_2$ for the full neutral and charged second derivatives just specified. The 4D SU(2) numerator for one real probe, before reversing sign for the decrement, is
$$ G''=\tfrac12\operatorname{Tr}(XN_2)+\operatorname{Tr}(XC_2+XBXB)+3\sum_c\mathbb E D^2. \tag{8} $$
For U(1) keep the first term and one copy of the last sum. For 5D SU(2) use the five-dimensional bonds and weights in (8). For K7 add the fourth-order insertion of (6) before the volume and momentum limits.

To verify the signs, pull each insertion to the left of the path. Its charged complex coordinate becomes $s_i e^{itd_i}x_i$. The mixed Wilson entry of the negative real part is $s_i s_j e^{it(d_j-d_i-f)}$. The mixed longitudinal imaginary part in the raw constraint has entry $-i s_i s_j e^{it(d_j-d_i-D)}$. The exponential at a repeated insertion gives the real diagonal. The first charged row has phase $t(d_i-f)$ after the symmetric coarse translations. Expansion gives all the entries above. Finally use $(\log|\det S|)''=\operatorname{Tr}(S^{-1}S''-S^{-1}S'S^{-1}S')$. These formulas keep the off-shell Wilson current through the constrained Lagrangian. The plane-wave limit must still include every internal momentum.

**PROVED, order of limits and an exact truncation rule.** At one, $S_r$ in tree coordinates is a real, finite-range, self-adjoint cell matrix. In 4D its Bloch matrix has $244$ fine coordinates per colour and four coarse rows. Here are volume-independent bounds for its inverse. A tree of depth at most $d$ corrects a horizontal field $h$ to tree gauge by a root-fixed gradient. The squared norm of each site potential is at most $d$ times the sum of $|h_e|^2$ on its tree path. Thus the tree-gauge bond norm is at most $(1+2d\sqrt{3^d-1})\|h\|$. Curl and $Q$ agree on the two representatives. Row 1860's flat covariance estimate now bounds the inverse of the compression to $\ker Q$ in tree gauge by $15\cdot73^2$ in 4D. A right inverse to $Q$ places the given value on all $n$ crossing links in the face and zero elsewhere. Its norm is $\sqrt n$. The curl Gram matrix has norm at most $4d$ by the flat Fourier formula. Each row of $Q$ has absolute sum at most $2d+3$, and a bond occurs in at most $2d$ coarse rows. Hence $\|Q\|\le (2d+3)\sqrt{2d}$. These estimates apply on the real Bloch torus by continuity from the dense momenta of the admitted boxes.

For $S_r(x,l)=(f,g)$ with unit right-hand side, lift $g$ first. Solve for the correction on $\ker Q$, and then for $l$ using $Q^*l=f-Hx$. In 4D,
$$
 \|x\|\le 6+(15\cdot73^2)(1+16\cdot6)<2^{23},\qquad
 \|l\|\le6(1+16\|x\|).
$$
It follows that $\|S_r\|<64$ and $\|X\|<2^{30}$. In 5D the same proof uses $16$ for the flat covariance constant, $1+10\sqrt{242}$ for the tree conversion, and $n=81$. All bounds concern the real momentum at the flat point.

The symbol is a Laurent polynomial. Its inverse is analytic on a neighbourhood of the real torus by compactness and the inverse bound. The entries from (2) and (8) are analytic at external $p=0$. At fixed $p$ their trace per site is a cell momentum sum. The first derivative with one external wave shifts the internal momentum by $p$ or $-p$. Pairing cosine with sine in the sum of Hessians retains opposite shifts. The large-box limit is the integral over the cell Brillouin zone with measure $dk/(2\pi)^d$. This works for rectangular exhaustions, as used in (6). The result $g(p)$ for the child numerator is even and analytic near zero. At $p=0$ the coarse wave is a constant flat connection. Its minimizing lift is $e^{tT/3}$ in direction 2. The site transformation $e^{x_2tT/3}$ takes this lift to one on the cover. In the cell trace the transformation is a unitary change of basis and a shift of momentum for the two charged colours. Periodicity of the integral removes the shift. The pivot mean has length one. Thus $g(0)=0$ and $b^0=-g''(0)/2$ exists in the required order. The argument also gives the absolute coefficient's existence in 4D U(1), in 5D SU(2), and at positive $Y$ on the K7 identity branch. The tree term in 5D still scales by three.

For an exact rational enclosure in 4D one may expand in the external momentum first. Replace differentiated inverses using $X'=-XS'X$. Each term in $-g''(0)/2$ is now the integral of a trace of Laurent polynomial matrices and undifferentiated $X$. Their coefficients are rational or rational multiples of $i$, from (2) and (8). For a real internal momentum replace $X$ by the finite polynomial
$$ X_M={S_r\over64^2}\sum_{j=0}^{M-1}(I-S_r^2/64^2)^j. $$
Diagonalization gives $\|X_M\|\le2^{30}$ and $\|X-X_M\|\le2^{30}(1-2^{-72})^M$. Take the zero Laurent coefficient of the resulting trace to perform its integral exactly. For a term with $a$ inverses and polynomial factors $P_i$, an absolute error bound is
$$ 248\,a\,2^{30a}(1-2^{-72})^M\prod_i \sum_\nu\sum_{uv}
   (|\Re(P_{i,\nu})_{uv}|+|\Im(P_{i,\nu})_{uv}|). $$
This follows by replacing one inverse at a time. Include scalar coefficients in the polynomial factors and sum errors before comparison with $c$. The bound is a finite specification. Its very slow geometric rate makes a direct series at this bound impractical. It has not been summed to a decision. U(1) uses the neutral terms. K7 adds (6). The 5D version uses its dimension and inverse bound in the same geometric series.

**PROVED, the current in the bulk limit.** In (8) the current can be removed *after* taking its two variations and extracting the $p^2$ coefficient. It can be large at a finite momentum, as (10) shows. The following verifies the current cancellation of the outline's RF12c for the block of this row. [RF12c](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L21296-L21322)

For an arbitrary near-flat fine field $B$ put the coarse datum at $M(B)$. Use left exponential frames, the logarithmic normalized row at $M(B)$ and the tree bonds fixed at their values in $B$. All these choices transform by isometries under fine site gauges. In this paragraph let the multiplier $\lambda$ vary independently in the coarse root frames. Let $\Phi(B,\lambda)$ be half the log absolute saddle determinant with the term $-\lambda F''$ included, minus its value with $\lambda=0$ at the same $B$. At zero multiplier this difference vanishes identically in $B$. On a flat identity background its derivative in an independent multiplier at any one row vanishes. In SU(2) that derivative is an invariant colour covector under global conjugation and hence is zero. On the circle $F''$ itself is zero there.

The same one-row derivative vanishes on every constant Cartan lift $B_2=e^{tT/3}$ on the cover. The gauge $e^{x_2tT/3}$ takes it to the identity. The trace for a single multiplier insertion uses a finite-rank insertion and the flat inverse, both transformed by the same isometry. This argument is on the cover, where this gauge is allowed. The real Bloch gap and locality established above identify these traces with the thermodynamic limits and give an analytic mixed kernel at external momentum zero. For example, differentiating a localized trace gives products of bounded inverse symbols at $k$ and $k+p$ with polynomial insertion symbols. The integral is analytic for $p$ in a neighbourhood of zero.

Differentiate the vanishing one-row derivative along the constant lift. The mixed kernel on the constant 2-field is zero at $p=0$. By (2) the fine lift on every residue tends to that constant and differs from it by $O(|p|)$ in its cell amplitude. Therefore the mixed trace on the actual wave and a unit multiplier of opposite momentum is $O(|p|)$ per coarse site. The physical first multiplier is $O(|p|^2)$. The mixed term is $O(|p|^3)$ and the term with two multiplier insertions is $O(|p|^4)$. A second multiplier derivative of the *background branch* would multiply the vanishing one-row derivative. This proves the cancellation in the required order of limits. In a raw row the multiplier is divided by the raw length and the remaining second-row terms with a first row vanish on the tangent fibre. The conclusion is the same. It holds in all three twins, with $Y>0$ for K7.

There is also a shorter lift for evaluating just this bulk coefficient. In the current-free determinant and its measure factors put $a_2^*(x)=e^{ipx_1/3}/3$. It differs from (2) by $O(p^2)$ on every fine residue, since their middle values and their first forward differences agree through order one. The Hessian of this functional at one annihilates the constant 2-field at zero cell momentum, including its pairings with alias fields. To see the latter, its derivative in any localized fine direction is zero at one by global conjugation in SU(2) or charge inversion in U(1). It is also zero on each constant Cartan lift by the same gauge argument for a localized insertion. Differentiate this identity on the lift. The mixed error in replacing (2) by $a^*$ is consequently $O(|p|^3)$ by analyticity, and the quadratic error has order $|p|^4$. Thus the replacement gives the same bulk number. This argument uses the actual response first and preserves (2) in every finite-momentum calculation.

## A complete periodic circle calculation

**PROVED by hand.** On the unrestricted fine torus $(6,3,3,3)$ the complete finite-$p$ U(1) decrement at $p=\pi$ is
$$
                 b^{\rm per}_{\rm U(1)}={2257249\over3633630}>3/5.        \tag{9}
$$
It is also the entire neutral-colour part of the SU(2) calculation on that torus. This is a small periodic example. On any admitted torus tiled by these periods it gives the neutral contribution in the subspace invariant under those period translations. In the parent torus the divisor is its own full coarse volume. Equation (9) uses the two coarse sites of the small torus.

Here is the sum over the remaining modes after the six-variable calculation. Retain the coarse amplitude $11t$. At flat background the straight average $S$ contains the mean in all transverse coordinates. It kills every mode with nonzero transverse fine momentum. Since $Q=S-d_c\sigma$, the coarse row of each such mode is a gradient. A fine gradient with the prescribed root values removes it. Thus the curvatures in these modes have exactly their unconstrained Maxwell covariance. All their closed path sums are unchanged by that gauge correction. They are orthogonal in curl energy to the low transverse modes. For coarse direction 1 the two coarse characters each lift to a flat field, a toron at character $+1$ and a gradient at $-1$. Every path in a given row then has the same angle on that lift. Cancellation of the raw row and its length factor gives zero second variation of the normalized row differential on such a lift. For directions $3,\ldots,d$ the background path differences are zero. Direction 2 and the low transverse 12 curls are exactly the six-variable factor above.

For the extra neutral modes the first derivative of the form and of the neutral row is zero. The current is supported on 2-rows only. Each such row is a mean of closed paths. In the circle the internal path cancels its return, leaving the straight length-three winding at that offset. Its variance in the high transverse modes is independent of its offset by translation invariance of their Maxwell covariance. The current trace is therefore a constant times $\mathbb E D=0$ on each row. Terms with a factor $Q$ vanish on the fibre. This leaves just the cosine in the 12-plaquette Hessian for these modes.

Put $a_i=|e^{ik_i}-1|^2$. The 12 diagonal of the curvature projection at nonzero momentum is $(a_1+a_2)/\sum_i a_i$, by contracting the flat curl with its adjoint on transverse forms. The six possible $a_1$ have values $0,1,3,4$ with multiplicities $1,2,2,1$. Let $h$ count nonzero transverse momenta. Each has $a_i=3$ and mean $a_2=3h/(d-1)$ at fixed $h$. The sum of the high-mode diagonals is therefore
$$
 W_d=\sum_{h=1}^{d-1}{d-1\choose h}2^h
     \sum_{(a,m_a)=(0,1),(1,2),(3,2),(4,1)}
           m_a\,{a+3h/(d-1)\over a+3h}.
$$
In 4D the three terms are $142/7$, $3656/105$, $4168/195$, with sum $34798/455$. The squared fine background difference has mean $(4+4+36)/3=44/3$. The extra contribution to the child second derivative is $-22W_d/3$. Together with $-1336/33$ and the divisor $2\cdot4\cdot11^2=968$ this gives (9). These are finite rational sums. The calculation needs no determinant evaluator.

**Twins and the finite price left for the charged colours.** In 5D SU(2) the neutral value is $(1336/33+22W_5/3)/968$ with the four terms above. For K7 the *full three-colour* difference from Wilson at matched $Y$ on the small 4D torus is $(5\alpha/3)(1424/11+44W_4)/968$. Indeed the neutral insertion from the six-variable factor is $1424\alpha/11$, and that from the extra modes is $3\alpha(44/3)W_4$. The full colour trace multiplies the sum by $5/3$, as in (6). For this finite SU(2) example to lie in the proposed interval, its two charged colours together would have to contribute between $c-1/16-2257249/3633630$ and $c+1/16-2257249/3633630$. This is a different test from the zero-momentum test on the infinite lattice.

## A signed charged sector on the same periodic torus

**PROVED by hand.** On $(6,3,3,3)$ a complete symmetry sector of the two charged colours contributes
$$
                       -{18682\over99099}                                 \tag{10}
$$
to the finite decrement with the same divisor as (9). It includes the minimizing current. It gives the same summand on an admitted torus after restriction to fields periodic with these small periods, before division by the larger coarse volume.

Use the orthogonal representation (1). Take fields odd under reflection of axis 3, odd under reflection of axis 4, and odd under interchange of 3 and 4. The background and its first two jets preserve these symmetries. No coarse vector row has both reflection signs. On a length-three periodic coordinate a site function odd under reflection is a multiple of $s=(0,1,-1)$. A scalar odd on both coordinates is proportional to $s(x_3)s(x_4)$, which is even under interchange. Thus this sector contains neither a site gauge mode nor a coarse row. Both corresponding Jacobian factors are one in this sector.

There are just two transverse profiles. Use $f(x_3)s(x_4)$ on 3-bonds and $-f(x_4)s(x_3)$ on 4-bonds. A reflected positive bond reverses, so $f(0)=f(2)$. Choose $f=(1,1,1)$ or $f=(1,-2,1)$. All other bond components vanish by the scalar argument. The squared norms of these profiles on the nine transverse sites are $N=12,24$. Their transverse Laplacian eigenvalues are $b=3,6$. Their divergence is zero by the same scalar symmetry. Normalize the profiles by $\sqrt N$.

For one charged complex field let $l=0,\ldots,5$, $k_1=2\pi l/6$, $k_2=0,\pm2\pi/3$, $a_l=2-2\cos k_1$. At zero field the form eigenvalue is $a_l+2-2\cos k_2+b$. In the Wilson part only the transverse derivative in direction 2 changes. Its potential becomes $2-2\cos(k_2+2t w_i)$, with $w=(5,3,-3,-5,-3,3)$ on the six sites. Indeed all plaquettes containing a fluctuating link have zero background flux, and the 12-plaquette contains no such link. The two variations of this potential are $4 w_i\sin k_2$ and $8w_i^2\cos k_2$. The mean square is $43/3$. The only nonzero normalized Fourier coefficients of $w$ are $8/3,-1/3,8/3$ at $l=1,3,5$.

The 2-row paths wrap once in axis 2. They conjugate the straight Cartan winding by the internal path. If $u$ is its charged first angle on a mode, the second derivative of the component of $\operatorname{Ad}_{\exp u} T$ along $T$ is $-4|u|^2$. The fine winding angle is $3tw_{3j+t_1}$. Therefore the current has zero first form derivative, and its coefficient in the form at order $t^2$ is $12\sum_j\lambda'_j\mathbb E[w_{3j+t_1}|u|^2]$. For a Fourier mode of norm one, the internal path reads zero unless both offsets 3 and 4 are nonzero. When they are, only the later of these steps reads the field. Its squared modulus is $1/(18N)$ for either profile, independent of order and of the other offsets. There are eighteen sites in directions 1 and 2. The probability of both offsets is $4/9$, the mean of $w_{3j+t_1}$ is $11(-1)^j/3$, and $\lambda'_j=108(-1)^j$. Thus the diagonal of the **second** form derivative from the current is $C_b=1408/(3N)$, namely $352/9$ or $176/9$. Off-diagonal entries of this second derivative do not enter its trace in the flat eigenbasis.

For a rational replay put
$$
 S(u)=\sum_l{1\over u+a_l},\qquad
 P_h(u)=\sum_l{1\over(u+a_l)(u+a_{l+h})}.
$$
The complex determinant includes both real charged colours. Its second derivative for each profile is
$$
 (344/3+C_b)S(b)+2(C_b-172/3)S(b+3)
 -{8\over3}\{128P_1(b+3)+P_3(b+3)\}.
$$
The last term is the square-of-first-derivative trace. Use $a_l=(0,1,3,4,3,1)$ cyclically. Then $S(3),S(6),S(9)=55/42,244/315,649/1170$. The pair $(P_1,P_3)$ at 6 is $(32/315,61/630)$ and at 9 it is $(121/2340,59/1170)$. The two results add to $149456/819$. Reversing sign and dividing by $968$ gives (10).

**Twins.** The circle has no charged colours. Its neutral form on this sector has zero magnetic response. K7 gives precisely (10) for the charged sector because its fourth-order insertion reads the 12 curl, which vanishes on all these modes. In 5D use the same two profiles and sum over $k_5=0,\pm2\pi/3$ as well. Add $2-2\cos k_5$ to each argument $b$ or $b+3$ of $S,P_h$ in the replay. The additional mode normalization divides $|u|^2$ by three and the 5D multiplier is three times larger, so $C_b$ is unchanged. The finite Wilson sum (9) plus (10) prices the entire neutral part and one charged symmetry sector. The remaining charged sectors still contribute to (8).

## Explicit inverse for the remaining charged trace

**PROVED.** The flat inverse $X$ in (8) can be formed without a dense matrix inversion. This applies to every internal momentum of the full 4D problem. Use counting inner products and unitary Fourier transforms on fine and coarse sites. Write $S_0^{\rm str}$ for the mean of the straight three-step sums. Row 1860 gives $Q=S_0^{\rm str}-d_c\sigma$ at one. Let $J$ subtract the root-fixed gradient of the path sums on the chosen trees, then drop the tree bonds. It maps any fine field to its representative with tree bonds zero. Let $V$ put a coarse value on each of the $n$ links crossing its face, zero elsewhere. Thus $QV=I$ and $Vd_c\psi$ is the fine gradient of the extension of $\psi$ constant on each cell.

At coarse $k\ne0$ put $g_\mu=e^{ik_\mu}-1$, let $P_g$ project onto $g$, and put $P_t=I-P_g$. At each fine alias $q=(k+2\pi j)/3$ define $u_\mu=e^{iq_\mu}-1$, $a=u^*u$, and the transverse free covariance $F(q)=I/a-uu^*/a^2$. Define
$$
 K=P_t S_0^{\rm str},\qquad J_0=J-VP_gQ,\qquad
 s_\mu(q)=\prod_i{1+2\cos q_i\over3}\,(1+e^{iq_\mu}+e^{2iq_\mu}).
$$
The straight row on an alias has multiplier $3^{-d/2}s_\mu(q)$. With $D$ the diagonal matrix of $D_\mu=3^{-d}\sum_q |s_\mu(q)|^2/a(q)$, set
$$
 W=D^{-1}-{D^{-1}gg^*D^{-1}\over g^*D^{-1}g}.
$$
The alias with coordinates in $[-\pi/3,\pi/3]$ has nonzero factors, so all $D_\mu$ are positive. Telescoping gives $s_\mu(q)u_\mu=g_\mu\prod_i(1+2\cos q_i)/3$. The longitudinal part of $F$ therefore drops out of $KFK^*$, giving $P_tDP_t$. Multiplication shows that $W$ inverts this matrix on $g^\perp$ and kills $g$. The exact inverse in tree coordinates is
$$
 X=\begin{pmatrix}
 J_0(F-FK^*WKF)J_0^* & J_0FK^*W+VP_g\\
 (J_0FK^*W+VP_g)^* & -W
 \end{pmatrix}.                                                           \tag{11}
$$
Indeed, given coarse data $b$ and a transverse fine field $h$, first impose $Kh=P_tb$. Its remaining longitudinal error is corrected by the pure gradient $VP_g(b-Qh)$. The tree representative is $J_0h+VP_gb$. Completing the square in $h$ gives the covariance $F-FK^*WKF$, the minimizing lift $FK^*Wb$, and the minimum $b^*Wb/2$. Including an arbitrary linear fine source gives both off-diagonal blocks in (11). This derives the inverse for all right-hand sides.

At $k=0$ every nonconstant alias is killed by the straight mean and the coarse gradient is zero. Use $F(0)=0$, $F(q)$ as above on nonzero aliases, covariance $JFJ^*$, zero coarse stiffness, and for the upper-right block use $J$ applied to the constant fine lift of one third of the coarse bond amplitude (with the corresponding unitary volume factors). This keeps the torons and removes the zero-mode singularity. Equation (11) is common to U(1), the three flat SU(2) colours in 4D or 5D, and K7 at matched quadratic stiffness. The differences enter in (8).

For the complete periodic example there are only $k=0$ and $k=(\pi,0,0,0)$. At the alternating momentum $W=(4n/11)P_t$ by (2) on each transverse direction. One can use real-space rational entries for $F$. Its scalar kernels for $a^{-1}$ and $a^{-2}$ are the sums $V_f^{-1}\sum_{q\ne0}\cos(q\cdot x)/a(q)^j$, $j=1,2$. Subtract the fine gradient and its adjoint applied to the second kernel from the componentwise first kernel. Here $\cos(q\cdot x)$ is one of $1,1/2,-1/2,-1$. Equations (2), (8) and (11) now specify the entire finite SU(2) number by additions, multiplications and rational divisions, including the charged sectors outside (10). The full infinite-volume test still needs the integral over all $k$ and the derivative at $p=0$.

## A bulk bound for the complete neutral colour

**PROVED.** For the actual normalized block and the prescribed limit, the 4D compact Wilson U(1) decrement satisfies
$$ b_{\rm n}\le {20\over81}<c-1/16.                                      \tag{12} $$
This is also the complete neutral part of the SU(2) decrement. It includes the compact plaquette Hessian and the dependence of the mean on the fine field. In particular, if the SU(2) test passes, the sum of its two charged colours must exceed $1/12$ in the bulk.

Here is the sign calculation. Let $\mathcal L$ be the flat minimizing lift, the upper-right block in (11). For an ordered pair $\mu\ne\nu$, let $R_{\mu\nu}$ be the row obtained by weighting each signed path sum in the $\mu$ row of $Q$ by $t_\nu^2-2/3$, where $t$ is the offset. A row on a gradient gives the same endpoint difference on every path. Thus $R_{\mu\nu}$ kills every fine gradient. With $\tau$ denoting the trace per coarse site of its $\mu$ diagonal, the contribution from the normalized constraint to the 12 decrement is
$$ {1\over9}\tau(R_{12}\mathcal L+R_{21}\mathcal L). $$
Indeed, the neutral differential of the unit mean is the path differential weighted by the cosine of its angle relative to the output, divided by the length of the mean. Its first variation vanishes. In its second variation the squared relative path angle, divided by the squared coarse curl, tends to $t_\nu^2/9$ on the two active orientations, by (2) and (4). Division by the length centers this squared angle. The sign reverses in the decrement. The neutral current contribution vanishes after division because its first variation is $O(|z-1|^2)$, and the first variation of the neutral second constraint differential is $O(|z-1|)$. Differentiating the mean of phases gives a relative path angle in each term, with this bound on the finite stencil. The inverse bound above justifies the limit. The Wilson cosine contributes the positive amount $3^{d-4}(1-3^{-d})/d$, by the curvature projection used in (6). We prove that the remaining row trace is nonpositive.

In the notation of (11) write $a_i=|e^{iq_i}-1|^2$, $a=\sum_i a_i$, $w_i=1-a_i/3$, $\omega=\prod_i w_i$, $h_i=1+e^{iq_i}+e^{2iq_i}$. Put $A_i=|g_i|^2$, $G_k=\sum_i A_i/D_i$ and $v_i=A_i/(D_iG_k)$. We work at $k\ne0$, which suffices under the integral. Since $R_{\mu\nu}$ kills gradients, its trace sees only $FK^*W$ in (11). On alias $q$ this lift has entries $3^{-d/2}\omega\,\overline{h_i}W_{i\mu}/a$. The fine longitudinal projection vanishes by $h_i(e^{iq_i}-1)=g_i$ and $g^*W=0$.

First take the straight part of $R_{\mu\nu}$. Its weighted window is $-(a_\nu/9)\prod_{j\ne\nu}w_j$. Its product with the lift has factors $\omega |h_\mu|^2 W_{\mu\mu}/a$, apart from positive constants. At fixed other coordinates the sign is the negative of the sum of $x(3-x)/(A+x)$ over the three aliases $x=a_\nu$, with $A=a-x$. All other factors are nonnegative and independent of $x$ since $\mu\ne\nu$. The three aliases have $\sum x=6$, $\sum x^2=18$, by summing the three equally spaced cosines and their squares. Subtract $1/(A+3)$ from every $1/(A+x)$ in this sum. The result is $\sum x(3-x)^2/[(A+x)(A+3)]\ge0$. Thus the straight contribution is nonpositive.

For the internal path, give every direction an independent uniform order parameter on $[0,1]$ and skip zero steps. This gives exactly the specified uniform permutation. Condition on parameter $s$ for step $i$. Every other direction precedes it with probability $s$. Put $B_J(s)=\prod_{j\notin J}(1-sa_j/3)$. The weighted internal row in component $i$ has coefficient $\overline{(e^{iq_i}-1)}\,t_i^\nu$, where
$$
 t_\nu^\nu=-{1\over9}\int_0^1 B_{\{\nu\}}(s)\,ds,\qquad
 t_i^\nu={a_\nu\over27}\int_0^1 s B_{\{i,\nu\}}(s)\,ds\quad (i\ne\nu).
$$
For the first formula the signed step average is $(1-e^{-iq_\nu})/3$ and its nonzero step has weight $1/3$. For the second, the centered offset has zero mean unless direction $\nu$ precedes $i$, when it supplies $-a_\nu/9$. The outgoing and returning internal paths give this row the prefactor $-g_\mu$. In the product with the lift use
$$ g_\mu\sum_i t_i^\nu \bar g_i W_{i\mu}
       =G_k v_\mu\big(t_\mu^\nu-\sum_i v_i t_i^\nu\big). $$
All ordered pairs of distinct axes have equal integrated traces by axis permutations. The tree choice drops out because the centered row kills gradients. Sum over them before estimating. For fixed $\nu$ the sum of the right side over *all* $\mu$ vanishes. Removing $\mu=\nu$ and pairing $(\mu,i)$ with $(i,\mu)$ gives the internal contribution
$$
 -{G_k\over9\,3^d}\sum_{\mu\ne i}v_\mu v_i
       \int_0^1\sum_q{\omega(q)\over a(q)}B_{\{\mu,i\}}(s)\,ds .
$$
In the pairing the two terms proportional to $s(a_\mu-a_i)$ cancel. The alias sum inside the integral is nonnegative. Insert $1/a=\int_0^\infty e^{-ta}\,dt$ and factor over coordinates. In a coordinate with no $B$ factor the sum is $\sum_x(1-x/3)e^{-tx}\ge e^{-3t}\sum_x(1-x/3)=e^{-3t}$, since the linear factor changes sign at three. With a $B$ factor it is $(1-s)$ times that sum plus $s\sum_x(1-x/3)^2e^{-tx}$. Both are nonnegative. This proves the internal sign and (12).

**Twins.** The argument gives $b_{\rm n}\le242/405$ for the neutral colour in 5D SU(2) in coarse units. At K7 in 4D the neutral fourth-order shift is $40\alpha/27$, hence $b_{{\rm K7},\rm n}\le20/81+40\alpha/27$. The charged modes couple through the commutators in (8). Their sum requires a separate estimate. For the $1/12$ test in 4D use $\log3>1+1/12$ from the positive odd-power series for $\log[(1+1/2)/(1-1/2)]$ and $\pi^2<10$. For the latter, $22/7-\pi=\int_0^1 x^4(1-x)^4/(1+x^2)\,dx>0$. Then $c>143/360$ and $143/360-1/16-20/81>1/12$.


**PROVED, a two-sided neutral price.** In fact the complete 4D answer obeys
$$
      {239\over1296}={20\over81}-{1\over16}\ \le b_{\rm n}\le{20\over81}.  \tag{13}
$$
Two estimates give the lower endpoint. In the straight contribution, divide the three-alias sum by its positive unweighted row norm. Its relative change is
$$
 -{\sum x(3-x)/(A+x)\over3\sum(3-x)^2/(A+x)}
 =-{(A+1)g\over3[3(A+3)^2-(A+4)g]},\qquad g=2-2\cos k_\nu .
$$
For replay, the three roots satisfy $x(3-x)^2=g$. Their shifted product is $A(A+3)^2+g$, whose logarithmic derivative gives $\sum 1/(A+x)$. Substitution gives the ratio. It lies in $[-1/8,0]$, since $g\le4$ and $9(A+3)^2-4(11A+20)=9A^2+10A+1>0$. At $k=\pi e_1$, $\mu=2$, $\nu=1$, this ratio is $-4/33$. The same number follows from (2) by weighting the three straight responses $(9,15,9)/11$ by $t_1^2-2/3$ and taking their mean. In general the other aliases supply nonnegative weights that sum, with the three-alias norms, to $D_\mu$. With the transverse projection factor $1-v_\mu$, the averaged straight loss per ordered pair is at most $(d-1)/(8d)$.

To bound the internal loss, order the three one-dimensional aliases by increasing $x$. Their $w=1-x/3$ satisfy $w_1\ge2/3$, $-1/3\le w_3\le0$, $\sum w=1$, $\sum w^2=1$. For each prefix $\sum w\le(3/2)\sum w^2$. For two terms subtract the last term from the full difference to get $-1/2-w_3+(3/2)w_3^2\le0$. Also each prefix satisfies $\sum w^4\ge\frac13\sum w^2$. For two terms this follows by Cauchy and $(w_1^2+w_2^2)/2\ge4/9$. The one- and three-term checks follow from $w_1\ge2/3$ and Cauchy. Summation by parts preserves both inequalities with the decreasing weights $e^{-tx}$.

Put $D_0=3^{-d}\sum_q\omega^2/a$. In the heat integral each factor in $3^{-d}\sum_q(\omega/a)B_{\{\mu,i\}}(s)$ is at most $3/2$ times the corresponding weighted sum of $w^2$. Thus this expression is at most $(3/2)^dD_0$. Also $D_\mu\ge3D_0$, because $|h_\mu|^2=9w_\mu^2$ and the weighted $w^4$ bound applies. In the internal sum use $G_kv_\mu=A_\mu/D_\mu$ and $A_\mu\le4$. After division by $d(d-1)$ its loss per ordered pair is at most $4(3/2)^d/(27d)$. In 4D the two losses are $3/32$ and $3/16$. There are two active orientations and a factor $1/9$. Their joint loss is at most $1/16$, proving (13).

**Twins and the decision left.** Equation (13) bounds the whole compact U(1) Gaussian link. In 5D SU(2) the corresponding neutral interval is $[242/405-13/180,242/405]$. In 4D K7 translate both endpoints of (13) by $40\alpha/27$. Write $b_{\rm ch}$ for both charged colours together in the complete 4D Wilson determinant, in the same measure convention as $b_{\rm n}$. Adding (13) gives two tests for that one unknown.
$$
 \begin{aligned}
 \text{necessary for a pass:}\quad&
 c-1/16-20/81\le b_{\rm ch}\le c+1/16-239/1296,\\
 \text{sufficient for a pass:}\quad&
 c-20/81\le b_{\rm ch}\le c-20/81+1/16 .
 \end{aligned}
$$
Both bounds use the finite block at bare entry. A further rejection test compares the charged pair with two copies of the neutral colour. A pass requires
$$ b_{\rm ch}-2b_{\rm n}\le c+1/16-3(239/1296)=c-53/108. $$
This upper bound is negative. Indeed $\log3<11/10$ from the exponential series through degree five, and $\pi>3$, so $c<121/270<53/108$. Thus the signed difference from the two neutral copies matters even for a sign test. In K7 this particular difference changes by $-160\alpha/81$ at matched $Y$, since (6) shifts the total by $200\alpha/81$ and its three neutral copies by $360\alpha/81$. In U(1) there is only the single neutral colour. The 5D test must include its distinct tree scaling.


## Exact finite-torus replay

**ARGUED, computation specified.** This independent-coordinate replay of (8) returns three rational numbers on the unrestricted $(6,3,3,3)$ torus. They are the complete circle decrement, the complete SU(2) decrement, and the slope in $\alpha$ for K7 at matched stiffness. The first is independently evaluated by hand in (9). Setting $d=5$ constructs the five-dimensional instance and increases the matrix size. Each matrix in the program is multiplied by $3^d d!$. This common factor cancels against the flat inverse. The two translation characters give real blocks of size 248 in 4D. The first derivative interchanges them. Only exact integer and rational arithmetic appears in the replay. The block is a standalone Python 3 program for SymPy 1.14.0. Its two assertions compare the replay with hand results (6) and (9) at finite volume using the insertion sum after (9). Use the standard FINISH numeric lock for a run. The code is supplied as a specification. A machine result would require a Lean certificate before use as proof.

```python
import itertools as it
from collections import defaultdict
from math import factorial
import os
import resource
import sys
import threading

for name in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS",
             "VECLIB_MAXIMUM_THREADS","BLIS_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[name] = "1"
os.nice(10)

def watch_memory():
    scale = 1 if sys.platform == "darwin" else 1024
    timer = threading.Event()
    while True:
        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * scale
        if peak >= 2_000_000_000:
            print("Stopped at the 2 GB memory limit.", file=sys.stderr, flush=True)
            os._exit(75)
        timer.wait(0.25)

threading.Thread(target=watch_memory, daemon=True).start()
import sympy as sp

def finite_step(d=4):
    # The first coordinate has two coarse sites. Each other coordinate has one.
    periods = (6,) + (3,) * (d-1)
    cell = tuple(it.product((-1,0,1), repeat=d))
    den = 3**d * factorial(d)
    def shift(x, j, sign):
        y = list(x)
        y[j] = (y[j]+sign) % periods[j]
        return tuple(y)

    # Delete the root tree. The parent removes the first nonzero offset.
    tree = set()
    for r in cell:
        for j in range(d):
            if r[j]:
                a = list(r)
                if r[j] > 0:
                    a[j] -= 1
                tree.add((tuple(a), j))
                break
    bonds = [(r,j) for r in cell for j in range(d) if (r,j) not in tree]
    loc = {b:i for i,b in enumerate(bonds)}
    size = len(bonds)+d
    def bond_id(x,j):
        r = tuple((v+1)%3-1 for v in x)
        u = loc.get((r,j))
        return None if u is None else (((x[0]-r[0])//3)%2)*size+u

    def path(x, word):
        f, row = 0, []
        for step in word:
            j, sign = abs(step)-1, (1 if step>0 else -1)
            u = x if sign>0 else shift(x,j,-1)
            a = sign*(5,3,-3,-5,-3,3)[u[0]] if j==1 else 0
            e = bond_id(u,j)
            if e is not None:
                row.append((e,sign,2*f+a))
            f += a
            x = shift(x,j,sign)
        return f,row

    flat, neutral, charged, odd, wilson = [defaultdict(int) for _ in range(5)]
    def pair(M,e,g,value,skew=False):
        M[e,g] += value
        M[g,e] += -value if skew else value
    def gram(M,row,weight):
        for e,s,_ in row:
            for g,r,_ in row:
                M[e,g] += weight*s*r

    for x in it.product(*(range(L) for L in periods)):
        for j,k in it.combinations(range(1,d+1),2):
            f,row = path(x,(j,k,-j,-k))
            gram(flat,row,den)
            gram(wilson,row,-den*f*f)
            for i,(e,s,u) in enumerate(row):
                charged[e,e] -= den*f*f
                for g,r,v in row[i+1:]:
                    h = v-u-f
                    pair(odd,e,g,den*s*r*h,True)
                    pair(charged,e,g,-den*s*r*h*h)
    neutral.update(wilson)

    norm_sum = 0
    for cellno in range(2):
        x = (3*cellno,)+(0,)*(d-1)
        for j in range(d):
            c = cellno*size+len(bonds)+j
            v = 11*(-1)**cellno if j==1 else 0
            mu = 4*3**(d-1)*(-1)**cellno if j==1 else 0
            for r in cell:
                steps = [(k+1)*s for k,s in enumerate(r) if s]
                weight = factorial(d)//factorial(len(steps))
                for out in it.permutations(steps):
                    word = out+(j+1,)*3+tuple(-s for s in reversed(out))
                    f,row = path(x,word)
                    D = f-v
                    norm_sum += weight*D*D
                    for i,(e,s,u) in enumerate(row):
                        pair(flat,c,e,weight*s)
                        pair(neutral,c,e,-weight*s*D*D)
                        pair(odd,c,e,weight*s*(u-f),True)
                        pair(charged,c,e,-weight*s*(u-f)**2)
                        if mu:
                            charged[e,e] += 2*weight*mu*D
                            for g,rsg,vv in row[i+1:]:
                                pair(odd,e,g,weight*mu*s*rsg,True)
                                pair(charged,e,g,-2*weight*mu*s*rsg*(vv-u-D))
                    if mu:
                        gram(neutral,row,2*weight*mu*D)

    # Even matrices preserve the two translation characters. The odd matrix interchanges them.
    def component(M,eta):
        a = defaultdict(int)
        for (i,j),v in M.items():
            if i<size and v:
                a[i,j%size] += v if j<size else eta*v
        return sp.MutableSparseMatrix(size,size,{k:v for k,v in a.items() if v})
    def prodtrace(A,B):
        return sum(A[j,i]*v for (i,j),v in B.todok().items())
    X, Y = {}, {}
    ntrace, ctrace, wtrace = 0,0,0
    for eta in (1,-1):
        X[eta] = component(flat,eta).inv(method="DM")
        ntrace += prodtrace(X[eta],component(neutral,eta))
        ctrace += prodtrace(X[eta],component(charged,eta))
        wtrace += prodtrace(X[eta],component(wilson,eta))
    for eta in (1,-1):
        Y[eta] = X[-eta]*component(odd,eta)
    ctrace += 2*prodtrace(Y[1],Y[-1])
    geom = sp.Rational(norm_sum,den)
    divisor = 2*4*11**2
    circle = -(ntrace/2+geom)/divisor
    su2 = -(ntrace/2+ctrace+3*geom)/divisor
    k7_shift_per_alpha = -5*wtrace/divisor
    return circle,su2,k7_shift_per_alpha

circle, su2, k7_slope = finite_step()
assert circle == sp.Rational(2257249,3633630)
W4 = sp.Rational(34798,455)
assert k7_slope == sp.Rational(5,3)*(sp.Rational(1424,11)+44*W4)/968
print(circle, su2, k7_slope)
```


## Ladder update

**PROVED by hand, author only.** The bare coefficient exists, and the same coefficient tests every $y>0$. Equation (2) gives the actual saddle response. Equation (5) evaluates both Jacobians in tree coordinates. Equation (13) encloses the whole U(1) twin and the neutral SU(2) colour in $[239/1296,20/81]$, strictly below the lower margin. The SU(2) charged test is still open. Equations (6) and (7) give a full bulk difference at K7 and a complete small conditional SU(2) value. Equations (9) and (10) are finite, periodic, hand-evaluated checks on the unrestricted trace. Their finite momentum and their weights in a larger volume are explicit. No other provider has checked these new proofs. No machine computation or Lean theorem is used for the stated constants.

**ARGUED.** For FLOOR FL2/FL3b and SU2 S3 the remaining scalar decision is the absolute bulk trace of the two charged colours, combined with the neutral term as in (8) and (13). The real parameter $y$ cannot tune this decision. The finite replay was syntax-checked only. A larger matrix run requires the shared numeric lock under the FINISH rules. Its existing directory is outside the specified scratch scope. The bulk trace has an exact rational truncation rule, but no enclosure at the requested tolerance has been obtained.

**GUESSED in row 1860.** The two repeat prices, $313600$ and $102400$, also depend on the interacting regular and marked returns. For the *bare Gaussian link alone*, the infimum is zero if the bulk test passes, and there is no finite floor if it fails. This row does not select a branch of that alternative.

**CITED. Both band endpoints moved by zero.** At this pin the checked untwisted strong endpoint is $b_*=0.502124603354\ldots$ on the large tori specified in check 1865. The weak endpoint is the finite existential $y_F>2^{2800}$. The earlier $88/201$ in row 1860 predates the last ledger update. [Band ledger, final update](gap-band-ledger-opus.md) · [Check 1865](gap-strong-bigblock-astra62-check-opus.md) · [SU2 ladder](ladders/SU2.md)

RESULT: The ternary bare Gaussian has an exact saddle lift, a $-4/9$ coarse-Jacobian contribution in tree coordinates and a bulk neutral decrement in $[239/1296,20/81]$. The absolute 4D SU(2) charged sum remains open at both proposed floors. Neither band endpoint moved.
