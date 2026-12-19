# TG94. Spatial gauge energy with no lower bound on the thermal length beyond four

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument extending [SEAM50 §1](seam50.md) and [HAT50](hat50.md). Independent verification open.

Use ordinary periodic pure SU(2) Wilson theory on $n^3\times p$, $n\ge8$ even, **any integer $p\ge4$**, Haar probability, density proportional to $\exp(-\beta H)$ with $H=\sum_f |1-U_f|^2/2$ and $\lambda=\sqrt\beta\ge\sqrt2$. Distances inside absolute values are quaternion chords. For the spatial row $X$ and vertex gauges $g_v\in SU(2)$ let
$$
 E_0(X)=\min_g\sum_{e=(v,w)}|g_v X_e-g_w|^2 .
$$
With absolute constants,
$$
 \boxed{\qquad c n^3(\beta^{-1}+n^{-2})\le E E_0(X)\le C n^3(\beta^{-1}+n^{-2}) .\qquad}        \tag{1}
$$
The size correction is needed in the rectangle argument, see SEAM50 after (5). That proof requires a growing time period to fit the four-dimensional test. Here a short direction can wrap. We keep an arbitrary temporal holonomy in the test, including when it is near the identity. The resulting logarithm in the small rectangle bound is summable in the gauge construction.

## 1. The rectangle to prove

We use [H17.3](heat17.md) for the second and fourth moments of a plaquette chord, bounded in norm by $C/\lambda$ for all the periods. Also, for **spatial width one** and length $b$ along another axis, the second norm is at most $C\sqrt b/\lambda$ through length one less than that axis period. Indeed [W10.6](ward10.md) writes the half-trace mean as a sum of powers with nonnegative spectral weights for the two static endpoints. This works through that range since the endpoints are distinct and the remaining length is positive. Log convexity and the value one at zero give the lower bound by the elementary mean to power $b$ at large $\lambda$. The width-one argument does not interchange a short and a long period.

For a spatial coordinate rectangle of longer side $a$, set $l=1+a$. We claim
$$
    \lambda^2 E|1-U_{\rm rect}|^2\le C l\log(2l),
    \qquad a\le\lambda^{1/64},\quad n\ge C_0 l^5 .                \tag{2}
$$
Bounded $l$ follows by a filling with elementary squares. In the rest put $M=l^8,\ R=l^5$, take the rectangle in axes one and two near the spatial origin at time zero, and take $C_0$ large. Work on the spatial cover within radius $6R$ in max norm. If $p\le16R$ take all times from 0 to $p-1$. Otherwise take a lift through times $[-4R,4R]$.

Use paths $G_z$ from spatial $(-4R,-4R,-4R)$ at time zero to $z$, moving in spatial order then along time. Put $V_e=G_z U_eG_{z'}^{-1}$ for $e=(z,z')$. In the short case let $h$ be the full ordered positive temporal product at the spatial starting point. Use the flat background $B_e=h$ on each positive time wrap and $B_e=1$ otherwise. In the long case use identity everywhere. Set
$$
      A_e=\lambda\operatorname{Im}(V_e B_e^{-1}).
$$
Within radius $2R$ in space and, in the long case, in time, we have
$$
 \|A_e\|_{L^2}\le C\sqrt R\quad(e\text{ spatial}),\qquad
 \|V_e B_e^{-1}-1\|_{L^4}\le C R^2/\lambda\quad(e\text{ arbitrary}).   \tag{3}
$$
For a spatial link sort one appended step through the later straight runs. Each interchange costs a width-one rectangle of length $O(R)$ including the time run, giving the first estimate. For the fourth norm use elementary faces. Nonwrap time links are exactly straightened. At a wrap the mismatch compares the time loop to $h$ via the spatial path at zero, and is filled by the path times the whole time circle. This costs at most $C R p$ elementary chords, proving (3). One may not estimate $h-1$ by the same argument.

## 2. A finite test uniform in the twist

Use counting inner products on real three-vector cochains. On $\mathbb Z^3$ times the short circle transport a field at the next time back by $\operatorname{Ad}_h$ at the wrap, otherwise by identity. In the long case use $\mathbb Z^4$ with no twist. Write $S_i$ for these forward shifts. They are commuting orthogonals, also commuting with each other's inverses. Let $d_B$ be the forward exterior difference with entries $S_i-1$. On every degree its Laplacian is componentwise
$$
       \Delta_B=\sum_i(2-S_i-S_i^*),\qquad K=1-\Delta_B/16 .
