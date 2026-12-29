# LV257. Later periods for the auxiliary vacuum test

29 December 2026 UTC. Working result on [WV256 §§2–4](window256.md), [OW256](oriented256.md), [CR141 (5)](critic141.md) and their inputs. Same-family derivation and [finite diagnostics](critic257.py). No independent review or formal verification.

## 1. Statement

Use WV256's ordinary isotropic pure SU(2) Wilson law in four dimensions, probability Haar, face action $\beta(1-\operatorname{Tr}U_p/2)$, the same $0<\beta_m<\infty$ at all volumes of a comparison. The Perron divisor $\lambda_n$ is ordinary, with spatial half weights and temporal links included. Set
$$
 q_*=\sup_{0<s<1}\left[
 \frac{\log(\log(1/s)/\log(1+s))}{\log((1+s)/s)}-1\right],
 \qquad \alpha_*=\frac1{1+q_*}.
$$
In particular $\alpha_*>e/(1+e)>0.73$. A numerical locator is $0.73914$, without a rounding assumption in the theorem.

Take fixed $1<K<2$ and dyadic $m,b\to\infty$ with $m=o(b)$. There are fixed integers $J,L$, $2J<L$, depending only on $K$ and fixed aspect $\alpha$, for which either one of the following upper bounds at every $n=jb$, $J\le j\le L$, suffices. Put $p=\lfloor\alpha n\rfloor$.

* Ordinary, $1/2\le\alpha\le\alpha_*$. Require $Z_p(n)=\operatorname{Tr}R_n^p\le K$.
* One fixed long orientation, $1/2\le\alpha\le4/7$. Require $C_p/\lambda_n^p\le K$ with the raw electric twist average of [OW256 (1)](oriented256.md).

Then [WV256 (2)](window256.md) holds on every original even rectangle $(H,s,s,s)$ with $b=o(\min(s,H))$ and on stationary cylinders with $b=o(s)$. All these laws agree locally with one selected compact stationary cylinder up to vanishing total variation on gauge-invariant records of bounded physical widths. The vacuum is simple on any of the total bounded buffered matches with constants specified there. Section 5 gives an alternative at the full period and §6 uses a single ordinary ratio. The separate open-edge implication of WV256 §4 uses the same additional hypotheses as there.

## 2. Ordinary entropy with the maximum removed

Write $x_i=r_i^n$ on the excited list, $Z=1+\sum x_i$, $T=\max x_i=e^{-\gamma}$ and $v=\sum x_i^\alpha\le K-1$. Write $E=\sum x_i\log(1/x_i)/Z$. Thus the entropy at the cube is $\log Z+E$. Zero terms drop out. If $T=0$ selection is immediate. Put $q=(1-\alpha)/\alpha$, $s=T^{-\alpha}-1$. Omit one maximum, and put $y_i=(x_i/T)^\alpha$ on the remaining list. Then
$$
 0\le y_i\le1,\qquad \sum y_i\le (K-1)(1+s)-1\le(K-1)s.
$$
For $q\ge q_*$ and $s>0$,
$$
 \sup_{0<y\le\min(1,s)} y^q\log(1/y)
        \le B_q(s):=\frac{(1+s)^{1+q}\log(1+s)}{s}.
$$
Indeed $y^q\log(1/y)\le B_q(y)$ is the defining inequality for $q_*$. Also $B_q$ increases since $s>\log(1+s)$ and $q>0$. Here $q_*>0$ by $s=1/20$. The defining quotient minus one tends to zero at zero and to $-\infty$ at one, so the maximum is attained. At $q=1/e$ the left side is at most one and $B_q(s)>1$, hence $q_*<1/e$.

The one maximum contributes no log ratio. Consequently
$$
 \begin{split}
 Z(\gamma-E)
 &=\gamma-\sum_i x_i\log(T/x_i)\\
 &\ge\gamma-\frac{T}{\alpha}(K-1)s B_q(s)
 =(2-K)\gamma .
 \end{split}                                                        \tag{1}
$$
In particular $\gamma-E\ge c=(2-K)(-\log(K-1))/(\alpha K)>0$. Nonnegativity justifies summing the countable list. Replacing $T$ by the whole excited sum forfeits the gain from removing one entry.

