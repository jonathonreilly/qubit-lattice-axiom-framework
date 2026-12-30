# OV283. Two raw overlapping shifts separate stationary and moving spectrum

30 December 2026 UTC. Alternative to [OS283 §1](surface283.md) on the same normalized isotropic SU(2) Wilson law and [MT200](match200.md), [SH229](shell229.md), [BC280](binary280.md) hypotheses, without requiring a nonempty complement. [Finite controls](overlap283.py). Working deduction only, with no empirical input.

Use $l=2\lceil m/2\rceil$ lattice steps as length one. For integer $h\to\infty$ take $w=\lfloor\sqrt h\rfloor$. For $s=\pm1$ let
$$
 M_s(h)=\lim_\omega \sup_f s E[f\,\tau_h f],
$$
over all real centered gauge-invariant raw unit readings supported in the box $[0,h+w]\times[-h,h]^3$. The shift acts in time. Use the same reading on the overlap, which is allowed to be arbitrarily nonlinear and cutoff dependent. Write $g_+$ for the physical bottom off the entire kernel and $g$ for the bottom off the constant, each infinite on an empty space. Then
$$
 \boxed{\quad M_s(h)\ge\tfrac12,\qquad
 \lim_{h\to\infty}-h^{-1}\log(M_s(h)-\tfrac12)
 =\begin{cases}g&s=+1,\\g_+&s=-1.\end{cases}\quad}                 \tag{1}
$$
Use $-\log0=+\infty$. A positive excess at any fixed $h>w$ certifies nonemptiness of the corresponding space. An exponential upper on the excess on any unbounded sequence gives the corresponding edge and hence the fixed-increment norm bound after every wait on that space. Furthermore $M_{+1}(h)\to1$ with another invariant, while $\limsup M_{+1}(h)<1$ with a simple vacuum.

For the baseline choose a microscopic plaquette trace minus its conditional mean given all links except one edge in the square, and normalize. The conditional Wilson density on the edge has full support so the residual is nonzero. It is gauge invariant and supported within the incident plaquettes. Its distinct $h$-translates are orthogonal at all large cutoffs, by conditioning on that edge. The two translates combined with weights $1,s$ realize $1/2$ exactly.

For the upper take optimizing families. Put $c_j=\lim_\omega E[f\,\tau_{jh} f]$ and $a=\lim_\omega\|\Pi f\|^2$ for the raw joint-invariant projection of MT200. For $j\ge2$ the supports have positive separation $d_j=(j-1)h-w$. Reflected Cauchy, using opposite orientations at the two ends and arbitrarily small positive buffers, gives
$$
 |c_j|\le e^{-g d_j},\qquad |c_j-a|\le e^{-g_+ d_j}.
$$
For the second bound subtract the whole zero-energy pairing first. It equals $a$ by [MT200 §§3–4](match200.md) for both orientations. Equivalently, take the separation to infinity after the mesh limit and identify the raw invariant limit by the positive inverse-square bound. For the raw projection, time reflection fixes every jointly translation-invariant vector. Indeed its restriction there is a unitary involution with nonnegative quadratic form by reflection positivity. To see the latter, approximate the vector in raw second norm by local readings and shift each approximation into the positive half. These shifts leave the error norm unchanged. Hence an odd parity component has zero invariant projection. For zero lag the corresponding masses are $1$ and $1-a$.

If the relevant edge $b$ is positive, apply nonnegativity of
$J^{-1}\|\sum_{k=0}^{J-1}(-s)^k\tau_{kh} f\|^2$
for $s=1$, replacing $f$ by $f-\Pi f$ for $s=-1$. First take the mesh limit at fixed $J$, then $J\to\infty$. Lags $j\ge2$ have total absolute contribution at most $2e^{-b(h-w)}/(1-e^{-bh})$. For $s=-1$ the first two terms are $1-a+2(c_1-a)$, so the invariant only reduces the upper. Thus
$$
 M_s(h)\le \tfrac12+\frac{e^{-b(h-w)}}{1-e^{-bh}}.                \tag{2}
