# CB290. Reflecting two predictions on the same Wilson bond

30 December 2026 UTC. Working derivation on [BD289 §§1–4](bond289.md). [Finite controls](compact290.py). Same lineage, no measurement or independent check.

## 1. A heat with unit limiting coefficient on the low modes

Use the ordinary isotropic Wilson SU(2) model and conventions of BD289, with probability Haar, $\beta>0$, spatial side $s\ge4$, integrated temporal links, both spatial halves and the true Perron divisor. Take the ordinary period-$j$ row density $h^2=R^j(x,x)/Z_j$ for integer $j\ge2$, or take $h=\Omega$. Write $B=\langle h,Rh\rangle\le1$, $n=12s^3$, and let $\Lambda_i$ be the increasing levels, **including zero**, of the compact pair gradient form with the two square-root endpoints $h$ and joint vertex gauge invariance. Put
$$
 \alpha=\pi/4,\quad 0<b<\alpha,\quad K=\frac{\alpha}{2(\alpha-b)},\quad
 \Phi(y)=b y+(1-b)\frac{y}{1+Ky},\qquad d=1+c/2,\quad c>0 .
$$
Then for $j\ge K/b^2$,
$$
 \boxed{\quad
  Z_j/B^j\ \le\
  (1-e^{-bcj/d})^{-2n}\sum_{i\ge0}
      \exp[-j\Phi(\Lambda_i/(\beta d))].
 \quad}                                                            \tag{1}
$$
In particular $\Phi(y)/y$ goes from one to $b$. At side $2M$ take $j=M$ even and $c=M^{-1/2}$. The prefactor tends to one. One can even use $b=\alpha(1-M^{-1/2})$, so $K=\sqrt M/2$. Then the coefficient on $\Lambda_i/\beta=O(1/M)$ tends to one and the coefficient on **every** level is at least $\pi/4-o(1)$. For any fixed $0<a<\pi/4$ the compact sum is eventually bounded by $W_h(aM/\beta)$. A strict limsup of the sum below $10/9$ suffices for [OR263 (1)](orbit263.md), hence the full relative contraction after every wait on every larger cube. On the [UV235](outside235.md) running with $M/m\to A>0$, [JS289 §1](joint289.md)'s hypotheses and order would then give a simple vacuum and positive edge on that total match.

### A larger budget on one ordinary compact heat

No new spectral function needs to be evaluated. For any fixed $0<a<\pi/4$, or even $a_M=\pi/4-M^{-1/4}$ eventually, write $a_*$ for the limiting coefficient and set $a_M=a$ in the fixed case. Then
$$
 \limsup_M [W_h(a_M M/\beta)-1]\le D<9^{-a_*}
 \quad\Longrightarrow\quad \limsup_M (Z_M-1)\le D^{1/a_*}<1/9 .
                                                                    \tag{1a}
$$
In particular **$W_h\le7/6$ in limsup suffices** throughout this range, since $\pi/4<4/5$ and $9^4<6^5$. Use the varying $b,c$ just specified. For $\lambda=\Lambda_i/\beta\le M^{-5/8}$ one has $\Phi(\lambda/d)\ge(1-O(M^{-1/8}))\lambda$. By the sum-of-powers inequality the excited contribution there is at most
$(W_h(a_M M/\beta)-1)^{(1-O(M^{-1/8}))/a_M}$.
For $\lambda>M^{-5/8}$ use $b/d-a_M\ge M^{-1/4}/2$ eventually. This part costs at most $e^{-M^{1/8}/2}(W_h(a_M M/\beta)-1)$. Now apply (1) with its one vacuum term and $B\le1$. The larger budget still needs a bound on the actual compact heat.

## 2. First normalize by the actual marginal

Let $P_h$ condition $Y$ on $X$ for the compact pair, acting on invariants in the actual marginal $h(Rh)/B$ relative to row Haar. Its bilinear kernel in the pair integral is $h(X)R(X,Y)h(Y)/B$ on these functions. It is positive semidefinite, reversible and compact. Write $\sigma_i$ for its decreasing positive ratios including one. We use
$$
                      Z_j/B^j\le\sum_i\sigma_i^j.                    \tag{2}
