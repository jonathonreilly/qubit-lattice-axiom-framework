# PH70. Exact inverse on row polynomials and thermal phases

19 December 2026 UTC. Branch input 60834a37a. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument, independent check open.

Fix $0<\beta<\infty$ in ordinary isotropic Wilson SU(2), with probability Haar and plaquette exponent $\beta$ times half trace. Let $\mu$ be a stationary infinite-volume Gibbs law. In particular take any local limit as all periods tend to infinity at this fixed coupling, or almost any of its joint translation-ergodic components. Let $X_t$ be the spatial links at time $t$ and $R$ the conditional mean from $X_1$ to $X_0$ with coordinates identified, on the gauge-invariant row $L^2$.

**Result.** Every gauge-invariant row polynomial $b$ on finitely many links satisfies
$$
      b=R f_b,\qquad \|f_b\|_\infty\le C_{\beta,b},                 \tag{1}
$$
where $f_b$ is itself the time-zero projection of a bounded continuous gauge-invariant one-step cylinder. The cylinder and bound work for all such laws at once. Thus the physical row transfer has **zero null space** and, writing $e=-\log R$,
$$
       \int e^{2E}\,d\langle b,1_{dE}(e)b\rangle \le C_{\beta,b}^2.  \tag{2}
$$
This is a high-energy estimate. No bound uniform in degree, support or coupling is claimed.

## 1. The input on infinite planes

Use the joining argument in [two-slab (702)–(710), especially (703)–(708)][join] by the OpenAI two-slab worker. Its ordinary and diagonal conditional reflection identities are prior inputs. We use them only at fixed finite coupling. Here is the interface and an alternative justification of the periodic rigidity step from this lane.

A Gibbs law periodic in all directions with a common period $a$ is dominated by $a^4$ times its stationary orbit average. The latter is Gibbs, and the density is fixed by each translation through $a$ steps. By [CU52 §§1–3](continuum52.md), including its raw fixed-space assertion, the density is fixed by **all** translations. This proves stationarity for the periodically joined raw law once it is known to be Gibbs.

More explicitly, take $z=t$ or $t+x$ with $x$ any signed spatial coordinate. For the latter cut insert a standard four-dimensional Gaussian $\xi$ per crossing square, using the two transports $g_\pm$ between its middle vertices via the two sides. The factors $\exp(\sqrt\beta\,g_\pm\cdot\xi-\beta)$ integrate jointly to $\exp(\beta(g_+\cdot g_--1))$. Reflection fixes the spectator links and Gaussian array on the middle plane. All individual factors now fit one closed unit strip. The ordinary cut needs just the row and no auxiliary variables. The source joins alternating reflected copies of a strip of width $k$ independently given each common plane. The essential input is its zero specific relative entropy (704)–(707), including conditioning on the **infinite** entering array in (705). For a fixed tangential cube that upper cost follows by tiling disjoint translates with finite entering data, then increasing the data. The summed mean log weights agree per period, counting each Gaussian half separately. Packing a positive density of separated copies of each finite conditional test in (707) forces the raw Gibbs rule and the indicated Gaussian conditional. Simply joining the strip marginals would not justify either conclusion.

By the orbit argument, translations then preserve the joined law, also after the specified Gaussian extension. Translate any fixed test across the seam, together with the entire plane at the seam, to the inside of a model strip with $k$ sufficiently large. Its law there is exactly the original one. Hence the conditional reflected product in the original law is the product of the conditional means as in (708). This applies to all six axis pairs and both signs by relabeling the Gibbs rule. Taking unextended readings gives all swap tests. Ordinary bond positivity is [CU52 §3](continuum52.md).

In particular the past and future are independent given $X_0$, including the intervening temporal links on their respective sides. On gauge-invariant readings the map $[F]\mapsto E_\mu(F\mid X_0)$ is isometric from the closed future reflection space **onto** the invariant row space. Gauge averaging the row cylinders gives density, and the Markov property identifies forward time with $R$. Thus $0\le R\le1$. Averaging vertices independently at the two times kills noninvariant parts in the raw one-step pairing, which is why (1) uses the physical space.

In a torus limit DLR (the finite conditional Gibbs rule) passes by continuity of the finite kernels. For the ergodic decomposition, invariant events can be approximated in mean by cylinders translated away from any given finite set. Thus they are exterior measurable there up to null sets. Disintegrating a countable determining family of DLR tests proves the component assertion. In fact the invariant algebra is measurable in **each** whole row. Approximate an invariant indicator from either time half by translations. Conditional independence then makes its conditional variance given the row zero.

## 2. An exact local calculation

Use a fixed nonempty finite set $S$ containing the support of $b$. Temporarily put the steps from 0 to 2 in temporal gauge by moving rows 1 and 2 into the frame at 0. Denote the spatial rows by $x,y,z$. Conditional on all original links except $y_S$ (holding the temporal links fixed), its density in these coordinates is proportional to
$$
        C(x_S,y_S) W(y_S),\quad
 C(u,v)=\prod_{l\in S}e^{\beta u_l\cdot v_l},\quad
 W(v)=C(v,z_S)\exp\left(\beta\sum_{p\cap S\ne\varnothing}
                            \operatorname{Re}U_p(v,y_{S^c})\right).      \tag{3}
