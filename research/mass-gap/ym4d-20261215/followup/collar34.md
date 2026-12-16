# CT34. Use the observation tree for the Wilson derivatives

16 December 2026 UTC. Exploratory argument on the ordinary isotropic Wilson SU(2) torus, probability Haar, $\lambda=\sqrt\beta$. Use [P34](period34.md) §§1–4, the elementary and local Ward inputs there, and [P34+](period34-plus.md) (1)–(2) on its even periods $n,u\ge4096\lambda^{5/8}$. The single mean assumption P34+.1 follows, for example, from [AN34](scalar34.md) (1) on those periods. No value of the second coefficient is used. The notation $\lesssim$ permits fixed powers of $\log(2\lambda)$. The transfer $\mathcal R$ is divided by the actual Perron top, $Z_u=\operatorname{Tr}\mathcal R^u$.

**Strongest conclusion.** With the [high-order rectangle argument](period34-high.md) and the angular and time-odd estimates specified in §6, for every even $n,u\ge4$ and $\beta\ge 2$ we obtain
$$
 \log Z_u\lesssim \left(\frac{n}{\min(n,u,\beta^{1/4})}\right)^3. \tag{0}
$$
The proof uses the normalized circle itself, including for $u<\beta^{1/4}$. It bypasses AN34's second coefficient, DA33.R and P34+.1. The remaining steps are conditional on the local and transfer identities cited in §6 and the entropy comparison in P34. The logarithms may depend on $\beta$.

**Fallback with the low moments only.** Put $\alpha=71/155$. Then
$$
 \log Z_u\lesssim n^3\lambda^{-3\alpha}=n^3\beta^{-213/310}.        \tag{1}
$$
With the full AN34 (1) and $n,u\ge8192\lambda^{12431/19832}$ the exponent of $\beta$ improves to $85413/123950$ as in §5. We also give a criterion that reaches the square-root scale. All heat estimates include the commuting flat-neutral projection by domination.

## 1. The two costs

Let $m=\lfloor\lambda^{2/5}\rfloor$. For every rectangle $W$ of positive side lengths at most $s\le C_0\sqrt\lambda$ we have
$$
 \|\lambda(1-W)\|_2^2\lesssim s,\qquad
 \|\lambda(1-W)\|_4^2\lesssim s\,b(s),\qquad
 b(s)=\max(1,s/m)^{13/9}.                                      \tag{2}
$$
Indeed P34+.2 gives both through $m$. For the fourth norm above $m$ start the two-cut estimate of [DA33.R](divergence33.md) at $m$, with the other side held fixed. Its initial mixed moment is at most the fourth moment by Cauchy. Each doubling costs at most $(65/12)^{1/4}<2^{11/18}$ in the fourth norm of the combined moments. For a length $L>m$ partition the integer quotient into distinct binary lengths times $m$, keeping a remainder less than $m$. The triangle inequality on the conjugated subloops sums a geometric series. First extend one side with the other at most $m$, then extend the other by the same argument. This gives $\sqrt m(s/m)^{11/9}$ in fourth norm, proving (2). All rectangles in the doublings are embedded below the half-periods.

In fact for $h\le\sqrt\lambda$ a positive integer tending to infinity, the argument below needs just (2) through $C_0 h$ for a sufficiently large fixed $C_0$, with any nondecreasing $b\ge1$ satisfying $b(C_0 h)\lesssim b(h)$. We keep P34+.1 and the angular high-order strip bound there for chart tails. It gives
$$
 \boxed{\quad \log Z_u\lesssim \frac{n^3}{h^3}
                   \left(1+\frac{h^4}{\lambda^2}b(h)^2\right).\quad} \tag{3}
$$
The two gains are to avoid changing the frame in the drift and to differentiate only the observed variables. A one-direction seam alone does not pay the square of its own fourth-moment cost.

## 2. Exact common frame, including negatively traversed tree edges

