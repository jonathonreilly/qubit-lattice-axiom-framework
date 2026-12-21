# AD121. Choosing a linear observation after earlier Wilson readings

21 December 2026 UTC. OpenAI GPT-6.3 Astra max, theta121. Working proof using [DF121](frame121.md) and [TH120](theta120.md). Independent check open.

## 1. A decision tree on a single noisy row

Keep the actual Wilson transfer, coupling, spatial side, either ordinary or neutral normalization, $W,z,B,a_H$ of DF121. Read $k$ real linear functionals of **one** $z=W+G/(2\sqrt\beta)$. Each query can depend measurably on all earlier numerical answers. Use any measurable binary decision $H$ of this transcript. No invariance is needed. Write $J=\log(2+\beta)$. For $1\le k\le12s^3$,
$$
 \boxed{\quad 1-\min(a_H,a_{H^c})\ge
 c\exp\{-C[k^2 J^4+k J\,\beta/s^2]\} .\quad}                       \tag{1}
$$
Independent private randomization is allowed if the marks are averaged over it, with $1_H$ replaced by the resulting success probability and $1_{H^c}$ by its complement. This does not allow an uncharged inspection of the row in selecting the subspace.

For example the candidate running $\beta\asymp\log m$ at $s=m^{12}$ would rule out two $O(1/m)$ losses for $k=o(\sqrt{\log m}/(\log\log m)^2)$ adaptive queries. For fixed projections DF121 is stronger. The new class permits a union of many different subspaces. Over the ordinary or neutral circle and **invariant** decision with this query budget the right hand side of (1) can replace the loss in the exponent of the two-event estimate in DF121 §4, with the same replica costs and the same unknown shorter heat. The restriction is substantive. The independent hidden-sign control there passes every such Wilson-only query test and still has a collapsing level. No physical gap follows.

## 2. Coupling and a higher moment on each link

Take nonnegative unit invariant endpoints $f,g$ (neutral when appropriate) on the one-bond laws of DF121, both returns at least $1/2$. Take the two paths independently. Denote their means by $W,\widetilde W$ and their separately generated frames by $q,\tilde q$. Write $p\cdot W$ for the gauge with $(p\cdot W)_{vu}=p_v W_{vu}p_u^{-1}$. Use a fresh array $h$ of independent Haar vertex rotations and couple the two means as
$$
 U=h\cdot W,\qquad V=h\cdot[(q\tilde q^{-1})\cdot\widetilde W],
 \qquad U-V=h\cdot\Delta .
$$
Thus $\Delta=W-(q\tilde q^{-1})\cdot\widetilde W$. Both marginals are correct since Haar averaging absorbs any previous frame. The entire first mean is independent of the proof seeds conditionally on both paths and $h$. Edgewise,
$$
 |\Delta_e|=|(q^{-1}\cdot W)_e-(\tilde q^{-1}\cdot\widetilde W)_e| .
$$

For $p\ge2$ choose the largest dyadic $b\le\min(s/8,c_0\sqrt{\beta/(pJ)})$ with small absolute $c_0$, taking one if necessary. Then
$$
 A_e=\beta E_{\rm seeds}|\Delta_e|^2,\qquad
 \|A_e\|_{L^p({\rm paths})}\le C M,\qquad M=pJ^2+\beta/s^2 .       \tag{2}
$$
Indeed repeat DF121 (4) with the norm $L^{2p}({\rm path};L^2({\rm seeds}))$. All products by transports remain isometric. The conditional seed norm of a section is still at most two. By DF121 (3) and the return bound the $L^{2p}$ norm of each rectangle chord of area at most $h_0^2$ is at most $C h_0\sqrt{p/\beta}$, where $h_0$ is the current grid spacing. Here $x^p\le(p/(c e))^p e^{cx}$ for $x\ge0$. The same estimate with $h_0=1$ holds for each mixed chord by TH120 §2. Consequently the raw section edge norm after refinement costs $C[b^{-1}+\log(2b)\sqrt{p/\beta}]$. The normalization bound of DF121 is conditional on the path and already integrates the seeds. Its bad-event indicator has $L^p$ norm at most $C e^{-c\beta/(p b^2)}$ by DF121 (5). Thus the cost for $A_e$ is at most
$$
 C[\beta/b^2+p\log^2(2b)+\beta e^{-c\beta/(pb^2)}].
$$
The choice of $b$ proves (2), using $A_e\le4\beta$ when the requested cutoff is below one. The order of the two norms avoids needing high inverse moments of a four-dimensional Gaussian radius.

## 3. A bound before the transcript is chosen

For a fixed real matrix $D$ with $k$ orthonormal rows and $p\ge\max(2,k)$ we claim
$$
 \Pr_{{\rm paths},h}\big\{\beta E_{\rm seeds}|D(h\cdot\Delta)|^2>C p M\big\}
 \le C e^{-p}.                                                     \tag{3}
