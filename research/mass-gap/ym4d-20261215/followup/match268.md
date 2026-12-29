# MV268. No variance escape for a harmonic Wilson scalar

29 December 2026 UTC. Working argument on [CR267 §§1–3,7,9](critic267.md), [IP266 §§1,2,6](pole266.md) and their stated geometric premises. Same model family. [Finite controls](match268.py). No independent or formal verification.

## 1. Statement and inputs

In the full setting of CR267 §1, **$b=A$**. For each fixed real smooth compact test $f$, the squares $X_L(f)^2$ are uniformly integrable along every sequence satisfying (1) there. The grid marks need only the stated raw second norm. Thus the escaped case of [CS267](critic267shell.md) cannot occur under those premises.

Write $X_j$ for the fields of CR267 (1) on such a sequence, $Y_j(h)=X_j(-\Delta h)$, $G=(-\Delta)^{-1}$ in four dimensions. Use $\|h\|_1=\|\nabla h\|_2$ and $\|f\|_{-1}^2=\langle f,Gf\rangle$. Thus
$$
 E X_j(f)^2\longrightarrow A\|f\|_{-1}^2,\qquad
 E Y_j(h)^2\longrightarrow A\|h\|_1^2 .
$$
The Wilson laws are stationary at each cutoff, either jointly ergodic or with the compact premise in [VG264 §§1–3](vacuum264.md), with $L\to\infty$ and $L/J\to0$. The normalization is probability Haar, isotropic pure SU(2) and cost $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face. Keep the raw scalar readings at stride $\ell$, centered, real, gauge invariant, invariant under signed permutations about the cell center and of second norm at most one. We use three consequences on this same law.

* A fixed smooth test moved by a vanishing grid rounding costs $o(1)$ in second norm, by the multiplier bound and invariant estimate of CR267 §§1–2.
* Against any reading of bounded second norm strictly on the other side of a fixed coordinate plane, $Y_j(h)$ has pairing $o(1)$ when $h$ lies strictly on the first side. Use a grid reflection in the gap and reflection Cauchy. The reflected square of $Y_j(h)$ tends to zero by $G(-\Delta h)=h$, the scalar symmetry, rounding and disjoint supports. The other reflected norm is at most its raw norm. The assertion permits the other reading to vary.
* For centered raw readings in two boxes of fixed scaled widths separated along an axis by $r$ much larger than the widths, their absolute pairing is bounded by the product of the second norms times $C(r^{-2}+(L/J)^2)$. This is the single-copy estimate of CR267 §7 from [MT200 (6a)](match200.md) and VG264 (2). Apply reflection Cauchy at half separation after removing the common invariant contribution. This bound concerns all gauge-invariant functions of those boxes.

## 2. Moving past events

Take $0\le B_j\le1$ supported in a common compact subset of $t<0$ in scaled coordinates. No regularity or limit in law is required of these gauge-invariant readings. For $h$ supported in $t>0$ and arbitrary $k$, take a subsequential bilinear limit
$$
                 \int (Uh)k=\lim_j E[B_j Y_j(h) X_j(k)] .                \tag{1}
$$
Extract on countable dense test spaces, then extend by Cauchy using the limiting second norms for differences. This gives convergence for each fixed smooth test pair and $\|Uh\|_1\le A\|h\|_1$ by duality. In particular $Uh$ belongs to $L^4$ by the homogeneous Sobolev inequality. Finite lists of event sequences can share the extraction. We claim
$$
                        Uh=c h\qquad (0\le c\le A).                      \tag{2}
$$
The constant can depend on the event sequence and extraction. One cannot invoke clustering directly on the squares.

First use the slab argument of CR267 §3. If $h$ has time support in $[a,d]\subset(0,\infty)$, $Uh$ vanishes below $a$ by the second bullet, since $B_j X_j(k)$ there has bounded second norm. It is harmonic above $d$ by testing against $-\Delta k$ there with $B_jY_j(h)$ on the opposite side. It is harmonic also outside any spatial rectangle containing the spatial supports of the events and $h$, by the corresponding spatial reflection. The union of these exterior regions and $t<a$ is connected. Harmonic uniqueness confines $Uh$ to the slab.

For smooth compact spatial $f,g$, the map $\alpha\mapsto\int U(\alpha f)(t,x)g(x)\,d^3x$ is local in time and bounded from $H^1$ on compact interior intervals into $H^1$ locally. Locality follows by partitioning the time support. The bound follows by the gradient and fourth norm estimates. Evaluation at any point is therefore a multiple of evaluation of $\alpha$ there, since localizing a smooth function vanishing at the point to radius $r$ costs $O(\sqrt r)$ in $H^1$. Write the output as $c_{fg}(t)\alpha(t)$ with $c_{fg}\in H^1_{\rm loc}$. Symmetry of (1) for two future Laplacian tests gives
$$
 -(c_{fg}\alpha)''+c_{f,-\Delta_x g}\alpha
       =-c_{gf}\alpha''+c_{g,-\Delta_x f}\alpha .