$$
For $\Omega$ this is equality. For the periodic choice take the first $k$ real Haar eigenfunctions $\phi_i$ of $R$ at $\rho_i>0$ including the vacuum. The functions $\phi_i/h$ have Gram $G/B$, where $G_{il}=\int\phi_i\phi_l Rh/h$, and $P_h$ bilinear Gram $\operatorname{diag}(\rho_i)/B$. Compression by min-max gives $\prod_{i<k}\rho_i/\det G\le\prod_{i<k}\sigma_i$. Bound $\det G$ by the diagonal product. Sum the resulting logarithmic prefix bounds with successive differences of $w_i=\rho_i^j/Z_j$. By Jensen $\sum_iw_i\log G_{ii}\le\log B$ because $\sum_i w_i\phi_i^2=h^2$. This gives $\sum w_i(-\log\rho_i)+\log B\ge\sum w_i(-\log\sigma_i)$. Subtract $j$ times this from the entropy of $w$ and apply the scalar Gibbs bound. The compact lower and upper bounds on $Rh/h$ at each fixed cutoff and the finite entropy in BD289 §4 justify the sums.

### An alternative using a loose bound on the full heat

The compression (2) also appears in [MC290 §2](critic290.md). Its midpoint argument gives a short second proof of the fixed-$a$ instance of (1a), and permits different budgets on two spaces. Let $\lambda_i$ be the invariant levels on $D_0=(X+Y)/2$ with its ordinary Euclidean gradient and the actual mean law, as in MC290 §3. Put $l_i=\lambda_i/(2\beta)$. Then
$$
                 \sigma_i\le (1+l_i)^{-1},\qquad l_i\ge\Lambda_i/\beta .
$$
Indeed MC290 (4) gives $\sigma_i\le\eta_i/(2-\eta_i)$, with $\eta_i$ the squared singular values of prediction from the noisy midpoint. Apply its first-Hermite bound to the span of the first $i+1$ output singular vectors, approximating in squared norm by smooth bounded invariants if needed. The gradient estimate on differences makes the smoothed images Cauchy in the mean form norm, so it extends by closedness. On that span the squared norm of prediction back to the mean is at least $\eta_i$ times input squared norm. The gradient bound there is $4\beta$ times the loss of squared norm. Min-max gives $\lambda_i\le4\beta(\eta_i^{-1}-1)$, proving the first assertion. Pullback by the two half derivatives proves the second.

For fixed $0<r<\alpha$, $0<a<1$, the following **two** input bounds suffice for $\limsup(Z_M-1)\le D^{1/a}<1/9$,
$$
  \log W_h(rM/\beta)=o(M),\qquad
  \lim_{\epsilon\downarrow0}\limsup_M
       \sum_{0<l_i\le\epsilon}e^{-a M l_i}\le D<9^{-a}.                 \tag{2a}
$$
Choose $r/\alpha<\theta<1$. Apply the stationary argument of BD289 §§2–3 to $P_h$ for $\lceil\theta M\rceil$ steps, keeping its *same* endpoint $h$ from period $M$. This argument needs only the pair density and its actual conditional operator. With Gaussian cost parameter $M^{-1/2}$ the resulting log trace is $o(M)$ by the first input. For $l_i>\epsilon$, the missing steps supply the factor $(1+\epsilon)^{-(M-\lceil\theta M\rceil)}$, defeating this entire trace for each fixed $\epsilon>0$. For $0<l_i\le\epsilon$ use the sum-of-powers inequality with exponent $\log(1+\epsilon)/(a\epsilon)>1$ for small $\epsilon$. Send $M$ to infinity first, then $\epsilon$ to zero. This proves (2a)'s conclusion. A single bounded full heat in (1a) at fixed $a=r$ supplies both inputs by the comparison of levels. This proof of the asymptotic assertion uses earlier powers of the same conditional operator to control the high tail.

## 3. Reflected predictions and a choice in each direction

Fix the first $k$ real orthonormal eigenfunctions $f_i$ of $P_h$ at $\sigma_i$, put $x_i=-\log\sigma_i$, $D=\operatorname{diag}(\sigma_i)$. They are smooth by the positive smooth marginal and kernel. Use BD289 (2) with endpoint measure $e^{-S/2}h\,dx$, predictions $p_i(t,z)=E[f_i(X)\mid z_t=z]$, Gram $H(t)$ and gradient Gram $L(t)$ in the normalized law. The derivation applies unchanged since the pair is stationary for $P_h$. Thus $H(0+)=I$, $H(1/2)=D$, $-\beta H'=L$.

