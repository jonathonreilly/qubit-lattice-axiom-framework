# NF323. Several backup lengths for a winding

2 January 2027 UTC. OpenAI Codex, working argument requiring independent review. Use [MS323](scales323.md) §§1–6 and [ET323](electric323.md) §§2–3 and 6–9 on their common ordinary periodic pure SU(2) Wilson law. In particular this uses the proposed joint derivative cancellation of MS §5. No spectral input from other theories.

## 1. Claim

For each fixed $0<\nu\le1/4$, every even spatial side in the displayed range and each of the seven nontrivial spatial center characters,
$$
     \boxed{\quad \beta^{1.99}\le s\le\beta^{9/4-\nu}
            \quad\Longrightarrow\quad 0<s E_\chi\le\beta^{-\nu+o(1)} .\quad}    \tag{1}
$$
All constants in intermediate estimates can depend on the chosen slack. In particular
$$
 Z_{s/2}\ge8-o(1),\qquad P\le1/8+o(1),\qquad
 \limsup_j\frac{\log b_j}{\log(2j)}\le4/9.                            \tag{2}
$$
Use [ET323 §1](electric323.md) on the full spectrum for these implications as in MS (2), including the cap-four lower of two at every admissible lag for the three PB322 normalizations. The window is polynomial in $\beta$, still far from the desired scale. Neither first-crossing divergence nor an infinite-volume mass bound is an input or an output.

A single short backup in MS §7 limits the improvement because its large derivative must be paid even if the troublesome field occurs only rarely. Here each intermediate backup carries its own cost. The proof permits arbitrary dependence across boxes and across lengths.

## 2. All the intermediate lengths

For $0\le c<1/4$ the MS §1 table can be replaced by
$$
 W=\beta^{1+c},\qquad b_*=(2+c)/3,\qquad a=(1-c)/3,\qquad
 \gamma(c)=(1-4c)/3 .
$$
Use dyadic floors $B,h$ with exponents $b_*,a$. The grid remains $r\sim_2\beta^{.44}$ regardless of $c$. Thus the **observable** on any one strip does not require a choice of width from this table. The different $h,B$ enter only in proving the estimates. For the full blocks $k\lesssim\beta^{(1+2c)/3}$, $k/b\lesssim\beta^{-(1-c)/3}$ with $b=B$, so $A=h^{-1}+k/b+k/\beta\lesssim\beta^{-(1-c)/3}$ in MS (9). For a remainder $k=1$, $b\ge r$ and $A$ satisfies the same bound. The terms in MS (10) have the following upper exponents.

| Price | Exponent |
|---|---|
| $B/\beta,\ Wh^2/\beta^2$ | $-(1-c)/3$ |
| $W/(\beta h),\ WB/\beta^2,\ Wk/(\beta b)$ | $-(1-4c)/3$ |
| $Wk/\beta^2$ | $(-2+5c)/3$ |
| $W(A/\beta)^2$ | $(-5+5c)/3$ |
| $W(k/\beta)^3$ | $-1+3c$ |

