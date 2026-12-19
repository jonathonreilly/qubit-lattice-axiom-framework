# PL70. Changing paths on one hyperplane at the row normalization

19 December 2026 UTC. Branch input b0a46b8a2. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working estimate building on [SF40](suffix40.md), [CW40](carry40.md) and their local Wilson inputs. Independent verification open.

Use ordinary isotropic Wilson SU(2) on even four-tori, probability Haar, half trace, $\lambda=\sqrt\beta$, $J=\log(2\lambda)$. Write $\lesssim$ allowing fixed powers of $J$. Use a dyadic length $m$ and
$$
        m^{5/4}J^a\le\lambda\le m^{151/100}                         \tag{1}
$$
with a sufficiently large fixed $a$. The shortest period is at least a sufficiently large fixed multiple of $m$ for all specified lifts. A path family consists of a fixed number of groups with a common starting vertex for the entire list. Within each group use a fixed trunk, then a coordinatewise monotone path with signs allowed to vary and boundedly many terminal steps. Use $O(J)$ straight runs in a fixed $O(m)$ box. Write $F_x^P=\lambda\operatorname{Ad}_{P_x}\operatorname{Im}U_x$ for a positive face at $x$ in path $P_x$, with orientation understood.

**Plane estimate.** For arbitrary deterministic weights $|w_x|\le C/m$ on one coordinate hyperplane, bounded multiplicities and two such families from the same root,
$$
                 \left\|\sum_x w_x(F_x^P-F_x^Q)\right\|_1=o(1).      \tag{2}
$$
The row conclusion of SF40 §4 alone gives $o(\sqrt m)$ in this normalization. We will also use its full-box estimate (weights $O(m^{-2})$), and the signed local error for weights $O(m^{-1})$ on the **whole box**, with a reflected outer tree. We give the details of these extensions because the time-odd experiment requires an error smaller than a constant after rescaling.

## 1. A centered expansion

Set
$$
 R\asymp m^{5/6},\quad g(s)=\sqrt{s}+s^2 m^{-5/4},\quad
 b=m^{3/4}/\lambda,\qquad K_u(z)=(1+|z|)^{-3}1_{|z|\le Cu}.
$$
Round radii dyadically. Here $\sqrt\lambda\ll R\ll\lambda^{2/3}$ throughout (1). Use [SR40 (1)–(2)](surface40.md) on loops, sorting runs by axis. The scaled cost through all required fixed multiples of log order is $\lesssim g(s)$ at side $s$, and $\lesssim\sqrt{s}$ for $s\le CR$. All constants in these enlargements are fixed before taking the size limit.

Use [PC39 (3)](paths39.md), the exact identity with the centered singleton tree at $x$ of radius $R$. Let $c_{x\alpha}$ be the difference of the two rotations paired with the output color and the singleton color $\alpha$, **without** a factor $\lambda$. Let $D^x_\alpha$ have coefficient field $d^x_{\alpha,y}$ bounded by $C K_R(y-x)$, and let $A^x_\alpha$ be the singleton residual. In scaled left derivatives $\partial=X/\lambda$ with weighted adjoint $\mathcal D$, the component in (2) equals
$$
 \mathcal D\!\sum_{x,\alpha}w_x c_{x\alpha}d^x_\alpha
     +\sum_{x,\alpha}w_x\left(c_{x\alpha}A^x_\alpha+
                                      \lambda^{-1}D^x_\alpha c_{x\alpha}\right).
                                                                    \tag{3}
$$
Use the expansion [SF40 (6)–(7)](suffix40.md) of $\lambda A^x_\alpha$ through radius $\ell$ with
$$
 \lambda A^x_\alpha=U^x_\alpha+V^x_\alpha+E^x_\alpha,\quad
 \|V^x_\alpha\|_2\lesssim e_\ell=
       \lambda/R^2+\lambda^{-1/3}+\ell^{-1}+R/\lambda,\quad
 \|E^x_\alpha\|_2\lesssim\ell/\lambda.                                \tag{4}
