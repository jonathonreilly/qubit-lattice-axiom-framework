# RG233. A physical gradient band carrying the actual Wilson update

28 December 2026 UTC. Use probability Haar, the unit quaternion spheres and density proportional to $e^{-\beta V}$, $V=\sum_p(1-\operatorname{Tr} U_p/2)$ for four-dimensional isotropic pure SU(2). Keep [WD229 §1](ward229.md)'s invariant real readings, tori or arbitrary pinned boxes, all incident faces, window, $t=A_0/m^2$ at inverse spacing $m$ and $\beta\asymp\log m$. Use [EA232](agmon232.md)'s sizes for its invocation below. In fact that invocation can be replaced by [ST195](star195.md) and [NP194](patch194.md) as indicated below. This is an argument on the full update space through $t$, including superpositions. It does not assume that an observable has large overlap with a low eigenvector.

## 1. Conclusions

Write $P_i$ for one-link conditional averaging, $h_i=1-P_i$, $H=\sum h_i$, $A_i=\nabla_i^*\nabla_i$, $A=\sum A_i$, $B=\operatorname{Hess}V$. Let $f\in1_{[0,t]}(H)$, $g_i=h_i f$, $D=\sum\|g_i\|^2$. With $q_i^2=w_{zi}/w_{\max}$ from [PC227](alternate227.md) or $q=1$ on tori take
$$
 X=\sum q_i^2\|g_i\|^2\ge cD>0,\qquad
 F=\sum q_i^2 E(6-s_i)|g_i|^2
$$
for fixed $c>0$. Here $s_i=|S_i|$ is the length of the six-staple sum. Keep the orthonormal transverse scores $Z_i$ and $b_i=P_i(Z_i g_i)$ of [CF229](common229.md), using zero at $s_i=0$. Use left multiplication frames for all vectors.

**No restriction on $F$.** For each fixed $0<\epsilon<1$, some fixed $L=L(c,\epsilon)$ suffices for
$$
 U=1_{[0,L\beta t]}(A) f,\qquad
 \|\nabla U\|^2\le (18+Lt)\beta D,\qquad
 \|q\nabla U\|^2\ge \tfrac65(1-\epsilon)^2\beta X                  \tag{1}
$$
for all sufficiently large $m$. Thus the gradient band needed for the interior test is at the physical diffusion scale, including at arbitrary pins. The map $f\mapsto U$ is common to all directions and preserves the interior gauge invariance.

**If $F=o(X)$.** For every fixed $\epsilon>0$ there is a fixed $L_\epsilon$ such that along every such sequence one can take a scalar $u_\epsilon$ in the band of $A$ through $L_\epsilon\beta t$ with
$$
 \|\nabla u_\epsilon\|^2\le 19\beta D,\qquad
 \sum_i q_i^2\left\|\frac{\nabla_i u_\epsilon}{\sqrt{6\beta}}-b_i\right\|^2
       \le \epsilon D                                                  \tag{2}
$$
eventually. A common linear map works. We will also give a particular resolvent $u$ for which the error in (2) is $o(D)$ and
$$
 v_i=\frac{q_i\nabla_i u}{6\sqrt\beta},\qquad
 E B[v,v]+\frac1\beta\|\nabla v\|^2
             =-\frac{X}{3\beta}+o(X/\beta).                           \tag{3}
$$
Here $\nabla v$ is the entire covariant derivative in configuration space. There is no signed non-score bill, even when neighboring small staples occur. The velocity has changed. We do **not** prove the smallness requested for the particular bad-region integral in [IP232](isolated232.md). Replacing $v$ inside (3) by its leading approximation $q b/\sqrt6$ using (2) would be invalid at this precision.

## 2. How much is lost on changing the generator?

For $0\le p_i\le1$ deterministic put $H_p=\sum p_i h_i$ and $\delta_p=\max_{i\sim j}|p_i-p_j|$ over cofacial pairs. Then
$$
 \|H_p f\|^2\le(t+9\delta_p^2)D,\qquad
 \sum_i\|A_i u\|^2\le\|A u\|^2+18\beta\|\nabla u\|^2,\qquad
                 A/(A+18\beta)\le H .                               \tag{4}
