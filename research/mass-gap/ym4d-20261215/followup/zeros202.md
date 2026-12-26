# FZ202. Which signed Fisher charges must survive?

26 December 2026 UTC. Working estimate for the supplied pure four-dimensional isotropic SU(2) Wilson action with probability Haar. Use [PH35 §§1–2](physical35.md) with even spatial side $s\ge6$, even period $B\ge4$ in lattice steps, $V=s^3$ **spatial** volume and $F_t(z)$ the ordinary integral of the exponential of $z$ times the sum of plaquette half traces. For real $\beta>0$ put
$$
 D_B=2\log F_B(\beta)-\log F_{2B}(\beta)=2G_B-G_{2B},
 \qquad G_t=\log\operatorname{Tr}R^t .
$$
Here $R$ has both spatial halves, the temporal gauge projection and division by the actual Perron value. The additive action constant and the linear Perron term cancel. Thus $G_B\le D_B\le2G_B$. The estimate below allows cancellation **per spatial volume** with no bound on the number of distinct unmatched locations. It also rules out exact cancellation on sufficiently wide disks.

## 1. Finite signed comparison

Fix $a>0$, $f(w)=a\log((1+w)/(1-w))$ on the unit disk, $q=\tanh(\beta/(2a))$, $q<r'<r<R_0<1$. Let $\mu_t$ count the zeros of $F_t\circ f$ with multiplicity in $|w|<R_0$. Put
$$
 \nu=(2\mu_B-\mu_{2B})/V,\qquad
 \delta=\sup_{\substack{\varphi\ \mathrm{real,\ compactly\ supported\ in}\ |w|<R_0\\
               \|\varphi\|_\infty+\operatorname{Lip}(\varphi)\le1}}
                         \left|\int\varphi\,d\nu\right| .
