# LC253. A single comparison through a long Wilson cylinder

28 December 2026 UTC. Exploratory argument using [LL247 §§1–4](local247.md), particularly its ordinary mean, marked transfer and reflection inputs. Isotropic pure four-dimensional Wilson SU(2), probability Haar, action $H_p=\beta(1-\mathrm{Tr}\,U_p/2)$ once per face. Take stationary time first on periodic spatial side $s$ divisible by eight. Use the true unprojected transfer $P$ in temporal gauge with both spatial half weights, positive Perron conjugation and division by the top eigenvalue per bond, as in [TU252](tube252.md). Then $m\to\infty$, $s/m\to\infty$, $\beta\asymp\log m$ as a hypothesis. No empirical input.

## 1. Joint bound

Take $1\le T\le\beta^2$ consecutive rows and **all** spatial links of a cube of side $1\le r\le B/100$ on each row. Use
$$
 B=\lfloor\beta^{1/29}\rfloor,\qquad n=(T+r)r^3.                 \tag{1}
$$

Let $f$ be **any** real gauge-invariant unit with $\langle f,(1-P) f\rangle\le a/m$ for fixed $a$. Tilt the stationary law by $f^2$ on a row immediately before the padded cylinder below. Denote its reading marginal by $\mu_f$. There is **one probability** $\sigma$, independent of $f$, such that
$$
                   D(\sigma\Vert\mu_f)\le C_a n B^{-4}.           \tag{2}
$$
Here $D$ is relative entropy. The same holds for any common subsequent randomized observation, including local normalized direction posteriors with the patch enlarged to contain their inputs. More generally use at most $\beta^2$ such cubes within the same time window with disjoint outer spatial boxes of side $B$ including boundary. The right side sums over cubes, and the common law can be taken to be the product over cubes. Use the same $B$ and one common exterior tilt before all padded windows.

Unlike TU252, this has no replacement at time seams. For a fixed cube the cost per row for $T\asymp\beta$ drops from $O(\beta^{-1/29})$ to $O(\beta^{-4/29})$. For a whole cube of side $\lfloor B/100\rfloor$ at $B=\lfloor\beta^{1/29}\rfloor$, the cost per row is $O(B^{-1})$. The spatial links enter jointly, including cycles and observations crossing arbitrary time cuts.

## 2. A gauge with short loops at every duration

Restore time links on an open segment with both Perron ends. Invariant endpoint factors and the exterior tilt give the true Wilson specification inside. As in TU252 §2, recover readings by eliminating temporal links on each column and using independent initial Haar vertex frames. Indeed this kernel depends only on the spacetime orbit of the patch including internal time links. Different representatives give results differing before the last randomization by time-constant frames. The randomized output has the desired law by invariance. Apply the same kernel to the changed law.

Surround the patch by a spatial box of side $B$ with margins at least $B/4$, and pad both time ends by $B$ rows. Condition on exterior links including the tangential boundary of each four-cylinder. All links with at least one interior endpoint are variable. No face uses variables from two cylinders. Boundary gauges are determined by this conditioning.

On the spatial boundary choose one root vertex and keep its entire temporal column in the boundary tree. On each slice span its boundary by a tree from this root of depth $O(B)$, filling the entire slice also at both time caps. On every strictly interior slice attach all interior vertices by a spatial tree with one entrance from the boundary root (choose the root in the relative interior of a face). Require a coordinate-ordered subtree on a spatial cube $J$ containing the observed cube with margins at least $2r$, of side at most $7r$. Start the subtree at one corner $o$. A path from the entrance to that corner avoiding the other vertices of $J$ and subsequent breadth first extension give depth $O(B)$. Use the same tree on each such slice. Only the boundary root column is fixed vertically. Set these tree links to identity. The interior Haar change of variables leaves the tree variables independent and absent from the action as in LL247 §3.

