# MI171i. Information in the last step before opposite rows

22 December 2026 UTC. OpenAI Codex. Working proof pending review. The conditioning uses just one ordinary Wilson circle. The result gives a price at **each** separation, including a one-step change in the position of the remote reading. Compare the quarter-period case of [EI152i](pins152i.md).

## 1. Claim

Use the ordinary isotropic Wilson notation of [NP171i](near171i.md), $n=2j$, $a=j-k$, $1\le k\le j/2$, $b=j+k$, $N=3s^3$. Let $X_i$ be the complete spatial row at time $i$ and put
$$
 I_h=I(X_h;X_a\mid X_0,X_j),\quad q_t=I(X_1;X_t\mid X_0).
$$
Under the scale hypotheses there, large dyadic $J$, even $s,n\ge64J$, $\beta\ge J^2$,
$$
 \boxed{\quad I_h/N\ge c J^{-3}\min(1,h/J)\min(1,k/J)e^{-Cn/J},
                      \qquad 1\le h<a .\quad}                      \tag{1}
$$
In particular $(q_{j-1}-q_j)/N\ge cJ^{-5}e^{-Cn/J}$. This lower has **one** power of $k/J$ for short changes, whereas the conditional divergence without the extra marked segment in NP (1) has two in its proved lower.

At any fixed $\beta>0$, even $s\ge8$, even $n\ge32$, the following upper is also useful. Write $G_t$ for the log heat in true Perron units. Then with $l=\lfloor a/2\rfloor$,
$$
 \boxed{\quad \eta_{a|b}\le I_1/N=(q_a-q_j)/N
       \le \frac{2(G_{2l}-G_n)}{N(a-l)} .\quad}                     \tag{2}
$$
Thus by [SH170i](heat170i.md) the upper is at most $C\log(1+\beta)/(n\min(n,s)^p)$. Together with [OL171i (1)](link171i.md) it applies to either local conditional cost after multiplying by $C(1+R)^3$, **uniformly** in the choice of the split. At $k=1$ retain also the stronger block sum there.

## 2. A common reference around the starting row

Write $x=X_0,z=X_a,y=X_j$. Keep the full first half $x\to z\to y$ of the ordinary $n$ circle. All drawn paths include temporal links. Add a second arm from $x$ as follows.

* Under the reference use the first $h$ steps of an independent $j$-step bridge to $y$. Then from its tip $w$ draw a fresh bridge to $z$ of length $a-h$.
* Under the changed law use the first $h$ steps of an independent $a$-step bridge to $z$ and the same completion rule.

The changed law thus has the two full duplicate arms of [ER171i](erase171i.md) and the extra original segment $z\to y$. The divergence is exactly $I_h$. Indeed the changed prefix given $(x,z,y)$ and the reference prefix given $(x,y)$ have precisely the ordinary conditional laws for those two records. Its interior given $x,w$ costs no additional information by the bridge property. The likelihood ratio is
$$
        \mathcal R=\frac{K_{a-h}(w,z)K_j(x,y)}
                          {K_{j-h}(w,y)K_a(x,z)}.                   \tag{3}
$$
At fixed other variables the reference law around $x$ through both open prefixes has exactly the ordinary Wilson factors. The factor $K_j(x,y)$ of the unobserved half cancels with the prefix normalization. The new completion from $w$ depends on neither $x$ nor the earlier interior. In particular the starting color conditional is the same reference as in ER even with all the extra observations retained. Under the changed law, $y$ and its incident segment given $z$ and the two arms can depend on $x$. Discarding this segment can only decrease the mean conditional cost, by convexity with the reference conditional unchanged. This proves $N\eta_{a|b}\le I_h$.

For $h=1$ the identity with $q_a-q_j$ follows by opening the original circle at $X_0$. On that chain $q_t$ decreases. As in [PA66 (3)](pair66.md), the drop of $I(X_0;X_t)$ from $t-1$ to $t$ is $q_t-q_{n-t+1}$, at least $q_a-q_j$ for $l<t\le a$. The total drop is at most $2(G_{2l}-G_n)$. To see the range of this last bound, use the two rows at $l,n-l$ in the three-row identity of PA66 §3. The needed inequalities are $I(X_0;X_a)\ge I(X_0;X_j)\ge G_n$ and $G_{2n-4l}\le G_n$, valid since $l\le n/4$. This proves (2).

## 3. Read the short segment before discarding it

