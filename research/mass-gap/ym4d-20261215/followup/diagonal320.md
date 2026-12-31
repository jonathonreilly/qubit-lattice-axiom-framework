# DT320. Two sharp diagonal tests, including one prescribed Wilson row

31 December 2026 UTC. Working argument and [finite controls](diagonal320.py). This strengthens [SL319 (13)](labels319.md) and gives a conditional single-row test directly on an ordinary Wilson circle. The required physical bound remains open. No independent or formal verification.

## 1. All linear diagonal tests

Let $W\ge0$ be a positive semidefinite trace-class operator of Hilbert–Schmidt norm one. Use any fixed coordinate basis, or the Haar kernel version below. Write
$$
 p_i=\lambda_i(W)^2,\quad P=\sum_i p_i^2,\qquad
 E(d)=\sum_j[(W^2)_{jj}-d W_{jj}]_+,\quad d\ge0 .
$$
This is the best value of $m-da$ with $m=\operatorname{Tr}J W^2$, $a=\operatorname{Tr}J W$, $0\le J\le I$ diagonal. The denominator defining $W$ is never changed. For $5/9\le\tau<1$ put
$$
 x=(1+\sqrt{2\tau-1})/2,\quad y=1-x,\quad r=\sqrt\tau,\quad
 A=\sqrt x+\sqrt y,\quad d_*=\frac{1-r}{A-\sqrt r},\quad c_*=1-d_* A .
$$
Then the sharp upper envelope over this class is
$$
 \boxed{\qquad P\le\tau\quad\Longrightarrow\quad
 E(d)\le\max\{1-Ad,\ r-\sqrt r\,d,\ 0\}\quad(d\ge0).\qquad}          \tag{1}
$$
It suffices to check for a violation at **two** values, $d_*$ and $\sqrt r$, since $E$ is convex, $E(0)=1$ and it decreases. At $.79$ these tests ask for $E(d_*)>c_*$ with $d_*\simeq.326042$, $c_*\simeq.581436$, or for *any* positive excess at $d=\sqrt r\simeq.942772$. A rare coordinate can settle the second test. Any approximation must pay for the actual excess.

**Proof.** Taking the positive part after summing the spectral contributions can only decrease the answer. Thus $E(d)\le\sum_i f_d(p_i)$, $f_d(s)=(s-d\sqrt s)_+$. Each $p_i\le r$ if $P\le\tau$, so $E(\sqrt r)=0$. It remains to check $d=d_*$. Since $x\ge2y$, $r-x=y^2/(r+x)$, and
$$
 d_*=\frac{y-(r-x)}{\sqrt y-(\sqrt r-\sqrt x)},
 \qquad \tfrac34\sqrt y<d_*<\sqrt y,
$$
we have $y<(3d_*/2)^2$. For the upper inequality use $(r-x)/(\sqrt r-\sqrt x)=\sqrt r+\sqrt x>\sqrt y$. The lower follows by enlarging the denominator to $\sqrt y$.

Write $f=f_{d_*}$. If all $p_i\le x$, the vector $(x,y,0,\ldots)$ majorizes them and $f$ is convex, including the kink at $d_*^2$. Explicitly the sums of $(p_i-t)_+$ for $t\ge0$ are bounded by $(x-t)_++(y-t)_+$ by taking suprema of the first $n$ partial sums minus $nt$, including $n=0$. Integrate against the nonnegative second derivative measure of $f$. Hence $\sum f(p_i)\le f(x)+f(y)=c_*$. Otherwise take $u=\max p_i\in[x,r]$, $v=\sqrt{\tau-u^2}\le y$. The remaining entries have sum of squares at most $v^2$, so their $f$ sum is at most $f(v)$ since $f(s)/s^2$ is nondecreasing through $y$. This follows by differentiation on its positive part, and $v=0$ is immediate. While $v>d_*^2$,
$$
 \frac{d}{du}[f(u)+f(v)]
 =1-\frac{d_*}{2\sqrt u}-\frac uv\left(1-\frac{d_*}{2\sqrt v}\right)
 < 1-\frac u{2v}\le0 .
$$
Else $f(u)+f(v)\le f(r)=c_*$. This proves (1) by interpolation in $d$.

For $0\le d\le d_*$ the diagonal square weights $(x,y)$ attain the bound. On the second segment take $u\uparrow r$ from below and split $1-u$ into $N$ equal entries with $(1-u)^2/N\le\tau-u^2$. Then $P\le\tau$ and the value tends to $r-\sqrt r\,d$. Thus a competing level and a diffuse tail give distinct constraints. Sharpness is over general positive semidefinite matrices. It is not a claim about Wilson spectra.

