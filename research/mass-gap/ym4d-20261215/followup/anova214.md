# AV214. A sharper contraction for an anonymous list

26 December 2026 UTC. Working calculation for the anonymous Wilson histories of [RC214](copies214.md), extending [PL214 §§1–2](lists214.md). It concerns the hiding cost, not the open endpoint or heat contraction.

## 1. One conditional experiment

At one link let $X_0$ be Haar on $S^3=SU(2)$ and $X_i$ independent with known Haar densities $q_i(u)\propto e^{v_i\cdot u}$, $1\le i\le n$, $|v_i|\le6\beta$. The zero field includes a Haar decoy. Put $l=\lceil\sqrt{1+\beta}\rceil$ and $B=C_0 l^3\ge1$ bounding all densities by PL214 §1. Observe only the unordered list. Write $\lambda$ for the squared centered operator norm of conditional expectation from $X_0$ to this list. Suppose, **when averaging over the revealed data**, that the nonzero field directions are independent uniform points conditional on their magnitudes. Then
$$
      E\lambda\le C\min(1,l^5/n),\qquad
      E\lambda\le C l^2/n\quad(n\ge C_1 l^5\log(2l)).             \tag{1}
$$
The constants are absolute. The second order is attained for this one-link class with all $|v_i|=6\beta$ at large $\beta$. We do not assert sharpness for whole Wilson histories.

**Cap comparison.** For geodesic radius $r=1/l$, let $D(w)$ be the cap at $w$ and $d$ its Haar mass, comparable to $l^{-3}$. Outside probability $C l^3 e^{-cn/l^3}$,
$$
           \inf_w\sum_i\inf_{u\in D(w)} q_i(u)\ge c n .             \tag{2}
$$
Use a maximal $r$-separated net of size $O(l^3)$ by disjoint smaller caps, doubling the radius at its centers. In a doubled cap the expected infimum of each $q_i$ is bounded below. Indeed for $a=|v_i|\ge1$ its maximum is at least $c a^{3/2}$ by integrating $e^{-a(1-\cos t)}\sin^2 t$ on $[0,\pi]$. With probability at least $c a^{-3/2}$ the maximizer lies within $1/\sqrt a$ of the center. Then the loss in log density on the doubled cap is bounded since $a r^2\le6$. For $a\le1$ use $e^{-2}$. Apply the independent lower-tail bound to variables in $[0,B]$ and sum over the net. For example on dividing by $B$ use $e^{-x}\le1-(1-e^{-1})x$ on $[0,1]$ and exponential Markov at half the expected sum.

On (2), even deleting any $k$ slots with $kB\le cn/2$, the remaining indices $I$ obey
$$
          \sum_{i\in I}\operatorname{Var}_{q_i} f
                 \ \ge\ c' n l^{-2}\operatorname{Var}_{\rm Haar} f. \tag{3}
