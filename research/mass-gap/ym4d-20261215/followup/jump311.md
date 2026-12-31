# JK311. One intermediate SU(2) row and all its single-link changes

31 December 2026 UTC. Working proof with [exact finite controls](jump311.py), using [RT54 §1](root54.md) and [MC290 §§1–2](critic290.md). Same family, no independent check or formal verification.

## 1. The crossing and its rate measure

Use ordinary isotropic four-dimensional Wilson SU(2), positive face cost $\beta(1-\operatorname{Tr}U_p/2)$, probability Haar, periodic spatial side $n\ge4$, $\beta\ge3$. Write $M$ for the spatial half weight and $K=k_\beta^{\otimes 3n^3}$ for the temporal-gauge kernel of RT54. Its single-link density is proportional to $\exp(\beta x\cdot y)$ on the unit round sphere $S^3$. All spatial operations below preserve vertex-gauge invariants when taken equivariantly. On the invariant space $R=MKM/\rho$ is the physical transfer including the time-link integrations, $\rho$ its own unscaled top in this convention. The positive unit top $\Omega$ is invariant by uniqueness.

RT54 gives positive Markov roots $K^s$ for every $s>0$. We need the changing link and its rate, including moves far from the identity. With $dx$ row Haar, $A=-\log K$ on raw rows, write the form on smooth real functions as
$$
 \langle f,Af\rangle=\tfrac12\sum_e\int dx\,J_e(x,dy)[f(x)-f(y)]^2 .
$$
Each $J_e$ changes only $x_e$, by one common kernel $J$ symmetric against sphere Haar. Let $U_\beta(x_e,dy_e)$ be probability Haar on the ball about $x_e$ of radius $a/\beta$. For absolute $a,c>0$,
$$
 \boxed{ J(x_e,dy_e)\ \ge\ c\big(\beta U_\beta(x_e,dy_e)+e^{-2\beta}\,dy_e\big). }                 \tag{1}
$$
The inequality is off the diagonal. The total jump rate need not be finite.

**Representation.** Use the scalar multipliers $a_l(b)=I_{l+1}(b)/I_1(b)$ and the Bessel equation from RT54 §1. For $R_0=\log b$, on $r\le R_0$ put
$$
 F(r)=I_1(e^r),\quad
 h_\lambda(r)=I_{\sqrt{1+\lambda}}(e^r)/I_{\sqrt{1+\lambda}}(b),\quad
 m_b(\lambda)=h_\lambda'(R_0),\quad
 H=-\partial_r^2+1+e^{2r}
$$
with Dirichlet end for $H$ at $R_0$. We only need $\lambda=l(l+2)$. If $\mu_b$ is the spectral measure of $h_0$ for $H$ in ordinary $L^2(dr)$, then
$$
 m_b(\lambda)-m_b(0)
 =\lambda\langle h_0,h_\lambda\rangle
 =\int\frac{\lambda\xi}{\xi+\lambda}\,d\mu_b(\xi),\qquad
 -\log a_l(\beta)=\int_\beta^\infty [m_b(\lambda)-m_b(0)]\,\frac{db}{b}.       \tag{2}
$$
The first equality integrates the Wronskian, since $h_\lambda''=(1+e^{2r}+\lambda)h_\lambda$ and both solutions and derivatives decay at $-\infty$. The difference $h_\lambda-h_0$ is in the Dirichlet domain and equals $-\lambda(H+\lambda)^{-1}h_0$. This proves the second equality. Finally differentiate the log ratio in $\log b$ and use $a_l(\infty)=1$.

Write $\Delta$ for the round nonpositive Laplacian. The operator $\xi/(\xi-\Delta)$ is a Markov mixture of $\exp(t\Delta)$ against $\xi e^{-\xi t}dt$. Integrating its kernel against $\xi\,d\mu_b(\xi)$ gives a measure $J_b$. Its difference operator has precisely the first multiplier in (2). Integrate $J_b$ in $db/b$ as there to obtain $J$. Measurability follows also by translating $R_0$ to zero, where the potentials depend continuously in sup norm locally in $b$ and the vectors continuously in $L^2$. The squared chord is integrable by the degree one identity. Polynomial tests follow directly by the harmonics, then smooth functions by smooth harmonic approximation and this second moment. The nonnegative form extends by closure, or by integrating the positive resolvent forms term by term. The product kinetic logarithm adds the single-link forms.

