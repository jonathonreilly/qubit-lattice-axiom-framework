# KS68. Conditional entropy of the first step on the larger range

19 December 2026 UTC. Input 1921866cf. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof. Independent verification open.

On the Wilson tori of [EP68](endpoint68.md) take an even time period $u$ and a row $Y$ at time $k$ with both distances from $X$ at least $4096R$. Take $s\ge4096R$, $\lambda=\sqrt\beta\ge R^2$, $L=\log(2R)$ and $R$ sufficiently large dyadic. Let $a_e=g_0(x)X_{1,e}g_0(x+\hat i)^{-1}$ for $e=(x,i)$ and $q_e=\lambda\log(a_e X_e^{-1})$ off the null set of antipodes. There is a Gaussian $Q_X$ with precision between $I/2$ and $CI$ depending only on $X,R,s,\beta$, such that
$$
        E D({\cal L}(q\mid X,Y)\Vert Q_X)
                  \le C N(R^{-4}+L^3/\beta).                         \tag{1}
$$
Thus for the original four rows, using $M$ of EP68,
$$
               \boxed{\displaystyle \delta\le C M^{-4}.}           \tag{2}
$$
Indeed conditionally on $X,q,Y$ the temporal links $g_0$ are independent Haar by the gauge change at row one. Given $X,Y$ the later arc through $Z$ adds no information about the first step. By the entropy chain rule $I(A;Y\mid X,Z)\le I(A;Y\mid X)\le$ the left side of (1). Choose $R$ as in EP68 §4.

## 1. Keep a common tree through the step

Use the scalar stencils $K_R,H_0,C_s,M_R=C_s^*(I+K_R)$ and $A_R=I+M_R C_s$ of [KL67](kernel67.md). In particular $K_R$ convolves with $g(0,x)+g(1,x)$ from the paired Green function. For an output edge use the **same** translated clamped dyadic grid of EP68 in all terms of a row of either matrix. At the starting plane this gives spatial paths from output base to input base. Write $\mathcal M(U)$ and $\mathcal B(U)$ for the stencils $M_R,A_R$ with those color transports in row $U$, averaged over the offsets. The scalar entries at displacement $z$ have bounds $C(1+|z|)^{-3}$ and $C(1+|z|)^{-4}$ respectively, by the Green differences. Start with
$$
       \rho=R^{-2}+L^{3/2}/\lambda .
$$
For the scaled Haar score $S$ of $a$ given $X,Y$,
$$
             \|S_e+q_e+(\mathcal M(a) F(a))_e\|_2\le C\rho,          \tag{3}
$$
where $F$ denotes the spatial faces. As in KL67 §1 the conditional weight uses the incoming temporal factor, both spatial halves on $a$ and the forward prediction starting from $a$ toward $Y$. The first scaled derivative is $-q_e$ up to $C/\beta$ by the sine remainder. In the forward prediction use EP68 (3)–(4) after shifting to row one and transporting back by $g_0$. The identity first conditions on the original row one and $Y$ in the unaltered circle. The future arc is independent of the past at these pins and its prediction is covariant, so changing frame preserves that second norm estimate. This gives the negative $C_s^*K_R$ term in (3) with exactly the grid paths. For the full spatial score the actual short incidence transports may be changed to those grid paths. Each comparison is a grid neighbor defect up to a bounded number of local steps. By PR68 §4 and Hölder with face norm $O(\sqrt L)$ at order $16L$, the cost per incidence is $C L^{3/2}/\lambda$.

We claim
$$
        \|S_e+(\mathcal M(X)F(X))_e+(\mathcal B(X)q)_e\|_2\le C\rho. \tag{4}
$$
The following three path comparisons include the changes along long paths that a termwise estimate would pay at least once per radial shell.

