# OD57. Integrating a second family of lines on the periodic Wilson torus

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-outside57. [Input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/a264be0d282e9cae41c28e85eb6b357be7b3cdda) · [FH56](forest56.md) · [PE56](period56.md) · [BS56](bounded56.md) · [FI56](fixed56.md). Same-family working argument, no independent or formal verification. No empirical or framework premise.

## 1. Bound on the ordinary law

Use pure isotropic four-dimensional Wilson SU(2), probability Haar, exponent $\beta\sum_p\operatorname{Re}U_p$ with half trace and one face per square. Thus $\beta$ is $\beta_W$ of [BBLR][b], whose other convention is smaller by four. For time $B$ and spatial side $n$ **both even**, $m=\min(B,n)\ge64$, set
$$
 \alpha=0.996,\qquad d=\lfloor m/4\rfloor-6,\qquad
 H(B,n)=4100 Bn^3\alpha^d .
$$
On $0\le\beta\le b=21/50$ the ordinary torus partitions and the full symmetric transfer of BS56 satisfy
$$
 0\le \log\operatorname{Tr}R_n^B
 \le \log\frac{Z_B^2}{Z_{2B}}\le H(B,n),\qquad R_n=T_n/\|T_n\|.  \tag{1}
$$
The first comparisons use positivity and $\operatorname{Tr}R^{2B}\le\operatorname{Tr}R^B$. Every sector and every multiplicity is included.

For an even period $M$ and two opposite records of the same length $L$ with equal gaps, set $B=M-2L$ with $\min(B,n)\ge64$ and $n$ even. By [BS56 §3](bounded56.md), using the **actual integrated** thermal assignment at $M$,
$$
             \mathcal D\le 8\big(\exp H(B,n)-1\big).                  \tag{2}
$$
This reverse inequality needs no wall error hypothesis. Even complete segments are allowed. In particular at $n=4M$, $L=o(M)$ this beats the fixed-duration threshold eventually, uniformly on this coupling interval. The comparison uses the shorter period on that same spatial box. At $n=2B$, (1) and the enlargement premises of [HD54 (1)](hard54.md) give a volume-first lower rate $-\tfrac14\log\alpha$ in lattice units in the large-side limit by sending even $B$ to infinity. This uniform lattice rate would erase finite-energy excited signals at positive physical times as $a\to0$ under the corresponding norm passage. It supplies no nontrivial continuum construction. Section 5 rules out extending this particular worst-case argument all the way to large coupling.

## 2. Why a second line field helps

Index parity by $p(x)=\sum_{i=0}^3 2^i(x_i\bmod2)$ and read $s$ from the string 0023312112133200 starting at index zero. Prescribe the outgoing link of direction $s(p)$ at each site, forming set $F$. Integrate the outgoing link of direction $s(p\mathbin{\mathrm{xor}}3)$ at each site, forming set $A$. Retain the other two links per site. The sixteen residues give $s(p)\ne s(p\mathbin{\mathrm{xor}}3)$, $s(p\mathbin{\mathrm{xor}}2^{s(p)})=s(p)$ and for each $i\ne j$
$$
 [s(p)\in\{i,j\}]+[s(p\mathbin{\mathrm{xor}}2^i)=j]
                 +[s(p\mathbin{\mathrm{xor}}2^j)=i]=1 .
$$
Thus the $F$ links form vertex-disjoint straight cycles and each face has exactly one member each of $F,A$, the latter by translation. This uses the line field of [BBLR §§2–3 and Table 3][line]. Only $F$ is prescribed. Two distinct links occur together in at most one square.

For arbitrary fixed values on $F$, write the exponent involving $u\in A$ as $\beta u\cdot S_u$, identifying quaternions with $\mathbb R^4$. Here $S_u$ is the sum of the six unit staples, each an isometric function of any one constituent link with the others fixed. Integrating all $A$ gives the exact weight
$$
  \exp\sum_{u\in A}g(\beta S_u),\qquad
 g(h)=\log\int_{S^3}e^{h\cdot x}dx=\phi(|h|^2),\qquad q=2\phi'.
