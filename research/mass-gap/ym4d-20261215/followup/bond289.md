# BD289. Wilson heat and the slowest level from a compact bond with periodic endpoints

30 December 2026 UTC. Working proof on [CR58 §1](critic58.md), [GD119 §3](singular119.md)'s ordinary geometry. [Finite controls](bond289.py). No independent check or continuum input.

## 1. The bound

Take pure isotropic four-dimensional Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{Tr} U_p/2)$, $\beta>0$, integer periodic spatial side $s\ge4$ and stationary time first. Use the true Perron divisor, both spatial halves, integrated time links, gauge invariants, and denote the positive excited transfer ratios in decreasing order by $\rho_i$. Put $Z_j=1+\sum_i\rho_i^j$.

Carry the second of two consecutive rows into the frame of the first by the time links and write the resulting stationary pair as $(X,Y)$. Let $L_B$ have form $E(|\nabla_X u|^2+|\nabla_Y u|^2)$ on this law, in the unit round metrics, restricted to simultaneous vertex-gauge invariants. Write $W(\tau)=\operatorname{Tr}e^{-\tau L_B}$ including the constant and $\Lambda_1$ for its first positive level. Then for every integer $j\ge 1$ and $0<c\le2$ put
$$
 d_c(t)=1-(2-c)t(1-t),\qquad a_c=\int_0^{1/2} d_c(t)^{-1}dt,
 \qquad n=12s^3 .
$$
One has
$$
 \boxed{\quad -\log\rho_1\ge a_c\min(\Lambda_1/\beta,c),\qquad
 \log Z_j\le\log W(a_c j/\beta)-n\log(1-e^{-c a_c j}).\quad}        \tag{1}
$$
In particular $a_2=1/2$ and $a_{0+}=\pi/4$. The first inequality alone has a stronger small-loss version by the midpoint projection in GD119. Here the heat pays no polynomial eigenvalue tail from summing a rational bound.

## 2. The entire ordered list

Write $S$ for the spatial action including $\beta$, $\Omega$ for the positive unit Perron function and $b(dx)=e^{-S(x)/2}\Omega(x)\,dx$ on the row product of spheres in $\mathbb R^n$. The stationary pair has law proportional to
$$
              b(dx)b(dy)\exp[-\beta|x-y|^2/2].
$$
This is the gauge change of CR58. Its conditional operator on invariant functions is the physical Perron transform. For $0<t<1$ let $G_t$ be ambient Gaussian convolution of covariance $(t/\beta)I$, $g_t=G_t b$ and
$$
 z_t=(1-t)X+tY+\sqrt{t(1-t)/\beta}\,N,\qquad N\sim N(0,I)
$$
independent of the pair. Completing the square gives density $p_t\propto g_t g_{1-t}$ with normalizer independent of $t$. The endpoints are independent conditional on $z_t$, with identical conditional laws at $t=1/2$.

Use any first $k$ orthonormal real centered invariant eigenfunctions $f_i$ of the stationary transfer. They are smooth by the finite positive kernel and nonzero eigenvalues. Their predictions $h_i(t,z)=E[f_i(X)\mid z_t=z]=G_t(f_i b)(z)/g_t(z)$ are centered and gauge invariant. For their Gram $H_{il}=\int h_i h_l p_t$ one has
$$
 H(0+)=I,\qquad H(1/2)=\operatorname{diag}(\rho_i),\qquad
 H'_{il}(t)=-\beta^{-1}\int\nabla h_i\cdot\nabla h_l\,p_t.           \tag{2}
$$
For the first endpoint extend each $f_i$ boundedly and continuously off the compact row, then use the prediction error against its value at $z_t\to X$. For the second use conditional independence. For the derivative use $\partial_t h=(\Delta h+2\nabla\log g_t\cdot\nabla h)/(2\beta)$. Thus $\partial_t(g_t h_i h_l)=\Delta(g_t h_i h_l)/(2\beta)-g_t\nabla h_i\cdot\nabla h_l/\beta$. The opposite heat equation on $g_{1-t}$ cancels the Laplacian by parts. On closed interior intervals derivatives of the predictions have at most polynomial growth by the compact posterior support. All boundary integrals vanish by the Gaussian tails.

