# FS181i. A finite-torus obstruction through every power below 10/19

23 December 2026 UTC. OpenAI Codex. Working argument using [CW181i](walk181i.md), [FT175i](finite175i.md) and their named inputs. The powers in this note extend the finite-size range in FT, independently of [BP176i](bands176i.md)'s longer characteristic comparison. They do not extend the matching or field identification claims.

## 1. Result and scale

Use the ordinary four-dimensional isotropic Wilson SU(2) integral with probability Haar and half trace. At sufficiently large $\beta$, for any fixed $1/2<\xi<10/19$ and fixed $C_*>0$, let
$$
   \sqrt\beta\le J\le C_* \beta^\xi\quad\text{be dyadic},
   \qquad s,n\text{ even},\quad s,n\ge64J .
$$
Then [PE173i (1)](edge173i.md), [DM173i (1)](mixture173i.md) and [NL173i (1)](noise173i.md) hold with their respective integer and pin conditions throughout this range. In particular in Perron units at **every** such period,
$$
 \boxed{\qquad
 \frac{G_{n-2}+G_{n+2}-2G_n}{s^3}\ge c J^{-5} e^{-Cn/J}.
 \qquad}                                                             \tag{1}
$$
At $n=2B$ with $B$ even the clean force and either of the two integrals in NL satisfy
$$
 \boxed{\quad j(0)\ge c\beta J^{-4}e^{-CB/J},\qquad
  \min\left(4\int_0^T j,\ \int_0^T d_{\rm FR}\right)
           \ge c J^{-3}\min(1,\beta T/J)e^{-CB/J}. \quad}              \tag{2}
$$
Constants can depend on $\xi,C_*$. Thus the rate ceiling of FT (1) holds with $C_\xi\beta^{-\xi}$, including for the endpoint and integrated force tests, and the subcubic ratio there. Take the dyadic floor of $\beta^\xi$ and apply [RE175i §3](reach175i.md) at each fixed coupling. This excludes a positive scaled rate when the inverse spacing is $O(\beta^t)$ for any $t<10/19$, by choosing a strictly larger $\xi$. There is no claim at $10/19$ or for an arbitrary slower running of the coupling.

Use CW's $\epsilon,A,K,L,H,M$ with $A=9.5$ and write $\lambda=19(\xi-1/2)<1/2$, so $J\le C K^{A+\lambda}$. Use precisely the velocity prescription [SW175i §1](split175i.md), the cap and two half intervals of [FH173i §1](four173i.md), and the unchanged start. In the notation of SW, for $1/\epsilon\le r\le J$, $d_r=1/(\epsilon r)$, $\theta=\epsilon/J$, $\ell=\log(2K)$, we prove
$$
 \frac{\|-T/\theta^2-\mathcal E\|_2}{J^3 r}
        \le C\left(K^{-1}\ell^2+d_r K^{-1/2}\sqrt\ell\right)
        =o(d_r^2).                                                     \tag{3}
$$
Here $T$ in (3) denotes the **second log derivative**, including the determinant, and $\mathcal E$ the one-sided squared mask difference with the half spatial weight at zero. Use the frozen motion below $1/\epsilon$. We verify the changes of estimates, in particular those that would fail under the old absolute coefficient sums.

## 2. The common column and the curl

Use the coarse frame bound of FT §2, from FH (4) over distances up to a fixed multiple of $J$, and [CW (2)](walk181i.md) through $C K^2$. The dyadic halving recurrence of FT (3) gives
$$
 M_{\rm fr}(l)\le C\epsilon(\sqrt l+l K^{-1/2}\sqrt\ell)
                  \quad(1\le l\le K^2).
$$
In particular $c^0=d_L u/\epsilon$ of [JM173i §3](adapt173i.md) has bounded fourth norm, where $d_L$ denotes the covariant difference. Work in a block of side $H$ with margins in CW's fixed coordinate frame. The fourth-norm cost of changing any original column to the one unit column $u_*$ transported to the block base is at most
$$
 \eta=C(\epsilon J^{3/4}\sqrt{\log(2J)}+\epsilon H^2)
                   \le C K^{-2-\delta}
$$
for some fixed $\delta>0$, since $-A/4+3\lambda/4<-2$. This uses the original large-scale comparison in [XR174i §2](range174i.md), also on the self-contained short slabs with their fixed fractions. The column error is bounded pointwise. Choose a fixed $\rho<1$ close enough to one that $(2+\delta)\rho>2$. A column error against a scaled face therefore costs at most $C\eta^\rho$ in fourth norm, by interpolation to $4/\rho$ and the fixed $4/(1-\rho)$ face moment. All cap errors in fixed moments at zero are smaller than any fixed inverse power by FH §2.

