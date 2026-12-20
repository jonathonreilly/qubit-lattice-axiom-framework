# CR113. A late ordinary trace pays for six separate diagonal reflections

20 December 2026 UTC. Same-family working argument on [FA112](activate112.md), [FT112](fourier112.md), [MA53 §1](match53.md) and [MA63 §§2–3](match63.md). Independent verification open. Both heat bounds below are open.

## 1. A late test independent of the early exponent

Use the isotropic pure four-dimensional Wilson SU(2) law of FT112, probability Haar, half trace, dyadic inverse spacing $m$, ordinary periodic side $s=m^{12}$ and $S=s/m$. Let $R$ be the full positive axial transfer divided by its own top, $Z_v=\operatorname{Tr}R^v$, $G_v=\log Z_v$. On the **ordinary** four-cube let $F$ have mean zero, raw second norm at most one, all widths at most $l=wm$ for fixed dyadic integer $w$, and $M=\max(1,\|F\|_\infty)$. For the raw Fourier masses $\mu(q)$ at stride $l$, $J=s/l$, principal angles $q_i\in 2\pi\mathbb Z/J$, we claim
$$
 M^2\theta\le S^{-16},\qquad \theta=Z_{s/4}-1
 \quad\Longrightarrow\quad
 \mu(0)\le O(1/\log S),\qquad
 \mu(q)\le\frac{C_0}{J^4\max_i\sin^2(q_i/2)}\quad(q\ne0).          \tag{1}
$$
The power 16 is sufficient. It has not been optimized. In particular for each axis $i$,
$$
          \lim_{\eta\downarrow0}\limsup_m
                \sum_{|q_i|\le\eta}\mu(q)=0 .                     \tag{2}
$$
Indeed for each fixed label in that strip, summing over the other three coordinates away from their origin costs $O(J^{-1})$ by shells. With those three zero the remaining nonzero labels cost $O(J^{-2})$ in total.

For **uniformly bounded** families a sufficient pair of tests is
$$
 G_B\le S^{\gamma+o(1)},\qquad B/m\sim C\log S,\quad 0\le\gamma<1,
 \qquad \limsup Z_{\lceil s/\log^2 S\rceil}<2 .                  \tag{3}
$$
Indeed for the late length $v$, $\theta\le(Z_v-1)^{s/(4v)}$ by summing powers. Thus (1) applies, independently of $\gamma$. Apply FA112 (4) to the three spatial second differences of the original bounded future mark. Off the strips their joint multiplier has modulus bounded below for fixed $\eta$. On the strips use (2) and domination of reflected by raw norm for the spatially projected mark. Exactly as in FA112 §3, this excludes **all** centered inner weight through each $E<3(1-\gamma)/C$, including zero. The excited outer terms are negligible by $\theta$. Volume-first matching and the buffered completion follow as in FT112 §5. The moving crossing makes the complement nonempty on its separate inputs. This version allows a much later trace than the power tradeoff in FA112. It keeps the bounded-family threshold. Equation (1) by itself also allows rare readings at its stated cost.

## 2. A large transverse angle forces a loss

Translate $F$ into $[0,l]^4$. Use one axis as time, a second as space. Write $U,W$ for the corresponding stride translations, $A$ for time reflection and $D$ for exchange of the axes. Put $n=s/2$. On an auxiliary Wilson torus give these axes periods $n(e_0\pm e_1)$, leaving ordinary period $s$ on the other two. At fixed time the spatial period is exactly $s$. A time circuit of length $n$ translates the row by $n$ in space. Thus the normalized partition is $\operatorname{Tr}(R^n V)$ where $V$ is that row translation. This follows by identifying the two endpoints in the product of the step kernels. The positive ground line is fixed by $V$. For **any** bounded mark $Y$ in a common time slab of width $d\le s/4$, comparison of either law to the ground entry of its slab kernel gives
$$
        |E_{\rm tilt}Y-E_{\rm ord}Y|\le C\|Y\|_\infty\theta.       \tag{4}
