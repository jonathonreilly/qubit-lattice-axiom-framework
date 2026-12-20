# WP99. Signed thermal pressure with the winding cost retained

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof pending independent verification. [BS99](bisection99.md) at 10a0c8307. No framework premises.

Use the ordinary isotropic four-dimensional SU(2) Wilson torus of [TP65](pressure65.md), weight $\exp[-\beta\sum_p(1-\operatorname{Re}U_p)]$ with quaternion real part and probability Haar. Take space first at each coupling and period. Let
$$
 \lambda=\sqrt\beta,\quad J=\log(2\beta),\quad
 \eta=J^{5/2}/\lambda,\quad
 \omega(p)=2\operatorname{asinh}\sqrt{\textstyle\sum_i\sin^2(p_i/2)},\quad
 \int f=\pi^{-3}\int_{[0,\pi]^3}f(p)\,d^3p.
$$
For large $\beta$, uniformly in integer periods $u,B\ge4$, the symmetric physical transfer $T_s$ and the actual partition functions satisfy
$$
 \begin{aligned}
 a_\beta(u)&=\lim_{s\to\infty}s^{-3}\log\operatorname{Tr}(T_s/\|T_s\|)^u
       =6\int-\log(1-e^{-u\omega})+O(u\eta),\\
 h_\beta(B)&=\lim_{s\to\infty}s^{-3}(2\log Z_{s,B}-\log Z_{s,2B})
       =6\int\log\coth(B\omega/2)+O(B\eta).
 \end{aligned}                                                     \tag{1}
$$
In particular along $\beta,B\to\infty$ with $B=o(\beta^{1/8}J^{-5/8})$,
$$
          B^3 a_\beta(B)\to\pi^2/15,\qquad
          B^3 h_\beta(B)\to\pi^2/8 .                               \tag{2}
$$
This strengthens the coefficient window of [CB66](cubic66.md), whose full-divergence method in the ordered axial gauge encounters [CF66](floor66.md). The estimate concerns the whole signed sum. Its additive error eventually exceeds the main term at each fixed coupling. It proves no late exponential upper.

## 1. Reference and objective

Take the spatial section of BS99, its $N,L,V,E,m$ and the subsequence $4L\mid s$. Put $n=(s/L)^3$, $\mathcal V=s^3u$. Denote by $P$ the true law in the segment coordinates of that section, retaining the temporal roots and the crossing links. For $Q$ take those roots and crossing links independent Haar and, given them, use the product over tiles of the Gaussians BS99 (4). Let $D=D(P\Vert Q)$. Let $J_O$ denote the partition integral on one tile at fixed root rotations, with factor $c_\beta^{Eu}$ on Lebesgue measure of all free triples, and put $W=\sum_{\rm tiles}\log(J_I/J_O)$. The term $J_I$ uses identity roots. We prove for $4\le u\le\beta^3$
$$
 \limsup_{s\to\infty}
 \frac{D+E_P W+|\log Z_{s,u}-n\log J_I|}{\mathcal V}
       \le C\eta .                                                 \tag{3}
$$
Use bounds on true moments below for sufficiently large $s$ at fixed inputs, enlarging absolute constants by a factor two in BS99.

Write $\Pi$ for spatial projection off gradients, $q=\Pi a$, and $M=R(\Pi R)^{-1}$ from transverse fields to the section, so $a=Mq$. The gradient variable in the mixed face can absorb the longitudinal part of $a_t-O_t a_{t+1}$ by a translation of $v_t$. Its Gaussian is then independent of $q$. By BS99 (3) the gradient determinant cancels the volume factor for changing from segment sums to $q$. Thus [TP65 §2, (5)](pressure65.md) holds unchanged. More explicitly, in a real orthonormal transverse eigenbasis $\psi_j$ of the spatial curl square let $\mu_j=4\sinh^2(\omega_j/2)>0$ be the eigenvalues, listing modes with multiplicity. The three colours on each mode have energy
$$
         \tfrac12\sum_t\{\mu_j|q_{jt}|^2+|q_{jt}-O_tq_{j,t+1}|^2\}.
