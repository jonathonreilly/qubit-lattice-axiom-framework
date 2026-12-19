# NP93. Short heat in the genuine two-period comparison

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument after [OS93](strip93.md) 769813542 and [ER93](rate93.md). Independent verification open.

Use the ordinary isotropic four-dimensional SU(2) Wilson torus with exponent $\beta$ per plaquette half trace, probability Haar, fixed $0<\beta<\infty$, even spatial side $s\ge8$, $N=3s^3$ and period $4d=2B$, $d\ge2$. Use $G_j=\log\operatorname{Tr}R^j$ for the full positive Wilson transfer in norm-one units. Write
$$
 \xi=(G_B+G_{3B}-2G_{2B})/N,\qquad
 \rho(r)=\exp[-(\log\log(e^e+r))^2/(16\log 2048)].
$$
Use $j_{\rm CI}(t)$ in [CI62 (1)](circle62.md), the squared posterior difference per link between the actual doubled circle and the short circle, evaluated at **doubled-circle displays**. All four rows $X,Y,Z,W$ have independent unit-sphere heat of duration $t$. Then, for $0<T\le1$,
$$
 \boxed{\quad
   \int_0^T j_{\rm CI}(t)\,dt
   \le \frac{\xi}{2}+C_\beta\left(
       T d^{-1/2}+\min(T^2,d^{-1/2})+T^2\rho(1/T)\right).\quad}     \tag{1}
$$
In particular
$$
   \limsup_{d\to\infty}\limsup_{s\to\infty}
           \int_0^T j_{\rm CI}(t)\,dt\le C_\beta T^2\rho(1/T).     \tag{2}
$$
This improves the $O_\beta(T^2)$ short-interval upper of [CP75 (2)](period75.md) for the ordinary doubled display. At finite sizes one can take the smaller of the two estimates. A fixed positive $T$ still leaves a positive allowance in (2).

The input to (1) will be the following bound for the force $F$ of $X$ given **one display** $U$ of $X$. Let $D_*$ be any list of exact rows at circle distance at least $b$ from $X$, $2\le b\le d$. For $0<t\le1$,
$$
 \frac1N E|E[F\mid U,D_*]-E[F\mid U]|^2
       \le C_\beta\left(b^{-1/2}+t\rho(1/t)
                              +t\,\mathbf1_{\{d<t^{-4}\}}\right). \tag{3}
$$
Neither predictor starts with the opposite display. The list may include the exact opposite row. All finite bounds are uniform in space.

## 1. Construct the comparison without using the other end

We supply the plane function required by OS93. Use its notation $J=(X,Z)$, $m,\Sigma,z(t)$, single-row norms and $D=D_X$. Use the stages in ER93 §3 with $H=2048$, $x_i=2^{-i^2}$, $h=H^\ell$, $h\le i<13h$. Use only whole stages with $d\ge x_{13h}^{-8}$. From the **unrestricted** joint construction of ER93 retain each hidden predictor $g_i$ at the $X$ end. It uses the strip through depth $x_i^{-4}$ and no $Z$ input since the two end regions are disjoint. Restricting the derivative rows and columns to $X$ only costs a factor at most two in the normalized squares. By ER93 §§2–3,
$$
       \|Dg_i-Dm\|^2\le J_\ell,\qquad
       J_\ell=C_\beta\exp\{-\tfrac12\log(H)\ell(\ell-1)+C_\beta\ell\}.
                                                                    \tag{4}
$$
Indeed the bound for $Dg_i-Dm$ in the proof of ER93 (3) has the same right side as for $a_i^*$ there, and (5)–(6) there bound this right side. Here $J_\ell$ is a deterministic bound, distinct from the pins $J$.

Build $v_i$ by predicting the components of $m$ in a spatial tile from **that tile of $U$ alone**, followed by the heat averaging in [DS93 §2](scales93.md). Each tile uses the side scale $x_i^{-8}$. This has the required individual derivative bounds since its numerator is the heat convolution of the marginal weighted by $a$ and its denominator the heated marginal. Derivatives in prescribed directions commute with heat and before projection are bounded by constants times the full Gibbs density up to any fixed order. For initialization, [BX88 (4)](boxes88.md) gives the crude squared error $C_\beta x_i$ through time $2x_i$, since a tile Perron score is an allowed predictor. Use DS93 (4) with $\tau_i=2^{-i}$.

Let $A_\ell$ be the largest $\|g_i-v_i\|^2+\|Dg_i-Dv_i\|^2$ at the stage. Use the later average on $[12h,13h)$ for OS93 with incidence count $M\le C x_{13h}^{-24}$ and strip depth $k\le x_{13h}^{-4}$. Denote its functions by $g,v$. Then its error obeys
$$
       e=\|g-v\|^2+\|Dg-Dv\|^2+(\Gamma,\Sigma)
                    \le C_\beta(A_\ell/h+2^{-h/2}).               \tag{5}
$$
Indeed DS93 (5)–(6) apply with only $X$ outputs and derivatives. The full divergence with respect to $X$ has score $a+c$, and the arcs are true copies at $J$. Thus double centering and the early average on $[h,2h)$ give the same trace estimate as ER93 §3 on the principal submatrix, including the error $C_\beta 2^{-48h^2}$. No derivative in $Z$ is used. This estimate does not require the new $v_i$ to be close to the earlier two-pin plane functions.

## 2. Pass to the next stage

