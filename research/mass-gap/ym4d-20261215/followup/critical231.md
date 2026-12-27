# SC231. A signed comparison through first order on the strong pairs

27 December 2026 UTC. Working extension of [CF229](common229.md). Use all hypotheses of [WD229](ward229.md) with $X\ge cD>0$ and $F=o(X)$. By [WC231 (1)](winding231.md) every subsequential unscaled rooted limit in [WF230](fluctuation230.md) is flat. This concerns the field under the $|a_i|^2$ weight. No Gaussian law for the rooted fluctuations is assumed. The fixed left frames in this note exhibit a signed correction in (7)–(8). The [rotation-plane estimate](critical231c.md) eliminates its leading cost by changing the tangent field.

## 1. Variation on an actual free star

In CF229's ordered sums one has
$$
                  \liminf \beta(B+Y)/X\ge 1/6 .                 \tag{1}
$$
Only six cofacial neighbors and one nonneighbor at the starting vertex of each active link are needed here.

Write $v_i=q_i b_i$, $x$ for the starting vertex of $i$ and $J_x$ for its eight incident links, all free wherever $q_i>0$. Put $A_x=\sum_{j\in J_x}\nabla_j^*\nabla_j$, $H_x=\sum_{j\in J_x}h_j$. As in [PC227 §4](alternate227.md),
$$
 H_x\ge A_x/(A_x+6\beta).
$$
Indeed each link has only six neighbors in the star. The two integrations and $2ab\le a^2+b^2$ give $\sum_{j\in J_x}\|A_j u\|^2\le\|A_xu\|^2+6\beta\langle u,A_xu\rangle$, with $A_j=\nabla_j^*\nabla_j$ for an individual link. Apply this with $u=(A_x+6\beta)^{-1}w$ in $\langle w,A_xu\rangle=\sum_j\langle h_j w,A_j u\rangle$ and use Cauchy. This works componentwise. The closed subspace of vector fields $w(g_xU)=\operatorname{Ad}_g w(U)$ for the gauge action at $x$ reduces $A_x$ by isometry and invariance of the measure. On that subspace $A_x\ge1$. Indeed differentiate equivariance in the three unit coordinate colors $\tau$. Then $\sum_\tau|[\tau,w]|^2=8|w|^2$, while Cauchy across the star bounds that sum by $8\sum_{j\in J_x}|\nabla_j w|^2$. The induced velocities at each link form an orthonormal frame. Smooth equivariant tests are dense in the form domain there by averaging. Consequently
$$
         \sum_{j\in J_x}\|h_j w\|^2\ge \|w\|^2/(1+6\beta).
$$
This applies to $v_i$ without any asymptotic premise by equivariance of the conditional law, frame and $f$. Also $h_i v_i=0$.

Use it for $w_i=\chi_i v_i$ with $\chi_i$ a product of smooth cutoffs in $[0,1]$ of $1-\operatorname{Re}U_p$ over faces meeting $J_x$, one near zero and zero above a sufficiently small fixed threshold. On $\chi_i\ne0$ all $s_j>5.8$ and $d_j<\delta$ of TG228 §4 since $6-s_j+d_j$ is the sum of incident deficits. Every cofacial pair in the star is therefore strong. Since $\sum_i\|v_i-\sqrt6 a_i\|^2\le C F$ and $\sum_i\|v_i\|^2=X-N\sim X$, rooted flatness gives $\sum_i\|w_i\|^2\sim X$ and $\sum_i\sum_{j\in J_x}E|v_i|^2|\nabla_j\chi_i|^2=o(X)$. This last bound still holds with $P_jv_i$ by [WF230 (2)](fluctuation230.md), whose proof uses only WD229, $X\ge cD$ and $F=o(X)$. Write
$$
 h_j w_i=h_j(\chi_i h_j v_i)+(P_jv_i)h_j\chi_i .
$$
The second terms in summed squared norm cost $o(X/\beta)$ by [LK212c (3)](link212c.md) applied to the cutoff, as a fiber with $s_j\le5.8$ has identically zero cutoff. First terms cost at most $\sum_i\sum_{j\in J_x}\|\chi_i h_jv_i\|^2$. The term $j=i$ vanishes. For each cofacial $j$ this square is at most $q_i^2 E1_{G_{ij}}|b_i-E_{ij}b_i|^2$ by projection since $G_{ij}$ is pair-exterior. On the single nonneighbor use $\|h_j b_i\|^2\le\|h_jg_i\|^2$ by conditional projection. Replacing $q_i^2$ by $q_iq_j$ costs at most $7\epsilon D=o(X/\beta)$ by the WD229 windows. The triangle inequality now proves (1).