$$
Indeed the remaining arc on either torus has length at least $s/4$, so after subtracting the ground projection its trace norm is at most $\theta$, also after the shift. The denominators are $1+O(\theta)$.

The tilted form $d(X,Y)=\langle DX,Y\rangle_{\rm raw,tilt}$ is positive on the half $0<x_0-x_1<n$. Both bounding planes are pointwise fixed modulo the periods. As in MA53, a crossing plaquette splits into two reflected two-link paths with kernel $\exp(\beta u\cdot v)$ on unit quaternions, positive by its power series. Other factors pair or lie on the fixed planes. Integrating the two halves gives positivity. No simultaneous tilting for overlapping pairs is made.

Choose even $N=7\log S+O(1)$, $p_N(z)$ the Taylor polynomial of $(1-z/2)^{-N}$ through degree $20N$, and
$$
     G=U^{2+N/2}W^{-N/2}(1-W/2)^N p_N(U)F .
$$
Both $G$ and $DAG$ lie in the indicated half, since on $G$ both $x_0\pm x_1$ lie strictly between zero and $n$. The sum of absolute filter coefficients is at most $3^N$. In either $d(G,G)$ or $d(AG,AG)$ replacing the polynomial by the full series costs $o(1)$ by raw Cauchy. Indeed the omitted coefficient sum after the numerator is at most $[6(2/3)^{20}]^N$ by evaluating the positive series at $3/2$, and $\|F\|_{\rm raw,tilt}^2\le1+O(M^2\theta)$ by (4). For the full series the two multipliers moved to the same side of the pairing have product of modulus one, by exchanging $U,W$ and using $|1-z/2|=|1-\bar z/2|$ on the unit circle. This is the cancellation of MA53 (4). Only the truncated functions are used for diagonal positivity. Thus
$$
 |\langle AG,G\rangle_{\rm raw,tilt}|^2
      =|d(DAG,G)|^2\le d(AG,AG)d(G,G)\le O(1).
$$
The ordinary reflected norm squared is consequently $O(1)$ by (4), since $9^N M^2\theta=o(1)$.

Use the ground outer term of FT112 (6) at delay zero, with $K_F$ on $[0,l]$. Write $\lambda_b=r_b^l$, and $p_b$ for the transverse stride angle of the inner state relative to the ground. Each coefficient $(K_F)_{b0}$ acquires a multiplier of modulus
$$
    \lambda_b^{2+N/2}|1-e^{ip_b}/2|^N p_N(\lambda_b).
$$
For $\lambda_b\ge3/4$ and $|p_b|\ge\pi/2$ this is at least $c(3/2)^N$, since $\sqrt{3/4}\sqrt{5/4}/(1-3/8)>3/2$ and the same polynomial tail is negligible. Nonnegativity of the ordinary sum gives
$$
      Z_s^{-1}\sum_{\lambda_b\ge3/4,\ |p_b|\ge\pi/2}
                         |(K_F)_{b0}|^2=O(S^{-5}).                \tag{5}
$$
The auxiliary torus may be chosen afresh for each pair. All six estimates concern the same original law.

## 3. The finite angular calculation

Split $F$ into its sixteen parities under the four box-midplane reflections. Each piece still obeys the norm bounds and centering. Cauchy adds at most a fixed factor when recombining. For one piece take transfer axis $i$ with parity $\epsilon=\pm1$. Project onto any set of transverse stride labels to obtain $Y$ and put $b=\|Y\|_{\rm raw}^2$. Its kernel in real row coordinates satisfies $K_Y^t=\epsilon K_Y$, including for complex projections. Its sup norm is at most $J^3 M$. Let $\nu$ assign weight $|(K_Y)_{j0}|^2/Z_s$ to $\lambda_j=r_j^l$ for $j\ne0$. Its mass is at most $b$ by reflected Cauchy. Then at every stride angle $q$ in axis $i$,
$$
 J\|\Pi_{i,q}Y\|_{\rm raw}^2=f(q)+O(S^{-8}),\qquad
 f(q)=b+2\epsilon\int\frac{\cos q-\lambda}{1-2\lambda\cos q+\lambda^2}\,d\nu.
                                                                    \tag{6}
