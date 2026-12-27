# RP231. One rotation plane and the signed comparison for every Wilson reading

27 December 2026 UTC. Working argument in the isotropic four-dimensional SU(2) Wilson law of [CF229](common229.md), with probability Haar, unit quaternion metric, action $\beta V$, all incident faces on tori or pinned boxes, and that note's conventions for all sums. We use [TG228 §§2–3](tangent228.md) and the Gaussian operator estimates of [CF229 §2](common229.md). There is **no flatness, gauge, spectral-band or small-$F$ assumption** in (1).

## 1. Estimate

Take any real square-integrable $f$ and deterministic $0\le q_i\le1$. Write $\eta$ for the largest difference of weights on distinct cofacial free links, zero for an empty set. Use CF229's $g_i=h_i f$, $H_q$, $D=D(f)$, $X$, $F$, $N$, $Y$, $Z_i$, $b_i$, and strong-pair event $G_{ij}$ at threshold $23/4$. Set
$$
 \phi_i^2=P_i(U_i\cdot S_i),\qquad c_i=b_i/\max(1,\phi_i),\qquad
 K_i=(c_i n_i)n_i^t-n_i(c_i n_i)^t,\qquad v_i=q_i K_i U_i .
$$
The pole $n_i=S_i/s_i$ is a real column and $c_i$ acts by imaginary quaternion multiplication. At $s_i=0$ put $K_i=0$. This exterior-dependent skew matrix carries $n_i$ to $c_i n_i$ and has zero compression to $n_i^\perp$. Retain the signed weak-pair difference in the ordered sum
$$
 W_K=\sum_{i\sim j}E1_{G_{ij}^c}
       [q_iq_j g_i g_j-\operatorname{Hess}_{ij}V[v_i,v_j]] .
$$
There is an absolute $C$ such that, uniformly for sufficiently large $\beta$,
$$
 \boxed{\quad E\operatorname{Hess}V[v,v]+W_K+\tfrac14 N+Y+
             \frac{X}{3\beta}
 \le \|H_q f\|^2+C\left(\frac{F}{\beta}+\frac{X}{\beta^2}+\eta^2 D\right).\quad}
                                                                    \tag{1}
$$
In particular for WD229, $X\ge cD>0$ and $F=o(X)$, the signed sum of the first two terms must be negative with magnitude at least $(1/3-o(1))X/\beta$ by [EW227 (4)](localization227.md). That sum keeps the exact weak mixed residual in place of the weak Hessian blocks.

## 2. The diagonal

For any fixed skew matrix $M$ let
$$ t_i(M)=-\sqrt\beta\langle M U_i,S_i\rangle
       =\sqrt\beta s_i\langle U_i,M n_i\rangle.$$
Haar integration by parts with a unit left generator gives conditional variance $\phi_i^2$ of the corresponding $t_i$, since the generator has square $-I$ on quaternions. In particular $\phi_i^2\ge0$. The three left generators at $n_i$ are orthonormal, so $t_i(K_i)=\phi_i Z_i\cdot c_i$ by the definition of $Z_i$. In the conditional frame $I_a n_i$, $K_i U_i$ has squared norm
$$ |c_i|^2 u^2 + (c_i\cdot z)^2,\qquad
 z_a=U_i\cdot I_a n_i,\qquad u=U_i\cdot n_i .$$
The diagonal Hessian is $s_i u$ times the metric. Consequently
$$
 |b_i|^2-P_i\operatorname{Hess}_{ii}V[K_i U_i,K_i U_i]
   = |b_i|^2-\phi_i^2 |c_i|^2+
      \tfrac23 s_i |c_i|^2 P_i(u(1-u^2)).                       \tag{2}
$$
Both terms on the right are nonnegative, the last by pairing the two signs of $u$. For $\kappa=\beta s_i>0$, integration of the weighted Laplacian on $u$ and $u^2/2$ gives
$$
 \kappa P_i(1-u^2)=3P_i u,\qquad
 \kappa P_i(u(1-u^2))=4P_i u^2-1=3-12P_i u/\kappa ,
$$
using $\Delta u=-3u$ and $|\nabla u|^2=1-u^2$. On $s_i\ge5$ the last term of (2) is therefore at least $(1-4/(5\beta))|b_i|^2/(3\beta)$, since $\phi_i^2\le6$. The weighted sum of $|b_i|^2$ on $s_i<5$ is at most $F$ by conditional projection. Hence the diagonal of $\|H_q f\|^2$ less the integrated Hessian diagonal is at least
$$
           N+\frac{X-N-F}{3\beta}-C X/\beta^2.                  \tag{3}
