# CF242. A price for adding forward and backward Wilson gauge velocities before squaring

28 December 2026 UTC. Use the stationary open Wilson SU(2) path and notation of [GI242 §§1–4,6](inverse242.md), with $\beta\asymp\log m$, $N=1+\lfloor m/\sqrt\beta\rfloor$, $0<E\le1/m$. In particular both ends are free with the actual Perron factors, $s\in 2\mathbb N$, $s\ge8$, and $f$ is a centered invariant eigenunit. Fix either spatial vertex parity. We treat the **entire** fluctuation $(I-P_*)R$, including the antisymmetric part. No assumption on the size of $q$ is needed.

Add two velocity fields on the rotations at this parity. The first may read the entire past up to the current row, the second the entire future from it. Require the one-step moment identities in §1, permitting arbitrary splits across the two directions at each bond. Then even after adding the fields before squaring and subtracting arbitrary single-row fields $B_j(X_j)$ for free,
$$
 \frac6V\sum_{j=0}^N\frac{E\sum_{\rm stars}
       |D_j^F+D_j^B-B_j(X_j)|^2}{W_j}
                     \ge c q/C_r .                                 \tag{1}
$$
The factor six is the link metric of a star. Thus the order $1/\beta^2$ price at $\beta q/C_r\asymp1$ is impossible for this class of constructions. This is a lower on a proposed **upper-bound method**. The full inverse allows general path fields including changes in physical links.

## 1. First moments required of an increment construction

Write $x,y$ for consecutive representative rows, $g_i,g_{i+1}$ for their star spins. Retain $Q,O=\operatorname{Ad}Q$, $h=\bar g_i g_{i+1} Q=(s_0,u)$, $t=\beta\kappa$, and $h\sim\nu_t$ as in GI242. The spins are Haar at a free end. Conditional on representatives the increments are independent across bonds and stars and independent of the initial spins, or of the final spins. Set
$$
 L_h=s_0 I-[u]_\times,\qquad T_h=s_0 I+[u]_\times,\qquad
 z=E_{\nu_t}s_0 ,
$$
where $[u]_\times d=u\times d$. Both matrices are contractions since $s_0^2+|u|^2=1$. A body velocity $g_j D_j$ at each spin gives the following derivative of the imaginary increment,
$$
                   T_h O^t D_{i+1}-L_h D_i .
$$
This follows by differentiating the two quaternion factors, with the representatives fixed.

For each bond let $M_i^F,M_i^B$ be arbitrary vector functions of the **two representative rows** per star, with sum
$$
 M_i^F+M_i^B=\beta E_{\nu_t}[u_1^2]
                 (a_i^+ b^++a_i^- b^-).                            \tag{2}
$$
All fields have finite second moments. Require
$$
 \begin{split}
 E[T_h O^t D_{i+1}^F\mid X_0,\ldots,X_i,y]
                          &= z D_i^F+M_i^F,\\
 E[L_h D_i^B\mid X_{i+1},\ldots,X_N,x]
                          &= z O^t D_{i+1}^B-M_i^B .
 \end{split}                                                       \tag{3}
$$
Indeed, suppose at each forward step one propagates derivatives of the conditional transition and integrates an assigned centered increment source by parts, and similarly in reverse. Test the two step identities on $u$ itself, always with the forward orientation of $h$. The conditional expectations of $L_h,T_h$ are $z I$ in both directions. The moment of an assigned source is its integral against $u$ over the increments of that bond. If each assignment depends only on this pair of representatives and its increments, and the assignments sum to the GI242 §2 centered bond term, the two moments sum to (2) by angular symmetry. Dependence among stars in an assignment is allowed. In particular the fields in GI242 satisfy (3) including for splits at each pair. This requirement does not follow just from an integration by parts against the whole path.

It suffices to prove (1) for fields equivariant under common spatial gauge transformations on all rows. Average the pulled-back fields, row subtractions and moment assignments over this compact group. The summed cost cannot increase by Jensen. The equations are preserved since each star's body coordinates and its increments transform by conjugation by the gauge at its first neighbor, and the representatives and conditioning data transform bijectively as in GI242 §6. In particular the subgroup acting simultaneously on the star centers leaves the body coordinates fixed and acts transitively on the initial spins. The resulting conditional means $U_j^F=E[D_j^F\mid X_j]$, $U_j^B=E[D_j^B\mid X_j]$ depend only on the representative row. They lift by conjugation by the row spin to adjoint fields at the center, as required in GI242 (8).

## 2. Keep the first moment before estimating the spread

Let $S_j^F=E\sum_{\rm stars}|D_j^F-U_j^F|^2$, and define $S_j^B$ similarly. The two centered parts are orthogonal by conditional independence of past and future given $X_j$. Thus the numerator at $j$ in (1) before the factor six is at least $S_j^F+S_j^B$, even for the best possible row subtraction.

Inside each conditional average in (3) subtract the respective $U$ from the velocity on the left. The contraction and Jensen give
$$
 \begin{split}
 S_{i+1}^F&\ge(1-K/\beta)S_i^F+I_i^F,\\
 S_i^B&\ge(1-K/\beta)S_{i+1}^B+I_i^B,\\
 I_i^F&=\|z(U_i^F-O^t U_{i+1}^F)+M_i^F\|^2,\\
 I_i^B&=\|z(O^t U_{i+1}^B-U_i^B)-M_i^B\|^2 .
 \end{split}                                                       \tag{4}
