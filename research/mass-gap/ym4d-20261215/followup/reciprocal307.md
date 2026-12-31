# RC307. Reciprocal path intersections in the Wilson force

31 December 2026 UTC. Working calculation on [BF307](boost307.md), [MR307](midpoint307.md) and their named inputs, including the joint rectangle upper [PR176i (1)](perimeter176i.md). [Finite tests](reciprocal307.py). Same lineage. No empirical premise or independent check.

## 1. A second-moment gain

Use BF307 §1's stationary pure isotropic four-dimensional Wilson SU(2) law, fields and weight $w=g(X_{-d})h(X_d)$ with any nonnegative stationary row units, but set
$$
 R=\lfloor\beta^{2/7}\rfloor,\qquad d=64R,\qquad s\ge200R.
$$
On this larger chart, for sufficiently large $\beta$,
$$
                  \boxed{\ \|D_i(h_R)S-W_p^i\|_2\le C\beta^{-3/7} .\ }      \tag{1}
$$
Only the second norm is claimed. The high moments used below are from the smaller chart.

**Consequence.** With $s\ge200R+2n$ and lag $M\ge d$, for **every real unit on the entire earlier Wilson row**, the actual sum of successive rung prediction energies in the open ladder of [RL307](critic307.md) is bounded by $C n\beta^{-6/7}$. Likewise MR307 (11) for a pair of previously disclosed winding rails holds with $L$ replaced by $R$ in its size and separation requirements and $N\beta^{-3/5}$ replaced by $N\beta^{-6/7}$. Indeed BF307 §5 requires only the second moment of the scalar force, including when rotated by a random unit via the three scalar components. The correction costs $O(R^{-3}+\beta^{-1/2}+\sqrt n/\beta)$ per driven coordinate are $O(\beta^{-3/7})$ for $n\le\beta^{6/7}$. The common cutoff still absorbs every polynomial cost by the fixed-order face moments. Use orthogonality for larger lengths. Thus at $\beta\asymp\log m$, $M/m\to A>0$ the open ladder can have $n=o(\beta^{6/7})$ and the signal may be normalized after any wait. The restrictions on other observations in MR307 are unchanged.

## 2. Keep the first rotations of the annular terms

Use BF307 §§2–3 with inner radius $L=\lfloor\beta^{1/4}\rfloor$. In its (3) we may now use error $O_q(\beta^{-3/8})$ for every fixed finite $q$ by BF307 (1). Its proof uses only the weighted rectangle moments and interior integrations by parts, which apply unchanged in the smaller displaced charts, including the charts displaced in time.

In BF307's rectangular telescoping at outer radius $R$, denote the prefix by $H$, the next conjugated face by $A P_f A^{-1}$, and write $i$ for the tested color. Both $H$ and $A$ are closed bounded-run paths of length $O(R)$ by the prefix description there. In the insertion after $H$,
$$
 \sqrt\beta\,\operatorname{Im}\big[H(A P_f A^{-1}-1)\big]
    = W_f+(2\operatorname{Im} A+\operatorname{Im} H)\times W_f
           +O_q(R/\beta).
$$
Indeed the omitted terms contain two prefix or connector errors, or a real face deviation times the imaginary prefix after scaling. These costs use $1-\operatorname{Re}U=|1-U|^2/2$. In the two prefix summations by parts, keep these cross products among the terms of BF307 (2). The full rectangle boundary then costs $O_q(R^{-3/2})$ in the annular pairing and the displayed remainder costs $O_q(R/\beta)$. At a fixed face the extra coefficients sum in absolute value to at most $C R^{-4}$, since at most $C R^2$ rectangle prefixes in its plane contain that face and each mixed difference is $O(R^{-6})$.

After replacing each remaining curvature by its smaller-chart force as in BF307 §3, the terms to be estimated have the form
$$
 V S=\sum_x a_x D_x S,\qquad
      a_x=c_x(k_x\times i)^{j_x},\qquad k_x=\operatorname{Im} A_x,
