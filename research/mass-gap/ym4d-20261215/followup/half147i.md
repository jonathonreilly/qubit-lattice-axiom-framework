# HF147i. A volume lower for the balanced Wilson heat uniform at every large bare coupling

22 December 2026 UTC. OpenAI Codex. Working proof from the finite Wilson transfer and [BL132i §§1–3](band132i.md). No continuum, blocking, calibration or phase hypotheses. No independent verification.

## 1. Bound

Use the ordinary pure SU(2) isotropic four-dimensional Wilson conventions of [OR147i §1](turn147i.md), probability Haar, half trace, $T=P D C D$, with $C$ normalized at degree zero. For **all** $\beta\ge1$, even spatial sides $s\ge8$ and integers $a\ge2$, $n\ge 2a+2$, there are absolute $b,D_*>0$ such that
$$
  \boxed{\displaystyle
   \log\frac{Z_{2a}Z_{2n-2a}}{Z_n^2}\ \ge\ b s^3 e^{-D_*\,2a}.}        \tag{1}
$$
Here $Z_j=\operatorname{Tr}T^j$ with the very same spatial cube and coupling. In [TC145 (1)](ten145.md) use $B=2a$, $n=B\lfloor s/B\rfloor$. For instance a polynomial bound on that ratio is impossible throughout $B\le K\log s$ for any fixed $K<3/D_*$, even with arbitrary moving couplings $\beta\ge1$. The left side measures a second difference and so eliminates both a constant multiplicity and a common shift of energy.

Use $N=s^3/4$ edge-disjoint spatial plaquettes in planes 12 based at even first and second coordinates. Let $f_i$ be multiplication by $\cos(d\theta_i)$ where $d=\lfloor\sqrt\beta\rfloor$ and $\cos\theta_i=\operatorname{Tr}U_{p_i}/2$. Write $f$ for one of them. Put
$$
 F_l=Z_n^{-1}\operatorname{Tr} T^{n-l}f T^l f,\qquad 0\le l<n,
$$
with identity at power zero. We first prove, for an absolute $\gamma>0$,
$$
       \log A_n(a)\ \ge\ \gamma s^3(F_a-F_{a+1})^2 .               \tag{2}
$$
The split below makes only **one inverse power** enter a norm square. Rotating a finite row block using (3) of OR147i instead estimates local overlaps by their minimum. That bound can deteriorate exponentially in $\beta$.

## 2. Cutting in the temporal link

With $k=n-1-a\ge a+1$ use the two real Hilbert–Schmidt vectors
$$
              V_j=C^{1/2}D T^j,\qquad j=a,k .
$$
Their inner product is $Z_n$. Their squared norms are $Z_{2j+1}$ since $T^j$ already includes the projection. The product of these two squared norms is at most $Z_{2a}Z_{2n-2a}$ by log convexity. The first coordinate of the vector is now on a split temporal step. The last coordinate is an ordinary row.

Let $C_i$ be the four-edge factor of $C$ on plaquette $i$. On finite harmonic support define
$$
   J_i=C_i^{1/2} f_i C_i^{-1/2},\qquad
   L_i=(J_i-J_i^*)\otimes f_i,\qquad W(t)=\prod_{i=1}^N (1+t L_i).
$$
For all identities first compress $J_i$ on both sides to degree at most $M$ on each of the four edges. Then the $L_i$ are bounded, skew and commute with each other and each other's adjoints. Take $M\to\infty$ at fixed finite volume **before** any size limit. Section 3 justifies every required convergence. We use $J_i$ only as part of a product applied to $V_j$ or in its pairing.

In the inner product $\langle V_k,W(t)V_a\rangle$ each $J_i$ inserts $f_i$ on the first ordinary row of the $a$ branch, since $C_i^{1/2} J_i C_i^{1/2}= C_i f_i$. Its transpose inserts $f_i$ on the first ordinary row of the $k$ branch. The right multiplier reads the common last row. The identities hold jointly by disjoint edge supports. Hence
$$
 \frac{\langle V_k,W(t)V_a\rangle}{Z_n}
     =\mathbb E_n\prod_i \{1+t[f_i(X_a)-f_i(X_{a+1})]f_i(X_0)\},      \tag{3}
$$
where $X_j$ are spatial rows on the ordinary $n$ circle measured from the common row. The convolution closing the two branches can be used in temporal gauge on that one step. All other temporal projections are already included and the insertions are gauge invariant. The final integral uses the original positive Wilson weight. No pointwise sign of $C_i^{1/2}$ is needed.

For $|t|\le1/4$, log Jensen in (3) and $\log(1+u)\ge u-u^2$ at $|u|\le1/2$ give a log lower of $N[t(F_a-F_{a+1})-4t^2]$.

## 3. Cost of the product

The norm admits an exact expansion at every compression,
$$
      \|W(t)V_a\|^2=\sum_{S\subset[1,N]}t^{2|S|}
                                 \|(\prod_{i\in S} L_i)V_a\|^2 .     \tag{4}
$$
This follows by multiplying the adjoint and the product, block by block. We claim that in the limit each squared norm on the right is at most $K^{|S|} Z_{2a+1}$ for an absolute $K\ge1$.

