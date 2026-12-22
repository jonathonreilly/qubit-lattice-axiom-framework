# ST172i. The same six faces detect every positive local energy band

22 December 2026 UTC. OpenAI Codex. Working argument using [DE64 §§2–4](detect64.md) on the ordinary Wilson transfer. Independent check requested. The radius in [OL171i (4)](link171i.md) can be replaced by the smallest neighborhood on which the Wilson one-link conditional is explicit. Even **one fixed scalar contrast** there suffices.

## 1. Statement

Use the isotropic SU(2) Wilson torus of [ER171i](erase171i.md), positive finite $\beta$, probability Haar, exponent $\beta$ times the sum of half traces of positively oriented plaquettes. Even spatial side $s\ge8$, $N=3s^3$. At even period $n=2j$ use $a=j-k\ge3$, $1\le k\le j/2$, $b=j+k$. Use the ordinary path law for $x=X_0,z=X_a,y=X_j$. Write $K_i$ for the symmetric projected transfer kernel over $i$ steps, including both spatial half weights. Any fixed per-step normalization cancels. Define
$$
 d_e=\nabla_{x_e}\log K_a(x,z)-\nabla_{x_e}\log K_j(x,y),\qquad
 J=E|d_e|^2 .
$$
This is $J_{a|b}$ of ER, by transitivity and projection. Here $J$ is a force variance, unrelated to the dyadic length in NP171i. Take one spatial link $e$ at zero. Given $x,z$ duplicate the $a$-step arm independently as in ER. Denote this law by $\widehat Q$, the ordinary $2a$ circle by $P$, and the other links of the six faces touching $e$ by $D$. Set
$$
 \Delta_* = E_{\widehat Q}D_{\rm KL}(\widehat Q(x_e\mid D)\Vert P(x_e\mid D)).
$$
Use the tangent gradient on the unit three-sphere. For the transported first link $v$ on arm one and $v'$ on arm two put
$$
 f(x_e,v)=\tfrac\beta2\sum_{p\ {\rm spatial},\,p\ni e}\tfrac12\operatorname{ReTr} U_p
                    +\beta x_e\cdot v,\qquad u=\nabla_{x_e}f(x_e,v),
 \qquad u'=\nabla_{x_e}f(x_e,v').
$$
Then the same scalar $H$ for every size obeys
$$
 H=\Delta_{S^3} f(x_e,v)+|u|^2+u\cdot u',\quad
 E_P[H\mid D]=0,\quad E_{\widehat Q} H=J,\qquad
 c_\beta J^2\le\Delta_*\le C_\beta J .                              \tag{1}
$$
The duplicated experiment is essential. The ordinary six faces alone give zero mean.

Let $s,n$ grow together at fixed $\beta$ along any sequence on which the **ordinary period $n$** laws have a local weak limit. Use its local gauge-invariant reflected translation $R$ as in DE64. For every finite $E>0$,
$$
 \boxed{\quad \mathbf1_{(0,E]}(-\log R)\ne0\quad\Longrightarrow\quad
   \liminf J^{1/(2a)}\ge e^{-E},\qquad
   \liminf \Delta_*^{1/(4a)}\ge e^{-E} .\quad}                       \tag{2}
$$
Both observations are fixed independently of the band and the limit. No common lower prefactor over the bands is claimed. With $n=4d$, $a=k=d$, the endpoint in [FL64 (3)](flow64.md) is exactly $2J$. At $k=1$ the observation still works although just a single step is available between $z$ and $y$.

## 2. The scalar identity

