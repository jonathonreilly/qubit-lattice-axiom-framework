# SHL44. A first moment on a full packet cell and an exterior characteristic estimate

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, shell44. Same-family working argument on [MW44 §§1–6](matching44.md), the local estimates of [WB43](bccheck43.md) and the scale check of [DC44 §3](driftcheck44.md), with all their stated local inputs. The large outer scale in DC44 §3 is avoided. No independent verification or formal certification.

## 1. Statement

Use the ordinary isotropic four-dimensional pure Wilson SU(2) law, product probability Haar and action $\lambda^2\sum_p(1-\operatorname{Re}U_p)$ with half trace, $\lambda=\sqrt\beta\to\infty$. Take even tori of shortest period $n$, or the stationary law with infinite time taken first and shortest spatial period $n$. Let $r$ be dyadic with
$$
 \lambda^{9/10}\le r\le\lambda^{37/36-\delta},\qquad n/r\to\infty
 \qquad (0<\delta<1/100\ \text{fixed}).
$$
Use a positive corner dyadic tree on a fixed multiple of $r$ in an embedded lift. Put $F_{ij}^T(x)=\lambda\operatorname{Ad}_{T_x}\operatorname{Im}U_{ij}(x)$ on positive face bases. A fixed incoming path of $O(\log r)$ signed straight runs in this lift is allowed. For **every** deterministic real face array $w$, including color components, supported there with $|w|\le C_0r^{-2}$, write $Z=\langle w,F^T\rangle$ and $v=\langle w,Pw\rangle$, where $P=dd^*\Delta^{-1}$ on infinite lattice two-forms componentwise in color. Then
$$
 \mathbb E|Z|\le C,\qquad
 \sup_{|B|\le1}\left|\mathbb E B(e^{itZ}-e^{-t^2v/2})\right|
       \le C D^{-2}+o_D(1).                                      \tag{1}
$$
In the second bound $B$ is measurable in raw links outside a concentric box of side $C_*Dr$, $D$ sufficiently large dyadic then fixed. Constants are uniform in $w$, $t$ on compact intervals and $B$, with fixed support, tree and amplitude bounds. $C_*$ is geometric. No derivative bound on $w$ or limiting profile is needed. A finite list of trees on a common root can first be changed to one such tree at $o(1)$ first-norm cost by [WB43 §5](bccheck43.md). Use their actual incoming paths. All estimates on the Wilson law are conditional on the cited inputs.

## 2. A compact score on the original law

Fix a large dyadic $D$ and use a common tree of side comparable with $Dr$ with the region of the calculation in its interior. To enlarge a given tree make it a subcell in such a tree, for example by alternating lower and upper children as in [DC44 §3](driftcheck44.md). First follow the original incoming path. Then reverse the new path from the larger corner to the old corner, and finally follow the enlarged tree. On the old cell the added links then cancel exactly, as in WB43 §5. The new common trunk has $O_D(\log r)$ runs. It cancels between prefixes for every local rotation comparison, but its derivatives must be included in [MW44 §6](matching44.md).

Let $a$ be a deterministic face array on this tree with $|a|\le C_D r^{-2}$, $S=\langle a,F^T\rangle$. Take deterministic compactly supported one- and three-forms $h,l$ with a fixed proportional interior margin, put $b=dh+d^*l$, and require
$$
 |h|+|l|\le C_D/r,\qquad |\nabla h|+|\nabla l|\le C_D/(rM),\qquad
 M\asymp\lambda^{5/6-\delta/4}\ \text{dyadic}.
