# CR52. A single marked observation at the middle of a Wilson circle

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, critic52. Same-family exploratory argument from [HS51](static51.md), [BP51](bridge51.md), [TN51](tensor51.md) and [the previous comparison](sources51.md). Two alternatives give the same heat estimate. One uses the stationary component inequality. The other tests the loss of information under **one** independent Gaussian observation on the actual tilted path. Neither input has been proved at the needed physical scale.

## 1. The finite comparison

Use the ordinary four-dimensional isotropic pure Wilson SU(2) model, positive inverse coupling, probability Haar, half trace, even periodic spatial side $n\ge4$, spacing $a$, physical side $L=na$. Use stationary time first and the actual raw pair, Perron normalization, $P_0,\pi,\Pi,K_s,B_s,h_s,T,Q,A,\rho_\tau$ of HS51 §1, $0\le\tau<1$, $d=1-\tau$. The pressure application uses **all** gauge invariant states. At $j=2s+1$ or $2s+2$, $s\ge1$, set $r=j-s-1$ and take the raw consecutive step with joint density
$$
          K_r(X_0,Y)K_s(X_1,Y)/B_j
$$
relative to the stationary pair times $\pi(dy)$. Expand that step by HS51 (1) with the two independent completions. At the occurrence $W=W_\tau$ next to $X_0$, write
$$
   H=A K_s,\qquad F=QH,\qquad G=T^* K_r,\qquad
   R(dw,dy)=F(w,y)G(w,y)\rho_\tau(dw)\pi(dy)/B_j .
$$
Indeed this is the marginal by conditional independence and $\int FG=B_j$ by $TQA=P_0$ and the commutation of the symmetry projection. For even $j$ this is the first occurrence in HS51, also when the rest of the intervening path is integrated out. For odd $j$ the two integer arcs have equal length. $W$ uses its **private** opposite slice. This differs in general from taking the noisy sum of the actual integer endpoints under the tilt.

Mark $D$ with any kernel from $W$ independently conditional on $W$. Denote by $\mu_z$ the stationary $W$ law at label $z$. Use natural logarithms. Put $\delta_i=h_{i-1}-h_i$ and
$$
  c_j=\begin{cases}
     \log((1+e^{\delta_j})/2), & j\text{ odd},\\
     \delta_j+\log((1+e^{-\delta_{j+1}})/2), &j\text{ even}.
  \end{cases}
$$
Both costs are between zero and $\delta_j$ by monotonicity and log convexity of the trace. Require $\lambda_j\ge0$. In either of the next two cases,
$$
  \boxed{\quad h_j\le b_j+(1+2\lambda_j)c_j .\quad}                 \tag{1}
$$

* In the stationary case use [HS51 (2)](static51.md) on $\mu_z$ with $A_0/d\le\lambda_j$, and $b_j=I_R(D;Y)+E_R b_D$. Labels, constants and noise may change with $j$. Invariant tests suffice even for noninvariant components.
* In the observation case draw $U=W+\sqrt{d/2}\,Z$ with fresh independent standard normal $Z$. It suffices that
$$
 I_R(W;Y\mid D)\le e_j+(1+2\lambda_j) I_R(W;Y\mid U,D),              \tag{2}
$$
with $e_j\ge0$, setting $b_j=I_R(D;Y)+e_j$. The constant label is allowed. This concerns the specified joint distribution alone. The information on the right is the loss upon adding noise, since $U$ comes from $W$.

**Common estimates.** Both $F$ and $G$ are nonnegative kernels of contractions from $L^2(\pi)$ to $L^2(\rho_\tau)$. Against the square root of the product of the two marginal densities of $R$, Cauchy bounds the integral of $\sqrt{FG}$ by one. Jensen for the log affinity therefore gives $I_R(W;Y)\ge h_j$. By the Markov property this information is $I_R(D;Y)+I_R(W;Y\mid D)$.

