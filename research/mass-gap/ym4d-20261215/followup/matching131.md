# ER131. Removing invisible states from the rare Wilson return operator

21 December 2026 UTC. Working argument, independent verification open. Use [MP112 §§1,4](match112.md) and [RM130 §§1–4](match130.md) on the volume-first selected phases of isotropic pure four-dimensional Wilson SU(2), probability Haar, cost $\beta_m(1-\operatorname{ReTr}U_p/2)$, both spatial half weights, integrated time transports and the actual Perron divisor. Spacing $1/m$. Take a common free refinement $\omega$ at fixed physical windows, then long physical times. No heat input in §§1–3.

## 1. An exact identity for vanishing exceptional sets

At each cutoff let $R$ be a reversible positive semidefinite Markov kernel with stationary probability $\pi$, let $A$ have mass $a>0$, and write $K_B=1_B R1_B$ using multiplication on both sides. Put
$$
 s_n=\lim_\omega\langle1_A,K_A^n1_A\rangle/a,\qquad
 \Lambda(A,R)=\lim_{\epsilon\downarrow0}\lim_\omega
       \inf_{Z\subset A,\ \pi(Z)\le\epsilon a}\|K_{A\setminus Z}\|_{2\to2}.
$$
Then
$$
              \boxed{\ \Lambda(A,R)=\sup_{n\ge1}s_n^{1/n}
                            =\lim_{n\to\infty}s_n^{1/n}.\ }       \tag{1}
$$
The norm tests the **entire** remaining space, allowing arbitrarily small supports and arbitrarily late normalized outputs of the killed operator. Here killing means requiring membership at each sampled time. The $s_n$ are actual path probabilities conditional on starting in $A$ for the chain with transition $R$.

Indeed the roots increase by spectral Jensen. Erasing $Z$ loses at most $(n+1)\epsilon$ in the normalized path probability by stationarity before conditioning, proving the lower bound on the norm. For any $\lambda>\sup_n s_n^{1/n}$ use the bounded nonnegative function
$$
 f_N=\sum_{j=0}^{N-1}\lambda^{-j} K_A^j1_A,
 \qquad Z=\{\lambda^{-N} K_A^N1_A>1\}.
$$
The limiting relative mass erased is at most $s_N/\lambda^N$, arbitrarily small by choosing $N$ before refinement. On $B=A\setminus Z$,
$$
 K_B f_N\le K_A f_N=\lambda(f_N-1_A+\lambda^{-N}K_A^N1_A)\le\lambda f_N .
$$
Since $f_N\ge1$ there, Schur's bound gives $\|K_B\|\le\lambda$. In detail integrate $2|v(x)v(y)|\le |v(x)|^2 f_N(y)/f_N(x)+|v(y)|^2 f_N(x)/f_N(y)$ against the symmetric transition measure restricted to $B^2$. This proves (1). In fact at one cutoff, for $0<\epsilon<1$ let $s_{N,m}$ be the survival probability before taking the limit and $L_m(\epsilon)$ the infimum in (1). The same proof gives
$
 (s_{N,m}-(N+1)\epsilon)_+^{1/N}
 \le L_m(\epsilon)\le \min(1,(s_{N,m}/\epsilon)^{1/N}).
$
For the upper take the displayed root for $\lambda$ when positive, or send $\lambda$ to zero if the moment vanishes.

For finitely many kernels on the same $A$, union the erasures with budget $\epsilon$ divided by their number. Thus a single erasure realizes the maximum of their prices. One may take a diagonal sequence of relative mass $o_\omega(1)$ with the same limiting maximum.

## 2. All eight shell directions and a new upper on the pruned sets

Let $D$ be any rare family of tangential shell events of mass $p>0$, $p\to_\omega0$, and $g=g_D$ its own lower physical energy from RM130. Use its kernels $K_i(t)$, $t>0$ fixed, and write $r_i(t)=A_i(D,t)$. Then
$$
           r_i(t)\le \Lambda(D,K_i(t))\le e^{-gt}.                 \tag{2}
$$
Only a fresh conditional draw is meant at each iteration of these local kernels.

For any cutoff family $0\le v\le1_D$, its normalized reflected pairings at **every** positive gap are bounded by $r_i$ by ordinary probability positivity. Thus the limiting spectral measure for $v/\sqrt p$ has support in $[g,\infty)$, losing at most mass at infinity, and total mass at finite energy at most $\lim_\omega\|v\|^2/p$ by raw contraction. In particular $\lim_\omega\langle v,K_i(t)v\rangle/p\le e^{-gt}\lim_\omega\|v\|^2/p$. Apply this to $v=(1_D K_i(t)1_D)^j1_D$. It gives $s_{2j+1}\le e^{-gt}s_{2j}$ with $s_0=1$. The successive nonzero moment ratios are nondecreasing by Cauchy, giving (2) by (1), also for $g=\infty$. Consequently the four axes and their reversals admit one erasure at each fixed time bounding every remaining direction, and the negative log of each price divided by $t$ tends to $g$ by RM130 (1).

