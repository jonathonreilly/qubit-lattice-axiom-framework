# ML212c. Inverse-square localization on stationary Wilson intervals

26 December 2026 UTC. Use [PR212c](pressure212c.md)'s stationary Wilson cylinder and notation, unscaled full-link gradient in the unit round metric. Put $l=1\vee\beta$. The following sharpens the order of the **stationary** finite-length error there:
$$
       0\le\limsup_{L\to\infty}L^2(\gamma_L-\gamma)\le760\, l .   \tag{1}
$$
This coefficient is independent of spatial side. The threshold length is **not** uniform in side. The proof leaves an error $C_{s,\beta}\exp(-c_{s,\beta}\sqrt L)$ from a conditional bridge. In particular (1) cannot simply be evaluated at $L\asymp m$ on a growing spatial volume.

## 1. A choice of auxiliary gradient cost

We use $\gamma_L\le\gamma_1\le88l$. Indeed, on the single stationary bond use the angle $\theta$ of a temporal plaquette as an invariant test. Write $g=\sqrt\mu$ for the square root of the density against Haar. At any one link of the face, the proof of [HT212c §3](heat212c.md) gives $-\Delta_e\log\mu\le18\beta$, hence $\|\nabla_e g\|^2\le18\beta/4$ by integration against $\mu$. In link polar coordinates integrate the derivative of $(\theta-E\theta)g^2\sin^2\theta$. The boundary term is zero, so
$$
  1\le2\sqrt{\operatorname{Var}\theta}\,
       \|(\partial_\theta+\cot\theta)g\|
    \le2\sqrt{\operatorname{Var}\theta}\sqrt{1+18\beta/4}.
$$
The last step is the same polar square identity. The energy is four, which proves the bound. Lipschitz test functions are allowed by approximation. Give independent standard normals used below the gradient weight $K=88l$. On a product with the path the normal-constant invariant sector has the ordinary invariant bound, and the orthogonal sector costs at least $K$ even if gauge actions are simultaneous.

## 2. Splitting at partially observed crossings

On an open stationary $N$-bond path take a real smooth invariant centered unit $f$ independent of the new noises. Write $\mathcal E$ for the full enlarged form. Row zero comprises $X_0$. Row $i>0$ comprises $X_i$, the incoming temporal links $g_{i-1}$ and the incoming independent standard $12s^3$-normal $G_{i-1}$. Let $\mathcal F_j$ denote the full prefix through row $j$. For $j<N$, choose $0<u_j<1$ and put
$$
 Z_j=(1-u_j)X_j+u_j g_j X_{j+1}
                +\sqrt{u_j(1-u_j)/\beta}\,G_j,\qquad
 \mathcal H_j=\mathcal F_j\vee\sigma(Z_j).
$$
As in HT212c the next row is transported at both ends of each link and the noise transforms as $X_j$. Set $\mathcal H_N=\mathcal F_N$, $P_j f=E[f\mid\mathcal H_j]$, $P_{-1}f=0$, $d_j=P_j f-P_{j-1}f$. This is an increasing filtration. The differences are invariant, centered, orthogonal and sum to $f$.

Use left frames and include $\sqrt K$ on Gaussian derivative components. We claim
$$
 \begin{split}
  \nabla P_j f&=(1_{i\le j}E[\nabla_i f\mid\mathcal H_j])_i+B_j,
       \qquad B_j=(DZ_j)^*\partial_z P_j f,\\
  \int_0^1\|B_j\|^2du_j
   &\le(13\beta+K/4)
        \big(\|E[f\mid\mathcal F_{j+1}]\|^2-\|E[f\mid\mathcal F_j]\|^2\big).
                                                                    \tag{2}
 \end{split}