Let $x=x_j$ at the next stage. We have $d\ge x^{-8}$. Put $E_x=e+M^{30}x^{1/4}$. For $x^2\le t\le2x$ we have $d\ge t^{-4}$ and $k/(dt^2)\le k x^4\le C x^{1/4}$ by the stage separation. Hence OS93 (2), (9) give
$$
  z(t)/(2t)\le\|Dm\|^2+C_\beta E_x,\qquad
  \|E[F\mid U,D_*]-E[F\mid U]\|^2
                   \le C_\beta(b^{-1/2}+t E_x).                 \tag{6}
$$
To localize the first estimate, distribute $p=\lfloor4d/x^{-4}\rfloor$ exact rows as evenly as possible around the circle by rounded-down multiples of $4d/p$. Their minimum separation is $x^{-4}$ or more. Heat all independently. Form the array of these rows by tiles at side scale $x^{-8}$. Let $z_{\rm tile}$ be the squared prediction error for $m$ from the separate displayed tiles of $X$. We obtain
$$
              \int_0^{2x}(z_{\rm tile}(t)-z(t))\,dt
                                    \le C_\beta x^2 E_x.         \tag{7}
$$
In detail, the sum of the spatial total correlations within individual rows equals the total correlation between whole tile columns plus the sum of temporal total correlations within individual columns minus the total correlation between whole rows. This is entropy cancellation as in [IT89 §2](iterate89.md). Under separate heat each term decreases. The drop on the left of this identity is $4Np$ times the integral in (7) since the display scores are twice the predictions of $m$. Its upper bound is the initial correlation between columns plus the drop for whole rows. The former is at most $C_\beta N d x^8$ by deleting the plaquettes crossing tile boundaries and projecting the full law. Divide by $Np$ for a cost $O_\beta(x^4)$. In the latter drop each normalized score gain is bounded by adding the other exact rows in place of their displays. Use the second inequality of (6) with $b=x^{-4}$, and the crude $C_\beta(x^2+t)$ from OS93 for $0\le t<x^2$. Integration gives (7). This calculation shares the spatial cost over single rows with no extra pin in each array entry.

Choose $t_0\in[x,2x]$ with $z_{\rm tile}(t_0)/(2t_0)\le\|Dm\|^2+C_\beta E_x$ using (6)–(7) and nonnegativity of the difference. As before the crude tile upper holds throughout. Apply DS93 (4) with $\tau_j$. The new $v_j$ then has
$$
 \|v_j-m\|^2\le C_\beta x,\qquad
 \|Dv_j-Dm\|^2\le C_\beta(E_x+\tau_j).
$$
For the second statement expand $\|Dv_j-Dv\|^2$ against the older $v$. Replace $(Dv_j,Dv)$ by $(Dm,Dv)$ by a single integration by parts on the **full** clean law at cost $C_\beta M^2\sqrt x$. Use $\|Dm-Dv\|^2\le C_\beta e$ by OS93 (5). The derivative square upper from DS93 (4) then proves the claim, and its second derivative estimate holds for the next comparison.

Combining with (4)–(5),
$$
    A_{\ell+1}\le C_\beta\{H^{-\ell}A_\ell+2^{-H^\ell/2}
                                           +J_{\ell+1}\}.
$$
In particular the estimate (4) holds for $A_\ell$ as well with larger constants. Indeed multiply by $H^{\ell(\ell+1)/2}$, leaving a recurrence with constant multiplier and at most geometrically growing additive terms. As in ER93 this proves the bound at every available whole stage with no dependence on the number of stages.

## 3. The four actual displays

If $d\ge t^{-4}$ use the last stage with $x_{13h}^{-1}\le t^{-1/10000}$. It satisfies the depth requirement $d\ge x_{13h}^{-8}$. Then (5) is at most $C_\beta\rho(1/t)$ by ER93 §4. Also $M^{30}t^{1/4}\le C t^{1/4-720/10000}$ and $k/(dt^2)\le t^{2-4/10000}$. Apply OS93 (9). The crude estimate covers the remaining ranges and proves (3).

Let $\mu_t$ denote the marginal of the **first two displays** on the long circle and $\nu_t$ the law of these two displays on a short circle of length $B$. Write $b_2,b_1$ for the predictions in CI62 and $b_{21}$ for the prediction of $F$ under the long law given just the first two displays. All comparisons now average under the long law. Exactly
$$
      j_{\rm CI}(t)=\|b_2-b_{21}\|^2+\|b_{21}-b_1\|^2 .
$$
The first term is bounded by the left side of (3) with $D_*=(Y,Z,W)$ exact. Drop the second display in the smaller prediction and replace the other displays by their exact inputs in the larger prediction, using conditional projection both times. The second term retains the genuine short posterior. By the two equal row costs in relative heat differentiation,
$$
 2N\int_0^T\|b_{21}-b_1\|^2\,dt
    =D(\mu_0\Vert\nu_0)-D(\mu_T\Vert\nu_T)\le N\xi.
$$
Indeed [CP75 (3)](period75.md) gives $\log\int\mu_0^2/\nu_0=N\xi$ by cancellation of the common kernel square. Use Jensen. Integrate (3) with $b=d$ and use monotonicity of $\rho(1/t)$ in $t$ to get (1). In (2) use $0\le N\xi\le G_B-G_{2B}$ and the spatial-first pressure limits as in CP75. No rate of convergence of those pressures has been assumed.

The gain in (2) is summable over dyadic small durations after division by $T^2$, even with any fixed power of $\log(1/T)$. The comparison does not give a vanishing bound as $d$ grows at any fixed positive duration, nor a bound of this size for the affinity integral of FR62.
