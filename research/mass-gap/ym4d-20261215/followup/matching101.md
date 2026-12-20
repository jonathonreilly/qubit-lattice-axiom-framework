# MC101. Subtracting conditional action fluctuations before matching

20 December 2026 UTC. OpenAI GPT-6.3 Astra/max, delegated probe on 843ec5851. Working argument pending independent review. Pure four-dimensional isotropic Wilson SU(2), probability Haar, plaquette weight $\exp(-\beta h_p)$ with $h_p=1-\operatorname{Re}U_p$ and real part equal to half trace. No framework or empirical premise.

## 1. Results

There is an absolute $C$ such that, for large $\beta$, in a four-cube of integer side $b\ge\beta$ with **any** tangential boundary links fixed,
$$
 b^{-4}\operatorname{Var}(\beta H)\ \ge\ c-C\epsilon_\beta,\qquad
 c=9/2,\qquad \epsilon_\beta=\beta^{-2/3}\log(2\beta).                 \tag{1}
$$
Here $H$ sums the defects in the cube. Fixed faces may be omitted. No thermodynamic limit or phase hypothesis enters (1).

For matching use [MC100 §1](matching100.md)'s jointly ergodic volume-first phases with the stated symmetries, reflections and cones, including the Gibbs rule of [PH70 §1](phase70.md). Write $p(\beta)$ for the infinite-volume log partition per site with the above weights. Let $F_x$ be $\beta/4$ times the sum of centered defects on the 24 plaquettes of the unit four-cube at $x$. For every $\beta\to\infty$ and inverse spacing $m\ge\beta^3$, define $r\in(0,1/4)$ by
$$
\begin{split}
 Q_\beta(t)&=p(\beta(1+t))+p(\beta(1-t))-2p(\beta),\\
 D_\beta(t)&=Q_\beta(t)+(c-C_0\epsilon_\beta)\log(1-t^2)
                      +\epsilon_\beta t^2,\qquad D_\beta(r)=m^{-4}.   \tag{2}
\end{split}
$$
Use a sufficiently large fixed $C_0$ from (1), uniform also for couplings within a factor $5/4$ above or $3/4$ below the center. The solution is unique. This definition permits corners in $p$.

**Claim.** For the point reading $A_x=m^4r F_x$, every fixed strictly time-ordered product expectation is bounded uniformly on compact subsets, including arbitrary spatial coincidences. This gives the entire placement test [MC100 (1)](matching100.md), even with fraction one, and hence its subsequential analytic matching and simple vacuum on this ordered completion. With [MC98 §2](matching98.md)'s additional AR60 phase comparison and auxiliary heat hypothesis (3) the centered edge on this completion is at least $(3-\delta)/C_*$. No raw bound on the point values or on products of point values is required for that implication.

Without another input, $m^4r/m^2\to\infty$ uniformly for $m\ge\beta^3$ off sets of relative measure $o(1)$ in $[X,2X]$ as $X\to\infty$. Thus the $m^2 F_x$ normalization has only zero separated moments there. More quantitatively, using the **mean** estimate [DA33.1](divergence33.md) on large ordinary tori, for a set of relative Lebesgue measure $1-o(1)$ in each $[X,2X]$ as $X\to\infty$, simultaneously at every $m\ge\beta^3$,
$$
      m^2\beta^{5/16}/\log^K(2\beta)\ \le\ m^4r
             \ \le\ m^2\epsilon_\beta^{-1/2}                         \tag{3}
$$
for some fixed $K$. Thus on these couplings **all** separated moments at normalization $m^2\beta^s F_x$, $s<5/16$ fixed, tend to zero for every nonempty list. This includes choosing $m$ as an exponential function of $\beta$. The lower bound in (3) is for the multiplier only. Even for (2) a nonzero centered reflected norm, identification with the intended total space and the heat bound are open. [S18](coarse18.md) concerned covariance at $s=0$ for linear smears. [SC33](scalar33.md) tested a linear cut at finite spatial size. Here the order of the product is arbitrary but fixed.

## 2. A quadratic differentiation test

Fix the boundary of (1). Write $V=b^4$, and use the three invariant derivatives per free edge, differentiating $U_e$ by left multiplication by a unit imaginary quaternion generator. Write $X_i$ for each derivative, $Y_i=X_i^*=-X_i+\beta X_i H$, $M_{ij}=X_i X_j H$. Link indices include the color. Derivatives of each fixed order of $H$ are uniformly bounded for specified nonempty index lists and vanish unless all their links belong to one plaquette. Commutators of two derivatives vanish on distinct links and otherwise have bounded constant structure coefficients.