## 2. An exact centering before the comparison

Set $t_i=\sqrt\beta\,\nabla_i V$ in left Lie algebra coordinates, $\phi_i^2=P_i(U_i\cdot S_i)$ and $c_i=b_i/\max(1,\phi_i)$. Haar integration by parts on the invariant fields gives $P_i t_i t_i^t=\phi_i^2 I$. Indeed a unit left generator has square $-I$ on quaternions. Thus $t_i=\phi_i Z_i$ when $s_i>0$, directly from the conditional frame, and the diagonal Hessian on $q_i c_i$ integrates to at most $q_i^2\|b_i\|^2$. In Hessian pairings left coordinates denote the actual left velocities. Keep the full weak-pair difference
$$
 W=\sum_{i\sim j}q_iq_j E1_{G_{ij}^c}
 [g_i g_j-\operatorname{Hess}_{ij}V[c_i,c_j]].
$$
On each strong exterior, use pair second norms in the true conditional measure. Set
$$
 m_i=E_{ij} c_i,\quad T_i=t_i\cdot m_i,\quad
 K=\ker P_i\cap\ker P_j,\quad d'_i=\operatorname{Proj}_K T_i ,
$$
and similarly for $j$. Define
$$
 \mathcal C=\sum_{i\sim j}q_iq_j E1_{G_{ij}}\|d'_i-d'_j\|_{ij}^2.
$$
We obtain
$$
 E\operatorname{Hess}V[qc,qc]+\tfrac14 N+\tfrac1{100}B+Y+W
 \le \|H_q f\|^2+\tfrac13\mathcal C+o(X/\beta).                 \tag{2}
$$
Both $W$ and the signed Hessian still require estimates at this precision.

Fix a strong exterior, so $s_i,s_j\ge 23/4-2$ throughout the pair and $\phi_i,\phi_j>1$ for large $\beta$. In this section expectations and norms are conditional on the exterior. Put $r_i=g_i-Z_i\cdot b_i$, $n_i'=\|r_i\|^2$, $p_i=g_i-T_i$, $u_i=c_i-m_i$ and $L_i=\|\phi_i u_i\|^2$. Thus $\|p_i\|^2=n_i'+L_i$. The exact identity is
$$
 E[g_i g_j-\operatorname{Hess}_{ij}V[c_i,c_j]]
 = E[p_i p_j-\operatorname{Hess}_{ij}V[u_i,u_j]]
           +E[T_i r_j+T_j r_i].                                \tag{3}
$$
Indeed $E(T_i\,t_j\cdot c_j)=E\operatorname{Hess}_{ij}V[m_i,c_j]$ by integration on $j$ since $c_j$ does not read $j$ and the invariant generators have zero Haar divergence. The identity also holds for a constant in place of $c_j$.

