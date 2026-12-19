# MV70. Averaged loss under shifts of the actual two posteriors

19 December 2026 UTC. Input e662cf911. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument. Independent check open.

Use [RT70](rate70.md)'s Wilson circle, $2B=4d$, and the four raw pins $X,Y,Z,W$ at $0,d,2d,3d$. The calculations below concern the **true averages** over rows, with no imposed exterior or selected rare twist. They give a quantitative negative test for a uniform block loss and an upper bound on the accumulated absolute changes at fixed coupling.

## 1. Two decreasing functions on the same circle

Let $A$ include the first step and $u_A$ its starting score. With $X_i$ the row at time $i$, for $2\le h<4d$ put
$$
 M_F(h)=\frac{E|E(u_A\mid X_0,X_h)|^2}{\beta N},\qquad
 M_I(h)=\frac{I(A;X_h\mid X_0)}{N}.
$$
Both decrease because conditional on $X_0$ we have an open chain. For $h<k<4d$ compare the first-step law given $X_0,X_h,X_k$ to the one given $X_0,X_k$. With $M=M_F$ or $M_I$ respectively,
$$
                         D(h,k)=M(h)-M(k)                           \tag{1}
$$
is the mean squared difference of the starting scores divided by $\beta N$, or the mean posterior relative entropy divided by $N$. The tower property gives the orthogonal difference and the chain rule gives the information difference. In particular $D_F(d,2d)=j(0)/(2\beta)$ and $D_I(d,2d)=\delta$.

There is also an exact shifted interpretation. Compare the conditional laws of the next **block** of $b<h-1$ steps with these same pins. All common factors telescope from their density ratio. Its gradient with respect to the final spatial row equals the difference of the two continuation scores with remaining distances $h-b,k-b$. The normalizing ratio depends only on $X_0$ and the remote pins. Thus the averaged relative Fisher information in this last variable divided by $\beta N$ is $D_F(h-b,k-b)$. This integrates [TS69 (1)](split69.md) on the right law. In particular one must shift **both** indices. The mean relative entropy for the whole block divided by $N$ is
$$
                       \sum_{j=0}^{b-1}D_I(h-j,k-j),               \tag{2}
$$
by the conditional chain rule and stationarity. These are identities at the same period.

For $n=\lfloor d/2\rfloor$, $0\le t\le n$, write
$$
       U_t=D(d-t,2d-t),\qquad V_t=D(2d-t,3d-t).
$$
These compare the two consecutive pairs of fixed pins from the wandering row $X_t$. In either metric,
$$
 \begin{split}
 U_t+V_t &\ge D(d,2d),\\
 \sum_{t=0}^{n-1}(|U_{t+1}-U_t|+|V_{t+1}-V_t|)
       &\le 2\,H,\qquad H=M(d-n)-M(3d).                           \tag{3}
 \end{split}
$$
The longer interval always contains $[d,2d]$. The three moving indices traverse disjoint intervals of the decreasing function, with the middle one counted twice. Individual $U_t,V_t$ need not follow from monotonicity in either direction.

## 2. A price independent of the spatial volume

For $d\ge8$, $k=\lfloor d/4\rfloor$, let $G_l=\log\operatorname{Tr}(T/\|T\|)^l$ on the same side. We have
$$
     H_I\le \frac{2(G_{2k}-G_{4d})}{N(d-n-k)},\qquad
     H_F\le C\sqrt{H_I}.                                            \tag{4}
$$
For the first inequality, at $k<j\le d-n$ the row-information decrement divided by $N$ is $M_I(j)-M_I(4d-j+1)$ by [FL64 §1](flow64.md), hence at least $H_I$. Sum. Information at $d-n$ is at least that at $2d$, by the same formula. The latter is at least $G_{4d}$ by the affinity argument in [PA66 §3](pair66.md). For the upper at $k$ use the three-row identity there with $P=X_k,Q=X_{4d-k}$, drop the nonnegative divergences and conditional information, and use $G_{8d-4k}\le G_{4d}$. This gives (4).

