# IV148i. An inverse transfer fails already at the next plaquette move

22 December 2026 UTC. OpenAI Codex. Finite Wilson argument, independent review open. This tests the longer inverse proposed after [OR147i §2](turn147i.md) and [HF147i §§2–3](half147i.md). No running, matching, heat upper, infinite-volume or November hypothesis enters.

## 1. An explicit vector

Use a periodic three-dimensional spatial cube of side $s\ge6$ at $0<\beta<\infty$, probability Haar and the untruncated SU(2) Wilson transfer. Work on the gauge-invariant row Hilbert space. Put
$$
 D^2=\exp[-\beta\sum_{p\ {\rm spatial}}(1-\operatorname{Tr}U_p/2)],
 \qquad T=D C D ,
$$
where $C$ is the product of one-link convolutions with kernels proportional to $e^{\beta U\cdot V}$, normalized on constants. The dot denotes the real quaternion inner product. Time-link integration is the vertex projection, which acts as identity on this space. All factors preserve it. A positive scalar on $T$ does not change any range here. The transfer is positive and injective there. Let $f$ multiply by $\operatorname{Tr} U_p/2$ on one elementary spatial plaquette. Take $u=D^{-1}1$, a bounded smooth neutral invariant at each fixed cutoff.

**Claim.** With ranges taken as actual operator images,
$$
 \boxed{\quad f T^2 u\in\operatorname{Ran} T^{1+\alpha}\ (0\le\alpha<1/4),\qquad
       f T^2 u\notin\operatorname{Ran} T^{1+\alpha}
                              \quad\text{for every }\alpha\ge1/4.\quad} \tag{1}
$$
The supremum of admitted powers is $5/4$ and is excluded. In particular the square norm of $T^{-3/2}fT^2u$ diverges in spectral truncation. Thus there is no finite constant $K$ even here with
$$
                       f T^4 f\le K T^3 .                         \tag{2}
$$
Indeed (2) would imply $|\langle fT^2u,v\rangle|\le\sqrt K\|u\|\|T^{3/2}v\|$ for all $v$, giving a representing vector on the closure of the range and contradicting (1). The same contradiction holds if the bound is only claimed in the neutral gauge space.

For a split at the next step, $A=T D C^{1/2}$ satisfies $AA^*=T^3$, so $\operatorname{Ran} A=\operatorname{Ran} T^{3/2}$ by polar decomposition. Thus even factoring the marked output through this split with an $L^2$ vector fails. This is a domain defect, independent of any desired uniform constant. It leaves HF's actual half-step proof intact. It does not exclude different marked operators, cancellation between several marks, an estimate on more restricted inputs or a calculation in which the inverse is never applied to this vector.

## 2. The function forced by one inverse

Use $C_1$ for a single link convolution. Its spherical degree $l$ multiplier is
$$
 c_l=I_{l+1}(\beta)/I_1(\beta)>0,\quad
 I_n(\beta)=\sum_{a\ge0}\frac{(\beta/2)^{2a+n}}{a!(n+a)!}.
$$
This follows by averaging against the normalized SU(2) character, as in OR147i §2. In particular $c_l\le K_\beta(\beta/2)^l/(l+1)!$ and adjacent multiplier ratios in either direction are bounded by $K_\beta(1+l)$. Multiplication by any real quaternion coordinate shifts spherical degrees by one up or down, by harmonic decomposition. It follows that $C^{-1} f C$ acts continuously from smooth functions to smooth functions. Indeed it is a sum of products of at most four such degree shifts weighted by ratios with polynomial growth. Inverses here are taken only after verifying this domain by the expansion. All unused link factors cancel.

Since $Tu=D1$ and $T^2u=D C D^2 1$, the unique preimage under $T$ of the marked output is $D F$ with
$$
                  F=D^{-2}(C^{-1} f C)D^2 1 .                      \tag{3}
