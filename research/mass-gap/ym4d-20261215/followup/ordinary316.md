# OZ316. A weighted zero test at one ordinary Wilson period

31 December 2026 UTC. Same-lineage working argument, conditional on the fixed-side Wilson transfer inputs below. No uniform estimate at the interacting tuning is known here. The test uses one ordinary trace at each period of an arbitrary unbounded sequence. The two-state controls have genuine zeros in the tested disk. One shows why a factor of two enters the bound.

## 1. The estimate

Fix the periodic spatial side $s\ge5$ and real $\beta>0$. Use the full gauge-invariant row space, isotropic Wilson SU(2) transfer with probability Haar and spatial half actions of [WT315 §1](wilson315.md). Write $T_z$ for its raw version at complex coupling $z$, $D_b(z)=\operatorname{Tr}T_z^b$ for integer $b\ge2$. At $\beta$ let $\lambda_0>\lambda_1\ge0$ be the Perron and next eigenvalues, $\rho_s=\lambda_1/\lambda_0$. Let $f$ be bounded holomorphic on the unit disk with $f(0)=0$, $f(q)=\beta$, $0<q<1$. Count all zeros with multiplicities in the variable $w$. Put
$$
 J_b=\sum_{D_b(f(w))=0,\ |w|<1}
          \log\left|\frac{1-qw}{q-w}\right|.
$$
Then for **any** sequence of periods tending to infinity at this side and coupling,
$$
                 \log\rho_s\le 4\log q+2\liminf_b J_b/b.             \tag{1}
$$
The estimate needs no pairing with a second period and allows positive density of zeros per unit time. The right side can be uninformative. In particular any scalar factor with complex zeros can increase the cost without changing the real eigenratio.

The raw integral gives $D_b(0)=1$ and $|D_b(f(w))|\le\exp(12bs^3\|f\|_\infty)$ as in [ZF315](zeros315.md). On the real target,
$$
 b^{-1}\log D_b(\beta)\longrightarrow\log\lambda_0,
 \qquad 1\le D_b(\beta)/\lambda_0^b\le D_2(\beta)/\lambda_0^2 .
$$
The Hilbert space facts used here are as follows. The finite Wilson kernel and its complex derivatives are continuous in the rows and bounded on compact coupling sets, so the family is holomorphic in Hilbert–Schmidt norm. Products of two Hilbert–Schmidt operators are trace class. The integral formula for their trace applied to $T_z$ and $T_z^{b-1}$ gives exactly the periodic integral. At positive real coupling the spatial multiplication is positive, the kinetic convolution is positive semidefinite by the nonnegative character expansion of the exponential of the fundamental character, and the commuting gauge projection preserves this property. The kernel is strictly positive, so the compact self-adjoint top eigenvalue is simple by the absolute-value variational argument. These facts concern a fixed finite spatial side, with no assumption on the limiting vacuum. At zero $T_0$ is the constant projection. In a complex neighborhood of zero the spectrum off its analytic simple continuation has modulus $O_s(|z|^4)$. Indeed [WT315 §2](wilson315.md) gives, after a nonvanishing scalar, $M_zP_0M_z+O_s(|z|^4)$ in kernel norm. The top Riesz part differs from the rank-one term by the same order using the resolvent identity on the radius-$1/2$ circle about one. Thus the remaining operator has that norm bound.

## 2. Complex spectral competition and the real axis

Write $g_b(w)=b^{-1}\log|D_b(f(w))|$. For $T_{f(w)}$, let $U(w)$ be the log spectral radius and $S(w)$ the logarithm of the product of the two largest eigenvalue moduli, counting algebraic multiplicity. Use zero for missing moduli and $\log 0=-\infty$. We will show that $U,S$ are subharmonic and
$$
 g_b\to U\quad\text{area almost everywhere},\qquad
 S\le 2U,\qquad S(q)=\log(\lambda_0\lambda_1),\qquad
 S(w)\le4\log|w|+O(1)\quad(w\to0).                                     \tag{2}
$$
Take $\lambda_1>0$, the other case of (1) being automatic. The issue is whether leading trace terms can cancel on an open complex set.