$$
For smooth $g$ with bounded $g,g',g''$ the estimate is
$$
 \mathbb E B\left[g(S)\langle b,F^T\rangle
             -g'(S)\langle a,dh\rangle\right]=o_D(1).              \tag{2}
$$
Constants allow a fixed bound on the three sup norms. Only the exterior $B$ of §1 is used. In particular $B=1$ is allowed.

Here are details of the localization and uniformity in (2).

* In MW44 (11) use $g(S')-g(S)$, where $S'$ replaces precisely the listed cells by the linear chart readings. Both probability norm bounds follow from the same bounds on the change of the linear statistic before applying the phase, as proved there. The change from $g'(S')$ to $g'(S)$ in the deterministic derivative term uses the first-norm estimate times $\|g''\|_\infty$. All moving path terms cost at most the original bounds times $\|g'\|_\infty$. Keep the frame multiplier, perform the projected-normal integration against $g(S)$ before changing it, and retain the entire polarized energy in MW44 (12). On each patch $B$ is fixed in the raw exterior under both differentiations and all bounds are on original marginals. This works for measurable $B$ by conditioning on the raw exterior in the local identities, or by bounded approximation. The coexact part uses the adjacent first-norm estimate in MW44 §6. Thus the error per unit patch is MW44 (13) with $\tau=M/r$.
* For the frame comparison one may use [WB43 (9)](bccheck43.md) directly at first common side $s$. It gives $O_{\log}((\sqrt s+s/\sqrt M)/\lambda)$ including the connector. This uses only the doubling of [XR42 §1](cross42.md) up to a fixed multiple of $Dr$. On a patch where $O$ is differentiated even the added trunk meets the varied region in only $O_D(M\log r)$ occurrences. Local chart and cell inputs at side $M$ have the required diverging period margin. No chart of side $r$ or larger is used.
* Multiply $h,l$ by the hats of [BC43 §4](cross43.md) at spacing comparable to $M$ before differentiating. The two displayed size bounds above allow patch factor $C_D\tau$, including all hat derivatives. The count is $O_D(\tau^{-4})$, and for first common side $s>M$ it is $O_D(\tau^{-4}M/s)$ by counting coordinate cuts at spacing $s/2$ within $O(M)$ of each patch. Indeed $s\le C_D r$. Summing the frame costs gives at most logarithmic losses over $\sqrt M/\lambda$ times the full count. The total error up to such losses is at most
$$
 C_D\lambda^{-1}\big(\tau^{-3}\sqrt M+\tau^{-1}M^{9/10}+\tau^{-5}\big).
$$
The three exponents at the upper endpoint are $-19\delta/8$, $-1/18-39\delta/40$, $-1/36-15\delta/4$, all negative. The estimates of MW44 §§1–6 at this $M$ use the local parameter check in DC44 §3. All cutoffs and omitted tails are priced before the sum. Finite-window passage to the stationary law at fixed cutoff applies first to continuous exterior cylinder tests. Bounded measurable exterior tests follow by $L^1$ approximation there, since the readings are bounded at each fixed cutoff.

In particular if $a=b$ also obeys the face amplitude bound, then $\langle a,dh\rangle=\|dh\|_2^2\le\|a\|_2^2$ by orthogonality in the counting norm. With $g(z)=z/\sqrt{1+z^2}$, $B=1$, use $zg(z)\ge |z|-1$ and $0\le g'\le1$ to obtain
$$
 \mathbb E|\langle b,F^T\rangle|\le 1+\|b\|_2^2+o_D(1).           \tag{3}
$$
This tests the compact statistic itself. A characteristic function limit alone would not justify (3).

## 3. Absorb the far shell at the same cell size

Let $A_r$ be the supremum of $\mathbb E|\sum_x w_x F^T_{ij}(x)|$ in **vector** norm over all scalar real weights bounded by $r^{-2}$ on one translated side-$r$ cell, all positive face orientations and positive corner trees with the fixed axis orders allowed. It is finite at each cutoff, for instance by $|F|\le\lambda$. A common prefix can be removed pointwise in this norm. Use a fixed finite enlargement of the class of tests with exact zero total in each orientation, support of diameter at most $C_1r$, $|w|\le C_1r^{-2}$, $C_1$ independent of $D$ and large enough for the differences below. Let $H_r$ be the corresponding supremum in vector norm on positive common trees of side between $r$ and $C_2r$ containing the support, with $C_2$ a fixed sufficiently large constant.

For such a zero-total test take $u=h_\infty=d^*\Delta^{-1}w$ or $u=l_\infty=d\Delta^{-1}w$ on the infinite lattice, so $dh_\infty+d^*l_\infty=w$ by the Fourier identity off zero. The estimates of [SH40 §2](shield40.md) give
$$
 |u|\le C/r,\quad |\nabla u|\le C\log(2r)/r^2,\qquad
 |u(x)|\le C r^3 |x|^{-4}\quad (|x|\ge 2C_1r+O(1)),               \tag{4}
$$
taking an origin in the support. For the first two estimates sum $(1+|x|)^{-3}$ and $(1+|x|)^{-4}$ over the support against $C_1r^{-2}$. The far estimate subtracts the kernel at the origin and uses $\sum |x|\,|w_x|\le Cr^3$. In particular the rough-weight logarithm is harmless because $M\log(2r)/r\to0$.

Cut both potentials by the same smooth scalar function equal to one through radius $Dr/2$ and zero past $Dr$, with differences bounded by $C/(Dr)$. Use the resulting $h,l$ in (2) and write $b=dh+d^*l$. In $b-w$ only the cutoff commutators remain. Indeed the undifferentiated common cutoff multiplies $w$ exactly, and all shifted coefficient differences are covered by the product rule. Thus
$$
 \operatorname{supp}(b-w)\subset\{Dr/2-O(1)\le|x|\le Dr+O(1)\},
 \qquad |b-w|\le C D^{-5}r^{-2}.                                  \tag{5}
$$
The constants here are independent of $D$. This yields $\|b\|_2\le C$ and the conditions of (2)–(3). Apply (3) separately in three colors to bound the vector first moment. Cover the shell in the enlarged tree by $O(D^4)$ actual dyadic subcells of side $r$. On each subcell remove the prefix inside the vector norm and apply the **definition** of $A_r$ with the actual restricted weights in each orientation. This costs at most $CD^{-5}A_r$ per cell, without any stochastic decorrelation. Hence
$$
                         H_r\le C+(C/D)A_r+o_D(1).                 \tag{6}
$$

For $A_r$ remove any common prefix and translate the corner to zero. On $[0,r)^4$ use
$$
 a_r(x)=16 r^{-2}\mathbf 1_{\{x\in(2\mathbb Z)^4\}},\qquad
 \sum_x a_r(x)=r^2.
$$
Subtract $c a_r$ with $c=r^{-2}\sum w_x$, so $|c|\le1$. This difference costs at most $H_r$. Only the fixed array $a_r$ must be reflected. Put $X=\sum a_r F^T_{ij}$, $X'=X\circ\theta$ for the site reflection across $x_i=0$ in the **first** face axis. The paths lie in the positive closed half, and the reflected paths in the negative closed half. Conditional on tangent links on both fixed planes the two halves have independent identical reflected laws by direct Wilson plaquette factorization. For a third conditionally independent copy $X''$, use $2X=(X+X')+(X+X'')-(X'+X'')$. Thus
$$
                       2\mathbb E|X|\le3\mathbb E|X+X'|.           \tag{7}
$$
The estimate passes from even tori at each fixed cutoff to the stationary law. No uniform first-moment assumption is used in that passage.

**Exact reflected base.** Every selected $x$ is the lower corner of its last side-two tree cell. In any axis order the path to $x+e_i$ is precisely the path to $x$ followed by the positive $i$-link. Put $z=\theta x$, $q=z-e_i$ and reflect the entire tree to $T^-$. Then $T^-_q=T^-_z U_i(q)^{-1}$. The reflected plaquette based at $z$ is
$$
 U_i(q)^{-1} U_j(q) U_i(q+e_j) U_j(z)^{-1}
       = U_i(q)^{-1} U_{ij}(q)^{-1} U_i(q).
$$
Taking imaginary parts gives exactly $X'=-\sum_x a_r(x) F^{T^-}_{ij}(\theta x-e_i)$. All shifted bases are in the reflected tree. This parity choice uses arbitrary-array bounds and avoids estimating a one-site shift on a rough test.

Change both positive-face readings to one positive tree of side $O(r)$ with incoming path from zero by WB43 §5, including its reversed-axis case. The first-norm error is $O_{\log}(r^3/(\lambda M^{5/2}))=o(1)$. The resulting difference has exactly zero total, so (7) gives
$$
                     A_r\le (5/2)H_r+o(1).                        \tag{8}
$$
All support enlargements in defining $H_r$ can be fixed before choosing $D$. Combine (6) and (8) and choose one fixed dyadic $D$ with $(5/2)C/D<1/2$. Absorption proves $A_r\le C'$ eventually. Decomposing a fixed multiple of $r$ into its side-$r$ cells and summing orientations and colors yields the first assertion of (1).

## 4. Return to a general exterior test

For the original $w$ of §1 repeat the cutoff in §3 without assuming zero total. The far estimate in (4) becomes $Cr^2|x|^{-3}$, and (5) now gives $|b-w|\le C D^{-4}r^{-2}$. Use the just-proved bound at **side $Dr$** on the bounded number of such subcells covering this shell. For each fixed $D$ the side $Dr$ eventually obeys the hypotheses with $\delta/2$ and $n/(Dr)\to\infty$. Consequently the first moment bound there is independent of $D$ in upper limit. Since $D^{-4}r^{-2}=D^{-2}(Dr)^{-2}$ this proves
$$
              \limsup \mathbb E|\langle b-w,F^T\rangle|\le C D^{-2}.
$$
The use of $Dr$ here is after absorption at a single scale. Applying (6) to a nonzero-total array at the same scale would lose the small factor needed for absorption.

Apply (2) with $a=w$ and $g(z)=e^{itz}$. On the support of $w$ one has $dh=Pw$ exactly, so $\langle w,dh\rangle=v$. The shell estimate and $|B|\le1$ give, for $f(t)=\mathbb E B e^{itZ}$,
$$
              |f'(t)+tv f(t)|\le C D^{-2}+o_D(1).
$$
Integration with $f(0)=\mathbb E B$, $0\le v\le\|w\|_2^2=O(1)$ gives (1). This uses the true original test in the multiplier and does not infer a first moment from weak convergence. In particular the result does not assert uniform integrability of squares or convergence of a total continuum family.

**Sources and control.** Used [sources43](sources43.md), the local documents above at the [round 43 head](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/699306ae252373aef5f7608c1fd4d4bdb98722e0) and the round 44 drafts. Searches for Wilson Hodge shell and Wilson shell reflection on main and open PRs gave no matching argument in the results inspected. The latter PR search returned a recovery index with unrelated entries. Targeted literature searches on site reflection and weak-coupling curvature led to the site-plane variant in Pietro Menotti and Andrea Pelissetto, [Osterwalder–Schrader positivity for the Wilson action](https://doi.org/10.1016/0920-5632(88)90171-5), abstract. The conditional copies in (7) follow here from the pure nearest-plaquette density. No external theorem enters. The [finite control](shell44.py) tests exponents, cancellation, the reflection sign and the absolute-moment test. It does not verify the asymptotic Wilson inputs. Both the construction and mass gap for the supplied law and the general Yang–Mills problem remain open.
