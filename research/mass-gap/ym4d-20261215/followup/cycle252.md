# CY252. A common law for arbitrary short Wilson cycles under competing slow signals

28 December 2026 UTC. Working argument on [GH250](gauge250.md)'s ordinary isotropic four-dimensional SU(2), probability Haar, action $H_p=\beta(1-\operatorname{Tr}U_p/2)$. Use its **true unprojected** stationary transfer $P$ in Markov representation, including both spatial half weights, both Perron ends and divisor $\lambda$ per step. Stationary time first at fixed periodic spatial side $s\in8\mathbb N$, then $\beta\asymp\log m$, $s/m\to\infty$. No empirical premise, phase selection or sharp weak-coupling coefficient.

## 1. Comparison and signal loss

Observe any finite deterministic set $J$ of spatial link and time pairs in $[-R,R]$, $R=O(\log m)$. In each connected component of the spatial graph forgetting multiplicities pick one rooted spanning tree. Let $a_v$ be depth, $j_v$ the number of different times vertex $v$ occurs. For a nontree edge $e$ choose a filling of its fundamental loop by $A_e$ elementary squares, counting multiplicities in a reduction by swaps and backtracks. Allow $A_e=\infty$ if none is used. Define
$$
 D=|J|+\sum_v(j_v-1)a_v^2+
     \sum_{(e,t)\in J,\ e\text{ off tree}}\min(\beta,A_e^2).
$$
For components with at most $n<s$ distinct edges this is at most $C|J|(1+n^4)$. A fundamental loop lifts to a closed lattice walk and can be sorted by axes and canceled with at most $n^2$ perpendicular swaps.

Let $f$ range over **all** real invariant units with $\langle f,(1-P)f\rangle\le b_0/m$, $b_0$ fixed. Write $\mu_f$ for the row path on $[-R-1,R+1]$ weighted by $f(X_{-R-1})^2$, and $\mu_f^J$ for its observed marginal. For one probability $\sigma_J$ independent of $f$,
$$
                  D_{\rm KL}(\sigma_J\Vert\mu_f^J)\le C D .       \tag{1}
$$
The order matters. Hence for any common test $0\le F\le1$ on these observations and any two such units,
$$
         \max\{E_{\mu_+}(1-F),E_{\mu_-}F\}\ge \tfrac14 e^{-2CD}.  \tag{2}
$$
Apply (1) to the Bernoulli kernel with probability $F$. One of the two errors under the reference is at least half. Binary relative entropy is at least that error times the log reciprocal of the corresponding tilted error minus $\log 2$.

The same holds for any observations of the normalized spatial posterior in [FP251 §2](forest251.md) upon enlarging $J$ to contain all links in incident spatial plaquettes at those times. Conditional on the true rows the required kernel uses only that enlargement, since the good face draws factor by face and the anchors and exits by link. Apply data processing. **The price is independent of the posterior radius**. The raw comparison avoids approximating an exit center or paying separately for every bin.

## 2. A coarse bound suffices

We use the cell reflection and marked-transfer argument of [ST227 §1](tilt227.md) and [LL247 §2](local247.md), requiring just a constant bound. Here is a short justification of the scale input. On an $s^3\times T$ torus fix all temporal links except one seam to identity by successive gauge changes with Haar Jacobian one. For the partition function at $\beta/2$ discard everything except the nonseam temporal faces. Integrating one spatial time chain at a time gives at most $(C\beta^{-3/2})^{3s^3(T-1)}$, by the radial integral on the three-sphere. At $\beta$ put all remaining $3s^3 T+s^3$ links inside a chord ball of radius $\beta^{-1/2}$ about identity. All face costs are bounded, giving at least $e^{-C s^3 T}(c\beta^{-3/2})^{3s^3 T+s^3}$. Thus the log ratio per site has limsup at most an absolute constant as $T\to\infty$ through multiples of eight **at fixed cutoff**.