**Finite cuts in the coupling plane.** For each floor $\epsilon=1/n$, cover the complex $z$-plane by countably many disks, each carrying a fixed circle $|\lambda|=\delta$, $0<\delta<\epsilon$, disjoint from the spectrum of $T_z$ throughout that disk. This uses compactness at the center, openness of resolvent separation and second countability. On a sufficiently small disk the eigenvalues outside that circle form a finite system. Integrating the resolvent between this circle and a large outer one gives a holomorphic commuting projection onto the system. Project a basis of its range at the center to obtain a local holomorphic frame, using the inverse of a nonsingular coordinate minor. This gives a holomorphic matrix and characteristic polynomial even at defective eigenvalues.

Let $d$ be the maximal number of distinct retained roots in one disk. For $d>0$ the determinant of the $d$ by $d$ matrix $(p_{i+j})_{0\le i,j<d}$ of power sums, with $p_0$ the dimension, vanishes exactly where this number drops. At $d$ distinct roots it is a squared Vandermonde times the product of their algebraic multiplicities. Thus the exceptional set is discrete in the disk. Elsewhere use countably many smaller disks with holomorphic distinct roots of locally constant multiplicities, isolating each by a contour and dividing the corresponding trace by its multiplicity. Empty systems need no labels.

**No persistent unequal phases.** Fix any complex $c\ne0$ outside the positive real ray. On a regular chart use only pairs of distinct roots satisfying $\lambda_i=c\lambda_j$ identically there. Put
$$
 B_\epsilon(z)=\log\max\{\epsilon,\ \min(|\lambda_i(z)|,|\lambda_j(z)|)
                    \text{ over these pairs}\}.
$$
The floor is always included. The minimum in such a pair equals $\min(1,|c|)|\lambda_j|$, so the finite maximum of the corresponding logs is subharmonic. On a regular overlap roots above the larger cut agree as germs, and proportionality of the germs is equivalent to the identity on a connected chart. Changing the cut can only remove a contributing pair if one modulus is below the floor, in which case its term cannot affect the maximum. The functions therefore agree. On each original disk they are locally bounded above by $\log\max(1,\|T_z\|)$ and extend across its discrete exceptional set by the upper limit on the punctured disk. These removable extensions agree on overlaps, since subharmonic values are recovered by small disk means.

At positive real $x$ every nonzero root is positive. Hence $B_\epsilon(x)=\log\epsilon$ at regular points and also at exceptional ones. Indeed a sequence of pairs with both moduli bounded away from zero and $z\to x$ would have a subsequence converging to nonzero spectral values at $x$ with ratio $c$, by resolvent openness. This is impossible.

On any upper half disk of radius $L$ about zero, let $p(z)>0$ be harmonic measure of the positive diameter segment. With $C_L=\log\max(1,\sup_{|z|\le L}\|T_z\|)$, the subharmonic upper bound is
$$
 B_\epsilon(z)\le p(z)\log\epsilon+(1-p(z))C_L .
$$
For instance $((L+z)/(L-z))^2$ takes this half disk to the upper half-plane and the positive segment to $(1,\infty)$. Compose with a map to the unit disk taking the observation point to zero, and apply the circle mean inequality and reverse Fatou with the uniform upper bound. The lower half disk works identically. Letting $\epsilon$ decrease shows that no such pair of nonzero roots can persist on an open set. Indeed in any proposed open set choose a nonreal point regular for every floor, avoiding only countably many exceptions. Both roots would be retained there for every sufficiently small floor. This argument applies separately to each proposed $c$. It does not exclude isolated coincidences, and it requires no analytic continuation of an individual eigenvalue through zero.

**Largest two moduli.** In the same construction take the logarithm of the largest modulus with floor $\epsilon$, and of the product of the two largest moduli with that floor. The latter is the log of the maximum of $\epsilon^2$, each $\epsilon|\lambda_i|$, and $|\lambda_i\lambda_j|$ over distinct slots including repeated roots. Both functions are subharmonic by finite maxima and the preceding overlap and removability arguments. They agree with these formulas at collisions by continuity of finite polynomial roots as multisets. Composing with $f$ and decreasing the floors gives subharmonic $U,S$, since both are finite at $q$. The inequalities and real value in (2) now follow from their definitions and the rank-one expansion at zero.

