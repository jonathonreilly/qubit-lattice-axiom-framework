# BC190. A single bridge bounds the whole signed response on an ordinary torus

25 December 2026 UTC. Working proof. [Selection and previous evidence](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round190.md). The point is to pay for all spatial centers and interior times **once**, even when the changes of variables depend on both pins. This gives a full finite-circle upper without the exponential of the diagonal partition cost of [FT189i (1)](tilt189i.md). A power bound still permits a massless theory.

## 1. Statement

Use the four-dimensional isotropic pure Wilson SU(2) action with probability Haar and exponent $\beta>0$ times the sum of plaquette half traces. Spatial side $s\ge8$ even, volume $V=s^3$, ordinary time circle $2j$, $j\ge8$. Write $T$ for the positive symmetric transfer including spatial half weights, temporal link integration, gauge projection and division by its actual Perron value. Write $K_l=T^l$ also for its kernel and $Z_l=\operatorname{Tr} T^l$. Use the two rows $x,z$ at $0,j$, whose joint density is $p=K_j(x,z)^2/Z_{2j}$, with common marginal $r$. Fix $1\le a$ with $2a\le j-2$. Define
$$
 \begin{split}
 b_a(x,z)&=\log{\sqrt{K_{2a}(x,x)K_{2a}(z,z)}\over K_j(x,z)},\\
 H_a=E_p b_a&=\log Z_{2a}-\tfrac12\log Z_{2j}
       -D(r\Vert r_{2a})-\tfrac12 I_p(x;z),\qquad
 r_{2a}(x)={K_{2a}(x,x)\over Z_{2a}}.                    \tag{1}
 \end{split}
$$
All logs are natural, $D$ is relative entropy and $I$ mutual information. The pointwise price is nonnegative by Cauchy with $T^{j-2a}$ a contraction between the two kernel rows. For the identity, $2 b_a=\log(r_{2a}(x)r_{2a}(z)/p)+2\log Z_{2a}-\log Z_{2j}$. All densities are strictly positive at each finite cutoff.

Use the unit sphere metric and the two half scores $u_{+,e},u_{-,e}$ of [OL188i §2](link188i.md) on a spatial link $e$. For a real covariant field of its row, $|W|\le1$, let
$$
 O=W(X)\cdot(u_{+,e}-u_{-,e}),\qquad C(d)=-E_{2j} O\,\tau_d O .
$$
Suppose $W$ reads at most $m$ links including the active one and is smooth in that one, with first covariant derivative and gradient of its active divergence bounded there by $L_1,L_2$. No regularity is needed in the other inputs. With $A=\beta(1+L_1)+L_2$, an absolute constant gives
$$
 \boxed{\quad 0\le (j-2a-1)V C(j)
     \le V\sum_{t=a+1}^{j-a-1} C(2t)
     \le C_0 m A H_a .\quad}                                      \tag{2}
$$
This includes exact equality and any subcollection of the positive transfer-pair weights on the left. On the same finite torus $C(j)$ is twice the signed mixed log derivative tested against $W$ on its two separate rows. The lag and the actual normalization are essential.

For $a=\lfloor j/4\rfloor$, on the earlier full heat estimate [SH170i §4](heat170i.md), with $p_*=0.2151298712\ldots$ as there,
$$
              C(j)\le {C_1 m A\log(1+\beta)\over
                                j\min(s,j)^{p_*}} .                 \tag{3}
$$
Use $H_a\le\log Z_{2a}$ and the even rectangular bound there. In particular for a fixed smooth local field at fixed coupling and $s\ge j$ this improves the general inverse-time upper to $O(j^{-1-p_*})$ on the original finite circles. The stronger infinite-law power in [SG189i (6)](spatial189i.md) has a different order of limits. Equation (3) is conditional on SH and its inputs. Equation (2) does not use that heat bound.

## 2. Simultaneous changes inside one pinned path

Fix $x,z$. In the open $j$-step bridge from $x$ to $z$ keep every temporal link. At each $a<t<j-a$ choose any order of the spatial links. On each link choose a unit-bounded tangent field $W_{te}$ as above that can read both pins, its **earlier** links in this row and itself. Let $q_{te}$ be any bounded real function of the pins and those earlier links only. Orders and fields may differ with time. Write $O_{te}$ for the corresponding current. Then, writing $E_{xz}$ for the one bridge,
$$
 \boxed{\qquad \sum_{t,e} E_{xz}
   \left|E_{xz}[O_{te}\mid X_{t,<e}]\right|^2
              \le C_0 A b_a(x,z) .\qquad}                         \tag{4}
$$
One may also replace the inner absolute square by the Euclidean squared norm for the whole difference of half scores in a left frame, with $A=\beta$, by using the three constant directions separately. No covariance restriction is needed in (4).

For fixed earlier values run the single-sphere flow of $q_{te}W_{te}$ up to parameter $u$ using the original earlier entries as frozen parameters. Use all these outputs to define $f_t^u$ simultaneously. Invert by reconstructing original entries in increasing order. The density multiplier $J_t^u$ is the product of the single-sphere Jacobians by integrating from the last entry backwards. Thus $h\mapsto\sqrt{J_t^u}\,h\circ f_t^u$ is unitary on full row Haar space. This reasoning works with merely measurable earlier dependence. It does not differentiate those parameters. The maps at $u,-u$ need not be inverses of each other.

In the path integrand use $f_t^u X_t$ in the outgoing step, $f_t^{-u} X_t$ in the incoming one, and include $(J_t^uJ_t^{-u})^{1/2}$ at this row. Use identity maps outside the displayed times. The log derivative at zero is $\sum q_{te} O_{te}$, because the Jacobian derivatives cancel. For all $|u|\le1$ the absolute second derivative is bounded pointwise by
$$
                        C A\sum q_{te}^2 .
