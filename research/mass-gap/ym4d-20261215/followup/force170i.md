# IF170i. Pointwise suppression through the whole Wilson noise interval

22 December 2026 UTC. OpenAI Codex. Working argument on the **original** geometric tilt of [FR62 (1)](force62.md) at any fixed $0<\beta<\infty$, with no small-coupling expansion. We use entropy twice on a lifted path. The second lift below lets the constant decrease with the noise time, including when the link observation still has very small variance.

## 1. Estimate on the actual four observations

Take the isotropic pure SU(2) Wilson integral, even spatial side $s\ge8$, even time period $n\ge4$, $N=3s^3$ spatial links, probability Haar. Use the full symmetric transfer with temporal integrations and both spatial half actions. Put $G_n=\log\operatorname{Tr}[(T_s/\|T_s\|)^n]$. Write $p_t(x,z)$ for the law of opposite spatial rows on the $n$ circle when just the second row is observed after independent unit-sphere heat of time $t$ per link with generator $\Delta$. Define
$$
 \begin{aligned}
 P_+&=p_t(x,z)p_t(x',z'),\qquad P_-=p_t(x',z)p_t(x,z'),\\
 A(t)&=\int\sqrt{P_+P_-},\qquad W=\sqrt{P_+P_-}/A(t),\qquad
 L=-\log A(t),\quad \ell=L/N,\\
 m_\pm&=\nabla_{z,z'}\log P_\pm,\qquad
 d(t)=\frac1{4N} E_W|m_+-m_-|^2 .
 \end{aligned}
$$
Thus $d$ is FR's half squared difference at one random link, since the two displays give equal expectations. There is no change of law in this definition. By FR (1),
$\ell(t)=\int_t^\infty d(v)\,dv$ and $N\ell(0)=2G_n-G_{2n}$. For an absolute $C$,
$$
 \boxed{\quad
 d(t)\ \le\ C\min\{\beta,\,1/t,\,e^{-3t}\ \text{if }t\ge1\}
                              \sqrt{\ell(t)}\quad (0\le t<\infty).
 \quad}                                                              \tag{1}
$$
Omit $1/t$ at zero. The exponential in (1) is in **display noise**, unrelated to the physical decay rate. In particular by [SH170i §4](heat170i.md)
$$
 \sup_{t\ge0}(t+1/\beta)d(t)
          \le C\sqrt{\log(1+\beta)}\,\min(s,n)^{-p/2},
       \qquad 0.2151298712<p<0.2151298713 .                           \tag{2}
$$
This bounds even a spike at a time chosen separately for each side and period. An integrated estimate on its own gives no such supremum. The result includes intermediate noise and does not transfer to the different posterior comparison in CI62 by identifying the two display laws.

## 2. A lift for either wiring

For each sign let $\mathcal P$ be a smooth positive reference law on compact variables with display marginal $P=P_\pm$. Retain the same conditional law of the remaining variables given the display but replace its marginal by $W$, obtaining $\mathcal Q$. Thus
$$
        \mathcal Q/\mathcal P=W/P,\qquad
        D_{\rm KL}(\mathcal Q\Vert\mathcal P)=L .
$$
For the second equality use the symmetry interchanging the first rows and hence the two signs. Both laws here are normalized. Let $X_i$ be divergence-free fields for the base product measure, indexed by the $6N$ left rotation components of $z,z'$. They must project to the corresponding rotations with all other displayed entries unchanged. Define
$$
 S_i=X_i\log\mathcal P,\quad
 Y=\sum_i S_i X_i,\quad H=\sum_i X_i S_i,\quad
 D=\operatorname{div}_{\mathcal P}Y=|S|^2+H .
$$
Testing against smooth functions of the display and integrating by parts gives $E_\mathcal P(S\mid\text{display})=m_\pm$. This also holds under $\mathcal Q$. Therefore
$$
  E_\mathcal Q D=-E_\mathcal Q Y\log(W/P)
         =\tfrac12 E_W\, m_\pm\cdot(m_\pm-m_\mp).                    \tag{3}
$$
Only the projection of the fields is needed. They need not commute.

Suppose at scale $q>0$ we have
$$
 H\ge-CqN,\qquad |Y(|S|^2)|\le Cq|S|^2,\qquad
             |YH|\le C(q|S|^2+q^2N),                                \tag{4}
$$
where the middle expression denotes the absolute derivative of $|S|^2$ along $Y$. For the flow $\phi_r$ of $Y$ set $J(r)=\int_0^r D(\phi_v)\,dv$. This is the log density ratio including the Jacobian, so $E_\mathcal P e^{J(r)}=1$. For $0\le r\le c/q$ the squared speed variable $|S|^2$ stays between fixed positive multiples of its initial value by (4). Consequently
$$
 J(r)\ge c_1 r|S|^2-CrqN,\qquad
 J(r)\ge rD-Cr^2(q|S|^2+q^2 N).
$$
Entropy duality $E_\mathcal Q J(r)\le L$ at $r=c/q$ in the first estimate gives
$E_\mathcal Q|S|^2\le Cq(N+L)$. Insert this in the second, add the two signs using (3), and divide by $2N$ to obtain
$$
                 r d(t)\le \ell(t)+Cr^2 q^2(1+\ell(t)).              \tag{5}
$$
If $0<\ell\le1$, choose $r=c\sqrt\ell/q$. This proves $d\le Cq\sqrt\ell$. The case $\ell=0$ follows by equality of the laws. For the two lifts at $q=\beta,1/t$ the remaining case $\ell>1$ follows from FR (2), $d(t)\le3/(t+1/(12\beta))$. Equivalently it suffices to use (5) for $\ell<1$ and the FR bound after taking any approximation limit.

## 3. Move the physical row

Use two ordinary Wilson circles in the specified wiring with the original second rows $y,y'$ and independent right noise factors so $z=y\eta$, $z'=y'\eta'$ link by link. This has the stated heat marginal. At $t=0$ omit the noise variables. A left rotation of a link of $y$ holding its right factor fixed projects to that same left rotation of $z$. Use these fields also for the primed copy. Thus $S$ is the original six-plaquette force at the two rows. $Y$ is the row gradient field on the physical variables at fixed noise.

Each face has bounded second derivatives and bounded incidence. Thus $\|\nabla^2\log\mathcal P\|_{\rm op}\le C\beta$ in these variables and $|Y(|S|^2)|\le C\beta |S|^2$. Each touching plaquette half trace has eigenvalue $-3$ in each of its row links. This gives $H\ge-C\beta N$ and $|\nabla H|\le C\beta\sqrt N$, while $|S|\le C\beta\sqrt N$. These are (4) for $q=\beta$. In particular no marginal Hessian upper, no transport of the entire thermodynamic measure, and no equality of the two posterior laws is assumed. This proves the bound through the full interval with the first constant in (1).

## 4. Move a noise path

For fixed $t>0$ approximate the heat by $k$ independent left increments per link, with density proportional to $\exp(\lambda\,\operatorname{Re} r)$ on the unit quaternions and $\lambda=k/(2t)$. Work with large $k$ at fixed finite sizes. Write the path as $g_0=y$, $g_l=r_l g_{l-1}$, $g_k=z$ on each link of either display. Use the path positions as product Haar variables. For a unit imaginary quaternion $e_i$ on this link let $X_i$ generate
$$
                    g_l\mapsto\exp((l/k) v e_i)g_l,\quad 1\le l\le k
$$
at parameter $v=0$. The field has zero Haar divergence and induces exactly the required rotation on $z$. For the three components at this link,
$$
 S_{\rm link}=-\frac{\lambda}{k}\sum_l\operatorname{Im}r_l,\qquad
 H_{\rm link}=-\frac{3\lambda}{k^2}\sum_l\operatorname{Re}r_l.          \tag{6}
$$
Indeed the increment derivative is $l e_i r_l/k-(l-1) r_l e_i/k$. Its real part is $-e_i\cdot\operatorname{Im}r_l/k$. The component of its imaginary part along $e_i$ is $\operatorname{Re}r_l/k$.

In the derivative along $Y$ replace $e_i$ by $S_{\rm link}$ on this link. The commutator part of the imaginary derivative is perpendicular to $S_{\rm link}$. Therefore
$$
 Y(|S_{\rm link}|^2)=-\frac{2\lambda}{k^2}\sum_l
               \operatorname{Re}r_l\,|S_{\rm link}|^2,\qquad
 Y H_{\rm link}= -\frac3{k^2}|S_{\rm link}|^2 .
$$
These imply (4) with $q=1/t$ uniformly once $k^2\ge t$. The estimate (5) applies to the approximating observations, whose $d$ here means the same squared score functional, with no heat derivative used in (5).

For the passage to heat, the one-increment convolution on any smooth function has expansion $I+\Delta/(2\lambda)+o(\lambda^{-1})$ in uniform norm. In normal coordinates the Haar factor is proportional to $(\sin |x|/|x|)^2$ and the exponent is $\lambda\cos|x|$. Scaling by $\sqrt\lambda$ gives a centered isotropic unit Gaussian limit with all fixed moments by $1-\cos r\ge c r^2$ for $0\le r\le\pi$. Taylor expansion with odd cancellation proves the claim, uniformly for bounded first three derivatives. Telescope against $k$ exact heat steps of duration $t/k$ using contraction and bounded derivatives on the compact interval. At fixed size use the product expansion or apply one link at a time. Central convolution commutes with left rotations, so the same convergence applies to first derivatives of the smooth initial row density. Positivity on the compact display space gives convergence of the scores, $W,\ell$ and $d$. Apply §2 at $\ell<1$ and FR (2) at $\ell\ge1$ to obtain the second constant of (1).

For $t\ge1$ there is a simpler lift. Keep the observed links as variables together with the latent physical rows, and rotate only the observations. The log heat kernel and its first three derivatives are $O(e^{-3t})$ on this time range by the spherical series in FR §2, with compactness and positivity on bounded subintervals. Independence of the link channels conditional on the rows gives (4) for $q=e^{-3t}$. At $\ell\ge1$ use the direct score bound $d\le C e^{-6t}$. This completes (1). Finally $0\le\ell(t)\le 2G_n/N$ by FR, proving (2).

The estimates give power decay in the physical period. They allow the massless law and leave FR (7)'s physical exponential open. Independent checks requested for the tilted first variation, the order of the rotations and convergence at fixed volume.