$$
For the proof average the integral defining each variance over the caps, with factor $1/d$ since each point is covered for a fraction $d$ of centers. Lower-bound the density in a cap by its infimum, then optimize the subtracted constant for uniform measure on that cap. The result after summation is at least $cn/2$ times $\int\operatorname{Var}_{D(w)} f\,dw$. For $H(g)=\int |f(x)-f(xg)|^2\,dx$ this last integral is at least
$$
             \frac{c'}{d}\int_{\operatorname{dist}(1,g)<r} H(g)\,dg
$$
by the two-point variance formula. The two caps at points within distance $r$ intersect in at least a cap of radius $r/2$. For $K=\lceil\pi/r\rceil$, telescoping and Haar invariance give $H(g)\le K^2 H(g^{1/K})$. The principal root sends Haar to density $K(\sin(Kt)/\sin t)^2\le K^3$ at angles $0<t<\pi/K$, zero outside, by the same polar formula. Since $K^3 d=O(1)$, (3) follows from $\int H=2\operatorname{Var}_{\rm Haar}f$.

## 2. Repeating the two-coordinate identity

Fix the densities on (2). For a centered square-integrable symmetric list statistic $F$ of variance one, use the orthogonal product decomposition $F=\sum_D F_D$ in the **actual** independent input laws. Each component depends only on $D$ and is centered in every index there. Set
$$
 S_j=\sum_{|J|=j}\|F_{J\cup\{0\}}\|^2,\qquad
 T_j=\sum_{|J|=j}\|F_J\|^2,\qquad J\subset\{1,\ldots,n\}.
$$
Thus $\lambda=\sup_F S_0$ by adjoints. For $|J|=j$ and $i\notin J$, $1\le i\le n$, condition $F$ on $X_J,X_0=u,X_i=v$ and center in all the $J$ variables. The result is symmetric in $u,v$ because the unobserved variables have unchanged laws and $F$ is symmetric. It equals
$$
 F_J + a(u)+b_i(v)+c_i(u,v),\quad
 a=F_{J\cup\{0\}},\quad b_i=F_{J\cup\{i\}},\quad c_i=F_{J\cup\{0,i\}},
$$
suppressing the common $X_J$. Exchanging $u,v$ yields
$$
       a(u)-a(v)=b_i(u)-b_i(v)+c_i(v,u)-c_i(u,v).
$$
Average the square against $q_i(u)q_i(v)$ and the true $J$ laws. The left side gives twice the averaged $q_i$ variance of $a$. The right side costs at most $4\|b_i\|^2+8B\|c_i\|^2$ since only the slot originally Haar incurs a density charge. Sum first over $i$ and apply (3) to $a$, centered under Haar. On summing over $J$ each larger support is counted $j+1$ times. With $\alpha=C l^2/n$ and $b=\alpha B$, for $0\le j<k$ this proves
$$
                S_j\le (j+1)(\alpha T_{j+1}+b S_{j+1}).            \tag{4}
$$
At the first step no deletion is needed. Thus $S_0\le C l^5/n$. For $k=\lceil8\log_2(2l)\rceil$ and $n\ge C_1 l^5\log(2l)$ take $C_1$ large enough that $bk\le1/2$ and the deletion condition holds. Iteration gives
$$
 S_0\le\alpha\sum_{j=1}^k j! b^{j-1} T_j + k! b^k S_k
 \le \alpha\big(1+B k\,2^{1-k}\big).
$$
Use $\sum T_j\le1$, $S_k\le1$ and $j! b^{j-1}=(2b)(3b)\cdots(jb)\le(k b)^{j-1}$, with the empty product one. This is $O(\alpha)$. For the complement of (2) charge one. Its probability is $O(l^2/n)$ in the large regime and $O(l^5/n)$ for $n\ge l^5$, by the displayed exponential bound. Use the trivial bound below $l^5$. This proves (1) uniformly in the conditioned magnitudes.

For the one-link lower test take $F$ proportional to the centered sum of the same real quaternion coordinate over the whole list. The Haar term has variance $1/4$. At $|v_i|=6\beta\ge1$ the other terms each have variance $\le C/\beta$ by bounding the squared distance to the maximizing direction and integrating the polar density. Thus the squared ratio is at least $c/(1+n/\beta)$. The statistic is symmetric even with unequal individual means since only one total constant is subtracted.

## 3. Application to histories

Use complete **anonymous** interior and temporal lists, or independent uniform permutations of all slots by link, and gauge-average the independent endpoint representatives of every history of prescribed orbits. Leave endpoint spatial links unlisted. Assign disjoint groups of independently sampled decoy histories to the boundedly many link colors. Each color has no shared vertices or plaquettes. Reveal all decoy links except those of the color assigned to that history, including its endpoint frames. For each link the unrevealed decoys alongside the Haar entry now give the experiment above. Under the reference with one independent Haar path, hidden entries are independent conditional on the reveal. The original lists are recoverable by union with the revealed entries. This extra information can only increase the squared likelihood norm.

The directions are fixed after the reveal. In **averaging** its law conditional on the magnitudes, an independent gauge rotation at one endpoint of each matching edge rotates its staple direction transitively without rotating any other hidden staple in that history. This follows by the endpoint covariance of a staple path regardless of its internal vertices. It is essential that distinct colors use disjoint histories and that rotations at the end rows are allowed. The same reasoning permits already Haar decoys during telescoping. Thus across links and slots the nonzero directions are independent uniform conditional on all magnitudes. For any support the expectation of the product of squared centered norms is bounded by the product of (1), with $n$ comparable to the total number of copies, uniformly for prescribed end orbits.

In the conditional tensor channel the input is still Haar. Each nonconstant component of the planted density in [PL214 (2)](lists214.md) remains centered in all its own output coordinates. Distinct supports are orthogonal conditionally on the reveal. Squared norms cost at most the above products by tensorization. For the input use the spanning forest bound of [RC214 §4](copies214.md). A surviving connected component of size $j$ has a cycle and at least four vertices. Each spanning tree has at least three edges. The joint forest is uniform by the transitive gauge action, and each other conditional edge density costs at most $A=C(1+\beta)^{3/2}$ after integrating the one-link bound. Thus the squared component norm costs at most $A^{j-3}$ per connected component, multiplying these bounds without any assumption of independence between components.

For $M$ listed links and $N$ histories require $N\ge C_2 l^5\log(2l)$, absorbing the bounded color split and the connected-set count. Summing as in RC214, the log of one plus the chi-square for one replacement is at most
$$
 M\sum_{j\ge4} A^{j-3}(C l^2/N)^j
          \le C' M l^3(l^2/N)^4 .                                 \tag{5}
$$
In particular RC214 (1)–(3) can use $\sigma^2=\exp(C'M l^3(l^2/N)^4)-1$ at this threshold. For bounded $\sigma$ it suffices to take $N\ge C_3(l^5\log(2l)+M^{1/4}l^{11/4})$. Telescoping $N$ replacements costs at most $C\sqrt M\,l^{11/2}/N$ in total variation, using the trivial bound one when the exponent exceeds one. With fewer reserved slots the first bound of (1) still applies. The original connected-set series then uses $C l^5/N$ in place of $C l^2/N$ and requires its own summability condition $C A l^5/N<1$. The first bound alone does not guarantee this at small $N$. For any $N$ the support products can instead be summed in the finite graph without the infinite geometric majorant. None of these comparisons replaces the actual Wilson posterior by the equal-prior one-plant Haar posterior. A full rate and a linked continuum construction remain open.

[Finite checks](anova214.py) compare the anonymous projection with independent count formulas, check the exchange identity on every common support and test the iteration coefficients. No independent verification is claimed.