$$
Here $U$ is the sum of the local differentiated-link and cube words $C_z^{x,\alpha}\cdot F_z$ in the inner tree with weights bounded by $C K_\ell(z-x)$. These are the estimates from [H37 (5)–(7),(11)](heat37.md) at radius $R$ and smaller radius comparable to $\sqrt\lambda$. They require $\ell\ll R$, with the centered tree at $x$, and use no exterior information. The bound on $V$ follows by summing the original shells and the annulus. In particular it is still valid at the smaller $\ell$ below. All estimates here are in the original Wilson law.

## 2. The plane and the reversed gradient

Let $W_x=|w_x|$ with multiplicities summed. For $u\le C m$,
$$
 \|W\|_1\le C m^2,\quad \|W\|_2\le C\sqrt m,\quad
                    \|K_u*W\|_2\lesssim\sqrt{mu}.                   \tag{5}
$$
Indeed the spatial sum of the kernel is at most logarithmic on each parallel layer and only $O(u)$ layers occur. Here and below norms on deterministic arrays are counting norms.

Write $A$ for the vector field under $\mathcal D$ in (3). As $\|c\|_p\lesssim b$ for the orders in use, the square sum of the fourth norms of $A_y$, after square root, costs $\lesssim b\sqrt{mR}$. The Hilbert–Schmidt second norm of $\partial A$ is $\lesssim m\sqrt R/\lambda$ by path counting. In the exact divergence square [H37 (8)](heat37.md) the one-link bracket and the final face error therefore cost at most
$$
              C_{\log}\left(b m^{3/2}R/\lambda^2+b^2mR/\lambda\right).
$$
The transported curl costs $\lesssim b(\sqrt m+\sqrt{mR}\sqrt R/\lambda)$ **before** squaring. Rotate the four insertions of each summand to its own inner frame as in CW40 §1. The ordinary curl kernel has logarithmic first norm. Residual local transports in that frame cost $\lesssim\sqrt R/\lambda$ by SR40. These errors tend to zero, using the log margin for $b\sqrt m$.

For terms in the reversed gradient product involving differentiation of the inner field or inner rotations, the differentiated entry retains the factor $b$. Thus Cauchy costs $\lesssim b m^2 R/\lambda^2$. For the other entries let $P'_x$ count the outer paths' occurrences, independent of the output link. Use [H37 (10)](heat37.md) to bound the remaining reversed product by
$$
 \lesssim \lambda^{-2}\|W\|_\infty \sum_x W_x\|K_R*P'_x\|_2^2
                  \lesssim m^2/\lambda^2 .
$$
Indeed $K_R*K_R$ is bounded by $C(1+|z|)^{-2}$, summable along each straight run, with total length $O_{\log}(m)$. This includes repeated occurrences on trunks. These powers all vanish. Squaring the full gradient directly would give $m^2 R/\lambda^2$, which need not vanish.

For the product derivative in (3) use [SF40 (5)](suffix40.md) on each monotone suffix. At distance $r$ from the endpoint the insertion bracket vanishes at aligned identity. Its norm is $\lesssim\sqrt r/\lambda$ since the suffix and the centered connection have length $O(r)$ and $r\le CR$ on the generator. Sum against a dyadic shell weight $\lesssim r^{-2}$. A trunk need not have this property. Interchange its sum with the plane sum. At each of $O_{\log}(m)$ trunk occurrences the latter costs $\lesssim 1/m$ by (5)'s layer argument. Including the division by $\lambda$ gives total $\lesssim m^2/\lambda^2+1/\lambda$.

## 3. Shorten the innermost sum

In (4) take $\ell\asymp m^{4/15}$. The $V,E$ contributions in (3) cost
$$
           \lesssim(m^2 b/\lambda)(e_\ell+\ell/\lambda)=o(1)