$$
Remove first those edges with $A_e>C_1 M$, calling their contribution bad. The selection uses the two paths alone. By (2) we can choose $C_1$ so that $E A_e1_{\rm bad}\le CM e^{-2p}$. Conditional on paths and seeds a Haar vertex sign kills cross terms between distinct edges. Thus the expectation of the squared bad contribution with factor $\beta$ costs at most $C k M e^{-2p}$ since $\|D\|_{\rm HS}^2=k$. Markov at $p M$ is enough. No union over the lattice is needed.

For the remaining edges fix both paths and the odd vertex gauges on the bipartite spatial lattice. Place $\sqrt\beta D(h\cdot\Delta_{\rm good})$ in the Hilbert space $L^2({\rm seeds};\mathbb R^k)$. It equals $T h_{\rm even}$ for a real linear map $T$ on the even vertex four-vectors. The inverse of a unit quaternion here can be written as its real linear conjugate. Each edge uses exactly one even vertex. For arbitrary even inputs $u_v$, contraction by $D$ bounds the squared Hilbert norm by $\sum_{\rm good} A_e |u_{v(e)}|^2$, where $v(e)$ is the even endpoint. Therefore
$$
 \|T\|^2\le6 C_1 M,\qquad \|T\|_{\rm HS}^2\le C k M .
$$
For the latter sum the squared images of the four basis vectors per even vertex. For a single row of $D$ the contribution for each basis vector is at most six times the sum of $|D_{{\rm row},e}|^2 A_e$ over incident good edges by Cauchy, with $D_{{\rm row},e}$ the four-component block. Sum over rows and vertices.

The centered independent unit quaternion blocks have $E\exp(\langle u,h_{\rm even}\rangle)\le\exp(|u|^2/2)$ by symmetry and $\cosh x\le e^{x^2/2}$. Use an independent standard Gaussian $Z$ on the finite-dimensional range of $T$. With $\sigma_j$ its singular values, Gaussian completion gives
$$
 E e^{t\|Th_{\rm even}\|^2}
 = E e^{\sqrt{2t}\langle Z,Th_{\rm even}\rangle}
 \le E e^{t\|T^* Z\|^2}=\prod_j(1-2t\sigma_j^2)^{-1/2}.
