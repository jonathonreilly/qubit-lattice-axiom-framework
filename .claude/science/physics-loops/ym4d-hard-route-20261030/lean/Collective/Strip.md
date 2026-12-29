# Width-one loops at arbitrary periodic aspect

Let the Wilson density on a periodic rectangular lattice be
proportional to $\exp(-\beta\sum_p(1-w_p))$, with normalized
Haar on each link, $\beta>0$, $G=SU(2)$ and $w=\mathrm{tr}/2$.
Write $c(g)=|1-g|$ in unit quaternion coordinates. Take periods
at least three. For any coordinate direction of period n and a
unit edge in a different direction, let $U_{1,k}$ be the holonomy
of their $1\times k$ strip, $1\le k<n$. The hand result is

$$
 \mathbb E c(U_{1,k})^{2r}
 \ \le\ (C_* r k/\beta)^r,\qquad r=1,2,\ldots                 \tag{S1}
$$

with an absolute constant. For example $C_*=16\cdot25^2 e^{1/2}$
works. Hence $\mathbb E\exp(c_0\beta c(U_{1,k})^2/k)\le2$ for
some $c_0>0$ by the series and $r!\ge(r/e)^r$. The period can be
odd, and there is no condition on its size relative to $\beta$
or to the transverse volume.

[Row 1153](../../library/gap-solve6-astra62.md#L344-L358) gives
the fourth moment in the vacuum and explains the periodic bridge
problem. [Row 1955](../../library/gap-gdt-fable.md#L124-L205)
gives the Gaussian factorization and temporal-frame theorem in
the ground state. [Row 1969](../../library/gap-conj-astra62.md#L393-L533)
has the sharper, simultaneous temporal-frame estimate on sufficiently
large even cubic tori at fixed coupling, including thin-loop
consequences. Here we trade its sharp constant and many-link scope
for a degree cutoff at just two vertices. This avoids any size
hypothesis for (S1). The unrestricted trace can be much bigger
than the projected one. We keep the projected denominator throughout.

## 1. The periodic trace

Use the long direction as time. Write x for the array of all
transverse links, in $\mathbb R^{4|E|}$, and let $H=L^2(dx)$
for their Haar product measure. Include no vertex averaging in

$$
 K(x,y)=M(x)\exp(-\beta|x-y|^2/2)M(y),
$$

where M is the half spatial Boltzmann weight. This operator is
positive and trace class by the factorization below. It commutes
with the unitary action of the vertex gauge group $\mathcal G$.
Let P average this action and let $Z=\mathrm{Tr}(P K^n)$.

Multiply the spatial links of each slice at their endpoints by
the temporal transports from slice zero. The Haar Jacobian is
one. All temporal links disappear except for the final holonomies
around the period. In the original product Haar reference, these
are independent Haar at the vertices, so integrating them places
P on the last step. The strip chord in this frame is
$|x_{0,e}-x_{k,e}|$. For a real coordinate $f(x)=a\cdot x$
of that one edge, $|a|=1$, set

$$
 A(z)=e^{zf}K e^{-zf},\qquad
 \ell(B)=Z^{-1}\mathrm{Tr}(B K^{n-k}).
$$

Multipliers are bounded and entire in z. The law of the gauged
array has
$\mathbb E e^{z(f(x_0)-f(x_k))}=\ell(A(z)^k P)$ by telescoping.
A coordinate is read in the fixed temporal frame. The norm of
the four differences is gauge invariant. The complement has
positive length, so $\ell$ is continuous in operator norm.

## 2. Preserving a finite number of derivatives

For m a nonnegative integer let $\mathcal V_m$ consist of polynomials
of degree at most m **in each** of the two endpoint quaternions
of a vertex gauge, constant at all other vertices. These are
functions on $\mathcal G$ with product Haar measure. The restrictions
to the spheres may have relations. Its dimension $d_m\le25^m$
by spanning with products of m choices among one and the four
coordinates at each endpoint. This space is stable under both
left and right translations and complex conjugation.

Let $p_m(g,h)$ be its orthogonal projection kernel. By translation
invariance the diagonal is constant and equals $d_m$ by integration.
Cauchy–Schwarz gives $|p_m(g,h)|\le d_m$. Define

$$
 (C_m u)(x)=\int_{\mathcal G} p_m(1,g) u(gx)\,dg .
$$

Indeed the function $h\mapsto(C_m u)(hx)$ is exactly the orthogonal
projection of $h\mapsto u(hx)$ onto $\mathcal V_m$, by the change
of variable $g\mapsto gh$ and right translation invariance.
The map $u\mapsto[(h,x)\mapsto u(hx)]$ is an isometry by Haar
invariance, so $C_m$ is an orthogonal projection on H. These
equalities hold in $L^2$ by Fubini, or by extension from continuous
functions. Its range consists of functions with those orbit
polynomials. In particular $C_0=P$ and $C_m P=P$.

K commutes with each projection. Multiplication by f raises the
degree by at most one at each endpoint, since the transformed link
is $g_1 x_e g_2^{-1}$ and unit quaternion inversion is real
linear. Thus $A^{(i)}(0)$ sends level j to level $j+i$ by the
product rule. Each derivative of total order at most m, applied
from the invariant end P, stays at levels at most m at every
intermediate step. Consequently

$$
 \left.\partial_z^j \ell(A(z)^k P)\right|_0
   =\left.\partial_z^j \ell((C_m A(z) C_m)^k P)\right|_0,
                         \qquad 0\le j\le m .               \tag{S2}
$$

[Degree.lean](Degree.lean) checks this argument for operator
derivatives, with the level-j additive submonoid consisting
of operators with range in $\mathrm{ran}(C_j)$. The orbit
polynomial realization of the hypotheses is by hand.

## 3. The cost occurs once in an n-th power

For $z=t+is$ set $U=e^{isf}$ and $C=C_m$. Completing the square
translates x by $-ta/\beta$ in the electric part of the kernel
and gives a scalar $\exp(t^2/(2\beta))$. Use the ambient features

$$
 F_x(u)=(2\beta/\pi)^{d/4} M(x)e^{-\beta|x-u|^2},
 \qquad d=4|E|.
$$

Integrating $F_x F_y$ over $\mathbb R^d$ gives $K(x,y)$.
Translate the Gaussian center on the x side alone, keeping
$M(x)$ fixed. The Gram kernel of these translated features with
one another is still K. These feature maps H to ambient $L^2$
are Hilbert–Schmidt since $\int M(x)^2dx<\infty$.
[Shift.lean](Shift.lean) checks the three pointwise identities.

Thus $e^{-t^2/(2\beta)} C A(z) C$ is $L^*R$, where
$L^*L=R^*R=C U K U^* C$. We have

$$
 \|L^*R\|_n^n \le \mathrm{Tr}(C U K^n U^*)\le d_m Z .          \tag{S3}
$$

For the first inequality take orthonormal left and right singular
families $u_i,v_i$ for the nonzero singular values. Each value is
at most $(\|L u_i\|^2+\|R v_i\|^2)/2$. In an eigenbasis $e_j$
of K with eigenvalues $a_j$, the average is $\sum_j w_{ij}a_j$
with weights

$$
 w_{ij}=(|\langle u_i,C U e_j\rangle|^2+
          |\langle v_i,C U e_j\rangle|^2)/2.
$$

Rows sum to at most one. Column j sums to at most $\|C U e_j\|^2$
by Bessel. Apply Jensen to the n-th power, filling unused row
weight at zero. Sum over i. For infinite families use monotone
convergence on the nonnegative spectral sums. The finite argument
is in [Frame.lean](Frame.lean) and [Trace.lean](Trace.lean).
Alternatively Schatten Hölder gives the n-th power trace of
$C U K U^* C$, followed by spectral Jensen on its eigenvectors.

For the second inequality expand C as a single gauge integral.
The scalar trace at g integrates the kernel of $K^n$ between
$x$ and $gx$ with two conjugate unit-modulus multipliers. This
trace identity follows by splitting off one K and pairing two
Hilbert–Schmidt kernels. The original kernel is nonnegative,
so taking absolute values costs at most $d_m$ times the same
integral with unit multipliers and Haar gauge average, which is
Z. This uses both kinds of positivity of K. Bounding C separately
in each of the n kernels would lose the needed exponent.

## 4. Extraction

Use Schatten Hölder on the k tilted factors and the $n-k$
copies of PK, since $(PK)^{n-k}=P K^{n-k}$. Each PK has
n-th power sum Z. From (S3),

$$
 |\ell((C A(z) C)^k P)|
 \le d_m^{k/n}\exp(k t^2/(2\beta))
 \le 25^m\exp(k|z|^2/(2\beta)).
$$

For $m=2r$ apply Cauchy at radius $\sqrt{r\beta/k}$ to this
entire function and use (S2). The derivative is the coordinate
moment. Using $(2r)!\le(2r)^{2r}$ gives the bound
$(4r(k/\beta)25^2 e^{1/2})^r$.
[Periodic.lean](Periodic.lean) combines the degree and analytic
arguments using [Moment.lean](Moment.lean). Finally
$(\sum_{i=1}^4 d_i^2)^r\le4^{r-1}\sum_i d_i^{2r}$ proves (S1).

A separate check for the cost of an antisymmetric perturbation
is [Skew.lean](Skew.lean). For H positive and B skew adjoint,
the midpoints of the singular pairs of $H+B$ have frame bound
one by convexity. Spectral Jensen as above bounds their power
sums. Thus $\|H+B\|_{2p}^2\le\|H\|_{2p}^2+4\|B\|_{2p}^2$ for
integer $p\ge1$, taking positive upper bounds down to the true
norms. This auxiliary estimate is unnecessary for (S3).

## 5. Independent center seams

For the neutral experiment of [Gaussian.md](Gaussian.md), use
(S1) also for a strip contained strictly in a single open half.
For each fixed pair of seam signs combine them outside the strip
by translating the spatial links in the other half. A spatial
strip is unchanged, and internal temporal faces of the chosen
half are untouched. Write B for the pointwise nonnegative half-cylinder
kernel with insertion $F=c(U_{1,k})^{2r}$. Cauchy–Schwarz
at the two cuts bounds the twisted integral by
$\|B\|_2\sqrt{Z_{\rm per}}$. Reflection gives
$\|B\|_2^2/Z_{\rm per}=\mathbb E_{\rm per}(F F^{\rm refl})
\le\mathbb E_{\rm per} F^2$. Thus the normalized neutral moment
is bounded by $8(\mathbb E_{\rm per} F^2)^{1/2}$, using
$Z_{\rm neutral}\ge Z_{\rm per}/8$. This gives (S1) with a
larger absolute constant for these strips. No bound on a
center-charged correlation has been inferred.