For $0<t<1/2$ take $z_t,z_{1-t}$ on **one** ambient Brownian bridge from $X$ to $Y$. Given the pair their means are the two affine interpolants, their noise variances $t(1-t)/\beta$ and cross covariance $t^2/\beta$ per coordinate. Realize them by two independent standard $n$-dimensional normals and the square root of this covariance. The forward and reflected predictions $p_i(t,z_t)$ and $p_i(t,z_{1-t})$ each have Gram $H$ and their cross Gram is $D$. Indeed the joint density factors as the two endpoint measures times the three Gaussian transitions of durations $t,1-2t,t$. Conditional on the inner two points the endpoints are independent, with the indicated forward and backward predictions.

On the pair and the two normals take the pair form plus $c\beta$ times both Gaussian gradient forms, restricted to joint gauge invariance. Denote its increasing levels by $\mu_i$ starting at zero. In any coefficient direction with prediction gradient cost $\ell$, the forward pullback costs at most
$$
     [(1-t)^2+t^2+c t(1-t)]\ell\le d\,[(1-t)^2+t^2]\ell.
$$
The average of the two pullbacks costs at most $(1+ct)\ell/2\le d\ell/2$. Indeed if their ambient gradients are $v,w$, the two endpoint derivatives before tangent projection are $((1-t)v+tw)/2$ and $(tv+(1-t)w)/2$. Their squared norms sum to at most $(|v|^2+|w|^2)/4$. The two Gaussian derivatives contribute at most $ct(|v|^2+|w|^2)/4$ by the covariance's largest eigenvalue $t/\beta$. Both functions are joint invariants by equivariance of predictions and the scalar coordinate covariance.

At this time diagonalize $D^{-1/2}HD^{-1/2}$ with orthonormal vectors $v_i$ and increasing eigenvalues $u_i$. Use coefficient directions $D^{-1/2}v_i$ with gradient costs $\ell_i$. Then $1\le u_i\le e^{x_i}$ by $D\preceq H\preceq I$. In these directions the two Grams are diagonal with entries $u_i$ and the cross Gram is identity. Consequently one can choose **separately** in every direction either the forward prediction or the average, still obtaining orthogonality. Their squared norms are respectively $u_i,(u_i+1)/2$. Choose by the better cost bound and normalize to get an orthonormal family with costs $E_i$ satisfying
$$
 \frac{\ell_i}{u_i}\ge \frac{q_i(t)}{d} E_i,\qquad
 q_i(t)=\max\{[(1-t)^2+t^2]^{-1},\,1+e^{-x_i}\}.
$$
The $q_i$ decrease with $i$. Every initial segment of the family costs at least the corresponding sum of the $\mu_i$ by eigenbasis expansion. Multiply by successive differences of the $q_i$ and sum. Thus
$$
 -\beta(\log\det H)'=\sum_{i<k}\frac{\ell_i}{u_i}
       \ge d^{-1}\sum_{i<k} q_i(t)\mu_i .
$$
No derivative of a moving eigenbasis occurs. Integrating, using the two separate integrals as lower bounds for the integral of the maximum, gives for **every** $k$,
$$
 \sum_{i<k}x_i\ge\sum_{i<k} A(x_i)y_i,\qquad
 y_i=\mu_i/(\beta d),\qquad
 A(x)=\max\{\alpha,1-x/2\}.                                         \tag{3}
$$
Here $(1+e^{-x})/2\ge1-x/2$. The initial segment argument alone does not compare individual levels.

## 4. Keeping the high spectrum

For $u\ge0$ write $a(u)=\Phi(u)/u$ by continuity. Then $a(u)\le A(\Phi(u))$. Indeed
$$
 \Phi(u)\le\max\{\alpha u,u/(1+u/2)\}.
$$
The two alternatives meet at $u_*=2(1-\alpha)/\alpha$. At and above it $a(u)\le\alpha$ by substitution and monotonicity. Below it, after cancellation, the second bound is $2(1-b)K\ge1+bKu$, with equality at $u_*$. Either inequality gives the assertion.