Use the tiles, collar $D$, earlier edges $A$, new edges $U$, boundary edges $S$ and prioritized cell tree of P34 §§1–2, with dyadic paths inside each rectangular cell as in P34+ §4. Use the common product partition including extreme singletons. For each cell restrict the increasing paths of a dyadic cube at its lower corner. Use one enclosing dyadic side comparable to $h$ for all cells. Complete this to a tree of a surrounding rectangular box of side $O(h)$ containing the support of the common cutoff and a margin. For example, partition the exterior by the same coordinate endpoints and the extra intervals on either side, use the same internal cell trees, connect the exterior cells by a contracted tree and attach it by one edge to the lower corner of $D$. The contracted exterior is connected, since one coordinate can remain outside while the others change. Root the tree at this corner of $D$. Use a common smooth cutoff $\chi$ equal to one through radius $16h$ about its center, zero beyond $32h$, with the usual difference bounds. Enlarge the surrounding box by fixed factors as needed. Every root path has length $O(h)$ and $O(\log(2h))$ straight segments. The interior tree is unchanged.

Write $P_x$ for the rooted transporter and $V_e=P_xU_eP_y^{-1}$ for $e=(x,y)$ in positive orientation. For deterministic imaginary coefficients $k_e$ define
$$
 D_k U_e=(P_x^{-1} k_e P_x)U_e.
$$
The divergence is zero for product Haar. If the path to $x$ uses $e$, it ends by traversing it backwards. Then $P_x=P_yU_e^{-1}$ and the variation is $U_e(P_y^{-1}k_eP_y)$ with $P_y$ independent of $U_e$. Otherwise the variation is left multiplication independent of that link. In particular for $q_x=\sum_{f\in{\rm path}(x)}\pm k_f$,
$$
 (D_kP_x)P_x^{-1}=q_x,\qquad
 D_k V_e=(q_x+k_e)V_e-V_e q_y.                                   \tag{4}
$$
The signed sum follows by differentiating the path in order, using the prefix up to the positive tail even on a reversed step. Thus for $k_f=h_f\xi$ in one color the exact flow used in [QW21.8–10](matching21.md) holds, with signed path sums. No assumption of monotonicity of the whole tree enters this calculation.

For each positive edge in direction $j$ let $a_e$ be the side of the smallest common dyadic subcell of its two endpoints in that cell. Use the enclosing side for inter-cell edges. This depends only on coordinate $j$ of the base. Inside a cell the chord norm ignores the shared path and depends only on the unique internal tree path between its endpoints. That path lies in their common dyadic subcell, independently of where the contracted tree enters the cell. Sorting the remaining $O(\log(2h))$ signed segments by axis costs at most that many squared rectangular swaps, each of sides at most $O(a_e)$. For crossing edges use the entire tree path. Thus
$$
 \mathbb E|\lambda(1-V_e)|^2\lesssim a_e,\qquad
 \|\lambda(1-V_e)\|_4^2\lesssim a_e b(C_0h).
$$
Here $C_0$ covers all fixed path-length factors. The order-120 norm of the same scaled chord is $\lesssim h^{3/2}$ by the angular strip argument P34+ §1 (or [UT34+ §1](tensor34-plus.md)). This includes links in the extended box. No chart assumption is needed for the chord estimates.

At dyadic side $l$ the number of coordinate positions of scale at least $l$ in one direction is $O(h/l)$ by counting dyadic seams and the boundedly many original cell cuts. Consequently the sum of $a_e$ in the extended box is $\lesssim h^4$. On the observed edges $A,U,S$ it is $\lesssim h^3$, since they are tangential to a bounded number of three-dimensional planes. On an $ij$ face the opposite $i$ edges have identical scale, as do the opposite $j$ edges. The number of faces with these two scales $l,t$ is $O(h^4/(lt))$ by the product count. This is deterministic. There is no probabilistic independence of the links.

## 3. Estimate the full drift by taking its curl

