# A two-plane test on Wilson squares and the SU(5) compression

OpenAI Codex, 2026-12-29. Base ffcbeae54. Research note for review.
The finite estimates listed at the end have kernel proofs. The geometry,
the weighted differential estimates and their application here are on paper.

## 1. Scope and result

Use four-dimensional rectangular tori with all periods at least six.
Use the defining representation of SU(n), fixed \(n\ge3\), normalized
product Haar tilted by \(\exp(-\beta W)\), \(\beta\ge1\), and
\[
 D(P)=1-\operatorname{Re}\operatorname{Tr}P/n,\qquad
 W=\sum_p D(P_p),\qquad |x|^2=\operatorname{Tr}(x^*x)/n .
\]
Write \(Q=\|du\|^2+\|\delta u\|^2\), with expectation included in the
norms, for a real one-form on the product of groups. Here \(\delta\)
is the adjoint in that law. Assume the components on links in one
direction \(t\) vanish. The surviving components can depend on every link.

1. **A local negative subspace.** If one plaquette has eigenvalue
   \(-1\) with multiplicity at least two, the Hessian of \(W\) has a
   three-dimensional trial space on 24 links with Rayleigh quotient
   at most \(-2/349\), uniformly over all the surrounding links.
2. **A cutoff bound for all these n.** Fix \(\ell\ge1\) smaller than
   the periods. Let \(W_\ell\) be the maximum mean deficit on strings
   of \(\ell\) consecutive parallel faces translated along an axis in
   their plane. For sufficiently small fixed \(\delta_0(n)>0\), take
   \(\chi=1\) up through \(W_\ell=\delta_0/2\), zero from
   \(W_\ell=\delta_0\) onward and linear between. Then
   \[
                         \|\chi u\|^2\le C_{n,\ell} Q .             \tag{1}
   \]
   This supplies a replacement proof of [2719 (23), §8.2](../ym4d-roadmap-1225/push-20261227/2719.md)
   for \(4\mid n\). The pointwise claim (38) there remains false.
3. **No cutoff for SU(5).** In this dimension
   \[
                          \|u\|^2\le C Q .                         \tag{2}
   \]
   The constant is independent of volume, parity and \(\beta\).

This concerns a compression of a weighted differential operator on
link configurations. The full operator also couples the omitted and
retained directions. Neither (1) nor (2) bounds the physical transfer
spectrum. The distinction is essential in the examples of 2719 §7.

## 2. One negative two-plane

Follow the geometry of [2725 §29](../ym4d-roadmap-1225/push-20261227/2725.md).
Orient the four central edges cyclically. Gauge along a tree to give
them values \(P_1=P_2=P_3=I,\ P_4=P\), and give value \(I\) to the
sixteen connectors to the four copies displaced one step in either
sign of either normal direction. Let \(\Pi\) be an orthogonal projector
of rank two with \(P\Pi=-\Pi\). Take \(v\) in the embedded traceless
skew algebra of this plane. Normalize by \(-v^2=\Pi\), possible for
every nonzero such direction by diagonalization in two dimensions.
The quantities below are divided by the common factor \(2/n\).

Left insert speed \(v\) on each oriented central edge. On the copies
use \(r v,\ r=1/9\). On the four outer parallel edges just across
the coplanar neighboring faces use speed \(s=1/6\) times the transported
\(v\). In the word \(A B C^{-1}D^{-1}\), the speed for \(C\) opposite
\(A\) is \(sD^{-1}vD\). Cyclic trace then leaves just speed
\((1-s)v\). Reversing an oriented link and applying a fixed gauge
are isometries. These are product geodesics.

The central face costs \(-16\) because the four insertions commute
with the central edges and \(P\Pi=-\Pi\). A single insertion costs
at most its squared speed by \(|\operatorname{Tr}(\Pi U)|\le2\).
The four coplanar neighbors and the other five incidents of each
outer link cost at most \(4((1-s)^2+5s^2)\). For each normal copy
there are four shared side faces, one displaced square, and sixteen
single incidents. Indeed two perimeter edges in one plane meet in
just their own square, each outer edge shares just the assigned face,
and a shared face in different planes requires two parallel varied
edges a normal step apart. No two copy planes have this separation.