Let $\lambda_i(t)$ be the increasing centered levels of $\int |\nabla u|^2 p_t$ on gauge invariants. The spectrum is discrete. Indeed conjugation by $\sqrt{p_t}$ adds to $-\Delta$ the potential $|\nabla\log p_t|^2/4+\Delta\log p_t/2$, bounded below by a positive quadratic minus a constant by compact support of the two sources. The coefficient bounds are locally uniform in $t$. Levels are measurable by min-max on a countable smooth compactly supported core after gauge averaging and centering.

Since $H(t)\succeq H(1/2)>0$, multiplying the predictions by $H(t)^{-1/2}$ orthonormalizes them. Their summed gradient cost is $-\beta(\log\det H)'$. Expanding the orthonormal family in the gradient eigenbasis gives occupation weights in $[0,1]$ summing to $k$. Consequently
$$
       \sum_{i\le k}-\log\rho_i\ \ge\
          \beta^{-1}\int_0^{1/2}\sum_{i\le k}\lambda_i(t)\,dt.      \tag{3}
$$
This is a statement about partial sums. No ordering of individual excited levels beyond the first is required.

## 3. One fixed compact law

On the independent product of the pair and $N$ use the pair form plus $c\beta$ times the usual Gaussian gradient form, with **joint** gauge invariance. Let $\mu_i$ denote the increasing centered levels. Pulling a function back by $z_t$ is an isometry. Orthogonal projection to the spherical tangents can only decrease its derivative costs, so the product cost is at most
$$
   [(1-t)^2+t^2+c t(1-t)]\int |\nabla u|^2p_t .
$$
Min-max gives $\lambda_i(t)\ge\mu_i/d_c(t)$. Thus $x_i=-\log\rho_i$, $y_i=a_c\mu_i/\beta$ satisfy $\sum_{i\le k}x_i\ge\sum_{i\le k}y_i$ for every $k$. For each $v\ge0$, $\sum_i(v-x_i)_+=\max_{k\ge0}(kv-\sum_{i\le k}x_i)$ and the corresponding inequality is now reversed. Integrate against $j^2 e^{-jv}dv$ to bound $Z_j$ by the joint product heat at $\tau=a_c j/\beta$.

The Gaussian constants give only invariant pair levels and every other Gaussian level costs at least $c\beta$. For the trace let $U_g$ be the action of a vertex gauge on each factor. Projection onto joint invariants gives the integral of
$$
   \operatorname{Tr}(e^{-\tau L_B^{\rm all}}U_g)\,
   \operatorname{Tr}(e^{-c\beta\tau L_{\rm Gauss}}U_g)
$$
over probability Haar. The first trace is nonnegative pointwise by integrating the nonnegative compact elliptic heat kernel at $(x,gx)$ for pair configurations $x$. Its integral is $W(\tau)$. The second trace is at most the unrestricted Gaussian heat $(1-e^{-c\beta\tau})^{-n}$ by unitarity and the Hermite basis. This proves (1) including all sectors of the original physical transfer.

## 4. Replacing the stationary endpoints by one ordinary periodic marginal

For fixed $j\ge2$ let $R$ act in row Haar, with unit top. Include $\rho_0=1$ and choose real Haar orthonormal eigenfunctions $\phi_i$ at the positive levels. Use any nonincreasing probability weights $w_i$ with $w_0>0$ for which
$$
             h(x)^2=\sum_{i\ge0}w_i\phi_i(x)^2
$$
has a smooth representative. The two uses below have this property and finite energy and entropy. The vacuum term bounds $h$ away from zero at fixed cutoff. Change the two endpoint factors in the pair to $h$ in place of $\Omega$. Write $W_h$ for the same invariant compact gradient heat on this pair, $\mu_i^h$ for the corresponding joint product levels **including zero**, and $B=\langle h,Rh\rangle\le1$. Then
$$
      \boxed{\quad \sum_{i\ge0}w_i(-\log\rho_i)\ge
            -\log B+\frac{a_c}{\beta}\sum_{i\ge0}w_i\mu_i^h .\quad}       \tag{4}
$$

Indeed use $b(dx)=e^{-S(x)/2}h(x)\,dx$ and predictions of $\phi_i/h$ in (2). Multiply the Gram and the gradient integral by the common pair mass $B$. The initial and midpoint matrices on $0\le i,l<k$ are
$$
       H^0_{il}=\int \phi_i\phi_l\,\frac{Rh}{h}\,dx,\qquad
       H^{1/2}_{il}=\rho_i\,1_{i=l}.
