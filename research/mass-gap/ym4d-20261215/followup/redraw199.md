# RD199. Charge only the information in one more posterior row

26 December 2026 UTC. Working result on the ordinary isotropic pure four-dimensional Wilson SU(2) measure, probability Haar, action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$. The reduction needs a prediction estimate. At comparable intervals the reduced price still has the full volume order on the massless Wilson control of [CI198](critic198.md) with the chart hypotheses there.

## 1. One more sample

Use [MA198 §1](mask198.md), with $H=2j$, $r+t=j$, $r,t\ge1$, even spatial side $s$, full rows $X=X_0,U=X_r,Y=X_j$ and both spatial half weights, temporal link integration and Perron normalization at this volume. Write $k_{xu}$ for the true posterior of $Y$ given $X=x,U=u$. In stationary coordinates it has density
$$
  K_t(u,y)K_j(y,x)/K_{j+t}(u,x)
$$
against the stationary probability $\pi$. The $(X,U)$ law is $K_r(x,u)K_{j+t}(u,x)\pi(dx)\pi(du)/\operatorname{Tr}K_H$. Draw $Y'$ **independently of the entire circle conditional on $X,U$**, from $k_{XU}$. Define
$$
 \mathcal R=I(U;Y\mid X,Y')
   = I(U;Y\mid X)-I(Y;Y'\mid X)
   = \inf_{\gamma_{x,y'}} E\, D_{\rm KL}(k_{XU}\Vert\gamma_{X,Y'}).        \tag{1}
$$
These identities follow from conditional independence and the chain rule. The minimizing law is the posterior mixture given $X,Y'$. Every cost in (1) is for **one** further row. Reusing the same opposite row twice instead would always give zero. In particular
$0\le\mathcal R\le Q_r(t)\le W_*$ of [RR197 (2)](ratio197.md).
The saving $I(Y;Y'\mid X)$ is strictly positive if $Q_r(t)>0$. Indeed conditional independence of the two samples given $X$ alone would make the conditional variance given $X$ of every $k_{XU}(A)$ zero, testing a countable determining class of sets $A$.

Choose any list of invariant real marks $|F_i|\le1$ in the first arm $[0,r]$, $1\le i\le n$, with a common final face. Produce private signs of these means given the field. Let
$$
 d_i=E[S_i\mid X,Y',S_{<i}],\quad
 P_i=E[d_i\mid\text{first arm}],\quad D_i=F_i-P_i,
 \qquad e_*^2=n^{-1}\sum_i E P_i^2 .
$$
The average defining $P_i$ integrates both the independent posterior row and the private prefix. The predictors $d_i$ use an ordinary unreplicated conditional law since $(\text{first arm},Y')$ has the true marginal. For spatial translates $F_i$ of a common $F$, in the reflected form of [IP191 (4)](offset191.md),
$$
 \boxed{\quad
 \sum_i B_{D_i}(2t)\le2\mathcal R,\qquad
 \sqrt{B_F(l)}\le e_*+\min(1,2\mathcal R/n)^{l/(4t)}
                 \quad(0<l\le2t).\quad}                           \tag{2}
$$
Indeed $E[S_i-d_i\mid X,Y]=E[D_i\mid X,Y]$ by averaging **before** reflection. Its squared second norm is the return at $2t$ by conditional independence of the arms. Enlarge the conditioning by $Y',S_{<i}$ and apply binary Pinsker on that same prefix. Summing gives at most $2I(S;Y\mid X,Y')\le 2\mathcal R$ since the first arm and $Y$ are screened by $X,U$ even with this new sample given. At zero gap $B_{D_i}(0)\le E D_i^2\le E(S_i-d_i)^2\le1$. Apply log convexity to the average return and the direct sum triangle inequality, as in IP191. The opposite row itself cannot be put inside the marked arm.

## 2. Physical test and noncircular estimate of the prediction loss

Take the common sequence and spatial grid of [MA198 §3](mask198.md) with $r/j\to\alpha\in(0,1)$, $m,L=s/m\to\infty$, $j/m\sim C_*\log L$, and the time difference $F=(J-\tau_{-\lceil m\rceil}J)/2$ of any tested bounded invariant word $|J|\le1$ of bounded physical widths. Under [TS196 (1)](stack196.md), the **same** estimate as MA198 (4) holds up to a constant for $e_*^2$. Indeed upper bound it by $n^{-1}\sum_i E d_i^2$. In the auxiliary layers ending at $r-4ku$ take the two pin groups at $-4ku$ and $j-4ku$, shifting both with the layer. Both groups are separated from the whole record and each other by gaps at least $D$ eventually, since $W,D=o(j)$. The three-group kernel bound of TS196 (5) costs at most $3G_D(s,s,s)$, using the original unreplicated measure. The unconditional spatial entropy comparison and one-site temporal estimate are unchanged. Restrict each prefix to the same layer and its own two pins by conditional Jensen. By time translation every layer now costs the same, proving the bound. Alternatively a vanishing exterior predictor as in IP191 (2) suffices when both rows and earlier marks are outside.

Thus $e_*=o(1)$ and $n=L^{3+o(1)}$ suffice with
$\mathcal R\le L^{\delta+o(1)}$ for some $0\le\delta<3$. For each fixed $l/m\to v>0$,
$$
 \limsup B_F(l)\le e^{-\gamma v},\qquad
 \gamma=(3-\delta)/(2(1-\alpha)C_*).
$$
Under a match of the undifferenced fixed-time returns to a finite positive Laplace measure, the multiplier is $(1-e^{-E})^2/4$. Taking $v\to\infty$ last excludes $(0,\gamma)$, including arbitrarily small overlaps. Given totality and a separately simple vacuum on this reconstruction, spectral calculus gives the factor $e^{-h\gamma}$ on every surviving orthogonal norm after any wait for any fixed increment $h>0$. Static signs remain invisible to the time difference.

## 3. Actual lower and adverse checks

Under CI198 §1, with $r/t$ bounded above and away from zero and $V=(s/t)^3\to\infty$,
$$
                         \mathcal R\asymp V .                        \tag{3}
$$
Use (1) and CI198 (2) above. If $\mathcal R/V\to0$ on a subsequence, repeat CI198 §4 with $q\to\infty$ slow enough that $q\le\sqrt{t/\beta^{1/5}}$ and $(\mathcal R/V)e^{Cq}\to0$ for every fixed $C$. At resolution $M=t/q$ and pitch $t$, take $n=\lfloor s/t\rfloor^3$ magnetic differences ending at $r$. Both pins and all earlier marks are outside every fixed enlarged box eventually. The single-copy law of $(S,X,Y')$ and [EX197 (1)](exterior197.md) give $e_*\to0$. At $l=\lfloor Mv\rfloor$ for sufficiently large fixed $v$, [MW197 (3)](maxwell197.md) gives a positive limiting return, contradicting (2) since $l/t\sim v/q$. This changes the readings only. For independent massive binary chains of [MA198 §4](mask198.md) the earlier bound $L^3 e^{-2\mu t/m}$ still suffices.

The subtraction in (1) is not automatic for a superficially similar four-row test. If $Z=X_{H-r}$ on the actual circle, then $U,Z$ are iid given $X,Y$. With $c$ as in CI198 (3),
$$
 I(U;Y\mid X,Z)=c(t)-c(j)-c(2t)+c(2t+r)
              =Q_r(t)-I(U;Z\mid X).
$$
The formula follows by taking the log of $K_t(U,Y)K_{r+2t}(X,Z)/(K_j(X,Y)K_{2t}(U,Z))$ on the circle. These two subtractions need not agree from conditional symmetry alone. For constant $X$ take $U$ uniform on $N$ labels, $Y$ revealing $U$ with probability $p$ and giving an erasure otherwise. Then $Q=p\log N$, $\mathcal R=p(1-p)\log N$, but $I(U;Y\mid Z)\le h_2(p)$ since $U$ is known from $Z$ whenever a reveal occurs. Conversely if $Y$ is uniform and $U$ is its erased copy, the two roles reverse. These finite channels allow an arbitrarily large saving in (1) and disprove a constant-factor replacement by the four-row difference based just on the sampling identities. They are not Wilson counterexamples. Strict positivity follows by a sufficiently small mixture with the independent product at each finite size. No power improvement on interacting Wilson dynamics has yet been shown.

**Decision.** Keep the actual redraw cost. Test how much of $I(Y;Y'\mid X)$ can be subtracted at a common interacting calibration by bounding the conditional log likelihood against the posterior mixture in (1). Do not infer that saving by interchanging the two sides of the channel. With $k$ independent copies of the whole experiment, costs and log normalizations add. Further conditionally independent rows sharing $X,U$ cost the successive increments $I(U;Y_{k+1}\mid X,Y_{1:k})$, decreasing by conditioning and independence given $X,U$. The two-pin prediction argument does not cover that entire record. Direct evaluation of (2) requires conditional sampling at the actual pin and prefix, with separate new coins and posterior rows on the two reflected arms. No efficient sampling guarantee. [Finite diagnostics](redraw199.py) test the original circle, the redraw and the failed symmetry. Same-lineage review only. No independent or formal verification.

## 4. Nearer observed rows and more replicas

Take $0<a<r$, $0<b\le t$. Keep $V_0=X_{r-a}$ on the actual first arm and sample $W$ at distance $b$ along a separate bridge from $U$ back to $X$ of length $j+t$. This uses density $K_b(U,w)K_{j+t-b}(w,X)/K_{j+t}(U,X)$. In (2) put $X,V_0,W$ in the predictor. Integrate the new $W$ and private prefix before reflection. The same proof charges only
$$
 \begin{aligned}
 \mathcal R_{a,b}&=I(U;Y\mid X,V_0,W)\\
 &\le\min\{\mathcal R,\,
        c(t)-c(t+a)-c(t+j)+c(t+j+a)\}.                         \tag{4}
 \end{aligned}
$$
Indeed $(V_0,W)$ are independent given $X,U$, also independent of $Y$ there. Subtract $I(W;Y\mid X,V_0)$ from $I(U;Y\mid X,V_0)$ to get the left side. The latter unsubtracted term is the displayed difference from the actual bridge between $V_0,X$, by the likelihood $K_t(U,Y)K_{t+j+a}(V_0,X)/(K_{t+a}(V_0,Y)K_{t+j}(U,X))$. For the first upper drop $V_0$ and process $W$ forward along its own bridge to a new $Y'$. This can only reduce $I(W;Y\mid X)$ by data processing. Thus **both** savings are available without a replica of the full lattice.

For (4) the observed $(X,V_0,W,S)$ again have the true joint law. In §2 require $r-a,a,b$ each larger than $W_{\rm list}+D$ by a margin diverging in physical units, with $W_{\rm list}$ the temporal span of TS196. Use the same entropy argument with four separated groups. On the power sequence in §3, if $a/t,b/t$ stay bounded below and $(r-a)/t$ stays bounded below, the proof of (3) is unchanged for $\mathcal R_{a,b}$, since all pins are still exterior. For $a=o(t)$, CI198 §2 bounds the second price in (4) by $O((a/t)(s/t)^3)$ using $c(t)-c(t+a)$ alone. No lower of matching order for (4) there follows by this proof.

For $k\ge1$ further comparison is possible without treating multiple pins as an ordinary joint law. Draw $Y_1,\ldots,Y_k$ independently from $k_{XU}$ given the first arm and independently of the actual $Y$. Let $R_i=I(U;Y\mid X,Y_{1:i})$, so $R_1=\mathcal R$. With $e_{1,\rm raw}^2=n^{-1}\sum_i E d_i^2$ of §1, (2) holds with $R_k$ and prediction error at most
$$
 e_{1,\rm raw}+
 \sqrt{2 I(S;Y_{2:k}\mid X,Y_1)/n}
 \ \le\ e_{1,\rm raw}+\sqrt{(2/n)\textstyle\sum_{i=1}^{k-1} R_i}.
$$
Apply the binary chain rule and Pinsker to the change of each predictor on adding the further pins. Jensen and the direct sum triangle bound the averaged mark loss. The second inequality follows by screening and conditional exchangeability. A small last increment alone leaves this accumulated cost. Taking $Y_1=Y$ instead of a fresh draw would invalidate the first-arm averaging identity.

The finite comparisons include both prices of (4). For invariant versions one may gauge-average the conditional kernels, or use the full positive transfer as in MA198. The exact erasure identities above concern the unperturbed laws. The strict inequalities comparing large and small costs persist under sufficiently small full-support perturbations by continuity.