Let $G=\Delta^{-1}$ on the infinite lattice acting componentwise. On all internal faces write $F_i$ for the scaled imaginary plaquette in the tree frame, $B=dG\chi\omega$ where $\omega$ represents $k\mapsto\lambda D_kH_W$, and $A_i=F_i-B_i$ as in P34. This $A_i$ is a residual, distinct from the set of earlier edges. P34+.1 and the separate lower bounds of P34 §5 give $\mathbb E\beta(1-\operatorname{Re}U_i)\le3/4+O_{\log}(\lambda^{-2})$ in each orientation. Use QW21.1 and QW21.8–10 in the tree (4). At each mark the deterministic cutoff loss is $O(h^{-4})$ since the annulus is at distances comparable to $h$. The squared potential weights in the Hessian are bounded by $C(1+|z-i|)^{-6}$, summable in dimension four. Sum over the marks **before** charging the framed-edge costs. Including the direct insertions,
$$
 \sum_{i\subset D}\mathbb E|A_i|^2
 \lesssim h^4(h^{-4}+\lambda^{-2})+
              \lambda^{-2}\sum_{e\ {\rm extended}}a_e
 \lesssim 1.                                                     \tag{5}
$$

Let $X'=\lambda\ell(V)$ in the smooth odd chart of P34 §3, zero on tree edges. On a face choose the larger of the two scales $l\ge t$. Denote its signed factors in cyclic order by $a,b_0,c,d_0$, with $a,c$ on the larger scale. Put $w=ab_0cd_0$ and $z=|1-b_0|+|1-d_0|+|1-w|$. The discrepancy of the sum of logs and the imaginary product is bounded near identity by
$$
 C(|1-a|+z)z .
$$
Indeed substitute $c=b_0^{-1}a^{-1}wd_0^{-1}$. The discrepancy vanishes identically when $b_0=d_0=w=1$, and its first differential vanishes at all identities. The estimate also holds if the marked product starts at a different cyclic position, by the same two vanishing statements using the corresponding conjugated $w$. The length of $1-w$ is unchanged. This avoids a term $|1-a|^2$ on a single large seam.