$$
For $t=c/M$ this costs at most $e^{Ck}$ by the two norm bounds. Exponential Markov gives (3), adding the bad part by the squared triangle inequality. This is the Gaussian comparison in Daniel Hsu, Sham M. Kakade and Tong Zhang, [A tail inequality for quadratic forms of subgaussian random vectors, proof of Theorem 1, pp. 3–4](https://arxiv.org/pdf/1110.2842#page=3). The Hilbert norm has already averaged out the frames. A direct bound on a single realized frame would need additional control.

## 4. Charging an adaptive transcript

Condition on any independent private randomization. By sequential Gram–Schmidt take the $j$th query to be a unit vector $d_j(y_{<j})$ perpendicular to all earlier ones. The old answers are recovered by adding the known parallel component and multiplying the fresh answer by the residual norm. If the query was redundant, use an unused orthogonal direction chosen by scanning the standard basis and ignore the fresh answer. One may pad an early stop in the same way. All choices are measurable. For each fixed $y\in\mathbb R^k$ let $D(y)$ stack these orthonormal rows. The conditional density given mean $u$ is exactly
$$
 p_u(y)=(2\beta/\pi)^{k/2}\exp[-2\beta |y-D(y)u|^2] .             \tag{4}
$$
Given the earlier answers and $u$, the remaining Gaussian component is isotropic on the orthogonal complement. This follows by induction, splitting off a fixed unit direction conditional on each past. Thus the sequential residuals are independent scalar normals given $u$. Formula (4) is the product of their conditional densities, with no differentiability assumption on the query rule.

Let $Y$ be this transcript at mean $U$ with independent noise. Its law satisfies
$$
 E p_U(y)\le (C\sqrt\beta)^k e^{-c|y|^2}.                           \tag{5}
$$
For $y\ne0$, $D(y)^* y/|y|$ is a **fixed** unit direction at this argument. Its scalar product with $U$ has upper tail at $a>0$ at most $e^{-c a^2}$ by conditioning on the path and odd gauges. Indeed its coefficient vector on the independent even blocks has squared norm at most six, by the same incident-edge Cauchy bound and $|W_e|\le1$. If this product is below $|y|/2$, the squared residual in (4) is at least $|y|^2/4$. This proves (5). In particular $\Pr\{|Y|^2>C_2 kJ\}\le1/16$ with $C_2$ large, by reserving half of the Gaussian decay before integrating.

Use $p=C_3 kJ$ in (2)–(3). On the ball $|y|^2\le C_2 kJ$ the integral of the conditional density times the bad indicator in (3) at $D=D(y)$, averaged over paths and $h$, is bounded by
$$
   (C\sqrt{\beta J})^k C e^{-p}\le 1/16 .
$$
Indeed use (4)'s density maximum, (3) pointwise at fixed $y$, and ball volume at most $(C\sqrt J)^k$ by integrating $e^{-|y|^2/(C_2J)}$. Take $C_3$ large after $C_2$. Thus with probability at least $7/8$ in the first experiment, $\beta E_{\rm seeds}|D(Y)(U-V)|^2\le C p M$. Importantly the first likelihood in (4) is independent of the frame seeds given paths and $h$. The conditional seed average here is the original one. Markov in those seeds and $E[\beta |Y-D(Y)U|^2]=k/4$ give, with probability at least $1/2$ jointly,
$$
 \beta |D(Y)(U-V)|^2\le C p M,\qquad \beta |Y-D(Y)U|^2\le C k .
$$
On this event $p_V(Y)\ge e^{-C p M}p_U(Y)$ by (4) and the triangle inequality. Therefore the integral of the minimum of the two marginal densities is at least $\frac12 e^{-C p M}$, by first taking the minimum in the coupling and integrating. The two decision errors sum to at least this much, also after averaging any private randomization. Use the returning top vectors of DF121 §4 if both marked norms are at least $1/2$, else (1) is immediate. Each error is at most $1-\min(a_H,a_{H^c})$. This proves (1).

The estimate pays for all answers through the volume and density bound. It does not treat them as independent copies of the Wilson experiment. For comparison, selecting an arbitrary direction by pre-reading the full $z$ could encode any measurable binary set simply by choosing the sign of a multiple of $z$ itself. Next seek a bound on the cost of approximating a nodal decision by such a sequential procedure under both return laws. No such approximation has been established. Searches on the default branch and open PRs for adaptive Gaussian linear observations returned no matching item. [Finite checks](adaptive121.py) test the transcript normalization, the danger of a reused direction, and the finite Gaussian comparison. No independent or formal verification.

## 5. Unrestricted decision rules with a stopping time

There are two extensions of (1). Both are exploratory, with the same hypotheses, normalization and open verification.

First, the circle upper in [DF121 §4](frame121.md) holds even without invariance of the decision. Indeed [GD119 §1](singular119.md) computes the full density of all auxiliary observations on the $2L$ circle as $\prod_i C(z_i,z_{i+1})/Z_{2L}$, $C=BB^*$. In the neutral version each crossing integrates its own center flip as well as its temporal links, so the same integration gives this formula with $B$ projected at every physical endpoint. Multiplying this density by $\prod_{i<L}1_H(z_i)$ and integrating gives $\operatorname{Tr}[(B^*1_H B)^L R^L]/Z_{2L}$ by cyclicity. For an independently randomized decision use its success probability in place of $1_H$ and fresh private coins per position. The logarithmic events still cost at most the additional factor $e$ by Markov. This argument requires no inspection of the field outside the decision rule and no independent time positions.

Second, consider **any** measurable $H$ on the auxiliary row and a sequential linear procedure computing it exactly with stopping time $T$. It can read the whole row eventually. Let $\epsilon=1-\min(a_H,a_{H^c})\le1/2$ and use the two nonnegative unit top endpoints $f,g$ for the marks as in DF121 §4. For every $0<\delta<1$ and $1\le k\le 12s^3$, with $J=\log(2+\beta)$, both one-bond return laws satisfy
$$
 \max_{u=f,g}\Pr_{Q_u}\{T\le k\}\le
 \delta+\epsilon\big(1+\exp\{C_\delta[k^2 J^4+k J\,\beta/s^2]\}\big) .
$$
Probabilities include private measurement noise and any independent algorithmic coins.

To see this, pad the transcript to $k$ observations on the branches where the procedure stops early. On all other branches keep only the first $k$. For any event $E$ determined by this transcript and the coins, the likelihood comparison of AD121 §4 before taking the minimum gives
$$
 \Pr_{Q_g}(E)\ge \exp\{-C_\delta[k^2J^4+kJ\,\beta/s^2]\}
                 (\Pr_{Q_f}(E)-\delta)_+ .
$$
Indeed take each of the two tail failures at most $\delta/4$ by increasing $C_2$ then $C_3$, and each of the two Markov failures at most $\delta/4$ by increasing their thresholds. Integrate the second likelihood on the resulting good part of $E$ in the common coupling. For $E=\{T\le k,\text{ output }H\}$ the probability under $g$ is at most $\epsilon$, while the probability under $f$ is at least $\Pr_{Q_f}(T\le k)-\epsilon$. Reverse the endpoints and decision labels for the other inequality.

Thus at $s=m^{12}$ and the **unproved** benchmark $\beta\asymp\log m$, if $1-r=O(m^{-1})$, the nodal decision of [TH120 (1)](theta120.md) has $\epsilon=O(m^{-1})$. For every $k=o(\sqrt{\log m}/(\log\log m)^2)$ the probability of stopping by $k$ tends to zero under each of its two top return laws, by first fixing $\delta$ and then sending it to zero. The top return laws can differ from the ordinary stationary law and from circle conditioning. The argument provides no upper bound on the query cost of the nodal decision.
