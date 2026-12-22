# HT149i. The sharp plaquette moment diverges at every finite thermal period

22 December 2026 UTC. OpenAI Codex. Working finite Wilson argument. The geometric evaluation is from [IV148i §§2–4](inverse148i.md). The estimates below also localize both energy indices. No assumption on a blocked law, a continuum limit or a physical gap.

## 1. Statement

Use a fixed periodic spatial cube of side $s\ge6$ and $0<\beta<\infty$. Take the ordinary four-dimensional Wilson SU(2) transfer on gauge-invariant rows with Haar probability. Write $T=D C D$ with $D^2=\exp[-\beta\sum_{p\ {\rm spatial}}(1-\operatorname{Tr}U_p/2)]$ and $C$ the product of one-link convolutions normalized on constants, as in IV148i. Let $f$ multiply by the half trace of one fundamental spatial plaquette. In an orthonormal transfer basis put $T_{ii}=e^{-E_i}$, so $E_i\ge0$, and $Z_t=\sum_i e^{-tE_i}$. For any real $t>0$ define
$$
 M_t(a;Y)=Z_t^{-1}\sum_{E_i\le Y,\ j}
        e^{-tE_j+2a(E_i-E_j)}|f_{ij}|^2 .
$$
Use $Y=\infty$ for the full sum. With $X=Y/\log Y$ for large $Y$, the result is
$$
 \begin{split}
 M_t(a;\infty)<\infty&\quad\Longleftrightarrow\quad 0\le a<5/4
                      \qquad\text{among }a\ge0,\\
                 cX&\le\log M_t(5/4;Y)\le C_*X .
 \end{split}                                                       \tag{1}
$$
Constants and the onset may depend on $\beta,s,t$. The upper in the second line holds uniformly for $t\ge t_0>0$. For some $\delta,c,K>0$ the lower holds even on just
$$
         \delta Y\le E_i\le Y,\qquad E_j\le K X^{3/8},              \tag{2}
$$
uniformly for $t_0\le t\le c_0 X^{5/8}$ with $c_0>0$ sufficiently small. One can restrict both indices to the neutral sector (invariant under the three flat center flips), even keeping the full denominator for the lower.

In particular no finite incoming duration repairs the range estimate. For **every** $b\ge0$, $T^{-5/4} f T^b$ cannot act boundedly on all inputs, even at the fixed cutoff. The statement also rules out a bound on the full thermal sum with an extra damping $\exp(-D_* E_j^p)$ for any finite $D_*>0$ and $0<p<8/3$ at the endpoint. It leaves a fixed incoming eigenspace, including the vacuum alone, undecided.

The issue in [IM148i §5](moment148i.md) is that the input $u=D^{-1}1$ in IV need not survive an arbitrarily long wait with a bounded preimage. We truncate it, but **after** estimating a functional that retains the oscillation of the Wilson exponential. A termwise absolute bound can cost twice the leading exponent and loses the result.

## 2. Bounds near the critical inverse

All constants below may depend on the finite cube and $\beta$. In each link the degree $l$ multiplier is $c_l=I_{l+1}(\beta)/I_1(\beta)$. Use
$$
 e^{-C(d+1)}/d!\ \le\ c_{\boldsymbol l}=\prod c_{l_e}
                   \le e^{C(d+1)}/d!,\qquad d=\sum l_e ,
$$
by the Bessel series and the multinomial theorem at this fixed number of links. In particular $Z_t<\infty$ for every $t>0$, by the singular value bound for $D C D$. All inverses below are on the invariant space. The degree projectors commute with vertex averaging and with the flat flips.

Fix $0<\eta\le1/2$. For a sufficiently large **fixed** $d_0>0$, $a_N=5/4-d_0/\log N$ and large $N$,
$$
        \|T^{-a_N} f T^{a_N+\eta}\|\le \exp(O(\sqrt N)).            \tag{3}