Mark one unit four-cube on every crossing by $e^{F_c/2}$, $F_c=\frac14\sum_{p\subset c}H_p$. The cell reflection bound charges the log ratio times $1/s^3$ since full occupancy reduces the coupling by half. Even trace roots on the invariant space bound the symmetric marked crossing norm by $C$ after restoring the time links. For $u=|f|$ this bounds $E[u(X)u(Y)F_c]$ on an adjacent pair. By symmetry the change to $u(X)^2$ costs at most $\|F_c\|_\infty\langle u,(1-P)u\rangle\le 12\beta b_0/m$. Changing the tilt row by $l$ costs $2\sqrt{2lb_0/m}$ in first norm by spectral displacement. Consequently
$$
 E_{\mu_f} H_p\le C,\qquad
 E_{\mu_f}|X_{t+l,e}-X_{t,e}|^2\le C\min(1,l/\beta)              \tag{3}
$$
for every relevant face and $l\ge1$ in the window. A temporal face is evaluated in temporal gauge. For the second bound apply $1-z^l\le l(1-z)$ to the four coordinates of $f(X)X_e$, whose summed one-step squared displacement is $O(1/\beta+1/m)$ by the face bound. Subtract the displacement of $f$ and shift the tilt as above. This is [RE251 (2)](repeat251.md) with no sharp mean hypothesis.

## 3. Change the chords before changing the frames

For each spatial vertex put $L_v(t)$ equal to the product of original links along its root path at time $t$, with inverses as needed. For each observed off-tree pair $e=(v,w),t$, replace its link by an independent uniform draw in the chord ball of radius $\beta^{-1/2}$ about $L_v(t)^{-1}L_w(t)$. Condition on all other links, leaving their marginal unchanged. The expected squared displacement per replaced link is at most
$$
               C\beta^{-1}(1+\min(\beta,A_e^2)).
$$
Indeed use (3), bi-invariance of chord distance and the triangle inequality in second norm over the filling, or the diameter two.

Call this changed law $Q_0$. Then $D_{\rm KL}(Q_0\Vert\mu_f)\le CD$. To see the normalization explicitly, the original conditional density is proportional to $e^{-S_*}$ where $S_*$ sums all affected face terms. The tilt and the two ends are exterior. If $u$ links change, its integral is at most $(C\beta^{-3/2})^u$ by keeping only the incoming temporal bond of each changed link and integrating from latest time to earliest. The new density is at most $(C\beta^{3/2})^u$. Finally $E_{Q_0} S_*\le CD$ by the displacement bound, (3), and at most four links per face and six faces per link. This proves the entropy bound even for touching chords.

## 4. Adaptive frames with the selection cost included

At each nonroot vertex use only its own observation times. Draw an independent trajectory $Z_v$ starting Haar with successive independent left increments uniform in chord balls about identity of radii $d_l=\min(1,\sqrt{l/\beta})$ for gaps $l$. Roots have $Z=1$. At those times prescribe the frame $q_v(t)=Z_v(t)L_v(t)$. Interpolate at equal speed along shortest arcs, constant beyond both ends, identity for all other vertices. Apply the frames to the changed rows by $x_{vw}\mapsto q_v x_{vw}q_w^{-1}$. A read tree edge becomes $Z_v Z_w^{-1}$ and a chord is uniform in the ball of radius $\beta^{-1/2}$ about that product, independently conditional on the $Z$'s. This defines the same $\sigma_J$ for every tilt.

The frames depend on the path. Use a reference probability $\rho$ on frame schedules with the same interpolation and independent initial Haar values at nonroots, with independent left increments $r$ of density proportional to $\exp(-\beta|r-1|^2/l)$. Its normalizer is comparable to $d_l^3$. Given the changed path, the actual schedule instead has initial Haar and successive translated uniform balls of the same radii $d_l$, possibly depending on earlier frames. For each increment,
$$
 E |r-1|^2\le C (1+a_v^2)d_l^2
$$
by (3) along the tree, unchanged under $Q_0$. Thus the joint law $Q$ of path and schedule before applying frames satisfies, with $B(q)=\beta\sum_{v,t}|q_v(t)^{-1}q_v(t+1)-1|^2$,
$$
 D_{\rm KL}(Q\Vert\mu_f\times\rho)+E_Q B(q)\le CD .              \tag{4}
$$
Use the conditional entropy chain rule and the arc-to-chord ratio at most $\pi/2$, paying $C\beta|r-1|^2/l$ over each gap.

For deterministic $q$ write $\Delta_q$ for the increase of the temporal action. All other factors of $\mu_f$ are invariant under the row changes, including the squared tilt. Choose a companion schedule by **inverting the relative steps** $q_v(t)^{-1}q_v(t+1)$ independently and accumulating them in time. Pointwise,
$$
 \Delta_q+\Delta_{\rm comp}\le C B(q),\qquad
 E_{\mu_f}e^{\Delta_q}\le e^{C B(q)} .                            \tag{5}