$$
This follows by expanding the exterior products and contractions. In particular $0\preceq K\preceq1$. Fix one imaginary unit and let $b$ be that vector times the signed boundary one-form of the rectangle, so $d_B^*b=0$. Put
$$
      u_*=\tfrac1{16}\sum_{j=0}^{M-1}K^j b,\qquad
      u=\mathbf1_{\{|z|_\infty\le R\}}u_* ,
$$
with only the three spatial coordinates in the cutoff in the short case. These forms have components only in directions one and two. Uniformly in $h$,
$$
 \begin{aligned}
 \|u\|_\infty &\le C R^2,\quad
 \|d_B u\|_2^2\le C l\log(2l),\\
 \sum_e \sup_h |(b-d_B^*d_Bu)_e|&\le C l^{-2}.                  \tag{4}
 \end{aligned}
$$
The supremum **inside** the sum will allow dependence on the Wilson links.

Indeed $K$ is lazy nearest-neighbor averaging, with holding probability $1/2$, and an isometric rotation on each wrap. Its $j$-step kernel is dominated by the scalar walk projected from the cover, uniformly in the twist. Thus $\|u_*\|_\infty\le M/16$. The mass from the rectangle beyond cutoff by time $j\le M$ is at most $Cl\exp(-c R^2/M)$ in sum of pointwise majorants, by the bounded independent coordinate increments. Cutoff costs at most $C lM e^{-c l^2}$ in this norm, also after one or two differences.

Before cutoff $d_B^*d_Bu_*=b-K^M b$, by commutation. Its energy pairing with $u_*$ is bounded by $\langle b,u_*\rangle$ by positivity of $K$. Against any of the four straight lines of $b$ the walk mass from any point is bounded by $C/(1+j)$. Project on the other two spatial coordinates. The characteristic function there is $1-\sum_{i=1}^2(1-\cos k_i)/8$ on $[-\pi,\pi]^2$, nonnegative and bounded by $\exp(-c|k|^2)$. Fourier inversion proves the bound. Summing from the $O(l)$ starting points gives the energy estimate, with room for the cutoff error.

Finally $b$ is the counting adjoint boundary of the array of at most $l^2$ faces. Its parallel opposite contributions are differences of sources one **spatial** step apart. For one such difference, lift the lazy walk to $\mathbb Z^4$ and difference the scalar probabilities there before projecting. For each lifted endpoint the time winding and hence its rotation are the same from both starts. The absolute sum on the cover is at most $C/\sqrt M$. To see this, each increment chooses one of the four axes uniformly and takes on it a step with probabilities $(1/4,1/2,1/4)$ at $-1,0,1$. Given the axes, the chosen spatial coordinate after $k$ selections has the centered binomial law with $2k$ fair trials. The absolute sum of its first difference is twice the maximum mass, at most $C/\sqrt{k+1}$ by the central binomial bound. Average over $k$ of law $\operatorname{Bin}(M,1/4)$, using Chebyshev below $M/8$. Summing the absolute majorants over all faces gives $C l^2/\sqrt M$, proving (4).

## 3. The variation uses the actual order of the time product

Vary each active raw link by left multiplication with $G_z^{-1}\exp(tu_e)G_z$ and denote the derivative by $D$. No path defining $G$ uses an active link. Its first two runs have third coordinate $-4R$. Nor does $h$ use one. Thus this is Haar preserving at fixed inactive variables and $u$ itself is frozen. In the row frames it multiplies $V_e$ on the left by $\exp(tu_e)$. Integration by parts gives
$$
          E|\lambda D H|^2=E D^2 H .
$$
At the flat $B$, a face's first variation of the action is zero and its second is the squared norm of the signed sum of its left increments transported to the base, precisely $|(d_Bu)_f|^2$. This follows by differentiating half the squared chord of the product. For a mixed face straddling the wrap the opposite spatial increment is conjugated by $h$ in the time-first orientation. For the actual face use $\delta_f=\sum_{e\in f}|V_eB_e^{-1}-1|$. Taylor expansion in these four left deviations gives
$$
 \begin{aligned}
 |\lambda D H_f-(d_Bu)_f\cdot(d_B A)_f|
       &\le C\lambda\|u\|_\infty\delta_f^2,\\
 |D^2 H_f-|(d_Bu)_f|^2|&\le C\|u\|_\infty^2\delta_f .
 \end{aligned}
