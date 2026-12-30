# ST284. Arbitrarily many overlaps and the role of observing a full slice

30 December 2026 UTC. Working deduction on [CQ284](crit284.md), [OV283](overlap283.md) and [MT200 §§1–4](match200.md). [Finite controls](stride284.py). Section 1 uses the same unselected Wilson hypotheses. Section 2 gives a conditional converse. Section 3 is an ordinary Gaussian comparison. Same family, separate contexts. No empirical input or independent review.

## 1. Removing the growth restriction in CQ284 (5)

Use CQ284 §3’s $M_s$, $h$, $w=\lfloor\sqrt h\rfloor$, $N=k+2$ and $\alpha=\pi/N$. Thus a real centered raw unit reading in times $[0,kh+w]$ and space $[-h,h]^3$ is compared with $s$ times its own translate by $h$, with the mesh limit first at each $h,k$. For **arbitrary** integers $k=k(h)\ge1$, set
$$
 D_s=\min\{1,N^3(M_s-\cos\alpha)\}.
$$
Then
$$
              \lim_{h\to\infty}-h^{-1}\log D_s
              =b,\qquad b=\begin{cases}g&s=+1,\\g_+&s=-1.\end{cases}    \tag{1}
$$
Here $g$ is the edge off the constant and $g_+$ off the entire kernel, each infinite on an empty space. The cap handles another invariant. The estimate is uniform in the number of overlaps only after the indicated mesh limit.

**Upper on the excess.** Suppose $0<b<\infty$. Split under reflection about the midpoint of the time interval as in CQ284 §1. For either parity $\sigma$ let $f$ be that component and use the limiting raw correlations $c_j$ of $S=s\tau_h$, removing the raw invariant projection first when $s=-1$. This removal increases the first coefficient by the removed mass and decreases the zeroth by it. It is enough to treat components with $c_1\ge A c_0$, $A=\cos\alpha$.

For $j\ge0$ write
$$
 c_{k+1+j}=\sigma s^{k+1+j}\int x^j\,d\nu(x),\quad
 0\le x\le e^{-bh},\qquad \mu=\nu([0,1]).
$$
Indeed the separation at the first lag here is $h-w>0$. Put a small fixed buffer on either end, use the spectral measure with this separation included and $x=e^{-hH}$, subtracting the kernel part when indicated. Its mass at zero energy agrees with the raw invariant pairing by MT200 (6a), which also holds for linear combinations of translates. All pairings after this subtraction are computed on the original local readings. The Fourier series $C(t)=\sum c_j e^{ijt}$ is nonnegative by stationarity and absolute summability, using $c_{-j}=c_j$.

Apply the same reflected bound at separation $h-w$ to the forward reading $(I-S)^2 f$ and its reflected partner, so that its additional shifts point **outward** at both ends. A single factor gains $(1-sx)^2$, and
$$
 \int(1-sx)^4\,d\nu(x)
 \le e^{-b(h-w)}\int 4(1-\cos t)^2 C(t)\,\frac{dt}{2\pi}.               \tag{2}
$$
Indeed the reflected norm after removing the kernel is at most the corresponding raw residual norm by contraction and equality of the subtracted invariant masses. Let the buffer decrease to zero in the bound. The remaining spectral pairing on the left is independent of this choice. This argument requires neither locality of the invariant projection nor a flat-slice Markov property. For large $h$, $1-sx\ge1/2$.

Write $\delta=2\mu/(1-e^{-bh})$. The polynomial $P=\sum_{|j|\le k}c_j e^{ijt}+\delta$ majorizes $C$. Factor $P=|\sum_{j=0}^k a_j e^{ijt}|^2$ by Fejér–Riesz as in OV283. With $J$ the half-adjacency on $k+1$ vertices, $L=I-J$, $\lambda=1-A$, we have
$$
 \|a\|^2=c_0+\delta,\qquad
 a^*(L-\lambda I)a=A(c_0+\delta)-c_1\le\delta,\qquad
 \int (1-\cos t)^2 P(t)\,\frac{dt}{2\pi}
   =\|La\|^2+(|a_0|^2+|a_k|^2)/4 .                                  \tag{3}
$$
The last identity keeps the two exterior coefficients of the product with $1-\cos t$. Decompose $a$ along the unit first sine vector and its orthogonal complement $u$. The next eigenvalue of $L$ is at least $3\lambda$ by the double-angle formula. Hence $u^*Lu\le3\delta/2$, bounding both $\|Lu\|^2/2$ and $(|u_0|^2+|u_k|^2)/2$ by the path difference form. The unit first sine vector has endpoint squares $2\sin^2(\alpha)/N$ and eigenvalue $O(N^{-2})$. Thus the last moment in (3) is $O(c_0 N^{-3}+\delta)$.

