# LS160i. Local plaquettes and a gapless sector below the square-root length

22 December 2026 UTC. OpenAI Codex. Working proof on [SC160i](transport160i.md), [SQ160i](pressure160i.md), [LR159i](reading159i.md) and [LC158i](local158i.md). This concerns ordinary Wilson SU(2) in four dimensions. It is separate from using the balanced pressure ratios as a sufficient test.

## 1. Two readings

Let $m\to\infty$, $\beta\ge m^{2+\epsilon}$ for fixed $\epsilon>0$, $\lambda=\sqrt\beta$. Use the local co-closed log frame of LR §1 on a free cube of width $\lfloor Am\rfloor$, with the same fourth-norm cutoff $\exp[-(\log\log(m+10))^2]$. Write $\mathcal A$ for those link logs. Take real smooth two-form tests compactly supported inside the physical cube, with $w_{ij}(x)=m^{-2}f_{ij}(x/m)$ in its coordinates, $i<j$. For any fixed list use either or both of the color vectors
$$
       \lambda\langle w,d\mathcal A\rangle,\qquad
       \lambda\langle w,\operatorname{Im} U_p\rangle .              \tag{1}
$$
The plaquette is based at $x$ with the first path $i,j$ followed by the inverse of the other path. Use bounded continuous functions invariant under one common color rotation of the list, and give the reading value zero if infeasible. Thus each reading is a local gauge invariant, Borel by [BG158i §3](gauge158i.md) and LC §1. Take products over fixed translated and reflected placements, each box using its own local frame. For a reflected reading first reflect the links and then evaluate the function.

For **any translation-invariant Wilson Gibbs law**, all these product means converge to those of a common three-color Maxwell curl. Both slots in (1) give the same vector for the same test. Colors are independent centered Gaussians with Fourier covariance the projection
$$
                P(p)=\frac{(p\wedge)(p\wedge)^*}{|p|^2}
$$
on two-forms, with measure $d^4p/(2\pi)^4$. Reflections act by pullback of forms. The assertion also holds on periodic cubes $s/m\to\infty$, and in the order $s/m\to L$ fixed first, then $L\to\infty$. At fixed $L$ large enough to fit the placements, the intermediate law is the periodic projection at nonzero frequencies, **plus** the independent constant field $L^{-2}B$ of LC (3). All assertions concern fixed tests. In particular they do not imply total variation comparison of the link records.

## 2. Sampling and local gauge errors

First take $m^{2+\epsilon}\le\beta\le m^5$. Use the comparison cube $N=K\ell$ in LR §2, $K=2\lceil J^4\rceil$, $J=\log\beta$, $\ell=\lceil C m\rceil$ with enough collar for all placements. Also allow $s$ itself as side $N$ for the direct periodic calculation when $s<K\ell$ and $s/m$ is sufficiently large. Thus $N/m$ lies between a positive constant and a log power. In SQ one can choose $d>0$ so $N\le\beta^{1/2-d}$ and SC applies. Write $\lesssim$ for fixed log losses.

The following comparison handles the exponential tilt used in LR. We may discard Wilson configurations of probability $\le C\exp(-cJ^4)$ before tilting by a factor bounded by $e^{J^2}$. By SQ (5)–(6) and §3 we may use the sum of the signed charts for an upper, discard $T>J^2$ and the complement of the image in SC (7), and write the actual scaled fluctuation as
$$
                       W(g)-Y,\qquad Y=W(h(g)) .                    \tag{2}
