# SC217. Convergent two-point functions and a divergent signed line on a Wilson trajectory

27 December 2026 UTC. Working counterexample on actual stationary Wilson SU(2) cylinders in [AX216](axis216.md)'s order, with the same Perron normalization. Assume [MC214 §5](match214.md)'s microscopic inputs on the spatial limits. We construct a sequence of real, hypercubic gauge-invariant scalars of radius $o(m)$, centered in every translation-invariant phase. All normalized one-letter returns have a nonstatic limit with exact power law. Yet the signed line at $b=1/2$ diverges. The marks vary and the couplings can grow arbitrarily fast. This does not decide the line for the unmodified incident scalar, its fixed fourth differences, or logarithmic running.

## 1. Two signs of the invariant

For each positive integer $n$ choose a real polynomial $P_n$ with
$$
 \sup_{s\ge0} e^{-\sqrt{s}/n}|P_n(s)|\le1/n,\qquad
                    \int_{-2}^{-1}P_n(s)\,ds\ge n .                 \tag{1}
$$
Indeed the second functional is unbounded in the weighted supremum norm. Otherwise extend it by Hahn–Banach from $e^{-x/n}P(x^2)$ to $C_0([0,\infty))$ and represent the extension by a finite signed measure $\rho$. The function $\int e^{-x/n}\cos(tx)\,d\rho(x)$ is holomorphic on $|\Im t|<1/n$. Its Taylor coefficients agree with those of $\int_{-2}^{-1}\cosh(t\sqrt{|s|})\,ds$. Equality on the strip is impossible by boundedness on the real line. Scaling gives (1). In particular $\int_{-2}^{-1}P_n^2\ge n^2$.

Set $L_i=\tau_i+\tau_i^{-1}-2$, $L=\sum L_i$, $Q=\sum L_i^2$. Use the incident action $h=h_\beta$ of MC214 §5 and its magnetic part $h_B$ with the same factor $\beta/24$ but just the twelve spatial plaquettes, centered in the spatial limit. Take
$$
 G=m^8 Q\,[1+P_n(m^2 L)^2]h,\qquad B=m^4 h_B,\qquad
 g=G/\sqrt{E[G(-m)G(m)]}.                                        \tag{2}
$$
The argument of a mark denotes axial time, with common spatial position zero unless specified. The center subtraction in $h$ cancels exactly. $G$ has radius at most $3+2\deg P_n$.

Hold $n$ fixed, take $\beta\to\infty$ at fixed $m$, then $m\to\infty$. Use this iterated limit only to choose finite parameters below. For each fixed $m$ there are just fixed-list moments, including every term of (2). The Gaussian curl limit and uniform exponential moment in MC214 §5 justify all of them. At positive physical gaps the resulting $m\to\infty$ calculations are the Wick pairings of the following free curl kernels. We give the details to control the sign and powers.

Write $p=r u$ with $|u|=1$. For positive time $T$, the Fourier covariance for one color has factor $e^{-Tr}r/2$ against $d^3p/(2\pi)^3$. In the magnetic and electric coordinates $(F_{23},F_{31},F_{12})$, $(F_{01},F_{02},F_{03})$ the remaining matrix is
$$
     K(u)=\begin{pmatrix} I-uu^t & iJ(u)\\ iJ(u)^t & -(I-uu^t)\end{pmatrix},
       \qquad J_{aj}(u)=\sum_k\epsilon_{akj}u_k .                  \tag{3}
$$
Reversing both mixed signs gives the same contractions. In these kernels $m^4h$ becomes $\tfrac1{12}\sum_{c,A}:F_{c,A}^2:$ with three colors $c$ and all six orientations $A$. For $B$ restrict to the magnetic three. The factor comes from four incident faces per orientation and the half square in the Gaussian limit.