By (2) this gives $\mu\le C e^{-b(h-w)}(c_0 N^{-3}+\mu)$. Absorb the last term. Since $c_1-Ac_0\le A\delta$ by (3), adding the components gives
$$
              N^3(M_s-A)\le C e^{-b(h-w)} .                             \tag{4}
$$
If $b=\infty$ the tails vanish and the same polynomial bound is exact with $\delta=0$. For $b=0$ use the cap.

**Lower on the excess.** Use CQ284 §3's normalized parity reading $z$ for $E>b$, with the same tapered sum $F$. If $z$ has zero invariant projection, the raw correlations at positive lags $\ell h$ are $O_z((\ell h)^{-2})$ for large $h$ by MT200 (6a) and parity. Consequently $\|F\|^2=O_z(N)$ by summing absolute row sums against the squared weights. The numerator in CQ284 §3 is at least $c_E N^{-2} e^{-Eh}$. If the invariant projection is nonzero, $s=+1$ and the atom at $x=1$ alone contributes $(1+\cos\alpha)\nu_h(\{1\})$ since $\sin^2\alpha/(1-\cos\alpha)=1+\cos\alpha$. In this case use $\|F\|^2\le N^2$. Thus $D_s\ge c'_E e^{-Eh}$ in either case. Together with the residual baseline and (4) this proves (1).

## 2. A fixed unit recovers the edge under a slice hypothesis

Write $T=2r$ and $q=e^{-g}$. Use centered real raw unit readings $z$ on the time-zero plane in **any fixed finite** spatial box. In the Wilson version take gauge-invariant families on the tangential links with the mesh limit first. A normalized spatial plaquette gives a nonempty class by full conditional support. For each $z$ write
$$
       \langle z,\tau_j z\rangle=\int_{[0,1]}x^j\,d\mu_z(x),\quad j\ge0.
$$
These are probability measures, since reflection fixes the plane. Take the weak limit of the cutoff spectral measures as in CQ284 §1, including possible mass at $x=0$. They are supported in $[0,q]$ by reflected contraction with arbitrarily small buffers. The same argument works in ordinary reconstructions with this plane and transfer representation.

Assume
$$
                  \sup_z \int x\,d\mu_z(x)=q .                          \tag{5}
$$
Then the **same one-unit test** on the cubes of OV283 satisfies
$$
 \boxed{\quad \lim_{r\to\infty}\frac{T^3}{2\pi^2}
        \left(1-\cos\frac{\pi}{T+2}-V_r\right)=\frac{q}{1-q} .\quad}      \tag{6}
$$
Use infinity at $q=1$. At $g=0$ it suffices instead that $\sup_z\int(1-x)^{-2}\,d\mu_z=\infty$. Neither hypothesis requires spatial localization uniform in the target energy. The boundedness of the left sequence therefore tests a positive edge provided this latter susceptibility condition holds whenever $g=0$.

For $q<1$ the upper bound in (6) is CQ284 (1) after expansion. Use its weights $v_j=\cos((j-T/2)\theta)$, $0\le j\le T$, on the successive translates of a fixed $z$, now fitting in the growing cube. For each $x$ denote the covariance and symmetric one-shift matrices in the sharpness proof by $C(x)$ and $D(x)$, replacing $q$ there by $x$. Since $D(x)=J(x)C(x)$ and $J(q)v=\cos\theta\,v$, the deficiency in the numerator equals
$$
  \cos\theta\,v^t C(x)v-v^t D(x)v
          =(q-x)v_0\sum_{j=0}^T v_j x^j .
$$
All weights are positive, $v_j\le C_q(j+1)/T$ by the angle equation, and $v^t C(x)v\ge\sum v_j^2\ge cT$. Thus integrating and dividing costs at most $C_q T^{-3}\int(q-x)\,d\mu_z$. First let $T$ tend to infinity for fixed $z$, then use (5). This proves (6) including $q=0$.

At $q=1$ use the baseline weights $v_j=\sin((j+1)\alpha)$, $\alpha=\pi/(T+2)$. The same matrix identity at parameter zero gives the gain over $\cos\alpha$ in the numerator as
$$
 x v_0\sum_{j=0}^T v_j x^j
 = \frac{x\sin^2\alpha(1+x^{T+2})}{1-2x\cos\alpha+x^2}.