### Comparison and strict gain

If the right side of SL319 (13) is $>\tau$, then $m>\sqrt r$ and
$$
 a<A(m)=m\sqrt{1+w(m)},\qquad w(m)=\sqrt{2-2\tau/m^4}.
$$
Now $A'(m)=(1+2/w(m))/\sqrt{1+w(m)}$ decreases to $A'(1)>1/d_*$. Indeed setting $w=w(1)$ one has $A=A(1)$ and $d_*=w(A+\sqrt r)/(2(1+r)+w)$. The inequality reduces to $2+w>2A\sqrt r$, true by squaring. Thus $m-d_*a>1-d_*A$. This includes any adaptive selector satisfying the old strict test.

At $\tau=.79$ take diagonal squared weights $.9$ and $1000$ copies of $.0001$. Then $E(d_*)\ge f(.9)>f(r)$ whereas every old passing selection would need $m>.94$, hence over $400$ units of selection on the small entries and $a>4$, impossible. Both conclusions persist under a sufficiently small strictly positive rank-one addition and Hilbert–Schmidt renormalization, by compactness of the selector cube.

For the short-circle table of SL319 use even $k$, $W=M^k/\|M^k\|_{\rm HS}$ and $\tau=(.79^{1/4}+2d_k)^4<1$. Here $d_k$ is SL319's approximation error. Either strict violation gives $Z_{2kb}/Z_{kb}^2>.79$ by SL319 (10). Only the complete matrix powers enter. This statement uses the premises of that comparison, including independent validations if estimated.

## 2. A single complete row on the true transfer

Use four-dimensional pure isotropic Wilson SU(2), probability Haar, action $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face, periodic spatial side $s\ge4$, $0<\beta<\infty$, both spatial half actions and integrated time links. Write $R=T/\|T\|$ on the entire invariant space, extended by zero on the complement, $Z_t=\operatorname{Tr}R^t$. At even $t\ge4$ put $W=R^{t/2}/\sqrt{Z_t}$. On the ordinary period-$t$ circle the two opposite spatial rows have joint Haar density $p(u,v)=W(u,v)^2$ with common marginal $\mu(u)=(W^2)(u,u)$. In particular $W(u,u)=\sqrt{p(u,u)}$. All densities are the canonical continuous versions at finite parameters.

The proof of (1) works for the integral of $[\mu(u)-d\sqrt{p(u,u)}]_+$ by integrating the spectral expansion with weights $|\psi_i(u)|^2$. For $t$ divisible by four expand the half columns by Parseval and glue. For other even $t$ the diagonal expansion of $R^{t/2}$ follows by pairing columns of the two adjacent positive integer lengths whose sum is $t/2$. Nonzero eigenfunctions have continuous representatives by the integral equation. With $P=Z_{2t}/Z_t^2$ one has the **pointwise** bound
$$
 \boxed{\qquad  P\ \ge\ D(u)^{-2},\qquad
 D(u)=\frac{p(u,u)}{\mu(u)^2}
      =\frac{\operatorname{Tr}T^t\, T^{t/2}(u,u)^2}{T^t(u,u)^2},
 \qquad u\text{ arbitrary}.\qquad}                                    \tag{2}
$$
Indeed $\mu(u)\le\|W\|W(u,u)$ and $P\ge\|W\|^4$. At $\tau=.79$ it suffices to exhibit **one** row with $\log D(u)<-\frac12\log(.79)$. This is the second breakpoint. The density is for a *complete* row. The constant coarse event would always give $D=1$. The bulk partition in (2) is indispensable.

At the identity row, spatial translations and cubic symmetries fix the row, so only their simultaneous fixed subspace contributes to the pinned kernels by orbit averaging. The full trace in (2) still charges all omitted directions. No smallness of the remaining invariant channel follows from this symmetry.

## 3. Resolving the pin one link at a time

Take $4\mid t$. In some order fix identical prefixes of the two opposite rows. At a given prefix let $m$ be the conditional density of the next link when **only the first** prefix is imposed. With **both** prefixes imposed let $q$ be the joint density of the two next links and $h$ its common marginal. Condition also on the two bisecting rows at times $t/4,3t/4$, denoted together by $Y$. The two halves are then independent and have identical next-link densities $h_Y$ by reflection of the Wilson action. Thus $q(v,v)=E h_Y(v)^2$ and $h(v)=E h_Y(v)$. Define
$$
 I=\int\frac{\operatorname{Var}(h_Y(v))}{h(v)}\,dv,\qquad
 J=\int\frac{(m(v)-h(v))^2}{h(v)}\,dv .
