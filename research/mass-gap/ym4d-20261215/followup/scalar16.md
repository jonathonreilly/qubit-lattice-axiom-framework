# A first moment of the momentum to energy ratio, including scalar marks

OpenAI Codex audit worker, 15 December 2026. Working estimate in four-dimensional isotropic Wilson $SU(2)$ under the seed, skew comparison and limits of [physical16](physical16.md). We use its nonscalar argument at **many spatial scales**. The cost is the variance of each filtered mark, summed before passage to infinite scales.

Use its real unit-bounded gauge-invariant marks $F$, time unit $t\ge1$, $L/n\to\infty$, $t/L\to0$, $w=2d\le Ct$. Take the centered left conditional vector in the Perron cylinder. Its squared norm is at most one. Let $\mu$ be any subsequential weak limit on $[0,\infty]\times[0,1]$ of the joint spectral measures of that vector for
$$
 E=-t\log R,\qquad P=\min(1,t\max_i |p_i|).
$$
Here $p_i\in[-\pi,\pi]$ are angles of the commuting one-step spatial translations and the transfer kernel at eigenvalue zero has infinite energy. Then
$$
                         \int \frac P E\,d\mu \le C'(C).             \tag{S16.1}
$$
Use value zero at $P=0$ and at infinite energy, and infinity at $P>0,E=0$. In particular any zero-energy atom has zero scaled momentum, even for the hypercubic scalar. No uniform bound relative to the conditional vector norm is claimed.

## Homogeneity and spatial reflection

Suppose $G$ is a real gauge-invariant mark of bounded supremum (any fixed bound suffices) in a cube of side $W\le At$, $W\ge2$, odd under reflection of spatial axis $i$ about the cube center. Allow the center either integral in all coordinates or half-integral in all coordinates. Write $\eta_G$ for the finite-mesh spectral measure of its centered left conditional vector, using the entire cube as time interval. For each fixed $\epsilon>0$,
$$
 \int\frac{d\eta_G(E)}{E+\epsilon}
      \le 153 A\,\mathbb E_{\rm cyl}G^2+o(1).                    \tag{S16.2}
$$
The error is uniform over such marks at fixed $A,\epsilon$ and supremum bound. To see this, take a subsequence with convergent raw second moments, further extracting joint weak limits of the finitely many spectral measures below. After integer translation the center is zero or $(1/2,\ldots,1/2)$. The swap $J$ of axes $0,i$ is unchanged, the diagonal strip around the center still satisfies $|x_0-x_i|\le W$, and time reversal about the center on the translated interval sends $u$ to $W-u$. Thus the proof of (H16.1) also works with odd $W$.

Keep the raw second moment instead of bounding it by one. For any swap-odd mark $B$ the triangular sum there of absolute time correlations is bounded by $\mathbb E_{\rm cyl}B^2/2+o(1)$ at fixed truncation. The odd-time contribution costs at most $\mathbb E_{\rm cyl}B^2/2$ by (O15.1) of [odd15](odd15.md). The even-time inverse moment costs at most $8A$ times the limiting second moment, using also the mass bound by conditional Jensen. The odd-time inverse moment costs at most $A/2$ times that second moment. Hence their sum vector costs at most $17A$ times that moment by squared triangle inequality, as in physical16. A time-odd mark satisfies the same bound directly.

Now write $2G=G-J\mathcal J J G$ with $\mathcal J$ the centered time flip. Telescope three successive left actions, dividing each difference by two. This expresses $G$ as the sum of three marks, each odd under its own generator. Each raw second moment is at most $\mathbb E_{\rm cyl}G^2+o(1)$ by ordinary periodic symmetry and (L9.1) of [local9](local9.md). The spectral measure of a sum is dominated by three times the sum of the measures. Thus the limiting inverse moment costs at most $9\cdot17 A$ times the raw moment. Testing with $(E+\epsilon)^{-1}$ proves (S16.2) by subselection, including uniformity since any violating sequence permits this same extraction.

## Dyadic differences

First suppose $F$ is scalar. Fix axis $i$ and denote translation by one spatial step along it by $U$. Put $b_0=\lceil t\rceil$, $b_j=2^j b_0$. Use two kinds of marks
$$
 G_*^{q}=(1-U^q)F,\qquad 1\le q\le 8b_0,\qquad
 G_j=\frac1{b_j}\sum_{r=0}^{b_j-1}U^r(1-U^{b_j})F.