$$
For $x\ge1/2$ this is at least $c T^{-2} d_T(x)^2$ where $d_T(x)=\min(T,(1-x)^{-1})$. Also $v^t C(x)v\le C T d_T(x)$ by row sums. With $m_T=(\int d_T^2\,d\mu_z)^{1/2}$, the scaled excess in (6) is at least $c(m_T^2-4)/m_T$ by Cauchy in the denominator and $d_T\le2$ on $x<1/2$. Take $T\to\infty$ first and then use the unbounded susceptibility. This follows from (5) at $q=1$ by Jensen.

In a stationary reflection-positive continuum field with a genuine Markov property across the whole slice, (5) follows if the slice is fixed by reflection, its second norm is the ordinary raw one and its local readings span its full second space after closure. Indeed conditioning on the slice identifies every future vector with its slice predictor in reflected norm, by conditional independence and reflection. Conversely slice readings occur as vectors, using small delays and strong continuity if needed. Thus the slice Rayleigh supremum gives (5). This proof for a continuum law does **not** exchange a spatial supremum with the Wilson mesh limit. The finite periodic Markov transfer alone does not supply (5) in the required order.

### A necessary bound without slice totality

Even if (5) is unavailable, let $B$ be the liminf of the left sequence in (6), assumed finite. It is nonnegative by the parameter-zero trial above. For every real centered raw unit reading $f$ of **even** time parity supported in $[0,d]$ with integer $d\ge1$ and arbitrary fixed finite spatial box, write $c_j$ for its raw correlations at integer stride. Then uniformly in that spatial box,
$$
   \sum_{j\ge d} j c_j\le C(B+d)^2 .                                  \tag{6a}
$$
In particular this bounds the second inverse moment $\int(1-x)^{-2}\,d\nu(x)$ of the touching-face measure $c_{d+j}=\int x^j\,d\nu$ by the same quantity. This representation holds by the cutoff moment argument of CQ284 §1, with support now allowed up to one. The power $j^{-2}$ by itself would not give (6a).

Indeed take $N=T-d+2$, $\alpha=\pi/N$, and use $F=\sum_{i=0}^{N-2}\sin((i+1)\alpha)\tau_i f$. Let $S_N=\sum_{j=d}^{\lfloor N/2\rfloor}j c_j$. For $N\ge 8d$, the path identity gives
$$
 N^2(\langle F,\tau_1 F\rangle-\cos\alpha\|F\|^2)
 =N^2\sin\alpha\sum_{j=1}^{N-1}\sin(j\alpha)c_j
 \ge c S_N-C d^2.
$$
Indeed the omitted late terms are nonnegative by even parity. The denominator satisfies $\|F\|^2\le C N(d+\sqrt{S_N})$. Sum the absolute row bounds, using monotonicity of $c_j$ for $j\ge d$ to charge the second half to the first, and split the first half at $\lceil\sqrt{S_N}\rceil$, using $c_j\le1$ below and the weighted sum above. On a subsequence approaching $B$, the left side is at most $C(B+d)(d+\sqrt{S_N})$ since $\cos(\pi/(T+2))-\cos\alpha\le C d/N^3$. This proves (6a) by absorption and monotonicity. The same conclusion holds if the temporal sum represents zero, since no division by its norm is needed.

## 3. Gaussian fields with mixing among the observed species

The counterexample [CQ284 (3)](crit284.md) fails the slice Markov property. Here is a converse in a precise class allowing infinitely many species, continuous mass and mixing of the observed species. It derives local access to small mass windows from the complete-plane conditioning law.

Use countably many centered real Euclidean Gaussian scalar fields in four dimensions with spatial Fourier covariance at time lag $t$ given by
$$
 C_{ij}(t,p)=\langle v_i,W_p e^{-|t|\Lambda_p}v_j\rangle,\quad
 \Lambda_p=(|p|^2+M^2)^{1/2},\quad W_p=(1+M^2)^{1/2}/\Lambda_p,\quad p\ne0.
$$
Here $M$ is a nonnegative self-adjoint mass operator on a nonzero separable real Hilbert space $\mathcal K$, generated by the spectral projections of $M$ applied to the $v_j\in\mathcal K$. The normalization uses the equal-time covariance at $|p|=1$. This includes the spectral mixtures in CQ284 §2. No separate contact or static field is included. Assume the positive and negative time halves are conditionally independent given all observed fields on the plane at zero. Use exactly the local raw readings of CQ284 §2, including all nonlinear functions.

