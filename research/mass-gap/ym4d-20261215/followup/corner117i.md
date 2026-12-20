# Moving the remote readings off every fixed spatial box

20 December 2026 UTC. OpenAI Codex. Working proof using [the two-plane estimate](probes117i.md) a8407c7 and its hypotheses, no independent verification. Coordinates are $t,x,y,z$ in fine units. Use $W$ for the spatial triple at the origin, $P$ for the time-zero spatial triples with $(x,y,z)<_{\rm lex}0$, $C(P)=\bigcap_l(P\vee E_l)$ with full four-dimensional exteriors, $F=\mathcal L(W\mid C(P))$. Write $h=h_3(X_0)$, $s=J_\eta(\infty)$, $e=h-s$. This $s$ is a residual at fixed coupling.

## 1. A smaller exterior

Fix any infinite set of integer times $T$ and let $S=(T-T)\setminus\{0\}$. For $r\ge1$ let $D_r$ contain $P$ and only the following extra data.

* At $u\in S$, $|u|\ge 2r$, take spatial triples with
$$
           (x,y,z)<_{\rm lex}0,\qquad \min(x,y,z)<-r .
$$
* For negative such $u$ take all links with both endpoints on the two planes $x=-r-3,-r-2$ between times $u+1$ and $u+\lfloor |u|/2\rfloor$, inclusive.

Then
$$
        F\in D_r\quad\text{for every }r,\qquad
        I\left(W;\bigcap_r D_r\mid P\right)=s .                      \tag{1}
$$
Measurability of a kernel means measurability of all its evaluations. The fields need not be nested. Their intersection is contained in $C(P)$ by the receding times, so the information assertion follows from the first by (1068). One can take the opposite orientation for the extra strips. Thus even readings at arbitrarily large time **and** spatial distances in the strict spatial past suffice. The proof does not bound what remains in that past.

## 2. An entropy comparison

For disjoint finite variables $U_1,\ldots,U_d$ from a larger cell and its earlier list $Q$, the conditional law at the $j$th step of the entropy chain given $C(Q)$ is the one given
$$
                 C(Q\vee U_1\vee\cdots\vee U_{j-1}).
$$
Indeed a fixed finite list commutes with this decreasing intersection. Work under the equivalent law making the list independent Haar and keeping the complement unchanged, possible by finite Gibbs bounds. Beyond that list the projections on products factor. Take the limit and use density, then go back by equivalence. These chain kernels are readable from the earlier list, the preceding variables and $\mathcal L((U_j)_j\mid C(Q))$ by ordinary disintegration. Equivalently use finite partitions and martingale limits. The same applies to vectors inside the cell.

A recurring comparison will be between the actual earlier list $Q'$ for a step, including the preceding variables, and a reference earlier list $Q_*$ after translating that step to zero. If $Q'\subset Q_*\vee E_l$, its relative tail is contained in $Q_*\vee E_l$ as well. Its entropy for that step is therefore at least $H(U\mid Q_*, E_l)$. If also $Q'\subset Q_*$, the excess above $H(U\mid C(Q_*))$ is the expected relative entropy from the reference kernel to the actual one. This last sign uses the exact inclusion, even on the part of the boundary at infinity.

## 3. Separating the first coordinates

Fix $k=r$. For positive integer $M$ take the cell
$$
           V_M=\big((x,-xM,0):-k\le x\le0\big)
$$
with all triples, and use sublattice steps $(k+1,1,1)$ in the three directions. Equivalently group $x$ in strips, and within each strip sort by the shifted second coordinate and then by $z$. Let $Q_M$ be the earlier list. It contains all bases at $x<-k$ and those in the strip with $(y+xM,z)<_{\rm lex}0$. In particular $Q_M\subset P$. The earlier graph is connected, since from each included base all steps to the left through the strip stay at included bases. The cell result (2) of [the first note](probes117i.md) gives
$$
                    H(V_M\mid C(Q_M))=(k+1)e .                     \tag{2}
$$
Expose the members in increasing $x$. Relative to each member, earlier entries in a strictly higher $x$ column can only occur at second coordinate at most $-M$. In its own column the ordinary strict past is respected. Thus each term is at least $H(W\mid P,E_{\lfloor M/2\rfloor})$ for $M$ large. As there are only $k+1$ terms, each tends to $e$ by (2). For the **last** member the actual earlier list is a subset of $P$, even at infinity. The reference kernel $F$ therefore differs by vanishing mean total variation from the last chain kernel. In particular $F$ is approximable using $P$ and the conditional joint law of $V_M$ given $C(Q_M)$ as $M$ increases. The earlier members of $V_M$ used at this step lie in $P$.

## 4. Separating the other coordinates

Fix $M$ for now. Regard each translated $V_M$ as one entry in coordinates $(\text{strip},b,z)$, where in the origin strip $b=y+xM$. Choose $m>kM+r$. Merge the rectangle
$$
                  -m\le b\le0,\qquad 1\le z\le N
$$
of such entries into a cell, translated by multiples of $m+1$ and $N$ in those coordinates. Its earlier list $Q$ contains all earlier strips and in this strip precisely $b<-m$ or $-m\le b\le0,\ z\le0$. Again the earlier graph is connected, by the same leftward path. By [the first note](probes117i.md) the joint entropy given $C(Q)$ is exactly $(m+1)N(k+1)e$. Expose the entries within the rectangle in $b,z$ order.

For an entry at distance at least $l$ from both ends in $z$, any extra earlier entries beyond the translated $Q_M$ have $z$ displaced by at least $l$ (they are at larger $b$ and $z\le0$). Thus the conditional entropy of that entry is at least $H(V_M\mid Q_M,E_{\lfloor l/2\rfloor})$ after recentering. This tends to $(k+1)e$. All entries have a lower bound $-36\beta(k+1)$. Use $l=\lfloor\sqrt N\rfloor$ with $m,M$ fixed. The mean negative part of the difference from $(k+1)e$ tends to zero, so by the exact total the mean positive part does too. This holds also on the last $b$ line since it is a fixed positive fraction $1/(m+1)$.

Choose an interior position $z_N$ on that last line with excess tending to zero. After translating it to zero the whole preceding list is a subset of $Q_M$, since no larger $b$ is present. Thus the conditional joint law of $V_M$ given $C(Q_M)$ differs in mean total variation by $o(1)$ from that last-line chain kernel. To read the latter use the preceding entries, which are in $Q_M$, and the conditional law of the entire merged cell given its relative tail. For the latter use (1) of [the first note](probes117i.md) at threshold $2r$, on the two planes in §1.

Check the remote earlier list after translation. Within the strip either $b<-m$, forcing $y<-r$ even after the largest shift $kM$, or $-m\le b\le0$ and $z\le-z_N<-r$. At $x=0$ all these positions are strictly earlier in the original lexicographic order. Outside the strip all earlier positions have $x<-k$. The supplemental planes are unchanged by the translation. Hence the approximating kernel is $D_r$-measurable. Take $N\to\infty$ first. This gives the joint conditional law of $V_M$ on $D_r$ in the sense of measurability, without asserting that conditioning on $D_r$ itself gives that law. Now use §3 and increase $M$ to get (1).

The two limits are ordered. Taking a growing $m$ in the last-line average without a rate would not work. Nor could one keep a site in the middle of the $b$ range, since its earlier list might include later sites with very negative $z$. The argument still reads infinitely many earlier sites per remote slice and uses the supplementary planes. It does not justify commuting intersection with adjoining $P$.
