# SY89. The same middle label inside the square

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument after [IT89](iterate89.md) eab00139a. Independent verification open.

Use the ordinary finite Wilson circle, fixed $0<\beta<\infty$, pins $X,Z$, middle row $Y$ on the first arc and **only** $X$ heated to $U_t$ by the unscaled unit-sphere Laplacian. This is [UC86](unequal86.md) at its time $\beta t$. Here all forces and derivatives are unscaled, restricted to $X$, in invariant frames. Norms divide by $N=3s^3$. Thus with $J=(X,Z)$,
$$
 m=E[a\mid J]=E[c\mid J],\quad
 p=E[a\mid J,Y]-m,\quad u=\|p\|^2=f(0)/2,\quad
 \Sigma=\operatorname{Cov}(a\mid J),\quad A_Y=\operatorname{Cov}(a\mid J,Y).
$$
Put $F=a+c$, $b=2m$, $b'=b+p$, $\mathcal D_t=(U_t,Y,Z)$ and $C_t=\operatorname{Cov}(F\mid\mathcal D_t)$. Write $\rho(t)=\log(\mathrm e+1/t)^{-\alpha}$ as in IT89, $\epsilon_d=\rho(1/d)$ and $[M]=E\operatorname{tr}(M)/N$. For $0<h\le1$ we get
$$
 \boxed{\begin{split}
 \frac1h\int_0^h \big(&\|C_t-2\Sigma\|^2
     +\|E[A_Y\mid\mathcal D_t]-\Sigma\|^2
     +\|\operatorname{Cov}(b'\mid\mathcal D_t)\|^2\big)\,dt\\
             &\le C_\beta\{\rho(h)+\epsilon_d+u/h\},\\
 \frac1N\int_0^h E[p_t^\top C_t p_t]\,dt &\le C_\beta u,\qquad
                           p_t=E[p\mid\mathcal D_t].
 \end{split}}                                                       \tag{1}
$$
The second inequality uses just the elementary divergence identity and holds through $h=1$. In particular the first bound vanishes on the **whole** interval through $h=d^{-1/2}$ after division by its length, uniformly in spatial volume, since $u\le C_\beta d^{-1/2}\sqrt{\epsilon_d}$. The label in $A_Y$ is the actual one. Only the original pin $X$ is averaged in $E[A_Y\mid\mathcal D_t]$. We do not bound $\|A_Y-\Sigma\|^2$ at zero noise by this argument.

## 1. Derivative comparison

Write $\widehat b'_t=E[b'\mid\mathcal D_t]$ and $z'=\|b'-\widehat b'_h\|^2$. By conditional projection the labelled displayed score has squared norm at least that of the score for $X$ given the two noisy displays of [HS89](join89.md). Indeed first discard $Y$, then heat $Z$ with independent noise. Since $\|b'\|^2=\|b\|^2+u$,
$$
 z'\le u+2h\big(\|D_X b\|^2+C_\beta(\rho(h)+\epsilon_d)\big).
$$
Here use symmetry for the two equal endpoint contributions to the HS89 estimate, and IT89 (1) for the discarded cross derivative. For $t\le h$ we likewise have $\|b'-\widehat b'_t\|^2\le u+C_\beta t$.

Let $V$ be twice the $X$ outputs of the old plane test in IT89 §5 with parameter chosen using $\min(d,1/h)$, or zero for bounded ranges. It may read $Z$, and $D=D_X$ holds that input fixed. Thus
$$
  \|DV-Db\|^2\le C_\beta(\rho(h)+\epsilon_d),\qquad
             B\le C(1+\min(d,1/h)^{24/10000}).
$$
The heat quotient identity gives $\int_0^h\|D\widehat b'_t\|^2\,dt=z'/2$. Test against $DV(U_t,Z)$ as in IT89 §1. For the cross term, integration by parts on the display gives the pairing with the negative component Laplacian and a contraction with **one** negative outer square of $\widehat b'_t$, since the score itself is now $\widehat b'_t$. Return to $J,b'$ at cost $C_\beta B^5(\sqrt u+\sqrt h)$ using the prediction bound. On integrating back, $E[Db'\mid J]=Db-E[pp^\top\mid J]$. Its difference paired with $DV$ costs $C_\beta B u$. Both costs fit $C_\beta(\rho(h)+\epsilon_d)$ by the bound on $u$. Expand the square of $D\widehat b'_t-DV(U_t,Z)$ and then use the displacement bound on $DV$. This yields
$$
 \frac1h\int_0^h\|D\widehat b'_t-Db(J)\|^2\,dt
                    \le C_\beta(\rho(h)+\epsilon_d+u/h).            \tag{2}
$$

