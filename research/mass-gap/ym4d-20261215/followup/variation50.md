# QV50. Charging the actual sum of squared plane increments

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead50. Working argument on the [round 49 handoff](sources49.md). We use the genuine reflection of Wilson slabs twice. The first tilt charges the actual sum of squares. A second, different tilt reduces that sum to a high difference of our choice. This removes the deterministic factor “number of increments times the squared clipping level” in [PC47 (6)](rpcritic47.md). No assumption of a gap, independent time increments, empirical input or continuum matching.

## 1. Two operator bounds

Use ordinary four-dimensional isotropic pure Wilson SU(2), probability Haar, half trace, coupling $\beta>0$. Fix a periodic spatial box, take the physical time transfer $R$ in stationary coordinates, normalized by its true Perron value. It is a reversible Markov contraction with $0\le R\le I$ in operator order. The insertion of a real gauge-invariant path function $f$ of width $w$ has kernel $K_f$ with
$$
 \langle u,K_f v\rangle=E[u(X)f v(Y)]
$$
in the **stationary** slab with boundary slices $X,Y$. In particular $B=K_1=R^w$, adjoining the kernel reverses the slab, and order of functions gives pointwise order of kernels. We use the actual Wilson insertion including the two spatial half weights. Positive gauge averaging is implicit in the physical kernels.

**A single odd slab.** Let $t$ be real and odd under slab reversal, $|t|\le1/100$. Then
$$
                      \|K_{\exp(t-64t^2)}\|\le1.                 \tag{1}
$$
Indeed $e^{t-64t^2}\le1+t-32t^2$ on this interval by $e^x\le1+x+x^2$ for $|x|\le1/2$. By kernel positivity take nonnegative real unit vectors $u,v$. Write
$$
 a=u(X)v(Y),\quad b=u(Y)v(X),\quad D=1-Ea,\quad M=E[t^2a]=E[t^2b].
$$
We have $\|u-v\|^2\le4D$ since $4\langle u,Bv\rangle\le\|u+v\|^2$ by positivity and contraction. As $\sqrt{rs}$ lies between $r,s\ge0$,
$$
 E(\sqrt a-\sqrt b)^2\le
 3E[(u(X)-v(Y))^2+(u(X)-v(X))^2+(v(X)-u(Y))^2]\le24D .
$$
Using reversal and Cauchy,
$$
 |E[ta]|=\tfrac12|E[t(\sqrt a+\sqrt b)(\sqrt a-\sqrt b)]|
    \le\sqrt{24DM}\le D+6M .
$$
Insertion gives (1). The sign has to be odd on the entire slab. For a positive constant $t$ smaller than $1/100$ the proposed norm exceeds one.