$$
For the linear term in the first estimate, use the same mixed second variation with one argument $\operatorname{Im}(V_e B_e^{-1})$. The real deviation is quadratic in the chord. All remaining coefficients are bounded by the product rule for four unit factors and their inverses, independently of $h$.

At most $CR^4$ faces occur, so (3)–(4) bound the total first error in second norm and the total second error in first norm by $C R^{10}/\lambda$. This is bounded for $a\le\lambda^{1/64}$. Hence $\|\langle d_B^*d_Bu,A\rangle\|_{L^2}\le C\sqrt{l\log(2l)}$. Replacing $d_B^*d_Bu$ by $b$ costs at most $C\sqrt R/l^2=C\sqrt l$ by (3)–(4), for the spatial components. Time components arise only from cutoff and cost at most $C R^2 l M e^{-c l^2}$ by the second bound of (3) and the cutoff estimate preceding (4)'s proof of the energy bound. The lattice operators on the cover agree with the true patch on the support, including its exterior difference collar.

Sum over three imaginary units. The linear boundary sum approximates the scaled product minus identity in the starting frame at second-norm cost $C l^2 R^4/\lambda$. Indeed after extracting linear terms the remainder is bounded by the square of the sum of edge chords, by telescoping twice, also covering the real deviations. Use (3) and $B=1$ around this spatial boundary. This proves (2).

## 4. Sum over scales

Put $\lambda'=\min(\lambda,n/8)$, $a_0=\lfloor(\lambda')^{1/64}\rfloor$. At bounded $\lambda'$ enlarge absolute constants. Otherwise (2) applies through $a_0$. For rectangles of longer side $r<n/2$ the argument of SEAM50 after (4) gives
$$
        E|1-U_{\rm rect}|^2\le C T(r),\qquad
    T(r)=\frac{r^2}{(\lambda')^2}
          \frac{\log(2\min(r,a_0))}{\min(r,a_0)} .
$$
For $r>a_0$ apply log convexity in both axes starting at the square of side $q=\min(a_0,\text{shorter side})$. The normalized half-trace expectation is at least $\exp[-C\,(\text{area})\log(2q)/(\lambda^2 q)]$. If $q$ is the shorter side, cancel it against the area.

For clarity about the logarithm, use [HAT50 (3)–(6)](hat50.md) with $\lambda'$ and this $T$. Those single-grid estimates only use $T$ as an upper for rectangles of side at most $2B r$ at price $C B^2 T(r)$, and the diameter bound to pass to power $5/2$. Here $B$ is the fixed interpolation dilation of HAT50. The same inequalities hold since $\log(2x)/x$ is decreasing above two and its excursion from one to two is bounded. On dyadic or $B$-power integer scales the values at one and two coincide. In particular $T(B^j r)\le B^{2j} T(r)$ there. Thus the higher moment recursion and the rounding in HAT50 §4 are unchanged. For the second norm the required sum is bounded by
$$
      \sum_{i=0}^k\sqrt{T(B^i)}/B^i
        \le \frac{C}{\lambda'}\left(1+
            (1+\log\lambda')\sqrt{\log(2a_0)/a_0}\right)
        \le C'/\lambda' .
$$
This gives (1). The argument assumes neither convergence of temporal holonomy to identity nor a statement about how often the spatial winding obstruction of SEAM50 occurs.

## 5. The lower bound under the same law

Multiply every positive direction-one link crossing a fixed spatial seam at every time by the center element $-1$. Each face is unchanged. Each straight winding $W$ along direction one has $E\operatorname{Re}W=0$. Its chord from identity is invariant under simultaneous vertex gauges and bounded by the sum of the gauged link chords along the line. By Cauchy and the $n^2$ disjoint lines, $E E_0\ge 2n$.

For a spatial face condition on all links except one of its edges. That link has density proportional to $\exp(r x_0)$ in suitable orthogonal coordinates on the unit three-sphere, with $0\le r\le6\beta$ by the six incident faces. For $i>0$ integrating the spherical divergence of $x_i\nabla x_i$ against the density gives $1=E[(4+r x_0)x_i^2]$. The conditional variance in the three transverse coordinates is at least $3/(4+r)$ by symmetry. Multiplication by the remaining factors and inversion are isometries. Thus the expected squared face chord is at least $3/(4+6\beta)$, by variance about its conditional mean. Sum the deterministic squared-chord inequality over spatial plaquettes in any gauge, using factor four from Cauchy and at most four uses per edge. This supplies $E E_0\ge c n^3/\beta$, completing (1). The two lower bounds concern the cost of the gauge coupling. They need not lower bound the information left after a channel.