**Lower bounds.** Use the RT54 Brownian representation over the interval $[R_0-\varepsilon,R_0]$. Start real standard Brownian motion at $R_0-\varepsilon$, stop at its first hit $T$ of $R_0$, and weight by
$$
 D=\exp[-\tfrac12\int_0^T(1+e^{2B_v})\,dv].
$$
Normalize by $E D=h_0(R_0-\varepsilon)\to1$. Starting from a sphere point, run an independent sphere diffusion with generator $\Delta/2$ for this duration. Its multiplier is $h_\lambda(R_0-\varepsilon)/h_0(R_0-\varepsilon)$, by the stopped bounded ODE martingales. For a smooth test vanishing to second order at the starting sphere point the integral against this law divided by $\varepsilon$ tends to the integral against $J_b$. Indeed this holds on polynomials with value and tangent derivative zero there by the multiplier derivative and (2), evaluated first on finite resolvent mixtures and then in the limit using the squared chord, and the scaled second chord moments are bounded by the degree one test. Approximate in $C^2$ by polynomials and subtract their value and tangent linear part at the starting point. This suffices for domination of measures away from that point.

* Restrict to $b^{-2}\le T\le2b^{-2}$. There $D\ge e^{-(1+b^{-2})}$ because $B$ stays below $R_0$. The hit density by Brownian reflection is $\varepsilon(2\pi t^3)^{-1/2}e^{-\varepsilon^2/(2t)}$. The scaled mass in the limit is at least $cb$. For such times the sphere transition density is at least $cb^3$ at angles at most $a_0/b$ for absolute $a_0>0$. Indeed its character series has terms
$$
 j\,e^{-(j^2-1)t/2}\,\sin(j\theta)/\sin\theta,\qquad j\ge1 .
$$
For $j\le Lb$ and $\theta\le1/(Lb)$ the sine ratio is at least $j/2$, with the continuous convention at zero. The terms $j\le b$ give $c b^3$. The absolute tail past $Lb$ costs at most $\sum_{j>Lb}j^2 e^{-(j^2-1)/(2b^2)}$, uniformly smaller than half the lower for fixed sufficiently large $L$ by Gaussian summation. Integrate $b\in[\beta,2\beta]$, set $a=1/(2L)$ and use ball Haar volume comparable to $\beta^{-3}$.
* Instead require hitting zero before $R_0$, then staying in $[-1,1]$ for one unit of time, then hitting $R_0$. Here $R_0>1$. The first event with killing up to zero has value at $z=R_0-\varepsilon$
$$
 \frac{F(z)\int_z^{R_0}F(r)^{-2}dr}{F(0)\int_0^{R_0}F(r)^{-2}dr}.
$$
This solves the killed ODE by reduction of order with boundary values one and zero. Dividing by $\varepsilon$ gives in the limit at least $c/F(R_0)$ since $F(r)\ge e^r/2$. The middle event with killing costs only an absolute positive factor. The last killed expectation from any such endpoint is at least $F(-1)/F(R_0)$. Use the strong Markov property. At all times at least one, the sphere transition dominates an absolute multiple of Haar by positivity and compactness at time one and the semigroup property. Thus $J_b$ dominates $c/F(R_0)^2$ times Haar. The RT54 integral for $I_1(b)$ gives $I_1(b)\le C e^b/\sqrt b$ by $1-\cos t\ge 2t^2/\pi^2$ on $[0,\pi]$. Integrate $b\in[\beta,\beta+1]$.

Halving the constants combines both lower estimates. This proves (1) before any row messages or posterior weights enter.

## 2. A full conditional sum on one row

