# TR82. Three mixed Hessians on the ordinary circle

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof. Finite inputs from [FP81](path81.md), [FL64 §1](flow64.md) and the elementary orbit estimate of [FR62 §2](force62.md). Compare the single-matrix tail question in [two-slab][two] (893)–(898). Independent verification open.

## 1. A bound inside the noise interval

Take three consecutive rows $1,2,3$ of the four in [ST82](tilt82.md), keeping the ordinary long marginal. Write $X_i$ for the raw rows, $V=s^3$, $N=3V$, $\delta=G_B-G_{2B}$. Apply independent unit-sphere heat at **three separate durations** $t_1,t_2,t_3$. Let $p$ be their joint density against Haar, $f=\log p$ and
$$
    H_{ij}=\nabla_i\nabla_j f,\qquad
    D=\nabla_1\nabla_2\nabla_3 f,\qquad
    m_{ij}=(2/V) E_p\|H_{ij}\|_F^2\quad(i\ne j).
$$
Take orthonormal invariant frames, with $H_{ij}$ mapping vectors of row $j$ to row $i$. All derivatives here use distinct rows. For $K\ge1$ let $H_{ij}^>$ keep just the singular values **strictly above** $K$ with their singular vectors. Write
$$
 R_K(t)=\frac{12}{V}
 \left(2 E_p\operatorname{tr}(H_{12}^>H_{23}^>H_{31}^>)
                       - E_p\|D\|_F^2\right)_+ .
$$
The positive part is after taking expectations. The negative term and the sign of the trace matter. Let $b_T$ bound $V^{-1}I(Y_i(T);X_{-i})$ for each row with the other two raw rows as target. One can take $b_T=C e^{-24T}$ for $T\ge t_0$ with absolute constants. For $0\le a<T$, $B=2d\ge4$ even, even $s\ge8$, fixed $\beta>0$,
$$
 \boxed{\quad
 3 e^{-36K(T-a)}\big(G_{2B}/V-3 b_T-C\beta^2 a\big)_+
 \ \le\ 3\delta/V+C\beta^2 a+
                   \int_{[a,T]^3} R_K(t)\,dt .\quad}                 \tag{1}
$$
Consequently, if $s_*>0$, choose a fixed finite $T$ with $3 b_T<s_*/2$. For **each** arbitrarily large fixed $K$, take $a=a_K>0$ small enough. At all sufficiently large even periods and then sufficiently large sides, the integral in (1) is at least $c s_* e^{-36KT}$. Thus a positive residual requires a positive signed contribution from three simultaneously high singular subspaces, even after the squared third derivative is charged. Large curvature of one marginal alone does not provide it. No claim is made that $a_K$ can be fixed independently of $K$.

## 2. Boundary data

At zero noise all three pair informations are at least $G_{2B}$. For opposite rows the affinity of their joint density with the product of their marginals $\pi$ is
$$
 e^{-G_{2B}/2}\langle\sqrt\pi,R^B\sqrt\pi\rangle\le e^{-G_{2B}/2}.
$$
Here $R$ is the normalized Wilson transfer and its kernel powers are nonnegative. Jensen gives the asserted information lower bound. For adjacent rows use $I_d\ge I_{2d}$ in FL64 notation. Indeed $I_{j-1}-I_j=q_j-q_{4d-j+1}$ by the chain rule there, and the $q_j$ decrease by the open chain with the initial row fixed.

On the other hand every raw conditional information satisfies
$$
                 I(X_i;X_j\mid X_k)\le\delta                       \tag{2}
$$
for distinct indices. With outer pins $x,z$ the middle row has density $f_x f_z/h$ in FP81. Its expected divergence from $f_x^2$ is $E[-\log h]$ by exchange of $x,z$. This is at most $\delta$ by FP81 (4). Projecting to the best predictor given $x$ proves (2) when conditioning on an outer pin. Conditioning on the middle instead changes the result by $I_{2d}-I_d\le0$ by the chain rule.

For a single heated row the loss of information with any other exact row up to $a$ is at most $C\beta^2 Va$. Differentiate entropy as in CI62 and use the conditional force on each link bounded by $6\beta$, preserved after convolution. This works also with a heated target on other rows. Thus at equal time $a$ the pair lower bound loses at most $C\beta^2 Va$, while conditioning on a row at $a$ in (2) costs at most this much more. For the latter, first keep the tested pair clean and insert $X_k$ with the second member of the pair. The extra information of $X_k$ with the first given $Y_k(a)$ equals the one-row loss. Then process the tested pair. The late bound on $b_T$ follows from FR62 §2. Conditional on the target the starting row is still gauge invariant. Its orbit score after heat is $O(e^{-12t})$ per link by leaf integration, also after mixing. Integrate the squared score to infinity for divergence to Haar, which dominates information. At fixed $\beta\ge1$ in the iterated limit one can also use BT82 §5 for the improved late bound.

## 3. A local identity and its flux

