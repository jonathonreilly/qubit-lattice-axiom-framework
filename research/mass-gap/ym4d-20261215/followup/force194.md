# HW194. Exponential force bounds on the whole low gradient band

26 December 2026 UTC. Working estimate on the **ordinary four-dimensional Wilson torus**, isotropic pure SU(2), probability Haar and unit quaternion metric, all periods at least four. The operators below are the weighted gradient operators. The passage from a slow **transfer** to one of their low levels uses [GD119 (6)](singular119.md) and the order of limits in §4. No converse or identification of their eigenstates is assumed.

## 1. A simultaneous weighted estimate

Use $V=\sum_p h_p$, $H=\operatorname{Hess} V$, $\mu\propto e^{-\beta V}$, $\mathscr L=\Delta-\beta\nabla V\cdot\nabla$, $\beta\ge1$. Identify vectors and one-forms by the metric. On these fields use the self-adjoint elliptic operator $\mathcal H$ with quadratic form
$$
 \langle u,\mathcal H u\rangle
  =E_\mu\left[\|\nabla u\|^2+2|u|^2+\beta H(u,u)\right],\qquad
 \mathcal H\nabla F=\nabla(-\mathscr L F).                        \tag{1}
$$
In normal coordinates the commutation of the traced second derivative with the gradient adds Ricci, here $2I$, and differentiating the drift adds $\beta H$, as in [BG193](bochner193.md). Equivalently this is the sum of the two squares of the exterior derivative and its weighted adjoint on one-forms. Indeed for the ordinary form the commutator of covariant derivatives gives Ricci, and the extra adjoint term is contraction by $\beta\nabla V$. Its anticommutator with exterior differentiation acts by covariant differentiation along that field plus $\beta H$. Thus $\mathcal H\ge0$. Compact ellipticity gives smooth finite-dimensional bands $E_\rho=1_{[0,\rho]}(\mathcal H)$. In formulas a vector belongs to a band if it belongs to its range.

Join distinct links in a graph if they share a plaquette. The degree is at most 18, the radius-$r$ ball has size at most $C(1+r)^4$ by lattice coordinates and $\|H\|\le24$ since the mixed blocks have norm at most one and each link has six diagonal terms. For any anchor link $e$ choose $w_{ei}=\exp[-\delta\,\operatorname{dist}(e,i)]$ with $0<\delta\le1$ and a scalar Lipschitz mask $\chi_e$ on configurations. Set $(W_e v)_i=w_{ei}\chi_e v_i$. For a unit $v\in E_\rho$ maximizing $M=\sum_e\|W_ev\|^2$ in that band,
$$
 \sum_e\langle W_e v,\mathcal H W_e v\rangle
 \le (\rho+C\beta\delta^2)M+
       E_\mu\sum_{e,i} w_{ei}^2|\nabla\chi_e|^2 |v_i|^2.             \tag{2}
$$
An empty band needs no estimate. One may sum over any anchors, or take a single mask with all weights one and omit the $\delta$ cost. To prove (2), compare each summand to $\langle W_e^2v,\mathcal H v\rangle$. The connection preserves the link splitting, so the derivative difference is exactly the last term. Symmetrization of the potential gives the additional form
$$
 -\tfrac{\beta}{2}E_\mu\chi_e^2
       \sum_{i,j}(w_{ei}-w_{ej})^2 H_{ij}(v_i,v_j).
$$
For adjacent links the squared difference is at most $C\delta^2 w_{ei}w_{ej}$. The degree bound pays for the sum. Finally $v$ is a top eigenvector of $E_\rho(\sum_e W_e^2)E_\rho$ on its range and $\mathcal H v$ is in that range. Thus the sum of the comparison terms is $M\langle v,\mathcal H v\rangle$. This step permits arbitrary superpositions without multiplying by the band dimension. One can equally restrict to gradients or invariant gradients since their spans are preserved.

## 2. Force with no volume price

Write $j_f=|\nabla_f V|$ as in [IS194 (1)](star194.md). For each anchor prescribe **any** set $I_e$ of $k\ge1$ distinct links, chosen independently of the configuration. With $\delta=1$ there are absolute $c,C>0$ such that
$$
 \boxed{\quad
 E_\mu\sum_{e,i} w_{ei}^2 |v_i|^2
       \exp\left(c\beta\sum_{f\in I_e}j_f^2\right)
 \le C^k\|v\|^2,\qquad v\in E_\beta .
 \quad}                                                         \tag{3}
$$
With one fixed set and no spatial weights the same estimate holds for $E_\mu |v|^2\exp(c\beta\sum_{f\in I}j_f^2)$. For a single center the summed version controls the force **where the gradient is carried**, even when optimizing the gradient before the test.

Indeed for a field $u$ the conditional square (IS194 (3), $a=1/2$) on each selected link, applied to $|u|$ by metric compatibility, gives
$$
 \langle u,\mathcal H u\rangle
 \ge E_\mu\!\left[\left(\tfrac14\beta^2 J_e-(9k+24)\beta\right)|u|^2\right],
 \qquad J_e=\sum_{f\in I_e} j_f^2,                                \tag{4}
$$
where the expectation includes $|u|^2$. The single-link linear term has absolute value at most $9\beta$. These are derivatives in distinct variables, even for overlapping stars. By $\nabla J_e=2H\,1_{I_e}\nabla V$, $|\nabla J_e|^2\le4\cdot24^2J_e$. Take $\chi_e=\exp(c\beta J_e/2)$ in (2) with $c$ sufficiently small, absorbing its derivative cost in (4). We obtain
$$
 E_\mu\sum_{e,i}w_{ei}^2 |v_i|^2 e^{c\beta J_e}
               (\beta J_e-C_0 k)\le0
