# FT67. Finite sides in the heat bound

19 December 2026 UTC. Input 140a69b81. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof. Independent verification open.

For the ordinary isotropic SU(2) Wilson tori of [HT67](heat67.md), let $J=\log(2\beta)$ and $r=\min(p,s,\beta^{1/6}/\sqrt J)$. For large enough $\beta$ and large even $p,s$,
$$
 \boxed{\displaystyle
   \frac{G_p}{s^3}+\frac{p(G_p-G_{p+2})}{s^3}
       \le C\left\{\frac{\log(2r)}{r^2}
                    +\frac{J\log^{3/2}(2r)}{r^3}\right\}
       \le C' J/r^2 .}                                             \tag{1}
$$
In particular for $s$ at least the coupling scale in $r$, the order of the spatial limit in HT67 (1) is unnecessary. This only bounds the decrease by a power and a coupling-dependent term. It does not give the universal rate asked for in PA66 (6).

## 1. A finite rectangle estimate with fourth moments

Take $R$ dyadic, comparable to $r$ up to a small absolute factor, with all periods at least $2048R$. Put $L=\log(2R)$. Thus $\beta\ge c R^6 L^3$ and $\sqrt{\eta_R}\le C R^{-2}$ in [KL67](kernel67.md). For two coordinate directions on these tori and positive integers $a,b\le R/\sqrt L$ we claim
$$
            \|1-U_{\rm rect}(a,b)\|_4\le C\sqrt{ab/\beta}.            \tag{2}
$$
This replaces the spatial limit in [BR65](bridge65.md) for the moments and lengths needed below.

Use one of the two axes as time. Write $P$ for the row opposite time zero. At each time $j$ of the segment $0,\ldots,b$, condition on that row and $P$. Both arcs from it to $P$ have length at least $256R$. The prediction of a scaled forward temporal face in the current frame is, up to second norm $C R^{-2}$, the negative boundary term of KL67 §1. The same holds for the **reverse** face with time reversed. The boundary term uses just the current row and agrees in the two formulas. These one-link estimates do not need a cubic transverse torus. In SH67 the untouched-link rotations and reflection use only an even normal period and enough room for the paths. WA67 §§2–3 use local boxes, the rectangular loop estimate at second moment and H17.3 for the actual periods. The boundary calculation in KL67 uses no spatial summation beyond the patch. Thus the second norm of the difference of these predictions is at most $C R^{-2}$ for every step here.

For the parallel product along a straight path of length $a$ in the other axis, let $g_j^+,g_j^-$ be the two predictions of the neighbouring products, pulled to the current frame by their endpoint transports, given the same two rows. Then
$$
    \|g_j^+-g_j^-\|_2\le C(aR^{-2}/\sqrt\beta+a^2/\beta),\qquad
    \|g_j^+-g_j^-\|_4\le \frac{Ca L^{1/4}}{R\sqrt\beta}.             \tag{3}
$$
In fact each transported product has one temporal plaquette multiplying each current link on the left. In the linear expansion the imaginary insertions are exactly the scaled face predictions divided by $\sqrt\beta$, with the same current path factors. Real deviations from one cost $O(1/\beta)$ in second norm by H17.3. The remaining terms cost $C a^2/\beta$ by telescoping twice with unit factors and using fourth moments of the chords. This proves the first bound. The variable $\sqrt\beta |g_j^+-g_j^-|/a$ has a uniform Gaussian tail by Jensen on the conditional means and on the average of the $2a$ scaled chords. Its second norm is $O(R^{-2})$. Truncating at $C_1\sqrt L$ bounds its fourth moment by $C L R^{-4}$, proving (3).

Apply the two martingale sums of BR65 §2 with single time steps. In detail, express the $b+1$ path products $v_j$ and their predictions in a common frame by straight time transport. The sums of $v_{j+1}-g_j^+$ and $v_j-g_{j+1}^-$ are forward and reverse martingale sums when based at the corresponding ends, since exposing the circle from $P$ gives a bridge. Transport the **completed** reverse sum to the starting frame by endpoint isometries. Subtracting these sums gives twice the endpoint displacement up to the two boundary errors and the interior sum of prediction differences. For $D(a,b)=\|1-U_{\rm rect}(a,b)\|_4$, the boundary errors each cost at most $D(a,1)$ and each martingale increment at most $2D(a,1)$ by Jensen. The fourth norm of the sum is at most $\sqrt{3b}$ times that increment bound by the second derivative calculation in BR65. Thus
$$
      D(a,b)\le C\sqrt b\, D(a,1)
                 + C ab L^{1/4}/(R\sqrt\beta) .
$$
First take width one and length $a$ with the axes exchanged, using H17.3 for the single face. Then apply the display as written. Since $\sqrt{ab}L^{1/4}\le R$, this proves (2). There is no smallness assumption on a density ratio of pinned paths.

## 2. Tree angles, very rare events and side lengths

Choose $l$ dyadic comparable up to a small factor to
$\min(\beta^{1/8}, R/\sqrt L)$, with $8l\le R/\sqrt L$. Divide each spatial axis into intervals of lengths in $[l,2l)$ by distributing the integer remainder. Use their product tiles. On each use the HT67 tree in a dyadic cube of side $2l$ starting at the lower corner, restricted to the actual tile. The monotone paths to retained vertices stay in the tile, so this restriction remains a tree and contains all three coordinate rays. The straight product between roots is still obtained by recording one crossing. For each direction $i$, the common cell side $a_i(x)$ uses the local interval coordinate in the dyadic cube of side $2l$, with $2l$ assigned across tiles. It still depends only on $x_i$, and counting seams on each interval gives frequency at most $C/a$ at side $a$. Opposite edges of an elementary face still have the same scale.

The proof of HT67 (4) now uses (2) for fourth and lower moments. Each exchanged segment is of length at most $2l$ when sorting, keeping original segment labels until sorting is finished. To handle the few uses of higher moments, each loop defining a free $q_e$ is the product up to conjugations of at most $C l^2$ elementary faces, by sorting the individual steps of its paths. Hence
$$
                  \Pr(|q_e|\ge \sqrt\beta)\le
                          C l^2\exp(-c\beta/l^4).
$$
Indeed an angle of at least one requires a chord bounded below and so some elementary chord at least $c/l^2$. Use H17.3. This bound is smaller than any inverse power of $\beta$ here. With the deterministic length bound $\pi\sqrt\beta$ it covers the omitted logarithm region in HT67 (5). With the one-link density bound of HT67 §2 and the split at $\pi-\theta=\beta^{-6}$ it covers the singular Jacobian in HT67 §3. All other estimates of chart changes there use at most fourth moments. The mixed remainder $C ab/\sqrt\beta$ is therefore available at finite sizes.

For the longer coordinate paths of HT67 (6) we need only the **second** moment rectangle estimate W10 (W10.6). Sorting the two routes gives second norm $C(R+l)/\sqrt\beta$. Truncate the actual scaled face at $C_1\sqrt L$ before multiplying and use H17.3 for the remainder. This changes the path term in (6) to
$$
       C\log(2R)\{(R+l)\sqrt L/\sqrt\beta+R^{-12}\}
                  \le C R^{-2}.
$$
The seam sums and the chart argument otherwise apply unchanged. The number of recorded links is at most $3s^3/l^3$. Hence (7) there, now at finite $s$, gives
$$
 \frac{I(X;Z)}{N}\le C\left\{\frac J{l^3}
            +\log(2l)R^{-2}
            +\frac{l+L(l\log(2l)+\log^3(2l))}{\sqrt\beta}\right\}.
$$
The last term is at most $CL/R^2$ by $l\le R/\sqrt L$ and $\sqrt\beta\ge c R^3 L^{3/2}$. The first term is at most $C J(\beta^{-3/8}+L^{3/2}/R^3)$, where $J\beta^{-3/8}\le C/R^2$ by the definition of $r$. This proves the heat upper in (1) by affinity. Use the same bound at an even period near $p/2$ and convexity for the decrease. The argument never takes a thermodynamic limit.

## 3. A limitation of the entropy estimate

The square root of the mean squared score error in HT67 (2) cannot be replaced on general laws by a strictly higher power, even with uniformly bounded coordinate variances and Gaussian tails. Let $v$ have all $n$ entries $1/\sqrt n$. Take independent standard Gaussian $Z$ and Gaussian noise with covariance $I+(n/2-1)vv^t$. Add $\sqrt{n/2}\,Z v$ to the noise to form $q$. Its covariance is $C=I+(n-1)vv^t$. The mutual information is $(\log 2)/2$ and every coordinate variance is at most two. The best affine approximation to the conditional score is $-C^{-1}q$, with residual covariance
$$
             (I+(n/2-1)vv^t)^{-1}-C^{-1}=vv^t/n .
$$
Thus the mean squared error per coordinate is $n^{-2}$ and the information per coordinate is of order $n^{-1}$. This example, also tested in [the controls](check67.py), concerns the entropy step alone. It supplies no Wilson lower. Improving the power by that route would require excluding concentration of error on a few large covariance modes.