$$

## 3. Centering a strong pair

Transport all matrices by the two fixed orthogonal maps giving TG228's $x\cdot y$ convention, including any reversal. Use the pair expectation $E$ and second norm $\|\cdot\|$ at this fixed strong exterior. Then $s_i,s_j\ge 23/4-2$ throughout the pair. The tilted Haar estimate gives $\phi_i=\sqrt{s_i}+O(\beta^{-1})>1$ uniformly. Put
$$
 m_i=E K_i,\quad M_i=K_i-m_i,\quad A_i=E\|K_i\|_{\rm F}^2,\quad
 w_i=M_i n_i,\quad L_i= E\phi_i^2 |w_i|^2 .
$$
Write $r_i=g_i-Z_i\cdot b_i$, $n_i'=\|r_i\|^2$, $T_i=t_i(m_i)$ and $p_i=g_i-T_i$. With $\widetilde w_i$ the three coordinates of $w_i$ in the original conditional frame transported into the pair convention,
$$
 p_i=r_i+Z_i\cdot(\phi_i\widetilde w_i),\qquad
 \|p_i\|^2=n_i'+L_i .
$$
The exact identity is
$$
 E[g_i g_j-\operatorname{Hess}_{ij}V[K_i x,K_j y]]
 = E[p_i p_j-\operatorname{Hess}_{ij}V[M_i x,M_j y]]
           +E[T_i r_j+T_j r_i].                                \tag{4}
$$
Indeed $E(T_i\,t_j(K_j))=E\operatorname{Hess}_{ij}V[m_i x,K_j y]$ by integration on $j$. The matrix $m_i$ is constant, $K_j$ does not read $y$ and its linear skew field is divergence-free on the sphere. The same holds replacing $K_j$ by $m_j$, and interchanging indices. No derivative of $f$ or of a conditional coefficient is taken.