Write $Y_i=Y_i(t_i)$ and fix $t_k$ at first. Direct differentiation gives
$$
    \partial_{t_j}\partial_{t_i}
       I(Y_i;Y_j\mid Y_k)=V m_{ij}.                                  \tag{3}
$$
Only the negative joint entropy depends on both times. Its first derivative is minus the joint Fisher integral in row $i$. In differentiating that integral in $t_j$, each component $g$ of $\nabla_i f$ satisfies $\partial_{t_j}g=\Delta_j g+2\nabla_j f\cdot\nabla_j g$. The derivative of $\int p g^2$ is $-2\int p|\nabla_j g|^2$ by integration by parts. This proves (3). In particular the integral of $m_{ij}$ in $(t_i,t_j)\in[a,T]^2$ is the alternating sum of the four conditional informations divided by $V$. Its lower-face value at $t_k=a$ is at most $\delta/V+C\beta^2 a$ by (2), since the integral to infinity equals the conditional information at $(a,a)$ divided by $V$.

At $t_k=T$ the same integral is at least $(G_{2B}/V-3 b_T-C\beta^2 a)_+$. Indeed conditioning the two displays at $a$ on $Y_k(T)$ lowers their information by at most $V b_T$. Each subtracted corner with one tested display at $T$ has conditional information at most $V b_T$ by adjoining the conditioning display to the other target. The final added corner is nonnegative.

In the remaining direction the exact equations are
$$
 \begin{split}
 \partial_{t_k} H_{ij}&=\Delta_k H_{ij}
       +2\nabla_k f\cdot\nabla_k H_{ij}+2 H_{ik}H_{kj},\\
 \partial_{t_k}m_{ij}&=\frac1V\left[
       8 E_p\operatorname{tr}(H_{12}H_{23}H_{31})
                   -4 E_p\|D\|_F^2\right].
 \end{split}                                                         \tag{4}
$$
Differentiate $\partial_{t_k} f=\Delta_k f+|\nabla_k f|^2$ once in each other row and use the calculation for (3) with the new source term. The trace is cyclic and unchanged by transposition with reversed order. Everything is smooth at finite volume, including at zero noise, by the positive smooth Wilson densities. No frame commutation on a repeated differentiated row is required.

Use the nonnegative vector field $m=(m_{23},m_{31},m_{12})$. Summing (4) and replacing each factor of the trace by its high part one at a time gives
$$
                \operatorname{div} m
                    \le 12K\textstyle\sum_i m_i+R_K .                \tag{5}
$$
Indeed each difference costs at most $K$ times the product of the other two Frobenius norms. The sum of those three products is at most the sum of squares. Multiply (5) by $\exp[-12K\sum_i(t_i-a)]$ and integrate on the cube. The interior linear term cancels by differentiation of the weight. The three upper faces each have weight at least $e^{-36K(T-a)}$, the lower faces at most one. Insert the boundary data from (3) to prove (1).

## 4. What tail behavior this rules out if the residual is positive

Suppose at a fixed $T$ as in §1 that, on a single sequence satisfying ST82 (1), there exist $K_l\ge1$ for all sufficiently large integers $l$, with
$$
 \sum_l 1/K_l=\infty,\qquad
 \limsup \int_{[0,T]^3} R_{K_l}(t)\,dt\le C_T e^{-l}.                \tag{6}
$$
Then $s_*>0$ is impossible. For the proof let $F(r)$ be the total outward flux through the three upper faces and the slant face of $[0,T]^3\cap\{\sum_i t_i\le r\}$. Omit the coordinate-zero faces. This is nonnegative and continuous, starts at zero and ends at $r=3T$ with the full upper flux. For $0\le u<v\le3T$, (5) on the shell gives
$$
 F(v)\le F(u)+3\delta/V+
       12K\int_u^v F(r)\,dr + \int_{[0,T]^3} R_K .
$$
Here the slant flux is the slice integral of $\sum m_i$ divided by $\sqrt 3$ in surface measure, exactly the coarea factor. The upper-face part of $F(r)$ only increases this last integral of flux.

Choose $l_0$ sufficiently large so the eventual terminal flux exceeds $A e^{-l_0}$ with $A>4(C_T+2)$. Fix a finite cutoff $L>l_0$. At sufficiently large volume along the sequence, the two error terms $3\delta/V+\int R_{K_l}$ together are at most $(C_T+2)e^{-l}$ simultaneously for $l_0<l\le L$. Between the first crossings of $A e^{-l}$ and $A e^{1-l}$ the flux is at most the latter. The displayed inequality requires an interval of length at least $c/K_l$. The disjoint intervals cannot fit in $3T$ as $L$ increases. This proves the incompatibility with (6).

In particular for positive residual the required trilinear contribution cannot have a uniform integrated tail $C_T\exp[-c_T K/\log(2+K)]$ in the indicated limit, by choosing $K_l$ of order $l\log(2+l)$ with a sufficiently large multiplier. The argument gives no such upper bound. Bounding only the individual mixed squares by their integrals in (3) leaves the product of three large singular values uncontrolled. The interval is in auxiliary heat time. This does not prove a physical exponential upper.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
