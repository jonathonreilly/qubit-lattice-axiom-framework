# QR88. A quantitative bound on the increase of the opposite-pair force gain

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof after [BX88](boxes88.md) a27a13782a. Independent verification open. All calculations here are on the actual finite Wilson law. No infinite-state reflection or tail input enters.

Use the notation of BX88 and [OP86](opposite86.md). On the ordinary isotropic four-dimensional SU(2) Wilson circle at fixed $0<\beta<\infty$, even spatial side $s\ge8$, period $4d$ with $d\ge2$, heat both opposite rows $X,Z$ independently to $U,V$ for duration $0<t\le1$ by the unit sphere Laplacian. Keep the intervening rows $Y,W$ exact. Put $\mathcal O=(U,V)$, $\mathcal O'=(U,V,Y,W)$, and
$$
 f(t)=N^{-1} E|E[a+c\mid\mathcal O']-E[a+c\mid\mathcal O]|^2,\quad
 L(t,d)=\log\log(e^e+\min(d,t^{-1})).
$$
Then uniformly over these sizes and durations,
$$
 \boxed{\displaystyle
    f(t)\le f(0)+\frac{C_\beta t}{\sqrt{L(t,d)}},\qquad
    \int_0^t f(w)\,dw\le t f(0)+\frac{C_\beta t^2}{\sqrt{L(t,d)}}.} \tag{1}
$$
In particular $f(0)\le C_\beta d^{-1/2}$ by FL64. This gives a quantitative improvement over the linear error in OP86 (5) even with space first. For a fixed positive $t$ the error need not vanish in $d$. This estimate concerns auxiliary noise. The physical rate remains open.

## 1. Two projections and a finite flow bound

Write $Q,P,R$ as in [TZ88 §1](tangent88.md). Thus $Q$ has iid arcs given the clean pins, $P$ heats the pins, and $R$ rejoins the arcs independently given the displays. Both divergences to $Q$ are bounded by $C_\beta Nt^2$ by TZ88 (4). Use the BX88 norms (expectations on the actual joint experiment unless otherwise marked). In particular $\|r\|^2=N^{-1} E |r|^2$. Put
$$
   m'= E[(a+c)/2\mid X,Z,Y,W],\quad
   z=\|m-E[m\mid\mathcal O]\|^2,\qquad
   z'=\|m'-E[m'\mid\mathcal O']\|^2.
$$
By conditional independence given the clean pins and independent heat,
$$
 \|m'-m\|^2=f(0)/4,\qquad f(t)-f(0)=4(z-z').                     \tag{2}
$$

Take one pair $g,v$ from BX88 or a common convex average of such pairs. Put $u=g-v$. All covariance orders and the exact conditional mean survive averaging. Write $B\ge2$ for a bound on the number of starting scalar coordinates used by any one output, including the incident local terms. For BX88 pairs with smallest parameter $\epsilon_*$ we may take $B=C\epsilon_*^{-12}$ since the neighborhoods lie in a common ball about each output. Use
$$
 H=\operatorname{div}_X u+(a+c)\cdot u,\qquad
                \Delta H=E_P H-E_R H .
$$
The test is evaluated at the displayed coordinates. We show
$$
 \frac{|\Delta H|}{Nt}
 \le C_\beta\left(\lambda^{-1}+
       \lambda(\|Du\|^2+\|u\|^2+B^4\sqrt t)+\lambda^2 B^4 t\right)
                  \qquad(\lambda>0).                              \tag{3}
$$

First take the same test with $u=a$. The log density change plus log Jacobian for the clean law under its flow at time $\pm t$ is $\pm t H+O_\beta(Nt^2)$ by bounded incidence, and its exponential has integral one. The two entropy bounds imply $|\Delta H|\le C_\beta Nt$. Define
$$
       p_w=E[w(U,A)\mid X,Z,\mathcal O]\qquad(w=a,g).
$$
By the two conditional copies and the equal one-arc marginals, the test at $u=a$ gives $\Delta H/N=\|p_a-E[p_a\mid\mathcal O]\|^2$. Since $\|p_a-m\|\le C_\beta\sqrt t$ by the bounded local derivatives, $z\le C_\beta t$. This already gives the linear bound for (1) by (2).

