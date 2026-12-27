# PS222c. The rooted second moment at the fifth-root scale

27 December 2026 UTC. Separate working estimate under the local inputs and notation of [PS222 §§1–2](physical222.md). Here set $R=\lfloor\beta^{1/5}\rfloor$, so $\epsilon\le R^{-5/2}$. For every fixed multiple of this radius and any one of the common coordinate trees,
$$
 B_2+M_2\le CR^{-4},\qquad
 \left|\beta E(1-q_p)-\tfrac34\right|\le C R^{-4}.                  \tag{1}
$$
The second assertion is for each positive face. This estimate does not give the fourth-moment accuracy of PS222 at the new radius.

In (2) of PS222 the three exponents are now $1/2,3/2,5/2$. In (3) at order $n$ they are $3n/2-1,3n/2$ and the remainder after order four has exponent $13/2$. An order-two full contraction for degree two costs at most $C\epsilon^2 R$. Indeed the cubic term has a local field and two segment fields (possibly local). If the local field pairs to the fixed slot, use $K*L$ and the sum of $L$ over a pair of segments, at most $CR$. If the local field pairs to a segment field, that sum and the other segment contracted to the fixed slot each cost a constant, leaving $\sum K\le CR$. A differentiated face has only a pair of segment factors on its finite edge list. Enlarge ordered and repeated indices as in PS222.

Here is the bootstrap with exponents referring to $R$. Start with exponent $1/2$ on all positive even $B_k,M_k$ by rough smoothing. For successive $s=1/2,1,3/2,2,5/2$, odd $B_k$ of degree at least three have exponent $s$ once all positive even degrees do. Indeed use smooth Hölder, the first-order prices and the preceding odd bound for the unpaired order-two term when $s>2$. Then the even bounds improve to $s+1/2$ by diagonal absorption. The full order-two term costs at most $R^{-4}$ at degree two and $R^{-5}$ at degree four. This yields exponent 3 on positive even degrees and $5/2$ on the odd range.

Next the successive bounds are odd $k\ge5$ of exponent 3, even $k\ge4$ of exponent $7/2$, odd $k\ge5$ of exponent $7/2$, and even $k\ge4$ of exponent 4. In the odd steps the last first-order price still multiplies an even bound of degree at least two. In the even steps the single contraction costs at most $R^{-3/2}B_{k-1}=O(R^{-4})$. The second-order unpaired costs now have exponent at least $2+5/2$ and order three with an odd remainder has exponent at least $7/2+5/2$.

For the triple retain the full first-order contraction as in [PS221b (4), (6)](matching221_power.md). The two other first-order terms use $B_4,B_2$ with exponents $4,3$ respectively, and the smooth triple uses $(M_2M_4)^{1/2}$. For arbitrary positions this gives
$$
 |H_3(x,b,c)|\le C R^{-7/2}
    +C\epsilon \big[J_2(x-b)+J_2(x-c)+J_2(b-c)\big],
 \qquad J_2(y)=(1+|y|)^{-2}.
$$
In fact the fully contracted force or cube has a local $L$ summed against $K$ and a bounded segment sum. A frame derivative leaves $L(b-c)$ and a bounded path sum. Direct derivatives use $K$ at the other face. Previously smoothed arguments cost $O(R^{-2})$ when integrated against a profile.

Only the unpaired first-order term of the second equation remains. Its constant triple bound costs $\epsilon R^2 R^{-7/2}\le R^{-4}$. For the three profiles use
$$
 \sum_z K(z-x)\sum_{s\in\Gamma(z)}
       [J_2(z-s)+J_2(s-b)+J_2(z-b)]\le C R .
$$
The first two use segment summability, the last $\sup_y(K*J_2)(y)<\infty$ and segment length $O(R)$. Consequently that part costs $C\epsilon^2 R$. All remaining first-order terms vanish by $B_1=0$ or absence of enough fixed slots. The higher terms have the required exponents by the full contraction bound and the odd and even bounds above. Diagonal absorption proves (1) for the second moments.

Finally $P(p,p)=1/2$ in one color. Its Fourier integrand for orientation $ij$ is $(|e^{ik_i}-1|^2+|e^{ik_j}-1|^2)/\sum_l|e^{ik_l}-1|^2$, so this follows by symmetry. Sum over the three colors and use $\beta(1-q)=|F|^2/2+O_{L^1}(\epsilon^2)$. The diagonal estimate is on the actual Wilson law. No independent check or separate computation. To reach the point-action covariance here one must bound the fully mixed sixth terms entering the fifth equation. Two first-order pairings in the sixth equation still allow $\epsilon B_3=O(R^{-5})$ on arbitrary placements.

This argument has only an analytic check from the contraction bounds of PS222. Recheck the two-segment estimates, the order-two full contraction at degree two and the order of the even/odd iterations independently. The longer conditional windows in [MC106](match106.md) have additional assumptions. No priority or extension of their full matched system is asserted.
