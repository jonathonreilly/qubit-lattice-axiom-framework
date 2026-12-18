# PE60. A capped covariance test on two independent thermal circles

18 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-period60. [Input 0252b892](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/0252b89283a52d0b7b9efa1575f92ca56ecb458f). Same-lineage exploratory proofs and diagnostics. No empirical or framework premise. [PE57](period57.md) · [PE58](period58.md) · [CR59](critic59.md) · [GA30](activation30.md).

## 1. The thermal test

Take isotropic pure 4D Wilson SU(2), probability Haar, plaquette cost $H_p=1-\tfrac12\operatorname{ReTr}U_p$, weight $\exp(-\beta\sum H_p)$, $\beta\ge2$, even period $M\ge1024$, spatial torus side $n=4M$, $N=3n^3$. Use its full symmetric transfer $T$ with temporal integration and spatial half weights, $R=T/\|T\|$, $x_j=\operatorname{Tr}R^j-1$.

At each of two opposite temporal crossings use the [PE57 §1](period57.md) signal. It is the sum of the two adjacent spatial rows transported into a common frame, with an extra independent Haar rotation at every vertex of that frame. Call the signals $X,Y$, each in $\mathbb R^{4N}$. Each quaternion entry has norm at most two. Under $P$ use one ordinary period-$M$ circle and observations
$$
 D_s=sX+B_s,\qquad E_t=tY+B'_t,\quad 0\le s,t\le\beta
$$
with independent standard Brownian motions independent of the circle. Under $Q$ use **two independent** period-$M$ circles, one supplying $X$, the other $Y$, hence independent observation paths. Subscripts $s,t$ on the laws refer to the displayed observations at those times. The paths up to them have the same likelihood ratio, by the independent Brownian bridges conditional on the endpoint values.

At each point of the square use the **one-circle posterior** at the displayed fields, even when these came from $Q$. Write
$$
 C(s,t)=\operatorname{Cov}_P(X,Y\mid D_s,E_t),\qquad
 H=\int_u^\beta\!\int_u^\beta\|C(s,t)\|_F^2\,ds\,dt,\qquad
 L=E_Q\min(H,1/4),\quad 0\le u\le1.
$$
Average over the same pair of paths throughout the square before capping. Put
$$
 k=2\max_{(s,t)=(u,\beta),(\beta,u)}
 D_{\rm KL}(Q_{s,t}\Vert P_{s,t}),\qquad
 e=k+(2\sqrt k+3\sqrt L)^2,\qquad \delta=8L+3e/4.
$$
For $A=\int\sqrt{dP_{\beta,\beta}\,dQ_{\beta,\beta}}$ the affinity of the terminal laws,
$$
 \boxed{\quad 1-\delta\le A\le (1+x_M)^{-1/2},\qquad
 k\le C_0 N\left[u^2\min(1,(1+c_V)^2/\beta^2)+u^4\right],\quad
 c_V=62+6\log\beta/(Mn^3).\quad}                                      \tag{1}
$$
In particular $u=0$ gives $\delta=59 L/4$. The upper on $k$ uses [RC55 §3](rare55.md). The capped comparison at $u=0$ needs no plaquette budget. The open input on the actual path is small $L$. Unlike [PE57 (3)](period57.md), this asks for a bounded functional under independent marginals. Section 5 separates the two requirements.

For the spectral inequality write $P_1,P_2$ for the two transported rows at one crossing. The Gaussian likelihood relative to a centered normal at precision $\beta$ multiplies the crossing weight $\exp(\beta P_1\cdot P_2)$ by $\exp(D_\beta\cdot(P_1+P_2)-\beta|P_1+P_2|^2/2)$. The product is $\exp(-\beta N+D_\beta\cdot P_1+D_\beta\cdot P_2)$. The original temporal field and extra frame amount to two independent Haar vertex fields. Integrating the two sides gives $T=F F^*$ with a positive row-to-field kernel, including the spatial half weights and split constants. The two opposite labels have density $K(d,f)^2/\operatorname{Tr} T^M$ relative to product centered Gaussians, $K=F^*T^{M/2-1}F=(F^*F)^{M/2}$. Pair $K$ with the two unit square roots of the marginal densities. Its norm is $\|T\|^{M/2}$. This proves the upper on $A$ and explains why arbitrarily rare stationary sectors cannot be deleted from this test.

