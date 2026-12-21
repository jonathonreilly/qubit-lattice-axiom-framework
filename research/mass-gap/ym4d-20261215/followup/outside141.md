# VB141. Spectral sums on a Gaussian section of the Wilson transfer

21 December 2026 UTC. Working argument. Independent verification open. A bound on a family of row integrals would suffice for the physical heat test. A pointwise curvature shortcut fails even on typical Wilson sections. The integral estimate remains open.

## 1. One row and an ordered sum of energies

Use ordinary four-dimensional isotropic pure SU(2) Wilson theory, probability Haar on unit quaternions and face cost $\beta(1-\operatorname{Re}U_p)$, $\beta>0$. Let $N$ count spatial links on a finite periodic rectangle of sides at least four. Write $W$ for the spatial half weight and $T(x,y)=W(x)e^{\beta x\cdot y}W(y)$ for the temporal-gauge kernel with constants canceled. Its unit positive Perron vector $\psi$ is invariant under vertex gauge and the eight flat signs by uniqueness. As in [SG34 §1](score34.md), use $\pi=\psi^2dx$, $h=W\psi$ and the stationary pair
$$
 q(dx,dy)\propto h(x)e^{\beta x\cdot y}h(y)\,dx\,dy.
$$
The conditional transition $P$ restricted to gauge invariants implements the physical transfer with all temporal links and its actual Perron divisor. Optionally restrict also to flat invariants for the neutral test. Keep **all** centered levels in the chosen sector, with multiplicities, and order their energies $0<E_1\le E_2\le\cdots$. At fixed cutoff the kernel is smooth, compact and strictly positive. Its quadratic form is strictly positive by the tensor expansion of the exponential and polynomial density. The Perron vector and each eigenvector are smooth.

Let $0<u<1$, $a=\beta/u$, $b=\beta/(1-u)$, $B=a+b$, $\sigma=B^{-1/2}$. Sample $(X,Y)$ from $q$ and an independent standard $4N$-normal $G$. Put
$$
 Z=(1-u)X+uY+\sigma G,\qquad
 H_{a,f}(z)=\int h(x)f(x)e^{a z\cdot x}dx,\qquad H_a=H_{a,1}.
$$
Then $\nu_u=\operatorname{law}(Z)$ has density proportional to $e^{-B|z|^2/2}H_aH_b$. Given $Z$, the endpoints are independent. The prediction $F_f=E[f(X)\mid Z]=H_{a,f}/H_a$ preserves the symmetries above. In particular the flat signs act on $z$ as well. Define $D_u(F)=\int |\nabla F|^2d\nu_u$ using the Euclidean gradient in all $4N$ coordinates.

For each $k$, take the first $k$ centered orthonormal transfer eigenvectors, predict them and orthonormalize the predictions at each $u$ in $L^2(\nu_u)$, obtaining $F_1,\ldots,F_k$. Then
$$
 \boxed{\quad\beta\sum_{j=1}^k E_j
      =\int_0^{1/2} I_k(u)\,du,\qquad I_k(u)=\sum_{j=1}^k D_u(F_j).\quad}       \tag{1}
$$
Indeed the unnormalized prediction Gram $A$ has derivative $A'=-D/\beta$ where $D$ is its gradient Gram. This is [TG47 (1)](tensor47.md) polarized. For a direct proof, convolve $h$ and $hf$ on the embedded spheres with the Euclidean heat kernel of variance $u/\beta$, obtaining $w,v$. Then $v/w=F_f$ and $\nu_u$ is $w$ times the reverse heat convolution of $h$ at variance $(1-u)/\beta$, up to a constant independent of $u$. Apply $\partial_u-\Delta/(2\beta)$ to $|v|^2/w$ to get $-w|\nabla F_f|^2/\beta$ and integrate by parts. Bounded endpoint functions and Gaussian tails suffice on compact interior intervals. At zero the Gram tends to identity by continuity and least squares since $Z\to X$. At $1/2$ it is $\operatorname{diag}(e^{-E_j})$ by conditional iid endpoints. Thus $A$ stays positive and $-\beta(\log\det A)'=\operatorname{Tr}(A^{-1}D)=I_k$. Integrate to get (1). Taking the trace before orthonormalizing would give the sum of $1-e^{-E_j}$ instead.

All predictions obey a restriction absent from an unrestricted Poincaré test. For every link $e$,
$$
 \Delta_e(H_aF)=a^2 H_a F,\qquad
              \operatorname{div}_e(H_a^2\nabla_e F)=0.              \tag{2}
