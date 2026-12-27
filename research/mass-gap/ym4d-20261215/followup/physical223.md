# PS223. Two local replacements of the Wilson action at the fifth-root scale

27 December 2026 UTC. Same-family working argument on the supplied four-dimensional pure isotropic SU(2) Wilson law. Independent review remains open. The calculation uses probability Haar and the weight $\exp[-\beta\sum_p(1-q_p)]$ with $q_p=\operatorname{Tr}U_p/2$. No empirical scale or framework axiom enters.

## 1. Estimate and inputs

Take any translation-invariant infinite-lattice Gibbs law for each sufficiently large $\beta$. For a periodic vacuum take stationary time and then a local spatial limit at fixed $\beta$, before refinement. Use the same law for all centering and subtractions. Write
$$
 R=\lfloor\beta^{1/5}\rfloor,\qquad \epsilon=\beta^{-1/2}\le R^{-5/2},\qquad
 h_0(x)=\frac{\beta}{24}\sum_{p\ni x}(1-q_p),\quad
 C(t)=\operatorname{Cov}(h_0(0),h_0(te_0)).
$$
Use [PS221 §§1–4,6](matching221.md) and the extension to these Gibbs laws in [PS221c](matching221_gibbs.md). In particular we require uniform bounds on each fixed moment of $|1-U_p|/\epsilon$, local Haar integration by parts, gauge invariance, the reflected sign for nonlinear functions of an upper component rooted on the reflection plane, and the positive time-contraction representation
$$
 C(t)=\int_{[0,1]}z^{t-2}d\nu(z),\qquad t\ge2,\qquad
 A=\nu(\{1\}),\quad C_+(t)=C(t)-A .
$$
Given those inputs, the rooted expansions in [PS221a](matching221_extra.md), [PS222 §2](physical222.md), and the Green estimates of [PS221b §2](matching221_power.md), the claim is
$$
 \begin{split}
 0\le A&\le C_0 R^{-8},\\
 C_+(t)&=C_{\rm G}(t)+O(t^{-6}R^{-2}+R^{-8})\qquad(4\le t\le R),\\
 C_+(t)&\ge cR^{-8}e^{-Kt/R},\qquad
 1\ge C_+(t+u)/C_+(t)\ge e^{-Ku/R}\qquad(t\ge R,\ u\ge0).
 \end{split}                                                       \tag{1}
$$
Here times are integers and the second line also holds for $C$. The free lattice term is exactly the one of PS221. The same conclusions apply to the twelve spatial faces with the original coefficient $\beta/24$. The error at fixed $t$ has a different power from PS222. The gain is the larger range at vanishing relative error. We prove the estimate using the fourth moment of an integrated quadratic error before testing two separated squares. In particular we allow a mixed six-slot Wick entry of size $R^{-5}$.

## 2. Point estimates needed for the integrated error

All intermediate calculations fit inside any fixed multiple of $R$ with finitely many enlargements. On each coordinate tree use the rooted links $V_{x,i}=G_x U_{x,i}G_{x+e_i}^{-1}$ and the three real components of $F_p=\epsilon^{-1}\operatorname{Ad}_{G_x}\operatorname{Im}U_p$. Denote the infinite curl projection by $P=dd^*\Delta^{-1}$, diagonal in color. Use $B_k$ for bounds on point entries of $E[:F_{p_1}\cdots F_{p_k}:_P]$ on a common tree and $M_k$ for even absolute moments of individual smooth components at radii comparable with $R$, as in PS222. Colors, orientations and coincidences are arbitrary. With $K(x)=(1+|x|)^{-3}$, $L(x)=(1+|x|)^{-4}$ and $J_2(x)=(1+|x|)^{-2}$ in sup distance, a transferred Green difference is bounded by $C K$ cut off at radius $O(R)$, a free pair by $CL$, $K*L\le C J_2$, and $K*J_2$ is bounded. Each displayed profile is summable on a coordinate segment uniformly in its translate. Bounded shifts cost constants.

We use
$$
 B_2\le C R^{-3},\qquad B_4\le C R^{-4},\qquad
 B_6\le C R^{-5},\qquad B_8\le C R^{-8}.                           \tag{2}
