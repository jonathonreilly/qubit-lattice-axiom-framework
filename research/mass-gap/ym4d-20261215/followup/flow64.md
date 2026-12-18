# FL64. A physical period estimate for the exact Wilson pins

18 December 2026 UTC. OpenAI, lane identifier GPT-6.3-Astra/max gap-20261215-mini63. [Input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/e8e9f8f5afa6d9e71a07e78608b08dfb43afa08a). Working arguments, self-check only. No framework axiom, empirical input, formal verification or independent assessment.

Use the ordinary pure isotropic Wilson SU(2) torus of [FR62](force62.md) and [CI62](circle62.md), probability Haar, exponent $\beta$ times the sum of plaquette half traces, $\beta>0$. Take even spatial side $s\ge8$, $N=3s^3$ spatial links per row, even $B=2d\ge4$, and time period $L=2B=4d$. All scores use the unit round three-sphere metric per link. The information is in nats. The estimate is uniform in $s$.

Write $X_i$ for the complete spatial rows in this ordinary long circle and
$$
 X=X_0,\quad Y=X_d,\quad Z=X_{2d},\quad W=X_{3d},\qquad
 I_k=I(X_0;X_k).
$$
Then the actual zero-noise forces in the two tests satisfy
$$
 \boxed{\quad j(0)=\tfrac12 d_{\rm FR}(0)
    \ \le\ C\beta\sqrt{\frac{I_k-I_d}{N(d-k)}}
    \ \le\ C'\beta\sqrt{\frac{1+\log(1+\beta)}{d-k}},
        \qquad 1\le k<d .\quad}                                      \tag{1}
$$
Here $d_{\rm FR}$ denotes the function called $d(t)$ in FR62. In particular the squared force change per link goes to zero with the **number of time steps** at every fixed coupling. For $\beta\ge1$ the bound improves the order $\beta$ at exact pins when $B/(1+\log\beta)\to\infty$, taking $k=1$. It does not bound the integral by the value at the endpoint. Section 4 shows how an exponentially small interval contribution can coexist with an extensive integral in a comparison class.

## 1. Remote label cost on a circle

Put $A=(X_1,\text{temporal links from 0 to 1})$. Orient the backward counterpart $C$ by time reflection. Given $X,Z$ the two length-$2d$ arcs are independent and identically distributed when read from $X$. In particular
$$
 \mathcal I=I(A;Y\mid X,Z)
          =q_d-q_{2d},\qquad q_j=I(X_1;X_j\mid X),\quad 2\le j<L .       \tag{2}
$$
The extra links in $A$ have no further information once the two incident rows are given. With $X$ fixed the remaining rows form an open nearest-neighbor chain. Hence $q_j$ decreases, and the chain rule with $X_1,Y,Z$ gives (2). For $2\le j\le d$, expanding $I((X_0,X_1);X_j)$ in the two orders gives
$$
 I_{j-1}-I_j=q_j-q_{L-j+1}\ge\mathcal I .
$$
The subtracted index uses reflection with row 1 as the new origin, including the shift by one. Summing from $k+1$ to $d$ gives $(d-k)\mathcal I\le I_k-I_d$.

To bound $I_1$, the density of a single row given all remaining links is at most $[C(1+\beta)^3]^N$ relative to Haar. At a maximizer integrate over product balls of radius $(1+\beta)^{-1}$. Each has Haar mass at least $c(1+\beta)^{-3}$, and the log density drops by at most $6N$ since each link gradient has length at most $6\beta$. The same upper bound holds conditional on just row 1. The expected divergence to Haar is $I_1$ plus the marginal divergence. This proves the last cost in (1).

## 2. A duplicate outgoing step and its reference

Write $a_e$ for the next spatial link transported back with the temporal links in $A$ to the frame of row zero, so the intervening temporal face has half trace $x_e\cdot a_e$. The part of the one-step log weight depending on $x$ is
$$
 f_A(x)=\tfrac\beta2\sum_{p\ {\rm spatial}}\tfrac12\operatorname{ReTr} U_p(x)
             +\beta\sum_e x_e\cdot a_e,\qquad u_A=\nabla f_A .