Instead of using an eighth norm of $c^0$ in the path error, use
$$
             \|c^0\|_{40/9}\le C\epsilon^{-1/10}
$$
by interpolation with $2/\epsilon$. Each transported walk path of at most $C L$ steps inside the block differs from the common coordinate comparison by $O_{40}(\epsilon H^2)$, by sorting all its steps. Thus in the second identity of JM §3 replacing each path on $c^0$ by the common-frame shifts costs in total
$$
              C L\epsilon^{9/10} H^2=O(K^{-2.47}).
$$
Here one expands the walk as a probability at each step count, with boundedly many endpoint shifts. After that substitution the ordinary identity gives $Q_3^L c^0+G_{3,L}d_\perp^* d_\perp c^0$. In the elementary curl compare again on one face as in JM. The discrepancy from $-2V B$ has fourth norm at most $C(\epsilon^{9/10} H^2+\epsilon+\eta^\rho)$, with $V y=u_*\times y$, $B$ the transverse face list. Crucially $G_{3,L}d_\perp^*$ now has absolute coefficient sum $O(\sqrt L)=O(K)$ on the **ordinary** lists, by the walk difference bound. Charging $L$ against the column discrepancy would fail. This proves
$$
    d_L u^L/\epsilon=-2V a_L+R+O_4(K^{-1}),\qquad R=Q_3^L c^0 .        \tag{4}
$$
For $L/3\le l\le L$ the fourth norm of $Q_3^l c^0$ is at most $C K^{-1/2}\sqrt\ell$. Indeed telescope each line on intervals of length $K$. The prefix norm costs $C(\sqrt{K\ell}+K\epsilon^{9/10}H^2)$ by the frame comparison at lengths up to $K$ and the preceding path bound. Total endpoint and variation weight is $O(K^{-1})$ by the argument following JM (6). There is room for the whole walk in the expanded block.

## 3. The signed sum

Use the three quadratic lines and on-site reverse trace of JM (7) **before** free expectation, as in SW §§3–4. The following details keep the errors within (3).

1. For the transverse velocity divided by $\epsilon$, and each required unit translate, compare to $h V U_K$ with that same column. This costs at most $C K(\eta^\rho+K/r+\epsilon H^2)$ in fourth norm, comparing transports, masks and columns against individual scaled faces. Consequently both original and substituted factors have fourth norm $O(\sqrt\ell)$ by CW (3). In every product substitute one factor at a time using these fourth norms for the other. This also applies to the gradient error of (4) and the signed terms against a raw face. For the parallel mask difference retain the term along $u_*$, of size $O(d_r)$ with error $O_4(d_r(\eta+\epsilon L))$. Its cross terms with the main transverse factors vanish by orthogonality. For a column multiplying two already bounded factors in the signed terms, one of them a raw face, pair the column discrepancy first with that face as in §2. The scalar holonomy error on the gradient square uses FT §4's split at chord $\epsilon^{1/2}$ and bounded fourth gradient norm in the bulk. Strips with the crude gradient and uncorrected velocity cost $C K^6/r$ as in SW §4.
2. For $R$ keep the square and mask costs $C(K^{-1}\ell+d_r K^{-1/2}\sqrt\ell)$. For the other products in SW (5) move half the walk onto the other list with the block indicator. Use **mean displacement** for the cuts. For a given shift $y$, the sum over all blocks of affected site counts is at most $C J^3 r\, |y|(1/H+1/r)$, by counting crossed coordinate planes, including the outer strips and partial blocks. The mask change within a block costs $C |y|/r$. The walk has mean absolute displacement at most $C\sqrt L$ by the second moment. Both lists are defined with margins on the enlarged block. In its collar even the crude fourth norms $C,C\sqrt\ell$ for the half walk on $c^0$ and the other list suffice. Thus the commutation cost after division is $C K(1/H+1/r)\sqrt\ell$. The maximal displacement $L$ would lose the estimate. Now use (4)'s half-walk bound and SW (3) from CW §3 on the two remaining factors.
3. In the local Jacobian trace the leading derivative on a face uses oriented linear incidence, as in JM §4. First fix the output row. Its common rotation acts on the entire stencil. With the masks and rotations retained, each deterministic scalar incidence row of $U_K$ has Euclidean norm at most $C\sqrt\ell$ by CW §3, including when each contributing face has its own orthogonal matrix. Only a bounded number of faces meet one input. In comparing a row and its reverse, measure all columns in the same block frame, also for reverse rows a distance $O(K)$ away. The errors of masks, column replacements and local path and incidence changes are bounded in fourth norm entrywise by the unsigned incidence weights times $C(K/r+\eta+\epsilon H^2)$, using fixed face moments. Reverse weights obey the same squared sum by translation of the stencil. Cauchy on offsets and Hölder in probability therefore cost at most $C\ell(K/r+\eta+\epsilon H^2)$ in second norm per base. Near a change of prescription charge the whole affected layer as above. This argument uses the coefficients of the **composed scalar** $U_K$ transported once per input, as allowed in JM (4). It does not square the sum of absolute coefficients.
4. Put $R_0=\sqrt{J\log(2J)}\le C K^{5.01}$. The nonlocal derivative remainders of XR §3 cost $C\epsilon K^3 R_0$ for the mixed trace and $C\epsilon K^2(K+R_0)$ in fourth norm per transverse derivative row. Pair the second bound with $C K$ from the absolute local row sum or with itself, by Hilbert–Schmidt Cauchy on the full matrix. These costs are $O(K^{-1})$, as is the on-site commutator bound $C\epsilon K^4$. The extra $L$ steps in the parallel field are absorbed by $R_0$ and add no active parallel derivative.