$$
The weaker second-moment exponent here suffices, so the sharper [PS222c (1)](physical222c.md) is unnecessary. We obtain all four bounds in one finite iteration. Continue the product expansion of PS222 §2 through order five. In the real part of one face use the displayed quartic there, with $O_{L^p}(\epsilon^6)$ remainder for every fixed finite $p$. Telescoping after five selected chord differences leaves at most $O_{L^p}(\epsilon^6 R^6)$ by ordered counting and Hölder. In the imaginary cube choose an imaginary factor before dividing by $\epsilon$. One Green sum then gives a replacement error $O(\epsilon^6R^7)=O(R^{-8})$.

At order $n=1,\dots,5$, a force or cube term has one local field, $n$ further fields on coordinate segments (including bounded local lists), and $k-1$ untouched Wick slots. If there are $c$ free pairs in multiplying by the Wick block, the replacement costs
$$
 C\epsilon^n R^{n+1-c} B_{k+n-2c}.
                                                                    \tag{3}
$$
Indeed no pair is internal to the untouched block. Enlarge any repeated or ordered segment indices to independent positive sums. Every pair involving such an index saves one sum by the segment bound on $L$. A pair from the designated local field to a fixed slot saves the Green sum by $K*L$. For a direct differentiated slot count one plus the number of pairs as $c$. Its $n$ fields have only the finite edge list in place of the Green sum. A frame derivative occurs only at first order, with bounded Green sum on the path and one field. The same upper holds. Thus $0\le c\le n+1$, and a full contraction requires $k\le n+2$. For a single common color the first-order terms with $c>0$ vanish by the cross product and the perpendicular first variation in PS221b §3.

For reproducibility an exponent means an upper of order $R^{-\text{exponent}}$. Start at $b_0=m_0=0$, $b_1=+\infty$, other $b_k,m_k=0$, for $B_k$ and even $M_k$. Update simultaneously by the larger of the previous exponent and the minimum of the following prices.

* Include 8 and $3n/2-1+c+b_{k+n-2c}$ over the range of (3), excluding negative degrees and impossible full contractions.
* At even $k\ge2$ include $2(k-j)+m_j$ for even $0\le j<k$. In updating $m_k$ omit the prices for $n=1,c>0$. In updating $b_k$ keep all prices.
* At odd $k\ge3$ include $2(k-j)+(m_{j-1}+m_{j+1})/2$ for odd $3\le j\le k$. The one-slot term vanishes.

For the even update use the single-color diagonal absorption of PS222 §2. Its $k$ differences gain a factor $C\delta^k$ on the diagonal, and smooth pair subtractions cost $O_\delta(R^{-4})$ each with the remaining raw moment priced by Hölder. The sign test there uses $f(x)=\operatorname{sgn}(x)|x|^{k/2}$. First obtain the new $m_k$ using only previous exponents. The minimum over the full list is at most the minimum over the restricted list for this new $m_k$. Thus smoothing arbitrary mixed entries at the same step uses this already proved smooth bound by Hölder, while all replacement errors still use the previous exponents. For the odd update the smooth raw products use Cauchy between neighboring even moments. These arguments take only a finite degree range for any fixed iteration. The following values result after 31 updates.
$$
 (b_2,\ldots,b_9)=(3,5/2,4,11/2,5,13/2,8,15/2),\qquad
 (m_2,m_4,m_6,m_8)=(3,5,7,8).
$$
The [exact recurrence](physical223.py) starts far enough above degree nine for every requested entry. This proves (2).

## 3. Changing trees on a smooth vector

For real weights supported in a cube of radius $s$ with $1\le s\le CR$ and $|w|\le Cs^{-4}$, write $F(w)$ for the average of a fixed orientation. Its eighth norm is bounded by a constant times
$$
 T(s)=\big(R^{-8}+s^{-4}R^{-5}+s^{-8}R^{-4}
                      +s^{-12}R^{-3}+s^{-16}\big)^{1/8}.            \tag{4}
$$
Expand eight slots into free pairs and Wick entries. Each signed pair costs $O(s^{-4})$ by $\|P\|=1$ and the second norms of the weights. Apply (2) to the other slots. For a sum on a coordinate segment of length at most $CR$ with bounded coefficients a pair instead costs $O(R)$ and each remaining weight costs $O(R)$ in first norm. The eighth moment is at most $CR^4$ by the same list. Consequently $\|V-1\|_8\le C(\epsilon\sqrt R+\epsilon^2R^2)\le C\epsilon\sqrt R$ by the linear rooted link expansion.