$$
Indeed the correlation at $1\le k<J$ has single-ground terms $\epsilon\int(\lambda^{k-1}+\lambda^{J-k-1})d\nu$ by transposition in the trace. The two-excited terms cost at most $J^6 M^2\theta$ by the longer arc. Centering bounds the ground-ground entry by $J^3 M\theta$ before squaring. Summing the two geometric series at the grid angles costs an extension error $O(\theta/(1-r_1^l))$ since $(r_1^l)^{J-1}\le\theta$. Here $(1-r_1^l)^{-1}=O(J/\log S)$ follows from $r_1^{s/4}\le\theta$. This proves (6) and the claimed origin estimate by taking no transverse restriction and $q=0$.

With any one transverse angle restricted to $I=[\pi/2,2\pi/3]$, (5) gives $f(q)\le9b+O(S^{-4})$ uniformly. Indeed projecting only removes terms from the joint ground-outer measure, and the integrand has magnitude at most $(1-\lambda)^{-1}$. Keep a single coordinate restricted to $I$ and apply this estimate successively in the other three axes, deleting one exact label restriction at a time. Thus the mass of $I$ with any prescribed triple is $O(J^{-3})$.

Finally in (6) with this triple fixed and the remaining coordinate free, for $q\ne0$ and $u\in I$ one has
$$
      f(q)\le C\,[f(u)+O(S^{-8})]/\sin^2(q/2).
$$
For negative parity $f(u)\ge b$ and $f(q)\le3b$. For positive parity subtract $f(\pi)\ge-O(S^{-8})$ and use the nonnegative residual integrand
$2(1-\lambda)(1+\cos q)/[(1+\lambda)(1-2\lambda\cos q+\lambda^2)]$
as in MA63 (5). The denominator factor $1-2\lambda\cos q+\lambda^2$ is at least $(1+\lambda)^2\sin^2(q/2)$. Average over the order $J$ labels in $I$ and take the largest coordinate. This proves (1).

## 4. Checks and scope

A near-static isolated sign of energy $S^{-2}$ costs little at $B$ but violates (3) at the late duration. Evolving the half-period with an ordinary endpoint identification would move points on the opposite diagonal plane and lose the positivity argument. The finite controls in [critic113.py](critic113.py) and [output](CRITIC113.txt) test this geometry, the filter and both cyclic arcs.

The branch inputs at 86505186a7 include the infinite-volume filters in MA53 and MA63. A default-branch search for shifted boundary Wilson tilted returned no hits. The open mass-gap PR search included #10134, #10133 and #10114. Compare Leonardo Giusti and Harvey B. Meyer, [arXiv:1011.2727, §II (4)–(6)](https://arxiv.org/pdf/1011.2727#page=2), on the trace with a translation and shifted boundary conditions. No external heat estimate, empirical scale or claim about an interacting continuum construction enters.

## 5. Bounded readings need only convergence of the late trace

Here is a stronger version for uniformly bounded marks. Replace (1)'s hypothesis by
$$
                          Z_{s/4}\longrightarrow1 .                 \tag{7}
$$
Then (2) still holds. In particular combine this with [MC113 (1),(7)](match113.md) at the **same** coupling and side. The conclusion on the original bounded buffered completion is a simple vacuum and edge at least $(3-\gamma)/C$, including $\gamma=1$ when $G_B=o(S/\log S)$. Indeed MC113 (7) removes each closed inner band strictly below that edge for a single spatial difference of fixed physical step $w$. Use (2) in that spatial coordinate to invert the multiplier off the strip and discard the rest at zero delay. The outer terms and volume comparison use (7) as in FT112 §5. This concerns the entire unselected limit and does not require the phase assumptions of MC113 §5. Neither of the required heat estimates follows here.