$$
For the first replace $p_i p_j$ by $(p_i^2+p_j^2)/2$ in the ordered sum. Distinct nonneighbors contribute nonnegative mixed squares. The cofacial error is bounded by degree 18 times $\delta_p^2D/2$. The main term is at most $\sqrt{D\,D(Hf)}\le tD$. The second formula is [LK212c §1](link212c.md) by two integrations by parts, keeping the mixed derivative square and using norm at most one for each unscaled mixed block. For the third take $u=(A+18\beta)^{-1}g$, use $\langle Au,g\rangle=\sum_i\langle A_i u,h_i g\rangle$ and apply Cauchy with the second bound as in PC227 §4.

Use either the sharp projection $U$ in (1) or $u=(1+A/b)^{-1}f$ with $b=L\beta t$. For both, writing $u$ temporarily for either, (4) gives
$$
 \|f-u\|^2\le(1+18\beta/b)D,\quad \|\nabla u\|^2\le (18\beta+b)D,\quad
 J_p:=\langle H_p f,u\rangle,\quad
 |J_p-\sum p_i\|g_i\|^2|
 \le\sqrt{(t+9\delta_p^2)(1+18\beta/b)}\,D .                         \tag{5}
$$
These are scalar multiplier bounds against $a/(a+18\beta)$ at every spectral value $a$. In particular $\delta_{q^2}=O(R^{-1})=O(\sqrt t)$ by the sine formula. Take $p=q^2$. Choosing $L$ large enough and then $m$ large gives $J_p\ge(1-\epsilon/2)X$.

On $s_i\le6/5$ the event omits the link itself. By EA232 (1) and ST195 at a fully free active star the sum of $q_i^2 E1_{\{s_i\le6/5\}}|g_i|^2$ is $O(t+e^{-c'\beta^{1/3}})D$. By the conditional gap at least three in LK212c (3), the sum of $q_i^2\|h_i u\|^2$ is at most $\|\nabla u\|^2/3$. Thus these terms in $J_p$ cost $o(D)$ by Cauchy. Alternatively, for $U$ the gradient lies in the corresponding one-form band. ST195 and NP194 (1), with the pinned restriction explained in [UD229 §3](unstable229.md), put $O(e^{-c'\sqrt\beta})\|\nabla U\|^2$ on these link events. Apply the same gap three with the indicator now on $h_i U$. This version needs only the fixed star and the NP194 hypotheses. On the rest the conditional gap is at least $6\beta/5$, so $J_p\le o(D)+\sqrt{5 X/(6\beta)}\|q\nabla u\|$. This proves (1).


## 3. Retaining the score without paying for weak pairs

Use the resolvent with $0<b\le1$. For deterministic $0\le l_i\le q_i$ put $p_i=l_i^2$. Write $\mathcal H$ for the weighted Hodge operator on one-forms and
$$
 Q(y)=\langle y,\mathcal H y\rangle
      =\|\nabla y\|^2+2\|y\|^2+\beta E B[y,y]\ge0.
$$
Indeed expanding $\|d y\|^2+\|d_{\beta V}^*y\|^2$ and commuting derivatives leaves the Ricci tensor $2I$ of the unit three-spheres and the derivative $\beta B$ of the drift. Thus $\mathcal H\nabla u=\nabla Au$. The weight $l$ on components commutes with the product connection. Only the mixed blocks of $B$ see its differences. Symmetrizing as in (4) gives
$$
 \left|\ \sum_i p_i\langle g_i,A_i u\rangle-\|l\nabla u\|^2-
                  Q(l\nabla u)/b\ \right|
          \le 9\beta\delta_l^2\|\nabla u\|^2/b .                       \tag{6}
$$
Use $f=u+Au/b$ against each $p_i A_i u$. The last pairing before localization is $\langle l^2\nabla u,\mathcal H\nabla u\rangle/b$. Its difference from $Q/b$ is the ordered sum of mixed pairs with coefficient $\beta(l_i-l_j)^2/(2b)$. First apply this calculation to a finite spectral truncation under $A$. At each fixed size $u$ converges in the graph norm of $A$. Equation (4) controls all $A_i u$, and the unlocalized $Q(\nabla u)=\|Au\|^2$ controls convergence of second derivatives since $B$ is bounded. Thus (6) holds for the original $L^2$ input.

Suppose $F=o(X)$. Use **only** the coarse $N=\sum q_i^2\|g_i-Z_i\cdot b_i\|^2=o(D)$ of WD229 (3). Uniformly over these weights,
$$
 \frac1\beta \sum_i p_i\langle g_i,A_i u\rangle=6 J_p+o(D),\qquad
 \sum_i p_i E\, b_i\cdot\nabla_i u/\sqrt\beta=\sqrt6 J_p+o(D).         \tag{7}