$$
by Cauchy. In particular the $\ell^{-1}$ power is at most $m^{-1/60}$. For $U$ use the third integration of SF40 §4 at each $z$ with radius $u\asymp\sqrt\lambda$, keeping the actual rotations. Normalize the plane weights down by $m^2$ first. The absolute coefficient including $c$, the inner word at $z$ and the change to the third frame, and its scaled gradient in the square sum of derivatives, are bounded in the needed fixed moments by $C_{\log}\sqrt{t_{xz}}$. Here $t_{xz}\le C(1+|z-x|)$ is the local side in the centered tree at $x$. This uses $|c|\le2$, bounded path multiplicity up to logs and the suffix calculation of SF40 §3.

The centered residual [CT34 (8)](collar34.md) costs $\lesssim\ell/\lambda$ in this normalization since $\sum_z K_\ell(z-x)\sqrt{t_{xz}}\lesssim\ell$ by the centered seam count. The product correction costs as much. A derivative on any rotation sums the potential on a path. On the scaled local word the aligned identity derivative against its own generator color vanishes. The mismatch costs $\lesssim\sqrt{t_{xz}}/\lambda$ on the suffix, cancelling the extra $\lambda$ of the word, and the prefix commutator already has a deviation. This is exactly the same-color calculation in SF40 §4 and [IM69 §3](image69.md).

In [DA33.2](divergence33.md) the term for the field and that for its scaled gradient, after square roots, are bounded by
$$
 m^{-2}\|K_u*W\|_2\,\|K_\ell(z)\sqrt{1+|z|}\|_1
        \lesssim m^{-3/2}\sqrt u\,\ell^{3/2}.
$$
This uses Minkowski before erasing the path dependence, and (5) **before** convolution with the innermost majorant. Restoring $m^2/\lambda$ costs in total
$$
      \lesssim m^2\ell/\lambda^2 + m^{1/2}\ell^{3/2}/\lambda^{3/4}
                          =o(1).                                    \tag{6}
$$
The second exponent at $\lambda=m^{5/4}$ is $-3/80$. More generally $\ell=m^\alpha$ requires $1/4<\alpha<7/24$ in these two competing estimates. The choice $1/3$ for the full box would fail here. This proves (2).

## 4. The diffuse estimates at a reflected join

We need two consequences of SF40 for (1). We spell out the changes in geometry and powers from its fixed power slack and diverging period margins.

* With $|w|\le C m^{-2}$ in the full box, path changes of the stated families have first norm $o(1)$, and a single list has first norm $\le C_0\|w\|_2+o(1)$ with an absolute $C_0$.
* With $|w|\le C/m$ in the full box, the weighted local action and cube errors in the common dyadic frame of [WM39 (4) and §3](critical39.md), including real errors, have first norm $o(1)$. The outer tree may also start at time zero, have time last within each generation and be reflected to negative time as in [MP69 §1](packet69.md).

For the first claim, (3) with full-box weights has $\|W\|_2=O(1)$ and $\|K_R*W\|_2\lesssim R$, hence the divergence costs of SF40 §4 apply. In the square these are bounded up to logs by
$$
 m/\lambda^2+b m R^2/\lambda^2+b\sqrt m R^2/\lambda^2+
 b^2 R^2/\lambda+b^2(1+R^{3/2}/\lambda)^2.
$$
The derivative costs $\lesssim m^2/\lambda^2+R/(m\lambda)$, summing the kernel first in the box for each trunk edge. With $\ell\asymp m^{1/3}$ the remaining costs are
$$
 (m^2 b/\lambda)(e_\ell+\ell/\lambda)+
             m^2\ell/\lambda^2+\ell^{3/2}/\sqrt\lambda .
$$
All vanish in (1). To obtain the absolute constant for one list, change to the time-odd average of SF40 (10) in the first axis of each orientation. On each individual layer with weights $O(m^{-2})$ the second-norm path change needed there is $\lesssim b+\sqrt m/\lambda+mb/\lambda$ by the single-row calculation at the end of SF40 §4. This is $o(m^{-1/2})$ including the log margin. The angular sum there is over a segment shorter than half the actual period. All paths used to make the changes can start at a common corner via a trunk, then follow the first axis and the remaining axes monotonically, allowing the reversed terminal edge. Thus only a fixed sufficiently large period margin is needed.