Choose either stationary $h=\Omega$, or the positive root $h$ of $h^2=R^j(x,x)/Z_j$ at an integer $j\ge2$, $Z_j=\operatorname{Tr} R^j$ on physical states. Here the diagonal is that of $\Gamma(MKM)^j\Gamma/\rho^j$ with $\Gamma$ the vertex-gauge projection. This gives one ordinary periodic row density. Set
$$
 q=Mh,\quad c_0=\langle q,Kq\rangle,\quad B=c_0/\rho,\quad
 u_s=K^s q,\quad w_s=u_su_{1-s}/c_0,\quad
 F_s[f]=K^s(qf)/u_s,\quad 0\le s\le1.
$$
These are true conditional predictions for the pair proportional to $q(x)K(x,y)q(y)$, with $K$ split as $K^s K^{1-s}$ and both physical ends integrated out in the law $w_s\,dx$. For periodic $h$ the pair is auxiliary. The marginal $w_0=w_1=hRh/B$ is stationary for $P_h f=K(qf)/(Kq)$ on invariant inputs. In the stationary case it is $\Omega^2$ and $P_h=P$ is the physical Markov conjugate. The endpoints of the prediction are $f,P_h f$, respectively.

Use the following form on the intermediate row with invariant domain, where the sum is over every spatial link,
$$
 \mathcal E_s(g)=\frac1{2c_0}\sum_e\int dx\,J_e(x,dy)\,
           u_{1-s}(x)u_s(y)[g(x)-g(y)]^2 .
$$
For smooth $f$ one has, writing $g=F_s[f]$,
$$
 -\frac12\frac{d}{ds}\|F_s[f]\|_{w_s}^2=\mathcal E_s(g).                         \tag{3}
$$
Indeed $u_s'=-Au_s$ whereas $(u_{1-s})'=Au_{1-s}$. The derivative times $c_0$ is the integral against $u_{1-s}$ of
$A(u_s g^2)+g^2 Au_s-2g A(u_s g)$ by symmetry. Cancellation leaves the negative squared difference with weight $u_s(y)$. One can truncate the positive resolvent mixtures first, then use the finite second chord moment. Integration gives (3) in norm-loss form for all $L^2$ inputs by density, or by smoothing from any $s>0$ and strong convergence at zero.

Let $H_e$ be exact conditional redraw of link $e$ given the rest under $w_s$. Let $D_e$ be the Metropolis move on that link proposing $U_\beta$ and accepting with probability $\min(1,w_s(y)/w_s(x))$. Put $L_e=(I+D_e)/2$ and $d_\beta=\beta^{-3/2}e^{-2\beta}$. Then
$$
 \boxed{\quad \mathcal E_s(g)\ \ge\ c\sum_e
     \big[\beta\langle g,(1-L_e)g\rangle_{w_s}
       + d_\beta\|(1-H_e)g\|_{w_s}^2\big].\quad}                         \tag{4}
$$
Indeed the symmetric average of the product divided by $c_0$ is at least $\sqrt{w_s(x)w_s(y)}$, hence dominates the Metropolis flux. At fixed other links let $p$ be the single-link conditional density against Haar. Then $\sqrt{p(x_e)p(y_e)}\ge p(x_e)p(y_e)/\sup p$. We claim $\sup p\le C\beta^{3/2}$ uniformly even for rare exteriors.

Along a unit-speed single-link geodesic $(\log M)''\ge-2\beta$ by the four spatial half plaquettes. For periodic $h^2$ the marked row has four full spatial and two temporal plaquettes containing this link, also for period two with two distinct bonds. Each half trace is a linear function of the unit quaternion with coefficient norm one, so its geodesic second derivative has absolute value at most one. Integration of positive weights preserves the lower log-Hessian bound by adding a variance. Hence $(\log h)''\ge-3\beta$. For stationary $h$ the same bound follows directly from $\rho\Omega=MK(M\Omega)$, with four spatial halves and one crossing. Thus $(\log q)''\ge-5\beta$. Translation by the convolution increments is isometric, so every $u_s$ inherits this last bound. Consequently $(\log p)''\ge-10\beta$. Integrate on a ball of radius $\beta^{-1/2}$ about a maximum to prove the claim. This accounts for the power in (4). The sharper [RJ311 (1)–(2)](radial311.md) removes this polynomial loss. The conditional variance there retains neither of the neighboring rows.