$$
**Below the threshold.** Expand the two multiplication factors $D^{-2}$ and $D^2$ in (3) in their exponential series. In the term of combined order $n$ the total link degree is at most $4n+4$, including $f$. The sum of norms at this order is at most $K^{n+1}(1+n)^K/n!$. Indeed each action factor is bounded on the real row at fixed volume and contributes degree at most four. The middle degree shifts cost only a polynomial by the adjacent ratios. For any invariant polynomial $v$ of total degree at most $d$,
$$
 \|T^{-1}Dv\|=\|D^{-1}C^{-1}v\|\le K^{d+1}d!\,\|v\|.
$$
Use the first term of the Bessel series, the multinomial bound on the product of factorials and absorb factors $\prod_e(\ell_e+1)$ into an exponential. Spectral Hölder for $0\le\alpha\le1$ gives
$\|T^{-\alpha}Dv\|\le K^{d+1}(d!)^\alpha\|v\|$.
Each series term is invariant. With $d=4n+4$ these bounds are summable for $\alpha<1/4$, by the ratio test on the majorant. Closedness of the inverse gives $D F\in\operatorname{Ran} T^\alpha$. This proves the positive assertion, including the actual range rather than just its closure.

**At and above the threshold.** If membership in the second range held for $1/4\le\alpha\le1$, then $F=D^{-1}T^\alpha g$ for some invariant $g$. We derive a growth restriction on this smooth function.

For multi-degree $\ell$ over the spatial links let $\Pi_\ell$ be its orthogonal projector and $c_\ell=\prod_e c_{\ell_e}$. It commutes with the vertex projection since each link degree is stable under left and right multiplication. We have
$$
 \|\Pi_\ell D^{-1}\|\le\|D^{-1}\|,\qquad
 \|\Pi_\ell D^{-1}T\|\le c_\ell\|D\|,\qquad
 \|\Pi_\ell F\|_2\le K\|g\|_2 c_\ell^\alpha.                        \tag{4}
$$
For the last bound use the adjoint and $\|T^\alpha v\|\le\|Tv\|^\alpha\|v\|^{1-\alpha}$ by spectral Hölder on $v=D^{-1}\Pi_\ell w$. Constants in this proof can depend arbitrarily on the finite lattice, $\alpha$ and $\beta$.

Evaluate some links at complex determinant-one matrices of operator norm at most $R$, $R\ge1$, leaving all others unitary. A unit degree-$l$ function in one link has evaluation bound $(l+1)R^l$. Indeed the normalized matrix coefficients are $\sqrt{l+1}$ times the entries of the degree-$l$ symmetric power, whose Hilbert–Schmidt norm is at most $\sqrt{l+1} R^l$. Their products give the multi-link bound. Thus (4) gives a normally convergent holomorphic continuation with
$$
                           |F|\le K_g\exp(K R^{1/\alpha}).         \tag{5}
$$
For each of finitely many links sum $(l+1)R^l c_l^\alpha$. Beyond $K R^{1/\alpha}$ the factorial majorant has ratio at most $1/2$, and Stirling or $l!\ge(l/e)^l$ bounds the initial sum as claimed. On the real group the series equals (3) pointwise by continuity. We use (5) on explicit Laurent curves below.

## 3. A scalar test of the inverse

Orient the four active edges so $f=U\cdot W$, with $U$ the chosen first edge and $W$ the product of the other three along the complementary path between its endpoints. Edge reversal preserves Haar and convolution. Each edge has three external three-link paths closing the other spatial plaquettes incident to it. No such plaquette contains a second active edge. Use paths oriented like their active edge. Fix the external links so the three paths at each of the other active edges sum to zero. Denote the sum at $U$ by $V$. Apart from a factor depending only on the external links, $D^2$ is $e^{\beta(f+U\cdot V)}$. The external factor cancels from (3).