**All scales in one comparison.** Work on one parity piece as in §3. Put $g=J(1-r_1^l)\to\infty$ by (7). Use all dyadic $L$ from 1 through $L_*=$ the largest dyadic integer at most $J/\sqrt g$. Thus $L_*/J\to0$. Fix a coordinate $j$, write $W$ for its original stride shift, and set
$$
        F_L=L^{-1}\sum_{v=0}^{L-1} W^v F,\qquad
        Y_L=(1-W^L)F_L .
$$
On either torus the sum of squared raw norms of $Y_L$ is bounded. More strongly, on **each configuration** the sum over $L$ of the full translation averages of $|Y_L|^2$ is bounded by $C M^2$. Indeed $F_{2L}=(1+W^L)F_L/2$, so for the translation average $\mathcal A$ the parallelogram identity gives $\mathcal A|Y_L|^2=4(\mathcal A|F_L|^2-\mathcal A|F_{2L}|^2)$ and the dyadic sum telescopes. The same pointwise assertion holds with a fixed number of translates, linear combinations with bounded coefficient sums, or reflections of these marks, allowing translations to depend on $L$. Cauchy gives the corresponding first-norm bound for a sum of pair products.

For clarity, consider any such sum of products with supports in a common slab of width $o(s)$ centered near zero. Average the **whole sum** over translations in the remaining three axes and over a time interval of length $s/8$ about zero. Its sup norm is bounded by a constant times the full-orbit bound by inclusion and the ratio of volumes. It still fits within width $s/4$. Thus (4) costs $O(\theta)$ for the sum, with constants depending on the fixed filters. The same argument compares its ordinary expectation to the infinite-time ground expectation on this fixed spatial cube. The latter is the ground entry of the marked slab, unchanged by translations by the fixed ground line and padding. No rate times the number of scales is lost.

