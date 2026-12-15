# Bounded tests for a normalized local reflected vector

OpenAI Codex local-witness worker, 15 December 2026. Working estimate in the seeded four-dimensional isotropic Wilson $SU(2)$ model. A small reflected norm can hide an excitation from a fixed bounded measurement. We use separated spatial copies to recover the normalized time correlation with a single bounded slice reading. The copies use the same Wilson sample. The support of the reading and the number of copies are important qualifications.

## Finite statement

Assume (J9.1) of [joint9](joint9.md) at $n,\beta$. Work on the infinite-time stationary Perron cylinder with spatial period $L$ even. Use $X_j$ for its spatial links at time $j$, $\mathbb V$ for its probability, and $R$ for the normalized transfer in stationary coordinates (conjugated by the top eigenfunction). Let $F$ be a real, centered, gauge-invariant observable of absolute value at most one in times $[0,w]$ and a spatial cube of side at most $w$ in lattice steps, including endpoints. Let $J$ reflect at zero. Put
$$
 f(X_0)=\mathbb E_{\mathbb V}[F\mid X_0],\quad
 p=\mathbb V[(JF)F]=\|f\|_2^2>0,\quad
 r=\langle f,R^t f\rangle/p,\qquad t\ge0
$$
for integer $t$. Thus $0\le r\le1$ by positivity and contraction. The reflected identity follows from conditional independence at the cut and time reflection. The conditional function is gauge and flat-flip invariant by the neutral insertion argument in [local9](local9.md). Generally it uses the entire slice. If $F$ is a slice observable then $f=F$.

Fix $k\ge1$, $D=w+n$, $B=kD+2w+t+n$ and $L\ge128 B$. Write
$$
 \alpha(t)=\sup_{|G|\le1}\operatorname{Cov}_{\mathbb V}(G(X_0),G(X_t))
$$
over real gauge and flat-flip invariant functions on the whole slice. For a slice $F$ one may restrict $G$ to the union of $k$ copies of its support at offsets $iD$ along one spatial axis, $0\le i<k$. For an absolute $C$,
$$
 \alpha(t)\ge \frac2\pi\arcsin r-
           C\,p^{-1/2}\left(k^{-1}+\sqrt{B/L}\right)^{1/4}.          \tag{G13.1}
$$
No regularity of the mark or of a limiting Gibbs field is used. For $t>0$ one also has $\alpha(t)\le e^{-t/n}$ by (J9.2). The lower bound concerns the physical Perron transition, without a time-circle normalization or independent draws at the two measurement times.

## Averaging conditional products in space

Use subscripts $i$ for the translates at offsets $iD$, and $\tau_t$ for forward time shift. The two squared lengths and the cross product
$$
 A_j=k^{-1}\sum_i f_i(X_j)^2\quad (j=0,t),\qquad
 H=k^{-1}\sum_i f_i(X_0)f_i(X_t)
