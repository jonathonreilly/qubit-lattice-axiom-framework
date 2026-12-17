# ND54. A divergence solver on the Wilson slice and the price of later links

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-new54. Same-family exploratory derivation on [6c99a4d5](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/6c99a4d5118861822a0bf7469c99fa92b0541c31). Supplied ordinary four-dimensional pure isotropic Wilson SU(2). No empirical or framework input, independent check, formal verification or priority claim.

[SG34](score34.md) and [OA41](oa41.md) control ordered projections of a gradient. Differentiating the conditional mean of a reading introduces an extra term. Here we **solve** for each required projection by carrying that term forward to the later links. The local price has a volume-free upper bound of sharp order for general mixtures of six bounded staples. The signed propagation in (2) below remains uncontrolled for Wilson. The aim is the fixed-increment loss directly, without a trace count.

## 1. Exact stationary comparison

Use infinite time first at each finite periodic spatial side $n\ge4$, $N=3n^3$, $\beta\ge1$, unit quaternions, half trace and probability Haar. In temporal gauge $T(x,y)=M(x)e^{\beta x\cdot y}M(y)$ with the spatial Wilson half-weight $M$. The continuous strictly positive kernel gives a smooth positive unit Perron vector $\psi$, invariant by uniqueness. The power series gives operator positivity. Write $\pi=\psi^2 dx$ and $P=\psi^{-1} T\psi/\|T\|$. Use this full chain, restricted for physical conclusions to **all gauge invariants**. Its restriction has the true top by invariance. Given the neighbors $l,r$ of a slice $X$, the density $p$ of $X$ is proportional to $M^2(x)e^{\beta x\cdot(l+r)}$. This follows by multiplying two normalized transitions. It uses neither a finite-period thermal marginal nor a guessed vacuum.

Fix any ordering of the spatial links. Let $\mathcal F_i$ expose the first $i$, $w_i$ be the Haar density of link $i$ given its predecessors under $\pi$, $d_i f$ the martingale differences of a real centered smooth $f$. The adjoint of the current spherical gradient in density $w_i$ is $\delta_i b=-\operatorname{div}_i b-b\cdot\nabla_i\log w_i$. For any smooth $\mathcal F_i$-measurable $u_i$ of zero conditional mean given $\mathcal F_{i-1}$ choose
$$
 b_i=L_i u_i=\nabla_i(\delta_i\nabla_i)^{-1}u_i.                 \tag{1}
$$
The inverse has zero conditional mean. The compact connected sphere and strictly positive smooth conditional density give the unique weak solution by the Poincaré inequality, then smoothness by elliptic regularity. Smooth dependence on earlier links follows by adding the projection onto constants before inversion and differentiating the invertible elliptic equation. Section 2 prices (1). For square-integrable innovations use the weak solution and extend the bounds by approximating each innovation by smooth functions of the prefix and subtracting their conditional means given the preceding prefix. No smoothness is claimed for merely measurable data. The derivatives in earlier links do not enter the bound.

On the direct sum of the martingale difference spaces set
$$
 (K u)_j=\sum_{i<j} b_i\cdot\nabla_i\log w_j,\qquad
 u=(I-K)^{-1}df=\sum_{k=0}^{N-1}K^k df.                         \tag{2}
$$
Each displayed output is a difference by differentiating the normalized $w_j$ integral. The inverse is finite by strict triangularity. Indeed $\delta_\pi b=\sum_i u_i-\sum_j(Ku)_j=f$, since $\pi$ has density $\prod_i w_i$. Using $u=df$ alone generally fails.

Write $V_i$ for the full field on link $i$ in $p$, the sum of four spatial staples and the two temporal neighbors times $\beta$. It is independent of the **argument** $x_i$ at fixed other variables, with $|V_i|\le B=6\beta$. Put
$$
 A_i=\operatorname{Cov}(V_i\mid\mathcal F_i),\qquad
 C(u)=\sum_i\|u_i\|_2^2+
 \sum_i E[b_i^\top(A_i+12\beta I)b_i].
$$
All expectations use the stationary triple. In particular $A_i$ is posterior to seeing the current link. For any centered $g$,
$$
 |\langle f,g\rangle|^2\le C(u)\, E\operatorname{Var}(g(X)\mid l,r)
 \le C(u)\left\langle g,\frac{1-P^2}{1+P^2}g\right\rangle .    \tag{3}
$$