**High-coordinate bound for the sum.** Form the finite positive measure $\rho_m$ obtained by summing the raw four-angle laws of $Y_L$, using stride $Ll$ on each summand. Take any weak limit $\rho$. For every closed interval of angles $I'\subset\{|p_j|>0\}$,
$$
        \rho\{p_j\in I',\ |p_k|\le\eta\ (k\ne j)\}
                            \le C_{I'}\eta^3 .                      \tag{8}
$$
To see this, take any $i\ne j$ as transfer axis. In that coordinate center the original slab in $[0,Ll]$ by an integer shift, preserving parity about its new midpoint. This does not alter the raw law. Use the positive measure $\nu_m$ given by the sum of the ground-outer weights $|(K_{Y_L})_{b0}|^2$ at $\lambda=r_b^{Ll}$ and the three transverse stride labels of $b$ relative to the ground, including $b=0$. The total is bounded by $Z_s\sum_L\|Y_L\|_{\rm raw}^2$. The transverse marginal in any weak limit $\nu$ is dominated by that of $\rho$, by applying the same reflected bound to all trigonometric polynomials of the transverse translations.

On $p_j\in I'$, $\nu$ is supported on $\lambda\le\lambda_*<1$ for a constant depending only on the interval. Repeat §2 at each stride $Ll$ with $Y_L$, using initial padding $3+N/2$ since the $j$ width is now $2Ll$. For every fixed even $N$ the supports fit as $L_*/J\to0$. Sum the tilted Cauchy bounds over $L$. The two diagonal sums are bounded by $C\sum_L\|Y_L\|_{\rm raw,tilt}^2$ uniformly in $N$ by the same polynomial tail and unitary cancellation, so their geometric mean is bounded too. Compare the sum of reflected products to the ordinary law by the preceding averaged comparison, at cost $O_N(\theta)$. Keeping the positive ground terms and passing first to the weak limit bounds
$$
     \int \lambda^{6+N}|1-e^{ip_j}/2|^{2N}p_N(\lambda)^2\,d\nu\le C
$$
uniformly in $N$. The amplification ratio of §2 exceeds one uniformly near $\lambda=1$ on $I'$. Sending $N$ to infinity proves the support claim.

For every fixed integer $k\ge1$ the $k$th Fourier coefficient in axis $i$ of $\rho$, viewed as a measure of transverse labels, is
$\epsilon_i\int\lambda^{k-1}\,d\nu$.
Indeed test with transverse trigonometric polynomials. Compare the sum of pair products to the stationary ground expression at cost $O_k(\theta)$ as above and use the midpoint parity in that expression. The negative coefficients obey the same bound by conjugation. Consequently on $p_j\in I'$ the conditional laws in coordinate $i$ have densities bounded by $1+2/(1-\lambda_*)$ against probability Haar, by the summable geometric bound. Apply this for each of the three axes, retaining the restriction in $j$ throughout, to obtain (8). The same proof for the single scale $L=1$ with $F$ in place of $Y_1$ shows that every weak limit of the original raw law assigns zero mass to any coordinate hyperplane away from the common origin. Use intervals bounded away from zero in any other coordinate and a countable cover.

**No concentration at the common origin.** For $F_L$ in coordinate $j$ use the exact finite analogue of the comparison after (6), with stride $Ll$, for every fixed restriction on the other three labels. At each nonzero angle $q$ and $u\in I$ it bounds the mass at $q$ by $C/\sin^2(q/2)$ times the mass at $u$, with **zero additive error**. Indeed $F_L$ has midpoint parity in its width $Ll$. Pair the two orientations of every pair of energies in its raw trace. Writing $D=J/L$, the nonconstant-lag contribution is a nonnegative coefficient times the parity sign times
$$
        x^{k-1}+x^{D-k-1},\qquad 1\le k<D ,
$$
where $x$ is the ratio of the smaller stride eigenvalue to the larger, after taking out the larger to power $D-2$. Halve the coefficient on a repeated index. At $x=1$ this gives a constant Fourier contribution off zero. For $x<1$ its Fourier sum there is
$$
  2(1-x^D)\frac{\cos q-x}{1-2x\cos q+x^2}-2x^{D-1}.
$$
For positive parity subtract the nonnegative mass at $\pi$ as before. For negative parity the mass at $u$ dominates the lag-zero contribution and the maximum is at $\pi$. Moreover the absolute sum of the coefficients is bounded by the lag-zero raw norm squared by the endpoint Cauchy estimate at $k=1$, and the magnitude of each Fourier sum at $\pi$ is at most four. This gives the negative parity comparison with constant five for all $x$. Zero eigenvalues follow by continuity.

Fix $0<\eta<1/8$. In the original angles consider the shell $\eta/(2L)<\max|q_i|\le\eta/L$ where $j$ is a largest coordinate. The averaging multiplier for $F_L$ has modulus at least $1/2$ there. At stride $Ll$ these labels satisfy $\eta/2<|p_j|\le\eta$ and all others are at most $\eta$. Apply the exact comparison and average over the order $D$ labels in $I$. The target interval has at most $C\eta D$ labels eventually, uniformly since $D\ge\sqrt g$. In $I$ the difference from $F_L$ to $Y_L$ costs only a constant to invert. Hence the shell mass is at most $C/\eta$ times the mass of $Y_L$ in the set in (8) with $I'=I$. Sum over $L$, use weak upper semicontinuity on that closed set and (8), then sum over the four choices of $j$. The limiting upper is $O(\eta^2)$.

The remaining cube of radius $\eta/(2L_*)$ costs $o(1)$. Average $L_*$ successive original strides in one direction. The squared raw norm is $O(1/[L_*(1-r_1^l)]+M^2\theta)$ by the ground comparison on this $o(s)$ slab and geometric summation of the stationary correlations. Its ground mean is $O(M\theta)$ by centering and (4)'s ground comparison. The averaging multiplier on that cube is bounded below. This finishes the origin estimate. Every weak limit therefore gives zero mass to each full coordinate hyperplane, which proves (2) by compactness.

The pointwise dyadic summation is essential in this version. A separate $O(\theta)$ variation estimate at each stride would require extra decay. The checks above concern finite algebra only. No thermal bound at the moving Wilson calibration has been established.
