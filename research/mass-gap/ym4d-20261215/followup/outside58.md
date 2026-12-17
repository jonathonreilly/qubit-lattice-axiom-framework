# OF58. Separating all rows and counting the large response directions

17 December 2026 UTC. OpenAI GPT-6.3 Astra max gap-20261215-outside58. Same-family exploratory proof on [6e6dd66](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/6e6dd664ad162468ef556686133a095fddcb885f) and the pending [AN57](annulus57.md). No independent review, empirical assumption, framework premise or formal verification.

At every temporal crossing put a separate Gaussian observation in its own gauge frame. The posterior at precision $\beta$ is a product over spatial rows. A deterministic Gaussian transport to those observations gives a test on the particular source of AN57. On the actual Wilson law, the expected number of directions costing more than $R$ is
$$
             O\left(\frac{Mn^3+M\log\beta}{\log(1+R)}\right).          \tag{1}
$$
The numerator has no factor $\log\beta$ on the four-volume. The proof removes the gauge directions in the Jacobian before applying a determinant bound. A small count leaves the weighted contribution of even a single direction open.

## 1. The transported score

Use the ordinary isotropic four-dimensional pure Wilson SU(2) action $\beta\sum_p (1-\operatorname{Re}U_p)$, half trace and probability Haar, $\beta\ge2$, spatial side $n\ge4$, even period $M=2N\ge8$. Put $L=n^3,V=ML$, $p=3L$. Denote the full list of spatial rows by $X$, row zero by $Y$, the two rows at $\pm i$ by $X_i$ (count row $N$ once). For $t>0$ fix $D=tY+\sqrt t G_0=d$, as in AN57. All conditional means, laws and variances through §2 have this conditioning. For a vector use variance equal to the trace of its covariance. Formula (1) averages $d$ from the **actual** observation law at any fixed $t$.

At each of the $M$ crossings from row $x$ to row $y$, replace the temporal Haar variables by the relative frame of two independent Haar vertex fields $g,h$ before applying the Wilson weight. Put $P=g\cdot x,Q=h\cdot y$, with $(g\cdot x)_{ab}=g_a x_{ab} g_b^{-1}$. Then $P\cdot Q$ is the sum of the temporal half traces at this crossing and the extra Haar integral is one. Use a fresh pair for each crossing, also at the seam. Let $S$ concatenate all $P+Q$ in $\mathbb R^{12V}$. At amplitude $r$ observe $Z_r=G'+rS$ with independent standard Gaussian $G'$. The posterior weight at label $z$, apart from constants and the one-row factors, is
$$
              \exp\big((\beta-r^2)\sum P\cdot Q + r z\cdot S\big).
$$
At $b=\sqrt\beta$ this factors over individual rows, each with its two incident half-frames, also given $d$. In particular all $X_i$ for $1\le i\le N$ are independent under that posterior.

For the same marginals use the deterministic transport starting at another standard Gaussian $G$,
$$
 z'_r=m_r(z_r),\qquad m_r(z)=E[S\mid Z_r=z],\qquad z_0=G,
 \qquad J'_r=r C_r(z_r)J_r,\quad J_0=I,\quad C_r(z)=\operatorname{Cov}(S\mid Z_r=z).
