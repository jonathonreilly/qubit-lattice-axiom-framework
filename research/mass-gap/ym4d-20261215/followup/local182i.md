# LS182i. A local score recovers the full strip estimate through 9/17

23 December 2026 UTC. OpenAI Codex. Working proof. This supersedes the loss of $(R/J)^2$ in [MP182i §4](midpoint182i.md) and gives a second proof of its §3. Project a full-height derivative inside a spatial box, then test it against the log derivative of the changed **block marginal** at the required width. Only the initial field acts on the projected score. The argument needs neither a random-time determinant nor a mixed derivative estimate for the corrected motions.

## 1. Result and inputs

Use the same pure isotropic four-dimensional Wilson SU(2) integral, full projected transfer, duplicate and erasure as in MP and [ES182i](strip182i.md). For large dyadic $J$, $\beta\ge J^2$, or on the additional [TR181i](thin181i.md) inputs for $\sqrt\beta\le J\le C_*\beta^\xi$ with
$$
                     1/2<\xi<1/2+25/849,
$$
take even $s,n=2j$ at least $64J$, $1\le k\le j/2$, $a=j-k,b=j+k$, $u=\min(1,k/J)$. At **every** integer width $1\le h\le J$,
$$
 \boxed{\qquad
        \frac{\min(d_a(h),d_b(h))}{s^3}
           \ge c J^{-3}u^2\frac hJ e^{-Cn/J}.
 \qquad}                                                               \tag{1}
$$
It suffices to erase the starting links and interiors used by the two width-$h$ changes in separated boxes. At $k=1$ the long-arm pin divergence thus also has lower $c s^3 J^{-5}e^{-Cn/J}$ by taking $h=J$, including at $J$ of order $\beta^{9/17}$ on the extended inputs.

Use only [MP §2](midpoint182i.md) for the two signs. At $i=a$ or $b$ separately, on each translated box there is a root direction $D$ at the start with
$$
 \left|E_Q p_i(p_i-p_{n-i})\right|\ge c u e^{-Cn/J},\qquad
                 p_m=D_x\log K_m(x,z).                               \tag{2}
$$
Here $Q$ is the original law of the two pins. The remaining inputs per arm in this box are as follows.

* At width $J$ use the log change $R(t)$ of the arm weight including the interior Jacobian with $S=R'(0)$ and $T=R''(0)$. On the ordinary marginal $\|S\|_4+\|T\|_2\le C$. The starting map alone is the Haar-preserving flow of $D$, depending only on the initial row. The interior map at fixed starting data is invertible and changes nothing on or after the cap at $J$. This gives $\|p_m\|_4\le C$ for $m=a,b$ by projection.
* At width $h$ the first log derivative including the divergence has fourth norm at most $C\sqrt{J/h}$. The same $D$ acts on the initial row. Use height-$J$ frames throughout. The motion is supported in the intersection of the box and the open strip. Both tip rows stay fixed.

These are [FH173i (1)](four173i.md) with the fields and estimates of TR in the extended range. In the base range use [FM171i §3](moment171i.md) with MP (5) and FM's reflected fourth moment identity at width $h$. These are estimates on **one ordinary arm at a time**, also valid on each arm under $\widehat Q_i$. No moments are postulated uniformly on conditional fibers.

## 2. A conditional entropy inequality with moments only under the changed law

Let $P$ be a positive smooth probability density on a compact product of groups. Write $Q'=rP$ with positive smooth $r$. Write $V$ for a smooth vector field and $S_P$ for its divergence against $P$, so $E_P Vg=-E_P g S_P$. For any smooth $f$ put
$$
                Y=V f+fS_P,\qquad B=V\log r .