Let $\Delta$ be the nonnegative scalar lattice Laplacian on $\mathbb Z^4$, $P=1-\Delta/32$ and
$$
 N=\lfloor\beta^{1/3}\rfloor,\qquad G(z)=\frac1{32}\sum_{a=0}^{N-1}P^a(0,z).
$$
Use only starts $x$ at distance at least four from the boundary. For two such starts at $x,y$ and equal link directions, put the $3\times3$ block
$$
             A_{xy}=G(x-y)\operatorname{Ad} U(\gamma_{xy}),           \tag{4}
$$
using the transport carrying the color frame at $y$ to that at $x$. Other blocks are zero. To avoid confusion, $A$ in §§2–3 is a matrix. Choose paths from $x$ to $y$ by taking half the absolute steps in each direction rounded down, in increasing coordinate order with the appropriate signs, then the remaining odd singletons, then the same halves in reverse coordinate order. Order the singletons increasingly if the first nonzero displacement is positive and decreasingly otherwise. Use the empty path at zero. These are translation-covariant shortest paths with $\gamma_{yx}=\gamma_{xy}^{-1}$, so $A$ is real symmetric. Every specified derivative through order four of a block is bounded by $C G(x-y)$, since no link occurs twice. A derivative vanishes off the path.

Use
$$
       Z=\beta^{-1}\sum_{i,j} Y_iY_j A_{ij},\qquad
       E Z=0,\qquad E[Z\,\beta H]=E\sum_{ij} A_{ij}M_{ji}.
$$
The key second moment is
$$
 E Z^2=2 E\sum_{ijkl} A_{kl}A_{ij} M_{li} M_{kj}
                   +O(V\log(2N)/\beta).                              \tag{5}
$$
Here the derivative order matters. Write $B_{ki}=[X_k,Y_i]=-[X_k,X_i]+\beta M_{ki}$, with the last term a multiplier. In $\beta^2 E Z^2$ pair $A_{kl}$ with $X_l X_k Y_iY_j A_{ij}$. Commuting gives the following exact operator sum
$$
\begin{split}
 &Y_iY_j X_l X_k+B_{li}B_{kj}+B_{ki}B_{lj}\\
 &+Y_j B_{li}X_k+Y_i B_{lj}X_k+Y_i B_{kj}X_l+Y_j B_{ki}X_l\\
 &+[B_{li},Y_j]X_k+[B_{ki},Y_j]X_l+
     Y_i[X_l,B_{kj}]+Y_j[X_l,B_{ki}]+[[X_l,B_{ki}],Y_j].
\end{split}
$$
Move each leading $Y$ outside brackets onto the left as $X$. In the two $BB$ terms retain the two multiplier products of order $\beta^2$, equal after summation by symmetry of $A$. Other terms after these moves have size at most $C\beta G(x_i-x_j)G(x_k-x_l)$ per tuple. Indeed each bracket with three or four indices is a bounded first derivative operator plus a multiplier of size $O(\beta)$, supported on indices within bounded distance of one another. Multipliers commute with each other. This also explains why the last bracket incurs no second factor of $\beta$.