One has $\|H\|_{\rm HS}^2=B_{2s+1}$ since $A^*A=P_0$. The gain comes from the **other** factor. On the stationary pair
$$
   T^*v(W)=E[(v(X)+v(X'))/2\mid W],\qquad
   \|T^*v\|^2\le\langle v,(I+P_0)v\rangle/2
$$
by exchangeability. Integrate this for $v=K_r(\cdot,y)$ against $\pi(dy)$. It follows that
$$
       \log\frac{\|H\|_{\rm HS}^2\|G\|_{\rm HS}^2}{B_j^2}
      \le \log\frac{B_{2s+1}(B_{2r}+B_{2r+1})}{2 B_j^2}=c_j.          \tag{3}
$$
The unmarked contraction on $G$ alone costs $\delta_j$. Its ratio to this bound tends to two at small positive drops for odd $j$, and for even $j$ if also $\delta_{j+1}/\delta_j\to1$. A fixed two-level spectrum $B_j=1+x^j$, $0<x<1$, has limiting even ratio $1/(1-x/2)$ instead.

**Stationary proof.** Fix $z,y$. Put $m=\int FG\,d\mu_z$, $u=\int Q(H^2)\,d\mu_z$, $v=\int G^2\,d\mu_z$. In this paragraph $q=2+d/A_0$ is an exponent, $1/p=1/q+1/2$. The conditional density of $W$ under $R$ is $FG/m$ against $\mu_z$. By Jensen, Hölder and [HS51 (4)](static51.md) on the invariant column $H$,
$$
 D_{\rm KL}(R_{W|z,y}\Vert\mu_z)
 \le \frac{p}{p-1}\log\frac{\|FG\|_{p,\mu_z}}m
 \le b_z+\frac{q}{q-2}\log(uv/m^2).
$$
Here the column can be approximated as in HS51 and all input long kernels are strictly positive and bounded at fixed cutoff. Average over $R_{D,Y}$, whose density against the stationary label law times $\pi$ is $m/B_j$. The left side averaged is at least the conditional information. Apply Jensen separately to $u/m$ and $v/m$. Their means are the two squared norms in (3) divided by $B_j$. Since $q/(q-2)=1+2A_0/d$, this proves (1).

## 2. The observation loss has an unconditional upper

In the observation case, with no functional inequality, one has
$$
      \boxed{\qquad I_R(W;Y\mid U,D)\le c_j .\qquad}                  \tag{4}
$$
Let $g(u,y)=(\gamma_{d/2}*H(\cdot,y)^2)(u)$ with $\gamma_b$ the centered normal of covariance $bI$. At each $w,y$ Gaussian reverse hypercontractivity gives
$$
             E[\log g(U,y)\mid W=w]\ge 2\log F(w,y).               \tag{5}
$$
For completeness take the standard normal Ornstein–Uhlenbeck semigroup $V_t$ with correlation $e^{-t}$, and $f(x)=H(w+\sqrt d\,x,y)^2$. For $l=V_t f$, $p=1-e^{2t}/2>0$ the derivative of $\log\|l\|_p$ is
$$
 \frac{(1-p)E[l^{p-2}|\nabla l|^2]+(p'/p^2)\operatorname{Ent}(l^p)}
 {E l^p}\ge0 .
$$
This is integration by parts and the standard Gaussian log-Sobolev inequality on $l^{p/2}$ with $p'=-2(1-p)$. The endpoint $t=(\log 2)/2$ gives (5) by continuity to the geometric mean. Approximate bounded positive inputs bounded away from zero by semigroup smoothing. This is the usual Borell bound. No strengthened symmetry assumption is needed.

Use the stationary law of $(W,D,U)$ times $\pi(dy)$ tilted by $g(U,y)/B_{2s+1}$ as a trial law. Its mass is one and $W,Y$ are conditionally independent given $U,D$. The KL divergence of the extended $R$ to this trial is at least the left side of (4) by the chain rule. By (5) it is at most
$$
     \log(B_{2s+1}/B_j)+E_R\log(G/F)
      \le \log(B_{2s+1}\|G\|_{\rm HS}^2/B_j^2).
$$
The last step uses the actual density $FG/B_j$. Thus (3) proves (4), including when a one-step heat ratio is exponentially large. This proves the second case of (1).

**No improvement in the optimal charge from marking this experiment.** As observed by crreview52, with the stated fresh randomization
$$
 \begin{split}
 I_R(W;Y\mid D)&=I_R(W;Y)-I_R(D;Y),\\
 I_R(W;Y\mid U,D)&=I_R(W;Y\mid U)-I_R(D;Y\mid U).
 \end{split}
$$
Thus (2) always implies its unmarked version with $e'_j=b_j$ and the same $\lambda_j$. Marks may make proving a conditional bound easier. For the channel of [FC52 (2)](forest52.md), both marked quantities on the left are at least $p_{\rm f}$ times their unmarked counterparts, by applying (2) of that note also conditionally on $U$. Even an exceptional long-arc direction receives this protection on a fixed box at the strength of FC52 §3. These conclusions concern the observation test. They do not identify the optimal stationary functional inequality.

This adapts the single-noise test of Shuchen Li and Ilias Zadik, [arXiv 2611.05831v1](https://arxiv.org/abs/2611.05831), [Theorem 3.1 and Lemma 6.2, proof §6.1, (48)–(51), mirror](https://arxiv.cnoctave.top/pdf/2611.05831#page=31). Their general equivalence assumes a log-concave prior and smooth $\Phi$ with $\Phi''>0$ and $1/\Phi''$ concave. The entropy difference for the posterior mean is a Bayes risk. Their (49) uses strong log concavity of the posterior. Here (5) and the specific trial give an upper **only for this family** without postulating that property. No general reverse implication to a Wilson log-Sobolev inequality is asserted. For the Gaussian semigroup convention see also [the discussion of Borell after (52)](https://perso.math.u-pem.fr/fradelizi.matthieu/pdf/cor-fra-lan-2409.05541v1.pdf#page=30).

## 3. Physical time and the first mesh layer

Use a dyadic pair of even periods $J,2J$ on the **same** cube and at the same coupling. Either parity alone suffices throughout a pair. Suppose $\lambda_j\le\alpha j$ with fixed $\alpha>0$ and $b_j\le b$ for the chosen parity in $J<j\le2J$. In the ordered refinement at each fixed physical cube and dyadic pair let $h_J$ be bounded. Then
$$
   h_{2J}\le (2^{-1/\alpha}+o(1))h_J+b+o(1).                       \tag{6}
$$
If only $\lambda_j\le 2\alpha J$ is used, the coefficient becomes $\exp[-1/(2\alpha)]+o(1)$. The charge can also be a weighted sum as specified below. These conditions use more intervening periods than BP51. They require only one marked occurrence at each.

Indeed discard the first $\lceil\sqrt J\rceil+2$ indices. On the remainder $\delta_j\le h_J/\sqrt J$ by convexity. Set $D_j=h_{j-2}-h_j\ge2\delta_j$. From $\log\cosh x\le x^2/2$ both parities satisfy
$$
       c_j\le D_j/4+z_j,\qquad
       z_j=(\delta_j-\delta_{j+1})/2+\delta_j^2/8.
$$
Summed on the remaining indices $\sum z_j\le (1/2+h_J/8)h_J/\sqrt J$. With $k_j=1+2\alpha j$ and $p_j=k_j/(k_j+4)$, (1) gives
$$
       h_j\le p_j h_{j-2}+(1-p_j)b_j+4z_j.
$$
Use $h_J$ at the start and monotonicity if the last index is $2J-1$. On either parity $\sum\log p_j\to-(\log 2)/\alpha$ by a Riemann sum of mesh two. The charge is bounded by $b$ or one may use exactly $\sum_j(1-p_j)b_j\prod_{\ell>j}p_\ell$ on the chosen list. The constant ceiling version uses $k_j=1+4\alpha J$ throughout. This proves (6) without presupposing differentiability of a limiting pressure or estimating the heat at an earlier physical time.

At **any** volume and mesh one can instead use $c_j\le D_j/2$ and $p_j=k_j/(k_j+2)$ with no additive remainder. If the odd list starts at $J+1$, use $c_{J+1}\le h_J-h_{J+1}$ and $p_{J+1}=k_{J+1}/(k_{J+1}+1)$ for that first index, then the two-step rule. The exponent in (6) then halves. The refined exponent cannot be inferred from the Taylor approximation alone on a joint limit with unbounded one-step drops. For instance independent copies multiply each positive drop by the number of copies, and $\log((1+e^x)/2)/x\to1$ for large $x$.

With $t=2Ja$ multiply by $(t/L)^3$. The refined contraction at its own period is $8\,2^{-1/\alpha}<1$ for
$$
                   \alpha<1/3 .
$$
For a common upper time ceiling it is $8\exp[-1/(2\alpha)]<1$ for $\alpha<1/(2\log 8)$. For example $\alpha=1/4$ **at each period** gives $1/2$. Even without small drops, $\alpha<1/6$ at each period gives strict contraction asymptotically. In the ordered cases assume the [BP51 §2](bridge51.md) initial heat bound and normalized charge bounds, here on the stated list or on its weighted charge. Boundedness of each prior heat on the refined fixed box follows inductively or by monotonicity. Apply (6) first at fixed physical sizes, keeping the aspect order of BP51 A or the one pressure representative and family of supported characters of BP51 B. For B take the thermodynamic limit **after** refinement at each pair, then large time. With normalized charges tending to zero the scaled pressure tends to zero on the dyadic list. With BP51 B's other hypotheses its monotonicity and pressure criterion apply. For A the sequence of normalized upper bounds decays, so one sufficiently large fixed cube gives the strict $1/5041$ seed under A's hypotheses. Neither argument constructs the matched fields.

## 4. Controls and scope

On the massless three-dimensional momentum gas with the zero oscillator removed, the positive constant limiting scaled pressure of BP51 §3 contradicts strict contraction and vanishing normalized charges together. A single collapsing bit is different. Let $P=xI+(1-x)\mathbf1\pi$, $x=e^{-aE}$, on signs with $\pi(+)=p\in(0,1)$. For $q=\pi P$ this has precisely a positive one-end factorization with crossing $\exp(\beta X X')$ by taking $4\beta=\log(q_{++}q_{--}/q_{+-}^2)$. Thus the Gaussian comparison applies to this control. At $ja\to t>0$, $E\to0$, its $h_j\to\log 2$ while $j c_j\le jaE\to0$. Either route to (1) at $\lambda_j=O(j)$ must pay at least $\log 2-o(1)$ in the charge. With $D=W$ at $\tau=0$ every component is a point, with zero defect, but the information is at least $h_j$. Even when $p\to0$, the thermal mass of $+$ is
$$
                   \frac{p+(1-p)x^j}{1+x^j}\to\tfrac12 .
$$
Meanwhile bounded centered stationary functions have variance at most $p(1-p)$ times squared oscillation. This bit disappears from bounded stationary predictions in that limit. With $p$ fixed it can give an extra invariant. Either bit costs zero in pressure per volume. Thus the pressure implication alone cannot certify a simple unselected vacuum. Nor does the proof change the BP51 §5 warning on the two coupling schedules.

A uniform positive spectral bound on the **matched** vacuum complement would give the relative norm loss after every wait by spectral calculus. A fixed-time absolute smallness test does not. In a two-level comparison the squared return $(1-\epsilon)e^{-2u}+\epsilon e^{-2uE}$ at fixed $0<E<1$ has the slow decay rate after long waits for every $\epsilon>0$, even though the slow part disappears at each fixed wait as $\epsilon\to0$. In a sequence with $E\to0$ there is no uniform cutoff bound on those ratios. This does not install the disappearing vector in the matched completion. The separate simplicity test of HS51 §4 retains its own heat, matching and bounded-witness assumptions.

**Next obligation.** On the actual matched trajectory prove a stationary component bound with the tilted charge at a single occurrence per period, or bound the loss in (2) from below for that observation. The latter tests an independent fresh Gaussian on a private occurrence, with all conditioning in place. No exact sampler, independent review or formal verification is claimed. [Finite diagnostics](critic52.py) · [output](CRITIC52.txt).