$$
This follows from $|x_e|=1$ and applies also after subtraction of constants. Taking the infimum of the right side of (1) over orthonormal families satisfying (2) gives a lower bound. More specifically one may take the infimum separately at each $u$. For a fixed trial class one can use any measurable lower bounds on these infima.

## 2. Discarding a region uniformly over the trial fields

Call a link bad if $d_e=||z_e|-1|\ge3/4$, and put $Q=\#\{e\text{ bad}\}$. For $0<u\le\eta=1/100$, $B\ge100$, the actual law obeys
$$
        \int Q|F|^2d\nu_u\le 200 B^{-2}D_u(F)+2Ne^{-B/25}\|F\|^2.       \tag{3}
$$
This is a form bound, including for functions concentrated on rare sets.

Condition on both endpoints and all normals except one link. Its mean $s$ is within $2u$ of the sphere. Gaussian integration by parts and Cauchy give
$$
 E|z_e-s|^2|g|^2\le 8B^{-1} E|g|^2+4B^{-2}E|\nabla_e g|^2 .
$$
Take $g=\chi F$ with $\chi$ increasing linearly from zero at $d_e=1/2$ to one at $3/4$ and constant outside. On its support $|z_e-s|\ge2/5$. Thus $E|g|^2\le 50 B^{-2}E|\nabla_e g|^2$. On $d_e\ge1/2$ the probability is at most $4e^{-B/25}$ by the exponential moment of $|G_e|^2/4$. Subtract the conditional mean of $F$ and use Gaussian Poincaré (equivalently expand in orthogonal Hermites) to obtain
$$
 E[1_{d_e\ge1/2}|F|^2]\le 2B^{-1}E|\nabla_e F|^2+8e^{-B/25}E|F|^2.
$$
Use $|\nabla_e\chi|\le4$, then sum. This proves (3) by smooth approximation.

For an integer $R\ge1$ take $\Omega_R=\{Q<R\}$, ignoring its measure-zero boundary. On this open set use the **unnormalized** restriction of $\nu_u$. Take the span of the restrictions of smooth predictions in our sector, centered on this set. Let $\lambda_j(u,R)$ be its increasing variational levels for $D_u$ integrated only over this set, relative to its squared norm there. One may enlarge the class to all smooth solutions of (2) with these symmetries and finite form norm, centered there. For the prediction span one may use a countable dense list of endpoint polynomials averaged over the symmetries. Uniform endpoint approximation gives convergence of predictors and gradients at fixed $u$ by differentiation. Finite Gram matrices on any independent sublist vary measurably, hence so do the infima. For enlarged classes use measurable minorants if needed.

If $\nu_u(\Omega_R)\ge1/2$, for every $L>0$ we have
$$
 \sum_{j\le k}\min(\lambda_j(u,R),L)
 \le (1+400L/(RB^2))I_k(u)+4kLNe^{-B/25}/R .                         \tag{4}
$$
To prove this, restrict and recenter the orthonormal predictions of (1). Their Gram is bounded by identity. Its trace loss is at most twice their summed exterior mass, since each interior mean integral is minus the exterior integral and the exterior has smaller mass. On their span take an orthonormal basis diagonalizing the restricted energy. In this basis the sum of the individual energies has coefficients between zero and one, summing to the retained trace. Filling the lowest levels first, with each truncated at $L$, loses at most $L$ times the trace loss against the first $k$ levels. Zero directions can be omitted with the same loss. The interior energy is at most $I_k(u)$. Apply (3) and $1_{\Omega_R^c}\le Q/R$. No estimate of a derivative across the deleted region is used.

## 3. An explicit sufficient test on the finite crossing

Use the first finite coupling of [AP138 §1](application138.md) with $m\to\infty$, $M/m\to A\in(0,\infty)$, taking $M$ divisible by four. Use [MP112 (2)](match112.md) on its inputs, hence $1.55\log m\le\beta\le C m^6\log^2(2m)$ eventually. Consider either of the following choices.

* For [OC140 (1)](ordinary140.md) take $(2M)^3$, ordinary gauge invariants, $d=1/625$.
* For [EC140 (1)](envelope140.md) take each of the four sorted triples of $M,6M$, neutral invariants, $d=4^{-9}$.