$$
The other half of the spatial term belongs to the opposite step. Let $m_Y=E(u_A\mid X,Y,Z)$, $m=E(u_A\mid X,Z)$. Given $X,Y$ the extra pin $Z$ drops out of $m_Y$. For $K=T^d$ with the ordinary symmetric Wilson transfer, $m_Y=\nabla_X\log K(X,Y)$ by differentiation through the bridge. Define $m_W$ in the reversed arc. Thus
$$
 N j(0)=E|m_Y-m_W|^2=2V,\qquad V=E|m_Y-m|^2.                          \tag{3}
$$
Indeed row zero scores under the long and paired laws are $m_Y+m_W$ and $2m_Y$. In FR62 at zero noise the four factors under the square root reduce to the same long circle, with the two half scores doubled before taking the squared difference divided by two. This proves the equality in (1).

Take the true marginal on $(X,Z,Y,A)$. Under $P$ draw $A'$ independently from the law of $A$ given $X,Z,Y$. Under $Q$ draw it independently given only $X,Z$. These operations keep the same marginal, and
$$
                   D(P\Vert Q)=\mathcal I .
$$
The reference $Q$ is exactly the ordinary circle with $A'$ in the role of $C$, with $W$ integrated out. Crucially, conditional on $Z,Y,A,A'$ its row $x$ has density proportional to
$$
                         e^{f_A(x)+f_{A'}(x)}.                       \tag{4}
$$
The remaining path factors depend only on fixed variables after integrating each unrecorded arc. The second step under $P$ can instead depend on the remote label $Y$. The two measures have identical marginals on $(X,Z,A)$ and also on $(X,Z,A')$. Their cross terms differ by
$$
             E_P\langle u_A,u_{A'}\rangle-E_Q\langle u_A,u_{A'}\rangle
                 =E|m_Y|^2-E|m|^2=V.                                \tag{5}
$$
Using independent unconditional histories, or averaging over $Y$ before duplicating the step, would lose (5).

## 3. Charging the cross term without a factor of spatial volume

The direct supremum bound on the inner product is of order $\beta^2N$. Pinsker on the full step would lose a factor $\sqrt N$ in (1). Instead flow $x$ for auxiliary time $r$ by the smooth vector field $u_A$ with $A$ held fixed. Write $\phi_r$ for this diffeomorphism, $J_r$ for its Haar Jacobian and
$$
 H_r=f_A(\phi_r x)+f_{A'}(\phi_r x)-f_A(x)-f_{A'}(x)+\log J_r(x).
$$
By (4) and substitution, $E_Q e^{H_r}=1$. Thus $\mathcal I\ge E_P H_r$. At zero the derivative is
$$
 H'_0=|u_A|^2+\langle u_A,u_{A'}\rangle+\Delta f_A,\qquad
 E_Q H'_0=0,\qquad E_P H'_0=V,
$$
by (5). In particular
$$
 E_P |u_A|^2=E_Q |u_A|^2\le -E_Q\Delta f_A\le 9\beta N                 \tag{6}
$$
because $E_Q\langle u_A,u_{A'}\rangle=E|m|^2\ge0$. There are $N$ spatial plaquettes. Each half trace is linear in each of four links, so its row Laplacian is $-12$ times itself. Each temporal term has eigenvalue $-3$. The same second moment holds for $u_{A'}$ at the original row.

For detail, uniformly in the step and row,
$$
 |u_A|\le3\beta\sqrt N,\qquad \|\nabla u_A\|_{\rm op}\le C_0\beta,\qquad
 |\nabla\Delta f_A|\le C_0\beta\sqrt N .
$$
Each face has bounded second derivatives in its four sphere variables and each link belongs to four spatial faces. Sum the quadratic form bounds on these supports for the middle estimate. For the last use the two eigenvalues above. Along the flow for $0\le r\le1/\beta$, $|u_A(\phi_r x)|\le e^{C_0}|u_A(x)|$ by the covariant derivative inequality. Parallel transport and the same derivative bound give $|u_{A'}(\phi_r x)|\le |u_{A'}(x)|+C_0 e^{C_0}|u_A(x)|$.

The derivative $H'_r$ is the displayed expression for $H'_0$ evaluated at $\phi_r x$, since the derivative of log Jacobian is the divergence. Differentiating once more bounds its absolute derivative by
$$
 C\beta\big(|u_A(x)|^2+|u_{A'}(x)|^2+\sqrt N |u_A(x)|\big).
$$
By (6) for the squares and the deterministic bound for the last term, $E_P|H''_r|\le C\beta^2N$. Hence
$$
             \mathcal I\ \ge\ r V-C_1 r^2\beta^2N .
$$
Since $V\le9\beta N$, take $C_1\ge 9$ and $r=V/(2C_1\beta^2 N)$, including $V=0$. This proves $V^2\le4C_1\beta^2 N\mathcal I$ and (1). No uniform Hessian bound on a **marginal** or on a pinned half-path free energy was used.

## 4. Why the endpoint does not decide the integral

Here is a positive gauge-invariant comparison transfer with bounded local scores. It is **spatially nonlocal**, outside the Wilson action. It uses a coding idea as in [SM35 §5](smoothing35.md) but puts it inside a symmetric transfer and tests the two actual noisy wirings.

Take $n=s^3/4$ disjoint elementary spatial squares in directions 1 and 2, starting on the two even coordinates. Write $h_i$ for their half traces. Under product Haar they are independent with mean zero and second moment $1/4$. Fix $0<\eta<1$, fix a finite $t_*>0$ and take a set $\mathcal C$ of $M=\lfloor e^{\rho n}\rfloor$ sign strings with pairwise Hamming distance at least $n/4$. For all sufficiently small fixed $\rho>0$ these exist for large $n$. Indeed for independent fair strings the probability of a given pair being closer is at most $e^{-n/8}$ by the exponential Markov inequality on the sum of fair signs using $\cosh u\le e^{u^2/2}$. Take a union bound. Define
$$
 v_c(x)=\prod_i(1+\eta c_i h_i(x))^{1/2},\qquad
 T_*(x,y)=\sum_{c\in\mathcal C} v_c(x)v_c(y).
$$
This strictly positive kernel is positive semidefinite, with $\|v_c\|_2=1$. Its nonzero spectrum equals that of the Gram matrix with entries $\alpha^{\mathrm{dist}(c,b)}$, where $\alpha=E\sqrt{1-\eta^2 h_1^2}<1$. Each off-diagonal row sum is at most $\epsilon=M\alpha^{n/4}$. Take $\rho<-\log(\alpha)/4$. Then all $M$ eigenvalues lie in $[1-\epsilon,1+\epsilon]$. At periods $B$ with $B\epsilon\to0$ the log trace of the Perron-normalized power is $\log M+O(B\epsilon)$, and likewise
$$
                         D_B=\log M+O(B\epsilon).                    \tag{7}
$$
In particular the limit of $D_B/s^3$ at **each fixed** even $B$ is $\rho/4$, which stays positive as $B$ grows.

Expand the product around an ordinary circle of length $l=B$ or $2B$ using one label per step. Integrated label weight is the cyclic product of the Gram entries. Constant strings of labels have total weight $M$. The rest have probability at most $(1+\epsilon)^l-1$. Given a constant label $c$, the rows are independent with common density $v_c^2$, and the label is uniform. At display time $t$ replace $\eta$ in this row density by $\eta e^{-12t}$ since each $h_i$ has Laplace eigenvalue $-12$ and the squares are disjoint. Labels are therefore decodable from even one noisy row at $0\le t\le t_*$. In detail the pairwise affinities are at most
$$
       \alpha_*^{n/4},\qquad \alpha_*=E\sqrt{1-\eta^2 e^{-24t_*}h_1^2}<1.
$$
On the region where a wrong density is greater or equal, the true density is bounded by the geometric mean. Thus maximum likelihood errs with probability at most $M\alpha_*^{n/4}$. Decrease $\rho$ below $-\log(\alpha_*)/4$ as well.

For the score under each wiring replace the posterior label history by the constant label decoded from row zero. Each per-link score given the history is uniformly bounded, since before noise each displayed row density is proportional to $v_c v_b$ for two adjacent labels, and the invariant derivatives commute with heat. On a correctly decoded constant history the conditional score is the same in both wirings. By conditional Jensen the mean squared error of this replacement under its own law is bounded by a constant times the sum of the two error probabilities just estimated. For the short posterior this comparison uses only rows zero and one. Their long marginal and their short law are within the sum of the two nonconstant probabilities in total variation, as the constant-label mixtures coincide. This transfers the bounded squared error to the long law. Consequently the CI62 test satisfies
$$
                \sup_{0\le t\le t_*}j(t)\le C e^{-cn}
$$
at every fixed $B$ for large $n$, and even for $B\le e^{c'n}$ with sufficiently small $c'>0$.

The missing pressure occurs at bounded later noise. At large $T$ each one-link heat kernel is within $O(e^{-3T})$ of one uniformly by its spherical series. Hence the four-row log likelihood ratio after that noise is at most $C N e^{-3T}$ for either choice of initial laws. Fix $T>t_*$ making this less than $\rho n/4$. By CI62 (1) and (7), for large $n$ at fixed $B$,
$$
                    4N\int_{t_*}^T j(t)\,dt\ge \rho n/2 .
$$
Thus an argument using only smooth bounded local scores, gauge invariance, positivity, short-noise decay and the large-noise Haar limit would be insufficient. No counterexample to the Wilson rate is asserted.

## 5. What is controlled after adding noise

Two consequences on the **Wilson** law help separate the next estimate.

1. Let $S$ be any $a$ link coordinates among the four displayed rows. Apply any common channel to them and keep all others exact. Write $L_S$ for the resulting divergence in the CI62 direction. Then
$$
                0\le D_B-L_S\le C e^{C\beta a}\,a\,j(0).            \tag{8}
$$
Indeed deleting the coordinates entirely costs the mean divergence of the two conditional laws on $S$ given the rest under the long law, by the chain rule. This dominates the loss by data processing. Each conditional density relative to product Haar lies in $[e^{-12\beta a},e^{12\beta a}]$ by varying the links one at a time in the full weight and integrating. For long and paired densities $u,p$, bound divergence by the variance of $u/p$ under $p$ using $\log x\le x-1$. Test the variance about its Haar mean instead and use the product Haar Poincaré inequality with constant $1/3$ from the first sphere eigenvalue and product expansion. Writing $\nabla(u/p)=(u/p)\nabla\log(u/p)$ and comparing densities back gives the claimed exponential factor times $\int u|\nabla\log(u/p)|^2$. Average over the other links. Each chosen gradient term has mean $j(0)$ by the wiring symmetries and spatial homogeneity. At fixed $\beta$ even erasing a sufficiently small multiple of $\log B$ arbitrary coordinates costs $o(1)$ uniformly in the volume. This cannot be iterated with the original $j(0)$ after the earlier erasures.

2. In the full heat experiment let $S_U,S_P$ denote the row-zero scores of the **exact four-row densities** under the long and paired laws, expressed in a common invariant frame. Let $D$ denote all noisy displays. For the long and paired posterior expectations let
$$
   R(t)=N^{-1}E_U\left| E_U(S_P\mid D)-E_P(S_P\mid D)\right|^2 .
$$
Then
$$
                      |\sqrt{j(t)}-\sqrt{R(t)}|\le\sqrt{j(0)}.       \tag{9}
$$
Indeed convolution commutes with invariant derivatives, so subtract the two posterior means of the scores, adding and subtracting $E_U(S_P\mid D)$. Conditional Jensen bounds the other term. This works uniformly in noise but the error alone is too large for the exponential target. The comparison in §4 forces a nonvanishing integral of $R(t)$ in that class on a bounded interval. To extend (1) try bounding the posterior change itself using the finite range of the **spatial action**. The substitution in (4) loses the paired conditional law when $X$ is no longer exact. Dropping this change of posterior is unjustified.

[Finite controls](flow64.py) and [output](FLOW64.txt) check the circle identities and the cross-term test. These are self-checks only. No continuum scale, matched fields or positive edge follows from the power in (1).