$$
This fixed-volume version allows any positive slack. To verify it, put $\alpha=a_N-1$, $v=\alpha+\eta$ and $E=D^{-2}(C^{-1} f C)D^2$. For $0\le b\le1$ the maps $T^{-b}D C^b$ and $C^{-b}D^{-1}T^b$ are bounded uniformly. At one the maps equal $D^{-1}$ and $D$, respectively. At zero use multiplication. Interpolate between them separately by the three-lines theorem on scalar elements with finite spectral supports on the two sides, then exhaust the output spectrum. This also proves the range assertions. Factor as in [IM148i (2)–(5)](moment148i.md),
$$
 T^{-a_N}f T^{a_N+\eta}
    =(T^{-\alpha}D C^\alpha)(C^{-\alpha} E C^v)(C^{-v}D^{-1}T^v).
$$
Indeed $T D E D^{-1}=fT$ on smooth inputs, by adjacent degree shifts. The middle map on input degree $d$ and combined Taylor order $j$ of the two spatial exponentials has norm at most
$$
           C^{1+d+j}(d!)^{-\eta}(j!)^{-(1-4\alpha)} .
$$
The numerator degree is at most $d+4j+4$. Use $(d+4j+4)!\le C^{d+j+1}d!(j!)^4$, the two Taylor factors summing to $C^j/j!$, and polynomial cost of the four adjacent shifts before taking the outer powers. The decomposition has polynomially many degree blocks at each total degree. This gives an absolutely converging operator sum. Applying $C^\alpha$ verifies the middle identity by smooth convergence on the smoothed input, then applying $T^{1+\alpha}$ verifies the full factorization. The constant $C$ can be fixed throughout $0\le\alpha\le1/4$. For $j\ge\sqrt N$, $(j!)^{4d_0/\log N}\ge (2C)^j$ for all large $N$ if $d_0$ is large enough. Sum the earlier terms crudely to obtain (3).

Choose $\eta\le\min(1/2,t_0/4)$. Squaring (3) on each basis vector gives $M_t(a_N;\infty)\le e^{O(\sqrt N)}Z_{t-2\eta}/Z_t$. The ratio is uniformly bounded for $t\ge t_0$ by dividing by the ground powers and using $Z_{t_0/2}<\infty$. This proves finiteness below the endpoint by splitting off $E_i<E_j$. At $N=Y$ the additional price to raise $a_N$ to $5/4$ is at most $e^{2d_0Y/\log Y}$ on the truncated sum. This proves the upper of (1).

## 3. A functional at complex links