On regular charts distinct roots of equal modulus occur only on an area-null set. A constant ratio of modulus one is excluded above, and a nonconstant holomorphic ratio takes values on the unit circle on an area-null set by local invertibility off isolated critical points. The countable union over cuts and charts is still null, as is its preimage under nonconstant $f$. At any remaining point with nonzero spectral radius choose a cut below it. The unique distinct leading eigenvalue contributes its $b$-th power times its positive algebraic multiplicity to the finite trace, including in the presence of Jordan blocks. The other finite terms are exponentially smaller. With $B$ the operator times the complementary projection,
$$
 |\operatorname{Tr}B^b|\le\|B^{b-2}\|\|B\|_{\rm HS}^2,\qquad
 \limsup_b|\operatorname{Tr}B^b|^{1/b}\le r(B)\le\delta
$$
by the spectral radius formula. This proves the asserted convergence for the full sequence. At radius zero the same estimate on the whole operator suffices. No complete complex eigenbasis is assumed.


## 3. The Green weight

For almost every $q<r<1$, (2) gives convergence almost everywhere on $|w|=r$ and the locally integrable $S$ is integrable there. The convergence of $g_b$ is also in $L^1$ there. To see this choose $r<R<R'<1$ avoiding all boundary zeros, which exclude only countably many radii. Jensen at zero on radius $R'$ gives $O_R(b)$ zeros in radius $R$ by the raw integral bound. Divide by their radius-$R$ Blaschke factors. The log modulus of the quotient divided by $b$ is harmonic, bounded above by the raw constant on the boundary and nonnegative at zero. Harnack applied to its difference from the upper bound gives a two-sided bound on radius $r$. Each log Blaschke factor has uniformly bounded $L^2$ norm there. The denominator $R^2-\bar a w$ stays away from zero for $|a|\le R$. For the numerator $R(w-a)$ only $|a|\ge r/2$ can cause a singularity, and then $|re^{i\theta}-a|$ is bounded below by a constant times $|\sin((\theta-\arg a)/2)|$. The triangle inequality now gives a uniform $L^2$ bound for $g_b$ on this circle, proving the claimed convergence.

Write $P_{q,r}$ for harmonic probability at $q$ on that circle. By Poisson–Jensen,
$$
 \int g_b\,dP_{q,r}-g_b(q)
  =\frac1b\sum_{|a|<r}\log\left|\frac{r^2-\bar a q}{r(q-a)}\right|
  \le J_b/b,                                                          \tag{3}
$$
the sum over zeros, using monotonicity of disk Green functions. In particular the full sum is finite by taking $r\uparrow1$ and using the raw bound. The subharmonic function $S-4\log|w|$ extends across zero by (2). Its Poisson upper bound gives
$$
 \log(\lambda_0\lambda_1)\le4\log(q/r)+2\int U\,dP_{q,r}
 \le4\log(q/r)+2\log\lambda_0+2\liminf_b J_b/b .
$$
Sending good radii to one proves (1). This uses pointwise complex spectral cuts at fixed side. No lower modulus of a complex trace or separation between complex eigenvalues has been assumed.

**Existence of the weighted limit.** If $f$ extends across the closed disk, as in §4, $J_b/b$ actually converges along **all** periods. Indeed Jensen at zero with a fixed slightly larger radius gives $O_{s,f}(b)$ zeros in the closed unit disk. For $r\ge(1+q)/2$, $|a|<r$, the derivative of a summand in (3) is
$$
 \frac{r^4-|a|^2 q^2}{r|r^2-\bar a q|^2}\le C_q .
$$
Each new zero enters with weight zero. Thus the normalized sums at radii $r$ and one differ by $O_{s,f,q}(1-r)$ uniformly in $b$. At good interior radii (3) converges by the full-sequence trace comparison. This proves the assertion without a uniform separation of eigenvalues along the boundary. Here the period limit precedes all changes of side or cutoff. No rate uniform in those parameters has been obtained.

## 4. Physical scale and a Wilson obstruction on a different tuning