Using (2), the elementary fourth norm of $\lambda(1-w)$ and Hölder, the squared second norm of $(dX')_i-F_i$ is at most $C\log^C(2\lambda)lt\,b(h)^2/\lambda^2$ plus the chart tail. The full product-chart exception probability in $D$ times $\lambda^6$ is $\lesssim\lambda^6 h^4(h^{3/2}/\lambda)^{120}=o(1)$. This also covers all scaled Taylor errors there by boundedness. Sum the two-direction counts of §2.

With $C$ the full fundamental cycle matrix, $\Sigma=CGC^*$ and $L=X'-CG\chi\omega$, the curl of the second term extended by zero on tree edges is exactly $B$, since the tree potentials telescope. [P33E.2](period33-ext.md) is invariant under changing tree by removing an exact gradient, and applies to this rectangular box by bounded side ratios. Therefore
$$
 \mathbb E|\Sigma^{-1/2}L|^2
 \le C\mathbb E\|dL\|^2
 \lesssim 1+h^4 b(h)^2/\lambda^2.                                \tag{6}
$$
For any restriction $J$ of the chord coordinates the same upper bound holds with $\Sigma_J,L_J$, by minimizing the full quadratic form over the missing coordinates.

## 4. Differentiate on the surface only

Now take $J$ to be the non-tree entries of $A,U,S$, and $H_J=C_JG\chi$. The exact [P33.3](period33.md) Ward identity applies on this marginal by (4). Write $\Sigma_J+D_{1,J}$ for its derivative matrix. For one scalar output on a chord $e$ in $J$ let $v_e$ represent
$$
 k\longmapsto \lambda^{-1}D_kX'_e-C_e k
$$
in that color. By (4), every insertion on the two root paths and the edge costs $C|1-V_e|$ by smoothness of both trivialized chart derivatives and their values at identity. Count the two occurrences of a shared edge before summing. Thus $\mathbb E\|v_e\|^2\lesssim h a_e/\lambda^2$. The column of $D_{1,J}$ is exactly $H_J v_e$, since the cutoff is one on the cycle supports. By P33.2 on these paths and $\Sigma_J\ge I/16$ from the private pivots,
$$
 \mathbb E\|\Sigma_J^{-1/2}D_{1,J}\Sigma_J^{-1/2}\|_{\rm HS}^2
 \lesssim \sum_{e\in J} h a_e/\lambda^2\lesssim h^4/\lambda^2.    \tag{7}
$$
The Green row sums along each straight segment are bounded. Combining $O(\log(2h))$ segments costs at most a logarithm by Green Cauchy. Doing this on every bulk chord would lose a power of $h$.

Apply P33 §5 interpolation at $\lambda^{-48}$ to (6)–(7) on the marginal, then P34 §3's exact-chart step. Its log-density bounds still hold since there are $O(h^3)$ coordinates, trace $\lesssim h^4$, and a non-tree chord variation still leaves the tree fixed. Use the product-chart bound in §3 above. This gives
$$
 D_{\rm KL}(\mathcal L(Z_J)\Vert\mathcal N(0,\Sigma_J))
       \lesssim 1+h^4 b(h)^2/\lambda^2,\quad Z_J=\lambda\log V_J .
$$
P34 §4's conditional Gaussian calculation concerns precisely this marginal. Cell connectivity, the bounded inter-cell constraints and $O(h)$ path lengths are unchanged. The Haar-root argument in P34 §2 therefore transfers the bound to $I(U;S\mid A)$, up to logarithms. P34 §1 sums over $O(n^3/h^3)$ tiles, proving (3).

## 5. Powers, replication and checks

Take $h=\lfloor\lambda^\alpha\rfloor$ in (3). With (2), $4\alpha-2+(26/9)(\alpha-2/5)=0$, proving (1). Alternatively the direct P34+.2 fourth moment gives the smaller $\alpha=4/9$ without the extra doubling argument. In P34.13 use the new endpoint $(\lambda')^{-3\alpha}$, $v$ the even ceiling of $4096\lambda^r$, $\lambda'=\lambda^{8r/5}$ and $r=12431/19832>5/8$. Then $(24\alpha/5)r=401/200-r=85413/61975$. This gives the integrated bound in §1's period convention with the larger margin stated above. If (2) holds instead with $b(s)=1$ up to logs through $C_0\sqrt\lambda$, (3) gives $n^3\beta^{-3/4}$ up to logs directly.

The common period is unchanged. For $k$ independent copies the entropy cost multiplies by $k$. For the pair-ratio estimator the exponential of the resulting log-heat bound, times the inverse squared relative accuracy, is still the sufficient number of independent circles per constant-confidence batch as in P34 §6. The free massless nonzero oscillators satisfy the stronger square-root criterion's heat conclusion on these periods. No physical lower edge, matched limit or unique continuum vacuum follows. A remaining problem is to control the cost of conditioning at scales larger than the local square-root regime.

[Finite checks](collar34.py) and [output](COLLAR34.txt) address the powers, product seam counts, negative tree orientations and the nonlinear chart error. They are algebra tests only. The local source scope and separate original readings are recorded in [P34](period34.md) and [the lead's source record](sources34.md). OpenAI GPT-6.3 Astra at max, same family. The common-period researcher checked the proposed tree argument and supplied the restart at $m$. The integrating lead wrote this version. No independent or formal verification.

## 6. Square-root scale on all even periods

Here we give the argument for (0). It uses a second-norm estimate suggested by the common-period researcher. It needs H17.3, the Green estimates and signed Ward algebra, the high-order argument P34H, the angular and time-odd calculations AN34 §§2–3, the raw divergence inequality [DA33.2](divergence33.md) and the entropy steps in P34. The time-odd calculation is used only at second order. We specify the change of scale because merely substituting a smaller period into a result with a larger-period hypothesis would not suffice.

Let $v$ be the dyadic floor of $c\min(n,u,\sqrt\lambda)$, with $c>0$ a sufficiently small fixed constant. All local boxes and lifts below have side at most a fixed multiple of $v$ and are required to fit well within the respective half-periods. First fix all the constant path and cutoff enlargements and then choose $c$ to accommodate them. If $v$ is bounded by the resulting absolute threshold, the ordinary trace bound in [H17.2's proof](heat17.md) suffices for (0), so take $v$ large.

**Local moments at the reduced scale.** The proof of P34H gives, for all fixed $C_0$ needed here and rectangles of longer side $s\le C_0v$,
$$
 \|\lambda(1-W)\|_p\lesssim\sqrt{s},\qquad
 2\le p\le C\log(2v),
$$
for any needed fixed $C$. Indeed set $\mu=v^2\le\lambda$ for choosing scales in that proof. Keep the true scaled variables, scores and action throughout. The elementary bound H17.3 holds at the true coupling on every rectangle of periods at least four. The mixed angular derivatives have factors $\lambda^{2-k}\le1$ for $k\ge2$ and the prefix strip error has a factor $1/\lambda\le1/\mu$. In (H2)–(H8) every error depending explicitly on the actual coupling carries a nonpositive power of $\lambda$. In particular the inner scale is now the dyadic floor of $\mu^{1/3}$, the product-rule factors are $1/\lambda$ or smaller and the factors $v u_{\rm inner}/\lambda$ remain bounded. Run the displayed estimates with $\mu$ in the upper bounds and $\log(2\mu)$ in the iteration. Arbitrary fixed orders then fit for sufficiently large $v$. The only period uses are embedding the patches and applying a single crossing to the appropriate return kernel. The dyadic rectangles are split algebraically, without any thermodynamic approximation or reflection at a prescribed larger radius. Thus this version uses the proof of P34H, not the asymptotic margin of its statement. At radius $v$ itself, (H3) with $B\lesssim\sqrt v$ now gives $\|A_i\|_4\lesssim v^{-3/2}$, uniformly in the allowed offset.

**Second norm of a centered singleton residual.** Use a seam-avoiding outer grid as in QW21 at the marked plaquette, at scale $v$. We show
$$
 \|A_i\|_2\lesssim v^{-2}.                                      \tag{8}
$$
In (H2) replace each annular face reading by the average of the lower and upper paths of AN34 §3, keeping the changes as signed error terms. For one time row the coefficient norm is $O(v^{-5/2})$, and the prefix difference paired with the crossing has second norm $\lesssim v^{-1}\sqrt v/\lambda$ by the strip bound on the coordinate segments. Both are $\lesssim v^{-5/2}$. Use AN34.5 and (7) on the $O(v)$ rows in a common open segment of length less than half that axis period, with their actual different weights. This bounds the whole time-odd contribution by $\lesssim v^{-2}$. The direct real errors cost $\lesssim v/\lambda^2$.

For the remaining signed terms $\sum_x w_x b_x\cdot F_x$ use $s_x$ the local dyadic side for a local word, and $s_x=v$ for annular path changes. Include all bounded multiplicities. With $r\asymp 1+|x-i|$ the weights are $O(r^{-3})$ for the former and $O(v^{-4})$ on the latter. The rectangle estimate by sorting gives $\|b_x\|_4\lesssim\sqrt{s_x}/\lambda$. Use inner singleton trees at this same radius $v$ and exactly the repeated-color decomposition of P34H §2 or DA33.9. The inner residual sum costs
$$
 \lesssim v(\sqrt v/\lambda)v^{-3/2}\lesssim1/\lambda.
$$
The product-rule correction costs $\lesssim v\sqrt v/\lambda^2$ by (H6)'s first-coefficient argument. For clarity on the changed annular paths, each term is a difference of two scalar pairings
$\xi\cdot\operatorname{Ad}_{L_x(P_x^x)^{-1}}e_\alpha$
in the notation of AN34 §4, where $L_x$ is either path. The inner path derivative commutes with its own color. Each other insertion is bounded by the difference between its transported inner color and the endpoint color. Their paths differ by a loop sortable with $O(\log^2(2v))$ rectangular swaps of sides $O(v)$, at cost $\lesssim\sqrt v/\lambda$ in second norm. This includes the reversed final step of the upper path, using the prefix through that step. The inner potential's absolute sum along each path is bounded by Green decay. The scaled derivative gives the additional $1/\lambda$.

It remains to bound the divergence $\delta a$ in DA33.9. Write $f_x=|w_x|\sqrt{s_x}$, summing the bounded multiplicities, and $K(z)=(1+|z|)^{-3}$ cut off at $O(v)$. For raw invariant derivatives $\nabla$ and the coefficient at edge $y$,
$$
 \|a_y\|_2+\lambda^{-1}
   \big(\mathbb E|\nabla a_y|_{\rm HS}^2\big)^{1/2}
 \lesssim \lambda^{-1}(K*f)(y).
$$
In fact a derivative of a local word costs $O(\sqrt{s_x})$ on its suffixes and $O(\sqrt v)$ times the local deviation on the common prefix by simultaneous conjugation. A derivative of an annular path costs $O(\sqrt v)$. The inner rotations and the outer rotation to $x$ contribute $O(\sqrt v)|b_x|$. These bounds are multiplied by the potential $O(K(y-x))$ in each summand, and $\sqrt v/\lambda\le1$. For the local words on a shell the seam count and the centered offset give $\sum s_x^{2/3}\lesssim r^4$, so the contribution to $\|f\|_{4/3}^{4/3}$ is $\lesssim1$. Annular terms cost $O(v^4(v^{-4}\sqrt v)^{4/3})\le C$. Also $\|K\|_{4/3}\lesssim1$ including logarithmic loss. Young's convolution inequality with exponents $4/3,4/3,2$ and DA33.2 give $\|\delta a\|_2\lesssim1/\lambda$. This completes (8).

By QW21.1 and (8) we obtain in every orientation
$$
 |\mathbb E\beta(1-\operatorname{Re}U_i)-3/4|\lesssim v^{-4}.   \tag{9}
$$
Indeed the deterministic error is $O(v^{-4})$. The expected Hessian discrepancy is $\lesssim1/\lambda^2$ by QW21.9–10, the scaled link second moment $\lesssim s_x$ and the centered bound $s_x\le Cr$ on each shell. The difference between the scaled action and half the squared scaled imaginary field costs $O(\lambda^{-2})$ by H17.3.

**Finish.** Use §§2–4 at $h$ comparable to $v$, decreasing it by a fixed factor as necessary. In (5) use (9) in place of the previous orientation estimate. The mean contribution is $O_{\log}(h^4 v^{-4})$. Also $b=1$ in (2) at all required sides and $h^4/\lambda^2\le1$. The chart tail still uses the actual $\lambda$ and is at most its earlier bound. The conditional Gaussian and entropy arguments do not use the period beyond fitting the collar and keeping the opposite slice outside it. Thus (3) gives (0). For example, even $n\asymp u\ll\beta^{1/4}$ gives a bound polynomial in $\log(2\beta)$ on the log heat. At $n,u\gg\beta^{1/4}$ the heat bound still pays for spatial volume in units of $\beta^{1/4}$. The free nonzero oscillators pass (0) even when the period is short. Controlling a larger physical collar remains open.

A second same-family reader checked the signed-tree flow, two-direction seam term and surface marginal. The common-period researcher also checked §6 at the reduced scale, including the powers of the annulus and the short-period case. The integrating lead ran the diagnostic. No independent or formal check.