Use the maximizing points $x_*,y_*$ and strengths $\lambda,\mu$ of TG228. Put $a_*^2=1-(x_*\cdot y_*)^2$, $e_\beta=a_*^2/\beta+\beta^{-2}$. Then
$$
 |E T_i r_j|\le C\sqrt{e_\beta A_i n_j'} .                      \tag{5}
$$
For $x$ fixed, remove constants and the transverse linear part of $T_i$ in $y$, since both are orthogonal to $r_j$. The remaining radial coefficient at pole $n_j(x)$ has magnitude at most $\sqrt{\beta A_i}\sqrt{1-(x\cdot n_j(x))^2}$ because $m_i x$ is tangent at $x$. The conditional radial variance is $O(\beta^{-2})$ by TG228 §3. The pole is uniformly Lipschitz and equals $y_*$ at $x_*$. Use TG228 §2's moment estimates.

For $P_a^\perp=I-aa^t$ at a unit vector, one has
$$
 \|P_{x_*}^\perp m_i P_{x_*}^\perp\|_{\rm F}^2+
 E\|P_{n_i}^\perp m_i P_{n_i}^\perp\|_{\rm F}^2
          \le C A_i/\beta,\qquad
 E\|M_i\|_{\rm F}^2\le C L_i+C A_i/\beta .                       \tag{6}
$$
Indeed $P_{n_i}^\perp K_i P_{n_i}^\perp=0$. Replace $n_i$ by $x_*$ inside the mean, using Cauchy and $E|n_i-x_*|^2=O(1/\beta)$ by the pole estimate. For the second projection compare the two poles on the constant $m_i$. Finally the decomposition
$$ M_i=w_i n_i^t-n_i w_i^t-P_{n_i}^\perp m_i P_{n_i}^\perp $$
is orthogonal between the rotation plane and the last matrix, giving (6).

In particular the first conditional score mean satisfies
$$
 |E Z_i p_i|=|E\phi_i\widetilde w_i|
       \le C\beta^{-1/2}\sqrt{L_i}+C\beta^{-1}\sqrt{A_i}.         \tag{7}
$$
The map from a skew matrix $M$ to $\phi_i$ times the coordinates of $M n_i$ differs, in second norm of its operator norm, by $O(\beta^{-1/2})$ from its value using $\sqrt\lambda$ and $x_*$ throughout. This follows from the pole Lipschitz bound, fixed frame rotations, $\phi_i=\sqrt{s_i}+O(1/\beta)$ and TG228 §2. The constant map kills $EM_i=0$. Apply Cauchy with (6).

Let $K=\ker P_i\cap\ker P_j$, $d'_i=\operatorname{Proj}_K T_i$. Directly
$$
                     \|d'_i\|^2\le C e_\beta A_i.                \tag{8}
$$
After dropping terms in one variable alone, $T_i$ becomes
$-\sqrt\beta\,\langle m_i(x-x_*),y-y_*\rangle$. Its matrix block between the two tangent spaces has norm $O(\beta^{-1/2}+a_*)\sqrt{A_i}$ by (6) and $\|P_{x_*}^\perp-P_{y_*}^\perp\|=a_*$. Each radial remainder has an additional power of a pole displacement since $x_*\cdot(x-x_*)=-|x-x_*|^2/2$, and likewise for $y$. Use TG228 §2 moments through order six. Projection is a contraction.

## 4. Absorption on the centered pair

Split $p_i\in\ker P_i$ and $p_j\in\ker P_j$ separately by TG228 §3 into a marginal residual and a vector in $K$. In detail the first residual is $h_i a(x)$ for a centered marginal $a$ because the sum of the two centered marginal spaces is closed and $P_i p_i=0$. The vectors in $K$ are $R_i=r-d'_i$ and $R_j=r-d'_j$ with the same $r=\operatorname{Proj}_K f$. Write $U_i^2=\|p_i\|^2-\|R_i\|^2$, $\alpha=(4/23)^2$ and $\mathcal E=A_i+A_j$. For each sufficiently small fixed $\delta>0$ and large enough $\beta$, uniformly over strong pairs,
$$
 \begin{split}
 E p_i p_j&\ge \langle R_i,R_j\rangle-\tfrac\alpha2(U_i^2+U_j^2)
                -\delta(\|p_i\|^2+\|p_j\|^2)-C_\delta\beta^{-2}\mathcal E,\\
 L_i&\le(n_i'+15\|R_i\|^2)/7+\delta\|p_i\|^2+C_\delta\beta^{-2}A_i,\\
 |E\operatorname{Hess}_{ij}V[M_i x,M_j y]|&\le
          \alpha\sqrt{L_i L_j}+\delta(L_i+L_j)+C_\delta\beta^{-2}\mathcal E .
 \end{split}                                                     \tag{9}
$$
For the first line, convergence of $Z_i$ to the three marginal first-degree residuals and their limiting Gram matrix in CF229 §2, together with (7), give projected norm $o(1)\|p_i\|+O(\beta^{-1})\sqrt{A_i}$. Use TG228 (3) and its degree-one truncation on the two separate marginal residuals. The first-degree block costs at most half the sum of squared projected norms. The remaining operator has norm at most $\alpha+o(1)$. For the second line the variable part of the conditional score $\phi_i\widetilde w_i$ has norm at most $(1/4+o(1))U_i+\|R_i\|$ by the one-innovation bound of CF229 §2. The squared mean obeys (7). Thus $L_i\le U_i^2/8+2\|R_i\|^2+o(1)\|p_i\|^2+C\beta^{-2} A_i$. Substitute $U_i^2=n_i'+L_i-\|R_i\|^2$.

For the last line replace $M_i x$ by $w_i$. The rotation plane term in (6) acts on $n_i$ as $w_i$. Its error in pair second norm is $O(\beta^{-1/2})\sqrt{L_i}$ by conditioning on $y$ and using $P_i |x-n_i|^2\le C/\beta$. The last matrix acts on $x-n_i$ only, giving error $O(\beta^{-1})\sqrt{A_i}$ by the same conditional estimate and (6). Products use Cauchy and Young with fixed arbitrarily small constants. On $w_i,w_j$ use CF229 §3's ratio-kernel replacement with coefficients $\phi_i\widetilde w_i,\phi_j\widetilde w_j$, their moving pole frames and denominators $\phi_i,\phi_j$. The frames converge in the charts and are isometric. The multiplier has norm at most $1/\sqrt{\lambda\mu}\le4/23$ in the limit. Centered marginal correlation costs at most $4/23+o(1)$ and the product of means is controlled by (7). This proves (9).

Use $\langle R_i,R_j\rangle=(\|R_i\|^2+\|R_j\|^2-\|d'_i-d'_j\|^2)/2$, (8), and $U_i^2=n_i'+L_i-\|R_i\|^2$. For $k=.01$ one has
$$
 \alpha+(2\alpha+k)/7<1/24,\qquad
 1+\alpha-15(2\alpha+k)/7>0.
$$
Indeed before the $\delta$ errors, the bill per endpoint in (9) after withholding $k L_i/2$ is at most $\tfrac12[\alpha n_i'+(2\alpha+k)L_i-(1+\alpha)\|R_i\|^2]$. Substitute the second line of (9), absorbing its $\delta L_i$ first. The strict inequalities persist at sufficiently small fixed $\delta$ even after Young's inequality on (5). Hence for some absolute $a<1/24$ the left side of (4) is bounded below by
$$
 \tfrac{k}{2}(L_i+L_j)-\tfrac a2(n_i'+n_j')-C e_\beta \mathcal E .
                                                                    \tag{10}
$$

## 5. Paying the pole mismatch without a rooted limit

There is a pointwise pair bound
$$
 a_*^2 A_i\le C E[(6-s_i)|g_i|^2]+ C L_i + C A_i/\beta.           \tag{11}
$$
In fact $|x_*-y_*|^2\ge a_*^2$. Multiply
$$ |x_*-y_*|^2\le 3(|x-y|^2+|x-x_*|^2+|y-y_*|^2) $$
by $\|K_i\|_{\rm F}^2$ and integrate. For the two displacement terms split $K_i=m_i+M_i$, using the pair second moments on the constant matrix. On $M_i$ use bounded displacement and (6). For the first term $|x-y|^2=2(1-\operatorname{Re}U_p)$ on the common face. Bound the deficit by the sum of six incident deficits $6-s_i+d_i$. The matrix $K_i$ omits $i$, so $P_i d_i=O(1/\beta)$ applies and the remaining term is controlled by conditional projection using $\|K_i\|_{\rm F}^2\le2|b_i|^2\le2P_i|g_i|^2$. This proves (11) for arbitrary pair inputs. Consequently the last term of (10) costs
$$
 \frac C\beta\sum_{\ell=i,j} E[(6-s_\ell)|g_\ell|^2]
              +\frac C\beta(L_i+L_j)+\frac C{\beta^2}\mathcal E.
$$
Absorb the middle term by increasing the minimum coupling. In fact one may keep $.005(L_i+L_j)/2$ on the positive side of (10).

Multiply by $q_i q_j$, integrate on the strong exteriors and sum over ordered cofacial pairs. For each payment at $i$ use $q_i q_j\le(1+\delta')q_i^2+C_{\delta'}\eta^2$ for a fixed $\delta'>0$ so small that $18a(1+\delta')<3/4$. Here $n_i'$ integrates to the non-score cost at $i$ before restriction, $A_i$ integrates on the strong exteriors to at most $2\|g_i\|^2$, and $6-s_i\le6$. Thus the negative bill is at most $18a(1+\delta')N+C(F/\beta+X/\beta^2+\eta^2 D)$. Add (3), absorb $N/(3\beta)$ using the strict slack and add the exact weak-pair and nonneighbor contributions. This proves (1).

**Controls and decision.** Pointwise $K_i U_i=(c_i Y_i+Y_i c_i)n_i/2$ with $Y_i=U_i n_i^{-1}$. These are the mean of two invariant rotations giving the same score. Their half-difference loses a cross-product square on the diagonal. The mixed contribution is estimated only after taking the mean generator, so the zero tangent compression is available before squaring. The scalar linear Gaussian of PC227 §5 has no skew correction or such diagonal gain. Its two masses still differ in physical decay after every wait. A hidden scalar leaves all pure Wilson estimates intact. Estimate the combined sign of the Hessian and $W_K$ on the actual surviving conditional band. A strict lower above $-X/(3\beta)$ by a fixed multiple of $X/\beta$ there would exclude that branch. Neither such an estimate nor the physical rate, uniqueness and interacting construction is established. For the loss on the star and the comparison of averaging before or after squaring see [SC231 (1),(7)–(8), §5](critical231.md). The [finite checks](critical231.py) test the rotation plane at a nontrivial pole, a planted wrong right generator, the Haar identities through the first 25 Taylor coefficients after clearing normalizers, the strict pair margins, and normalized Gaussian waits. They also test the alternative left and right orientation calculations. Same-family working proof only, with no independent or formal verification.


**Search.** Reused TG228, SC228, CF229, WD229, PC227, CT230, WF230 and the source comparisons in compare229 and source230. Default-branch and open-PR queries for Wilson adjoint score variation gauge rotations and Wilson Hessian signed heat bath returned no matches. A targeted literature query on SU(2) lattice gauge heat bath conditional variance, Ward identity and adjoint rotations supplied no premise.