For finite $g$ there is also a common subset $B\subset D$ having limiting relative mass $e^{-o(t)}$ on which **both** one-step bounds hold for every signed direction,
$$
        e^{-gt-o(t)}\le K_i(t)(x,B)\le e^{-gt+o(t)}.               \tag{3}
$$
These are cutoff inequalities almost everywhere on an $\omega$-large set for each sufficiently large fixed $t$. To see this, fix $\delta>0$. First remove all points of $D$ where some $K_i(t)(x,D)>e^{-(g-\delta)t}$. Their limiting relative mass is at most $8e^{-2\delta t}$, since
$$
        \lim_\omega \|K_i(t)1_D\|^2/p\le r_i(2t)\le e^{-2gt}.
$$
Indeed the map from raw marks to reflected vectors is a contraction and the pairing inserts the lag transfer between that map and its adjoint. Squaring the norm costs at most the doubled transfer. Rounding does not affect the fixed-gap limit. The removed mark's normalized return in each direction is therefore at most $8e^{-(g+2\delta)t}$ by the support argument above. Now apply the low-return deletion of RM130 §4 at threshold $e^{-(g+\delta)t}$ to what remains. Its (5) still holds for each new deletion class. By RM130 (4) their normalized returns in every direction are $\le e^{-(g+\eta)t}$ for some $\eta>0$ at large $t$. The same reflected triangle inequality, now also subtracting the first removed mark, leaves a return $\ge e^{-gt-o(t)}$ in each direction. Spectral support gives the required mass. Let $\delta$ decrease in sufficiently late stages. This proof uses no Markov property of an infinite plane.

## 3. A fixed time on genuine Wilson paths

For this section **add** [PH70 §1](phase70.md)'s conditional reflection and independence across each complete infinite separating row, with its joining inputs. We do not derive this from finite DLR. For each orientation write $R_u$ for the stationary row transition through a fixed positive integer physical time $u$ and $q$ for the forecast of $D$ from its near face row. Use conditional independence at successive rows, so $q_L=R_Lq$ forecasts the event a further integer distance $L$ away, and
$$
          \lim_\omega\langle q_L,R_u q_L\rangle/p=r_i(2L+u)
$$
also for $u=0$, $L\ge1$. For $A=\{q_L>\alpha\}$ take $0<\alpha<1$, $\lim_\omega\pi(A)/p>0$. The ratio is at most $1/\alpha$. For **any one** $u$ as above,
$$
          \boxed{\quad\sup_{L\ge1,\alpha}\Lambda(A,R_u)=e^{-gu}.\quad} \tag{4}
$$
An empty supremum is zero. Indeed $K_A^n$ counts only paths staying inside. By $\alpha1_A\le q_L$, the normalized $s_n$ is at most $r_i(2L+nu)/(\alpha^2\lim_\omega(a/p))$. Take $n$th roots and use (1). Conversely $\|q_L-1_A q_L\|^2\le\alpha p$. Any erasure of relative mass $\epsilon$ costs at most $\epsilon p/\alpha$ more in squared norm since $q_L\le1$. Test the norm on the remaining restriction of $q_L$, sending $\epsilon$ to zero, then $\alpha$ to zero at fixed $L$. This gives at least $r_i(2L+u)/r_i(2L)$ whenever the denominator is positive. The exponential tilt concentrates at $g$ as $L\to\infty$, proving (4).

**One forecast distance suffices.** In (4) one can fix $L=1$ in the supremum. For every fixed integer $L\ge1$,
$$
             \lim_{\alpha\downarrow0}\lim_\omega
                    \|q_L 1_{q_1\le\alpha}\|^2/p=0.               \tag{4a}
$$
Otherwise choose $\alpha_m\to_\omega0$ slowly with the normalized squared norm still bounded away from zero along $\omega$. Put $v=q_L1_{q_1\le\alpha_m}$. The function $C(s)=\lim_\omega\langle v,R_s q\rangle/p$ is analytic for $\Re s>0$ by finite variation of the cross spectral measures of $v/\sqrt p,q/\sqrt p$, each vector of norm at most one. At real $s>0$ round the number of lattice steps down. This has the same limit by the exponentially suppressed energy tails. Now $C(1)=0$ since $\int v\le p$. If $C(t)>0$ for some $0<t<1$, put $x=R_{t/2}v$, $y=R_{t/2}q$ and $h=\min(x,y)$ at the cutoff with the same integer rounding. Then $\langle h,x+y\rangle\ge\langle x,y\rangle$, whose ratio to $p$ tends to $C(t)$. Thus $h/\sqrt p$ has nonvanishing norm through some fixed finite energy, since $(x+y)/\sqrt p$ has uniformly small high energy tails and $\|h\|\le\sqrt p$. Spend the remaining $m-2\lfloor mt/2\rfloor$ steps between $x,y$. Positivity bounds $C(1)$ below by the limiting normalized pairing of $h$ with itself across these steps, strictly positive by that finite energy projection. This contradiction gives $C=0$ on $(0,1)$, hence everywhere, contradicting $C(L)>0$. This proves (4a). In the lower test use $q_L$ restricted to $\{q_1>\alpha\}$ instead. For small fixed $\alpha$ this event has positive limiting mass relative to $p$ whenever $r_i(2L)>0$, by (4a) and $q_L\le1$. The erasure cost is unchanged.

