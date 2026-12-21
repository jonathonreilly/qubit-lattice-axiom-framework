# OC128. Rare Wilson levels can use a larger terminal array

21 December 2026. Working argument, same-family readings only, no empirical input. On [MP112 §§1,4](match112.md)'s volume-first phase and the inputs of [TL125 §§1–3](lifts125.md), take pure four-dimensional isotropic Wilson SU(2) with probability Haar and cost $\beta_m(1-\operatorname{ReTr}U_p/2)$. Use both spatial half-weights, time transports and the actual Perron divisor. At the same coupling take auxiliary spatial side $s=m^{12}$, $S=s/m$, even period $2d\sim C m\log S$ for fixed $C>0$. Average flat signs separately in both gaps of the comparison circle. Retain all the symmetries, reflection, ergodicity, pressure and fixed-window hypotheses there. Write $G=\log\operatorname{Tr}P_0R^{2d}$ on this cube.

## 1. Conditional enlargement

Suppose $1+G\le w=o(s)$, allowing a fixed multiplicative constant on $w\ge1$. By [WT126 (1)](cycle126.md) we can use $w=1-\log M_2$ on its adjoint pair with its stated hypotheses. For any sequence $J_*\ge1$ such that
$$
           J_*^2 w\le S^{\delta+o(1)},\qquad 0\le\delta<3,          \tag{1}
$$
the centered closed span of the buffered local gauge-invariant families of bounded raw second norm and height $O(J_*)$ has physical edge at least $(3-\delta)/C$. This span reduces time. Take fixed-window refinement jointly before arbitrary limiting waits. In particular a nonzero centered survivor there loses at least $1-e^{-t(3-\delta)/C}$ of its norm in a further fixed physical time $t>0$. The conclusion says nothing about normalizing a disappearing sequence at the cutoff.

This replaces [PR127 §4](period127.md)'s $J_*^2w=o(s)$ for this purpose. Even at $\delta=12/11$ the old little-oh can be removed. More importantly, taking $\delta=2$ gives height $S/\sqrt w$ with edge $1/C$. In PR127's split this leaves only levels
$$
                    0<p\le w/S^2                                 \tag{2}
$$
to test for rare escape. Generally use $p\le w/S^\delta$ for $\delta>12/11$. The heat upper itself is still open.

## 2. A sparse observation and its spatial budget

First take a real raw unit $F$ in one range $J/2<|F|\le J$ off zero, without centering yet. Its spacetime widths are at most $mW$ for fixed $W$. Translate its time interval to $[0,mW]$ for the estimates. Assume $J^2w\le S^{\delta+o(1)}$, $J\ge1$. Given the field, at each location independently draw a ternary label $X$ with
$$
 \Pr(X=\pm1\mid F)=F_\pm/J,\qquad \Pr(X=0\mid F)=1-|F|/J .
$$
Here $F_+,F_-$ are the positive and negative parts. Write $p_\pm=E F_\pm/J$, $p=p_++p_-\le4/J^2$. Thus $J(X-EX)$ estimates $F-EF$. Subtracting the mean **before** generating the label could lose sparsity.

Fix $0<E<(3-\delta)/C$ and
$$
 0<\zeta<\min(7/11,(3-\delta-CE)/3),\quad
 D=\lceil S^\zeta\rceil,\quad v=mD,\quad N=\lfloor s/(64v)\rfloor .
$$
Choose a sufficiently small fixed $\epsilon>0$ and put
$$
 K=\min(\log S,\sqrt{s/w}),\qquad L=\lfloor\epsilon v/\log(2J)\rfloor.
$$
Use the smallest dyadic $k=2^j$ for which $P=kd\ge v$ and $r=\lfloor s/(64P)\rfloor$ satisfies $r^2\le L J^2/K$. Both limiting scales for $r$ diverge. Rounding and minimality give
$$
 Nr^2\asymp\min\{S^3/D^3,\ \epsilon s J^2/(K\log(2J))\},\qquad
 n=N(kr)^2\asymp_C S^{3-\zeta}/\log^2 S .                         \tag{3}
$$
Indeed, below the first admissible $k$, either the pitch is less than $v$ or the count exceeds $\sqrt{LJ^2/K}$. Doubling loses at most a factor two and one rounding unit. The three-dimensional array has counts $(N,kr,kr)$ and pitches $(4v,4d,4d)$ along $x,y,z$. All spans fit the cell of TL125. Split into classes by the two transverse indices modulo $k$. Each class is a translate of an array with pitches $(4v,4P,4P)$ and counts $(N,r,r)$.

Use lexicographic order with $x$ first. For site $i$ write $q_i$ for its conditional label law given the dense past and $l_i$ given only its own class past. Dropping the subscript on individual coordinates will cause no change of law. Then
$$
        n^{-1}\sum_i E D(q_i\Vert l_i)\le C_1 w/(N r^2).           \tag{4}
