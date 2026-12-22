# LR159i. A local reading beyond the range of free record approximation

22 December 2026 UTC. OpenAI Codex. Working proof on [PG](patch159i.md), [FI](integral159i.md) and [BP](bulk159i.md). The failure of the time upper in BP does not by itself exclude a gap. We give a separate test on the ordinary infinite-volume state.

## 1. Result

Use any translation-invariant Gibbs law for the pure isotropic four-dimensional SU(2) Wilson specification. Take $m\to\infty$, $\beta\ge m^{3+\epsilon}$, fixed $\epsilon>0$. Use a free box of width $\lfloor Am\rfloor$ for fixed $A>0$, counting all endpoints. In the small local frame of [LC158i §1](local158i.md) use the **ordinary curl of the principal link logs**. Explicitly, write $\mathcal A_i(x)=\log U_i(x)$ in a vertex gauge with
$$
             d^*\mathcal A=0,\qquad
             \|\mathcal A\|_4\le \exp[-(\log\log(m+10))^2] .
$$
Here $d^*$ uses just the links of the box and includes boundary vertices. For real smooth compactly supported $\phi$ in $(0,A)^4$ put
$$
       X_m=\lambda\langle w,(d\mathcal A)_{12}\rangle,\qquad
       w_x=m^{-2}\phi(x/m),\qquad \lambda=\sqrt\beta .
$$
Use bounded Lipschitz functions of $|X_m|$ (specified value zero on infeasible boxes). This is local, Borel and gauge invariant by the small-frame uniqueness of [BG §3](gauge158i.md) up to constant color rotation, using compact projection as in LC. The observable does not use a global frame.

For any fixed translated and time-reflected placements the joint moments of these bounded radial functions converge to those for three independent copies of the centered Gaussian with test covariance
$$
          \int_{\mathbb R^4} \overline{\widehat f(p)}\widehat g(p)
                       \frac{p_1^2+p_2^2}{|p|^2}\frac{d^4p}{(2\pi)^4}. \tag{1}
$$
Use the reflected profiles for the reflected arguments. The same holds for ordinary periodic cubes of side $s$ with $s/m\to\infty$. This is a statement about the readings, including fixed products. It gives no comparison on all link events at these lengths. Indeed [OB158i](odd158i.md) separates the full measures if $m^4/\beta\to\infty$.

## 2. Which Gaussian coordinates can be used?

We spell out the tilted comparison because an exceptional set harmless in the partition may be large on a replicated event. Work initially on a periodic cube of side $N=K\ell$, $\ell$ a sufficiently large fixed multiple of $m$ rounded up to contain the whole placement with a spare collar, $K=2\lceil J^4\rceil$, $k=K^4$, $J=\log\beta$. Use $k$ copies reflected as in [TP158i §2](tile158i.md). For a fixed product $0\le f\le1$ of the readings, write $S_f$ for the sum. Affine rescaling and finite linear combinations suffice for signed bounded factors, with infeasible values treated consistently. Put $\theta=\pm J^2/k$. We show
$$
           \log E_{\rm Wilson}\exp(\theta S_f)
                         \le \theta k b_f+o(J^2),                    \tag{2}
$$
where $b_f$ is the Gaussian target. First suppose $J=O(\log m)$, taking $d>0$ small enough that $N\le\beta^{1/3-d}$.

Use PG where (1) there applies. The coverage failure in its proof costs $\le C\exp(-cJ^6)$ even after the polynomial union, from the Gaussian maximum and CV, so $e^{J^2}$ is harmless. Below PG's lower length bound one can instead use BG with $\|\lambda F\|_2\le C N^2 J$, discarding probability at most $e^{-cN^4 J^2}$ by CT's cap bound. This gives $X,T\le P_0 N^2$, which are below $\lambda\beta^{-d/8}$ for $N<\beta^{1/4-d/8}$. Use that enlarged fourth-norm and background cutoff in this case. PG §3's uniqueness and all estimates of FI and BP §§2–3 use only a power margin in $U_0/\lambda$ and $N^3/\beta$. The tail bounds in FI use $N$ diverging at least as a fixed power here, by $J=O(\log m)$.