Two trees in a common cube have frames related by $h_x=\operatorname{Ad}_{G'_xG_x^{-1}}$. The link identity between their rooted links gives $\|h_{x+e_i}-h_x\|_8\le CR^{-2}$. If $w$ is a test as in (4) at scale $r$, and $x_*$ represents a containing cube of side comparable to $r$, then
$$
                 \|F'(w)-h_{x_*} F(w)\|_4\le CR^{-2}.              \tag{5}
$$
To see this take the containing cube of dyadic side and telescope $h_x$ over representatives of successive subcubes down to single sites. For each child of side $s$ the change of frame has eighth norm at most $Cs R^{-2}$ by a coordinate path. The restricted field average has eighth norm at most $C(s/r)^4T(s)$. Sum the Hölder products over $O((r/s)^4)$ children. Over dyadic scales $\sum_{s\le Cr}sT(s)\le C$ by summing $s/R$, $s^{1/2}R^{-5/8}$, $R^{-1/2}$, $s^{-1/2}R^{-3/8}$ and $s^{-1}$. This proves (5). The rotation is random, so a transfer of unaveraged color components without it would be invalid.

## 4. The integration by parts error in fourth norm

Use the compact $a_r=\delta_0-\Delta b_r$ from PS221 §3 for any sufficiently large $r\le R$. For one point $p$ and output unit basis color $b$, pair the two-form $F$ with the two-form $B$ having $b_r$ translated to $p$ in just its orientation and color $b$. Put $v=d^*B$, identifying each link coefficient with its scalar multiplier of $b$, and
$$
 D_p=\epsilon\sum_e v_e\partial_{e,b},\qquad
 X_p=F^b(a_r^p),\quad
 N_p=\langle dB,dF\rangle+
             \sum_e v_e\big[(d^*F)^b_e-\epsilon\partial_{e,b} S\big].
$$
Here $S$ denotes the incident action in each derivative and $\partial_{e,b}$ is the divergence-free rooted derivative of PS221 §3. For a smooth local test $Y$ one has the exact identity
$$
        E[F_p^b Y]=E[(X_p+N_p)Y]+E[D_pY].                          \tag{6}
$$
Indeed $F_p^b-X_p=\langle\Delta B,F\rangle$. Use the counting adjoints, then apply Haar integration by parts on the incident action. We allow either sign in a transferred Green difference and its bounded shifts. All estimates below on $N_p,D_p$ refer to the chosen tree and radius.

The gain over a pointwise replacement is
$$
                         \|N_p\|_4\le CR^{-2}.                      \tag{7}
$$
The terms after first order in the local equations already cost $O_{L^4}(\epsilon^2 R^3)$ after Green summation by PS221 §3. The first-order contribution is a bounded sum of expressions of the form
$$
       \epsilon\sum_z\sum_{s\in\Gamma(z)} c_{z,s}\,(F_z\times F_s)^b,
               \qquad |c_{z,s}|\le CK(z-p).
$$
Each field labeled $z$ is within a bounded shift. The possible $\Gamma(z)$ are bounded unions of coordinate segments and bounded local lists, length $O(R)$. There is no dependence on any other summation vertex. This structure follows from the commutator of a transported generator with a field and the imaginary product of two imaginary faces in the cube. The two colors in a nonzero component term are different.

Expand the fourth moment before the factor $\epsilon^4$ using ordinary products as sums of Wick entries with disjoint free pairs. With $c=0,1,2,3$ pairs, the contribution is at most
$$
                    C R^{8-c} B_{8-2c}\le C R^2 .
$$
For a segment pair sum one of its variables first, even when its partner is local. Once all those sums have been bounded, each local-local pair can be summed against two Green weights at bounded cost by $K*L\le C J_2$ and bounded $K*J_2$.

Here are the details when all four pairs are present. If $k$ local-local pairs occur, there are $k$ segment-segment pairs and $4-2k$ local-segment pairs. Sum each segment-segment pair at cost $CR$ uniformly in its two local vertices. A local-segment pair from vertex $i$ to vertex $j$ leaves the factor
$$
 A_{ij}(z_i,z_j)=\sum_{s\in\Gamma(z_j)} L(z_i-s)\le C,\qquad
 \sum_{z_i}K(z_i-p)A_{ij}(z_i,z_j)\le C .
$$
The second bound uses $K*L\le CJ_2$ and the segment sum of $J_2$. Every vertex has indegree and outdegree at most one. A loop at one vertex vanishes since a free pair preserves color. Bound one factor per directed cycle by its supremum. This deletes at most $(4-2k)/2$ arrows. In the remaining chains sum each source with outgoing arrow at bounded cost, proceeding to the next source. Such a source cannot have a local-local pair. Sum the local-local pairs now at bounded cost. Only the vertices whose outgoing arrows were deleted can still cost a Green sum $CR$ each. The total is at most $C R^{k+(4-2k)/2}=C R^2$. Thus the fourth norm of the first-order term is $O(\epsilon\sqrt R)$, proving (7). The sixth entry entered the estimate with just one free pair.

## 5. Smooth moments and the Gaussian leading term

Write $D_u$ and $N_u$ for the weighted sums of (6) with test $u$, at some common cutoff $l\le R$. Tests $u,v'$ here have fixed colors and orientations and obey the support and weight bounds of (4) at size $t\le R$. They may have distinct centers within the chart. The scalar coefficients of $D_u/\epsilon$ are bounded by $C(t+|e-\operatorname{center}(u)|)^{-3}$ by the bound on the sum of $K$ in a ball, hence their absolute sum along any tree path is at most $Ct^{-2}$. Then
$$
 D_u F(v')=P(u,v')-P(u*a_l,v')
           +O_{L^2}(\epsilon\sqrt R\,t^{-3}+\epsilon t^{-2}).       \tag{8}
$$
In this formula $F(v')$ denotes the specified component. The leading incident derivative pairs $dd^*B$ with $v'$. Since $P\Delta=dd^*$ this gives the displayed difference. For each incident contribution the transported generator differs from its leading value by $O_{L^2}(\epsilon\sqrt R)$ by the bounded prefix and §3. Also $q-1=O_{L^2}(\epsilon^2)$ and $\epsilon F=O_{L^2}(\epsilon)$. The path derivative has the extra $\epsilon F$ times the stated path sum. These prove (8) on averaging. In particular $\|D_uF(v')\|_2\le Ct^{-4}$ by the second norms of both tests. If $l$ is comparable with $R$, the difference from $P(u,v')$ costs at most $C R^{-2}t^{-2}$ in second norm since $\|u*a_l\|_2\le CR^{-2}$.

We prove
$$
                    \|F(u)\|_4\le Ct^{-2}.                         \tag{9}
$$
First take the upper and reflected lower readings $U,V$ of PS221 §4, with $l=\lfloor\delta R\rfloor$, $0<\delta<1/10$ fixed later, the reflection normal in the face and last in the tree. The weights are translates of the symmetric $a_l$, at $l e_i$ and $-(l+1)e_i$. Write $W=U-V=F(w)$ and $M=\|U\|_4$. The odd reflected test $x|x|$ gives $M\le C\|W\|_4$. On this same tree every translated vector reading with weights $a_l$ at any relevant center has fourth norm at most $3M+CR^{-2}$ by (5), translating the original tree with the reading, and using color invariance. These constants are uniform as $\delta$ decreases, since the weight bounds at scale $l$ are uniform.

Apply (6) to $W$ against $W^3$, with cutoff **$R$**. The term $F(w*a_R)$ is the average with $a_l$ against a difference of two translates of $a_R$. Their first norm difference is $O(\delta)$ by $\|\nabla a_R\|_1\le C/R$. Thus $\|F(w*a_R)\|_4\le C\delta(M+R^{-2})$. The residual has norm at most $CR^{-2}$ by (7). Equation (8) gives $\|D_w W\|_2\le C_\delta R^{-4}$. Consequently
$$
 \|W\|_4^4\le (C\delta M+CR^{-2})\|W\|_4^3
                                  +C_\delta R^{-4}\|W\|_4^2 .
$$
Divide when nonzero and solve the quadratic. Taking $\delta$ small absorbs the term in $M$, proving $M\le CR^{-2}$. Choose the reflection normal and last axis separately for each orientation. By (5) this controls $F(a_l)$ in fourth norm on every relevant coordinate tree.

Now apply (6) to $F(u)$ against $F(u)^3$ with cutoff $l$. The smoothed term and $N_u$ are bounded in fourth norm by $CR^{-2}$. The derivative costs $Ct^{-4}$ in second norm by (8). The same quadratic gives (9).

For four such tests on a common tree at size $t$ the raw fourth moment equals the sum of the three free products of $P$ pairs, with error $O(R^{-2}t^{-6})$. Indeed with cutoff $l$ the smoothed and residual terms of (6) contribute at most $CR^{-2}t^{-6}$ by (9). By (8) the derivative on each of the three others contributes the corresponding free pair times the remaining second moment with error at most $CR^{-2}t^{-6}$. The same two-slot argument gives the second moment equal to $P(u,v')+O(R^{-2}t^{-2})$. Multiplying by the free $O(t^{-4})$ pair suffices. None of these estimates uses a Gaussian law for the Wilson fields.

## 6. The derivative of the residual at one face

We need a more precise statement for $D_p$ acting on the **same** color. Put the face base $p$ at the origin in this section. Choose the root at $r e_j$ with $j$ the last axis of the tree, and use radius $r$ in (6). The support of $v$ is inside $r/8+O(1)$. A tree path from this root meets that support only in its final run. Let $g_z$ be the signed sum of $v$ on the path to $z$. Then
$$
 |g_z|+|v_{z,i}|\le C W_z,\qquad
 W_z=(1+|z_\perp|)^{-2},\qquad
                   \sum_z K(z) W_z\le C,                          \tag{10}
$$
where $\perp$ omits coordinate $j$. Sum $K$ first on that coordinate to get $CW_z$ and use square summability on the remaining three. The estimates apply for sufficiently large $r$, including bounded shifts.

The derivative satisfies $D_p G_z=\epsilon g_z b G_z$ exactly. In fact every edge on the path has the corresponding prefix in the tree, also for inverse steps. Thus
$$
 D_p V_{z,i}=\epsilon\big((g_z+v_{z,i}) b V_{z,i}
                        -V_{z,i} g_{z+e_i}b\big).
$$
For any bounded prefix $Q$ of rooted links or inverses local to $z$,
$$
 \|Q-1\|_8\le C\epsilon\sqrt R,\quad
 D_p Q=\epsilon d_Q b+O_{L^8}(\epsilon^2\sqrt R\,W_z),
                  \qquad |d_Q|\le C W_z .
$$
Use the product rule, the eighth norm from §3, and unitarity. For any face local to $z$, $D_p q=O_{L^4}(\epsilon^2 W_z)$ from its imaginary part and
$$
 D_p F=(dv)_{\rm face} b+O_{L^4}(\epsilon\sqrt R\, W_z),\qquad
 b\cdot D_p F=(dv)_{\rm face}+O_{L^2}(\epsilon^2 R W_z).            \tag{11}
$$
Indeed the direct generator is $\pm\operatorname{Ad}_Q b$. Its longitudinal mismatch is quadratic since $1-b\cdot\operatorname{Ad}_Q b=|b-\operatorname{Ad}_Q b|^2/2$. The term with $\epsilon F$ is a cross product, so its longitudinal component also needs a perpendicular mismatch. The scalar $q-1$ costs $O_{L^2}(\epsilon^2)$. The frame commutator with $b$ has zero longitudinal component.

For a force discrepancy or the linear transported part of a cube discrepancy the terms are signed longitudinal components of $\operatorname{Ad}_Q F-F$. Their $D_p$ derivatives cost $O_{L^2}(\epsilon^2 R W_z)$. When the derivative hits $F$, use (11), the quadratic longitudinal mismatch and Hölder for the product of the two first-order errors. When it hits the rotation, its leading generator is proportional to $b$, giving zero longitudinal commutator, and the error costs $O_{L^4}(\epsilon^2\sqrt R\,W_z)$ before multiplying $F$. In the imaginary cube expand the six factors $q+\epsilon\operatorname{Ad}_Q F$ with signs of the imaginary parts as appropriate and divide by $\epsilon$. Corrections with $q-1$ already have the required order, as do terms with three or more imaginary factors. The terms with two have a factor $\epsilon$ and a cross product. In either differentiated field the leading derivative along $b$ contributes zero longitudinally. Use the first bound in (11) and the prefix estimate on the rest. All undifferentiated fields have bounded fixed moments. This proves
$$
 \|D_pN_p\|_2\le C\epsilon^2 R\sum_z K(z)W_z\le CR^{-4},\qquad
 \|D_p(F_p^b+X_p)-c_p\|_2\le CR^{-4},                              \tag{12}
$$
where $c_p$ is the deterministic incidence contribution in (11), summed with the two indicated tests. The estimates used the exact derivative of the rooted link. Differentiating the expanded segment one factor at a time and taking absolute values could lose the power in (10).

## 7. The two separated insertions

For faces incident at sites separated by $t$ on the time axis, take $r=\lfloor c_1t\rfloor$ with $c_1>0$ small and $t$ above a fixed threshold. Use a separate tree as in §6 for each face. Each chart, including all its rooted paths, derivatives and adjacent faces, lies within distance $O(r)$ of its own base. The two charts are disjoint. For any smooth exterior $Y$ the product rule and two uses of (6) give
$$
 E[(F_p^b)^2Y]
   =E\big[\big((X_p+N_p)^2+D_p(F_p^b+X_p+N_p)\big)Y\big].          \tag{13}
$$
Indeed $D_pY=0$, so the first use leaves a factor $F_p^b$ against $(X_p+N_p)Y$, plus $(D_p F_p^b)Y$. The second produces exactly the two other derivatives. Each replacement remains smooth and local in its own chart. Thus (13) applies at both ends successively and to the separate means.

Write the actual action at each end as $\beta(1-q_p)=|F_p|^2/2+\Delta_p$ with $\Delta_p=\beta(1-q_p)^2/2=O_{L^2}(\epsilon^2)$. Retain $\Delta_p$ in the local expression. First **sum the three colors** in (13). By (7), (9) and (12), the resulting local expression for the action is a constant plus
$$
       \tfrac12|F(a_r^p)|^2+
                       O_{L^2}(R^{-2}t^{-2}+R^{-4}+\epsilon^2).
$$
Use (5) to take the two squared lengths onto one common tree at the same error by (9). Here the rotation drops out of the length. A transfer of a single color square would not have this property. After centering, both leading terms have second norm $O(t^{-4})$. The covariance error is therefore $O(R^{-2}t^{-6})$ since $t\le R$. The length correction entered against an already reduced opposite end.

By §5 the covariance of the two smooth half-squares is the free one up to that same error. In each crossing pair $P(a_r^p,a_r^q)=P(p,q)$ exactly, including the orientation and color indices. In fact $P\Delta=dd^*$ is local and each compact $b_r$ and the bounded shifts of its support stay clear of the opposite test. Within-end free pairs cancel on centering. Sum over the original incident lists with factors $1/24$ to obtain the second estimate of (1) for $C$. At bounded $t$ below the fixed threshold take a common tree directly. By PS221 (11) the square covariance differs from the free value by $O(B_2+B_4+B_2^2)=O(R^{-3})$, since the free pairs are bounded. Each action correction costs $O(\epsilon^2)$ by Cauchy and bounded moments. These errors suffice uniformly on this finite set of lags. The argument works termwise for the magnetic list.

Positivity gives $0\le A\le C(R)=O(R^{-8})$ and hence the asserted estimate for $C_+$. In the full and magnetic cases respectively the exact free limits of PS221 §6 and PS222 §1 are $t^8 C_{\rm G}(t)\to a$ with $a=1/(4\pi^4)$ and $a=1/(8\pi^4)$. For every sequence of integers $J\to\infty$ with $J=o(R)$ and fixed $0<b<d<\infty$, the mass in $b\le-J\log z\le d$ is asymptotic to
$$
                         a J^{-8}(d^8-b^8)/8! .
$$
Indeed the moments of the image of $J^8 z^{J-2}d\nu$ under $z\mapsto z^J$ tend to $a/(n+1)^8$ for every fixed integer $n\ge0$. The error times $J^8$ tends to zero at each fixed multiple of $J$. Use compact moment convergence and remove the weight on that band as in PS221. For $j=\lfloor c_*R\rfloor$ the relative errors at $j,2j$ are $O(c_*^2+c_*^8)$ for large $\beta$. Choosing $c_*$ small gives $C_+(2j)\ge c j^{-8}$ and $C_+(j)\le C j^{-8}$. Log convexity after removing the whole atom at one proves the last line of (1) exactly as in PS221 §6.

## 8. Limits, comparisons and next test

In particular the original subtracted denominator at $2m$ stays positive at each sufficiently large logarithmic cutoff. Its lower bound and the ratio lower for one more physical time can still tend to zero when $\beta_m\asymp\log m$. For an external control in the convention $\int z^t d\mu$ take $8(1-z)^7dz$ on $[0,1]$ truncated at $q=1-1/R$. Every return changes by at most $R^{-8}$ yet the ratio from $2m$ to $3m$ is at most $q^m$. Adding weight $q^{4m}$ at $1-m^{-2}$ retains this vanishing ratio when $m/(R\log m)\to\infty$. Indeed integrating on $[q(1-1/(4m)),q]$ gives a denominator at least $q^{2m+1}/(mR^7)$. A static tensor factor can change the vacuum multiplicity without changing any of these centered readings. Thus (1) does not establish a nontrivial total continuum identification, uniqueness of the full vacuum or a positive physical lower edge, even for SU(2). No result for general compact simple groups is inferred.

Prior comparisons were PS221 and companions, PS222 and PS222c above. A search of main for “Wilson cumulant hierarchy” and “Wilson Wick polynomials” and of open PRs for “Wilson cumulant” and “mass gap” found no matching proof in the reviewed results. Searches of the literature covered Wick hierarchies and weak-coupling Wilson correlations. Two comparisons help distinguish the hypotheses and the finite counting in this calculation.

* Jani Lukkarinen and Matteo Marcozzi, [arXiv:1503.05851v2](https://arxiv.org/pdf/1503.05851), Theorem 3.2 (3.3) and Proposition 3.4 (3.4), pp. 6–7. With finite absolute moments through the total degree their actual-law Wick polynomial removes cumulant blocks internal to the tested list and differentiates by deleting a labeled slot. This suggests subtracting the disconnected products of triples from the sixth equation. Here the polynomial instead uses the fixed $P$, and §4 allows the large sixth entry directly.
* Mir Faizal and Arshid Shabir, [arXiv:2606.19362v1](https://arxiv.org/pdf/2606.19362), §10.1, Proposition 10.3 and (10.19)–(10.27), printed pp. 112–113. The proposed one-step bounds concern a small polydisc in the coupling and the norm of Definition 10.1, with finite-range Gaussian fluctuations and admissible backgrounds. Their estimate following (10.27) invokes an exponential bound in the number of vertices for the number of labeled trees with decoration factors. Even with two fixed source endpoints the paths through $m$ labeled interaction vertices alone have $m!$ orders. An exponential bound for that count before the external factorial is unavailable. This observation concerns that counting step only. In §4 we need just four vertices and explicitly account for every possible directed cycle, with no series or imported renormalization estimate.

Run the [finite controls](physical223.py) with Python 3 and assertions enabled. These test the power iteration, the eight-slot patterns, the need for the color exclusion and the two-derivative identity in a scalar integration by parts model. They do not certify the Wilson estimates. The next local target is to reduce the cost $\epsilon\sqrt R$ in (7) and the change of frame (5) at larger radii. In parallel the decisive physical test is still a nonvanishing lower for $C_+(3m)/C_+(2m)$ on the same law and divisor, with identification of the total interacting system separately.

### Consequence for information bounds

With the additional inputs of [PS222b (1)](physical222b.md) the lower (2) there applies at the present $R$, and on the infinite-law inputs of [OL222 (6)](link222.md) so does its lower on the one-step decrease. In fact for $b=\lfloor c_*R\rfloor$ the magnetic second differences $C_B(t)-2 C_B(t+b)+C_B(t+2b)$ at $t=b,2b,3b$ are bounded above and below by positive constants times $b^{-8}$. The leading constants after multiplication by $b^8$ are the strict second differences of $a_B x^{-8}$, $a_B=1/(8\pi^4)$, at $x=1,2,3$ with unit step. The errors are $O(c_*^2+c_*^8)+o(1)$. Fix $c_*$ small first. This is precisely the magnetic input to the two arguments. In the notation of [DI222](decrease222.md), on the latter premises,
$$
 \min_\nu\delta_u(\nu)\ \ge\
    c\,\beta^{-4}R^{-35}\exp(-Cu/R)/\log(2+\beta),\qquad u\ge1 .
$$
Here the minimum is over translation-invariant Gibbs laws at fixed coupling. This rules out the required common exponential information bound if $m=o(R)$, allowing it when $\beta_m\asymp\log m$. It does not extend the longer and differently conditional comparison with MC106 in PS222b §3.