$$
For winding angle $\theta$ of the product in SO(3), the loss on the tile is
$$
      W_{\rm tile}=\sum_j w_j,\qquad
      w_j=\log\frac{\cosh(u\omega_j)-\cos\theta}{\cosh(u\omega_j)-1}\ge0 .
                                                                    \tag{4}
$$
Indeed one colour is unchanged and the two conjugate phases give the displayed ratio by the temporal determinant. No small-angle condition is placed on the true roots.

## 2. Expand a difference of products

For a mixed face along $e=xy$ at time $t$ set
$$
 a=a_{t,e},\quad b=O_t a_{t+1,e},\quad r=v_{t,y}-v_{t,x},\quad
 d=(v_{t,y}+v_{t,x})/2,\quad S=a+b,\quad F=a-b+r.
$$
With $g(z)=\exp(z/\lambda)$, the exact shifted action on this face equals $\lambda^2|g(a)g(v_{t,y})-g(v_{t,x})g(b)|^2/2$. For $T=|a|+|b|+|r|$ one has
$$
     H_p=\tfrac12 |F|^2+\lambda^{-1} F\cdot(S\times d)
                 +O(\lambda^{-2}T^2(T+|d|)^2).                     \tag{5}
$$
In the product difference the linear term is $F/\lambda$. The second-order imaginary numerator is $a\times v_{t,y}-v_{t,x}\times b=S\times d+(a-b)\times r/2$. The last summand is perpendicular to $F$. The scalar part does not pair with the linear term. Both parts at order two are bounded by $C T(T+|d|)$. For $T+|d|\le\lambda$ the remainder in the difference after order two is at most $CT(T+|d|)^2/\lambda^3$. Indeed the Taylor remainder vanishes at $a=b=r=0$ for every $d$, and its derivatives in these three arguments are bounded by $C(T+|d|)^2/\lambda^3$ by Taylor on the bounded rescaled ball. Above that range the exact difference is at most $C T/\lambda$ by the Lipschitz exponential on imaginary quaternions and multiplication by units. This proves (5) globally. Expanding each temporal factor with an unrelated fourth-power error would be too costly here.

The expected error of (5) is $O((J^4+J^2 N)/\beta)$ by BS99. On spatial faces the expected absolute error from the quadratic alone is $O(J^2/\lambda+J^4/\beta)$ under $P$. Indeed the scaled face product minus one differs from the imaginary linear face by at most $C\sum |a|^2/\lambda$ by telescoping. The true scaled face has bounded second norm by H17.3. For the Gaussian the linear face has bounded second norm instead, with the same conclusion. It remains to estimate the **signed** cubic in (5).

## 3. Colour contraction against the winding determinant

Use the Gaussian conditional on all roots. For mixed faces alone the list $F$ has covariance a contraction as a sublist of the linear faces. The simultaneous-time matrices $\operatorname{Cov}(F_{t,e},F_{t,f})$ are symmetric in colour for any edges $e,f$. In fact the longitudinal part is a colour-diagonal gradient projection and the other part sums the symmetric covariances of the individual mode differences with real weights $\psi_j(e)\psi_j(f)$. By (3) of BS99, $v_t$ is a real colour-independent linear function of $F_t$ alone, obtained by extracting the gradient coefficient in $[A,R]$. Consequently the contraction between $F$ and $d$ in the triple product vanishes.

For the contraction between $F$ and $S$ define $c_{t,e}=E_Q[F_{t,e}\times S_{t,e}\mid\text{roots}]$. We claim
$$
                   \sum_{t,e}|c_{t,e}|^2\le C J^2 W/u              \tag{6}