For $H,\Delta>0$ use [ZF315](zeros315.md)'s map
$$
 c=\frac{\pi}{4H},\quad t=\tanh(c(\beta+\Delta)),\quad
 f(w)=c^{-1}\operatorname{arctanh}(tw),\quad q=\frac{\tanh(c\beta)}t .
$$
A sufficient condition at sufficiently late cutoffs and every sufficiently large side at each cutoff is, for one fixed $0<\eta\le2$,
$$
                  \liminf_b J_b/b\le(2-\eta)\log(1/q).                 \tag{4}
$$
The periods can depend on side and cutoff. The resulting estimate
$$
 \|R^{j+h}u\|\le q^{2\eta h}\|R^j u\|,\quad
 R=T_\beta/\lambda_0,\quad u\perp\psi_0,\quad j,h\ge0
$$
holds for every integer wait and increment by the spectral theorem. No lower bound on a probe's overlap or on the surviving norm enters. With inverse spacing $m$, $\beta=A\log m+O(1)$ for fixed $A>0$, $H=\pi A/2$ and fixed $\Delta>0$, the physical lower $2\eta m\log(1/q)$ has positive lower limit since $\log(1/q)\sim2(1-e^{-2c\Delta})e^{-2c\beta}$. First take stationary time at fixed side, then the spatial limit at fixed cutoff. Transfer the inequality through centered positive-delay Gram limits with $h/m$ approaching fixed positive time, then decrease the earlier physical delay to zero on a strongly continuous total match including constants. The bound would exclude a second invariant and all spectrum on the complement below the resulting positive lower edge. No phase choice, total interacting match or physical scale identification is proved by (1).

A fixed additive error in the running is unnecessary if one can estimate a **varying** domain. For $\beta_m/\log m\to A>0$ choose
$c_m=(\log m)/(2\beta_m)$ and $H_m=\pi\beta_m/(2\log m)$, $\Delta>0$ fixed. Then $m\log(1/q_m)\to 2(1-e^{-\Delta/A})$. This version also works in [SW316 (2)](switch316.md) with the same change of domain. An estimate at fixed limiting width need not control a wider varying image.