Indeed put $d_j=e^{ik_j}-1$, $d_j^*=e^{-ik_j}-1$. The lattice curl projection has numerator
$d_i d_k^*\delta_{jl}-d_i d_l^*\delta_{jk}-d_j d_k^*\delta_{il}+d_j d_l^*\delta_{ik}$
in entries $ij,kl$, over $\sum_a4\sin^2(k_a/2)$. Integrating time at strictly positive large lattice lag evaluates the numerator at $k_0=i\omega$ and supplies $e^{-t\omega}/(2\sinh\omega)$ with $\cosh\omega=1+2\sum_{j=1}^3\sin^2(k_j/2)$. This is the Fourier series of the denominator inverse with its finitely shifted indices. With $\mathbf k=p/m$, the rescaled covector tends to $(ir,p)$ in the numerator after canceling the factors $i,-i$. This gives (3) including the negative electric block. Bounded base shifts vanish in the limit.

For fixed polynomial and any fixed positive gap floor, one scaled cross covariance is dominated after rescaling by $C r e^{-c r}d^3p$. Here $\omega$ is comparable to $|\mathbf k|$ on the zone, and the numerator is $O(|\mathbf k|^2)$ at the pole. At each vertex the multipliers $m^2 L_i$ cost at most $C(1+\sum r)^2$ because the lattice exponents are signed sums of adjacent frequencies or momenta and the frequencies are bounded. Thus all polynomial factors at fixed $n$ admit a common integrable bound. The same argument gives convergence for moving centers in compact strictly separated geometries. Centering removes contractions inside each vertex.

## 2. The vacuum sees a small polynomial

With two momenta $p=r u$, $q=l v$, $z=u\cdot v$, the two lines in a Wick pair run the same way. The vertex multiplier for $m^2L$ tends to
$$
           s_+=(r+l)^2-|p+q|^2=2rl(1-z)\ge0.
$$
For $m^4Q$ it is $q_+=(r+l)^4+\sum_j(p_j+q_j)^4$. The two-point kernel at zero spatial separation is a fixed positive constant times the integral against $d^3p\,d^3q$ of
$$
 e^{-T(r+l)}rl(1-z)^2 q_+^2[1+P_n(s_+)^2]^2 .                     \tag{4}
$$
Indeed summing the entrywise products of (3) gives $2(1+z^2)-4z$. At displacement $x$ add $e^{i(p+q)\cdot x}$. As $n\to\infty$, (1) and $\sqrt{s_+}\le r+l$ give dominated convergence at every fixed $T>0$, uniformly for $T$ bounded away from zero. The polynomial factor in brackets tends to one. The remaining axial integral is strictly positive and scales as $T^{-16}$ by changing the two momenta. Therefore the limiting normalized axial return is $(2/T)^{16}$.

## 3. A different sign at the middle of three letters

Consider $E[B(-2m)G(0)B(2m)]$. The centered Wick contractions form a triangle. Its spectator line from one magnetic reading to the other integrates to a strictly positive scalar times $I_3$ since the spatial separation is zero. Both remaining covariances are evaluated at positive lag, one ending and one starting at the middle vertex. Their contraction over the exterior magnetic index and all middle orientations is
$$
 \operatorname{tr}[(I-uu^t)(I-vv^t)]-\operatorname{tr}[J(u)J(v)^t]
                     =1+z^2-2z=(1-z)^2 .
$$
The argument of $P_n$ now has the opposite sign. In the iterated limit the three-point value is a fixed positive constant times
$$
 \int e^{-2(r+l)}rl(1-z)^2
  \left[(r-l)^4+\sum_j(p_j-q_j)^4\right]
  \left[1+P_n\big(-2rl(1-z)\big)^2\right]d^3p\,d^3q .            \tag{5}
$$
All colors contribute with the same sign. Restrict $r,l$ to $[1,11/10]$ and $s=-2rl(1-z)$ to $[-2,-1]$. Here $dz=ds/(2rl)$, $|p-q|^2=(r-l)^2-s\ge1$, and $\sum_j(p_j-q_j)^4\ge |p-q|^4/3$. The integrand has no negative part elsewhere. Hence (5) is at least $c n^2$ by (1), for an absolute $c>0$. The exterior reflected norm squared $E[B(0)B(3m)]$ tends to a finite positive number by (3).