$$
Each retained link $x$ enters six different terms. Each is of the form
$$
      \phi(s_0+2\beta w\cdot x),\quad
      s_0=r^2+\beta^2,\quad w=O^\top h,\quad r=|h|\le5\beta,
$$
where $O$ is an orthogonal matrix from the face of $x$ and $h$ the sum of the five other staples times $\beta$. We allow $|w|\le r$ in comparisons.

Changing a retained neighbor $y$ in that face changes $w$ by at most $r|y-y'|$, keeping $s_0$ fixed. A change on one of the other five faces changes $h$ by at most $\beta|y-y'|$ with $O$ fixed. These are the direct and indirect incidences. Count repetitions over the star of $x$. There are six direct and sixty indirect. We prove bounds on the conditional Wasserstein distance in the chord metric per unit change of $y$, per incidence, of
$$
       5b^2(0.0594)\quad\text{and}\quad b^2(0.0644)           \tag{3}
$$
respectively. Hence the row sum is at most $b^2(30\cdot0.0594+60\cdot0.0644)\le0.9959544$. The indirect incidences must be included. This calculation works with arbitrary prescribed $F$ and arbitrary retained pins, leaving every $A$ integrated.

## 3. Spherical response and error bounds

All decimal cutoffs below are rational. We give details because losing the tilt dependence in the linear term or paying for a residual by its entire range can consume the margin.

**Radial estimates.** For $s\ge0$,
$$
 \frac1{4+s/6}\le q(s)\le U(s)=\frac14-\frac{s}{96+6s},
 \qquad -1/96\le q'(s)\le0,\qquad 0\le q''(s)\le1/768.            \tag{4}
$$
Indeed let $Z_j(s)$ be the normalized integral of $e^{\sqrt s x_1}$ on $S^{j-1}$. Its series is $\sum_{k\ge0}(s/4)^k/(k!(j/2)_k)$. Thus $q_j=2 Z_j'/Z_j=Z_{j+2}/(jZ_j)=1/(j+s q_{j+2})$ by the series, with $q=q_4$. Truncating after dimensions six and eight gives the two bounds. For derivatives, the finite fraction from 4 through $J$ (last entry $1/J$) is the first diagonal entry of $(D+\sqrt s K)^{-1}$, $D=\operatorname{diag}(4,6,\ldots,J)$, $K$ skew tridiagonal with superdiagonal one, by elimination. Taking the symmetric part gives $\tfrac14[(I+s C^\top C)^{-1}]_{11}$, $C=D^{-1/2}KD^{-1/2}$. It is a positive sum of multiples of $(1+st)^{-1}$, $t\ge0$. The first two derivatives have largest absolute values at zero, fixed by $1/4-s/96+s^2/1536$ for $J\ge8$. The fractions converge on compact intervals since each recursion has Lipschitz constant $s/j^2$ on nonnegative inputs. Pass the derivative bounds by first and second differences. In particular $\|\nabla^2 g\|\le1/4$ by (4) and positivity of covariance.

**Linear tilts.** Let $\nu\propto e^{Ht}dx$ on $S^3$, $t=e\cdot x$, $|e|=1$, $0\le H\le1.323$. For any real chord 1-Lipschitz $f$ and unit $v$, $X=v\cdot x$,
$$
 |\operatorname{Cov}_\nu(f,X)|\le q(H^2),\quad
 \operatorname{Var}_\nu f\le 1/2.7,\quad
 E_\nu X^4\le0.17 .                                                 \tag{5}
$$

