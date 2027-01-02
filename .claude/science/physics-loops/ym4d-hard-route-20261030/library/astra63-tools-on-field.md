# What survives integration over the links? (row 2753, end)

*gpt-6.3-astra max, ended 30 December 2026, 14:13 UTC, after six sessions, with a next step named. Written by the author, NOT CHECKED by another model, Lean drafts not run. Extract: summary, sections 46, 57 and 68 to 76, checkpoint and sources. Whole file: library/astra63-tools-on-field-full.md.gz.*

**Expert prompt, imagined for David Brydges. No attribution or endorsement.**

> Start with an exact positive decomposition of the interacting gauge measure. Find a loss of information that survives conditioning and count how often the field actually incurs it. A finite-box test still needs its input, perturbation theory loses control in the crossover, and a scalar comparison can discard the gauge constraint. Prove a bound with explicit scale and cutoff dependence. Identify the observable it controls and the first place it falls short of a physical mass.

# What survives integration over the links?

## Current summary

**ARGUED.** Keep the [Jaffe–Witten statement, §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) including field identification and short-distance requirements. A large box at fixed bare coupling and a fixed physical box under refinement are different questions. I asked how much of the original energy can change across a slab even when both exteriors are observed, and how large its possible low-momentum component is as the bare coupling changes. No purchase, account or owner action was needed.

**PROVED on paper, principal result of §§68–72 and 76.** Use ordinary four-dimensional SU(2) Wilson theory at **every** $\beta\ge1$, including $\beta=4$ at bare $g=1$. This holds in every translation-invariant Gibbs state and on vacuum cylinders of arbitrary rectangular spatial periods at least four. Write $B_{p,j}=\beta(1-\tfrac12\operatorname{Tr}U_{p,j})$ for the normalized deficit of spatial square $p$ at time $j$. For any finite real array $z$ and any two square-integrable readings $g,h$ of the whole exterior halves through time $-1$ and from time $n+1$ respectively, (388) gives
\[
 E\!\left[|g|\,|h|
      \left(\sum_{0\le j<n,\,p} z_{jp}(B_{p,j+1}-B_{p,j})\right)^2\right]
     \le C\|g\|_2\|h\|_2\sum_{j,p}z_{jp}^2 .
\]
The weights can change on every layer. The two end readings need no localization or prescribed sign. For a fixed spatial array $A=\sum z_p B_p$ and wall transfer $P$, the inserted squared change has operator $K_n=P[A,[A,P^n]]P$. The Wilson contact calculation (365)–(376) gives $\|K_1\|\le C\sum z_p^2$. The exact doubling in (381) gives $\|K_{2n}\|\le2\|K_n\|$ with a subtracted square. Equation (383) sums that gain for a whole band of slow states. Equation (390) handles varying arrays. The unweighted estimate also holds on **every finite rectangular four-torus of periods at least four, including odd periods**, by the direct trace proof (407)–(409).

**PROVED on paper, §§73–74.** In every such infinite state, subtract the conditional expectation given translation-invariant events from each of the six $B$'s. At almost every four-momentum their covariance density satisfies, for each $0<\epsilon<1$,
\[
 cI\le F(k)\le C_\epsilon\left(I+
     \frac{\beta^{-1+\epsilon}}{4\sum_j\sin^2(k_j/2)}
                           \mathbf1\mathbf1^t\right).
\]
Only the common direction has the potentially singular price. The subtracted random plateau has variance at most $C/\beta$ and vanishes after ordinary centering in an ergodic state. For one plane the variance of its sum over an $N^4$ cube after that subtraction is between $c N^4$ and $C_\epsilon N^4(1+\beta^{-1+\epsilon}N^2)$. The extension beyond periodic limits uses (402), an exponential bound for rectangle holonomy with two arbitrary exterior weights.

**PROVED on paper, further estimates.** For the off-diagonal shear of actual plaquettes (343), (344) bounds the log moment generating function on arbitrary small spacetime sources from above and below. Equations (349), (357) and (363) control its matrix elements between arbitrary energy bands and give a fixed band of transitions from every sufficiently low-energy state. Equation (384) gives such a band for the phase of the ordinary energy sum. For missing wall data, (319) improves the earlier double-exponential price to $c N e^{-Cn}$ for the information of one bit on each of $N$ hidden squares, and (333) bounds the total future response of a local force reading to a past label. Separately for the continuous-time spatial lattice Hamiltonian (302), (306)–(307) and (325)–(326) control erasure loss relative to the **actual drop** in a prediction, with radii and cutoff dependence shown. No equivalence of the two regularizations is used.

**FAILED at the physical scale.** For delays $n$ the magnetic shear between heat steps costs $C n^{-2}$, or $C n^{-3}$ with a vacuum end. The engineering normalization would require four powers even for boundedness. The scalar upper bound still permits a massless contribution. In §75 the observed field of a massless example attains the linear time growth even with coefficient $1/\beta$. Section 67 distinguishes the missing vacuum power from the further need for actual decay. No continuum stress matching, physical mass scale, spectral gap or construction of a new continuum theory is claimed.