**Real repeated visits.** For finite $g$ use the common $B$ from (3), and separately for each orientation let $q$ now forecast $B$ at its near face. At large fixed integer $t$ write $l_t>0$ for a common lower on $e^{gt}\langle q,R_t q\rangle/p$ on an $\omega$-large set, with $l_t\le1$, $-\log l_t=o(t)$ by (3). Also $\|R_tq\|\le2\sqrt p e^{-gt}$ there by the doubled pairing. Set $\alpha=l_t^2/256$, $A=\{q\ge\alpha\}$. Restriction to $A$ in both slots costs at most $4\sqrt\alpha p e^{-gt}$ by Cauchy. Consequently the unweighted $A$ pair is at least $3l_t p e^{-gt}/4$.

Remove rows in $A$ with $R_t1_A>U=e^{-gt}64/(\alpha^2 l_t)$. Their total ordered pair loss is at most $2\|R_t1_A\|^2/U\le l_t p e^{-gt}/8$. Repeatedly remove rows whose return to the current set is below $V=e^{-gt}\alpha l_t/16$. The ordered pair loss is at most $2V\pi(A)\le l_t p e^{-gt}/8$ by the first-deleted-endpoint charge. The intersection $H$ has mass between $l_t p e^{-gt}/(2U)$ and $p/\alpha$, with $V\le R_t1_H\le U$ on it. For **every** $k\ge1$ at those cutoffs, the probability of the reflected pair of $B$ events with the $k+1$ rows between them at times $0,t,\ldots,kt$ all in $H$ lies in
$$
              [\alpha^2 \pi(H)V^k,\ \pi(H)U^k].                   \tag{5}
$$
Indeed it equals $\langle 1_Hq,(1_H R_t1_H)^k1_Hq\rangle$. Thus $\log(\Pr(\text{event})/p)$ is $-kgt+o(kt)$ uniformly in $k$. Every normalized survivor of this killed operator has further one-step norm ratio at most $\min(1,U)$ by Schur. The events in (5) use one actual field for each axis. The middle rows can require unbounded spatial windows. Neither a common field with eight simultaneous exterior marks nor a bound on unconditioned cutoff waits follows.

## 4. Test and limits

Apply (4) to all shells of mass $o_\omega(P_m)$ in [PM129 §§1–3](match129.md). Under those inputs the supremum of (4) over shells is $e^{-u g_{\rm rare}}$. Thus it suffices at $u=1$ to prove the following for one common $\lambda<1$. For each forecast level and arbitrarily small fixed $\epsilon$, erase at most $\epsilon$ of its relative mass and majorize the remaining row kernel by a positive weight $f\ge1$ with $K f\le\lambda f$. A bounded weight may depend on the particular test. Conversely any strictly larger $\lambda$ than the supremum admits precisely such weights on an $\omega$-large set by the finite sum in §1. This is a test of the full quadratic form on a trimmed row set, as distinct from testing the return of that set alone.

At $P_m=J_*^{-2}$, with [OC128 (1)](octaves128.md)'s heat and amplitude hypotheses and [PR127](period127.md)'s orthogonal split, success gives the whole selected centered space edge $\min(-\log\lambda,(3-\delta)/C)$ and hence norm contraction after any preceding limiting wait. MP112's nonzero motion and simplicity use its own inputs. The weight estimate and heat upper are open. A nontrivial interacting continuum identification with total local coverage remains open. A decoupled invisible factor would change an enlarged target without changing these kernels.

**Controls.** A rare stationary bit with refresh persistence $e^{-hu}$ gives (4) equal to $e^{-hu}$. Independent species at $h=1/j$ visible for every fixed $j$ defeat every common $\lambda<1$. An extra much rarer and slower label inside a tested set can keep the untrimmed norm near one while all fixed path probabilities converge to the faster answer. Thus reversing the two limits in (1) can give a false obstruction. The massless Bose control of [GA30](activation30.md) separately fails the heat premise. [Finite tests](matching131.py) use exact rational transitions, the barrier, hidden and light controls and the pruning charges.

**Reading.** Compare Tao Jiang and Sean Longbrake, [proof of Lemma 4.2, pp. 17–18](https://arxiv.org/pdf/2507.03261#page=17), who pass from a count of light two-paths in a finite bipartite graph using degree comparisons to an auxiliary graph, prune low degrees, then count longer simple paths. Here arbitrary repeated states are allowed. The high-return deletion uses a doubled reflected norm and all retained paths keep their original probability. No graph theorem is used. Targeted main and open PR searches for Wilson rare events and conditional entropy gave no replacement for the needed estimate.
