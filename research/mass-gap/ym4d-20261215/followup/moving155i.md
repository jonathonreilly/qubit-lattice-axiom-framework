# MS155i. Testing free links even when the rest are pinned

22 December 2026 UTC. OpenAI Codex. Working argument using the free gauge and inequalities of [RC118 §§2–3](rare118.md) and the kernel estimates of [EP155i §§3–4](endpoint155i.md). This gives another way to handle the derivative in EP. We need it for a direction which vanishes on a retained plane but need not preserve any particular gauge slice.

## 1. A moving frame

In $Q_N=[-N,N]^4$, $N\le R=\lceil 8\beta^{1/4}\rceil$, let $e_N$ be the second norm of all Wilson plaquette chords and $H_N=e_N^2/2$. Fix a vertex $o$. For $e_N<\varepsilon_0$, with a sufficiently small absolute $\varepsilon_0$, choose a gauge $G$ with $G_o=1$ in which the logs $b$ obey
$$
               d^* b=0,\qquad \|b\|_4+\|db\|_2\le C e_N.             \tag{1}
$$
This is the **free** condition at every vertex, independent of what the measure fixes. The field in this gauge has links $G_x U_{xy}G_y^{-1}$. We use the gauge only to choose directions.

Existence follows from RC118, with a constant rotation fixing the root. Here are details of uniqueness and differentiation. If two small fourth-norm representatives with free divergence zero are related by $g$, compose with a constant left rotation so $\|g-1\|_4\le C\|dg\|_2$. Indeed apply RC118 (3) to $g$ minus its mean and take as reference a value of $g$ with distance to the mean at most its fourth-mean deviation. Rotate the second representative accordingly. In the equality $g_x\exp b_{xy}=\exp b'_{xy} g_y$, expansion with the locally Lipschitz quadratic remainder gives
$$
 \|(g_x-g_y)_e-(b'-b)\|_2
 \le C(\|b\|_4+\|b'\|_4)(\|dg\|_2+\|b'-b\|_2).
$$
The two left terms are orthogonal by the free divergence equation in real quaternion coordinates. Hence $g$ is constant and the root removes this freedom.

For infinitesimal changes of the original links of second norm $a$ in left coordinates, write $\phi=\dot G G^{-1}$. Differentiating the divergence equation gives the divergence of the array
$$
        (\phi_x-\phi_y)_e+E_b\phi+L,\quad
 |(E_b\phi)_e|\le C|b_e|(|\phi_x|+|\phi_y|),\qquad \|L\|_2\le C a
$$
equal to zero by the derivative of the exponential chart. A constant $\phi$ gives zero divergence exactly, since it conjugates the logs. Solve first at mean zero. Testing by $\phi$ and using the free Sobolev bound gives $\|d\phi\|_2+\|\phi\|_4\le C a$ by absorption. This also proves invertibility onto the zero-mean equations by counting dimensions. Subtracting the root value gives
$$
                            \|\phi\|_\infty\le C a .                \tag{2}
$$
The implicit function theorem and uniqueness give smooth gauges with (2) on this open small-curvature set. The proof uses the gauge group on the **whole** cube, including vertices incident to pins.

## 2. Derivatives in the original integral

Keep any specified links fixed, including the boundary of the cube, and the ordinary conditional Wilson measure on the remaining individual links. For deterministic imaginary edge coefficients $u$ on just these free links, $\|u\|_2\le C_0$, define a vector field by
$$
                  \dot U_{xy}=(G_x^{-1} u_{xy}G_x)\,U_{xy}.          \tag{3}
$$
All other links, even on an internal slice, have zero velocity. Denote the derivative of $H_N$ by $S(u)$. For $0<t\le t_0$ with $t_0$ sufficiently small,
$$
 \Pr\{e_N\le\varepsilon_0/2,\ |S(u)|>C(t+1/\sqrt\beta)
               \mid\text{fixed data}\}\le 2 e^{-\beta t^2}.         \tag{4}
$$
Constants may depend on $C_0$. To see this, the Haar divergence costs at most $C\sum_e |u_e|\le C N^2$ by (2) applied to each unit edge derivative. Fixed generators have divergence zero. The derivative of the velocity in left coordinates along the flow has second norm at most $C$ by (2). The plaquette array has first and second derivatives bounded in second norm, by bounded incidence, bounded speed and the product rule. Starting on this event, both flows therefore stay in the chart for the specified time, with $|H_N''|\le C$. For each sign flow for time $t$ in the decreasing direction. The map is injective by uniqueness of the local flow and its log Jacobian is bounded below by $-C N^2t$. The Wilson weight gains at least the inverse of this worst Jacobian times $e^{\beta t^2}$ for a sufficiently large constant in (4). Integrating proves the estimate. The flow uses the product Haar variables of the original integral. It requires no conditional density formula after changing gauges.

Use $F$ for the imaginary part of the face words in frame (1). With all indicated edges strictly inside the cube,
$$
 |\langle F,du\rangle-S(u)|
     \le C\sum_e |u_e|\sum_{\rm near\ e}|b|\sum_{\rm near\ e}|1-U_p| . \tag{5}
$$
The action derivative may be computed holding the frame fixed at the point of differentiation, by gauge invariance. Conjugating prefixes then give (5) as in EP (7). The corresponding cube estimate for $dF$ there is unchanged. Neither estimate differentiates the pins.

## 3. A half-box test with explicit boundary term

Let $N$ be dyadic and a small fixed fraction of $R$ up to a factor two. Work in the event
$$
 e_j\le C[(j/N)^{7/4}+z],\qquad
 z=\sqrt{(x+\log(2R))/\beta},\qquad 1\le x\le\sqrt\beta,\qquad
 e_N\le\varepsilon_0/2 .                                             \tag{6}
$$
Take $\varepsilon_0$ small enough for [EP (6)](endpoint155i.md). Its local proof only needs interior divergence and (1), so
$\|b\|_{4,Q_j}\le C((j/N)^{3/4}+z)$.

Consider two fields $A,B$ in such frames, with constraints allowing **all** variations strictly inside and off the central disk. A separate constant conjugation of either frame is allowed. Put $Z=F_B-F_A$. Let $Y$ be any closed real imaginary-quaternion-valued face array on the full lattice, with $\|Y\|_2\le C_0$ and $d^*Y=0$ off the disk. Let $W=Z-Y$. At each mixed face $p$ touching the disk in a fixed central box, there is a deterministic disk face kernel $K_p$ such that
$$
 \left|W(p)-\sum_{a\ {\rm disk}}K_p(a)W(a)\right|
       \le C\sqrt{x/\beta},\qquad
 |K_p(a)|\le C(1+|a|)^{-3},\quad
 |\nabla K_p(a)|\le C(1+|a|)^{-4}.                                  \tag{7}
$$
Here the radius uses the origin and the constants allow the fixed box. The kernel has support through $N/2$. This assertion requires (6) on both fields and $|S(u)|\le C\sqrt{x/\beta}$ for a fixed finite list of off-disk tests in **each** field. The list is independent of $Y$ and of the fields. By (4) its failure on the small-curvature set costs $C e^{-cx}$ under the respective conditional laws. To allow random constant rotations use all three basis directions before rotating.

For clarity suppose $p$ is on the upper side. Take $W$ there, reset all tangential disk faces to zero, then extend with tangential components odd and mixed components even across the disk as in [HC §2](harmonic155i.md). Call this array $W'$. In the identity of EP §4 test $W'$ against a unit face at $p$. Write $u=d^*(g*w)$ and $v=d(g*w)$ there. The cutoff contributes $O(N^{-2})$ by the second norm. At every disk edge $d^*W'=0$ exactly. At other edges $d^*W'$ uses the corresponding $d^*Z$ in that half, reflected with the form signs if necessary. In particular a vertical edge uses no tangential disk face. Thus the first pairing folds to tests in (5) supported off the plane. They have bounded second norm by the kernel estimate $C(1+|a|)^{-3}$ in four dimensions. On cubes above the disk $dW'$ equals $dZ$ except that a cube incident to a disk face has the extra term from resetting that face, with its incidence sign. Pure disk cubes have zero curl. Reflect the other cubes. The paired extra term defines $K_p$ from at most two adjacent values of $v$ per disk face, with fixed orientation signs. Its tangential difference has the claimed decay by the second Green difference, also in the cutoff region. Use the lower half in exactly the same manner for a lower mixed face.

For both pairings the nonlinear error is bounded on dyadic shells by
$$
      C\sum_{j=1,2,4,\ldots,N}j^{-2}
                  ((j/N)^{3/4}+z)((j/N)^{7/4}+z)
                              \le C\sqrt{x/\beta}.
$$
This is the estimate in EP §4 at fixed radius, using (5) and the cube identity there. The score terms give the remaining error. This proves (7), for any such $Y$ on the same event. In particular the only unpriced data in (7) are the tangential disk values. Replacing them by zero without the displayed boundary term would give an incorrect test.

These arguments use individual free links. A change constrained by retained relative products would require a separate check of the direction and divergence.
