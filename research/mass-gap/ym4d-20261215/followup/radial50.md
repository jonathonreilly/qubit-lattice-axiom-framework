# RAD50. Extensive information in both directions on short Wilson arcs

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-lead50 with same-family adversarial reading by gap-20261215-radial50. Working proof. Use [SEAM50](seam50.md) notation and **stationary** endpoints, including exact flat neutrality and zero spatial momentum. The lower bound applies already after this averaging. No empirical input.

For every $\varepsilon>0$ there are $C,c>0$ such that for all integers $j\ge1$, $\lambda=\sqrt\beta\ge Cj^4$ and even $n\ge C j^{1+\varepsilon}$,
$$
       \boxed{\quad \min(I_j^+,I_j^-)\ge c(n/j)^3 .\quad}          \tag{1}
$$
Thus $\log B_{2j}\ge c(n/j)^3$ on the projected transfer. For every fixed microscopic lag with $\lambda\to\infty$, $n\to\infty$, $n\gtrsim\lambda$, the $O(n^3)$ price of SEAM50 is sharp **also in reverse**. The quantification in (1) is far from the coupling regime needed for the physical heat upper. It cannot be extended to the desired calibration by monotonicity.

The issue in the reverse direction is exponentially small probability under the native law. A local central limit in mean does not give it. We use a smooth decreasing radial test whose expectation is smaller for the *correlated* Gaussian. On patches with controlled action a local integration by parts leaves an arbitrary random shift, even conditionally. The centered Gaussian is worst for this upper bound. The union over unknown translations goes on a different side of the comparison for the two tests.

## 1. One-slice probes

First take $j$ large and $0<\eta<\min(1,\varepsilon)$, $k$ a fixed positive integer with $k\eta>2$. Take a real smooth compactly supported bump $\varphi$ of positive integral in the unit spatial cube, and use the scalar orientation-12 packet on a single time slice
$$
       f_j(t,x)={\bf1}_{t=0} j^{k-1}\nabla_3^k[\varphi(x/j)] .
$$
The other packet is its translate by $j$ in time. Thus $\|f_j\|_\infty\le C/j$, $\|f_j\|_1\le Cj^2$, $\|f_j\|_2\le C\sqrt j$, $\|d^*f_j\|_\infty\le C/j^2$ since only spatial derivatives occur in $d^*$. Support is within distance $2j$ of the center for large $j$.

Write $R=Dj$ with $D$ a large fixed integer. At each center choose the same relative corner for the pair of readings, uniformly over the four integer coordinates between $-4R$ and $-3R$ relative to the first center. Use axial paths from that corner in order $0,1,2,3$ with time first. Write $F_p=\lambda\operatorname{Im}(G_x U_pG_x^{-1})$ in the common frame at the corner. Denote the three-color readings $\langle f_j,F\rangle$ and its later counterpart by $X,Y$. Only their separate lengths will be used. The initial temporal prefix acts by one rotation within each slice and disappears from its length. Thus the test at each corner uses just the two spatial configurations. It is gauge invariant. The path and return acquire cancelling central factors under a flat sign and the plaquette has trivial such sign. For independent samples take one reading on each of two independent stationary paths. Spatial shifts of the second reading use the corresponding shifted paths and relative corner.

For vectors $(s,t)=\theta\in\mathbb R^6$ put $f$ equal to the sum of the two packets with respective colors $s,t$, using a direct sum of two separate lattices for independent samples. Write $P_{\rm ex}=dd^*\Delta^{-1}$ on $\mathbb Z^4$ as in [W10](ward10.md), and
$$
         v_\theta=\langle f,P_{\rm ex}f\rangle .
$$
This is the quadratic form of $\Sigma_N=\left(\begin{smallmatrix}v&c\\ c&v\end{smallmatrix}\right)\otimes I_3$ for native readings, or $\Sigma_P=vI_6$ for independent ones. Here $v,c$ may depend on $j$. Both tend to strictly positive finite limits. Indeed for $b=0,j$ respectively they equal
$$
 \int_{[-\pi,\pi]^3}|\widehat f_j(p)|^2
 \frac{a_1+a_2}{\sqrt{a(a+4)}}\,\rho(a)^b\,\frac{dp}{(2\pi)^3},
 \quad a_i=|e^{ip_i}-1|^2,\quad a=\sum_{i=1}^3 a_i,\quad
 \rho(a)=\frac{a+2-\sqrt{a(a+4)}}2 .                                \tag{2}
