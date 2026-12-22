# HB152i. Positive neutral bands at every occupancy

22 December 2026 UTC. OpenAI Codex. Working proof extending [NC152i](count152i.md), independent verification open. All notation and hypotheses of NC §1, with a possible increase of the absolute threshold on $J$. For **every** $1\le k\le N$,
$$
             \boxed{\ \#\{ak/J\le E\le bk/J\}
                      \ge c\exp\{c k\log(eN/k)\}.\ }                \tag{1}
$$
Constants are positive and absolute. Keep the stronger $cN$ result for $k=1$. In particular even the exponential count at positive density of occupied boxes can be put above a positive extensive lower limit. Here occupancy is just the parameter $k$ of the count, with no particle interpretation. The energies use the actual Perron divisor on the physical, spatial center-neutral sector. The argument for $k>J$ uses a nonnegative row weight, a single transfer step, and a sufficiently large **fixed** number of steps. The weight must work for both times and the rank estimate.

## 1. Select a common set of rows

We need only $J<k\le N$ since NC (1) covers the rest. Write $X_t$ for the row at time $t$ on the stationary cylinder. Let $\Psi$ be the tensor of NC §4, with $\theta^2=\eta k/N$ for the same small fixed $\eta$. Write $f_i$ for its single-box readings and $V_i$ for the initial row derivation of NC (2). Thus $|f_i|\le1$, $E V_i f_i\ge u>0$. Let $G$ be an event in the **height $J$** exterior of NC §2, of probability at least $p>0$, on which at least $pN$ boxes have
$$
         E[V_i f_i\mid\mathcal E]\ge u/2,\qquad
         \operatorname{Var}(f_i\mid\mathcal E)\ge p .
$$
This is the event in the proof of NC (5) with $l=J$, retaining the mean test there. Consequently NC (7) holds on $G$.

Fix an integer $T\ge2$ independent of the lattice parameters, to be chosen large later. All estimates below hold for $J$ sufficiently large depending on $T$. Denote by $A_z$ the map from a unit color to the **masked** initial velocity in [LM (10)](motion152i.md), with the factor $\epsilon/J$ removed. Use $A_z=0$ outside the mask. In each box put
$$
              L_i=\sum_{zw}\|A_z-\operatorname{Ad}_{U_{zw}} A_w\| .
$$
The sum is over neighboring bases in spatial directions 2 and 3 touching the fixed support of the mask. These links and the maps are inactive. By LM (9) and the mask gradient, $E L_i\le C J^2$. Call a box ready if $L_i\le J^3/T^2$ and $V_i f_i\ge u/4$ on the initial row. On $G$, in each box passing the conditional mean test the conditional probability of the derivative test is bounded below by a positive absolute constant, since $|V_i f_i|\le C$. Subtract at most $C T^2N/J$ in expectation for large $L_i$. Thus there is a number $p_1>0$ independent of $T$ such that
$$
          \Pr(G\cap D)\ge p_1,\qquad
          D=\{\text{at least }p_1 N\text{ ready boxes}\}.
$$
Here and below reduce fixed positive constants if necessary.

Take $g(X_0)=1_D\Pr(G\mid X_0)$, so $0\le g\le1_D$ and $E g\ge p_1$. Average $g$ over row gauge and center symmetries if necessary. The conditions in $D$ are invariant because $A_z$ uses adjoint transport, and $V_i f_i$ contracts its color indices at the root. The stationary row and all components of $\Psi$ are invariant in law and as readings, respectively. Thus for every projection $U$ in the finite tensor space of rank at most $\exp(c_3 k\log(eN/k))$,
$$
       \|g U\Psi\|^2\le E[g\|U\Psi\|^2]
             =E[1_D1_G\|U\Psi\|^2]\le 2 e^{-c_4 k} .                \tag{2}
$$
Both the norm on the left and the transfer below use just one stationary row. All the components of $\Phi=g\Psi$ are neutral.

## 2. A one-step lower and a longer upper

Use the tensor inner product summed over components and put $M_j=\langle\Phi,P^j\Phi\rangle$. For absolute $C_1,c_2>0$ independent of $T$,
$$
              M_1\ge e^{-C_1 k/J},\qquad
              M_T\le 2e^{-c_2 T k/J}.                            \tag{3}
$$
For the first inequality, $E g(X_0)g(X_1)\ge(Eg)^2$ by transfer positivity. Use this product as a normalized weight, Jensen and $\log\cos v\ge-Cv^2$ on $|v|\le1$ in the tensor overlap formula of NC §5. The mean weighted squared changes cost at most $CN/J$ in sum by NC (2) and $g\le1$. Absorb the factor $p_1^2$ using $k/J>1$.

For the second inequality, condition now on the complement of all active direction-1 links for $-T<t<T$. This is a **different** exterior. The terminal observations $f_i(X_T)$ are fixed and the remaining box variables are conditionally independent. We shall use $g(X_0)g(X_T)\le 1_D(X_0)$ only. A uniform small interval estimate will hold if $L_i\le J^3/T^2$ and
$$
           \sum_{p\in\mathcal P_i}|1-U_p|\le J^3/T^2 ,              \tag{4}
$$
where $\mathcal P_i$ consists of the temporal faces on the transverse bonds in $L_i$ through the $2T$ steps from $-T$ to $T$. Both tests are measurable in this new exterior.

First, the unconditional probability that (4) fails in at least $p_1N/2$ boxes is at most $e^{-N}$ for large $J$ at fixed $T$. Indeed for any deterministic list of $m$ distinct temporal faces at one crossing,
$$
           E\exp\left(\tfrac{\beta}{4}\sum |1-U_p|^2\right)\le 4^m . \tag{5}