$$
including all tiles. In one tile rotate the time frames so that all steps are identity except for the last rotation around the third axis by $\theta$. This rotates all three readings at $t$ together. Different modes are independent. The longitudinal part of $F$ is independent of $S$. For one mode write $x=q_{jt}$, $y=O_t q_{j,t+1}$. The vector $E[(x-y)\times(x+y)]$ points along the third axis by axial symmetry. Its third component is
$$
                 k_j=\frac{2\sin\theta}{\cosh(u\omega_j)-\cos\theta}.
$$
Indeed multiplying just this step on the left by an infinitesimal rotation about that axis differentiates the log Gaussian integral to $-E[(x\times y)_3]$. It also differentiates $-w_j$ in (4). This works on every step, including the wrap. Thus $c_{t,e}$ has component $\sum_j\psi_j(e)(M\psi_j)(e)\, k_j$ in these frames. The pure spatial variance in BS99 gives
$$
        \sum_j (M\psi_j)(e)^2/\mu_j\le CJ^2 .
$$
By Cauchy and summing over $e$ the squared cost in one row is at most $CJ^2\sum_j\mu_j k_j^2$. Put $b_0=\cosh(u\omega_j)-1$, $v_0=1-\cos\theta$. Then $b_0\ge u^2\mu_j/2$, $\sin^2\theta\le2v_0$ and
$$
       \mu_j k_j^2\le C u^{-2} b_0 v_0/(b_0+v_0)^2
                    \le C u^{-2}\log(1+v_0/b_0).
$$
This proves (6) after summing all $u$ rows. In particular one cannot silently set the contraction to zero at a general winding.

## 4. Paying the cubic under the original law

Write $\Phi(z_1,z_2,z_3)=\sum F(z_1)\cdot(S(z_2)\times d(z_3))$ on the full coordinate lists with the same roots. Then
$$
 |E_P\Phi(z,z,z)|\le C J\sqrt{N\mathcal V}
                      \big(\sqrt D+\sqrt{E_P W/u}\big).              \tag{7}
