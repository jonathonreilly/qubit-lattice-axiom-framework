# AP208b. A bounded product test classifies signed polynomial filters of a Maxwell scalar

26 December 2026 UTC. Working argument for the power-trajectory construction of [sharp poles §§1–5](poles208b.md) and its named volume-first Wilson hypotheses. No general classification of lattice observables is assumed or obtained.

## 1. Result

Use $O$, the column $c=C_{\cdot,12}$, $D_s$, $\Delta$ and $O_P=P(\Delta)O$ from [the two signs](poles208b.md). Allow **arbitrary real** polynomials $P_j$. Suppose their scalar returns
$$
 F_j(T)=\int_0^\infty s^2P_j(s)^2D_s(T e_0)\,ds
$$
are bounded in $j$ at every $T>0$. It is enough to have this at a sequence tending to zero. Take one fixed $t>0$, $b=t e_0$, $R=8t$, $a=R\omega$ for $\omega\in S^3$. At $b$ use the bounded $F_{12}$ exterior reading $Y_b$ in the pole construction. At $a$ use $Y_{a,u}$ of the same form with $F_{12}$ replaced by $u\cdot F$. Use the same radial unit-integral bump supported in radius $<t/16$ and the 21 unit vectors
$$
             u=e_I,\ (e_I+e_J)/\sqrt 2\quad (I<J)
$$
of the six-dimensional two-form space (six singles and fifteen sums). Test
$$
      \sup_{j,\omega,u} |E\,Y_{a,u} O_{P_j}(0)Y_b|<\infty.          \tag{1}
$$

* Already at **one** $t$, (1) implies local uniform subsequential convergence of the polynomials on $\mathbb C$. Every nonzero limiting two-point function has a continuous mass density charging every open positive interval. A sharp pole and a positive lower edge are excluded for this filtered class.
* Suppose (1) holds at **arbitrarily small** $t$, allowing different constants, and
$$
             \limsup_j F_j(2^{-k})\le C2^{kA}\quad(k\ge0).          \tag{2}
$$
Then every nonzero limiting two-point function is given by a **polynomial** $P$ of degree $d$ with $8+4d\le A$. In particular a nonzero return with $A=2$ cannot survive these products, regardless of cancellations between coefficients. No degree bound is imposed on $P_j$.

The Wilson diagonal version in §4 needs only bounds on the separated norms of the **one product** of the central reading with $Y_b$ at each tested $t$, in the finitely many axial orientations. There is no general assumption that separated bounds on the factors imply such a bound on their product.

## 2. Recovering the coefficients

Write $P(z)=\sum p_n z^n$. As in the Gaussian tilt calculation of [the two signs (4)](poles208b.md), the cross term before its scalar multiplier is
$$
 u\cdot S_P(\omega)=
   \left.P(\Delta_y)\big[
     (C(a-y)u)\cdot c(b-y)\big]\right|_{y=0}.
$$
The multiplier, apart from fixed positive factors and the inverse determinant, is $u\cdot v$ with $v=C(a-b)e_{12}$. Both bump variances are equal for unit $u$ by radial averaging of the Fourier projection, or just uniformly bounded. The determinant of identity plus covariance is at least one and bounded above at this fixed scale, and the mean of the two exponential readings is bounded below by a positive constant by Jensen. The two diagonal terms are bounded uniformly by Cauchy and the assumed $F_j(t),F_j(R)$ bounds. Indeed $|C(x)u|^2=1/(\pi^4|x|^8)$ for unit $u$, with the integral representation used in the pole note. Thus (1) bounds
$$
                        (u\cdot v)(u\cdot S_{P_j})
$$
for each of the 21 vectors. This bounds every entry of the symmetric part of $v S_{P_j}^{\mathsf T}$ by polarization. Its Frobenius norm is at least $|v||S_{P_j}|/\sqrt2$ and $|v|=\pi^{-2}|a-b|^{-4}$ is uniformly positive. In particular the component at $12$ of $S_{P_j}$ is bounded on the entire sphere. Using only one component in the original exterior reading could lose control at zeros of the multiplier.

Put $K_n(\omega)=(S_{z^n}(\omega))_{12}$. This is a spherical harmonic of degree $n+2$. Indeed each Laplacian differentiates the two harmonic factors once each, so dependence on $a$ lies in the derivatives of order $n$ of the curl column, harmonic and homogeneous of degree $-4-n$. The angular eigenvalue of minus the spherical Laplacian is $(4+n)(2+n)$ by the four-dimensional polar Laplacian. Equivalently multiply by $|a|^{2n+6}$ to obtain a homogeneous harmonic polynomial of degree $n+2$, using that the column consists of second derivatives of $|a|^{-2}$ times constants. Distinct degrees are orthogonal by integration by parts. At the pole, homogeneity of both differentiated columns gives
$$
 K_n(e_0)=(Rt)^{-n-4}\,\Delta^n|c|^2(e_0)
         =\frac{4^n(n+2)!(n+3)!}{12\pi^4 (Rt)^{n+4}},
$$
where $\Delta |x|^{-h}=h(h-2)|x|^{-h-2}$.

