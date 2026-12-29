# ZC272. A restricted Wilson pair with the same temporal action record

29 December 2026 UTC. Working control refining [PC272 §4](critique272.md). [Finite controls](center272.py). Use the [CW272](window272.md) setting, $\beta\asymp\log m$, $s=2M$, $8\mid M$, $M/m\to A_0\in(0,\infty)$ and $V=s^3$. The restriction at every row is essential. No counterexample to the unmodified physical dynamics is claimed.

## 1. The scale where the angular cost is necessary

There are two disjoint gauge-invariant row sets of positive Haar measure whose union is spatially translation-invariant. Restrict the transfer at every row to their union, divide by its **own** norm and use its period-$M$ circle. Let $C$ be the class of the first row and $\mathcal T$ the entire list of temporal face actions on the circle. Then
$$
 H(C)\longrightarrow\log2,\qquad I(C;\mathcal T)=o(1),
 \qquad Z_M,Z_{M/2}\longrightarrow 2.                            \tag{1}
$$
Here $H(C)$ denotes entropy. For any $0<a<b\le1$ with $Va^4\to0$ and $Vb^4\to\infty$, the DC271 integral for this law satisfies
$$
       J(0)\to\log2,\qquad
       \tfrac12\int_a^b\int_a^b E\|\operatorname{Cov}
        (A,B\mid D_t,E_u)\|_{\rm HS}^2\,dt\,du\ \to\log2.           \tag{2}
$$
In particular the retained test of CW272 fails for this control, with either of its lower endpoints, even though temporal actions alone carry vanishing class information. For $a=\delta V^{-1/4}$, $b=K V^{-1/4}$, the limsup cost **outside** this square is bounded by $C_1\delta^4+2h_2(C_2/K^4)$ for small fixed $\delta$ and large fixed $K$, where $h_2$ is binary entropy in nats.

## 2. A central change of spatial plaquettes

Write $z$ for the central link field $z_2(x)=(-1)^{x_1}$ and all other links $+1$. Use the central row $x_0$ with second-direction links $(-1)^{\lfloor x_1/2\rfloor}$ and others $+1$, and $x_1^{\rm row}=z x_0$. Here $x_1$ in exponents denotes a site coordinate. The $12$ plaquettes of the first row have signs $\sigma(x)=(-1)^{x_1}$ and those of the second have the opposite signs. All other spatial faces are flat. Periodicity uses $4\mid s$. Translation by one in direction one exchanges the two orbits, since the next translate differs from the first row by a constant minus sign in direction two, the gauge $(-1)^{x_2}$.

Take equal open tubes about these orbits of radius at most $e^{-2V}$ in maximum chord after a vertex gauge. Shrink both equally until the relative kernel errors from the center values are at most $e^{-V}$ as in PC272 §4. The volumes and the two center diagonal values agree by translation. For
$$
       F(X)=V^{-1}\sum_x\sigma(x)\operatorname{Re} X_{12}(x)
$$
use the scalar part of a unit quaternion. The values at the centers are $1,-1$. Telescoping each product and counting each edge at most twice gives $|F(X)-F(U)|\le\sqrt{8/V}\,|X-U|$. Thus the two tubes are separated by chord at least $\sqrt{V/8}$ eventually. Apply the general form of PC272 (4) on all $3V$ edges with $\alpha=1/2$. The factor is at most $\exp[(6\log2-\beta/32)V]$, exponentially small eventually. The two-indicator approximation and positive comparison of label sequences in PC272 §4 now give the two heat limits and probability $1-o(1)$ that the label is constant on the circle. The first label is exactly fair by translation.

Multiply every spatial link at every time by the corresponding $z$ and leave time links fixed. This Haar preserving involution exchanges the tubes and preserves **each** temporal face. It changes only the spatial $12$ faces, reversing each of their signs. At a center the sum of their scalar parts is zero, by the alternating pattern. Throughout either tube its magnitude is at most $4Ve^{-2V}$ by telescoping. Thus the log likelihood ratio of the full two circle measures before and after the change is at most $8\beta MV e^{-2V}$ in absolute value. This also bounds the log likelihood ratio of the conditional laws of $\mathcal T$ given the two labels, by equal priors and pushforward. The information assertion in (1) follows. Merely having close center values of continuous observables would not justify such a conclusion.