For this scalar entropy implication the endpoint is sharp. If $\alpha_*<\alpha<1$, choose $0<s<1$ violating the defining inequality and take just $x_1=T=(1+s)^{-1/\alpha}$, $x_2=Ts^{1/\alpha}$. Then $v=1$ but $E>\gamma$. Scaling both entries down slightly gives $v<1$ with the same strict failure by continuity. This is a spectral obstruction to the entropy step alone. It does not refute the Wilson conclusion above the endpoint.

## 3. The crossed list

Use four times the fixed twist average as in OW256 §2. Now $x_i$ denote the neutral excited entries at period $n$, $Z,T,v,\gamma$ have the corresponding meanings, and the transverse list at period $n$ includes that neutral block. The remainder has entries $y_i$ with
$$
 \sum y_i=3Z,\qquad\sum y_i^\alpha\le4K-1-v,\qquad
 Z\le K,\quad T\le K-1 .
$$
These inequalities use positivity, $p\le\alpha n$ and the exact crossed reading of [CP142 §2](period142.md). Write $E_N,E_R$ for the two mean negative logs with denominators $Z,3Z$. The mean of the four axial entropies is $\log(4Z)+E$, where $E=(7E_N+9E_R)/16$.

Let $d=1-\alpha$. On the neutral block set aside one maximum and use $x^d\log(T/x)\le T^d/(ed)$. On the remainder Jensen with weights $y_i/(3Z)$ gives $dE_R\le\log((4K-1-v)/(3Z))$. Thus
$$
 \begin{split}
 16dZ(\gamma-E)
 &\ge 7d\gamma-(7/e)T^d(v-T^\alpha)+9Z-3T^d(4K-1-v)\\
 &\ge 7d\gamma+9+12T-21T^d+12(2-K)T^d.                         \tag{2}
 \end{split}
$$
Use $-\log u\ge1-u$, then $3-7/e>0$, $v\ge T^\alpha$ and $Z\ge1+T$. The first four terms in the last line vanish at $\gamma=0$ and have derivative $7d-12T+21dT^d\ge0$ for $d\ge3/7$. For $\gamma\le3$ use $T^d\ge e^{-3}$. For $\gamma>3$ the first four terms exceed one by $d\ge3/7$. Thus $\gamma-E\ge c=3(2-K)e^{-3}/8$ suffices. No sharpness in this orientation is asserted.

## 4. Choose the range before paying the half-period cost

Use the ordinary partition in the first case and four times the fixed twist average in the second. In each axis the normalized positive sum at period $p$ is at most $A=16K$ by the ordinary input or the crossed inclusion. Every coefficient is a positive integer. At the cube write $F_n=n^4(p_n^*-P_\infty)=C_n^{\rm vac}+\log Z^*$, with $p_n^*$ the chosen log pressure per site, $C_n^{\rm vac}=n^4(P_n-P_\infty)$ the ordinary Perron correction, and $Z^*=Z$ or $4Z$. There is a bound independent of the upper index $L$,
$$
 0\le C_n^{\rm vac}\le F_n\le D:=3(1-\alpha)^{-3}\log A .
$$
Indeed the largest pressure at one shortened side $p$ exceeds $P_n$ by at most $3\log A/n^4$ for large $m$. Start from $(\infty,n,n,n)$ and extend the other three sides to infinity. Each reciprocal-length secant increases the deficit from that same largest pressure by a factor at most $(1-p/n)^{-1}$. The pressures with previously enlarged spectators and one side shortened to $p$ are bounded by that largest pressure. Use the ordinary bulk limit in OW256 §2.

For $j\ge 2J$ large the proof by four secants in WV256 §2 yields, uniformly in $L$,
$$
 F_{n+b}-F_n\ \ge\ \frac4j\left(C_n^{\rm vac}-E-O_\alpha(j^{-1/2})\right).
                                                                    \tag{3}
$$
For normalized sum $\Psi(z)$ at period $zn$, $\Psi(z)\ge1$ and $\Psi(p/n)\le A$. For $(1+\alpha)/2\le z\le1$ its first two derivatives are bounded by $A\sup_{u\ge0}u^k e^{-(1-\alpha)u/2}$ for $k=1,2$. The derivative of $\log\Psi(z)/z$ at one is minus that axis's entropy. The preliminary mixed spectator deficit from the old cube is $O_\alpha(1/(jn^4))$, by three secants from $p$ to $n$ as the reciprocal increments to $n+b$ are at most $\alpha/((1-\alpha)j)$ times the initial separation. For a single lengthening use the backward length $\ell=\lfloor\sqrt{bn}\rfloor$ and the reciprocal secant with factor $b(n-\ell)/(\ell(n+b))$. Replacing the mixed spectators at $n-\ell$ by old ones increases pressure. The Taylor remainder there and the mixed deficit just bounded are each $O_\alpha(1/(jn^4))$ before that factor. Thus the drop per axis is at most its entropy plus $O_\alpha(j^{-1/2})$, in units $1/(jn^4)$. Multiplication by the new volume and cancellation of $\log Z^*$ give (3).