Finally for the common-column quadratic tensor entries, remove the column before using CW (3). The block variance divided by the squared block volume is $O(K^{-2}\ell+K^4 H^{-4})$ by the two cross pairings of SW §4. The coordinate frame in CW includes all shifted inputs of that estimate. Reinsert the bounded column after centering. For the common free mean use SW §4's $O(K^{-1})$ cancellation with the local trace, since the two smoothing lengths are exactly its $L,K$. Sum the block errors by the triangle inequality. This proves (3). In particular no concentration of a column conditional on an observed endpoint is used.

## 4. The determinant and observations

Use the scaled blocks $D,E,F$ of FH (7) at full height, with the capped transverse field. Here a deterministic row of the derivative on the faces themselves costs $C\sqrt\ell$ in Euclidean norm by CW §3 and bounded incidence, even with the cap derivative. The row and column sums are at most $CK$. Derivatives on the paths or frame cost $C\epsilon K^2(K+R_0)$ in row norm before scaling, by the absolute coefficient sum $O(K)$, cap $O(K)$ and the path derivative bound of JM §4. In active parallel columns only the local transports contribute, so the bound is $C\epsilon K^3$. Thus, writing $b_0=\theta J^2\le C K^{1/2}$,
$$
 \begin{aligned}
 \|D\|_{\rm HS}\|E\|_{\rm HS}&\le C b_0^2 R_0\epsilon K^3\le C K^{-0.49},\\
 \|F\|_{\rm HS}&\le C b_0(\sqrt\ell+\epsilon K^2(K+R_0))\le C K^{1/2}\sqrt\ell,\\
 \|F\|_{\rm op}&\le C(\theta K+b_0\epsilon K^2(K+R_0))\le C K^{-1.99}.
 \end{aligned}                                                       \tag{5}
$$
Remove the Schur product first in trace norm as in RE §2. The remaining cubic log cost is $O(K^{-0.99}\ell)$. The first and second trace corrections from the bounded exponential differential cost $C b_0\epsilon K^3\|F\|_{\rm HS}$ and $C\theta\epsilon K^3\|F\|_{\rm HS}^2$ as in FH §5. Both vanish. The direct action cost $C\beta J^4(\theta^3\epsilon(1+K^3)+\theta^4)$ stays bounded. Hence the same invertibility, degree-one, analytic-log and fourth partition derivative arguments of FH §§5–6 give FH (1). Equation (3) with the mask cost restored gives [JM (1)](adapt173i.md) by the two reflected halves, also at the fixed short fractions used in PE. The changes of velocities in units of $\theta$ are $O_2(\epsilon L+\epsilon K^2)$.

In [LM173i §§2–4](motion173i.md) use averaging length $\lfloor J^{1/8}\rfloor$. Indeed $\epsilon\le C J^{-19/20}$ and $3/2+2/8,\ 1+2/8,\ 2-1/8$ are all strictly below $19/10$. The higher derivative and insertion errors also vanish. The original reading and active row are unchanged. All extra radii are $o(1/\epsilon)$, with the frame margins of FT. Apply RE §3's short-lag spectral secant, the two likelihood tests and the initial noise argument on the same finite tori. DM with $k=1$ gives (1), and $n=4d=2B,k=d$ gives (2).

This obstructs a positive rate on a longer range of physical tunings. It gives a lower on the residual signal. The needed exponential upper and the nontrivial matched continuum construction remain open.