$$
Here $B_N=0$, and the integral is only for $j<N$. The correction has support in derivative rows $j,j+1$. At fixed $Z_j=z$ the posterior of the new physical links and the future is independent of $X_j$. Indeed the crossing $e^{-\beta|X_j-Y|^2/2}$ with $Y=g_j X_{j+1}$ times the conditional Gaussian splits into the two kernels from $X_j$ to $z$ and from $z$ to $Y$ at fractions $u_j,1-u_j$. All previous factors cancel in the posterior. There is no dependence of $f$ on $G_j$, so differentiation gives the first identity. The chain term costs at most $[13+K/(4\beta)]|\partial_z P_j f|^2$ by the six-edge incidence calculation of HT212c.

Condition on $\mathcal F_j$ and rescale $z$ to $Y+\sqrt v\,G_j$, $v=(1-u_j)/(\beta u_j)$. In this channel the conditional squared prediction norm has derivative in $v$ equal to minus the conditional mean squared derivative in the observation. Indeed its integral is $\int n_v^2/p_v$ with $n_v,p_v$ the Gaussian convolutions of the signed input measure weighted by $f$ and the ordinary input measure. Differentiate by the two heat equations with generator $\Delta/2$ and integrate by parts. Compact input and bounded $f$ justify this on interior variance intervals. Rescaling gives $\beta\,\partial_{u_j}\|P_j f\|^2=\|\partial_zP_j f\|^2$. The squared prediction norm lies between the two prefix values, which proves (2). Differentiation at the two endpoints is unnecessary.

In fact keep the pointwise multiplier $(1-u)^2+13u^2+Ku(1-u)/\beta$ instead of its supremum in (2). Choose each $u$ with density proportional to $1/w_*(u)$, where $w_*(u)=1+86u-74u^2$. Multiplying the pointwise bound by $\beta$ costs at most $l w_*(u)$. By the prediction derivative and telescoping we can therefore fix a list with $S=\sum_j\|B_j\|^2\le l/c_*$, $c_*=\int_0^1du/w_*(u)>0.0726$. The last strict bound follows already by the 128-interval midpoint lower sum for this convex reciprocal, checked with rationals in the script below. For each fixed derivative row $i$ the first term in (2) has orthogonal increments, including its initial value at $j=i$. Thus
$$
  \left(\sum_j\mathcal E(d_j)\right)^{1/2}
           \le\sqrt{\mathcal E(f)}+2\sqrt S,\qquad
     \mathcal E(d_j,d_k)=0\quad (|k-j|\ge3).                       \tag{3}
$$
Indeed for $k\ge j+3$ the derivatives of $d_j$ are measurable through row $j+1$, where all derivatives of $d_k$ are plain martingale differences of the derivatives of $f$. This is why a nearest-neighbor assertion about the derivative form is not needed. For fixed interior parameters all required first derivatives are square integrable by the bounded future and the Gaussian quotient formula.

## 3. Localize the last increment

Let $n=L-\lfloor\sqrt L\rfloor-3$ for sufficiently large $L$, and let $w$ be the normalized discrete Dirichlet sine on $1,\ldots,n$, extended by zero. Put $h_r=\sum_{j=0}^N w(j-r)d_j$, all integer shifts. Then
$$
 \sum_r\|h_r\|^2=1,\qquad
 \sum_r\mathcal E(h_r)
       \le\mathcal E(f)+\frac{\pi^2}{(n+1)^2}(2S+\sqrt{2S\mathcal E(f)}). \tag{4}
$$
Here is the improved constant. Write $a_j$ for the orthogonal increments of the first term in (2), $w_r(j)=w(j-r)$. Then
$$
 \nabla h_r=\sum_j w_r(j)a_j+
                  \sum_{j<N}[w_r(j)-w_r(j+1)]B_j.
$$
The first squared norms sum to $\mathcal E(f)$ and the second sum to at most $2\delta^2 S$ by the two-row support, where $\delta^2=2(1-\cos(\pi/(n+1)))$. In $\langle a_j,B_k\rangle$ only $j=k,k+1$ contribute. Smaller $j$ have disjoint support and for larger $j$ the derivative martingale differences are orthogonal to the $\mathcal H_{k+1}$-measurable $B_k$. The cross terms after summing are $\delta^2\sum_{k<N}\langle a_k-a_{k+1},B_k\rangle$, bounded by $\delta^2\sqrt{2S\mathcal E(f)}$ by orthogonality. This gives (4).