## 3. Through every wait and every complete sweep

Use stationary $h$. Let $f$ be any centered invariant unit. In particular it may be $P^r f_0/\|P^r f_0\|$ after any earlier wait $r$, with arbitrarily small nonzero denominator. Take a further $k\ge1$ steps, $v=P^k f$, $\delta=1-\|v\|^2$, $g_s=F_s[v]$. By (3)–(4) and $x^{2k}(1-x^2)\le(1-x^{2k})/k$ on $[0,1]$,
$$
 \int_0^1\sum_e E_{w_s}\operatorname{Var}_{w_s}(g_s\mid X_{-e})\,ds
            \le C\frac{\beta^{3/2}e^{2\beta}}{k}\delta .               \tag{5}
$$
Each squared norm is at least $\|Pv\|^2\ge1-(1+1/k)\delta$. At $k/m\to A_0>0$, $\beta/\log m\to c_*<1/2$, $m$ inverse spacing, the coefficient in (5) vanishes independently of $n$. Uniformity for each input does not select one split working simultaneously for the whole unit ball.

For each $s$ take any $p$ complete sweeps of the single-link updates
$$
 Q_e=\frac{\beta L_e+d_\beta H_e}{\beta+d_\beta}.
$$
Each sweep uses every link once, in an arbitrary prescribed order. Write $W_s$ for their ordered product. Orders may vary measurably with $s$. Then
$$
 \boxed{\quad \int_0^1\|g_s-W_s g_s\|_{w_s}^2\,ds
                  \le \frac{C p}{k\beta}\delta .\quad}              \tag{6}
$$
Each $Q_e$ is a positive semidefinite contraction by laziness and conditional projection. For any such contraction $Q$, $\|g-Qb\|^2\le\langle g,(1-Q)g\rangle+\|g-b\|^2$ by scalar convexity at its spectral values. Iterate with the same $g_s$ and use (4), then (3). No commutation is needed. The analogous cost for sweeps of $H_e$ alone is $Cp/(kd_\beta)$. All updates commute with the common gauge action by the invariance of $w_s$, the round proposals and the equivariance of conditional redraw. An order depending on the input configuration need not preserve the measure.

In particular, if $k\asymp m$, $p\le C_0 k\beta$ and on splits of measure at least $\epsilon$ the norm of $W_s$ on centered invariants is at most $1-\epsilon$, then $\delta\ge c(\epsilon,C_0)>0$. Indeed each $g_s$ is centered and the left side of (6) is at least $\epsilon^3[1-(1+1/k)\delta]$. The same constants apply after any earlier wait. This last mixing premise is open. Proposals of size $1/\beta$ have variance of order $1/\beta^2$ per move. Counting $k\beta$ sweeps retains a diffusive budget of order $k/\beta$ per link.

## 4. Heat at all multiplicities

Let $0=\lambda_0(s)\le\lambda_1(s)\le\cdots$ be the levels of $\mathcal E_s$ in $L^2(w_s)$ on vertex invariants. At fixed finite cutoff the weights are uniformly positive, bounded and continuous in $s$ in sup norm, by the Markov property and smoothness of $q$. Thus the forms are closed on the free form domain, with continuous levels by min-max and comparison of the measures and forms. Compact embedding and finite heat at all positive times follow from the free levels $\sum_e -\log a_{l_e}(\beta)$, before projection, with multiplicities $\prod_e(l_e+1)^2$ and factorial Bessel decay. These fixed-cutoff comparison constants can deteriorate with the volume.