Write \(Q_j\) for the four edges of one copy and set
\[
 d_j=1-\operatorname{Re}\operatorname{Tr}(\Pi P_j^*Q_j)/2,\qquad
 D=\sum_{j=1}^4 d_j .
\]
The side cost is exactly \((1-r)^2(4-D)\), since both normal
connectors are identity and \(P_j\) commutes with \(\Pi\).

For the displaced square use the **real** matrix inner product
\(\operatorname{Re}\operatorname{Tr}(X^*Y)/2\), writing its norm
as \(\|\cdot\|_2\). At unit speed each of the four diagonal and
twelve ordered cross terms is
\[
 -\operatorname{Re}\operatorname{Tr}(v U v V)/2
       =-\langle U^*v^*,v V\rangle ,
\]
where \(U,V\) split the cyclic word of four \(Q_j\)'s into consecutive
strings, allowing the empty string. The endpoints are unit vectors.
With all \(Q_j\) replaced by \(P_j\) the endpoints agree. Exactly
one of the two strings acts by minus one on the plane, and \(v^*=-v\).

Go from the first endpoint to that common point, then reverse the
replacements leading from the second endpoint to the same point.
On each side replace the factors nearest \(v\) first. Each change
has squared length \(2d_j\). Indeed the already replaced factors
act on \(v\) by signs, the remaining outside factors are unitary and
\[
 \|(Q_j^*-P_j^*)v^*\|_2^2=\|v(Q_j-P_j)\|_2^2
 =\tfrac12\operatorname{Tr}\big(\Pi(2I-Q_jP_j^*-P_jQ_j^*)\big)
 =2d_j .
\]
This argument allows arbitrary motion out of the two-plane by the
actual \(Q_j\)'s. The four steps give squared endpoint distance at
most \(8D\), hence each negative inner product is at most \(-1+4D\).
The whole cost per copy is bounded by
\[
 (1-r)^2(4-D)+r^2(16(-1+4D)+16)=4-68/81 .
\]
Adding the charges gives at most \(-2/81\), at squared speed
\(4+4s^2+16r^2=349/81\). The velocity map is linear and injective
on the three-dimensional algebra. This proves the first assertion.

Write \(B\) for an open neighborhood in SU(n) of the two-minus set.
We can choose it conjugation invariant and small enough that each
such square still gives at least two Hessian eigenvalues at most
\(-d\) on the same patch, with e.g. \(d=1/349\). Otherwise take a
convergent subsequence of the finite patch including all incidental
faces with the plaquette approaching the closed two-minus set and
use continuity of the ordered eigenvalues. No continuous selection
of a two-plane is required.

## 3. From a negative subspace to a weighted estimate

Here is a version of the local index argument of
[2725 §11](astra63-mixed-curvature.md.gz) using translated boxes.
It suffices to have an arbitrarily small relative error. Put
\(K=\nabla^2 W\) in the product invariant frame. The integrated
Bochner formula in 2719 (2) is
\[
 Q(v)=\|\nabla v\|^2+ E\langle v,(\operatorname{Ric}+\beta K)v\rangle .
\]
The formula follows by adding the drift contraction to the unweighted
adjoint, giving the drift derivative in the rough Laplacian and the
action Hessian. Ricci is nonnegative for the bi-invariant metric.
\(K\) has uniformly bounded blocks and finite degree by the face formula.

For the mixed faces \(p\) of §4 with opposite surviving links \(A,C\)
define
\[
 R(v)=\sum_p E{\bf1}_{P_p\in B}(|v_A|^2+|v_C|^2).
\]
For every \(\eta>0\), uniformly in the periods, we have
\[
 R(v)\le\eta\|v\|^2+
             C_{\eta,n}\beta^{-1}\big(Q(v)+\|v\|^2\big).          \tag{3}
\]
There is no boundedness assumption on the coefficients.