Discard $T>J^2$ by BP §§2–3, extracting $e^{-cJ^4}$ before the angular integral. On the remaining backgrounds, FI §3 discards a further $e^{-c N^2}$ up to the factors there. In the variable $y=g+h(g)$ of FI the density on $\mathcal A$ after extracting $\exp(\kappa V/\beta)$ has bounded second moment against standard Gaussian, uniformly for $T\le J^2$. Indeed (9) there has uniform $o(1)$ remainder even after fixed log powers by the explicit power margins, the extended polynomial has Lipschitz constant $o(1)$, and its mean is $\kappa V/\beta+o(1)$ by BP (2)–(4). Apply CW (5) with coefficient two. This proves the bound without squaring the original cubic tilt. All ordinary background factors now integrate with bounded relative cost by BP. Thus to show (2) we can use Cauchy against this second moment on $\mathcal A$. In particular we may discard Gaussian exceptions of probability $\le e^{-J^4}$ before tilting.

Use $W(v)$ for the linear map from standard coordinates to the co-closed field. The actual field is
$$
              W(g)=W(y)-W(h(y))+W(e),\qquad |e|\le P_0 N^3/\beta      \tag{3}
$$
by FI (6). On $\mathcal A$, $|h(y)|\le P_0 N^2/\lambda$ and $\|W(g)\|_4\le P_0 N$. For any polynomial number of fixed linear functionals of standard coordinates of norms at most $P_0$, their values on $h(y)$ are $O(P_0 N/\lambda)$ except at Gaussian probability $\le e^{-J^4}$. Indeed each is centered by the vanishing contraction in FI §2. On $X(y)\le H N$ for a sufficiently large polynomial $H$, the Lipschitz bound is $P_0 N/\lambda$ by FI (2). Extend by projection as there, with negligible mean error, then use CW (5) with a sufficiently large log factor and a union bound. This step is needed since $|h(y)|$ itself may grow.

## 3. The gauge error in a smooth curl

On each reading box remove wrap signs and use $Q_a$ from [CV §4](change159i.md), based at its own corner. In this frame the links are
$$
             \exp(Z_i/\lambda)\exp(b_i/\lambda),\qquad
 Z_i(x)=O_x W_i(g)(x),\quad O_x=\operatorname{Ad}_{Q_a(x)} .
$$
Here $|b_i|\le C T m/N^2$, $|\nabla b_i|\le C T/N^2$, $\|O-I\|_\infty\le C/K$, and $|\nabla O|\le C/N$. Use $O$ for this rotation only. Pulling back a reflected link changes the log by a sign and a shift. One can always work in the original orientations with the pulled-back test, since incidence commutes with reflection. Write $A'$ for the principal log in this frame. Then
$$
 \lambda A'=Z+b+E,\quad
 \|E\|_4\le C\|Z\|_4\|b\|_\infty/\lambda,\quad
 \|A'\|_4\le P_0 N/\lambda .
$$
The first error estimate follows by vanishing of the two-factor log remainder when either input vanishes.

The mean-zero free potential $\psi=(d^*d)^{-1}d^* A'$ satisfies
$$
       \|\psi\|_\infty\le P_0(1/\lambda+N^2/\beta)                   \tag{4}
$$
off the indicated Gaussian exception, simultaneously in all boxes. To see this, one row of the free potential map has $4/3$ norm $\le P_0$. This follows from the even and odd extensions of BG §2 and its order minus one kernel sum. Paired against $O W(y)$ it gives a Gaussian of standard deviation $\le P_0$ by the fourth-norm bound on unit variations. Use the Gaussian tail and the union bound over all rows. The $h(y)$ term costs at most $P_0 N^2/\lambda$ before division by $\lambda$, even by its norm. The other terms follow by (3) and the fourth norms of $b,E$. This proves (4).