Let $\sigma_i$ be the decreasing positive eigenvalues of $P_h$ on invariants, starting at one. Given its first $d$ orthonormal eigenfunctions in $w_0$, form the Gram $G_s$ of their predictions in $w_s$. It is nonsingular by injectivity of $K^s$ and positivity of the multipliers. By polarization in (3), $-\tfrac12(\log\det G_s)'$ is the sum of $\mathcal E_s$ on the $d$ predictions orthonormalized by $G_s^{-1/2}$ at that split. This is at least $\sum_{i<d}\lambda_i(s)$, by expanding in the form eigenbasis and filling the lowest levels first. The endpoint Grams are $I$ and $\operatorname{diag}(\sigma_i^2)$. Hence
$$
 \sum_{i<d}-\log\sigma_i\ \ge\
 \sum_{i<d}\bar\lambda_i,\qquad
 \bar\lambda_i=\int_0^1\lambda_i(s)\,ds .                              \tag{7}
$$
In particular in stationary time $-\log\|P|_{1^\perp}\|\ge\bar\lambda_1$. Keep partial sums in (7). It does not assert termwise inequalities at higher levels.

For either preparation of §2 at $j\ge2$,
$$
 \boxed{\qquad Z_j/B^j\ \le\ \sum_{i\ge0}\exp(-j\bar\lambda_i).\qquad}    \tag{8}
$$
For clarity, let $\rho_i$ be the physical eigenvalues of $R$, $\phi_i$ their Haar-orthonormal eigenfunctions, and $p_i=\rho_i^j/Z_j$. For stationary $h$ one has $B=1$ and $\sigma_i=\rho_i$. For periodic $h$, the argument of MC290 (3) uses the trials $\phi_i/h$ with Gram $G/B$, $G_{il}=\int\phi_i\phi_l(Rh/h)\,dx$, and matrix of inner products against $P_h$ equal to $\operatorname{diag}(\rho_i)/B$. Compression and the determinant bound by the product of diagonal entries give
$\prod_{i<d}\rho_i\le\prod_{i<d}G_{ii}\sigma_i$.
Sum the log inequalities with coefficients $p_{d-1}-p_d\ge0$, or truncate $p$ and then pass to the limit. The mean transfer energy is finite by the trace at $j-1$ and the $\log G_{ii}$ are bounded at fixed cutoff. Jensen and the ordinary diagonal give $\sum p_i\log G_{ii}\le\log B$. Apply the same partial-sum step to (7), obtaining
$\sum_i p_i(-\log\rho_i)\ge-\log B+\sum_i p_i\bar\lambda_i$.
The entropy inequality against the probabilities proportional to $\exp(-j\bar\lambda_i)$ proves (8). Here $B\le1$, so no Perron estimate is needed to drop $B^j$ from the upper on $Z_j$. With periodic $h$, both messages are obtainable from finite integrals without the true vacuum. The scalar divisor in $R$ cancels in $h^2$.