$$
Indeed on one edge the new temporal dot product is $x\cdot (a y b^{-1})$ for the two relative steps $a,b$. Pair with $x\cdot(a^{-1} y b)$. The linear errors add to scalar multiples from $a+a^{-1}-2=-|a-1|^2$ and likewise for $b$. The two mixed errors are bounded by $2|a-1||b-1|$. Sum over incidences, then use $E_{\mu_f}e^{-\Delta_{\rm comp}}=1$ by Haar change of variables. Pointwise inverse frames would not generally implement these steps.

By Jensen applied to the exponential with change of measure, (5) gives $E_Q\Delta_q\le D_{\rm KL}(Q\Vert\mu_f\times\rho)+CE_QB(q)$. The entropy after applying the frames and retaining the schedule, relative to the same product law, equals the original joint entropy plus $E_Q\Delta_q$ by a change of variables at fixed schedule. This argument works also when $f$ has zeros since the zero set is invariant up to null sets. Marginalization and (4) now prove (1).

## 5. What this excludes at a physical stride

Take even $b\sim m$ and mark any test $F$ from §1 at the middle of a true stationary segment from $-b/2$ to $b/2$. Write $w_F$ for its operator norm as in [CW251 §3](crit251.md). With $d=b/2-R-1$,
$$
         \min(w_F,w_{1-F})\le \sqrt{1-e^{-2CD}/4}
                                   +2e^{-cd/\beta}.              \tag{6}
$$
By GH250 §1, discarding the noninvariant part of each endpoint before applying $P^d$ costs at most the displayed additive term. The middle kernel is dominated by the unmarked one. If both restricted norms on invariant endpoints exceed $1/2$, choose real near-maximizing endpoints separately for each. The left unit $u$ for either test has $\|P^d u\|\ge1/2$ for sufficiently close approximants. For $f=P^d u/\|P^d u\|$, the bound $\sup_{0\le z\le1}(1-z)z^{2d}\le1/(2d+1)$ gives the required fixed $b_0$. Cauchy bounds the absolute testing form by $(E_{\mu_f}F)^{1/2}$ or its counterpart for $1-F$. Use (2) then let the approximations improve. The small-norm case is immediate.

Consequently in [FP251 §§1–5](forest251.md)'s joint setting ($K$ fixed sufficiently large, polynomial sides, $k/(\beta N)\to\infty$ even, truncation and cap errors as there), the smaller of the two $D_k$ roots is bounded by the right side of (6) plus $o(1)$ for $J$ the enlarged residual. Indeed the trace upper, cap comparison and conditional leaf and long-path replacements apply with the invariant endpoint squares above. Equivalently use FP251 (5) at fixed band width one for near-unit norms and the contradiction in §5 there for the fixed-loss conclusion. Thus **any bounded residual**, including plaquettes at arbitrary times, has a fixed loss. The deletions refer only to posterior observations. No raw Haar deletion of long cycles is asserted.

There is a further scale consequence independent of circle errors. Suppose the true invariant transfer has a centered real eigenfunction of eigenvalue $q\ge e^{-a/m}$ for fixed $a$. Normalize its positive and negative parts separately to units $u_\pm$. Each has form cost at most $1-q$ by positivity, even when one sign has tiny mass. Under the two tilts $u_\pm(X_0)^2$, the sign at zero gives zero error. For a proposed $J$-based predictor with both errors at most $\epsilon$, moving either tilt to $-R-1$ gives error at most $2\epsilon+4(R+1)(1-q)$ by the squared triangle inequality. Hence
$$
                  2\epsilon+4(R+1)(1-q)\ge e^{-2CD}/4.            \tag{7}
$$
In particular attaining error $O((R+1)/m)$ requires $D\ge c\log m$ for large $m$. For bounded spatial components this requires order $\log m$ entries even at arbitrary time separations. Without a component bound it requires at least $c(\log m)^{1/5}$ entries by §1. The same applies after the posterior enlargement, which multiplies the count by at most a constant. This concerns accurate discrimination of the two normalized nodal parts. It does not infer their absence from small matrix elements.

## 6. Simultaneous tests, multiplicity and adverse controls

