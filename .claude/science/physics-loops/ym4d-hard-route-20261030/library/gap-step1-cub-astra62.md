# Repo search

Row 2032, base `29ac9a1ff`. The lead's November 8 search covers main and the
open YM4D branches. Its vacuum bookkeeping and witness hits concern other
obligations. The row-specific prior file is absent at this pin.
The open registry has no STEP-1-cub entry.
I searched main at `8b11ae2bb9` and refs `pr/10114`, `pr/10133`,
`pr/10134`, `pr/10141`, and the snapshot `pr/10144` outside this lane for STEP-1-cub, CUB-SEED,
cubicDefect, and cubic pressure defect. No match. The nearby hits inside
this checkout have distinct scopes. [Lead's search](prior/repo-search-2026-11-08.md)

- Rows 1143, 1145 and check 1146 give the periodic saddle and its determinant.
  Codex Astra, row 1827, (8)–(13), already gives a **single-trace** coefficient at every
  fixed aspect, including one. Its final purity subtraction uses aspect 512.
  Gemini Neon, row 1826, uses a running-coupling argument. Claude Opus,
  check 1831, distinguishes the orders of limits and records the checks.
  [Single-torus calculation](gap-step1-astra62.md) · [Check](gap-step1-check-opus.md)
- Rows 1830, 1864/1875 and 1876/1884 concern a neutral, two-period trace.
  Row 1949 gives Gaussian domination for the Wilson plaquettes. Re-check
  2023 corrects its citation of row 1860. Neither row supplies a signed
  cubic step. Re-check 2022 explains the scope of twin comparisons.
  [Reopened uniform question](gap-obscheck-weak-astra62.md) · [Twin rule](gap-obscheck-strong-astra62.md)
- Claude Fable, row 1930, and check 1932 give the cubic consumer. See
  `ym4d-term/GapChain/CubicSeed.lean` 144–151, 170–172 and
  `lean/gapchain/GapChain/TheoremS.lean` 673 for the earlier factor-two defect.
  Rows 1934–39 treat wrapping histories. Claude Fable, row 2029, proposes this calculation.
  I found no second assignment in FINISH, open-core, l17c or the registry.
  [Cubic consumer](gap-term-repair-fable.md) · [Proposal](gap-weak-reopen-fable.md)

## Question

Use the shifted Wilson action and Haar probability. Write $F_d(n)=\log Z(n^d)$,
$Q=q^d$, $\Phi_{q,d}(n)=QF_d(n)-F_d(qn)$. For any function $f$ put

$$
 Df=Q[f(LN)-f(N)]-[f(qLN)-f(qN)].                         \tag{1}
$$

Thus $DF_d$ is the change of the defect. A negative change helps CUB.
In four dimensions $N=2L^{m+K}$, $q=L^i\ge256$, $m\ge1$, and $L$ is
odd and greater than 11. The four arguments in (1) are the bare sides of
$T_m,T_{m+1},T_{m+i},T_{m+i+1}$ at the same cutoff. Take $g$ to zero
at each fixed $N,q,L$ first. Allow $N$ to grow only after extraction.
Use $\beta=4/g^2$ for SU(2). The account uses $g_{\rm SA}=1/\sqrt\beta=g/2$.
For compact U(1) write $\beta=1/e^2$.

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as authors
of their text, define these boxes and this density in CA-I 405–421, 452–480.
The outline, 3986–4004 and 21064–21092, treats the response of a background
action. At 31941–31953 it says “Gaussian integration alone does not
establish it.” CA-I 3898–3927 credits Tadeusz Bałaban's CMP 109 and 116
papers for the coupling law. CA-I 56425–56441 records its incomplete
step. Those statements do not evaluate (1). The index points to them in
outline chunks 04, 19 and 29, and CA-I 4.12–4.19 chunk 11.
[Outline](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L3986-L4004) · [Account](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L405-L421)

## The four-dimensional interaction coefficient

**PROVED from row 1827's single-trace formula.** In its convention $k_n$ is
the coefficient of $g^2\log(1/g)$ in the power-normalized periodic mass,
divided by the coefficient of its leading $\log(1/g)$. Equivalently it is
the $g^2(\log(1/g))^0$ coefficient of $F_4(n)$ in the expansion ordered
by powers and then logarithms. Other terms, including inverse logarithms,
can precede it. At fixed $N$ the exact answer is $Dk$, with the four
values computed by row 1827, (8)–(10). Its (13) at aspect one gives

$$
 k_n=c_{\rm vol}n^4-\frac{11}{8\pi^2}\log n+c_1+r_n,\qquad r_n\to0.
$$

The volume cancels already in $Qk_n-k_{qn}$. Constants cancel in (1).
Each log increment is $\log L$. Therefore

$$
 Dk=-\frac{11(q^4-1)}{8\pi^2}\log L+Dr.                    \tag{2}
$$

For fixed $q,L>1$, $Dr\to0$. Thus the coefficient is strictly negative
on every sufficiently large fixed cube. In $g_{\rm SA}^2$ units the limit
is $-11(q^4-1)\log L/(2\pi^2)$. Formula (2) is an iterated-limit result.
The finite-box determinant also changes at order $g^0$.

**CITED, scope of (2).** Row 1827 gives a hand derivation of (13), including
convergence of the finite part. Boundedness of that part alone would not
give (2). Check 1831 confirms the coefficient and leaves the based-ghost
term, the cancellation of the apparent $n^2$ term, and parts of the slice
argument unverified. The exact finite prescription is as follows. Near a
central flat configuration use the quaternion link with vector part $b/2$.
Write $b=B+w$ with $B$ constant and $w$ transverse of mean zero. Write
$A=4\sum_p(1-\operatorname{tr}U_p)$, $H=A_{ww}(0,0)$ and $j$ for the
Haar density times the based gauge Jacobian. Let $z$ be a centred Gaussian
with covariance $H^{-1}$.
At the origin evaluate
$$
 b_*=\mathbb E\left[\frac{j_{ww}[z^2]}{2j}
 -\frac{j_w[z]A_{www}[z^3]}{6j}
 -\frac{A_{wwww}[z^4]}{24}+\frac{A_{www}[z^3]^2}{72}\right].
$$
Here $[z^s]$ inserts $s$ copies of $z$. Define
$a(B)=j(B,0)\sqrt{\det H/\det A_{ww}(B,0)}/j(0,0)$ and take its
homogeneous quartic part $a_4$.
Average it over colour and coordinate rotations. Write the result as
$\alpha(\operatorname{tr}XX^t)^2+\gamma\operatorname{tr}((XX^t)^2)$
on a $3\times4$ matrix $X$. Then
$k_n=b_*+(3\alpha-9\gamma)/n^4$. This uses row 1827's angular
logarithmic residues. The regular flat locus contributes no log.
The finite prescription is rational in lattice units. Equation (2)
keeps its finite-size remainder explicitly.

**PROVED, cubic simplification.** Only three determinant derivatives are
needed per size. Let $u,v,w$ be the coefficients of $t^4$ in $a(tB)$.
For $u$ use one active link direction with colour vector $e_1$.
For $v$ use two active directions, both with colour $e_1$.
For $w$ use two with colours $e_1,e_2$. In each case set all other
directions to zero. Then
$$
 k_n=b_*+\frac{-8u+6w-13v/4}{n^4}.                              \tag{2a}
$$
Indeed invariance under signed axis permutations and colour rotations
leaves three quartics. They are $T_1=\sum_i|B_i|^4$,
$T_2=\sum_{i<j}|B_i|^2|B_j|^2$, and $T_3=\sum_{i<j}(B_i\cdot B_j)^2$.
Each axis must occur an even number of times. For two colour vectors
the scalars of bidegree $(2,2)$ are spanned by their two pairings.
Thus the three multipliers are $u,w-2u,v-w$. Reflection of one axis
in the averaged gauge sends its constant link to its inverse. Gauge
fixing and Haar factors respect that reflection. With
$U=(\operatorname{tr}XX^t)^2$, $W=\operatorname{tr}((XX^t)^2)$, the
rotation mean of one $|X_i|^4$ is $(U+2W)/(4\cdot6)$. To verify this,
the invariant fourth moment of a unit vector has three equal pairings.
Tracing two index pairs fixes each weight to $1/[4(4+2)]$.
Thus the log residues of $T_1,T_2,T_3$ are respectively $-5/2,11/4,-13/4$,
using $2T_2=U-T_1$, $2T_3=W-T_1$. This proves (2a).
For an individual finite box let $B_n=4n^4 b_*-32u+24w-13v$.
The sign of its interaction step is the sign of the rational number
$Q^2 B_{LN}-Q^2L^4 B_N-B_{qLN}+L^4 B_{qN}$.
This follows on multiplying $Dk$ by $4QN^4L^4>0$.

## The actual fixed-box weak limit

For $d=4,5$, put
$$
 \lambda(p)=2\sum_{j=1}^d(1-\cos p_j),\qquad
 P_d(n)=\prod_{m\in(\mathbb Z/n)^d,\ m\ne0}\lambda(2\pi m/n).
$$
The product is positive. It is also an integer, the coefficient of $t$
in $\det(tI+\Delta)$ for the integer graph Laplacian. The Fourier
characters diagonalize $\Delta$ and the constant character spans its kernel.
Define
$$
 R_d=\frac{P_d(LN)^Q P_d(qN)}{P_d(N)^Q P_d(qLN)} .
$$

**PROVED from the cited saddle formulas.** At fixed $N,q,L$, the three
limits of $DF_d$ as the bare coupling goes to zero are exactly

| Model | Fixed-box limit |
|---|---|
| 4D SU(2) | $6(Q-1)\log L-3\log R_4$ |
| 4D compact U(1) | $2(Q-1)\log L-\log R_4$ |
| 5D SU(2) | $\frac{45}{4}(Q-1)\log L-\frac92\log R_5$ |

The five-dimensional twin uses $Q=q^5$ because
$(qn)^5=q^5 n^5$. Retaining $q^4$ there would leave a bulk pressure.
The sign at any specified integer input also has an exact test. In 4D
the step is negative precisely when $R_4>L^{2(Q-1)}$. In 5D it is
positive precisely when $R_5^2<L^{5(Q-1)}$. The test uses only integers
after clearing the positive denominators.

For 4D SU(2), rows 1143 and 1145, (5), give the following equivalent as
$\beta\to\infty$ at fixed $n$, with $V=n^4$.
$$
 Z_4(n)\sim C A^V\beta^{-(9V-3)/2}\log\beta\,
                 V^{3/2}P_4(n)^{-3}.
$$
The noncommuting winding integral at a central flat tuple produces
$\log\beta$. Thus $\Phi_{q,4}(N)=(Q-1)[(3/2)\log\beta+\log\log\beta]+O_{N,q}(1)$.
The defect itself exceeds the CUB threshold at sufficiently weak bare
coupling on any one fixed cube. Both singular terms cancel in $DF_4$.
Row 1827, (7) and its preceding single-torus
formula, give $C_5 A_5^V\beta^{-6V+9/4}V^{9/4}P_5(n)^{-9/2}$ in 5D,
$V=n^5$. Its five-winding integral is finite. All constants are independent
of side. In (1) every bulk and constant term cancels. The remaining powers
of $n$ and the primed determinants give the first and third entries.

Here is also a direct measure count for the abelian entry and a check of the
5D prefactor. Gauge a spanning tree to one. Adjoin $d$ unit seam forms to the
based gradients, to parametrize the compact cycle angles. Complete the
result to link coordinates with the remaining unit edges, omitting one
wrapping edge per direction. Use a coordinate tree with no wrapping edge.
The tree minor of the based gradient matrix is unimodular by stripping
leaves. On the $d$ omitted edges the seam minor is the identity.
The full change of basis thus has determinant of modulus one. The
gradient volume squared is $P_d(n)/V$. Indeed a Laplacian cofactor is
$P_d(n)/V$ by its constant normalized zero eigenvector. Each seam
projects off gradients to the constant one-form of length $\sqrt V/n$ because
the difference is the gradient of a sawtooth on the circle. The projected
seams are orthogonal. The squared volume of the remaining columns after
both projections is therefore $1/[P_d(n)V^{d-3}]$. The transverse curl
square has eigenvalue $\lambda(p)$ with multiplicity $d-1$ at $p\ne0$.
This follows since the Fourier curl is exterior multiplication by
$(e^{ip_j}-1)_j$. Combining these volumes gives the one-colour Gaussian
factor $V^{(d-3)/2}/P_d(n)^{(d-2)/2}$. For U(1) the flat cycle angles
integrate over a torus of constant Haar volume. Its normal Gaussian has
$(d-1)(V-1)$ coordinates. Compactness bounds the action away from zero
off a neighbourhood of flat links. Laplace expansion in that neighbourhood
therefore gives the middle entry. For SU(2) in 5D the three colours cube
this factor. The five quartic winding variables rescale by
$n/V^{1/4}$ in each of three colours, giving $V^{-3/4}$ in total.
Thus the power of $V$ in the third entry is $3-3/4=9/4$.

## The sign of the finite lattice contribution

**PROVED.** Write $h_d$ for the mean of $\log\lambda$ on the Brillouin
torus. There are constants $c_d$ and $\kappa_d>0$, independent of $n$, such that
$$
 \log P_d(n)=h_dn^d+2\log n+c_d-\kappa_d/n^2+O_d(n^{-4}),\qquad d=4,5.       \tag{3}
$$
Row 1145, (6), gives the 4D formula through $o(1)$. The signed correction
is needed because the first three terms cancel in the 4D Gaussian step.

Put $P(x)=\sum_j x_j^4-3|x|^4/(d+2)$ and
$G_d=\Gamma(d/2-1)/(4\pi^{d/2})$. The exact coefficient is
$$
 \kappa_d=\frac{G_d(d-2)d(d+2)(d+4)}{12}
       \sum_{z\in\mathbb Z^d\setminus\{0\}}\frac{P(z)}{|z|^{d+6}}.        \tag{4}
$$
The absolute sum converges, since its summands are $O(|z|^{-d-2})$.

*Derivation of (3).* Use normalized torus Fourier coefficients.
At zero, put $u=|p|^2$. Taylor's theorem gives
$$
 \log\lambda(p)=\log u-\frac{\sum_j p_j^4}{12u}+O(|p|^4).
$$
The derivative of order $k$ of the last remainder is $O_k(|p|^{4-k})$.
To see this, put $p=r\omega$ in the convergent cosine series, divide by
$r^2$, and expand the logarithm uniformly for $\omega$ on the unit sphere.
Periodize the two functions
$$
 E(p)=-\int_1^\infty e^{-tu}\frac{dt}{t},\qquad
 B(p)=-\frac{\sum_jp_j^4}{12}\int_1^\infty e^{-tu}\,dt
$$
over translations by $2\pi\mathbb Z^d$. All nonzero translates are smooth
near the origin. Locally $E-\log u$ is smooth, since its derivative in $u$
is $(e^{-u}-1)/u$. Also $B+\sum p_j^4/(12u)$ is smooth. Give $B$ its
continuous value at zero. After subtracting $E,B$ and a smooth function,
the local remainder therefore satisfies the displayed derivative bounds.

For $E$, write $\Theta(t)=\sum_{k\in\mathbb Z^d}e^{-4\pi^2t|k|^2}$
and $H(t)=\Theta(t)-(4\pi t)^{-d/2}$. The primed grid sum less $n^d$
times the torus mean equals
$$
 \int_1^\infty(\Theta(t)-1)\frac{dt}{t}
 -\int_{1/n^2}^\infty(H(s)-1)\frac{ds}{s}.
$$
Indeed the full grid lifts to $2\pi\mathbb Z^d/n$, and omitting its
origin removes the whole $2\pi\mathbb Z^d$ fibre. Integrate first up to
a finite upper limit. Gaussian integration gives the mean, and the displayed
differences are integrable at infinity. By the Fourier series of the
periodized Gaussian, $H(s)=(4\pi s)^{-d/2}\sum_{k\ne0}e^{-|k|^2/(4s)}$.
At zero it tends to zero exponentially in $1/s$. Thus the expression
equals $2\log n$ plus a constant up to an exponentially small error.

For $B$, Fourier transformation of the same Gaussian gives at $x\ne0$
$$
 \widehat B(x)=-\frac1{12}\sum_j\partial_{x_j}^4
             \int_1^\infty(4\pi t)^{-d/2}e^{-|x|^2/(4t)}\,dt .
$$
Extending the integral down to zero changes these derivatives by
$O(e^{-c|x|^2})$ for $|x|\ge1$. Substitute $v=|x|^2/(4t)$ in the full
integral to get $G_d|x|^{2-d}$. Four derivatives and summation give
$(d-2)d(d+2)(d+4)P(x)/|x|^{d+6}$ for $\sum_j\partial_j^4|x|^{2-d}$.
The full grid sum less the bulk equals $n^d\sum_{z\ne0}\widehat B(nz)$.
Omitting the origin changes only a constant. This proves (4) with the
minus sign in (3).

For the remaining function the Fourier coefficients away from its smooth
part are $O((1+|x|)^{-d-4})$. On a smooth annulus of radius $r$ use
the smaller of $Cr^{d+4}$ and $C_k r^{d+4}(r|x|)^{-k}$, from integration
by parts. Sum dyadic annuli on both sides of $r=|x|^{-1}$ with $k>d+4$.
The Fourier series is absolutely convergent. The full grid discrepancy
is consequently $O(n^{-4})$. Removing its origin changes a constant.
This proves (3).

*Sign of (4).* The polynomial $P$ is harmonic since
$\Delta\sum_jx_j^4=12|x|^2$ and $\Delta|x|^4=4(d+2)|x|^2$.
Set $\vartheta=\sum_{k\in\mathbb Z} e^{-t k^2}$, $u_j=\sum_k k^j e^{-tk^2}$.
Independence of the coordinate sums gives
$$
 \sum_z P(z)e^{-t|z|^2}
 =\frac{d(d-1)}{d+2}\,\vartheta^{d-2}
           (\vartheta u_4-3u_2^2).
$$
For $t\ge\pi$, $u_4\ge u_2>0$ and $u_2\le 2\sum_{k\ge1}k^2/16^k
=544/3375<1/3$. Here $\pi>3$ follows from the inscribed hexagon and
$e^3>16$ follows from the first five exponential terms. The last sum
comes from twice differentiating the geometric series. Thus the bracket
is positive. For $0<t<\pi$ take the Fourier series of the Gaussian
multiplied by $P$. It gives the same sum at $\pi^2/t$, times
$(\pi/t)^{d/2+4}>0$. Differentiating the Gaussian Fourier transform four
times proves this identity. All trace contractions vanish by harmonicity,
and $i^4=1$. Finally integrate against
$t^{(d+6)/2-1}/\Gamma((d+6)/2)$. Absolute convergence of (4) permits
termwise integration. This proves $\kappa_d>0$.

Put $A_d=(q^d-q^{-2})(1-L^{-2})\kappa_d>0$. Substitution in (1) now gives

| Model | Actual fixed-box weak limit, then large $N$ at fixed $q,L$ |
|---|---|
| 4D SU(2) | $-3A_4/N^2+O_{q,L}(N^{-4})$ |
| 4D compact U(1) | $-A_4/N^2+O_{q,L}(N^{-4})$ |
| 5D SU(2) | $+\frac94(q^5-1)\log L-\frac92 A_5/N^2+O_{q,L}(N^{-4})$ |

All signs in this table hold for every sufficiently large **fixed** $N$,
then all sufficiently small couplings depending on that $N,q,L$. The
5D positive step is already of order $g^0$. Its coefficient follows by
subtracting $2(9/2)$ from $45/4$ in the single-torus logarithm.

The 5D sign really can change before the size limit. As a finite check,
take $N=3$, $q=L=2$. Here $P_5(6)^{66}>2^{155}P_5(3)^{64}P_5(12)^2$,
so the fixed-box weak step is negative. To check the integers, each
one-axis eigenvalue at side 12 is $a+b\sqrt3$. Its list with multiplicity
is $0,4$ once each and $1,2,3,2-\sqrt3,2+\sqrt3$ twice each, from the cosine
at multiples of $\pi/6$. At side 6 the list is $0,4$ once and $1,3$
twice. At side 3 it is $0$ once and $3$ twice. Sum five axis eigenvalues
and omit the all-zero tuple. Conjugation permutes the tuples, so multiplying
the integer norms $a^2-3b^2$ gives exactly $P_5(n)^2$. Lean checks this
strict inequality by grouped integer products. These small factors are
outside the release family. This example makes no inference about its band.

### The compact abelian interaction

**PROVED.** At *every* fixed cube, the $e^2$ coefficient in $DF_4$ is
$$
 -\frac{3}{16N^4}(q^4-q^{-4})(1-L^{-4})<0.                  \tag{5}
$$
In particular its size-log slope is zero. A Gaussian Maxwell action has
zero interaction coefficient even before the size limit.

To prove (5), expand the cosine about the flat torus just described. The
first correction to the logarithm is $e^2\sum_p\mathbb E[(da)_p^4]/24$.
All transverse directions have positive Hessian on the fixed torus.
Taylor expansion under the rescaled Gaussian is justified by cutting
at $|a|=e^{-1/12}$, using a Gaussian tail outside and Taylor's remainder
inside. Here $e$ denotes the coupling. The one-plaquette variance in plane
$ij$ is the grid mean of $(\lambda_i+\lambda_j)/\lambda$ over $p\ne0$,
with $\lambda_i=2(1-\cos p_i)$. This is the squared curl applied to the
free covariance. Each axis has the same sum, and the sum over axes is
$(V-1)/V$. Thus the variance is $(1-1/V)/2$. A real centred Gaussian
of variance $v$ has fourth moment $3v^2$ by two integrations by parts.
There are $6V$ plaquettes. The single-box coefficient is exactly
$3(V-2+V^{-1})/16$. Apply (1) to its three terms. Only $1/V$ survives.
This specializes the rectangular calculation of row 1827, lines 145–147.
Both 4D interaction coefficients are negative on sufficiently large fixed
cubes. Only the SU(2) coefficient has a nonzero size-step limit.

### Comparing the same logarithmic interaction in five dimensions

**PROVED by hand.** The 5D leading entry is the positive constant in the
table. If one instead extracts $[g^2]$ at each finite cube, its size-log
slope is zero. The integer-power coefficient requires extra care because
the logarithm also has half-integer powers. Here are the details.

Remove the leading power of $g$ from the periodic mass and divide by
its leading coefficient. Its expansion through $g^2$ is
$1+p_n g^{1/2}+b_n g+c_n g^2+o_n(g^2)$. Hence the single-log-mass
coefficient is
$$
 k^{(5)}_n=c_n-\tfrac12 b_n^2+p_n^2 b_n-\tfrac14p_n^4.               \tag{5a}
$$
Use the same $b_*,a(B)$ as above in dimension five.
Write $a_j(B)$ for its degree-$j$ part. Define $M_j(A)$ by integrating
the degree-$j$ polynomial $A(X)$ against
$\exp[-\sum_{i<j}|X_i\times X_j|^2/2]\,dX$ on $3\times5$ matrices.
Cut at largest singular value $R$, take the constant term as $R\to\infty$,
and divide by the integral of the weight on the whole space. Then
$b_n=M_2(a_2)/\sqrt V$, $c_n=b_*+M_4(a_4)/V$.

To verify the expansion, use the constant-field slice of row 1827,
with $B=\sqrt g\,V^{-1/4}X$. In squared singular values $x>y>z$ the
radial Jacobian is $(xyz)^{1/2}(x-y)(x-z)(y-z)$. The two extra column
rotations per singular direction give its squared singular value.
Changing its differential to $dx$ removes one square root. Put $y=v/x$,
$z=w/x$. At large $x$ the new weight is $x^{-3/2}\,dx$ times
$(vw)^{1/2}(v-w)e^{-(v+w)/2}$ times a function with an expansion in
$x^{-2}$. The latter factor is $(1-v/x^2)(1-w/x^2)e^{-vw/(2x^2)}$,
with $0<w<v<x^2$. For a homogeneous Taylor term of degree $2k$ in $X$
the radial powers are $x^{k-3/2-2l}dx$. None is $dx/x$.
The upper endpoint is proportional to $1/g$ in $x$. Thus its contributions
to the normalized mass occur at $g^{1/2+2l}$, and constant finite parts
at $g^k$. Through order two only the displayed terms occur. Odd total
degrees average to zero by axis reflections. The Gaussian expansion in
the nonconstant modes proceeds in $g^2$ at each fixed $B$. A small
fixed central chart justifies summing the Taylor terms here. Through
this order subtract the leading large-$x$ power for each $k\ge3$.
The integrated remainder is $O_k(g^{5/2}+g^k)$ before its Taylor
coefficient. Expanding the displayed radial factor with its exponential
$v,w$ weight bounds the first remainder by a polynomial in $k$ times
the geometric chart bound. A smaller chart absorbs the polynomial.
On the regular flat locus normal Gaussian integration starts at relative
order $g^{1/2}$ and continues in $g^2$. Indeed the based link dimension
is $12V+3$, and the flat manifold has the five angles and two colour
rotations. Its normal exponent $12V-4$ exceeds $12V-9/2$ by $1/2$.

These moment constants can also be evaluated exactly. In five dimensions
let the one-axis quadratic probe of $a$ be $\rho$, so $a_2=\rho\,\mathrm{tr}Y$,
$Y=XX^t$. Use $u,v,w$ from (2a) with five link directions. Then
$$
 M_2(a_2)=-3\sqrt2\,\frac{\Gamma(7/4)}{\Gamma(5/4)}\,\rho,\qquad
 M_4(a_4)=\frac{-115u+105w-85v}{14}.                               \tag{5b}
$$
Here is a different derivation of the angular moments. Give positive
$3\times3$ Gram matrices the weight $(\det Y)^{(d-4)/2}e^{-S(Y)}\,dY$,
where $S=(U-W)/4$. Its eigenvalue Jacobian is the one given above.
Initially take real $d>8$ so that the first two trace moments converge.
Let $A$ be the top $2\times2$ block, $s=\mathrm{tr}A$ and $z=\det A$.
Write the off-diagonal column as $v'$ and the bottom diagonal entry as
$h+{v'}^t A^{-1}v'$. Then $\det Y=zh$ and
$2S=z+sh+{v'}^t(sA^{-1}-I)v'$. The last matrix has reciprocal positive
eigenvalues. Its Gaussian integral is constant. Integrating $h>0$
gives the factor $s^{-(d-2)/2}$. The eigenvalue Jacobian of $A$ is
$\mathrm{const}\,ds\,dz$ on $s>2\sqrt z$, by diagonalizing the two
eigenvalues and taking their sum and product. The remaining weight is
therefore proportional to
$z^{(d-4)/2}e^{-z/2}s^{-(d-2)/2}\,ds\,dz$. Direct integration gives
$$
 \mathbb E s^j
   =2^{3j/2}\frac{d-4}{d-4-2j}
                 \frac{\Gamma(d/4+j/2)}{\Gamma(d/4)},\qquad
 \mathbb E z=d/2 .
$$
At $d=5$ the continuation gives the specified constant finite parts.
Indeed, in the largest squared singular variable $x$, subtract the finitely
many divergent powers on $x\ge1$. Their integrals up to $R^2$ have
constant part $-1/(\alpha+1)$ for each term $x^\alpha dx$.
This is exactly their continuation from $\alpha<-1$. The subtracted
tail converges locally uniformly in $d$ by the exponential $v,w$ bounds.
No denominator vanishes at five. The normalizing integral converges there.

Row rotations give $\mathbb E\,\mathrm{tr}Y=3\mathbb E s/2$ and
$\mathbb E(U-W)=6\mathbb E z$. Averaging the square of the trace of a
two-dimensional projection gives $15\mathbb E s^2=\mathbb E(6U+2W)$
by the three-dimensional fourth sphere moment. At five,
$\mathbb E s^2=-10/3$, $M_4(U)=-5/2$ and $M_4(W)=-35/2$.
The residues of $T_1,T_2,T_3$ in the five-dimensional version of (2a)
are $-75/14,10/7,-85/14$. This proves (5b).
The same Gram calculation as $d\downarrow4$ gives $3,-9$ for the
normalized residues of $U,W$, since the simple pole at four selects
the coefficient of $dx/x$ in numerator and denominator.

For clarity the regular-flat coefficient in (5a) has this exact
finite-part description. In adjoint holonomy angles
$\theta\in[-\pi,\pi]^5$ put
$$
 U_n(\theta)=\frac{n^2}{P_5(n)}
       \prod_{m\in(\mathbb Z/n)^5}\lambda((2\pi m+\theta)/n).
$$
Let $T$ be the limit of $R$ times the **fraction** of the above matrix
integral at largest singular value greater than $R$. The radial density
gives $0<T<\infty$. Then
$$
 p_n=\frac{T n^{-1/4}}{|S^4|}
 \lim_{\epsilon\downarrow0}
 \left[\int_{[-\pi,\pi]^5\setminus B_\epsilon} U_n(\theta)^{-3}\,d\theta
                          -\frac{|S^4|}{\epsilon}\right].              \tag{5c}
$$
At a regular flat connection the covariant curl and gradients diagonalize
in the two charged colours at shifts $\pm\theta/n$. Gauge orbit volume
supplies one scalar square root of the covariant Laplacian per colour.
The four transverse Gaussians supply four inverse square roots. Thus the
two charged determinants together have exponent $-3$. The neutral modes
are angle-independent. Angle tangents in the Cartan direction have
constant metric. The Weyl multiplicity and repeated centre cells are
constant too. It remains to normalize this angular density. Near zero
$U_n/|\theta|^2\to1$. A central cutoff at angle $\epsilon$ corresponds
to $R=\epsilon n^{1/4}/\sqrt g$ in the largest singular coordinate on the
commuting locus, up to a relative $O_n(\epsilon^2)$. This follows from
$\theta_i=2n\arcsin(B_i^\parallel/2)$. The missing tail of the central
integral is $T/R+O(R^{-5})$ by the radial density. Matching the
$1/\epsilon$ residues fixes the factor in (5c). Smooth even corrections
to the leading local density are $O_n(\epsilon)$ after this subtraction.
They vanish as the chart shrinks. Noncentral charts supply the integral
outside the ball.

In fact $T=4\,2^{3/4}\Gamma(3/2)/[\pi\Gamma(5/4)]$.
In the positive measure at $d=5$, conditional on $z$, the tail for
$\sqrt{s}>R$ has probability $\min(1,(2\sqrt z)^{1/2}/R)$.
Integrating it gives tail coefficient $2^{3/4}\Gamma(3/2)/\Gamma(5/4)$.
At large largest singular value, the left singular vector is uniform
on $S^2$. Its projection on the first two coordinates has mean length
$\tfrac12\int_{-1}^1\sqrt{1-y^2}\,dy=\pi/4$. The other two singular
values divided by the first tend to zero in the tail. For instance,
$y/x=v/x^2$, $z/x=w/x^2$ in the earlier singular variables, with
exponentially bounded $v,w$ tails. Rescaling the largest singular value
by $R$ in the tail integral therefore gives the coefficient
$T\pi/4$ for $\sqrt{s}$ by dominated convergence. This proves the value.

The finite part in (5c) is bounded uniformly in $n$. Here is a direct
bound. In the proof of (3), $\log\lambda-E$ extends continuously and
has Fourier coefficients $O((1+|x|)^{-d-2})$. On shifting the grid by
$\theta/n$, its full sum changes by at most $C n^{-2}|\theta|^{3/2}$.
Use evenness, $|1-\cos u|\le C|u|^{3/2}$ and sum over the nonzero
images. For the $E$ term, rescale $t=n^2s$ in its heat integral.
Below $s=1$ the angular derivatives of the nonzero Poisson images are
bounded by $C_k s^{-C_k}e^{-1/(8s)}$ for each fixed derivative order.
Above $s=1$ all shifted Fourier modes except the origin decay
exponentially on $|\theta|\le1$. The origin contributes
$\log|\theta|^2$ plus a smooth even function. Normalization at the origin
therefore gives $\log(U_n/|\theta|^2)=O(|\theta|^{3/2})$ uniformly.
Away from zero the same integral has uniform bounds on the compact
angle torus. After subtraction the radial integrand near zero is at
worst $O(r^{-1/2})\,dr$. This proves $p_n=O(n^{-1/4})$.

Lastly $b_n=O(n^{-1/2})$ and $c_n=c_{\rm bulk}V+c'+o(1)$.
For the first bound, the quadratic log of $a$ on a commuting background
is a sum of second derivatives of $\log\lambda$ and a side-independent
Haar factor. This follows from the shifted flat determinants just used.
Colour polarization determines the whole quadratic form. The integral of
those derivatives vanishes by periodicity, with a vanishing surface term
at zero. Their degree $-2$ pole gives an unnormalized quadrature error
$O(n^2)$ by summing smooth dyadic shells as in (3). For $a_4$, its
square-of-quadratic part is $O(n^4)$, which is $o(V)$. The genuine quartic
log determinant divided by $V$ tends to an integral. Its worst single
momentum pole is $|p|^{-4}$, integrable in five dimensions. In detail,
the vector and ghost symbols start at degree two in $(p,B)$, with
invertible leading symbol at $B=0$, $p\ne0$. Four $B$ derivatives of
the log cost at most four inverse powers of $|p|$. The shell bound gives
uniform summability after the origin is omitted.

For $b_*$ the two-loop vacuum graphs have the same three possible
singular planes as row 1827, namely $p=0$, $k=0$, and $p+k=0$. Their joint degree
is at worst $-4$ (three propagators and two first-derivative cubic
vertices, or two propagators). On a shell of joint radius $R$, the
unnormalized factor is $O(n^5R^6)$. Near each plane retain its normal
terms of degrees $-2,-1,0$. The odd term sums and integrates to zero
with an even normal cutoff. The other two give discrepancies of order
$(nR)^{-3}$ and $(nR)^{-5}$ relative to the shell bound. To see this,
rescale to a unit shell, Taylor expand the smooth numerator of the
single normal propagator, and sum annuli in its normal variable.
Repeated integration by parts as in (3) gives the rescaled homogeneous
discrepancy at each degree, with arbitrary-power tails for a smooth outer
cutoff. The degree-one remainder costs $O((nR)^{-6})$. The tangent variable
is smooth and the three planes are disjoint there. Thus the shell gives
$n^2 O(R^3)+O(R)$ beyond bulk, with error $O(n^{-1})$ per shell.
The unresolved joint ball $R\lesssim1/n$ costs $O(n^{-1})$, also for
the omitted tails of these two sums. The based $G_2(0)$ tends to a finite
integral. To eliminate the $n^2$ coefficient, mark the one soft gluon
line. Removing its propagator gives the quadratic constant-background
term per volume. In the quartic graph there are six choices of two
background slots. In the
double cubic graph there are $3\cdot3\cdot2$ choices including the
remaining pairing. These are precisely the first two vector log
determinant terms. The ghost graphs and Haar factor give their own
quadratic terms. A soft antighost carries an exterior difference.
The resulting quadratic form vanishes by the flat shift integral above.
The marking is integrable at the other loop origin, whose worst pole
in this coefficient is $|p|^{-2}$. This proves the claimed finite part
for $b_*$. It is the five-dimensional version of row 1827's shell argument.

It follows from (5a) that $k^{(5)}_n=c_{\rm bulk} n^5+c'+o(1)$, so
$Dk^{(5)}\to0$. This comparison concerns the same $g^2$ extraction as
(2). The nonzero positive step of the actual 5D readout comes first.

## What a cutoff-uniform step would need

**CITED.** On an admitted run, CA-I 61044–61055 gives its label sum.
CA-I 157204–157215 preserves full mass. CA-I 58187–58217 lists hypotheses
for agreement of local terms across tori. Checks 1932, 1935 and 1939
identify the needed profile counterterm, torus-wide Gaussian normalizer
and relative mass of wrapping histories. In particular check 1939 leaves
WRAP-H open. In the present four-log upper bound the coefficients of
$F(LN),F(qN)$ are positive. Excess positive history mass on either of
these boxes is unfavourable. The other two enter with negative sign.
A two-sided error bound on all four boxes suffices. A one-sided bound on
$\Phi(N)$ and one on $\Phi(LN)$ in the same direction do not suffice.

**PROVED as a sufficient condition.** Fix an admitted physical side
$s=2L^m$ and $q=L^i$. On the four boxes keep the *same* $\beta_K$, and
write $F_K(t)=\log Z_{\beta_K}((tL^K)^4)$. Put
$c=11/(8\pi^2)$ and $x_t=\bar g(t)^2$ in canonical units. Suppose for
all sufficiently late $K$ that a common bulk coefficient $f_K$ satisfies,
for $t=s,qs$,
$$
 \left|F_K(Lt)-F_K(t)-f_K(L^4-1)(tL^K)^4+c\,x_t\log L\right|
        \le \tfrac14 c\,x_t\log L,\qquad 0<x_s,\quad 0<x_{qs}\le2x_s .
                                                                    \tag{6}
$$
Then at those cutoffs
$$
 \Phi_K(Ls)-\Phi_K(s)\le
 -c x_s\log L\left(\tfrac34 q^4-\tfrac52\right)<0.
$$
Use the upper estimate at $s$ and the lower estimate at $qs$ in (1).
The volume contributions cancel. Thus (6) gives a cutoff-independent
margin at the chosen weak size. It compares single-box increments and
is stronger than the required four-log bound. For example, (6) also bounds
the absolute step by $5c(q^4+2)x_s\log L/4$. A one-sided negative step
alone allows arbitrarily large decreases.

**ARGUED, inputs to (6).** One route would first remove the common bulk.
It would match the remaining terminal logarithm on all four boxes to a
function $H(x)$. The response needed is $xH'(x)=-3/2+o(1)$ at weak
box coupling. The flow needed is
$x_{Lt}-x_t=(11/(12\pi^2))x_t^2\log L+o(x_t^2\log L)$, uniformly on
the two intervals. Integrating $H'$ then gives the coefficient in (6).
The matched residual differences, including the zero-mode inverse logs,
Gaussian normalization and wrapping errors, must fit the stated margin.
A bound per lattice site cannot supply that precision by itself.
Check 1831 and the hypotheses of `lean/gapchain/GapChain/PurIo.lean`
348–356 give $[11/(12\pi^2)]g_K^2\log N\to1$ along the specified
first-passage sequence. Bare perturbation theory at fixed $N$ gives no
uniform error there. Meeting the CUB threshold further requires an initial
defect and enough accumulated decrease at larger physical sizes.

**GUESSED.** Such a uniform weak-box margin is attainable. The calculation
by itself gives no budget through the order-one region. The uniform signed
route reopened by row 2023 stays open.

## Exact evaluation at a supplied finite side

**PROVED by hand.** The reference evaluator `fixed_cube.py` implements (2a)
without trigonometric approximations. Here are its finite sums. Work in
row 1827's Gaussian-averaged gauge for *both* terms in (2a). Let
$G_s=(\Delta^+)^s$, where the inverse is zero on constants, and write
$G(r)=G_1(0,r)$. One colour and link orientation have covariance $G$.
Solve $\Delta G_s=G_{s-1}$ successively on signed permutation orbits, starting
with $G_0(r)=1_{r=0}-1/V$. Pin the value at the origin, solve off that
origin, then subtract the orbit-weighted mean. The omitted equation holds
since a Laplacian sums to zero. The only homogeneous solutions before
pinning are constants, by the sum of squared differences.

For the vacuum term let $X_1,\ldots,X_4$ be the four **signed** link
vectors of one oriented plaquette. Its cubic action is
$\tfrac12\sum_{i<j<k}\det(X_i,X_j,X_k)$. This follows by multiplying
$[\sqrt{1-|X_i|^2/4},X_i/2]$ as quaternions. The quadratic contribution
from two cubic actions has factor $1/2$. For three slots on each of two
plaquettes the Gaussian contraction of the determinants is $6\det C$,
where $C$ is their $3\times3$ matrix of scalar link covariances.
Contract the two alternating colour tensors. A contraction internal
to one of them vanishes. The two plaquettes must have the same pair
of axes. The four-field contribution at one plaquette is $+4$ times
the quartic part of its scalar quaternion product. To evaluate it,
replace $(X_i\cdot X_j)(X_k\cdot X_l)$ by
$9C_{ij}C_{kl}+3C_{ik}C_{jl}+3C_{il}C_{jk}$.
At one plaquette set $g'=G(0)$, $h'=G(e_1)$. Then $C_{ii}=g'$,
the two opposite-edge covariances are $-h'$, and all others vanish.
The four contributions, from a single scalar quartic, two scalar
quadratics, a vector pair with a scalar quadratic, and four vectors,
are $-15g'^2/8$, $(54g'^2+12h'^2)/16$, $-36g'h'/8$, and $-3h'^2/4$.
Their sum is $3(g'^2-3g'h')/2$ per plaquette.

For the Jacobian let $d_e s=s_y-s_x$, $S_e s=s_x+s_y$ for $e=(x,y)$.
The link derivative under gauge rotation is
$\sqrt{1-|b_e|^2/4}\,d_e s+(b_e/2)\times S_es$. This follows by
differentiating $h_x^{-1}U_eh_y$ in the two quaternion factors.
Thus the quadratic Haar term and the quadratic ghost vertex together
give $[3dV-9(V-1)]G(0)/8$. Use $\sum_e d_eGd_e^t=V-1$.
The square of the linear, mean-zero ghost vertex adds
$$
 -\frac{3V}{4}\sum_{r,\mu}G(r)[G(r-e_\mu)-G(r+e_\mu)]^2 .
$$
In fact $S_eGd_f^t=G(r-e_\mu)-G(r+e_\mu)$ on parallel edges,
and reversing $e,f$ reverses this sign. The colour trace is
$\operatorname{tr}(\mathrm{ad}_v\mathrm{ad}_w)=-2v\cdot w$.

There is also the based correction from $s\mapsto s-s(x_*)$.
In orthonormal Fourier coordinates its matrix entry $(p,k)$ is
$\pm e^{ikx_*}\mathrm{ad}_{(d^*b)(p)}/\sqrt V$. The mixed trace with
the ordinary vertex pairs momenta $p-k$ and $k$, forcing the excluded
mode $p=0$. In its square the paired momenta are opposite. Their
phases cancel, and $d^*b$ has covariance one on each mean-zero mode
and colour. Hence the correction is
$-\frac12(-6)V^{-1}\sum_{p\ne0}\lambda(p)^{-2}=+3G_2(0)$.
This directly recovers the sign left unverified in check 1831.

One can isolate the other explicit vacuum log in position space.
Write $a_\mu=G(r+e_\mu)+G(r-e_\mu)-2G(r)$,
$b_\mu=G(r+e_\mu)-G(r-e_\mu)$ and $S=\sum_\mu a_\mu=1/V-1_{r=0}$.
The cubic vertices and the mean-zero ghost square together give $3V/4$ times the sum over $r$ of
$$
 \sum_{\mu\ne\nu}\left[-Ga_\nu+(b_\nu^2-a_\nu^2)/4\right](4G+a_\mu)
                 -G\sum_\mu b_\mu^2 .
$$
Indeed each three-slot minor is a $2\times2$ minor in the repeated
direction times a single covariance. The two possible single slots
give $2G+G(r+e_\mu)+G(r-e_\mu)$. On summing the discrete Laplacian
of $G^3$, the cubes of the edge differences cancel in opposite pairs.
This gives $\sum G\sum_\mu(a_\mu^2+b_\mu^2)=-2\sum G^2 S$.
After expansion the expression contains $-(6d-8)G^2S$ and the terms
$-2(d-2)G\sum a_\mu^2-GS^2+
\frac14\sum_\mu(S-a_\mu)(b_\mu^2-a_\mu^2)$ under the sum.
The first term at $d=4$ gives $-12G_2(0)+12VG(0)^2$.
Adding the based correction leaves $-9G_2(0)$. The winding response
supplies the remaining $-2G_2(0)$ in row 1827.

For each of the three probes expand the finite-range vector Hessian
and ghost matrix through degree four in $t$. Their free inverses are
$G_1$ times the identity on the corresponding mean-zero fields.
If $A_j$ are their degree-$j$ coefficients divided by $\lambda(p)$,
the quadratic log determinant is $\operatorname{tr}(A_2-A_1^2/2)$.
The quartic part is
$\operatorname{tr}(A_4-A_1A_3-A_2^2/2+A_1^2 A_2-A_1^4/4)$
by the log series and cyclicity of trace. A term with $s$ denominators
and net lattice shift $r$ sums to $V G_s(r)$. Add the ghost log, minus
one half the vector log, and the link Haar log. If their totals are
$w_2,w_4$, the required quartic probe is $w_4+w_2^2/2$.
Constant colour symmetry removes the linear part. This specifies only
rational operations for each finite side. The proof of the large-size sign
uses (2), independently of running the evaluator on large volumes.

## Replay and proof scope

From the lane folder run

```sh
python3 ym4d-step1-cub/replay.py
```

Lean 4.36.0 checked 25 declarations. The file imports only `Init`.
It checks the four-box cancellations, sign implications, moment arithmetic,
the two-site flat probes and the finite 5D sign. The only reported axioms
are `propext`, `Classical.choice` and `Quot.sound`. Ordinary kernel
reduction checks the grouped integer products.
No native evaluator supplies proof. An initial ungrouped 5D enumeration
hit the compiler's memory limit. Grouping equal axis eigenvalues removed
the repeated work. [Lean source](../ym4d-step1-cub/CubicPressure.lean) · [Replay](../ym4d-step1-cub/replay.py)

The Python replay also compares the cyclotomic determinant with an integer
graph cofactor in five cases. It checks the one-site Haar terms in both
dimensions and two collinear probes at side two. For the latter the
adjoint phase is $\phi=2\arcsin(t/2)$. On the two-site grid each shifted
eigenvalue equals $\lambda(p)+t^2\sum_{i\ {\rm active}}\cos p_i$, since
$\sin p_i=0$. The paired charged determinants and the residual Haar factor
give $w_2=k/8-2\sum z_p$, $w_4=k/64+\sum z_p^2$, where
$z_p=\sum_{\rm active}\cos p_i/\lambda(p)$ and $k$ is the active axis count.
This directly checks the two probes against a second formula.

`fixed_cube.py N --step q L` returns the exact 4D SU(2) interaction
coefficient at the four finite sides. Its one-box solve uses
$\binom{\lfloor n/2\rfloor+d}{d}$ scalar orbits. At large sides the dense
rational solves are expensive. `fixed_cube.py N --five` supplies $\rho,c_n$
in (5a) and (5b). Equation (5c) specifies the remaining angular integral.
`determinant.py d N --step q L` returns the sign of the fixed-box weak
limit by integer comparison. These scripts use the Python standard library.
The replay and diagnostic runs took under a minute with one thread.
Large physical tori were handled by the analytic estimates. Long numerical
runs on this machine require the lane's numeric lock and memory limit.
[Finite coefficient](../ym4d-step1-cub/fixed_cube.py) · [Determinant](../ym4d-step1-cub/determinant.py)

The asymptotics of the Wilson integral and the Fourier estimates are hand
proofs. The source limitation in check 1831 still applies to the imported
single-trace result. Its based-ghost count and angular residues have the
additional derivations above. This row is Codex author work on the pinned
checkout. It has had no cross-provider reading and grants no status.

## Summary

| Quantity under $N\mapsto LN$ | 4D SU(2) | 4D compact U(1) | 5D SU(2) |
|---|---|---|---|
| Large-$N$ limit of the interaction coefficient extracted at fixed box | $-11(q^4-1)\log L/(8\pi^2)$ | $0$, with the negative finite value (5) | $0$ at order $g^2$ |
| Leading sign of the actual weak step on sufficiently large fixed cubes | Negative, order $N^{-2}$ | Negative, order $N^{-2}$ | Positive, limit $9(q^5-1)\log L/4$ |

RESULT: STEP-1-cub has a negative 4D SU(2) one-loop interaction slope in CUB's sign convention. Equation (2a) and the finite evaluator give the coefficient before the size limit. The two twins have zero marginal slope, and the 5D leading step is positive in the iterated limit. A calibrated, cutoff-uniform step and CUB-SEED remain open.
