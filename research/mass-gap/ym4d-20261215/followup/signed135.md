# GS135. Returning one link after conditional row resampling

21 December 2026 UTC. Same-family working proof. The integrated signed response of [ST134](stopped134.md) has an upper involving only **one** circle with the previous links pinned, no opposite pins and no observed strip. The return in this upper is at a randomized number of sweeps, quadratic in the separation. It suffices to control its average on actual links. There is a proof on a massive Gaussian field, and a gapped obstruction to inferring the bound merely from a good transfer spectrum.

## 1. A finite Wilson bound

Use the full pure isotropic four-dimensional Wilson SU(2) transfer $R=T_s/\|T_s\|$ of ST134, even spatial side $s\ge4$, face action $\beta(1-\operatorname{ReTr}U_f/2)$ with $\beta>0$, time links integrated, gauge projection, probability Haar and both spatial half weights. Use the ordinary circle of length $n$ divisible by four, antipodes $Y,X$ at $0,n/2$, and any deterministic link order in $Y$. Choose a positive integer stride $a$ with $D=n/a$ divisible by four, $D\ge8$. Keep every $a$th row using the **actual** $R^a$ between neighbors. This preserves both antipodes. At each current link $U=Y_i$, condition only on its strict prefix $z$ in $Y$. Write $h(u)$ for its Haar density and $f_X(u)$ for its density given also $X$.

In the retained circle call the even and odd rows $E,O$. At fixed $z$ use one sweep
$$
                 O'\mid E,\quad E'\mid O',z .
$$
Each half resamples whole rows independently given their neighbors. Let $K$ be this Markov operator on the conditional $L^2(E)$, and $k_t(u,w)$ the Haar density of $U_t=w$ when $E_0$ has its equilibrium conditional law given $U_0=u,z$. Subscripts count sweeps. Define
$$
 H_t(z,u)=k_t(u,u)/h(u)-1,\qquad H_t(z)=\int h(u) H_t(z,u)\,du .
$$
These quantities are nonnegative for $t\ge1$. For integers $b,L\ge1$ with $b+L\le D/4$ put
$$
 W(z,u)=L^{-4}\sum_{j,k=0}^{L^2-1}H_{2b+j+k}(z,u),\qquad
 B_i(z)=\int h(u)\min\{1,c_*W(z,u)\}\,du,\qquad
 c_*=[2(1-e^{-1})^2]^{-1}.
$$
Here $b,L$ or the stride may even depend measurably on $z$. With $v_i=\int (f_X-h)^2/[2(f_X+h)]$ and $C_n=E[1\wedge\sum_i v_i]$ on the ordinary circle,
$$
 \boxed{\quad E[v_i\mid z]\le B_i(z),\qquad
 C_n\le\min\left\{\sum_i E B_i,\ 2E_Y\left[1\wedge\sum_i B_i\right]\right\}.\quad}       \tag{1}
$$
Thus it is enough at $n=M\sim Am$, $s=2M$ to put the first sum below $1/550$, or the clipped mean below $1/1100$. By ST134 (3) and [DL133 §§1–2](delay133.md) this controls all levels on finite periodic cubes of side at least $2M$ and the specified centered phase completion at every prior wait, on those inputs. With $b,L$ proportional to $D$ only sweep counts between order $D$ and order $D^2$ occur.

**Proof.** $K=P_E P_O P_E$ on even functions with the conditional expectations in the pinned circle. Thus $0\le K\le I$. Let $Q_X,Q_U$ be the two conditional expectation projections there. For $0\le r<D/4$,
$$
                     Q_X K^r Q_U=Q_X Q_U .                         \tag{2}
$$
Indeed, applying the alternating conditional expectations to a function of $U$ propagates dependence by at most one retained time step per half sweep. The update of all even rows may be restricted to the even rows on which the function then depends, by conditional independence. These do not include $X$ at any update used in (2). Every such restricted update, like an odd update, preserves the pairing with any function of $X$ by conditional expectation. The fixed pins are never resampled. This proves (2) for all square-integrable functions by contraction.