$$
Norms sum over stars and integrate over the actual representative pair. Indeed the centered incoming parts have zero cross term with functions of the pair by the Markov property. Their multipliers are $z^2$. On $\kappa\ge1/100$, $1-z\le K/\beta$ by the scalar integral in GI242 §3. The event $\kappa<1/100$ has probability at most $K e^{-c\beta}$ also given either raw row, by the two rotations on the other row in GI242 §2. This gives the uniform coefficient in (4).

Subtract the two vectors whose squared norms are $I_i^F,I_i^B$. Put $U_j=U_j^F+U_j^B$. On $A=\{\kappa\ge1/200\}$ the difference is exactly
$$
 z\left(U_i-O^tU_{i+1}+
               (a_i^+b^++a_i^-b^-)/\kappa\right).                  \tag{5}
$$
Indeed $t E_{\nu_t}u_1^2=z$ by integrating the infinitesimal rotation between $s_0$ and $u_1$ against the tilted Haar law. Crucially the multiplier on both row fields is the same. No bound on the sizes of the separate assignments was used.

For clarity the variant of GI242 (8) needed here is
$$
       \|1_A(U-O^t G+a b^+/\kappa)\|^2\ge c a^2 q/\beta           \tag{6}
$$
for arbitrary adjoint row fields at the two ends of a bond and a real constant $a$. To verify it, call the vector in parentheses $Y$. Use the smooth cutoff $\chi$ of GI242 §6, zero below $1/200$ and one above $1/100$. On $\kappa\ge1/100$ the two imaginary neighbor variations $d$ per link from that proof have zero derivative on $\kappa$. The derivative of $\chi Y$ projected off $d$ is
$$
 -\left[\frac{a(A_l+B_l)}{\kappa}+
           \frac{2G_0-a b^+/\kappa}{\kappa}\right]\times d .
$$
Here $A_l,B_l,G_0$ denote the quantities in the aligned frame of GI242. Summing the two directions bounds the squared length of the bracket from below in the derivative norm. Summation over $l$ cancels the mixed term by $\sum_l(A_l+B_l)=0$. The first square integrates to at least $c a^2q$ by the positivity and two-rotation argument of GI242 (6). A small fixed fraction of the second supplies $c'\|G\|^2$ at a cost absorbed in the first, since $\|b^+\|^2\le K q$ and the weak event is exponentially small even given the second row. The reverse bound on the derivative norm squared by the same Haar integration by parts is
$$
 K\sqrt{\beta \|1_A Y\|^2(a^2 q+\|U\|^2+\|G\|^2)} .
$$
Only fixed smooth twists and coefficients on the cutoff support are differentiated. Finally $\|U\|^2\le K(\|1_A Y\|^2+a^2 q+\|G\|^2)$ by the conditional weak-event estimate given the first row. Combining proves (6).

For $N/3\le i\le2N/3$, $a_i^+\asymp EN^2$ and $|a_i^-|\le K EN$ by GI242 §1. The minus contribution in (5) restricted to $A$ costs at most $K|a_i^-|\sqrt q$ in norm. Since $z\ge1/2$ there eventually and $\sqrt\beta/N\to0$, (6) and the triangle inequality yield
$$
                   I_i^F+I_i^B\ge c E^2 N^4 q/\beta .              \tag{7}
$$
Every such term in (4) contributes to at least $\lfloor\beta\rfloor$ subsequent rows in its propagation direction with a multiplier bounded below by a positive constant. Sum (4) after iteration, using $W_j\le N^2$. The result before dividing by $V$ is at least $c E^2 N^3 q$. Now $V\asymp EN^3$ and $C_r\asymp1/E$, proving (1).

## 3. Scope and next step

The argument uses a common set of representatives and one fixed parity. The full spatial gauge average includes averaging the initial spins at fixed increments. This equals averaging the terminal spins in reverse since the change between them at fixed increments is a Haar translation. Conditional independence in §2 is used at the full raw row. A velocity allowed to read both directions simultaneously need not have the required conditional variance sum.

Independent replicas have the product of the true Perron divisors. For a sum of separate constructions on independent copies, sum the argument over copies with their own squared gradient weights. Repeating the same pair gives no independent moment. The Gaussian quadratic comparison in GI242 §5 already defeats the profile-only bound. The flat linear oscillator has zero residual for either a positive physical energy or one tending to zero. Neither has the gauge constraint responsible for (6). On the full Wilson transfer an arbitrarily small positive energy is allowed in (1). There is no lower on a physical energy here.

**Decision.** Retire pricing the two propagations together as a remedy within (2)–(3), even with different pulse choices and arbitrary single-row corrections. Try a path-dependent allocation whose conditional source moments depend on the earlier or later increments, or change the representatives as well. In the former case, if the pair-averaged identities are kept, the mixed terms between incoming velocities and conditional first moments in (4) must remove order $q(a_i^+)^2/\beta$ per bulk bond on average. Keep the parity-invariant remainder in the same inverse. No upper on that inverse, proof of the physical loss, simple unselected vacuum, total interacting match or general result yet.

This extends the same rotation method and source comparison as GI242, including Caputo, Ott and Shapira §2.1. In the simultaneous comparison of [RA242 §5](rare242.md) the useful move is to use two evaluations of the same data before charging an off-diagonal term. Here (2) is shared before the split and (5) is evaluated before paying individual costs. [Finite diagnostics](causal242.py) test the quaternion derivative, sign, arbitrary split and propagation. Same-family argument awaiting independent review.
