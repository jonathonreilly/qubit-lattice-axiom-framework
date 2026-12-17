# HS51. A single stationary law for every heat decrement

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead51 and criticstatic51. Same-family exploratory proof. We give a finite-cutoff comparison with the **stationary**, gauge-invariant logarithmic Sobolev problem, allowing components with a defect. Unlike [TN51 (2)](tensor51.md), this does not need a differential inequality on a different tilted measure for each period. The component masses for the charge are still tilted. The calculation in §3 telescopes them along the whole path. The required Wilson bounds remain open.

## 1. True short edge and two independent completions

Use the ordinary isotropic pure Wilson SU(2) theory in four dimensions at positive $\beta$, half trace, probability Haar, spatial cube of even side $n\ge4$, stationary time first. Use [DY50 §1](dyad50.md), [NE49](noise49.md) and [TN51](tensor51.md) for the raw consecutive pair $q$ at the actual Perron normalization, with marginal $\pi$, kernel $P_0$ and $N_0=3n^3$ spatial links. Use the symmetry projection $\Pi$ onto vertex-gauge invariants, optionally also flat-neutral, optionally also zero spatial momentum. Write
$$
           K_s=\Pi P_0^s,\qquad B_s=\operatorname{Tr}K_s,\qquad
           h_s=\log B_s,\qquad s\ge1 .
