# IP266. A critical stationary discrepancy forces the isotropic massless Green function

29 December 2026 UTC. Working deduction on [VG264 §§1–3](vacuum264.md), [MT200 §§1–4](match200.md) and [IR265 §§1–2](infrared265.md). Same family. [Finite controls](pole266.py). No empirical input or independent verification.

Use the stationary isotropic pure Wilson SU(2) Gibbs laws of VG264 at a common coupling for each comparison, probability Haar and cost $\beta(1-\operatorname{Tr} U_p/2)$ once per positive face. Finite transfers use both spatial half weights, integrated temporal links and their own Perron divisors. In the stationary reflected space $R[1]=[1]$ and $E=-m\log R$ in physical units. For the application take $\ell\asymp m$ dyadic, $J=n/\ell\to\infty$, and assume either $\operatorname{Tr}R_n^{9n/32}\le K<2$ or $\operatorname{Tr}R_n^{n/2}\le K<8/7^{7/8}$ as in VG264. The two-point argument through §2 uses only the geometry there and needs no heat estimate.

## 1. A uniform representation on the grid of boxes

Let $g$ be a centered real gauge-invariant scalar in an even $\ell$-cube, raw second norm at most one. Scalar means invariant under the signed coordinate permutations about its center. Sample its translates at stride $\ell$ in each axis. Subtract the invariant pairing $v=\|\Pi g\|_2^2$, giving
$$
 C(z)=E[g\,\tau_{\ell z}g]-v
 =\int e^{iq\cdot z} F(t)\frac{d^4q}{(2\pi)^4},
 \qquad t_i=4\sin^2(q_i/2),\quad -\pi\le q_i\le\pi .
$$
There is a density because the raw measure off the origin is absolutely continuous by MT200 (4), and this property survives the stride map. Hypercubic symmetry lets us use $t$ and permute its coordinates. The uniform estimate below avoids summing a pointwise upper over all preimages.

Fix one normal coordinate $u=t_i$ and denote the other three squared frequencies by $p$. For $u+\max p>0$ a continuous representative satisfies
$$
 F(u,p)=F(4,p)+(4-u)\int_{[0,1]}
       \frac{d\alpha_p(x)}{(1-x)^2+xu},\qquad
 0\le F(4,p)\le C,\quad \alpha_p\ge0,\quad \|\alpha_p\|\le C,
 \quad (1-x)^2\ge x\max p\text{ on its support}.                 \tag{1}
$$
Indeed in this axis the lag $h\ge1$ coefficient, as a measure on transverse angles, is the integral of $x^{h-1}$ against the joint reflected measure of $x=R^\ell$ and the three stride translations on $Vg$, with its zero-energy part removed. The two cubes face across $(h-1)\ell$ steps, including zero steps at $h=1$. The invariant part agrees exactly in both spaces by VG264 §2. This positive measure projects to at most the raw transverse marginal after the same subtraction, by raw contraction for any tangential translation polynomial. The support constraint follows from $|\sin(\ell\theta/2)|\le\ell|\sin(\theta/2)|$ and $\sinh(\ell b)\ge\ell\sinh b$ for $b\ge0$, using the single-step cone of VG264 §2.

Disintegrating against the raw transverse marginal thus gives a measure of mass at most one. Its geometric Fourier series, with constant coefficient one, has bounded density on any fixed strip $u\ge\delta>0$, by Abel summation. If a transverse coordinate is at least $\delta$, the support constraint gives $x\le1-c_\delta$ and the bound holds on the whole normal circle. On a fixed strip keep its coordinate while integrating out the other three successively using these conditional bounds, then bound the remaining marginal on the strip as in MT200 §2. This gives $F\le C_\delta$ uniformly there.