At $n=2j$ for large even $j$, $j/m\to A_0>0$, a right side at most $10/9$ suffices for [OR263 (1)](orbit263.md) on all larger cubes with the same coupling. Alternatively set $j=2u$, $L=n/m\to\infty$, $j/m\sim C_*\log L$. A logarithm of the right side at most $L^{\delta_0+o(1)}$, $0\le\delta_0<1$, supplies [GA30.5](activation30.md#limits-and-discrimination). On its translated bounded total matching and reconstruction hypotheses the edge above the zero space is $3(1-\delta_0)/C_*$. The projection at zero requires separate control. No exchange of an infinite-volume and a large-time limit was used in (3)–(8).

## 5. Discrimination and the outstanding estimate

* On [RT54 §4](root54.md)'s $m$-cycle of the same kinetic factors with $M=1$, stationary $w_s=1$ and $\mathcal E_s$ is exactly the free form. Thus (7)–(8) are equalities. On the fundamental loop, $a_1=e^{-1/m^2}$ gives eigenvalue $e^{-1/m}$ and $a_1=e^{-1/m^3}$ gives $e^{-1/m^2}$. These physical losses differ even after any wait. This comparison changes the spatial dynamics.
* For an adverse test of (5) alone at the logarithmic coupling, take the following changed row. Let $b=1+2m$ signs be independent conditional on a common sign $S$, each agreeing with it with probability $3/4$. Take $\Pr(S=-1)=e^{-\sqrt m}$. The standardized indicator of negative majority has unit variance. The sum of its single-coordinate conditional variances tends to zero exponentially in $m$. Indeed a coordinate can matter only on a tie of the other $2m$ signs, of probability $\binom{2m}m(3/16)^m\le(3/4)^m$. Majority differs from $S$ with probability at most $(\sqrt3/2)^b$ by the exponential moment at half the log odds. Thus the variance before normalization is comparable to $e^{-\sqrt m}$. Its standardized overlap with any uniformly bounded reading tends to zero. By the projection estimate of §3 even polynomially many conditional sweeps nearly preserve this unit. A reversible reset chain $rI+(1-r)\Pi$ on this row, $\Pi$ stationary averaging and $r=e^{-1/m^2}$, has collapsing physical loss on it at every wait. This example tests the conditional-sum inference. It does not have the Wilson crossing.
* The massless Bose grid of GA30 with zero oscillator removed has at least $c(L/\log L)^3$ modes with $(j/m)E\le1$ by taking $0<\|z\|_\infty\le L/(12j/m)$ in $E=2\pi|z|/L$. Its log heat is at least that count times $-\log(1-e^{-1})$. Any valid heat upper on that control would fail the early threshold. Tensoring with a two-state system of physical energy $m^{-2}$ adds only $\log(1+e^{-(j/m)m^{-2}})\le\log 2$ at the early test. On $n=2j$, $j/m\to A_0>0$ its heat factor tends to two, defeating the compact threshold.

**Sources and overlap.** [KB27 §1](kinetic27.md) extracts a deterministic common diffusion after cutting clocks. RT54 §1 already proves the fractional roots by Brownian hitting intervals. [OC245 §§1–2](color245.md) uses lifts conditional on both neighbors and a triangular propagation cost. [MC290 §§2,5](critic290.md) gives the periodic weighting argument and works with noisy arithmetic means. Here (1) estimates the jump measure of the full kinetic logarithm and (4) sums on one intrinsic sphere row. Main code and open PR searches for Hartman Watson Wilson, infinitely divisible Wilson transfer and Wilson Bessel subordinator returned no matching hits. These searches do not cover the active branch, where the RT54 overlap is essential. No priority claim.

Philip Hartman, [Theorem 1.0(a), pp. 267–268](https://www.numdam.org/article/ASNSP_1976_4_3_2_267_0.pdf#page=2), gives the infinite divisibility underlying the root construction. Compare Pierre Patie, [§3.4, proof of Theorem 2.6](https://www.numdam.org/item/AIHPB_2009__45_3_667_0.pdf), for first-passage divisibility, and Mateusz Kwaśnicki and Jacek Mucha, [Theorem 3.1 and (4.8)](https://arxiv.org/pdf/1707.02475#page=6), for the boundary derivative giving a complete Bernstein function. Equation (2) computes the needed spectral measure directly. No general string correspondence or nonlocal regularity estimate is assumed.

**Self-check.** Run the linked script with Python 3 using rational arithmetic. A tridiagonal Green function tests the resolvent factor. A two-sign crossing differentiates the quotient directly and compares edge enumeration, the full Gram determinant and noncommuting ordered redraws. Dropping the return-message derivative changes the answer. The last controls use a rare majority and a two-level packet with vanishing slow overlap. No numerical test of the Wilson heat is claimed.

**Decision.** Test the centered norm of the combined updates of (6) in $O(m\beta)$ complete passes at one set of splits of fixed positive measure, or the full integrated spectrum of (8) on the compact ordinary preparation. A lower on (4) by the sum of conditional variances alone loses an exponential factor and can miss a collective sign. A uniform Wilson contraction, the required thermal upper, total interacting matching and simple unselected vacuum remain open.
