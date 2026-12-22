# CL172i. A polynomial cost in the logarithm for growing histories

22 December 2026 UTC. OpenAI Codex. Working proof, independent verification open. Use the ordinary Wilson action and notation of [LY172i](layers172i.md), with $\beta\ge1$. No blocking or spectral hypothesis in this estimate. We need a quantitative inverse estimate near power one. Applying the factorial majorant separately at each boundary link in LY (7) would have a very large cost as that power tends to one.

## 1. The bound and a version for a marked path

Let $h\ge1$ be an integer. Observe the first $h$ transported rows in a cube of radius $h$ (an arbitrary translate). If $a\ge C h$ and $s\ge C h^2$, then
$$
                   \boxed{ B_h\le e^{C\beta h^{12}} J^{1/2}. }      \tag{1}
$$
All absolute constants may be enlarged. The same estimate holds with the vertical links of the observed columns included.

The following version also holds. On a bridge from a starting row $y$ to a terminal row $x$ compare the law with a tilt by a factor $F$ between $1/2$ and $3/2$, normalized given the pins. The factor uses only the last $h$ steps, including the terminal row, and no data from the start. Use the ordinary opposite-pin distribution of $x,y$ and bridge length $j\ge C h$. In (1) replace $B_h$ by the mean square density difference with and without the tilt and use in place of $J$
$$
          J_F=\max_e E|\nabla_{y_e}\log E[F\mid x,y]|^2 .            \tag{2}
$$
The maximum is over starting spatial links. Reversing the names of the endpoints here is intentional. No derivatives of $F$ are needed.

## 2. Exterior edges

Use $0<\epsilon\le1/2$, $r=1-\epsilon$. Let $S$ be the internal links of a cube, $m=|S|$. In LY (5) each spatial factor in $L$ touching $V_f$ has a **distinct opposite edge** outside the cube, parallel to $f$. Denote the collection of those exterior variables by $E_0$. Indeed the opposite edge lies on the layer one step outside one of the coordinate intervals, and its inward translate is forced. Even at corners there is only one coordinate outside the intervals. Take at least four unused layers in each direction. No other such face contains that same exterior link, since the other two exterior links on such a face cross from inside to outside. There are at most $4m$ of these faces. The outgoing temporal factors each use their own next link $w_f$ at level $l+1$.

Retain all links needed for the remaining faces meeting $E_0$, in addition to the variables in LY (5). They lie within a fixed additional spatial collar and through time $l+1$. In temporal gauge their incoming links are at $l-1$ (at the starting row for $l=1$). Call the additional face weight $A$, including each of these remaining faces once. It contains neither $t$ nor $V$. Here $t$ denotes the list of preceding links on $S$ in LY. In the case $l=1$ use the normalized deleted law there. The signed difference of the two extended densities factors as
$$
                 W K(t,V)e^{U(V)} L A\,b
$$
with $W K(t,V)$ omitted for that deleted law. The signed factor $b$ does not involve $E_0,t,V$. It may involve $w=(w_f)$, $H$ and every other retained variable. Marginalizing produces LY's $h_a-h_j=\int L A b$ where the integration is over the exterior variables including $w,E_0$ with $H,V$ fixed. There are $O(m)$ removed faces. Therefore
$$
                    E\|b\|_2^2\le e^{C\beta m} B_{l+1}              \tag{3}
$$
on a cube enlarged by an absolute constant. This follows by division and integration as in LY (6). At $l=1$ the Lipschitz bound for normalized deletion on the required two layers costs at most $e^{C\beta m}$ by the face count. For the marked comparison the same factorization holds as long as the last $h$ steps are separated from these layers. In particular no change of gauge in these layers modifies $F$, since one can absorb the last rotation on a link before its support.

## 3. A quantitative inverse

With $K$ the LY integral operator on $S$, we claim
$$
              \|K^{-r}\textstyle\int L A b\|_2
                      \le \exp(C\beta m\epsilon^{-4})\|b\|_2 .      \tag{4}
$$
Fix all variables other than $V,w,E_0$ first. Each of the $L$ factors is $e^{\beta V_f\cdot u}$, where $u=w_f$ or an orthogonal image of one variable in $E_0$. The latter maps are fixed when the other exterior links are fixed. Write $A=\exp S_0$. The exponent has absolute value at most $C\beta m$ and total polynomial degree at most four in $E_0$. Thus the term $b S_0^p/p!$ has second norm at most $(C\beta m)^p\|b\|_2/p!$ and total harmonic degree at most $4p$ in $E_0$. Its dependence on $w$ can be arbitrary.

