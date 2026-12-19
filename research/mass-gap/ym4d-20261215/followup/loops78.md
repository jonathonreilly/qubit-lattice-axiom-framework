# CY78. The first sparse coefficient of the actual plane information

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. [Search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round78.md). Working proof on [MR78](reveal78.md), [QJ78](join78.md), [PW78](power78.md) and [two-slab][two] (708), (710). Compare the inversion after (758). Independent verification open.

Use one jointly ergodic infinite Wilson state, fixed $\beta>0$, and the omission convention for the origin triple $W$. Write
$$
 g_j(p)=I(W;X_j\mid O_p),\qquad r_j(p)=\int_0^p g_j(v)\,dv .
$$
Here $j\ne0$ and $r_j$ is the volume-first information rate of MR78. Define $L_4$ as one spatial unit plaquette half trace, and $L_6$ as the half trace around the six-cycle with successive vertices
$$
        e_1,\ e_1+e_2,\ e_2,\ e_2+e_3,\ e_3,\ e_3+e_1,\ e_1
$$
in the same plane. Let $A_j=9I(L_4;X_j)+3I(L_6;X_j)$. For $0<\epsilon<1/4$, uniformly over all nonzero $j$ as $p\downarrow0$,
$$
 \boxed{\begin{split}
 g_j(p)&=p^2 A_j+O_{\beta,\epsilon}\big(p^2(\log(1/p))^{-1/4+\epsilon}\big),\\
 r_j(p)&=\tfrac13 p^3 A_j+
                 O_{\beta,\epsilon}\big(p^3(\log(1/p))^{-1/4+\epsilon}\big).
 \end{split}}                                                     \tag{1}
$$
For each fixed $j$ the errors are respectively $O_{\beta,j}(p^{2+1/385})$ and $O_{\beta,j}(p^{3+1/385})$. The coefficient is strictly positive at every finite separation. It tends to zero, and PW78 (5) bounds the residual after it disappears.

## 1. Counting the surviving pairs

Use $R=\lfloor p^{-128/385}\rfloor$ and PW78 §3. With the origin omitted, the extra observation $X_j$ does not constrain any vertex gauge on plane zero. Thus the same forest argument applies to $g_j$. Masks with a connected triple of selected stars touching the marked set, or with a connecting pair and any third selected site in $Q_R$, together cost $O_\beta(p^{2+1/385})$. The only surviving inside patterns have exactly two selected stars which form a cycle with the origin star.

To count them put $e_0=0$. Two distinct positive stars meet exactly for a base difference $e_i-e_k$ with $i\ne k$ in $\{0,1,2,3\}$. The intersection is a single vertex. The two bases other than zero must be of the forms $e_i-e_k,e_j-e_l$, themselves differing by such a difference. By cancellation either $i=j$ or $k=l$. In the first case all three stars meet at the same vertex and there is no cycle. In the second they are a translate of stars at three distinct elements of $\{0,e_1,e_2,e_3\}$. Each of the four triples can be translated in three ways to mark the origin. The triples including $0$ in this untranslated description give nine plaquettes. The fourth gives three copies of the displayed six-cycle. There is just one independent cycle in each graph, the remaining edges belonging to attached trees.

Write $T$ for the readings of the two selected stars. With no outside data, $T$ is independent of $X_j$ by vertex gauge averaging on a forest. On the joint graph a spanning tree can be gauged to identity. The remaining holonomy is defined up to simultaneous conjugation, classified in SU(2) by the half trace. Averaging independently over vertex gauges gives the same orbit probability at fixed half trace, also given $X_j$. Thus
$$
           I(W;X_j\mid T)=I(W,T;X_j)=I(L_i;X_j)
$$
for the corresponding $i=4,6$. The orientations and translations have the same information by (708) and translation symmetry.

## 2. Keeping the remote readings of the mask

For any fixed outside selection $U$ of triples beyond $Q_R$, the change in this last conditional information on including $U$ equals
$$
        I(W;U\mid T,X_j)- I(W;U\mid T).