For $x=\cos^2\theta$, $0\le\theta\le\pi/2$, define
$$
 P(x)=x^b\left(\frac{\sin L\theta}{L\sin\theta}\right)^2,
 \qquad A(x)=x^b L^{-2}\sum_{j=0}^{L^2-1} x^j.
$$
The squared sine ratio is a polynomial in $x$ of degree $L-1$ by the sine recurrence and parity. $P(1)=1$ and $\deg P<D/4$. On $[0,1]$,
$$
 0\le P(x)\le x^b\min\{1,1/[L^2(1-x)]\}
                      \le A(x)/(1-e^{-1}).                       \tag{3}
$$
Use $|\sin L\theta|\le L|\sin\theta|$, $x^{L^2}\le e^{-L^2(1-x)}$ and the chord of $1-e^{-t}$. For centered $g(U)$, (2), contraction and spectral calculus give
$$
             \|Q_Xg\|^2=\|Q_XP(K)g\|^2
                    \le (1-e^{-1})^{-2}\langle g,A(K)^2 g\rangle .
$$
Take $g$ the indicator of a ball about $u$ divided by its conditional probability, minus one. Shrink the ball to get
$$
             E_{X\mid z}[(f_X(u)/h(u)-1)^2]
                          \le (1-e^{-1})^{-2} W(z,u).              \tag{4}
$$
Indeed $\langle g,K^t g\rangle$ tends to $H_t(z,u)$, giving its nonnegativity too. Conditional densities are continuous and strictly positive at finite Wilson geometry. For general densities the same bound holds almost everywhere by differentiation and Fatou when the return ratios have continuous kernels, as in the Gaussian case below.

At each $u$, $r=f_X(u)/h(u)$ has mean one over $X\mid z$, so $E[(r-1)^2/(2(r+1))]\le\min(1,E[(r-1)^2]/2)$. Integrate. To obtain the clipped bound stop before the first link whose inclusion would make the cumulative $B$ exceed one. Each included index is selected by $z$ alone, hence costs at most its expected $B$. The remainder costs at most the probability of crossing, bounded by the clipped mean. In particular the price of an exceptional set of complete histories in this latter mean is just its probability.

The sign in the same-period version of [WS133 (2)](score133.md) stays integrated throughout. Equation (2) injects a signed polynomial **before** taking a norm. Expanding its coefficients in absolute value would lose (3). No spectral gap of the resampling chain or uniform all-prefix bound was used.

## 2. A bounded return read and a Wilson cancellation

Drop only the inner clipping in (1). At a true $z$, choose $u$ from Haar, pin $U_0=u$ for the initial draw only, and take the two independent uniform indices forming the sweep count. At the final even update draw its Wilson bridges including time links. Read at $u$ the normalized one-link conditional density $\phi(u)$ from the six incident faces of that final field, ignoring the actual final $U$. Then
$$
         E[\phi(u)-1\mid z]=L^{-4}\sum_{j,k=0}^{L^2-1}H_{2b+j+k}(z).
                                                                    \tag{5}
$$
The inner ratio has canceled in this integral. The absolute read is bounded by $1+25(1+6\beta)^{3/2}$ by ST134 §3. For the whole sum multiply by $N=3s^3$ at a uniform index. Thus $O(N^2 (1+\beta)^3/\delta^2)$ independent trials suffice for fixed confidence at additive precision $\delta$ by Chebyshev. Each needs an initial true history, a conditioned initial draw and $O(D^3)$ conditional one-row draws with adjacent bridges. Drawing a central row and both bridges between retained neighbors by product Haar rejection costs at most $e^{24\beta a s^3}$ proposals in mean by the face range, and an ordinary or pinned initial circle at most $e^{12\beta n s^3}$. The field draws retain exponential cost bounds. The clipping in (1) is **after** conditional averaging at fixed $u$.

