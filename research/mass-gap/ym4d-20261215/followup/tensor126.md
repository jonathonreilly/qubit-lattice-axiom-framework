# ET126. Entropy cost of all failed Wilson exchanges

21 December 2026 UTC. OpenAI GPT-6.3 Astra max, tensor_walls. Working argument, same family. Independent verification open. No empirical or framework input.

## 1. An exponentially small saving

Use [NW124](neutral124.md)'s four-dimensional isotropic pure Wilson SU(2) comparison circle, probability Haar, plaquette action $\beta(1-\operatorname{ReTr} U_p/2)$, both spatial half-weights, all temporal transports and a spatial flat-center average in **each** gap. Let $R$ be the ordinary transfer divided by its true Perron value, $P_0$ the flat-center projection and $g_L=\log\operatorname{Tr}P_0R^L$. For dyadic $m$, $s=m^{12}$, $S=s/m$, $c'\log m\le\beta\le m^B$, even $cm\log S\le L\le s$, fix $c,c',B>0$. Use [ST125](strip125.md)'s mesh
$$
 4\le b\le\sqrt m,\quad b\mid s,\qquad b^5\log(2+\beta)\le c_*\beta,\qquad
 b^4\log(2+\beta)=o(m)
$$
with $c_*$ sufficiently small. For any fixed $\epsilon,A>0$ take sufficiently large constant thickening and wall half-width $O(b\log m+b^4\log(2+\beta))$ in NW124, allowing independent deterministic shifts. Write $P$ for the **actual** joint law of the two thickened adjoint records. For all sufficiently large $m$ and every probability tilt $T\ll P$,
$$
 \boxed{\quad g_L\le I_T(C_0;C_1)+(1+\epsilon)D(T\Vert P)+m^{-A}.\quad} \tag{1}
$$
Only finite right sides need proof. No likelihood height or second moment bound is assumed. One sparse dyadic choice is $b\asymp\min(m^{1/5},(\beta/\log(2+\beta))^{1/5})$ with a small prefactor. It uses $O(s^3/b)$ links per layer. At $\beta\asymp\log m$ the half-width remains $O(b\log m)$. The constants are independent of the tilt, its cost and the saving below.

For any $\nu\le P$ and any integrable signed or complex rank-$k$ density $F$ against a common product reference, put $r=\nu(1)-\|\nu-F\|_1>0$, with no factor of one half. Then
$$
 \boxed{\quad g_L\le\log k+(1+\epsilon)\log(1/r)+m^{-A}.\quad}          \tag{2}
$$
Indeed let $M=\|F\|_1\ge r$, $z=(\nu\wedge |F|)(1)\ge(M+r)/2$ by reverse triangle. Thus $z\ge r$ and $z^2\ge Mr$. By [RK125 §1](rank125.md) there is a product probability $Q$ with $|F|\le kM Q$ by the determinant-maximizing column basis. For $T=(\nu\wedge|F|)/z$, $I_T\le D(T\Vert Q)\le\log(kM/z)$ and $D(T\Vert P)\le\log(1/z)$. Use (1). In particular the mass may be $\exp[-o(s)]$ with half that mass allowed as first error and $\log k=o(s)$. There is no additive reconstruction error to compare with the mass.

For any product probability $Q$ the same proof with $T$ the restriction of $P$ to $\{dP\le e^a dQ\}$ normalized to mass one gives
$$
 P\{dP\le e^a dQ\}\le\exp[(a-g_L+m^{-A})/(2+\epsilon)].              \tag{3}
$$
For $\theta=(1+\epsilon)/(2+\epsilon)$ use instead the normalized geometric mean $dT\propto dP^\theta dQ^{1-\theta}$. Then $g_L\le -(2+\epsilon)\log\int dP^\theta dQ^{1-\theta}+m^{-A}$ by cancellation of the two log densities. The integral uses a common dominating measure. Positive overlap makes both relative entropies finite by bounding $x^\theta|\log x|$ by a constant times $1+x$.

## 2. Why entropy can replace a probability cutoff

