# UC277. A squared-density test with a uniform row and no zero step

29 December 2026 UTC. Companion to [ST277 §§1–3](trace277.md). [Checks](uniform277.py). A single fixed positive relative lag can lose an arbitrary amount at exponent two by ST277 §4. Here the period and the lag both vary, with the same coupling and cube. No separate tail or density read on the original pair enters the condition.

## 1. Uniform displacement

Keep the exact ST277 Wilson normalization, original display pair and independent conditional lifts. On side $2M$, $8\mid M$, $M/m\to A_0\in(0,\infty)$ on [UV235](outside235.md), let $R_*=\lfloor M/768\rfloor$. For each $8\mid j$ in $[M/2,M]$ draw one $r$ uniformly in $0,\ldots,R_*-1$, common to both sheets. At lag $a=r+1/2$ perform one exact frozen-row projection on each sheet independently given the clock and the starting pair, then forget $r$. Write $C'_j$ for the resulting display operator and $k_j$ for its relative density. For all sufficiently large $M$,
$$
 \boxed{
 \int (k_j-1)^2\,d(p_j\otimes p_j)\le1/20
 \quad\text{on at least }M/32\text{ periods}
 \quad\Longrightarrow\quad Z_M<10/9 .}                                \tag{1}
$$
The condition still requires likelihood evaluation. Given exact draws from the final pair, the mean of $k_j-1$ under that law is the left side. If $k_j\le L$ the second moment is at most $L$ times that side. An outer replication must use fresh fields, clocks and conditional draws. The full second moments under product reference, before subtracting one, multiply across replications.

## 2. Discarding all but the short displacements

Fix $y\ge1$ and condition on the first $n=\lceil R_*/y\rceil$ choices, of probability $w\ge1/y$. Call the conditional output operator $T$, put $b=2n-1$ and take $s=j/4-b$ as in ST277 with $D=b/2$. The dual there gives $\operatorname{Tr}(B^2 T)\ge Z_j$, with $\operatorname{Tr} B^4=Z_{j-4b}$. Cauchy gives $\operatorname{Tr} T^2\ge Z_j^2/Z_{j-4b}$. All other outputs minus the constant projection are positive semidefinite by their Gram representation. Thus for $G_j=\log Z_j$,
$$
 \operatorname{Tr}[(C'_j)^2]-1\ge
      w^2(\operatorname{Tr} T^2-1)\ge
      w^2\big(\exp(2G_j-G_{j-4b})-1\big).
$$
The left side equals the integral in (1). Hence a success forces
$$
        G_{j-4b}-G_j\ge G_j-\log(1+y^2/20).
$$

If $G_M\ge .105$, first take $y=1$ on $[.105,1)$, so the decrement is at least $.055$. On $[y,2y)$ for dyadic $y\ge1$ it is at least $.75y$ since $\log(1+t^2)\le t$ for $t\ge0$ by differentiation and $1/\sqrt{20}<1/4$. In any range of width $W$ and minimum decrement $\delta$, partition by the residue of $j/8$ modulo $n$. As $4b<8n$, the charged intervals are disjoint within each class. After the first, the decrements sum to at most $W$ by monotonicity. There are at most $n(1+W/\delta)$ successes in that range. The number of occupied high bins is $O(\log M)$ by $G_2\le24\beta(2M)^3$ from [LT275 §1](tail275.md) and $\beta\asymp\log M$. Summing with the rounding cost gives at most
$$
 R_*\left(1+.895/.055+2(1+4/3)\right)+O(\log M)<M/32.
$$
This proves (1), since $.105<\log(10/9)$. The estimate keeps even $r=0$ as a genuine projection at a half step. The common clock pays $w^2$ in the squared norm. Using two independent clocks would change the operator comparison.

## 3. Controls and decision

For the six nonzero unit modes of [LT275 §2](tail275.md) the original correlation is eventually at least $3/8$ throughout. The correlation to the row is at least $e^{-a\omega}$ by the two paths, where $M\omega\to\pi$ and $a\le M/768$. Each linear mode therefore retains output eigenvalue at least $(3/8)e^{-16/768}>1/3$ by Gaussian regression, at every clock value. The squared sum already exceeds $1/20$. On the even subspace the 21 degree-two products and centered squares have eigenvalues at least $1/9$, again enough. For the fixed positive mass of ST277, the original squared trace tends to one as the fixed aspect increases after the mesh limit by the same summable mode bounds with $j\ge M/2$. Markov contractions and convexity of the squared Hilbert–Schmidt norm give the same upper for the output. Either comparison uses the whole changing circle, without a fixed hidden mark.

This averaging does not rescue the squared bound at a **single** period in the abstract class. In ST277 §4 fix $M=j$ with $R_*\ge1$ and let the number of signs tend to infinity. Each positive displacement gives vanishing squared excess, hence so does their finite mixture by convexity. The heat still tends to $e$. Here neither the prescribed coupling growth nor the many-period hypothesis is imposed.

The exact three-sign calculation also tests whether resetting both outputs to independence would contradict the lower for the first displacement. Requiring this at all three half-step ratios initially failed. At $t=9/10$, $j=64$, one has $Z_{60}\ge Z_{64}^2$, so the bound permits zero excess there. At $19/20$ and $99/100$ it detects the reset. The runner retains all three cases.

**Decision.** If the return test ST277 (5) loses on rare outputs, try (1) on the uniform clock. Estimate the real second moment after conditional projection, retaining all Fourier directions of the gauge-invariant transfer. The absence of an identity branch does not justify a fixed displacement in this squared test. No required Wilson upper, total interacting match, unselected vacuum uniqueness or physical edge is established.