## 3. The angular window

At precision $b$ estimate $F$ on each of the two crossings by the same staggered sum using $D_{b,e}/(2\sqrt b)$ for every link and quaternion conjugates on reversed edges. As in PC272 §4 the conditional variance given the two endpoints is $O(1/(Vb^4))$ by independent noises on different links and bounded overlap. The mean uses the link midpoints. Its difference from the average of the two $F$ values is at most $V^{-1}\sum_e|X_e-U_e|^2$ by the second derivative bound there, unchanged by staggered signs. This tends to zero in probability by PC272 (3) at zero precisions on the restricted circle. Decoding by the sign therefore makes error at most $C_2/(Vb^4)+o(1)$ for either display against $C$, including the probability of a label change. Consequently
$$
 I(D_b;E_b)\ge H(C)-H(C\mid D_b)-H(C\mid E_b).
$$
Use binary entropy of the error probability for each conditional entropy when the error upper is below $1/2$. At full precision the information is at most $2\log Z_{M/2}-\log Z_M\to\log2$ by DC271 for the restricted kernel. Decoding at $b=1$ and independent Gaussian degradation from full precision then give
$$
 I(D_\beta;E_\beta\mid C)
 \le I(D_\beta;E_\beta)-I(C;D_\beta)+H(C\mid E_\beta)=o(1).
$$

The first radii at $a$ are a randomized function of $\mathcal T$ with independent noise, since the squared signal lengths are $4-2H_e/\beta$. They carry $o(1)$ information on $C$. The angular estimate in PC272 (3a) costs $C_1 Va^4$ even conditional on the class, by the free vertex gauges. Hence
$$
 I(D_a;E_\beta)\le I(D_a;C)+I(D_a;E_\beta\mid C)
              \le C_1Va^4+o(1),
$$
using degradation conditional on $C$. The other strip obeys the same estimate. Subtract both strips from $I(D_b;E_b)$ and use the nonnegative mixed derivative. This proves (2) and the stated compact-window estimate after adjusting constants.

## 4. Exclusion under the actual normalization

On the unrestricted operator let $P_f$ multiply by $\mathbf 1_{\{|F|\ge f\}}$, $f>0$. Since $\sum\sigma=0$, this event costs at least $\beta f V$ in the spatial action. In particular **the tubes above are not near-optimal diagonal blocks**. For absolute $C$,
$$
 \operatorname{Tr}(P_f R^j P_f)
     \le \exp[(C\log(2\beta)-\beta f)V]\qquad(j\ge1).              \tag{3}
$$
Indeed $R^j\preceq R$ and the diagonal of $T$ is at most the spatial weight, by the integrated temporal action. Its trace on the set is the integral of that diagonal by the continuous positive kernel factorization. For the Perron lower test the normalized indicator that every spatial link has angle at most $\beta^{-1/2}$ and restrict every temporal link in this single step to the same ball. Each Haar price is at least $c\beta^{-3/2}$, and every square costs at most eight. This gives $\|T\|\ge e^{-CV\log(2\beta)}$. The same proof works for any fixed traceless sign mask on these faces. For the two tubes use $f=1/2$. In particular the norm of the restricted operator divided by the ordinary one tends exponentially to zero. On any unit in the ordinary band $[\rho,1]$, the squared projection on this event is at most the right side of (3) at $j=1$ divided by $\rho$ by the spectral order, including after any wait and renormalization in the band. This does not control classes whose spatial action is typical.

**Decision.** The order $V a^4$ cannot generally be improved for the angles even with the full temporal action record asymptotically blind to a slow class. The critical scale $a\asymp V^{-1/4}$ lies inside the moving window of CW272. A single tube gives instead both normalized heats tending to one. Restricting the paths at every time can change the Perron divisor drastically. To use the adverse construction against the actual dynamics one would need two nearly maximal diagonal blocks on the **unrestricted** scale. Equation (3) rules that out for these particular tubes. Keep the actual Wilson pressure, in particular the spatial cost of the staggered negative faces, when estimating this window. No ordinary upper, matching or gap follows.
