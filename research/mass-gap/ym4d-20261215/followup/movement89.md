# WC89. Cancellation of the movement of the Gaussian reading

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof after [IT89](iterate89.md) eab00139a. Independent verification open.

On the same finite Wilson circles use [WP88](pilot88.md) with $b=2m$, $H_q=\sqrt q\,b+\xi$ and $D_i=(O_t,L_i)$, $L_0$ empty, $L_1$ **any list of other exact time rows**. Put $b_i=E[F\mid J,L_i]$, $f_*= \|b_1-b\|^2$ and $\rho(T)=\log(\mathrm e+1/T)^{-\alpha}$ with the exponent in IT89. For every $0<T,q\le1$,
$$
 \boxed{\quad
 \frac1T\int_0^T \|E[b_i\mid D_i,H_q]-E[b_i\mid D_i]\|^2\,dt
     =\frac1T\int_0^T\int_0^q
      \|\operatorname{Cov}(b_i,b\mid D_i,H_p)\|^2\,dp\,dt
     \le C_\beta q\,\rho(T).\quad}                                 \tag{1}
$$
Both entries of the covariance use the **same** label. No $f_*$ term is required here, even for close labels. The signal is always $b$. The target in (1) changes with the label.

For the original WP88 quantities $A_i$ (target $b$ for both), $g$ and $W_q$, one obtains
$$
 \begin{split}
  \frac1T\int_0^T (A_0(t,q)-A_1(t,q))_+\,dt
                  &\le C_\beta q\,\rho(T),\\
  \frac1T\int_0^T |g(t)-W_q(t)|\,dt
                  &\le C_\beta(q\,\rho(T)+f_*).                  \tag{2}
 \end{split}
$$
This improves the short-interval precision cost in WP88. In particular the first bound holds without taking $d$ large relative to the precision. The estimates are uniform over the volume.

## Proof

Use $V=2v$ from the coarse approximation in IT89 §5 with $x_j^{-1}\le T^{-1/10000}$ and the largest such $j$. Here $B$ bounds its incidence as before. Then
$$
 \|Db-DV\|^2\le C_\beta\rho(T),\qquad B^6\sqrt T\le C_\beta\rho(T).
$$
For bounded ranges before the choice exists take $V=0$ and enlarge the constant. Write $\widehat b_i=E[b\mid D_i]$ (the subscript specifies the data). Its prediction error is bounded by $\|b-\widehat b_i\|^2\le C_\beta t$ and by IT89 and nested prediction
$$
     \|b-E[b\mid O_T,L_i]\|^2
        \le 2T(\|Db\|^2+C_\beta\rho(T)).
$$
Let $S_i$ be the difference of **display** scores after and before adding $H_q$. By WP88 (5) and Gaussian comparison to the predictor at $T$,
$$
  T^{-1}\int_0^T\|S_i\|^2\,dt\le q(\|Db\|^2+C_\beta\rho(T)).
$$
We will subtract the leading term without taking a square root of the error.

Put $Z_i=H_q-\sqrt q\,\widehat b_i$, $R_i=DV(O_t)^\top Z_i$. Its squared norm is at most $\|DV\|^2+C_\beta B^3\sqrt t$ by independence of $\xi$, displacement of the argument and the prediction error. Exactly,
$$
            (S_i,R_i)=\sqrt q\,(D\widehat b_i,DV(O_t)).           \tag{3}
$$
Indeed $S_i$ differentiates the log density of the extra reading given the display and labels. Integrating it against the centered reading differentiates the conditional mean of that reading. The derivatives are integrable at finite size by bounded shifts and smooth positive densities.

The last inner product in (3) equals $(Db,DV)+O_\beta(B^5\sqrt t)$. To see this integrate by parts on the display, with score $E[F\mid D_i]$. Return $\widehat b_i$ to $b$ in the two terms, at the stated cost by the prediction bound and bounded score entries. In the term with the score, lifting the conditional expectation of $F$ to $F$ must be done **while the other factors are still displayed**. Thus in that term first lift $F$, then return $\widehat b_i$ to $b$. Return the arguments of $DV$ and the component Laplacian of $V$ to $J$ by displacement and integrate by parts on the full Wilson law at $J$. Each sum per output uses at most $C B^2$ individual derivatives with bounded entries. No prediction error bound for the labelled score is needed.

Complete the square using (3) to get
$$
   T^{-1}\int_0^T\|S_i-\sqrt q\,R_i\|^2\,dt
      \le q(\|Db-DV\|^2+C_\beta\rho(T)).
$$
Moreover $\|R_i-(Db)^\top\xi\|^2\le C_\beta\rho(T)$, by independence for the matrix difference, the displacement bound on $DV$, and the error bound for $Z_i-\xi$. The complete-score formula of WP88 §1 is
$$
 S_i=E[b_i\mid D_i,H_q]-E[b_i\mid D_i]
                          +\sqrt q E[(Db)^\top\xi\mid D_i,H_q].
$$
Project the preceding estimate onto $D_i,H_q$ to obtain (1). Its equality follows from the Gaussian observation martingale in GP88 §1 with target $b_i$ and drift $b$.

Finally the first inequality of (2) follows by dropping $A_1\ge0$ after the cancellation in (1) for $i=0$. For the absolute estimate replace $b_1$ by $b$ in the increment using contraction of the difference of nested projections at cost $\sqrt{f_*}$ in norm. Apply WP88 (4) and average over precisions. This proves (2).

## Why this does not propagate for free

For $L_1=(Y,W)$, let $R(T)=\int_0^T f(t)\,dt$. By $|\sqrt g-\sqrt f|\le\sqrt{f_*}$ and WP88 (7), (2) yields
$$
 R(T)\le C_\beta T(f_*+q\rho(T))+\frac4q\int_0^T R(t)\,dt .
$$
Even with $f_*=0$ this permits $R(T)=c T^2\rho(T)$ for a sufficiently small fixed $c>0$ and all $0<T,q\le1$. Indeed for $q\ge cT/C_\beta$ the first term suffices. Otherwise integrate on $[T/2,T]$, using $\rho(T/2)\ge c_\alpha\rho(T)$, and decrease $c$ as needed. Thus the improvement at the initial time still fails the fixed-positive-interval test. For a continuation it matters how much of the first square in (1) the labelled square cancels at **positive** time. WP88 (3) excludes discarding those costs independently in an argument requiring vanishing with separation.