For a nonempty window with increment indices $a,\ldots,b$ after clipping, put $B=\min(b+1,N)$. A reading $h=h_r$ uses only rows through $B$. If $B\le L$, $\mathcal E(h)\ge\gamma_L\|h\|^2$ by stationarity and the normal cost. Otherwise $E[h\mid\mathcal F_k]=0$ throughout
$$
                k_0=B-L\le k\le k_1=k_0+\lfloor\sqrt L\rfloor,
$$
because $k_1\le a-1$. We show for constants depending only on the fixed side and coupling that
$$
 \gamma_L\|h\|^2\le
       \sum_{i>k} e_i+C\sum_{i>k}\xi^{i-k}e_i,\qquad
          e_i=\|\nabla_i h\|^2,\quad 0<\xi<1 .                     \tag{5}
$$

Freeze the whole prefix through $k$. Source variables are a stationary tail starting at $X_{k+d}$ through $X_B$, independent Haar on the intervening links (including all $d$ temporal steps), and the remaining independent normals. Use weight $K$ for intervening Haar links and all remaining normals. Gauge transformations at vertices strictly later than $k$ remain free. The source invariant gap is at least $\gamma_L$: off the constant sector in the auxiliary variables the cost is at least $\min(3K,K)$, and on it every tail vertex still acts. The pulled-back test has mean zero for these fixed pins.

For precision, use [PR212c §2](pressure212c.md)'s retained rows and finite transports. Here the only change in the retained-row recursion is at its **first** row, from $\pi$ to $\pi(dy)p_d(X_k,y)$. Subsequent steps are identical forward transitions of lengths in $[d,2d]$ ending at $B$, without closing column. Take $L$ large enough for this subdivision. Couple by common seeds. At retained row number $j$ starting at zero the displacement is at most $C q^j$ with $q<1/2$. In the differentiated recurrence, seed and previous-row coefficients change by at most $C q^{(j-1)_+}$. To see the resulting localization, the inverse of $I-S$ is bounded by $q^{j-i}$ for $i\le j$, while the forward source derivative has the same triangular bound up to constants and its inverse is bidiagonal. Thus the difference after composing with inverse source has row and column sums at index $j$ at most $C\rho^j$ for any fixed $q<\rho<1$. Indeed the bounds are convolutions of a geometric lower triangle, a diagonal or shifted diagonal decaying geometrically from zero, and another lower triangle. Bounded shifts and polynomial factors in the index are absorbed by enlarging $q$ to $\rho$. The finite interior lifts use only two adjacent endpoints and have bounded second derivatives. The first intervening Haar bridge uses only the pin, first retained row and its own seeds. These facts preserve the geometric bounds, now at some rate $\xi<1$ per physical lattice step. The normal coordinates are unchanged. Apply the row and column estimate of PR212c (6) on the unfrozen coordinates with these decaying coefficients, then integrate over the prefix. This proves (5). The argument transports the tail law only. It requires no derivative with respect to a pinned link.

Average (5) with weights proportional to $r^{k-k_0}$, $\xi<r<1$ sufficiently near one. For $k_0<i\le k_1$, before normalization the excess is at most $C r^{i-k_0}\xi/(r-\xi)$, while the discarded terms cost $(r^{i-k_0}-r^{k_1+1-k_0})/(1-r)$ in the opposite direction. Choose $(1-r)^{-1}>C\xi/(r-\xi)$. For $i>k_1$ the excess alone is at most $C' r^{k_1-k_0}$, and earlier terms cannot hurt. This gives $\gamma_L\|h\|^2\le(1+C'e^{-c\sqrt L})\mathcal E(h)$ in both cases.