Now disintegrate the reflected measure against transverse probability Haar instead, writing $d\rho_p(x)$ for the resulting finite measure including the marginal density. For almost every transverse angle the nonconstant series integrates
$2(\cos q_i-x)/(1-2x\cos q_i+x^2)$. Subtract its value at $q_i=\pi$ to obtain (1) with $d\alpha_p=(1-x)d\rho_p/(1+x)$. The strip bound at $u=2,4$ applies by continuity along this line. At $u=2$ the denominator is $1+x^2$, so the mass is uniformly bounded.

With $d=\max_i t_i>0$ the denominator in (1) is at least $c d$, splitting at $x=1/2$. Consequently
$$
            0\le F\le C/d,\qquad |\partial_i^k F|\le C_k/d^{k+1}
                     \quad(k\ge1).                                  \tag{2}
$$
Initially these are line estimates. The uniform first derivative bounds in all coordinates on any box away from zero give a locally Lipschitz representative there, for example by mollifying on smaller boxes and taking a uniform limit, then extending to the closed faces. The squared-angle coordinates have the same null sets as Lebesgue measure in the interior. Approximation by good lines and weak compactness of the $\alpha_p$ give (1) on **every** line, hence (2) there as well. Any sequence admits a locally uniform subsequential limit off zero satisfying (1)–(2) by the same reasoning, also giving convergence of all fixed coefficients by integrability. Below, $F,C$ denote any such limit or a single law with its invariant term subtracted.

## 2. Rigidity of the infrared limit

There exists $A\ge0$ such that, locally uniformly on the nonnegative quadrant off its vertex,
$$
       \lim_{r\downarrow0} rF(rt)=\frac{A}{\sum_i t_i}.
                                                                    \tag{3}
$$
In particular the residue is independent of direction. From (1) and dominated convergence on the axis, $A=\lim_{r\downarrow0}rF(r,0,0,0)=4\alpha_0(\{1\})$. This is an atom of the **extended line representation**. It need not be an atom of the original joint spectral measure.

Take any locally uniform limit $G$ of $rF(rt)$ along $r\downarrow0$ by (2). In each variable
$$
 G(u,p)=\int_{[\max p,\infty)}\frac{d\gamma_p(s)}{u+s},
 \qquad \gamma_p\ge0,\quad \|\gamma_p\|\le C .                       \tag{4}
$$
The part $x<1/2$ of (1) disappears. Push $4d\alpha_{rp}/x$ on the rest by $s=(1-x)^2/(rx)$ and extract on $[0,\infty]$ for each fixed $p$. Escaping mass gives zero. The prefactor $1-ru/4$ tends to one. This yields (4) off the vertex with the displayed support. In particular $G$ is separately decreasing. If $A=0$ its axial values force $G=0$.

For $A>0$, $G(T,p)=A/T+O_p(T^{-2})$ as $T\to\infty$ by (2) in the transverse variables. Thus each $\gamma_p$ has mass exactly $A$. On every two-coordinate face $(u+v)G(u,v,0,0)$ is nondecreasing in $u$ by (4), since $s\ge v$. At zero and infinity it is $A$ for $v>0$, so it is constant. On the entire quadrant
$$
                    I(t)=\frac1{G(t)}-\frac{\sum_i t_i}A
$$
is separately nondecreasing, since $G^2\le A(-\partial_i G)$ by Cauchy. Thus $I\ge0$ by comparison with an axis.

For fixed $p$ we have $G(T,p)=A/(T+\sum p_i)+o_p(T^{-2})$. To check the error let $H$ be the difference from that rational function and interpolate successively in the three transverse variables between $0$ and $b=\sqrt T$. At each fixed $p_i$ the interpolation error is $O_p(b/T^3)$ by the separate second derivative bound from (4), uniformly in the other transverse variables. Corners with at most one nonzero transverse coordinate have $H=0$ by the two-coordinate equality. All other corners have total interpolation weight $O_p(b^{-2})$ and $|H|\le Cb/T^2$ by the first derivative bound from the axis. Both errors are $O_p(T^{-5/2})$. Hence $I(T,p)\to0$, proving $I=0$ by monotonicity. All limits agree, which proves (3). No continuous rotation group was assumed.