$$
These positive symmetric kernels preserve probability and $K_s K_t=K_{s+t}$. The unprojected short-edge law is
$q(dx,dx')\propto h_0(x)h_0(x')e^{\beta x\cdot x'}dx\,dx'$ with $h_0$ the positive one-end weight. The notation $h_s$ for the log heat uses positive indices only.

For independent Brownian noise in $4N_0$ real coordinates let
$$
             W_t=\sqrt\beta(X+X')+G_t,\quad
             \rho_t={\rm law}_q(W_t),\quad 0\le\tau<1,\quad d=1-\tau .
$$
Write $T$ for the conditional averaging from functions on $W_\tau$ to functions on $X$, and $Q$ for averaging from $W_1$ to $W_\tau$ by adding a fresh normal of covariance $dI$. Relative to the stated measures their adjoints average in the reverse direction. The unit-variance likelihood cancels the raw crossing term. Given $W_1$ the two ends under $q$ are iid. Consequently for $A=Q^*T^*$, $A v=E_q[v(X)\mid W_1]$ and
$$
                P_0=A^* A=T Q Q^* T^*.                             \tag{1}
$$
In this **path expansion**, the reverse completion of $W_\tau$ is sampled afresh conditional on $W_1$. Using the same $W_\tau$ twice would give $TT^*$, generally different. All kernels intertwine the common symmetry actions, and all invariant-function bounds below concern just the symmetries chosen for $\Pi$.

## 2. Statement

Draw a standard Borel label $D$ conditionally on $W_\tau$, with private randomness. A constant label is allowed. For a.e. label $a$ let $\mu_a$ be the **stationary** law of $W_\tau$ conditioned on it. Suppose for bounded smooth invariant $f$ with bounded derivatives that
$$
       \operatorname{Ent}_{\mu_a}(f^2)
             \le 2A_0 E_{\mu_a}|\nabla f|^2+b_a E_{\mu_a} f^2 ,
       \qquad 0<A_0<\infty,\quad b_a\ge0,                            \tag{2}
$$
where $\operatorname{Ent}_\mu v=E_\mu[v\log(v/E_\mu v)]$, $b_a$ measurable. Use ambient gradients also at $\tau=0$. No invariance of a component is required. A simultaneous representative choice on $W_\tau$ preserves values and gradient lengths of invariant tests. If taking representatives of the pair before adding isotropic noise instead, one may supply the representative label as a randomized label at $W_\tau$ by disintegration. This assertion concerns (2), and does not remove a label's information charge.

Let $s,k\ge1$ be integers and $N=s+k$. Start at $X_0\sim\pi$, follow $k$ raw transfers expanded by (1), retain all intermediate readings, and take an independent $Y\sim\pi$. Denote this reference law by $P$. Tilt it by
$$
      \frac{d\mathcal R}{dP}
             =\frac{K_N(X_0,Y)K_s(X_k,Y)}{B_{2N}} .
$$
Let $i$ range over the $2k$ occurrences of $W_\tau$, keeping the corresponding label $D_i$ drawn as in (2). Set
$$
  b_*=\max_i \{E_{\mathcal R} b_{D_i}+I_{\mathcal R}(D_i;Y)\},
  \qquad r=1+d/A_0,\qquad \theta=\frac{2}{1+r^{2k}} .
$$
Then
$$
         \boxed{\qquad h_{2N}\le\theta h_{2s}+(1-\theta)b_* .\qquad} \tag{3}
$$
In particular at most $M$ labels with common defect $b$ cost at most $b+\log M$, even if some have arbitrarily small stationary mass. More generally one can use $\log\sum_a e^{b_a}$ for discrete labels by the entropy inequality. Neither the count nor the information charge is multiplied by $k$. Each step has its own positive weight below.

## 3. Proof with all charges

**Gaussian step.** In component $a$ let $\mu_t=\mu_a*\gamma_{t-\tau}$ with $\gamma_v$ centered normal of covariance $vI$. Inequality (2) holds there with $A_t=A_0+t-\tau$ and the same defect. Split entropy under the product of the independent inputs. Apply (2) to the root mean square of the translated function over Gaussian noise, which remains invariant, bounding its squared gradient by the averaged squared gradient. The other term uses Gaussian log-Sobolev at variance $t-\tau$ as in TN51 §1. Regularize zeros before taking the root.

For smooth bounded invariant $H>0$ bounded away from zero put $F_t=\gamma_{1-t}*H$ and $p_t=1+A_0(q_0-1)/A_t$, $q_0>1$. The forward and backward heat equations give, with $p=p_t$, $C=E_{\mu_t} F_t^p$,
$$
 \frac{d}{dt}\log\|F_t\|_{p,\mu_t}
 =\frac{p-1}{2C}E_{\mu_t} F_t^{p-2}|\nabla F_t|^2
    +\frac{p'_t}{p^2 C}\operatorname{Ent}_{\mu_t}(F_t^p)
 \ge \frac{p'_t}{p^2}b_a .
$$
Indeed $p'_t=-(p-1)/A_t$. Differentiate on the interior and take endpoint limits by bounded convergence, also when the initial measure is singular. With $q=q_0$, $p=p_1$ we obtain
$$
       \|QH\|_{q,\mu_a}\le e^{b_a(1/p-1/q)}\|H\|_{p,\mu_1},
                  \qquad q-1=r(p-1).                               \tag{4}
$$
Here $p,q$ are exponents, not the raw pair. Use only smooth tests at the $W_1$ end, or approximate bounded invariant tests by smooth invariant ones in finite measure, first averaging the reference over the compact symmetry group. For $Q^*$ we use (4) as a bilinear inequality on the same conditional joint Gaussian edge in reverse, since $p'-1=r(q'-1)$ for conjugates. We never assume that conditioning the unmarked reverse kernel at $W_1$ leaves it unchanged.

**Tilted path.** Index the successive states by $Z_l$ from $X_0$ to $X_k$, writing $\sigma_l$ for their stationary measures. The preceding maximum over $i$ is only over the $W_\tau$ states. Write
$$
  f_l(z,y)=E_P[K_s(X_k,y)\mid Z_l=z],\qquad
  D_l=D_{\rm KL}(\mathcal R_{Z_l,Y}\Vert\sigma_l\pi).
$$
The inequality is trivial for infinite $b_*$. All unmarked likelihood ratios along the path are bounded above and away from zero at each fixed cutoff by compactness and strict positivity of the long arcs. For a consecutive edge $(l,l+1)$ let $D_{l,l+1}$ be the corresponding divergence including $Y$, relative to its reference edge times $\pi$. By the Markov property the change in the transition density is $f_{l+1}/f_l$ under the tilt, so
$$
    D_{l,l+1}= D_l+E_{\mathcal R}\log(f_{l+1}/f_l).                 \tag{5}
$$
By composition, $Y$ and every $X_i$ have the same marginal density $u(x)=K_{2N}(x,x)/B_{2N}$ relative to $\pi$. Let $D_*=\int u\log u\,d\pi$.

Pass exponents forward from $q=2$ at the start. At a $T$ or $T^*$ edge leave the exponent unchanged, $p=q$. At each $Q$ or $Q^*$ edge move to $p$ given by (4). Put $\alpha=1/p-1/q$. At these Gaussian edges,
$$
 D_{l,l+1}\ge D_l/q'+D_{l+1}/p
           -\alpha (E_{\mathcal R} b_{D_i}+D_{D_i,Y}),               \tag{6}
$$
where $D_{D_i,Y}$ is divergence relative to the stationary label law times $\pi$. To verify this, adjoin the randomized label to the edge. Its conditional law given the edge and $Y$ is unchanged, so the divergence is unchanged. Condition on label and $Y$ in both joint laws. If $r_l,r_{l+1}$ are the two *unconditional* densities in $D_l,D_{l+1}$, use the product of $r_l^{1/q'}$ and $r_{l+1}^{1/p}$ as a positive test in the conditional entropy inequality. For fixed $y$ they are invariant in their state variables by the invariant long columns. Inequality (4) in the appropriate direction bounds the reference conditional integral by $e^{\alpha b_a}$ times the two conditional norms. The mean logarithm of each conditional norm is at most $D_{D_i,Y}$ divided by its exponent, since its corresponding power has unconditional reference integral one. Adding back the marginal divergence leaves $1-1/q'-1/p=-\alpha$. This proves (6). No conditional tilt was replaced by the stationary marginal.

By data processing,
$$
      D_{D_i,Y}\le I_{\mathcal R}(D_i;Y)+D_*+D_{W_\tau},
$$
where the final divergence is that of this occurrence's marginal from $\rho_\tau$. Its excess above $D_*$ is paid by the neighboring **unmarked** edge. In detail, for an edge with unchanged exponent $q$ the slack above $D_l/q'+D_{l+1}/q$ is
$$
 (D_{l,l+1}-D_l)/q'+(D_{l,l+1}-D_{l+1})/q .
$$
Both terms are nonnegative. For $T$ entering $W_\tau$, the first difference is at least $(D_{W_\tau}-D_*)_+$. Indeed it is conditional transition divergence given $X,Y$, which by forgetting $Y$ is at least the divergence of the tilted $(X,W_\tau)$ pair minus that of $X$. The pair divergence is at least the marginal divergence at $W_\tau$. This pays the following $Q$ charge since $\alpha\le 1/q'$. For $T^*$ leaving the other $W_\tau$, use the second difference analogously with coefficient $1/p$ for the preceding $Q^*$ edge, again at least its $\alpha$. Each slack is used once.

By (5), (6) telescopes in $E_{\mathcal R}\log f_l-D_l/q$. At the left endpoint $f_0=K_N$, the joint density is $K_N^2/B_{2N}$ and this expression equals $h_{2N}/2$. At the right endpoint $p=1+r^{-2k}$ and $f_{\rm end}=K_s$. We have
$$
 E_{\mathcal R}\log K_s(X_k,Y)
    \le \min\{D_{\rm end}-D_*,\ (D_{\rm end}+h_{2s})/2\}.
$$
For the first use $K_s(x,y)\sqrt{u(x)u(y)}$ as a reference subprobability density against $\pi^2$, by contraction. For the second use $K_s^2/B_{2s}$. Weight the two bounds by $2/p-1$ and $2-2/p$. Subtracting $D_{\rm end}/p$ leaves
$(1-1/p)h_{2s}-(2/p-1)D_*$. The total remaining charge is at most $(1/p-1/2)(b_*+2D_*)$. This cancels $D_*$ exactly, proving (3).

## 4. The second invariant on this same law

Suppose for every $\epsilon>0$ that bounded invariant smooth functions on $\rho_\tau$ obey
$$
       \operatorname{Var} f\le P_\epsilon E|\nabla f|^2+
                                     \epsilon\,\operatorname{osc}(f)^2 .
$$
For any real bounded centered invariant $v$ set $G=QAv$. Then
$$
 \begin{split}
 \|G\|^2&\ge 2\langle v,P_0^2(I+P_0)^{-1}v\rangle,\\
 d\int|\nabla G|^2 d\rho_\tau
   &\le\|Av\|^2-\|G\|^2
    \le\langle v,P_0(I-P_0)(I+P_0)^{-1}v\rangle .
 \end{split}                                                       \tag{7}
$$
Indeed on the **original** pair $E[G(W_\tau)\mid X]=P_0v(X)$ and likewise at $X'$, by exchangeability and the fresh increment to $W_1$. Project $G$ on the sum $u(X)+u(X')$ with $u=(I+P_0)^{-1}P_0 v$, which gives the first line by the two normal equations. For the second apply Bessel on the independent standard Gaussian coordinates in the increment to $W_1$. Their coefficients for $Av$ at fixed $W_\tau$ are $\sqrt d\,\nabla G$. Then use (1). Thus
$$
    \|v\|^2\le(2+P_\epsilon/(2d))\langle v,(I-P_0)v\rangle
                          +\epsilon\,\operatorname{osc}(v)^2 .       \tag{8}
$$
Here $\|v\|^2-\|G\|^2\le2\langle v,(I-P_0)v\rangle$ and $x/(1+x)\le1/2$ on $[0,1]$. A genuine Poincaré constant $P$ with zero oscillation term would give each centered eigenvalue $x\le P/(P+2d)$ directly by (7). This last test is stronger than needed.

Use now $\Pi=P_{\rm spatial}\Pi_0$ with exact zero spatial momentum and flat neutrality. Assume the cutoff, support and matching of [CW51](combo51.md) including its original, unshifted positive [MC35 §4](matching35.md) inputs. Let $m=1/a\to\infty$ dyadic, $L=n/m$, $n/m^2\to\infty$, $j_*/m\sim C_*\log L$ for $j_*$ even, and use the same coupling on every geometry.

* With $A_0/d\le C m$, $b_*=O(\log L)$, apply (3) at $s=1$, $2N=j_*$. Then $\theta\le L^{-C_*/C+o(1)}$. By [NE49 (6)](noise49.md) at polynomial coupling, $h_2\le L^{6+o(1)}$. Thus a feasible $C_*/C>6$ suffices for polynomial $B_{j_*}$. With the same rate, $b_*\le\log 2-\epsilon_0$ for a fixed $\epsilon_0>0$ gives $B_{j_*}\le2-c$ for fixed $c>0$, obviating the separate simplicity test by CW51. The coupling must stay on the matching trajectory. [RH41 (2)](rh41.md) forces at least linear growth of the inverse coupling in $m$ for that unsmoothed MC35 signal. This cannot be assumed for the distinct logarithmic schedule of [the November construction (493)](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f469b373d4e344aa797dc94ad054986e2d90c176/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md#L8085-L8095) at comparable resolution. The finite inequalities (1)–(8) do not require either calibration.
* With polynomial $B_{j_*}$, each fixed $\epsilon>0$ need only have $\liminf P_\epsilon\log L/(d m L^3)=0$ for simplicity on the matched sequence. Indeed an extra invariant gives a real bounded generating prediction with centered spatial average $v_0$ of squared mass tending to a positive constant by CW51 §3. Take $v=P_0^{\lceil mL^2\rceil} v_0$. Its squared norm retains that limit by CW51 (1), and
$$
   \langle v,(I-P_0)v\rangle\lesssim\frac{\log L}{m L^3}
$$
since $(1-e^{-E/m})e^{-2L^2E}\le C\min(1,L^2E)/(mL^2)$. Apply (8) with $\epsilon$ small. This allows an additional factor of order $m\log L$ in the weak variance constant compared with TN51 (6a).
* With [CW51 (2)–(3)](combo51.md) it suffices that $\liminf V_*^{-1}\log^+(P_\epsilon/(d m L))=0$ for each fixed $\epsilon$. For the bounded centered unit witness there apply $P_0^{j_*}$ first. Its squared norm stays near one, and the one-step loss is at most the old $j_*$-step loss divided by $j_*$, since $j_*(1-x)x^{2j_*}\le1-x^{j_*}$. Thus it is $O(e^{-cV_*}/(mL))$. Without smoothing the division by the number of steps is invalid.

Use lower limits on the specified matching sequence. With these heat and simplicity inputs [RR46](rows46.md) gives the full relative loss after every wait on the generated completion, at rate $3/C_*$ for polynomial projected heat. Arbitrarily rescaled disappearing vectors receive no separate guarantee. No construction of the intended continuum fields or proof of the estimates (2) or (8) at the required scales is claimed.

## 5. Costs and controls

The reference path starts with one independent endpoint $Y$. Under a tilted path these variables are correlated. Recovering a conditional average uses fresh completions at fixed conditioning data. A bounded reading to additive tolerance $u$ at fixed confidence takes $O(u^{-2})$ independent outer paths by the variance bound **if** exact draws are available. No efficient sampler is assumed for the tilted experiment, the unknown Perron weights or its conditional laws. For independent replicated paths with componentwise labels, the information and defects add and the gradient constant tensorizes by repeated conditioning. The result uses the common marginals only in the telescoping sum. Repeating one draw cannot manufacture independent labels.

For a Gaussian stationary pair with unit marginal variance and one-step correlation $x=e^{-E/m}$, $\beta=x/(1-x^2)$, the stationary $W_0$ variance is $2x/(1-x)$. This is its Gaussian logarithmic Sobolev and variance constant and saturates the last eigenvalue comparison at $\tau=0$. A fixed physical $E>0$ therefore passes with constant $O_E(m)$, as do its independent products. At $E=2\pi/L$ this particular constant costs order $mL$, and the whole massless Bose gas without the zero oscillator violates polynomial projected heat by opposite-momentum pairs. The latter therefore cannot satisfy the combined hypotheses for (3) at the stated scale. A single massless mode can have polynomial heat. Heat alone cannot exclude a second stationary sector. The independent stationary sign at energy $e^{-L^2}$ from TN51 §4 has a three-valued $W_0$ label with zero conditional gradient cost and bounded charge. For masses bounded below take the centered sign in (8). It forces an exponentially large weak variance constant at small fixed $\epsilon$, even though each component separately is a point. A vanishing-mass sign can fall inside the oscillation term.

A related prior proof is [the hard-route notebook §§328–330](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f469b373d4e344aa797dc94ad054986e2d90c176/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md#L21921-L22045), with the later [rare-event refinement](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f469b373d4e344aa797dc94ad054986e2d90c176/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md#L23111-L23191). It uses an auxiliary sampling chain for coarse links and propagation of disagreements. Here (1) reproduces each actual raw time step and (3) prices the true projected heat at a finite cutoff. This does not transfer the other notebook's hypotheses. The common-label and comparison methods and direct source readings of TN51 are retained. No number-theoretic premise, empirical argument or independent or formal verification.

[Finite checks](static51.py) · [output](STATIC51.txt).
