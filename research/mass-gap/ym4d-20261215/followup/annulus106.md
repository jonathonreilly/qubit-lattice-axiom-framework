# AR106. Changing Wilson partners in three spatial dimensions

20 December 2026 UTC. Same-family working argument extending [AP106](alternative106.md) and [AC106](sparse106.md) on their inputs. Independent verification open. No empirical or framework input.

Take the exact Wilson pressure words, coupling and sides in AP106. There exist absolute $R_0\ge4$ and $c>0$ such that for **arbitrary** lists of distinct spatial unit squares at distances at least $R_0$ from the fixed base, with arbitrary orientations and
$$
                    D\le c\beta^{39/112}
$$
entries per crossing, AP106 (1) and (11) hold. In particular the absolute pair sum after signed subtraction is at most $2(1.02)^{-2B}$ per volume. Splitting and rejoining with at least one base occurrence cost at most $2B(1.02)^{-B}$ per volume. No sparseness exponent is required. There remains a cardinality bound even when the spatial volume is much larger. The line case of AP106 (1) retains its smaller distance threshold four under this larger budget. The single-square bound [SQ103i (1)](squares103i.md) holds through $c\beta^{39/56}$ choices with its own transition rule.

## 1. Sum an odd crossing on the isolated row

Write $\lambda=\sqrt\beta$, $r_*=\lambda^{2/7}$, $1\ll r\le r_*$. Use the **three-dimensional isolated periodic row** of AP106 §2 with all spatial plaquettes and the local patch there. For the error $A_a=X_a-Y_a$ in the local score, including in the joint calculation of AC106, we claim
$$
    \|A_a\|_2\le C(r^{-3/2}+r^2/\lambda),\qquad
    \|A_a\|_{18}\le C(r^{-1}+r^2/\lambda).                          \tag{1}
$$
Use a smooth sampled cutoff with differences of orders one and two bounded by $C/r,C/r^2$. The annular weights $q$ of AP106 have $|q|\le Cr^{-3}$ and first differences $\le Cr^{-4}$, including extension by zero. Indeed in the annulus only first differences of the cutoff times first Green differences remain by the Hodge identity, so the second Green difference bound suffices. All nonannular errors and changes to monotone prefix paths cost $Cr^2/\lambda$ at both orders by the same plaquette chord estimates. The order-18 estimates use only a fixed finite number of higher moment orders.

For each orientation take its first coordinate as time within the isolated row. Run a common trunk from the lower corner and **one translated rule** for the spatial prefixes on each slice, including entries with zero coefficient. As in [MC105 §2](match105.md), average the transported crossing vectors from the lower and upper spatial prefixes, bringing the upper one to the lower root along its time link. This changes the annular sum by $O(r/\lambda)$ in either norm, by telescoping the $O(r)$ crossing faces per path, using bounded moments of the scaled face and $\sum|q|=O(1)$. Denote this common-frame sum by $\sum_i P_i J_i(q_i)$, with $P_i$ the orthogonal trunk transport. In temporal gauge on the slab the one-step vector is the average of the two prefix readings against the same oriented scaled imaginary crossing face. It is odd on interchanging the two slices, since the two prefixes interchange and the face becomes its inverse.

For a fixed array $w$ supported on the spatial patch,
$$
      \|J_i(w)\|_{18}\le C(\|w\|_{\ell^2}+r\|w\|_{\ell^1}/\lambda).       \tag{2}
$$
Use the mixed derivative argument of AP106 (3), this time nine derivatives at each end with frozen exponent coefficients. The Gram test is nonnegative by using identical ninth differences. The singleton term is $-S^9T^9$, and the remaining terms cost $C m^2(m+|S|+|T|)^{16}$ with $m=\|w\|_{\ell^2}$ by the same higher log derivative bound. The difference of the two prefix tests costs $Cr\|w\|_{\ell^1}/\lambda$ in order 18. Compare $S^9T^9$ to $S^{18}$ using $|S^9-T^9|\le9|S-T|(|S|+|T|)^8$, symmetry and Hölder. This proves (2). Summing (2) for $q_i$ gives the second part of (1).

For the extra half power in the first part we use the actual cyclic return. For $i<j$ and the **same** array $w$,
$$
          E[(P_i J_i(w))\cdot(P_j J_j(w))]\le0.                    \tag{3}