$$
Put $\mathcal H^2=E_P(\sqrt r-1)^2$. Then
$$
 \boxed{\quad
 |E_{Q'} f B|\le \mathcal H\,\|2Y+f B\|_{2,Q'},
 \qquad \mathcal H^2\le D_{\rm KL}(Q'\Vert P).
 \quad}                                                               \tag{3}
$$
The same estimate holds when the reference and tilt vary with a fixed exterior, using mean square distance, mean divergence and all moments with the changed exterior law.

Indeed integrate $V$ by parts against $f$ and $2(r-\sqrt r)$. This gives the exact identity
$$
 E_{Q'} f B= E_{Q'}[(r^{-1/2}-1)(2Y+f B)] .
$$
Equivalently $E_P[\sqrt r(2Y+fB)]=0$ and $E_{Q'}Y=-E_{Q'}fB$. Use Cauchy, also on the exterior when present, then $-2\log x\ge2(1-x)$ at $x=r^{-1/2}$ under $Q'$. This eliminates any need to control $Y$ under a reference with the wrong distribution of the fixed data. It gives a squared Hellinger lower directly even where an upper on the log ratio is unavailable.

## 3. Localize the multiplier before summing the costs

Take a packing as in [NP171i §3](near171i.md) and [DM173i §2](mixture173i.md), with separated supports, coefficient links, affected faces and spare collars. Enlarging the stride by a fixed factor or keeping a separated subpacking still gives $M\ge c(s/J)^3$ boxes. In the **first** arm of a duplicate, integrate over all interior links of one such box between the start and the cap at $J$, including its temporal links. Include the entire support of the full-height interior change. Keep the starting and cap rows fixed, along with the lateral exterior and the rest of the duplicate. Denote these retained variables by $\mathcal A$. Let $g_{\rm box}$ be the resulting integral of the first arm weight. A factor independent of the moved starting links can be removed from $g_{\rm box}$, since only faces meeting the interior or moved starting links matter. In particular
$$
                           f=D_x\log g_{\rm box}
$$
is local in space including its collar. This use of locality is before temporal integration outside the box. Integrating a complete spatial layer could instead give dependence on every other starting block.

The tilt ratio depends just on the pins, both fixed in $\mathcal A$. Therefore, under $\widehat Q_i$,
$$
       f=E[S\mid\mathcal A],\qquad
       D_x f=E[T+S^2\mid\mathcal A]-f^2.                              \tag{4}
$$
Indeed differentiate the box integral along the starting flow and change variables in the interior at fixed old starting data. The starting row itself is not integrated. Its Jacobian in the full change is one and the Jacobian on the interior is exactly the one in $R(t)$. All unvaried interior links can be retained as parameters of that substitution. For each fixed cutoff these differentiations are on compact sets with smooth integrands. By §1,
$$
         \|f\|_4+\|D_x f\|_2\le C,\qquad E[f\mid x,z]=p_i .
$$
For the last equality use the whole first-arm bridge after the tower property, or differentiate its kernel directly. Thus (2) survives the projection. Crucially, the field $V$ moving both width-$h$ prefixes in **this** box satisfies $V f=D_x f$ even for $h=J$. It moves no data of $\mathcal A$ except at the starting row.

## 4. Conditional product and sign-free payment

Now erase just the moved blocks of the width-$h$ fields in all boxes, with the common starting links counted once. This conditioning differs from $\mathcal A$. Denote the fixed exterior by $\mathcal E$. At fixed $\mathcal E$ the ordinary duplicate reference factors over these blocks by the plaquette support. Let $P_l$ be its conditional factor in box $l$, and $r_l$ the ratio of the **marginal** of the changed conditional distribution there to $P_l$. Put $D_l=E_{\widehat Q_i}\log r_l$. Then
$$
                        \sum_l D_l\le d_i(h)                         \tag{5}
$$
by conditional product comparison and by revealing the unused part of the strip first. Conditioning separately on every other erased block in each summand would lose (5).

For this block $V$ and $f$ depend on no other erased variables. With $B_l=V\log r_l$, differentiating the conditional marginal gives
$$
 B_l=E_{\widehat Q_i}[p_{n-i}-p_i\mid \mathcal E,\ \text{block } l].
$$
Indeed integrate the full ratio, a constant times $K_{n-i}/K_i$, in the **other reference factors**. The normalizer at fixed $\mathcal E$ is constant in the block, and $V$ acts only on its own variables. The differentiated ratio therefore gives the stated changed-law expectation. Consequently $\|B_l\|_4\le C$, and
$$
       |E_{\widehat Q_i} f B_l|=|E_Q p_i(p_{n-i}-p_i)|
                             \ge c u e^{-Cn/J}.
$$
The divergence $S_{P_l}$ is the sum of the two width-$h$ log derivatives of §1. Each arm uses half the starting spatial weight, and the starting field itself has zero Haar divergence. By (4) and Hölder, $\|V f+ f S_{P_l}\|_2\le C\sqrt{J/h}$ and $\|fB_l\|_2\le C$. Apply (3) to get $D_l\ge E_{\mathcal E}\mathcal H_l^2\ge c(h/J)u^2 e^{-Cn/J}$, with the exterior mean under the tilt. Sum in (5) to prove (1).

This resolves the negative mixture obstruction in MP §4 for the stated lower bound. The cost still has an exponential **lower** factor. It gives no exponential upper in physical units, uniqueness of the vacuum or total matching.