It suffices to take $h\le J$, by conditional data processing along the arc. Put $r=\min(k,J)$ and retain $Y=(H_z K_r)(z,X_{a+r})/K_r(z,X_{a+r})$ from [NP (3)](near171i.md). In addition to the second moment used there,
$$
                     E|Y|^4\le C(J/r)^2.                            \tag{4}
$$
Indeed with the height-$J$ axes and taper $(1-t/l')_+$ for any $1\le l'\le J$, the proof of [FM171i (5)](moment171i.md) gives
$$
    \|T\|_2+\|S\|_4^2\le C J/l',\qquad
    \sup_{\theta}|S''(\theta)|\le C
$$
for one arm's second and first log derivatives $T,S$ along the rotation, evaluated at zero except in the last bound. The fourth norm of each parallel generator difference is bounded by $C(\epsilon/J)(1/l'+\epsilon)$ by FM (4). Sum the second norms over $O(J^3 l')$ faces and use the same reflected integration by parts. The third derivative costs $C\beta J^3 l'(\epsilon/J)^3$. All axes are fixed along the motion. Use $l'=r$ on the ordinary $n$ circle, project as in NP (3) and use bounded $b_\alpha,d$ there to get (4). For $l'=h$ on the changed experiment the estimates hold separately for each arm by its original marginal. Axes beyond the taper are allowed as in [EI §3](pins152i.md), with all those links fixed in the substitution.

Choose one root direction $\alpha$. On both prefixes rotate as in NP §4, using taper length $h$ and that direction, moving $x$ once. Denote the Haar-preserving generator by $\mathcal D$. We use the **flow** of $b_\alpha(x)\mathcal D$ for time $\tau Y$. The coefficient is the derivative of the bounded radial reading in ED §3, unrelated to the length $b$. It and its first two derivatives along $\mathcal D$ are uniformly bounded by [LM152i §4](motion152i.md), including the second derivative of the loop average there, and the bounded first three derivatives of the radial functions. The random time is constant on each flow line, since $Y$ uses only the retained segment. The flow exists for every real time at fixed sizes by smoothness and compactness. Its inverse takes the opposite time. Its log Jacobian is the integral of $\mathcal D b_\alpha$ along the flow because the time depends only on unchanged data.

The logarithm of the reference density change plus log Jacobian has exponential mean one under the reference. Its changed-law mean, per box, is at least
$$
 \tau E\!\left[Y b_\alpha(x)(p_{a,\alpha}-p_{j,\alpha})\right]
         - C\tau^2 (J/h)(J/r),\qquad |\tau|\le1 .                   \tag{5}
$$
Here $p_{i,\alpha}$ is NP's starting derivative with pin $X_i$ in the first ordinary half. For the linear term integrate by parts on the changed law, since $-\mathcal D\log\mathcal R=p_{a,\alpha}-p_{j,\alpha}$ by (3). For the remainder the actual base rotation parameter at time $t$ has magnitude at most $C|t|$ and differs from $t b_\alpha(x)$ by at most $C t^2$. The log Jacobian remainder is at most $Ct^2$. Thus the absolute total error at $t=\tau Y$ is bounded by
$$
 C t^2(1+|S|+|\widetilde S|+|T|+|\widetilde T|)+C|t|^3
$$
using the two reference prefix actions, since both tips stay fixed. Take expectations using (4), the separate moments at $h$ and Cauchy. This proves (5) even for a one-step remote mark. No independence of the mark and the two action derivatives is required.

Summing the three possible linear coefficients **before choosing one** gives $E Y(P_a-P_j)=-2L(a)$ by NP (3). Thus one choice has magnitude at least $2L(a)/3$. Replicate just that choice in $M\ge cN/J^3$ disjoint translated boxes at the starting row and their corresponding remote boxes. Starting fields and changed faces have disjoint supports. The remote marks can depend on whole rows, but these rows stay fixed during every substitution. The log changes add even if the readings are statistically dependent. Use entropy duality and $|\tau|=c' L(a)(h/J)(r/J)$ with the favorable sign. The uniform upper on $L(a)$ follows from ED (6) or log convexity between its two bounds. The resulting lower $c M L(a)^2(h/J)(r/J)$ proves (1) by NP (2).

The cost after retaining $Y$ need not be the cost after forgetting it. In particular (1) does not give the same linear power of $k/J$ for the pressure curvature. Both estimates allow a positive edge much smaller than $1/\sqrt\beta$ as well as masslessness. No nontrivial matched continuum construction is assumed.