Sum and apply (3)–(4) to smooth invariant tests approaching $\gamma$ on arbitrarily long intervals. First take this infimum for fixed $L$, then use $\gamma\le88l$. Consequently
$$
 \gamma_L\le(1+C'e^{-c\sqrt L})
      \left(\gamma+\frac{\pi^2(2/c_*+\sqrt{176/c_*}) l}{(n+1)^2}\right),
$$
which proves (1).

## 4. The pressure prefactor

For $p(t)$ of PR212c there is a fixed-side $C$ such that
$$
  \liminf_{t\to\infty}\sqrt{lt}\,e^{\gamma t}p(t)\ge
       1/\sqrt{1520\,\mathrm e},\qquad
                 p(t)\le C e^{-\gamma t}\quad(t\ge1).             \tag{6}
$$
For the lower use TP212c (1) with $L=\lceil\sqrt{1520\,lt}\rceil$ and $g'=O_{s,\beta}(\log t)$ so the multiplier is at most $a'=1+t^{-2}$. This is possible by PR212c (3). Take the pressure limit for each $t$. The first excitation alone contributes at least $\log(1+e^{-a't\gamma_L})/(L+g')$, so (1) proves the claim.

For the upper, use PR212c (4) with fixed gap $d$, $3K>\gamma_1$, length $L=\lceil t^2\rceil$, and $a=1+C_0/(L+d)$ there. Then
$$
 (L+d)p(t)\le\log Q_L^{\rm st}(t/a)+\log H_d(Kt/a).
$$
For large $t$, bound the first term by $e^{-\gamma(t/a-t/2)}(Q_L^{\rm st}(t/2)-1)$. But
$\log Q_L^{\rm st}(t/2)\le (L+g')p(t/(2a'))$ by the lower comparison, exponentially small by PR212c (2). Hence $Q_L^{\rm st}(t/2)-1$ is bounded by the latter upper times $1+O(e^{-c t})$. The gap log is $O(e^{-3Kt/a})$. It follows for $F(t)=e^{\gamma t}p(t)$ that
$$
        F(t)\le(1+C/t)F(t/(2a'))+C e^{-ct}.
$$
Indeed $t(1-1/a)+t(1-1/a')/2=O(1/t)$ and $(L+g')/(L+d)\le1+C/t$. Iterate down to a fixed compact positive interval. The inverse arguments are geometrically summable in reverse order and $F$ is continuous there by PR212c. This proves (6).

**Endpoint controls for the prefactor.** In the single massive Gaussian chain of TP212c, let $\gamma=4\beta\sinh^2(E/2)>0$. The periodic Fourier sum there gives
$$
 p(t)=-\frac1{2\pi}\int_{-\pi}^{\pi}
           \log(1-e^{-t(\gamma+4\beta\sin^2(\theta/2))})\,d\theta
       \sim\frac{e^{-\gamma t}}{\sqrt{4\pi\beta t}}.
$$
Indeed the linear exponential in the log has uniform relative error $O(e^{-\gamma t})$, and after scaling $\theta$ by $1/\sqrt{\beta t}$ the rescaled first term is dominated by a Gaussian by the chord lower on the sine. Thus the lower power in (6) cannot generally be improved for this class of comparisons. Conversely at the independent Haar endpoint $\beta=0$ of the Wilson family, outside the positive-$\beta$ hypothesis, choose one fixed spatial plaquette character on each row. The $2^N$ products are orthonormal invariant eigenfunctions with energy 12 per selected row by the four unit-sphere eigenvalues. They give $p(t)\ge\log(1+e^{-12t})$ and $\gamma=12$ by the cycle bound in PR212c. The pressure proof there applies directly with all kernels one. No universal positive extra power of $t$ on the upper side would cover that endpoint. See [the finite harmonic check](sources212c.py).

**Decision.** The bulk localization term now has the required inverse-square order with a universal coefficient. The boundary transport still uses fixed-side mixing and has no usable uniform onset. A massless Gaussian chain with a positive mass parameter decreasing to zero has first finite-length gradient level within $O(\beta/L^2)$ of its infinite value by the interior Dirichlet sine, even as that value collapses. Thus the improved order cannot replace an absolute lower bound. Try to control the one-sided boundary error uniformly together with an actual lower on a physical interval. [Finite diagnostics](martingale212c.py) test the channel derivative, bandwidth and sine sum. Same-family working proof only. No continuum or independent verification.