## 2. A pair of one-parameter martingales

The lower on $A$ holds for arbitrary bounded finite-dimensional signals and any finite precision horizon in place of $\beta$. Define
$$
 a(s,t)=E_P[X\mid D_s,E_t]-E_P[X\mid D_s],\qquad
 b(s,t)=E_P[Y\mid D_s,E_t]-E_P[Y\mid E_t].
$$
Under $Q$ the innovations $dW_s=dD_s-E_P[X\mid D_s]ds$ and $dW'_t=dE_t-E_P[Y\mid E_t]dt$ are independent Brownian motions in the respective observation filtrations. Indeed each is a continuous martingale by conditional expectation, with identity quadratic variation per unit time. Independence allows **the entire opposite observation path** to be fixed in each of the two calculations below. Under $P$ that extension of the filtration would generally change the compensator.

The likelihood given signals is the product of $\exp(D_s\cdot X-s|X|^2/2)$ and its $Y$ counterpart. Each weighted or unweighted prior average solves the backward heat equation separately in its field. The gradient in $E_t$ of the ratio giving the joint posterior mean of $X$ is $C$. In Itô's quotient rule the drift relative to zero-field Brownian motion is minus this gradient times the joint posterior mean of $Y$. The marginal innovation adds back the marginal mean. Thus under $Q$
$$
 d_t a=C\,dW'_t-C b\,dt,\qquad d_s b=C^\top dW_s-C^\top a\,ds.       \tag{2}
$$
Similarly, for fixed $t$,
$$
 \log(dP_{v,t}/dQ_{v,t})=\int_0^v a(s,t)\cdot dW_s
                     -\tfrac12\int_0^v |a(s,t)|^2ds.                \tag{3}
$$
The initial likelihood ratio is one since the separate marginals agree. Interchange roles for the other direction. In particular the expected full squared norm of $a(\cdot,u)$ and that of $b(u,\cdot)$ are each at most $k$. Also $E_Q\int_0^u |a(s,\beta)|^2ds\le k$. Positivity of Gaussian densities and bounded signals justify the formulas at all finite fields.

Treat the first martingale in (2), started at $u$, as taking values in $L^2([u,\beta],ds)$ with the $X$ coordinates. Stop when its integrated squared Hilbert–Schmidt integrand reaches $1/4$, or at the terminal time. The isometry gives terminal expected squared norm $L$. Doob's inequality gives expected squared supremum at most $4L$. The second calculation uses $L^2(dt)$ with its **own** stopping time. These follow also by finite orthogonal projections and passage to the limit, since the integrands are bounded. On $G=\{H\le1/4\}$ both stopped processes agree with the unstopped ones, up to null sets. No joint stopping theorem is used.

Let $U=\sup_t\|a(\cdot,t)\|_{L^2(ds)}$ and $V=\sup_s\|b(s,\cdot)\|_{L^2(dt)}$ on this square. For the first drift in (2), at every $t$,
$$
 \int_u^\beta\left|\int_u^t C(s,z)b(s,z)\,dz\right|^2ds\le H V^2
$$
by Cauchy at each $s$. Hence $\|\mathbf1_G U\|_{L^2(Q)}\le\sqrt k+2\sqrt L+\|\mathbf1_G V\|_{L^2(Q)}/2$ and likewise in reverse. Both norms are at most $2\sqrt k+4\sqrt L$. At the terminal value use the isometry in place of the maximal estimate. This gives
$$
 E_Q[\mathbf1_G J]\le e,\qquad J=\int_0^\beta |a(s,\beta)|^2ds.
$$
Here the first $k$ in $e$ pays for the disjoint omitted interval $[0,u]$.

