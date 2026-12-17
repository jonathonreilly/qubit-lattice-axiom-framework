# PM42. A planar count and a signed estimate up to side $\lambda^{6/7}$

17 December 2026 UTC. OpenAI GPT-6.3 Astra at max, xrcheck42. Working argument on the local Wilson inputs of [MV40](margin40.md), [H37 §§1–3](heat37.md), [CW40 §§1–3](carry40.md) and [SP40 §1](seamphase40.md) at [9cb7f267](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/9cb7f267baa983d6ec28b77f921e45f30327e2f2). No independent or formal verification.

Use the ordinary isotropic four-dimensional pure Wilson SU(2) probability with action $\lambda^2\sum_p(1-\operatorname{Re}U_p)$, $\lambda=\sqrt\beta$, half trace and product probability Haar. Write $\lesssim$ allowing fixed powers of $\log(2\lambda)$. For sufficiently large $\lambda$ and each fixed $C$, an axis rectangle $W$ of longer side $s\le C\lambda^{6/7}$ satisfies
$$
                      \|\lambda(1-W)\|_2\lesssim\sqrt s .             \tag{1}
$$
Use even periods larger than a sufficiently large fixed multiple of $\max(s,\sqrt\lambda)$ in every direction, also allowing the stationary Perron limit in time first with those spatial margins. No sector projection or matching hypothesis enters. Only the second norm is asserted. For $s\le\lambda^{4/5}$ use MV40. Put $v$ equal to the dyadic ceiling of $8s$ for the rest. Use small fixed prefactors on the inner radii and dyadic rounding throughout.

## 1. The score for the plane

Use MV40's common cutoff $\chi$ and signed face array $S_0$ on the rectangle, so the edge potential is $h=\chi\Delta^{-1}\partial S_0$ in one fixed unit color $e$. For the common shifted dyadic tree $G$ write $F_x=\lambda\operatorname{Ad}_{G_x}\operatorname{Im} U_x$ for a face. As in MV40 (2), the target is
$$
          \left\|\sum_{i\in S_0} e\cdot F_i-\lambda D_h H_W\right\|_2
                         \lesssim\sqrt v ,                          \tag{2}
$$
where $H_W$ denotes the action divided by $\lambda^2$. We use the [W11.4](signed11.md) decomposition of [SR40](surface40.md) before any absolute estimates on its real cube terms. Its local weights have the common majorant $w_x=C'\sum_{i\in S_0}(1+|x-i|)^{-3}$ on the active $O(v)$ box. All scalar weights are deterministic, and face orientations and bounded multiplicities are implicit. Thus $w_x\lesssim1$, $\|w\|_1\lesssim v^3$, $\|w\|_2\lesssim v$ by summation in the two normal coordinates. For the first common dyadic side $s_x$ of the enlarged fixed neighborhood, choose a single shift with
$$
     \sum_{s_x=l}w_x^k\lesssim v^{4-k}/l\quad(k=1,2)
$$
for every dyadic $l$. Indeed [P34+ §2](period34-plus.md) gives grid fraction $\lesssim1/l$ at each site. Average the sum of the normalized costs over the logarithmically many levels. This is a deterministic choice before sampling links. With
$$
 g(l)=\sqrt l+l^2/\lambda,\quad B=v+v^{5/2}/\lambda,\quad
 b=g(v)/\lambda,\quad p=w/v^3
$$
we have $\|p g(s_x)\|_1\lesssim1$, $\|w g(s_x)\|_2\lesssim B$ and $\|w\sqrt{s_x}\|_2\lesssim v$. The high moments of sorted scaled loops use **only SR40** at diameter $l$, giving $g(l)$ through every required fixed multiple of logarithmic order.

The annular weights are $O(v^{-2})$ since each of at most $v^2$ faces contributes $O(v^{-4})$. For the annulus, change each row to the lower and upper angular paths of [AN34 §3](scalar34.md). The row weights $O(v^{-2})$ have first norm $O(v)$ and second norm $O(v^{-1/2})$. The finite estimate CW40 (2) costs
$$
        \lesssim (b+\sqrt{v/\lambda})v^{-1/2}+vb/\lambda
                      \lesssim v^{-1/2}
$$
in second norm since $v^{7/2}\lesssim\lambda^3$. AN34 (5) and the triangle inequality as in MV40 §1 give $\sqrt v$ up to logs after summing all rows. The finite estimates CW40 (1)–(2) and SP40 (4) here use a centered radius $u\asymp\sqrt\lambda$, $u^2\le\lambda$, and the actual return. Their proofs need $u\lesssim v\lesssim\lambda$, SR40, [CT34 (8)](collar34.md) and the stated margins. In particular a path derivative in the scaled gradient costs $\lesssim\sqrt v/\lambda$, hence $\lesssim\sqrt{v/\lambda}$ after convolution. No vanishing characteristic-function error is assumed.