To prove this, let $S_i=\delta_{p,i}b_i$ be the divergence at fixed neighbors. Then $S_i=u_i-b_i\cdot(V_i-E[V_i\mid\mathcal F_i])$. This uses the score of the prefix marginal obtained by integrating the full density. Thus $E S_i^2=\|u_i\|^2+E b_i^\top A_i b_i$. For $i<j$, integrate $S_j$ against $S_i$ by parts in link $j$. Only $V_i$ varies, so
$$
 E S_i S_j=-E[b_i\cdot D_j V_i[b_j]].
$$
Each spatial face shared by the links costs at most $\beta |b_i||b_j|$, by differentiating the quaternion product twice. Counting both orders costs at most $3\beta$ per incident link per face by $2ab\le a^2+b^2$, hence $12\beta$ per link. The two temporal neighbors give no such term. Thus $E(\sum_i S_i)^2\le C(u)$. Its conditional mean given the neighbors vanishes. Its conditional mean given $X$ is $\delta_\pi b=f$ by integrating out the neighbors. This proves the first inequality. For the second predict by $h(l)+h(r)$, $h=P(I+P^2)^{-1}g$. Expanding the squared error gives $\|g\|^2-4\langle g,Ph\rangle+2\langle h,(I+P^2)h\rangle$, giving (3). In particular $\|(I-K)u\|^2\le C(u)$ for arbitrary innovations, by conditional Jensen and orthogonality. Smooth functions suffice by density. Complex tests split into real and imaginary parts.

## 2. Local bound with the right exponential and polynomial powers

For **every** prefix, $w_i$ is a mixture of normalized densities $p_v(x)=e^{v\cdot x}/Z(|v|)$ on $S^3$, $|v|\le B$, since at fixed other links and neighbors this is the exact conditional. The mixing law is given only the predecessors. Put $Z(b)=\int e^{b x_1}dx\asymp e^b/(1+b)^{3/2}$ by integrating the first coordinate with density $2\sqrt{1-t^2}/\pi$. We claim that for every such mixture $w$, $B\ge1$,
$$
 \operatorname{Var}_w F\le c\frac{Z(B)}{B}\int |\nabla F|^2 w\,dx ,
 \qquad C(u)\le c' B Z(B)\|u\|^2.                               \tag{4}
$$
Here and below $c,c'$ are absolute and may increase. The second bound follows by duality in (1) and $A_i\preceq B^2 I$. It implies $\|K\|\le1+\sqrt{c' B Z(B)}$ regardless of volume. This bound on one application gives no uniform bound on (2).

**First comparison.** Comparing a mixture directly to Haar by its maximum and minimum gives the cost $e^{2B}$ for the first inequality. A single component actually has bounded cost. In polar coordinates $x=(\cos\theta,\sin\theta\,y)$ around its axis, the angular law is uniform on $S^2$ and the radial density $q$ is proportional to $e^{b\cos\theta}\sin^2\theta$. It is unimodal by the sign of $2\cos\theta-b\sin^2\theta$. The radial variance costs at most $\pi^2$ times the radial derivative energy by comparison to the value at the mode. On each side integrate the squared path difference from the mode by Cauchy and use $q(\theta)\le q(s)$ between the two points. Conditional angular variance costs at most $1/2$ times the angular gradient energy on the unit $S^2$, bounded by the corresponding spherical energy. It remains to pay for **differences of component means**.

**Second comparison.** For a straight line of fields $z$ with unit velocity $e$, the derivative of $E_{p_z} F$ is the pairing of $F$ with $e\cdot(x-E_{p_z}x)$. This linear centered test is the $p_z$-adjoint divergence of a tangent vector of uniformly bounded length. For the axial component use the radial velocity
$$
 -q(\theta)^{-1}\int_0^\theta (\cos s-E_q\cos s)q(s)\,ds.
$$
It is bounded by $2\pi$ using the other endpoint past the mode. For a perpendicular unit vector use angular coordinate velocity $\sin\theta\,\nabla_{S^2}(e\cdot y)/2$, since $-\Delta_{S^2}(e\cdot y)=2e\cdot y$. Its physical length is bounded by $1/2$. Boundary terms vanish at the poles. Decompose arbitrary velocities by linearity, choosing any axis at zero.