Finally stop the martingale in (3) for $t=\beta$ at bracket four, writing $Z$ for its stopped terminal value. Since $Q(G^c)\le4L$ and $F=G\cap\{J\le4\}$, we have $Q(F^c)\le q=4L+e/4$, $E_Q Z=0$ and $E_Q Z^2\le e+16L=4q$. On $F$ the square root likelihood is at least $1+Z/2-J/4$. Its integral there is at least $1-q-\sqrt{4q^2}/2-e/4=1-\delta$. This proves (1). It also controls both log likelihood tails. For $z>0$, each of $Q(\log(dP/dQ)<-z)$ and $P(\log(dP/dQ)>z)$ at full precision is at most $2\delta/(1-e^{-z/2})^2$ by integrating the squared difference of square roots in the appropriate law. The displays here are the exact Gaussian cuts, distinct from [CR59 §3](critic59.md)'s raw rows.

## 3. Wilson cost of deleting two strips

Condition on a signal before the extra frame rotation. For fixed quaternions $v_e$ with $|v_e|\le2$, the signal in the observation is $Z_e=g_i v_e g_j^{-1}$ at $e=ij$, with independent Haar $g_i$. Let $m_v(d)$ be its posterior mean given the single field $d$ at precision $s$. The tilt of the frame is just $\exp(\sum d_e\cdot Z_e)$ because the squared signal norm is constant. Uniformly in all pins,
$$
 (m_v(d))_e=|v_e|^2 d_e/4+
 O\left(\Big(\sum_{f\in B_e}|d_f|\Big)^3\right),                      \tag{4}
$$
where $B_e$ consists of edges incident on the endpoints of $e$ or on their nearest neighbors. Fix the remaining vertex rotations. Taylor-expand the conditional mean in a scalar multiplying the fields of $B_e$ from zero to one. Its third derivative is a fourth joint cumulant bounded by a constant times the indicated cube by boundedness. Under zero tilt, changing the sign of any integrated vertex removes products of odd incidence there. Of products with $Z_e$ and one more edge only the repeated edge survives, giving the displayed coefficient by uniformity on the quaternion sphere. With two more edges both endpoints would need one additional incidence each, and their other ends are integrated. This requires a triangle, absent on the cubic torus. An extra copy of $e$ would instead require an edge with no integrated endpoint, absent in $B_e$. Thus (4) holds before and after averaging exterior rotations.

Write $\mu_v$ for the single-field output law at $u$ from this orbit. Formula (3) applied to two single-channel priors, with the true innovation taken under $\mu_v$, gives
$$
 2D_{\rm KL}(\mu_v\Vert\mu_w)=\int_0^u E_v|m_v(D_s)-m_w(D_s)|^2\,ds
 \le C\sum_e\left[u^2(|v_e|^2-|w_e|^2)^2+u^4\right].
$$
Indeed each field entry has second moment $O(s)$ and sixth moment $O(s^3)$ for $s\le1$. The sets $B_e$ have uniformly bounded size.

At fixed $E_\beta$, the $Q$ law of the other field mixes $\mu_v$ with its ordinary unconditional pins. Its $P$ law mixes $\mu_w$ with the pins conditioned on $E_\beta$. The extra frame is independent of both choices. Apply joint convexity of relative entropy with a product coupling of these two pin distributions. Averaging $E_\beta$ restores ordinary thermal marginals for **both** pins. For each crossing $|v_e|^2=4-2H_{p(e)}$. The price therefore involves just the ordinary second plaquette moment. The bound $E\exp(\beta H_p/12)\le\exp(c_V/6)$ of RC55 gives $E H_p^2\le C\min(1,(1+c_V)^2/\beta^2)$ by integrating the tail capped at one and using $H_p\le2$. Reverse the cuts for the other axis. This proves the $k$ bound. For $\log\beta=O(Mn^3)$ one may take any $u=o(\min(\beta/\sqrt N,N^{-1/4}))$. This calculation keeps the radial response, consistent with the distinction in [FC52](forest52.md) between directions and full observations.

## 4. Replication, order of averaging and price

For a random uniform point $(s,t)$ in $[u,\beta]^2$ redraw four independent complete period-$M$ posterior circles given the **same** two fields, each with both cuts present. The conditional score
$$
 Y_*=\frac{(\beta-u)^2}{4}
 \big[(X_1-X_2)\cdot(X_3-X_4)\big]
 \big[(Y_1-Y_2)\cdot(Y_3-Y_4)\big]