Replace $C_0$ by the unthickened raw wall $W_0$, then by the central spatial row $X_0$. Do the same on side one. At each replacement write $(Z,Y)$ for the current pair with $Z$ to be replaced by $X$. Extend the current tilt to the **original** field and auxiliary coupling at this stage by its density on $(Z,Y)$ alone. Push it to $(X,Y)$ and start the next extension afresh from that density. The relative entropy to the corresponding true law never exceeds the initial $D=D(T\Vert P)$ by projection. A single tilt of the entire history would generally change hidden conditional laws at later steps.

In both couplings $X$ is the original first record. They give a partner $X'$ independent of $Y$ given $Z$ before tilting, by taking the second copy's record after a measure-preserving involution which leaves the first copy's $Y$ unchanged. This independence persists under the current density on $(Z,Y)$. The increase of pair information is at most $I_T(X;Y\mid Z)$. Here $T$ also denotes the corresponding extension at each step. We bound each increase by $\epsilon D/4+o(m^{-A})$.

We use two elementary inequalities. If a discrete label $J$ has size $j(J)$ and $\sum_J e^{-w j(J)}\le 1+\delta$, then $H_T(J)\le w E_T j+\delta$. If $E_{\rm true} e^{v j}\le 1+\delta$, then $v E_T j\le D+\delta$. Both follow by nonnegativity of relative entropy against the normalized exponential reference. Constants below can depend on $\epsilon,A,c',B,c$.

**Lifts.** Take $Z=C_i$, $X=W_i$. As in NW124 §3 condition two copies on their common adjoints in the thickening and form their relative sign cochain $z$. Use thickening $10h$ for a large fixed integer $h$. Let $\Gamma$ consist of the entire marked components meeting a wall face and having at least $h$ faces, with $j$ their total size. The remaining components meeting the wall have the compact primitives of NW124. Sum those primitives to $u$. On the wall $d=D_{\rm cell}(z-u)$ consists precisely of the faces of $\Gamma$ there. Choose a deterministic wall cochain $a(d)$ with coboundary $d$, taking $a(0)=0$. Existence follows from that same equation. The wall cochain $z-u-a(d)$ is closed. As in NW124 remove its spatial flat class using one change on the arc with **both** seam variables adjusted, then its vertex gradient. Apply those two corrections and $u$ simultaneously to both fields. On the wall the total correction is $z-a(d)$. All choices depend only on the unchanged $z$. The product of the weights is preserved because only the small components' face values interchange. Haar on unobserved links and conditional sign counting on observed links are preserved. The opposite band stays fixed. Consequently $X$ is determined by $X'$ and $\Gamma$ by the residual sign $a(d)$, and $I_T(X;Y\mid Z)\le H_T(\Gamma)$.

For $j\ge h$ the number of possible labels is at most $\exp(w_0j)$ with $w_0=C(1+\log m/h)$. There are at most $j/h$ roots among polynomially many wall faces, at most $2^j$ compositions of the sizes and $C^j$ walks of rooted spanning trees in the bounded-degree face graph. For each specified set of $j$ marked faces NW124 §3 bounds its joint probability by $8\exp[(D_0/2-\beta/16)j]$ with $D_0=40+6\log(2+\beta)/s$. This uses the *single* joint exponential bound on the whole set and Cauchy on the two copies. It applies also to components touching the thickening boundary. Choose $h$ large. Then $v=\beta/64$, $w=w_0+(A+4)\log m/h$ give both exponential estimates above with $\delta=O(m^{-A-2})$ and $w/v\le\epsilon/4$ for all sufficiently large $m$. The empty label has size zero. This proves the required price.