For the second claim the reflected tree has the same seam bound $O(l^4/s+l^3)$ in a ball of radius $l$ at dyadic size $s$. Assign the whole fixed-width collar of the join to the top side $O(m)$, taking the whole paths as suffixes there. Elsewhere use the original cells on each side. Each path from the root is coordinatewise monotone. The two-path reduction [SF40 §1](suffix40.md) retains that fact up to bounded terminal words, also across the join. In particular every suffix at distance $r$ from its own endpoint has length $O(r+1)$. The reflected outer frame is used only in these roles. The centered inner and third trees are unchanged. For clarity, write $d\asymp m^{1/2}$, $L\asymp m^{1/5}$ as in that proof.

1. For the field of SF40 (4) before division by $\lambda$ the three counting bounds of §1 there are still $m^{5/4},R/m,mR$ up to logs, by the same ball count. After division the squared costs are bounded up to logs by
$$
 \lambda^{-2}\{(mR)^2/\lambda+(m^{5/4}+\sqrt R\,mR/\lambda)^2+
             m^2+(mR)^2m/\lambda^2+m^2R/\lambda\}.
$$
The mixed reversed product uses path summability, including at the join. The pure $m^{5/2}/\lambda^2$ requires the log margin.
2. The differentiated coefficient in SF40 §2 costs $\lesssim d^{-3/2}+\sqrt d/\lambda+m^{-2}d^2+\lambda^{-1}$ before multiplying by $m^3/\lambda^2$. In (4) with $\ell=d$ the near $U$ costs in this same normalization, by [CW40 (4)](carry40.md) with $\gamma=3/4$,
$$
       \lesssim m^{-5/4}d^{3/2}+d/m+b+d^{3/2}/\lambda+m^{-2}d^2 .
$$
The bounds at $\gamma=3/4$ use just $g$, the stated seam count, the linear growth of suffixes inside balls and the common inner weights for the three colors. In particular the estimate of CW40 (5) for the derivative on the outer coefficient holds at the join too. The near $E$ costs $\lesssim d/\lambda$.
3. The remaining $V$ in (4) uses no link within $\kappa d$ of $x$ and has scaled gradient second norm $\lesssim R$ by SF40 (7). Removing $s_x>L$ costs $\lesssim e_d(L^{-1/2}+m^{-1/4})$. For the retained sites the linearization and disjoint local integration [SF40 (8)–(9)](suffix40.md) cost
$$
       \lesssim L^{3/2}e_d/\lambda+e_d/L+L e_d/\lambda+
                            (R+e_d)m^{-2}L^3 .
$$
No retained site crosses the join. The powers suffice because $m^3 e_d/\lambda^2\lesssim m^{1/12}$ and $5/6+3/5-2=-17/30$.
4. The local real terms after multiplication by $\lambda^2$ are signed cubic lists up to errors $\lesssim b+1/\lambda$ by WM39 §3. [CW40 (3)](carry40.md) costs $\lesssim m^{-1}+b$ for their normalized averages. The cross-product replacement in SF40 §1 costs $\lesssim m^3/\lambda^3$ in the final answer.

These estimates tend to zero after the prescribed factors. This uses the **finite bounds** of CW40 §§1–2 and SF40, not an extrapolation of the power range in their statements. In particular the reduced singleton at radius $m^{1/2}$ and the one at $L$ have squared radii below $\lambda$, and the inner box at $\sqrt\lambda$ fits with power slack even at the upper end of (1). There are only finitely many fixed log powers in these estimates. Choose $a$ larger than their sum plus two, including those in the uses below. Their exponents come from fixed moment orders or fixed multiples of $J$ and fixed-dimensional dyadic sums. Enlarging a fixed lift changes the constants only. No dynamical selection of paths or pointwise estimate under a rare conditioning is involved.