$$
has mean $H$ conditional on the two outer paths, after the uniform point average. This follows from $E[(X_1-X_2)(Y_1-Y_2)^\top]=2C$ at fixed fields and independence of pairs. It has absolute value at most $B=64 N^2(\beta-u)^2$. Sampling a separate hidden arc on one side of a pair would lose the joint moment. Reusing a single pair twice gives a squared length even for independent signals.

For additive tolerance $\varepsilon>0$ and failure probability $\eta\in(0,1)$ take
$$
 m=\max(1,\lceil4B^2/\varepsilon^2\rceil),\qquad
 j=\lceil1/(16\eta\varepsilon^2)\rceil .
$$
Form $m$ scores with independent points and completions given one outer pair of paths. Clip their average to $[0,1/4]$. Repeat with $j$ independent outer pairs and average. The clipping bias is at most $B/\sqrt m$ by the conditional variance and Lipschitz property. The outer variance is at most $1/(64j)$, giving the assertion by Chebyshev. Draw the outer paths only at the sampled times by sorting and taking independent normal increments for each path. Drawing fresh outer noises at each point would implement a different cap.

This uses $2j$ ordinary thermal draws and $4mj$ conditional thermal draws. In the unit real, Haar, normal and uniform draw convention of [PE57 §3](period57.md) the expected work is
$$
 O\left(j[(2+4m)Mn^3e^{13\beta n^3}+m\log(2m)]\right).
$$
Indeed the two observed crossings have nonnegative residual coupling $\beta-s,\beta-t$ and unary fields after changing gauge. Unary spherical tilts are sampled beforehand, with the field-uniform proposal in PE57. Recursive rejection at bisections costs at most $e^{2\beta}$ per crossing face in the branch count. The two initial spatial bisections and subsequent simultaneous ones charge at most $18M(n^2+n^2/4)+24(27/19)M^3<(13/2)n^3$ on each descending branch. This holds pointwise in the fields, so independent recombination causes no extra normalizer price. The resulting bound is very large and supplies no affordable continuum simulation. If a replacement horizon in §6 equals $u$, the square is empty in area and $L=0$ without sampling.

## 5. Discrimination and physical implication

From (1), $x_{2M}\le x_M^2$ gives the sufficient condition
$$
 \limsup L < \frac4{59}\left(1-(1+1/\sqrt{44})^{-1/2}\right)
             \simeq 0.0045967063,\qquad k=o(1).                       \tag{5}
$$
It yields $x_{2M}\le1/44$ eventually. Conversely any extra normalized transfer level tending to one over $M$ steps forces $\liminf L\ge(4/59)(1-1/\sqrt2)>0.01985$ when $k=o(1)$. This uses the full spectrum irrespective of eigenfunction concentration. For $a\downarrow0$, $M\to\infty$, $aM\le D_0<\infty$, apply [HD54 (1)](hard54.md) with seed period $2M$, spatial side $4M$. Under its premises, enlarge first at each fixed coupling. Only with the [PE55](period55.md) and [PB55 §5](pinned55.md) limit hypotheses on means and reflected Grams for a nontrivial total matched algebra and strong continuity would this give a simple vacuum and a whole-complement norm factor at most $\exp[-\tau(\log44-3.775)/(2D_0)]$ at every physical increment $\tau>0$, including after normalization at any wait with nonzero norm. [GA30](activation30.md) at logarithmic periods has a different order of limits and its spatial differences alone cannot see a second invariant.

Here is a non-Wilson control where information diverges but the capped test passes. In dimension $r+1$ let $v_0=0$, $v_i=e_0+e_i$ for $1\le i\le r$, $w_0=1-p$, $w_i=p/r$ with $0<p<1/2$. At terminal precision $S$ let
$$
 f_i(d)=\exp(d\cdot v_i/2-S|v_i|^2/4),\qquad
 K=\sum_i\sqrt{w_i}\, f_i\otimes f_i