Now use the BG §3 contraction to obtain the admissible co-closed frame. In its mean-zero vertex log $\varphi$, $\|d\varphi\|_4\le P_0 N/\lambda$, and the initial oscillation bound gives $\|\varphi\|_\infty\le P_0 N/\lambda$. Write
$$
          \mathcal A=A'+d\varphi+\mathcal R,\qquad
  \|\mathcal R\|_4\le C\|\varphi\|_\infty(\|A'\|_4+\|d\varphi\|_4).
$$
This bound follows by the three-slot expansion of BG and $|d\varphi|\le2\|\varphi\|_\infty$. The crude bound gives $\|\mathcal R\|_4\le P_0 N^2/\beta$. Apply the potential map to the equation for $\mathcal A$ and use (4). This improves $\|\varphi\|_\infty$ to $P_0(1/\lambda+N^2/\beta)$. The curl kills $d\varphi$ exactly. Since $\|d^*w\|_{4/3}\le C_\phi$ by scaling, the cost of $\lambda\mathcal R$ in the test is at most
$$
                         P_0(N/\lambda+N^3/\beta)=o(1).
$$
The $E$ cost vanishes by the same pairing, and the curl of $b$ costs $O(Tm^2/N^2)=o(1)$. The functional pairing $d^*w$ against $O W$ has standard-coordinate norm at most $P_0$, so (3) and the centered test of $h(y)$ in §2 replace $g$ by $y$ with $o(1)$ error simultaneously. We have reduced the tilted readings to radial tests of $d(O W(y))$, without a pointwise bound on arbitrary tests of the links.

## 4. Gaussian concentration and volume transfer

For one placement the simultaneous rotations can now be dropped at a vanishing variance cost. Indeed on each box
$$
       \|d((O-I)W)\|_2\le C K^{-1}\|dW\|_2+C N^{-1}\|W\|_{2,\rm box}
$$
by the product rule, with a one-link enlargement if needed. For a unit variation the first norm on the right is bounded by a constant, by the fixed-aspect symbol inverse. The local second norm is $\le C m\sqrt{1+\log N}$ times a fixed additional log power by fourth-norm control. More precisely the order minus one kernel proof of BG gives $\|W\|_4\le C(1+\log N)$ per unit variation on the cube, by summing the shell norms against the bounded gradient. Hence the error is $o(1)$ with $K$ as chosen. The remaining ordinary curl covariance differs from its zero-angle counterpart by $O(1/|j|)$ in the block of nonzero least index $j$, by the normalized symbol comparison of TP §2. For $|j|\le J$ the contribution is $O(J^4/K^4)$ using the Fourier bound $C m^2/N^2$ on each weight. Above $J$ it is $O(1/J)$ by Parseval. The zero-angle sums give (1) by [LC §4](local158i.md), since the rescaled grid spacing tends to zero. These estimates are uniform in the retained backgrounds and placements.

The map of a unit variation to the whole list of rotated linear readings has bounded norm. In the product rule before dropping rotations use disjoint boxes for each role within the fixed list, $\|dW\|_2\le C$ and $N^{-1}\|W\|_2\le C$ globally. A fixed product of bounded Lipschitz factors remains Lipschitz, so the Gaussian sum has Lipschitz constant $C\sqrt k$. Its expectation is $k(b_f+o(1))$ by (1). Apply CW (5) at $2\theta$, for which $k\theta^2=o(1)$, then the Cauchy bound of §2. Uniform $o(1)$ reading errors cost $o(J^2)$ in log. This proves (2).

The comparison of TP §§3–4 uses only (2), reflection of the placement and the ordinary pressure difference $O(J/N^4)$ on lengths at least $N$. The latter follows from [BP (1)](bulk159i.md) on the sixteen corners by [AX158i (4)–(5)](extend158i.md), since the new $\kappa/\beta$ is the same everywhere. Thus both signs in (2) give the limit for all $s\ge N$ and for translation-invariant infinite-volume Gibbs states. No reflection positivity of the latter is needed for this step.

If $s<N$ but $s/m\to\infty$ with $J=O(\log m)$, apply §§2–3 without tilt and with comparison side $s$ itself. Take $T$ bounded first, then remove this restriction by the integrable angular tail of BP. On the inner angular box of BP, $|a|\le C e^{-\sqrt J}$, carrying probability tending to one. Thus the dropped rotations cost $o(1)$ even with all the log factors, and all nonzero covariance blocks have error $O(|a|)$ instead of $O(1/|j|)$. The constant curl shift still vanishes. The use of the Gaussian mean here is justified by (9) of FI and (4) of BP. At bounded $T$ the log density in the $y$ coordinates minus $\kappa V/\beta$ tends to zero in probability, with bounded second exponential moment by §2. Hence bounded readings have vanishing error after integration.

For completeness split off $\beta>m^5$, where $J$ need not be $O(\log m)$. Use [FR158i (1)](record158i.md) for the infinite states and for $s\ge 2\lceil\beta^{1/200}\rceil\lceil C_A m\rceil$ with $\eta=1/50$ and $C_A$ enlarged for the fixed placements. In its infinite free comparison $\|G\|_{4,\rm box}\le C m\log m$ with probability tending to one by the maximum tail. Apply the crude local contraction of §3 directly to $A'=G/\lambda$. Its scaled remainder costs at most a polynomial in $\log m$ times $m^2/\lambda=o(1)$. The ordinary free curls give (1).

For all smaller $s$ we have $s\le C\beta^{1/200}m$, hence $\beta\ge s^{4+\epsilon'}$ eventually for some fixed $\epsilon'>0$. Use the unweighted sampling of CW §4 on this cube with $T$ tight and inner angles. The estimate for $A'$ after the local $Q_a$ change is $P_0 s/\lambda$ in fourth norm with probability tending to one, where one may use polynomials in $\log s$ by the bounded-aspect Gaussian row estimates. Since $\beta>m^5$ and $s\le C\beta^{1/200}m$, even the crude scaled remainder $P_0 s^2/\lambda$ vanishes. The inner angles absorb all log losses in dropping rotations, and the $b$ contribution is $O(Tm^2/s^2)$. This proves (1) in the remaining case.

## 5. Spectral consequences and location of a crossing

For $\phi$ as in LC and the bounded reading $e^{-|X_m|^2/2}$, the same Gaussian determinant calculation (one two-by-two covariance for each of three colors) gives
$$
  \lim\operatorname{Cov}(F_m^{\rm refl},F_m^{\rm shifted})
       \sim \frac{3(\int\phi)^4}{2(1+\frac12\int\phi^2)^5\pi^4}\,D^{-8}
                     \quad(D\to\infty)
$$
after taking the sequence limit at each fixed gap multiplier $D$. Thus if the centered vector and these pairings are retained, the vector has no zero atom and a positive spectral edge on its support is impossible. The assumptions about which readings survive are essential.

For the volume-first law of [MA57 §1](match57.md), use the magnetic smears of [CX114i §2](crossing114i.md) with time bumps just inside the near face. By (1) a smooth fixed such smear gives reflected correlation $r$ for one color. The centered sum of squares of the three colors, normalized to unit variance, gives $r^2$. Use bounded Lipschitz radial truncations first and then remove the height after taking the mesh limit, by Gaussian fourth moments. Approximate the spatial $\sin^2$ profile and send the bump to time zero as in CX. Thus on any such sequence
$$
            \liminf b(m)\ge \exp(-2\sqrt{20/3}\,\pi/A).
$$
For $A\ge128$ this exceeds $7/8$. Consequently a growing last crossing $m_*$ of MA57 at $q\le1/64$, **if it exists**, satisfies $m_*>\beta^{1/3-\delta}$ eventually for every fixed $\delta>0$. Otherwise the nesting upper $b(m_*)\le q+1/(m_*+1)$ contradicts this lower on a subsequence. This comparison identifies why the all-probability estimate of [RP159i](return159i.md) does not by itself supply bounded matching at the last crossing. No existence of that crossing, simplicity or positive energy on an interacting run follows.
