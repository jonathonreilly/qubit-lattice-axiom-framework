# MS143i. A bounded Wilson reading with a power tail in the wrong calibration

21 December 2026 UTC. Working argument on the stopped integrations [RB143i](blocking143i.md) and the normalized comparison [GL143i](gaussian143i.md), including their exact source dependencies. No independent check. Use their Wilson, SU(2), Haar and time conventions, in particular $\kappa=11/(3\pi^2)$. No strong-coupling extrapolation.

## 1. A signal uniform in the effective kinetic matrix

Take $\eta>0$, $\beta\to\infty$, $r=L^n$, $1\le n$, $(\kappa+\eta)\log r\le\beta$. On the auxiliary torus choose $P$ as in GL143i §6, growing sufficiently fast. Let $F$ be the conditional expectation given the fine links of
$$
              X=\exp(-b|\operatorname{Im} U_{0,12}|^2)
$$
on one **spatial** plaquette of the output at time zero. Use this same function of the local fine links on the tested law, without changing any parameters. It is gauge invariant, even under time reflection, takes values in $[0,1]$ and fits in a box of radius $c_0r$ around zero by RB143i §4. Take a fixed integer $c_0>C_J+3$. For each fixed integer $k>2c_0$, let
$$
              c(k)=\operatorname{Cov}(F,\tau_{kr}F).
$$
The two randomization neighborhoods are disjoint. Their product after conditional expectation gives **exactly** the conditional expectation of the product. By GL143i, both on any translation-invariant infinite-volume Gibbs law and on original periodic four-cubes of side $s$ with $\beta r^4/s\to0$, we get
$$
 c(k)=\big((1+2v)^2-4u_k^2\big)^{-3/2}-(1+2v)^{-3}+o_k(1),          \tag{1}
$$
where $u_k=\mathcal G_{12,12}(k e_0)$ and $v=u_0\le1/a$. Indeed the one-color determinant for the two Gaussians is $(1+2v)^2-4u_k^2$ and there are three independent colors. The one-face mean is $(1+2v)^{-3/2}$. The same $F,v,\mathcal G$ work at all fixed lags. Only the error in the comparison depends on the lag. The notation $o_k(1)$ sends $\beta\to\infty$ at fixed $k$.

Uniformly over those symbols,
$$
 u_k=\frac{1}{\pi^2 k^4}+O(k^{-5}),\qquad
 c(k)=\frac{6}{\pi^4(1+2v)^5} k^{-8}+O(k^{-9})+o_k(1).             \tag{2}
$$
To prove the first equality, write $d_j=e^{ip_j}-1$ and let $P_d$ be the projection on the range of $d\wedge$ on one-forms. The projection is $(d\wedge)(d\wedge)^*/|d|^2$ by the exterior algebra identity. In GL143i (5) the multiplier is $P_d[I+P_d(K-I)P_d]^{-1}P_d$. On annuli $|p|\asymp\rho\ll1$ the $12,12$ entry is
$$
             (p_1^2+p_2^2)/|p|^2 + O(\rho).
$$
After scaling each annulus to unit size the error holds also with any fixed number of derivatives. Indeed $d(\rho p)/\rho=ip+O(\rho)$ and $K(\rho p)=I+O(\rho)$ in those norms, by exponential decay and the zero-momentum normalization. The inverse is uniformly bounded there. With a smooth cutoff at zero the error's Fourier coefficient is bounded by summing $C\rho^5\min(1,(k\rho)^{-6})$ over dyadic scales, giving $O(k^{-5})$. The rest of the torus is smooth. The homogeneous leading term can be transformed on $\mathbb R^4$ at nonzero separation. Removing its high-frequency part costs $O_N(k^{-N})$ for $N>4$ by integrability of its order-$N$ derivatives away from the cutoff, using distributional differentiation. The inverse transform of $1/|p|^2$ is $1/(4\pi^2|x|^2)$ by integrating the heat kernel. Apply $-\partial_1^2-\partial_2^2$ at $x=k e_0$. This proves the first claim. Taylor expansion in $u_k^2$ gives the second.