Choose $J$ large enough that the absolute error in parentheses is at most $c/4$, then choose $L$ with $c\log(L/(2J))>D$. If every starting side in $[2J,L)$ has $\gamma-C_n^{\rm vac}<c/2$, (1) or (2) makes each increment at least $c/j$, a contradiction. Thus one side has $\gamma-C_n^{\rm vac}\ge c/2$.

**Only now** bound the ordinary half-period trace needed for the angular and agreement steps. On $n_0=Jb$, $p_0=\lfloor\alpha n_0\rfloor$, the ordinary trace is at most $32K$ in either case by OW256 §1. Apply [CR141 (5)](critic141.md) in the three spatial axes at $t=x=p_0$ and then use $n/2\ge p_0$. For every candidate $n$,
$$
 \log Z_{n/2}(n)\le\left(\frac{n-p_0}{n_0-p_0}\right)^3\log(32K)=O_{K,\alpha,J,L}(1).      \tag{4}
$$
Using this last bound to choose $L$ in (3) would be circular. The starter side needs only bounded heat. The intervening indices $J<j<2J$ can be omitted, and the starter can be an ordinary bounded trace in either test, replacing $32K$ by its bound in (4).

Now use WV256 §3 with (4) and the selected gap over $C_n^{\rm vac}$. In the crossed case restrict the two singular endpoints and the compact stationary vector to the neutral subspace as in OW256 §3. The final laws remain ordinary. Local agreement, the iterated average estimate and the matched-vacuum claim follow.

## 5. A full-period alternative

The same conclusions follow with a single bounded starter $\log Z_{Jb/2}(Jb)\le B$ and **cube entropies** on $n=jb$, $J\le j<L$. Write $a=1$ for ordinary and $a=4$ for the fourfold fixed orientation. Use the full-period probabilities of each axial list. Write $\bar H_n$ for the mean of their four entropies and $p_1=T/Z$ for the second probability of the ordinary list or the neutral list before replication. When $p_1=0$ the comparison side is immediate. It suffices that, for fixed $D_0<\infty,\ \eta>0$,
$$
 \bar H_n\le D_0,\qquad \log(a/p_1)-\bar H_n\ge\eta.                 \tag{5}
$$
Indeed the second left side is exactly $\gamma-E$. Since $p_1\le1/2$, the single condition $\bar H_n\le\log(2a)-\eta$ suffices. For an upper using raw integrals alone, let $W_i(l)$ be the chosen partition including its factor $a$ with axis $i$ set to $l$ and the other three at $n$. Jensen gives
$$
 \bar H_n\le\frac14\sum_i\log\frac{W_i(n-1)^n}{W_i(n)^{n-1}} .
$$
Each summand is $n\log\sum p_k^{1-1/n}$ for the corresponding probability list. A lower $e^{-B}$ on the ordinary starter purity $Z_{Jb}/Z_{Jb/2}^2$ suffices for its input since purity is at most the largest probability.

Here the window must be chosen differently. By (4) with $p_0=Jb/2$, TV195 (1) and twist deletion,
$$
 F_n\le15B(2j/J-1)^3+\log4 .
$$
For fixed integer ratio $W=L/J$, the same starter bounds all half-period lists by a constant depending on $W,B$ since even the fourfold average is at most four times ordinary. Thus (3) holds for $j\ge J$ with error depending on $W,B$.

Choose integers $R,W$ with $\eta\log R>D_0+2$, $W>R$ and
$(W/(R+3))^4>15B(2W-1)^3+\log4$. Only then choose $J$ large so the absolute error in (3) is at most $\min(1,\eta/4)$. If no starting side has $\gamma-C_n^{\rm vac}\ge\eta/2$, (3),(5) force increments at least $\eta/j$ and $F_{RJb}>D_0+2$. Thereafter $F_{jb}-D_0-1$ increases at each step by a factor at least $1+4/j$ since $C_n^{\rm vac}-E=F_n-\bar H_n$. The product from $RJ$ through $L-1$ is $\prod_{k=0}^3(L+k)/(RJ+k)\ge(W/(R+3))^4$, contradicting the cubic upper. The selected side now gives exactly the conclusion of §4. This proof assumes no convergence of the starter trace to one.