$$
on the centered Gaussian of covariance $SI$. This is a strictly positive kernel and PSD operator. Use $K$ as the transfer over one half-period. The thermal law proportional to the entrywise square of $K$ is exactly the two-channel law with common signal $X=Y=(v_i+v_j)/2$ of probability proportional to
$\sqrt{w_i w_j}\exp(-S|v_i-v_j|^2/4)$ over ordered pairs. This follows by completing squares. The off-diagonal weight $\omega$ is at most $(r+1)e^{-S/2}$, and $\operatorname{Tr}K^2=1+\omega$, $\|K\|\ge\sqrt{1-p}$. Take $p\downarrow0$, $r=\lceil\exp(p^{-2})\rceil$, $S=64\log r$. The excited normalized heat tends to zero. The variable equal to $i$ on diagonal pairs and zero otherwise has entropy at least $p\log r/(1+\omega)$. Either observation decodes it by thresholding coordinates $1$ to $r$ at $S/2$, with error at most $\xi=\omega+r e^{-S/8}$. By the entropy chain rule the mutual information is at least this entropy minus $2[h_2(\xi)+\xi\log r]$, where $h_2$ is binary entropy in nats and $\xi$ is small. Thus the information tends to infinity.

For $L$ at $u=0$ under $Q$ both true signals vanish except with probability at most $2(p+\omega)$. Conditional on two zero signals, each marker Brownian motion in coordinate zero stays below $b+s/8$ at all times $s$ except with probability at most $e^{-b/4}$ by the exponential martingale. On this common good event, at $(s,t)$ the marker likelihood of each nonzero candidate with marker $a\in[1/2,1]$ is at most $e^{2b-(s+t)/16}$ since $a^2/2-a/8\ge1/16$. The other-coordinate likelihood has expectation one independently of the markers. The posterior mass $z$ of nonzero signals is bounded by their likelihood-weighted sum divided by the zero term. The covariance is PSD since the candidate signal is common to the two cuts. Its squared Frobenius norm is at most $(2z)^2\le4z$ by the trace. Integrating therefore gives
$$
 L\le \tfrac14[2(p+\omega)+2e^{-b/4}]
           +1024 e^{2b}(p+\omega)/(1-p).
$$
Taking $b=\log(1/p)/4$ proves $L\to0$. Conversely $r=1$, $p=1/2$, $S\to\infty$ gives two nonzero eigenvalues $(1\pm e^{-S/4})/\sqrt2$ by the Gaussian Gram. Their ratio tends to one, forcing failure of (5). These comparisons establish a distinction between two sufficient criteria on positive thermal kernels. They are not examples of Wilson scaling.

The unresolved estimate is (5) for the one-circle posterior evaluated on independently paired thermal paths in the remaining precision square. A sufficient next step is to find events of $Q$ probability $1-\gamma$ where the integrated response is at most $h<1/4$ with $(1-\gamma)h+\gamma/4$ strictly below the right side of (5). Keep this test when the unbounded information is dominated by a rare shared label. A small unconditioned covariance or one observed small value at a random precision does not supply the bound. Matching, enlargement premises and independent verification remain separate.

## 6. Direct comparison for the complete opposite rows

The following variant acts directly on [CR59 (4)](critic59.md) at $r=2$. Allow either $n=4M$ or $n=2M$, with $M$ still the circumference. Take $X,Y$ to be the **actual spatial rows** at times $0,M/2$, each link a unit quaternion. Denote their law by $P_*$, the product of its marginals by $Q_*$ and their affinity by $A_*$. Use the same Gaussian construction, now with an arbitrary finite horizon $S\ge1$ in place of $\beta$ throughout $C,H,L,k,e,\delta$ and the observation laws. The Wilson coupling stays $\beta$. Then
$$
 \begin{aligned}
 \sqrt{1-A_*}
   &\le\sqrt\delta+\min\{2\pi\sqrt{6\beta N/S},\,C_1\beta\sqrt N/S\},\qquad A_*\le(1+x_M)^{-1/2},\\
 k&\le C N\left[u^4\min(1,(1+c_V)^2/\beta^2)+u^6\right].             \tag{6}
 \end{aligned}
$$
The unit signal permits a wider deletion at the low end. The upper bound uses an absolute constant $C_1$. In particular $k=o(1)$ if $c_V=O(1)$ and $u=o(\min(\sqrt\beta\, N^{-1/4},N^{-1/6}))$.