The resulting large-distance coefficients obey
$$
        C(z)=\frac{A}{4\pi^2 |z|_2^2}+o(|z|_2^{-2}).                 \tag{5}
$$
Indeed take $L=|z|_2\to\infty$ along a converging direction. For $|q|=O(B/L)$ use a smooth radial cutoff and rescale by $L$, applying (2)–(3) and dominated convergence. On dyadic shells of radius $s\ge B/L$ the third derivative in a maximizing coordinate of $z$ of the cut-off density is bounded by $C s^{-5}$ by (2) and the sine change of variables. Three integrations by parts cost $C L^{-3}/s$ per shell, including a periodic outer piece. Thus the discarded part after multiplication by $L^2$ costs $O(1/B)$. The same tail bound holds for the limiting multiplier $A/|k|_2^2$ with a Gaussian regulator, uniformly as the regulator disappears. Its inverse transform at a unit vector is $A\int_0^\infty(4\pi h)^{-2}e^{-1/(4h)}dh=A/(4\pi^2)$ by the heat integral. Send $B$ to infinity.

## 3. What a critical discrepancy now costs

Use the compact premise above. For any centered real gauge-invariant raw unit $f$ as in IR265 let $g=Sf$ be its scalar average. Take a subsequence with $J^2\|\Pi f\|^2\to a$, a density limit as above and a limiting reflected measure $\sigma_*$ of $y=-\ell\log R$ on $Vg$. Then
$$
        a\le C_K A,\qquad
        \lim_{q\downarrow0}\frac{\sigma_*([0,q])}{q^2}
                         =\frac{A}{8\pi^2}.                          \tag{6}
$$
For the first assertion average $g$ over $L^4$ consecutive stride locations. Its invariant part is $\Pi f$ by VG264 §2. Applying VG264 (2) in a dyadic box of side at most $2L\ell$ and taking the cutoff limit at **fixed** $L$ gives
$$
         a\le4 A_K L^2 L^{-8}\sum_{i,j\in\{0,\ldots,L-1\}^4} C(i-j).
$$
Here the static term disappeared since $v=O_K(J^{-2})$. Now apply (5) and count $O(k^3)$ points at maximum distance $k$, then send $L\to\infty$.

For $h\ge2$ the limiting Laplace transform at $h-1$ is $C(h e_1)$ by the lag formula and $v\to0$. By monotonicity and (5) it is $(A/(4\pi^2)+o(1))/t^2$ at real $t\to\infty$. Put $d\eta_t(s)=t^2 e^{-s}d\sigma_*(s/t)$ in pushforward notation, omitting infinity. Its integrals against $e^{-js}$ tend to $A/[4\pi^2(1+j)^2]$ for each integer $j\ge0$. Polynomial approximation in $e^{-s}$ gives weak convergence on $[0,\infty]$ to $A s e^{-s}ds/(4\pi^2)$. Test with $e^s1_{[0,1]}$, whose only discontinuity has zero limiting mass. This proves (6).

For an event $D$ of mixture mass $p\gtrsim J^{-2}$ with a relative discrepancy bounded below between two stationary choices, [IR265 (4)](infrared265.md) applied to $(1_D-p)/\sqrt p$ forces $a>0$ after extraction. Thus the full isotropic coefficient in (5) and the exact positive spectral ratio in (6) are necessary, even for a rare scalar outside [IS265](stationary265.md). This improves a two-sided power bound. It identifies neither Gaussian higher correlations nor a massless particle at any fixed momentum.

## 4. Comparisons and decision