$$
where the index $x$ records a face, term and basis color $j_x$, and $D_x$ is BF307's local variation with that face and color. $A_x$ is a closed path with a bounded number of axial runs of length $O(R)$ each. Denote its edge list with multiplicity by $\mathcal P_x$. Use $x$ also for the face base and put $r_x=1+|x|_\infty$. The following pointwise profiles **sum all indices at one base**:
$$
   \sum |c_x|\le C r_x^{-3},\qquad
   \sum\|a_x\|_q\le C_q\beta^{-1/2} r_x^{-5/2}.                      \tag{2}
$$
Indeed the new terms have coefficient total $O(R^{-4})$ times $O_q(\sqrt{R/\beta})$ in the second estimate. The original terms retain the bounds of BF307 (2). In the following use $E_w F=E[wF]$. We obtain
$$
 \|D_i(h_R)S-W_p^i-VS\|_2
   \le C(R^{-3/2}+R^2/\beta+R^{3/2}\beta^{-1/2-3/8})
   \le C'\beta^{-3/7}.
$$
This uses the smaller-chart replacement and the original quadratic remainders, with deterministic signs incorporated in $c_x$.

## 3. Differentiate the coefficient twice

The BF307 divergence proof still gives $\|\operatorname{div}V\|_2\le C R^{3/2}/\beta$. Use the weaker $O_q(\sqrt{R/\beta})$ estimate for all path comparisons when differentiating $k_x$ and sum the first profile in (2). The generator at $e$ remains $z_e/\sqrt\beta$ with
$$
      \|z_e\|_q\le C_q r_e^{-3/2}/\sqrt\beta                             \tag{3}
$$
by BF307 (5). In particular $V$ on any bounded-run path costs $O_q(1/\beta)$.

In $E_w[(VS)^2]=E_w[V^2 S+(\operatorname{div}V)VS]$, first consider
$$
 \sum_x E_w[(Va_x)D_x S]
   = \sum_{x,y} E_w[(D_xa_y)(D_y a_x) + a_y D_x D_y a_x]
           +\sum_x E_w[(\operatorname{div}D_x)Va_x].                  \tag{4}
$$
This is the second integration by parts in the proof of Pierre C. Bellec and Cun-Hui Zhang's [Theorem 2.1(i), pp. 6–7](https://arxiv.org/pdf/1811.04121#page=6), retaining the second derivatives **in order**. The $D_x$ are neither constant nor commuting. We bound the resulting errors directly.

With $K_b(u)=(1+|u|_\infty)^{-b}$, set
$$
 I(x,y)=\sum_{e\in\mathcal P_x}K_3(e-y)\le C.
$$
Here and below an edge position means its tail. Axial summability proves the upper bound. Inserting along $\mathcal P_x$ gives
$$
 |D_y a_x|\le C|c_x| I(x,y)/\sqrt\beta,\qquad
 |D_xD_y a_x|\le C|c_x| I(x,y)/\beta .
$$
Indeed after a first insertion, a second variation hits either the original path or the first insertion's transport. Each is a bounded number of axial runs, hence the absolute potential sum for the second insertion is bounded. By (3), $Va_x=O_1(|c_x|/\beta)$ and $|\operatorname{div}D_x|\le C/\sqrt\beta$. Also
$$
 \sum_y \|a_y\|_1 I(x,y)
 \le C\beta^{-1/2}\sum_{e\in\mathcal P_x}r_e^{-3/2}\le C'\beta^{-1/2}
$$
by the same convolution as (3). Consequently the second and third terms of (4) cost $O(R/\beta^{3/2})$ altogether.

For the first term use **both** path factors. For any axial run and dyadic $t\ge1$, summing $K_3(e-x)$ along that run gives at most $C(1+\operatorname{dist}_\infty(x,\text{line}))^{-2}$ by summation along the entire line. The sum of this bound over $r_x<2t$ is $O(t^2)$ by counting transverse shells in three dimensions and at most $4t$ longitudinal positions. Count the positions up to transverse distance $4t$ and bound the remainder by $O(t^{-2})$ per site. Thus for each $y$,
$$
     \sum_{t\le r_x<2t}|c_x| I(y,x)\le C/t .
$$
On pairs with $r_y\le r_x$ use $I(x,y)\le C$ and $\sum_{r_y<2t}|c_y|\le Ct$. Each shell therefore contributes $O(1)$ to the sum of $|c_x c_y| I(x,y) I(y,x)$. Interchanging the indices covers all pairs. The first term of (4) costs $O(\log(2R)/\beta)$. Using only the pointwise path bounds here would lose the improvement.