$$
Indeed the speeds are bounded by $|q_{te}|$, ambient accelerations by $(1+L_1)q_{te}^2$, and the plaquettes have uniformly bounded first and second derivatives and bounded incidence. Each log Jacobian contributes at most $L_2 q_{te}^2$ by the divergence formula. All coefficients are evaluated with the original earlier inputs. No derivative is taken along another time row or link. The same argument in a left-invariant unit direction has zero Jacobian cost and geodesic acceleration in ambient coordinates.

After temporal integration the modified steps are copies of $T$ with unitaries at their ends as in [FT189i §2](tilt189i.md). For fixed pins each is an operator of norm at most one, even though the chosen maps need not preserve the physical subspace. The two outside pieces are unmodified $T^a$. Hence the modified integral is at most $\sqrt{K_{2a}(x,x)K_{2a}(z,z)}$. Taylor at one, division by $K_j(x,z)$, and log Jensen give
$$
             E_{xz}\sum (q_{te}O_{te}-C A q_{te}^2)
                             \le b_a(x,z).                        \tag{5}
$$
Choose each $q_{te}$ as its corresponding conditional mean divided by $2CA$, using boundedness of the scores and measurable versions. This proves (4). The cost is paid once for all centers, with the actual conditional squared speeds. Applying the argument separately at every center would lose this fact.

## 3. Transfer back to the two physical arms

The two arms are conditionally independent copies when both are read from $x$ to $z$. Oddness under reversal and translation invariance therefore give, for each spatial translate of the original mark,
$$
 E_p(E_{xz}O_{te})^2=-E_{2j} O_{te} O_{2j-t,e}=C(2t).
$$
Here the mark itself uses only its own row and its two incident steps. Averaging over independently randomized orders in (4) does not alter this equality. In a uniform order the active link is last among its at most $m$ inputs with probability at least $1/m$. Use the mark on that event and zero otherwise. Apply conditional Jensen from the prefix to the empty list. Sum over all $V$ translates in that orientation. This proves the right side of (2).

For the left inequality integrate the odd mark across two steps to give a real skew operator $J$. With the same normalization per step, the spectral expression for $C(d)$ is
$$
       {1\over Z_{2j}}\sum_{i,k}
         \lambda_i^{d-2}\lambda_k^{2j-d-2}|J_{ik}|^2
       \qquad(2\le d\le2j-2).
$$
Exponents zero use the identity. Pair the two orders and use arithmetic-geometric mean. The minimum is at $d=j$. This also explains why dropping exact equality in [EQ189i](equal189i.md) is unnecessary. The mixed derivative identity follows by differentiating the two ends of one arm, as in OL (3).

## 4. Information, replication and limits

* The average in (1) removes common information. Adjoining an independent static label of $M$ values adds $\log M$ to each log heat and to $I_p$, leaving $H_a$ unchanged (evaluate on the joint support). The label adds $M-1$ invariant directions for a formerly simple top. Thus the removal is useful for motion but forbids a vacuum inference. A two-state positive stochastic transfer with second eigenvalue $e^{-\varepsilon}$ has $H_a\to0$ for fixed $a,j$ as $\varepsilon\downarrow0$ by continuity of finite entropy. Yet its centered correlation ratio after any wait across a fixed increment tends to one. An absolute small value at one wait does not suffice.
* On $k$ independent copies $b_a$ and $H_a$ add. Conditional on just one pin pair, $k$ independent bridges still pay $k b_a$ in (5). The many insertions in (4) use one path. For an unbiased estimate of $(E_{xz}O)^2$ multiply two conditionally independent reads. Reusing one realization adds its conditional variance. With $|O|\le2\beta$, $N$ independent pin pairs and fresh arms give variance at most $16\beta^4/N$ for the mean of the products. At nonzero mean $c$, $N\ge16\beta^4/(\epsilon^2\eta c^2)$ suffices by Chebyshev for relative error $\epsilon$ with failure probability $\eta$, assuming exact draws. This is no efficient sampling claim.
* For independent free oscillators on nonzero spatial modes $2\pi k/s$, the log heat density in three dimensions at $1\ll j\ll s$ is of order $j^{-3}$. The shell $|k|\asymp s/j$ gives the lower. For the upper expand $-\log(1-e^{-x})$ in positive powers and bound $\sum_{k\ne0}e^{-u|k|}\le C u^{-3}$ by shells. Thus even the stronger $j^{-4}$ current scale is consistent with this heat comparison, as in the massless example of [PI189i §4](pair189i.md). At a physical period $C_*\log L$ these modes violate [GA30.5](activation30.md#limits-and-discrimination). In contrast a fixed physical mass $M>0$ on independent two-level sites at unit density gives $\log Z\le L^3e^{-M C_*\log L}$, passing GA30.5 for $M C_*>2$. Neither comparison is a Wilson construction.
* Next estimate the remaining **normalized** cost after the subtraction in (1), or reduce the expense of using $\|T\|=1$ on the middle. For fixed coupling then late time, a positive exponential in $H_a/V$ with a common physical rate would suffice in (2) for the OL positive-band inference on those local laws. A continuum conclusion still requires a common physical lower rate through refinement, control of the entire matched system and the zero sector. A massless control must fail the proposed exponential. Neither taking a power of the one-bridge bound nor optimizing separate placements gives it.

[Finite checks](checks190/bridge.py) test the conditional sign, cost identity, static subtraction and a failure of cyclic input dependence. Independent review is open.
