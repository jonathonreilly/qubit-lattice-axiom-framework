# SP198. Conditional prediction after selection for a short pin

26 December 2026 UTC. Working deduction on the single ordinary isotropic four-dimensional SU(2) Wilson circle of [MA198 §§1–2](mask198.md), with probability Haar, action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$ and the same Perron normalization. Use $H=2(r+t)$, $X=X_0$, $U=X_r$, $Y=X_{r+t}$. Keep the costs $a,d,c_\gamma$ there. No bound on any individual boundary value is assumed.

## 1. Put the selection cost outside the power

Use the $n$ spatial translates, original predictors $p_i$, error $e$, reflected return $B$ and fluctuation $\sigma_l$ in MA198 (2),(8). For one event $G$ in $(X,U)$ set $p=P(G)>0$. With any probability kernel $\gamma_X$ on $Y$ and $0<l\le2t$,
$$
 p\sqrt{B_F(l)}
 \le e+\sqrt{2h_2(p)/n}+\sqrt{\sigma_l}
       +\min\left(1,\frac{2E[1_G c_\gamma]}{n}\right)^{l/(4t)}.    \tag{1}
$$
In particular the selection entropy does not limit the size of the last term.

Use $p_i^G=E[S_i\mid X,S_{<i},G=1]$ on the selected law, with arbitrary bounded versions on null prefixes. Set $D_i^G=F_i-E[p_i^G\mid\text{field}]$, averaging only the private coins on each field. With $z=P(G\mid X,Y)$ the conditional Jensen and binary Pinsker proof of MA198 gives
$$
 \sum_i B_{1_G D_i^G}(2t)
 \le 2 E\left[z^2 D_{\rm KL}(P_{S\mid X,Y,G=1}\Vert P_{S\mid X,G=1})\right]
 \le 2p I(S;Y\mid X,G=1)\le 2 E[1_G c_\gamma].
$$
Set the integrand to zero where $z=0$. The last step uses screening given $(X,U)$, unaffected by selection, and comparison to $\gamma_X$. The zero-gap returns are at most $E[1_G(S_i-p_i^G)^2]\le1$. The price of switching predictors is bounded separately by the chain rule and Pinsker,
$$
 \sum_i E[1_G(p_i^G-p_i)^2]
 \le 2p E_{X\mid G=1}D_{\rm KL}(P_{S\mid X,G=1}\Vert P_{S\mid X})
 \le 2 I(S;1_G\mid X)\le2 h_2(p).
$$
Thus interpolating the selected returns and using the triangle inequality to recover $1_G F_i$ costs $e+\sqrt{2h_2(p)/n}$ outside the power. As in MA198 §5 translate the whole ordered list with $G$ fixed, recomputing the selected predictors for each list. The original error is unchanged. The averaged masked return is at least $p^2 B_F(l)-\sigma_l$, since the return of $1_G$ is at least $p^2$. This proves (1), including gauge-dependent selections on the full row space.

## 2. Quantiles

Use even $s\ge H$, $r/t\to0$, $t\to\infty$, $t^{2+\epsilon}\le\beta$ for fixed $\epsilon>0$ and $\beta^{1/5}=o(r)$. Assume the chart and transport inputs of [EX197](exterior197.md) and [CI198](critic198.md). Set $N=(s/r)^3$, $V'=(r/t)(s/t)^3$. For every $0<\eta<1$ there are constants $C_\eta,C_\eta'>0$ along this sequence such that eventually
$$
 \sup_{\gamma_X} P\{c_\gamma\le N e^{-C_\eta t/r}\}<\eta,
 \qquad N e^{-C_\eta t/r}\le q_\eta(d)\le q_\eta(a)\le C_\eta' V',  \tag{2}
$$
where $q_\eta(Z)=\inf\{b:P(Z\le b)\ge\eta\}$. No divergence of $V'$ is needed. The upper uses $d\le a$, $E a\le W_*=O(V')$ by MA198 (1) and CI198 (2), and Markov.

Otherwise, for the first inequality there is a subsequence with $b=N e^{-w t/r}$, $w\to\infty$, and references with $P(c_\gamma\le b)\ge\eta/2$. Choose $q\to\infty$ with $q=o(w)$ and $q\le\sqrt{r/\beta^{1/5}}$. Set $M=r/q$ so $M\to\infty$, $M^{2+\epsilon}\le\beta\le M^5$ and $H/M\to\infty$. Only the reading changes. At face $r$ place $n=\lfloor s/r\rfloor^3\asymp N\to\infty$ copies of the [MW197 §2](maxwell197.md) time difference at resolution $M$, of spatial pitch $r$. All widths are $O(M)$. EX197 gives $e=o(1)$ by the same exterior argument as CI198 §4. At $l=\lfloor M v\rfloor$ for large fixed $v$, the return has positive limit by EX197 and MW197 (3), and $\sigma_l=o(1)$ by MA198 §6 since $M/s\to0$. Apply (1) with $G=\{c_\gamma\le b\}$. The last term is at most $\exp[-(v+o(1))w/(4q)]$ and the other terms vanish. This contradicts the positive lower on $p$.

The lower in (2) remains exponentially smaller than $V'$ for short pins. This leaves the scale of all fixed quantiles there open. It supplies no estimate at an interacting calibration. [Finite controls](pins198.py) test the two distinct predictors and failure of retaining the original predictor at zero selected information. No independent or formal verification.