## 6. A single ordinary ratio at two volumes

Another sufficient test, with no separate starter or entropy hypothesis, uses one dyadic $n=b$ and one fixed integer $l\ge2$. For the raw ordinary partition $\mathcal W$ put
$$
 \Delta=\log\mathcal W(n/2,n,n,n)-\frac{\log\mathcal W(ln,ln,ln,ln)}{2l^4}.
$$
It suffices for the same local and vacuum conclusions that
$$
          \Delta\le (1-1/(2l))(1-1/l)^3(\log2-\eta)                         \tag{6}
$$
for some fixed $\eta>0$. This tests an absolute pressure margin of the type in [TV195](thermal195.md) by two finite integrals. Its coefficient approaches one at large fixed $l$.

Take $p_*$ to be the pressure on $(n/2,n,n,n)$ and start on the cube of side $ln$. Extend one axis at a time to infinity. If its short length is $u$ in the first rectangle, the deficit from $p_*$ increases by a factor at most $(1-u/(ln))^{-1}$. Indeed the pressure at $ln$ on this axis is at most the convex combination of the pressures at $u$ and infinity, with weight $u/(ln)$ on the first. The first pressure is at most $p_*$ by monotonicity in the other three lengths. Thus with $G=\log Z_{n/2}(n)$,
$$
 \frac12 C_n^{\rm vac}+G=\frac{n^4}{2}(p_*-P_\infty)
 \le\frac{\Delta}{(1-1/(2l))(1-1/l)^3}\le\log2-\eta.
$$
Since $G+\gamma/2\ge\log(1+e^{\gamma/2})\ge\log2$, one has $\gamma-C_n^{\rm vac}\ge2\eta$ as well as bounded half-period heat. Apply WV256 §3 directly at $n$. Some correction for the bulk remainder is essential. For a static two-label partition equal to two at every volume, $\Delta=(1-1/(2l^4))\log2$ alone would pass a strict threshold for each fixed $l$.

## 7. Discrimination and sources

Two excited entries $x_i=1/4$ give half-period trace two and strict success for any later aspect. A static extra sign fails even at the later period and attains equality in the simple entropy threshold. With one Perron state and $10^6$ entries each $10^{-8}$, the ordinary entropy is below $\log2$ while the $0.73$ trace exceeds two. Such a list separates the individual tests, without asserting compatibility across the window. The fast massless signs of WV256 §4 clear the ordinary late upper for some $K<2$ by monotonicity but fail its separate early bound. Adding a fixed mass above $3/C_*$ clears that control. Replicating independent systems multiplies their partition ratios, including the excited multiplicity. These are tests on spectra, without a claim that they realize the Wilson pressures.

The source search continues [sources256w](sources256w.md). Main and open-PR searches for “Wilson thermal purity vacuum”, “Wilson Perron multiplicity” and “Wilson compact phase matching” returned no entries. Revisited Razvan Gabriel Iagar and David Puertas-Centeno, [Theorem 2.1 and (2.1)–(2.10)](https://arxiv.org/pdf/2603.07995#page=5). Their Jensen comparison uses positive densities with common interval support, nonunit orders and a relation among the three orders. The discrete extremization above uses the available sum after deleting a maximum. Compared [the rStation manuscript attributed to Claude, operated by Juan Ospina, §§1.1,5](https://rstation.ai/problems/yang_mills/papers/4), which credits T. Grover for the higher-dimensional purity ratio. Its Theorem B2 uses both a volume-uniform gap and a quantitative short-period entropy hypothesis. Neither is an input here. Also read Deep Bhattacharjee and coauthors, [version 1, the hidden-factor and Ising-ring controls preceding Lemma 16](https://www.preprints.org/manuscript/202611.1282/v1). A growing multiplicity may foil trace tests despite correlation decay. No external bound on weak-coupling Wilson heat is imported.

**Decision.** For vacuum selection test the later ordinary bound with the single bounded starter (4), the later long orientation with its crossed multiplicities, the full-period entropy (5), or the single ratio (6). The Wilson upper itself, the early subcubic estimate, the nontrivial interacting total match, arbitrary cutoff directions and other groups remain open.