$$
The spatial transform is on the one slice. Integrating the time frequency uses the geometric Fourier series for $(a+2-2\cos p_0)^{-1}$. On $p=q/j$ the transform divided by $j^2$ tends, up to a sign convention, to $(iq_3)^k\widehat\varphi(q)$ and is bounded by $C_l(1+|q|)^{-l}$ for every fixed $l$, by spatial summation by parts. The multiplier times $j$ tends to $(q_1^2+q_2^2)/(2|q|)$ times $1$ or $e^{-|q|}$, dominated by $C|q|$. This proves the limits by integration and positivity on an open set.

## 2. The unconditional readings and an exterior multiplier

For bounded $\theta$ we will use
$$
 E[B e^{i\langle f,F\rangle}]=e^{-v_\theta/2}EB+o(1),               \tag{3}
$$
uniformly for $|B|\le1$ depending on links outside a cube of radius $5S$, $S=\lceil j^{1+\eta}\rceil$. This includes the one-packet version. The error tends to zero as $j\to\infty$ under (1), uniformly over corners with fixed $D$. All local identities may first be used in the ordinary finite periodic law with the support embedded and then passed to stationary time. Only exterior functions of finitely many other local patches will be needed. Alternatively the finite conditional laws on a patch are the ordinary Gibbs conditionals in stationary time by the transfer formula.

Here are the changes to W10.3–5. Cut off $u_0=d^*\Delta^{-1}f$ and $l_0=d\Delta^{-1}f$ through radius $S$, vanishing past $2S$, obtaining $u,l$. Their first Green differences sum to $O(j)$ inside distance $O(j)$ of a source in four dimensions. Beyond $4j$, moving the $k$ differences to the kernel gives size $C j^{k+2}|x|^{-3-k}$, increasing the fixed near radius if needed. Thus
$$
 \|u\|_1+\|l\|_1\le C j^3,\qquad
 \|f-du-d^*l\|_1\le C j^2(j/S)^k.
$$
Also $\|u\|_\infty\le C/j$ by summing the undifferentiated Green bound $C(1+|x|)^{-2}$ against $d^*f$ on two three-dimensional patches. In the common frame the $L^2$ chord of each edge is at most $C\sqrt S/\lambda$ by the strip argument of SEAM50 (2), valid also with signed steps to the given corner. Consequently the cube identity bounds $E|(dF)_c|$ by $C\sqrt S/\lambda$ instead of $CS/\lambda$ in W10.3. The score error in W10.4 is similarly $C\sqrt S\|u\|_1/\lambda$ by Cauchy against the face. The frame derivative still costs $CS\|u\|_\infty\|f\|_1/\lambda$. The divergence costs $C\|u\|_1/\lambda$, since each ordered path uses an edge at most once. No derivative hits $B$. The same characteristic-function differential equation with initial value $EB$ therefore has error
$$
       O\left(j^2(j/S)^k+(\sqrt S\,j^3+Sj)/\lambda\right)=o(1).
$$
This proves (3), including independent paths by using both copies in the identity. For a Schwartz test of the vectors, Fourier inversion, first on a bounded frequency ball then on its complement, gives the same assertion with its Gaussian expectation. In particular this is an $L^1$ bound on the discrepancy of a conditional mean, by duality. It is **not** a uniform bound over boundary conditions.

## 3. Uniform conditional upper despite an arbitrary shift

Return to $R=Dj$. Let $U$ be $\beta$ times the sum of the face actions in a cube of radius $6R$ about the center, including every face needed by the paths and variations. In the product case sum over both copies. Let $w$ be a smooth function of $U/(A R^4)$, between zero and one, equal to one up to one and zero from two onwards, with bounded first derivative in this argument. Here $A$ is a large fixed constant. Let $\mathcal B$ be the exterior beyond radius $7R$. A bar means arithmetic mean over the corners. For either law, $\Sigma$ its covariance in (2), and each of the nonnegative radial decreasing Schwartz tests $H$ used below, we claim that for each fixed $\delta>0$
$$
      E[w\,\overline{H(X,Y)}\mid\mathcal B]
          \le E H(N(0,\Sigma))+\delta .                           \tag{4}
