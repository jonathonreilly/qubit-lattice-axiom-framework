# WS56. Shorter windows for arbitrary Wilson pins

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, blockcrit56. Working argument using [SW56](wall56.md), [WG56](wallgauge56.md), [WA56](wallalt56.md) and the [round prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round56.md). No empirical or framework premise, formal verification or independent review.

## 1. A length estimate

Use the isotropic four-dimensional Wilson SU(2) torus of SW56 §1, probability Haar and half trace. Retain its geometric and volume conditions, $P>L$ and $\beta\ge2$. The calibration of $L$ below replaces the original lower bounds on $L$ in both SW56 and WA56. In one spatial box use the augmented pins and $E=3b(b-1)^2$ of SW56 §2. Assume $\beta\ge C b^4\log(2+\beta b)$ for a sufficiently large absolute $C$.

Then the conclusion of [WA56 (1)](wallalt56.md) holds, with both the simultaneous endpoint bias and the thermal probability of failure at most $\exp(-c L/b)$, under the length hypothesis
$$
       L\ge C\left(b^2\log(2+\beta b)+b^{10}\log(2+\beta b)/\beta\right).       \tag{1}
$$
In particular $L\ge C[b^2\log(2+\beta b)+b^6]$ suffices in this temperature range. Keep the window size $r=\lceil C_0 b\log(2+\beta b)\rceil$ of WA56. The following replaces the change of pin estimate in WA56 §5. All constants may be enlarged.

## 2. Swapping on short strips