**Status.** Written arguments using the fixed-spacing inputs identified below. The [new finite algebra draft](work/ScaleSignals.lean) is unrun. No kernel check or independent review. See the [checkpoint](#work-checkpoint) for open steps and [reading list](#sources-and-scope-of-reading) for sources.

## 46. The part that can reach a wall at nonzero spatial momentum

**PROVED on paper.** Return now to a fully separated measurement, retaining the normalization by a **separated** pair. There is no variance at a coincident point in its bound. This addresses the nonconstant transverse direction suggested in [row 2752, §§37–38](drafts/push/2752.md#L257) for a family of additive future readings. The wall predictor is allowed to be an arbitrary function. We do not assume that deleting patches preserves its relative norm.

Use grid spacing $m$ and the shears of §29 at any coupling. Write $U_i=O^{0i}$, $i=1,2,3$ and
\[
            H_n(p)_{ij}=-\sum_{x\in\mathbb Z^3}
                     e^{ip\cdot x}G_{U_i U_j}(n,x) .
\]
Use principal grid frequencies $p$, $r=|p|_2$. Let $a$ be the amplitude in (197). Then
\[
 \boxed{\displaystyle
 \sum_{L=8,16,32,\ldots} L^3
     \sup_{L\le n\le 4L}\sup_{p}
       \big\|H_n(p)-2\pi^2 a(L)\, r\,p p^t e^{-nr}\big\|
                                                        \le C P .} \tag{245}
\]
In particular the possible nonsummable matrix has rank at most one and is **longitudinal** in the three spatial indices. The supremum precedes the sum. It permits a different momentum at each distance, including $p$ of size $1/L$ at every doubling, and no averaging over a line, plane or cone. This is stronger in the transverse sector than a separate uniform sum at each fixed $p$.

**Proof.** At $n$ in the indicated interval sum the error in (186) over spatial grid sites. A shell of Euclidean spacetime radius $D\ge L$ costs at most $C D^{-3}(e_D+|a(D)-a(L)|)$, where $e_D$ is its normalized supremum error. Indeed it has at most $C D^3$ spatial sites. After multiplication by $L^3$ these costs sum in both dyadic indices by the same geometric series with one jump of $a$ at a time as in (194). This works uniformly in $n,p$. The continuous spatial transform of $-\partial_n^2\partial_i\partial_j(n^2+|x|^2)^{-1}$ is $2\pi^2 r\,p_i p_j e^{-nr}$. For the scalar transform one can use (176) and its evaluation at $x=0$, which gives $2\pi/n^2$ before normalizing, together with the Fourier factor $(2\pi)^3$. The differentiated kernel and its transform are integrable. Periodize this transform at $p+2\pi k$ since these are the spatial samples. The sum has the prescribed grid Fourier coefficients by inversion. The terms with $k\ne0$ cost $C e^{-c n}$ uniformly for principal $p$. This proves (245).

**PROVED, a half-space estimate in operator norm.** Let $\mathcal P$ contain all links on or behind the time-zero plane. In grid units take deterministic vector coefficients $f_t(x)$ with
\[
  L\le t<2L,\quad
  \sum_{t,x}|f_t(x)|^2\le1,\qquad
         p^t\widehat f_t(p)=0 \quad\text{a.e. for each }t .
\]
Real coefficients suffice. Put $Z_f=\sum_{t,x,i} f_{t,i}(x)\tau_{m(t,x)}U_i$. For grid $\ell^2$ coefficients this is a well-defined $L^2$ limit by (79) and absolute summability, allowing the finite contact variance solely for its definition. The estimates are
\[
 \boxed{\displaystyle
    \sum_{L=8,16,\ldots} L^2
              \sup_{f}\|E[Z_f\mid\mathcal P]\|_2^2\le C P,\qquad
    \sum_{L=8,16,\ldots} L^3
              \sup_{\substack{f\\ \text{one time slice}}}
                   \|E[Z_f\mid\mathcal P]\|_2^2\le C P .}        \tag{246}
\]
Indeed reflection positivity bounds the variance by the reflected pair. Its matrix in spatial frequencies is $H_{s+t}(p)$ in the two time indices, with the minus sign from $U_i$. Plancherel and the transverse condition remove the leading term in (245). The error times $(\sum_t\|f_t\|_2)^2$ costs at most $L$ times the supremum error, or that error alone on a single slice. This proves (246). The same conclusion holds with the local difference condition $\sum_i\sin p_i\,\widehat f_{t,i}=0$, allowing compactly supported curls. Indeed the remaining dot against $p$ costs at most $C r^3|\widehat f_t|$, so the remaining multiplier is at most $C P r^7e^{-2Lr}\le C P L^{-7}$. Without either transverse condition one still has a single-scale bound $C P L^{-2}$ or $C P L^{-3}$ respectively, by the maximum of $r^3e^{-2Lr}$.

This controls in particular any test of retained wall patches with second moment one, before or after independent random deletion of any fraction, by conditioning and Cauchy–Schwarz. The whole wall is included. The gain over all scales is absolute. It is not a relative contraction bound on the surviving projection. Labeling $p$ itself “transverse to time” would be insufficient here. The extra cancellation in (246) requires a polarization perpendicular to the **spatial** momentum, not just nonzero spatial momentum.

**FAILED upgrade by normalizing the prediction.** A slowly changing state could have a tiny overlap with every one of these linear future probes. The quotient by its own predicted variance could then consume the entire bound in (246). In particular (246) is not a proof of fractional erasure in the setting of (140) of row 2752. Nor does it supply the size of the $N^{-4}$ signal in §44. It is a direct estimate of what the field transmits to the strongest allowed past test in these polarizations.

## 57. A massless check on both information estimates

**PROVED.** There is an obstruction even without a separate hidden tensor factor. In the massless four-dimensional real lattice Gaussian of §§21.5 and 44 take $W$ to be its time-zero field. Use the spatial vertex cube for the patch and the values on the neighbouring slices in place of the two steps of §55. This field has the area order in (293). On opposite slices at arbitrary delay $n$, even the **squares** of the field at any list of $N$ missing wall sites have conditional mutual information at least $c(1+n)^{-49}N$ given the retained wall. Thus the lower bound in (298), including the side of the inequality, can hold with substantial room for a gapless signal.

Here are the calculations. Write $2\cosh\omega=2+\lambda$ with $\lambda=\sum_{i=1}^3|e^{ip_i}-1|^2$, and $H$ for the Fourier multiplier $e^{-\omega}$. By the scalar difference equation, the spatial covariance at delay $j$ is $H^{|j|}/(2\sinh\omega)$ in multiplier notation. Indeed the geometric solution has unit jump of the discrete operator at zero. The zero-frequency singularity is integrable. Conditional on $W$, the two slices at $\pm n$ are independent Gaussian arrays each of mean $H^n W$ and covariance
\[
     \Sigma_n=(1-e^{-2n\omega})/(2\sinh\omega)
                       =\sum_{j=0}^{n-1}e^{-(2j+1)\omega}.
\]
Check their residual covariances against $W$ and each other as in §44. Thus $cI\le\Sigma_n\le nI$ and each point variance is bounded by the finite full variance. The wall covariance dominates $cI$. The scalar has no gap by its axial pair; the connected pair of its squares also has no exponential decay by Gaussian pairing.

### 57.1 A boundary area

The kernel of $H$ is the probability distribution of the horizontal position of a simple lattice walk starting one step above the wall on first hitting it. In fact taking the horizontal characteristic function gives the same bounded difference equation in positive heights with value one at zero, and boundedness fixes the geometric solution except at frequency zero where hitting is certain. For details, stop first at heights zero or $d\ge2$. The vertical walk with holding has mean exit time $4(d-1)$ by applying the difference operator to $4j(d-j)$. Finiteness follows also from a fixed positive chance of exit in each $d$ steps. The probability of exiting at the top is $1/d$ by the affine solution. The mean squared spatial displacement stopped also on first reaching spatial sup distance $d$ is at most the mean of the original exit time, by summing the conditional squared increments of the stopped walk. Thus the probability of such an excursion before vertical exit is $O(1/d)$. This proves the $\ell^1$ tail bound $C/d$ for the hitting kernel, since the top event costs $1/d$ too. Each spatial nearest neighbour has kernel entry at least $1/64$ by a two-step path.

Write $S$ now for the vertices of the spatial cube. Given $W_S$, the two neighbouring slices restricted to $S$ have common covariance $\Sigma_1|_S+Q$ and cross covariance $Q$, where $Q$ is the conditional covariance of $(HW)|_S$. At depth $d$ from the outside, $Q_{xx}\le C/(1+d)^2$ by subtracting the known part of the convolution, using the tail bound and bounded point variance. Hence $\operatorname{tr}Q\le C L^2$. Information with the whole wall is at most $C\operatorname{tr}Q$ by the determinant formula below.

Conversely $Q\ge c H_{S,S^c}H_{S,S^c}^*$. Indeed in predicting a scalar linear combination from $W_S$ the squared error is at least $c$ times the squared coefficient norm on the outside, by the lower bound for the wall covariance. Finite sums suffice by truncation in the absolutely summable kernel. Restrict both output slices to one spatial boundary face. On this face the latter Gram matrix has norm at most one and trace at least $c L^2$ by the fixed nearest-neighbour entry. Hence it has at least $c' L^2$ eigenvalues above a positive constant by the dimension of the face. After whitening the noise $\Sigma_1$ on these coordinates, the signal covariance still has that many eigenvalues above a positive constant by the variational principle. In eigenvalue $s$ the scalar information with the wall is $\log(1+s)/2$ and with the independent-noise second copy it is $-\log(1-(s/(1+s))^2)/2$. These follow by subtracting Gaussian entropies, obtained by integrating the log density, and using the two-by-two determinant. The first formula on the whole cube gives the stated upper bound since $\Sigma_1\ge cI$. The second on the face gives the lower bound in (293) for this massless example.

### 57.2 Neutral observations over the holes

Read $F_i^\pm=\cos(\phi_{\pm n,i})$, a function of the squared field. Its mean given the wall is $g_i=e^{-\Sigma_n(i,i)/2}\cos((H^nW)_i)$. The multiplier kernel at zero is at least $c(1+n)^{-3}$ by integrating on the frequency cube of radius $1/(1+n)$. Conditional on **all** other vertices of spacetime, one wall value is a normal of variance $1/8$ by the Laplacian identity of §44. For a normal of variance $s^2$ and arbitrary mean the variance of its cosine is at least $(1-e^{-s^2})^2/2$ by the characteristic function at one and two. Thus the lower bound in (296) is at least $a=c(1+n)^{-12}$ for any retained wall and any earlier upper observations in this list. Here $H^n$ has summable kernel by the walk description, so changing just the one missing value is legitimate.

Given the wall, revealing the full upper field on a set of $m$ earlier sites reduces the covariance of its Gaussian noise on the list by a positive matrix of rank at most $m$ bounded by $\Sigma_n$, hence of trace at most $nm$. The assertion follows by orthogonal projection onto the span of the $m$ Gaussian coordinates. For each cosine the conditional mean given these Gaussian coordinates is a function with Lipschitz constant at most one of that coordinate's projected part, by integrating the independent residual. Its variance is bounded by the projected variance by taking independent copies. Revealing only the earlier cosines can only reduce the sum of these variances. This proves the analogue of the left side of (300) with upper bound $nm/N$.

Now use the conditional covariance argument of §55.3 with unit test bounds. While $m\le c a^2 N/n$ the mean error on unread sites is at most $a/2$ for sufficiently small $c$. Each chosen site contributes at least $c'a^2$ nats. Take the first site even when the fraction gives less than one. This proves the claimed $c(1+n)^{-49} N$ lower bound. The example concerns the information in the **observed** massless field. It does not satisfy the SU(2) link equations. In particular the Wilson proofs still use more than a fixed list of two-point tests, as required by the obstructions in findings 82–83.

## 68. A uniform transition into a fixed energy interval from every low state

**PROVED on paper.** Return to the SU(2) Wilson law. Use the magnetic reading (343) and transfer of §§65–66 on **every** finite spatial rectangular torus of periods at least four or in any translation-invariant infinite-volume state. There are numerical $0<\eta<\rho<1$, $c,C>0$ such that for all $\beta\ge1$ and all finite real spatial arrays $z$,
\[
 \boxed{\begin{split}
     \|e^{H/2} Q(z)e^{-2H}\|&\le C |z|,\\
     c |z|^2\,\Pi_\eta
       &\ \le\ \Pi_\eta Q(z)\,\mathbf1_{[\rho,\rho^{-1}]}(H)
                       \,Q(z)\Pi_\eta
             \ \le\ C |z|^2\,\Pi_\eta .
 \end{split}}                                                    \tag{363}
\]
Here the inverse heat weight in the first line requires that the output lie in its domain, orthogonal also to the kernel of $P$. This is part of the assertion. The two lines together give an estimate for transitions both into a prescribed band and far above it. In particular, for every $v,w\ge0$,
\[
     \|\mathbf1_{\{H>4v+w\}} Q(z)\Pi_v\|
                        \le C e^{-w/2}|z|.                     \tag{364}
\]
The lower bound of (363) concerns the entire vector, with no normalization by the variance of a chosen starting state. Even a superposition chosen after specifying the array has the same floor. This does not prevent transitions with arbitrarily small positive energy.

### 68.1 A cost inside a strip with arbitrary end vectors

**PROVED.** Work in the probability wall space, conjugating the cylinder by $\Omega$ in finite spatial volume. Denote the walls by $W_j$. Given a list of at most $d$ different faces in a time strip from $a$ to $b$, with no tangential face in the two end walls, let $D_*$ now denote the sum of their normalized deficits. For $0\le\theta<1$,
\[
 E[|f(W_a)|\, e^{\theta D_*}\, |h(W_b)|]
             \le C_{d,\theta}\|f\|_2\|h\|_2.                   \tag{365}
\]
For the proof let $A$ be the operator with this inserted weight between the endpoints. It is bounded at fixed $\beta,d$ by the supremum of the weight and Cauchy–Schwarz. The adjoint is the reflected strip. By the Markov property of the **full** steps, $\langle1,(A^*A)^m1\rangle$ has the weight repeated in $2m$ successive reflected strips. No face occurs twice. Apply (200), putting $\theta$ on all cells incident to any of these faces. There are at most $8md$ cells. The homogeneous pressure increment is at most $C_\theta$ by the integrated one-face estimate in §65.3. This argument applies in the infinite state, and in finite spatial volume by first using a longer time circle and then the vacuum limit of §65.3. We obtain $\langle1,(A^*A)^m1\rangle\le C_{d,\theta}^{2m}$. The powers preserve nonnegativity. Dominate any bounded vector by its supremum times one, and use the spectral theorem and density as in §66.1. Thus $\|A\|\le C_{d,\theta}$. End vectors may be concentrated on arbitrarily rare events. The exclusion of tangential end faces matters when $\theta$ is close to one.

We will also use
\[
                    \|Q(z)P^{1/2}\|\le C|z|.                  \tag{366}
\]
For $|z|=1$ apply (351) to both signs of $\delta Q(z)$, in the equivalent form with $P^{1/2}$ on both sides of the exponential. Use the ordinary inequality $\delta^2 x^2\le e^{\delta x}+e^{-\delta x}$ for the multiplication variable. Rescale.

### 68.2 Moving an insertion between two nonconstant end vectors

**PROVED.** For individual readings $Q_e,Q_f$ with spatial link supports $S_e,S_f$, define the form
\[
  B_{fe}=P^2 Q_f P^{-1}Q_e P^2-P Q_e P Q_f P .
\]
Then
\[
      S_e\cap S_f=\varnothing\ \Longrightarrow\ B_{fe}=0,
            \qquad \|B_{fe}\|\le C .                           \tag{367}
\]
The first term is initially an inverse form on the indicated range. Both claims follow from conditional integration. Take $J_e$ from §65.3, at the step from $-1$ to zero. It is a past reading with
\[
     E[J_e-Q_e(1)\mid\text{all links off }S_e(0)]=0,\qquad
                 |J_e|\le C e^{15D_e/16},
\]
where $D_e$ counts the spatial faces incident to $S_e(0)$ and the mixed faces just before them. The same construction holds on the infinite wall by §§49–50. In the cylinder the vertical links are included with the step integrands of §1. Thus the conditional law used in (256) is exactly the finite-set Wilson law in both cases.

For an arbitrary end vector $h$, let $j_e(h)=E[h(W_{-1})J_e\mid W_0]$. At fixed $\beta$ this is in $L^2$ since $J_e$ is bounded. Testing the conditional equality against functions of $W_1$ gives
\[
                         P j_e(h)= Q_e P^2 h.                  \tag{368}
\]
There are **two steps** from the input at $-1$ to the reading at $1$. Thus $Q_e P^2 h$ has an actual preimage. Any kernel component of $j_e(h)$ drops out against $Q_f P^2 g$ by the same fact. Consequently
\[
 \langle g,B_{fe} h\rangle
    = E\big[\overline{g(W_2)}\, Q_f(0)
                     (J_e-Q_e(1))\,h(W_{-1})\big].              \tag{369}
\]
For the $J_e$ term condition the future on $W_0$. For the $Q_e(1)$ term multiply the three steps from $-1$ to $2$ in order. This explains the reversed order of $e,f$ in (367). Disjoint supports give zero by the conditional equality, even though both end vectors can depend on every spatial bond. For the other pairs the absolute insertion in (369) is bounded by $C e^{31D_*/32}$, where the fixed list includes all faces in $D_e$ and both shear stencils, counting a repeat only once. Indeed each shear is bounded by a constant times the sum of its normalized deficits by (343). The polynomial factors are absorbed in the remaining exponent. Every tangential face is interior to $[-1,2]$. Use (365) to prove (367).

Summing (367) gives the following estimate with its actual subtracted term,
\[
 \left\|P^2 Q(z) P^{-1} Q(z)P^2
                -P Q(z)P Q(z)P\right\|\le C |z|^2.             \tag{370}
\]
Only boundedly many supports meet each one, and $2|z_e z_f|\le z_e^2+z_f^2$. Equation (366) bounds the second operator by $C|z|^2$. Factoring the positive first one proves the first line of (363), and inserting the energy projections with their scalar exponential bounds proves (364). In particular the cancellation used for a vacuum scalar in (264) holds here as a **bounded operator difference** with two nonconstant end states. No high moment of an inverse exponential under an arbitrarily weighted wall marginal was assumed.

### 68.3 The shear fluctuates in any sufficiently low state

**PROVED.** Normalize $|z|=1$ and fix a unit $h\in\Pi_\eta L^2$ with $\eta$ to be chosen. Write $\sigma$ for the probability with density $|h(W_{-1})|^2$ relative to the stationary spacetime law. For integer $a,b$ in $[-2,2]$,
\[
 E\left|\,|h(W_{-1})|^2-\overline{h(W_a)}h(W_b)\right|
                  \le C\sqrt\eta .                            \tag{371}
\]
Indeed $E|h(W_i)-h(W_j)|^2=2\langle h,(1-P^{|i-j|})h\rangle\le 2|i-j|\eta$, and use Cauchy–Schwarz on the two replacements. No pointwise boundedness of $h$ is required.

Use a separated colour of the private pairs of §64.2 carrying at least $c_1$ of the squared coefficients. These pairs are spatial at time zero. Given their complement under $\sigma$, their conditional laws have not changed. The good event of §64.2 for a given pair has $\sigma$-probability at least $1/2$ for a sufficiently large **numerical** cap action bound $K$ and all sufficiently small $\eta$. Indeed the incident action at $q=r=v$ is bounded pointwise by a constant times the sum of the true incident deficits including the two positive squares, by the same chord argument. Its tail above $K$ under $\sigma$ costs at most $C\sqrt\eta+C e^{-cK}$ by (371) with $a=-2,b=2$ and (365). The list includes both adjacent mixed steps, all interior to that strip. Choose $K$ first and keep it fixed.

For each good pair with contribution $U$ of the form (348), conditional on the complement, there is a fixed $t_0>0$ such that
\[
                      |E e^{i t_0 U}|\le e^{-c_2 z_e^2} .      \tag{372}
\]
To check the possible separate terms of (348), take independent duplicates $q',r'$ of the two independent variables. Form the alternating sum over the four corners of the rectangle of values. This equals
\[
        \Delta U=\beta z_e\, P_v(q-q')\cdot P_v(r-r').
\]
All four variables simultaneously in their caps cost a conditional density lower bound by a positive multiple of uniform product cap law. There $|\Delta U|\le C|z_e|$, and the average of $(\Delta U)^2$ is at least $c z_e^2$ by the cap covariances. Thus $E|e^{it_0\Delta U}-1|^2\ge c z_e^2$ by choosing $t_0$ small since $|z_e|\le1$. On the other hand write the phase as the product of the four unit phases or conjugates. Replacing each by its common mean phase of modulus one, chosen as the normalized complex mean or one at zero mean, makes the product one. Telescoping and Cauchy–Schwarz bound the same squared error above by $32(1-|E e^{it_0U}|)$. This proves (372) without a derivative bound on the one-variable terms.

Conditional independence gives modulus at most $e^{-c_2 M}$ for the whole array, where $M$ is the sum of $z_e^2$ over good pairs of the colour. Since $0\le M\le1$ and $E_\sigma M\ge c_1/2$, the chord upper bound on this exponential gives $|E_\sigma e^{it_0 Q(z)}|\le1-c_3$. Use (371) with $a=b=0$ and decrease $\eta$ again. The elementary cosine inequality now gives
\[
              \|Q(z)h\|^2\ge
        2 t_0^{-2} E\big[|h(W_0)|^2(1-\cos(t_0 Q(z)))\big]
                    \ge c_4 .                                \tag{373}
\]
Using bounded phases in (371) avoids estimating an unbounded square by total variation.

Finally (349) gives squared norm at most $C(\rho+\eta)$ in $[0,\rho)$ for $\rho+\eta\le1$. The first line of (363) gives squared norm at most $C e^{4\eta-1/\rho}$ above $\rho^{-1}$, including zero contribution in the kernel. Choose $\rho$ small, with $\eta\le\rho/2$, so the sum is less than $c_4/2$. The upper bound follows from (366). This proves the second line of (363) simultaneously on all the stated spaces.

**PROVED, separated consequence.** For $n\ge0$ the norm squared $\|P^{n/2}Q(z)h\|^2$ is at least $c e^{-n/\rho}|z|^2$ on every unit input in this low band. Its successive ratios lie in $[c',1]$ by the first step, (366) and log convexity. In particular a nonzero signed combination cannot be invisible at the next layer in any such state. These are lower limits on the size of the signal. A lower limit of this kind cannot exclude a much larger, slowly decaying tail.

## 69. A square-root time bound for the ordinary plaquette energies

**PROVED on paper.** Use exactly the two geometries and range of couplings of §68. Put
\[
      A=A(z)=\sum_{p\ {\rm spatial}} z_p\beta S_p,\qquad
      |z|^2=\sum_p z_p^2 ,
\]
with arbitrary real coefficients of finite support on distinct squares. One can also subtract any constant from $A$. This is the ordinary Wilson energy, with **no difference of orientations, shear symmetry, spatial cancellation or pressure regularity**. For every integer $n\ge2$,
\[
 \boxed{\begin{split}
 \|P^{-1/2}[A,P]P\|&\le C |z|,\\
 \|[A,P^n]\|&\le C\sqrt n\, |z|,\\
 \|(1-P)^{1/2} e^{it A}P h\|
      &\le \|(1-P)^{1/2} P h\|+C |t|\,|z|\,\|h\|
                             \qquad(t\in\mathbb R).
 \end{split}}                                                   \tag{374}
\]
The commutator in the second line measures the change of the actual array between the two ends of the heat step when tested against arbitrary end vectors. The first line includes orthogonality to the kernel as in (363). A related positive estimate on the actual fields is
\[
  E\big[|g(W_{-1})|\,|h(W_2)|\,(A(W_1)-A(W_0))^2\big]
                    \le C |z|^2 \|g\|_2\|h\|_2 .                \tag{375}
\]
This weighted estimate allows both exterior laws to be biased simultaneously. For events of probabilities $p,q$ at the two ends, the bound on the joint *unnormalized* expectation is $C|z|^2\sqrt{pq}$. Dividing by the joint probability can still cost a large factor.

### 69.1 The positive square and the nonnegative kernel

**PROVED.** Apply (367)–(370) with each $Q_e$ replaced by a single uncentered $\beta S_p$. The identity uses (258) for one next-slice deficit, exactly the case of (263) before centering. The bounded count of overlapping supports applies, and (365) is unchanged. Hence
\[
             \|B\|\le C|z|^2,\qquad
       B=P^2 A P^{-1} A P^2-P A P A P .
\]
Here (366) may no longer be used. Neither term has to be small. Set $D=P^{-1/2}(A P^2-P A P)$. By (368) the first vector has an actual preimage, so expanding the square is valid. It gives
\[
     B=D^*D+K,\qquad
     K=P(A^2P+P A^2-2A P A)P.                                 \tag{376}
\]
Indeed the cross products are $P^2 A^2 P$ and $P A^2 P^2$. If $P$ has a kernel, the range in (368) removes the extra spectral projection in these products. The kernel of $K$ in the probability representation is the inserted square in (375). Thus it preserves nonnegativity, even though $K$ need not be positive as a quadratic form on all vectors. For any complex $h$,
\[
    |\langle h,K h\rangle|
         \le \langle |h|,K |h|\rangle
         \le \langle |h|,B |h|\rangle
         \le C |z|^2\|h\|^2 .
\]
Self-adjointness bounds the norm of $K$, proving (375). Subtracting it in (376) bounds $D^*D$ and proves the first line of (374). This argument also proves the same estimates for (343). The polynomial estimate (258) and the local cancellation (369) are the two places specific to the Wilson insertion.

### 69.2 Removing the time count

**PROVED.** For an arbitrary vector $h$ put $a=\|(1-P)^{1/2} P h\|$ and $L=P\,i[P,A]P$. By (375) and the scalar remainder $|e^{ix}-1-ix|\le x^2/2$,
\[
 0\le \|(1-P)^{1/2} e^{it A} P h\|^2
        =a^2-t\langle h,Lh\rangle +R(t),\qquad
                   |R(t)|\le C t^2|z|^2\|h\|^2.                \tag{377}
\]
Indeed the phase inside the step between $0$ and $1$ is $e^{it(A_1-A_0)}$, with the two unmodified outer steps. The quadratic upper polynomial must stay nonnegative for either sign and every $t$. Its discriminant gives
\[
        |\langle h,Lh\rangle|\le C |z|\,\|h\|\,
                                      \|(1-P)^{1/2}P h\| .    \tag{378}
\]
Putting this back in (377) gives the last line of (374), by majorizing by a perfect square.

In the expansion $[A,P^n]=\sum_{j=0}^{n-1}P^j[A,P]P^{n-1-j}$ the end terms cost $C|z|$ by the first line of (374) and adjunction. For $1\le j\le n-2$ test against unit $g,h$ and polarize (378) on $P^{j-1}g,P^{n-2-j}h$. The norms cost one and the energy factors cost $C j^{-1/2}$ and $C(n-1-j)^{-1/2}$, since $\sup_{0\le x\le1}(1-x)x^{2j}\le C/j$. The sum is at most $C\sqrt n$. This proves (374) without a bound on $A$ applied to a low-energy vector.

**PROVED, transitions across separated energies.** For $0\le r<s$, writing $\Pi_{[s,\infty]}$ for the high spectral projection including the kernel,
\[
 \boxed{\displaystyle
   \|\Pi_{[s,\infty]} A\Pi_r\|
      \le C |z|\,\min\left\{
       \inf_{n\in\mathbb Z,\ n\ge2}\frac{\sqrt n}{e^{-nr}-e^{-ns}},
        \frac{e^{2r-s/2}}{1-e^{-(s-r)}}\right\}.}               \tag{379}
\]
In particular this costs $C |z|/\sqrt s$ for $0\le r\le s/2$, $s\le1$, by $n=\lceil 2/s\rceil$. For $0\le r<s\le1$ it costs at most $C |z|\sqrt s/(s-r)$ by the same choice.

To prove it write $X=\Pi_{[s,\infty]} A\Pi_r$ and use $P_+,P_-$ restricted to the high and low spaces. Then $X P_-^n-P_+^n X$ is bounded by the commutator in (374). Multiply on the right by $P_-^{-n}$ and solve by a geometric series with ratio at most $e^{-n(s-r)}$. This gives the first price. For $n=1$ the first line of (374) bounds $(X P_--P_+ X)P_-$ by $C e^{-s/2}|z|$. Two powers of $P_-^{-1}$ and the same series give the second price. In particular no bound on scalar correlations at one prescribed coupling has been inferred from a coupling average.

**FAILED upgrade.** The geometric series does not invert on energy pairs with equal energies. A term commuting with $P$ would escape this entire last calculation. The bound $C |z|/\sqrt s$ as $s$ decreases is consistent with a large variance, and even with no uniform bound on that variance. A scalar susceptibility bound at every $\beta$ is still open here.

## 70. A repeatable step for a positive squared change of the field

**PROVED on paper.** In (375) the central time interval can have **any** integer length $n\ge1$ at linear cost, with arbitrary weights at both ends. Explicitly,
\[
 \boxed{\displaystyle
 E\!\left[ |g(W_{-1})|\,|h(W_{n+1})|
          \left(\sum_p z_p\,\beta
                   [W_p(W_0)-W_p(W_n)]\right)^2\right]
              \le C n |z|^2\,\|g\|_2\|h\|_2 .}                \tag{380}
\]
Here $W_p$ is half the plaquette trace and $W_j$ denotes the whole wall at time $j$. Both weights can use that entire wall, or the entire exterior on the corresponding side by first conditioning on its wall. In particular (380) bounds the integral of the **square**, including paths with large positive and negative excursions, for any spread and any signs of the normalized energies. Taking $g=h=1$ alone would also follow from (262) and the spectral theorem.

Define $K_n=P[A,[A,P^n]]P$. Its inserted kernel is the nonnegative squared difference in (380). Expand the double commutator of the product $P^n P^n$ to get
\[
 \boxed{\displaystyle
     K_{2n}=K_n P^n+P^n K_n
                  -2\big([A,P^n]P\big)^*\big([A,P^n]P\big),
            \qquad \|K_{2n}\|\le 2\|K_n\|.}                    \tag{381}
\]
Indeed the ordinary product rule gives $+2P[A,P^n]^2P$, and the commutator is skew-adjoint. Thus the quadratic form of $K_{2n}$ is bounded above by $2\|K_n\|$ on unit vectors. The modulus of every quadratic form is bounded by the form on the absolute value of its input, by the nonnegative inserted kernel. This proves the norm bound, including for vectors of either sign. Equation (376) supplies $\|K_1\|\le C |z|^2$ uniformly. There is no smallness condition for taking the next doubling.

For arbitrary $n$ partition the interval into distinct dyadic lengths from its binary expansion. Use the triangle inequality for the norm in the measure with density $|g(W_{-1})|\,|h(W_{n+1})|$. On each subinterval the two weights propagate to one step outside it by powers of $P$ with no increase in norm, by (247). The square roots of the lengths sum to at most $(1-2^{-1/2})^{-1}\sqrt n$. Squaring proves (380).

**PROVED, an additional sum across scales.** For every real nonnegative $g$ with $\|g\|_2=1$ and any $m\ge0$, take $n=2^j$. Equation (381) has an exact gain term. If $Pg=g$, it gives
\[
         \sum_{j=0}^m 2^{-j}\|[A,P^{2^j}]g\|_2^2
                              \le C |z|^2 .                    \tag{382}
\]
Indeed divide the identity by $2n$, evaluate at $g$ and telescope, dropping the nonnegative last inserted square. More generally for $g$ of either sign, real or complex, of unit norm with energy support $[0,u]$ and $2^m u\le1$,
\[
              \sum_{j=0}^m 2^{-j}
                   \|[A,P^{2^j}]P g\|_2^2\le C |z|^2 .         \tag{383}
\]
The error at each step is $\operatorname{Re}\langle g,K_n(P^n-I)g\rangle/n$, bounded by $C |z|^2 n u$ using (380). The geometric sum of errors and both endpoints are bounded by the same order, proving (383). This estimate uses the same state over a growing list of observation times. For a single nonzero array and a unit vector of such low energy, the number of these scales with $\|[A,P^n]P g\|\ge\epsilon\sqrt n\,|z|$ is at most $C/\epsilon^2$. There is no specification of where the exceptional scales occur.

**Scope.** Equations (380)–(381) are an all-size bound and a doubling rule in the ordinary isotropic theory, including at $g_{\rm bare}=1$ with $\beta=4/g_{\rm bare}^2$. For a spatial cube of side $n$ with one fixed orientation and coefficients all one, (380) costs order $n^4$. Its square root grows like $n^2$ for the raw sum. Uniformity in the bare parameter has not removed that power. Even the gain (383) could occur entirely below the length needed for a physical comparison.

## 71. The phase of an arbitrary magnetic energy array sees a fixed band

**PROVED on paper.** Under the same assumptions as in §69, there are numerical $t_*>0$, $0<\eta<\rho<1$ and $c>0$ such that for every $|z|=1$ and every unit $h$ in the energy interval $[0,\eta]$,
\[
     \boxed{\displaystyle
        \|\mathbf1_{[\rho,\rho^{-1}]}(H)
                         e^{it_* A(z)}h\|\ \ge c .}             \tag{384}
\]
Multiplication by this ordinary phase is unitary. It allows the uncentered sum, even if the response of its zero-frequency part is very large. The phase in (384) is a fixed nonlinear observation of the **whole** sum. In particular this does not assert the lower bound for $A(z)h$ itself in an arbitrary excited state.

### 71.1 The modulus lost in one step

**PROVED.** Put $V_t=e^{it A}$. For all $|t|\le t_0$ with a fixed positive $t_0$, and $h$ as above, we claim
\[
          1-\langle V_t h,P V_t h\rangle
                             \ge c_0 t^2-C\sqrt\eta.            \tag{385}
\]
Indeed the step has weight $\overline{h(W_0)}h(W_1)$ times $e^{it(A_1-A_0)}$. Replace the weight by $|h(W_{-1})|^2$ by (371). Use the same separated colour of two sides of each spatial square at time zero as in §50.1, carrying at least a numerical fraction of the coefficient squares. Conditional on the complement its pairs are independent and the phase separates. For each pair the signed energy change is
$\pm z_p\beta v^t O w + f(v)+k(w)+\mathrm{constant}$.
The two variables in this pair may interact. The conditional cap domination of §50.1 only requires the minimum of their incident action to be at most $K$. Its failure has probability at most $C\sqrt\eta+C e^{-cK}$ under the replaced law by (371) and (365), since this minimum is bounded above by the actual incident action. The same numerical $K$ suffices for all pairs and small enough $\eta$.

On the good event take four corners using two independent copies **under the uniform product cap law**. The alternating sum is $\pm z_p\beta(v-v')^t O(w-w')$. Its absolute value is bounded by $C|z_p|$, and its second moment is at least $c z_p^2$ by the intersecting tangent planes in §50.1. The four-phase argument of (372) now compares each individual squared phase deviation from the fixed phase of the **true conditional mean** to its expectation under the true law by cap domination. Each corner has the product cap law, so no independence of the two variables under the true pair law was used. It follows that the conditional modulus is at most $\exp(-c t^2 z_p^2)$ for $|t|\le t_0$. Take the product over the colour and use the chord bound for the exponential of the good weight as after (372). This proves (385).

### 71.2 Avoiding a jump entirely into arbitrarily high energies

**PROVED.** The following estimates use (374) and (379) and hold in operator norm. For $0\le a<b$, use $R_b=\mathbf1_{(b,\infty]}(H)$. Then
\[
        \|R_b V_s\Pi_a\|\le C_{a,b}|s|,\qquad
        C_{a,b}=\frac{C}{e^{-2a}-e^{-2b}}.                    \tag{386}
\]
Indeed $\|[P^2,V_s]\|\le C|s|$ by integration of the unitary derivative with $[P^2,A]$ bounded. Solve the same two-space equation as in (379). For $M\ge4$ we have the sharper estimate
\[
            \|R_M V_t\Pi_\eta\|
                 \le C e^{-M/4}|t|+C_M t^2,\qquad \eta\le1/2.  \tag{387}
\]
To see this write $J=[P^2,A]$. Its norm is numerical and
$\|R_{M/2}J\Pi_1\|\le C e^{-M/4}$
by (379) on the two terms of the commutator. In the integral for $R_M[P^2,V_t]\Pi_\eta$ the integrand up to a unit scalar is
\[
                      R_M V_{t-s} J V_s\Pi_\eta.
\]
The part above energy one just before $J$ costs $C |s|$ by (386). On the other part keep the output of $J$ above $M/2$ at the cost just proved. Its remaining output costs $C_M |t-s|$ to reach above $M$, again by (386). Integrate and divide by $e^{-2\eta}-e^{-2M}$ using the same geometric series. This proves (387). All differentiations are at fixed $\beta$ and finite array, where $A$ is bounded. The final constants have no dependence on that bound.

Choose $M$ large enough that the first coefficient of (387) is at most $\sqrt{c_0}/8$, then $0<t_*\le t_0$ small enough for the second term to cost at most $\sqrt{c_0}\,t_*/8$. Choose $\rho$ with $\rho\le1/M$ and $\rho<c_0 t_*^2/8$, then $\eta<\rho$ small enough for the error in (385) to be at most $c_0 t_*^2/4$ and for the cap argument. The contribution of energies below $\rho$ to $1-\langle V_{t_*}h,P V_{t_*}h\rangle$ is at most $\rho$, and of energies above $M$ at most $c_0 t_*^2/16$. The remaining norm squared is at least $c_0 t_*^2/2$. This proves (384).

**FAILED spectral inference.** A nonvanishing proportion of each of these particular phase vectors moves to energies bounded away from zero in lattice units. It is possible for another portion to have small positive energies. A common scale $[\rho,\rho^{-1}]$ in these estimates actually moves to infinite energies under refinement at fixed physical units. There is no argument here to transfer its floor to the surviving low component after each change of scale.

## 72. Varying the measured array independently at every step

**PROVED on paper.** In the same isotropic Wilson laws, on every cylinder of §65 and on the full infinite lattice, let $z_{jp}$ be **any** real finite list, $0\le j<n$. Write $A_j=\sum_p z_{jp}\beta S_p$ as a wall function. Use the actual field difference
\[
    X=\sum_{j=0}^{n-1}\left(A_j(W_{j+1})-A_j(W_j)\right),
                 \qquad Z^2=\sum_{j,p}z_{jp}^2 .
\]
Then for arbitrary square-integrable end readings of the whole exteriors through time $-1$ and from time $n+1$ on,
\[
             \boxed{\displaystyle
              E[|g|\,|h|\,X^2]\le C Z^2\,\|g\|_2\|h\|_2 .}      \tag{388}
\]
Every constant here is numerical throughout $\beta\ge1$. In particular (380) holds for a moving support with the sum of the separate squared norms on the right. The bound still counts an array only once even when some columns occur in every layer and others on a sparse list of layers. Adding estimates on the individual increments by the norm triangle inequality would spend up to $n Z^2$.

Here is a derivation that handles all cross terms. Write $G=(1-P)^{1/2}$, $T_j=[P,A_j]$, $C_j=P T_j P$ and $a_j=|z_j|$. The input from §69 is
\[
 \begin{split}
    \|P T_j\|+\|T_j P\|&\le C a_j,\\
    |\langle u,C_j v\rangle|&\le C a_j
          \big(\|G u\|\|v\|+\|u\|\|G v\|\big).                 
 \end{split}                                                    \tag{389}
\]
For the second line use (378) on the sums and differences of **unit** vectors with the two relative phases, then rescale. Indeed $\|GPu\|\le\|Gu\|$. The skew sign and the same inequality hold for the adjoint. The proof uses no inverse of $G$ on an invariant subspace.

Condition the absolute end readings onto their walls using (247) and denote the resulting nonnegative unit-ball vectors again by $g,h$, after normalization. The diagonal terms of the square are bounded by $C\sum a_j^2$ by (375) after propagating both exterior weights. For $i<j$ the cross expectation before its factor two is
\[
       \langle P^{i+1} g,T_i P^{j-i-1}T_j P^{n-j}h\rangle .
\]
Indeed the one-step insertion kernel is $P A_i-A_i P$, including its sign. For $j-i=1,2$ apply the first line of (389) at the external sides. These pairs together cost at most $C Z^2$. For $j-i\ge3$ write $u_i=P^i g$ and $v_j=P^{n-1-j}h$. The cross expectation becomes
\[
                   \langle u_i,C_i P^{j-i-3} C_j v_j\rangle .
\]
We keep the sum over $i$ **inside** this pairing.

Put $w_{-1}=0$, $w_i=P w_{i-1}+C_i^*u_i$ for $0\le i<n$. The following finite estimate is the useful time propagation rule:
\[
       \max_{-1\le i<n}\|w_i\|^2+
            \sum_{i=0}^{n-1}\|G w_{i-1}\|^2\le C Z^2 .         \tag{390}
\]
In detail $\|P w\|^2\le\|w\|^2-\|G w\|^2$ by $0\le P\le1$. On expanding the square in the recursion, the mixed term is bounded by
$C a_i(\|G w_{i-1}\|+\|G u_i\|\|w_{i-1}\|)$
by (389), since $\|u_i\|\le1$. The first part costs at most $\|G w_{i-1}\|^2/2+C'a_i^2$, and the pure source term costs $C a_i^2$. Sum up to any $k<n$, with $M=\max_i\|w_i\|$. Since $\sum\|G u_i\|^2\le\|g\|^2\le1$ by the same scalar inequality, this gives
\[
      \|w_k\|^2+\tfrac12\sum_{i=0}^k\|G w_{i-1}\|^2
                         \le C Z^2+C Z M .
\]
First choose a maximizing index to bound $M$, then take $k=n-1$. This proves (390).

Now the sum of all the remaining cross expectations is $\sum_{j=3}^{n-1}\langle w_{j-3},C_j v_j\rangle$. Its absolute value is bounded by
\[
      C\sum_{j=3}^{n-1}a_j
               \left(\|G w_{j-3}\|+M\|G v_j\|\right)
                            \le C' Z^2
\]
by (389), (390), Cauchy–Schwarz and $\sum\|G v_j\|^2\le1$. This proves (388). The argument estimates the ordinary square of the full measured change, without a sum of absolute two-point functions.

**PROVED, bounded response from both exteriors at once.** For any $n$, and fixed $g,h$ of norm at most one as in (388), set
\[
                  d_{jp}=E[\overline g\,h\,\beta
                      (S_p(W_{j+1})-S_p(W_j))].
\]
Then $\sum_{j,p}|d_{jp}|^2\le C$. Test the sum against real coefficients and use (388) and $E|g h|\le1$, separating real and imaginary parts. Finite spatial sublists suffice. Both exterior observables may depend on $n$.

**PROVED, what the variance lower bound counts.** With $z_{-1,p}=z_{n,p}=0$,
\[
    c\sum_{j=0}^n\sum_p |z_{j-1,p}-z_{jp}|^2
           \ \le\ E X^2\ \le\ C\sum_{j=0}^{n-1}\sum_p z_{jp}^2 . \tag{391}
\]
The mean is zero by stationarity. Group the terms of $X$ at each wall. Apply the pair and colour proof of §50.1 in **spacetime**, separating the colours also in the time direction to avoid pairs in a common mixed face. Each selected pair still occurs together in just one measured square. The cap event again has probability bounded below by the unweighted local moment from §65.3. This gives the lower bound. Along a constant array the lower bound counts only the two ends. It does not grow linearly with separation.

**PROVED, an all-direction consequence on the infinite lattice.** In (388) one may choose any axis transverse to each plaquette plane as time, grouping a list with different choices into at most four separate lists. With end weights one this gives, by the square inequality,
\[
       E\left|\sum_{p,j:\, j\perp p} b_{pj}\beta
                    (S_{p+e_j}-S_p)\right|^2
                         \le C\sum_{p,j}|b_{pj}|^2 .             \tag{392}
\]
For a fixed plane this bounds the variance of its energy smeared against a transverse lattice divergence by the squared norm of the current, uniformly in its tangential coordinates. The exterior estimate (388) retains one common choice of time. On a cylinder we used its infinite direction for this choice.

## 73. The six elementary energies at all four-momenta

**PROVED on paper.** This section concerns the original four-dimensional SU(2) Wilson law. Index a face by its plane $a$ (one of six unoriented coordinate planes) and lower corner $x$. Let $B_a(x)=\beta S_{a,x}$ without any averaging. Write $\mathcal I$ for translation-invariant events and $b_a(x)=B_a(x)-E[B_a(x)\mid\mathcal I]$. Use normalized Fourier Haar $dk$ and
\[
                \ell(k)=4\sum_{j=1}^4 \sin^2(k_j/2).
\]
For **every** translation-invariant Gibbs state at **each** $\beta\ge1$ take $r_\beta=1$. For every infinite-volume limit of periodic tori at that coupling one may take, for any fixed $0<\epsilon<1$,
\[
                          r_\beta=\beta^{-1+\epsilon}
\]
with constants depending only on $\epsilon$. In the latter case all four periods go to infinity first. For every finite spacetime list $f_a(x)$ of complex coefficients,
\[
 \boxed{\begin{split}
 c\sum_{a,x}|f_a(x)|^2
       &\le E\left|\sum_{a,x} f_a(x)b_a(x)\right|^2\\
       &\le C_\epsilon\left[
       \sum_{a,x}|f_a(x)|^2+r_\beta
         \int\frac{|\sum_a\widehat f_a(k)|^2}{\ell(k)}\,dk
                           \right].
 \end{split}}                                                   \tag{393}
\]
In particular the matrix spectral density of the six readings exists, dominates $c I$, and is bounded above by $C_\epsilon(I+r_\beta\,\mathbf1\mathbf1^t/\ell(k))$ almost everywhere. The possible singular term is confined to one specified direction in the six coefficients. Every transverse **or tangential** unit difference, in any of the six energies, has a bounded spacetime covariance operator. No coupling is discarded. A regular pressure derivative is unnecessary.

For periodic limits we also have, writing $d=|x|_\infty$,
\[
 \boxed{\displaystyle
       |E[b_a(0)b_c(x)]|
        \le C_\epsilon\left[(1+d)^{-8}
                +\beta^{-1+\epsilon}(1+d)^{-2}\right] .}       \tag{394}
\]
In these limits the centered fields $B_a-E B_a$ may in addition have a common invariant random constant of variance at most $C/\beta$. It is absent in an ergodic state. In particular if $V_N$ is the sum in a four-cube of side $N$ of one $b_a$, then
\[
           c\le E|N^{-2} V_N|^2
                        \le C_\epsilon (1+\beta^{-1+\epsilon}N^2).
                                                               \tag{395}
\]
For a single energy this keeps the volume order of the variance up to $N\le\beta^{(1-\epsilon)/2}$, at **all** couplings on the stated periodic-limit branch. It controls only that order, without concentration of the variance at nonzero separation. The elementary spatial plaquettes are allowed to overlap and the test in (393) may depend on the coupling. Equations (388) and (393) have different strengths. Only the former allows both unrestricted exterior weights.

### 73.1 Removing the invariant part before using the local errors

**PROVED.** For the periodic-limit improvement take $\alpha=(1-\epsilon)/3$, $R=\lfloor\beta^\alpha\rfloor$, $m_0$ the largest power of two at most $\sqrt R$. We work at large enough $\beta$ that $m_0\ge 2$ and absorb smaller $\beta$ into the constants. First use a single site average $V_a$ from §36.3. The replacement (132) before its sign projection holds for this normalized action average too. To see exactly where its use differs, at any of the four faces take the scalar dot of its two copies of the scaled imaginary part, divided by two, adding $\beta S_p^2/2$ to recover $\beta S_p$. This last variable costs $C/\beta$ in second norm by (100). The two changes of radius in §28.4 use just this dot product. In the first force integration the constant incidence pairs to zero against the **centered exterior test**, irrespective of the exchange sign. The three error estimates following (132) use only the two factors and the bounded paths. The fourth norms of the two terminal averages cost $C_\alpha L^{-2}$ apiece by (131). Thus they give (132) for each summand, and we average and project all terms to be even about the site in each axis. These parities leave $V_a$ fixed. No odd exchange has been used in this replacement.

Write $U^\circ=U-E[U\mid\mathcal I]$. The replacement in a covariance also holds for the pair with the invariant plateau removed. Indeed any invariant $L^2$ test can be approximated by local functions and each approximation translated arbitrarily far from the chart without changing its error in norm. Hence the centered replacement has the same projection on invariant tests as the original centered reading. This argument permits successive replacement of both ends with the invariant contributions subtracted.

For coordinate-even local terms of radii $s,t\ge1$, at $d\ge 8\max(s,t)$ the analogue of (133) is
\[
      |E[U^\circ\,\tau_x V^\circ]|
                   \le C d^{-2} s t\,\|U\|_2\|V\|_2 .           \tag{396}
\]
Use the scalar estimate at the start of §35.1 at the two grid spacings $2s,2t$ separately. It needs just the four coordinate parities for the preliminary second power, as in §36.3. Intermediate axial separations use monotonicity of the plateau-subtracted transfer pair. Split the transfer in a largest direction as in (133), now subtracting the invariant projection in the reflection space. This proves (396).

For $d$ large take $L$ dyadic comparable to $\min(d,m_0)$ divided by the fixed large support constant of §28.4. If $d>\sqrt R$ simply use the replacement at the terminal available radius, since its identity is valid against every more distant test. Summing the norms in (132) with one power of their support radius gives at either end at most
\[
                C_\alpha\left[L^{-3}
                    +(1+\log L)/\sqrt\beta\right]
                      \le C_\alpha' L^{-3}.                    \tag{397}
\]
Indeed $L\le\beta^{\alpha/2}$ and $3\alpha<1$. Thus (396) gives the bound $C_\alpha d^{-2}\min(d,m_0)^{-6}$ on each such pair. Bounded separations use the local moments. This proves (394) for the site averages since $m_0^{-6}\le C_\epsilon \beta^{-1+\epsilon}$. For the raw face, in any coordinate transfer the squared averaging multiplier is bounded below at low energies by §36.3, after removing the same plateau. More explicitly the factors in its own axes are $\cos^2(p_l/2)$ for tangential shifts and $(2+e^E+e^{-E})/4$ for a normal shift at axial separation at least two. High energies cost an exponentially decreasing error by reserving the first step. Hence the same estimate holds on every raw axial pair. Apply the final reflected Cauchy–Schwarz of §36.3 in a largest coordinate to obtain (394) with arbitrary two planes. In (108) the limit of the axial centered pair as the separation tends to infinity is the variance of its invariant projection by PH1, so this variance is at most $C/\beta$. The projections agree for all six planes by the exchange differences of §36.3 and translation invariance. This proves the assertion about the possible extra term.

### 73.2 Uniform control of each energy band at every spatial frequency

**PROVED.** Choose a time axis outside one plane $a$, and consider its raw $b_a$ on a spatial wall. Let $\mu(dE,dp)$ be the joint wall spectral measure on energy and spatial momentum. Here $p$ has three coordinates. There is no atom at $E=0$ after the invariant projection. By (262),
\[
                 \int(1-e^{-2E})\,\mu(dE,dp)\le C\,dp.          \tag{398}
\]
Indeed test $\langle f,(1-P^2)f\rangle$ on all spatial trigonometric polynomials using $1-\lambda^2\le\lambda^{-1}-\lambda$ and the upper bound in (262). An inverse on the raw centered vector is available there, and the invariant subtraction does not affect this form. Thus $\mu=\mu_p(dE)dp$ and in particular all energies above any fixed positive threshold have uniformly bounded mass per $p$.

In periodic limits one can sharpen the small energies as follows for dyadic $2\le m\le m_0$:
\[
          \int_{0<E\le 1/m} E\,\mu_p(dE)
                                 \le C_\epsilon m^{-6}
                          \qquad\text{for a.e. }p.              \tag{399}
\]
First take $V_a^\circ$ instead of $b_a$, with spectral measure $\mu^V$. Its maximum plateau-subtracted axial pair at grid spacing $m$ is bounded by $C_\epsilon m^{-8}$ by §73.1. Apply (82) as in §35.1. The shifted grid measure is the pushforward of $e^{-mE}\mu^V$ to $(e^{-mE},mp\bmod 2\pi)$ since the original observation is on a wall. Retain one of the $m^3$ preimages at a time, by positivity, just as in (121). This gives
\[
       \int (1-e^{-mE})e^{-mE}\,\mu_p^V(dE)
                           \le C_\epsilon m^3 m^{-8}.
\]
On the indicated range the multiplier dominates $c m E$. Averaging the original face into $V_a$ multiplies its measure by the two spatial cosine squares. Both are bounded below there by the carrier of §66.2. This proves (399). The factor $m^3$, rather than a four-dimensional volume, comes from the three transverse coordinates.

For $k=(\theta,p)$ the scalar spacetime density of this face is
\[
                 F_a(k)=\int
       \frac{1-e^{-2E}}{(1-e^{-E})^2+2e^{-E}(1-\cos\theta)}
                                             \,\mu_p(dE).      \tag{400}
\]
For $E=\infty$ use one as the integrand. The scalar kernel has integral one in $\theta$ and the correct time Fourier coefficients by the geometric series. On $E\le1$ it is bounded by $C E/(E^2+\theta^2)$, which is at most $C E/\ell(k)$ by the carrier. For arbitrary states (398) proves $F_a\le C(1+1/\ell(k))$. For periodic limits bound $0<E\le1/m_0$ by (399) at $m_0$. On $1/(2m)<E\le1/m$ for the smaller dyadic $m\ge2$, bound the kernel by $C m^2 E$ and pay $C_\epsilon m^{-4}$ by (399). All remaining energies use (398). Summing gives
\[
                    F_a(k)\le C_\epsilon
                              [1+r_\beta/\ell(k)].             \tag{401}
\]
In particular this bound survives multiplication by any squared unit difference with a uniform constant. Bounding the absolute values of position coefficients in (394) and summing them without the energy and momentum argument would not justify (401).

### 73.3 The matrix and the lower bound

**PROVED.** Each $b_a-V_a^\circ$ is a sum of unit differences of translates of $b_a$ with bounded coefficients, so has bounded density by (401). Each $V_a^\circ-V_c^\circ$ has bounded density by the absolute sixth-power estimate of §36.3, which uses no regularity of the pressure. Thus $b_a-b_c$ has bounded density. Subtract one reference plane from all the others and apply (401) to the common plane with coefficient $\sum_a f_a$. The square inequality gives the upper part of (393).

For the lower bound use the two-side argument of §50.1 on all the measured squares in spacetime, choosing a pair of adjacent sides for each one. The only face containing both is that square. To upper bound the conditional normalizer, keep two other faces each using just one free link, going in a direction outside the measured plane. Their two separate one-link integrals cost $C\beta^{-3}$ together. The good-event and cap proofs in §50.1 now give the uniform conditional variance on a suitable separated colour. The invariant projection subtracted from the sum is measurable in the complement of the finitely many free links by the translated-approximation argument of §73.1. Thus the same lower bound holds with the projection subtracted. Use real and imaginary parts for complex arrays. This proves (393), and the density formulation follows by testing trigonometric polynomials and polarization. Finally for the indicator of $N^4$ sites, bound its transform by $N^4$ on $|k|\le1/N$ and use Parseval with $\ell(k)^{-1}\le C N^2$ on the complement. The integral term is at most $C N^6$, proving (395).

**FAILED extrapolation.** A coefficient tending to zero on a possible massless term does not give a uniform bound on that term at physical momenta tending rapidly to zero. The estimate at fixed nonzero $\beta$ still allows an arbitrarily long tail. At the endpoint $\epsilon=0$ the logarithm in (397) and the fixed number of iterations in §28.3 are both obstructions to this proof.

## 74. Removing the periodic-limit qualification

**PROVED on paper.** The improved choice $r_\beta=\beta^{-1+\epsilon}$ in (393), the pair bound (394), the possible plateau variance bound $C/\beta$ and (395) in fact hold in **every translation-invariant SU(2) Wilson Gibbs state** at each $\beta\ge1$. We need the large rectangle input of §28 in such states. Passing a single expectation from a torus limit would not suffice. Here is a stronger version of this input with two arbitrary exterior weights.

For a coordinate rectangle $D$ of any positive integer sides $w,t$, use the $t$ direction as time and its end walls as $0,t$. For arbitrary $L^2$ readings $g,h$ of the closed exterior halves through these two walls, respectively,
\[
 \boxed{\displaystyle
       E\left[ |g|\,|h|\,\exp\left(\frac{c\beta}{wt}
                   (1-\operatorname{Re}U_{\partial D})\right)\right]
                             \le C \|g\|_2\|h\|_2 .}            \tag{402}
\]
There is no upper cutoff on $w,t$ and neither side has to be larger. As in §22, the content is concentration when the area is small compared with $\beta$. This is not an area law upper bound on the Wilson trace.

### 74.1 First transfer only a family of thin rectangles

**PROVED.** For a fixed interval of length $w$ in the first direction and arbitrary finitely many **distinct** unit transverse bonds at its initial layer use the thin rectangles of (94). In any homogeneous state,
\[
     E\prod_i |1-U_{\partial R_i}|^{2k_i}
                     \le \prod_i(C k_i w/\beta)^{k_i}.
                                                               \tag{403}
\]
We explain the passage at fixed $w$ and fixed transverse list, with no bound on the eventual length of that list. On a large torus the same right side multiplies over any set of such lists in disjoint first-direction windows separated by at least one unused step. Within each window all their transverse bonds must be distinct. Indeed put the lists of a common window together in (90)–(94). For different windows use independent angular factors as at the end of §22.4. Project the inactive angular spaces to constants at each step. The degree cutoff in each active variable is $2k_i$. At a step in a window the Schatten bound (93) has only the dimension of that window and the sum of its own $|z_i|^2/(2\beta)$. At an unused step the bound is $Z^{1/P}$ for period $P$. The angular constants at the intervening steps close each window separately, so (91) gives the product coefficient under the **one** Wilson expectation. The product of the Cauchy bounds of (94) proves the assertion. In particular no factor involving the total number of windows or their minimum transverse spacing has been introduced per measured bond.

Let $F$ be the nonnegative product on the left of (403) and $b$ the right side. Repeat it on a lattice of translates of period $d$ larger than its complete support diameter plus $2w+4$, on large tori of period a multiple of $d$. Every subset has expectation at most $b$ to the number of copies. In fact the translated windows are either disjoint with a spare step or identical in the first direction, in which case the transverse lists are disjoint. Expand the product of $1+sF$ over the translates and use the lower tangent bound of §36.1, at fixed finite parameters. This gives $E\log(1+s F)\le\log(1+s b)$ for each $s>0$, proving (403) as $s$ decreases to zero. Odd powers used below can be doubled followed by Cauchy–Schwarz. This passage does not invoke any general approximation by periodic states.

### 74.2 Change the time direction in the given state

**PROVED.** Now use the other axis as time. Let $W(A)$ be the quaternion product along the spatial path of length $w$ on a slice $A$. For the step $(A,Y,B)$, $Y$ the time links, write $R_Y$ for the orthogonal map transporting the terminal path product into the initial frame by the two time links at the endpoints. Its action is left and right quaternion multiplication. Enlarge the stationary wall by an independent uniform unit quaternion $q$, transported at every step to $R_Y^{-1}q$. Its conditional law given the whole gauge field at any one time is still uniform. This is a stationary Markov transition by (247). Its operator $U$ is a self-adjoint contraction on the product $L^2$ space. Indeed reversal of the step has the same law by bond reflection, and the inverse transport interchanges the two endpoint directions, preserving Haar.

Write $F(A,q)=q\cdot W(A)$, $U(z)=e^{z F}Ue^{-z F}$. Its $j$-th derivative $B_j$ at zero inserts $(F(A,q)-F(B,R_Y^{-1}q))^j$. In particular $B_1$ is skew-adjoint. We claim
\[
                    \|B_j\|\le (C\sqrt{jw/\beta})^j
                          \qquad(j\ge1).                        \tag{404}
\]
For fixed end gauges and time links the change of the angular variable is an isometry of its $L^2$ space. Bound the angular pairing by the product of the two angular norms times the $j$-th power of the chord of the $w$ by one rectangle. It suffices to bound the ordinary wall operator $M_j$ inserting that nonnegative chord power. This is self-adjoint by reflection. The pairing $\langle1,M_j^{2k}1\rangle$ is the product expectation of $2k$ such chord powers on successive steps. Read in the first direction they form precisely one list of (403), with distinct transverse bonds. Doubling the powers and taking the square root bounds the pairing by $(C\sqrt{jw/\beta})^{2kj}$. The operator preserves nonnegativity, so domination of bounded vectors by constants and the spectral theorem as in (365) prove (404). The proof uses only ordinary wall information and the two endpoint transports. In particular it requires no identification of a charged positive transfer in a general infinite state.

### 74.3 Why two steps suffice

**PROVED.** Positivity of $U$ itself has not been assumed. For real $z$ put $x=|z|\sqrt{w/\beta}$. Equation (404) implies
\[
        U(z)=U+zB_1+R,\qquad
        \|z B_1\|\le C x,\qquad \|R\|\le C x^2 e^{C x^2}
\]
by the series estimate after (96). At $x\le1$,
$U(z)^2=U^2+z(U B_1+B_1 U)+O(x^2)$
in operator norm. The leading contraction is positive and the first variation is skew. For a positive contraction $D_0$ and skew $S$, one has $\|D_0+S\|\le 1+2\|S\|^2$. Indeed in a unit pair giving a real nonnegative pairing adjust the phase first, then write the two vectors as $u+v,u-v$. The real part is at most $1-\|v\|^2+2\|S\|\|v\|$. This proves the bound by taking a supremum. Thus $\|U(z)^2\|\le e^{C x^2}$ for $x\le1$, and for $x\ge1$ use the series bound directly. An odd leftover step costs at most $C e^{C x^2}$. We conclude
\[
                   \|U(z)^t\|\le C e^{C t w z^2/\beta}.        \tag{405}
\]

Condition $|g|,|h|$ onto their respective end walls by (247) and lift them as constant functions of the extra direction. In the pairing with (405) the exponent telescopes to $z q$ dotted with the difference of the two spatial path products after transporting the second back along the time edges. Its chord is $|1-U_{\partial D}|$. For $z>0$ the directional integral of the exponential is at least a numerical constant times $\exp(z|1-U_{\partial D}|/2)$ by the cap of directions of cosine at least $1/2$. On the event the chord exceeds $v$ optimize $C t w z^2/\beta-zv/2$ to obtain a weighted tail at most $C e^{-c\beta v^2/(tw)}\|g\|_2\|h\|_2$. Integrate the tail at a smaller exponent using $2(1-\operatorname{Re}U_{\partial D})=|1-U_{\partial D}|^2$. This proves (402).

### 74.4 Back to the coefficient of the possible massless term

**PROVED.** Here is the precise use of (402) to remove the periodic-limit restriction of §73. All charts in §§28.1–4 for fixed $R,J$ use finitely many links of a lift. In the infinite law take that same finite set of links, with no wrap. The only geometric moment inputs in (126)–(131) are the coordinate rectangle chord bounds for those paths and the single-face moments. They follow from (402) with unit end readings and from (347). The identities in (128)–(130) are local products, finite differences and path derivatives. At every force integration in §§28.3–4 condition on the other links. Integration of the divergence with the single-link Wilson density gives the identical equality, since the derivative field in §28.2 has zero Haar divergence. An exterior reading in (132) is unchanged by the moved links, first for bounded readings and then by $L^2$ approximation. The finite sums and the kernel bounds are on the same lifted coordinates. This proves (132) in the indicated use here directly in each Gibbs state. The sign projections use the mirrors already present in those states. Thus §§73.1–3 give (393)–(395) with the improved $r_\beta$.

For the plateau itself one need not use the finite-period (108). Center (132) and project onto the invariant events as in §73.1. Its norm is at most $C_\alpha(L^{-4}+\beta^{-1/2})$ by summing the ordinary error norms. For this separate estimate take, for example, $\alpha=3/10$ and the largest available $L$ comparable to $\sqrt R$. Then $L^{-4}\le C\beta^{-1/2}$. This proves the same $C/\beta$ variance bound in every state. No uniqueness of the Gibbs state or continuity in $\beta$ has been proved.

## 75. Why a vanishing coefficient can still carry the time growth

**PROVED negative control.** One can have (388), (393)–(395) and the sharp order $n$ in (380) at every fixed coupling with no mass. Use the massless scalar $\phi$ of §67, and six independent copies $\xi_a$ of the same lattice Gaussian with squared mass one, independent of $\phi$. Consider as six observations
\[
                  b^0_a(x)=\xi_a(x)+\beta^{-1/2}\phi(x).
\]
Their Fourier matrix is exactly $(1+\ell)^{-1} I+\beta^{-1}\mathbf1\mathbf1^t/\ell$. It satisfies (393) with even $r_\beta=1/\beta$. The massive contribution decays exponentially in distance by the walk series with ratio $8/9$, and the massless term obeys the second power by the integral of §67 in a largest coordinate. Thus (394)–(395) hold. The common scalar is read by every plane. No unobserved extra state is responsible for the slow correlations.

For either mass use the infinite spatial Fourier representation of §67, adding half the squared mass to $\cosh\omega$, and let $R$ denote the spatial multiplier $r=e^{-\omega}$. Write $u_j$ for the field on layer $j$. In the sense of linear tests on the wall,
\[
 u_{j+1}-u_j=(I+R)^{-1}
            \big[(u_{j+1}-R u_j)-(u_j-R u_{j+1})\big].
\]
The first residuals are independent of the entire initial exterior and of one another at distinct steps, by the time covariance formula and Gaussian independence. The second residuals have the same property in reverse time. Each has covariance multiplier $(1-r^2)/(2\sinh\omega)=r\le1$. The linear expressions with bounded multipliers are defined by approximation in the finite single-layer spectral measure. Thus for the measured spacetime change $X$ of §72 the identity gives $X=X_+-X_-$ with centered Gaussian parts of variance at most $C Z^2$ independent of their respective exterior halves. Independence between the two parts is not needed. By Cauchy–Schwarz,
\[
 E[|g|\,|h|e^{s X}]
       \le \left(E[|g|^2 e^{2sX_+}]E[|h|^2e^{-2sX_-}]\right)^{1/2}
       \le e^{C s^2 Z^2}\|g\|_2\|h\|_2 .
\]
This is stronger than (388) by the two signs at $s=1/Z$ for $Z>0$. We allowed the ends to use all the constituent fields.

Finally take one plane throughout the interval and the spatial indicator of $[0,n)^3$ divided by $n^{3/2}$ as coefficients, of squared norm one. The squared time change in the massless part has expected value
\[
       \beta^{-1}\int |\widehat z(p)|^2
               \frac{1-e^{-n\omega(p)}}{\sinh\omega(p)}\,dp
                               \ge c\beta^{-1} n .              \tag{406}
\]
On $[1/(2n),1/n]^3$ the squared Fourier polynomial is at least $c n^3$ by summing each geometric progression. The remaining factor apart from $\beta^{-1}$ is at least $c n$. The massive part adds a nonnegative amount. Thus no improvement of the power in (380) follows from this group of estimates alone, even with the stronger exterior exponential estimate and no loss $\epsilon$ in (393).

**FAILED inference, exact scope.** These Gaussian readings are signed linear fields. They do not have the compact-link conditional law, the nonnegative face deficits or the Wilson curvature equations. In the Wilson proof the contact in (369) uses those equations before the estimate is summed. The loss in (397) then charges each local error by its norm times its radius, exactly allowing a scalar first-order response. The example explains why sharpening the bulk coefficient while leaving such a response at each fixed coupling would still leave an infrared question.

## 76. Keeping the thermal seam, including odd periods

**PROVED on paper.** Here is the unweighted version of (388) before **either** volume limit. Take the original homogeneous four-dimensional SU(2) Wilson torus, any rectangular periods at least four, any $\beta\ge1$. Choose any axis for time of period $m$ and use arbitrary real numbers $z_{jp}$ on its $m$ layers of spatial plaquettes, cyclically indexed. For $X$ of §72 including the step wrapping round the seam,
\[
 \boxed{\displaystyle
 c\sum_{j\bmod m,p}|z_{j-1,p}-z_{jp}|^2
       \ \le\ E_{\rm torus} X^2
       \ \le\ C\sum_{j\bmod m,p} z_{jp}^2 .}                  \tag{407}
\]
Thus (392) also holds on every such finite torus with its own periods in all four directions. The coefficients need no separation and the constants contain no ratio of partition functions. Equation (388) with two separate exteriors was proved in geometries where the end walls separate them. A periodic seam changes that conditioning problem.

### 76.1 The first time difference in the thermal trace

**PROVED.** Use one array $A=A(z)$ as in §69. Let $P$ be the normalized cylinder transfer on this spatial torus, with eigenvalues $x_i$ in the positive space. Gauge-invariant multiplication preserves this space by §65.1. Put $Z_m=\operatorname{Tr}P^m$. The operator $B$ in (376) satisfies a more useful estimate than a direct application of its norm to a shorter partition function,
\[
             |\operatorname{Tr}(B P^{m-3})|\le C Z_m |z|^2 .
                                                               \tag{408}
\]
In fact close the three-step kernel in (369) with the remaining $m-3$ ordinary steps. This gives $Z_m$ times the torus expectation of $A(0)(J_z-Q_z(1))$, here with $Q_z=A$ and $J_z$ the sum of the one-face inverses with coefficients $z_p$. To see the trace identification, conjugate the stationary probability kernel back by the positive cylinder ground state. The endpoint factors cancel cyclically, each step has the same normalizing eigenvalue, and conditional vertical integrations use the integrands of §1. At fixed volume and coupling the inserted three-step kernel is bounded, as is that of at least one closing step. The trace pairing of the two square-integrable kernels gives the asserted integral. One can use the full wall space since the closing step kills the kernel of $P$.

For disjoint pairs the expectation vanishes by exactly the central-layer conditional identity. It holds on the torus as all incident faces at that layer are still the two neighbours' mixed faces and its spatial faces. Each overlapping entry is bounded by the same exponential domination with coefficient $31/32$ in §68.2, using now the **finite** rectangle pressure argument of §65.3. Bounded overlap proves (408). Applying only $\|B\|\operatorname{Tr}P^{m-3}$ here could lose an extensive factor.

Let $A_{ij}$ denote the matrix elements. Spectral expansion of the trace, followed by averaging the terms with $(i,j)$ and $(j,i)$, gives
\[
 \operatorname{Tr}(B P^{m-3})
     =\tfrac12\sum_{i,j}|A_{ij}|^2\,
       \frac{(x_i-x_j)(x_i+x_j)}{x_i x_j}
                      (x_i^m-x_j^m).                          \tag{409}
\]
Indeed the first positive trace has weight $x_i^{m+1}/x_j$ and the second has $x_i^{m-1} x_j$. The preimage in (368) and boundedness of the two positive forms at fixed volume justify the expansion by nonnegative sums. The possible zero eigenvalues are absent on this space. In comparison,
\[
 Z_m E_{\rm torus}(A(W_1)-A(W_0))^2
       =\sum_{i,j}|A_{ij}|^2
                 (x_i-x_j)(x_i^{m-1}-x_j^{m-1}).
\]
For $x\ge y>0$, $x^m-y^m\ge x(x^{m-1}-y^{m-1})$ and $(x+y)/y\ge1$. Thus (409) is at least half the latter expression. Together with (408) this proves the uniform one-step upper bound at the actual time period, with no passage to zero temperature.

### 76.2 Different arrays at all times

**PROVED.** Denote by $D_l(z,w)$ the bilinear expectation of time increments of the two arrays with starting layers $0,l$. These forms are symmetric by time reflection and translation. Each $D_l$ for $1\le l<m$ is negative semidefinite. In fact, with $A=A(z)$ and
$C_l=Z_m^{-1}\sum_{i,j}x_i^{m-l}x_j^l |A_{ij}|^2$
for $0\le l\le m$, the form on $z$ is
\[
         2C_l-C_{l-1}-C_{l+1}
           =-Z_m^{-1}\sum_{i,j}|A_{ij}|^2
                 x_i^{m-l-1} x_j^{l-1}(x_i-x_j)^2 .
\]
The row sum over $l$ is zero by cyclic telescoping. Use $2|D_l(z,w)|\le -D_l(z,z)-D_l(w,w)$ off the diagonal. Summing over layers bounds the entire square by $2\sum_j D_0(z_j,z_j)$, proving the upper estimate in (407). For its lower bound regroup the cyclic difference at each wall and apply the spacetime pair proof of (391). The finite-degree colouring uses the periodic graph distances. All incident lists and the chord bounds used there apply by §65.3. This proves both inequalities including odd periods.

**FAILED extension by the same sign.** The off-diagonal sign just used comes from a closed homogeneous trace. In an exterior-weighted interval the two ends generally insert different vectors and the summands need not be squared matrix elements. That is why (388) used (389)–(390). Neither version bounds a time-constant component by the norm of its time differences.

## Work checkpoint

* **Current continuation, §§58–76.** The incoming note had 4,757 lines through §57. The [manifest](work/source-revisions.sha256) adds the local sources below and [ScaleSignals.lean](work/ScaleSignals.lean). The previous findings list through 127 had SHA-256 `44c97ca50da08f5a1510dc15c36d397522f818fe3f822aa8b9d4855ea425d522`. The present list runs through 128 and the lead's correction to the thermal box. No box criterion was used. No edits to the supplied record. The source PDF for the six-vertex argument did not open in the web viewer, so the pinned TeX was read. For the O(N) paper the viewer and a Python certificate check failed, then the system HTTPS client retrieved the PDF with verification. No numerical calculation, simulation, compilation, release replay, independent review or kernel check in this continuation. The Lean draft contains selected identities and inequalities around (307), (317), (322), (376), (381), (390) and (409), with the analytic assertions left on paper.
* **PROVED on paper.** The energy estimates on finite tori start in §76 with (407)–(409). The cylinder and infinite-state estimates start with (365)–(370), with the contact bounded by the weight of a fixed list of faces. The square split is (376), the doubling (381), the general array estimate (388) and the six-plane estimate (393) with the extension in §74. For the shear start at (343). For the bit lower bound use (322)–(324). For the continuous-time local approximation use the odd-power support calculation (313), with (325) for physical radii. The two measurement geometries are separate.
* **FAILED or open.** A single analytic time filter cannot give the pointwise exponential approximation at fixed radius, §61. The stationary sign in §76 does not apply with two arbitrary exterior weights. In (393) one common scalar direction still carries the inverse-Laplacian price. Equations (361) and (406) give different massless obstructions. The Wilson estimates are uniform inequalities with existence constants. They supply no calibrated value for a physical box.
* **Scope and revisions.** [Source hashes](work/source-revisions.sha256) identify the inputs. The [job snapshot](drafts/push/2753.md) stays as supplied. The first continuation added §§13–20, the second §§21–32. The third resumed at §33, the fourth at §47 and the fifth at §58. All Wilson estimates use probability Haar, unit quaternions, half the fundamental trace and lattice units. The wall parameter $b$ is $\beta t$ of row 2669. The findings list changed during the fourth continuation. Its earlier SHA-256 was `71fe2e663cdb9b029fd7181ad5bf00f3ea17dc1b71d70a7acf3e296e60c760c3`. The fourth continuation recorded the supplied version through finding 127. Items 82–83 were consulted for scope. Finding 95 was noticed during bookkeeping and motivated the choice of measurement in §46. It is not a proof premise.
* **PROVED on paper.** For (79), (87), (109), (119), (124)–(125) on local pairs and (135)–(163), use the fixed-spacing lattice inputs in §21. The estimates (88), (94), (99), (105), (108), (110)–(118) and the curvature part of §28 are finite-lattice results with the stated geometry. The band law (123) concerns a density in spatial momentum in the volume-first theory. Equations (136), (146), (154), (157) are successively the small-momentum sector relative to energy, transverse lines, the complementary line, and the transverse plane. The even-direction mixed moment estimate in §29.4 and the sign in the last line of (160) are important for the plane. The algebra of (156) also has an unrun Lean draft in [ShearSign.lean](work/ShearSign.lean). No new numerical proof step, kernel run, independent referee or comparison release replay.
* **FAILED or skipped.** The prices (10),(13) fail at isotropic one. The pressure estimates keep an extensive term. The degree-eight subtraction suggested after §20 was set aside because even degree four was uncontrolled on a physical wall. (111) now bounds that term but still has the spatial count. (88) does not give the sharp AREA-TG constant or a bound for arbitrary overlapping rectangles. The ordinary finite cube has no automatic diagonal positivity. Neither a physical gap nor a continuum stress identification follows. The earlier [WallPrices.lean](work/WallPrices.lean) covers finite comparisons in §§5–9 only and is unrun. Earlier [rational arithmetic](work/rationals.py) and [log](work/rationals.log) document those estimates. The [price](work/prices.py) and [row](work/row.py) scans were guides, with [prices.log](work/prices.log) and [row.log](work/row.log). The first price scan overflowed above the 1.5 entry. The guarded continuation reports search-interval exits at 2 and 2.3 in [prices-tail.log](work/prices-tail.log).
* **PROVED on paper, §§33–42.** §33 closes the previous inverse eighth moment question using §32. §§34–35 bound the distance from the massless dispersion and determine the possible nonsummable scalar and shear contributions. §§36–40 give absolute sums, wall and distribution bounds with explicit regular-coupling qualifications. §§41–42 remove those qualifications for diagonal differences and give a uniform estimate for the three components. The fixed-spacing inputs are the all-mirror note and PH1. All new estimates are analytic. No release, kernel or independent review was run.
* **New continuation through §46.** (226) holds with constants independent of all $\beta\ge1$ by §§42.1–2. The wall result is §39. The adjacent-array comparison is (238), with the conditional relative entropy and mutual information in (242). The massless counterexample in §§44–45 concerns the readings themselves. [BlockRates.lean](work/BlockRates.lean) contains some polynomial and rational steps from §§33–43 as an unrun draft. No theorem depends on an asserted computation. The new proofs use no numerical process, independent review or replay of the release. The common constants are not certified usable finite-size numbers.
* **Earlier continuation, §§47–57.** The starting note contained 3,798 lines through §46. The new source inventory is in the same [manifest](work/source-revisions.sha256). Only the findings list differed from the prior inventory. The [finite algebra draft](work/WallInformation.lean) covers selected rate inequalities, the face count, spectral weights, tile count, crossing margin, covariance floor and the cosine variance. It is unrun. No assertion of kernel checking, independent review, numerical work, release replay or comparison with external code. No change to the supplied research record.
* **PROVED on paper.** The whole-wall equality left open after §46 is (247), including nonergodic states. Equation (250) cancels the bare-coupling cost in a box entropy. Equations (254), (269), (273) address localisation and (278)–(283) start the relative block comparison at an actual prediction. Equations (293)–(294) give both orders for the information missing from a spatial cube. Equations (295), (298)–(300) use the entropy budget on labels to count distinct contributions in the same field, including an arbitrary list of holes and a delay that can be chosen after the coupling.
* **FAILED and open.** The bare inverse of a polynomial in the next links misses the normalizer, §49. The price of the repeated polynomial replacement grows too rapidly, §51. A worst-case odds comparison ceases to be uniform, §54.3. An information lower bound does not imply a positive spectral edge, §57. The four-dimensional normalized prediction still lacks two powers even for boundedness of the unnormalized sum. Nothing rules out a slowly decaying separated channel with small amplitude.
* **Next decision.** In (369) the subtracted matrix element has finite spatial range on arbitrary end states. Try to retain its signed sum against an energy-localized wall state before applying the bound in (370). The target is a gain for the common scalar component of (399) on going from $E\le1/m$ to $E\le1/(2m)$ after $m_0$, uniformly at ordinary bare coupling. For a fixed slow component the square subtracted in (381) may be very small, and for the Gaussian in §75 the transverse spectral density at the bottom saturates the bound without any further decrease at small momentum. A successful step must use more of the Wilson conditional identity than its contact norm. Keep the unsubtracted vacuum plateau distinct from the positive-energy response. This is an open direction, with further work warranted.

## Sources and scope of reading

**CITED, read directly.**

* Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf), §4, p. 6, definition of the gap and the problem paragraph. The opening judgment concerns that formulation.
* Sky Cao, Ron Nissim and Scott Sheffield, [Dynamical approach to area law for lattice Yang–Mills](https://arxiv.org/pdf/2509.04688), §2, Definition 2.1 and Theorem 2.3 with the conditioning argument on pp. 3–4. Credit for the layer viewpoint. Their uniform spin-correlation premise is not assumed here.
* The supplied [Wilson Yang–Mills comparators](_releases/OpenAI-YM-20261104/README.md), “What the comparators verify”, and the associated [verification notes](_releases/OpenAI-YM-20261104/NOTES.md). Read as statements of scope, without importing any existence, matching, or spectral result. No comparator was run.

**CITED, primary paper not read in full or not accessible.**

* Bergfinnur Durhuus and Jürg Fröhlich, [A connection between ν-dimensional Yang–Mills theory and (ν−1)-dimensional, non-linear σ-models](https://doi.org/10.1007/BF01222514), Theorems 1.2–1.3 via Cao–Nissim–Sheffield §2. Read the bibliographic abstract and the latter account. The proof above constructs its transfer directly.
* Kévin Rémondière, [Zenodo 25694870](https://doi.org/10.5281/zenodo.25694870), Theorem 1.1, §§3 and 6 as located by the supplied [27 December reading, §11]( _math-tools/coverage/scan-2026-12-27.md#L405 ) and [Equal-occupation detours for quaternion rotations](_math-tools/tools/equal-visits.md). The primary paper and its exact title were not retrievable here. “Equal-occupation detours” is the title of the library note. The reading raised the path cancellation issue and gave the negative cyclic example rederived in §12. No result about the one-period model, insertion probabilities or positive history expansions was imported.
* Zain Khan, [Reducing the Four-Dimensional SU(2) Yang–Mills Mass Gap to a Finite-Box Inequality](https://github.com/zainkhan20078-spec/yang-mills-mass-gap-attempt/blob/1d284b2a4f3fb6a4ffd0407a2b10fc3101ee3d98/Zain-Khan-Yang-Mills-paper.pdf), §3, Lemmas 3.1 and 3.3, via [Steklov comparison for a tilted sphere](_math-tools/tools/tilted-ball.md). The PDF was inaccessible. Section 10.2 here proves the single-site bound using the interior vector field from row 785. No Steklov result is used.

**CITED, supplied research notes read at the indicated places.** Links are to the local snapshot. Names or row numbers refer to the credits in that record, with no priority claim.

* [Findings 1–83](drafts/push/README.md), especially 1, 27, 28, 56, 82 and 83, and the opening of the [strong-endpoint yardstick](record/FINISH.md#L73), for orientation only. The old $0.816009490$ price concerns a different expansion and a different conclusion. This note does not claim to extend that neutral expansion.
* [Row 834](record/library/gap-arealaw2-opus.md#L150), §§3.3–4.4 on the conditional wall, and [row 1984](record/library/gap-dia-fable.md#L25), §§1–2 and the limits in §§3, 6, on losing relative phases. The path calculation in §§2–6 of this note uses the Wilson pairing on the whole operator.
* [Row 785](record/library/gap-vmf-lip.md#L57), Theorem V, §1 and §2 through Corollary V1, the explicit ball flux proof and the finite influence method attributed there to Dobrushin. The proof of the two needed estimates is included in §10.2.
* [Row 2669](drafts/push/2669.md#L457), §4.6, especially (4.9), for the one-wall reading and the proposed flat-spin picture. [Row 2732](drafts/push/2732.md#L268), §4.9, construction and invisible slabs. [Row 2744](drafts/push/2744.md#L39), §14.1, the two-point limitation. Only the questions and negative controls were taken from these passages. In particular there is no use of an asserted Ising critical exponent or continuum comparison.

**CITED, additional sources for §§13–18.** The local working papers are identified by the supplied job credits and section, without attributing personal authorship to anyone not named in them.

* Alexander Ross Cohen, [A spectral gap for the Langevin dynamics of anisotropic SU(2) lattice Yang–Mills theory in three and four dimensions](https://doi.org/10.5281/zenodo.25644014), §7, pp. 28–38, Theorem 7.1 and Lemmas 7.2–7.8. Primary text inaccessible. I read [the marking note](_math-tools/tools/marked-layer-gap.md), especially “Why it works”, [title record](_math-tools/coverage/2026-12-26.md#L2802) and [authorship record](drafts/arxiv-scan-2026-12-26.md#L338). The paired infimum split suggested the marking in §13.5, which is proved there. No planar gap, transport estimate or condition from that manuscript is assumed.
* [Row 2658, Wilson vacuum and the diffusion comparison](drafts/push/2658.md#L477), §§1154–1157, especially (2867), (2870)–(2873), and §§1168–1169, 1171, (2899)–(2901). Read directly on conditional erasure, free curl coordinates, and the problem of controlling an antisymmetric difference between two time slices. The pin sets in (36) differ from (2901), which remains open.
* [Row 2719, A bound on Wilson's measure that light fails, and the next plan](drafts/push/2719.md#L40), §2, (4)–(10) and §3.2, (14)–(15). Read directly on mixed finite differences on a drift cutoff and exponential weights in the link index. The energy and adjoint arguments here are in §§13.4 and 15.
* [Row 2677, What can a preparation bound tell us about a Yang–Mills vacuum?](drafts/push/2677.md#L656), the moving-frame calculation (26) and free curl projection. Read the indicated passage directly. The growing-support field equations, the free-face boundary condition and total variation argument here are in §§14 and 16.
* [Row 2691, What the three-dimensional proof gives for four dimensions](drafts/push/2691.md#L111), Theorem 48, the intact-wall limitation following (132) and §29, final growing-patch question. Read these passages directly for scope. Its physical buffer and worst-pin conclusion are different from the smaller buffer and averaged estimates here. No release bound was imported.
* [Row 2672, The price of sharing, many sites, and the Yang-Mills measure](drafts/push/2672.md#L6276), N2.1, (N2.1), Lemma N2a and [N2, (F2)](drafts/push/2672.md#L6376). Read directly for the corner signs and the reflection argument for rectangular sums. The spectral profile and frequency-band summation in §17 are derived here. I did not use the continuum claims or the outside papers cited by that note.

**CITED, sources for the continuation in §§21–32.** The preceding reading list belongs to the earlier installments. No external paper was needed as a new proof premise beyond the lattice results read in the following supplied derivations.

* Codex, [Four-dimensional port of all-mirror positivity](record/library/am1-port.md), §§2–8, especially the common period after (17) and the separation in §8. Read directly. Also read the diagonal geometry in Claude, [The price of sharing, many sites, and the Yang–Mills measure](drafts/push/2672.md#L5584), L.7 Lemma 1. The latter passage supplies the split-volume caveat. The full all-mirror input is from the former derivation.
* Codex, [PH1 — Phases, components and clustering](record/library/ph1.md), definitions, Theorem 1 and Lemmas 2–5, especially (2)–(4) and (8)–(12). Read directly. Only the lattice reflection, translation and transfer consequences are used. Also read Codex, [The spectral cube cone](record/library/cone-o6.md), §§2–4, for the two-reflection argument in continuous time before locating the discrete proof in PH1. No continuum cone is an input.
* Ethan Sussman and Levent Alpoge, with Claude and Codex credited for the text, [YM4 outline, pinned source](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2084-L2883), lines 2084–2883 and [lattice carrier and plateau argument](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L3195-L3751), lines 3195–3751. Also their [YM3, part I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM3/YM3_I.tex#L78336-L78969), IV-29-15, IV-29-28, IV-29-36, IV-29-40 and IV-54-16/17 as identified in the all-mirror note, in particular lines 78336–78969 for the exchange and determination arguments. Known here through the supplied record, with the proofs used above read in the first two entries. The links identify upstream credit, not a claim to have verified the original manuscripts.
* Claude, [The integrated curvature bound (GD-T) after k block steps](record/library/gap-gdt-fable.md#L125), row 1955, §§4.1–4.3, 6.1–6.2 and 9.2–9.3. Read those passages directly for the Gaussian feature factorization, the mixed-path problem and the proposed sharp rectangle estimate. §22 uses a finite angular compression and a second transfer direction. No diffusion or martingale theorem from §9.2 is invoked.
* Claude, [The interacting return, (GD-T-1) part (b)](record/library/gap-return-fable.md#L59), row 1962, §3.1, the three properties and the scope of the rectangle question. Codex, [Row 1969, the time reserve on the bare Wilson torus](record/library/gap-conj-astra62.md#L394), (3a) and the all-layers argument leading to (3d), and Claude, [Check of row 1969](record/library/gap-conj-astra62-check-opus.md#L91), §§5–7. Read these pieces for the distinction between an estimate for sufficiently large even cubes and a size-uniform one. The trace ratio and its numerical reserve from that approach are not used as premises.
* Codex, [Attack on the neutral transfer spectrum](record/library/gap-solve26-astra62.md#L38), row 1231, “The spectrum seen by an elementary plaquette on the growing cube”, (3)–(6). Read directly for the use of bounded-interval moment convergence to resolve a spectral band. Section 27 uses a spatial Fourier density, a different field and its own estimates.
* Codex, [A gap seen in the angles of one stress pair](drafts/push/2730.md#L49), row 2730, §2 up to (6), and [One undifferenced stress pair on a lattice diagonal](drafts/push/diagonal-pair.md), row 2742, §§1–2 and §5 through the discussion of the shifted far wall after (7). Read directly for the placements and the distinction between a bare lattice difference and a matched implementing tensor. Neither angular criterion nor its continuum hypotheses enter the estimates.
* The search also inspected the library pointers [Two-mode isolation by a half-lattice polynomial](_math-tools/tools/reflection-modes.md) and [Periodize the linear Gaussian projection before summing errors](_math-tools/tools/linear-chaos-periodization.md). They were not used for their arguments or results. In (83) the two terms are the actual two preimages of a sublattice character. The profile in (81) comes directly from the transfer. The primary items behind those two pointers were not consulted.

**CITED, sources for §§33–46.** The argument in these sections uses the following places in addition to the numbered steps of this same job. Reading claims in the previous lists refer to the respective installments.

* Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf), §§3–4, pp. 5–6. Read the formulation directly again for the judgment in the summary.
* Codex, [Four-dimensional port of all-mirror positivity](record/library/am1-port.md), §§2–8, in particular the site-cut chessboard proof and lower tangent (4) in §4, and [PH1 — Phases, components and clustering](record/library/ph1.md), Lemmas 2–5 and 7, especially the first two sharp inequalities of (4), (6), (13) and the component disintegration. Read these lattice arguments directly. The upstream credit and pinned links are in the list for §§21–32. The use of the carrier here includes its cubic error on rescaling. No continuum theorem of the records is assumed.
* Codex, [RO1 — O(4) covariance](record/library/ro1.md), Lemma 4 statement and the angular extension and coefficient argument around (4.7)–(4.10), Theorem 6 through (6.4) and its conclusion. Read those passages directly. They supplied the related complex rotation and harmonic restriction ideas. Upstream credit in that note is to Ethan Sussman and Levent Alpoge with Claude and Codex for the text, [YM4 outline, angular method](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L28888-L29916), lines 28888–29916, and [two-point method](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L30268-L30502), lines 30268–30502, known through the record. The lattice comparison of four charts at growing imaginary angles is proved here in §34.1.
* Codex, [row 1222, The spatially homogeneous action and its low-energy spectral weight](record/library/gap-solve24-astra62.md#L399), opening through (24) and following measure selection. Read directly for the pressure-averaging idea and comparison of scope. The one-face bound needed here is derived in this job in §§1, 8 and 10.1.
* Supplied [findings, items 82–83](drafts/push/README.md#L184), read directly for the two negative controls. The fourth-order and counterexample calculations here use no claim about the modified Wilson laws in those findings. The remaining arguments, including the normal comparison, moment interpolation and the use of conditional Fourier smoothing, are given directly in the text. No external numerical data or unexamined library entry serves as a proof premise.
* Codex, [What to try next, a fresh look in four sessions](drafts/push/2752.md#L257), row 2752, current decision and §§37, 37.1 and 38, especially (137)–(140) and the question of fractional deletion. Read directly after [finding 95](drafts/push/README.md#L202) appeared. This prompted the choice in §46. No strip estimate, calibration assumption or erasure theorem from that report is used in (245)–(246).

**CITED, additional reading for §§47–57.** Reading descriptions above refer to the earlier installments. These are the sources for the new arguments, in addition to the indicated sections of this note.

* Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf), end of §3 and §4, pp. 5–6. Read directly for the formulation, including the distinction between the axioms, short-distance identification and spectral gap.
* Chaoyang Qin and Xiaoming Sun, [Improved Worst-Case Comparison Bounds for Deterministic Median Selection](https://arxiv.org/pdf/2612.41261#page=9), §2.2, Lemma 2.2(iii) and its proof on p. 9. Read directly after the pointer [Entropy maximizers factor across a chain separator](_math-tools/tools/chain-entropy.md), especially its final warning. The conditional product with prescribed marginals is the borrowed idea. The failure of the lattice inequality on centre signs is checked in §47. No comparison-complexity result is used.
* Codex, [Four-dimensional port of all-mirror positivity](record/library/am1-port.md), §§2–8, particularly (2), (16), (17) and the final bounded Borel extension. Read the lattice proof directly. The injectivity and two-layer determination argument is reproduced in §47.3. Codex, [PH1 — Phases, components and clustering](record/library/ph1.md), lattice definitions and Lemma 2 including (2)–(4), read directly for the coordinate transfer and the carrier used in (79). Upstream credit in the record is to Ethan Sussman and Levent Alpoge with Claude and Codex for the text, [YM3, part I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM3/YM3_I.tex#L78336-L78969), IV-29-15, IV-29-28, IV-29-36 and IV-54-9, IV-54-13, IV-54-16, and [YM4 outline](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L3260-L3427), lines 3260–3427. Those upstream texts are known here through the supplied record.
* Codex, [Slow neutral response in the Wilson measure](drafts/push/2754.md), supplied second-session version, §16.1, (56) through the inverse moment argument. Read directly for the related disjoint-plaquette cancellation. The current proof constructs an actual local reading and a conditional integration identity. The related result of row 2757 on linear plaquettes is known here only through the [owner's findings, item 109](drafts/push/README.md#L216). It is not used as a premise.
* Codex, [What to try next, a fresh look in four sessions](drafts/push/2752.md#L257), §§37–38, especially (140) and the posterior after fractional deletion. Read directly for the question. Claude, [An input that fails for a photon and in a fixed box, and what it gives](drafts/push/2732.md#L290), §4.9, the slab and Markov discussion, and the [owner's findings 82–83](drafts/push/README.md#L184), read directly for the negative controls. No claims about the critical Ising law or the two stress examples enter the proofs. The direct checks use the Gaussian in this note.
* The search also inspected [Derivative-free radial spin-two projection](_math-tools/tools/radial-spin.md) and [Overlap of two separator likelihood operators](_math-tools/tools/separator-overlap.md). Neither argument was used and their upstream sources were not consulted. The normal derivative in §49 is derived from the sphere kernel and the interior equation of §10.2. The earlier tilted-ball credit and limits of that reading are listed above.

**CITED, additional reading for §§58–76.** The earlier lists cover the sources behind the numbered arguments reused here. Direct reading below means the indicated passages, without an independent verification of the entire work.

* Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), §4 including footnote 1, p. 6. Read directly for the formulation and the distinction between field identification and the gap.
* OpenAI, [The Gaussian free field limit of the balanced six-vertex model with variance multiplier $1/\arcsin(c/2)$](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026/build/sections/05-normalization.tex#L163-L223), §5, “An infrared comparison with the plane”, especially lines 181–206. Read the TeX directly after [infrared-filter](_math-tools/tools/infrared-filter.md). The idea is to pair an odd filter with local real-time commutators. The velocity and filters for the spatial gauge lattice here are derived in §§58–61. No spin-chain velocity theorem is used.
* Anonymous authors of the constantterm/gln project, [Rankin.lean, SlidingFunctions/Purity](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/SlidingFunctions/Purity/Rankin.lean#L32-L55), theorem `exists_record` at lines 32–55. Read the source directly, also part of the following proof, after [record-scale](_math-tools/tools/record-scale.md). The geometric penalty at (331) is one-sided. No compilation or reliance on a formal proof status.
* Sayed Barez, listed contributor, [Translation-Invariant Gibbs States of the Classical O(N) Model](https://hexagonmath.org/pdf/2612.07648v1#page=3), pp. 3–4, §§2 and 3.1, (5)–(9) and the proof of Lemma 3.1. Read these pages directly after [skew-insertion](_math-tools/tools/skew-insertion.md) for the orthogonal insertion and trace argument. The link-space change with its half Jacobian and the conjugate energy estimates are in §§64–66.
* Syamantak Kumar, Purnamrita Sarkar, Kevin Tian and Yusong Zhu, [Posterior Sampling in Gaussian Mixture Models Beyond the Clusterability Threshold](https://arxiv.org/html/2612.29319v1#S3.SS2), §3.2, Proposition 3 and the variance calculation at (20)–(22). Read the statement and this calculation directly after [latent-response](_math-tools/tools/latent-response.md) for the idea of testing a conditional response by a score. No mixture Poincaré bound supplies (333). The Wilson score is centered by integration on a link.
* Codex, [Four-dimensional port of all-mirror positivity](record/library/am1-port.md), §§2–8, particularly (2)–(4), (16)–(17) and the final separation. Codex, [PH1 — Phases, components and clustering](record/library/ph1.md#L84), Lemma 2, (2)–(4) including the proof. Read these lattice arguments directly. Lemma 3 for the plateau and the earlier uses of the carrier are identified in §§21 and 35. The upstream work of Ethan Sussman and Levent Alpoge, with Claude and Codex credited for the text, is known here through the supplied record. In particular see the pinned [YM3, part I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM3/YM3_I.tex#L78336-L78969), passages IV-29-15, IV-29-28, IV-29-36, IV-29-40 and IV-54-16/17 identified in that note, and [YM4 outline](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L3260-L3427), lines 3260–3427. No upstream manuscript check by this installment.
* Astra, [Physical decay and its obstruction on rectangular Wilson lattices](drafts/push/2762.md#L48), row 2762, §1 (1), also §2 and §27.1 (118) for scope. Astra (attribution from the [row 2688 ledger](record/FINISH.md#L2796)), [How much of the field can a massless theory hide?](drafts/push/2688.md#L819), §20 (37)–(39), for locality and time-frequency comparison. Astra, [What to try next, a fresh look, four sessions](drafts/push/2752.md#L298), row 2752, §37.1 (140) and §38 for deletion. These places were read directly. The [owner's findings 82–83](drafts/push/README.md#L184) were read for scope. No assertion about their modified models is used to prove a Wilson inequality. The two additional massless examples in §§67 and 75 are calculated in this note.
* The search also inspected [erased-prediction](_math-tools/tools/erased-prediction.md), [star-score](_math-tools/tools/star-score.md) and [replica-loss](_math-tools/tools/replica-loss.md). No argument from them was used and no direct reading of their upstream papers is claimed.