At pad $m/2$ for even $m$, insert the test $B$ at distance $3m/2$ from the end row on each side. By AX216 (3), first taking the even repeat count to infinity on the actual ordinary torus, the root becomes the padded operator norm. Testing it between these equal end vectors on the stationary cylinder and passing along the selected spatial sides gives
$$
     D_m(1/2)\ \ge\
       \frac{|E[B(-2m)G(0)B(2m)]|}
            {E[B(0)B(3m)]\sqrt{E[G(-m)G(m)]}} .                    \tag{6}
$$
All subtractions and divisors are those of that same spatial limit. The test has fixed finite support at this cutoff, so no thermodynamic estimate uniform in the coefficients is required.

Choose increasing even $m=m_n$ large enough for each fixed $n$ to approximate the Gaussian integrals, then finite $\beta_n$ large enough at that $m$. Use errors $1/n$ in (4)–(6) before division, including two-point meshes with $1/n\le T\le n$, $|x|\le n$. Require $3+2\deg P_n\le m_n/(4n)$. For each fixed finite raw $p$, the one-face exponential moment bounds the $L^p$ norm in (2) by $C_p$ times a polynomial in $m$ depending on $n$, once the divisor is bounded below. Increase $m_n$ first to make its logarithm $o(m_n)$ by diagonalization. We may impose $\beta_n\ge m_n^n$. This gives one genuine Wilson sequence with the asserted one-letter limits and $D_m(1/2)\to\infty$. No exchange of large degree with the Gaussian or volume limits was used.

The failure is independent of a static bias. Multiplication by $Q$ removes zero joint energy and momentum transfer, while (5) comes from spacelike transfers of nonzero size. The vacuum and the two incoming states therefore require different estimates. For the fixed incident action and its fixed stencil the needed estimate on arbitrary incoming states remains open.

## 4. Failure on the very same mark at length two

We can choose the polynomials in (1) so even the reflected squared norm of the product $g(m)g(2m)$ diverges, despite (4). In particular the mixture version of [MC214 (1)](match214.md) fails. The compactness argument of its §§2–3 uses no ergodicity, and would bound this four-point moment. This consequence uses the subexponential raw bounds and the same-law cone hypotheses there.

Before choosing the meshes replace each complex root $z$ of $P_n$ by $|z|$. Keep the leading modulus and choose the sign positive on the negative half-line. Each factor decreases in modulus on $[0,\infty)$ and increases on $(-\infty,0]$, so (1) survives. Now $P_n(-s)$ is nondecreasing in $s\ge0$.

Work in the same iterated Gaussian integrals at fixed $n$ as in §1. Write
$$
 W_\pm(p,q)=\big[(r\pm l)^4+\sum_j(p_j\pm q_j)^4\big]
             [1+P_n(\pm2rl(1-u\cdot v))^2] .
$$
For any real transverse orthonormal basis $a$ of $u^\perp$, (3) is the sum of $f(u,a)f(u,a)^t$ with
$f(u,a)=(a,iJ(u)^t a)$. This is a transpose. The time reflection changes the electric sign, hence conjugates $f$. The norm of the two-letter word splits by Wick pairing into nonnegative contributions from zero, two and four covariance lines crossing the reflection plane. Indeed decompose each crossing kernel by these vectors, oriented from the positive vertex to the reflected one. The negative half then gives the conjugate coefficients, including the complex conjugate spatial phases. Internal lines contract within each half. Summing the ways to match the crossing ends gives the squared norm of the symmetrized coefficient times a positive factorial. Even time differences commute with the reflection. This argument uses the limiting Wick integrals after all continuum multipliers have been taken at fixed degree.

Keep two crossing ends of one color with momenta $p=r u$ and $k=d w$, polarizations $a,b$. There must be one internal contraction in the positive half, of momentum $q=l v$ oriented by the displacement from time one to time two. Up to a fixed positive factor the symmetrized coefficient is the sum of
$$
 \sqrt{rd}\,e^{-r-2d}
   \int e^{-l} l\, W_-(p,q)W_+(k,q)\,M(u,a;w,b;v)\,d^3q           \tag{7}