In particular for a sufficiently large **fixed** $k$ we have $c(k)-c(2k)\ge c_* k^{-8}>0$ for all sufficiently large $\beta$. The constants are uniform for the fixed $\eta$. There is no relative-error assertion for joint $k,\beta\to\infty$.

## 2. An exponential upper on the lattice edge

On a translation-invariant Gibbs law with axial site and bond reflection positivity on local gauge-invariant words, use its reflected time contraction $R$. Let $g_\beta^+$ be the infimum of the **strictly positive finite** energies on the local completion, with empty infimum infinite. For every fixed $\eta>0$ and all sufficiently large $\beta$,
$$
             g_\beta^+\le C_\eta\,e^{-\beta/(\kappa+\eta)}.          \tag{3}
$$
Indeed choose $n=\lfloor\beta/((\kappa+\eta)\log L)\rfloor$ and any integer $h>c_0+1$. The vector $w=[\tau_{hr}(F-EF)]$ has norm at most one by raw Cauchy. For fixed $k>2h$ sufficiently large,
$$
 c_* k^{-8}\le c(k)-c(2k)
   =\langle w,R^{(k-2h)r}(1-R^{kr})w\rangle
   \le e^{-g_\beta^+(k-2h)r}.
$$
Both static vectors and the kernel of $R$ drop out. Bounded Borel readings are allowed by approximation in the raw law. This proves (3) even for non-simple time kernels. The inequality is in the direction **opposite** to a gap proof. It permits $g_\beta^+=0$.

There is a useful version on finite space with stationary infinite time. The same fixed-lag comparison (1) holds there if $\beta r^4/s\to0$. Tile the auxiliary fine torus with independent $s$-row pieces of the stationary cylinder of spatial side $s$. As in GL143i §6, use the Gibbs rule in the time interior. Take the $s$ spatial rows with the intervening time links, adding the outgoing time links at the last row independently Haar. Conditioning on exterior data, only $O(s^3)$ faces per piece change, counting the spatial wraps too. Both density and partition comparisons therefore cost $O(\beta s^3)$ per piece. The Gibbs rule follows directly from the positive Perron chain, whose endpoint factors cancel in the interior. Use stationarity off the joins as before. In this setting $w$ belongs to the **ordinary neutral** sector on the spatial cube. A flat center flip of a spatial cut is a vertex gauge change on the contractible support of $F$. Equivalently, move the cut outside that support by a vertex sign change. The stationary Perron vector is neutral, and the time evolution and gauge projection commute with the flip. The proof of (3) thus bounds the first positive neutral energy at these sizes. At each large fixed $\beta$ this applies on all sufficiently large cubes, by the sequential uniformity of (1) as $\beta\to\infty$, for example for $s\ge\beta^2 r^4$.

## 3. A nonstatic part of the limiting spectrum arbitrarily near zero

Take $m\to\infty$, spacing $1/m$, and
$$
                   \liminf \beta/\log m >\kappa .                   \tag{4}
$$
Use any of the infinite laws in §2, or the stationary cylinders or ordinary even four-cubes with $\beta m^4/s\to0$. Choose $\eta$ below the margin and $r=L^{\lfloor\log_L m\rfloor}$. On a common refinement take $r/m\to\lambda\in[1/L,1]$, $v\to v_*$ and the translated reflected Gram limits. Use the full strictly buffered local system of [AP138 §2](application138.md), **separately** for the chosen law. Include the family defining $w$. No identification between the completions is used. A smaller system must be shown to contain that family or suitable approximants.

Here are details about time translations. On the infinite laws one can move the buffer back by a fixed fraction of $m$ and use $\sup_{0\le x\le1}(1-x)x^j\le1/(j+1)$. On an ordinary periodic time circle, the two-point function at center separation $l$ for this even centered word is convex in $l$ between the two overlap regions. Indeed insert the word on a symmetric interval of radius $c_0r$ and integrate, leaving a self-adjoint kernel. The two kernels in the trace give squared matrix entries times $x_i^{l-2c_0r}x_j^{s-l-2c_0r}$ in the transfer basis, with $x_i\in[0,1]$. The normalizer is constant. The function is bounded by one. Hence the one-step change is $O(1/m)$ away from overlaps by a fixed physical margin. This argument works for the reflected norm of a general buffered word too, using an interval and its adjoint, with the raw second norm bound. Site and bond reflections give positive symmetric integer shifts on limit pairings. Rounding errors of $o(m)$ steps vanish in reflected norm by the three self-pairings of the difference. Cauchy then gives the same for cross-pairings. On buffered words the resulting real forward shifts are strongly continuous, and contractions by iterating reflected Cauchy with the raw bound at each fixed shift. They extend by density.

