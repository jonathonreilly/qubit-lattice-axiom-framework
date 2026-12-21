# EV122. Evolving sets for alternating Wilson slabs

21 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-lineage working proof. No independent review, empirical input or framework axiom.

Use [TM121 §1](transfer121.md)'s supplied isotropic four-dimensional pure SU(2) Wilson circle, with probability Haar, action $\beta(1-\operatorname{ReTr} U_p/2)$, both magnetic halves, all time transports and the actual Perron division. Use the ordinary law throughout, or the neutral law throughout with all reference center variables. Take its index convention, $R_1$ odd, $4d\mid L$, even $n$ with $2\le n<L/(2d)$. Write $\pi_i$ for the true marginal of $R_i$, $\mu$ for that of $Y=X_0$, and $r_i$ for their joint density against $\mu\otimes\pi_i$. All logarithms are natural.

## 1. A stopped lower bound on affinity

Start with $y\sim\mu$. For $t\ge0$ write $A_1(t)=\{x:r_1(y,x)>t\}$ and draw $t$ with density $\pi_1(A_1(t))$. At a current set $A=A_i$ of mass $p=\pi_i(A)>0$, put
$$
 s(z)=P(R_i\in A\mid R_{i+1}=z),\quad
 A'(u)=\{z:s(z)>u\},\quad p'(u)=\pi_{i+1}(A'(u)).
$$
Use the stationary backward bridges in $s$, ignoring the original label. Draw $u\in[0,1]$ with density $p'(u)/p$ and take $A_{i+1}=A'(u)$. Both draws are normalized by integrating indicators. Zero-mass choices cost zero. Use the filtration of the label and thresholds alone, write $\widehat P$ for this law and put $p_i=\pi_i(A_i)$.

For every stopping time $1\le\tau\le n$ in this filtration,
$$
 \widehat E\sqrt{p_\tau}\le\widehat E\sqrt{p_n}
 \le \int \sqrt{r_n}\,d\mu\,d\pi_n
 \le Z_L^{-1/2}.                                                \tag{1}
$$
In particular if $\widehat P(\max_{i\le n}p_i\ge e^{-b})\ge e^{-a}$ for $a,b\ge0$, then $G_L=\log Z_L\le 2a+b$. A uniform lower strictly above $1/\sqrt2$ on the left gives a strict margin below two for the trace at that period.

For the proof, run the true forward chain with no fixed readings. Draw the initial threshold uniformly in $[0,r_1(y,R_1)]$. Conditional on $y,t$ the first skeleton has law $\pi_1$ restricted and normalized on $A_1(t)$. Given such a restricted law at step $i$, the unpinned update gives the next row density $s(z)/p$ against $\pi_{i+1}$. Now draw $u$ uniformly in $[0,s(z)]$. This gives exactly the threshold law above and conditional density $1_{A'(u)}/p'(u)$ for the new skeleton. All sets are measurable functions of the finite threshold history by kernel integration. No law on a space of arbitrary subsets is required.

Consequently at fixed label $r_n(y,z)=\widehat E[1_{A_n}(z)/p_n\mid y]$ almost everywhere. Concavity of the square root gives the middle bound of (1). Projecting to the antipode of $Y$ increases affinity by the same concavity. The joint law there is unchanged by [TM121 (2)](transfer121.md), so the projected affinity is
$$
 Z_L^{-1/2}\langle\sqrt\mu,K_{L/2}\sqrt\mu\rangle\le Z_L^{-1/2}
$$
by positivity of the kernel and contraction of the top-normalized operator. Finally $\int_0^1 p'(u)^{3/2}du/p\ge\sqrt p$ by Jensen. Apply bounded stopping to this submartingale, stopping at first passage or $n$ for the event bound. Revealing the physical rows in the stopping filtration would require a new proof.

## 2. Starting cost and one expansion

Set $\ell_i=-\log p_i$ and $B=2G_{2d}+G_{2L-4d}-2G_L$ as in [IR121 (1)](initial121.md). For $x\ge0$,
$$
 \widehat P(\max_{i\le n}\ell_i>B+x)\le (7/4)^{4/5}e^{-x/5}.       \tag{2}
$$
Indeed $p_i^{-1/5}$ is a supermartingale since $\int p'^{4/5}du\le p^{4/5}$. With $p_y(t)=\pi_1(A_1(t))$ and $w=1+(te^{-B})^{1/3}$, the initial order-$4/3$ comparison and integration of indicators give $\int p_y w\,dt\,d\mu\le7/4$. Hölder bounds $\int p_y^{4/5}dt\,d\mu$ by $(7/4)^{4/5}(\int_0^\infty w^{-4}dt)^{1/5}=(7/4)^{4/5}e^{B/5}$. The integral uses $3\int_0^\infty v^2(1+v)^{-4}dv=1$. Stop at first exceedance.

At fixed threshold history, draw the adjacent pair from stationarity conditioned on $R_i\in A$, completing interiors by their true conditionals. Denote this draw by $P_A$. Let $W\ge0$ have mean at most one under the stationary backward conditional $\nu_z$ at almost every new skeleton $z$, **before** restricting the old skeleton to $A$. It may use the current threshold history as a fixed parameter. A [PS121 (2)](score121.md) weight ratio under a triangular Haar multiplication is an example. For $a\ge g\ge0$,
$$
 \widehat P(p_{i+1}\ge e^g p\mid\text{history})
 \ \ge\ E_{P_A}\min(1,e^{-a}/s(R_{i+1}))-e^{g-a}
 \ \ge\ P_A(W\ge e^a)-e^{g-a}.                                 \tag{3}
$$
For the first bound retain $0\le u\le e^{-a}$ and discard thresholds with $p'(u)<e^g p$ at a cost at most $e^{g-a}$. The retained integral before discarding is $\int\min(s(z),e^{-a})\,d\pi_{i+1}(z)/p$. For the second bound $\nu_z(A\cap\{W\ge e^a\})\le\min(s(z),e^{-a})$. Allowing $W$ to use a threshold selected from this same step would invalidate the fixed-history argument.

For example take $d=m$, $s_{\rm spatial}=m^{12}$, $S=m^{11}$, $L/m\sim C\log S$, $n$ the largest admissible even index and $B\le S^b$ at polynomial coupling. Fix $0<\delta<1$, $0<\kappa<1$ and $0<\rho=\rho(S)\le1$. By (2) start with $\ell_1\le S^b+10$ at probability at least $1/2$. While $\ell_i>S^\delta$ set $g=\kappa\ell_i$, $a=g+\log(2/\rho)$. If the last probability in (3) is at least $\rho$ on almost every history starting in that range and succeeding so far, each next success has conditional probability at least $\rho/2$. Success means $\ell_{i+1}\le(1-\kappa)\ell_i$. At most
$$
 k=\max\{0,\lceil\log((S^b+10)/S^\delta)/[-\log(1-\kappa)]\rceil\}
$$
successes are needed. For large enough fixed $C$, $k\le n-1$. Stopping at the first target hit, (1) gives $G_L\le S^\delta+2\log 2+2k\log(2/\rho)$. Thus even $\rho=\exp(-S^\delta/\log S)$ suffices. Unlike a backward product of trial weights, (3) permits selection based on all previous **thresholds**. It requires the actual conditional hit probabilities and a lower bound on a sequence of successive events. No such Wilson estimate is established.

## 3. Controls and sources

Use $M$ independent symmetric signs with transfer $(1+rxy)/2$ per $d$, $0<r<1$, on a circle of $2h=L/d$ steps with $h$ even. Orient every sign by its label coordinate. With $c=r/(1+r^2)$ the first density is a product of $1+c(x_-+x_+)$ over coordinates. All initial sets increase in the coordinatewise order. Conditional old signs are independent given the new array and their plus probabilities $(1+c(z_-+z_+))/2$ increase. Coupling by the same uniforms preserves increasing sets under each threshold. An increasing set contains the bottom array precisely when it is the whole space. Evaluating the mixture density there gives
$$
 \widehat P(A_n=\text{whole}\mid y)=r_n(y,\text{bottom})=(1-(2c)^n)^M.
$$
For each sign the forecast of the oriented label starts as the linear combination $c(x_-+x_+)$, and every backward substitution multiplies the coefficient sum by $2c$. Independence gives the product. With fixed $r$ and $M=\lfloor S^3\rfloor$, the last display tends to one at sufficiently large fixed $C$ and maximal $n$. In contrast a single sign with $r=e^{-S^{-2}}$ gives $Z_L=1+r^{2h}\to2$, precluding the strict margin. Replacing $\nu_z$ by the independent old law gives $s(z)=p$ and full mass after one shift, falsely forcing $Z_L\le1$ even for one fixed $0<r<1$.

[Exact controls](evolve122.py) enumerate one sign with $h=4,6$, verify the full mixture and original antipode, enclose the square roots outward with rational endpoints and test (3) for the all-spin flip and the conditional inverse hit on $A$. The controls use shorter circles than TM121's working mesh, for which the support argument still holds. They concern finite comparison chains only. No sampling complexity bound follows from a history probability alone.

The finite evolving-set transform is due to [Ben Morris and Yuval Peres, §5 (28)–(29)](https://arxiv.org/pdf/math/0305349#page=11). See [Ravi Montenegro, Remark 2.2.3 and Lemma 2.3.2](https://arxiv.org/pdf/math/0607031#page=10) for non-point initialization and mean drift. The initial mean log cost is the label average of [Daniel Goc and Gergely Flamich, Definition IV.1](https://arxiv.org/pdf/2401.16579#page=3) in nats. Their Lemma IV.1(iv), proof (5)–(6), compares that mean with relative entropy in bits. We derived the needed moment directly. Searches of main and open PRs for evolving sets returned no relevant hits. No priority claim. The uniform gain, late test on the same sequence, total interacting match and independent verification remain open.
