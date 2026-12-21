# RMJ131. A local expectation and a distant change of sewing

Working extension of [JN131](join131.md) and [TH131](thermal131.md), with the same Wilson normalization, two replicas and periodic transverse sides $b>n$.

Take a single interface on $[-R,R+c]$ with the same periodic spectators. Swap replica terminal assignments at join zero on every spatial edge whose midpoint coordinate is at most $h$. Use two successive changes $h\mapsto h+1/2$, first $h=0,c=1$, then $h=1/2,c=2$. Denote the old and new actions by $U,V$, and interpolate $I_\alpha=(1-\alpha)U+\alpha V$. Group $V-U=\sum_z j_z$ by the tangential base site of each changed plaquette. Each $|j_z|\le C\beta$ involves only a fixed number of terms. Write $I_\alpha^*$ for the same action with one further swap of **all** spatial edges at the time join $\lfloor n/2\rfloor$.

Reflect $x\mapsto c-x$, inverting normal links, then exchange replica labels at times $\lfloor n/2\rfloor,\ldots,n-1$, including each time link indexed by its starting time. The exchange toggles the sewing at zero and creates only the extra full swap. In detail, reindex each outgoing transfer factor by its starting sheet. If the edge at the terminal row originally uses sheet $r+s$ modulo two, its relative offset becomes $s+e(t)+e(t+1)$, where $e$ indicates the exchanged times modulo $n$. This affects precisely the steps ending at zero and at $\lfloor n/2\rfloor$. It applies to the entire list of terminal edges in each final half weight, even when a plaquette uses edges of different sheets. The starting half weights are unchanged after reindexing. This is a relabelling on full link integrals. No separate gauge changes on identified occurrences are allowed. For instance equal vertex gauges across sheets at time zero suffice there. At the added full swap the time link must use the opposite terminal gauge. As spatial midpoints range over half-integers, the complement of the reflected old set is the new set and conversely. Thus this Haar-preserving permutation carries $I_\alpha$ to $I_{1-\alpha}^*$ and negates $V-U$. Taking the full sum before using transverse translation,
$$
  -b^{-2}\log[Z(V)/Z(U)] =
  \tfrac12\int_0^1(E_{I_\alpha} j_0-E_{I_\alpha^*} j_0)\,d\alpha.
$$
Indeed differentiation gives the integral of $E_{I_\alpha} j_0$ alone, and the permutation gives the negative of the other integral.

The two left sides sum in the limit $R\to\infty$ to $(2F_n-F_{2n})/b^2$. To see this, first use $c=2$ for both ratios. The intermediate partition cancels, and the final interface is the initial one displaced by one step. At each interface restrict the exceptional part to the cells touching the changed plane. The remaining left and right lengths give powers of $K_{2n}$ and $K_n^{\otimes2}$ respectively. Their normalized powers converge to positive top projections and the fixed positive middle integral has nonzero contraction. Translation therefore gives the factor $e^{F_{2n}-2F_n}$. Shortening the right cap by one for both terms of the first ratio costs the same limiting factor $e^{-2F_n}$ in each. This leaves only the response of a bounded local function to the remote swap to estimate. Keep the cap limit outside the integrals. By TH131 (5) with $b=2n$, four times the sum of these limiting integrals (including the half) bounds $a_\beta(n)$. The signed response estimate at a positive physical rate remains open.

[Finite test](remote131.py) evaluates both half weights on fixed pseudorandom SU(2) links at odd and even periods. It checks both relabellings and compatible gauge changes, then perturbs the temporal links and the masks. No numerical premise or independent check.

## An integrated upper from a single scalar observation

Use even $n\ge4$ and $b=2n$. In either comparison above let $J=V-U$, $Y=J/b^2$ so $|Y|\le C\beta$, and take its two probability distributions $P_\alpha,Q_\alpha$ under $I_\alpha,I_\alpha^*$ respectively. They are normalized **separately**, even for a single $\alpha$. Put
$$
 T_R=\sum_{\rm two\ changes}\int_0^1
       \int\frac{(dP_\alpha-dQ_\alpha)^2}{dP_\alpha+dQ_\alpha}\,d\alpha,
 \qquad T=\liminf_{R\to\infty} T_R .
$$
The inner integral uses densities relative to their sum. It is twice the mean squared posterior sign in a fair choice of the remote switch from the scalar observation alone. Then
$$
 \boxed{\qquad a_\beta(n)\le C\left(\frac{\sqrt{\beta T}}{n}+\beta T\right).\qquad}       \tag{1}
$$
The factor $1/n$ uses actual Wilson fluctuations at all interpolation values together. It does not assume weak dependence of the $b^2$ terms.

Indeed in both experiments the derivative of $E Y$ in $\alpha$ is $-b^2\operatorname{Var}(Y)$, since the remote change does not affect $J$. Thus $\int_0^1\operatorname{Var}(Y)\,d\alpha\le C\beta/b^2$ for each experiment, at every cap radius. For a fixed interpolation value write $u$ for the inner integral and $\Delta$ for the difference in means. Center $Y$ at the midpoint of the two means. Cauchy gives
$$
 \Delta^2\le u(\operatorname{Var}_P Y+\operatorname{Var}_Q Y+\Delta^2/2).
$$
For $u\le1$ absorb the last term and integrate by Cauchy. For $u>1$ charge $C\beta$ on a set of length at most the integrated $u$. The two signed comparisons and the cap limit give (1). A bound on the two conditional means for one interpolation value would not justify the integrated step.

For fixed $\beta$, a sufficient target on some unbounded sequence of even periods is $T\le\exp[-(2g/m-o(1))n]$. By [DB130 (3)](doubling130.md) on its inputs this gives physical edge at least $g$ in the selected phase. A comparison with $a(n)\ge c n^{-3}$ at every late period satisfying (1) requires $T\ge c'/(\beta n^4)$ for large $n$. Thus every positive exponential fails for such a comparison at fixed coupling. A variance upper alone cannot do this. For example use the scalar experiment $Y=n^{-3}$ deterministically under $P$ and $-n^{-3}$ under $Q$, independent of interpolation. Both variances vanish, the means obey the reflection identity, and the two outcomes remain perfectly distinguishable. This only tests the inequalities.

For estimating the signed integrals directly, stratify $[0,1]$ into $N$ equal intervals. Take a uniform point in each, freshly and independently for each law, and one independent sample of its normalized field at that value. For each mean integral the average is unbiased with variance at most
$$
 C\left(\frac{\beta}{b^2 N}+\frac{\beta^2}{N^2}\right).
$$
The conditional variances give the first term. Monotonicity makes the sum of the oscillations on the subintervals at most $C\beta$, which gives the second by squaring. The same bound up to a constant holds for the sum of signed differences. These are ideal draws. At finite $R$ rejection on product Haar with the unnormalized weight bounded by one costs at most $\exp[C\beta n b^2(R+1)]$ proposals in expectation per draw by the action range. One must keep the chosen interpolation parameter fixed on rejection. There is no uniform-in-$R$ sampling or finite-cap extrapolation claim.

[Scalar checks](response131.py) test the integrated variance, the normalized switch, signed reflection and a missing normalizer separately from [the group test](remote131.py).