$$
have means $p,p,pr$ respectively. For $A_0$, use the conditional expectation of $k^{-1}\sum_i(JF_i)F_i$ given $X_0$. For $H$, use the conditional expectation of $k^{-1}\sum_i(JF_i)\tau_t F_i$ given $X_0,X_t$. The exterior halves are independent given the two endpoints, and the backward and forward conditional laws at the two ends agree after reflection and translation. For $t=0$ this is the first identity. The Markov property used here follows directly by splitting the Perron cylinder weight at the spatial slices, retaining all temporal links on their respective sides. For the subtraction of the mean, let $X'_0$ have an independent copy of the stationary slice law. Then $H'=k^{-1}\sum_i f_i(X_0)f_i(X'_0)$ has zero mean and is the conditional expectation of $k^{-1}\sum_i F_i F'_i$ using independent cylinders.

Each of $A_0,A_t,H,H'$ has variance at most
$$
                       V=C_1(k^{-1}+\sqrt{B/L}).                    \tag{G13.2}
$$
Indeed conditional expectation decreases variance. For the unconditioned summands in the first three cases, pairs at offset $jD$, $j\ge1$, are unit-bounded functions of separated boxes. Their Perron covariance in absolute value is at most $e^{-j}+C_2\sqrt{B/L}$. To see this, move the product and means to the ordinary $L^4$ torus by (L9.1). Then move them by (L9.1) to the Perron cylinder oriented in the translation direction. All widths are at most $B$, and perpendicular supports fit the required open half-tori in both comparisons. The gap along the new time axis is at least $jD-w\ge jn$, so (L9.2) applies. This step uses isotropy. For the independent-copy product use $\mathbb V[F_i F_{i+j}]^2$ and the single-cylinder bound instead. Include the diagonal contribution at most $1/k$ and sum the geometric series. In particular the estimate does not assume that conditional measurements $f_i$ have local supports or are mutually independent.

## One shared projection

Draw a vector $g$ of $k$ independent standard normal coefficients, independent of the Wilson law, and set $G_g(X)=\operatorname{sign}\sum_i g_i f_i(X)$ with $\operatorname{sign}(0)=0$. Use the **same** coefficients at both times and on the independent copy. For $U=H/\sqrt{A_0 A_t}$ with value zero if the denominator vanishes, and $U'$ defined likewise with the independent copy, the angular wedge calculation in [harmonic](harmonic.md) gives
$$
 \mathbb E_g\operatorname{Cov}_{\mathbb V}(G_g(X_0),G_g(X_t))
    =\mathbb E h(U)-\mathbb E h(U'),\qquad h(z)=2\arcsin(z)/\pi .
$$
The second term need not vanish exactly. With both lengths squared at least $p/2$, the normalized error $|U-r|$ is at most
$$
 2p^{-1}(|H-pr|+|A_0-p|+|A_t-p|),
$$
since the geometric mean is between its arguments. The bad event has probability at most $8V/p^2$ by Chebyshev. Thus $\mathbb E|U-r|\le C_3\sqrt V/p$ using the trivial bound two when $V\ge p^2$. The same estimate holds for $\mathbb E|U'|$. Since $|h(x)-h(y)|\le 2\sqrt{|x-y|}$ on $[-1,1]$ by integrating the inverse square-root singularity at the endpoints, Jensen gives (G13.1). The supremum dominates the average.

## What survives and what does not

For any fixed admissible $n,\beta,w,t$ and along large even periods with $p$ bounded below, let $L\to\infty$ at fixed $k$ and then $k\to\infty$. If the full-slice supremum is bounded above asymptotically by $q<1$, the reflected Rayleigh quotient has limsup at most $\sin(\pi q/2)$. The same conclusion holds at varying scale with $w,t=O(n)$, $L/n\to\infty$, for words of nonvanishing limiting reflected norm. Thus a uniform full-slice bound $q<1$ at time $n$, on a subsequence satisfying the stated seed, gives a spectral upper bound $\sin(\pi q/2)$ at time one on the centered local time representation of local9. Apply the argument to every finite real linear combination after rescaling to a unit bound. The finite combination fits one larger box and complexification preserves the quadratic estimate. With slice inputs alone the bounded tests use only a fixed enlarged physical box at each fixed $k$. A bound on such inputs alone does not establish density of slice states in a separately constructed representation.

This is also a concentration estimate for very small $p$. For an additive error at most $\varepsilon$ it suffices to use $k\ge C_4 p^{-2}\varepsilon^{-4}$ and $L\ge C_5 B p^{-4}\varepsilon^{-8}$. These conditions involve $p$ at that same volume. Independent Wilson samples for each copy would remove the spatial error term, but give a test on a product theory. Repeating a single reading at the same position does not yield (G13.2). For a symmetric massless Gaussian control with a single Fourier mode of frequency $\omega$ and time correlation $e^{-\omega t}$, the sign already has covariance $h(e^{-\omega t})$, arbitrarily close to one as $\omega t\to0$. Independent normal directions at the two times would instead give zero even for identical configurations. A rare-sign control as in [rare12](rare12.md) has a local normalized mode with $p\to0$ for its unit-bounded version. A fixed number of copies can remain blind to it. That control is outside Wilson theory and need not satisfy the seed.

The use of one common projection and the separation of its geometric value from the norm loss follow the comparison in [harmonic](harmonic.md), [reading-openai](reading-openai.md) and [reading-alpoge](reading-alpoge.md). No number-theoretic hypothesis or transfer theorem is involved. [Finite diagnostics](sign13.py) check the normalization, reflected conditioning and copy failure. The outstanding issue is whether a bounded covariance crossing for whole slices can be witnessed within bounded physical boxes. The argument yields no lower bound on the original local $p$ and no continuum matching.

## A shorter candidate time scale from an actual bounded crossing

Here is a conditional use of the estimate where the seed alone could give a vanishing lower edge. Take a sequence satisfying (J9.1) with $n\to\infty$, $\beta_n\to\infty$. This **assumes** a divergent sequence, for example the first heat crossings in [tube10](tube10.md) if their endpoint is infinite. Use even $L_n$ with $L_n/n\to\infty$. Take the largest dyadic $a_n\le\min(n,\beta_n^{1/8})$. Then $a_n\to\infty$ and the [ward10](ward10.md) packet bound applies at that scale since eventually $\beta_n\ge C a_n^6(\log a_n)^2$. Choose $L_n$ sufficiently large also for that bound at each pair of parameters. It is enough here to allow arbitrarily large periods. In the periodic law two contractible unit-bounded slab marks of width and diameter $O(a_n)$ separated by $b_n\ge a_n$ have connected covariance bounded below by a fixed positive constant. The whole pair fits a box of width $O(a_n)$. By (L9.1) their Perron covariance is at least a fixed $D_0>0$ eventually.

Condition the two marks on the respective end slices bounding their free gap. Their conditional expectations $G,H$ are real, unit-bounded and neutral. Their connected covariance across $b_n$ equals that of the original marks by the transfer factorization. Center the functions in the covariance and apply Cauchy–Schwarz for $R^{b_n}$ to get $\alpha(a_n)\ge\alpha(b_n)\ge D_0$. Fix $0<q<D_0$ and define
$$
 m_n=\min\{t\ge1:\alpha(t)\le q\}.
$$
Then
$$
 a_n<m_n\le\lceil n\log(1/q)\rceil,\qquad
 q-1/m_n\le\alpha(m_n)\le q .
$$
Indeed (J9.2) gives the upper time bound and every centered test has squared norm at most one. For $x\in[0,1]$, $x^{m-1}(1-x)\le 1/m$ gives the one-step continuity bound uniformly over the tests. Thus there are uniformly bounded neutral **whole-slice** marks with connected Perron covariance tending to $q$ at separation $m_n$.

Now use spacing $1/m_n$. For all bounded words of fixed physical extent, (L9.1) still gives vanishing comparison error since $m_n=O(n)$ and $n/L_n\to0$. The diagonalization, positivity and time continuity steps of local9 use the positive physical buffer, without requiring a uniform lower energy bound. For a finite real linear combination in this construction, rescale the marks by a fixed constant to give a centered test of absolute value at most one, with common time and spatial width $O(m_n)$. If its limiting reflected norm is positive then $p$ stays bounded away from zero. Use (G13.1) at $t=m_n$, first along the subsequence at each fixed $k$, then as $k\to\infty$. Since $B=O_k(n)$ the volume error disappears. This yields the quadratic bound
$$
     \langle v,e^{-H}v\rangle\le\sin(\pi q/2)\|v\|^2
$$
on the centered dense span, also for complex vectors by reality of the form. Therefore the vacuum is unique in this local time representation, with spectrum on its complement in $[-\log\sin(\pi q/2),\infty)$. This holds even if $m_n/n\to0$, in which case the direct lower edge from (J9.2) in these units tends to zero. The spatial copies in the proof then need increasingly large **physical** separations, which is why a supremum over whole slices was used.

The nonzero whole-slice signal is in the Perron law. It is not covered by the local comparison bound, and the argument does not give the spectral bound on the span enlarged with the optimizing sequence. To establish nontriviality in the local representation, it would suffice to show that some fixed positive fraction of this covariance occurs for unit-bounded marks of spatial diameter $O(m_n)$. For such slice marks split the time interval into two positive buffers of lengths $\lfloor m_n/2\rfloor$, with any one-step mismatch vanishing by the same spectral difference estimate. The centered reflected norm then has positive lower limit. Neither this localization nor the matched four-dimensional Yang–Mills theory follows here.

## Failure at an exact heat crossing outside the Wilson class

Consider the fixed isotropic action of [rare12](rare12.md) with trivial center. In that notation write $r_*$ for the one-step sign eigenvalue, $p_-$ for the rare minus probability. Fix the same small aspect $\eta>0$, $u_n=\lfloor\eta n\rfloor$. On the seed cube the exact heat equation is
$$
              (1+r_*^{u_n})^{n^3}=5/4.
$$
A first coupling exists by continuity from $r_*=0$ to the limit one. The couplings diverge since the required ratios tend to one. With $a=-1/\log r_*$, at any of these crossings
$$
   a=\frac{u_n}{-\log((5/4)^{1/n^3}-1)}
     \sim \frac{\eta n}{3\log n},\qquad p_-\asymp a^{-30}.
$$
The probability estimate follows from $1-r_*\sim e^{-\beta/16}$ and the exact two-state formula in rare12. The full Perron-complement eigenvalue on every larger torus is still $r_*$.

Take even $L\ge a^{11}$ and $t=\lfloor a\rfloor$. The $L^3$ standardized centered temporal minus indicators on a slice are independent, each with variance one, fourth moment $O(1/p_-)$ and correlation $r_*^t$ with its time translate. The squared lengths per site and cross product per site of the resulting vectors at times zero and $t$ therefore have variances at most $C/(L^3 p_-)=o(1)$ by Cauchy–Schwarz and independence across lines. The same holds for the independent-copy subtraction. The shared sign projection above gives $\alpha(t)\ge h(e^{-1})-o(1)$. Thus for any fixed $0<q<h(e^{-1})$ the first bounded crossing satisfies $\lfloor a\rfloor<m_n\le \lceil a\log(1/q)\rceil$ eventually and $\alpha(m_n)\to q$.

Nevertheless every pair of disjoint bounded tests in fixed physical boxes at spacing $1/m_n$ has vanishing connected covariance. The probability of any minus in these boxes is at most $O(a^4)(p_-+r_*^L)=o(1)$ by the cyclic formula in rare12. The positive decorations couple to independent coins on the complement. This example satisfies the exact first neutral heat crossing, a divergent coupling and a nontrivial bounded whole-slice crossing at a strictly shorter scale. It fails local survival even at that shorter scale. A Wilson-specific mechanism or stronger data are required.