Put
$$
 K=\lceil\exp(M^{32/11}\log^2 M)\rceil,\quad
 x_k=\frac{\log(4/d)+2\log k}{M},\quad
 R_k=\lceil100 x_k/\beta\rceil,\quad L_k=4\beta x_k/\eta.
$$
The following row bound for all $1\le k\le K$ suffices and is **open**:
$$
 \boxed{\quad
 \int_0^\eta\sum_{j\le k}\min(\lambda_j(u,R_k),L_k)\,du
                   \ge \tfrac12 k\eta L_k .\quad}                   \tag{5}
$$
For the slowest mode the set requires every radius in $(1/4,7/4)$. Even at $K$, at most $O(M^{21/11}\log M)$ links may be outside. There is no bounded-probability or overlap requirement on a physical reading.

Indeed $B\ge150\log m$, $Ne^{-B/25}=O(m^{-3})$, so (3) applied to the constant ensures the mass condition. Also $400L_k/(R_k B^2)\le .16$. Integrating (4) and using (1) shows that (5) implies $E_k\ge k^{-1}\sum_{j\le k}E_j\ge x_k$ eventually, uniformly through $K$. Their time-$M$ heat is at most $(d/4)\sum k^{-2}<d/2$. For the remaining tail use [UP132i (2) and §3](uniform132i.md) including its arbitrary spectators. The ordinary log trace $G$ at $M/2$ is at most $C M^{32/11}\log M$. Thus $e^{-ME_k/2}\le e^G/k$ and the tail at $M$ is at most $e^{2G}/K=o(1)$. This step uses the finite-torus estimate before any spatial limit.

On the separate inputs of OC140 or EC140 and AP138 this would give a positive physical edge on the stated buffered completion, with volume first at each coupling. A norm bound on the centered subspace applies to every nonzero normalized survivor after any prior wait. The ordinary test includes charged levels. The projected test does not need a charged gap. No estimate proving (5), total match, identification of the interacting limit or vacuum conclusion on the intended theory is obtained here.

## 4. A signed term and a pointwise obstruction on the actual Wilson law

Write $V=-\log(d\nu_u/dz)$, $L=-\Delta+\nabla V\cdot\nabla$, and let $\Pi$ project in $L^2(\nu_u)$ onto the current orthonormal predictions in (1). Put $J_a=\nabla^2\log H_a=a^2\operatorname{Cov}(X\mid Z)$ and similarly $J_b$ for $Y$. Then
$$
 \nabla^2V=B I-J_a-J_b,\qquad
 \beta I_k'=
 -\sum_j\|(1-\Pi)LF_j\|^2+
 \sum_j\int\nabla F_j^*
 \big[J_a-J_b-(a-b)I\big]\nabla F_j\,d\nu_u.                         \tag{6}
$$
In particular the second term vanishes at the midpoint. For the proof choose fixed linear combinations of input functions making $A=I$ at the point of differentiation. The derivative of $A^{-1}$ contributes $\operatorname{Tr}(D^2)/\beta$. For any fixed input, use $\beta\partial_u F=\Delta F/2+\nabla\log w\cdot\nabla F$ with $w$ from §1. Differentiating the energy and integrating the reverse heat equation by parts yields
$$
 \beta\partial_u D_u(F)=-\int |\nabla^2 F|^2 d\nu_u+
 2\int\nabla F^*(J_a-aI)\nabla F\,d\nu_u .
$$
Indeed the same computation as in §1 applied to each derivative gives the squared Hessian, and commuting a derivative through the drift gives $\nabla^2\log w=J_a-aI$. Integrating by parts twice gives $\|LF\|^2=\int (|\nabla^2F|^2+\nabla F^*\nabla^2V\nabla F)d\nu_u$. Finally $\sum_j\|\Pi LF_j\|^2=\operatorname{Tr}(D^2)$. All derivatives of the ratios at fixed interior time have bounds from bounded endpoint moments. This proves (6).

**Why pointwise convexity fails.** On any one of the growing boxes in §3 fix $0<u\le10^{-6}/\beta$, allowed to depend on $m$. With probability tending to one under $\nu_u$, all links are in $\Omega_1$ and there are at least $cN$ independent directions of strictly negative Hessian of $V$ realized by gradients of centered, gauge and flat invariant predictions at that point. The functions can depend on the point. This defeats a simultaneous pointwise bound even on the restricted class. It does not give a particular slow eigenvector or a negative integrated energy.