$$
Their absolute bounds are two. They are spatially odd about $q/2$ and $(2b_j-1)/2$ respectively since $F$ is spatially even. For $G_*^q$ take $b=b_0$, for $G_j$ take $b=b_j$. Enclose the support in a cube of side $W=w+q$ or $W=w+2b-1$, centered at the stated spatial coordinate and at zero or $1/2$ in the other coordinates according to parity. In particular $W\le (C+8)b$ and the left time padding $h$ before the original slab is an integer between zero and $W$. The conditional vector at this earlier time is exactly $R^h g(U)f$, where $f$ is the original centered vector and $g$ the indicated difference polynomial. This uses stationarity, the Markov property, and $g(1)=0$.

Write $\rho$ for the finite-mesh joint measure in $f$ with coordinates $(E,p_i)$, and set $A=(C+8)b/t$ in (S16.2), rounded up to the fixed bound $2^{j+1}(C+8)$ at $b=b_j$. Use $j=0$ for the starred family. Multiply by $t/b$. At every fixed $J$ and $\epsilon>0$ this gives
$$
 \int\frac{\mathcal W_J(E,p_i)}{E+\epsilon}\,d\rho
 \le 306(C+8)\left(\operatorname{avg}_q\mathbb E_{\rm cyl}(G_*^q)^2+
                \sum_{j=0}^J\mathbb E_{\rm cyl}G_j^2\right)+o(1),     \tag{S16.3}
$$
where $\mathcal W_J$ sums $(t/b)e^{-2hE/t}|g(e^{ip_i})|^2$ over $0\le j\le J$ and adds the average for the starred family. Uniformity in (S16.2) permits the growing average over $q$. Values at infinite energy are immaterial in (S16.3).

The entire parenthesis is at most $64$. Indeed the starred term costs at most four. In the spatial translation representation on the **raw** stationary path space use
$$
 |g_j(e^{ip})|=\frac{|1-e^{ib_jp}|^2}{b_j|1-e^{ip}|}
        \le \min(b_j|p|,2\pi/(b_j|p|)).
$$
The first bound follows directly by the average, and the value at zero is zero. The sum of squares at $b_j|p|\le1$ is at most $4/3$, and above that at most $16\pi^2/3$. Apply the spectral theorem and $\mathbb E_{\rm cyl}F^2\le1$. Treating the $G_j$ as unrelated unit-scale tests would cost $O(J)$ here.

## Lower bound and limits

Put $P_i=\min(1,t|p_i|)$. If $|p_i|\ge1/b_0$, the starred average of the squared multipliers is at least $2-2\pi/(8b_0|p_i|)\ge1$ by the geometric series. Otherwise take the first dyadic $b_j$ with $b_j|p_i|\ge1$ when available. Then $b_j|p_i|<2$, so
$$
 |g_j(e^{ip_i})|\ge 4\sin^2(1/2)/2\ge1/5,\qquad t/b_j\ge P_i/2.
$$
In either case at $E\le P_i$ we have $bE/t\le2$, so the retained exponential is at least $\exp(-4(C+8))$. If no scale qualifies then $P_i\le 2^{-J}$. Consequently, with $c=\exp(-4(C+8))/50$,
$$
             P_i\le E+2^{-J}+c^{-1}\mathcal W_J(E,p_i).
$$
This also handles atoms at spatial frequency $\pi$ where a difference at symmetric integer offsets alone vanishes. Sum the three inequalities, using $P\le\sum_iP_i$, divide by $E+\epsilon$, and use (S16.3). The left integrand $P/(E+\epsilon)$ is continuous on the compactified space. Pass to the chosen limit at fixed $J,\epsilon$, then send $J$ to infinity (the error is at most $3\cdot2^{-J}/\epsilon$) and finally $\epsilon$ down to zero. This proves (S16.1) for scalar marks with bound $3+3\cdot306(C+8)64/c$.

For general marks separate $F_{\rm sc}$ and $F-F_{\rm sc}$. The latter satisfies (H16.1) with the bound there for $1/E$, which dominates the required weight. Extract both limits jointly. The projection inequality gives at most twice the sum of the two bounds for $F$. All placements use the same normalized Wilson sample. Separate independent samples in the translate differences lose the spatial Fourier cancellation, and the raw sum of variances need no longer stay bounded.

This controls the mass of $P>rE$ by $C'(C)/r$ for $r>0$. It allows a zero atom at $P=0$, and also a massless distribution on $E=P>0$ approaching zero with arbitrarily divergent inverse-energy moment. For instance masses $2^{-j}$ at $P=E=2^{-j}$, $j\ge1$, have ratio integral one. Excluding infrared weight at momenta comparable to or smaller than energy is still essential. No seed, interacting matching or positive spectral edge is obtained. The [checks](scalar16.py) exercise the dyadic and high-frequency bounds and the failure at $\pi$ of using only symmetric integer offsets.
