# AR281. What a rare Wilson return must transmit across successive annuli

30 December 2026 UTC. Working argument on [BC280 §§1–3](binary280.md), [SH229 §§2–3](shell229.md) and their volume-first inputs. Section 3 also uses [AD164i (1)](adaptive164i.md). [Finite controls](annuli281.py). Same lineage. No empirical or independence claim.

## 1. One prediction, every shell

Use the BC280 unselected four-dimensional isotropic pure Wilson SU(2) law, probability Haar, one cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face. Stationary time at each finite periodic spatial side uses integrated time links, both spatial half weights and its own Perron division before the local spatial limit. Keep its DLR property. At inverse spacing $m$, let $A$ be a gauge-invariant event of probability $0<p\le1/2$ on the first radius-$r$ surface, $r=\lceil Km\rceil$. Let $A'$ be its reflected copy at near-face separation $n=2\lceil K^2 m/2\rceil$. Put
$$
 b=\frac{\Pr(A\cap A')-p^2}{p(1-p)}.
$$
For any $T>0$ put $d=\lceil Tm\rceil$, $N=\lfloor(n-1)/d\rfloor$. Take the concentric surfaces $S_j$ of radii $r+jd$, $0\le j\le N$, recording just tangential links. Put $F_j=\Pr(A\mid S_j)$ and $v_j=\operatorname{Var} F_j$. The Wilson filling with the given pins and its own partition gives $F_j$. It also conditions on the whole exterior including the pins, by square separation as in SH229. Those exterior sigma fields decrease. Hence
$$
 F_0=1_A,\qquad E(F_j\mid S_{j+1})=F_{j+1},\qquad
 E(F_j-F_{j+1})^2=v_j-v_{j+1},\qquad
 v_N\ge p(1-p)b^2.                                                   \tag{1}
$$
The last inequality uses $A'$ exterior and centered Cauchy. No Markov assertion about an infinite flat time slice is needed.

For $b>0$, in each step $j<N$ take a median $a_j$ of $F_j$ and the sign $s_j=\pm1$ maximizing $E h_j^2$ for $h_j=[s_j(F_j-a_j)]_+$. For $t>0$ write $D=\{h_j>2t\}$, $B=\{h_j>t\}$, $z=\Pr(D)$, $w=\Pr(B)$. Retain just
$$
 t\ge v_j/(256p),\quad v_j/16\le z\le w\le\min(8z,1/2).
$$
Define $c_j$ as the infimum over retained thresholds of
$$
 \frac{1}{z} E\min\big(\Pr(D\mid S_{j+1}),\Pr(B^c\mid S_{j+1})\big).
$$
This is the best total error divided by $z$ for a binary decision on the next pins which must accept $D$ and reject $B^c$. The middle interval is free. In particular it suffices to study one family of cutoffs of a known finite-filling probability.

We obtain
$$
 \boxed{\quad p b^2/32\le z\le w\le 1536p/b^2,\qquad
 c_j\le128(1-v_{j+1}/v_j),\qquad
 \sum_{j<N}c_j\le 256\log(1/b).\quad}                               \tag{2}
$$
Indeed $0\le h_j\le1$, $E h_j^2\ge v_j/2$, $E h_j\le3p$ by $a_j\le2p$. The upper on $w$ is Markov's inequality and (1). Integrate $z,w$ against $d(t^2)$ to obtain $E h_j^2/4,E h_j^2$. Discarding $w>8z$ leaves integrated $z$ at least $v_j/16$. The small-$z$ exclusion costs at most $v_j/64$ since $z=0$ at $t\ge1/2$. The small-$t$ exclusion costs at most $3v_j/256$ by $z\le3p/(2t)$. Thus the retained integral exceeds $v_j/32$. Accept when $[s_j(F_{j+1}-a_j)]_+>3t/2$. Either error requires $|F_j-F_{j+1}|\ge t/2$. Integrating their sum costs at most $4(v_j-v_{j+1})$. Divide and use $1-x\le-\log x$ in the telescoping product (1). This proves (2) even using that explicit decision.

## 2. Adaptive revelations and physical order

For any retained pair, let $e$ be its displayed error using the optimal decision. Start with the next pins. Reveal arbitrary further Wilson data successively, choosing what to reveal from information already seen, with independent coins allowed. Write $q_i$ for the current conditional probability of $B$, including $i=0$ at the initial pins. For every $0<\alpha<1$,
$$
 \Pr(\exists i:\ q_i\le1-\alpha\mid D)\le e/\alpha.                 \tag{3}
$$
Indeed given the pins the probability of $D$ and this crossing is at most the smaller of the conditional probability of $D$ and $\Pr(B^c\mid S_{j+1})/\alpha$. For the latter bound stop the nonnegative martingale $1-q_i$ at its first crossing, cap the time by an integer and then remove the cap. Integrate and divide by $z$. The same threshold works for any policy, each assessed under its actual filtration. A simultaneous union over policies chosen with hidden information is not asserted. The reverse reveal of all intermediate concentric surfaces is a special case. More generally this applies when the unseen region is reduced adaptively using the already seen exterior and fresh randomness.

On the nonempty centered buffered completion choose the BC280 (4) near-maximizing event at each cutoff. It has $b_K=\lim_\omega b>0$ eventually and $-K^{-2}\log b_K\to g$. At fixed $K$ take the mesh limit before increasing $K$, setting empty tests to zero. Equations (1)–(2) imply
$$
 \limsup_{K\to\infty}\lim_\omega N^{-1}\sum_{j<N}c_j\le256 T g.     \tag{4}
$$
In particular a lower $a>0$ along an unbounded sequence on the left gives the contraction $e^{-a u/(256T)}$ or better at every fixed physical increment $u>0$ on the whole centered completion, including every normalized survivor after any earlier wait. If $g=0$, all but a vanishing proportion of annuli have pairs with $e=o(1)$, hence (3) with $\alpha=\sqrt e$ when $e>0$. In fact the proportion with error above $h>0$ is at most $256\log(1/b)/(Nh)$, up to arbitrarily small threshold slack. If the starting masses vanish with the cutoff at fixed $K$, all these pairs have vanishing mass too. Along the outer limit their mass ratios to $p$ cost only $\exp(o(K^2))$ when $g=0$. A fixed $T$ is sufficient for (4). In the gapless alternative a growing physical width $T_K$ with $T_K(1+|\log b_K|)=o(K^2)$ also gives vanishing mean error by the same proof. One can choose such widths tending to infinity. This criterion is one-way since exterior prediction is stronger than prediction from the single far face.

## 3. An actual cost on a successful adaptive read

Start instead with no pins. Query any of the links on the outer surface $S_{j+1}$ adaptively, allowing an independent seed. The policy cannot see $D$ or $B$. For any realized finite prefix let $L$ be the infimum of total charges for covering the inspected **distinct** links as follows. Charge $12\beta$ for a singleton. One may group links in a closed cube of radius $r'$ enlarged concentrically to integer $R>r'$, at charge
$$
 C_\epsilon R^3\beta^\epsilon(\beta^{-1/2}+\beta/(R-r')^3).
$$
All other groups and the inner surface must lie in its exterior including the pins. Use the constant of AD164i (1) and sufficiently large $\beta$. At every prefix, almost surely,
$$
    \Pr(B\mid\text{transcript})\le e^L w.                             \tag{5}
$$
For a fixed inspected set, compare the joint law of its readings given $B$ to the unconditioned law by the chain rule over groups. Given preceding readings in either experiment each group has a mixture of Wilson fillings. All their pairwise density ratios are bounded by AD164i (1) with the other event unrestricted. For a singleton the Haar density given everything else is proportional to $\exp(\beta v\cdot u)$ on the unit quaternion sphere, $|v|\le6$. With $Z(a)$ the normalizer at $|v|=a$, $|(\log Z)'|\le\beta$ bounds these densities between $e^{\pm6\beta}/Z(6)$. Multiplication proves the comparison, also for the cheapest cover. Given the seed, following any specified list of queries and stopping there restricts only the readings on that list. Restrict the joint comparison to this event without renormalizing the list, then sum over lists. Bayes gives (5). No union factor or price for choosing a cover after the read is required.

In particular a decision $H$ from a stopped transcript with error $e_H=(\Pr(D,H=0)+\Pr(B^c,H=1))/z$ satisfies, for all $l$,
$$
 \boxed{\quad \Pr(L\le l\mid D)\le e_H+(8+e_H)z e^l.\quad}             \tag{6}
$$
Use (5) for $D$ itself, and $\Pr(H=1)\le w+e_H z$. Thus along a rare low-error sequence the successful read on hits must pay $\log(1/z)-a$ with probability tending to one for every $a\to\infty$. This also applies to the explicit outer rule of §1 when its own error is small. For example, $k$ separated patches of radius $\lceil\sqrt\beta\rceil$ with admissible doubled enlargements cost at most $C'_\epsilon k\beta^{1+\epsilon}$. Such reads with $k\beta^{1+\epsilon}=o(\log(1/z))$ cannot attain small relative error. The same holds if many raw links repeat or each decision adaptively chooses the next patch. This does not charge all pins to a sparse reader by assumption. An unrestricted reader of a whole surface can exceed this scale.

## 4. Controls and decision

For an abstract Markov chain take one rare sign with probability $p<1/2$, keeping it with probability $u$ per layer and otherwise refreshing from its own law. With the initial hit for $A$, $F_j=p+u^j(1_{\rm hit}-p)$ and $v_j=p(1-p)u^{2j}$. Every retained pair equals the hit twice. For $u\ge1/2$ the optimal decision copies the next sign and $c_j=2(1-p)(1-u)$. With $u=e^{-ET}$, fixed $0<E\le(\log 2)/T$ gives a positive lower independent of the mass. With $u\uparrow1$ it disappears, even at arbitrarily small $p$. For a simple vacuum without a gap use independent fair signs with rates $2^{-i}$, $i\ge1$. Finite sign products are total and all nonconstant ones have positive rate, yet at increasing index the mean error tends to zero. The same control uses rare signs of respective probabilities $2^{-i-1}$ by centering and normalizing before forming products. No such chain is asserted to be Wilson.

For the stopping argument compare Johannes Ruf, Martin Larsson, Wouter M. Koolen and Aaditya Ramdas, [EJP 28 (2023), article 127, (1.1), proof of Theorem 3.1 and Remark 3.2](https://ir.cwi.nl/pub/33474/33474.pdf#page=9). They stop at a threshold for a process controlled in expectation at all stopping times. We use only one finite-horizon nonnegative conditional-probability martingale for each fixed initial pin law, then monotone convergence. No composite null or universal policy is used. Searched default code for rare boundary conditional probability and open PRs for Wilson rare conditional boundary likelihood reflection with no hits. Compared BC280, SH229, AP233, RE216, RB268 and AD164i.

**Decision.** For the actual UV235 law attack the averaged lower in (4) by ruling out low-error decisions at the remaining high costs in (6). One can replace $c_j$ in (4) by the infimum for the explicit §1 rule, by its same bound (2). Thus approximating that rule on a positive fraction of rare shells by the cheap reads of §3 with disagreement $o(z)$ uniformly over retained thresholds would suffice in that case. The nonrare case still needs a lower bound. No such dense-read estimate, positive physical edge, unselected simplicity or total interacting identification is proved.