$$
First (4) and (5) give $\sum\|A_i u\|^2=O(\beta^2D)$ since $\|Au\|^2=b^2\|f-u\|^2$. We also have $\sum\|h_i u\|^2=O(D)$. To see this split $u$ at level $c_0\beta$ of $A$ with $c_0>0$ sufficiently small. The lower component has squared gradient at most $19\beta D$. On $s_i\le1/12$ use UD229 §2's free-neighbor test, NP194 (1) and the gap three as for $U$ in §2. Else use the gap at least $\beta/12$. This gives $O(D)$ for the lower component. For the higher component $u'$ we have
$$
 \sum\|h_i u'\|^2\le \|\nabla u'\|^2/3\le C b^2 D/\beta .
$$
Indeed the corresponding projection of $f$ has squared norm $O(D)$ by (4), and $a/(1+a/b)^2\le b^2/a$ for $a>0$.

Drop $s_i<5$ in (7) at cost $o(D)$ by Cauchy, $F=o(D)$ and these bounds. Replace $g_i$ on the retained fibers by $Z_i\cdot b_i$ at cost $o(D)$ by $N=o(D)$. There
$$
 A_i Z_i=(3+\beta U_i\cdot S_i)Z_i,\qquad
 P_i\nabla_i u=\sqrt\beta\,\phi_i P_i(Z_i u),\qquad
 \phi_i^2=P_i(U_i\cdot S_i).
$$
For the first formula use the spherical Laplacian on linear functions and orthogonality of the three defining axes to $S_i$. For the second use left Haar integration by parts as in [RP231 §2](critical231c.md). Each score has conditional norm one. Also $\phi_i=\sqrt{s_i}+O(\beta^{-1})$ and $P_i[(s_i-U_i\cdot S_i)^2|Z_i|^2]=O(\beta^{-2})$ there by the angular tilt, scaling the angle by $\sqrt{\beta s_i}$ against the Gaussian upper and integrating the normalizer up to $(\beta s_i)^{-1/2}$ for a lower. Move $A_i$ onto the score in the first formula of (7). The radial coefficient times the score is still centered. Replacing the two multipliers after normalization by $6,\sqrt6$ costs $o(D)$ since $\sum q_i^2 E(6-s_i)^2|b_i|^2\le6F$. This proves (7).

Completing the square in (6), with $X_p=\sum p_i\|g_i\|^2$, gives
$$
 \boxed{\quad
 \sum_i p_i\|\nabla_i u/\sqrt\beta-\sqrt6 b_i\|^2+
       \frac{Q(l\nabla u)}{b\beta}
 \le 6|X_p-J_p|+171\,\frac{\beta\delta_l^2}b D+o(D).\quad}          \tag{8}
$$
No pointwise comparison of $B$ on two different fields is made.


## 4. Two scales and a sharper statement on tori

For (3) take $l=q$, $b=\beta/\sqrt m$. Then $\delta_l^2\le\delta_{q^2}=O(1/m)$ and (5),(8) give squared error $o(D)$ and $Q(v)=o(bD)$. Thus $\|v\|^2=X/6+o(D)$, proving (3) by the exact formula for $Q$. The scalar $u$ is invariant under the same free gauge rotations because these act by measure-preserving isometries and commute with $A$.

For (2) first take $l_i=\sqrt{q_i^2+\rho^2}-\rho$ at fixed $\rho>0$. It differs from $q_i$ by at most $\rho$ and $\delta_l=O_\rho(1/R)$. Take $b=L\beta t$ with fixed $L\ge1$. The limsup of the right side of (8) divided by $D$ is $O_\rho(L^{-1/2}+L^{-1})$. Replacing $l$ by $q$ in the **norm** on the left costs at most $(\sqrt{19}+\sqrt6)\rho\sqrt D$. Finally truncate $u$ to $a\le M b$ for large fixed $M$. By (4) the squared gradient omitted is at most
$$
 \sup_{a>Mb}\frac{a+18\beta}{(1+a/b)^2}D
       \le \left(\frac{b}{1+M}+\frac{18\beta}{(1+M)^2}\right)D .
$$
Choose $\rho$ small, $L$ large, then $M$ large depending on $\epsilon$. This proves (2) with $L_\epsilon=ML$. Truncation is used only for the norm, without carrying (3) across the truncation.