For the signed local terms apply [WM39 (5)](critical39.md) at each $x$ with a centered score of radius
$$
              T\asymp\lambda^{4/7},\quad d\asymp\lambda^{1/7},
              \quad S\asymp\lambda^{2/7}.
$$
Here $d$ is the retained inner radius and $S$ a cutoff on $s_x$. Let $K(z)=(1+|z|)^{-3}$ and $K_a=K\mathbf1_{|\cdot|\le Ca}$. Write $C_x=\lambda b_x$ for a W11.4 coefficient, $c_{x\alpha}=C_x\cdot R_x e_\alpha$ in the centered tree $P^x$ with $R_y=\operatorname{Ad}_{G_y(P^x_y)^{-1}}$. Write $D_\alpha^x$ for its insertion with scalar potential bounded by $CK_T(y-x)$ and $A^x_\alpha$ for its singleton residual. For deterministic $|w'_x|\le w_x$ the exact signed sum equals
$$
 \sum_x w'_x b_x\cdot F_x
  =\delta a/\lambda+
   \lambda^{-2}\sum_{x,\alpha}w'_x
          (c_{x\alpha}\lambda A^x_\alpha+D^x_\alpha c_{x\alpha}),      \tag{3}
$$
with $\delta a=\lambda^{-1}\sum_y X_y^* a_y$ in the true law and $a$ the sum of insertion fields weighted by $w'_xc_{x\alpha}$. The raw $X_y$ include link and color.

For the divergence take MV40 §1 at $T$ instead of $\sqrt\lambda$. The square root of the field square sum of fourth norms for $a/\lambda$ is $\lesssim TB/\lambda$. The scaled raw gradient costs $\lesssim(T/\lambda)(v+\sqrt v B/\lambda)$ in Hilbert–Schmidt second norm, by the short suffix count and the common-prefix deviation as there. Use the exact [H37 (8)](heat37.md) square, paying for the reversed product by Cauchy and for the one-link bracket by the gradient times $TB/\lambda^2$. The frozen final face costs $\lesssim(TB/\lambda)^2/\lambda$ in the square. The ordinary curl has log-bounded first kernel norm, and the inner transport error is $\lesssim\sqrt T/\lambda$ by SR40. Thus
$$
 \|\delta a/\lambda\|_2\lesssim
 (T/\lambda)(v+\sqrt v B/\lambda)
 +TB/\lambda^{3/2}+(B/\lambda)(1+T^{3/2}/\lambda)\lesssim\sqrt v.       \tag{4}
$$
The first term $Tv/\lambda$ reaches the budget at $v\asymp\lambda^{6/7}$.

## 2. The three signed errors

For the remaining terms in (3) and the real cube errors, take out $v^3/\lambda^2$. It suffices to save $\lambda^{-1/7}$ in **second norm** on each normalized list with weights bounded by $p_x$, since $v^{5/2}\lesssim\lambda^{15/7}$. In estimates with a singleton residual or truncated tail controlled only in second norm, interpolate with its deterministic polynomial bound to order $2J/(J-k)$ for fixed $k$, $J=\lceil\log(2\lambda)\rceil$. Pay for other factors in logarithmic moments as in [HP40 §2](heat40.md). Two low-moment factors are never multiplied in a second-norm estimate.

We use SP40 (4) on lists of elementary readings multiplied by bounded smooth functions of boundedly many path products with bounded derivatives. If $\nu$ counts absolute weights per face, the cost is $\lesssim\|\nu\|_2+\|\nu\|_1/\lambda$. A scaled smooth deviation on boundedly many loops of size $l$ after prefix cancellation can therefore be expanded by the retained-coefficient swaps of SP40 §1. It gives absolute mass $\lesssim l^2$, maximum per face $\lesssim1$, and second-norm error $\lesssim l^2/\lambda$. At each unit swap Taylor expand the incremental change at the current products. Its quadratic error and the discarded real deviation cost $O_{L^2,\log}(1/\lambda)$ by the elementary moments of [H17.3](heat17.md). The intermediate products are retained in the smooth multipliers. All paths here have logarithmically many signed runs, including those with one insertion or an intermediate unit swap.