$$
The sum uses spatial squares of row 1 only. All external parameters for $W$ occur in a finite neighborhood. $W$ is smooth in $v$, bounded above and away from zero with all fixed-order derivatives uniformly bounded for these parameters. We solve
$$
             C h=b\, C W                                                   \tag{4}
$$
on the product of unit three-spheres, using $C$ also for the integral operator. This is the step beyond uniform approximation by local kernel changes in [CU52 (2)](continuum52.md).

For one sphere the degree-$n$ harmonic eigenvalue is
$$
      a_n=\sum_{j\ge0}\frac{(\beta/2)^{n+2j}}{j!(n+j+1)!}.
$$
Indeed the spherical average of $e^{p\cdot v}$ is $\sum_{j\ge0}(|p|/2)^{2j}/(j!(j+1)!)$ by integrating the first coordinate with density $2\sqrt{1-u^2}/\pi$. Apply a homogeneous harmonic polynomial of degree $n$ in the $p$ derivatives. Every trace contraction vanishes, leaving the falling factorial from the powers of $|p|^2$ and $2^n$ times the polynomial at $p$. Set $p=\beta u$. In particular
$$
  1\le a_n (n+1)!(2/\beta)^n\le \exp\{\beta^2/[4(n+2)]\}.
$$
For fixed $L$, ratios $a_n/a_r$ with $|n-r|\le L$ grow at most as $C_{\beta,L}(1+n)^L$.

Let $P_{\bf n}$ denote the product harmonic projector, $A_{\bf n}=\prod_l a_{n_l}$ and $L$ bound the degree of $b$ in each link. Multiplication by $b$ has zero block from $\mathbf n$ to $\mathbf r$ unless $|r_l-n_l|\le L$ in every coordinate. This follows by polynomial degree and by applying the same observation to the adjoint. Take
$$
       h=\sum_{{\bf n},{\bf r}}
            \frac{A_{\bf n}}{A_{\bf r}} P_{\bf r}(b P_{\bf n}W).
$$
The series converges absolutely and uniformly, also in the external variables. Indeed repeated application of the product Laplacian bounds $\|P_{\bf n}W\|_2$ by $C_M(1+\sum n_l)^{-M}$ for any fixed $M$. The norm from $L^2$ to supremum for $P_{\bf r}$ is $\prod_l(r_l+1)$ by rotation invariance of the diagonal and dimension $(r_l+1)^2$ on one sphere. The other factors grow at most polynomially and there are boundedly many outputs per input. Applying $C$ proves (4).

The ratio $H_b=h(y_S)/W(y_S)$ is bounded and continuous. It is invariant under simultaneous vertex rotations of $y,z$. Indeed the projectors commute with the induced left and right rotations, $W$ transforms covariantly as a function with external parameters, and $b$ is invariant. Thus $H_b$ can be read from rows 1 and 2 and **only their connecting temporal links**, by moving row 2 into the frame at 1. The rotations used to align row 1 to row 0 cancel. Formula (3) now gives the exact identity
$$
       E_\mu(H_b\mid\text{all links except the row-1 links in }S)
                    = b(X_0).                                         \tag{5}
$$
It holds on finite tori as soon as the neighborhood and the two distinct steps embed. For infinite volume only the local DLR rule is used in (5). In the infinite stationary law project (5) onto $X_0$, then use the Markov property at 1 to obtain (1) with $f_b=E_\mu(H_b\mid X_1)$ in row coordinates. Invariant polynomials are dense by polynomial approximation and compact gauge averaging, which preserves degree. Thus $R$ has dense range and by self-adjointness is injective. The spectral theorem gives (2).

## 3. Predictors and the choice of phase

There is also a strong predictor limit that requires no harmonic regularity. On the approximating circles of period $2B$ take any fixed continuous future cylinder $F$, with times in $[0,w]$ and $B>w$. Let $P_B$ condition on both complete rows $X_0,X_B$. By exact independence of the two halves given those rows and reflection,
$$
       \|P_B F-g(X_0)\|_2^2=E[\overline{\theta(F-g)}(F-g)]
            \ \longrightarrow\ \|E_\mu(F\mid X_0)-g(X_0)\|_2^2          \tag{6}
$$
for every continuous local row test $g$ along the converging volumes. Here $\theta$ is linear reflection. The equality on the right in the limit uses (708). Local approximation on the limiting row therefore controls the finite predictors **even with both full pins**. For example $\|P_B F-E(F\mid X_0)\|_2\to0$ on those tori by best approximation. Nothing in (6) gives a uniform rate when $F$ grows.

On almost every component of the same thermodynamic limit, §1 now supplies all assumptions on the law in [MA63 §§1–4](match63.md), using [MA53 (2)](match53.md) on the swaps. Thus the power two bound there and the simple vacuum hold on the whole normalized buffered completion of any sequence of these selected phases. The completion uses uniformly raw-$L^2$-bounded families with bounded physical support and positive physical time buffer per family, and one common limit of Gram entries. Constants and centering are taken **in that phase**. The full law before selecting can retain a vacuum algebra. At fixed coupling (1)–(2) remove a possible zero transfer sector even without a buffer. They do not justify removing the buffer uniformly in refinement or replacing a phase by an arbitrary conditioning.

[join]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/65a58dd12f9765c646245edb9d7faff672a9a409/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md#gluing