$$
Choose $D$ sufficiently large, then $A$ sufficiently large, then $j$ and $\lambda/j^4$ sufficiently large. The constants are uniform in the exterior. The cutoff, fixed before choosing the corner, is essential to this claim.

For fixed bounded $\theta$, now put $u=\chi_R d^*\Delta^{-1}f$, with the same smooth cutoff convention as in SEAM50. Counting norms and the Green estimates give
$$
 \|u\|_\infty\le C/j,\quad \|u\|_2\le C j,\quad
 \langle du,f\rangle=v_\theta,\quad
 \big|\|du\|_2^2-v_\theta\big|\le C(j/R)^4 .                       \tag{5}
$$
Indeed outside $R$ the uncut potential and its first differences decay as $Cj^2 |x|^{-3}$ and $Cj^2 |x|^{-4}$. This gives the squared energy tail and cutoff-gradient error in (5). Inside $4j$ use the supremum for the second norm, then the tail. Let
$$
 T=\langle f,F\rangle,\qquad Z=\langle du,F\rangle .
$$
Apply the actual link variation $D_u$ of W10.4. The paths now **can** change. On the cutoff support $\|F\|_2\le C\sqrt U$, using the faces in the box. Write $M=(\sum |1-V_e|^2)^{1/2}$ over the interior edges needed in differentiating the faces, with $V_e$ as in SEAM50. Deterministically for each field
$$
                         \overline{M^2}\le C R^2 U/\lambda^2.      \tag{6}
$$
To see this, move an appended edge in direction $i$ past runs in directions $l>i$. Each strip costs at most $CR$ times its squared face chords summed, by Cauchy. For a fixed participating plaquette, its coordinates before $l$ fix the corresponding coordinates of the edge up to fixed offsets, its coordinate $l$ allows $O(R)$ choices of the edge position, and the coordinates after $l$ are fixed at the corner values. For every later coordinate the $O(R)$ possible edge positions are compensated by the probability $O(1/R)$ of that corner coordinate. Hence the averaged multiplicity is $O(R)$, proving (6). This averaging is internal to a single observation, not independent replication.

For clarity the following error bounds are pointwise on $U\le2AR^4$ before averaging. Use $H_{\rm act}$ for the sum of Wilson face actions without $\beta$ and $g=f$ or $du$. In the second estimate the counting norm of $g$ is bounded by $C\sqrt j$:
$$
 \begin{split}
 |\lambda D_u H_{\rm act}-Z|
   &\le C\|u\|_\infty M\sqrt U,\\
 \left|\lambda^{-1}D_u\langle g,F\rangle-\langle g,du\rangle\right|
   &\le C\|g\|_2\|u\|_\infty(M+(1+R)\sqrt U/\lambda),\\
 |\operatorname{div}D_u|&\le C\|u\|_1\le C_D R^3 .
 \end{split}                                                       \tag{7}
$$
Inserting the generator at a face transports it by at most four frame edges, causing an error at most $C\|u\|_\infty$ times the sum of their chords. Pair with the imaginary face for the first line. For the second also replace the last holonomy by identity and differentiate the two frame paths of length $O(R)$, which produces a commutator with the imaginary face. This gives the stated norms by bounded incidence and Cauchy. Divergence uses the same path bound per varied edge as in §2. All faces touched by $D_u$ occur in $U$, so $|D_u w|/\lambda\le C|\lambda D_u H_{\rm act}|/(A R^4)$ on the transition region, zero elsewhere. By (5)–(7), the corner-averaged errors in the first two lines are $O_{A,D}(j^4/\lambda)$ or smaller. The averaged derivative cost for $w$ is $O_{A,D}(j^{-2}+1/\lambda)$ since $|Z|\le C\sqrt U$.