For the first, here is the short-range version of [PE56 §3](period56.md). Extend $f$ with the same Lipschitz constant to the Euclidean ball and smooth by convolution, passing to the uniform limit. Write $c=Hq(H^2)$, let $E_b$ denote the exponential tilt on the unit ball and $a=E_b t=Hq_6(H^2)$ by projecting $S^5\subset\mathbb R^6$ to its first four coordinates. The tilted Euclidean volume to area integral ratio (unnormalized measures) is $q(H^2)$ by divergence in direction $e$, with the value at zero by continuity. Also $H=4c+Hca$ by (4)'s recursion. With $p(t)\propto e^{Ht}(1-t^2)^{3/2}$ on the ball set $p(t)\tau(t)=\int_t^1(z-a)p(z)dz$. Then $0\le\tau\le2(1-t^2)/5$ since the derivative of $p(2(1-t^2)/5-\tau)$ divided by $p$ is $2H(1-t^2)/5-t-a$, positive then negative, and the primitive vanishes at both endpoints.

Put $x=te+y$. Integrating by parts at fixed $y/\sqrt{1-t^2}$, independent of $t$ in the ball, gives $E_b[(t-a)f]=E_b[\tau(e-ty/(1-t^2))\cdot\nabla f]$. Divergence of $e^{Ht}f(v-c(v\cdot e)x)$ now gives
$$
 \operatorname{Cov}_\nu(f,X)=q(H^2)E_b[(v-c(v\cdot e)U_b)\cdot\nabla f],
 \qquad U_b=x+H\tau(e-ty/(1-t^2)).
$$
The mean $E_b U_b$ is axial with axial component at least $a$, and $|U_b|^2\le1+4H^2/25$ by maximizing in $|y|^2\le1-t^2$. Since $2a\ge2H/(6+H^2/8)\ge c(1+4H^2/25)$ in this range, the squared coefficient of $\nabla f$ inside the expectation has mean at most one. This proves the first assertion.

For the variance, shift $f$ by a constant so that $u=e^{Ht/2}f$ has zero Haar mean. Then with tangential gradients
$$
 \int e^{Ht}|\nabla f|^2
 =\int |\nabla u|^2+\int [H^2(1-t^2)/4-3Ht/2]u^2.
$$
Decompose $u=l+w$ into degree one and degrees at least two. The Haar Laplacian on $S^3$ has eigenvalues $j(j+2)$ for its negative at degree $j$, by polar coordinates on harmonic homogeneous polynomials. The degree energies are thus at least 3 and 8. Also $\int t l^2=0$ and $\|tl-\int tl\|_2\le\|l\|_2/2$ by the second and fourth Haar moments. With $A_0=3H/2$, the lower matrix on $(\|l\|_2,\|w\|_2)$ has diagonal $3,8-A_0$ and off-diagonal $-A_0/2$. It dominates $2.7 I$ by its determinant after subtraction. Divide by the normalizer and use $|\nabla f|\le1$.

Finally $E_\nu X^4\le E_\nu t^4$ by expanding the exponential and using Hölder on each even term with identical Haar marginal moments. The latter expectation increases with $H$ by the increasing likelihood ratio of the $\cosh(H|t|)$ tilts. At $H=1.323$, use numerator terms $k=0,\ldots,5$ in $\sum H^{2k}(1/2)_{k+2}/((2k)!(2)_{k+2})$, tail at most $2H^{12}/12!$, and denominator at least $1+H^2/8$. This gives (5).

**Perturbing the tilt.** The six terms at $x$ give a probability $\mu$ tilted from some such $\nu$ by $P=e^R$. Indeed linearize each $\phi$ at $s_0$. By (4) the resulting field has length at most $6\beta(5\beta)/4\le1.323$, and
$$
 0\le 1-P\le -R\le\sum_{i=1}^6\beta^2(w_i\cdot x)^2/96\le W=0.05 .
$$
Set $D=E_\nu P\ge1-W(1/4+H^2/16)\ge0.982$ by the linear tilted mean and covariance. We claim
$$
 |\operatorname{Cov}_\mu(f,X)|\le0.255,\qquad
 |\operatorname{Cov}_\mu(f,Y)|\le0.26\quad\text{if } |Y|\le |X X'|,  \tag{6}