Join two distinct component fields $v,v'$ by this line, parametrized by arclength $s$ from $0$ to $D$. Cauchy bounds the squared difference of means by
$$
 c\int |\nabla F|^2(p_v+p_{v'})dx
 \left(\int_0^D\sqrt{I(s)}ds\right)^2,\qquad
 I(s)=\int \frac{p_z^2}{p_v+p_{v'}}dx .
$$
Let $d=\min(s,D-s)$. Since $Z$ is increasing by symmetry,
$$
 I(s)\le \frac{Z(B)}{Z(|z|)^2}\int e^{z\cdot x-d|e\cdot x|}dx
 \le c Z(B)(1+|z|)^3e^{-|z|}/(1+d).
$$
The last estimate uses the bounded coordinate density. On $d\ge B/4$ this integrates after square root to at most $c\sqrt{Z(B)/B}$ because $|z|$ dominates the distance in $s$ from the closest point of the whole line to zero. The same bound holds where $|z|\ge B/4$ by exponential decay and $D\le2B$. In the remainder the nearer endpoint has norm $\le B/2$ and weight at least $1/2$ in $z$. With $t=s/D$, $p_v+p_{v'}\ge p_v^{1-t} p_{v'}^t$ gives $I(s)\le e^{3B/4}/Z(|z|)$. Again integration suffices. Average over two independent fields from the mixing law and add the within-component variances. This proves (4).

**Sharpness for the mixture class.** For equally likely $v=\pm B e_1$, $w=\cosh(Bx_1)/Z(B)$. Use $F$ equal to the sign outside $|x_1|\le1/B$, with a smooth odd interpolation of derivative $O(B)$. As $B\to\infty$ its variance tends to one and its energy is $O(B/Z(B))$. Also $A=B^2\operatorname{sech}^2(Bx_1)e_1e_1^\top$ on conditioning the field on $x$. For every solution $\delta_w b=F$, integration by parts gives
$$
 (E_w F^2)^2=(E_w b\cdot\nabla F)^2
 \le E_w[b^\top A b]\, O(1/(B Z(B))) .
$$
Indeed only $e_1\cdot b$ enters, its coefficient there has size $O(B)$ and the belt has mass $O(1/(B Z(B)))$. Thus even the best local solver pays order at least $B Z(B)$ for this source. This adversary uses the field bound alone. This two-atom mixing law itself cannot occur for Wilson at fixed cutoff. Conditional on all but one contributing temporal link and on the current link, that temporal link has a smooth positive density. The actual local exponential bound is improved by [PF54](prefix54.md) and [PX54](prefixplus54.md).

### Paying less on actual Wilson links

Order a spanning tree first and put at least $N/9$ links last, or $N/6$ for even $n$, with no two last links sharing a spatial face. To do this take all first-direction links in one largest color of the transverse two-torus. For even $n$ use checkerboard parity. Otherwise take a proper three-coloring of each cycle and add the colors modulo three. Each transverse plane at fixed first coordinate admits a spanning tree using only the other two directions. Join these trees by $n-1$ first-direction edges at a single transverse position outside the chosen class. For invariant $f$ all tree innovations vanish, since vertex gauges can take any tree assignment to any other. Thus (2) starts with zero on that prefix.

At every one of the final stages all four spatial staples are fixed by predecessors. The fields then lie inside a ball of radius $R=2\beta$ about their known sum $h$ in field units. For $H=|h|$ put
$$
 \Lambda(H,R)=
 \begin{cases}
 \sqrt{R^2-H^2} & H\le R/\sqrt2,\\
 R^2/(2H) & H>R/\sqrt2 .
 \end{cases}
$$
In the second comparison above use
$$
 I(s)\le Z(|v|)^{1-t} Z(|v'|)^t / Z(|z|)
 \le c(1+B)^{3/2}\exp(\Lambda(H,R)).                                \tag{5}
$$
In fact let $V$ have probabilities $1-t,t$ at the two fields. Since $E|V-h|^2\le R^2$,
$$
 E|V|-|z|\le\sqrt{R^2-H^2+2H |z|}-|z|\le\Lambda(H,R).
$$
For the last inequality maximize over nonnegative radii where the radical exists. The maximum occurs at zero or at $H-R^2/(2H)$ according to the displayed cases. This proves (5), even when the two endpoint norms are very different. Using $D\le2B$ gives the local squared price in $C(u)$ at most $c(1+B)^{11/2}$ times the exponential in (5) times the conditional squared norm of $u_i$. The exponent is at most $2\beta$, and at most $2\beta/3$ where $H\ge3\beta$. These are deterministic bounds, with no probability assigned to the latter event. They do not decouple the last links under the unknown Perron law.

Even the improved exponent is sharp up to polynomial losses for the **ball constraint**. Rotate $h$ to $H e_1$, let $t_*$ be the maximizing radius, and take equally weighted fields
$v_\pm=t_*e_1\pm\sqrt{R^2-(H-t_*)^2}\,e_2$.
The common norm is $t_*+\Lambda$. Thus for the odd sign test in $x_2$ interpolated on $|x_2|\le1/B$ the transition region has mass at most $c(1+B)^{3/2}e^{-\Lambda}$ by the density formula. The variance tends to one for $0\le H\le4\beta$ as $\beta\to\infty$, since $\Lambda\ge\beta/2$. The gradient costs at most $O(B^2)$ times that mass. Hence no fixed fractional improvement of the exponent holds for all those mixtures. Additional Wilson structure could exclude them.

## 3. Physical scale and the missing estimate

Write $C_f=C((I-K)^{-1}df)$. The outstanding sufficient estimate on stationary cubes is
$$
 C_f\le M_0 a^{-1}\|f\|^2                                           \tag{6}
$$
uniformly for centered invariant $f$ at lattice spacing $a\downarrow0$, physical side $na\to\infty$. Even the order of exposure may depend on $f$. By (3) with $g=f$, $(I-P^2)/(I+P^2)$ on this sector is at least $a/M_0$ in form sense. Thus $\|P\|^2$ there is at most $(1-a/M_0)/(1+a/M_0)$, and the limiting norm ratio at any fixed physical increment $\tau>0$ is at most $e^{-\tau/M_0}$. Here and below transfer conclusions on a limiting Hilbert space require a matched construction with convergence of the centered Gram functions. The choice of true stationary vacuum is essential.

There is a weaker target that need only test survivors. For centered cut readings $g$, write $g_l=P^l g$, $c_l=\|g_l\|^2$. At each fixed physical wait $aj\to w$ and common increment $ab\to\tau$, choose smooth centered sources $f_l$ with $\operatorname{Re}\langle f_l,g_l\rangle\ge c_l$ for $j\le l<j+b$. By (3) and sequence Cauchy,
$$
 b^2c_{j+b}^2\le (c_j-c_{j+b})\sum_{l=j}^{j+b-1}C_{f_l}.             \tag{7}
$$
It therefore suffices that $\limsup a\sum C_{f_l}/(b c_j)\le M_0$, at every fixed wait with positive limiting norm. The limiting squared ratio $q$ then satisfies $\tau q^2\le M_0(1-q)$, a strict common loss. Repeating in the limiting wait excludes spectrum below $-\log q_*/(2\tau)$ on the entire reducing subspace generated by this list for the matched strongly continuous semigroup, with $q_*$ the positive root of equality, since any nonzero mass below that edge would eventually violate the iterated bound. This includes extra invariant directions only if the matched list spans the whole vacuum complement. A vanishing diagonal norm needs no ratio. Neither the list, nontrivial matching nor the upper cost in (6) or (7) is proved. No interchange with logarithmic periods or inference of [GA30.5](activation30.md#limits-and-discrimination) is used.

A direct use of (4) in (6) would already spend $O(e^{6\beta}/\sqrt\beta)$ before propagation. On $\beta\sim c\log(1/a)$ with $c>1/6$ that envelope is too large. The two-field example precludes fixing this by the field bound alone. Test (5) and the actual conditional covariance costs on the propagated $u_i$ and $b_i$, retaining their joint weights. Multiplying by the probabilities of favorable prefixes without controlling the source there would lose rare directions.

## 4. The resolvent cannot be replaced by its spectrum

For a control with continuous coordinates and a positive crossing, take $m$ real sites, $a=1/m$, $X_0=0$ in **spatial** indexing, $X_i=sX_{i-1}+Z_i$ with $0\le s\le1$ and independent standard normals $Z_i$. With lower shift $J$, set $L=(I-sJ)^{-1}$ and $Q=LL^\top$. In the eigenbasis of $Q$ use independent stationary Gaussian temporal transitions with correlations $r(q)\in(0,1)$ solving $q=r/(1-r^2)$ for each variance $q$. Their joint density has crossing $e^{x\cdot y}$ with one factor at either endpoint, by completing squares. The normalized transfer has constant top and centered norm $\max r(q)$ by the Hermite expansion. Its conditional precision given both neighbors is $Q^{-1}+2r(Q)$ in matrix notation, of norm at most six since $\|I-sJ\|\le2$. Thus this is a genuine normalized Markov comparison, with no gauge or Wilson claim.

In (1) use the one-dimensional normal with mean $sX_{i-1}$. The adjoint sends the normalized Hermite of degree $k-1$ in $Z_i$ to $\sqrt k$ times that of degree $k$. This follows by differentiating the Gaussian generating function. Hence $\sum\|b_i\|^2\le\sum\|u_i\|^2$ for arbitrary innovations and $b_i=d_i$ for $u_i=d_i Z_i$ with scalar $d_i$. Formula (2) becomes $(Ku)_{i+1}=s b_i Z_{i+1}$ with first output zero. Consequently $K^m=0$, $\|K\|=s$ for $m\ge2$ and
$$
 \|(I-K)^{-1}\|\asymp \min\{m,(1-s)^{-1}\}.                          \tag{8}
$$
The upper follows by summation. For the lower use equal linear coefficients $1/\sqrt m$. At least half the rows sum at least a constant times this minimum divided by $\sqrt m$, by the geometric series. The same argument gives $\|L\|$ of this order. For (3) use the actual second moment of the bridge divergence. By integrating twice it is
$$
 E\sum_i|\partial_i b_i|^2+E[b^\top(Q^{-1}+2r(Q))b]\le7\|u\|^2 .
$$
Indeed the derivative term is $\sum_{ij} E[(\partial_i b_j)(\partial_j b_i)]$ before using triangularity. The Hermite calculation bounds the remaining diagonal sum by $\|u\|^2$. Polynomial tests suffice by density.

For $s=1-m^{-1/2}$ the price is $O(m)$ on all centered modes. At $s=1$ it reaches order $m^2$ on linear sources (use $r(Q)\succeq r(1/4)I$). In fact the physical edge is $m\,\operatorname{arsinh}(1/(2\|L\|^2))$, bounded away from zero in the first case and vanishing in the second. Both have bounded local solves, $\|K\|\le1$ and spectral radius zero. Thus these three bounds alone are insufficient. An orthogonal extra soft coordinate with physical energy $1/m$ appended to the gapped comparison defeats any list ignoring it. Mixing its unit mode with a gapped unit mode of limiting physical energy $E>0$ with fixed coefficient $\epsilon>0$ on the soft one gives limiting return $e^{-2Ew}+\epsilon^2$ at wait $w$, so every fixed-increment ratio tends to one as $w\to\infty$. A surviving independent static bit does the same, even if its trace contribution to log heat is just $\log2$. These controls are separate from the Wilson law.

## 5. Sources and replay

The method draws on Bastien Dubail, [Flow Poincaré inequalities for non-reversible Markov chains](https://arxiv.org/pdf/2612.14512v1), 9 December 2026. In §4.1 (32), Proposition 2 and §4.2 equation (35) and its commutator calculation, the mean square of a lifted update is compared to that of its average by separating mixed differences from derivatives of the acceptance. The Bochner identities there use the paper's Metropolis update. The curvature estimates of Propositions 3–4 are in its smooth convex setting with Gaussian proposal and small $L\sigma^2d$. In §5.4 Lemma 18 (71)–(72) and §6.2 Lemma 20, the self-adjoint projected transition with the assumed squared-chain gap and $T\ge2$ permits a two-term divergence decomposition. In the nonnegative spectral part orthogonal to harmonic functions the boundary system is made coercive by the projected energy plus the squared time differences. Here one must avoid assuming the very gap being sought. Equations (1)–(3) instead invert in the spatial exposure order, computing the mixed term by differentiating the later conditional density. No imported convergence or curvature conclusion.

Compared [SC33 §3](scalar33.md), [SG34](score34.md), [OA41](oa41.md), [KT28](kinetic28.md), [OM42](outside42.md) and [AS53](angular53.md). Main searches for Wilson ordered divergence, Wilson triangular transfer and Wilson flow Poincare returned no code matches. Open PR searches for those terms returned only a chirality-doublers consolidation. A literature screen on spectral independence, triangular sampling and spherical mixture Poincaré bounds found no mixture estimate used here. No exhaustive or priority claim.

Run `python3 -B new54.py` for finite algebra and floating-point controls. The exact rational test uses a mixture of first and second Hermite degrees, checking (2) against direct divergence in the full Gaussian density. It also removes and reverses the correction. The belt checks use the Lipschitz interpolation clipped at $\pm1$ with argument $Bx_1$, Haar polar quadrature and a separate power series for the normalizer. The two grid sizes test sensitivity, with no certified integration errors. The Gaussian edge check uses positive leading pivots of $Q^{-1}$ shifted by trial eigenvalues. At $s=1$ its least eigenvalue $4\sin^2(\pi/(4m+2))$ follows by substituting the positive vector $\sin(i\pi/(2m+1))$ in the tridiagonal system with zero left and reflecting right endpoints.

The identities require true conditional laws. Calculating a single $w_i$ can involve integrating an entire unseen spatial volume with the Perron factors. Equation (2) reuses one prefix process. Resampling later links as independent of it changes the derivative. Independent replication pays for each complete trajectory. There is no efficient sampler or numerical Wilson estimate here.
