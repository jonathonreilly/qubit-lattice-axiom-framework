# Sharp conditional-code obstruction from all face constraints at once

R19 lead, December 16 2026 UTC. Refinement of the lower pressure bound in [obstruction19](obstruction19.md), complementary to [defect19](defect19.md). It uses only the exact *augmented* adjoint face bit law, the binary Wilson parity code and its component counting. No physical gap, matching or independence of adjoint fields is inferred.

Use exactly the previous probability Haar model and code $C_0\le\mathbb F_2^{6V}$ (dimension $3V$), the closed two-cochains with vanishing spatial magnetic class. For any fixed adjoint link record $A$, the face bits are conditionally independent. Each bit-one probability lies in $[q,1-q]$, $q=(1+e^{2\beta})^{-1}$. Under ONLY these bounds (not the continuous adjoint dynamics), we can compute the largest possible conditional mass of $C_0$. Write $F=6V$.

For independent Bernoulli bits with arbitrary probabilities $p_f\in[q,1-q]$, the probability of membership in the linear code is affine in each coordinate separately. Iterated maximization attains a maximum at a vertex of that box, at which the bit vector is $B=c+Y$ with $c\in\mathbb F_2^F$ and independent noise $Y_f\sim\mathrm{Bernoulli}(q)$. The Fourier indicator of a linear code gives exactly
$$
 \Pr(c+Y\in C_0)=2^{-\operatorname{codim} C_0}
 \sum_{v\in C_0^\perp} (-1)^{v\cdot c}(1-2q)^{|v|}
 \le \Pr(Y\in C_0).
$$
No sign cancellation can *increase* this maximum since all summands without the character sign are nonnegative. This exact weighted comparison simultaneously accounts for every linear constraint and every label. Equivalently
$$
 \boxed{Q(C_0\mid A)\le (1-q)^{6V}\sum_{d\in C_0}w^{|d|},\quad w=q/(1-q)=e^{-2\beta}.}\tag{CF19.1}
$$
The extremal bound itself is attained for an adjoint identity configuration (with arbitrary Borel lift signs absorbed in an exact parity codeword): all $|r_f|=1$ and the preferred word is in $C_0$. Such a configuration need not have positive Gibbs probability; this is extremality among conditional bit laws, not a claim about the physical average.

For every nonzero allowed $d$, its dual face support decomposes uniquely into connected components (adjacency at shared dual edges). Each component is closed. Every nonempty exact component has at least six faces: each of the four edges of any face must meet another distinct face; no distinct plaquettes share more than one edge at periods at least four; exact words have even parity since an elementary edge coboundary has six faces. A nonexact component has size at least the minimum coordinate two-plane area, at least sixteen, by testing all translates of a nonzero cohomology pairing. These are the counting facts used in [audit19](audit19.md). Rooted connected support count at size $s$ is at most $24^{2(s-1)}$. Relaxing compatibility and global cohomology constraints only increases the sum of positive monomials. Hence uniformly over all periods at least four, for sufficiently large $\beta$,
$$
 1\le\sum_{d\in C_0}w^{|d|}
 \le\prod_{\gamma\text{ connected closed}}(1+w^{|\gamma|})
 \le\exp(CVw^6).\tag{CF19.2}
$$
On the bounded remaining interval $2\le\beta\le\beta_*$ the same estimate (CF19.2) follows with a larger absolute $C$ from the trivial sum over every word, $(1+w)^{6V}$; no convergence of the rooted geometric series is assumed there. Integrating CF19.1, and using exact scalar normalization A19.3, proves the sharper lower pressure density
$$
 \boxed{p_{\rm def}=\frac{-\log Q(C_0)}{V}
 \ge6\log(1+e^{-2\beta})-Ce^{-12\beta}.}\tag{CF19.3}
$$
For sufficiently large $\beta$, together with D19.4 this gives an all-period two-sided interval
$$
 6\log(1+e^{-2\beta})-Ce^{-12\beta}
 \le p_{\rm def}
 \le (\log64)/V+C\beta^{18+108/n_{\min}}e^{-\alpha\beta}.
$$
In particular at fixed spatial $n,\beta$ and then infinite time, the *actual* unrestricted adjoint Perron pressure difference per spatial cell satisfies the same bounds, with no $\log64/V$ term and $n_{\min}=n$. This strengthens O19.2's disjoint-cube parity bound from leading coefficient $24/19$ to $6$ as $\beta\to\infty$. It does not claim that the physical adjoint pressure has asymptotic coefficient $6$: the lower bound is sharp among abstract bit probabilities in the allowed interval (an $O(e^{-12\beta})$ uncertainty in conditional code mass density), and actual dynamics may make the pressure much larger. In particular rare strong-curvature regions can carry much more probability than this universal floor.

The no-global-good-event obstruction now follows even for the entire neutral code directly; $Q(C_0)\le\exp[-(6+o(1))Ve^{-2\beta}]$. For the stronger code closed-only test replace $C_0$ everywhere by $\ker d$; the same extremal argument and minimum component size apply. Thus at the hypothetical one-loop matching scales in O19.1, global conditioning really is a rare event. This is not a contradiction to the small raw pressure bound D19.4, since the latter is *per cell*. Neither side computes $Nu[p_{\rm def}(u)-p_{\rm def}(\infty)]$ nor removes magnetic-sector contributions to the uncompressed heat. The precise next task is still to obtain a local temporal residual or a genuinely different continuous neutral gap estimate.

[Finite checks](codefloor19.py) exhaust rational independent bit probabilities at extremal vertices for sample linear codes and test the Fourier maximum and the exact-code scalar factor. They illustrate the weighted simultaneous comparison, not a proof of a Wilson spectral bound. Whole independent experiments multiply probabilities and add logarithmic prices; the independent conditional bits here do not license sampling independent fields or code constraints. A sign-trivial massless oscillator remains an explicit control in the previous notes. The dual Fourier identity is elementary finite binary algebra, not an import of the separately saved OpenAI tensor geometry or Alpöge arithmetic common-period proof. All source and verification caveats remain.
