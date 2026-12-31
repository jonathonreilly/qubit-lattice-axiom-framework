# BF307. Using the nearby forces in a Wilson commutator

31 December 2026 UTC. Working proof given [QS306 (3)](score306.md), [WH304 §2](wilson304.md), [W10](ward10.md), [TA305 §3](arms305.md) and their inputs, in particular the uniform joint rectangle upper [PR176i (1)](perimeter176i.md). [Finite tests](boost307.py). Same lineage, no independent verification or empirical premise.

## 1. Rate

On the ordinary stationary isotropic four-dimensional Wilson SU(2) cylinder use probability Haar, $\beta(1-\operatorname{Tr}U_p/2)$ per face, integrated temporal links, both spatial halves and actual Perron normalization. In the Gibbs computations retain the temporal links. Put $R=\lfloor\beta^{1/4}\rfloor$, $d=64R$, $s\ge200R$ for sufficiently large $\beta$ and spatial side $s$. Norms below are for the unnormalized path weight $w=g(X_{-d})h(X_d)$ with arbitrary nonnegative row units in stationary second norm. Its mass is at most one.

Take a target unit face $p$ based at the origin at time zero, an orthonormal imaginary quaternion basis and one of its vectors $i$. Write $\partial$ for the cubical exterior derivative. Use the exact ordered tree $G_x$ from the origin, the edge potential $h_R=\chi_R\Delta^{-1}\partial^*p$, cube potential $l_R=\chi_R\Delta^{-1}\partial p$, and $b_R=p-\partial h_R-\partial^*l_R$ of WH304 §2. The smooth translated cutoff is one through radius $R$ and zero beyond $2R$. The field $D_i(h_R)$ varies each link $e:x\to y$ with left generator $h_R(e)\operatorname{Ad}_{G_x^{-1}}i/\sqrt\beta$. For a positive face $f$ based at $x$ put $P_f=G_x U_fG_x^{-1}$ and $W_f=\sqrt\beta\,\operatorname{Im} P_f$. Then for every fixed finite $q\ge1$,
$$
 \boxed{\qquad
 \| D_i(h_R)S-W_p^i\|_q\le C_q\beta^{-3/8}.
 \qquad}                                                        \tag{1}
$$
In particular one may prepend a long tree prefix and rotate the force as in [RL307 §2](critic307.md). For each face the same proof applies with the tube margins there using $R$ throughout. A ladder argument paying $O(1/\sqrt\beta+n/\beta)$ in second norm per face on top of this force now pays $O(n\beta^{-3/4}+n^3/\beta^2)$ in total squared norm. The $n^3/\beta^2$ term would still stop that application at $n=o(\beta^{2/3})$. Section 5 gives a way to add the later corrections in squares.

## 2. The annulus and the remaining terms

Every bounded number of axial runs of total length $O(u)$ forming a closed path in the chart has chord norm $O_q(\sqrt{u/\beta})$ by sorting runs, using TA305 §3 for the actual weighted moments. The alternating slabs there fit all rectangles below, including ones in time. In particular $\|W_f\|_q\le C_q$.

For a coordinate rectangle of side lengths $O(R)$ in the chart,
$$
          \left\|\sum_{f\text{ inside}}W_f\right\|_q
                 \le C_q(\sqrt R + R^2\sqrt{R/\beta}).
$$
Orient the face first right then up. Multiply its conjugated face factors from the rightmost column to the leftmost, and within each column from bottom to top. The connector to each face goes to the rectangle's lower left by the ordered tree, right along the base, then up the column. Cancellation of adjacent inverse steps gives the boundary holonomy conjugated to the root. Every prefix is the product of the completed columns' rectangle and the initial part of one column, each with its own connector. This follows also by splitting a rectangle vertically into its transported right part followed by its left part, and horizontally into its bottom part followed by the transported top part. The prefix chord and the change from each connector to $G_x$ cost $O_q(\sqrt{R/\beta})$. Telescope the product minus one by inserting each face minus one after its prefix. Dropping the prefix and changing the conjugator thus cost $O_q(\sqrt{R/\beta})$ per face after scaling by $\sqrt\beta$, using Hölder. The full boundary costs $O_q(\sqrt R)$. Summing by parts twice in each coordinate plane against $b_R$ costs the first norm of its mixed difference, $O(R^{-2})$ over all planes. Thus
$$
                 \|\langle b_R,W^i\rangle\|_q\le C_q\beta^{-3/8}.