**One box.** Restrict the indices of a form \(w\) to links with tails
in a box of side at most \(L\), with arbitrary dependence on the field.
Enlarge the index set to \(\Lambda\) by a fixed margin including the
trials of §2 for any face with \(A\) or \(C\) in the box. Use periodic
images as needed. On the event \(E_L\) that any such face is in \(B\),
the compression \(K_\Lambda\) has two eigenvalues \(\le-d\). On a small
configuration neighborhood freeze two orthonormal eigenvectors at
a center for the two least eigenvalues. Regard them as invariant
product vector fields \(V_1,V_2\) supported on \(\Lambda\). There
\[
 \lambda_{\min}(K_\Lambda)-V_1^2W-V_2^2W\ge d/2 .
\]
Indeed their flows are geodesics and the difference at the center
is at least \(d\). Cover the compact set where the second eigenvalue
is \(\le-d\) in this way. Complete by the open complement and take
a smooth partition with sum of squares one. The functions see only
the finite links needed for \(K_\Lambda\). At fixed \(n,L\) even the
wraparounds give only finitely many local incidence types.

For a form \(z\) on a frozen piece and \(f=|z|\), the pointwise norm,
\[
 \|\nabla z\|^2\ge\sum_{i=1}^2\|V_i f\|^2
      \ge-\beta E[(V_1^2 W+V_2^2 W) f^2].
\]
The first step is metric compatibility (use a regularized norm).
The second follows by expanding
\(\|(-V_i+\beta V_iW)f\|^2\ge0\) and Haar integration by parts.
Thus \(Q(z)\ge\beta d\|z\|^2/2\). Use just \(Q(z)\ge0\) on the
complement. Applying the product rule in the partition and summing
gives
\[
 Q(w)\ge (\beta d/2)E{\bf1}_{E_L}|w|^2-C_{n,L}\|w\|^2 .         \tag{4}
\]
The constant on the main term is independent of \(L\).

**All boxes.** Use every translate of the box with side lengths
\(\min(L,N_i)\) for periods \(N_i\). Let \(w_a\) be \(v\) restricted
to tails in translate \(a\), divided by the square root of the box
cardinality. Then \(\sum_a |w_a|^2=|v|^2\). In the sum of (4) every
bad-face contribution to \(R\) is included, with multiplicity at most
two per link since each surviving link is once \(A\) and once \(C\).
Thus the positive sum on the right is at least \(\beta dR(v)/4\).
On the left the derivative and Ricci terms sum exactly. For each
coupled pair of links the normalized overlap differs from one by
at most \(C/L\). A full-period coordinate has no loss and shifting
an interval by one site loses at most one endpoint. Hence
\(\sum_a Q(w_a)\le Q(v)+C_n\beta\|v\|^2/L\), by bounded degree and
\(2ab\le a^2+b^2\). Choosing \(L\) large proves (3). Marking a union
in each box before (4) was important for the coefficient of \(R\).

## 4. The mixed derivative input