Consequently the limiting vector has return at time $(k-2h)\lambda$ equal to the limit of $c(k)$ for every fixed integer $k\ge2h$. Monotonicity of the Laplace transform of its positive spectral measure now sandwiches all large real times between these grid points. Writing $H$ for the time generator,
$$
 \boxed{\displaystyle
       \langle w,e^{-T H}w\rangle \sim
       \frac{6\lambda^8}{\pi^4(1+2v_*)^5}\,T^{-8}
           \quad(T\to\infty).}                                      \tag{5}
$$
In particular the vector has no weight at zero and has positive weight in **every** $(0,\epsilon)$. This is stronger than failure of simplicity. The order of limits is essential. It does not predict a power tail as $T\to\infty$ at fixed lattice spacing.

On laws with the additional three simultaneous momentum inequalities [MA53 (2)](match53.md), one may even smooth this witness by averaging spatial translates over a fixed physical box and future translates over a fixed physical interval. In the joint spectral representation $\sqrt{x}|1-e^{ip_i}|\le1-x$ for each direction. For a translate by $O(m)$ sites, its multiplier differs from one by $O(m E)$ at small lattice energy $E=-\log x$, by telescoping the phases and time factors. Thus the squared modulus of the average tends uniformly to one on $mE\le\epsilon$ as $\epsilon\downarrow0$. More explicitly at delay $T$ the absolute change is at most $C T^{-1}$ times the original return at $T/2$ for $T\ge1$ in the limit, by $y e^{-Ty/2}\le2/(eT)$ with $y=mE$ and the trivial bound two for $E\ge1$. This preserves (5) and gives a raw translation modulus by averaging. We do not impose that momentum assumption on a finite cube.

## 4. Why the sign gate selects this regime

Use [CQ111 (1), §2](calibrate111.md), in particular the all-nonnegative gate $G$ on a four-box of side $m$ inside each term of the averaged reading. Motion implies $P(G)\ge\delta/4$ since $|E D_m|\le 2 E|F_m|\le2 P(G)$. Select $c m^4$ tested faces with private links separated so that no two links belong to one face. Conditional on all other links these links are independent. Each unit quaternion $u$ has density proportional to $\exp(\beta u\cdot W)$, $|W|\le6$, and its tested half trace is $u\cdot v$ for a fixed unit vector $v$. Center a chordal cap of small fixed radius $\epsilon$ on a unit vector perpendicular to both $W$ and $v$. Exactly half its volume gives negative trace, and there $u\cdot W\ge-6\epsilon$. Bound the Haar normalizer by $e^{6\beta}$. Thus
$$
 P(G)\le\exp[-c_\epsilon m^4 e^{-6(1+\epsilon)\beta}],
 \qquad \liminf\beta_m/\log m\ge 2/3>\kappa                         \tag{6}
$$
for any such motion, by sending $\epsilon\downarrow0$. This weaker elementary gate bound suffices without [NG140](gate140c.md). It uses the original unconditioned law.

Thus (3) excludes a positive scaled edge at the gated coupling and (5) excludes one on its full buffered completion. For the finite four-cube assertion at $s=m^{12}$ use [MP112 (2)–(3)](match112.md)'s stated upper $\beta_m=O(m^6\log^2(2m))$, or just $\beta_m=o(m^8)$. The infinite-law conclusion needs no such upper. These results neither specify the selected continuum field algebra of the November construction nor treat a calibration with limiting ratio $\kappa$. No assertion that the limiting theory in (5) is the required interacting theory follows.