**High end.** The raw kernel is $K=T^{M/2}$, so the same square-root test gives the upper on $A_*$. For each noisy output at $S$ normalize each entry to unit length. This produces independent right rotations of the raw links by elements with law $(1+G/\sqrt S)/|1+G/\sqrt S|$, where $G$ is standard normal in four coordinates. Denote this operation on a raw law by a tilde. The rotation angle times the unit rotation axis is centered and isotropic in three dimensions. Its second moment is at most $4\pi^2/S$ by the chord bound $2|G|/\sqrt S$ and angle at most $\pi/2$ times chord.

For either raw density $f$ against product Haar, let $\nabla$ be the product gradient on unit spheres. Then
$$
 1-A(f,\widetilde f)\le \frac{2\pi^2}{3S}\int |\nabla\sqrt f|^2
                      \le 6\pi^2\beta N/S.
$$
For the first inequality, use concavity of the square root to average the half squared $L^2$ distance over the rotations. Integrate the derivative along the simultaneous constant-speed geodesics and use Cauchy on $[0,1]$. At each interpolation time change variables in Haar before averaging the velocities. Translation preserves the components in the moving group frame, so independent centered velocities eliminate all mixed terms. For the second inequality each marginal log derivative is the conditional expectation of the original Wilson score in a single unit Lie algebra direction. Its mean square is bounded by the full score second moment. Integration by parts on that copy of SU(2) equates the latter to the expected second derivative of the action including $\beta$. Each of at most six incident plaquettes contributes at most $\beta$ since its trace is sinusoidal along the link geodesic. This applies also to the product marginals by treating each row in its own circle. Sum over $6N$ directions and divide by four. Passing from the terminal Gaussian fields to their directions increases affinity by conditional Cauchy. The triangle inequality for $\sqrt{1-A}$ gives the explicit first price in (6).

**A sharper high end by averaging independent subsets.** Work before taking marginals, with density $f$ on one or two full thermal circles. Let $A_i$ average the right rotation on selected link $i$, including inversion for the density. Write $h_i=(A_i f-f)/f$. These variables have conditional mean zero given all other links. They depend only on $i$ and its incident squares. We claim, uniformly for $S\ge18\pi^2\beta$,
$$
 E_f h_i^2\le C(\beta/S)^2.                                           \tag{7}
$$
At fixed other links the conditional density on the sphere is $p(q)\propto e^{r a\cdot q}$ with $r\le6\beta$, $|a|=1$. For a rotation $g$ of angle $\theta$, interpolate $y=qg^t$ along the principal geodesic. With $z=r(1-a\cdot y)$,
$$
 |\partial_t^2 p(y)|\le\theta^2 r(1+2z)p(y),\qquad
 p(y)/p(q)\le\exp(z/2+3r\theta^2/2).
$$
Indeed the tangent component of $a$ has squared length at most $2z/r$ for $r>0$. The log ratio is at most $r\theta^2/2+\theta\sqrt{2rz}$. The case $r=0$ is constant. Under $p$, $E[(1+2z)^2e^{z/2}]\le C$ because the radial density is proportional to $e^{-z}\sqrt{z(2-z/r)}$ on $[0,2r]$. For $r\ge1$ restrict the denominator to $[0,1]$ and for $r<1$ use bounded support. Changing variables $q\mapsto y$ gives
$$
 \|\partial_t^2 p(qg^t)/p(q)\|_{L^2(p)}\le C r\theta^2 e^{3r\theta^2/4}.
$$
Average Taylor's formula over $g$. The first derivative cancels by centered initial velocity. Since $\theta^2\le\pi^2 |G|^2/S$ and $3r\pi^2/(4S)\le1/4$, the averaged right side is at most $C r/S$. This proves (7).

For a random subset $B$ retaining each of the $2N$ selected links independently with probability $t$, put $A_B=\prod_{i\in B}A_i$ and $f_t=E_B A_B f$. Differentiating the finite product gives
$$
 (1-t)\partial_t f_t=E_B A_B\left(f\sum_{i\notin B}h_i\right).