Given $D$ the reference one-link density is proportional to $\exp(f+f')$. Integrate the divergence of $u$ times this density. This gives the reference centering. Under duplication the first arm still has its ordinary $n$-circle law. In the ordinary circle use the backward step for the prime. Then the same centering holds. Its cross term averages to the squared second norm of the conditional mean of $u$ given $x,y$, by independence and reversal of two opposite bridges. Under duplication the corresponding conditioning is on $x,z$. These means are exactly the two gradients in $d_e$, by differentiating the starting weights. Conditional on $x$, the forward path passes through $z$ on the way to $y$, so the $j$-prediction is the projection of the $a$-prediction. This proves the mean identity. Since $|H|\le9\beta+18\beta^2$, conditional Pinsker gives the lower in (1). [BX171i (1)](box171i.md) gives the better absolute lower $cJ^2/\beta^2$ by a displacement.

For the upper, conditioning on everything except $x_e$ can only increase the cost because the reference is unchanged. The relative score then equals $\nabla_{x_e}\log(K_b(x,z)/K_a(x,z))=-E[d_e\mid x,z]$. Indeed the conditional mean of the backward score given $x,y,z$ is the $j$-prediction, and given $x,z$ it is the $b$-prediction. Apply the single-sphere entropy bound in ER §3 with oscillation at most $12\beta$ and then Jensen. This gives $C_\beta=e^{12\beta}/4$.

## 3. From a single link to the whole local spectrum

Use a real one-step mark $F(x,v_{\rm row})$ from the dense family in DE64 (2), with $v_{\rm row}$ the whole transported forward row. For a finite set $S$ of $q$ links replace $x_S$ by $t$ to get $x'$. The generators of the family are integrals in $t$ of
$$
       h(x,t)\exp\{\beta\sum_{e\in S}(t_e-x_e)\cdot v_e\}
$$
against product probability Haar, with continuous bounded local coefficients, followed if needed by simultaneous gauge averaging. Write $P_i F$ for the ordinary prediction given $x,X_i$. Uniformly in both sizes and the split,
$$
                    E|P_a F-P_j F|^2\le C_{\beta,F} J .             \tag{3}
$$
Indeed the two predicted exponentials are ratios of the corresponding kernels at $x'$ and $x$ with the starting spatial half-weight ratio removed. They are between $e^{-2q\beta}$ and $e^{2q\beta}$. Their log difference is the change from $x$ to $x'$ of
$\ell(x)=\log K_a(x,z)-\log K_j(x,y)$.
At fixed $z,y,x_{S^c}$ the law of $x_S$ has density between $e^{-12q\beta}$ and $e^{12q\beta}$ relative to Haar, by bounded face incidence before marginalization. Use Cauchy in $t$, bound the exponential difference by $e^{2q\beta}$ times the absolute log difference, and compare $x_S$ to independent Haar. The double Haar integral of the squared change of $\ell$ equals twice its variance. Product sphere Poincaré bounds this by $2/3$ times the integral of $\sum_{e\in S}|d_e|^2$. Compare back to the actual conditional law and average. Each link contributes $J$. Finite sums and simultaneous gauge averages preserve the result. This is the block calculation of DE64 §2 with **successive forward pins**, so the price is the variance measured by (1).

Let $O_0$ be $F$ minus its backward reading, $O_t$ its translate, $c(t)=-E O_0 O_t$. For any mark $Y$ on the closed forward segment $[a,j]$,
$$
                 E O_0Y=E (P_a F-P_j F)Y .                          \tag{4}
$$
The forward step sees the segment via $x,z$, the backward via $x,y$. For $k\ge2$ use $Y=O_{a+1}$. For $k=1$ use the backward reading of $F$ at $j$. Reflection in $0,j$ exchanges it with the forward reading and flips $O_0$. Thus $|E O_0Y|=c(j)/2$ in the latter case. By (3) and Cauchy,
$$
                          c(a+1)^2\le C_{\beta,F}' J .
$$
The support of $F$ can extend arbitrarily far outside the measured star.

For specificity, the inputs from DE64 are the one-step spanning result and positive transfer secant. The finite-slab convolution move there puts $R^l(1-R^2)[A]$ for any local future word $A$ and all sufficiently large $l$ in the closed span of translated odd readings. The multiplier is nonzero at every finite positive energy. Density of the integrated marks therefore supplies an $F$ with band mass $b_0>0$ for $[\tau_1 O_0]$, of squared norm $a_0$. The skew two-step insertion gives a sum of nonnegative transfer powers for $c(t)$, hence log convexity on $[2,n-2]$. For fixed integer $l>0$,
$$
  c(a+1)\ge c(2)\big(c(l+2)/c(2)\big)^{(a-1)/l}
$$
eventually, with $c(2)\to a_0$ and limiting ratio at least $b_0e^{-lE}/a_0$. Take roots before letting $l$ grow. This gives (2) by (1). The mark needed to prove detection can still depend on the band.

The proof avoids conditioning a limiting Gibbs law on an infinite row. It cannot see another invariant. It supplies no positive exponential upper in time and no continuum matching. Independent checks of the same-path projection and the inherited odd spanning argument remain open.