First consider any plaquette $p$ with all four radii in $[1-4\sigma,1-\sigma]$. For tangent vectors $v_e\perp z_e$ supported there write $v_e=A_e\widehat z_e$, with $A_e$ imaginary and hats denoting unit normalization. Under the conditional $X$ law, rotate each $X_e$ by left multiplication by $e^{tA_e}$. The log density score $S$ at zero obeys
$$
 E S^2\le [a(1-\sigma)+17\beta]|v|^2 .
$$
Indeed $h$ is proportional to $W^2$ times the convolution of $h$ with $e^{\beta x\cdot y}$ by the Perron equation. The negative second log derivative of $W^2$ costs at most $16\beta |v|^2$ by four entries per face and four spatial faces per link. The convolution costs at most $\beta|v|^2$ since its score variance subtracts. The external tilt gives the first term. Haar integration along rotations identifies the expected negative second derivative with score variance.

For each such link $E(\widehat z_e\cdot X_e)\ge1-3u$ for large $m$. To see this retain the extra row in the convolution. Conditional on it and all other links, $X_e$ has exponential tilt $a z_e$ plus a vector of length at most $5\beta$. The unit direction changes by at most $10u/|z_e|\le12u$, and the magnitude $s$ of the tilt is at least $3a/4$. Its mean length is at least $1-3/(2s)$ since $1-\cos\theta$ has density proportional to $y^{1/2}e^{-sy}(2-y)_+^{1/2}$ on $y\ge0$. The last decreasing factor reduces the gamma mean. Thus the directional loss is at most $72u^2+2u/\beta$.

Integration by parts against $v\cdot X$ now gives $|E[S(v\cdot X)]|\ge(1-3u)|v|^2$, because $v_e\cdot A_e X_e=|v_e|^2\widehat z_e\cdot X_e$. Therefore
$$
 \frac{v^*J_a v}{B|v|^2}\ge
 \frac{(1-u)(1-3u)^2}{1-\sigma+17u}\ge 1+0.9\sigma,                  \tag{7}
$$
using $u/\sigma\le.002$. This gives strict negative curvature. The same argument applies to vectors supported on the union of all such plaquettes. Even on the full interval $0<u\le .01$ a deterministic example is given by four radii $.30$. The direction changes by at most $1/3$ and the conditional mean along the old direction exceeds $.90$ for large $\beta$. The lower ratio becomes $.81(1-u)/(.30+17u)>1.7$.

For the probability assertion, take a fixed family of $c_1N$ disjoint elementary plaquettes by bounded incidence. Given both endpoints, a link whose Gaussian has longitudinal component along $X_e$ in $[-5/2,-2]$ and perpendicular norm at most one has the required radius for small $\sigma$, since $|u(Y_e-X_e)|\le .004\sigma$. These events are independent with a common fixed positive probability. Apply the binomial lower tail to the disjoint plaquettes. Use (3) on the constant to rule out any bad link with probability tending to one.

There is a longer range with fewer guaranteed directions. At every $0<u\le10^{-5}(\log m)/\beta$, with probability tending to one, at least $cN m^{-1/4}$ plaquettes in this family still work. In particular this covers a fixed positive interval if $\beta/\log m$ stays bounded. To see it put $t=u/\sigma$ and require the longitudinal normal to be in $[-34t-3,-34t-2]$ with the same perpendicular constraint. Since $u\le10^{-5}/1.55$, the radii lie between $.9$ and $1-32u-\sigma$ eventually. Indeed before the displacement $u(Y-X)$ the perpendicular correction to the norm is $O(\sigma^2)$ and this displacement has norm at most $2u$. The mean estimate used in (7) holds with $.9$ in place of $1-4\sigma$ as lower radius. In its denominator one can replace $1-\sigma$ by $1-32u-\sigma$, giving a strict lower ratio above one. Each link has probability at least $c\exp(-1156 t^2)$ by $(34t+3)^2/2\le1156t^2+9$. Four links cost at least $c'\exp(-4624t^2)$ with $t^2=\beta u/(1-u)\le 2\cdot10^{-5}\log m$. This is larger than $c'm^{-1/4}$. Apply the independent binomial estimate again. These probability statements hold at each chosen $u$, without a simultaneous coupling in $u$.