For general $u$ the flow expansion at $\pm\lambda t$ has quadratic term $(\lambda t)^2 J/2$, $J=u\cdot D H$, and absolute remainder at most $C_\beta NB^4(\lambda t)^3$. Indeed $H$ is a sum of $3N$ terms with bounded component derivatives through order two, using at most $B$ starting coordinates each. In differentiating twice along the field each index sum costs at most $C B$, also when differentiating the velocity. The uniform derivative bounds of BX88 hold everywhere along the flow. Under $Q$, $E_Q J=-E_Q H^2$ by integration by parts and $N^{-1}E_Q H^2\le C_\beta(\|Du\|^2+\|u\|^2)$ by the divergence identity of TZ88 §2. The change of $E J/N$ from $Q$ to $P$ costs at most $C_\beta B^4\sqrt t$ by first derivatives and the expected chord displacement per coordinate.

In passing from $P$ to $R$ only two terms matter. The term $c\cdot(Du)u$ changes per link by at most $C_\beta B\sqrt t$ using conditional covariance, the bound just proved for the centered $p_a$, and $|((Du)u)_i|\le C_\beta B$. The term $u\cdot(Dc)u$ has absolute mean per link under either law at most $C_\beta(\|u\|^2+B^2\sqrt t)$ by the bounded operator norm of $Dc$ and equality of the marginals on the display and first arc. This step avoids any assumption about predicting the radial part of a transported link. Apply the entropy inequality in both signs to each law and divide by $N\lambda t$ to obtain (3).

## 2. Compare the prediction errors before estimating the covariance

Let $B_w=E[Dw\mid X,Z]$ for $w=g,a$, and $D$ still act only on $X$. By differentiation and BX88 (2),
$$
    Dm=B_a+\Sigma=B_g+\Gamma,\qquad 0\preceq\Gamma\preceq\Sigma.  \tag{4}
$$
We have $\|Dm\|+\|B_a\|+\|B_g\|+\|Dv\|\le C_\beta$. For $Dm$ use $E\operatorname{tr}\Sigma^2\le C_\beta N$ by squaring the double centering in GP88 (5) (the conditional square of the centered inner product is $\operatorname{tr}\Sigma^2$). The other bounds follow from locality or BX88.

With $\xi_i=\operatorname{Im}(U_i X_i^{-1})$, the same conditional covariance as for $u=a$ now gives
$$
 \begin{split}
 \Delta H/N
 &= (p_g-E[p_g\mid\mathcal O],p_a-E[p_a\mid\mathcal O])\\
 &= z + 2t\{(B_g,B_a)-(Dm,B_g+B_a)\}
                         +O_\beta(B^4t^{3/2}).
 \end{split}                                                      \tag{5}
$$
$$
 z'\ge 2t\{2(Dm,Dv)-\|Dv\|^2\}
                      -C_\beta B^4 t(\sqrt t+d^{-1/4}).            \tag{6}
$$
Here $v(U)$ drops out of the conditional covariance. We spell out the errors, since estimating a posterior covariance by the square after a separate draw of the label would change the problem.

For (5) use $p_w=m+B_w\xi+e_w$ with $\|e_w\|\le C_\beta B^2 t$. This follows by expanding $w$ at fixed arc in the individual rotations, using the bounded second component derivatives and fourth chord moments $O(t^2)$. A geodesic Taylor increment can be replaced by the imaginary coordinate at quadratic chord cost, also near the antipode by compactness. The independent imaginary three-vectors have covariance $(1-e^{-8t})I/4$. Thus $\|B_w\xi\|\le C_\beta\sqrt t$. After centering, the products involving $e_w$ cost at most $C_\beta B^4t^{3/2}$ since $z\le C_\beta t$.

For a scalar entry $b$ of $Dw$ or $Dv$ at the original coordinates and one scalar direction $i$, condition on all original links except that link and all displays. The heat rotation at the link is tilted by its single-link Gibbs density evaluated at the inverse rotation times the displayed link. Taylor expansion of the product of this density and $b$ gives
$$
 E[b\,\xi_i\mid\text{others, displays}]
       =-2t(D_i b+F_i b)\big|_{X_{\mathrm{link}}=U_{\mathrm{link}}}
                                               +O_\beta(t^{3/2}),
 \qquad F=a+c .