**Tubes.** Take $Z=W_i$, $X=X_i$. Use [WS124 §§2,5](walls124.md)'s common-wall coupling with spatial endpoints, the mixed bound [CW124 (5)](tensor124.md) and [ST125 §4](strip125.md). Write $\ell=\log(2+\beta)$. Use candidate length $\lceil C_0 b\ell\rceil$ and $n=\lceil C_1(\log m/\ell+b^3)\rceil$ separated candidates on each side, synchronizing the positions across tubes. Apply the marked exchange independently in its choice of boundaries in every tube having a mark on **both** sides. Leave the others untouched. The exchanged segments are separated by fixed walls, and the boundary minima and interior factors are invariant as in WS124 (3). This is a measure-preserving involution on the retained variables **after integrating the open candidate interiors**, even with arbitrary coupling of tube exteriors. Write $\Lambda$ for the failed tubes and $j=|\Lambda|$. The rows $X,X'$ agree off the nonwall middle links of $\Lambda$.

For an absolute $c_1>0$ and sufficiently large $C_1$,
$$
                    \Pr_{\rm true}\{j\ge t\}\le e^{-c_1 n\ell t}
              \qquad(t\ge1).                                      \tag{4}
$$
Color the cubes by their three index parities, possible since $s/b$ is even. Of $t$ failures at least $\lceil t/16\rceil$ occur in one color on one specified side. For $a$ specified such tubes examine the $an$ windows there. Any prescribed $l$ windows of these have joint ineligibility probability at most $8\,2^l(2+\beta)^{-10l}$. Indeed the strip witnesses in ST125 (4) stay disjoint on a common crossing also across this color, since the closed spatial cubes are separated. Different windows of the same tube have disjoint time padding. Use the bracket $(2+\beta)^{-40}$ there, NW124 (2) for the entire list of each copy, then Cauchy and the $2^l$ assignments. If at least half are ineligible sum over subsets. Otherwise the conditional thinning coins give at most $(2+\beta)^{-4an}$ for all to fail by CW124 (5). The result is bounded by $8\cdot4^{an}(2+\beta)^{-5an}+(2+\beta)^{-4an}$. Sum over 16 choices and at most $s^{3a}$ lists, with $a=\lceil t/16\rceil$. Increasing $C_1$ proves (4).