Use the conventions of 2719 §§2,5,8. Set
\[
 P=A B' C^{-1}D'^{-1},\quad x=u_A,\quad y=\operatorname{Ad}_{PD'}u_C,
 \quad J_p=\operatorname{Re}\operatorname{Tr}(xyP)/n .
\]
Here \(B',D'\) are omitted links. Let \(T_p\) be the Hilbert–Schmidt
norm of \(z\mapsto\operatorname{proj}_{\mathfrak{su}(n)}((xz-zy)P)\)
on the real algebra. For \(0\le\chi\le1\) of bounded Lipschitz constant,
including \(\chi=1\), write \(v=\chi u\) and \(M=\|v\|^2\). The inputs
from the **three-derivative** argument of 2719 §8.2 and its localized
tangent test in §5.1 are, for any fixed \(\epsilon>0\),
\[
 \begin{split}
 \|u\|^2&\le C_n\beta Q,\qquad Q(v)\le C\beta Q,\\
 S=\sum_p E\chi^2 T_p^2&\le\epsilon M+C_\epsilon Q .
 \end{split}                                                     \tag{5}
\]
For clarity, the latter estimate does not use the disputed length
inequality. Here is how to obtain it with the stated cutoff.

* The polynomial estimate uses mixed derivatives in the two omitted
  links of orders \((1,1),(2,1)\). The real span of the tested inputs
  includes all traceless complex matrices by the squares of diagonal
  differences and conjugation. Testing both \(z\) and \(iz\) forces
  \((xz-zy)P\) scalar on traceless inputs if all tests vanish. With
  \(z=E_{ij},i\ne j\) its rank is at most two, forcing it to vanish.
  Then \(x,y\) are diagonal and \(x_{ii}=y_{jj}\) for all \(i\ne j\).
  The traces give zero. Compactness and 2719 §§2.3–2.4,8.1 give
  \(\|u\|^2\le C_n\beta Q\). The product rule now gives the second
  estimate, and \(\|\nabla v\|^2\le C\beta(Q+M)\).
* For the last estimate take symmetric tangent differences of step
  \(s=\beta^{-1/2}\) on each omitted link and let \(m_j\) be their
  product applied to the surviving drift, contracted with \(u\) and
  divided by \(\beta s^2\). As in [2725 §12.1](astra63-mixed-curvature.md.gz),
  only that face survives. Pair 2719 (10) with
  \(a_j=\chi^2\chi_p m_j\), where the drift cutoff \(\chi_p\) is one
  for both omitted drift norms below \(K_0\sqrt\beta\) and vanishes
  if either exceeds twice that. Bounded incidence gives
  \(\sum\|a_j\|^2\le CM\) and
  \(\sum\|da_j\|^2\le C_{K_0}\beta(Q+M)\) by differentiating
  \(\chi\chi_p\) times the normalized contraction with \(v\).
  The adjoint sum costs \(C_{K_0}\sqrt{Q+M}\) by the **single**
  divergence in 2719 (8). The shifts of the original \(u\) cost in
  squared sum \(C_{K_0}s^2 Q\) on the upper drift regions by (7),
  since \(du\) contains all omitted derivatives. Thus the three
  terms together cost \(C_{K_0}\sqrt Q\sqrt{Q+M}\). The part removed
  costs \(C K_0^{-2}(M+Q)\) by (3) of 2719 applied to \(v_A,v_C\).
  The Taylor error in passing to the squared tangent norm costs
  \(C\beta^{-1}M\) after using \((a+b)^2\le2a^2+2b^2\).
  Choose \(K_0\), then use Young's inequality and the first line
  of (5). The maximum defining the cutoff in §1 preserves a uniform
  Lipschitz bound. Weak product rules suffice throughout.

Two consequences, writing \(J=\sum_p E\chi^2 J_p\), are
\[
                  R(v)\le\epsilon M+C_\epsilon Q,\qquad
                  2\beta J\le Q(v).                              \tag{6}
\]
The first is (3) and (5). For the second multiply all surviving
components at a given height by a common fair independent sign.
Only the opposite Hessian terms joining consecutive heights change.
Differentiating the face trace gives the cross term \(2\beta J_p\)
before the cutoff. Average nonnegativity over the signs. This is
the first sign test of [the check of 2719 §3](opus56-check-one-form.md).
There is no parity condition.

## 5. Repair of the length step

Here is the algebra needed from [2725 §12](astra63-mixed-curvature.md.gz).
In dimension four, \(P=\operatorname{diag}(1,1,-1,-1), x=iP,y=0\)
gives \(T_p=0\), since \(iPzP\) is Hermitian on skew inputs. The two
lengths differ. Keep this counterexample.

Diagonalize \(P\) with entries \(p_i\). If \(T_p=0\), complexification
of twice the skew part gives, for every traceless complex \(z\),
\[
                 xzP-zyP-P^*zx+P^*yz\quad\text{scalar}.           \tag{7}
\]
On \(E_{ij}\), \(i\ne j\), a third diagonal entry vanishes so the
scalar is zero. The \(j,j\) entry gives
\(p_jx_{ji}+\bar p_j y_{ji}=0\). The off-diagonal lengths agree
entry by entry. Put \(x_{ii}=iX_i,y_{ii}=iY_i\) with real coordinates
and \(a=X-Y,\ b=X+Y\). On \(E_{ii}-E_{jj}\) the third diagonal
entry again vanishes, giving \(\operatorname{Im}(p_i)a_i=0\).
The \(i,j\) entry on \(E_{ij}\) gives
\[
            (p_i p_j-1)(a_i+a_j)+(p_i p_j+1)(b_i-b_j)=0 .         \tag{8}
\]
The coefficients are orthogonal over the reals so both terms vanish.
The same separate equations at equal indices follow from the diagonal test.

If some \(a_i\ne0\), then \(p_i\) is real, and any nonreal \(p_j\)
would force \(a_j=0\) and \(a_i+a_j=0\), impossible. If all signs
are positive, \(b\) is constant and has trace zero. If just one sign
is negative, \(a\) takes opposite values on the two classes, so
trace zero forces \(a=0\) for \(n\ge3\). Thus away from the two-minus
set \(a=0\) or \(b=0\), and \(|x|=|y|\).

On the compact set \(P\notin B,\ |x|^2+|y|^2=1\), continuity gives,
for every \(\rho>0\),
\[
 (|x|-|y|)^2\le\rho(|x|^2+|y|^2)+C_\rho T_p^2 .
\]
Indeed the closed set where the left side is at least \(\rho\) after
normalization has a strictly positive minimum of \(T_p\) if nonempty.
By homogeneity, (5), (6) and the trivial length bound on \(B\),
\[
 Z=\sum_p E\chi^2(|x|-|y|)^2\le\epsilon M+C_\epsilon Q            \tag{9}
\]
for arbitrary \(\epsilon>0\). Choose \(\rho\) first and then choose
the errors in (5),(6) small enough for its constant.

At \(P=I\) the tangent map is \([x+y,z]/2\). The center of the algebra
is zero. Perturbing this map using \(|P-I|^2=2D(P)\) gives
\[
 |x+y|\le C_n(T_p+\sqrt{D(P)}(|x|+|y|)).
\]
Write \(y=-x+(x+y)\), replace \(P\) by \(I\) in the main term of \(J_p\)
and apply Cauchy–Schwarz and Young's inequality. Using
\(|y|\le |x|+\big||y|-|x|\big|\) and \(D(P)\le2\) gives
\[
 J_p\ge\tfrac12|x|^2-C_n\big(T_p^2+D(P)|x|^2+(|x|-|y|)^2\big).
\]
For the cutoff of (1) the strings give
\[
 \sum_p E \chi^2 D(P)|x|^2\le2\delta_0 M+4\ell^2 Z .              \tag{10}
\]
Along one line put \(b_j=|v_{A_j}|\). For each \(0\le k<\ell\) use
\(b_j^2\le2 b_{j+k}^2+2(b_j-b_{j+k})^2\), multiply by \(D_j\)
and sum. The second term costs at most \(4k^2\) times the sum of
squared jumps by telescoping and Cauchy–Schwarz. On averaging over
\(k\), the first uses the backward strings when \(\chi\ne0\).
Integrate and sum the lines. Now
\[
 M/2\le J+C_n\big(S+2\delta_0 M+(1+4\ell^2)Z\big).
\]
Choose \(2C_n\delta_0\le1/8\), then choose the errors in (5),(9)
so the remaining relative cost is at most \(1/8\). Since \(J\le C Q\)
by (5),(6), this proves (1).

## 6. Why SU(5) needs no string cutoff

Set \(\chi=1\). We claim that \(P\notin B,\ T_p=0\) imply
\[
                         J_p\ge(3/10)|x|^2.                       \tag{11}
\]
Here are details using only the exact linear equations.

* If \(x_{ki}\ne0\) for \(k\ne i\), then for every \(j\) different
  from \(k,i\), the \(k,j\) entry of (7) on \(E_{ij}\) gives
  \(x_{ki}p_j+\bar p_k y_{ki}=0\). Comparison with the diagonal
  equation \(x_{ki}p_k+\bar p_k y_{ki}=0\) on \(E_{ik}\) forces
  \(p_j=p_k\). Skew symmetry gives \(p_j=p_i\) as well. Thus \(P\)
  is scalar, say \(pI\). Now \(y_{ki}=-p^2 x_{ki}\) and the same
  equation on the reversed pair implies \(p^2=\bar p^2\).
  As \(p^5=1\), \(p=1\). At \(I\), \(y=-x\) and \(J_p=|x|^2\).
* Otherwise both arrays are diagonal. If \(a\ne0\), all signs are
  real as in §5. With both signs, all entries on each class are
  constant and opposite across the two classes, impossible for
  nonzero traceless \(a\) in odd dimension. With just one sign,
  determinant one gives \(P=I\).
* It remains that \(x=y\) is diagonal and nonzero. Then \(b\) is
  nonconstant. Choose two distinct values. Between their classes
  \(p_i p_j=-1\) by (8). Hence each class has a single eigenvalue.
  A third value would force the first two eigenvalues equal and
  their square \(-1\). Even two classes with equal eigenvalues would
  give the same conclusion. In either case all eigenvalues would be
  \(i\) or all \(-i\), impossible in SU(5). Thus there are two
  classes, with eigenvalues \(r,-\bar r\) and \(\operatorname{Re}r>0\).
  Let the multiplicities be \(k,m\) respectively. Write \(x=y\)
  with values \(iA,iB_0\), so \(kA+mB_0=0\).
  The determinant gives \(r^k=(-r)^m\). For \(k=1\), \(r^3=1\)
  forces \(r=1\) in the right half-plane, giving four minus signs.
  For \(k=2\), \(r=-1\) is impossible. For \(k=3\), \(r=1\) gives
  two minus signs. The only allowed case is \(k=4,m=1\), with
  \(r^3=-1\) and \(\operatorname{Re}r=1/2\). Therefore
  \[
            5J_p=(m B_0^2-k A^2)/2
                   =(3/10)(k A^2+m B_0^2).
  \]
This proves (11), including the zero pair.

On the normalized compact set outside \(B\), the lengths at a zero
of \(T_p\) agree. Thus \(J_p\ge(3/20)(|x|^2+|y|^2)\) there at
those zeros. Reducing the constant and bounding the complement of
a neighborhood of the zeros gives, on **all** fields,
\[
 J_p\ge(3/40)(|x|^2+|y|^2)-C T_p^2
                    -C{\bf1}_{P\in B}(|x|^2+|y|^2).
\]
Sum and use (5),(6) with sufficiently small errors. This yields
\(3M/40\le J+C'Q\) while \(J\le Q/(2\beta)\). This proves (2).
Smooth approximation extends the estimates to the restricted form
domain (finite product, smooth positive density). Real and imaginary
parts give the same complex bounds.

## 7. Limits and checks

For comparison, \(P=iI\) in SU(4) with \(y=x\ne0\) gives \(T_p=J_p=0\).
In SU(6) take \(r=e^{i\pi/4}\), \(P=\operatorname{diag}(r,-\bar r I_5)\)
and \(x=y=i\operatorname{diag}(-5,I_5)\). Then \(\det P=-r^{-4}=1\).
The commutator with a tangent input only has cross-block entries,
and multiplication on the right by \(P\) makes it Hermitian. Thus
\(T_p=0\) yet \(J_p/|x|^2=-(2/3)\cos(\pi/4)\). Neither example has
a minus eigenvalue. They rule out simply repeating (11) using only
the two-minus exclusion. They say nothing about whether those fields
carry much norm, nor about the truth of (2) for these groups.

**A configuration attaining the trial bound.** In coordinates \(0,1,2,3\)
use a central square in the first two axes at the origin. Take a matrix
\(P\) with the two-minus property of §2. All positive links are identity
except those in direction 1 with tail \(x_1=0,\ x_0=0,-1,-2\), where
they are \(P^*\). This gives the same central square in each parallel
copy. All the shared sides and the single incidents are flat for
periods at least six. Thus the specified trial has quotient exactly
\(-2/349\). This does not optimize over other trials.

[Direct check](heat-check/negative_plane.py) enumerates geometric
squares and differentiates the products to order two, without using
the four-step bound. It checks incidence counts and the trial on
sampled surroundings for sides 5, 6 and 8 at \(n=4,5,6\), plus
equality on the sheet for 6 and 8. On side 5 the return sheet meets
one outer edge, so equality fails there.

**Lean boundary.** [NegativePlane](../lean/heat/NegativePlane.lean)
proves the four-step estimate and the patch inequality from the unit
path data. [TangentException](../lean/heat/TangentException.lean)
proves separation of the factors of (8), the two-class and scalar
implications, the diagonal alternative, the dimension-five determinant
test and the two-block pairing. [WilsonStrings](../lean/heat/WilsonStrings.lean)
proves the finite sign bound from nonnegativity on all signs, telescoping
and the string estimate used in (10). The link-to-path construction,
the derivation of the matrix-unit tests, the differential and compactness
arguments, and the complete statements (1),(2) are **not** kernel verified.
See [the log](../parts/gap--heat.md) for verification details.