For the second inequality write $m_j=E(u_A\mid X_0,X_j)$ and $\bar m_j$ for the corresponding backward step. Conditional independence of the two arcs at $X_0,X_j$ gives
$$
   E(m_j\cdot\bar m_j)= E(u_A\cdot u_C)=\beta N M_F(2d),\quad
   \frac{E|m_j-\bar m_j|^2}{\beta N}
               =M_F(j)+M_F(4d-j)-2M_F(2d).
$$
In particular $M_F(2d)-M_F(3d)\le M_F(d)-M_F(2d)$. Apply the duplicate-step proof of FL64 §§2–3 with remote row at $d-n$ and opposite row still at $2d$. Conditional on those two rows the duplicated reference is the backward step, with the same two-factor starting density (4) of FL64. Its argument uses no midpoint of the first arc, only the common opposite row. This bounds $D_F(d-n,2d)$ by $C\sqrt{D_I(d-n,2d)}$, giving (4). Thus for fixed $\beta$ the mean absolute **one-step** changes over these shifts are $O_\beta(d^{-2})$ and $O_\beta(d^{-3/2})$ respectively by $G_2/N\le C_\beta$. These estimates include the complete starting row in every prediction.

For large sizes and coupling, with $M_*=\min(s,d,\beta^{1/3})$,
$$
                     H_F\lesssim M_*^{-4},\qquad
                     H_I\lesssim M_*^{-3}/d .                       \tag{5}
$$
Use the nested-observation version of [FP69 (1)](force69.md) with forward clearance $d-n$ for the first, or twice its estimate with opposite pin as above. For the second use (4) and [H37 (1)](heat37.md). The symbol $\lesssim$ allows fixed powers of $\log(2\sqrt\beta)$.

## 3. A block obstruction on ordinary pins

Take $L$ from RT70, $s\ge d$, $d\asymp L$, and let $\beta$ grow. Write $D_*=D(d,2d)$ in the metric under consideration. For $1\le b\le n/2$, telescoping (3) over windows gives
$$
 \frac{\sum_{t=0}^{n-b}(|U_{t+b}-U_t|+|V_{t+b}-V_t|)}
      {(n-b+1)D_*}
 \lesssim
 \begin{cases}
       b\,\beta^{-2/15}, & F,\\
       b\,\beta^{-1/5}, & I .
 \end{cases}                                                       \tag{6}
$$
Indeed the numerator costs at most $2bH$, and $D_*\ge c L^{-4}$ by RT70 (1). Thus in the force case the ratio costs $C_{\log} b L^3\beta^{-4/3}$ and in information $C_{\log} b L^2/\beta$. The constants may depend on the fixed scale ratios.

In particular take $b\le\beta^{2/15-\eta}$ with fixed $0<\eta<2/15$. At all but a vanishing fraction of the starting positions, at least one of the **two specified pairs** has integrated starting force square at least $D_*/2$ in the chosen units, and its integrated relative Fisher information after $b$ steps is $(1+o(1))$ times that starting square. This follows by Markov's inequality in (6) with a threshold tending to zero slowly, then picking the larger term in (3). The choice is by position before seeing the field. For information the analogous bound holds through $\beta^{1/5-\eta}$ on comparing one-step costs at the two positions. In either case summing the two pairs avoids any choice. Hence a fixed contraction factor strictly below one applying at all these shifted distances fails even **after** integrating over pins. This is distinct from the essential-supremum obstruction of TS69.

There is a second exclusion for the **first pair alone** at arbitrarily long times. Suppose for all sufficiently large couplings a fixed $q<1$ and blocks $1\le b_\beta\le C L$ give
$$
             U_t\le q U_{t+b_\beta}
    \qquad(t=0,b_\beta,2b_\beta,\ldots,\ t+b_\beta\le n)
$$
on some jointly diverging sizes at each coupling, eventually in those sizes. Iteration gives $D_*\le C_\beta q^{\lfloor n/b_\beta\rfloor}$ by (4) and $G_2/N\le C_\beta$. This contradicts RT70 (2) with a sufficiently small fixed $\epsilon$, since $B=2d$. It is immaterial that the size threshold depends on the coupling. The argument also excludes such a factor for the sum of the pairs.

The two tests leave open a contraction at a **longer** length depending on the coupling. Absolute changes in (4) can be large relative to the unknown late signal. The first assertion of §3 makes no claim that the same pair is larger for force and information, or that the first pair alone has a near-unit ratio at $t=0$.