$$
Use zero for the fraction at infinity.

For the converse suppose the indicated space is nonempty. Given $E>b$, take a fixed raw-normalized centered buffered generator with positive squared weight below $E$, using an interval $[\epsilon,E]$ if testing positive spectrum. Split its support box under reversal of time about its midpoint, with the correct link inversions. At least one parity component has positive weight there. If its parity is not $s$, difference it with its translate later by a fixed integer $d>0$. Reflection about the enlarged midpoint reverses the parity and the reflected vector is multiplied by $1-e^{-dH}$, preserving positive weight on $[\epsilon,E]$. In the case of a detected zero mode and $s=1$, take the even component directly since the odd part has zero invariant projection. This gives a definite-parity reading $z$ of fixed physical duration $D$, normalized to raw unit. Durations and translations may be rounded in lattice steps, padding the box at the far end as needed. Equivalently choose a larger fixed integer duration from the start.

For $j=1,2$ and large $h$, write $\lim_\omega E[z\,\tau_{jh}z]=s t_j$. The $t_j$ are nonnegative spectral Laplace integrals at separation $jh-D$ by parity and reflection. The same spectral measure is used for both, with a small common buffer subtracted twice from the time arguments. Use $f$ proportional to $z+s\tau_h z$ in the permitted box. Its quotient is
$$
 \frac12+\frac{t_1+s t_2}{2(1+t_1)} .
$$
For the positive sign the numerator of the correction is at least $c_E e^{-Eh}$ by the chosen weight. For the negative sign the difference is at least $c_E e^{-Eh}(1-e^{-\epsilon h})$. Hence (1), also for $b=0$.

If another invariant exists, the normalized spatial average of SH229 §3 in this box has invariant weight $1-O(h^{-2})$, giving $M_{+1}(h)\ge1-O(h^{-2})$. For a simple vacuum the invariant term vanishes by MT200 (6a). Then $|c_J|\le C/(J-2)^2$ for $J>2$ by the same scaled positive-band argument as [OS283 (2)](surface283.md). Fix a large absolute $J$ making this at most half and telescope the $J$ shifts to obtain $1-M_{+1}(h)\ge1/(2J^2)$.

**Decision.** Test (2) directly as a raw upper above the exact baseline on the UV235 trajectory. The negative sign isolates positive energies even for a mixture. No Wilson excess upper, unselected simplicity or total interacting matching is proved. The scalar trigonometric estimate was derived here by expanding the squared sum. Compare SH229 §3's reflected difference cycle and BC280 (4) on fixed increments.

## A one-unit simplicity test without long separated selection

Use the same all-family raw variational problem on $[0,2r]\times[-r,r]^3$ but take a single unit shift. Put $V_r=\lim_\omega\inf_f E|f-\tau_1 f|^2/2$. Then
$$
 V_r\le 1-\cos(\pi/(2r+1)),\qquad
 \begin{cases}
 V_r\ge c/r^2 &\text{for a simple vacuum},\\
 V_r\le C/r^4 &\text{with another invariant}.
 \end{cases}                                                        \tag{3}
$$
For the first bound use $2r$ translates of the normalized local Wilson residual above with weights $\sin(\pi j/(2r+1))$, $1\le j\le2r$. Use a time-like edge and an incident plaquette so its conditional residual extends one lattice step forward only. The quotient follows by the sine addition formula and orthogonality. The lower uses the telescoping proof of OS283 (2) for arbitrary unit readings, with no optimality needed.

With an extra invariant, take a fixed centered raw unit generator $z$ with limiting raw invariant squared norm $a>0$. Average its spatial and temporal integer translates centered in the box on a four-dimensional grid of side $r$, with product weights summing to one. Use uniform spatial weights and temporal weights proportional to $\sin(\pi j/(r+1))$, $1\le j\le r$. The invariant projection stays unchanged so the squared norm has lower limit at least $a$. For its difference under one time unit the coefficients sum to zero, each $O(r^{-5})$ including both ends. After removing the invariant, correlations of grid translates at maximum separation $d$ cost $O_z((1+d)^{-2})$ by the axial reflected Cauchy argument in SH229 §3, including bounded distances by raw contraction. There are $O(r^4)$ origins and $O((1+d)^3)$ offsets per origin at distance $d$, so the difference has squared norm $O(r^{-10}r^4r^2)=O(r^{-4})$. Divide by the original norm. Thus a lower larger than any constant times $r^{-4}$ along a subsequence suffices to exclude all additional invariants.