The vacuum is simple and the centered edge is $g=\inf\operatorname{spec} M$ by the Wick argument of CQ284 §2. In detail, the one-particle embedding uses $W_p^{1/2} e^{-t\Lambda_p}v_j$ times the spatial Fourier smear. The one-particle spectrum has no atom at zero energy as $p=0$ is null. Each mass window $[g,g+\epsilon]$ has nonzero projection on some $v_j$ by generation, and smearing near zero momentum detects energies arbitrarily close to $g$. Then for $T=2r$,
$$
 \boxed{\quad
 \begin{cases}
 V_r=\displaystyle\frac{\pi^2}{2(T+1+\coth(g/2))^2}+O_g(T^{-4})
       & g>0,\\[3pt]
 \limsup r^2 V_r <\pi^2/8 &g=0 .
 \end{cases}\quad}                                                     \tag{7}
$$
Thus even on cubes of this bounded aspect, the first two orders decide the edge throughout this class.

### Why the mass selection stays in the spatial box

Let $\mathcal K_0$ be the closed real span of the $v_j$ alone. In the complexified spatial Fourier representation, the closed linear time-zero span is isometric to the closed span of $W_p^{1/2} v_j\widehat\varphi(p)$ with spatial smears $\varphi$, using $d^3p/(2\pi)^3$. Denote the latter projection by $P$. A time-one reading of species $j$ and real smear $\varphi$ has conditional mean on the slice represented by $P u$ where
$$
                 u(p)=W_p^{1/2}e^{-\Lambda_p}v_j\widehat\varphi(p).
$$
Indeed the cross covariances give this projection, and the Gaussian orthogonal residual is independent of the slice. The reflected time-minus-one reading gives the same predictor. Their raw cross covariance is $\|u\|^2$. Conditional independence implies $\|u\|^2=\|P u\|^2$. Only this identity at one lag and one nonzero smear for all species is needed.

Choose such a smear. Approximate $u$ by the linear slice span and take an almost everywhere convergent subsequence. At each $p\ne0$ the operator $W_p^{1/2}$ is bounded and boundedly invertible. Thus for almost every $p$ with nonzero smear transform, $e^{-\Lambda_p}v_j\in\mathcal K_0$ (take the real part after division). Fix one such $p$ simultaneously for the countable list. The space $\mathcal K_0$ is invariant and hence reducing for the bounded self-adjoint $e^{-\Lambda_p}$. Its multiplier is strictly monotone in the mass, so $\mathcal K_0$ reduces every mass projection. Generation gives $\mathcal K_0=\mathcal K$.

Now for any **fixed local** smooth smear $\psi$, replacing $v_j$ by a vector error $u_0$ costs raw squared norm at most
$$
       \|u_0\|^2\int \max(1,1/|p|)\,|\widehat\psi(p)|^2\,\frac{d^3p}{(2\pi)^3}.
$$
This follows from the formula for $W_p$. Consequently every mass vector is approximable using that same spatial smear, without the nonlocal plane predictor in the actual test. Time samples are obtained from one-sided temporal smears by continuity. Taking unit vectors in the window $[g,g+\epsilon]$ and sending $\epsilon$ down to zero at each fixed box recovers the pure mass-$g$ covariance for any finite list of such samples, up to a common positive factor, by this integrable domination.

For $g>0$ use exactly the spatially localized smear and time weights of CQ284 §2 at mass $g$, giving the upper of (7). Its lower is CQ284 (1). For $g=0$ use the last control of OV283. Namely, the spatial smear at scale $r$ gives the same normalized massless covariance after rescaling time by $r$. The cosine taper $w(t)=\cos(\pi t/2)$ on $[-1,1]$ has derivative squared cost strictly below $\pi^2/4$ times its variance, since $w''+(\pi^2/4)w$ consists of two positive endpoint masses and the smeared covariance is strictly positive. The temporal shift becomes $1/r$, so the half squared difference has the strict deficit in (7). Finite samples approximate this taper at each fixed $r$ before taking $r$ large. No species selection uniform in $r$ is required.

### Sources and decision

Compare Palle Jorgensen and Feng Tian, [Lemma 5.6 and its proof, Example 5.10](https://arxiv.org/pdf/1705.05262#page=22), for factorization through a present projection under the Markov property. Here equality of the two norms is derived directly and used with strict monotonicity in mass. The default code and open PR searches for slice Markov Gaussian and Clark Wilson gave no hits. Mass projection Gaussian returned no code and open PR material including [#10114](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10114) on the separate construction problem.

**Decision.** For the general all-family completion use (1), even at strides growing more slowly than $\log\log k$. For a converse on the fixed stride test the second inverse moment in (6a) on even Wilson readings of bounded duration and increasing spatial size. The Gaussian comparison (7) needs both its mass representation and the slice identity. Neither follows here for an interacting Wilson limit. The Wilson excess upper, total identification and unselected vacuum remain open.