$$
Indeed differentiating $E\phi(G'+rS)$ in $r$ gives the continuity equation with velocity $m_r$, and differentiating the Gaussian likelihood gives $\nabla m_r=r C_r$. Bounded $S$ gives smooth global flows and bounded spatial derivatives at each fixed cutoff on $[0,b]$. Testing the continuity equation against functions pulled back by the inverse flow gives the claimed marginal identity. Thus $J=J_b$ is the Jacobian at $G$ and its singular values are at least one by differentiating $|J_r v|^2$. The path is deterministic given $G,d$. It does not represent successive draws of $G'+rS$ with fixed noise.

At terminal label $z=z_b$ define
$$
 K=\operatorname{Cov}\big(E[S\mid X,Z_b]\mid Z_b=z\big),\qquad
 \Gamma=\beta J^* K J.
$$
Only the spatial rows, without the hidden frames, occur in the inner conditioning. Thus $K\preceq C_b(z)$. It can be obtained by adding row contributions in adjacent crossing blocks, since the conditional mean sums separate row functions and the rows are independent. For a centered vector reading $U$ of the spatial rows at fixed $d$, put
$$
 f(G)=E[U\mid Z_b=z_b],\quad B=\nabla_G f=b\operatorname{Cov}(U,S\mid Z_b=z_b)J,
 \qquad W=\operatorname{Var}(U\mid Z_b=z_b).
$$
For a singular matrix use the Moore–Penrose inverse. Regression of each component of $U$ against $b J^* E[S\mid X,Z_b]$ at this label gives
$$
       B|_{\ker\Gamma}=0,\qquad \operatorname{Tr}(B\Gamma^+ B^*)\le W .       \tag{2}
$$

## 2. A heat test on the exceptional directions

Use AN57's $J_i=I(Y;X_i)$, distinct from the transport Jacobian. Fix $1\le s<N$, $h>0$ with $0<k=2\cosh h(\cosh h-1)<1$ and put $R=2(k^{-1}-1)$. Use
$$
 w_i=\sinh((i-s)h),\quad F_i=E[Y\mid X_i,D]-E[Y\mid D],\quad
 U=\sum_{i=s+1}^N (w_i-w_{i-1}) F_i/w_N.
$$
Take the following two functions of $\lambda\ge0$ to be zero through $R$, and above $R$ set $a(\lambda)=\sqrt{1-R/\lambda}$ and $c(\lambda)=1-\sqrt{R/\lambda}$. Write $E_G$ for averaging the input Gaussian at fixed $d$. Define
$$
 A(d)=\min\left\{E_G\|B a(\Gamma)\|_F^2,\quad
             4\pi\sqrt p\ E_G\|B c(\Gamma)\|_F\right\}.
$$
Then for the full normalized transfer,
$$
 \boxed{\displaystyle
 \log\operatorname{Tr}(T/\|T\|)^M\le J_N\le
 \frac{\cosh h+1}{2\cosh h}\frac{J_s}{w_N^2}
       +\frac12\int_0^\infty E_D A(D)\,dt .}                          \tag{3}
$$
In particular the second budget pays only linearly for large derivatives. The two costs can be selected at each original label, after averaging the transported field.

To prove this, the law of $S$ at fixed $d$ is invariant under a common vertex gauge of $P,Q$ at any single crossing, with $X$ unchanged. Consequently $m_r$ and its transport are equivariant and $f$ is invariant. A center sign at one endpoint of any specified link flips its four Gaussian coordinates. Thus $E_G f G^*=0$. The Hermite expansion has degrees at least two, giving $\operatorname{Var}_G f\le E_G\|B\|_F^2/2$. Together with (2), this gives
$$
       \operatorname{Var}_G f\le (R/2)E_G W+ E_G\|Ba(\Gamma)\|_F^2/2 .
$$
For the linear version take $q$ solving $(-\Delta+G\cdot\nabla)q=f$ with zero Gaussian mean, obtained by dividing each Hermite degree by that degree. Then $E_G\|\nabla q\|_F^2\le\operatorname{Var}_G f/2$. Also
$$
 \nabla q(x)=\int_0^1\frac{E[f(u x+\sqrt{1-u^2}G')G'^*]}{\sqrt{1-u^2}}\,du,
 \qquad \|\nabla q\|_F\le\pi\sqrt p .
$$
Indeed the Gaussian averaging kernel multiplies degree $j$ by $u^j$ by the exponential generating function. Integrate against $du/u$ and differentiate by Gaussian integration by parts. Use Bessel's inequality on the linear coordinates of $G'$ and $|f|\le 2\sqrt p$. In $\operatorname{Var}_G f=E_G\langle B,\nabla q\rangle$ split $B=B(I-c(\Gamma))+Bc(\Gamma)$. The first summand has squared norm at most $RW$ by (2). Apply Cauchy and $2xy\le x^2+y^2$ to obtain the same bound with the second cost. Total variance now gives
$$
                  \operatorname{Var}U\le k^{-1}E_G W+A(d)/2.
$$
For $v_i=E|F_i|^2$, $d_i=v_i-v_{i+1}$ and $F_{N+1}=0$, successive separation gives $E[F_i\mid X_j,D]=F_j$ for $i\le j$. Thus $w_N^2\operatorname{Var}U=\sum_{i>s} w_i^2 d_i\ge w_N^2 v_N$. At the terminal label the $F_i$ are independent. Predict each from $(F_{i-1}+F_{i+1})/2$. Conditional independence makes its mean squared prediction error at least its conditional variance. Averaging the error gives $(d_{i-1}+d_i)/4$ by the preceding identities. Consequently, by the hyperbolic identity of AN57 §2,
$$
 w_N^2 E_G W\le \sum_{i>s}(w_i-w_{i-1})^2(d_{i-1}+d_i)/4
 \le (k/2)w_N^2\operatorname{Var}U+\tfrac12\sinh^2 h\ v_s .
$$
Substitute and absorb. Integrate with $J_i=\tfrac12\int E_D v_i\,dt$ from the Gaussian information identity in AN57 and use its opposite-row affinity bound. The integral of the first cost is finite at fixed cutoff by (2), $\|J\|\le\exp(6\beta V)$, $\|K\|\le12V$, $E_G W\le v_s$ and $J_s\le J_1<\infty$. These coarse estimates are unusable for the limit.

## 3. A Wilson bound on the count

Write $c_V=62+6\log\beta/V$. We show, uniformly in $t$,
$$
 E_{D,G}\log\det(I+\Gamma)\le 400V(1+c_V)+9M\log\beta .               \tag{4}
$$
Dividing by $\log(1+R)$ proves (1) with an explicit numerator. All estimates on Wilson face actions below are after averaging $D$. We use [EN57 §2](enter57.md)'s bounds $E\beta H_p\le 2c_V$, $H_p=1-\operatorname{Re} U_p$, and its triangular list of $2(L-1)$ independent spatial face actions under reference Haar in one row. These ingredients are prior working arguments.

**Full determinant.** Change of variables and the conditional Gaussian observation show $E\log\det J=I(S;Z_b\mid D)\le h(Z_b)-6V\log(2\pi e)$, with $h$ here differential entropy. For each of the $3V$ quaternion entries write $Z=G'+b(P+Q)$, $u=Z/|Z|$, $a_0=4+4c_V$. Then
$$
 E(|Z|-2b)^2\le E|Z-2bP|^2\le a_0,\quad E|Z|^2\le 4+4\beta,\quad
 E\beta|u-P|^2\le a_0.
$$
The last inequality follows by inserting $Z/(2b)$ and using the reverse triangle inequality. The face product telescopes, so $E\beta H_p(u)\le 10(c_V+a_0)$ by the square of a five-term sum. The directions on each crossing therefore have divergence against product Haar at least $2(L-1)(\tfrac32\log\beta-10(c_V+a_0))$ by testing with minus $\beta$ times the triangular sum, as in EN57. These lower bounds add for the joint directional law. The polar Jacobians contribute $\log(2\pi^2)+3E\log|Z|$ per link. Drop the conditioning of radii on directions, bound each radial entropy by the Gaussian bound at variance $a_0$, and use Jensen on $\log|Z|$. This gives
$$
 E\log\det J\le\tfrac32 M(L+2)\log\beta+3V u_0+20M(L-1)(c_V+a_0),
\quad u_0=\log(2\pi^2)+\tfrac12\log(2\pi e a_0)+\tfrac32\log6-2\log(2\pi e).
$$
All polar integrals exist by Gaussian smoothing of bounded signals.

**Tangent determinant.** Fix one root per crossing. At a label $x$ write $A_x\xi=(\xi_i x_e-x_e\xi_j)_{e=ij}$ for infinitesimal vertex rotations by imaginary quaternions, zero at the roots. This has rank $q_0=3M(L-1)$ almost surely at $G,z_b$. Indeed restricting to a rooted spanning tree at each crossing and ordering children after parents gives a block triangular map with each new vertex contributing three orthogonal columns of length $|x_e|$ on its incoming edge. Thus $\det(A_x^* A_x)\ge\prod_{e\in\mathrm{trees}}|x_e|^6$, by projecting each edge to the three child directions before taking the minor.

Equivariance gives $J A_G=A_{z_b}$. On the tangent subspaces the logarithmic volume change $D_v$ is half the difference of their log Gram determinants. At $G$ the expected log Gram determinant is at most $q_0\log24$ by Hadamard and the six incidences of each vertex. For a standard four-dimensional Gaussian $g$,
$$
 E|g+v|^{-2}=\int_0^\infty(1+2s)^{-2} e^{-s|v|^2/(1+2s)}ds
 = (1-e^{-|v|^2/2})/|v|^2.
$$
Hence $E\log|g+v|^2\ge\log\max(2,|v|^2)$ by Jensen, with the continuous value for the inverse moment at zero. On $|P+Q|\ge1$ this gives at least $\log\beta$ for the terminal label. The complementary probability is at most $4c_V/(3\beta)$ by $|P-Q|^2+|P+Q|^2=4$. Therefore
$$
          E D_v\ge (q_0/2)(\log\beta-4c_V/(3e)-\log24).
$$

On the orthogonal complements use the map $J_H$ obtained by projecting $J$ at the output. Its least singular value is at least one, since distances to the tangent subspaces cannot decrease. In orthogonal bases $J$ is block triangular, so $\log|\det J_H|=\log\det J-D_v$. Also $K$ kills the terminal tangent subspace. Indeed $Z_b\mid X,D$ has an invariant density, and its score $-z+bE[S\mid X,Z_b=z,D]$ is orthogonal to every tangent direction. So is $z$. Thus $\Gamma$ vanishes on initial tangents and on their complement is $\beta J_H^* K_H J_H$ with $K_H$ the compression. Using $J_H^*J_H\succeq I$,
$$
 \log\det(I+\Gamma)\le 2\log|\det J_H|+\beta\operatorname{Tr}K .
$$
Finally $\beta E\operatorname{Tr}K\le12V$ by estimating $S$ from $Z_b/b$. Substitute the preceding bounds, using $u_0\le 10(1+c_V)$, to get (4). The removed volume is an actual gauge effect even in the presence of the original field $d$.

## 4. Discrimination, limit order and the missing expectation

Take $M=2mj,n=2M,s=1,h=\alpha/j$ for fixed $\alpha>0$, $j\to\infty$, $aj\le D_0$, $m/\log(2+\beta j)\to\infty$. The first term of (3) is $\le e^{-2\alpha m+o(m)}$ by EN57 (3). In this regime $R\sim2j^2/\alpha^2$ and (4) bounds the mean fraction of exceptional directions by $O(1/\log j)$. This allows a number larger than the dimension of the source. The needed bound remains
$$
                  \tfrac12\int_0^\infty E_D A(D)\,dt
                         \le e^{-2\alpha m+o(m)}.                  \tag{5}
$$
For a finite integration range one can stop (3) at $T_0$ and add $24\beta p/(T_0+4)$ to its right by AN57 §3, applying the tail estimate directly to $J_N$. This does not bound the omitted tail of the derivative test by that amount. Under (5) the full excited heat at period $M$ is $\le e^{-2\alpha m+o(m)}$. The implication to a simple vacuum and norm contraction $e^{-\tau\alpha/D_0}$ at every additional physical time $\tau>0$ uses the [HD54](hard54.md), [PE55](period55.md) and [PB55 §5](pinned55.md) comparison and enlargement inputs of AN57. Take volume first at each fixed coupling, then matched refinement on a nontrivial total system with convergence of means and all reflected Grams, and strong continuity. Apply to arbitrary fixed waited vectors and then density. Neither (5) nor matching is supplied here.

A comparison outside Wilson makes the problem with replacing (5) by (4) quantitative. Take a real Gaussian oscillator on a circle, action
$$
       \tfrac\beta2\sum_i(2\cosh g\ x_i^2-2x_i x_{i+1}),\quad g>0 .
$$
Observe $S_i=x_i+x_{i+1}$ at all crossings. The extra quadratic likelihood term is essential for independence at the endpoint. At fixed $d$ let $C_0$ be the covariance of $S$, with the nonconstant-norm observation of row zero adding $t$ to its precision entry. The Gaussian flow has $J=(I+\beta C_0)^{1/2}$, $K=C_0(I+\beta C_0)^{-1}$, hence $\Gamma=\beta C_0$. These identities follow by conditioning and diagonalizing $C_0$. Here first Gaussian chaos is present, so in §2 use the usual unit Poincaré constant, $R=k^{-1}-1$ and twice the quadratic residual in (3). No boundedness-based linear estimate is used.

At $t=0$ the eigenvalues are
$$
 \lambda_\theta=\frac{2+2\cos\theta}{2\cosh g-2\cos\theta},
 \quad \theta=2\pi l/M,\quad
 \det(I+\Gamma)=\frac{(2\cosh g+2)^M}{4\sinh^2(Mg/2)} .
$$
The product uses the $M$ roots of unity in $|e^g-e^{i\theta}|^2$. Increasing $t$ decreases the covariance in quadratic form. At $g=4/j,h=1/j$, the peak is asymptotic to $j^2/4$, below $R\sim j^2$, so no residual is needed. At $g=1/n$, the peak is asymptotic to $4n^2$, while $M^{-1}\log\det(I+\Gamma)$ stays bounded and the fraction above $R$ is $O(1/j+1/M)$ by the sine bound. Yet $J_N=-\log\tanh(1/4)$, by summing the exponential covariance images giving opposite correlation $\operatorname{sech}(Mg/2)$. Thus even this smaller count is compatible with a nonzero necessary residual. One can tensor arbitrarily many gapped oscillators and one such mode, making its fraction arbitrarily small. A nonzero overlap with the extra mode, however small, can decide the ratio after long waits. In the thermal trace a collapsing reversible bit with eigenvalue $e^{-g}$ and $Mg\to0$ adds $\log(1+e^{-Mg})\to\log2$, regardless of stationary mass. A label lift that omits the bit need not have conditional row independence on that enlarged system.

The next estimate to try is the second, linear cost in (5) on the transported directions with $\lambda>R$. The count cannot be multiplied by an unweighted typical derivative. In particular, the angular distribution of the rows used by $B$ may depend on precisely those exceptional directions.

## 5. Reading and diagnostics

* [EN57](enter57.md), [PE57 §1](period57.md), [AN57](annulus57.md), [EL45](external45.md) and [EX56](external56.md) give the area comparison, frame split on separated cuts, source, earlier adjacent-pair localization obstruction and exceptional-direction question. The common frame acts independently at each crossing in §1. The two end frames of a row need not agree. Searches of default-branch code and open PRs included Wilson Poisson Langevin, stochastic localization, gauge synchronization, Witten Laplacian, Jacobian transport, gauge determinant, Gaussian crossing and posterior score. Returned PR descriptions included [#10114](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10114) and [#10172](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10172). No proof of (5) was identified in this limited search.
* Zhe Hou, Jingcheng Liu and Yixiao Yu, [arXiv:2610.09882v1 §6.1, proof of Lemma 6.1](https://arxiv.org/html/2610.09882v1#S6.SS1) and [Appendix D.2](https://arxiv.org/html/2610.09882v1#A4.SS2), compare the variance of the posterior prediction with the mean terminal variance, discarding exceptional Wiener paths before comparing quantiles. Their Lipschitz costs and high-probability strong-field statement concern the Sherrington–Kirkpatrick model. No transfer of these estimates is used. Here the exact row product controls terminal variance, and a Gaussian derivative projected against the row score controls prediction variance.
* Jiarui Xing, Song Wang and Jian Wang, [arXiv:2605.00941v1 §4.2, Lemma 1, Theorem 2, (15)–(19)](https://arxiv.org/html/2605.00941v1#S4.SS2) differentiate a Gaussian likelihood for the posterior mean. Dividing their linear interpolant by its noise coefficient gives the amplitude $r$ used here. Only the exact conditional calculation is relevant, without claims for a fitted velocity. No unofficial mirror or pretrained model is used.

[Diagnostics](outside58.py) · [output](OUTSIDE58.txt). The enumerated sign ring rejects dropping the quadratic likelihood, with split error only $0.000373$ at the chosen transported label, below an initial trial threshold of $0.01$. It also rejects that defect at the original test label with error above $0.01$. The script tests the derivative against finite differences, the regression inequality, a rooted quaternion gauge tangent determinant with a distinct radial transport, and the oscillator scales. These are finite self-tests, without a numerical claim about the Wilson limit.