**Actual prediction directions.** For completeness, denote the angle of the product of the four normalized $z$ links by $\theta$. Almost surely $0<\theta<\pi$ for every listed plaquette by smooth positive density. At this point $\nabla\theta$ belongs to the span of prediction gradients. Indeed use the input $f_j(x)=\chi_j(x_p)/h(x)$, $j=0,1,\ldots$, with $\chi_j(\theta)=\sin((j+1)\theta)/\sin\theta$. All these inputs are bounded at fixed cutoff and invariant, including under flat signs. Centering changes the prediction by a constant only. Before centering the predictions divided by that of $f_0$ are
$$
        g_j(z)=\chi_j(\theta)\prod_{e\in p} c_j(a|z_e|),\qquad
                 c_j(s)=I_{j+1}(s)/I_1(s).
$$
Here $I_n$ denotes the modified Bessel function. After cancellation of $h$, the four links integrate independently. A central tilt acts by the normalized character average on the $j$th symmetric power. Using the Haar factor $\sin^2\theta$ gives the ratio above by integrating $\sin((j+1)\theta)$ against $\sin\theta\, e^{s\cos\theta}$ by parts. The cosine coefficient $I_n(s)=\sum_{l\ge0}(s/2)^{n+2l}/(l!(n+l)!)$ follows by expanding both exponentials in $e^{\pm i\theta}$. Inversion of reversed links preserves the central average.

Each $\nabla g_j$ is thus in the prediction gradient span. If their angular direction could not be isolated, a linear functional on the coordinate differentials of the four radii and $\theta$ would annihilate all $dg_j$ but take value one on $d\theta$. These are independent differentials since the angle derivative is nonzero and tangential on each link. We would obtain fixed coefficients $d_e'$ with
$$
     \chi_j'(\theta)=\chi_j(\theta)\sum_{e\in p} d_e'\,
                            \partial_{r_e}\log c_j(a r_e).
$$
For $\theta/\pi$ rational use a zero of the character, which is simple. Otherwise division by $j\chi_j$ would force $\cot((j+1)\theta)$ to converge to a finite limit. This is impossible since its phase modulo $\pi$ would converge despite the fixed nonzero increment. On the right $j^{-1}\partial_r\log c_j(a r)\to1/r$ at fixed positive $a,r$ by the displayed series (the mean index $l$ is at most $(ar)^2/[4(j+2)]$). Hence the angular direction exists. Disjoint supports give independence. No upper bound on the degree, size of the coefficients or probability of an input level is asserted.

## 5. The raw Wilson gradient up to a signed response

There is a separate estimate on the actual spatial row, without projecting the gradient onto low degrees. Work on the §3 boxes. Write $\mathcal E(f)=\langle f,(1-P)f\rangle_\pi$ and take real smooth invariant readings. Use the three rotations $D_i$ on each link generated by orthonormal imaginary quaternions acting from the left, on the ambient $z$ or the unit endpoint as appropriate. Write $F_f=E[f(X)\mid Z]$, $G_g=E[g(Y)\mid Z]$ and
$$
 \tau_i=D_i\log H_a,\qquad
 C_{f,g}(u)=\int\sum_i(D_i G_g)\,\nabla\tau_i\cdot\nabla F_f\,d\nu_u .
$$
The response is an ordinary conditional Wilson covariance. In the $X$ posterior retain the extra row $Y'$ in $h$ as in §4. Put $T_i=D_i^X\log[W(X)^2 e^{\beta X\cdot Y'}]$, so $|T_i|\le5\beta$. Invariance of the dot product under simultaneous rotation, followed by Haar integration by parts, gives $\tau_i=E[T_i\mid Z]$. Thus $\nabla\tau_i=a\operatorname{Cov}(X,T_i\mid Z)$ with this extra row included.

Then for $P f=r f$, $\|f\|_\pi=1$,
$$
 \boxed{\quad
 \left|r\|\nabla f\|_\pi^2+
        \frac1\beta\int_0^1(1-2u)C_{f,f}(u)\,du\right|
       \le (8+o(1))\beta(1-r).\quad}                                  \tag{8}
$$
The error is uniform even at arbitrarily small $1-r$. More generally replace the first term by $\langle\nabla f,\nabla Pg\rangle_\pi$, the integrand by $(1-u)C_{f,g}-u C_{g,f}$, and $1-r$ by $\sqrt{\mathcal E(f)\mathcal E(g)}$. In particular taking $f=Pg$ tests the unprojected gradient after a step for arbitrary smooth $g$. This retains the sign of a conditional force term missing from a bound by a worst-case covariance.

To prove it put $K(u)=\int\sum_i(D_iF_f)(D_iG_g)d\nu_u$. Differentiating the forward and backward ratios gives
$$
     \beta K'(u)= C_{f,g}(u)-C_{g,f}(1-u),
       \qquad K(0)=\langle\nabla f,\nabla Pg\rangle_\pi .             \tag{9}