For the inverse block [BL132i (4)–(5)](band132i.md) gives
$$
        A_i=C_i f_i C_i^{-1} f_i C_i\ \le\ K_0 C'_i
            \quad\text{as forms},\qquad  C'_i(x,y)\le K_1 C_i(x,y)  \tag{5}
$$
where the prime doubles the coupling on these four edges and renormalizes. In brief the convolution eigenvalues are $c_j(\beta)=I_{j+1}(\beta)/I_1(\beta)$. A degree-$d$ multiplier shifts each label by at most $d$. Grouping labels in intervals of length $d$ gives at most $3^4$ neighboring block tuples. Within such a pair $\sup_{|u-v|\le2d} c_u(\beta)^2/[c_v(\beta)c_u(2\beta)]$ is absolutely bounded by the neighboring Bessel ratios of BL132i §2. This bounds $C_i^{-1/2} f_i C_i (C'_i)^{-1/2}$ in operator norm on the finite sums and gives the first comparison by closure. The second uses $1-\cos\theta\ge0$ and the bounded ratio of one-edge normalizers from probability Haar.

For clarity about the cutoff, if $E$ denotes the local compression, the two possible left factors acting on $C_i^{1/2}$ become
$$
         E C_i^{1/2} f_i E,\qquad E C_i^{-1/2} f_i C_i E .
$$
They converge strongly to the corresponding uncompressed bounded operators, with uniform bounds by (5). This holds on each finite tensor product. Applying to the Hilbert–Schmidt $D T^a$ gives Hilbert–Schmidt convergence by finite-rank approximation, and likewise for $k$. This justifies (3)–(4).

For one choice of transposes in $\prod_{i\in S}L_i$, the squared norm pairs the tensor product of the following operators in trace against $D T^a f_S^2 T^a D$, where $f_S=\prod_{i\in S} f_i$.

* On each transposed block use $A_i$.
* On each other active block use $f_i C_i f_i$.
* Use the original convolution on every remaining edge.

All factors are positive semidefinite, as is the trace partner. Replace the transposed blocks in tensor order using (5). **After** this replacement use the pointwise kernel bound in (5) and $|f_i|\le1$ on the other blocks. The trace partner has a nonnegative kernel bounded by $D T^{2a}D$ pointwise. The resulting unmarked trace is $Z_{2a+1}$. Summing the $2^{|S|}$ choices by the triangle inequality before squaring proves the claim with $K=4\max(1,K_0K_1)$.

Consequently $\|W(t)V_a\|^2\le (1+Kt^2)^N Z_{2a+1}$. Cauchy in (3) yields
$$
  \tfrac12\log A_n(a)\ \ge\
        N[t(F_a-F_{a+1})-(4+K/2)t^2].
$$
Taking $t=(F_a-F_{a+1})/(8+K)$ is allowed since $|F_l|\le1$. This proves (2).

## 4. The signal cannot leave every fixed spectral band

For the ordinary $n$ circle
$$
 F_0-F_1=\tfrac12\mathbb E_n(f(X_0)-f(X_1))^2\ge v>0,\qquad
  Z_n^{-1}\sum_{i,j}\lambda_i^n(\lambda_i/\lambda_j)|f_{ij}|^2\le K_2  \tag{6}
$$
with absolute constants and strictly positive physical eigenvalues. Indeed condition on all links except one edge of that plaquette at row zero. Its conditional law has tilt at most $6\beta$ and the other mark is fixed. The angular density estimate of BL132i (3) gives variance bounded below uniformly for this $d$, so we may take half that bound for $v$.

For the second inequality use [TM138i §1](thermal138i.md)'s single-plaquette argument, included here to allow any $n$ in (1). The numerator is the trace against $T^{n-1}$ of the form $T f T^{-1} f T$ on invariants. Evaluated at a vector $h$ that form is $\|C^{-1/2}f C D h\|^2$, by substituting $D u$ in the inverse variational formula at $f T h$. All factors preserve invariance and $D$ is invertible at finite volume. Use (5) and then the pointwise comparison in trace against $D T^{n-1} D$ to get $K_2=K_0 K_1$ or any larger constant. No negative power of the vertex projection occurs.

For $r=\lambda_j/\lambda_i<1$ put $w_{ij}=\lambda_i^n|f_{ij}|^2/Z_n$. Then
$$
 F_l-F_{l+1}=\sum_{r<1} w_{ij} r^l(1-r)(1-r^{n-2l-1})
                           \qquad (0\le l\le a).                   \tag{7}
$$
The total $w$ is at most $F_0\le1$. At $l=0$ the contribution with $r<\rho=v/(4K_2)$ is at most $v/4$ by the second bound in (6), increasing $K_2$ to at least one. The part with $r>1-v/4$ costs at most $v/4$. The remaining contribution is at least $v/2$. At $a$ its weight retains at least a factor $\rho^a v/4$ because $n-2a-1\ge1$. Equations (2) and (7) give (1) with $D_*=-\log\rho$ and $b=\gamma(v^2/8)^2$.

The estimate keeps all positive levels. Its exponent is in **lattice** units. At $B\sim C m\log L$ on the mesh-first family its lower bound tends to zero at fixed $L$. It cannot supply a uniform physical rate. [Exact controls](half147i.py) exercise the split, adjoints, product costs and normalized comparison on a finite transfer.