$$
where $X'$ is any other unit linear reading of the same $x$. For the second use Cauchy with (5), bounding the variance by an uncentered second moment for $Y$, giving $\sqrt{0.17/2.7}/D$. For the first let $Z=(f-E_\nu f)(X-E_\nu X)$, so $E_\nu|Z|\le S=0.305$. From $|P-(1-W/2)|\le W/2$ and Cauchy on each shifted mean,
$$
 |\operatorname{Cov}_\mu(f,X)|\le
 \frac{(1-W/2)q(H^2)+(W/2)S}{D}+\frac{SW^2}{4D^2}.
$$
Use $q(H^2)\le1/4-H^2/120$. With the displayed lower bound on $D$ the first fraction is largest at zero. The resulting bound is below $0.255$.

**Incidences.** Differentiate the mean of $f$ along the straight interpolation of $w$ for a direct incidence, or of $h$ for an indirect incidence. These paths compare valid positive densities even when the intermediate field is off the original group orbit. The derivative is covariance with the log-weight derivative. For a unit velocity in $w$ the score is $\beta q(s)X$, $s=s_0+2\beta w\cdot x$. By (4),(6) the cost per unit change of $y$ is at most
$$
 \beta r\,[0.255 U(r^2)+0.26\cdot2\beta r/96].
$$
The bracket times $r$ increases on $[0,2.1]$ by differentiation. First enlarge $\beta$ to $b$ at fixed $r$, then use $r\le5b$ to obtain (3). The constant $0.0594$ here multiplies $5b^2$ uniformly. It need not multiply $5\beta^2$ for each smaller $\beta$.

For a unit velocity $v$ in $h$ the score is $q(s)(h+\beta Ox)\cdot v$. After dropping a constant its linear term is $\beta v^\top[q(s_0)I+2q'(s_0)hh^\top]Ox$. The matrix has norm at most $q(s_0)$ by (4). The remainder is the sum of $\beta[q(s)-q(s_0)]v\cdot Ox$ and $(v\cdot h)[q(s)-q(s_0)-q'(s_0)(s-s_0)]$. Apply (6) to both and include the field displacement. The total per unit change of $y$ is bounded by
$$
 \beta^2\,[0.255 U(r^2)+0.26(2\beta r/96+2\beta r^3/768)] .
$$
The bracket is below $0.0644$ on $[0,2.1]$. One rational check divides the interval into 2100 equal parts, evaluating the decreasing term at the left endpoint and the other terms at the right with $\beta=0.42$. This proves (3) by the Lipschitz dual formula for Wasserstein distance. Changing all occurrences of a neighbor costs at most the sum by telescoping or simultaneous interpolation.

## 4. Local comparison, then the two torus periods

Use interaction distance on retained links, joining links in the same integrated star. One step moves any midpoint coordinate by at most two. In two laws with the same conditional kernels inside a common patch, optimally couple their patch marginals **conditional on the two exteriors**, for total chord distance. Write $d_i$ for the expected displacement of retained link $i$ in the coupling. Updating just $i$ by an optimal coupling of the two conditional distributions preserves the marginals, hence
$$
                   d_i\le\sum_j C_{ij}d_j
$$
inside the patch, with $C$ from (3) and exterior displacements bounded by two. The one-site step can equivalently use finite approximations to the compact conditional coupling problem. In detail, mesh both targets at distance at most $\epsilon$, solve finite transport with a measurable minimizing basic solution, then sample within each assigned pair of cells using the true conditional restrictions. Its cost exceeds the conditional infimum by at most $4\epsilon$. Send $\epsilon$ to zero in the one-site inequality. Thus a support with its first $d$ generations of comparison inside the common patch incurs at most $2\alpha^d$ times the sum of its coordinate Lipschitz constants in mean difference. This uses the full exterior on the original lattice, followed by integration of the conditional comparison. It is the localized coupling step described in §6.