Every remaining edge closes a loop with the tree of length $O(B)$, including a temporal edge, whose two spatial paths are connected by just **one** bond on the boundary root column. It has a filling of $O(B^2)$ plaquettes with multiplicity by coordinate swaps. This holds also for boundary coordinates, whose filling may use the interior. Under the exterior tilt the cell estimate of LL247 §2 applies at all these times. Shifting its row by $O(\beta^2+B)$ costs $O_a(\sqrt{(\beta^2+B)/m})$ in first norm. Thus the expected cell action $F_c=\frac14\sum_{p\subset c} H_p$ is at most $9/2+O_a(B^{-4})$ and the probability of $H_p>L\log\beta$ is $O_a(\beta^{-30})$ for sufficiently large fixed $L$.

Use $q(z)=(\sqrt{1-|z|^2/\beta},z/\sqrt\beta)$ for nontree links and zero tree coordinates. With $M=C_0 B^2\sqrt{\log\beta}$, all boundary and free coordinates exist and have vector norm at most $M$ except with probability $O_a(\beta^{-26})$ per cylinder by the filling bound and union bound. Call an exterior good for this cylinder if the boundary is in range and the conditional probability of the small free chart is at least $1-\beta^{-12}$. The failure probability is $O_a(\beta^{-14})$. Condition the exterior on joint goodness, costing $O_a(\#\text{cylinders}\cdot\beta^{-14})$ in entropy. In the rest of the proof treat one cylinder, averaging estimates over this same conditioned exterior.

## 3. Compare entropy before estimating the conditional mean

On a good exterior let $\nu$ be the true conditional law of the free coordinates restricted and normalized on the enlarged chart $|z_i|\le 20M$. Its mean $u$ satisfies $|u_i|\le2M$ by goodness. Extend $u$ and $z$ by the given boundary and zero tree values. Against free Lebesgue measure the density of $\nu$ is
$$
 Z^{-1}\exp(-\|dz\|^2/2+E(z)),\qquad |E(z)|\le
 \Delta=C(T+B)B^3 M^3/\sqrt\beta\le C n B^{-4}.                    \tag{3}
$$
As in LL247 (4), $d$ is the linear curl on all faces. Each quaternion product has vector part $(dz)_p/\sqrt\beta+O(M^2/\beta)$ and real part $1+O(M^2/\beta)$, so the action error is $O(M^3/\sqrt\beta)$ per face. Include Haar Jacobians and absorb constants into $Z$. The last inequality uses $(T+B)\le B(T+r)$ and $B^{14}(\log\beta)^{3/2}=o(\sqrt\beta)$. Importantly, $\Delta$ need not tend to zero.

Let $G$ be the full centered Gaussian on the free variations with density $Z_0^{-1}\exp(-\|dw\|^2/2)$, with zero boundary and tree variations. By the same loop fillings it is proper, every scalar variance is at most $CB^4$, and each color of $dw$ has covariance the orthogonal projection $P_D$ onto curls of zero-boundary variations. Interior tree fixing removes only gradients by the one attachment per connected slice tree. To see this, integrate the variation along each such tree from its boundary vertex to define a potential, zero on the entire boundary. Subtract its gradient. This also shows that the multiple attachments on different slices satisfy the projection condition used in the local box argument. On the event $A=\{\max_i|w_i|\le M\}$, $G(A)\ge1-\beta^{-24}$ on increasing $C_0$. By symmetry $G_A=G(\cdot\mid A)$ has zero mean. Write $G+u$ for the translate. Then
$$
 D(\nu\Vert G+u)=\log Z_0-\log Z-\tfrac12\|du\|^2+E_\nu E(z).
$$
For a lower bound on $Z$ integrate on $u+A$ and apply Jensen to the cross term with $G_A$. For an upper bound use nonnegativity of this same entropy. Hence
$$
 \left|\log Z-\log Z_0+\tfrac12\|du\|^2\right|
       \le\Delta-\log G(A),\qquad D(\nu\Vert G+u)\le2\Delta-\log G(A).          \tag{4}
$$
The Gaussian minimizing curl need never be controlled at the long chart boundary.


For each face $p$ in $J$ within $r+2$ steps of the observed times, we claim
$$
                   E_{\rm ext}|(du)_p|^2\le C_a B^{-4}.           \tag{5}
$$
Use the *actual* vector $Y_p=\sqrt\beta\,\operatorname{Im}U_p$ with the initial vertex framed by the long tree. Its norm is at most $\sqrt\beta$. Put a time subinterval of $B$ bonds around $p$, keeping the full spatial section. Its exterior contains the long exterior. The lateral boundary tree is the restriction of the long one, with the two new caps filled by the long spatial trees on those rows. The spatial trees on the new caps are exactly the original ones, and the remaining interior trees are unchanged. The common rotation at its starting boundary root coming from the preceding boundary column is measurable in the small box exterior. Thus $Y_p$ is exactly the local framed vector up to an exterior rotation. This use of one tree for both conditionings is essential.

Apply LL247 §§2–4 to that one four-box with the same tilt (the shift cost in §2 still applies). Its depth-$O(B)$ tree meets the loop and attachment conditions. On its good exterior the local conditional mean of $Y_p$ equals the linear Gaussian curl mean up to an error with averaged squared norm $O_a(B^{-4})$. In detail, the local chart expansion costs $O(M^2/\sqrt\beta)$ in norm, and its density ratio on the enlarged chart is $e^{\pm 2\delta}$ with $\delta=O(B^{10}(\log\beta)^{3/2}/\sqrt\beta)=o(B^{-4})$. The change of the **centered** linear Gaussian curl mean costs $O(\delta+\beta^{-10})$ by the unit variance bound and the Gaussian tail. The omitted conditional mass contributes in averaged square at most $C\beta$ times its average, which is $O_a(\beta^{-24})$, using also the $O(M)$ bound on the Gaussian mean. Bad exteriors cost the same order. The squared Gaussian curl mean on good exteriors is controlled by LL247 (5), so
$$
 E\,|E(Y_p\mid\mathrm{small\ exterior})|^2\le C_a B^{-4}.
$$
By conditional Jensen the bound holds for the long exterior. Conditioning that exterior on joint goodness costs a factor $1+o(1)$. Restriction to the long chart changes this conditional mean by at most $2\sqrt\beta\,\beta^{-12}$. On this chart the vector differs from the linear curl by $O(M^2/\sqrt\beta)$. This proves (5).

## 4. Remove a temporal potential without paying for its size at each site

On the relevant times write $b_t=u_{(o,t),0}$ for the mean on the time bond at $o$, using positive time orientation. In $J$ put $V=u$ on spatial edges, $V=u-b_t$ on time edges. It has $dV=du$. In the spatial coordinate tree an appended edge is moved through the subsequent axes with $O(r)$ swaps. Its linear coordinate is therefore a sum of $O(r)$ signed spatial curls. On a time bond sum the vertical ribbon along the tree path from $o$ to its spatial location, using that the same tree has zero coordinates on both slices. This gives $V$ as a sum of $O(r)$ temporal curls. In particular (5) gives $E_{\rm ext}|V_i|^2\le C_a r^2 B^{-4}$ on each required edge.

Take a scalar edge cutoff $\chi$ in $[0,1]$ equal to one on the observed spacetime patch, supported inside $J$ and within $r$ time steps of the observations, varying by at most $C/r$ on incident edges. For example use the positive part of one minus the midpoint distance to the closed patch in maximum norm divided by $r$. Set $k=\chi V$ there and zero elsewhere. This vanishes on the fixed tree and boundary. On each face meeting its support subtract one common value of the cutoff when expanding $dk$. With (5) this gives
$$
 E_{\rm ext}\big(\|dk\|^2+|\langle du,dk\rangle|\big)\le C_a n B^{-4}.       \tag{6}
$$
Indeed each squared curl costs $O_a(B^{-4})$ in expectation, including the $O(r^{-2})$ times the squared edge bound, and only $O(n)$ faces are involved. Cauchy bounds the cross term there.

Now choose unit quaternions $g_t$ recursively with $g_tg_{t+1}^{-1}=q(b_t)$ on observed bonds and $g_tg_{t+1}^{-1}=1$ elsewhere. Put $R_t=\operatorname{Ad}g_t$. The rotation can travel far, but $\|R_t-R_{t+1}\|\le CM/\sqrt\beta$. Given the exterior take $w$ from $G_A$. For all free edges starting at time $t$ first set
$$
                  z_i'=u_i-k_i+R_t w_i.
$$
On observed temporal edges alone replace this by the exact chart coordinate of $g_t q(w_i)g_{t+1}^{-1}$. This changes $z_i'$ by $O(M^2/\sqrt\beta)$ since $u_i-k_i=b_t$ there. Spatial readings in the patch already have links $g_t q(w_i)g_t^{-1}$, including the spatial tree links. All links stay in the enlarged chart since $|u_i|\le2M$, $|V_i|\le4M$. The map from free $w$ to final $z'$ is injective there. The absolute log Jacobian is $O(n M^2/\beta)$, since the only nonorthogonal changes are exact left and right unit multiplications in the chart, whose Haar density is proportional to $(1-|z|^2/\beta)^{-1/2}$.

Let $Q$ be this conditional image law. The kernel of §2 applied to the observed patch cancels the entire deterministic gauge $g_t$, so its output is exactly the common law obtained from the corresponding patch of $q(w)$, independent of the exterior and $f$. To check the cost, on every face starting at time $t$,
$$
          (dz')_p=(du-dk)_p+R_t(dw)_p+O(M^2/\sqrt\beta).
$$
Only a neighboring rotation can occur, and the variations are zero on the fixed boundary. The error in half the squared norm summed over all faces is $O(\Delta)$. The expectation of the cross term against $dw$ is zero by symmetry. Comparing the image density of $G_A$ to (3), with (4) and the Jacobian bound, gives
$$
 D(Q\Vert\nu)\le\tfrac12\|dk\|^2-\langle du,dk\rangle
                           +C(\Delta-\log G(A)).
$$
Returning to the actual conditional law adds at most $-\log(1-\beta^{-12})$. Retain independent Haar tree variables. The entropy chain rule with the conditioned exterior, (6) and data processing prove (2), also jointly by conditional independence and the common output laws.

## 5. A test of the actual slowest state, including the direction classifier

Write $D_*=\sum (T+r) r^3/B^4$ over the patches. For any randomized binary classifier and any two eligible tilts, let $e_\pm$ be its two wrong probabilities. By (2),
$$
                       \max(e_+,e_-)\ge \tfrac14 e^{-2C_a D_*}.      \tag{7}
$$
One error under the common law is at least $1/2$. Apply binary entropy on that side, retaining its mass times the negative log error and subtracting at most $\log 2$. If $D_*\to0$, Pinsker gives an $o(1)$ change from equilibrium in variation. For $D_*=O(1)$ there is still a fixed lower in (7). On [FP251 §§4–5](forest251.md)'s pressure assumptions, use the retained observations after its deletions and enlarge for the posterior. Shift the exterior tilt to any row in the block with first-norm cost $o(1)$. Its (5) then gives the smaller pressure root at most $1/2+o(1)$ for $D_*\to0$. If $D_*=O(1)$ both roots cannot approach one, by its §5 at fixed band width one and (7). Neither statement assumes a lower bound on the probability of the rarer event.

There is a stronger accuracy requirement for the specific witness of a slow level. Let $q_*\ge e^{-a/m}$ be a true invariant nonconstant eigenvalue, and normalize the positive and negative parts of a centered real eigenfunction separately to units $u_+,u_-$. Positivity gives $P u_\pm\ge q_*u_\pm$, so each unit is eligible regardless of the norm of its part before normalization. If at a row inside the window both nodal errors are at most $\xi$ under the corresponding squared tilts, displacement in second norm gives
$$
                 2\xi+C(T+B+1)(1-q_*)\ge \tfrac14 e^{-2C_a D_*}.   \tag{8}
$$
Indeed apply the squared triangle inequality with the square root of the wrong-decision probability as multiplier, using $\|u(X_i)-u(X_j)\|_2^2\le2|i-j|(1-q_*)$. Thus accuracy $O((T+B+1)/m)$ requires $D_*\ge c_a\log m$. This treats every such level, including the one giving the worst retention after any finite wait. It supplies no positive lower bound on the energy of that level.

Here is why the demanding accuracy in (8) is attained somewhere in the direction problem. Take the polynomial sides, $K,R$ and bins in [CW251 §§1–2,5](crit251.md), $T=2R+1$. Attach the same **normalized** posterior directly to the true process. Conditional on the exact directions and exterior rows at $\pm(R+1)$, the resulting row density inside is the capped conditional density multiplied before normalization by
$$
                 \prod_{j=-R}^R \frac{e^{-W(X_j)}}{\rho(X_j)}
                      \in[1,e^{T\varepsilon}],
$$
where $\rho$ is the middle density of [GH250 (3)](gauge250.md) against Haar. The two Perron factors and exterior half weights cancel in each conditioning. Consequently any two conditional central laws with the same binned data $U$ differ in density by at most $4e^{2T\varepsilon}$, by CW251 §2 for the capped laws. Mixtures satisfy the same bound. Comparing the conditional variance to prediction at the earlier exterior row as there gives, for every true unit $v$,
$$
 E\operatorname{Var}(v(X_0)\mid U)
       \le 8 e^{2T\varepsilon}(R+1)\langle v,(1-P)v\rangle .
$$
In particular choose the full reversal-invariant binary classifier $A$ comparing $E[u_+(X_0)\mid U]$ to $E[u_-(X_0)\mid U]$. Its two errors under the **true** central nodal tilts are $O((R+1)(1-q_*))$ by disjointness and the two prediction errors as in CW251 §3. No comparison of true and capped Perron eigenfunctions is needed.

Hence for $D_*=o(\log m)$ the full classifier cannot be approximated from these patches with disagreement $O((T+B+1)/m)$ under both true nodal tilts. This also rules out such approximation by a classifier with extra FP251-deletable entries if its remaining posterior inputs fit in the patches. Indeed at each of the two central tilts the deletion proof applies directly to its **wrong event** by time-constant gauge invariance, with multiplicative distortion $e^{o(1)}$ and the same retained randomized kernel on both sides. Add the approximation and full-classifier errors before this comparison. One must not delete entries from the disagreement event itself if it reads the full classifier.

## 6. Replication, controls and decision

At $T\asymp\beta$ one cube of side $\lfloor B/100\rfloor$ costs $O(\beta/B)$, and even $o(B)$ such separated cubes cannot give the accuracy of the full classifier. With the same $T$, fixed-size separated patches require order at least $B^4$ of them to attain that accuracy. A single patch of side $r$ fails for every $T=o(\beta B^4/r^3)$ in range. This is a statement about nodal prediction, not a fixed pressure loss at all these sizes.

For $j$ independent draws of the **whole path** use the product reference at cost $j C_aD_*$. Repeating a posterior draw $j$ times conditional on one path uses one common kernel and costs at most $C_aD_*$. A conditional success probability $z$ then gives all-success probability $E z^j$ rather than $(E z)^j$, and the former can equal $E z$. At either fixed error probability at least $v$, $\lceil 2/(\eta v\epsilon^2)\rceil$ independent trials per tilt suffice to check both such probabilities to relative error $\epsilon$ with failure chance at most $\eta$, by Chebyshev and a union bound. This presumes exact draws and a test fixed independently of them. The lower (7) guarantees only one such probability.

A hidden static fair sign with fresh independent reads correct with probability $1/2+c/B^2$, $0<c<1/4$, permits a common fair product reference of cost $-\tfrac T2\log(1-4c^2/B^4)$ against either sign. Majority error is at most $(1-4c^2/B^4)^{T/2}$ by the binomial exponential bound. Thus even the improved cost for $r=1$ need not give fixed overlap at $T\asymp\beta$. For a discriminating test tensor the observed path with an **unobserved** independent sign of persistence $e^{-g/m}$. The normalized retention of its centered eigenfunction over $\lfloor m\rfloor$ more steps is $e^{-g\lfloor m\rfloor/m}$ at any wait. This costs a fixed fraction for fixed $g>0$ and none in the limit $g\downarrow0$. The same patch comparison (2) holds for the enlarged slow units. Apply it to the marginal square tilt by the pointwise second norm in the hidden variable. This is invariant, and its Wilson form is no greater than the enlarged form by conditional Cauchy on consecutive hidden states. The argument works for the gapless sign tower of [JH253 §5](joint253.md) as well. These controls change the dynamics. They do not give the extra sign to the direction posterior or preserve the conclusion about the full classifier on the enlarged system.

**Source transfer.** Reused [the OpenAI record](reading-openai.md), with direct reading in [the preprints](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints) at that revision. Euclidean build/intro.tex 54–102 contrasts one common index with three independent wires. In the respective build/main.tex files, Arithmetic 2077–2127 forces every fixed distance deficit down by replication with bounded total slack. Adelic 418–466 subtracts the global product inequality to control the sum of expected local deficits. Simultaneous 936–985 balances changes to two wire dimensions at the midpoint. Dedekind 6064–6131 chooses the minimizing clause after lowering, the active facet before, and uses a common starting system to cancel the unchanged pressure. Here one chart and its normalization in (4) are common to all faces, (5) compares two conditionings in the same frame, and (6) charges only the localized change after subtracting the original quadratic cost. The rotation on the entire cylinder can be far from identity. Its successive changes are what enter the action. No compatible global height or bounded replication slack for real Wilson likelihoods has been obtained.

Separately read [Levent Alpöge's outline](https://alpo.ge/remark.pdf) pp. 1, 4 items 8–10, 12 and 14–16 on multiplicity from iterated theta lifts, cost, divisibility, the common Bessel period and averaging over characters. For the distinct December Alpöge–Anonymous–Claude project-zeros work see [Sutherland's verification record](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) lines 3–23. Read [the unofficial source mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P), M71675.lean 38–92 on independent auxiliary data and simultaneous metric and residue requirements, M62381.lean 58–98 on rounding the square-root scale and the prime window, M98999.lean 55–111 on splitting the shifted sum and using nonnegativity, M13249.lean 16–end on conditional assembly. No equivalence to the official archive or Lean replay is claimed. Retaining the common period here means keeping one full conditioned path. The product and noisy-sign tests show why multiplicity across those observations cannot be counted as independent samples. Neither divisibility nor an automorphic lift is available. No arithmetic theorem is assumed.

Main searches at de138ed5 for “Wilson tube Gaussian”, “Wilson temporal seam”, “Wilson conditional Wilson curvature” and the open PR search “Wilson tube” returned no matches. A targeted literature search for weak-coupling Wilson local Gaussian comparisons with a conditioned boundary found no matching estimate among the returned results. [Finite checks](cylinder253.py) test the rotation, Jacobian, signs and controls. Same-model critical reading of §§1–4, no independent check or formal audit.

**Decision.** Retire the time-seam cost on these spatial patches. Test gluing across many neighboring spatial boxes while keeping the random incoming frame on each shared boundary. For the same classifier, an error of order $1/m$ per patch is not needed for an exclusion if the total comparison cost is $o(\log m)$ and the resulting prediction error is $m^{-c}$ for some fixed $c>0$. At present even the estimate for isolated patches adds over space. A fixed loss on all splits after any wait, [GA30.5](activation30.md#limits-and-discrimination), unselected vacuum uniqueness, a nonzero interacting total match and the general group construction remain open.
