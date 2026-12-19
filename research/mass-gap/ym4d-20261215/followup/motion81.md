# MV81. Changing a positive density of links on the conditional square

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof using [SQ81](square81.md), [GF80 §2](frames80.md) and [NS75 (1)](noise75.md). Independent verification open.

## 1. Change on the initial cube

Use exactly the Wilson setting and good exteriors of SQ81 §2, $j\ge2$. At $(x,y)\sim S$, change $x$ into $x'$ without changing $b$ or resampling $y$. Consider **either** experiment.

* Rotate a specified list of links on the cube by deterministic left multiplications $\exp(\theta_i)$ in unit quaternions. Require that every spatial link incident to the starting vertex of a rotation belongs to $x$. Take $w=(\beta+\beta^2)\sum_i|\theta_i|^4$.
* Independently at each of the $3V$ links replace the entry by fresh probability Haar with probability $0\le q_0\le1/2$. Take $w=(e^{12\beta}-1)^2\,3V q_0^2$. There is no rim restriction in this experiment.

With $B(z)=\log(D(z)/p(z))$ and $Q_x$ the law of $y$ in the **original** conditional pair given $x$, write
$$
 H=\log\frac{dQ_{x'}}{dQ_x}(y)=i(x',y)-i(x,y),\qquad
 F=B(x')-B(x).
$$
In particular the true starting marginal is used even at the displaced input. For absolute $c,C>0$,
$$
 \boxed{\quad \log E\exp\{c(|H|+|F|)\}\le C(1+\Delta+d+w).\quad}    \tag{1}
$$
This holds with the normalized conditional square as input, and also with the ordinary circle pair $R$. With the **entire** remote plane in the conditional experiment, (1) still holds with $C\beta j L^2$ added on the right. The assertion is for the likelihood evaluated at a draw from the indicated law. It gives no supremum over configurations and does not assert that the total variation is small.

In particular, fix the coupling. Take $j\to\infty$, $j=o(L)$. In the second experiment the probability that either log changes by more than $\epsilon q_0 V$ is at most $\exp(-c'\epsilon q_0 V)$ for all sufficiently small **fixed** $q_0>0$ depending on $\epsilon,\beta$ and then all sufficiently large sizes. For the deterministic rotations with lengths at most $t$, use $\epsilon t^2 V$ and sufficiently small fixed $t>0$. These are exponential bounds at a positive density. For angles of order one the fourth power gives no such saving.

## 2. Keeping the displaced measure

Let $L_x,L_y$ be the **functions of both variables** in SQ81 (1). Put $M=|L_x|+|L_y|$. Cauchy and that estimate give
$$
 E_S e^{M/6}\le 1+\exp(2\Lambda/3).
$$
At the new point $B_y$ of SQ81 does not change. Thus $H$ is just the change of $L_y$. Also $B_x=i-L_x$ differs from $B(x)$ by at most $2d$. Therefore
$$
     |H|+|F|\le 2M(x',y)+2M(x,y)+4d.                             \tag{2}
$$
The two different conditional residuals in this step are essential.

For the deterministic rotations we may randomize the directions by independent adjoint Haar rotations at their starting vertices, using a common frame for the links from each vertex. Indeed all the functions in (2) are invariant under these local gauge changes of $x$ alone. The fixed $b$ is unchanged by the rim restriction. The conditional density has this invariance by finite gauge invariance of the Wilson rule, disintegration and continuity. One can first use a countable dense set of gauges on each finite list to fix the null set. The same holds for the ordinary periodic pair, including its diagonal return, by making the gauge changes on the initial slice. Conjugating the prescribed motion by each gauge and changing variables in the initial integral therefore leaves the expectation in (1) unchanged. This would fail for an arbitrary field-dependent choice of the angles.

Call the resulting channel $K$ in either experiment. On the ordinary circle
$$
                     \int (d(RK)/dR)^2\,dR\le e^{Cw}.              \tag{3}
$$
In the first case use GF80 (2) at $k=2$ on the full torus, then conditional Jensen on the two rows. Only the affected plaquette log weights enter, each selected link occurs just once in each such face and the vertex counts are bounded independently of the sizes. The proof there changes variables by the ordered product of the two frame draws. In the second case use NS75 (1) at exponent two and duration $-\log(1-q_0)\le2q_0$ on the same torus. The flags are integrated out since $M$ at the new point uses only that point. The expectation still averages over actual replacements. The bound would not apply with their flags included in the changed density against the old unmarked law.

Now $e^{-4d}\le S/R\le e^{4d}$ before and, by positivity, for the ratio of images under $K$ as well. Thus
$$
 \int (d(SK)/dS)^2\,dS\le e^{12d+Cw},\qquad
 E_{SK} e^{M/12}\le e^{6d+Cw/2}(E_S e^{M/6})^{1/2}.
$$
Applying Cauchy across the actual coupling in (2) proves (1), for instance with $c=1/48$. The input can be changed to $R$ at cost $4d$. For the remote extension, SQ81 §2 gives both the projected density comparison and the $4jB_{\rm cut}$ bound on the additional log at either input, $B_{\rm cut}=C\beta L^2$. These apply also at the displaced argument by absolute continuity. This proves the claimed extension, including the probability assertions by Markov.

## 3. The marginal at two exterior values

The ordinary circle version has a further consequence. Let $b_1,b_2$ be **any** two good exteriors. On the same ordinary sample and motion,
$$
 \log E_R \exp\left(c'\left|
     \log\frac{\pi_{b_1}(x')\pi_{b_2}(x)}
                   {\pi_{b_2}(x')\pi_{b_1}(x)}\right|\right)
                    \le C(1+\Delta+d+w).                          \tag{4}
$$
Subtract the two $F$'s to cancel the identical periodic return and apply Cauchy. Here $\pi_b=p$ in SQ81. The signs of the two occurrences of the displaced density are opposite. The expectation under the common reference avoids switching between two conditional squares for the same sample.

Applying (4) repeatedly to random replacements does not give a free passage to an independent input. After $k$ rounds the discarded flags give total replacement probability $1-(1-q_0)^k$. The change of law in (3) charges the square of that accumulated probability while it is small. Reapplying (1) as if each round began on $R$ would discard this cost.