**Price of prescribed cycles.** For fixed $B,n$ let $Z^f_B$ set $F$ to identity. At arbitrary prescriptions on all other cycles the log integral depends on one cycle only through the conjugacy class of its product, by independent vertex gauge changes as in [FH56](forest56.md). The changes of variables on the nonprescribed links can be made before integrating $A$. Put values $a,b$ at antipodal positions on the chosen cycle of length $l$ and identity elsewhere on it. The log integral is $f(ab)$ for a class function $f$. Move $a,b$ from identity to $a_0,a_0^{-1}$ on unit-parameter paths of speed at most $\pi$. Each derivative score in the integrated weight uses at most six stars. Its absolute bound is $6\pi\beta$, its summed chord Lipschitz bound at most $72\pi(\beta+\beta^2/4)$ by $|\nabla g|\le1$, $\|\nabla^2g\|\le1/4$ and the twelve retained occurrences per star. Each score has support within two midpoint units of the marked position in the line coordinate. The two star collections are disjoint.

The mixed derivative of the log integral is therefore a covariance. Condition on the second support and compare the first mean across pins. Since $l/2-4>2d$, the bound above applies. Multiplying by the second absolute bound gives a covariance bound of $864\pi^2\beta(\beta+\beta^2/4)\alpha^d$. Integrating over the parameter square gives $2(f(1)-f(a_0))$, since $a_0^{-1}$ and $a_0$ are conjugate. There are at most $Bn^3$ cycles. Telescope, exponentiate the two-sided bound and integrate the prescriptions with Haar to obtain
$$
              |\log Z_B-\log Z^f_B|\le1000 Bn^3\alpha^d .
$$
The same estimate at $2B$ can use the original $d$.

**Price of the change of period.** Differentiate $\log Z^f$ in the original coupling along $[0,\beta]$. The contribution of a face with staple $P$ at $u\in A$ is the expectation of $\nabla g(\beta S_u)\cdot P$. Its summed chord Lipschitz constants are at most $2+3\beta$ by the same twelve occurrences. Compare each contribution on the shorter periodic lattice with each of its two lifts on the longer. The lifted prescription agrees by even period. Around the midpoint of $u$ use a common time interval of radius $B/2-3$, retaining the entire spatial torus. The support lies within one midpoint unit and its first $d$ comparison generations, including all their incident variables, fit strictly inside since $1+2d<B/2-3$. One can pin both exteriors first, using separate copies of any boundary variables. The mean difference is at most $2(2+3\beta)\alpha^d$. Integrating from the common normalized zero-coupling value over the $12 Bn^3$ faces of the longer lattice costs less than $40 Bn^3\alpha^d$. Together with the cycle prices this proves (1).

## 5. A ceiling for this decimation and tests of discrimination

For **every** retained $x$ on the tori of §1, take its six incident integrated links and their six faces each. Among the thirty faces off $x$, each has a retained link occurring only once in this list of 36 faces. There are exactly forty such private links on these thirty faces. This is the finite residue calculation of [the script](outside57.py). To reproduce it, enumerate $x$ at the sixteen parity representatives in the two retained directions, list the two signs in each of the three transverse directions for each incidence, and count retained occurrences in the resulting list of pairs. The thirty pairs have ten with two private links and twenty with one in all 32 cases. Radius two has no periodic identifications here.

With $F$ fixed, use a private link per off-$x$ face to make the five off-$x$ staples at each integrated link equal to the five fifth roots of unity in a quaternion circle. Multiplication and inversion are onto, and the private changes do not interfere. Each $h$ vanishes, so $x$ has exactly Haar conditional law. Moving **any** of the forty private links at unit speed changes just one $h$ in the conditional law at speed $\beta$. The resulting score at $x$ is $\beta^2q(\beta^2)$ times a unit linear reading. Testing that same chord 1-Lipschitz reading gives a derivative of $\beta^2q(\beta^2)/4$ by the Haar second moment. Thus the actual worst-case one-link Wasserstein matrix has every row sum at least
$$
           10\beta^2 q(\beta^2)\ge\frac{10\beta^2}{4+\beta^2/6}.