Set $q=200000b^2$, $l=\lceil\log_2(1+8\beta E)\rceil$, $s'=1+lq$. Take $L\ge4s'$. Use $t=\lfloor(L-2s')/r\rfloor$ consecutive windows starting at time $s'$. Thus $rt\ge L/3$ after enlarging the absolute length constant. The event $\mathcal E$ of at least $t/4$ defective windows uses only spatial rows from $s'$ through $L-s'$ and temporal links internal to that interval. Write $A=L/b$. Given the walls and the sampled augmented pins, the reference law $Q$ satisfies
$$
     Q(\mathcal E)\le e^{-c_1\beta t/(2b^4)}
$$
except at this same thermal price by WA56 (7) and Markov. The counting argument of WA56 uses only the number and size of the consecutive windows, so the new starting time is immaterial.

For $h=1,1+q,\ldots,s'-q$ put
$$
       B_h=\sum_{j=h+1}^{h+q}
       (S_j+M_{j-1}+S_{L-j+1}+M_{L-j}).
$$
There are at most $12(b+1)^3q$ distinct faces in $B_h$. By [RC55 §3](rare55.md) and Markov as in SW56 §3, except at a further thermal price at most $l e^{-A}$,
$$
       \log E_Q e^{(\beta/12) B_h}\le 1000 b^3 q + A
$$
simultaneously for these strips. Indeed the log average is at most $126(b+1)^3 q$ by the specified-set bound there with $c_V\le63$. No face is repeated, since $h+q\le s'\le L/4$. Fix one choice of augmented pins passing both tests.

Let $P_1$ be the law with any alternative augmented endpoints and $\mu$ a tilt of relative entropy at most $A$ against $P_1$. Write $H_h$ for the relative entropy of $\mu$ against $Q$ restricted to spatial rows $[h,L-h]$ with **only the temporal links internal to this interval**. The two boundary crossings give $H_1\le A+8\beta E$.

For each fixed set of seeds, perform the coordinate change of WG56 §3 with independent seeds at times $2$ through $L-1$ only. Swap the transformed augmented states on $[j,L-j]$ in $P_1\otimes Q$ as in SW56 §3. The original internal variables defining $H_j$ can be recovered from that interval alone, since both ends of each retained temporal link are available. Keeping the last outgoing link at time $L-j$ in $H_j$ would demand the missing gauge at time $L-j+1$. Thus data processing against this swapped law gives
$$
 H_j\le A+\beta E_{\mu\otimes Q}
 \left[\Delta W^g_{j-1}\cdot\Delta U^g_j+
       \Delta W^g_{L-j}\cdot\Delta U^g_{L-j+1}\right].
$$
Average in the seeds. The targets $j$ and $L-j+1$ of both crossings lie between $2$ and $L-1$. By WG56 (9) and (2), each crossing at target $i$ costs at most
$\beta[4000 b^2(S_i+S'_i)+2(M_{i-1}+M'_{i-1})]$ inside the expectation. Sum over the $q$ cuts and use restriction. The entropy inequality and Jensen on $Q\otimes Q$ at coefficient $\beta/24$ on $B_h+B'_h$ then give
$$
 H_{h+q}\le A+\frac{4000b^2\cdot24}{q}
                   (H_h+1000 b^3 q + A)
 \le A+\tfrac12(H_h+1000 b^3 q + A).
$$
Indeed $B_h$ only reads the internal variables defining $H_h$, so the required product entropy is exactly $H_h$. Iteration gives $H_{s'}\le 3A+1000 b^3 q+1$.

If $P_1(\mathcal E)>e^{-A}$, condition $P_1$ on $\mathcal E$ for the tilt. Then $H_{s'}\ge-\log Q(\mathcal E)$, impossible since $c_1\beta t/(2b^4)>3A+1000b^3q+1$ by the temperature and length hypotheses with sufficiently large constants. Indeed $\beta t/b^4\ge c\beta L/[b^5\log(2+\beta b)]$, dominating a sufficiently large multiple of $A$ by the temperature condition and of $b^5$ by (1). Thus the event costs at most $e^{-A}$ for every alternative. The joint thermal exception is bounded by $e^{-cL/b}$ since $l=O(\log(2+\beta b))$ and $A\ge Cb\log(2+\beta b)$. For each final order of the two paths, outside probability $2e^{-A}$ at least half of the windows carry the two good labels of WA56 §5. The signed order calculation there bounds the bias by $2e^{-A}+\exp(-crt/(2b))\le\exp(-c'L/b)$ after decreasing the decay constant. Failure of the simultaneous kernel inequality is a wall event and forces failure at the actual pins. As in SW56 §2, integration over initial temporal links gives the same estimate for spatial pins alone.

## 3. A barrier to improving the temperature range by endpoint costs alone

Fix the WA56 face threshold $\delta=\epsilon/b^2$, with $0<\delta\le1/4$. For $b\to\infty$ with $\beta=o(b^4\log b)$ and any positive number of windows, the ordinary thermal probability of $\mathcal E$ tends to **one**. This claim needs no lower bound (1) on the length. It concerns the all-face test in WA56, not the actual decay of its endpoint bias.

Condition on all links except one link $U$ of a specified face. Its density against Haar is proportional to $\exp(-\kappa |U-a|^2/2)$ with unit $a$ and $0\le\kappa\le6\beta$ by the six staples. The face chord is $|U-d|$ for another fixed unit quaternion $d$. Put $\rho=(1+\kappa)^{-1/2}$. The integral of this weight is at most $C\rho^3$, by the polar density $2\sin^2 t/\pi$ and $|U-a|\ge2t/\pi$ in angle $t$. A chord ball of radius $\rho/8$ has Haar mass at least $c\rho^3$ by the same polar density.

If $|a-d|\ge2\delta+\rho/4$, take the ball at $a$. Otherwise center it at any point at chord $3\delta+\rho/2$ from $a$, possible since this is less than two. In either case all points in the ball have distance greater than $\delta$ from $d$ and at most $3\delta+5\rho/8$ from $a$. The exponent cost there is at most $9\kappa\delta^2+1$. Thus the conditional probability of a defective face is at least
$$
                        c\exp(-54\beta\delta^2).
$$

Take the $xy$ squares at even local $x,y<b$ and each $0\le z\le b$ on one time slice of a window. There are at least $b^3/4$ link-disjoint faces. Apply the conditional bound to a private link of each in turn. Other selected face tests involve none of that link. No independence hypothesis is needed. A window is free of defects with probability at most
$$
        p_b=\exp\{-c b^3\exp(-54\beta\epsilon^2/b^4)\}.
$$
Hence $\Pr(\mathcal E^c)\le4p_b/3$ by Markov on the number of nondefective windows. This proves the barrier. It leaves open a different test allowing a population of rough faces, as well as the heat of the common walls and nontrivial matching.

[Finite tests](wallstrip56.py) · [output](WALLSTRIP56.txt). They use a quaternion-subgroup chain to probe the distinction between internal and outgoing temporal links, the arithmetic of the strip recursion and the face count. No uniform assertion follows from those tests.