$$
The left side is exactly the entropy per sign in one class minus that on the dense array. This follows by the chain rule and translation, since the orders restrict correctly. At transverse pitch $4u$ for $u=2^i d$ use count $H_u=kr/2^i$. At each halving from $2u$ to $u$, insert time with pitch $4u$, drop the old $y$, insert the new $y$, drop $z$, insert the new $z$, drop time. Deletion increases entropy per site by subadditivity and equal marginals of parallel arrays. Each insertion costs at most $B_u$ per copy against all predecessors by [TL124 (1)](lifts124.md), where $B_u=G_u+3u d_s$ in TL125 notation. The widths are at most $mW\le u$, the transverse spans $<s/8$, and the private coins are separate. Here $B_u\le C_2 w$ by monotonicity, $u<s/4$ and TL125's pressure comparison. Summing $3B_u/(N H_{2u}^2)$ gives (4) by a geometric series. No independence of the residue classes is used.

## 3. Pay for active predecessors together with the current reading

Within the class past at $i$, let $B$ mean that more than $L$ earlier labels on the **same $x$ plane** are nonzero. For $a_i=|F_i|/J$, $E a_i=p$ and $\operatorname{Var}a_i\le p$. At maximum transverse index distance $j\ge1$, centered covariance is bounded in modulus by $C_W p(m/(Pj))^2$. Indeed separate along the more distant coordinate, with gap at least $4Pj-mW$. Reflect the reversed and forward marks, put half the transfer gap on each and apply Cauchy and [MA63 (2)](match63.md) in that direction. Tangential translation does not alter norms. Independent coins conditional on the field give the joint active probability $E a_i a_{i'}$. There are at most $8j$ such sites per ring, so
$$
 J^2 E[1_B(l^++l^-)]
    \le \frac{C_W}L\{r^2/J^2+(m/P)^2\log(2r)\}=o(1).               \tag{5}
$$
Use $K\to\infty$, $P\ge mD$ and $\log(2J)=O(\log S)$. The current activity is essential in this estimate.

For either sign, uniformly in the site,
$$
               J^2 E[(l^\pm-p_\pm)^2 1_{B^c}]=O_W(D^{-1/2}).       \tag{6}
$$
Here are details of the change to [TT62 §§3–4](tensor62.md). Pair $\phi=F_\pm-EF_\pm$ with the field average of the coin predictor $J(l^\pm-p_\pm)1_{B^c}$. Both have raw norm at most one by conditional projection. At zero displacement their pairing is exactly the left side of (6). Divide the predictor by $J$ and expand by the actual same-plane predecessor word. Coefficients are bounded by one on the earlier whole planes. Each retained word contributes after coin averaging a product of three bounded factors, on $x<0$, $x=0,y<0$, $x=y=0,z<0$ in relative center coordinates. There are at most $3^{r^2}$ words if $r^2\le L$ and otherwise at most
$\sum_{a\le L}\binom{r^2}a2^a\le(2e r^2/L)^L$.
The latter follows by using the generating function at $L/(2r^2)$. In both cases the log count is $O(\epsilon v)$ by $r^2/L\le J^2/K$ in the second case.

The three diagonal cuts of TT62 at $-D/8,-D/4,-D/2$ apply since $P\ge v$ and no discarded group is needed on the retained side. Thus its mesh estimate (6) there has log cost $O(1+\epsilon mD+\log(2J))$, small against $2^{-100}mD$ for sufficiently small $\epsilon$. For clarity, the bound on a single term comes from eight reflected factors after three squarings, with seven separated from the moving original in time by at least $D/8-O(W)$ at zero shift. The mesh annihilator, interpolation and strip recurrence TT62 (6)–(7) then apply unchanged. Stop the halvings with radius in $[\sqrt D,2\sqrt D)$. The vertical errors are $\exp(-c m\sqrt D)$, and both chronological bounds there are $O_W(D^{-1/2})$ by MA63 (2) on $\phi$ and its reversal. The horizontal contribution to log modulus at zero is $O((1+mD+\log S)\exp(-c'\sqrt D))=o(1)$. This proves (6) without a bound on the number of earlier whole planes. Using a small fixed positive power for $D$ here only affects the explicitly counted powers in (3).

## 4. A logarithmic gain from the sparse conditional law

For one sign abbreviate its probabilities by $q,l,p_0$. By projection $E(q\mid\text{class past})=l$ and the conditional squared difference has mean at most $l$. Thus (5) pays for $B$. Fix $\gamma=\zeta/8$. On $B^c$ where $l>J^{-\gamma}$ and $J$ is sufficiently large, $l>2p_0$. Hence $l\le4J^\gamma(l-p_0)^2$, whose total cost after multiplication by $J^2$ is $o(1)$ by (6), since $J\le S^{3/2+o(1)}$. On $l\le J^{-\gamma}$ binary relative entropy is at least
$c_\gamma\log(2J)(q-l)^2$. For $q\le\sqrt l$ use the second derivative $1/(q(1-q))$ along the interval. Otherwise use $q(\tfrac12\log(1/l)-1)$ as a lower bound by expanding both terms. The case $l=0$ is automatic. For bounded $J$ use Pinsker throughout. Marginalizing to either sign only decreases relative entropy.

Set $Q_i=E(F_i-EF_i\mid X_{<i})$. Equations (4)–(6), including $(l-p_0)^2\le l^2+ p_0^2$ on $B$ (use also $J^2p_0^2=O(J^{-2})$ or $\Pr(B)\le r^2p/L$), give
$$
 \frac1n\sum_i E Q_i^2
 \le o(1)+\frac{C J^2w}{N r^2\log(2J)}
 \le o(1)+C'\left[\frac{K w}{s}+\frac{J^2 w D^3}{S^3\log(2J)}\right]=o(1). \tag{7}
$$
Here $\Pr(B)\le4/K$ even for bounded $J$. The log gain cancels the cost of specifying active locations.

Use the opposite **real** array at gap $d$ in [TL125 (4)](lifts125.md). Integrating private coins gives residual $U_i=F_i-EF_i-E(Q_i\mid\text{field})$, of raw norm at most one. The opposite real array determines the opposite residual. Conditioning $J(X_i-EX_i)-Q_i$ on the opposite array and earlier signs costs at most $J$ times twice the conditional total variation. Pinsker, Cauchy, the entropy chain and TL124 (1) give $\sum_i\langle[U_i],R_\mu^d[U_i]\rangle\le J\sqrt{2nB_d}$. Projecting below $E$ and taking the normalized direct sum yields
$$
 \|1_{[0,E]}(-m\log R_\mu)[F-EF]\|
 \le\left(n^{-1}\sum_i E Q_i^2\right)^{1/2}
        +(2J^2 e^{2dE/m} B_d/n)^{1/4}=o(1),                        \tag{8}
$$
since $\delta+CE+\zeta<3$. This holds uniformly over the indicated single ranges with the same upper envelope for $J$.

## 5. Recombining an increasing number of ranges

After dividing by one common fixed norm bound take a real reading of raw norm at most one and height $O(J_*)$, split on $2^{i-1}<|F|\le2^i$, and write the pieces as $f_i$ with raw norms $b_i$. Discard ranges lying wholly below $1/m$ and then pieces with $b_i<1/\log m$. This costs $o(1)$ in raw norm because the remaining index list before the second deletion has length $O(\log m)$ and the pieces are disjoint. Apply (8) to $f_i/b_i$ with $J=2^i/b_i$. The logarithmic increase fits (1). Center each part, writing $u_i=f_i-E f_i$. For fixed physical time $t>0$ the diagonal pairing across that delay is at most $b_i^2(e^{-Et}+o(1))$ uniformly. A positive buffer only helps. For $i<j$ the absolute cross pairing is at most $2^{2+i-j} b_j^2$ by the height of the first mark and $E|f_j|\le2^{1-j}b_j^2$, including the product of means. This uses the original positive path measure.

For $|j-i|\le h$ use reflected Cauchy on the two half-delayed vectors and $\sum_i b_i^2\le1$. For the remaining pairs sum the geometric bound. For the complete centered vector in the fixed-window limit the return is thus at most
$$
                   (2h+1)e^{-Et}+8\,2^{-h} .
$$
Take $h=\lceil At\rceil$ with $A\log 2>E$, then $t\to\infty$. The spectral theorem excludes all weight below $E$. Let $E$ increase to the claimed edge and take closed span. Real and imaginary parts suffice. The proof avoids multiplying a vanishing spectral error by the growing number of ranges.

Finally apply PR127's diagonal clipping at multiples of $J_*$ and [VR127](visible127.md)'s visibility deletion with this enlarged first summand. Its complementary representatives have support probability $o(J_*^{-2})$, hence (2) suffices at the specified choice. Independent draws of the private labels cost one uniform per site on the **same** field. Rejection for a prescribed prefix $u$ takes $1/\Pr(u)$ ideal independent field-window draws in expectation. The sparse expansion counts terms in a proof and supplies no cheap conditional sampler.

**Controls and decision.** A perfectly copied rare letter of probability $J^{-2}$ has entropy asymptotic to $2J^{-2}\log J$ and unit raw norm after multiplying by $J$. The gain cannot be replaced by a power of $J$ on that information alone. The massless gas fails the heat premise by [GA30](activation30.md), and a single collapsing level passes it. Keep the common heat test and concentrate the complementary escape test on (2) first. This does not establish either estimate, the interacting identification or a gap in the general Yang–Mills problem. [Finite checks](octaves128.py) cover the label accounting and adverse controls. Source locations appear in the round 128 reading record.