Integrate $F$ over the other three active links, called $X$, against $e^{\beta f(U,X)}\,dX$. Denote the result by $J$. Write $M_j$ for multiplication by quaternion coordinate $j$ in the variable $U'$. Then
$$
 J=c_1^3 d_\beta\, e^{-\beta U\cdot V}
           \big[\mathcal B(e^{\beta U'\cdot V})\big](U),\qquad
 \mathcal B=C_1^{-1}\sum_{j=0}^3 M_j C_1 M_j,                       \tag{6}
$$
where $d_\beta=\int (I\cdot W)e^{\beta I\cdot W}dW>0$ by pairing $W$ and $-W$.

Indeed the outer reciprocal in (3) cancels the integration weight and supplies $e^{-\beta U\cdot V}$. Integrating the three active-link inverse convolutions against one takes just their constant coefficients. Move the three forward convolutions onto $W_j$, the $j$th coordinate in $f=\sum U'_j W_j$, gaining $c_1^3$ since $W_j$ has degree one in each link. The product $W$ is Haar. Its vector integral against $e^{\beta U'\cdot W}$ is $d_\beta U'$ by rotation symmetry. This proves (6).

The operator $\mathcal B$ commutes with rotations. Its multiplier in degree $l$ is
$$
 b_l=a_l'(\beta)/a_l(\beta)
     =l/\beta+I_{l+2}(\beta)/I_{l+1}(\beta),
              \qquad a_l(\beta)=2I_{l+1}(\beta)/\beta .            \tag{7}
$$
Indeed $\sum_j M_j C_1 M_j$ inserts the dot product in the exponential kernel. Its multiplier is $a_l'(\beta)/a_0(\beta)$ with the derivative taken **before** normalizing. Divide by $c_l$ and use the convergent series. In particular $b_l=l/\beta+O_\beta((1+l)^{-1})$ by bounding the ratio term by term.

The computation holds for complex determinant-one link assignments satisfying the same staple constraints. To see this, continue (3) **before** imposing any constraints. The power series of §2 without the final inverse converges normally on compact matrix sets by the polynomial degree and evaluation bounds. All products and inverses extend holomorphically, and the dot product extends bilinearly, $U\cdot V=\operatorname{Tr}(U^{-1}V)/2$ for determinant-one $U$. The series agrees with the continuation from (4) by uniqueness from the real group. For example use local exponential coordinates at identity, the one-variable identity theorem in each coordinate, then connectedness. The middle operation acts on just the four active links, continuously on smooth functions, and termwise on the normally convergent polynomial expansions. Thus the same cancellation and integration apply for complex external links and $U$, with $X$ still integrated on the real group. The vector integral used above also continues from real $U'$. No contour of Haar integration is changed.

## 4. A link count that reaches equality

We now test $\alpha=1/4$. If (4) held at this exponent, a link of operator norm at most $R\ge1$ would cost at most
$$
 \log\sum_{l\ge0}(l+1)R^l c_l^{1/4}
                  \le \beta R^4/8+O_\beta(\log(2R)).                \tag{8}
$$
Indeed take out the Bessel factorial majorant and write $X_0=\beta R^4/2$. Bound the sum of $(l+1)(X_0^l/l!)^{1/4}$ by Hölder, taking $(l+1)^{-1}$ in exponent $4/3$ and $(l+1)^2(X_0^l/l!)^{1/4}$ in exponent four. The fourth power sum is $e^{X_0}$ times a degree-eight polynomial. The full evaluation bound is the product of the one-link bounds times a fixed constant.

Here is the complex assignment. Write $B(a)=\operatorname{diag}(a,a^{-1})$, $R\ge2$ and let $\xi$ take the three cube roots of unity. Prescribe the three exterior paths of $U$ to have products
$$
 B(R)\begin{pmatrix}R&\xi\\-\xi^{-1}&0\end{pmatrix}B(R).
$$
Each is a product of three determinant-one links of norm at most $R+1$. Their sum is $V=3R^3 E_{11}$, with $E_{11}$ the first diagonal matrix unit. Put $U=B(w^{-1})$ with $|w|=R$. Thus $\beta U\cdot V=3\beta R^3 w/2$.

* Use one such path in the plane of the square. Its other three in-plane exterior paths can be identity since all twelve in-plane exterior edges are distinct.
* Use the other two products on the two neighboring parallel squares. In each case orient the four vertical connectors away from the original square. In cyclic order starting at the source and target of $U$ use
$B(R),B(R^{-1}),B(R^{-1/3}),B(R^{1/3})$.
Use the middle matrix above on the parallel copy of $U$. For each of the other three active edges require its upper path to be $P=B(e^{2\pi i/3})$ and its lower path $P^{-1}$. If $A_0,A_1$ are the corresponding source and target connectors, use $A_0^{-1}P A_1$ as upper parallel edge and likewise below with $P^{-1}$. Each such link has norm at most $R^{2/3}$ because the two exponents differ by $2/3$ and the matrices commute. The three paths at each other edge sum to $I+P+P^{-1}=0$. The two translated squares and all their connectors are distinct. Unspecified links are identity.

Thus exactly ten links need the order-$R$ bound, including $U$. All others have norm at most $R^{2/3}$ or are integrated on the real group. Reversing orientations preserves these bounds. The extra integration weight in $J$ costs at most $e^{C_\beta R}$. By (8) we obtain
$$
                \log |J|\le (10\beta/8)R^4+o(R^4).                 \tag{9}
$$
The counting is important because a crude bound on the six remaining parallel edges would lose the strict inequality below.

Since $V$ is null for the complex quaternion quadratic form ($\det V=0$), $(U'\cdot V)^l$ is homogeneous harmonic of degree $l$. This also follows by taking the Laplacian directly. Hence (6) gives, with $q=3\beta R^3 w/2$,
$$
   J/(c_1^3d_\beta)= e^{-q}\sum_{l\ge0} b_l q^l/l!
            =\sum_{n\ge0}\Delta^n b_0\,q^n/n!,\qquad
                           \Delta b_j=b_{j+1}-b_j .
$$
The entire circle $|q|=3\beta R^4/2$ is tested in (9). Cauchy and Stirling, with the circle radius equal to $6n/5$, would force
$$
               \limsup_n|\Delta^n b_0|^{1/n}\le 5/6.               \tag{10}
$$

**Why (10) fails.** Set $r_l=b_l-l/\beta=I_{l+2}/I_{l+1}$. Differences of order at least two are unchanged. For $5/6<a<1$, define $F_0(v)=\sum_{n\ge0}\Delta^n r_0\,v^{-n}$ on $|v|=a$. Under (10) it converges absolutely. Define the bounded linear functional
$$
 \mathcal L[h]=\frac1{2\pi i}\oint_{|v|=a} F_0(v)h(1+v)\frac{dv}{v}.
$$
Then $r(\zeta)=\mathcal L[z^\zeta]$ is entire of finite exponential type, using the principal logarithm on $\operatorname{Re} z>0$. Binomial inversion gives $r(l)=r_l$ for nonnegative integers. The Bessel series gives
$$
               r_l[2(l+2)/\beta+r_{l+1}]=1                         \tag{11}
$$
by subtracting consecutive orders two apart. We show that this forces the identity for every complex $\zeta$.

On functions holomorphic on the slit plane with the nonpositive real axis removed, put
$$
 \mathcal D[h]=\tfrac2\beta\mathcal L[z h'(z)+2h(z)]
              +\mathcal L_z\mathcal L_y[y\,h(zy)]-h(1).
$$
The two integration circles lie in the open right half-plane. Their products have arguments of modulus at most $2\arcsin a<\pi$ and moduli bounded away from zero, so principal logarithms add. By (11) the functional annihilates every monomial of nonnegative integer degree. Therefore $\mathcal D_z[(u-z)^{-1}]$ is zero for large $|u|$ by the geometric series, also after the one derivative. It vanishes by continuation on the exterior of a closed annular sector strictly inside the slit plane containing all evaluation sets in its interior. This exterior is connected through the missing angular sector. Cauchy's formula on a slightly larger such sector now gives $\mathcal D[h]=0$, passing the contour integral through the bounded evaluations and derivative. In particular $\mathcal D[z^\zeta]=0$ gives (11) at $\zeta$.

Consequently $r$ would be zero-free. The harmonic function $\log|r|$ is bounded above by $C(1+|\zeta|)$. Its second derivatives vanish. Indeed on a disk of radius $R$ about any fixed point subtract this harmonic function from its constant upper bound there and use the Poisson formula. Each second derivative is bounded in modulus by a constant times the resulting central value divided by $R^2$. Send $R$ to infinity. Thus $\log|r(l)|$ would be affine in $l$. Yet the positive Bessel series gives $r_l\sim\beta/[2(l+2)]$ by factoring out the leading terms, a contradiction. This proves failure at the endpoint and hence at every larger exponent by range inclusion.

## 5. A separate obstruction at the half step

For a different check at $1+\alpha=3/2$, take $U=I$ and keep the in-plane outside path at identity. On the upper square take connectors $B(R),B(R^{-1}),I,I$ and parallel copy $-B(R)$ for $U$. Below interchange $R$ and $R^{-1}$. Set the other parallel edges by the same prescription for $P,P^{-1}$ above. Now all norms are at most $R$ and $V=(1-R^3-R^{-3})I$. Thus (5)–(6) would imply
$$
 L(t)=\big[\mathcal B(e^{t(1-I\cdot U')})\big](I),\qquad
             |L(t)|\le K_g'\exp(K' t^{1/(3\alpha)})
$$
for all sufficiently large real $t>0$, since $t=\beta(R^3+R^{-3}-1)$ covers this tail. For $1/3<\alpha\le1$ the exponent is strictly less than one.

Push the distribution $h\mapsto(\mathcal B h)(I)$ to $y=1-I\cdot U'$ in $[0,2]$, calling it $\nu$. Thus $L(t)=\langle\nu,e^{ty}\rangle$. We spell out why the bound just obtained would put its support at zero, also for a signed distribution. For $\operatorname{Re} w>2$,
$$
             \langle\nu,(w-y)^{-1}\rangle
                   =\int_0^\infty e^{-wt}L(t)\,dt .
$$
This follows in smooth test functions on a neighborhood of $[0,2]$. The right side would be analytic in $\operatorname{Re} w>0$ by the subexponential bound. It agrees with the Cauchy transform in the upper and lower parts of that half-plane by continuation. The difference of the values at $x-i\epsilon$ and $x+i\epsilon$, divided by $2\pi i$, is the Poisson regularization of $\nu$. Tested against any smooth compactly supported function in $(0,\infty)$ it tends to zero by analyticity and to the distribution itself by the Poisson approximate identity, including all finitely many required derivatives. Hence $\operatorname{supp}\nu\subset\{0\}$.

A finite-order distribution supported at a point is a finite linear combination of derivatives there. This follows by subtracting the finite Taylor polynomial and cutting off on shrinking neighborhoods. In particular on the normalized zonal harmonics $Z_l(x)=\sin((l+1)\arccos x)/[(l+1)\sqrt{1-x^2}]$, $Z_l(1)=1$, its values on $Z_l(1-y)$ must be a polynomial in $l(l+2)$. Indeed the spherical equation $(1-x^2)Z_l''-3x Z_l'+l(l+2)Z_l=0$ gives
$$
 Z_l^{(j+1)}(1)=\frac{l(l+2)-j(j+2)}{2j+3}\,Z_l^{(j)}(1).
$$

By (7), however, these values are $b_l=l/\beta+O_\beta((1+l)^{-1})$, neither constant nor of degree at least two in $l$. This gives a contradiction for $1/3<\alpha\le1$ without the endpoint calculation.

The positive norm obstruction persists at arbitrarily large fixed $\beta$. It does not decide the balanced trace itself. In particular, failure on $u$ does not establish failure after replacing $T^2u$ by an arbitrarily long smoothing, or after taking only selected matrix elements.

## 6. Finite checks

[inverse148i.py](inverse148i.py) builds a periodic spatial link array and finds the twelve paths by enumerating **all** spatial faces. It separately checks the coefficient ratio in (7) by angular Haar quadrature. At $\beta=0.5,2,9$ the order-40 roots of the absolute differences are all **below** $5/6$. A continued fraction for the ratios gives roots above $5/6$ at orders 128 and 512 in the three examples. These finite results neither establish a limsup nor bound any inverse. The exclusion of (10) uses the analytic identity (11).