$$
The first follows by the marginal, the second by cancellation of both $h$ factors in the cross term. The temporal gauge transfer equals $R$ on the invariant functions used here. Now take all levels starting at zero in min-max since the predictions need not be centered. The constant mass does not affect the Rayleigh quotients. Integration gives
$$
 \sum_{i<k}\left[-\log\rho_i+\log H^0_{ii}\right]
 \ge \sum_{i<k}-\log\rho_i+\log\det H^0
 \ge (a_c/\beta)\sum_{i<k}\mu_i^h .
$$
The first inequality is Hadamard on this positive Gram. Weight these partial sums by successive differences of $w$, first truncating after any finite index and setting the next weight to zero. At fixed cutoff $Rh/h$ is bounded, and the nonnegative energy sums pass to the limit by monotone convergence. Since the positive continuous $Rh/h$ is also bounded below at fixed cutoff, the averaged log correction converges. By Jensen it is at most $\log\sum_i w_i H^0_{ii}=\log\int h^2(Rh/h)\,dx=\log B$. This proves (4).

For $w_i=\rho_i^j/Z_j$ one has $h(x)^2=R^j(x,x)/Z_j$ by kernel composition. This is the row marginal density on the ordinary period-$j$ circle. Smoothness follows by differentiating the finite kernel. Finite energy and entropy follow from $r^j|\log r|\le C r$ on $0<r\le1$ and trace class. With $S(w)=-\sum w_i\log w_i$, subtract $j$ times (4) from $S(w)$ and use the entropy upper against the Gibbs weights of the joint product levels. The trace comparison of §3 gives
$$
 \boxed{\quad
   \log Z_j-j\log B\le \log W_h(a_c j/\beta)-n\log(1-e^{-c a_c j}).
 \quad}                                                            \tag{5}
$$
Thus the sufficient compact test for GA30.5 can use **one actual periodic marginal** at the tested period. In fact the entire left side is $\log\operatorname{Tr}T^j-j\log\langle h,T h\rangle$. The Perron factor cancels. Normalizing $h$ is immaterial to $W_h$. The compact law joins the two square-root marginal factors with one Wilson crossing and both spatial half actions. This pair is generally different from the two-row marginal on that circle.

For $w_0=w_1=1/2$, $w_i=0$ for $i>1$, (4) yields
$$
     -\log\rho_1\ge -2\log B+a_c\min(\Lambda_1^h/\beta,c),
$$
where $\Lambda_1^h$ is the first invariant pair gradient level. This second choice uses an excited eigenfunction. It does not remove the spectral input to the interval test.


## 5. Dividing by the surviving excited weight

There is a positive periodic alternative even for the slowest ratio, without using an exterior determinant to form the endpoint. Take integers $M\ge1$, $p\ge2$, $j=pM$. Use **only** the ordinary row marginal at $j$ for $h^2$. Put $r=\rho_1^M$ and $J=Z_j-1$. If $J=0$ there is nothing to bound. Otherwise (4) gives
$$
 \boxed{\qquad
 -\log r\ \ge\ \frac{p-1}p\,M a_c\min(\Lambda_1^h/\beta,c)
                     -\frac{\log Z_M}{p} .\qquad}                    \tag{6}
$$
Indeed the joint gradient spectrum has only one zero. All positive levels are at least $\min(\Lambda_1^h,c\beta)$. Drop $-\log B$ and divide both sides of (4) by $J/Z_j$. Its left side becomes the mean of $-\log\rho_i$ for the excited probabilities $\rho_i^j/J$. Jensen bounds that mean times $(p-1)M$ by
$$
 \log\frac{Z_M-1}{J}\le \log Z_M-p\log r .
$$
This proves (6) even when $J/Z_j$ is arbitrarily small. Replacing it by a fixed lower bound would lose precisely such cases.

For an explicit prescription, the raw one-step kernel lies between $e^{-12\beta s^3}$ and one by face count. Thus $\log Z_M\le\log Z_1\le12\beta s^3$ by the constant Rayleigh test and the diagonal trace. Choose $p=\lceil m(1+12\beta s^3)\rceil+2$ separately at each size. The last cost is at most $1/m$. The long period is a cost of preparing the test, not the interval over which loss is claimed. With $c=1$, $M/m\to A_0>0$, a uniform $\Lambda_1^h\ge\kappa\beta/m$, $\kappa>0$, on **every integer** $s\ge2M$ for all sufficiently large $m$ would give $\|R_s^{w+M}v\|\le e^{-d}\|R_s^wv\|$ for all waits and every ordinary $v\perp\Omega_s$, with any fixed $0<d<A_0 a_1\kappa$. By spectral powers and the same total matching hypotheses and order as [JS289 §1](joint289.md) this implies a simple vacuum and positive physical edge on that completion. The static estimate and the match are open. The positive periodic input replaces the squared-minor law in [AH286 §1](signal286.md) for this sufficient estimate. No relative accuracy in evaluating the tiny $J$ is needed to state or prepare that input.