**No fixed multiplicative broadening for a periodic update eigenvector in the small-$F$ case.** Set $q=1$, $H f=\lambda f$, $0<\lambda\le t$, $F=o(D)$ and write $\nu$ for the spectral measure of $A$ on $f$ with total mass $\|f\|^2$. For sufficiently small fixed $c_0>0$,
$$
 \int_{[0,c_0\beta]}\left|\frac a{6\beta}-\lambda\right|d\nu(a)=o(D),
 \qquad \nu((c_0\beta,\infty))\le C D .                              \tag{9}
$$
Indeed the **first** estimate of (7) holds uniformly for $u=1_I(A) f$ on every Borel $I\subset[0,c_0\beta]$. The requisite bounds on $\|\nabla u\|^2,\sum\|A_i u\|^2,\sum\|h_i u\|^2$ follow by (4) and the low-component argument of §3. Thus
$\int_I(a/(6\beta)-\lambda)d\nu=o(D)$
by $\sum_i\langle g_i,A_i u\rangle=\langle f,Au\rangle$ and $J_1=\lambda\nu(I)$. Take the positive and negative regions separately. The tail follows directly from (4). Since $D=\lambda\|f\|^2$, the fraction of the scalar norm squared outside **any fixed relative window** about $6\beta\lambda$ tends to zero, however small $\lambda$ is. The estimate gives no first-moment bound on the tail beyond $c_0\beta$.


## 5. What the estimate tests

The resolvent changes the integrated signed inequality to one on a field in the Hodge form domain retaining the actual update direction. It bypasses the weak-pair payment, with the full derivative term in its place. A single instability is still allowed under the loss. Next bound
$E B[v,v]+\|\nabla v\|^2/\beta$
above the threshold $-X/(3\beta)$ by a fixed positive multiple of $X/\beta$ on the fields of (3), or exhibit the cancellation at precisely that scale. Use gauge covariance on the covariant derivatives before discarding their squares. For the alternative with $F$ large, (1) with $\epsilon=1/4$ and large $m$ would contradict an upper $\|q\nabla U\|^2/\|\nabla U\|^2<c/40$ uniformly on the indicated nonconstant scalar band. In PC227 choose fixed $c$ below $\gamma W/(M w_{\max})$, bounded away from zero by the sine sums. An exclusion of all $X\ge cD$ there on enough pins would give PC227 (2) and its conditional periodic implication. This interior exclusion is open.

On the scalar Gaussian of PC227 §5 with precision multiplied by $\beta$, the lowest linear Dirichlet sine has update and gradient levels $e/(8+\mu^2),\beta e$ respectively, $e=8+\mu^2-8\cos(\pi/(6R+1))$. Their relative factor is the conditional diagonal times $\beta$. The exact correspondence permits the light mode $\mu=m^{-2}$, which violates the interior exclusion at $t=m^{-2}$ and tends to return one after **any** prior wait over $m$ further steps on the volume-first first oscillator. For $\mu=4/m$ the sine lies above $t$ and the same physical return tends to $e^{-4}$, by the normalized ratio $\exp[-2m\,\operatorname{arsinh}(\mu/2)]$. A projected estimate missing an extra light field cannot suffice.

For the physical implication one still needs PC227's gauge-invariant control of every direction, using the periodic Wilson transfer with both spatial half weights, time links integrated and its own Perron divisor. Its (4) takes the long time arc first, spatial volumes large enough at each cutoff before refinement. A common loss over all waits would pass to a total matched construction with the constants identified. This argument neither establishes that loss nor constructs the matched theory. No simple unselected vacuum or claim for general groups follows.

**Search and verification.** Used the branch arguments cited above including the mixed integration by parts attributed in PC227 §4 to Alexander Ross Cohen. No anisotropic gap estimate is used. The queried alphaXiv copy could not be opened here and the arXiv link suggested by a secondary listing resolved to unrelated material. The estimate in (4) follows from the displayed two-link identity in LK212c §1 by summation. Searches on main de138ed5e845d9bce916d6c91d4e20b413fc55f6 and open PRs for Wilson Hodge resolvent heat bath and Wilson interior gradient spectral gap returned no matches. Targeted literature search on Wilson heat-bath and Langevin spectral comparison supplied no additional premise. Reused [the round-59 recovery](reading228.md), with CR59 and MA59 in the active record. No additional interrupted result identified. [Finite controls](resolvent233.py) use exact sphere moments through fifth order for a pinned pair, reject incorrect signs and missing curvature or localization terms, and test the normalization and two scalar controls numerically. Same-family derivation and hostile reading only. No independent or formal verification.