All are at most $-\gamma(c)$. The full-block bound on $Wk/(\beta b)$ also covers the remainder since $.44>(1-c)/3$. The comparison of the planar mean $Y$ with the concatenating bare grid product $S$ therefore gives
$$
            \|Y-S\|_2^2\lesssim_*\beta^{-\gamma(c)},\qquad
             S_{\tau'}(Y)\lesssim_*\beta^{-1}\quad\text{on regular rows} .    \tag{3}
$$
Here the strip length is comparable to or below $W$ and is divisible by $r$. For a strip of one or two grid cells just use the planar grid factors. As in MS §7 symmetrize with the reflected reverse prescription and fit the fans inside the strip. Its number of edges per path is $O(\beta^{1+c-.44})=o(\beta)$, so ET (6) still applies for every fixed polylogarithmic inflation $\tau'=\beta^{-1}\log^C\beta$.

Fix $0<\epsilon<\min(.01,\nu/4)$ and let $c_J=1/4-\epsilon$. Choose $c_0=-\theta=-\epsilon/32$, $c_1=\epsilon/8$ and increase to $c_J$ in finitely many steps $\Delta_i=c_i-c_{i-1}\le\epsilon/4$. All choices are fixed before taking $\beta$ large. Take a short base length $L_0\asymp\beta^{1-\theta}$ divisible by $r$, and $L_i=m_i L_{i-1}$ with $m_i$ the dyadic floor of $\beta^{\Delta_i}$. Then $L_i\asymp\beta^{1+c_i}$ with constants allowed to depend on this list. Tag every nested strip by its level $i$. The regular sets, $p$ and $\eta$ are those of MS §1 with this $\theta$. Write $\gamma_i=\gamma(c_i)$ for $i>0$ and $\gamma_0=1/3$, applying the case $c=0$ at level zero. Two inequalities will be used,
$$
 \gamma_{i-1}-\Delta_i\ge\gamma_i,\qquad
 c_J-c_{i-1}-\gamma_i
 = c_J-(1-c_i)/3+\Delta_i \le-4\epsilon/3+\epsilon/4 .                \tag{4}
$$
The first at $i=1$ follows from $\theta\le c_1/3$. The second prices all level-$i$ backups in one top strip.

## 3. The recursion before any attenuation

On a strip $D$ let $Y_D$ be the planar mean of (3). At level zero set $Z_D=N_p(Y_D)$, so $|Z_D|\le1$ everywhere, $1-|Z_D|=O(\beta^{-30})$ on regular rows by MS §7, and
$\|Z_D-S_D\|_2^2\lesssim_*\beta^{-1/3}$.
Here $S_D$ denotes the bare product on this interval, distinct from the derivative functional $S_{\tau'}$. At level $i\ge1$ set
$$
 U_D=\prod_{D'\ \mathrm{child\ of}\ D}Z_{D'},\qquad
 w_D=|Y_D-U_D|^2/4,\qquad
 Z_D=N_n\big(U_D+\chi(w_D)(Y_D-U_D)\big).                            \tag{5}
$$
Use the order along the strip and the polynomial $\chi$ and $n$ of ET (17), increasing the constant to give errors below $\beta^{-30}$ in its two tail bounds and the radial error of $N_n$ for input norm at least $1/2$. No attenuation is applied yet. Induction gives contractions everywhere, with $1-|Z_D|\le\beta^{-25}$ on regular rows, as the product has at most $O(\beta)$ children and the blend has norm at least $1/2$ there. The unit version of every $Z_D$ reverses to its adjoint under reflection, including the straight fallback. The children form equal length slabs, so this follows by reversal of their order as well as the adjoints. All shared tangential variables are integration rows.

For every such strip,
$$
    \|Z_D-S_D\|_2^2\lesssim_*\beta^{-\gamma_i},\qquad
    E w_D\lesssim_*\beta^{-\gamma_i}\quad(i\ge1).                     \tag{6}
$$
Indeed compare the product of the polar child units to $S_D$ by MS (3). Its squared price is at most four times $m_i$ times the child squared error since $S$ concatenates. The regular radial losses and the exceptional probabilities are negligible. By (4) this bounds $\|U_D-S_D\|_2^2$ by $\lesssim_*\beta^{-\gamma_i}$. Use (3) for $Y_D$. Triangle proves the assertion for $w_D$ and the convex blend. On the regular set polar normalization costs at most a factor two in distance to $S_D$, plus negligible error for its polynomial replacement. The complement is negligible by boundedness. This proves (6).

## 4. Paying for all failures on the same field

All derivative estimates in this section are on regular rows. There are only a fixed number of levels. For every fixed polylogarithmic inflation of $\tau$ we have
$$
 S_{\tau'}(Z_D),\ S_{\tau'}(U_D),\ S_{\tau'}(w_D)
          \ \lesssim_*\ \beta^{-1+c_i+\theta}.                       \tag{7}
$$
Use only the defined quantities at level zero. Start with ET (5) on the fixed polynomial, then sum child costs using ET (5) and bounded overlap at each fixed level. The sum is $o(1)$ so the product bound costs a bounded multiple of that sum. This gives the bound for $U_D$, hence $w_D$. For $Z_D$ the outer map in the eight real coordinates has polylogarithmic degree and norm at most one on the product of the two balls. Apply the centered Taylor argument of ET (18). At degree $j$ the square root of the price is bounded by $(C\log^C\beta)^j$ times the $j$th power of the maximal input square root at inflation $j\tau'$. This follows from the vanishing of all empty slots in the centered expansion. The child bounds are uniform up to that further polylogarithmic inflation, with fixed depth. Thus (7) follows. The sum from degree two has squared cost $\lesssim_*\beta^{-2+2(c_i+\theta)}=o(\beta^{-1})$.

In degree one, the coefficient of $U_D$ is negligible for $w_D\le1/128$ by ET (17). Consequently
$$
 S_{\tau'}(Z_D)\ \lesssim_*\
        \beta^{-1}+{\bf1}_{w_D>1/128}
                   \sum_{D'\ {\rm child}} S_{C\tau'}(Z_{D'}).        \tag{8}
$$
Use a fixed overlap factor $C$ or the polylogarithmic range already allowed. For a top strip $T$ write
$$
     H_T=\sum_{i=1}^J \beta^{-1+\Delta_i}
                    \sum_{\substack{D\subseteq T\\{\rm level}\ i}} w_D .
$$
Expanding (8) gives
$$
             S_{\tau'}(Z_T)\le C_\rho\beta^\rho(\beta^{-1}+H_T)
                                     \quad\text{for every }\rho>0 .   \tag{9}
$$
To see the accounting, a node with a large deviation pays for the baseline $\beta^{-1}$ of each of its $m_i$ children. Drop all ancestor indicators on this term and bound its own indicator by $128w_D$. Every nonroot baseline is accounted for once by its parent. The finitely many power slacks in the recursion may be chosen to sum to less than $\rho$. In particular the number of children is paid only at the indicated depth. There is no independence assumption, even under simultaneous failure of every ancestor.

The number of level-$i$ strips in $T$ is at most $C\beta^{c_J-c_i}$. Thus pointwise, then in the **ordinary** law by (6) and (4),
$$
 0\le H_T\lesssim \beta^{-1+c_J+\theta},\qquad
 E H_T\lesssim_*\sum_i\beta^{-1+c_J-c_{i-1}-\gamma_i}
                      \lesssim_*\beta^{-1-13\epsilon/12} .            \tag{10}
$$
Only at the top, form the polynomial
$$
                Z'_T=(1-\beta^{\epsilon/2}H_T)Z_T .
$$
This is a contraction everywhere for large $\beta$. By triangle on the derivative tensors and (7), $S_{\tau'}(H_T)^{1/2}\lesssim_*\beta^{3(-1+c_J+\theta)/2}$. The same bound holds for $H_T Z_T$ by the product assignment with the actual empty costs in ET (5), using twice the inflation for each of the two factors. Thus the added term has squared derivative cost $o(\beta^{-1})$, even after the factor $\beta^\epsilon$. By (9) with $\rho<\epsilon/2$ the squared-norm loss dominates the term $2C_\rho\beta^\rho H_T$. For each fixed inflation,
$$
 |Z'_T|^2+S_{\tau'}(Z'_T)\le1+O_*(\beta^{-1}) \quad\text{on regular rows},
 \qquad E(1-|Z'_T|^2)\lesssim_*\beta^{-1-7\epsilon/12} .             \tag{11}
$$
The last bound uses (10), the uniform regular radial estimate and the negligible exceptional probability. The pointwise domination works with arbitrarily small $\rho$ after fixing $\epsilon$.

## 5. The final count

Use complete top strips on the positive half, then distribute the remaining length greedily from level $J-1$ downwards with the **unattenuated** $Z_D$. Each lower level $i$ uses fewer than $m_{i+1}$ strips, for total regular derivative cost $\lesssim_*\beta^{-1+c_J+\theta}$ by (7). Use the short-strip prescription on any smaller grid remainder and a straight line below $r$. Their derivative costs are $\lesssim_*r/\beta$. Reflect and reverse to obtain the other half. All marks respect the cuts. In particular $w_D$ is invariant under equal endpoint rotations and under the center flips, as its two arguments have the same endpoints and parity.

Use the true empty-term product estimate before taking the real part, as in ET (19)–(20). By (11) the regular expected positive derivative cost is
$$
   \lesssim_*\ (s/L_J)\beta^{-1}+\beta^{-1+c_J+\theta}+r/\beta
                   \lesssim_*\beta^{-\nu+\epsilon} .
$$
Indeed the augmented product is bounded by the exponential of this small price and the mean loss of the empty term is bounded by summing the individual mean losses. No derivative of a regular-set indicator is being taken. The scalar winding has the same upper by contraction. The squared norm of the difference from the unit-half version tends to zero by the same empty-term bound. Apply the joint row cutoff, square averaging and reflected product argument of ET §8. The width of the largest strip is $o(s)$, so the seven trials have squared norms at least $1/256-o(1)$ and Dirichlet costs $\lesssim_*\beta^{-\nu+\epsilon}/s$ uniformly through the Perron limit. Since $\epsilon$ was arbitrary and the spectral infimum does not depend on the choice of trial, this proves (1).

**Where this stops.** At $c=1/4$ the two powers $W B/\beta^2$ and $W^2/(\beta B^2)$ in MS (10) cannot both be made small by the choice of $B$. Their product with the first one repeated is $W^4/\beta^5$. The loss comes from comparing different transverse transport recipes and from differentiation of the long runs. Additional backup lengths alone do not fix it. This is a limitation of the estimate. A topological winding may be invisible to the limiting local algebra. The separate physical PB322 upper, nonzero interacting match and simple limiting vacuum are open.