$$
Pointwise weighted Cauchy followed by integration bounds $(1-t)^2\int|\partial_t f_t|^2/f_t$ by $E_B E_f(\sum_{i\notin B}h_i)^2$. For distinct links with no common square the cross term vanishes by conditional centering. There are only boundedly many incident links per index. Thus (7) bounds the last expectation by $C(1-t)N(\beta/S)^2$. Integrate $\|\partial_t\sqrt{f_t}\|_2$ using $\int_0^1(1-t)^{-1/2}dt=2$, then take the two-row marginals. This gives the second price in (6) after the same triangle inequality. For smaller $S$ it holds by increasing $C_1$ and using $1-A_*\le1$. For fixed error the required precision now grows as $O(\beta\sqrt N)$. It uses only local dependence of the **single-link density changes**, with no independence assumption on the Wilson law.

**Low end.** The raw rows may be independently regauged at their times without changing their law. In (4) the linear coefficient is now the same for all pins. Condition instead outside graph distance four of the endpoints of $e$ and expand through order four. A coefficient of degree $j$ is a joint cumulant of $j+1$ edge variables including the target. A disconnected list of edges has zero cumulant by independence of the integrated rotations. Every connected contributing list for $j\le4$ lies entirely on integrated vertices. Odd numbers of factors vanish by a simultaneous center switch on one bipartite class. The linear term is $d_e/4$. For the cubic term the underlying connected support is either a tree or an elementary square, since $n>4$. In the tree case gauge change removes all pin dependence, even for repeated edges. In the square case choose three tree links as identity. The coefficient is real linear in the single remaining quaternion, since that edge occurs exactly once, and invariant under its conjugation. It therefore depends only on its scalar part. Compared to the identity pins the difference is bounded by a constant times $H_p$ for that square.

Consequently, with $B$ the bounded set of edges incident to this larger integrated region and $D_B=\sum_{f\in B}|d_f|$,
$$
 |(m_v(d)-m_w(d))_e|
 \le C D_B^3\sum_{p\ni e}(H_p(v)+H_p(w))+C D_B^5 .
$$
The fifth derivatives used here are cumulants under a finite tilt of bounded variables. All lower-order coefficients are independent of exterior rotations, so averaging those rotations with the actual posterior weights is legitimate. Use $E_v D_B^{2j}\le C_j s^j$ for $s\le1$, the same convex mixture argument as in §3 and the spatial plaquette second moment. This gives the second line of (6).

At $n=2M$, $M=2d$, the centered statistic of CR59 is exactly $\log(dP_*/dQ_*)=\log\operatorname{Tr}K^2-\Omega_2$. The two tails at that center satisfy the bound following (3) with $\delta$ replaced by the square of the right side in (6). More directly $S/(\beta\sqrt N)\to\infty$, $k=o(1)$ and $\limsup L<(4/59)(1-\sqrt{44/45})$ give the HD54 seed $x_M\le1/44$ at this aspect without squaring the excitation bound. At $n=4M$ use (5). In §4 replace the score area by $(S-u)^2$ and one may take $B=4N^2(S-u)^2$ by unit lengths. The observation tilt is unary, with the same uniform spherical sampling price. At $n=2M$ use one initial spatial bisection, giving $18Mn^2+24(27/19)M^3<(27/2)n^3$ on a branch and exponent $27\beta n^3$. Both criteria still require a physical bound on the remaining square.

## 7. Primary readings, search and replay

Revisited [the saved Alpöge reading](reading-alpoge.md) and [PE58 §6](period58.md). Levent Alpöge's [November account with Claude](https://alpo.ge/remark.pdf) p. 1 and p. 4 items 7–10, 12, 14–16 proposes multiplicity from roughly $\sqrt X$ definite-unitary theta lifts. The estimates for level, norm and divisibility are separate from the seesaw producing one character-independent Bessel period. The discussion of the $2/3$ barrier motivates additional averaging and control of column overlaps. The account explicitly cautions about its summaries on p. 3, footnote 4. Those proof details are not established by the outline. The Wilson comparison here requires a single pair of observation paths, with a separate compatibility estimate for the two adapted calculations. Arithmetic divisibility has no role in it.