For a spanning tree grown first, every new tree link has $H_t(z,u)=0$ for all $t\ge1$. A vertex gauge at its new endpoint in row zero preserves the prefix and every odd row and acts transitively on the link, so its last conditional law is Haar. For any closing link one can truncate (5) to a region $S(z)$ by using $|S|\phi(u)-\mathbf1_{\{U\in S\}}$ with $u$ uniform there and $U$ the true-history link. This estimates $\int_S hW$. The omitted part of $B_i$ costs only $\Pr(U\notin S\mid z)$. Thus the three seed and triangular order of [CP110 §§2–3](period110.md) gives, at $\beta\ge2$ and $\log\beta=O(ns^3)$, order $(1+\ell)^{3/2}$ absolute reads on triangular links and total tail $O(N e^{-\ell/2})$ by taking the known closing plaquette cost at most $\ell$. For $s\ge\beta$ the three winding seeds placed before any triangular link cost $O(e^{-cs/\beta})$ together by CP110 (3a). Its uniform convolution bound applies at the last even update given the neighboring rows. The tree gauges still fix those rows, so only the earlier based products need stay pinned in the loop argument. This cancellation and the cutoff do not bound the late returns on the retained region.

## 3. Why the number of links is affordable in a massive control

Take the ordinary real Gaussian field with precision $-\Delta_{\rm lat}+\mu^2$ on the same torus, $s=2n$, $0<\mu\le1$, $s\mu\ge1$. Read the $s^3$ individual coordinates of $Y$ in **any** order. With $b=L=\lfloor D/8\rfloor$, uniformly for all admissible strides,
$$
                \sum_i E\int h(u) W(z,u)\,du\le C/(n\mu).         \tag{6}
$$
Thus even the unclipped return suffices at $\mu=g/m$ for sufficiently large fixed $Ag$. We prove this on the resampling side without substituting the known physical trace.

On a spatial Fourier mode $k$ define
$$
 2\cosh w=2+\mu^2+4\sum_{\nu=1}^3\sin^2(\pi k_\nu/s).
$$
The retained precision has diagonal block $D_0$ with multiplier $2\sinh w\,\coth(aw)$ and neighboring blocks $-\sinh w/\sinh(aw)$. Indeed the conditional mean on an interval with endpoint values $x,y$ at distance $a$ is $[\sinh((a-j)w)x+\sinh(jw)y]/\sinh(aw)$ at $j$, by the second-order recurrence. Substituting both neighbors at a retained site gives the stated Schur complement.