$$
Indeed $D_i$ commutes with $\Delta$ and differentiates a scalar gradient pairing by the product rule, since its flow is orthogonal. Thus its commutator with the forward drift on $F_f$ is $\nabla\tau_i\cdot\nabla F_f$. The reverse drift has the opposite sign and exchanges $u$ with $1-u$. All undifferentiated transport terms cancel because the product pairs a forward heat numerator with a reverse heat numerator after multiplication by $\nu_u$. At the initial end use $D_i F_f=E[D_i f(X)\mid Z]+\operatorname{Cov}(f(X),D_i\log h(X)\mid Z)$, again by rotation. The first term converges in second mean to $D_i f(X)$ by least squares and continuity. The covariance vanishes by the same argument and fixed-cutoff boundedness of $D_i\log h$. The backward prediction and its angular derivatives converge to those of $Pg$ by smoothness. The other end is symmetric. Integrate (9) by parts with weight $1-u$, first away from the endpoints. Each response is integrable. Indeed $D_i G_g$ is bounded by the same rotation formula, and $\tau_i=F_{D_i\log h}$, so its gradient and that of $F_f$ are square integrable over the full interval by §1 with the reverse endpoint included. The left side inside the absolute value in (8) is exactly $\int_0^1 K(u)du$.

For the bound, §1 at the two ends gives
$\int_0^1D_u(F_f)du=\beta\langle f,(1-P^2)f\rangle_\pi$.
On each link $\sum_{i\text{ on }e}|D_i F_f|^2\le |z_e|^2 |\nabla_e F_f|^2$. For $|z_e|\le2$ use the factor 4. Outside, differentiation and $|X_e|=1$ give
$$
 |\nabla_e F_f|^2\le a^2\operatorname{Var}(f(X)\mid Z)
         \le a^2 E[(f(X)-f(Y))^2\mid Z].
$$
The last inequality uses conditional independence even though the two conditional laws generally differ. Given both endpoints, $E[|Z_e|^2 1_{|Z_e|>2}]\le C e^{-.49 B}$ since $|G_e|>\sqrt B$ there and $E[(1+|G_e|)^2e^{.49|G_e|^2}]<\infty$. Multiply the last display by this radius weight **before** integrating. The total exterior cost is at most $C N\beta^2 e^{-1.96\beta}\mathcal E(f)$, since $a\le B$, $B\ge4\beta$ and $B^2 e^{-.49B}$ decreases there for large $\beta$. This is $o(\beta)\mathcal E(f)$ on §3. Apply the same estimate to $G_g$ and use Cauchy on the full interval. This proves (8).

A lower of $c\beta/m$ on the absolute corrected quantity in (8) for each centered unit eigenstate with $r\ge1/2$ would give the physical norm loss on those boxes by spectral calculus, after every previous wait. It would still require a count for the heat. The uncorrected gradient lower is insufficient for this argument. At fixed cutoff (8) prices an arbitrarily rare mode by its own loss without a tail of fixed absolute size.

## 6. A finite time estimate for the signed response

In (8) one can use only a finite history of the bare **spatial** force, with error relative to the actual loss. Write $S_i=D_i\log W^2$ and for a positive integer $l$ put
$$
       t_i^{(l)}=\sum_{j=0}^{l-1}P^j S_i,\qquad
            \tau_i^{(l)}=F_{t_i^{(l)}}.
$$
Here $P$ between insertions is the full temporal-gauge transition **without** vertex averaging of the output. The three components of a force on a link transform by the adjoint at its starting vertex. Replacing $\tau$ by $\tau^{(l)}$ throughout (8) changes its corrected expression by at most
$$
                  m^{-p}\beta(1-r),\qquad
       l\ge C_p(1+\beta)\log m,\quad p>0                            \tag{10}
$$
eventually on the §3 boxes. The bilinear version costs $m^{-p}\beta\sqrt{\mathcal E(f)\mathcal E(g)}$. At logarithmic running this requires only $O_p(\log^2 m)$ steps. The transition and conditional law still use the true Perron state. No finite-history approximation of the stationary **law** is claimed.

Indeed $t_i=D_i\log h$ satisfies $t=S+Pt$ by differentiating the Perron equation using simultaneous rotations. Its norm per link is at most $5\beta$. For any adjoint field $w$ at a vertex, the supremum norm obeys
$$
                 \|P w\|_\infty\le(1-c/(1+\beta))\|w\|_\infty .      \tag{11}