The shifted massless Gaussian of [VG264 §5](vacuum264.md) passes this two-point test after removing its constant sign. A positive mass gives zero residue. A frozen unseen label only changes the subtracted atom, which is why (3) alone cannot prove simplicity. An equal mixture of anisotropic multipliers $1/(t_1+2t_2)$ and $1/(2t_1+t_2)$ on a face is symmetric and separately Stieltjes but has a pole at $s=t_2/2$ in the first variable. Its axial and diagonal residues differ. The cone is essential.

Compared Michael Aizenman and Hugo Duminil-Copin, [Propositions 5.3–5.4, (5.17)–(5.18)](https://arxiv.org/pdf/1912.07973#page=26) and [Appendix (A.29)–(A.31)](https://arxiv.org/pdf/1912.07973#page=53). For their subcritical spin comparison the infinite-time limit selects the top transfer eigenvalue before the transverse limit. Here the overlapping zero lag of a thick reading is separated by subtraction at $\pi$, with the Wilson cone retained for every line. Compare Alan Sokal, [Theorem 2, proof (11)–(13)](https://arxiv.org/pdf/0902.0065#page=4), differentiating a generalized Stieltjes representation into moments. Only direct differentiation of (4) is needed. Default code and open-PR searches on Wilson Stieltjes covariance and angular isotropy found no matching argument. Wilson massless scalar pole returned two broad PRs on chirality and campaign recovery. No priority claim.

## 5. Positive occupations at the critical probability

In fact on the compact premise the preceding massless alternative is impossible for normalized rare **events with a discrepancy**. For any two stationary Wilson Gibbs laws at the same cutoff couplings, and any gauge-invariant event $D$ in the $\ell$-box, put $\nu=(\nu_1+\nu_2)/2$, $p=\nu(D)$. We claim
$$
     p\gtrsim J^{-2}\quad\Longrightarrow\quad
     |\nu_1(D)-\nu_2(D)|=o(p).                                      \tag{7}
$$
The event and both laws may vary. No fixed-rank measurement or smoothing premise is used. The proof exploits positivity before taking a rare limit. Higher moments and a Gaussian field law are unnecessary.

Suppose the absolute difference is at least $c p$ along a subsequence. By VG264 (4) and Cauchy it is at most $C_K\sqrt p/J$, so $p\asymp J^{-2}$. Put $b=S1_D$. Its two means are those of $1_D$ by the stationary symmetries. Use (5)–(6) on $g=(b-p)/\sqrt p$ after extraction, with $A>0$. Denote the cutoff coefficients by $C_m$ and their limit by $C$. Choose integers $L\to\infty$ so slowly that $L/J\to0$ and $\sup_{|z|\le L^2}|C_m(z)-C(z)|\le L^{-4}$. In the following $Q_m$ is a finite measure of diverging total mass. Write
$$
     \Phi_m=L^{-2}\sum_{z\in\mathbb Z^4}(\tau_{\ell z} b)\,\delta_{z/L},
     \qquad Q_m=(p L^2)^{-1}\nu .
$$
Use $Q_m$ also for the image on nonnegative locally finite Radon measures. For real smooth compactly supported tests $f,h$, put $G(x)=1/(4\pi^2 |x|^2)$. Then
$$
  \int\Phi_m(f)\,dQ_m\to\int f,\qquad
  \int\Phi_m(f)\Phi_m(h)\,dQ_m\to A\iint f(x)G(x-y)h(y)\,dx\,dy.    \tag{8}
$$
The second expression before the limit is $L^{-6}\sum_{z,w} f(z/L)h(w/L)[C_m(z-w)+v+p]$. The last two terms cost $O(L^2/J^2)$. The diagonal region $|z-w|\le\epsilon L$ costs $O(\epsilon^2+L^{-2})$ from (5), and the rest is a Riemann sum. Both limits permit uniformly convergent tests in a common compact by positive domination.

There is a subsequential nonzero translation-invariant measure $Q$ on nonzero positive Radon measures $\Phi$, with convergence on bounded continuous cylinder functions vanishing near the zero field. Here are the details. Choose a sequence of smooth $0\le f_j\le1$ equal to one on the balls of radius $j$ and supported within radius $j+1$. Set $w(\Phi)=\sum_{j\ge1}2^{-j}\min(1,\Phi(f_j))$. The finite measures $w Q_m$ have uniformly bounded masses by the first-moment sums, which cost $O((1+j)^4)$ for $f_j$. They are tight for the vague topology by the same bounds and Markov, choosing simultaneous local mass bounds with summable exceptional probabilities. Extract a weak limit and divide by $w$ off zero. A bounded continuous cylinder vanishing when all its arguments are small divides by $w$ to a bounded continuous function taken zero at zero. Translation invariance passes first on Lipschitz cylinders of this kind by rounding the translation to $L^{-1}\mathbb Z^4$, with error vanishing by the local first moments. These determine $Q$ by localization away from zero. The first moments, second moments of individual real tests, and mixed second moments of nonnegative tests are bounded above by the respective limits (8) by positive truncation. In particular for products of a bounded continuous cylinder vanishing near zero and a single linear test there is convergence of the integral by the uniform second moment bound.

For a fixed $f\ge0$ with $\int f>0$, the contrast $d_m=d(\nu_1-\nu_2)/d\nu$ on a containing dyadic box of side $O_f(L\ell)$ satisfies $|d_m|\le2$ and $\int d_m^2\,dQ_m\le C_f$ by VG264 (4), since $pJ^2$ is bounded below. Yet $|\int d_m\Phi_m(f)\,dQ_m|\ge c\int f/2$ eventually. On $\Phi_m(f)<\epsilon$ the contribution costs $O(\sqrt\epsilon)$ by Cauchy and (8), and on $\Phi_m(f)>N$ it costs $O(1/N)$. Thus a continuous cutoff on a fixed compact subinterval of $(0,\infty)$ has positive limiting integral. This gives $Q\ne0$.

## 6. A local operator forced by reflection

Fix a closed bounded coordinate box $D_0$ with nonempty interior. Let $B=\min(1,(\Phi(k)-\epsilon)_+)$ for a nonnegative smooth test $k$ supported in $D_0$ and $\epsilon>0$. For real smooth compact tests $h,g$,
$$
        \int B\,\Phi(-\Delta h)\Phi(g)\,dQ=0                        \tag{9}
$$
whenever the support of $h$ is separated from the union of $D_0$ and the support of $g$ by a coordinate plane with a positive gap. To prove it, first clip $\Phi_m(g)$ at a fixed height. Apply reflection Cauchy on $Q_m$ across a grid plane in the gap, reflecting $\Phi_m(-\Delta h)$ against itself in the first factor. The scalar block is fixed under reflection through its center. Use integer grid planes approaching a fixed separating plane, with all blocks strictly separated for large $L$. The other factor is uniformly bounded by the raw second moment in (8). The first tends to zero by (8) because $G*(-\Delta h)=h$ and the two supports are disjoint. Pass the clipped product to $Q$ as in §5, then unclip under $Q$ by second moments.

Let $O$ be any of the sixteen exterior orthants of $D_0$, requiring a strict displacement beyond its interval in **each** coordinate. Reverse axes so $O$ is the upper orthant. Define $U$ on compact smooth tests in $O$ by
$$
       \int (Uh)g\,dx=\int B\,\Phi(-\Delta h)\Phi(g)\,dQ
            \quad(g\in C_c^\infty(\mathbb R^4)).
$$
By Cauchy and (8) for individual squares, $\|Uh\|_{\dot H^1}\le A\|h\|_{\dot H^1}$, using the gradient norm and the dual norm $\|g\|_{\dot H^{-1}}^2=\int g(G*g)$. Thus $Uh$ is represented in $L^4$ by the four-dimensional Sobolev inequality.

If $h$ is supported in a closed rectangular box $P\subset O$, then so is $Uh$. Indeed (9) gives zero in each half-space below a lower face of $P$. In each half-space above an upper face, $-\Delta Uh=0$ by interchanging the two Laplacian tests, using (9) for the upper one against $-\Delta h$ and $B$. Thus $Uh$ is harmonic on the connected complement of $P$ and zero on an open subset, proving the assertion by harmonic continuation.

Consequently $Uh=c(x)h$ in $O$ for a locally $L^4$ coefficient. To see this without a regularity assumption on $U$, the box property and a partition of unity give locality whenever two tests coincide on an open set. Locally take $c=U\chi$ for a test $\chi$ equal to one there. At common Lebesgue points of $Uh$ and $c$, localize $h-h(x)$ with a cutoff equal to one on a ball of radius $r$ about $x$, supported on twice the ball with gradient $O(1/r)$. Its gradient norm is $O_h(r^2)$, so the mean absolute value of $Uh-h(x)c$ there is $O_h(r)$ by the $L^4$ bound. This proves the representation. Symmetry gives $\int c(h\Delta g-g\Delta h)=0$ for tests in $O$. Taking $h$ first one, then each coordinate function near the support of $g$, gives $\Delta c=0$ and $\partial_i c=0$ there. Hence $c$ is constant.

In fact this constant is zero. Translate a fixed nonzero $h$ deeper into the orthant by multiples of $(1,1,1,1)$, writing $h_a$ for the result. Then
$$
       c\int |\nabla h|^2=\int B\,\Phi(-\Delta h_a)^2\,dQ\to0.
$$
Indeed for a nonnegative smooth majorant $f\ge|\Delta h|$, $\int B\Phi(f_a)\,dQ\to0$ by $B\le\Phi(k)$ and the nonnegative pair bound in (8). The part of the square with $\Phi(f_a)\le N$ thus vanishes at fixed $N$. The rest is uniformly small as $N\to\infty$ by translation invariance of $Q$ and integrability of $\Phi(f)^2$. Thus for $Q$-almost every field with $B>0$, $\Phi$ is harmonic in $O$, by a countable dense family of tests.

Use countably many rational boxes and thresholds with tests positive on their interiors. Almost surely each coordinate projection of the field restricted to any bounded box has no atoms. Indeed the mean pair measure is dominated by $A G(x-y)dx\,dy$ by the nonnegative pair bound of §5, first on product tests then on rectangles and their generated measure. Pairs agreeing in any specified coordinate therefore have zero mass. For every nonzero such field and **every** point $x$, there is then an occupied rational box strictly separated from $x$ in each coordinate. The orthants just treated cover the whole space, so the field is globally harmonic. A nonnegative harmonic function on all of $\mathbb R^4$ is constant. The pair bound on two fixed nonnegative unit-integral tests translated apart forces the integral of the squared constant to vanish. This contradicts $Q\ne0$, proving (7).

## 7. Consequence and limits

For any common gauge-invariant reading of supremum $O(J)$ and raw second norm bounded in just one law, all fixed translated and reflected Grams transfer between the two laws. Both norms are bounded by VG264 (4). For its squared modulus integrate the probabilities of level events. Those with mixture mass below $\epsilon J^{-2}$ cost $O(\epsilon)$ in total difference. All others have uniformly vanishing relative discrepancy by (7) at fixed $\epsilon$, by sequence selection. Send $\epsilon$ to zero and polarize on any fixed enlarged physical box. This covers the amplitude endpoint for the whole algebra. It does not give the stronger little-oh invariant variance for all signed units.

**Decision.** Probe still smaller probabilities or an actual Wilson compact upper on the intended trajectory. The proof permits loss of second moments in (8) and uses only upper bounds after extraction. An additive static sign violates the compact comparison. An ordinary shifted massless field can have positive residue without the critical rare discrepancy. The compact Wilson input, total interacting match, unconditional unselected simplicity and the physical edge remain open.