$$
at the maximizing unit vector. On $\beta J_e\ge2C_0 k$ the parenthesis is at least $C_0 k$. Below that threshold the exponential is bounded by $e^{2c C_0 k}$ and $\sum_e w_{ei}^2\le C$. This proves (3). In particular the integrated gradient fraction at $j_e\ge t$ is $O(e^{-c\beta t^2})$ for one center. If all $k$ prescribed forces exceed $t$ the cost is at most $(C e^{-c\beta t^2})^k$. The estimate also gives $E_\mu\sum_i j_i^2 |v_i|^2\le C\|v\|^2/\beta$.

## 3. Adverse diagonal curvature on many distinct links

Set $A_f=-U_f\cdot S_f$ in IS194 notation. Thus $\Delta_f V=-3 A_f$ and $H_{ff}=-A_f I$. For fixed $0<a<6$ there are constants $k_0,\beta_0,c_a>0$ depending only on $a$ such that, under the same conditions, for $k\ge k_0$, $\beta\ge\beta_0$,
$$
 E_\mu\sum_{e,i} w_{ei}^2 |v_i|^2
          1_{\{A_f\ge a\ \forall f\in I_e\}}
 \le e^{-c_a k\sqrt\beta}\|v\|^2 .                               \tag{5}
$$
The same conclusion holds for one prescribed set without spatial weights. It does not require a nonzero force. An isolated adverse center needs a separate argument.

Choose a smooth $\zeta$ equal to zero below $a/2$ and one above $3a/4$, between zero and one. Use $\chi_e=\prod_{f\in I_e}\zeta(A_f)$. At each point a link enters at most 19 factors and all first derivatives are bounded at fixed $a$. Thus $|\nabla\chi_e|^2\le C_a\sum_{f\in I_e}\prod_{g\ne f}\zeta(A_g)^2$ where the product is over the other selected links. With $u=W_ev$, the same conditional square now at $a_{\rm square}=1$ gives $\int|\nabla_f u|^2\ge3\beta E_\mu A_f |u|^2$. On this support it gains $(3a/2)\beta$ per selected link. This proves via (2) a recursion with a factor $C_a/\beta$ at each deletion once $k$ is large. For the exponential in (5) use the following enhanced mask.

Replace each factor by
$$
 \phi(A)=\zeta(A)\exp\{t\sqrt\beta\,(A-3a/4)_+\}.
$$
Then $|\nabla\chi_e|^2\le C t^2\beta k\chi_e^2+C_a\sum_{f\in I_e}\prod_{g\ne f}\phi(A_g)^2$. The first term is absorbed for sufficiently small fixed $t=t(a)>0$, since the support is unchanged. Let $M_k$ denote the supremum of the weighted squared norm over the sets and unit vectors with at most the given anchors, in a fixed finite geometry. Order each list arbitrarily. Deleting its $j$th member at every anchor gives an admissible family at size $k-1$. Hence for $k>k_1(a)$, after absorbing the terms of size $O(\beta)$,
$$
 M_k\le(C_a/\beta) M_{k-1},\qquad M_{k_1}\le C e^{12t k_1\sqrt\beta}.
$$
On the event in (5), the squared product is at least $\exp(tak\sqrt\beta/2)$. Take $k_0$ large enough to pay the fixed starting loss and increase $\beta_0$ if needed. No product law for the events was used.

## 4. Costs and limits

These estimates also hold on independent copies for the **joint** gradient band with the same threshold and constants. The graph is disconnected across copies, weights zero at infinite distance. The operator norm of the potential Hessian and graph ball bound are unchanged. The labels in each $I_e$ must be distinct. Repeating one force $k$ times destroys the gradient bound on $J_e$ with its stated constant. Selecting one successful set among many costs the number of choices by a union bound. Under conditioning on exterior links only the individual scalar squares were used, with the exact normalization. The spectral-band argument uses the complete measure.

For an explicit physical use, suppose at inverse spacings $m\to\infty$ and spatial sides $s/m\to\infty$ the optimal centered transfer ratio at $b=\lceil mh\rceil$, fixed $h>0$, tends to one on a subsequence. By [SP192 (3)](spectrum192.md) the actual second eigenvalue $r_1$ obeys $m(1-r_1)\to0$. At each fixed $(m,s,\beta)$ first take arbitrarily long ordinary periods as in GD119 (6). On a choice of such periods the invariant scalar gradient gap then satisfies $\rho=o(\beta/m^2)$. For a first invariant eigenfunction $F$ the full scalar equation holds since the generator commutes with gauge averaging. Its gradient divided by its norm lies in the band used here by (1). Thus even that possibility must obey (3)–(5) for its classical witnesses. This argument neither estimates the actual ratio from above nor allows substituting a specified short thermal period.

The controls include fields with $A_f>0$ but $j_f=0$ (central signs), and [HC193 §1](curvature193.md)'s low-force unstable mode with every $A_f<0$ at small angle. A massless scalar with the zero mode removed also has small typical forces. For a Gaussian precision $\beta B$, $0<B\le C I$, the force $Bx$ has covariance $B/\beta$. A linear eigenfunction has constant gradient, so (3) in that comparison follows by Gaussian integration for any $c<1/(2C)$ even as the lowest frequency vanishes. A direct product with a decoupled slow sign leaves every Wilson field estimate for the original factor intact. Consequently local force suppression alone cannot decide a spectral edge or eliminate a static sector. No interacting match is obtained here.

[Finite diagnostics](force194.py) check the simultaneous maximization, overlap and a gapless control. No independent or formal check.