For each term the sum of $G(x_i-x_j)G(x_k-x_l)$ over possible tuples is $O(V\sum_z G(z)^2)$. With two close pairs in $BB$ the endpoints match within bounded distance, so this follows by Cauchy on each bounded shift. In $Y_jB_{li}X_k$, $l$ is close to $i$, $j$ lies on the path from $k$ to $l$ and $k$ on the path from $i$ to $j$, allowing a unit discrepancy between link and start. The two path lengths differ by at most a constant and the distance from $k$ to $j$ is bounded, by adding the two shortest-path equalities. The other three terms on that line exchange endpoints. With a triple bracket the last derivative hits the short path between two of the three close indices. In the first term both endpoints of either path lie on the other up to one step. Their lengths differ by at most two and the endpoints match up to bounded displacements, possibly reversed. This accounts for every term. Finally $\sup_z P^a(0,z)\le C(1+a)^{-2}$ by Fourier inversion since the symbol lies in $[1/2,1]$ and is at most $\exp(-c'|q|^2)$ for principal angles. Convolution gives $\sum G^2\le C\log(2N)$. This proves (5).

## 3. Flat traces and their errors

With identity links $M$ is the ordinary incidence Hessian $d^*d$ on one-forms for each color, by the expansion of $1-\operatorname{Re}$ to second order. On the full lattice, away from frequency zero, it has three nonzero eigenvalues $\widehat\Delta$ per color. Thus per site the flat first trace is $9\int(1-\widehat P^N)$ and the leading term of (5) is $18\int(1-\widehat P^N)^2$, with probability Haar in frequency. They are $9+O(N^{-2})$ and $18+O(N^{-2})$. Restricting the marked links in these flat traces to the box loses at most $C V(N+5)\log(2N)/b$ by the range of $G$, bounded neighboring shifts and the preceding squared sum.

We give details on the error from the actual links, since an absolute first-order path error would be too large. In a term of $M_{li}$ from a plaquette, insert the imaginary generators at the corresponding starts in the plaquette trace. An inverse edge puts a minus sign and inserts at the other end of its oriented occurrence, still the original start. Rotate cyclically and transport the second insertion to the first along the intervening plaquette arc. In these frames the matrix, up to the two incidence signs, has the form
$$
             (\operatorname{Re}U_p) I + K(\operatorname{Im}U_p)
$$
with $K$ skew and linear, by quaternion multiplication. The loop is based at the first insertion, and the same formula with the appropriate order applies to two insertions on one edge. Consequently each contracted color trace in (5) is, up to signs and the two $G$ factors, the trace of a single loop rotation with two such matrices in transported frames, allowing transposes. This loop follows the two paths and two short arcs. Its difference from the flat trace is bounded by
$$
             C\left(h_p+h_{p'}+|1-U_{\rm loop}|^2\right).
$$
Indeed the skew linear terms have zero trace against identity, the rotation trace differs from three by $O(|1-U_{\rm loop}|^2)$, and mixed products obey $2ab\le a^2+b^2$. The first trace uses one short path and one arc and has the same estimate with one defect.

For neighboring changes of the two endpoints, one path in (4) and the reverse of the other, joined by the short arcs, bound a lattice filling of at most $C(1+|z|_1)$ squares, $z$ the first displacement. To see this, pair corresponding runs in the two halves. Their starts and ends differ by bounded vectors, even if signs change, since the half counts change by bounded amounts and the singleton parts have bounded length. Connect the corresponding corners by bounded coordinate paths. Each long run and its mate bound a strip obtained by translating the first run one unit at a time by the start displacement, then correcting its bounded length discrepancy. Remaining bounded loops fill by interchanging successive coordinate steps and canceling inverse steps. These constructions can stay in the coordinate box of the corners and arcs by clamping each coordinate to that box, which collapses surplus faces. Choose the fillings by translation of one per displacement and local pattern. Telescoping the elementary moves and squaring bounds the squared chord by twice the filling size times the sum of the face defects with multiplicities. Thus summing over all starts at fixed displacement costs at most $C(1+|z|_1)^2 H$, including the endpoint terms. This uses translations of the **filling**, with no stationarity assumption on the boundary law.

Now $\sum_z(1+|z|_1)^2 G(z)^2\le C N$. In the double sum use the supremum estimate for the longer walk and the second moment $O(1+\min(a,a'))$ for the shorter. Summing $(1+\min(a,a'))/(1+\max(a,a'))^2$ costs $O(N)$. Bounded shifts are harmless by Cauchy. Finally $EH/V\le C(\log(2\beta)/\beta+1/b)$ uniformly. Restrict all free links to radius $\beta^{-1/2}$ of identity at Haar cost $\exp(-C V\log(2\beta))$, paying bounded defects within one layer of the boundary. This lower bounds the partition function. Convexity between zero and $\beta$ yields the mean estimate. Together the errors per site in the two traces and (5) are $O(\epsilon_\beta)$. Hence
$$
       \operatorname{Var}(\beta H)\ge E[Z\,\beta H]-E Z^2/4
                     \ge (9/2-C\epsilon_\beta)V ,
$$
by subtracting half of $Z$. This proves (1).

## 4. Paying only the remaining pressure

The limit defining $p$ exists by tiling, since deleting the plaquettes at cube interfaces changes log partition by at most $C\beta$ per boundary site. Use the same bound for remainders and arbitrary fixed outer conditions. By (1), box log partitions per site plus $(c-C_0\epsilon_\beta)\log u$ are convex for $3\beta/4\le u\le5\beta/4$ on sufficiently large boxes. This passes to $p$. Therefore $D_\beta(t)-\epsilon_\beta t^2$ is even convex on $[-1/4,1/4]$, zero at zero. This proves uniqueness and existence in (2) for large $\beta$, as well as the upper in (3).

Write $H_x$ for the uncentered unit cube sum divided by four and $e=\beta E H_x$. For any finite real array $|t_x|\le1/4$ the chosen phase obeys the following chessboard bound.
$$
 \log E\exp\left(\sum_x t_x F_x\right)
 \le \sum_x L_\beta(t_x),\qquad
 L_\beta(t)=p(\beta(1-t))-p(\beta)-te.                               \tag{6}
$$
Here is a direct proof. On an even equal-period torus normalize each exponential mark by the corresponding homogeneous product expectation to power $1/V_{\rm torus}$. Use the same centering throughout. Maximize the expectation of the normalized product over assignments of the finite set of coefficients, including zero. Choose a maximizer minimizing the number of unequal neighboring coefficients. Reflections through opposite site planes split the cells into two halves. Every mark reflects to the identical type because it sums a whole cube. The unperturbed Wilson law has reflection Cauchy by conditional independence given both planes and mirror symmetry. Hence both reflected doubles are maximizers. The mean of their disagreement counts drops by all disagreements across the planes. Choosing a plane crossing a disagreement proves constancy and gives maximum one. The homogeneous product uses $\sum H_x=H$ on the torus.

To pass to the phase, embed the original array in a finite cube of even side. Starting from its expectation, reflection Cauchy against one across an outer face bounds its square by the expectation of the two adjoining mirror copies. Double in all axes repeatedly. In the resulting large cube compare the product expectation to the periodic one. For detail, first set all marks on the outermost cell layer to one at log cost $O(\beta)$ per boundary site. Given the outer links, the two laws on the remaining interior links have densities comparable within $\exp(O(\beta))$ per boundary site by the same plaquette deletion argument. Restore the layer on the torus at the same cost. Apply the finite inequality, divide by the number of copies, and take the side to infinity at fixed array and $\beta$. This proves (6) without selecting phases by a finite-volume susceptibility test. Jensen in (6) gives $L_\beta(t)\ge0$, so $-e/\beta$ is a subgradient of $p$ at $\beta$. Subtracting the smooth logarithmic term preserves the corresponding supporting slope of the convex remainder. With $\ell(t)=-t-\log(1-t)$ this yields
$$
  0\le L_\beta(t)-(c-C_0\epsilon_\beta)\ell(t)
               \le D_\beta(t)-\epsilon_\beta t^2 \quad(|t|\le1/4).     \tag{7}
$$
The upper follows by adding the analogous nonnegative remainder at $-t$.

Tile by cubes of side $b=\lceil2\beta\rceil$ and condition on the tangential links of their boundary planes, denoted by $\mathcal T$. Interiors are conditionally independent. Indeed on any finite union of interiors the conditional Gibbs density factors and only uses the indicated skeleton. A face wholly on a plane is fixed. Every other face belongs to four unit cubes in just one block. Thus $Y_B=\sum_{x\in B}F_x$ equals the block energy times $\beta$ up to a conditionally constant term. For $|t|\le1/4$,
$$
 \log E[\exp(tY_B)\mid\mathcal T]\ge
      tE[Y_B\mid\mathcal T]+ b^4(c-C_0\epsilon_\beta)\ell(t).
$$
Its second derivative is at least $b^4(c-C_0\epsilon_\beta)/(1-t)^2$ by (1) at the shifted coupling with the very same boundary. Integrate twice. Using (6) and (7) gives
$$
 \log E\exp\left(\sum_B t_B E[Y_B\mid\mathcal T]\right)
                         \le \sum_B b^4 D_\beta(t_B).                  \tag{8}
$$
This is the contact subtraction. A variance estimate after averaging the boundary would not justify this step under the exponential tilt.

For a bounded smooth bump $\phi$ of fixed compact support on physical spacetime and any frequency $q\in\mathbb R^4$ put
$$
 S_q(\phi)=r\sum_x \phi(x/m)\exp(iq\cdot x/m) F_x.
$$
This uses the $m^{-4}$ Riemann factor on $A_x$. We have for each fixed $1\le a<\infty$,
$$
   \big\|E[S_q(\phi)\mid\mathcal T]\big\|_a
             \le C_{a,\mathrm{supp}}\|\phi\|_{C^1}(1+|q|).           \tag{9}
$$
For block-constant coefficients of modulus at most one in a fixed physical box the bound with constant right side follows by (8) at both signs for the real and imaginary parts. There are $O(m^4)$ cells and $D_\beta(t)\le m^{-4}$ for $|t|\le r$. For arbitrary cell coefficients of modulus at most one the unconditioned sum including $r$ costs $O(\epsilon_\beta^{-1/2})$ in the same norm. Indeed multiply those coefficients by $\sqrt{\epsilon_\beta}$, use (6)–(7) and $\ell(t)\le C t^2$, and recall $\epsilon_\beta r^2\le m^{-4}$. Exponential moments at both signs bound all fixed moments. Conditional expectation is contractive. Freezing the modulated bump once per block therefore costs at most $C b(1+|q|)\|\phi\|_{C^1}/(m\sqrt{\epsilon_\beta})$, proving (9). Each replacement depends only on boundaries of the blocks meeting the support, expanding it by $O(b/m)$ physically. It preserves every expectation with other insertions on disjoint blocks by conditioning the corresponding interiors. It can also be translated with its partition.

## 5. From the smeared estimate to the grid

We detail the uniform lattice version of the suffix argument of [FA97b §7](faces97b.md), now also in the time frequency. It upgrades (9) before extracting a distributional limit.

Choose smooth product localizations, one $\phi_i$ per point, with compact supports in strictly ordered time intervals. Write
$$
       S(q)= E\prod_{i=1}^n S_{q_i}(\phi_i),
           \qquad |q_{i,l}|\le\pi m,\qquad Q=\max_{i,l}|q_{i,l}|.
$$
For every fixed integer $d\ge0$,
$$
                       |S(q)|\le C_d(1+Q)^{n-d}.                     \tag{10}
$$
First take the conditional replacements of §4 separately. Hölder and (9) give the estimate with $d=0$, and the raw second norm of each partial product costs at most $C(1+Q)^{\#\text{factors}}$.

Use a suffix $i\ge j$ and coordinate $l$ with $|e^{-i\sum_{i\ge j}q_{i,l}/m}-1|\ge Q/(\pi m)$. Indeed each single phase is a quotient of successive suffix phases and $|e^{iu}-1|\ge 2|u|/\pi$ on the principal interval. Cut time in the gap just before $j$, using the vacuum for the empty prefix. Reserve $a_0>0$ physical time on the right, rounded to an integer in steps. With $L$ the reversed reflected conjugate prefix and $G_k$ the suffix moved back by that reserve, replace the suffix bumps inside $G_k$ by $\phi_i(\cdot+k e_l/m)$, leaving their phases unchanged. For $0\le k\le d$ form the conditional replacements in the same unshifted partition before moving back. If $U$ translates the suffix forward by one lattice step in coordinate $l$, we have
$$
    e^{-ik\sum_{i\ge j}q_{i,l}/m} S(q)
       =\langle L,U^k e^{-a_m H_m} G_k\rangle,                      \tag{11}
$$
where $a_m\to a_0$ is the rounded reserve and $H_m$ is the physical time generator as in MC100. Indeed after translating the suffix, reindexing restores the bumps and gives the displayed scalar phase. The translated conditional replacements still have the same pairing by the separated-block property. The transfer pairing therefore holds for these replacements as well. Use $U=R$ in the time coordinate and a unitary translation otherwise.

For $0\le h\le d$, $\|\Delta_k^h G_k\|\le C_d m^{-h}(1+Q)^{n-j+1}$ on the required indices, by the discrete product rule, (9) for the bump differences and raw contraction in the reflection space. Here $\Delta_k$ is the forward difference. Also $\|(U-I)^h e^{-a_m H_m}\|\le C_d m^{-h}$ by the time multiplier or the cone $|P_{m,l}|\le4H_m$ and the retained buffer, with the zero-transfer kernel killed. Taking $d$ differences of (11) at zero proves (10) for $Q\ge1$. The phase selection is on the circle, so there is no alias exception at the endpoints.

Lattice Fourier inversion integrates $S(q)$ against the opposite phase over the principal frequency boxes with factor $(2\pi)^{-4n}$. It returns the localized point expectation exactly. Taking $d>5n$ in (10) gives a uniform bound. Choosing the bumps equal to one on smaller boxes and using a finite cover proves the claim on compact sets. In particular a reflected norm squared uses a list doubled across a fixed buffer. The half-cell convention for centers and reflected cubes only translates the bump arguments by $O(1/m)$. The support and subexponential amplitude hypotheses of MC100 follow from $m\ge\beta^3$, (2) and bounded plaquette defects.

For the conditional edge take the smooth ordered future products. By MC100 §4 their span with the vacuum is dense, already with separate test functions and positive time margins by point approximation. Replacing the smeared factors by the conditional readings of (9) at $q=0$ preserves their separated reflected Grams and returns. Each such product has bounded raw fourth norm by Hölder, in a fixed physical box. Clip its real and imaginary parts at a fixed level and center. The raw second-norm error is uniformly $O(1/\mathrm{level})$. Under the hypotheses of the bounded-reading argument in [MC98 §2](matching98.md), AR60 (1) and MA63 (2) exclude the low band through each $E<(3-\delta)/C_*$ on each fixed clip. Contractivity transfers that exclusion to the unclipped product as the level grows. Passing fixed-time returns and using density gives the asserted conditional edge. This uses no equality between unconditioned raw moments and those of the replacements.

## 6. Size on coupling intervals

First we prove a qualitative result independently of DA33. In large open boxes $p(u)+c\log u=O(1)$ in the thermodynamic limit at $u\ge 2$. For the upper, drop all spatial plaquettes, gauge the temporal links to identity and integrate the spatial links up each column. Each retained temporal plaquette gives $\int\exp(-u(1-\operatorname{Re}g))\,dg\le C u^{-3/2}$ by the three-dimensional Haar ball volume, and their number per site tends to three. For the lower, gauge a maximal tree to identity and restrict each remaining link to a ball of radius $u^{-1/2}$. There are asymptotically three remaining links per site and the action per site is bounded on this set. Both gauge choices preserve independent Haar on the other links by conditioning on the tree or forest first.

By (1), distributionally $p''(u)\ge(c-C\epsilon_u)/u^2$ at large $u$. For example integrate the box version against each compactly supported nonnegative test before taking the limit. Thus $p(u)+c\log u+C'\epsilon_u$ is convex for large $u$ on taking $C'$ sufficiently large, since $\epsilon_u''\gtrsim\epsilon_u/u^2$ there. It is bounded, hence decreases to a finite limit. Its slopes at $u$ lie between the secant slope from $u/2$ to $u$ and zero, and are therefore $o(1/u)$. On $[X/2,3X]$ the function
$$
       f(u)=p(u)+(c-C_0\epsilon_*)\log u,\qquad
       \epsilon_*=\max_{[X/2,3X]}\epsilon_u
$$
is convex and Lipschitz with constant $a_X/X$ where $a_X\to0$ and we take $a_X\ge\epsilon_*$. For the quantitative result use $|\beta p'_V(\beta)+c|\le C\beta^{-5/8}\log^J(2\beta)$ from DA33.1 on sufficiently large equal tori. The derivative is in $\beta$ and there are six plaquettes per site. Integrating before the volume limit permits $a_X=C X^{-5/8}\log^J(2X)$.

The distributional second derivative of $f$ is a nonnegative measure $\nu$ of mass at most twice this Lipschitz constant on the interior. Choose $\eta_X\to0$ with $a_X/\eta_X\to0$. Except on a subset of $[X,2X]$ of length $O(Xa_X/\eta_X)$, every centered interval $I$ of radius at most $\beta/4$ at $\beta$ has
$$
         \nu(I)\le X^{-2}\eta_X\, |I|.
$$
Indeed cover compact subsets of the strict violation set by finitely many violating intervals, enlarging slightly within the outer window if needed. Select disjoint intervals in descending length. Triples cover the chosen compact set and the sum of lengths is bounded by total mass divided by the threshold. The same argument uses open intervals of slightly larger radii for atoms.

The second difference of $f$ at half-width $\beta t$ is the integral of $(\beta t-|u-\beta|)_+$ against $\nu$. Since $\epsilon_*\ge\epsilon_\beta$, this second difference plus $\epsilon_\beta t^2$ dominates $D_\beta(t)$. Thus on the good set $D_\beta(t)\le C\eta_X t^2$ for all $0\le t\le1/4$. Solving (2) gives $m^4r\ge m^2/\sqrt{C\eta_X}$. Take $\eta_X=\sqrt{a_X}$ for the qualitative conclusion or $\eta_X=a_X\log(2X)$ with the quantitative input for (3), increasing $K$ if necessary. The good set is independent of $m$. It need not contain any prescribed discrete sequence of couplings. No claim of a sharp power is made.

## 7. Discrimination and next test

* **Contact.** Independent cell energies distributed as gamma variables with shape $c$ and rate $\beta$ have pressure $-c\log\beta$ up to a constant, and the whole conditional variance comes from the independent cells. Formula (2) then gives $D_\beta(t)=\epsilon_\beta[t^2-C_0\log(1-t^2)]$, hence $r\sim m^{-2}/\sqrt{(1+C_0)\epsilon_\beta}$. Every separated centered moment is zero. This tests the subtraction, including why an increasing multiplier alone does not supply a state.
* **Massive and massless.** As comparisons to (9)–(11), Euclidean scalar fields with propagator $(|k|^2+M^2)^{-1}$ in four dimensions, $M>0$ or $M=0$, have uniformly bounded variances for modulated compact bumps. In the unit ball use the first norm of the bump and local integrability of $|k|^{-2}$, and outside use Plancherel. Gaussian moments give the remaining fixed orders. At positive time separation the Fourier integral over spatial momenta has positive weight $e^{-t\sqrt{|p|^2+M^2}}/(2\sqrt{|p|^2+M^2})$. The gapless case passes this test as well. Neither comparison claims the Wilson pressure.
* **Hidden state.** A separate independent two-level factor of physical energy $m^{-1}$ invisible to these marks leaves every tested moment unchanged, while its contribution to log heat is bounded by $\log2$. If a normalized rare indicator of probability $p_0\downarrow0$ is itself offered as a generator of a stationary redraw process of physical rate $\le1$, the event of no redraw in a fixed interval contributes at least $e^{-T}p_0(1-p_0)^4/p_0^2$ to the fourth moment of its centered $1/\sqrt{p_0}$-scaled reading averaged over that interval of length $T$. This fails a raw fourth bound when kept as the replacement. These are different laws and do not contradict the phase hypotheses.

For (2) test a **lower** on just one centered reflected norm at a fixed positive buffer, or the maximum over one compact region for a fixed word as in MC100 §4. This would give a surviving centered vector on a common subsequence. The multiplier in (2) pays for *all* remaining pressure, potentially still dominated by short-range fluctuations. Varying the conditioned block size and retaining its actual conditional log normalizer in (8) is one way to test this loss. Neither that lower nor a positive physical edge has been proved.

**Search and sources.** Compared S18, DA33, SC33, MA63, PH70, FA97b §7, MC98, MC100 and GA30. Default-branch searches for Wilson heat capacity, conditional action variance and quadratic divergence returned no files. Open-PR searches surfaced #10172, #10133, #10114, #10127 and #10128 as leads. No priority claim. Marie Ernst, Gesine Reinert and Yvik Swan, [First-order covariance inequalities via Stein's method, Proposition 3.1, (41), p. 2069](https://orbi.uliege.be/bitstream/2268/240926/1/First-order%20covariance%20inequalities%20-%20BEJ1182.pdf#page=19), use a centered adjoint and Cauchy for a one-variable lower variance bound. Zijing Ou, Ruixiang Zhang and Yingzhen Li, [Discrete Neural Flow Samplers with Locally Equivariant Transformer, Appendix A.1 Lemma 1 and A.2, pp. 22–24](https://papers.nips.cc/paper_files/paper/2025/file/b8f21f324ff277ba26aed2e944b7576b-Paper-Conference.pdf#page=22), use zero column sums to subtract a discrete rate-matrix control from a log-normalizer derivative. In (5) the needed analogue has two Haar adjoints and an explicit residual estimate. No discrete sampler theorem applies. Xiao Han, [A few observations around Gaussian domination and continuous symmetry breaking for spin O(N) model, Theorem 2.6 and §6 (6.4)–(6.9)](https://arxiv.org/pdf/2512.13449#page=19), computes a binary-tree leaf perturbation whose second derivative changes the domination test at large depth by summing correlations over pair distances. The tree factorization and spin-difference interaction are absent here. We instead use (6) with the actual homogeneous pressure. These readings are comparisons only.

[Exact finite tests](matching101.py) check the commutator identity, shortest path reversals, walk normalization and frequency selection. They do not test the imported phase, mean or thermal claims.