$$
Here $g$ has the reference standard Gaussian law with the pullback weight on SC's set. After extraction of $\exp(\kappa V/\beta)$ the conditional second moment of the weight is $\le C\exp(o(1)(1+T^2))$ by SC (9),(12), SQ (3) and BP159i (4). This integrates with bounded relative cost against the remaining angular measure by SQ §3. Thus Gaussian exceptions of probability $\le C e^{-cJ^4}$ uniformly in the angles cost at most $C'e^{-c'J^4}$ in the upper. In the untilted calculation, on bounded $T$ the normalized pullback tends to one in first norm by SC §5. The inner angular region carries asymptotically full mass by the disjoint lower and matching upper of SQ §3.

Use the free patch rotation $O=\operatorname{Ad}_{Q_a}$ and residual $b$ of LR §3 to remove the constant links after undoing gauges and signs. Denote restriction to a box by $R$, the free co-closed projection there by $P_b=I-d(d^*d)^{-1}d^*$ with constants omitted. In that frame the principal logs $A'$ satisfy
$$
  \lambda A'=O R(W(g)-Y)+b+E,\qquad
  \|b\|_\infty\le C T m/N^2,\qquad
  \|E\|_4\lesssim N\|b\|_\infty/\lambda .                            \tag{3}
$$
For reflected boxes these formulas use the original link orientation before reversing the normal links, which changes a log by a shift and a sign. The projection commutes with this pullback.

Here and below the following high-probability bounds are simultaneous over the polynomial number of boxes, with the preceding exponential exception. We have $\|W(g)\|_4\lesssim N$ on the sampling set and $\|Y\|_4\lesssim N/\lambda$. Indeed each coordinate of $Y$ is centered quadratic of second norm $\lesssim1/\lambda$ by SC §3. Its moments of order $p$ grow at most linearly in $p$ times that norm by the Wick estimate there. Use $p$ of order $J^4$ and the union bound. In particular $\|\lambda A'\|_4\lesssim N$.

The free potential map $D_b=(d^*d)^{-1}d^*$ has rows of $4/3$ norm $\lesssim1$ by BG §2. Each coordinate of $D_b O R W(g)$ has standard deviation $\lesssim1$ by SC (2). Gaussian tails and (3) therefore give $\|D_b A'\|_\infty\lesssim1/\lambda$. In the BG contraction, writing $\mathcal A=A'+d\varphi+\mathcal R$ for mean-zero $\varphi$, we have
$$
       \|\mathcal R\|_4\le C\|\varphi\|_\infty
                   (\|A'\|_4+\|d\varphi\|_4),\qquad
       \|d\varphi\|_4\lesssim N/\lambda .
$$
Use $\varphi=-D_b(A'+\mathcal R)$ and **absorb** the term $\lesssim (N/\lambda)\|\varphi\|_\infty$. This gives $\|\varphi\|_\infty\lesssim1/\lambda$. The frame meets the prescribed cutoff by the power margin. Hence, writing $Z=P_b O R W(g)$,
$$
                 \|\lambda\mathcal A-Z-P_b b\|_4\lesssim N/\lambda. \tag{4}
$$
We used the fourth-norm bound for $P_b$ in BG (2). Since $\|d^* w\|_{4/3}\le C_f$, the first reading in (1) equals $\langle w,d(O R W(g)+b)\rangle+o(1)$. No smallness of the full Euclidean length of $h$ was assumed.

## 3. Quadratic plaquette terms

A direct fourth-norm bound for the difference of the two readings costs $\lesssim N^2/\lambda$, which need not vanish. Let $Q_2$ be the imaginary quadratic part of the ordered product of the four link exponentials, with the orientation signs. It is a sum of cross products between shifted link vectors. By (4),
$$
    \lambda\langle w,\operatorname{Im} U_p-d\mathcal A\rangle
                  =\lambda^{-1}\langle w,Q_2(Z)\rangle+o(1).         \tag{5}
$$
Indeed $\|P_b b\|_4\lesssim1$, so the quadratic replacement costs $\lesssim N/\lambda$ by $\|w\|_2\le C$. Taylor's remainder costs $\lesssim N^3/(m\beta)$ by $\|w\|_4\le C/m$. Both vanish. Shifts of the base point under reflection are included by evaluating $Q_2$ on the pulled-back links.

For one color component write $\langle w,Q_2(Z)\rangle=Z^t H Z$ with $\|H\|_{\rm op}\le C_f/m^2$, since only boundedly many neighboring pairs occur per link. As a quadratic form in $g$ its matrix has Hilbert–Schmidt norm
$$
      \le \|H\|_{\rm op}\|P_b O R W\|_{\mathfrak S_4}^2
                      \lesssim N^2/m^2\lesssim1 .
$$
Here $W$ as a matrix has fourth Schatten norm $\lesssim N$ by the Fourier sum of $|u|^{-4}$. The centered form has second norm at most $\sqrt{2}$ times this bound and hence is $\lesssim1$ off the allowed exception.

For the **mean**, let $\Gamma_a$ be the covariance of $W(g)$ and $\Gamma_0$ its identity-angle version. The trace norm satisfies
$$
       \|\Gamma_a-\Gamma_0\|_{\mathfrak S_1}\lesssim N^3,\qquad
       \|O\Gamma_0 O^*-\Gamma_0\|_{\mathfrak S_1}\lesssim N^3 .       \tag{6}
$$
For the first use the block difference $\lesssim1/(N|u|^3)$ of [BP159i §2](bulk159i.md) and sum over frequencies. In the second extend $O$ to the whole torus by smoothly cutting the four exponents of $Q_a$ to zero outside a larger patch. This is possible with $\|\nabla O\|_\infty\le C/N$ since there is space of order $m$ around the patch and the original exponents are $O(m/N)$. Use the same rotation at each outgoing edge. The kernel of $S=\Gamma_0^{1/2}$ is scalar in color and bounded by $C(1+|x|)^{-3}$ in least representatives by the BG shell estimate for the symbol $\Pi(u)/|u|$, with $\Pi$ the co-closed projection off frequency zero and symbol zero at zero. Consequently
$$
   \|[O,S]\|_{\mathfrak S_2}^2\le C N^4 N^{-2}
              \sum_{|x|\le 2N}(1+|x|)^{-4}\lesssim N^2 .
$$
Use $[O,S^2]=[O,S]S+S[O,S]$ and $\|S\|_{\mathfrak S_2}\le C N^2$ to obtain (6). Restriction, possible reflection and orthogonal projection on both sides do not increase trace norm. For the reference covariance $P_b R\Gamma_0 R^*P_b$ the mean of the cross products is zero by common color invariance. Thus the actual mean has size $\lesssim N^3/m^2\lesssim N$. Division by $\lambda$ now gives $o(1)$ in (5), simultaneously for the whole list. This uses neither rotation invariance of the field at fixed nonzero angles nor a pointwise covariance approximation after the box projection.

## 4. Passing to the stated laws

For the large-volume comparison, use LR §§2,4 with $k=K^4$ and both tilts $\theta=\pm J^2/k$. For a product $f$ of bounded Lipschitz readings rescaled to $[0,1]$ let $S_f$ sum its reflected cell copies. On the comparison cube the term $d b$ in each smear costs $O(Tm^2/N^2)=o(1)$ uniformly by (3) and the first difference estimate of [CV159i §4](change159i.md). By (4)–(5) one can use just the linear Gaussian readings $\langle w,d(O R W(g))\rangle$ with $o(1)$ errors, at cost $o(J^2)$ in the tilted log. In the sum each role has disjoint boxes. The map to the list of linear readings on a unit variation has bounded second norm by the product rule, the global bounds on $\|\nabla W\|_2+N^{-1}\|W\|_2$ at fixed aspect and $\|\nabla O\|_\infty\le C/N$. Thus the sum of the Gaussian readings after the bounded Lipschitz functions has Lipschitz constant $C\sqrt k$.

For a single cell the rotation error on a unit variation is bounded by $C/K$ times the gradient norm plus $C/N$ times the local second norm. The latter norm is $\le C m(1+\log N)$ by the order minus one shell bound of BG §2. The nonzero block errors of the unrotated curl covariance are $O(1/|j|)$ at least frequency representative $j\ne0$, by the same normalized Gram inverse comparison as in LR §4. Modes $|j|\le J$ cost $O(J^4/K^4)$ by the normalized test Fourier bound $C m^2/N^2$. The rest cost $O(1/J)$ by Parseval. These estimates apply to every entry of the joint covariance. The zero-angle projection sums converge to the stated integral by rescaling and ordinary summation by parts on smooth tests, as in LC §4. Shifts by one mesh step under reflections leave the same limit. The expectation of the Gaussian sum is therefore $k(b_f+o(1))$, with $b_f$ the asserted limit, uniformly for $T\le J^2$.

Gaussian concentration [CW158i (5)](cubic158i.md) at $2\theta$ and the second moment comparison of §2 give
$\log E_{\rm Wilson}e^{\theta S_f}\le\theta k b_f+o(J^2)$,
since $k\theta^2=o(1)$. Now [TP158i §§3–4](tile158i.md) applies using SQ §5's $O(J/N^4)$ difference of ordinary pressures. This proves convergence for $s\ge K\ell$ and translation-invariant Gibbs states. Products of signed bounded Lipschitz functions follow by affine expansion. Bounded continuous invariant functions follow by tightness from radial Lipschitz cutoffs and approximation on compact sets with rotation averaging. Feasibility tends to one by applying the argument to the constant one reading with the prescribed infeasible value.

On a direct periodic cube take bounded $T$ first, then remove the restriction by SQ §3. On the inner region $|a|\le C e^{-\sqrt J}$ the rotation and normalized symbol errors vanish even at fixed physical period by LR §4. At $s/m\to\infty$ the $b$ term tends to zero. At fixed $L$ the plaquette of $e^{b/\lambda}$ is exactly the conjugate by $Q_a$ of the commutator plaquette of $q$. Replacing its scaled imaginary part by $d b$ costs $O(\|b\|_4^2/\lambda)$ in second norm. Thus LC §§2–3 give $L^{-2}\langle\int f,B\rangle$ using the same angular law, since the inner chart density after removal of the common factor tends to one relative to CT's $e^{-Q}dx$ on bounded $T$. The notation denotes summation over face indices, retaining the color vector. Conditional Gaussian covariances converge independently of these angles. This proves the intermediate assertion and the subsequent large-$L$ limit.

If $\beta>m^5$ the large-volume comparison of [FR158i (1)](record158i.md) applies for $s\ge 2\lceil\beta^{1/200}\rceil\ell$ and for the infinite states as in LR §4. In the infinite free comparison the link field has fourth norm $\le C m\log m$ before division by $\lambda$ with probability tending to one on the enclosing box. The crude contraction error and plaquette remainder now both cost at most log powers of $m$ times $m^2/\lambda=o(1)$. In the smaller periodic case $s\le C\beta^{1/200}m$ so $\beta\ge s^{4+\epsilon'}$ eventually for a fixed $\epsilon'>0$. Use the inner sampling of CW as in LR §4 with $T$ tight. After the same rotation, $\|\lambda A'\|_4$ is at most log powers of $s$ times $s$ with probability tending to one. Both errors vanish even by log powers times $s^2/\lambda$. The preceding treatment of $b$ and the projection sums proves the same limits here.

## 5. Spectral lower bounds

For the volume-first reflected laws of [MA57](match57.md), consider the closed span of the limiting classes of these bounded invariant readings in positive-time boxes with a positive buffer, including their translates. The pairings of §1 identify this span isometrically, with translations, with the common-color invariant Maxwell space of [RS159i §3](space159i.md). Indeed invariant cylinders of smooth smears in a common box are dense by Gaussian cylinder approximation and compact group averaging, and raw second norm dominates reflected norm. The transverse magnetic waves in RS §3 give the full one-particle space before taking invariants. Thus on **this span** only constants are stationary and the positive energy is absolutely continuous down to zero, including degree two by color contraction. An ambient reconstruction retaining these pairings cannot have a positive gap. This does not assert exhaustion for arbitrary moving words. For example LC (1)'s strictly positive $D^{-8}$ leading term holds for its bounded radial plaquette reading in the indicated orders.

For fixed cube width $A$ and gap $T_0>0$ in physical units, every fixed centered min-max value of the local reflected operator has liminf at least the corresponding eigenvalue of [CX114i (2)](crossing114i.md). Approximate the first finitely many invariant Gaussian eigenvectors in raw norm by these bounded common-box cylinders, center and pass the two Gram matrices to the limit. The least Rayleigh quotient on the span converges for a fixed approximation with nonsingular raw Gram matrix. Then send the approximation error to zero. At $T_0=1$ this yields for $A\ge128$
$$
               \liminf b(m)\ge\rho(A,1)^2
                    \ge \exp(-2\sqrt{20/3}\,\pi/A)>7/8
$$
by CX §2. Hence a growing MA57 last crossing at $q\le1/64$, if it exists, has $m_*>\beta^{1/2-\delta}$ eventually for every $\delta>0$, by its nesting upper. Compare [MA56 §5](match56.md) on different packet and diagonal hypotheses. No optimality, last crossing existence, matching at that crossing or conclusion at logarithmic running is inferred.