Take conditional expectation and corner mean in
$$
           \Phi(b)=E[\overline{w\exp(i(T-Z+bZ))}\mid\mathcal B],
                     \qquad 0\le b\le1 .
$$
Integration by parts on the interior edges using (7) gives
$$
 \Phi'(b)=-b v_\theta\Phi(b)
       +O\bigl(D^{-4}\bigr)+O_{A,D}\bigl(j^{-2}+j^4/\lambda\bigr).
$$
In fact the derivative of the phase divided by $\lambda$ is $v_\theta+(b-1)\|du\|_2^2$ up to the second error in (7). The signed score identity is $E[\lambda D_u H_{\rm act}\,Y]=E[(D_uY+Y\operatorname{div} D_u)/\lambda]$ at fixed exterior. The cutoff derivative is included. All bounds are uniform on each fixed frequency ball. Integrate to get $\Phi(1)=e^{-v_\theta/2}\Phi(0)$ up to the displayed error. Crucially $T-Z$ is **linear in $\theta$** for the same corner, fields, and cutoff. Thus $\Phi(0)$ is the characteristic function of a nonnegative subprobability on $\mathbb R^6$, with no assumption on its shift or its concentration. Fourier inversion as in (3) compares the weighted reading to a Gaussian convolved with that subprobability. A centered Gaussian maximizes the expectation of a radial decreasing function over its shifts. Diagonalize the covariance, fix the other coordinates and center the remaining normal using the interval probability of each superlevel, then repeat. Nonnegativity deals with the missing mass. This proves (4).

## 4. Exponential upper tails and the direction of the tests

Put $Q=|X|^2+|Y|^2$, $H_0=e^{-aQ}$ and $H_1=(1+aQ)e^{-aQ}$ for small fixed $a>0$. Both satisfy §3. Write $\mu_i^N,\mu_i^P$ for their expectations at the two centered Gaussians. For all large $j$, some fixed $\delta>0$ satisfies
$$
              \mu_0^N-\mu_0^P>8\delta,\qquad
              \mu_1^P-\mu_1^N>8\delta .                           \tag{8}
$$
The first moments of $Q$ agree and $E_N Q^2-E_P Q^2=12c^2$ by the Gaussian fourth moment. The quadratic terms are $+a^2Q^2/2$ and $-a^2Q^2/2$ respectively. The third moments are uniformly bounded, giving (8) by (2).

Let $M_i$ be the mean over all $n^3$ centers of the corner-averaged test. Under either **unshifted** law,
$$
             \Pr\{M_i>\mu_i+3\delta\}\le e^{-c_\delta(n/j)^3}.     \tag{9}
$$
Here and below constants can change. First include $w$ in each term. Color the sites with $K\le C R^3$ colors so that boxes of radius $7R$ of a color are separated by at least two edges, by the degree bound on the conflict graph. Inside a color, conditioning on preceding boxes still gives (4) by the tower property. The exponential moment of a centered $[0,1]$ variable is bounded by $\exp(t^2/8)$ by convexity or the variance bound $1/4$ along exponential tilts. Thus each color sum above its drift has this bound raised to its size. Hölder with exponent $K$ across colors bounds the whole sum by $\exp(Kn^3t^2/8)$. This gives the desired rate for exceeding $\mu_i+2\delta$.

To remove the cutoffs, $\sum_x(1-w_x)\le C U_{\rm slab}/(AR)$ since a face belongs to at most $CR^3$ boxes. Here $U_{\rm slab}$ is the action times $\beta$ on $O(R)$ entire time steps with half spatial weights, with one extra step on each side to cover the marked faces. For $r$ such consecutive steps the ordinary stationary exponential moment of half this action is
$$
 \frac{\langle\psi_\beta,T_{\beta/2}^r\psi_\beta\rangle}{\Lambda_\beta^r}
 \le (\Lambda_{\beta/2}/\Lambda_\beta)^r \le e^{C n^3 r}
$$
by [H17.1](heat17.md) in the infinite-time normalization. For two independent samples multiply the bounds. Choosing $A$ large gives probability at most $\exp(-c n^3 R)$ that the omitted mean exceeds $\delta$. This proves (9). A pointwise or union estimate on the worst patch would not give the asserted rate.