$$
Testing $\alpha$ locally equal to $1,t,t^2$ successively gives $c_{fg}'=0$, $c_{fg}=c_{gf}$ and $c_{f,-\Delta_x g}=c_{g,-\Delta_x f}$.

Consequently $U(\alpha f)=\alpha C f$ for a symmetric spatial operator. Indeed integrate against a time test with pairing one against a fixed nonzero $\alpha$ to represent $C f$ first as a spatial distribution. The bound on $\partial_t U(\alpha f)$ then gives
$$
 \|\alpha'\|_2^2\|Cf\|_2^2
 \le A^2(\|\alpha'\|_2^2\|f\|_2^2+\|\alpha\|_2^2\|\nabla f\|_2^2).
$$
Compress $\alpha$ inside positive time. Thus $C$ extends to spatial $L^2$ with norm at most $A$.

For an open spatial orthant $Q$ strictly above the events in each spatial coordinate, $U$ is multiplication by one constant $c$ on tests in $(0,\infty)\times Q$. Here are the details from IP266 §6 adapted to (1). For $h$ supported in a closed box inside this orthant, $Uh$ vanishes below every lower face by the second bullet. It is harmonic above every upper face by symmetry of the two Laplacian factors in the expectation, putting the upper one opposite both other factors. The box complement is connected, so $Uh$ is supported in that box. Partition of unity now gives locality. Define the multiplier locally by $U$ on a test locally one. At common Lebesgue points localize $h-h(x)$ to radius $2r$ by a cutoff one through $r$. Its gradient norm is $O_h(r^2)$, so the mean absolute error on the radius $r$ ball is $O_h(r)$ by the fourth norm bound. This gives $Uh=c(x)h$. Symmetry on two Laplacian tests gives $\int c(h\Delta k-k\Delta h)=0$. Taking $h$ locally one, then each coordinate near the support of $k$, gives $\Delta c=0$ then $\nabla c=0$.

Thus $C=cI$ on inputs supported in $Q$. By symmetry $(C-cI)f$ vanishes on $Q$ for every input. The commutation identity above extends to $H^2$ pairs by approximation. For $0<t<s$, differentiate
$\langle C e^{t\Delta_x} f,e^{(s-t)\Delta_x}g\rangle$ to obtain zero. Thus $e^{s\Delta_x}(C-cI)f$ vanishes on $Q$ and hence everywhere by analyticity of Gaussian convolution. Send $s$ to zero. This proves (2) by tensor approximation, with the sign and upper bound from (1) at $k=-\Delta h$.

## 3. A comparison between distant readings

Take $V=X_j(f)$ in the strict past, $Y=Y_j(h)$ in the strict future and any $T_j\to\infty$. We prove
$$
                 E[|VY|1_{\{|V|>T_j\}}]\longrightarrow0 .              \tag{3}
$$
The same argument works across any coordinate plane in either orientation. Fix $M>0$ and put $d_j=E[Y^2 1_{\{|V|>T_j,\ |Y|\le M|V|\}}]$. Translate the pair to $N$ locations $iR e_1$, $1\le i\le N$, along a spatial line with large integer spacing $R$. Use exact grid translations, rounding if necessary. Stationarity preserves $d_j$ exactly. Write $D_i=|V_i|1_{\{|V_i|>T_j\}}$ and let $B_{i,j}$ indicate that $|V_i|>T_j$ and $|V_i|$ is strictly largest among all $N$. For each $i$,
$$
              d_j\le E[B_{i,j}Y_i^2]+M^2\sum_{a\ne i} E[D_iD_a].        \tag{4}
$$
Indeed a loss including a tie on this event gives $|V_i|^2\le D_i D_a$ for some $a\ne i$. The limsup of the sum is $O_f(R^{-2})$ independently of $N$ by the third bullet, summing $|i-a|^{-2}$. Each $ED_i=O_f(1/T_j)$ and the second norms are bounded. First send $j\to\infty$ at fixed $N,R$.

Along a subsequence attaining the limsup apply (1)–(2) simultaneously to the $N$ event sequences. Their common past support is compact at these fixed parameters. In each first term one can replace $Y_i^2$ by the **same** $Y^2$ up to $o(1)$, since the limiting gradient norm is translation invariant. Rounding $Y_i$ costs $o(1)$ here by Cauchy. No rounding estimate on the indicators is needed. Average (4) over $i$. Their disjointness gives
$$
              \limsup_j d_j\le A\|h\|_1^2/N+C_f M^2/R^2 .               \tag{5}
$$
Send $N,R$ to infinity at fixed $M$. Cauchy handles the part of (3) with $|Y|\le M|V|$. The rest costs at most $E Y^2/M$. This proves (3).

## 4. No missing covariance

Let $V=X_j(f)$ and $W=X_j(g)$ be separated by a coordinate plane with a positive gap. Their products are uniformly integrable. Indeed take $|VW|>T_j^2$ and fix $K>1$. Where the ratio $|V/W|$ lies outside $[1/K,K]$, $|VW|\le(V^2+W^2)/K$. On the remaining event $D$, both amplitudes exceed $T_j/\sqrt K$.

Choose a compact smooth $h$ with $\|f-(-\Delta h)\|_{-1}<\epsilon$. Such images are dense since $-\Delta$ is an isometry from the homogeneous gradient completion onto its dual by Riesz representation. Split $h=h_1+h_2$ by a smooth partition in the gap, with $h_1$ separated from $f$ and $h_2$ separated from $g$. Then
$$
 E[|VW|1_D]\le
 \|V-Y_j(h)\|_{L^2(\Pr)}\|W\|_{L^2(\Pr)}
 + K E[|VY_j(h_1)|1_{\{|V|>T_j/\sqrt K\}}]
 + E[|WY_j(h_2)|1_{\{|W|>T_j/\sqrt K\}}].
$$
The last two terms vanish by (3) at fixed $h_1,h_2,K$. The first has limsup at most $A\epsilon\|g\|_{-1}$ by raw covariance convergence. Send $\epsilon$ to zero then $K$ to infinity. This holds for every diverging threshold, hence proves the claim.

For nonnegative nonzero separated $f,g$, $\langle f,Gg\rangle>0$. The covariance of any weak limit on these tests now equals $A\langle f,Gg\rangle$. CR267 §§2–3 identify it as $b\langle f,Gg\rangle$, so $b=A$. Apply the same conclusion along every extraction. Each square is uniformly integrable by convergence in law and convergence of its mean to the limiting second moment, using truncation. CR267 §§4–6 then give joint Gaussian convergence with this actual covariance.

## 5. One bounded reading on the same physical subsequence

Use CR267 §9, $\ell/m\to d\in(0,\infty)$, $J\to\infty$. Take the stationary law first at each cutoff. Use inverse spacings $m\to\infty$ on one running. The scalar $g_m$ may be unbounded. At each positive integer $r$ let $g_m^{(r)}$ be its clip to $[-r,r]$ recentered and $h_m^{(r)}=g_m-g_m^{(r)}$. Both have second norm at most one by centering and pointwise contraction before centering. The tail satisfies $E|h_m^{(r)}|\le 2/r$. Take the fixed-grid density extraction of IP266 §§1–2 simultaneously for all these choices, retaining any previously extracted limit for $g_m$. Denote their residues by $A_r,D_r$ respectively and that of $g_m$ by $A$. Then
$$
                              D_r\to0,\qquad A_r\to A.                  \tag{6}
$$

Indeed if $D_r\ge\delta>0$ on a subsequence, take a further locally uniform limit $F_*$ off zero of those tail densities. By IP266 (1), the function $t F(t,0,0,0)/(4-t)$ is nondecreasing on $(0,1]$ with limit $D_r/4$ at zero. Thus the residue of $F_*$ is at least $\delta$. Select cutoffs $m_r\to\infty$ so the actual tail densities converge locally uniformly off zero to $F_*$ and $J_{m_r}\to\infty$. The uniform integrable majorant of IP266 (2) and vanishing invariant weight give convergence of all fixed grid pairings. For the limiting density, IP266 (3) and the smooth Fourier argument of CR267 §1 give harmonic covariance at large $L$. Choose $L_r\to\infty$ sufficiently slowly that $L_r/r,L_r/J_{m_r}\to0$ and the actual covariances have that same harmonic limit. Explicitly approximate on increasing finite lists with $L$ successively fixed at each integer, extending by the uniform multiplier bound on compact smooth tests. But the resulting tail fields have first absolute moments at most $C_f L_r/r\to0$. Section 4 forces zero residue, a contradiction. The second assertion of (6) follows from $|\sqrt A-\sqrt{A_r}|\le\sqrt{D_r}$ by the second-norm triangle inequality on one nonzero test, mesh limit first and then $L\to\infty$.

There is a common physical representation of all these bounded clips and the sine readings of CR267 §9. On [UV235 §3](outside235.md) with its stated construction inputs and with the same law satisfying the ergodic or compact premise here, include its ordinary smeared subspace as well. No additional claim on the choice of law is made. Put the center of each clipped mark one stride into the future from the reflection plane. Its physical buffer tends to $d/2$. The sine readings at each fixed integer $L$ have positive buffers by their support condition. Include the constant and a countable dense list of the UV235 buffered words when applicable. Further extract for the means and all mixed reflected pairings of these vectors shifted forward by nonnegative rational physical times. Boundedness at each fixed word suffices. All sine returns from the fixed-grid extraction are retained.

For clarity, at cutoff the time translation is the positive contraction $R$ of VG264 §2. At a buffer $a>0$ and raw norm bound $B$, changing a forward translation by $k$ lattice steps costs at most
$$
      B |k|\sup_{0\le x\le1} x^{\lfloor am\rfloor}(1-x)
                          \le B |k|/(\lfloor am\rfloor+1).
$$
Start at the earlier position. Thus limits extend to all real forward times, including shifts by integer multiples of $\ell$ in mesh units converging to multiples of $d$. The limiting Gram completion carries a strongly continuous self-adjoint contraction semigroup by translating the labels. Positivity, contraction and symmetry pass on finite sums, rounding in composition costs $o(1)$ by the displayed estimate, and continuity extends by density. Write it as $e^{-tH}$, $H\ge0$. The UV235 embedding preserves its full forward translates and hence is reducing. For each fixed centered generator the third bullet in §1, now with box width fixed in physical units and $(L/J)^2$ replaced by $O(J^{-2})$ for that word, gives a return tending to zero as the physical delay tends to infinity **after** mesh passage. Thus the constant spans the kernel on this completion.

For the vector $v_r$ of the shifted clip the return at $kd$ equals $C_r((k+2)e_0)$, where $C_r$ is the limiting grid covariance. The shift by two counts both distances to the centers. IP266 (5) and monotonicity give
$$
 \lim_{t\to\infty} t^2\langle v_r,e^{-tH}v_r\rangle
      =\frac{d^2 A_r}{4\pi^2},\qquad
 \lim_{E\downarrow0}\frac{\|1_{(0,E]}(H)v_r\|^2}{E^2}
      =\frac{d^2 A_r}{8\pi^2}.                                         \tag{7}
$$
For the second formula use the moment argument of IP266 §3. Push the spectral measure times $t^2 e^{-tE}$ forward by $s=tE$. Its integrals against $e^{-ks}$ tend to $d^2 A_r/[4\pi^2(k+1)^2]$ for all nonnegative integers $k$. Thus by polynomial approximation in $e^{-s}$ it tends weakly on $[0,\infty]$ to $d^2 A_r s e^{-s}ds/(4\pi^2)$. Test with $e^s1_{[0,1]}$. There is no atom at zero on this centered vector. Hence if $A>0$ even one sufficiently high **fixed** bounded clip has positive spectral weight arbitrarily close to zero on the same physical match. This conclusion holds on any larger matched representation preserving these pairings.

## 6. Controls and decision

The massless scalar in CR267 §8 has $A>0$ and the positive lattice mass gives $A=0$. For a direct normalization test a spectral law of density $d^2 E e^{-2dE}$ on $E>0$ has returns $(k+2)^{-2}$ at $kd$ and cumulative coefficient $d^2/2$. A hidden static sign outside the tested span leaves these returns unchanged while doubling the vacuum. To test the use of maximal correlation take an independent common amplitude of size $2^i$ with probability $1/(n4^i)$ for $1\le i\le n$, zero otherwise, multiplying an entire centered Gaussian field. Covariances and reflection positivity persist and the weak fields vanish. Two separated nondegenerate Gaussian readings now detect the identical event of nonzero amplitude, giving maximal correlation one. Thus this example violates the third bullet and cannot be used to infer escape here.

Compared Juhan Aru and Guillaume Woessner, [Theorem 1.4 pp. 2–3](https://arxiv.org/pdf/2407.16261#page=3) and [the proof at p. 19](https://arxiv.org/pdf/2407.16261#page=19) where the martingale decomposition fourth moment condition controls large jumps and the bracket. No characterization result is imported. Here (1) keeps both unbounded factors under a moving bounded test and (4) uses multiple translates before any passage of second moments through weak convergence. The search of default code for Wilson variance escape, Gaussian conditional variance and harmonic uniform integrability found no hits. Open PR searches returned earlier gap and consolidation records. The relevant local overlaps are CR267 §§3,7,9, IP266 §§3,6 and the ordinary construction in UV235 §3.

**Decision.** Test the residue of a single fixed bounded scalar or a uniform exclusion over such scalars on the same trajectory. A vanishing residue permits weaker low spectral weight. Neither its Wilson sign, the compact upper for unselected simplicity, total identification with a nontrivial interacting continuum construction nor a physical edge follows here.