**Differentiated coefficient.** By CW40 §3 the cost of $D^x_\alpha c_{x\alpha}$ at a site is $\lesssim g(s_x)$. Indeed a common prefix gives a commutator with a deviation. On a suffix the inserted color aligns with the endpoint up to $g(s_x)/\lambda$ in the required moments, because the two connecting paths reduce to that cell scale by the centered offset. The aligned identity term pairs to zero by [W11.7](signed11.md). Thus the sites $s_x>S$ cost $\lesssim S^{-1/2}+v/\lambda$.

At $s_x=l\le S$ sum the three colors as in CW40 §3. The relative insertions now involve $R_y R_x^t$. On prefixes and derivatives of the moving color they multiply deviations, so replacement by identity costs $\lesssim b\,g(l)$ by Hölder. The suffix relative rotations and the local links are loops of side $O(l)$ after common prefix cancellation. With local links and relative rotations set to identity, each suffix insertion either yields a bracket with its own color in the contraction or a cross product orthogonal to it. Thus the remaining zero-order term is zero. Expand the scaled smooth deviation by the swaps above. The absolute insertion weights sum to logs on each path. At this level the list has mass $\lesssim l$ by the weighted seam count, and maximum $\lesssim v^{-3}l^3$ since only $O(l^3)$ sites within $Cl$ of any given face can be on a side-$l$ seam. This yields total cost
$$
      \lesssim S^{-1/2}+v/\lambda+b+v^{-3/2}S^2+S/\lambda
                     \lesssim\lambda^{-1/7}.                        \tag{5}
$$

**Inner residual.** Use H37 (5)–(7), (11) at $T$. The omitted part of $\lambda A^x_\alpha$ outside $d$, together with all real errors and its original annulus, costs $\lesssim d^{-1}+\lambda^{-1/3}+T/\lambda+\lambda/T^2\lesssim\lambda^{-1/7}$. Multiply by $c_{x\alpha}$ using interpolation, then $\sum p_xg(s_x)\lesssim1$. The retained sum consists of $C_z^{x,\alpha}\cdot F_z^{P^x}$ with weights bounded by $CK_d(z-x)$. Write $t=t_{xz}$ for its local common side. For $r=1+|z-x|$, $t\lesssim r$ and $\sum_z K_d(z-x)\sqrt t\lesssim d$ by H37 (3).

Apply the centered third integration of CW40 §2 at $z$ with radius $u$. The divergence costs $\lesssim u d^{3/2} B/v^3$ in second norm by [DA33.2](divergence33.md). Indeed the field and scaled gradient are majorized before convolution with $K_u$ by the convolution of $p g(s_x)$ with $K_d(\cdot)\sqrt{1+|\cdot|}$. Short derivatives of the scaled words count $\sqrt{s_x}$ or $\sqrt t$, and common prefixes and remaining rotations cost $\sqrt v/\lambda$ times the original bounds. The new singleton residual costs $\lesssim d/\lambda$ by CT34 (8). Product derivatives on the inner word and other rotations cost the same by CW40 §2, using the repeated-color cancellation at $z$ before division by $\lambda$.

For a derivative on $c_{x\alpha}$ the division by $\lambda$ cancels its scale. At each insertion the differentiated unscaled coefficient is a bounded smooth function of the split paths and the path carrying the new singleton color. These rotations can stay inside SP40 (4), including a prefix through any reversed step. The result multiplies the inner scaled word, with additional absolute weight
$$
     q_x(z)=\sum_{y\text{ on paths of }c_{x\alpha}} K(z-y),\qquad
     \sum_{1+|z-x|\asymp r}K(z-x)q_x(z)\lesssim r^{-1}
$$
counting occurrences, by CW40 (5). Indeed $O_{\log}(r)$ nearby occurrences each cost $O(r)$ before the $r^{-3}$, and a farther shell of radius $l$ costs $O_{\log}(l\,r^4 l^{-3})$ there. Expand only the inner word by the SP40 swaps, keeping the differentiated paths in the smooth multiplier. On the radius-$r$ shell its mass costs $\lesssim r^2/r$, and its maximum at a given swept face costs $\lesssim v^{-3}r^4/r$ since $x$ must be within $Cr$ of that face. With the Taylor errors this costs $\lesssim v^{-3/2}d^2+d/\lambda$. The retained sum therefore costs
$$
             \lesssim u d^{3/2} B/v^3+d/\lambda+v^{-3/2}d^2
                             \lesssim\lambda^{-1/7}.                 \tag{6}
$$