$$
In the integral over the new row $Y$ average also a vertex rotation $q$. Its relative weight at fixed $X,Y$ is an exponential of a linear functional on the unit quaternion of norm $s\le6\beta$ by the six incident links and gauge invariance of $h$. Up to an orthogonal factor the adjoint average is scalar, with scalar $1-\tfrac43 E\sin^2\theta$ at central tilt $s$. Its absolute value is at most $1-c/(1+s)$ since it is at least $-1/3$ and the angular shell $[1,2]/\sqrt{1+s}$ has probability bounded below. For the latter compare the density $\sin^2\theta\,e^{-s(1-\cos\theta)}$ there and its total integral with $(1+s)^{-3/2}$ after integration. The extra rotation average does not change the total integral. Equivariance of $P$ permits iteration, proving (11) and $t-t^{(l)}=P^l t$.

Write $q_i=(P^l t)_i$ and $\epsilon=C\beta e^{-c l/(1+\beta)}$. Then $\|q_i\|_\infty\le\epsilon$ and $q_i$ has chord Lipschitz constant at most $C\beta\sqrt N\epsilon$ by differentiating the last transition and comparing chord and geodesic distances. We bound $\nabla F_{q_i}=a\operatorname{Cov}(X,q_i\mid Z)$. If $u\ge1/20$ the crude bound $a\sqrt N\epsilon$ suffices. For smaller $u$ and all radii at least $1/2$, the conditional one-link tilts used in §4 have magnitude at least $a/4$ and direction within $20\beta/a$ of the radial direction. Hence
$$
 E[|X-\widehat z|^2\mid Z=z]\le C N(a^{-1}+\beta^2/a^2),
 \qquad |\nabla F_{q_i}|\le C(1+\beta)^2 N^{3/2}\epsilon .
$$
The second estimate follows by subtracting $q_i(\widehat z)$ in the covariance and using the Lipschitz bound. Cauchy on the index and the integrated energies used in (8) bound the total error from this region, after the $1/\beta$ factor, by $C(1+\beta)^2 N^2\epsilon\sqrt{\mathcal E(f)\mathcal E(g)}$.

On the remaining event $A$ at $u<1/20$ some radius is below $1/2$, so $\Pr(A\mid X,Y)\le C N e^{-ca}$ by the conditional normals. The last conditional variance argument in §5 gives
$$
        \int 1_A a^2|\nabla F_f|^2d\nu_u
                    \le C a^4 N^2 e^{-ca}\mathcal E(f).
$$
Use the crude response bound there and Cauchy against the integrated angular energy of $G_g$. This fits the same error bound, also upon exchanging $f,g$. Now $N$ and $\beta$ are polynomially bounded on §3, proving (10). Vertex averaging the force separately at every step would instead erase the adjoint propagation.

**Removing the input derivative below the adjoint threshold.** For a centered unit eigenvector with $r\ge1-c/[2(1+\beta)]$, use the same $c$ as in (11), decreased to at most $1/2$. Define
$$
 U_l(f)=\sum_{j=0}^{l-1}r^{-j-1}P^j
        \big[P(ft^{(l)})-(Pf)(Pt^{(l)})\big].
$$
In (8) replace also $\|\nabla f\|_\pi^2$ by $\|U_l(f)\|_\pi^2$ at the same error order (10). Thus only readings and force insertions, with up to $2l$ consecutive steps from a common starting row, are needed for both substitutions. Conditional expectations and the eigenstate are still required. This threshold contains every fixed finite physical energy when $\beta=o(m)$, which has not been proved at the calibration.

To see this, (11) holds in second norm as well. The vertex average gives $|P w|\le(1-c/(1+\beta))P|w|$ pointwise and $\pi$ is stationary. Rotation differentiation gives
$$
             (r-P)D f=P(ft)-(Pf)(Pt).
$$
Every component triple transforms in the same vertex adjoint, so inversion by the geometric series is valid. The right side has norm at most $C\beta\sqrt{N(1-r)}$ by conditional Cauchy and $E\operatorname{Var}(f(Y)\mid X)=1-r^2$. The difference using $t^{(l)}$ has the same upper times $C e^{-c l/(1+\beta)}$. The geometric sum costs $2(1+\beta)/c$ and its omitted tail has a further factor $e^{-c l/(2(1+\beta))}$. Multiplying the resulting gradient error by the sum of the two gradient norms proves the substitution after increasing $C_p$. This relies on the adjoint at the **starting** vertex. It does not invert $r-P$ in the scalar sector.