$$

Use $r_x=1+|x|_\infty$ throughout. Apart from this annulus, the difference in (1) is a sum of force insertion errors and cube errors from $\langle l_R,\partial W^i\rangle$. Up to a remainder of norm $O_q(R^2/\beta)$ it is a sum of terms
$$
       \sum_\nu c_\nu (k_\nu\times i)\cdot W_{f_\nu},
 \qquad |c_\nu|\le C r_\nu^{-3},\quad
       k_\nu=\operatorname{Im} A_\nu,\quad
       \|k_\nu\|_q\le C_q\sqrt{r_\nu/\beta},                        \tag{2}
$$
where $r_\nu$ refers to the face base, $r_\nu\le C R$, there are boundedly many terms per face and $A_\nu$ is a product of a bounded number of rooted links $G_xU_eG_y^{-1}$ or inverses at bounded distance from that face.

Indeed a force insertion moves the color $i$ by the adjoint action of a rooted face prefix, including the inverse edge for a backward insertion. The constant term gives $\partial h_R$ and $\operatorname{Ad}_A i-i=2\operatorname{Im} A\times i+O(|1-A|^2)$. For a cube use the six-face identity, the ordered product of its oriented faces transported to one vertex being one. For an explicit order let $U_\sigma$ be the three-step path from the lower to the opposite corner in axis order $\sigma$. Along the cycle $123,213,231,321,312,132,123$ multiply $U_\sigma U_{\sigma'}^{-1}$ for successive terms. These telescope to one, and the adjacent swaps give each of the six faces once with boundary signs, up to common reversal. Its connectors have bounded length in the cube. Taking imaginary parts after scaling gives the signed linear sum of transported $W$ plus terms $\pm W_f\times W_{f'}/\sqrt\beta$ in the transported frames. The remaining terms cost $O_q(1/\beta)$ by the face moments and $1-\operatorname{Re}P_f=|1-P_f|^2/2$. Move the linear terms back with the same adjoint expansion. In the quadratic terms replacing transports by the identity costs $O_q(\sqrt{r_\nu}/\beta)$, and $W_{f'}/\sqrt\beta$ itself is an allowed $k_\nu$. The total discarded cost uses $\sum_{|x|\le C R}r_x^{-3}r_x/\beta=O(R^2/\beta)$. Signs and factors of two are absorbed into the deterministic coefficients. Keeping the cross terms of the cube is necessary.

## 3. Replace each local curvature before taking absolute values

For face $f$ at $x$, let $D_{fa}$ denote the QS306 exact variation at radius $L=\lfloor\beta^{1/5}\rfloor$ in basis color $a$, based at $x$ and with the global tree prefix $G_x$ prepended to its paths. The chart at $f$ can use its own local ordered tree. By QS306 (3) and rotation of the three local forces,
$$
             D_{fa}S-W_f^a=O_q(\beta^{-3/10}).                        \tag{3}
$$
The needed moment hypotheses hold on each of these smaller charts by the same weighted rectangle argument. Formula (3) applies to all orientations and time displacements in the support of (2), since its proof uses only those local moments and interior integrations by parts. No derivative of the prefix enters the force statement.

Set
$$
 V=\sum_{\nu,a} c_\nu (k_\nu\times i)^a D_{f_\nu a}.
$$
By (3), (2) differs from $VS$ by $O_q(R^{3/2}\beta^{-1/2-3/10})$, within (1). We claim
$$
      \|\operatorname{div}V\|_q\le C_q R^{3/2}/\beta,\qquad
      \|V^2S\|_q\le C_q R/\beta .                                    \tag{4}
$$

For the divergence of $D_{fa}$, the local tree field before rotation has zero divergence. Differentiating the extra prefix costs at most $C/\sqrt\beta$ by summability of the inverse-cube potential on each of its fixed number of axial runs. For the coefficient derivative in $V$, differentiate the product $A_\nu$ by $D_{f_\nu a}$. Each insertion in its paths has a signed deterministic potential coefficient divided by $\sqrt\beta$. Their absolute sum is $O(1/\sqrt\beta)$ by the same axial summability. The inserted color after moving to the root is $a$ rotated by the comparison of the path prefix to that insertion with $G_x$ followed by the appropriate local ordered path. This is a bounded-run loop of length $O(r_\nu)$ since each inserted edge is on $A_\nu$. For inverse steps use the prefix through that inverse. Its chord, and that of $A_\nu$, cost $O_q(\sqrt{r_\nu/\beta})$. Thus in $D_{f_\nu a}k_\nu$ one may replace each insertion by its scalar coefficient times $a$ at total error $O_q(\sqrt{r_\nu}/\beta)$. The leading part vanishes in $(D_{f_\nu a}k_\nu\times i)^a$. Summing both divergence contributions proves the first bound of (4).

Write the full generator of $V$ at edge $e$ as $z_e/\sqrt\beta$ in left coordinates. The support lies in a ball of radius $O(R)$. For $r_e$ taken at the tail,
$$
 \|z_e\|_q\le \frac{C_q}{\sqrt\beta}
    \sum_x r_x^{-5/2}(1+|x-e|_\infty)^{-3}
         \le \frac{C'_q}{\sqrt\beta} r_e^{-3/2}.                      \tag{5}
$$
For the convolution split off either distance less than $r_e/3$, then use dyadic shells at distances of order $r_e$ and above. Consequently $V$ applied to **any** of the path products just used costs $O_q(1/\beta)$ by summability of $r_e^{-3/2}$ on each axial run. This includes the transporters of $D_{fa}$ and every $k_\nu$.

To bound $V^2 S$, first let $V$ hit each $k_\nu$ in $VS$. Keep the whole remaining force $D_{f_\nu a}S$, bounded in all fixed norms by (3), so this costs $O_q(R/\beta)$. Letting $V$ hit the transport coefficients of those fields costs $O_q(R^{3/2} L/\beta^{3/2})$ since the potentials have first norm $O(L)$, the scaled one-link forces have bounded fixed norms, and the $k_\nu$ factor is still present. This too is $O_q(R/\beta)$. Finally for the two insertions with coefficients frozen the scaled action Hessian is bounded per incident pair. Bounded face incidence gives cost at most $C\sum_e\|z_e\|_{2q}^2=O_q(R/\beta)$ by (5). This proves (4).

For every even $q\ge2$, integration by parts against $(VS)^{q-1}$ gives
$$
 \|VS\|_q^q\le (q-1)\|VS\|_q^{q-2}\|V^2S\|_{q/2}
                +\|VS\|_q^{q-1}\|\operatorname{div} V\|_q .
$$
All variations miss both weighted end rows. This yields $\|VS\|_q=O_q(\sqrt{R/\beta})$ and proves (1). Lower orders follow by Hölder.

## 4. Transfer and checks

Pierre C. Bellec and Cun-Hui Zhang, [Second Order Stein, Theorem 2.1(i), (2.3)–(2.6), pp. 6–7](https://arxiv.org/pdf/1811.04121#page=6), integrate the Gaussian divergence twice, cancel mixed second derivatives and bound the trace of the squared Jacobian by the squared Frobenius norm. Here the useful step is differentiating a single random field made of all the insertions. In the Wilson law the action Hessian replaces the Gaussian identity. We stop before commuting derivatives, use (5) for that Hessian and prove the cost of changing the random field in (4). This also uses the power test of WH304 §3. No Gaussian integration theorem for the Wilson law is assumed.

The finite tests exercise the order of the noncommuting rectangle factors, the color cancellation and the powers in the four-dimensional convolution. Their role is to challenge the proof. They cannot validate a Wilson moment input.

## 5. A longer rung sum without a long-tail triangle loss

Given [MR307 §§1–5](midpoint307.md) through its individual correction estimates, use $R$ instead of its $L$ throughout, including in the tube and gap requirements. For $M\ge64R$ its (1) and (11) hold with $\beta^{-3/5}$ replaced by $\beta^{-3/4}$. In particular the actual sum of all successive rung prediction energies on the open ladder is $O(n\beta^{-3/4})$ for **every** unit on the whole earlier row, including any normalized surviving state after arbitrary waiting. For the periodic pair only the indicated patches and the gap costs of MR307 (11) are covered. Its restrictions on questions and pins remain.

To prove this, keep the notation of MR307 §§3–4. Use (1) above in its (4), valid also with its midpoint-centered cutoffs by the same derivative and support bounds. In (10) of that note we must avoid adding the $1/\beta$ costs over a long tail by triangle. Fix the driven face $j$ and set $T_b=V_b\mathcal S-\operatorname{div}V_b$.

For $b\ge j$, given all other links except the lower rail, the factors are independent single-link Gibbs laws. Reveal the lower links from left to right for this calculation. Both $H_b,\Gamma_b$ and $v_j$ use only preceding lower links. The six-face force at $B_b$ uses no other lower link. Thus $T_b$ is measurable through $b$ and centered given the past by single-link integration by parts. The weight is fixed. MR307 (9) and its individual divergence bound therefore give
$$
     \left\|\sum_{b\ge j}T_b\right\|_2
       \le C(R^{-3}+\beta^{-1/2}+\sqrt n/\beta).
$$
This is before the common positive-chart cutoff.

For $b<j$ use the sharper form of MR307 (7). The part summed over $k<b$ costs at most
$$
   C_p\beta^{-1/2}\sum_{k<b}|C_k|(1+j-k)
       \le C'_p\beta^{-1/2}D_b^{-2}.
$$
Moreover $|r_0|\|i-v_j\|_p\le C_p (1+j)^{-2}/\sqrt\beta$ by MR307 (2)–(3). Hence its $A_b$ costs at most
$$
     C_p\left(D_b^{-3}+\beta^{-1/2} D_b^{-2}
                           +\sum_{k<b}|C_k-c_k|\right).
$$
The last double sum over $b<j$ is $O(R^{-2})$ by the fourth-power tail starting at distance $R-O(1)$. Consequently $\sum_{b<j}\|A_b\|_p\le C_p$. The unscaled bare $B_b$ derivative of $A_b$ costs $O(D_b^{-3})$ as in MR307. Using these two bounds in the displayed expression for $E_b$ there gives
$$
  \sum_{b<j}\|E_b\|_4\le C(R^{-3}+\beta^{-1/2}),\qquad
  \sum_{b<j}\|\nabla_{B_b} E_b\|_2\le C .
$$
Here the first term of $E_b$ uses $\sum |C_b|D_b<\infty$ and (2) of that note. The derivative can hit $v_j$ but its bare derivative is bounded. The smooth inverse with cutoff preserves these orders. Triangle now costs $O(R^{-3}+\beta^{-1/2})$ for the sum of $T_b$ with $b<j$.

Thus for $n\le\beta^{3/4}$ the cost per driven coordinate replacing MR307 (10) is $O(\beta^{-3/8})$ in second norm. The common rotation, cutoff, Hellinger and two-arm comparisons there give the claimed bounds. Larger $n$ need only orthogonality for the rung sum. The alternating rare sign test in RL307 still fails on this enlarged scale, including at fixed positive energy.

**Decision.** Use the nearby forces together and add the later corrections by martingale orthogonality. Try to improve the annular estimate and (5) together. At $R=\beta^{1/4}$ both the boundary term $R^{-3/2}$ and $\sqrt{R/\beta}$ cost the same. Neither the full winding ladder nor a uniform physical loss, GA30.5, nontrivial total interacting construction or unselected simple vacuum follows.