When $g>0$ one necessarily has
$$
                   r^2 V_r\longrightarrow \pi^2/8.                \tag{4}
$$
Indeed choose $0<\gamma\le g$ finite. For any of the readings in (3) the limiting raw correlations at unit-stride lag $j>2r$ are at most $e^{-\gamma(j-2r)}$ in modulus by reflected Cauchy. Their absolutely convergent full Fourier series is nonnegative, by the same squared-sum argument using weights $e^{ik\theta}$. Truncate to degree $d=2r+\lceil(3/\gamma)\log r\rceil$ and add $2e^{-\gamma(d+1-2r)}/(1-e^{-\gamma})=O_\gamma(r^{-3})$ to the constant to preserve nonnegativity. By Fejér's bound the modulus of the first Fourier coefficient is at most $(1+O_\gamma(r^{-3}))\cos(\pi/(d+2))$. Compare the first bound in (3) to obtain (4). This gives a necessary precision test even among simple vacua, without assuming its converse.

See Uffe Haagerup and Pierre de la Harpe, [Theorem 2(1), pp. 376–377, proof through (V), and Proposition 1, pp. 372–373](https://www.isibang.ac.in/~soumyashant/misc/collected-works-of-haagerup/1990s/1992_The_numerical_radius_of_a_nilpotent_bounded_operator_on_a_Hilbert_space.pdf#page=6). The polynomial has degree at most their $n-1$ with $n=d+1$ and positive constant. The Fejér–Riesz factor has coefficient squared norm equal to that constant. Its adjacent coefficient pairing has modulus at most this norm times the top eigenvalue of the symmetric half-adjacency on $d+1$ vertices by phase rotation and the sine basis. No nilpotence of the Wilson transfer is assumed. Default code and open PR searches for raw overlapping shift and Fejer Wilson transfer gave no matches. One-unit displacement gave no code hit and unrelated open PR material.

### A simple vacuum below the constant in (4)

In the ordinary free massless scalar reconstruction in four dimensions take the spatial smear of [BC280 §3](binary280.md), with nonzero smooth real test supported inside the spatial unit cube. Denote the stationary smeared field by $X(t)$ and its continuous covariance by $C(t)$. The Fourier integral there gives $C(t)>0$ at every finite time. With $\phi_r(x)=r^{-3}\phi(x/r)$, the covariance of $rX_{\phi_r}(rt)$ is the same by rescaling momentum. Write $w(t)=\cos(\pi t/2)$ on $[-1,1]$, extended by zero. Smear this rescaled process by $w$, center its time support in the test box, and normalize. A time shift of one in the original variables becomes $1/r$. The difference quotient of the weight converges in first norm to its derivative, hence the smeared variables converge in second norm by boundedness of $C$.

Let $F=\int w(t) X(t)\,dt$. The squared norm of the derivative reading is
$$
 \left\|\int w'(t)X(t)\,dt\right\|_2^2
 =\frac{\pi^2}{4}\|F\|_2^2-\frac{\pi}{2}E[F(X(-1)+X(1))].
$$
Indeed integrate by parts in the translation parameter, or use $w''=-(\pi^2/4)w+(\pi/2)(\delta_{-1}+\delta_1)$ in the autocorrelation convolution. The identity uses only continuity of $C$ and follows also by first smoothing $w$. The subtracted term is strictly positive. Hence this simple, gapless control has $\limsup r^2V_r<\pi^2/8$ for its continuum raw-box test. Smooth interior approximations of the taper in the first Sobolev norm preserve a strict deficit. The Wilson comparison has no assumed scalar field.