## 6. Discrimination

At $j\sim A m\log L$ of GA30, $m$ inverse mesh, $L=s/m\to\infty$ and polynomial sides, choose $c=j^{-1/2}$. Then the last cost in (1) is $o(1)$ and $a_c\to\pi/4$. For instance at any fixed $a<\pi/4$, $a>0$, a bound $\log W(aj/\beta)\le L^{\delta+o(1)}$, $\delta<1$, suffices for [GA30.5](activation30.md). Separately, $\Lambda_1\ge C\beta/m$ on **every** $s\ge2M$, $M/m\to A_0>0$, would give a strict loss at $M$ for every centered unit after any wait with nonzero survivor. These are different inputs. The classical bond contains its actual Perron endpoints.

* For a Gaussian control of correlation $q=e^{-E/m}$, stationary variance $q/[\beta(1-q^2)]$, the joint density has cross term $\beta xy$. The interpolated variance is $v_t=[q+t(1-t)(1-q)^2]/[\beta(1-q^2)]$. Factoring the numerator as $(q+(1-q)t)(1-(1-q)t)$ gives $\int_0^{1/2}dt/(\beta v_t)=-\log q$. Hermite levels $i/v_t$ saturate (3) individually in one dimension. The compact-pair analogue has two frequencies $\beta(q^{-1}\pm1)$ by diagonalizing the precision.
* Take independent such species on a three-dimensional grid $|k|_\infty\le mL$ with $E_k=\sqrt{h^2+4\pi^2|k|^2/L^2}$. For $h>0$, at $\tau=aj/\beta$, $\log W(\tau)=O_h(L^{3-aAh+o(1)})+O((mL)^3 e^{-aj})$. Indeed $q^{-1}-1\ge E_k/m$ and reserving one unit of the exponent sums $e^{-E_k}$ at cost $O(L^3)$. Thus $aAh>2$ passes. For $h=0$ omit zero. The order $(L/\log L)^3$ modes through $|k|\le L/\log L$ give bounded exponents, violating the heat input. The first level collapses too. Appending one species of $q=e^{-1/m^2}$ to a gapped family defeats the interval lower but adds at most $O(\log m)$ to log heat, harmless for $L$ a fixed positive power of $m$.
* The periodic variant is explicit too. The one-species period-$j$ marginal has variance $v(1+q^j)/(1-q^j)$, $v=q/[\beta(1-q^2)]$, by periodizing the covariance $v q^{|k|}$ (its tridiagonal inverse has diagonal $(1+q^2)\beta/q$ and neighbor coefficient $-\beta$, adding both neighbors at $j=2$). Changing both square-root endpoints therefore changes the pair diagonal precision from $\beta/q$ to $\beta(q^{-1}+q^{j+1})/(1+q^j)$, keeping the off-diagonal $-\beta$. The smaller frequency is
$$
        \beta(q^{-1}-1)\frac{1-q^{j+1}}{1+q^j}.
$$
It is no larger than the stationary one. Thus the massless and hidden slow obstructions persist for (5) and (6). For a fixed mass $h>0$ and $j/m\to\infty$ the last factor is $1-o(1)$ uniformly, and the larger frequency is at least $2\beta$. This preserves the gapped pass with strict slack. These are Gaussian controls only.
* Compare Bo’az Klartag and Eli Putterman, [§2, (13)–(15), proof of Proposition 2.3 and Theorem 2.4](https://arxiv.org/pdf/2107.09496#page=5). Their proof differentiates a quotient of heat solutions and integrates by parts for a single forward density. Log concavity controls the Hessian in their Rayleigh monotonicity argument. Here the base measure is supported on a product of spheres, there is a second backward factor and no such monotonicity is used. Main and open PR searches for Wilson logarithmic majorization, Wilson Brownian bridge Poincare and Yang Mills exterior Ky Fan returned no matches.

**Decision.** Seek the first invariant gradient level on the compact pair with the single long periodic marginal of (6). In parallel use (5) with the shorter period where control of multiplicities is needed. No uniform classical estimate, total nontrivial interacting match, unselected vacuum uniqueness or physical edge is proved.