For $y\in\operatorname{Ran}T^{1+\alpha}$, $\alpha>0$, use the continuation of $D^{-1}T^{-1}y$ in IV148i (4)–(5). Use its §4 assignment with $|w|=R$, $V=3R^3 E_{11}$, $U=\operatorname{diag}(w^{-1},w)$, $q=\beta U\cdot V=3\beta R^3w/2$. Here $U$ is the first active link of the mark, the three others are $X'$ with path product $W$, and $f=U\cdot W$. The dot is complex bilinear in quaternion coordinates. The three external staples sum to zero at each of the latter three links. The assignment uses ten links of norm at most $R+1$, including $U$, and the remaining unintegrated links have norm at most $R^{2/3}$. Write
$$
 \mathcal J(y)=\int e^{\beta f(U,X')}
                 (D^{-1}T^{-1}y)(U,X',{\rm ext})\,dX' .
$$
We will take $|q|=n$ a large integer, $R=(2n/(3\beta))^{1/4}$. Uniformly in the angle, for any fixed real $b$ and $\alpha=1/4+b/\log n$,
$$
 |\mathcal J(y)|\le
    \exp\{[(5/6)e^{-4b}+o(1)]n\}\ \|T^{-1-\alpha}y\| .               \tag{4}
$$
Indeed the norm of the multi-degree projection of $D^{-1}T^\alpha$ is at most $C c_{\boldsymbol l}^\alpha$ by spectral Hölder on $D^{-1}\Pi_{\boldsymbol l}$ as in IV (4). A degree-$l$ evaluation at link norm $r\ge1$ costs at most $(l+1)r^l$ by symmetric powers. The log of the resulting one-link sum is at most $\alpha\beta r^{1/\alpha}/2+O(\log(2r))$, uniformly for $\alpha$ near $1/4$. Use $c_l\le C(\beta/2)^l/l!$ and Hölder with a summable polynomial weight on $(x^l/l!)^\alpha$, $x=\beta r^{1/\alpha}/2$. The companion sum is $e^x$ times a polynomial bound. The extra integration weight costs $e^{O(R)}$. Now $(R+1)^{1/\alpha}=R^4(e^{-4b}+o(1))$ and $10\beta R^4/8=5n/6$, proving (4).

We need a different bound **without** the inverse norm. For arbitrary input $h$,
$$
            |\mathcal J(fT^2h)|\le e^{n+C n^{3/8}}\|h\| .            \tag{5}
$$
First $D^{-1}T^{-1} fT^2h=E C D h$ by the same cancellation as in (3). This function can be evaluated at the indicated links by its normally convergent series. The two exponentials give factorial Taylor denominators, $C D h$ has factorial degree decay, and the middle shifts cost polynomial factors. These expansions agree with the continuation used in (4) by uniqueness from the real group. Equation (3) also guarantees that (4) is defined on these outputs for some positive $\alpha$.

As in IV (6), integrate the three $X'$ inverse convolutions against one after canceling the outer exponential on the active face. Move the three forward convolutions onto the coordinate $W_j$ of $W$, giving the factor $c_1^3$. External action factors independent of the active links cancel. In $CDh$ keep the real input row $Y'$ integrated last. The resulting integrand, apart from $D(Y')h(Y')$, normalization constants, bounded $W_j$ and exponentials of size at most $e^{O(R)}$ from the other links of $C$, is a sum over the four coordinates of
$$
 e^{-q}\left[(C_1^{-1} M_j C_1)e^{z\cdot x}\right](U),
 \qquad z=\beta(V+W+Y'_U).                                        \tag{6}
$$
Here $M_j$ is multiplication by $x_j$, $C_1$ is the one-link convolution and $Y'_U$ is the link corresponding to $U$ in the same orientation. In particular
$z\cdot U=q+O(R)$ and $|z\cdot z|=O(R^3)$ since $V\cdot V=0$. Neither estimate uses any cancellation in the unknown input $h$.

## 4. Keep the real part of the large exponent

For $x\cdot x=1$ and complex $z,x$ we claim, with a polynomial $P$ in the Euclidean norms,
$$
 |[(C_1^{-1}M_j C_1)e^{z\cdot x}](x)|
 \le P(|x|,|z|)\exp\{\max(0,\operatorname{Re}(z\cdot x))
                                 +C\sqrt{|z\cdot z|}\}.           \tag{7}
$$
The exponential in the operator argument denotes the function of its link variable. In (6), subtracting $\operatorname{Re}q$ in (7) costs at most $n+O(R)$ in total before the square-root error. This gives (5) by Cauchy in the real row. Replacing the real part in (7) by the modulus would fail at this step.

**Multipliers.** For a homogeneous harmonic $H_l$ of degree $l$ the up and down pieces of $M_j H_l$ on the sphere are $x_jH_l-\partial_j H_l/(2l+2)$ and $\partial_j H_l/(2l+2)$. Before restricting, multiply the subtracted term by $x\cdot x$ and take its Laplacian to verify harmonicity. The up and down coefficients after conjugation are
$$
   c_l/c_{l+1}=2(l+2)/\beta+r_{l+1},\qquad
   c_l/c_{l-1}=r_{l-1},\qquad r_l=I_{l+2}(\beta)/I_{l+1}(\beta).
$$
The down piece vanishes at zero. Each $r_{l+h}$ for $h=-1,1$ is a moment $\int_0^1 t^l\,d\mu_h(t)$ with **bounded total variation**, without any positivity assumption. Put $a=\beta/2$. The Bessel series gives $r_j=a/(j+2+a r_{j+1})$ for $j\ge-1$. Truncate after finitely many denominators by setting the next ratio to zero. This converges since the successive Lipschitz bounds on nonnegative tails are $a^2/(j+2)^2$ and $0\le r_j\le a/(j+2)$. The truncation at $j=l+h$ is
$$
      a[(lI+B)^{-1}]_{00},\qquad B=\operatorname{diag}(h+2+k)_{k\ge0}
                                      +a(S-S^*) ,
$$
on the finite list, with $S$ the one-step shift. Eliminate from the last row. The matrix exponential $e^{-uB}$ has norm at most $e^{-(h+2)u}$ by differentiating the squared norm. Integrate $a(e^{-uB})_{00}e^{-lu}$ over $u\ge0$ and push the measure to $t=e^{-u}$. A weakly convergent subsequence of the bounded measures on $[0,1]$ gives the asserted representation. Compare [DLMF 10.33.1](https://dlmf.nist.gov/10.33#E1) for the fraction.

**Harmonics.** Write $p=z\cdot x$, $b=z\cdot z/4$. On the unit sphere the degree-$l$ term of the exponential is
$$
 \left[\sum_{k=0}^{\lfloor l/2\rfloor}
   \frac{(-b)^k(l-k)!}{k!\,l!}
    (x\cdot x)^k\frac{p^{l-2k}}{(l-2k)!}\right]
 \left[\sum_{j'=0}^\infty
      \frac{b^{j'}(l+1)!}{j'!(l+1+j')!}\right].                    \tag{8}
$$
Compare [A. V. Meremianin (41)–(43)](https://pure.mpg.de/pubman/item/item_2221544_1/component/file_2221543/o4_add.pdf#page=11). The first bracket is harmonic by taking the Laplacian and canceling consecutive terms. To check the expansion, set $l=m+2k$ and collect $b^d p^m/m!$, $d=k+j'$. At $d=0$ the coefficient is one. For $d>0$ it is
$$
 \sum_{k=0}^d\frac{(-1)^k(m+2k+1)(m+k)!}{k!(d-k)!(m+k+d+1)!}
 =\frac1{(d!)^2}\int_0^1 \frac{d}{dt}
               [t^{m+1}(1-t)^{2d}]\,dt=0
$$
by the beta integral. All expansions converge absolutely on compact sets even with polynomial factors in the indices.

To sum **after** conjugation, fix $k,j'$ and use $l=m+2k$. Both factorial ratios $(l-k)!/l!$ and $(l+1)!/(l+1+j')!$ are moments in $m$ on $[0,1]$ with masses at most $1/k!$ and $1/j'!$. Each reciprocal $1/(m+c)$ is the moment of $t^{c-1}dt$ for $c>0$ and products use multiplication of the variables. The same holds for $1/(2l+2)$, and the signed ratio measures above acquire a factor $t^{2k}$. A derivative on the first bracket acts either on $(x\cdot x)^k$ or replaces $p^m/m!$ by $z_j p^{m-1}/(m-1)!$ when $m\ge1$. Reindex the latter beginning at zero, multiplying the measures by $t$. Thus the remaining $m$ sum, including the linear factor $l+2$ where present, integrates $e^{tp}$ times a polynomial in $tp,k$ against these measures. Bound it in modulus by the polynomial majorant times $e^{\max(0,\operatorname{Re}p)}$. The remaining double series has terms bounded apart from polynomials by
$|b|^{k+j'}/(k!j'!)^2$. Summing gives the second exponential in (7), for instance by absorbing polynomial factors into $C^{1+k+j'}$ and using $\sum x^{2k}/(k!)^2\le e^{2x}$ for $x\ge0$. This proves (7) including complex determinant-one links.

## 5. A large value in every dyadic window

For $u=D^{-1}1$ we have $C D u=1$. Integration in (6) reduces to [IV148i (6)–(7)](inverse148i.md),
$$
 \mathcal J(fT^2u)=c_1^3 d_\beta\, e^{-q}
        \sum_{l\ge0}(l/\beta+r_l)q^l/l!,\qquad d_\beta>0 .
$$
Indeed the Haar integral of $W_j e^{\beta U'\cdot W}$ is $d_\beta U'_j$, the insertion of the dot product differentiates the unnormalized one-link kernel, and $V$ is null so $(U'\cdot V)^l$ is harmonic. For $n\ge2$ the coefficient times $n!$ apart from the fixed factor is $\Delta^n r_0$, with $\Delta r_j=r_{j+1}-r_j$.

We need a quantitative version of the root test in IV. For every sufficiently large $N$ there is an integer $N\le n\le 2N$ with $|\Delta^n r_0|\ge n^{-C}$. Here are details using the method of [Philippe Flajolet and Robert Sedgewick, Finite differences and Rice's integrals](https://sedgewick.io/wp-content/themes/sedgewick/papers/1995MellinTCS.pdf).

Use the meromorphic continuation
$$
 P(z)=\sum_{j\ge0}\frac{a^{2j}}{j!(z+2)\cdots(z+j+1)},\qquad
 r(z)=\frac{aP(z+1)}{(z+2)P(z)},\qquad a=\beta/2 .                 \tag{9}
$$
The empty product is one. These series give the ratios on nonnegative integers. On compact sets away from the negative integer denominators convergence is normal, with at most simple poles of $P$ there by multiplying out the offending factor. In every right half-plane $\operatorname{Re}z\ge-A$ we have $P(z)=1+O_A(1/|z|)$ and $r(z)=O_A(1/|z|)$ at infinity. The first denominator grows and the others are at least one in modulus there for large $|z|$. Thus each such half-plane has only finitely many poles of $r$. There are none for $\operatorname{Re}z>-2$. Indeed (9) gives the same fraction recursion by the series. On compact subsets sufficiently far along the recursion the tail has positive real part by the series at large positive shifts. Backward substitution preserves it and has no vanishing denominator.

There is at least one pole. Otherwise the identity $r(z)[(z+2)/a+r(z+1)]=1$ makes the entire real-on-real function $r$ zero-free and positive on the real axis. But at large negative half-integers $P(z)$ and $P(z+1)$ both tend to one by dominated convergence, since each denominator factor has modulus at least $1/2$. Hence $r(z)<0$ there.

Choose $A>0$ so the rightmost poles have real part $\sigma>-A$, with no other poles in $\operatorname{Re}z\ge-A$. The residues of
$$
          r(z)\,K_n(z),\qquad
          K_n(z)=\frac{n!}{z(z-1)\cdots(z-n)}
$$
at $0,\ldots,n$ sum to $\Delta^n r_0$. Close to the right from $-A$. The large semicircle vanishes at fixed $n$. On the line the integral is $O(n^{-A})$ since $|K_n(-A+iy)|\le C_A n^{-A}/(1+y^2)$ by retaining the first two factors and bounding the rest at $y=0$. Thus the differences equal the **negative** of the sum of residues at the rightmost poles up to $O(n^{-A})$.

Near each such pole $\zeta$,
$$
      K_n(z)=(-1)^n n^z [g(z)+O(1/n)]
$$
with $g$ holomorphic and nonzero there. Use $z^{-1}\prod_{k=1}^n(1-z/k)^{-1}$ after removing the sign, subtract $z/k$ in the tail logarithms and use convergence of the harmonic sum minus $\log n$ with error $O(1/n)$. The bracket estimate holds with fixed derivatives on smaller disks. Let $d+1$ be the largest pole order on this line. Dividing the differences by $(-1)^n n^\sigma(\log n)^d$ gives
$$
        \sum_{\zeta:\,{\rm order}=d+1} A_\zeta e^{i\operatorname{Im}\zeta\log n}
                    +o(1),\qquad A_\zeta\ne0 .
$$
The integral of the squared modulus of this exponential polynomial on every interval of length $\log2$ has a uniform positive lower bound. Its Gram matrix at the origin is positive definite by linear independence, and translation only rotates the coefficients. The derivative is bounded, and the logarithmic grid in that interval has mesh $O(1/N)$. This gives the stated polynomial lower. By Cauchy's coefficient bound on $|q|=n$ and Stirling, for one angle at each selected $n$,
$$
                      |\mathcal J(fT^2u)|\ge e^{n-O(\log n)} .       \tag{10}
$$

## 6. Locate both spectral windows

Write $P_I$ for a transfer energy projection. The original input has some fixed positive regularity, $u=T^\gamma u_0$ for every $0<\gamma<1/4$. Indeed $u=D(D^{-2}1)$, and the Taylor term of order $j$ in the parentheses has degree at most $4j$ and norm at most $C^{1+j}/j!$. Apply $C^{-\gamma}$ term by term, use $(4j)!\le C^{1+j}(j!)^4$ and then the first interpolation bound in §2.

Take the $n$ and angle in (10). By (5) replacing $u$ by $h=P_{[0,K n^{3/8}]}u$ costs at most
$$
          \|u_0\|\exp\{n+(C-\gamma K)n^{3/8}\}.
$$
Choose $K$ sufficiently large. The lower (10) survives up to a constant. Put $y=fT^2 h$. We may also restrict the outgoing index. Here $d_0$ is fixed as in (3) for slack $1/2$.

* On $E_i<\epsilon n\log n$ use (4) with $b=1$ and $\epsilon=1/[4(1+d_0)]$. Relative to $T^{-a_n}y$ this pays $(1+d_0)\epsilon n$ in the exponent. Thus (3) gives an exponent at most $[(5/6)e^{-4}+1/4+o(1)]n$.
* On $E_i>H n\log n$ use (4) with $b=-2d_0$ and estimate relative to $T^{-a_n}y$ again. The exponent is at most $[(5/6)e^{8d_0}-d_0 H+o(1)]n$. Choose $H$ fixed to make it less than $n/2$ eventually.

In both steps $\|T^{-a_n}y\|\le e^{O(\sqrt n)}\|u\|$ by (3) and $2\ge a_n+1/2$. Subtract the two contributions from (10), then apply (4) with $b=0$ on the middle interval $I=[\epsilon n\log n,H n\log n]$. We obtain
$$
 \|T^{-5/4}P_I f T^2 P_{[0,K n^{3/8}]}u\|
                       \ge e^{(1/6-o(1))n}.                         \tag{11}
$$
All output projections here preserve the domains on which they are evaluated. This step requires only the inverse on a finite-dimensional interval.

The squared Hilbert–Schmidt norm of the indicated matrix is therefore at least $e^{(1/3-o(1))n}$, absorbing $\|u\|^2$. It is the sum of $e^{(5/2)E_i-4E_j}|f_{ij}|^2$ over these pairs. All factors commute with flat flips, $u$ is neutral, and (11) already holds for the neutral block. The price of changing to the thermal weights in (1) is at most $\exp[(t-3/2)_+K n^{3/8}]$ in the lower bound. Also $Z_t\le Z_{t_0}$. For any large $Y$ take $N=\lfloor Y/(4H\log Y)\rfloor$. Then $n\asymp X$, $I\subset[\delta Y,Y]$ for some fixed $\delta>0$, and enlarging $K$ by a fixed factor gives (2). Choosing $c_0$ small enough proves (1)–(2). The selected pairs have $E_i>E_j$ eventually, so the divergence persists for all larger $a$. The proposed extra damping costs only $e^{o(n)}$ for $p<8/3$.

Finally if $T^{-5/4} f T^b$ were bounded on all inputs at any finite $b\ge0$, following it on the right by a strictly positive power of $T$ would give a Hilbert–Schmidt operator. Taking the total incoming power $5/4+t/2>b$ contradicts (1). Even inclusion $fT^b\mathcal H\subset\operatorname{Ran}T^{5/4}$ would imply boundedness by the closed graph theorem.

These are lattice energy differences. The constants in the localization are for a fixed volume and coupling. No estimate on the low edge or the absolute two-tail test of [CR59 §3](critic59.md) follows. [Finite checks](hot149i.py) test the shift, harmonic and residue calculations and the need for a signed summation.