$$
Take a fixed Lipschitz radial cutoff $\eta$ equal to one up to $r$ and supported strictly inside $R_0$. There is an absolute $c_0>0$ such that $d=c_0/(1+a)$ is below all root moduli. For **every** integer $1\le k\le4B$,
$$
 \begin{split}
 \frac{D_B}V &=
 O\big((1+a)B(q/r')^k\big)
  +\int\eta(v)\left[\log|1-q/v|+\operatorname{Re}
                    \sum_{\ell=1}^{k-1}\frac{(q/v)^\ell}{\ell}\right]d\nu(v),\\
 \frac{D_B}V &\le C\left[(1+a)B\{(q/r')^k+\epsilon\}
                  +\delta\{\epsilon^{-1}+k d^{-k-1}\}\right].       \tag{1}
 \end{split}
$$
Here $0<\epsilon<(r'-q)/4$. Constants may depend on the three radii, $q$ and the cutoff, locally uniformly for strict inequalities, independently of $s,B$. Keeping the signed integral in the first line can save more. This uses PH35's subtracted logarithmic kernel, with a spatial normalization, a free truncation order and an endpoint estimate on the total charge.

**Proof.** First a crude uniform disk suffices. Expand the integrand as a product of $1+u_p$ with $|u_p|\le u=e^{|z|}-1$. Group chosen plaquettes by connected components for sharing an edge. A component of $\ell$ plaquettes has integral bounded by $u^\ell$, and separate components factor by Haar independence. At a specified face there are at most $20^{2(\ell-1)}$ connected sets of that size by depth-first traversal of a spanning tree, as there are at most twenty neighbors. For the partition restricted to any allowed subset of faces, delete one face. Inductively the modulus of the ratio of the larger partition to the smaller is at least $1/2$. Indeed the correction to one sums over the component of the deleted face. Excluding it and its neighbors from the smaller partition costs at most $2^{21\ell}$ by the already proved ratios. The sum of $20^{2(\ell-1)}u^\ell 2^{21\ell}$ is below $1/2$ for small absolute $|z|$. This starts with the empty set. Reduce $c_0$ to pass through $f$.

Put $U=V^{-1}(2\log|F_B\circ f|-\log|F_{2B}\circ f|)$. Its local analytic germ at zero, taking the real part, starts with
$$
                       6(a/2)^{4B}w^{4B}                              \tag{2}
$$
by [PH35 (2)](physical35.md). The constant comes from $3V$ fundamental spatial plaquettes and the two copies at period $B$. The ordinary convergence radius of the germ need not reach $q$. On $|w|<r$,
$$
            H(w)= U(w)-\int\eta(v)\log|1-w/v|\,d\nu(v)
$$
extends harmonically across every root, by factoring the actual zeros. On a disk of fixed radius between $r$ and $R_0$, each individual log modulus has area integral of its absolute value at most $C aBV$. Its upper bound there follows from bounded action, and all its circular means about zero are nonnegative by Jensen. Jensen on a still larger disk gives total root count inside $R_0$ at most $C aBV$. The logarithmic kernels have uniformly bounded area norm after removing the constant $-\log|v|$. For these constants use Jensen again, $\int|\log|v||\,d|\nu|\le C aB$. Thus the area norm of $H$ on $|w|<r$ is at most $C(1+a)B$. By harmonic averaging and Fourier coefficients on $|w|=r'$, its coefficients as a real part cost at most $C(1+a)B(r')^{-\ell}$. The constant term is zero. Below order $k$ the coefficients exactly cancel those of the logarithms by (2). Sum the harmonic tail at $q$ to get (1), first line.

For $0<t<(r'-q)/4$, Jensen about $q$ gives
$$
 |\nu|(\{|v-q|\le t\})\le C aBt .
$$
Indeed the logarithm of the ratio of the modulus at distance $2t$ to the value at $q$ is bounded above by $C aBVt$ by the bounded real action and the derivative of $f$. Clip $\log|v-q|$ below $\log\epsilon$. The absolute integral error is at most $C aB\epsilon$ by integration in $dt/t$. On $|v|\ge d$ the clipped test in the first line has supremum plus Lipschitz constant at most $C(\epsilon^{-1}+k d^{-k-1})$, using the difference of powers for $v^{-\ell}$. Extend across the empty inner disk without increasing this order, for instance by the infimum of boundary cones of that slope clipped to the same range, before multiplying by $\eta$. This proves (1).

## 2. Rate and two actual Wilson obstructions

Take spatial volume to infinity **first** at each fixed $\beta,B$. The limit of $D_B/V$ exists by bounded spatial boundary cost, using the ordinary pressures separately. At each of an unbounded sequence of even $B$ suppose $\liminf_s\delta\le e^{-c B}$ for some $c>0$. Take $k=\lfloor\theta B\rfloor$, $0<\theta<\min(4,c/(2\log(1/d)))$ and $\epsilon=e^{-cB/2}$. Then in [FR62 (5)–(6)](force62.md)
$$
                 g_\beta\ge\min(c/2,\theta\log(r'/q)).              \tag{3}
$$
If $\liminf_s\delta=0$ at each such fixed $B$, the rate $4\log(r'/q)$ works. For fixed $a,c$ and $r'=(1+q)/2$, (3) suffices for a physical rate if $\liminf m e^{-\beta/a}>0$ and the same assumptions hold at each cutoff. Constants may grow with $\beta$ because the period limit precedes refinement. This applies via FR62 to every translation-ergodic phase there, with its exterior and reflection hypotheses. It does not establish phase uniqueness of a mixture, matching or any signed upper in this regime.

**Exact cancellation is too strong on wide disks.** If $a r'>2$, then uniformly in $s$ for all sufficiently large $B$,
$$
                    \delta\ge c_{a,r',r,R_0}(d a/2)^{4B}.           \tag{4}
$$
Indeed at order $4B$ the harmonic coefficient of $H$ is bounded by $C(1+a)B(r')^{-4B}$, smaller than half (2) eventually. The charge term is the negative integral of $\eta(v)\operatorname{Re}(v^{-4B})/(4B)$ for the real coefficient. Its bounded Lipschitz norm after extension is at most $C d^{-4B-1}$. This proves (4). It leaves a slower exponential upper possible. A positive gap would not justify imposing zero discrepancy at every fixed period.

**Massless comparison in its own order.** Now use [TA200 (5)](thermal200.md)'s chart and pressure inputs at $m^{2+\epsilon_0}\le\beta\le m^5$, $B\sim C_*m\log L$, $\log L\to\infty$ at most a fixed power of $\log m$. Then $D_B/V\ge (G_B-G_{2B})/V\gtrsim B^{-3}$. Put $a=\beta$ for this test, so $q=\tanh(1/2)$ and the radii are fixed. Here $1+a\le O(B^5)$. In (1) take $k=\lceil C_1\log B\rceil$ with $C_1$ large and $\epsilon=B^{-11}$. The first two terms are $o(B^{-3})$, and the coefficient of $\delta$ is at most $\exp(C_2\log^2 B)$. Thus
$$
                       \delta\ge \exp(-C_3\log^2 B) .               \tag{5}
$$
The signed cost itself fails any fixed exponential upper on these finite boxes. No interchange with (3) is justified. Keeping $a$ fixed on this power trajectory would not give the physical scale condition in (3).

## 3. Why a fixed smooth test is insufficient

A separate analytic transfer example has eigenvalues $1$ and $\lambda_E(w)=e^{-E}(w/q)^4$, $E>0$, in the constant and sign bases. At $q$ it has a strictly positive stochastic kernel. Use independent factors with energies whose empirical measures tend to the uniform law on $(0,1)$, with the individual positive energies dense there in the infinite product (for example nested dyadic midpoints in successive complete rows, with the volume limit at row ends). The product basis has simple vacuum and arbitrarily slow signals. Its pressure difference per factor is
$$
 \int_0^1[2\log(1+e^{-BE})-\log(1+e^{-2BE})]\,dE\asymp B^{-1}.
$$
On each factor the zeros at $B$ are equally spaced on $|w|=q e^{E/4}$ with multiplicity count $4B$, and at $2B$ there are $8B$ on the same circle. For every **fixed smooth compactly supported** test the signed integral is $O_N(B^{-N})$ for each $N$. Indeed the angular averages retain only multiples of the grid size in the Fourier series, and the constants cancel. Repeated integration by parts absorbs the factor $B$ uniformly over the bounded radii. This is compatible with (1) because its test varies with $B$. Restricting $E$ to $[1/2,1]$ gives the same smooth-test property and a positive edge. These are abstract controls without Wilson identification.


## 4. Smearing the charges without changing the signed comparison

The raw bounded Lipschitz norm in (1) imposes a stronger condition than necessary. In the following version the cutoff is applied **before** any averaging. Put $\sigma=\eta\nu$. Replace each unit charge at $v$ by a probability law centered there with independent radial increments, each of radius at most
$
       \frac{h(v)}{B},\qquad
 0<h(v)\le \tfrac14\min(|v|,|v-q|,1-|v|),
$
using $B$ increments. Use the same law and radius for all multiplicities at that location. Write $\bar\sigma$ for the resulting signed measure. A common choice for the unit increment is the radial planar probability density proportional to
$
  1_{|z|\le1}\Phi(|z|),\qquad
 \Phi(t)=\frac1{4t}\int_0^t\frac{1-(1-x)_+^4}{x}\,dx,\qquad \Phi(0)=1.
$
This is the normalized [December profile](reading-alpoge.md) restricted to a disk. No arithmetic statement is needed. Any radial bounded probability density there works.

By the harmonic mean-value identity, every term of the **first** integral in (1), with $\eta$ already included in the measure, has exactly the same integral against $\bar\sigma$. Indeed $\log|v-q|-\log|v|$ and the real parts of inverse powers are harmonic throughout the traversed disks. No assertion is made that the smeared logarithm remains harmonic through its own support. The total variation near $q$ is bounded by the original absolute charges within $4/3$ times the radius. Thus the second bound in (1) and (3)–(5) still apply, taking $\delta$ to be the bounded Lipschitz norm of $\bar\sigma$ on the plane, reducing $d$ by a factor two, and adjusting constants (or using $\epsilon<(r'-q)/8$). For (4) use harmonicity of the inverse power alone. No displacement across the test point or origin is allowed.

**Strict difference for a gapped control.** Use a single energy $E>0$ in §3 chosen so $q<\rho=q e^{E/4}<r$. The reference is a positive transfer at the physical point $q$. The raw discrepancy is bounded below by a positive constant, since the distance to the $8B$-point grid on the circle, cut off within the test disk and rescaled by a fixed constant, is zero there and at least $c/B$ on each of the $4B$ other points. Yet for common sufficiently small fixed $h(v)=h_0$ on the circle the smeared total variation is exponentially small.

Indeed at planar frequencies $|\xi|\le c_1 B$ the signed Fourier sum is $O(B e^{-c_2B})$. The angular Fourier coefficients of $\exp[-i\rho\,\xi\cdot(\cos t,\sin t)]$ are at most $\exp(C|\xi|-|\ell|)$ by shifting $t$ by one imaginary unit in the favorable direction. Only nonzero multiples of $4B$ remain after the signed sum. Take $c_1$ small. Above $c_1 B$ the multiplier of a single increment has modulus bounded by $\theta<1$ by absolute continuity and decay of the Fourier transform. Use $\theta^{B-1}$, the $O(B)$ norm in $L^2$ of one scaled multiplier by Plancherel, and the $O(B)$ raw total variation. The low-frequency area is $O(B^2)$. Plancherel in the opposite direction and bounded support now prove the claim. In the gapless control of §3 one may choose a uniform interval $(0,E_*]$ so all the radii lie inside $r$. Exponential decay of the smeared cost there would contradict its inverse-period pressure by (1), since the same contact, root separation at zero, bounded action growth in the test disk and Jensen bound at $q$ hold directly for those two eigenvalues. In particular the adaptive radius shrinks near $q$.

The $B$ increments here form an integration kernel on each zero. They are not $B$ independent Wilson configurations. Exact integration preserves the signed answer. Random evaluation would require a separate variance estimate, particularly for inverse powers. Continue with the smeared charge or the signed integral, retaining the shrinking resolution near the two singularities.

[Finite probes](zeros202.py) test both sign counts, angular cancellation, the surviving high coefficient and the two-level pressure. Main code and open PR overlap is discussed in [the prior record](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round202.md). No independent checking. **Decision.** Retire exact cancellation on disks caught by (4) and qualitative weak cancellation in increasing periods. Estimate the signed, period-dependent integral in (1) on the actual Wilson sequence, especially roots inside $|v|<q$ where large negative powers make absolute estimates expensive. The strong-coupling contact and the real-axis Jensen count alone do not bound it at the required rate.