$$
Take the gauge-invariant dot product before opening the components. Gauge all crossing links of the observation interval to identity, leaving at least one complementary crossing. This triangular gauge change rotates the spatial rows with Haar Jacobian one and leaves all complementary rails integrated. The common trunk cancels in the dot product. Let $K$ be the unprojected one-step convolution with the two equal spatial half weights, $T$ its product with the commuting vertex gauge projection. Both are positive semidefinite by the exponential Gram expansion. Each step inside uses $K$, and the exterior contains at least one $T$. Since $KT=T^2$, the extra unmarked steps outside $[i,j]$ combine with that exterior to give $T^{s-(j-i+1)}$. For component $a$ let $W$ have kernel $K(x,y)J_a(w;x,y)$. It is real skew-adjoint. Its numerator contribution after gauge fixing is
$$
   \operatorname{Tr}(W K^{j-i-1}W T^{s-(j-i+1)})
   =-\| K^{(j-i-1)/2} W T^{(s-(j-i+1))/2}\|_{\rm HS}^2 .
$$
Sum over the three coordinates and divide by $\operatorname{Tr}T^s>0$. This proves (3) even on adjacent steps. It uses no infinite-volume independence on this finite circle.

Finally write $q_i=\sum_{l\le i}(q_l-q_{l-1})$ from a zero initial array. Each difference has at most $Cr^2$ entries of size $Cr^{-4}$. For its terminal segment of $O(r)$ rows, (3) bounds the second norm by $C\sqrt r$ times the one-step bound $C(r^{-3}+r^{-1}/\lambda)$ of (2). Sum over $O(r)$ differences to get $C(r^{-3/2}+r^{1/2}/\lambda)$. This proves (1).

## 2. The three-dimensional sum

At $r\le r_*$, $r^2/\lambda\le r^{-3/2}$. Interpolation between (1)'s orders two and eighteen at fourth and sixth order uses endpoint weights $7/16$ and $1/4$. Thus the fourth and sixth norms cost $Cr^{-39/32}$ and $Cr^{-9/8}$. The derivative errors in AC106 (3) are at most $Cr^{-5/2}$. The two successive Stein equations there now give, for $J$ one or two of its radial tests,
$$
 \|E[J\mid\mathcal O_d]-EJ\|_p\le C\eta_p(d),\qquad
 \eta_p(d)=(1+d)^{-a_p}+r_*^{-a_p},\quad
           a_2=39/16,\quad a_3=9/4 .                              \tag{4}
$$
Use precisely its proximity hypothesis with the new $r_*$ and $r=\lfloor\min(d,r_*)/32\rfloor$. The quadratic remainder uses two errors of order $2p$ and the derivative term uses the same bounded mixed moments as there. For bounded radii take the trivial bounded estimate. The singular covariance case of the joint comparison is unchanged.

In AC106 (4) the disjoint three-cube bound becomes $C\eta_3(l)^2\eta_3(h)$, the close-pair bound $C\eta_2(h)^2$ when $l\le10^{-5}\min(h,r_*)$. For $h\ge r_*$ use the second bound in range and the first otherwise. The total is $O(D^2 r_*^{-39/8})=O(c^2)$. For $h<r_*$ take scales $R\asymp h$, $L\asymp1+l$. There are $O(R^3 L^3)$ choices, even for unrelated lists. Use the close-pair bound through $L\le R^{7/12}$, valid for sufficiently large $R_0$, and the other above. The sum at scale $R$ is bounded by
$$
 C R^3 \left[R^{-39/8}\sum_{L\le R^{7/12}}L^3+
               R^{-9/4}\sum_{L>R^{7/12}} L^{3-9/2}\right]
                 \le C' R^{-1/8}.
$$
This is summable over dyadic $R$. The one-companion and product-of-pair tails use the squares of $\eta_2$, summable up to the floor term $D r_*^{-39/8}$. The pure pair sum in AP106 likewise permits $c r_*^{39/8}=c\beta^{39/56}$ single-square choices. Take $R_0$ large, $c$ small and then $\beta$ large to recover all strict margins of AP106 (5). For the specified line at distance four keep its finite Gaussian calculation, using the same dyadic tail beyond any fixed large diameter. The rooted logarithm and support folding require no further geometry. This proves the stated extension.

This continues the searches of AP106 and AC106, using [AN34 (5)](scalar34.md) through AP106 and the odd-prefix construction of MC105 with a finite cyclic trace in place of time martingales. [Checks](annulus106.py) and [output](ANNULUS106.txt) test the skew sign, variation cost and endpoint powers. The remaining obstruction to charging all distant partners at fixed coupling is the floor in (4). Next seek an estimate at larger radii using the signed variation of the tree terms in the three-dimensional row, or cancel that floor across labels before taking absolute norms. Independent hidden sectors pass the same restricted tests as in AP106 §5. No unrestricted pressure, physical gap or matching follows.