Now $D\widehat b'_t=C_t+E[DF\mid\mathcal D_t]$, $Db=2\Sigma+E[DF\mid J]$. The change from $E[DF\mid J]$ to $E[DF\mid J,Y]$ costs $C_\beta u$ in squared norm by [RC76 (1)](recovery76.md), since only the first temporal transport changes and the derivative has bounded incidence. The prediction error of $E[DF\mid J]$ given $\mathcal D_t$ costs $C_\beta t$ in squared norm by HS89 §1, first predicting from two noisy displays. Hence (2) gives the first square in (1).

## 2. Removing the covariance of the posterior means

Use UC86 (3) with $T_t=\operatorname{Cov}(b'\mid\mathcal D_t)$,
$$
            C_t=E[A_Y+\Sigma\mid\mathcal D_t]+T_t .
$$
The error $\|\Sigma-E[\Sigma\mid\mathcal D_t]\|^2$ is at most $C_\beta(\rho(h)+\epsilon_d)$ throughout the interval. Indeed predict $\Sigma$ by $(DV(U_t,Z)-E[DF\mid\mathcal D_t])/2$ as above. Therefore
$$
  E[A_Y\mid\mathcal D_t]+T_t=\Sigma+E_t,\qquad
             h^{-1}\int_0^h\|E_t\|^2dt\le C_\beta(\rho(h)+\epsilon_d+u/h).
$$
Use the positive order of the left summands. We have
$$
 \|T_t\|^2\le (\Sigma,T_t)+(E_t,T_t),\qquad
                     [T_t]\le u+C_\beta t .
$$
In the first inner product split $\Sigma$ at the clean matrix $(DV(J)-E[DF\mid J])/2$. This matrix has operator norm at most $C_\beta B$ and squared error $C_\beta(\rho(h)+\epsilon_d)$. Use the trace bound and absorb half of $\|T_t\|^2$ by Cauchy with weights. Integration proves the two remaining squares in (1).

For the direction in (1), the heat quotient identity on $p$ gives $\int_0^h\|D p_t\|^2dt\le u/2$. UC86's weighted divergence formula applied with $p_t$ and the score $\widehat b'_t$ bounds $E[p_t^\top C_t p_t]/N$ by $2\|D p_t\|^2+C_\beta\|p_t\|^2$. Indeed move the Hessian term to the other side, discard the negative divergence square, bound the trace by the covariant derivative square and use the bounded local remainder of the Hessian. Changing from frame derivatives to covariant ones adds at most a constant times $\|p_t\|^2$ after doubling the derivative bound. Integrate and use $\|p_t\|^2\le u$. This does not give the same upper divided by $h$ as $h$ goes to zero at fixed $d$.

## 3. A different regularization of the same label

Instead hold $J$ exact. Take a Gaussian force reading $H_q=\sqrt q\,a+\xi$ as in GS89 for the **two** ends together, reverting in this paragraph to joint vectors, matrices and normalization $n=2N$. The middle label is still just $Y$ on this arc. Put $M_{Y,q}=\operatorname{Cov}(a\mid J,Y,H_q)$. Then for $0<r\le1/2$
$$
 \boxed{\displaystyle
 \frac1r\int_0^r\|M_{Y,q}-\Sigma\|^2\,dq
                        \le C_\beta(\rho(r)+1/(d r^2)).}           \tag{3}
$$
Here $M_{Y,q}$ itself is squared before any average of either reading. Indeed the two first steps are independent given $J,Y$. Their joint information about $Y$ at $J$ costs at most $C_\beta n/d$ by FL64 (2) at each end and the same chain rule as IT89 §3. Thus the integral of the excess squared gain from the additional label over $[0,2r]$ is at most $C_\beta/d$ by Gaussian differentiation. Choose $q_*\in[r,2r]$ with gain at most $A(q_*)+C_\beta/(dr)$, using GS89 notation. Extend the nonnegative integral in (3) to $q_*$. As in IT89 (7), the posterior covariance square integrates to at most that gain. Subtract $q_*\sigma$ on expanding the difference square and apply IT89 (2). In the remaining cross term the covariance of the predictions at the clean pins is positive, dominated by $\Sigma$ and has normalized trace at most $C_\beta(r+1/(dr))$ by monotonicity. If $dr^2\ge1$ split $\Sigma$ into entries within spatial distance $r^{-1/6}$ and the rest. The near operator norm is at most $C_\beta r^{-1/2}$ by bounded entries. Use IT89 (1) for the far square and absorb by Cauchy as in GS89 §4. If $dr^2<1$ bound the cross term directly by $\sigma$. This proves (3).

The two regularizations have different error terms. Neither permits taking the auxiliary parameter to zero first with a uniform conclusion over all periods.
