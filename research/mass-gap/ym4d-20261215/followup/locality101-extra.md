# HM101. Independent omissions at the original precision

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, locality worker. Same-family working argument on [SD101](locality101.md), [DE101](tensor101.md) and [DP101 §1](period101.md). No independent verification or framework input.

Use the ordinary circle, signals, $G,U_w,Z$, arms $X,Y$, sum $H=X+Y$, $B=2d$, $\beta>0$, $N=3s^3$ and $\Delta$ of SD101. Put $b_*=(h_l-h_B)/(d-l)$, $2\le l<d$. For deterministic candidate links $J$ independently omit each member with probability $p\in[0,1]$, independently of all fields and noises. Let $M$ consist of the omitted set $S$ and all original readings $Z_{S^c}$. For every $0\le u\le\beta$,
$$
 \boxed{\displaystyle
 I(G;Z\mid U_u,M)\le \Delta+2b_*+
 |J|\begin{cases}
 (e^{4\beta}-1)p^2 &\text{arbitrary candidates},\\
 C p^{1+\nu} &\text{detour candidates of DE101}.
 \end{cases}}                                                        \tag{1}
$$
Here $C,\nu>0$ are absolute. The second case requires for each $e\in J$ a spatial plaquette with all other links outside $J$. It permits $|J|=s^3/2$. No extra precision, surrounding label or true missing input is supplied. The integrated squared change of $m_w(Z)$ under an independent redraw given $U_w,M$ is exactly four times the left side by the information derivative in SD101 (3). The left side averages over masks. It does not bound each particular mask.

## A comparison channel

Construct $\widehat Z$ from $M$ alone by filling the missing positions and forgetting the mask. Use units $Z/\sqrt\beta$. Conditioned on $X,Y$ the true reading has independent unit Gaussian blocks $P_e$ of means $\sqrt\beta H_e$. Keep the original values outside $J$, denoted collectively by $c$. At each missing position independently draw from a unit Gaussian $Q_e(c)$ with mean $0$ for the first bound and $\sqrt\beta\,a_e(c)$ for the second, where $a_e$ is twice the ordered product of the three normalized readings on the retained plaquette path as in DE101 (4). Thus given $X,Y,c$, the filled coordinates in $J$ have product laws $(1-p)P_e+pQ_e$. It matters that the filling rule ignores the missing input, and that $c$ does not depend on the mask.

Compare the actual law of $(X,Y,\widehat Z)$ to the product return trial in SD101 (4) with its **original** terminal channel. The divergence costs at most $\Delta$ plus
$$
 \sum_{e\in J} E\,D((1-p)P_e+pQ_e\Vert P_e).
$$
Indeed the trial changes the prior at cost at most $\Delta$, then the conditional divergence given $X,Y$ is the sum displayed by first conditioning on $c$. The trial arms are independent conditional on the output, hence $I(X;Y\mid\widehat Z)$ is at most this whole bound.

For mean displacement of length $r$ between $Q_e,P_e$, the component divergence is bounded both by $p^2(e^{r^2}-1)$ by chi-square and by $p r^2/2$ by convexity. The first uses the second moment of the Gaussian likelihood ratio. For the zero fill mean $r^2\le4\beta$. For the detour choice [DE101 (4)](tensor101.md) gives $E e^{c_0 r^2}\le C_0$ under the ordinary law. Take $0<\nu<\min(1,c_0)$ and bound the minimum by the geometric mean with powers $\nu,1-\nu$. Its expectation is at most $C p^{1+\nu}$ since $(r^2)^{1-\nu}e^{\nu r^2}\le C e^{c_0 r^2}$.

## Returning to the actual readings

The bridge through $G$ and data processing give
$$
 I(G;Z\mid U_u,M)\le I(G;Z\mid M)
 \le I(G;X,Y\mid M)\le I(G;X,Y\mid\widehat Z).
$$
Indeed $(Z,M)$ is generated from the two opposite arms independently of $G$ given them, and $\widehat Z$ from $M$ only. The conditional information chain in [SP95 §1](probes95.md) bounds the last expression by
$$
 I(X;Y\mid\widehat Z)+I(G;X\mid Y)+I(G;Y\mid X).
$$
For example expand first at $Y$, then add $X$ alongside $G$ in $I(G;Y\mid\widehat Z)$. Conditioning also on the channel output can only decrease $I(G;X\mid Y)$ and $I(G;Y\mid X)$ by conditional independence from $G$ given the inputs. The two single-arm costs are each at most $b_*$ by [DP101 §1](period101.md), including the transport. This proves (1).

At fixed coupling, with $l=\lfloor d/2\rfloor$ for large $d$, $(\Delta+2b_*)/s^3=o(1/B)$ after space first. Hence the limiting loss density for omissions among **all** links is $O_\beta(p^2)$ as $p\downarrow0$, and on the stated detour class the exponent $1+\nu$ has a coupling-independent constant. In contrast with DE101 (6)–(7), (1) leaves an error per site at each fixed positive omission probability on extensive sets. It cannot be iterated without reconsidering the comparison law. It does not give an independent redraw given only $U_w$, a physical gap, a vacuum result or a matched continuum construction.