## 4. The transport derivative and the frozen Hessian

It remains to estimate $\sum_x E_w[a_x V(D_x S)]$. When $V$ hits the tree prefix from the common root to the face base, its derivative is $O_q(1/\beta)$ by (3). This changes a **single rotation of the whole local force**, bounded in all fixed norms by the smaller-chart estimate. After summing (2) the cost is $O(R^{3/2}/\beta^{3/2})$.

For the remaining local path from $x$ to a varied link, use $O_q(1/\beta)$ within $r_x\le 10L$. Outside that range its $O(L)$ steps all have radii comparable to $r_x$, so (3) gives $O_q(Lr_x^{-3/2}/\beta)$. The first norm of each local potential is $O(L)$ and the ordinary scaled link force has bounded fixed norms. Multiplying by (2) and summing near and far gives
$$
       C (L^{5/2}+L^2\log(2R))/\beta^{3/2}.                         \tag{5}
$$

For the frozen Hessian fix all left generators $z_e/\sqrt\beta$ at the point of evaluation and differentiate twice. At a face $f$ move the four signed insertions to its base, calling the transported vectors *before* dividing by $\sqrt\beta$ the $u_e$ for $e\in\partial f$. Twice differentiating the face cost gives absolute value at most
$$
      \left|\sum_{e\in\partial f}u_e\right|^2+
                 C|\operatorname{Im}U_f|\sum_{e\in\partial f}|z_e|^2.   \tag{6}
$$
Indeed the real part of the second derivative of the four exponentials before multiplying by $U_f$ gives the negative squared sum. Their ordered imaginary cross products give the second bound. For inverse links transport through the inverse. The $\beta$ factor of the action has canceled. The second term summed in expectation is $O(R/\beta^{3/2})$ by (3).

For the first term in (6), regroup by the local field $D_x$. In its four contributions transport the color instead by a **single** path using the prefix to $x$ and the local tree path from $x$ to the face base of $f$. The change costs $O_q(\sqrt{L/\beta})$ in the rotation, since after cancellation or common conjugation the comparison loop has boundedly many runs of length $O(L)$. Only $|x-f|_\infty\le 2L+O(1)$ is needed where the local potential contributes. The four signed coefficients under that same rotation add to the curl of the local cut potential, at most $C K_4(f-x)$ by the first differences in WH304 §2. Hence by (2) and Hölder
$$
 \left\|\sum_{e\in\partial f}u_e\right\|_2
 \le \frac C{\sqrt\beta}\sum_x r_x^{-5/2}
          \big[K_4(f-x)+\sqrt{L/\beta}\,K_3(f-x)\big]
 \le \frac {C'}{\sqrt\beta}
     \big[\log(2R)\,r_f^{-5/2}+\sqrt{L/\beta}\,r_f^{-3/2}\big].
$$
The last convolution over **sites** uses the split in BF307 (5), with only a logarithm for the borderline fourth power. The squared norms thus sum to $O(\log^2(2R)/\beta+LR/\beta^2)$.

Combining (4)–(6) and the divergence estimate,
$$
 \|VS\|_2^2
 \le C\left(\frac{\log^2(2R)}{\beta}
       +\frac{R^{3/2}+L^{5/2}+L^2\log(2R)}{\beta^{3/2}}
       +\frac{LR}{\beta^2}+\frac{R^{3/2}}{\beta}\|VS\|_2\right).
$$
In particular $L^{5/2}/\beta^{3/2}=O(\beta^{-7/8})$ fits the required squared rate $\beta^{-6/7}$. Absorption proves (1).

**Tests and decision.** The finite tests check the four-link Hessian including the ordered cross products, and compare axial kernel counts on shells to direct summation. They also check the powers entering the final estimate. They do not test the imported moment estimates. The rare alternating sign ladder of RL307 still puts all the squared interval retention at the last rung and violates this enlarged Wilson estimate even at fixed positive physical energy. Retain the second integration for the second moment. To increase $R$ again, address the $R^2/\beta$ terms from the discarded quadratic transport errors in BF307 §2 together with (5). A whole winding ladder with every rung, full interval loss, GA30.5, nontrivial interacting matching and unselected vacuum simplicity remain open.