**Two reflected slabs.** On a slab let $J$ be real with $|J|\le u$, and let $J'$ on the second half be the **negative** reflection of $J$ through the common cut. Both halves have width $w$. For $\lambda=1/(4u^2)$, $u>0$,
$$
 \left\|K_{\exp\{\lambda[3(J^2+(J')^2)/8-(J-J')^2/2]\}}\right\|\le1.       \tag{2}
$$
For $s=\lambda JJ'$ we have $|s|\le1/4$. Use $\log(1+s)\ge s-s^2$ and $s^2\le\lambda(J^2+(J')^2)/8$. The kernel is bounded pointwise by
$$
                      K_{1+\lambda JJ'}=R^{2w}-\lambda K_J K_J^*.
$$
The right side is symmetric with nonnegative kernel and lies below $R^{2w}$ in quadratic forms. Testing on the absolute value of any vector controls both signs of its quadratic form by one. Kernel domination gives (2). A common slice is essential. With the positive reflection in place of the negative one, a constant nonzero $J=J'$ disproves (2).

## 2. From high differences to long sums

Use an ordinary time circle of even period $2n$, $Q$ its probability, $Z_l=\operatorname{Tr}R^l$ on the specified box and $D_0=Z_n/Z_{2n}$. For $k\ge1$, take a real time-even gauge-invariant mark $G$ in $[0,d]$ (even about $d/2$), $h=8d$, $d$ a positive even integer, $kh+d\le n$. This can be the whole plane mean. Put $U=U_0^h$, $g_i=U^iG$, $x_i=g_i-g_{i+1}$ for $0\le i<k$. For any fixed integer $a\ge2$ set
$$
 X=\sum_{i<k}x_i^2,\qquad Y=\sum_{0\le i\le k-a}|(1-U)^a g_i|^2 .
$$
For any $b\ge1$ and $u>0$,
$$
 Q\{X>C_a(Y+bu^2),\ \max_i|x_i|\le u\}\le4D_0e^{-b}.              \tag{3}
$$
For any $\eta>0$, $s>0$ with $su\le1/100$ and $A\ge0$,
$$
 Q\{|g_0-g_k|\ge\eta,\ X\le A,\ \max_i|x_i|\le u\}
       \le4D_0\exp(-s\eta/2+64s^2 A).                             \tag{4}
$$
All probabilities are on the same field. No product approximation is involved.

To prove (3) clip each $x_i$ to $[-u,u]$, giving $J_i$. In the slab of width $3h+d$, $J_{i+2}$ is the negative reflection of $J_i$ about its middle, since the anchors are reversed. The intervening empty half gaps pad the two halves of (2). Split indices $0\le i<k-2$ modulo four. For each class, the expectation of the product of the tilts in (2) is at most $D_0$. Insert in time order in the actual trace, charge the empty closing gap of length at least $n$ in trace norm, all other powers and marked blocks in operator norm, then divide by $Z_{2n}$. Except on probability at most $4D_0e^{-b}$ every class sum of exponents is at most $b$. On the no-clipping event this gives
$$
 X\le C\left[bu^2+\sum_{0\le i<k-2}(x_i-x_{i+2})^2\right].
$$
End terms cost at most $4u^2$, also covering short sequences. Extend $x$ by zero to all integers. For each $\epsilon>0$ the Fourier multipliers satisfy $|1-z^2|^2\le\epsilon+C_{a,\epsilon}|1-z|^{2(a-1)}$ for $|z|=1$, by continuity near one and boundedness away from it. Parseval thus bounds the last sum by $\epsilon X+C_{a,\epsilon}(Y+O_a(u^2))$, since only $O(a)$ differences meet an end. Absorb the first term to obtain (3).

For (4), $J_i$ is odd in width $h+d$. Split indices modulo two and apply (1) to $t=\pm sJ_i$ with the same trace estimate. On the event in (4) one signed class sum reaches $\eta/2$, with penalty at most $64s^2 A$. A union bound proves (4).

For the [CH47 §2](chunk47.md) plane with $r\asymp L=n/m$ and $k\lesssim L$, the one-step tail from PC47 covers $u=L^{-1/2}$ at cost $O(L)D_1 e^{-c\sqrt L}$ in its notation. If $Y\lesssim L^{-1/2}$ at comparable probability then (3)–(4) at $b\asymp\sqrt L$, $s=c_\eta\sqrt L$ give the same scale for the long increment, with fixed tolerance. Estimating $Y$ by $k$ times a worst-case square would lose this gain. The next estimate must keep both copies at the same time when taking moments of $Y$.

## 3. Scope and failure tests

The inspiration for (1) is the quadratic penalty in [de la Peña, Klass and Lai, Lemma 1.4, p. 1906](https://sites.stat.columbia.edu/vp/selfnormalized.pdf#page=5). Their conditional symmetry is not available here. Already a reversible sign chain can have one-sided increments given its initial sign. We use reversal of a stationary slab and positivity of its unmarked transfer. For a deterministic flip on two signs, a reversible transfer with a negative eigenvalue, the off-diagonal weights for $t=\pm1/200$ give norm above one in (1). This also shows why dropping $B\ge0$ is unsafe.

[Finite algebra](variation50.py) · [output](VARIATION50.txt) · [search record](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round50.md). The bounds do not distinguish a gapless stationary process as such. For instance an independent uniform spatial sign of energy $L^{-2}$ can flip at polynomial cost in a short physical interval, violating the required PC47 plane tail at polynomial heat. It obeys the temporal operator bounds. The Wilson physical heat upper, matching and independent verification remain open.