$$
The second term is at most $I(W,T;Y_R)\le C_\beta R^{-1/128}$ by PW78, with $Y_R$ the full exterior. The first is at most $I(W,T;U\mid X_j)$. For $1\le |j|\le m=\lfloor(\log R)^\gamma\rfloor$, $\gamma<1/8$ positive, apply QJ78 (1) at plane $j$ pointing toward zero, with a fixed spatial patch. The spatially distant list $U$ is in its exterior. The proof there, (7)–(9), gives $O_{\beta,\gamma}(R^{-1/40})$ on this size range. These bounds are uniform in the selection. Each inside pair has probability $p^2(1-p)^{|Q_R|-3}=p^2(1+O(pR^3))$. This proves the stronger power remainders in the indicated range for $g_j$.

Finally, for $|j|>m$, $0\le g_j\le g_m$ by (708) with all starting data held fixed and time reflection. Likewise $0\le A_j\le A_m$. For any $\delta>0$, $A_m\le C_{\beta,\delta} m^{-2+\delta}$ by the fixed-patch transfer and polynomial projection in [ER78 §4](range78.md), using the whole plane directly. Choose $\gamma$ close enough to $1/8$ and $\delta$ small. This proves the uniform bound for $g_j$ and integration gives (1).

## 3. What exponent is tested

For $i=4,6$ let $U_i$ include centered functions of $L_i$ isometrically into the full plane space. Since the likelihood of $(L_i,X_j)$ against the product of marginals stays between positive constants by projection from a fixed patch, the information is comparable with its squared centered Hilbert–Schmidt norm, with constants depending only on $\beta$. By (708) the latter is
$$
                  \|K^{|j|}U_i\|_{\rm HS}^2
                      =\sum_a\langle U_i f_a,K^{2|j|}U_i f_a\rangle
$$
for an orthonormal basis of centered loop functions. The sum is finite already at $|j|=1$. Thus the limit of $A_j^{1/(2|j|)}$ is the supremum of the support of the $K$ spectra of these two lists, ignoring zero. Indeed weight the summed measures first by $\lambda^2$ to make them finite and take moment roots, lower bounding on any interval meeting the upper support. This is the return exponent for the readings in (1). It can miss sectors orthogonal to both lists.

For strict positivity take $F=L_4-E L_4$, nonzero by finite energy. If $K F=0$, the signed law with multiplier $F$ at zero vanishes on the future starting at one by (708). Keep the plaquette links $a$ at time one free, conditioning on the rest of this future. The one-step Gibbs density in $a$ factors into a positive function fixed by that future and $e^{\beta a\cdot y}$, where $y$ is the corresponding zero-time array transported to time one. Indeed only the backward plaquettes still touch an unknown link. Conditioning first on every link outside $a$, absorb the positive normalization into the signed mixing measure of $y$. Its transform vanishes for Haar-almost every $a$, hence everywhere by continuity. This transform is injective on finite real signed measures on the compact quaternion product. Integrating against the same measure gives a sum of squared tensor moments with strictly positive coefficients by the exponential series. Vanishing of all polynomial moments implies the measure is zero. Restoring the positive factors yields zero signed marginal on $y$. Its plaquette half trace is exactly $L_4$ by gauge invariance, contradicting $E(F L_4)>0$. Positivity of $K$ then gives a nonzero return at every power.

There is a quantitative difficulty for extrapolating this computation. If $p g_j(p)\le3r_j(p)$ on the whole open interval, then $r_j(p)/p^3$ would be nonincreasing and $J(j)\le A_j/3$, forcing $s=0$. Such a bound cannot follow from gauge invariance and finite energy alone. For a finite spatial rectangle with boundary loop requiring $m>3$ distinct outgoing bases, take independent Haar links and a binary label with conditional mean equal to half its loop half trace. The label channel is strictly positive and gauge invariant. Any missing boundary link makes the label conditionally fair by Haar integration. The information for independent base reveals is therefore exactly $p^m$ times the full positive information, with logarithmic slope $m$. This control is outside the Wilson plane pair. No slope bound on that pair or physical exponential estimate has been established.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