The reference is chosen once on the union of entries. In (4) the same frame pays for all neighboring links. Omitting the conditional entropy of its selection would allow choosing a favorable frame at no cost. For $p$ genuinely independent copies the entropy in (1) multiplies by $p$. If $p$ posterior samples share the same underlying path the *joint* kernel still costs only (1), but an event with conditional probability $z$ now has all-success probability $E z^p$, possibly $E z$. Only independent full paths give $(E z)^p$. At an error probability at least $v>0$, $\lceil2/(\eta v\xi^2)\rceil$ independent paths per tilt suffice for both fixed errors to relative tolerance $\xi$ with failure probability at most $\eta$ by Chebyshev. This presumes exact tilted draws, not reuse of time marks or selection of the test on those samples. The guaranteed lower in (2) applies to just one error.

For a control take a common hidden fair sign and $j$ independent noisy reads, correct with probability $3/4$ given the sign. Fair product readings have entropy $j\log(4/3)/2$ against either sign law, yet majority has both errors at most $(\sqrt{3}/2)^j$ by the exponential moment at $\log 3$ for the count of mistakes. A cost linear in the number of readings is compatible with exponential reliability. More severely, tensor the observed process with an unobserved two-state process having one-step nonconstant eigenvalue $e^{-g/m}$. Its sign gives smaller restricted root approaching $(1+e^{-g})/2$ for $b/m\to1$ and $k\to\infty$, using exact central labels on the two-state circle. A fixed $g>0$ costs a fixed fraction, $g\downarrow0$ fails the full test and $g=0$ gives an additional vacuum. The added sign changes none of the original observed marginals under its two nodal tilts. These are comparison models only.

**Source transfer.** Reused the separate [tensor](reading-openai.md) and [Alpöge](reading-alpoge.md) records. Direct reading in [OpenAI's preprints](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints) at that revision, in the respective build sources. Euclidean intro.tex 54–88 contrasts one common bit and three independent wires. Arithmetic main.tex 2085–2117 uses repeated wires to force each fixed distance error to $O(1/j)$ with bounded total slack and combines tests by multiplication. Adelic main.tex 427–459 pays expected local gaps from a common logarithmic height using the product inequality. Simultaneous main.tex 940–979 balances the two changes in wire dimension at the midpoint. Dedekind main.tex 6069–6118 selects a clause after lowering and an active facet before, then uses a common starting system. Here (4) pays for adapting the common record, (5) cancels linear errors by a paired change, and (2) permits either sign to be the expensive one. No number-field height, integral facet comparison or bounded slack under arbitrary replication has been obtained for the Wilson weights.

Separately, [Levent Alpöge's original outline](https://alpo.ge/remark.pdf) pp. 1 and 4 items 8–10, 12, 14–16 places multiplicity in iterated theta lifts, with a cost for each lift, divisibility, a shared Bessel period and averaging over characters. For the December Alpöge–Anonymous–Claude work read [Sutherland's verification record](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) lines 3–23 and [the unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P) M62381.lean 50–88 (converting the prime window to rounded square-root scale), M98999.lean 66–95 (splitting the truncated difference and extending a nonnegative sum). No archive comparison or Lean replay here. The product test above checks whether a common period can replace repeated sampling. Neither divisibility nor a free multiplicity gain follows. No arithmetic theorem is assumed.

Main searches for “Wilson chord holonomy” and “Wilson posterior cycle” and the open PR search “Wilson chord” returned no matches. A targeted search for a Wilson entropy comparison via gauge rotations found no matching estimate among the returned excerpts. [Finite checks](cycle252.py) exercise the normalization, paired rotations and failure cases. The lead derived the entropy construction, with a same-model critic checking the chord replacement and suggesting the individual vertex schedules. No independent or formal review.

**Decision.** Retire bounded residuals as witnesses. The restriction to forests and the sharp one-cell asymptotic have both been removed for this result. The noisy sign still permits the full logarithmic observation budget to matter. Next test whether the cost for $O(\beta)$ consecutive repetitions on a fixed patch can be made $o(\beta)$ by retaining typical local fluctuations instead of replacing each observation. For a physical edge one needs a fixed loss for *every* split in CW251, including dense, winding and arbitrarily rare ones. The signed [GA30.5](activation30.md#limits-and-discrimination) bound, interacting total match, uniqueness in an unselected limit, and general-group construction remain open.