**Real terms.** After the same normalization these are the local cubic lists of [WM39 §3](critical39.md) with error $\lesssim b+1/\lambda$ in second norm. Use the exact squared chord identity and elementary moments, doubling fixed orders for products. The rotations to the local face frames differ by loops bounded by $b$ in those orders. In CW40 (3)'s proof take inner radius $\asymp\sqrt v$. The first divergence costs $\lesssim\sqrt v\,\|p\|_2\lesssim v^{-3/2}$, the singleton residual $\lesssim v^{-1}$. Derivatives of rotations cost $\lesssim1/\lambda$. A derivative on a second elementary face leaves a deterministic curl times the color delta up to $\lesssim b$ by alignment and the final-face error, including coincident faces. Apply CW40 (1) to the remaining deterministic one-face list, of mass $\lesssim1$ and second norm $\lesssim v^{-2}$ by bounded overlap. The total cost $\lesssim v^{-1}+b$ suffices. This proves (2).

## 3. Retain the planes in the alternating products

Use the exact dyadic splits of the array of face bases in MV40 §2 and P34+ §2. At parent side $l$ the child terms and the loops changing their frames reduce to diameter $O(l)$ after removing the parent prefix. Take $L\asymp\lambda^{2/7}$. Above $L$ MV40 (4) gives $\lesssim v^2/(\lambda L)+v^4/\lambda^3\lesssim\sqrt v$. At smaller sides use its quaternion expansion and linearizations. Their summed remainder costs $\lesssim v^2(1+L)/\lambda^2$ since $L^2\lesssim\lambda$.

For the remaining alternating face pairs, let $\nu_j$ be the first marginal of absolute weights as in MV40 (5). Its mass is $\lesssim v^2 l^2$. For every radius $r\ge1$,
$$
               \sum_{j\in B_r}\nu_j\lesssim l^2 r^2 .
$$
For $r\ge l$ there are $O((r/l)^2)$ contributing parents, each of mass $\lesssim l^4$. For $r<l$ only boundedly many parents contribute. Each first component sweeps logarithmically many coordinate rectangles with bounded multiplicity up to logs, hence at most $O_{\log}(r^2)$ occurrences in the ball, each paired against mass $\lesssim l^2$. No common orientation of all swept planes is needed. Since $K*K\le C(1+|\cdot|)^{-2}$ in four dimensions, dyadic summation and the mass bound give
$$
                       \|K_u*\nu\|_2\lesssim vl^2 .                  \tag{7}
$$
Now repeat MV40 (6) at $u$. The direct derivative of the second face has aligned insertion parallel to the first color, hence its cross product vanishes. The misalignment costs $\lesssim\sqrt l/\lambda$ per pair by the common parent prefix and centered singleton offset. The residual and path derivatives cost $\lesssim1/\lambda$ per pair. The field and scaled gradient for DA33.2 cost (7), since the remaining elementary face has bounded fixed moments and its scaled gradient is bounded in those moments. After restoring $1/\lambda$ these terms sum to
$$
                  \lesssim vL^2/\lambda+v^2L^{5/2}/\lambda^2
                       \lesssim\sqrt v.                             \tag{8}
$$
The earlier bound $vL^3/\lambda$ would exceed this budget by a power at the endpoint.

Telescope all child sums. For $X$ one component of the scaled imaginary rectangle conjugated into the chosen tree, (2) and the preceding bounds give $\|X-\lambda D_h H_W\|_2\lesssim\sqrt s$. By the calculation preceding P34+ (8), $|D_h X|/\lambda\lesssim s$ since the Green kernel of each boundary edge is summable along the prefix and boundary. The true Wilson adjoint identity gives $\mathbb E X^2\lesssim\sqrt s\,\|X\|_2+s$. The real deviation costs $\lesssim g(s)^2/\lambda\lesssim\sqrt s$ by SR40 in fourth norm. This proves (1).

## Scope and sensitivity

Starting the conditional reflection of [XR42 §1](cross42.md) at the new side gives scaled second norm $\lesssim\sqrt s+s/\lambda^{3/7}$ in its larger embedded boxes. In the new strip of XR42 §2 this would replace the two critical full-box prices by $m^3/\lambda^{41/14}$. That arithmetic alone makes no claim about the remaining chart estimates, a crossing or a spectrum. The present argument relies on the earlier local Ward, seam, angular and high-order estimates. It uses neither an assumed coupling law nor the pressure hypothesis P34+ (1). Even an improvement in (7) alone would leave the upper cost $v^4/\lambda^3$ in the large merges and the real deviation.

[Exact power diagnostic](xrcheck42.py) and [log](XRCHECK42.txt). The narrow default-branch and open-PR searches for “Wilson perimeter rectangle” found no matches. For scope I read Sourav Chatterjee, [Lemmas 12.2–3 and proofs, pp. 32–33](https://arxiv.org/pdf/2006.16229), which give an upper bound on the loop expectation by conditioning at fixed coupling. That result supplies no input to (1).