## 7. Controls, sources and next estimate

The scalar Gaussian stationary transition of variance $v=r/[\beta(1-r^2)]$ and correlation $r=e^{-e}$ has crossing factor $e^{-\beta(x-y)^2/2}$ times endpoint weights. The same bridge has variance $v_u=v[1+u(1-u)(1-r)^2/r]$. The first $k$ nonconstant normalized Hermites predict into the same degrees with gradient sum $k(k+1)/(2v_u)$. Integration gives (1) exactly since $\int_0^{1/2}du/(\beta v_u)=-\log r$. The even sector uses degrees $2,4,\ldots,2k$ and doubles the sum. Thus this comparison distinguishes $e=\mu/m$, $\mu>0$, with excess small at sufficiently large fixed $M/m$, from $e=1/m^2$, whose first even contribution tends to one. A deleted-zero massless scalar at spatial side $2M$ has even energy at most $2\pi/M$. Its contribution exceeds $1/625$. The controls concern the volume identity and the heat. The scalar has no compact-link restriction (2). In every eigenstate the further norm ratio at time $M$ is unchanged by any earlier wait. A separate reversible two-state factor of stationary masses $p,1-p$ and centered level $e^{-1/m^2}$ spoils the heat even if $p\to0$ arbitrarily fast. Such a factor lies outside the Wilson hypotheses.

A control with nonzero angular response uses two independent Gaussian coordinates with different $r_1,r_2$. For $f=X_1/\sqrt{v_1}$ put $F=k_a z_1$, $G=k_b z_1$ and $D=z_1\partial_2-z_2\partial_1$. Then $K=k_a k_b v_{u,2}$ and $C=-K(A_1-A_2)$ where $A_i=\beta(1-r_i)/(r_i+(1-r_i)u)$ is the forward convolution precision. The code compares the derivative of the explicit Gaussian regression with (9), including the reverse precision. This tests the differentiation, without applying the compact-link tail estimate to Gaussian endpoints.

The method adapts the volume contraction step of S. V. Zelik, A. A. Ilyin and A. G. Kostyanko, [Sharp bounds on the attractor dimensions for damped wave equations](https://www.mathnet.ru/php/archive.phtml?jrnid=im&option_lang=eng&paperid=9752&wshow=paper), §2 (2.9) and proof of Theorem 3.1, (3.2)–(3.4). Their compact invariant set, continuous uniform quasi-differential, equation of variations and damped wave trace estimate are not hypotheses here. The transfer uses a changing Hilbert norm. The finite Gram differentiation proves the required formula directly. Compare [KB27](kinetic27.md), [TG47](tensor47.md), [GD119](singular119.md) and [HC140x §§5–6](outside140x.md) for distinct smoothing, force and stochastic tests. The last uses a spacetime law and a different curvature. For the group average in (11), compare Slavo Kratochvila and Philippe de Forcrand, [Observing string breaking with Wilson loops](https://cds.cern.ch/record/620830/files/arXiv%3Ahep-lat_0306011.pdf#page=11), §4.2.1 (24)–(27). They integrate an adjoint temporal link in three dimensions with four staples and obtain the normalized Bessel coefficient. Here there are six incident links. [Martin Lüscher's historical references](https://luscher.web.cern.ch/luscher/talks/Multilevel-References.pdf) credit Giorgio Parisi, Roberto Petronzio and Federico Rapuano for the earlier multihit method. No measured rate enters. Main and open-PR searches for Wilson with log majorization, weighted harmonic, volume contraction, Ky Fan, Gaussian interpolation, angular gradients, adjoint temporal gauge and torque returned no matching proof. [Exact controls](outside141.py) test the finite matrix identities, constants and adverse cases. They do not establish (5).

**Decision.** Test the signed spatial force response in (8) with the truncation (10). For the count retain (6) and the integrated harmonic test (5), starting with $k=1$ on $\Omega_1$ and the same stationary weights. A bound confined to pointwise positive curvature there is excluded by (7). The high-probability obstruction uses point-dependent directions. Its longer interval can shrink at superlogarithmic running. A signed estimate over a fixed positive interval may still succeed. A gapless neutral prediction with an arbitrarily small weight is the strongest remaining alternative. The physical upper and independent review are open.