$$
At that crossing in temporal gauge the insertion changes each selected $e^{-\beta|x-y|^2/2}$ to $e^{-\beta|x-y|^2/4}$. The latter is bounded by four times the former in positive kernel order on $S^3$, by restriction of the Gaussian Fourier densities on $\mathbb R^4$. Their ratio is $4e^{-|\xi|^2/(2\beta)}$. Tensor the comparisons, sandwich by the spatial half weights, and pair with the positive projected return as in LM (3). This proves (5) on arbitrarily long circles and then on the stationary cylinder. Across $2T$ crossings, Hölder gives the same bound with exponent coefficient $\beta/(8T)$ and right side at most $\exp(C N J^3)$ for the union of the lists. The indicated failures require a total chord sum at least $p_1 NJ^3/(2T^2)$ among at most $C TNJ^3$ faces, with disjoint lists across boxes. By Cauchy the sum of squared chords is at least $c NJ^3/T^5$. The exponential bound follows since $\beta\ge J^2$.

## 3. Conditional spread over the short interval

For each box passing both exterior tests, for every real $b$ and $0<d<1$,
$$
  \Pr\left\{V_i f_i\ge u/4,\ |f_i(X_0)-b|\le d\sqrt{T/J}
                \mid\text{new exterior}\right\}\le C d              \tag{6}
$$
with $C$ independent of $T$. Here is why this estimate improves with the wait.

Transport $A_z$ from zero to each time directly by temporal links. Use these axes on the active links with the two-sided taper $(1-|t|/T)_+$ and speed $\epsilon/J$ as in [ED §2](shift152i.md). The axes are fixed in the new exterior since the initial row maps omit all active links. Let $S_i'$ be the vector of three action derivatives at zero. Then
$$
            E[|S_i'|^2\mid\text{new exterior}]\le C J/T .           \tag{7}
$$
Indeed the conditional partition does not change under these fixed rotations, so it suffices to bound the second action derivatives at zero. Work in temporal gauge on the short slab. On a temporal face the two exponents are collinear for each parameter direction. The Hessian costs at most $C\beta(\epsilon/J)^2/T^2$ per face. On each spatial face the Hessian costs at most $C\beta(\epsilon/J)^2$ times the transverse difference norm of the masked maps at this time. This follows by expanding the two exponentials as in ED §2, bounding the plaquette chord by two. At each layer the sum of those differences is at most $L_i+C\sum_{\mathcal P_i}|1-U_p|$, since the change of a transverse link between adjacent times costs its temporal plaquette chord. Thus the temporal sum costs $C J^3T/(JT)^2$ and the spatial sum costs $C T (J^3/T^2)/J^2$. This proves (7) for every value of the new exterior satisfying the tests.

Use the three tapered derivatives with coefficients $b_{i,\alpha}=\partial_\alpha F(Q(X_0))$ of ED §3. Write $W$ for their sum with these coefficients and $B=b_i\cdot S_i'-\operatorname{div}W$. Its action on initial-row readings is $V_i$ in the sense that $W f_i=V_i f_i$. The divergence is bounded since only the central derivatives of the coefficients enter. By LM §4 and the bounded first two derivatives of $F$ we have $|W(V_i f_i)|\le C$ pointwise, using that the axes are fixed under the change. In particular $E[B^2\mid\text{new exterior}]\le C J/T$. Use a smooth function $\chi$ between zero and one equal to one on the interval in (6), supported in its double, with primitive $H$ of sup norm at most $4d\sqrt{T/J}$. Conditional integration by parts gives
$$
 E[\chi(f_i)(V_i f_i)^2]
       = E[H(f_i)\{B V_i f_i-W(V_i f_i)\}]
       \le C d ,
$$
with both expectations conditional. This proves (6). No bound on the derivative of an indicator is needed.

On the complement of the exceptional event of §2, $D$ forces at least $p_1N/2$ boxes to pass the two exterior tests and the derivative test. Apply (6) with $b=f_i(X_T)$. The conditional probability that at least $p_1N/4$ of those sites have changes of size at most $d\sqrt{T/J}$ is at most $2^N(Cd)^{p_1N/4}$ by independence and a union bound over fixed subsets, imposing the derivative test in every selected box. Take $d$ so small this is at most $e^{-N}$. Therefore, outside events of total probability at most $2e^{-N}$, either $g(X_0)=0$ or
$$
                 \sum_i(f_i(X_0)-f_i(X_T))^2\ge c N T/J .
$$
Use $\cos v\le e^{-v^2/2}$ on $|v|\le1$ in the tensor product. This bounds $M_T$ by $\exp(-c T k/J)+2e^{-N}$, which gives (3) for large $J$ since $k\le N$. In particular no rank estimate under the short conditioning was required.

## 4. Remove both tails

Fix $T$ large enough that $c_2 T/2>C_1+\log 8$ and take $a\le c_2/2$, $b>C_1+\log 4$. In $M_1$ the contribution below $ak/J$ is at most $e^{(T-1)ak/J} M_T\le M_1/4$ by (3). Above $bk/J$ it is at most $e^{-bk/J}\|\Phi\|^2\le M_1/4$. Thus the squared norm of $\Phi$ in the band is at least $\tfrac12 e^{-C_1 k/J}$. Take $U$ onto the span of its coefficient vectors along the neutral eigenstates in that band. If their count met the rank ceiling in (2), this norm squared would be at most $2e^{-c_4 k}$, impossible for sufficiently large $J$ and $k>J$. This proves (1).

This locates many positive levels even for growing $k/J$. It gives neither a lower bound on the lowest positive energy nor control of the positive spectrum outside the trial space. As in NC, the hypotheses do not identify an interacting continuum calibration.