One must charge the continuous missing coordinates even after disclosing the label. Write $X_G,X_B$ for the nonwall coordinates off and on $\Lambda$. Since $(\Lambda,X_G)$ is a function of $(\Lambda,X')$,
$$
 I_T(X;Y\mid Z)\le H_T(\Lambda)+I_T(X_B;Y\mid Z,\Lambda,X_G)
               \le 2H_T(\Lambda)+C b^3\ell E_T j .                 \tag{5}
$$
For the second bound fix a possible label $\lambda$ but **first leave its occurrence unconditioned**. Under the current tilt, given $Z,Y$ and the complementary coordinates, the block in $\lambda$ has density at most $\exp(C b^3\ell|\lambda|)$ against product probability Haar. Indeed the tilt fixes only $Z,Y$. The single-link full conditional is proportional to $e^{u\cdot x}$ on the unit three-sphere with $|u|\le6\beta$. A cap of radius $(1+|u|)^{-1/2}$ about the maximum gives supremum at most $C(1+|u|)^{3/2}$. Marginal conditioning averages this bound, so multiply along the at most $C b^3|\lambda|$ links. Now conditioning further on occurrence of $\lambda$ divides the density bound by $T(\Lambda=\lambda\mid Z,Y,X_{G(\lambda)})$. The expected negative log of this denominator at the chosen label is at most $H_T(\Lambda)$, by convexity of $p\log p$ applied separately for each fixed $\lambda$. The expected relative entropy of the block to Haar bounds the last conditional information. This proves (5) without uniform control after label disclosure.

Take $w=(A+42)\log m$ for $\Lambda$ since there are at most $s^{3j}$ labels of size $j$. Use $v=c_1n\ell/2$ by (4). Increasing $C_1$ makes both errors $O(m^{-A-2})$ and $(2w+C b^3\ell)/v\le\epsilon/4$. This completes the four replacements.

Finally for the resulting row law $T_*$ and true row law $\Pi$, $g_L\le I_{T_*}+D(T_*\Vert\Pi)$. Indeed the affinity of $\Pi$ with the product of the two tilted marginals is at most $e^{-g_L/2}$ by the norm-one nonnegative kernel $P_0 R^{L/2}$. Jensen against $T_*$ gives the inequality. Summing proves (1).

### 2a. A complete internal slab for the same padding

Let $d=O(b\log m+b^4\ell)=o(m)$ be the padding just used, counting the thickening and spare layers. For any integer $1\le H\le L/2-4d$, take two closed slabs $[0,H]$ and $[L/2,L/2+H]$, including both spatial endpoints and all $H$ intervening temporal transports. Place a flat-center insertion in the middle of each gap. Take the two adjoint wall records on the **whole** respective intervals with the same padding on either side, using one translated grid throughout each interval. Write $\Pi_H$ for the true pair of complete slabs and $P$ for this pair of wall records. In (1)–(3) one may replace $g_L$ by
$$
                -2\log\|\sqrt{\Pi_H}\|_{\rm op},                      \tag{5a}
$$
with the entrywise square root of the density in product reference. No $H$ multiplier in the padding is needed.

In the tube step take the two spatial endpoint rows together as $X$, putting the two lists of padding windows strictly outside the entire closed slab. Exchange all intervening links in successful tubes as in WS124 §2, keeping spare layers to exchange the tree variables and raw endpoint rows. Only the two rows need agreement, so there are still at most $C b^3$ missing coordinates per failed tube in (5). The neutral comparison NW124 (2) fits since each thickened band lies strictly in a half-circle, and the number of roots is still polynomial. The wall complex still retracts to a spatial two-skeleton, so the lift proof is unchanged. Under the true law, conditional on the four endpoint rows, the two slab interiors are separately drawn from their ordinary bridges, by the plaquette factorization and the exterior placements of the seams. Thus the maximum product affinity of the slabs equals that of their endpoint pairs. In one direction project to endpoints, and in the other append these same two bridge kernels to the endpoint product test. Jensen at the final pair therefore gives (5a). The entropy extensions use only the endpoint pairs, without any claim on conditional interiors under an arbitrary tilt.

## 3. Conditional ranks and the actual information in the label

Allow any finite disintegration $P=\sum_i p_iP_i$, even from hidden links. For each selected label take $\nu_i\le P_i$ with approximation $F_i$ of rank $k_i$ and saving $r_i>0$ as in (2). Set $r_i=0$ elsewhere, $a=1+\epsilon$, $B_*=\sum_i p_i r_i k_i^{-1/a}>0$ (omit zero terms). Form the joint tilted experiment
$$
 \rho_i=p_i r_i k_i^{-1/a}/B_*,\qquad
 J\sim\rho,\qquad T_i=\mathcal L((C_0,C_1)\mid J=i)
 =(\nu_i\wedge|F_i|)/(\nu_i\wedge|F_i|)(1).
$$
Use the resulting **tilted** information throughout. Then
$$
  g_L\le -a\log B_*+
  I(J;C_0)-I(J;C_0\mid C_1)+m^{-A}
  \le -a\log B_*+\min_{l=0,1}I(J;C_l)+m^{-A}.                        \tag{6}
$$
Indeed $D(\sum_i\rho_iT_i\Vert P)\le D(\rho\Vert p)+\sum_i\rho_iD(T_i\Vert P_i)$ by projection. The difference of the two label informations in (6) is exactly $I(C_0;C_1)-I(C_0;C_1\mid J)$, symmetric between walls. The proof of (2) bounds $I_{T_i}+aD(T_i\Vert P_i)$ by $\log k_i-a\log r_i$. Substitution in (1) yields (6). This allows different column spaces in every fiber. A count of labels alone can be arbitrarily pessimistic, as for a redundant independent label. For a uniform perfect copy of $N$ letters, reading the common letter as $J$ gives $B_*=1$ and the necessary price $\log N$, even with rank one in every fiber. In the same transfer comparison $R=I$, $Z_L=N$, keeping $k$ diagonal letters gives $r=k/N$ in (2), sharp as $\epsilon$ decreases to zero. These are comparisons with exactly observed rows.

Independent tensor powers add $I$ and $D$ for product tilts. For a joint tilt on $n$ independent wall pairs, apply (1) to each pair conditional on the entire past of pairs. The divergence chain adds exactly, and the sum of the conditional pair informations is at most the information between the two entire sequences by the chain rule and nonnegativity. Thus the left side becomes $ng_L$, and the additive error $nm^{-A}$. A signed tensor product has multiplicative ranks but the first error against the product of normalized laws can grow to the telescoping bound $(1+u)^n-1$ for initial error $u$. No saving under replication is presumed.

## 4. Falsifiers, reading and decision

On the [MP112](match112.md) phase calibration, take the infinite-volume phase first at each cutoff on its stated premises. Use the auxiliary circles at the same coupling. Under [TL125](lifts125.md)'s remaining hypotheses, (2) with $\log k+\log(1/r)=o(s)$ or (6) with $-\log B_*+\min I(J;C_l)=o(s)$ at $L\sim C m\log S$ would imply edge at least $21/(11C)$ on the bounded buffered completion. Here $C>0$ is fixed, one common subsequence is used, and arbitrary waits come after joint fixed-window refinement. The two periods of [round 125 (2)](sources125-slow.md) can also use these prices with $\log(1/r)$ in place of the earlier restricted tolerance. The phase, matching and uniformity premises have not been derived here.

Conversely the [CR125](critic125.md) motion input in TL125 (5) as used in round 125 gives $g_L\gtrsim s$ at $C\le21/(11 E_\xi)$. Hence on those premises every $\log k=o(s)$ has $r\le e^{-\Omega(s)}$ there, even at the boundary. This excludes exponentially small savings beyond the range of the old total variation comparison. The zero-deleted massless gas costs at least order $(S/\log S)^3$ in log heat, and a gas of fixed mass above $3/C$ has vanishing log heat by [IQ125 §3](tensor125.md). These are spectral comparisons only. For actual full-row tests, $\lceil s\rceil$ independent neutral two-state resets of physical rate $S^{-2}$ have $g_L\sim s\log2$, irrespective of positive stationary masses. At fixed rate above $12/(11C)$ the log heat tends to zero and [RK125 §2](rank125.md)'s converse with period adjustment applies. A single slow reset passes the little-oh price. Without the phase returns the heat test alone misses it.

Check why one TV estimate would fail. For the uniform perfect copy, erase the first letter with probability $p$, recording an erasure symbol. Redraw the erased letter uniformly. Row recovery then has TV error at most $p$ and the erasure event has a rank-one sublaw of mass $p$. At $p=N^{-\alpha}$, $0<\alpha<1/(1+\epsilon)$, (2) fails with any vanishing additive error. The Wilson input is the simultaneous cost of failed exchanges charged against the information capacity of their missing coordinates.

Targeted main and open-PR searches for Wilson adjoint wall entropy tilt, Wilson marked component relative entropy, and signed low-rank Wilson transfer returned no match. Literature searches on smooth entropy comparison, reconstruction and low-rank approximation led to Bartosz Regula, Ludovico Lami and Nilanjana Datta, [Theorem 4, proof (41)–(43)](https://arxiv.org/pdf/2501.12447#page=13), on optimizing a testing constraint with an explicit positive slack, and Gábor Braun and Sebastian Pokutta, [Proposition 2.1, (3) and binary data processing](https://arxiv.org/pdf/1504.05492#page=2), on entropy and arbitrary reconstruction events. We use direct elementary estimates for the entire label distribution, including the second charge in (5). Neither source provides the Wilson joint tails. [Finite diagnostics](tensor126.py) test the label corrections, conditioning cost and rank bounds.

21 December decision. Try (6) with a hidden label carrying little information about one selected wall under the successful tilt. Revert to common rank when every useful label retains large one-wall information and the conditional correction is small. No required upper on this joint signal at sufficiently large fixed $C$, interacting identification, independent verification or mass gap follows.