## 5. Unknown translation and the reverse divergence

Let $M_i(g)$ use relative translation $g$ of the second observed endpoint, and write $\mathbb P_N,\mathbb P_P$ for the projected stationary joint and independent product. Under $\mathbb P_N$ one of the $n^3$ alignments undoes the hidden translation, with the same flat-invariant readings as in the unprojected law. Under $\mathbb P_P$ every fixed alignment has the ordinary independent law.

For the forward direction take the event $\max_g M_0(g)>\mu_0^P+4\delta$. Its product probability is at most $n^3\exp[-c(n/j)^3]$ by (9). Its native probability is bounded below by a positive constant using (3), (8), and $0\le M_0\le1$ at the correct alignment. For reverse take the event $\min_g M_1(g)>\mu_1^N+4\delta$. Its native probability is at most $\exp[-c(n/j)^3]$ by (9). We need high product probability **simultaneously** for every alignment.

Write $b(X)=e^{-a|X|^2}$, $d(X)=a|X|^2 b(X)$. The expression for $H_1$ is $b(X)(b+d)(Y)+d(X)b(Y)$. Color the second centers with $K'\le C S^3$ colors as before now using the larger boxes of (3). Within each color expose the second-sample boxes in a fixed order independent of $g$, first conditioning on the entire first sample. For each center and corner replace $b(Y),(b+d)(Y)$ by their conditional expectations given the preceding boxes of this color. By (3) the expected absolute discrepancy of either conditional mean from its one-packet Gaussian value is $o(1)$ uniformly. Independence removes the first sample in these predictions. Hence the error after further replacing predictions by their Gaussian values is bounded for **all** alignments by the same mean of absolute discrepancies over second centers and corners, since the coefficients are bounded by one. It tends to zero in probability. For each fixed alignment the centered residual before that further replacement has the martingale exponential bound of §4 with $K'$ colors, and thus fixed-tolerance tails $2\exp[-c(n/S)^3]$. A union over $n^3$ alignments is harmless since $n\ge Cj^{1+\varepsilon}$ and $\eta<\varepsilon$. The remaining first-sample averages of $b,d$ converge in probability to their Gaussian values by the same argument without alignment. This proves $\max_g|M_1(g)-\mu_1^P|\to0$ in product probability, as required.

For either event apply binary data processing in the indicated direction, $D(P\Vert Q)\ge P(E)\log(1/Q(E))-\log 2$. Polynomial factors are absorbed by $(n/j)^3$. This proves (1) for large $j$. For smaller $j$ apply contraction of both divergences from that lag to the fixed first eligible lag and enlarge the constants. Additional terminal randomizations also contract both divergences, so the ordinary and flat-neutral cases inherit the lower bound. The trace implication uses Jensen with the actual normalized projected density as in SEAM50.

## 6. Limits and checks

The lower rules out a subvolume estimate from a single fixed-lag crossing. It does not identify the cost at $j/m\sim C_*\log L$ on [MC35](matching35.md). The requirement $\beta\ge C^2 j^8$ there would far exceed the available polynomial upper on the seed. Even a gapped collection of independent stationary scalar modes with fixed physical energy $E>0$ has extensive information at a microscopic lag. One mode at correlation $r=e^{-Ej/m}$ has forward information $-\frac12\log(1-r^2)$ and reverse information $r^2/(1-r^2)+\frac12\log(1-r^2)$. The same phenomenon occurs for $E=2\pi/L$. At fixed physical time these two modes have different uniform fractional losses, and only the first has a positive lower spectral edge as $L$ grows. Independent copies add the two informations. Corner averaging is a bounded deterministic mixture over $O(j^4)$ choices per center and does not multiply information. Unknown translations were handled by testing all alignments, without access to the hidden shift.

[Finite diagnostic](radial50.py) · [output](RADIAL50.txt). The checks concern the signed choice of radial tests, the time Fourier coefficient and the corner multiplicity. They are not estimates of a Wilson limit or independent verification. Next try the opposite inequality on long bridges by bounding the exterior-dependent shifts, with the normalization and direction of the reverse test kept explicit.