The **distinct December** Alpöge–Anonymous–Claude [distribution received December 12](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) record Lean 4.34.1 and Mathlib d13f23b7. The report for ExtendedRiemannHypothesisProvedB gives the comparisons and kernel replays for the number-field statement. It asks for an entire continuation of $(s-1)\zeta_F(s)$ whose zeros in the open positive-real-part half-plane have real part $1/2$. I followed selected proof steps through the **unofficial** Deicyde/alpoge-dec14 mirror, commit e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92. No archive identity check, Lean execution or independent proof audit here.

* [M71675, 18–48][a] requires both bounds on one rational approximation. [M96684, 251–294][b] uses $\delta=1/(NT^5)$ and applies the per-prime error estimate before summing. [M93714, 100–144][c] moves the joint inputs together, then pulls back the witness with the inverse permutation. [M95758, 28–82][d] uses disjoint coordinates, with the slack $32N^2\delta$ after changing $\varepsilon'$.
* For [M22467, 38–62, 90–165][e], the extra input for a fixed prime is independent of the complete family. Following its w890687 into [M62551, 190–244][f] shows that w218950 proves independence of a new coordinate from the **tuple** on the remaining list. The no-duplicates induction w229524 uses w986775 for the squared distance, then the independent auxiliary input is included once. In fact lines 158–165 of M22467 allow $\sqrt{N+1}\,\varrho_p$ before the deliberately looser $3N\varrho_p$ bound.
* [M35944, 35–83][g] calls w858911 with $E=4N\delta$. In [M92514, 16–22, 50–115][h], the $2\delta$ error per input and at most $2N\delta$ drift of the sum's mean are paid separately. The recentered sum works simultaneously for all $\nu$. In [M34779, 96–149][i] w230864 rounds individual inputs, while w145776 inducts on the list at the common $S=N(R+2)$. The nonempty-tail step invokes the host's box inequality at that same scale with an empty exceptional set. These auxiliary hypotheses are essential at the invocation. I did not verify the host construction or its entire dependency chain. The [last module][j] delegates to [M80051, 11–12][k].

For (2)–(3) compare Alex Dytso, H. Vincent Poor and Shlomo Shamai [Theorem 1 and Appendix A, (223)–(228)](https://arxiv.org/pdf/2104.01883#page=27) on differentiated Gaussian likelihood ratios, and Kartik Venkat and Tsachy Weissman [Proposition 4 and proof, (128)–(139)](https://arxiv.org/pdf/1110.6654#page=21) on mismatched causal estimates. Formula (3) here is in the observation filtration with the product law generating the innovations. Its sign and the two drift terms in (2) follow directly from the quotient rule. Default-branch code and open PR searches for “thermal cyclic replica”, “Wilson conditioned averages”, “Wilson Hilbert martingale covariance”, “Hellinger covariance truncation”, “Wilson Hellinger heat noise” and “Wilson Hessian information Haar noise” returned no matches. “Wilson transport covariance score” also returned no matches. “Wilson random subset smoothing” returned only open PR [10131](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10131) on lattice chirality and doublers. No claim of novelty or exhaustive coverage.

Run [period60.py](period60.py) with Python 3 and NumPy. It enumerates four independent conditional copies, integrates both mismatched drift and reverse divergence for a binary Gaussian example, checks a square in the finite quaternion subgroup and evaluates the two controls. It also compares symmetric rotations to their small-angle limit and enumerates the subset identity on an interacting five-site ring. For the binary example the integrated mismatch term changes the second moment by about $0.0007592$. The finite subgroup reproduces the four-distinct-edge Haar coefficient via the second moment. These are algebra and floating-point tests, without a simulated Wilson bound.

[a]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M71675.lean#L18-L48
[b]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M96684.lean#L251-L294
[c]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M93714.lean#L100-L144
[d]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M95758.lean#L28-L82
[e]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M22467.lean#L38-L165
[f]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62551.lean#L190-L244
[g]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M35944.lean#L35-L83
[h]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M92514.lean#L16-L115
[i]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M34779.lean#L96-L149
[j]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/Statements/ExtendedRiemannHypothesisProvedB.lean#L8-L10
[k]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M80051.lean#L11-L12