Multiply each retained row by $D_0^{1/2}$. The diagonal blocks are now identity and the even-to-odd off-diagonal block is $-J$. Before any pins, $B=JJ^*$ has norm on mode $k$ at most $\lambda_k=\operatorname{sech}^2(aw)$, since each of the two neighboring entries has magnitude $1/(2\cosh(aw))$. With the first $i-1$ sites pinned, translate to the conditional means. The remaining even coordinates lie on a subspace $V_i$ of allowed fluctuations. Write $B_i'$ for the orthogonal compression of $B$ there. The even marginal has precision $I-B_i'$ and the conditional sweep mean on even variables is $B_i' E$, by completing squares in the two half updates. The next site is a multiple of a unit linear form $v$ on $V_i$, with $V_{i+1}=V_i\cap v^\perp$. The lag correlation of this site is
$$
 r_i(t)=\frac{\sum_{\ell\ge t} v^*(B_i')^\ell v}
                  {\sum_{\ell\ge0}v^*(B_i')^\ell v}.
$$
For bivariate normal standardized variables of correlation $r$, integrating the conditional density on its diagonal gives $1/(1-r)$ by changing variables to $(1-r)u$. Hence $H_t(z)=r_i(t)/(1-r_i(t))\le C r_i(t)$ for $t\ge1$. Indeed $1-r_i(1)$ is the ratio of the site's variance conditional also on the odd rows to its variance given the prefix. The numerator is at least $1/(8+\mu^2)$ by conditioning even on every other microscopic site. The denominator is at most the free site variance, uniformly bounded by summing $(\mu^2+c|k'|^2/s^2)^{-1}/(ns^3)$ over centered four-dimensional frequencies $k'$, using $s\mu\ge1$ at zero.

Here the pins can be summed **before** a spatial estimate. For $j\ge1$ put $d_j=\operatorname{Tr}[(B_i')^j]-\operatorname{Tr}[(B_{i+1}')^j]$. Interlacing gives $0\le d_j\le1$. The cofactor formula gives
$$
 \sum_{\ell\ge0}z_0^\ell v^*(B_i')^\ell v
   =\frac{\det(I-z_0B_{i+1}')}{\det(I-z_0B_i')}
   =\exp\!\left(\sum_{j\ge1}d_j z_0^j/j\right).
$$
Normalize at $z_0=1$. This is the probability generating function of $T_i=\sum j N_j$ with independent Poisson counts of means $d_j/j$. In particular $r_i(t)=\Pr(T_i\ge t)$. Therefore
$$
 \sum_{t\ge1} t H_t(z)
 \le C E[T_i(T_i+1)]
 \le C'\sum_{j\ge1} j d_j ,                                       \tag{7}
$$
since $\operatorname{Var}T_i=\sum j d_j$ and $(\sum d_j)^2\le2\sum j d_j$ by ordering pairs. Summing over the sites leaves the trace difference between the original matrix and its compression after deleting the whole time-zero slice. That deletion has rank one per spatial frequency so the difference at power $j$ is at most $\sum_k\lambda_k^j$. At lag $t$ the number of contributing pairs in $W$ is at most $t$. Consequently the left side of (6) is at most
$$
 C L^{-4}\sum_k\frac{\lambda_k}{(1-\lambda_k)^2}
 \le C' (La)^{-4}\sum_k(\mu^2+|k|^2/s^2)^{-2}
 \le C'' n^{-4}s^3/\mu .
$$
Use $\cosh^2 x/\sinh^4 x\le C x^{-4}$, $w^2\gtrsim\mu^2+|k|^2/s^2$ on centered frequencies and sum shells split at $s\mu$. This proves (6).

## 4. Hidden levels and false alarms

* The massless Gaussian with its spatial zero mode deleted on the same cube can be read by any independent real coordinates of each constrained row. Its lowest oscillator has $nE\to\pi$, so ST134 (1) forces $C_n>1/550$ eventually. A single added binary level of physical energy tending to zero at $n\sim Am$ forces $\liminf C_n\ge (1-1/\sqrt2)/6$. Thus (1) cannot certify either model when all gates are included. In fact if the extra factor has the symmetric binary stochastic transfer with second eigenvalue $r$, its antipodal correlation is $2r^{n/2}/(1+r^n)$. As $r^n\to1$, (2) and contraction imply that the same-link correlation at every fixed multiple of $D^2$ sweeps tends to one. To see this, apply $\|Q_Xg\|^2\le\langle g,P(K)^2g\rangle$ to its unit sign with $L=\lfloor D/8\rfloor$. If $D\to\infty$, the spectral measure must concentrate at $D^2(1-x)\to0$. For $L\theta$ bounded away from zero on $[0,\pi/2]$, the sine ratio in (3) stays below one in modulus by a fixed margin, by the sinc limit on compact intervals and $|\sin\theta|\ge2\theta/\pi$ farther out. For bounded $D$ use $b\ge1$. Integrate $x^{O(D^2)}$.
* The inner clipping in (1) matters. Take a positive binary transfer proportional to $\left(\begin{smallmatrix}1&h_0\\h_0&e^{-g/m}\end{smallmatrix}\right)$ with $h_0=e^{-m^2}$, normalized by its Perron value. Its physical gap tends to $g>0$. At $n\sim Am$ all but $O(2^n h_0^2)$ mass is on the two constant paths, the rarer of limiting probability $q=e^{-Ag}/(1+e^{-Ag})$. A conditional redraw of one parity given the other changes the common bit with probability at most twice the nonconstant mass in equilibrium, since two different constant fields cannot share that other parity. A union bound suffices through $O(n^2)$ sweeps. Thus $H_t(z)\to1$ for this one gate, but $B_1\to q+(1-q)\min(1,c_*q/(1-q))$ when $q<1/2$. This can be arbitrarily small.

**Even the clipped comparison can fail for a gapped family.** Let $q$ now be a prime growing faster than $n^4$, with $20\mid n$. On the $N_q=q^2+q+1$ one-dimensional subspaces in $\mathbb F_q^3$ put $A_{xy}=\mathbf1_{\{x\perp y\}}$ for the ordinary dot product. Each such line has $q+1$ orthogonal lines, counting a possible self-loop, and distinct lines have exactly one common orthogonal line by dimension. Thus $A^2=qI+\mathbf1\mathbf1^*$. With $d=\lceil\sqrt q\rceil$, $\Pi=\mathbf1\mathbf1^*/N_q$, take the positive-entry PSD stochastic transfer
$$
          R=(1-1/q)(A+dI)/(q+1+d)+\Pi/q .
$$
Its nonconstant eigenvalues are at most $3/\sqrt q$, so its excited heat is at most $N_q(3/\sqrt q)^n$. Yet with unit stride, the first gate testing membership of $Y$ in any half of the alphabet has $B_1\to1$.

Indeed in a stationary two-step walk the endpoints are equal or adjacent with probability $O(q^{-1/2})$. Expand $(A+dI)^2=(q+d^2)I+2d A+\mathbf1\mathbf1^*$ and include the $O(1/q)$ uniform component. The same upper holds on the circle since $R^{n-2}(x,y)=(1+o(1))/N_q$ uniformly. For distinct nonadjacent endpoints, without the uniform component the two-step bridge has a unique midpoint and the two-step transition probability is $(q+1+d)^{-2}$. Given those endpoints the conditional probability of using a uniform step is still $O(1/q)$ by comparison to that denominator. Thus a single equilibrium sweep changes the initial site with probability $O(q^{-1/2})$. Through $O(n^2)$ sweeps the chance of any change tends to zero. The balanced gate has probabilities $1/2+o(1)$, so $H_t(z,u)\to1$ for both values, giving the claim. This control uses an arbitrary first binary gate, to which the same projection proof applies.

For stride five, $R^5(x,y)=N_q^{-1}(1+O(q^{-1/2}))$ uniformly since its nonconstant norm is at most $(3/\sqrt q)^5$. Every bridge midpoint density relative to uniform is then $1+O(q^{-1/2})$. For the entire site read in one gate, $H_1=O(1/q)$ because its diagonal excess is the integral of the conditional density variance given odd rows divided by its marginal density, by conditional independence. All later returns are smaller by $0\le K\le I$. The full read passes. This example tests resampling in a discrete model. It supports varying a short stride before rejecting an upper on dynamical grounds.

**Search and decision.** David Gosset and Yichen Huang, [Correlation Length versus Gap in Frustration-Free Systems, (9)–(12)](https://arxiv.org/pdf/1509.06360), use a polynomial inside a finite propagation identity. Here (2) is proved directly, and (3) replaces a gap input by a positive mean over finite lag returns. Targeted main and open-PR searches for Chebyshev and Gibbs correlation, and a scan of the branch handoffs for prior resampling, yielded no further bound used here. Compare [CP110 (1)](period110.md) for a diagonal trace on a different circle. [Finite checks](signed135.py) test the correlation identity, the signed polynomial, the pin compression and the bad bridge. Next test the actual Wilson returns in (1) for several short strides. On the unclipped route with fixed $a,b,L$ it suffices to show $\sum_i E\sum_{t=2b}^{2b+2L^2-2} tH_t(z)\le L^4/(550c_*)$, by counting pairs as in (7). An analogue of the Gaussian compression for Wilson remains open. No physical Wilson seed, interacting identification or independent verification follows here.