$$
Only that link is substituted. The bound follows from bounded second derivatives, positive density ratios and the third absolute noise moment. Returning the evaluation to the clean link costs $O_\beta(t^{3/2})$ in first norm. The estimate before that return also gives a uniform $O_\beta(t)$ conditional mean. The formula holds with any added clean labels outside the heated rows. It needs no derivative of a nonlocal conditional expectation.

Consequently $\|E[B_w\xi\mid\mathcal O]\|\le C_\beta B t$, by first using $Dw$ inside this projection. The uncentered product of $m$ with $B_w\xi$ has zero mean. The subtracted product uses the displayed prediction of $m$. In the term multiplied by $2t$ replace this prediction by $m$ at cost $C_\beta B t\sqrt t$ using $z\le C_\beta t$. Integration by parts on the original field now gives
$$
       (m-E[m\mid\mathcal O],B_w\xi)
                        =-2t(Dm,B_w)+O_\beta(Bt^{3/2}).
$$
This proves (5). For (6) test $m'-E[m'\mid\mathcal O']$ against $-Dv(X)\xi$ using the squared norm inequality. The same noise calculation applies with this larger projection. The unsubtracted product is zero. The replacement of the predictor by $m$ costs at most $C_\beta B t(\sqrt t+d^{-1/4})$ since
$\|E[m'\mid\mathcal O']-m\|\le\|m'-m\|+\sqrt z$ by contraction, (2) and FL64. Finally $\|Dv\,\xi\|^2=2t\|Dv\|^2+O_\beta(t^2)$, proving (6).

In (6) replace $Dv$ by $B_g$ at cost $C_\beta t\|Du\|$ by conditional Jensen. Subtract from (5) solved for $z$. The remaining coefficient in braces is
$$
     (Dm,B_g+B_a)-(B_g,B_a)-2(Dm,B_g)+\|B_g\|^2
             =-(\Gamma,\Sigma-\Gamma)\le0 .                       \tag{7}
$$
This uses positivity of the trace of a product of two positive matrices at the **same** pins. Thus
$$
        z-z'\le |\Delta H|/N+
           C_\beta t\big(\|Du\|+B^4(\sqrt t+d^{-1/4})\big).        \tag{8}
$$
Separate absolute bounds for the two underlying squares would leave a linear cost.

## 3. A finite choice of scales

Use $\epsilon_i=2^{-64^{i-1}}$, $1\le i\le k$, and take the ordinary average of the pairs from BX88. Write $u_i=g_i-v_i$. For $i<j$, one integration by parts in each term gives
$$
       |(D u_i,D u_j)|\le C_\beta\epsilon_i^{-12}\sqrt{\epsilon_j}.
$$
Indeed move the derivative from $u_j$ onto $D u_i$ and the full density. Each output component has at most $C\epsilon_i^{-12}$ contributing columns, with bounded entries, next derivatives and full force. Use $\|u_j\|\le C_\beta\sqrt{\epsilon_j}$. The displayed cross bounds sum to a finite constant over all $i<j$ by the chosen ratio of logarithms. The diagonal bound in BX88 therefore gives
$$
                \|Du\|^2+\|u\|^2\le C_\beta/k .
$$

Put $M=\min(d,t^{-1})$. For large $M$ take $k$ maximal with $\epsilon_k^{-1}\le M^{1/512}$. This permits BX88 at each scale, $k$ is comparable to $L(t,d)$, and $B^4\le C M^{48/512}$. With $\lambda=\sqrt k$ in (3), every error in (3) and in (8) after division by $t$ is at most $C_\beta/\sqrt k$. This proves the first bound of (1) by (2). For bounded $M$ use the crude bound in §1. Integrate using monotonicity of $L$ to finish.

The tile size in this proof is limited by the Taylor remainder in **observation time**. At fixed $t$ it cannot grow indefinitely by increasing the separation. In particular (1) still permits a nonzero limiting loss at every positive observation duration.