For probability surface measure, evaluation at a point on degree $l$ costs at most $\sqrt{\binom{l+3}3}$ in second norm. Indeed the sum of the squares of an orthonormal basis is constant by rotation invariance, its integral is the dimension, and that dimension is bounded by the number of homogeneous monomials. Orthogonality applied to $\sum p_{j,n} K_n$ now gives
$$
        |p_{j,n}|\le C_t (n+3)^2
                   \frac{(Rt/4)^n}{(n+2)!(n+3)!}.                 \tag{3}
$$
This does not estimate an alternating sum by the sum of its absolute terms before isolating the degrees.

Pass to a subsequence converging coefficientwise. The majorant gives locally uniform convergence to an entire $P$. Thus $s^2P_j(s)^2 ds$ converges vaguely to $s^2P(s)^2ds$. At fixed positive $T$ the tail beyond $s=K$ contributes at most $e^{-T\sqrt K/2}F_j(T/2)$, by the radial Fourier integral. Therefore every limiting return has this density, and a nonzero analytic $P$ cannot vanish throughout a real interval.

## 3. Why the surviving filter is a polynomial under (2)

When (1) holds for $t$ tending to zero, (3) gives for $Q(z)=P(z^2)$
$$
                        |Q(z)|\le C_\epsilon e^{\epsilon |z|}
                        \quad(\epsilon>0).
$$
Indeed the factorials dominate $(n!)^2$ after absorbing the displayed polynomial, and $\sum x^{2n}/(n!)^2\le e^{2x}$ for $x\ge0$. The radius factor $\sqrt{Rt}$ can be arbitrarily small. The limit $P$ is the same along the chosen coefficient subsequence at every scale.

For dyadic $L\ge1$ use $D_s(e_0/L)\ge c L^2$ at $0\le s\le L^2$ by scaling the momentum integral. The limiting (2) implies
$$
                \int_0^L u^5 |Q(u)|^2\,du\le C L^{A-2}.
$$
If $A<2$ this already forces zero. Otherwise the entire primitive $G(z)=\int_0^z Q(w)\,dw$ grows polynomially on the real axis by Cauchy with the integrable weight $u^{-5}$ on $[1,\infty)$ and evenness of $Q$. It still satisfies every positive exponential bound.

For completeness take a large integer $N$ and divide $G(z)$ by $C(z+i)^N$ in the upper half-plane so the modulus on the diameter of any upper half-disk is at most one. On the arc of radius $U$ its log modulus is at most $C_\epsilon+\epsilon U$. The harmonic function
$$
    \frac2\pi\arg\frac{U+z}{U-z}
$$
is one on the arc, zero on the diameter and $O_z(1/U)$ for fixed $z$. The maximum principle for the log modulus gives the corresponding interior upper, with harmless endpoints by continuity of the quotient and the diameter bound. Send $U\to\infty$ then $\epsilon\downarrow0$. Use $z-i$ below. Thus $G$ grows at most polynomially everywhere and is polynomial by Cauchy estimates. So are $Q$ and $P$. For nonzero degree-$d$ leading term, restriction to $L^2/2\le s\le L^2$ in the return gives a lower $c_P L^{8+4d}$. This proves the threshold, including the nonzero constant case at eight.

## 4. What the Wilson statement requires

Use exactly the power scaling, separated reflection laws and LS160i joint-reading hypotheses of [the pole construction](poles208b.md). For a prescribed sequence of fixed-stage filters implement its §5, including all dyadic positive lags by a growing finite list. At stage $j$ and each of the first $j$ chosen radii $t$, include in the approximation list **one** maximizing $(\omega,u)$ for the ideal absolute mixed expression in (1) at that stage. A maximum exists by smoothness on the compact sphere. Take the smoothing, finite differences, clipping and mesh thresholds after these choices. Each stage still requires only a finite list of fixed bounded readings. The angular optimization does not use the Wilson samples.

At a maximizing position there is an axis $i$ with $|a_i|\ge R/2=4t$. A reflection plane perpendicular to that axis at signed distance $2t$ from the center separates the outer bounded reading from the central product $f_m\,Y_{b,m}$ with room on both sides. Round the plane to a mesh site. If the reflected norms of this product stay bounded on those eight planes, reflection Cauchy bounds the tested mixed expression since the opposite reading has raw norm at most one. This suffices for (1), even without uniform LS error in the angle. If using centered product norms, the discarded product mean is bounded by the same inequality between its two factors across the plane halfway to $b$, using the shorter-lag scalar bound. Conversely an ideal pole approximation forces the maximum in (1) to diverge along the pole sequence, hence an unbounded product norm on at least one fixed orientation after a subsequence. The earlier squared-polynomial example needs just its single fixed collinear test.

This is a classification of **two-point limits of this diagonal experiment**. It does not transfer arbitrary mesh-dependent filters through LS160i. It does not identify higher correlations with those of the polynomial limit, and does not assume an LS comparison on the intended logarithmic calibration. The scalar class with bounded products at one radius still cannot open a positive edge on the massless control. At many radii the finite degree threshold gives a more restrictive test for proposed extensions. [Finite checks](angular208b.py) concern the polarization, harmonic projections, scale and a failed sign test. Independent review of the full implication remains open.