$$
For $\beta\ge\sqrt{24/59}$ this is at least one. No positive diagonal weighting makes that matrix contractive, by applying the weighted test at a minimum-weight link or using the spectral radius. This obstruction concerns precisely this retained specification and single-site chord coefficients. The ordinary probability of the adverse environments is not estimated. A thermal average could behave differently.

The passage through the two **ordinary** periods has the following controls outside Wilson. For a reversible bit with positive stationary weights $(1-\epsilon,\epsilon)$ and nonconstant eigenvalue $r\in(0,1)$, the cost $\log(Z_B^2/Z_{2B})=2\log(1+r^B)-\log(1+r^{2B})$ is independent of $\epsilon$. If $r^B\to1$ the cost approaches $\log 2$ even for vanishing stationary overlap. Any fixed $r<1$ gives exponential decay, and a positive physical energy $E$ at $aB=D$ gives $r^B=e^{-DE}$, small at sufficiently large fixed $D$. An oscillator of frequency $1/n$ has cost $-\log\tanh(B/(2n))$, bounded away from zero at $n=4M$ with $B\le M$. Additional independent modes add costs. Hence dropping a hidden bit or accepting the massless oscillator at this aspect would break (1)'s method. These controls do not assert universal values of $\mathcal D$ for arbitrary coarsenings.

## 6. Scope of the sources and next step

* Xiaoyu Chen, Weiming Feng, Heng Guo, Xinyuan Zhang and Zongrui Zou, [*Deterministic Counting from Coupling Independence*, FOCS 2025, §V Lemma 19][c], compare stationary laws by a local disagreement and contraction in one common metric. Their [§V.B Theorem 23 and Proposition 24][c2] use a shared random update site, conditional optimal coupling and preservation of the influence bound under pinning. The finite coloring and counting theorems are not invoked. Section 4 adapts the update argument to compact variables, retaining the individual spatial displacements instead of summing first.
* Deep Bhattacharjee, Ushashi Bhattacharya, James Montgomery Lockwood and Tristan Romanov, [v5, pp. 9–12][line], use one prescribed line field with twelve partners. [§5, Lemmas 5.3–5.5, pp. 14–16][block] integrate a middle link within a triple and use a tilted sphere with a nonlinear correction to reach $\beta_W=0.345$ for their free-box statement. [Theorem I.4, p. 136][quarter] gives the chord quarter via harmonic extension. Here the translated line field permits simultaneous integration in every face. The estimates charge every indirect incidence and keep periodic holonomies. The derivation of (5) uses PE56's ball identity on a short interval.
* Default-branch and open-PR searches for Wilson decimation, Dobrushin, adjoint chord and Wilson plaquette blocks included [#10133](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10133) on the conditional crossover, [#10139](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10139) and the recovery index [#10172](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10172) whose full diff was unavailable here. No exhaustiveness or priority claim. No unofficial code mirror or arithmetic claim is used.

[Diagnostic](outside57.py) · [output](OUTSIDE57.txt). The sample bound on $\mathcal D$ uses floating-point `expm1` after an initial subtraction rounded to zero. The next large-coupling test must go beyond worst-case single-link comparison on this marginal. In particular, integrating a second line field does not by itself bound typical longer-scale conditional responses.

[b]: https://hexagonmath.org/pdf/2610.00341v5#page=1
[line]: https://hexagonmath.org/pdf/2610.00341v5#page=9
[block]: https://hexagonmath.org/pdf/2610.00341v5#page=14
[quarter]: https://hexagonmath.org/pdf/2610.00341v5#page=136
[c]: https://ieee-focs.org/FOCS-2025-Papers/pdfs/FOCS2025-4pLZMZRP5BPG9n0GSua5T9/713200a668/713200a668.pdf#page=13
[c2]: https://ieee-focs.org/FOCS-2025-Papers/pdfs/FOCS2025-4pLZMZRP5BPG9n0GSua5T9/713200a668/713200a668.pdf#page=15