Put $u=\Phi^{-1}(x)$, $F(y)=\exp[-j\Phi(y)]$. By concavity of $\Phi$ the function $F$ is convex. Its tangent gives
$$
 F(y)\ge e^{-jx}
  +j\,e^{-jx}\frac{\Phi'(u)}{a(u)}[x-a(u)y].
$$
The multiplier of the bracket is nonnegative and decreasing in $x$ for $j\ge K/b^2$. In fact $a\ge b$, $\Phi'\ge b$, $\Phi'/a\ge b$ since $a\le1$, and
$$
 \Phi'(u)/a(u)=1-\frac{(1-b)Ku}{(1+Ku)(1+bKu)} .
$$
The derivative of this ratio is at most $K$ in absolute value, by differentiating with respect to $Ku$ and using $|1-b(Ku)^2|\le(1+Ku)(1+bKu)$. Apply (3) with the smaller coefficients $a(\Phi^{-1}(x_i))$ and sum by parts against that multiplier. This proves $\sum_i\sigma_i^j\le\sum_i F(y_i)$ first on finite initial segments, then in the limit.

Finally $F(y)=E\exp(-Ty)$ for $T=bj$ plus a Poisson number of independent exponential jumps of mean $K$, with Poisson mean $j(1-b)/K$. This follows by summing the exponential series with single-jump transform $(1+Ky)^{-1}$. At each time $T/(\beta d)$ the joint gauge projection costs at most $(1-e^{-cT/d})^{-2n}$ times the invariant pair heat by BD289 §3. This step uses the nonnegative twisted trace of the **ordinary** compact heat kernel before mixing. Use $T\ge bj$, then integrate by nonnegativity to get (1).

## 5. Separation at physical period

* Use one BD289 Gaussian oscillator with $q=16^{-1/M}$ and the actual period-$M$ square-root endpoints. The two gradient frequencies divided by $\beta$ are $l=(q^{-1}-1)(1-q^{M+1})/(1+q^M)$ and $l+2$. Hence $Ml\to(15/17)\log16$. In (1) the compact sum tends to $(1-2^{-60/17})^{-1}<10/9$ since $2^{60}>10^{17}$. Indeed all fixed slow occupations have the new unit coefficient and the fast occupations disappear, with geometric domination from $\Phi(y)\ge b y$. The old heat at coefficient $\pi/4$ fails even with stationary endpoints, since $2^\pi<10$. Thus the improvement separates tests. The oscillator here has a noncompact row.
* For the independent real oscillators of BD289 §6 with mass $H>0$ on side $2M$, $M/m\to A$, the limiting compact sum is
$$
       \prod_{k\in\mathbb Z^3}
       (1-\exp[-D_k\tanh(D_k/2)])^{-1},
       \qquad D_k=\sqrt{(AH)^2+\pi^2|k|^2}.
$$
For fixed occupations this follows by the same calculation. Dominate the tails by a product with single-quantum costs at least a positive multiple of $D_k$, since $(q^{-1}-1)M\ge -M\log q$ and $(1-q^{M+1})/(1+q^M)\ge\tanh((-M\log q)/2)$. The other frequencies give only $O(M^3e^{-c_0 M})$ in the logarithm, for some $c_0>0$. The limit tends to one as $A\to\infty$. With zero mass and the zero mode omitted, the even two-quantum terms alone exceed the budget by [OR263 §5](orbit263.md) since the limiting per-quantum costs are no larger than $\pi|k|$. This uses the even restriction of the oscillator sum, without identifying it with a projected Wilson law. Adding a single $q=e^{-1/m^2}$ makes $Ml\to0$, violating the heat input even at the first excitation.

## 6. A compact control with a rare common mode

Keep the SU(2) crossing and both endpoint factors but **change the spatial action**. On the same sides $s=2M$, choose $N\asymp M^3$ link-disjoint spatial plaquettes, for instance in the 12 planes based at even first and second coordinates. Write $S(X)$ for the sum of their normalized traces. Let $C$ be the product crossing before gauge projection, each link kernel proportional to $e^{\beta x\cdot y}$ and normalized to have Haar row integral one. Take $\beta/\log M$ tending to a strictly positive finite constant. Define
$$
     \delta=e^{-\sqrt N},\quad v=e^S+\delta e^{-S},\qquad
     D_s=\sqrt{v/(Cv)},\quad T=D_s C D_s ,
$$
with multipliers in the operator formula. The positive Perron function is proportional to $\sqrt{v(Cv)}$ at eigenvalue one. The law of the stationary pair is proportional to $v(X)C(X,Y)v(Y)$ also for the physical transfer $R=QT$ with vertex averaging $Q$, using the transported second row. The joint gauge action, interchange of rows and disjoint link structure are exact. The multiplier is nonlocal.

Let $P$ denote one of these plaquettes, $p$ its normalized trace, $C_P$ the four-link crossing and
$$
     A=\langle e^p,C_Pe^p\rangle=\langle e^{-p},C_Pe^{-p}\rangle,\qquad
     J=\langle e^p,C_Pe^{-p}\rangle .
$$
Equality follows by flipping one link in both rows. The single-link kernel tends to the identity on continuous functions by concentration at zero angle. Hence $A\to\int e^{2p}>1$, $J\to1$. Expanding the stationary pair gives four sign weights proportional to $1,\delta^2,\delta(J/A)^N,\delta(J/A)^N$. In either same-sign component the plaquettes are independent and the means of $p$ in each row are bounded away from zero with the stipulated sign, by the same limit. For small fixed $t>0$ the signed one-cell expectation $E\exp(\mp t p)$ is at most $1-c t$ for some $c>0$ by the boundedness of $p$. Independence and Markov's inequality give probability at most $e^{-c_1N}$ of $S$ having the wrong sign or $|S|\le1$, with $c_1>0$ for large $M$.

Choose smooth $f(S)$ equal to zero below $-1$ and one above $1$, with bounded derivative in between. Its one-row variance is comparable to $\delta^2$, while $E|f(S(X))-f(S(Y))|^2\le e^{-c_2N}$ for some $c_2>0$. The conditional transfer therefore has an excited ratio at least $1-e^{-c_3N}$ even on invariants, by the centered test. Its eigenfunction survives arbitrary waits with this same one-step ratio. The symmetric function $[f(S(X))+f(S(Y))]/2$ has variance at least half the one-row variance by positivity, and gradient cost at most $O(N)e^{-c_2N}$, because $|\nabla S|^2\le4N$ per row. Thus a stationary branch of probability comparable to $e^{-2\sqrt N}$ can defeat the heat test through a common mode.

### The ordinary periodic endpoint also fails

For this model take $h^2=R^M(X,X)/Z_M$. We show
$$
     Z_M\le 2+o(1),\qquad
     \int_{|S|\le1} h^2 \le e^{-c_4 N/\beta}                         \tag{4}
$$
for an absolute $c_4>0$ eventually. First, on one plaquette use the two pure multipliers $d_\pm=\sqrt{e^{\pm p}/(C_Pe^{\pm p})}$, $T_\pm=d_\pm C_P d_\pm$, and $U_\pm=C_P^{1/2}d_\pm^2 C_P^{1/2}$. Each has top one and gap at least $c_5/\beta$. Here are details.

The single-link normalized kernel is at least a constant times $\beta^{3/2}$ on angles at most $\beta^{-1/2}$. Its normalizer after subtracting the constant $\beta$ in the exponent is comparable to $\beta^{-3/2}$ by the radial Haar density proportional to $\sin^2\theta$ and $1-\cos\theta\asymp\theta^2$ on $[0,\pi]$. For $\ell=\lceil\pi\sqrt\beta\rceil$ a Haar group element's shortest $\ell$th root has Haar density at most $\ell^3$ on that cap by $|\sin(\ell\theta)|\le\ell|\sin\theta|$. Telescope the difference under a Haar translation into $\ell$ successive translations by this root. Cauchy and invariance bound twice the variance by $O(\ell^2)$ times the single-link mean squared transition difference. Positivity gives the same gap bound for four independent links. The Perron transform for $T_\pm$ multiplies the pair law by $e^{\pm p(X)\pm p(Y)}$ before normalization, bounded in both directions by absolute constants. Comparing variances and energies proves the claim, and $U_\pm$ have the same nonzero spectra by the two orders of the factorization.

The top vectors of $U_\pm$ are $C_P^{1/2} e^{\pm p}/\sqrt A$ with inner product $J/A$ bounded away from one. Hence $\|U_+U_-\|\le1-c_6/\beta$, also in reverse order. Indeed the squared norm loss on a unit $z$ is at least $c_5/\beta$ times the sum of the squared distances of $z$ to the minus line and $U_-z$ to the plus line. That sum has a uniform positive lower bound since $\|z-U_-z\|$ is at most the first distance. Also $\operatorname{Tr}T_\pm=O(\beta^6)$ by the diagonal kernel. Thus $\operatorname{Tr}U_\pm^{M-2}=1+O(\beta^6 e^{-c_7 M/\beta})$.

The projected diagonal is bounded above by the unprojected diagonal by applying the orthogonal projection to a half-period row. In the latter cyclic integral replace every $D_s^2$ by the sum of the two pure products $\prod_P d_\pm^2$. This is an upper bound since the ratio of two positive sums lies between the individual ratios. The two constant words have total trace $2+o(1)$, including the unused links by the single-link gap and diagonal bound. Their normalized one-row marginals factor over plaquettes and the sign means stay separated from zero. Indeed $\operatorname{Tr}T_\pm^M-1=o(1)$ bounds the integrated excess over the Perron diagonal on one plaquette, so the same exponential tilt applies.

Any mixed cyclic word has a neighboring unlike pair. On one plaquette its trace is the trace of the corresponding word in $U_\pm$. Bound the unlike pair by its operator norm and the other $M-2$ factors by their Schatten $M-2$ norms. This trace inequality follows in finite dimension by taking exterior powers to bound products of the first $k$ singular values of a product by the products of the corresponding lists. Take logs and use positive parts as in BD289 §3 with the increasing exponential, then scalar Hölder. Zero levels follow by approximation, and trace-class factors by finite-rank truncation. The one-plaquette bound is at most $1-c_8/\beta$ eventually. Raising to $N$ and summing even $2^M$ words costs at most $e^{-c_9 N/\beta}$. All word integrands in the original coordinates are nonnegative, so the mixed bound works also under the restriction $|S|\le1$. This proves (4) since $Z_M\ge1$.

Now $h\ge\Omega/\sqrt{Z_M}$ pointwise by the positive spectral diagonal, so $B\ge1/Z_M$ and the modified pair dominates the stationary pair times $1/Z_M$. Its marginal of $|S|\le1$ is at most $(\int_{|S|\le1}h^2)^{1/2}/B$ by Cauchy and $\|Rh\|\le1$. The same symmetric test has variance at least a constant times $\delta^2$ and cost $O(N)e^{-c_4N/(2\beta)}$, again defeating (1)'s compact input.

Even the single-link log Hessian lower $-6\beta I$ of BD289 §7 holds eventually. In a unit link tangent direction $\log v$ and $\log Cv$ have second derivatives between $-1$ and $2$ by the mixture formula and the first and second derivative bounds one for $p$. For $Cv$ move the link of integration with the argument using Haar invariance. Thus $\log D_s$ has second derivative at least $-3/2$. In the periodic diagonal retain the temporal gauges. Two copies of $D_s$ and two crossings give $\operatorname{Hess}\log h\succeq-(3/2+\beta)I$ after taking the square root. Adding the explicit half and crossing gives $-(3+2\beta)I$. At the stationary endpoint use $v$ directly. This control does not satisfy the spatial Wilson action or its axis comparisons.

## 7. Sources and decision

Main and open PR searches for Wilson invariant gradient, Wilson stochastic localization, Yang Mills heat trace and Wilson Poincare found no matching estimate. Searches on Gaussian spectral monotonicity, reflected bridges, heat subordination and weak-coupling lattice Poincaré led back to Bo’az Klartag and Eli Putterman, [Proposition 2.3 and proof of Theorem 2.4](https://arxiv.org/pdf/2107.09496#page=8). Their heat derivative is for a single evolving density and their Rayleigh monotonicity uses log concavity. Here the backward factor is retained as in BD289. Alexander Ross Cohen, [§2.2, Lemma 2.1 and its proof](https://aixiv.online/html/2612.09699v1), uses product plaquettes after the free-boundary axial change of variables in two dimensions. The plaquettes in §6 are disjoint by construction. Neither a product reduction nor that Langevin bound is imported to four dimensions. The jump transform and weighted spectral inequality above are derived directly. The exact runner tests the bridge covariance and its deletion, directional costs and reversed weights, the tangent inequality at a rational lower for $\pi/4$, a two-cell discrete expansion of (4), and the oscillator thresholds. These finite controls do not sample the Wilson law.

**Decision.** Test (1a) at $7/6$ on the ordinary Wilson row marginal. Keep (2a) when the low levels are accessible only through the arithmetic mean. Its high levels retain a positive linear cost even when the low coefficient tends to one. Single-link control alone leaves an exchange-symmetric rare mode in §6. The interacting compact upper, nontrivial total match, unselected vacuum uniqueness and physical edge remain open.