$$
Moving to the enlarged prefix multiplies its version of $D$ by $q(v,v)/m(v)^2$. Choose $v$ minimizing this ratio. Since its mean with weight $m^2/h$ is $(1+I)/(1+J)$ after normalization, there is a complete row with
$$
                 \log D(u)\le\sum_e\big[\log(1+I_e)-\log(1+J_e)\big].    \tag{3}
$$
Each term uses the preceding chosen values. No independence across links is assumed. Strict positivity and continuity permit this recursion even at measure-zero pins. The difference between the one-sided and two-sided prefix laws can help.

The first $s^3-1$ terms vanish when a spanning tree is read first. At each step a gauge rotation constant on one current component and identity on the other preserves the fixed links and the bisecting rows if the earlier tree links were set to identity. This makes even $h_Y$ uniform, so one may choose the next tree link to be identity. For the remaining $2s^3+1$ links, $1+I\le C(1+\beta)^{3/2}$ uniformly in all earlier pins. Indeed restoring all temporal links gives a mixture of single-link densities proportional to $\exp(v\cdot a)$ on the unit three-sphere, $|a|\le6\beta$ by the six staples. The ball of angular radius $(1+|a|)^{-1/2}$ at a maximizer has Haar mass at least $c(1+|a|)^{-3/2}$ and exponent loss at most $1/2$. Hence $h_Y\le C(1+\beta)^{3/2}$ and $E h_Y^2\le C(1+\beta)^{3/2}h$. This crude bound still costs the spatial volume. The sufficient **signed sum** is below $-\frac12\log(.79)$, about $.118$, at one physical aspect. In a sign model with persistent parity and fresh independent uniform rows given their parity, every prefix short of the last link is independent between rows but the last factor retains the whole cost. See the runner.

## 4. Discrimination, costs and decision

With $s=2t$, $t/m_{\rm cut}\to B_*>0$, $m_{\rm cut}$ the inverse spacing, the compact implication uses [SD311 (1)](drift311.md) and [UD311](unique311.md) on their inputs. At each sufficiently large cutoff, the indicated purity would give $\|R^h v\|\le e^{-ch/t}\|v\|$ on the entire centered space at every larger cubic side. Apply it also to each normalized survivor after any wait. Take stationary time first, space at fixed cutoff next, then the continuum limit on a total interacting match including constants, removing an initial positive delay last. These premises are outstanding. On a growing box at $t/m_{\rm cut}\sim C_*\log(s/m_{\rm cut})$, (2) gives $\log Z_t\le\log D(u)$ by $\|W\|=1/\sqrt{Z_t}$. Thus a sublinear power budget on this single pin suffices for [GA30.5](activation30.md#limits-and-discrimination), which still has separate matching and zero-sector obligations.

For a symmetric reset sign of one-step persistence $\rho$, $D=(1+\rho^{t/2})^2/(1+\rho^t)$ at both pins. With $\rho=e^{-1/m_{\rm cut}^2}$ it tends to two. With $\rho=e^{-1/m_{\rm cut}}$ it tends to one as $B_*$ increases after the scaling limit. Even with a vanishing stationary sign mass the collapsing case has $Z_t\to2$ and cannot pass at any pin. The six first real massless Bose oscillators at the compact aspect have $P=\tanh(\pi/2)^6<.61$, ruling out both violations of (1) and every passing pin. The growing collection fails GA30.5. A single collapsing sign still passes the latter log budget.

Independent replicas multiply $D$ at a product pin, hence add their log costs exactly. With a shared conditioning variable the diagonal involves the second moment of $h_Y$, not the square of its mean. Replacing the former by the latter sets every $I$ to zero, including on the parity control. Continuous point sampling needs density or exact conditional integration and separate error bounds. Even for an atom of mass $p_0$ one sufficient count of independent indicator draws is $\lceil1/(\eta\epsilon^2p_0)\rceil$ for relative error $\epsilon$ at failure probability $\eta$ by Chebyshev. Repeated draws at fixed $Y$ are not fresh outer samples.

**Decision.** Pursue (3) with the negative term retained, or (2) at a symmetry-fixed row using a full trace bound. The envelope removes the near-unit selected mass premise. It leaves a Wilson problem in conditional responses at separation $t/4$, especially near the end of the prefix. The parity example rules out inferring a total from early links alone. A conditional success at the specified scales would still need nontrivial matching. No inference to other gauge groups is made.