$$
Here are the entropy details. Adjoin two independent conditional Gaussian lists at the given roots to both laws. Rotate the three inputs orthogonally in copy space with first column $(1,1,1)^t/\sqrt3$, obtaining $z'_i$. The reference remains a product at fixed roots and the divergence stays $D$. Under the augmented true law the fourth norms of $S(z'_2),d(z'_3)$ are at most $CJ,C\sqrt N$ respectively by BS99. Given the roots and the last two lists, the squared norm of the conditional mean of the first Gaussian reading $F(z'_1)$ under the changed law is at most twice the conditional divergence from its reference. Test linear exponentials using the covariance contraction. The chain rule and Cauchy therefore give $|E\Phi(z'_1,z'_2,z'_3)|\le CJ\sqrt{N\mathcal V D}$.

At fixed original $z$ and roots, the noises in the three outputs have pairwise cross covariance minus one third of the reference covariance. Thus $3^{3/2}$ times the conditional expected trilinear form is the original form less the three pair contractions with a fresh reference draw. Contracting $S,d$ leaves a test of $F(z)$ with coefficient norm at most $CJ\sqrt{N\mathcal V}$ by Gaussian moments. Use the same divergence test conditional on roots. Contracting $F,d$ gives zero by §3. Contracting $F,S$ gives $\sum c_{t,e}\cdot d_{t,e}(z)$, bounded in expectation by (6), Cauchy and the true second moments. This proves (7).

Let $Q_0$ sum the quadratic energies and $H$ denote the full action including crossing faces. By the upper bound on the sine densities and nonnegativity of crossing actions,
$$
 \begin{aligned}
 D+E_P W &\le n\log J_I-\log Z_{s,u}+E_P(Q_0-H),\\
 E_P(Q_0-H)&\le \tfrac12(D+E_P W)
       +C\mathcal V\{J^2/\lambda+(J^4+J^2N)/\beta\}.
 \end{aligned}                                                      \tag{8}
$$
The second line follows from (5) and (7) by Young's inequality. In particular the determinant term needed for a twisted contraction is already present with the right sign in the first line.

## 5. Lower trial and both period limits

At identity roots add half the squares of all fine spatial coordinates and temporal deviations participating in crossing faces, each once, to the reference energy of a tile. These are linear readings, possibly repeated copies of one segment coordinate. There are $O(L^2u)$ scalar readings. The covariance decreases, each penalized reading now has variance at most one, and the log partition price is at most $CL^2u J$ by the determinant lemma and Hadamard using BS99. In detail, if $P_0$ collects the readings and $\Sigma$ is the old covariance, the price is $\tfrac12\log\det(I+P_0\Sigma P_0^*)$ and the new reading covariance is $K(I+K)^{-1}$ for $K=P_0\Sigma P_0^*$.

In each tile separately restrict the penalized Gaussian to segment sums and temporal coordinates of norm at most $\lambda$. The variance per scalar of a segment sum is at most $C\ell^2J^2\le C c_0^2\beta/J$, and that of a temporal coordinate is at most $CN$. With $u\le\beta^3$, the union bound over $O(Vu)$ Gaussian triples costs probability at most $\beta^{-10}$ by decreasing $c_0$ once more. Thus the log price is at most $2\beta^{-10}$ per tile. The restricted law retains simultaneous sign symmetry and its second and fourth moments increase by at most a factor two. This is a restriction on the trial only. On this chart the negative log of the extra sine density is bounded by $C|z|^2/\beta$. Its total mean costs $C\mathcal V(J^2+N)/\beta$ by (2) of BS99.

Take all temporal roots and crossing spatial links independently within chord $\beta^{-1}$ of identity by restricted Haar. The log price is $O(\mathcal V J/L)$. Crossing actions cost bounded mean per face by penalization and the chord inequality. At fixed restricted roots the cubic of (5) has zero expectation by simultaneous sign symmetry. The change of the linear mixed face from the identity-root trial has second norm at most $CJ/\beta$ since it only rotates $a_{t+1}$. The remaining moments in §2 still apply. Jensen in this trial law, dropping the helpful added penalty in the mean exponent, gives
$$
 n\log J_I-\log Z_{s,u}
       \le C\mathcal V\{J/L+J^2/\lambda+(J^4+J^2N+N)/\beta\}.
$$
All terms are $O(\mathcal V\eta)$ after multiplication by volume. Together with (8) this proves (3).

For clarity write $p_u=\lim_s(\log Z_{s,u})/(s^3u)$ and $p_\infty=\lim_s s^{-3}\log\|T_s\|$. The tiling and positive transfer argument of TP65 §1 gives these limits through all sides and $0\le p_u-p_\infty\le C(1+\beta)/u$. By TP65 (5) and (3),
$$
      p_u=b_{\beta,L}+\frac{3}{Vu}\sum_j-\log(1-e^{-u\omega_j})
                         +O(\eta),\qquad 4\le u\le\beta^3 ,
$$
with the same $b_{\beta,L}$ for every period. The spatial sum divided by $V$ differs from twice the integral by $O(1/L)$ uniformly by TP65 §5. Use $u=\lfloor\beta^3\rfloor$ to obtain $p_\infty=b_{\beta,L}+O(\eta)$, since the sum divided by $V$ is bounded. Beyond that period use the transfer bound directly. This avoids any Gaussian chart restriction on an arbitrarily long tube. Finally $a_\beta(u)=u(p_u-p_\infty)$ and $h_\beta(B)=2a_\beta(B)-a_\beta(2B)$. This proves (1). Rescaling momenta by $B$ gives the radial integral $6(2\pi^2)^{-1}\int_0^\infty r^2[-\log(1-e^{-r})]\,dr=\pi^2/15$ by the exponential series and the linear lower bound on $\omega$. The second constant is $(2-2^{-3})\pi^2/15$. This proves (2).

**Boundary of the result.** No lower bound on the physical gap follows. The leading term is massless on these periods. No use has been made of an identification of physical units, a unique continuum vacuum or totality. In particular (3) does not transfer statements requiring an ordered-tree pin map to the new section.