A different, rapidly growing coupling gives an obstruction for the actual Wilson integrals. On [FW43 (10), §6](fan43.md#6-removing-the-heat-assumption) and [FC43 §5](fancheck43.md#5-use-and-limits), even $s\to\infty$, $\beta\to\infty$, $s\le\beta^{3/2-\epsilon}$ with $0<\epsilon<1/2$, the winding trial gives $-\log\rho_s=o(1/s)$. More explicitly take the detour width $\ell=\lfloor\min(s/8,\beta^{1/2-\epsilon/2})\rfloor$. The extra factor $\sqrt{\log(2\beta)}$ of [FC43 (1)](fancheck43.md#1-uniform-estimate) still makes the fixed-order error in FW43 (4) vanish for $p>3/\epsilon$, since the base is $O(\beta^{-\epsilon/2}\log^{3/2}(2\beta))$ raised to $2p$ with at most $O(s)$ segments. In [FW43 (6)](fan43.md#3-all-derivatives-on-the-genuine-crossing) the exponent defining $D$ is
$$
 O_p\left(\frac{s\log(2\ell)}{\ell\beta}+\frac{s\ell}{\beta^2}\right).
$$
If $\ell\asymp s$ and $s=O(\beta^{1/2-\epsilon/2})$ this is $O_p(\log(2\beta)/\beta)$. At the other width it is $O_p(\beta^{-\epsilon/2}\log(2\beta)+\beta^{-3\epsilon/2})$. Thus $D\log s=o(1)$ and [FW43 (10)](fan43.md#5-the-seven-products) at one step gives $\rho_s\ge1-2304D/s$ on the stated trial inputs, without a bounded-heat hypothesis.

Use the same map now with $c=(\log s)/(2\beta)$ and $\Delta=\beta/\log s$. Then
$$
  t=\frac{es-1}{es+1},\qquad \log(1/q)\sim 2(1-e^{-1})/s .
$$
At these widths we can use the charges of the trial to sharpen (1). Let $\chi$ be the flat electric character odd in all three spatial directions, and let $\rho_\chi$ be its top eigenratio on the real box. These center transformations commute with $T_z$ at every complex coupling. In this sector
$$
        \log\rho_\chi\le 3s\log q+\liminf_b J_b/b.                       \tag{5}
$$
Indeed the kinetic Taylor expansion of WT315 has zero restriction to this sector through degree $3s-1$. Each monomial of degree $k$ in the unnormalized convolution inserts $k$ fundamental factors among the spatial links. A center flip across a coordinate seam multiplies the monomial by the parity sign of its number of insertions there. In the invariant row space all $s$ parallel seams of a given direction act alike, since their products are vertex gauge changes. Projecting on the odd sector therefore requires an insertion on each seam of that direction. The three families use disjoint sets of links, giving $k\ge3s$. Spatial half weights commute with the flips. The log spectral radius $U_\chi$ of the restricted analytic transfer is subharmonic by §2 and satisfies $U_\chi\le U$, $U_\chi\le3s\log|w|+O_s(1)$ at zero. Apply the same Poisson argument to $U_\chi-3s\log|w|$, giving (5).

By FW43 the product of the three trial directions has this character and $-\log\rho_\chi=o(1/s)$. Thus, at the specified rapidly growing coupling and width,
$$
 \liminf_{b\to\infty} J_b/b\ \ge\ 6(1-e^{-1})-o(1).
$$
The left side uses the **ordinary** periodic integral. This excludes the proposed vanishing budget on that trajectory. A nonvanishing or diverging cost is not an upper bound on the gap.

This width $H=\pi\beta/(2\log s)$ grows. The winding premise is outside the proposed logarithmic tuning at $s$ comparable with $m$, and the winding states need not survive the local match. At the other extreme [WT315 §2](wilson315.md)'s strong-coupling disk makes $J_b=0$ there. Neither observation estimates (4) on the desired interacting path.

## 5. Two-state tests

**The coefficient two and a sparse positive density.** Let $0<\gamma<1$ and set
$$
 K(v)=\begin{pmatrix}
 v^2+\gamma^2(1-v^2)^2 & \gamma v(1-v^2)\\
 \gamma v(1-v^2) & v^2
 \end{pmatrix}.
$$
At $0<v<1$ this is positive definite and entrywise positive. One may conjugate by a fixed planar rotation through an angle in $(0,\pi/4)$, taking $OKO^T$ so the off-diagonal stays positive and the top vector at zero is strictly positive. The determinant is $v^4$ and the trace is $2v^2+\gamma^2(1-v^2)^2$. The small eigenvalue starts at order four. Multiplying by $\gamma^{-2}$ gives a unit top at zero and changes no ratios or zeros. At $v=x\in(0,1)$ the eigenvalues before that scalar are
$$
 L_\pm(x)=x^2\exp\left(\pm 2\operatorname{arsinh}
                   \frac{\gamma(1-x^2)}{2x}\right) .
$$
On $|v|=1$ the eigenvalues have modulus one because their ratios to $v^2$ have product one and real sum $2-4\gamma^2\sin^2(\arg v)$ in $[-2,2]$. Thus $|\operatorname{Tr}K(v)^b|\le2$ throughout the unit disk by the maximum principle. For the disk in $v$ itself, with $x=q$, (3) gives $J_b/b\le-\log L_+(q)+(\log2)/b$. On the other hand (1) gives the opposite inequality in the lower limit since
$$
        \log(L_-/L_+)=4\log q-2\log L_+(q).
$$
Here $L_+(q)<1$ for $\gamma<1$. This proves sharpness of the coefficient two in this broader analytic class. The proof of (1) for this matrix needs the same arguments, with $T_0$ any rank-one orthogonal projection and the bounded trace estimate supplied above.

For the physical strip test take $v=\tanh(cz)$ and multiply $K(v)$ by $\gamma^{-2}e^{-4cz}\cosh^4(cz)$ to clear poles and normalize at zero. This entire scalar-times-matrix family has exactly the same trace zeros as $K(tw)$ on the tested disk. Hence $J_b/b\le-\log L_+(tq)+(\log2)/b$. For fixed $c,\Delta$ and $\beta\to\infty$,
$$
 -\log L_+(tq)\sim 2(1-\gamma)(1-tq),\qquad
 -\log\rho\sim4\gamma(1-tq).
$$
Thus (4) holds for some fixed margin whenever $\gamma>e^{-2c\Delta}$. Yet the two traces at $b,2b$ have no common zero and both have linearly many zeros for sufficiently large $\beta$. Indeed trace doubling subtracts $2v^{4b}$ from the squared trace, and $v=0$ is no zero. The zeros of $\operatorname{Tr}K(v)^b$ satisfy
$$
  v-v^{-1}=\pm 2i\,\frac{\sin((2j+1)\pi/(4b))}{\gamma},
       \qquad j=0,\ldots,b-1 ,
$$
by the two-root power sum, equivalently the Chebyshev polynomial at $\operatorname{Tr}K/(2v^2)$. For each sign one reciprocal-modulus pair gives one member in $|v|<t$ exactly when the sine exceeds $\gamma(t+t^{-1})/2$. Hence for $\gamma(t+t^{-1})<2$ the count is
$$
  2b\left[1-\frac{2}{\pi}\arcsin\left(\frac{\gamma(t+t^{-1})}{2}\right)\right]+O(1).
$$
For large $\beta$ the limiting density can be arbitrarily small and positive by fixing $\gamma$ close to one.

**A hidden collapsing direction.** With $0<p<1$, take $P$ the projection on $(\sqrt{1-p},\sqrt p)$ and the entire transfer
$$
 e^{-5cz}\cosh^5(cz)\left[P+\lambda(v)(I-P)\right],\quad
 v=\tanh(cz),\quad \lambda(v)=v^4(5-4v).
$$
The real ratio increases strictly from zero to one for $0<v<1$. Again the scalar clears all poles. The centered indicator of the rare state in the Perron chain has variance $p(1-p)$, with normalized return factor $\lambda(v)^h$ over the next $h$ steps after any wait. Taking $p$ arbitrarily small at each cutoff leaves the spectrum unchanged. At $v=tq$ one has $-\log\rho\sim10(1-tq)^2$. At critical logarithmic scaling the physical energy tends to zero, so (1) forces $\liminf_b J_b/b\ge2\log(1/q)-O(m^{-2})$, failing every fixed margin in (4). These analytic controls impose no microscopic Wilson representation. The [finite checks](ordinary316.py) test the algebra and the zero weights on controls only.

## 6. Sources and remaining test

The raw Wilson conventions and the fixed-side expansion come from WT315. The two-period comparison and the conformal scale are from ZF315. T. Kato, [Perturbation Theory for Linear Operators, VII §1, especially (1.5)–(1.9) and Theorem 1.8](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/kato1.pdf#page=393), gives the local finite-system reduction. The contour and finite determinant arguments above specify the parts used. Alan D. Sokal's [Theorem 1.5 and its proof in §3](https://arxiv.org/pdf/cond-mat/0012369) treat the Beraha–Kahane–Weiss dominant-term competition for finite sums with a nondegeneracy condition. Here the positive real axis and harmonic measure exclude persistent competing phases before applying dominance. Ferenc Bencs, Brice Huang, Daniel Z. Lee, Kuikui Liu and Guus Regts, [§§2.1–2.3](https://arxiv.org/pdf/2507.15616), use Jensen weighting and analytic reweighting for random spin glasses. We use the deterministic Green weight and no random second-moment input. A. Denbleyker, Daping Du, Yuzhi Liu, Y. Meurice and Haiyuan Zou [Fig. 3](https://arxiv.org/pdf/1005.1993) report finite isotropic Wilson data on $4^4$ and $6^4$. Those data do not bound the period-first sum here. Searches on main and open PRs for Fisher zeros with Wilson and Perron harmonic measure returned no corresponding result. No priority or independent verification is claimed.

**Decision.** For the physical estimate test the total Green weight of the ordinary trace over an unbounded sequence at fixed side. The sharp matrix example rules out dropping a factor of two on the analytic hypotheses alone. The charged estimate (5) with the winding input rules out passing (4) on the specified rapidly growing coupling and width. The interacting logarithmic tuning, uniform Wilson bound and total matching remain open.
