# CR131. A quadratic pitch test with one diagonal remainder

21 December 2026. Working implication on the pure isotropic four-dimensional Wilson SU(2) phases of [CR130](critic130.md), including [MP112 §§1,4](match112.md), [MA63](match63.md), [PE55 (1)](period55.md), [TL124 (1)–(2)](lifts124.md), [PI129 (2)–(3)](pins129.md) and [WH129 §3](whole129.md) on their premises. Use probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$, both spatial half weights, all time links and the actual Perron divisor. No empirical premise or independent verification.

## 1. Keep the price of the last lines

At **each fixed cutoff** let $G_{n,s}=\log\operatorname{Tr}(T_s/\|T_s\|)^n$ on the whole periodic invariant space, $a(n)=\lim_{s\to\infty}G_{n,s}/s^3$ and
$$
 U_\beta=\liminf_{s\to\infty,\ s\ {\rm dyadic}}
       \frac1s\sum_{8\le q\le s,\ q\ {\rm dyadic}}G_{q/2,q},
 \qquad D_2(d)=\sum_{p=d,2d,4d,\ldots}p^2a(2p).
$$
Here dyadic sizes are powers of two. $U_\beta=0$ follows from $G_{q/2,q}=o(q)$ by the geometric sum. No rate in the cutoff is required for this sufficient condition.

For a local gauge-invariant event of positive probability $b$, let $V$ be its centered indicator divided by $\sqrt b$. For the energy $H=-m\log R_\mu$ on the selected phase, any integers $v,d\ge8$ exceeding the enclosing widths and any $E\ge0$,
$$
 \|1_{[0,E]}(H)[V]\|
 \le Cw/v+
  C\sqrt{v[D_2(d)+U_\beta]/b}+
  C\big[v e^{2dE/m} d^2a(2d)/b\big]^{1/4}.                         \tag{1}
$$
Here $w$ is an even enclosing width. One may first translate the event to the time origin and restore a positive buffer by contraction.

**Proof.** Let $P(\ell_1,\ldots,\ell_4)$ denote log partition per vertex with the indicated periods, allowing infinite lengths by pressure limits. Put $P_* = P(\infty,\infty,\infty,\infty)$. By the positive axial transfer, $P$ increases and is convex as a function of each reciprocal length separately. Indeed the pressure on each fixed section is a constant plus the perspective of the convex log sum of powers of the normalized eigenvalues, divided by the section volume. Use limits for infinite spectators. Thus for $16\le n\le s$ even, $r=n/s$, and $q$ the largest power of two at most $n$,
$$
 \begin{aligned}
 P(n,s,s,s)-P_* &\le a(n)/n +3r[P(q,q,q,q)-P_*],\\
 q^4[P(q,q,q,q)-P_*]&=G_{q,q}+q d_q\le15G_{q/2,q}.
 \end{aligned}                                                     \tag{2}
$$
For the first line interpolate each of the three sides between infinity and $n$. Terms with at least one finite choice have total weight $1-(1-r)^3\le3r$ and pressure at most that of the $q$ cube. The other term uses the space-first density. The second line uses PE55 with $d_q=\log\|T_q\|-q^3P_*$. In particular for $n=2p$ the information price $B_p=G_{2p,s}+3p d_s$ satisfies
$$
 \frac{p^2}{s^3}B_p
 \le p^2 a(2p)+\frac C s G_{q/2,q}
                 +\frac C s (p/s)^3G_{s/2,s}.                     \tag{3}
$$
Indeed $G_{n,s}=ns^3[P(n,s,s,s)-P_*]-n d_s$, and $n/q<2$.

Apply TL124 (2) on the same dyadic side $s$ with one line pitch $4v$, $J=b^{-1/2}$, the other two pitches initially $4d$ and their ladder doubling to $s/64$, clipping the last step. The binary sign channel with mean $V/J$ is admissible. The two transverse arrays terminate in singletons, so the remaining predictor from earlier marks on that one line is charged by MA63. In TL124 the term $D/N$ costs at most $C v\sum_{p}p^2 B_p/s^3$, over the ladder excluding its last point. The $q$ in (3) doubles at each step, and the sum of $(p/s)^3$ is bounded. The early term $B_d/(M^2 N)$ has limsup at most $C v d^2 a(2d)$ at fixed cutoff and pitches by the ordinary pressure limit. Send $s$ through the liminf in $U_\beta$ to prove (1). No exchange of a decreasing exterior intersection with a join by an infinite past is used.

## 2. Physical implication and limits

For $d/m\to\infty$, an edge at least $E>0$ on the full centered buffered completion of bounded raw second norms follows if for every fixed $K>0$
$$
 e^{K W_m}m \big[D_2(d)+U_{\beta_m}+ e^{2dE/m}d^2a(2d)\big]\longrightarrow0,  \tag{4}
$$
where $W_m$ is PI129 (2). Take $v=m^2$, absorbing the extra $m$ into the exponential since $W_m/\log m\to\infty$ on MP112. At fixed physical support with fixed positive clearance, PI129 (3) removes $b<e^{-K W_m}$ for sufficiently large fixed $K$. For all remaining events (1) vanishes uniformly. WH129 §3 gives limiting centered return at most $2(1+Et)e^{-Et}$ at each fixed physical $t>0$ on real raw units. Only after common fixed-window refinement send $t$ to infinity and take closed span, including real and imaginary parts. This excludes the zero sector on that complement as well. No identification with a total interacting continuum theory is inferred.

A massless $a(n)\asymp n^{-3}$ makes $D_2(d)$ finite while violating the early exponential on physical scaling with a common positive lower coefficient. A bounded number of hidden binary levels, even static ones, adds $O(1)$ to $G$ and changes neither $a$ nor $U$. Spatial visibility and the phase assumptions remain essential. Conversely finite sizes can carry order-$q$ log heat invisible to $a$. A positive term proportional to the product of three reciprocal lengths in a symmetric separately convex pressure illustrates that defect. This example tests the secant argument only. No Wilson realization is claimed.

The new price isolates a remaining fixed-coupling question. Prove $G_{q/2,q}=o(q)$ or the weaker diagonal liminf above, and bound the separate density sum and early term. None follows from [UC129i (4)](uniform129i.md). For the stronger reduction by a conditional tail argument, see [YT131](tail131.md). Its proof does not use these diagonal estimates. [Finite controls](critic131.py) test the secants, scaling and missing diagonal term. Main code and open PR searches on Wilson dyadic heat and pressure found no additional input used here.
