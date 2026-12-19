# SP68. The heat decrease and a measured spectrum

19 December 2026 UTC. Input 032332a1c. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument. Independent verification open.

## 1. The drop on the original finite torus

For the positive Wilson transfer on even side $s$, let $G_p=\log\operatorname{Tr}(T/\|T\|)^p$. Put $J=\log(2\beta)$, $r_p=\min(p,s,\beta^{1/4}/J)$. At all sufficiently large $\beta,s$ and even $p$,
$$
 \boxed{\displaystyle
   \frac{G_p-G_{p+2}}{s^3}\ge c r_p^{-4}\exp(-Cp/r_p).}            \tag{1}
$$
Use [PA66 (3)](pair66.md) with $d=p$, $k=p/2$, $B=2p$ and $u=4p$. Thus
$$
   (p/2)\,3s^3\delta\le2(G_p-G_{4p})\le3p(G_p-G_{p+2})
$$
by convexity. The lower of [CU68 (1)](current68.md) applies with $r$ between $r_p$ and $2r_p$. This proves (1) and also
$$
      (2G_p-G_{2p})/s^3\ge G_p/s^3\ge c p r_p^{-4}\exp(-Cp/r_p).
$$
The first inequality uses monotonicity and the second uses the whole interval to $4p$ and nonnegativity. In particular the lower on the two-step drop has order at least $p^{-4}$ through $p\le\min(s,\beta^{1/4}/J)$. A constant entropy per volume independent of period cannot by itself account for this drop.

## 2. A band in every local limit

Fix large $\beta$ and take any local limit with both even periods and spatial sides tending to infinity. For $m$ the largest dyadic below a sufficiently small fixed multiple of $\beta^{1/4}/J$, take $B_t$ of [RW68](row68.md) and center by the mean on this limit. The one-row reading is bounded, continuous, gauge invariant and supported on a cell of side $4m$. Time reflection about the row and link reflection give the positive unit transfer $T_{\rm loc}$ on the reflected space as in [LC66 §2](local66.md). Write $\sigma_m$ for its spectral measure in that centered reading in energy $E=-\log T_{\rm loc}$, allowing $+\infty$ at eigenvalue zero. Its mass is at most one. RW68 (3) yields
$$
      \int e^{-2mE}(1-e^{-2mE})^2\,d\sigma_m(E)\ge c_* .
$$
The multiplier is uniformly small outside $c\le mE\le C$ for suitable absolute positive constants. Therefore $\sigma_m([c/m,C/m])\ge c_*/2$ on every such limit. Possible extra vacuum vectors at energy zero make no contribution. This is a lattice upper obstruction on the first positive energy even when no exponential pin bound has been assumed.

## 3. Limit of the actual spectral measures in the short scaling range

Let $\beta\to\infty$ and $m\to\infty$ dyadic with $m J/\beta^{1/4}\to0$. At each coupling take the local limits in §2 before varying the coupling, using the new $m$ to define the same reading. In the time units with $m$ steps per unit, the pushforward of $\sigma_m$ under $E\mapsto mE$ converges weakly on $[0,\infty]$ to
$$
 \boxed{\displaystyle
     \sigma=e^{-v_\infty}\sum_{k\ge1}
                         \frac{\nu^{*2k}}{(2k+1)!},\qquad
   d\nu=\text{pushforward under }p\mapsto|p|\text{ of }
     \frac{p_1^2+p_2^2}{2|p|}|\widehat b(p)|^2
                                     \frac{d^3p}{(2\pi)^3}.}        \tag{2}
$$
Indeed for each fixed integer $a\ge0$, RW68 (2) and the one-reading estimate give convergence of the centered correlation to
$$
                 e^{-v_\infty}\big(\sinh(c(a))/c(a)-1\big).
$$
For any demanded tolerance choose the support enlargement there first. Its fixed coupling and volume requirements then hold eventually in the stated order. At $a=0$ take the product of the reading with itself using two independent color averages on the same packet. The mean is subtracted on the chosen limit, and converges to $e^{-v_\infty/2}$. Since $c(a)$ is the Laplace transform of $\nu$, the displayed limit equals the corresponding transform of (2). The masses converge by $a=0$. On pushing further by $x=e^{-mE}$ the other integer correlations give all positive moments on $[0,1]$. Polynomial approximation proves weak convergence, including both endpoints. The same reasoning gives the limit for every positive real time using $\lfloor am\rfloor$ steps by uniform convergence of $x^{\lfloor am\rfloor/m}$ for $a>0$.

The measure $\nu$ has density asymptotic to a positive constant times $E^3$ at zero since $\widehat b(0)\ne0$. Thus (2) has positive weight in every $(0,\epsilon)$, no atom at zero and no mass at infinity. Its Laplace transform is asymptotic to a positive constant times $a^{-8}$ by the first nonzero power of $c(a)$ and radial integration. This is a nonzero gapless spectral limit of one specified family. It rules out a positive gap in any reconstruction retaining these centered correlations at this scaling. It does not prove that the intended nontrivial continuum theory occurs in this range or that this family survives the intended matching.

## 4. Remaining large-time question

Even on the periods in (1), the endpoint bounds allow slower decay. For instance, writing $m_0=\beta^{1/4}/J$, $m_1=\beta^{1/4}/J^{3/4}$ and taking large sides, the sizes
$$
       \delta(B)=j(0)/\beta=B^{-4},\qquad G_p/s^3=C' p^{-3}
$$
at large arguments are consistent up to absolute constants with CU68 (1), EP68 (1), (1) here and PA66 (3). For the latter use $d=B/2$, $k<d$, so $2k<B$ and the heat difference has order at least $B^{-3}$. The exponential lower beyond $m_0$ is compatible because $x^4e^{-Cx}$ is bounded. This is a check of the inequalities alone. No Wilson example with such late-time decay has been constructed. A further estimate has to distinguish it from exponential decay on one fixed-coupling sequence, while retaining all positive energies. The spectral comparison (2) concerns a different order of limits.