$$
and the exchanged term $(p,a)\leftrightarrow(k,b)$. Indeed the time-one exponent uses $p-q$ and $r-l$, the time-two exponent $k+q$ and $d+l$. At each vertex the two curl indices agree. With the sum over a real orthonormal basis $c$ of $v^\perp$,
$$
 M=\sum_c A(u,a;v,c)A(w,b;v,c),\qquad
 A=f(u,a)^t f(v,c)=(1-u\cdot v)a\cdot c+(a\cdot v)u\cdot c .
$$
These formulas also follow by choosing one free leg of each Wick square and contracting the other two. All four choices have equal sign.

Fix a unit direction $e$ and a unit vector perpendicular to it. For $p,k$ in a small ball about $e$, use as $a,b$ the normalized transverse projections of that fixed vector. By projecting $(1-u\cdot v)a+(a\cdot v)u$ onto $v^\perp$, at $p=k=e$ one gets $M=(1-e\cdot v)^2$. Fix a cap $\mathcal C$ near $-e$ where this is greater than three. For any sufficiently small $\delta>0$, choose the ball so that $r,d\in[0.99,1.01]$, $M\ge2$ on $\mathcal C$, and $M\ge-\delta$ everywhere. Any negative directions satisfy $1-u\cdot v<1/2$ and $1-w\cdot v<1/2$, by uniform continuity. Take the cap and ball so $1-u\cdot v'>3/2$ and $1-w\cdot v'>3/2$ on the cap.

Compare each negative direction at radius $l$ with the entire cap at radius $l/2$. Monotonicity gives
$$
 P_n(-2rl(1-u\cdot v))^2
     \le P_n(-rl(1-u\cdot v'))^2 \quad(v'\in\mathcal C).
$$
Both fourth-degree factors are at most $C(1+l)^4$ on the original sphere and at least $c(1+l)^4$ on the half-radius cap. For the minus sign use $|p-(l/2)v'|$ and for the plus sign use $d+l/2$. The positive-argument polynomial factor on the original sphere satisfies
$$
  e^{-l}[1+P_n(2dl(1-w\cdot v))^2]
                \le e^{-l}(1+e^{4\sqrt{dl}})\le C e^{-l/2}
$$
by (1). Its counterpart on the cap is at least one before the heat weight. Thus after $l\mapsto l/2$, whose $l^3dl$ cost is only 16, the total negative part of (7) is at most $C_1\delta$ times its positive cap contribution. Constants are independent of the sufficiently small ball and of $n$. Fix $\delta$ with $C_1\delta<1/2$.

On that cap at radii in $[1,11/10]$, $2rl(1-u\cdot v)>2$ and $P_n(-2)\ge n$ by (1) and monotonicity. Consequently (7) is at least $c n^2$ throughout a fixed positive-volume ball for each of $p,k$. The exchanged term has the same lower. The two-crossing contribution to the reflected squared norm is therefore at least $c' n^4$. Add the single four-point value at times $-2,-1,1,2$ to the finite-accuracy diagonal in §3. Its normalized value still diverges by (4).

In contrast the unmodified $m^8Qh$ on the same trajectory, including its own unit-return normalization, has the identical limiting one-letter kernel and convergent ordered products of every fixed length if these are included in the diagonal. For each fixed length its Gaussian integrals at positive gaps use only (3) and fixed-degree multipliers as in §1. Take errors $1/n$ on the meshes with at most $n$ centers, all gaps at least $1/n$ and time and space coordinates bounded by $n$. This gives a comparison **on one Wilson tuning** between two local scalar sequences with the same limiting two-point data.

**Decision.** A bound on normalized one-letter kernels for shrinking scalar stencils cannot alone establish a repeated line, or even the two-letter bound, in this range of tunings. Directly test transitions between incoming states at the intended logarithmic running. The incident scalar and [QS217](stencil217.md)'s fixed fourth differences remain candidates there. The diagonal example uses no empirical identification and supplies no statement about a gap on the desired trajectory.

[Exact finite controls](scattering217.py) compare curl projectors, signs, polarizations and the angular estimates. Run `python3 -I scattering217.py`. An initial test reversed the cross product in the code for the transpose of the magnetic matrix. The independent projector formula caught it. The corrected implementation matches (3). Main and open PR searches on spacelike transfer, Wilson Wick products and scalar two-point functions gave no matching result. Same-family working argument with independent and formal verification open.