* Replace the outer transports in $\mathcal M(a) F(a)$ by those in $X$, keeping the face at $a$. In the original four-dimensional variables, at input base $y$ the paths are time up at the output then the spatial grid path on row one, or the same spatial route on row zero then time up at $y$. Both act on the original row-one face. For a common cell of side $b$ for the output and input, the shared descent cancels exactly within each spatial path. The strip between these two routes costs $C\sqrt b/\lambda$ in second norm by commuting the temporal link past each segment with W10.6. The sum of square roots of lengths in the two tails is $O(\sqrt b)$. The first derivative costs $C\sqrt b/\lambda$ by length after this cancellation, the second $CR/\lambda^2$. Interpolation to the $p$ of PR68 uses its §4. For $h=1+|y|$ in relative spatial coordinates, the common side satisfies $b\ge c h$ and $\Pr(b=a)\le C\min(1,h/a)$ by counting separating seams at the child scale. Hence $E_{\rm grid}\sqrt b\le C\sqrt h$. Coincident sites use the same time link and have zero error. With the $h^{-3}$ stencil this satisfies [PR68 (2)](product68.md) on the plane, and (3) there bounds the **sum** by $C L^{3/2}/\lambda$.
* Expand each face at $a$ to first order in $a_b=\exp(q_b/\lambda)X_b$. Keeping the exterior grid path in $X$, the scaled error per face is $C/\lambda$ in second norm, by the four-link expansion of KL67 §2, including replacement of the final spatial holonomy in the linear terms by identity. The absolute stencil sum is $O(L)$. In the linear terms change the grid path extended by the short incidence path to the grid path to the edge base. Before this comparison replace $q_b$ by the scaled imaginary temporal face at $b$, at second norm cost $C/\beta$ per term. Now the path comparison uses that actual face as input. The appended paths give bounded words of grid neighbor defects, at cost $CL/\lambda$ in PR68 §4. With weight $O(h^{-3})$ this again satisfies the plane bound. Change back to $q_b$ after the comparison. Since the paths for the resulting terms agree for each edge, scalar stencil multiplication gives precisely $\mathcal B(X)-I$.
* For the positive precision below we will also replace the averaged path in $\mathcal B(X)q$ by an average over a different family of grids. A pair at displacement of size $h-1$ with common cell side $b$ differs from the direct coordinate path by a rotation of second norm at most $C b/\lambda$ in difference, by sorting the two tails and the direct path. Its first derivative costs $C\sqrt b/\lambda$ after cancellation. Either average with the above seam probability costs $C h L/\lambda$ in PR68 §4. Compare both to the coordinate path, using again the temporal face in place of $q$. The weight $O(h^{-4})$ satisfies the plane bound after multiplication by this cost. This gives the same $C L^{3/2}/\lambda$ upper.

The first two steps give (4). No small-field condition is imposed on the joint list of paths.

## 2. Positive precision and entropy

Use all spatial translates of a cube of side $16R$. Divide the scalar entries of $A_R$ on their support by the fraction
$$
              w(z)=\prod_{j=1}^3 (1-|z_j|/(16R))
$$
of cubes containing input among those containing output. This modifies absolute row and column sums by at most $C L/R$ in difference by the fourth-power decay. By KL67 §3 the original scalar matrix differs in norm by $O(1/R)$ from the periodized infinite differenced stencil, whose symbol is bounded below by identity by the nonnegative time integral with numerator $1+\cos p_0$. Thus the modified scalar matrix has spectrum in $[1/2,C]$ for large $R$.

Restrict to each cube, express all colors in the corner frame by **dyadic descent** within that cube, and transform back after applying its principal submatrix. Add these forms with factor $(16R)^{-3}$ to obtain $B_X$. Coverage gives $I/2\le B_X\le CI$. For each pair its coefficient now uses the uniform average over the cubes containing both, since the division by $w$ cancels. Each such pair is at distance at most $3R$ in maximum norm. The conditioning probability is bounded below by a constant so seam counting still gives $C\min(1,h/a)$ at scale $a$. The third comparison above applies, proving (4) with $B_X$ in place of $\mathcal B(X)$.

Choose $Q_X$ with precision $B_X$ and mean $-B_X^{-1}\mathcal M(X)F(X)$. Apply [KL67 §4](kernel67.md) to the same logarithm chart. For clarity the exponential differential differs from identity by $O(|q_e|/\lambda)$ and the original $S_e$ has bounded fourth norm by the true score and H17.3. The Haar log Jacobian derivative has length $2|\cot\theta-1/\theta|/\lambda$ at $\theta=|q_e|/\lambda$. On the far hemisphere the probability is $O(e^{-c\beta})$ and the angle density at most $C(1+\beta)^3\sin^2\theta$ by conditioning on the single next link. Splitting at $\pi-\theta=e^{-c\beta/4}$ bounds its second moment there exponentially. Thus the integrated squared score error in the chart is $O(N\rho^2)$. The density square root vanishes at each antipode boundary by the factor $\sin\theta/\theta$, so its zero extension admits the Gaussian logarithmic Sobolev estimate as in KL67. This proves (1).

The entropy cost in (1) still includes errors shared by all remote endpoints. It cannot be summed over arbitrarily many steps at fixed $\beta$ to establish an exponential rate.