Decompose this term by the degrees $k_f$ in $w_f$ and $d_i$ on the distinct exterior edges. Put $D_f=\sum_{i\to f}d_i$, $D=\sum_f D_f\le4p$. On one such block integration against $L$ first multiplies the norms by the product of the one-link multipliers $\lambda_{k_f},\lambda_{d_i}$ of [AQ172i §4](angular172i.md). The resulting function is read at the same $V_f$ in all the slots for $f$, up to the fixed orthogonal maps. This restriction costs at most $\prod_i(d_i+1)$ in second norm. Indeed evaluate the exterior slots at the indicated points by Cauchy in their degree bases, leaving the $w$ slots as variables of integration. On each exterior slot the squared evaluation norm is $(d_i+1)^2$ by sphere symmetry. The output degrees are at most $k_f+D_f$ on $f$.

For clarity put $T=\beta/2$, $a_j=T^j/(j+1)!$. The series gives $a_j\le\lambda_j\le e^\beta a_j$ since $\sum T^{2v}/(v!)^2\le e^{2T}$. Also $a_j/a_i\le e^T$ for $i\le j$. Hence the cost of the inverse on each output is at most $e^\beta a_{k_f+D_f}^{-r}$. For one $f$, suppress the subscript and write $D'=D_f$. The remaining multiplier ratio is bounded using
$$
 \frac{a_k\prod_{i\to f} a_{d_i}}{a_{k+D'}}
       \le 4^{D'} {k+D'+1\choose D'},\qquad
 {k+D'+1\choose D'}\le e^{\epsilon(k+1)}(C/\epsilon)^{D'} .
$$
The first inequality is the multinomial bound for at most four slots. For the second use the term of order $D'$ in $(1+\epsilon)^{k+D'+1}$. The spare power satisfies
$$
             a_{k+D'}^\epsilon\le e^{C\beta}e^{-2\epsilon k}
$$
by bounding $e^{2j}a_j\le\exp(e^2T)$. Thus including the evaluation norm the price across the block is at most
$$
                 e^{C\beta m}e^{-\epsilon\sum_f k_f}
                              (C/\epsilon)^{4p}.
$$
Sum over the $k_f$ at cost $(C/\epsilon)^m$ and over at most $2^{4p+4m}$ possible exterior degree lists. Use the norm of the full Taylor term as an upper bound for each projection. Summation in $p$ gives (4), including absolute convergence after taking the inverse. Cauchy on the remaining exterior variables and integration in $H$ preserve it. The use of the exterior Taylor degree **before** summing the inverse costs is essential. There is no corresponding degree bound in $w$.

## 4. Iteration

Combining (3)–(4) with the other half of LY (7) and its pairing gives
$$
 B_l(S)\le \exp(C\beta m\epsilon^{-4})
         B_{l-1}(S')^{r/(1+r)} B_{l+1}(S')^{1/(1+r)} ,              \tag{5}
$$
where $S'$ is enlarged by a fixed number of layers. At $l=1$ take $B_0=J$ or $J_F$. Indeed the gradient of the log ratio of the two initial integrals is the force difference on the selected links or the gradient in (2). The density comparison and Poincaré in LY cost at most $e^{C\beta m}$, absorbing the number of links. The same bound applies to restoring the normalized densities. At $l\ge2$ only the factors meeting $t,V,E_0$ are divided out or restored. No comparison of a full remote row to Haar occurs.

Use the walk of LY §3 with boundary $M=4h$, time horizon $u=100M^2$ and $\epsilon=1/(1000M)$. The chance from $h$ of reaching zero first by $u$ exceeds $1/2$. For the fair walk the eventual chance is $3/4$ and the mean time to absorption is $h(M-h)$ by the quadratic recurrence. Truncation loses at most $1/100$ by Markov. The total variation change on $u$ independent increments is at most $\tfrac12[(1+\epsilon^2)^u-1]^{1/2}<1/100$ by the likelihood second moment, since twice the bias has magnitude at most $\epsilon$. Absorption is a function of these increments.

In $u$ iterations every spatial radius is $O(h^2)$, so $m\le C h^6$. Each iteration adds at most $C\beta h^{10}$ to the logarithmic price by (5) and the weights sum to one. The crude boundary and terminal estimates $\exp(C\beta h^7)$ follow by counting all faces meeting the record through depth $M$. Taking the sizes in §1 large enough makes all uses interior. Thus the total logarithmic price is at most $C\beta h^{12}$. Both possible starting costs are bounded by $C\beta^2$ by the bounded temporal force. Lowering the exponent to $1/2$ proves (1), also when the starting cost vanishes by direct iteration. The same argument gives any fixed power below one with altered constants.

The estimate is for finite histories. Its polynomial logarithmic cost does not imply contraction as the remote label recedes.