Use [TG228 §2](tangent228.md) coordinates $x,y$ and maximizing points $x_*,y_*$. Write $a_*^2=1-(x_*\cdot y_*)^2$ and $e_\beta=a_*^2/\beta+\beta^{-2}$. The following bounds are uniform.
$$
 |E T_i r_j|\le C\sqrt{e_\beta}|m_i|\sqrt{n_j'},\qquad
 \operatorname{Var}(\phi_i)\le C e_\beta.                       \tag{4}
$$
Indeed for $x$ fixed, only the part of $T_i$ radial in $y$ about $n_j(x)$ pairs with $r_j$, after removing constants and transverse linear terms. Here $n_j(x)$ denotes the unit pole. The coefficient has size at most $\sqrt\beta |m_i|\sqrt{1-(x\cdot n_j(x))^2}$ since the generator applied to $x$ is tangent at $x$. The radial conditional variance is $O(\beta^{-2})$ by the one-link bound of TG228 §3. The pole is uniformly Lipschitz and equals $y_*$ at $x_*$. Use the joint second moments of TG228 §2. Also $\phi_i=\sqrt{s_i}+O(1/\beta)$ by the one-link radial mean. The derivative of $s_i=|a+y|$ in the tangent space at $y_*$ has norm $a_*$. Taylor with the uniform second derivative bound and the fourth moment gives (4).

In the ordered strong sum,
$$
 \sum_{i\sim j}q_iq_j E1_{G_{ij}}e_\beta(|m_i|^2+|m_j|^2)
                        =o(X/\beta).                            \tag{5}
$$
Indeed $|m_i|^2\le E_{ij}|b_i|^2$, and $q_iq_j$ may be replaced on this term by $q_i^2$ with $O(\epsilon D/\beta)$ cost. Under $q_i^2 |b_i|^2$ rooting, all faces incident to either link tend to identity. The sampled pair is then arbitrarily close to its maximizer by TG228 §4 with vanishing $d_i,d_j$. Hence $a_*\to0$ in this weight. The same proof applies at the other endpoint. In particular for any fixed $\delta>0$, the original pair variance $B_i=\|b_i-E_{ij} b_i\|^2$ satisfies $B_i\le(1+\delta)L_i+C_\delta e_\beta|m_i|^2$ by $b_i=\phi_i(u_i+m_i)$.

## 3. The centered pair and the cost of its connection

Apply TG228 §3 separately to $p_i\in\ker P_i$ and $p_j\in\ker P_j$. Each splits as a marginal residual and a doubly centered vector. Their latter vectors are $R_i=r-d'_i$ and $R_j=r-d'_j$ for the **same** $r=\operatorname{Proj}_K f$. Let $U_i^2=\|p_i\|^2-\|R_i\|^2$. We claim, writing $\alpha=(4/23)^2$,
$$
 \begin{split}
 E p_i p_j&\ge \langle R_i,R_j\rangle
                 -\tfrac12(\alpha+o(1))(U_i^2+U_j^2)
                 -o(1)(\|p_i\|^2+\|p_j\|^2),\\
 L_i&\le(n_i'+15\|R_i\|^2)/7+o(1)\|p_i\|^2,\\
 |E\operatorname{Hess}_{ij}V[u_i,u_j]|&\le(\alpha+o(1))\sqrt{L_i L_j}.
 \end{split}                                                    \tag{6}
$$
All small errors now multiply the **centered** quantities. For the first line, $E Z_i p_i=E\phi_i u_i=o(1)\sqrt{L_i}$ by (4) and the uniform lower bound on $\phi_i$, since $Eu_i=0$. CF229 §2's convergence of $Z_i$ to the three marginal first-degree residuals and their limiting Gram matrix then give projected norm $o(1)\|p_i\|$. TG228 (3) and its degree-one truncation apply to the two separate marginal residuals, proving the line. For the second, the conditional score of $p_i$ is $\phi_i u_i$. Its variable part has norm at most $(1/4+o(1))U_i+\|R_i\|$ by the one-innovation bound in CF229 §2, and the constant part was just bounded. Square to obtain $L_i\le U_i^2/8+2\|R_i\|^2+o(1)\|p_i\|^2$ and substitute $U_i^2=n_i'+L_i-\|R_i\|^2$. Finally apply CF229 §3's ratio-kernel argument to the two coefficients $\phi_i u_i,\phi_j u_j$, dividing the pairing by $\phi_i\phi_j$. This multiplier is bounded and has exactly the same chart limit as there. Both means are $o(1)$ times the respective norms, giving the last line.

Use $\langle R_i,R_j\rangle=(\|R_i\|^2+\|R_j\|^2-\|d'_i-d'_j\|^2)/2$. For $k=.012$,
$$
 \alpha+(2\alpha+k)/7<1/24,\qquad
 1+\alpha-15(2\alpha+k)/7>2/3.
$$
Thus (6), using $U_i^2=n_i'+L_i-\|R_i\|^2$, bounds the first expectation on the right of (3) below by
$$
 \tfrac k2(L_i+L_j)-\tfrac{1}{48}(n_i'+n_j')
             -\tfrac13\|d'_i-d'_j\|^2
$$
with strict slack on $n_i'+n_j'$ for large $\beta$. To see the last constant, use $\|R_i\|^2+\|R_j\|^2\ge\|d'_i-d'_j\|^2/2$ after retaining coefficient $1/3$ on that sum. The strict slack absorbs an arbitrarily small fixed multiple of $n_i'+n_j'$ from Young's inequality in (4). Reduce $k$ to $.01$ to restore $B_i+B_j$ by (5). All remaining errors cost $o(X/\beta)$ in the sum. The ordered $n_i'$ bills cost at most $18N/24+O(\epsilon D)$ as in CF229 §3. Add the diagonal, $Y$ and the exact weak-pair difference to prove (2).

For an explicit evaluation on the strong pair write $M_i(m_i)$ and $M_j(m_j)$ for the skew matrices of the original left generators transported into $x,y$ coordinates by their respective fixed orthogonal maps, including any reversal. Let $P_*=I-x_*x_*^t$. Then
$$
 \mathcal C=\frac1{35\beta}\sum_{i\sim j} q_iq_j E1_{G_{ij}}
 \|P_*(M_i(m_i)+M_j(m_j))P_*\|_{\rm F}^2 +o(X/\beta).           \tag{7}
$$
Indeed after removal of functions of either variable separately, $T_i-T_j$ equals
$-\sqrt\beta\langle (M_i(m_i)+M_j(m_j))(x-x_*),y-y_*\rangle$ by skew symmetry. Its square norm costs $O((|m_i|^2+|m_j|^2)/\beta)$ uniformly by the fourth moments. At any sequence of exteriors tending to $\lambda=\mu=6$, $x_*=y_*$ in the limit, normalize the pair of coefficients to unit combined length if nonzero and take convergent subsequences of the frames. The displayed bilinear form multiplied by $\sqrt\beta$ converges with second moments to $-\zeta^t D_*\xi$ with $D_*$ the compressed skew matrix and the Gaussian precision of TG228 §2 in a common tangent basis. This variable is conditionally centered in either coordinate since $E[\zeta\mid\xi]=\xi/6$ and conversely. The prelimit conditional means converge to zero in second norm by pointwise conditional convergence and uniform fourth moments (truncate the outer variable first, using the chart densities and their positive lower bounds on compact sets). Hence projection to $K$ changes the scaled variable by $o(1)$ since the centered marginal correlation is uniformly below one. Given $\xi$, $\zeta$ has covariance $I/6$ and $\xi$ has covariance $6I/35$, yielding $\|D_*\|_{\rm F}^2/35$. Integrate by the same flat-root argument as (5), now also using convergence of the strengths to six.

## 4. The nonzero size of the correction on the actual coefficients

Write $\mathcal A=\sum_{x,\nu}E|a_\nu(x)|^2\sim X/6$ in the original left frames of WD229. Then
$$
 35\beta\mathcal C
       =80\mathcal A+16 \sum_x E\left|\sum_\nu a_\nu(x)\right|^2+o(X).
                                                                    \tag{8}
$$
In particular
$$
       8/21\le\liminf\beta\mathcal C/X
           \le\limsup\beta\mathcal C/X\le 24/35.
$$
This concerns the correction in the comparison. It says nothing by itself about the sign of the full form.

First, on strong pairs one can replace $\sqrt{q_iq_j}\,m_i$ in (7) by $a_i$ with total squared error $o(X)$, and similarly for $j$. Indeed $(\sqrt{q_iq_j}-q_i)^2\le |q_i-q_j|$ and the unweighted squared means integrate to $O(D)$ in the neighbor sum. The variable part of $c_i=b_i/\phi_i$ has squared norm bounded by $C B_i+C\operatorname{Var}(\phi_i)|E_{ij}b_i|^2$, by subtracting $E_{ij}b_i$ first and using the Lipschitz reciprocal. Use (4) and $B=o(X)$ from CF229, changing the weights on $B_i$ at cost $O(\epsilon D)$. Finally $\phi_i=\sqrt{s_i}+O(1/\beta)$ here. Thus Cauchy justifies the replacement in the squared norms.

For the remaining geometric calculation at any given sample, gauge three edges of the common face to identity along a face tree rooted at the start of $i$. This only changes coordinates in the compressed matrix norm. In detail the bilinear form $x\cdot y$ is fixed by the other links, and any two orthogonal representations of this form differ by a common orthogonal transformation of $x$ and $y$. A vertex gauge rotation also rotates each left input by the adjoint at the corresponding base. The coordinate change can therefore be made pointwise after the preceding replacement. In these coordinates the fourth link and both maximizing link variables approach identity in the $|a_i|^2+|a_j|^2$ weight by flatness and TG228 §4. The weight of all omitted weak exteriors is $o(X)$ by the same argument.

At identity links the common face is the real part of the product of the two directed inputs. By cyclic permutation and possible inversion of that product it is either $\operatorname{Re}(U_i\overline U_j)$ or $\operatorname{Re}(U_i U_j)$. Use $x=U_i$ and respectively $y=U_j$ or $y=\overline U_j$. These choices extend continuously to nearby fixed remaining links by multiplying by those links or their inverses. The left generators in the second coordinate are respectively left multiplication by the color and **minus right** multiplication by that same color. On compression to the imaginary subspace both are the cross product by that color. Thus the squared Frobenius norm in (7) after the replacement tends to $2|a_i+\mathcal T_{ij}a_j|^2$ in the sense of $o(X)$ summed error, with $\mathcal T_{ij}$ adjoint transport to the base of $i$ along the tree. This follows by continuity on unit inputs and the preceding weighted convergence.

For $i=(x,\nu)$ and $j$ of direction $\mu$, replace $\mathcal T_{ij}a_j$ by $a_\mu(x)$ at total squared cost $O(G)=o(X)$ by WD229 (1) and bounded tree length. There are six parallel neighbors and four in each other direction. All neighbors are free around the support. Hence the sum before multiplying by two is
$$
 \sum_x E\left[24\sum_\nu|a_\nu(x)|^2+
                4\sum_{\nu\ne\mu}|a_\nu(x)+a_\mu(x)|^2\right]
       =40\mathcal A+8\sum_x E\left|\sum_\nu a_\nu(x)\right|^2.
$$
This proves (8). The upper uses Cauchy on the four directions.


For a sign control in a flat common frame with both generators left and equal, transporting to the common tangent gives twice the cross-product matrix, and the leading squared norm in (7) for unit coefficients is $8/(35\beta)$. Reversing the sign of just one input gives zero. The scalar linear Gaussian of PC227 §5 has neither the star commutator nor the skew correction. Its two choices of mass still differ in physical decay after every wait. On a product with a hidden scalar these pure Wilson bounds supply no loss in the hidden direction. The open test is the combined sign in (2), especially $W$ on rare exteriors and the curvature term against (7), with the true Wilson weights. No conclusion on the physical edge, simple vacuum or a total match.

**Search.** Reused TG228, SC228, CF229, WD229, PC227, CT230, WF230 and the source comparisons in compare229 and source230. Default-branch and open-PR queries for Wilson adjoint score variation gauge rotations and Wilson Hessian signed heat bath returned no matches. A targeted literature query on SU(2) lattice gauge heat bath conditional variance, Ward identity and adjoint rotations supplied no premise. Same-family working argument only. [Exact finite controls](critical231.py) for the frame identities, signed Gaussian pair, orientation changes and late scalar ratios. No formal or independent check.

## 5. Comparison with independent orientation choices

Choose independently at each link left or right generators. For the right choice use the tangent frame $n_i I_a$ and coefficient $\operatorname{Ad}_{n_i}^{-1}c_i$. In the original coordinates this gives $U_i n_i^{-1}c_i n_i$ instead of $c_i U_i$. The scores as projected functions are unchanged. SC231 (2) through (7) applies with each such deterministic choice, discarding $B$ there. Indeed the two frames and generators have the same smooth orthogonal charts near strong poles, skew symmetry, conditional standard deviation and radial bounds. The norm of each score coefficient, $N$ and $Y$ are unchanged. For the moving right frames the variable coefficient has summed strong variance $o(X)$ too. To see this, subtract the pair mean of the left coefficient before applying the rotation. On that mean the change from the rotation at the maximizing pole has squared cost $O(1/\beta)$ times its squared norm by the uniform pole moment. This justifies the replacement of the pair means in (7) as in SC231 §4. No equivariance of a right coefficient at the original starting vertex is used. All errors for a given pair are uniform over its four choices.

Average the inequality over these orientations. The velocity mean is $v_i$ of RP231 by the quaternion identity there. Use that note's $W_K$ and $Y_i=U_i n_i^{-1}$, with zero velocity when the pole is undefined. All mixed Hessian terms evaluate on this mean by independence, as does the mixed part in $W_K$. The diagonal is larger than its value on the mean by
$$
 \sum_i q_i^2 E\big[\tfrac23 s_i |c_i|^2 P_i(\cos\theta\sin^2\theta)\big]
                \ge (1/3-o(1))X/\beta .
$$
For (7) of SC231, in the flat face gauge left and right generators compress to opposite cross products. Conjugation by inversion changes a left generator to minus the right generator, so these signs remain opposite on reversed variables. The cross terms now average to zero. Each ordered pair thus contributes $2(|a_i|^2+|a_j|^2)$ in the leading sum, with total $72\sum_i E|a_i|^2\sim12X$, using the degree 18 and flat-root replacement of SC231 §4. The mean correction paid on the right of SC231 (2) is therefore $(4/35+o(1))X/\beta$. This proves a weaker asymptotic version of [RP231 (1)](critical231c.md) under the SC231 hypotheses with coefficient $1/3-4/35=23/105$ and error $o(X/\beta)$. Applying the comparison **after** averaging the generators, as in RP231 §§3–5, retains the full $1/3$.
