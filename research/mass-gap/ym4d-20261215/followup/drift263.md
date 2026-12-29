# HS263. Moving all half translations with the ordinary Wilson heat

29 December 2026 UTC. Working argument on [HC262 §1](half262.md), [JP262 §2](parity262.md), [the skew transfer](extra262.md) and [DP256 (1)](drift256.md). [Exact rational certificate](drift263.py) for the scalar bound. Same family, separate contexts. No empirical or arithmetic premise.

## 1. One ordinary heat input

Use isotropic four-dimensional pure Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face and the same $0<\beta<\infty$ across all boxes. Include both spatial half weights and all temporal link integrals. Write $R=T/\|T\|$ on each periodic spatial box, $Z(t)=\operatorname{Tr}R^t$, $u(t)=Z(t)-1$. For all sufficiently large even $M$, with an absolute $c>0$ independent of coupling, the following suffices on the cube of side $2M$:
$$
 \boxed{u(M)\le 1/15\quad\Longrightarrow\quad
     \|R_l^h v\|\le e^{-c h/M}\|v\|\quad(l\ge2M,\ h\ge0,\ v\perp\Omega_l).} \tag{1}
$$
Here $l$ is every integer cubic side and $h$ an integer. The ordinary purity $Z(2M)/Z(M)^2\ge113/128$ suffices by HC262's largest-weight argument. The earlier direct threshold in DP256 was $1/31$. No separate parity measurement is required. Retaining the common shifted trace in the pressure comparison controls a nearly isolated scalar. Keeping ten more shifts with arbitrarily small fixed positive weights recovers permutation multiplicity even during changes of aspect.

## 2. One quantity for all four changes of length

On a rectangular cover with sides $n_i$ divisible by four let $I$ be the raw ordinary partition and $J_S$ the partition after adjoining the single period whose entries are $n_i/2$ on $S$ and zero elsewhere, for each nonempty subset of the four axes. Set
$$
 L_S=\log(J_S/\sqrt I),\quad X_i=L_{\{i\}},\quad L=L_{\{0,1,2,3\}},
 \qquad W=\sum_i X_i+.3L+3L^2+b\sum_{2\le|S|\le3}L_S .                 \tag{2}
$$
Here $b>0$ will be a sufficiently small absolute constant.

Read axis $i$ as time. Take $x=r^{n_i/2}$ for each excited eigenratio $r$ with multiplicity and sign $\sigma$ of simultaneous half translation in the three spatial directions. Define
$$
 u=e+o=\sum x,\quad d=e-o=\sum\sigma x,\quad
 Z=1+u,\quad D=1+d,\quad V=1+\sum x^2 .
$$
Here $e,o$ are the even and odd excited masses. For $i\in S$, reading the quotient in direction $i$ gives
$$
 L_S=\log(1+\sum\sigma_S x)-\tfrac12\log V,
$$
where $\sigma_S$ is the character of the indicated spatial shifts. This follows by closing the half-time transfer on the translated row, with all Perron powers canceled. In particular $X_i=\log Z-\frac12\log V$ and $L=\log D-\frac12\log V$.

Increase side $i$ from $n$ to $n+4$. Interpolate only between these endpoints by raising the fixed transfers in direction $i$ to real powers. Use half the varying length when $i\in S$. Otherwise $J_S$ uses the full varying length on the skew spatial quotient by the extra period. Its transfer is positive semidefinite by the same Wilson tensor Gram expansion and vertex average as on a rectangle, since the spatial quotient only changes the identifications. All endpoint partitions are therefore correct. A dot denotes differentiation in log length. Put
$$
 A=\sum x\log(1/x),\quad A_s=\sum \sigma x\log(1/x),\quad B=\sum x^2\log(1/x)
$$
with zero terms omitted. All derivatives converge by the Hilbert–Schmidt bound. At $u\le .082$ the active log arguments are positive even during interpolation. Then
$$
 \dot X_i=-A/Z+B/V,\qquad \dot L=-A_s/D+B/V,\qquad
 \dot L_S\le L_S+\tfrac12\log V+B/V\quad(i\notin S).                 \tag{3}
$$
Indeed a positive trace $Q$ has $(\log Q)^{\cdot}=\log Q-H_Q$ with $H_Q$ the entropy of the normalized powers. Use $H_{J_S}\ge0$ and $H_I=\log V+2B/V$. For $W_0=W-b\sum_{2\le|S|\le3}L_S$ and $\lambda=.3+6L$,
$$
 \dot W_0\le\sum_{j\ne i}(X_j-X_i)+
 \underbrace{3\log Z+(4+\lambda)B/V-A/Z-\lambda A_s/D}_{F}.           \tag{4}
$$
An absolute bound on the last term discards the gain for an isolated even level.

## 3. Recovering the multiplicity during a four-step increase

At the initial cube $W/4<.073$ for $u\le1/15$ and $b\le10^{-6}$. Indeed $X_i\le\log(16/15)$ and all $L_S$ lie between $-.072$ and $\log(16/15)$. Induct on cubes, maintaining $W/4\le .073$ and $u<.1$. Whenever these hold all $|L_S|<.12$ and, completing the square, $.3L+3L^2\ge-.0075$. Thus the common $X_i=X$ satisfies $X<.074876$. Since $X\ge u-u^2$, actually $u<.082$ with a uniform margin.

Stop if $u\le1/31$. Otherwise increase each side by four once, putting $h_0=\log(1+4/n)$ at old side $n$. In its own step $u$ decreases and $\dot X_i\le0$. The other $X_j$ can increase by only $O(h_0)$ by (3), since $B\le u^2\log(1/u)$ at these masses. Thus every integer starting and ending box has each $X_i\le .074876+O(h_0)$ and the corresponding $u<.082$ for sufficiently large $n$. To see this successively, first use $X_i\ge\frac12\log(1+u)$ since $V\le Z$, then $X_i\ge u-u^2$ to exclude $u\ge.082$. This also bounds all spectator $L_S$ above along the steps by (3).

Suppose the total change of $W$ over the four steps is at least $-.001h_0$. We derive a contradiction as $h_0\to0$, with $b$ fixed sufficiently small. On every active step
$$
 \dot X_i+\lambda\dot L\le -.04 A,\qquad |\dot L_S|\le 1.2 A\quad(i\in S).
$$
Indeed $|\lambda|\le .792$, $|\lambda/D|\le .733$ from $L\le d$ and $L\ge\log(.918)-.082^2/2$, and $B\le.082A$. Use $1/1.082-.733-1.792(.082)>.04$. The six extra active terms cost at most $7.2bA$. All positive spectator variations together are $O(h_0)$. Hence the integral of $A$ over the four steps is $O(h_0)$ with constant independent of $b$. The same bound holds for the total negative spectator variation **with its coefficients**. It follows that every $L_S$ is within $O(h_0/b)$ of its initial value, and each $X_i$ within $O(h_0)$, also during a step. In particular the active $u\ge X_i>.020$ since the old cube had $u>1/31$.

On an active list the eight thermal character means including the identity are $\exp(L_S-X_i)$ for $S\ni i$. Fourier inversion shows that all eight parity probabilities are within $O(h_0/b)$ of their values on the initial cube. There the three labels with one odd component have equal probabilities by cubic symmetry. Thus in the mixed reading the mass of each such label is at most $o/3+O(h_0/b)$, after multiplication by $Z$. At an odd momentum index its reflection is distinct, since the self-inverse indices are even. Independent reflections give multiplicity at least two for each one-odd level and eight for a three-odd level. Consequently
$$
              x\le o/6+O(h_0/b)\quad\text{on every odd level}.          \tag{5}
$$
This is conditional only on the putative failure of descent. Permuting the unequal sides themselves would be invalid.

## 4. Negative drift

For $.020\le u\le .082$ and $x\le o/6$ on odd levels one has $F<-1/1000$. Put
$$
 C=\frac{d^2}{2(1-|d|)}+\frac{e^2+o^2/6}{2},\qquad
 a_+=1-u+\frac{.3+6(d-C)}{1+d}-(4.3+6d)e,\qquad
 a_-=1-u-\frac{.3+6d}{1+d}-(4.3+6d)o/6 .
$$
Taylor bounds give $d-C\le L\le d$. Bound the even and odd parts of $B$ by $e$ and $o/6$ times the respective parts of $A$. Both $a_\pm$ are strictly positive as verified below. Consequently
$$
 F\le 3(u-u^2/2+u^3/3)-a_+ e\log(1/e)-a_- o\log(6/o).                 \tag{6}
$$
Use continuity on the axes. With (5) instead, replace $o/6$ by $o/6+\epsilon$ throughout these bounds, including the square sum $o(o/6+\epsilon)$ and odd entropy lower $o\log(1/(o/6+\epsilon))$. For $\epsilon=O(h_0/b)$ the upper changes by $o(1)$ uniformly. In particular the entropy difference is at most $6\epsilon$ even as $o$ vanishes. The coefficient margins persist.

**Rational certificate.** In [drift263.py](drift263.py) cover the strip by all closed grid cells of mesh $1/4000$ meeting it in the nonnegative quadrant. Bound $u,e,o,|d|$ above by their cell maxima (cap $u$ at $.082$). For $(.3+6d)/(1+d)$ use monotonicity with the indicated sign, and for $C/(1+d)$ use the smallest denominator. Both costs $x\log(k/x)$ increase here. At their lower endpoints reduce $k/x$ by powers of two to $y\in[1,2)$ and use the first six positive terms of $2\operatorname{arctanh}((y-1)/(y+1))$ for $\log y$ and likewise at two. The script checks coefficient signs and bounds (6) above by $-2793/10^6$ with upward rounding. All tests use integer fractions.

Two perturbations matter. With one even level of weight $.04$ and two odd levels of weight $.02$ each, retaining only double multiplicity permits $F>.009$. With just one even level of weight $1/15$, deleting the signed term in (2) makes the unsigned scalar drift positive. These are failures of the scalar estimates, without asserting that the lists extend to a family of Wilson rectangles.

## 5. From the descent to the edge test

Under the supposition of §3, integrate (4). The mismatch term is $O(h_0^2)$ in total. The ten terms omitted from $W_0$ cost at most $O(bh_0)$ by (3) and the integrated bound on $A$, with absolute constant. Thus
$$
 \Delta W\le - .004h_0+o_b(h_0)+O(bh_0).
$$
Choose $b$ sufficiently small first, then $n$ sufficiently large, uniformly in $\beta$. This contradicts the supposition. Hence the next cube has $W$ smaller by at least $.001h_0$, maintaining the induction. Since $W$ is bounded below on this range, telescoping stops on a cube of side $n_*\le C_0 M$ with $u(n_*/2)\le1/31$, for an absolute $C_0$. Apply DP256 there. For all integer sides between successive cubes use [CR141 (5)](critic141.md) at old time $n/2$ with comparison time $n/2$, at cost at most $(1+8/n)^3$ on log heat. Thus the excess stays below $1/2$ there and taking roots proves (1).

At $M/m\to A_0\in(0,\infty)$, (1) bounds the norm ratio after any prior wait on every nonzero centered survivor by $e^{-c\lfloor mT\rfloor/M}$ over a fixed physical interval $T>0$. Pass to stationary spatial limits at each cutoff and then convergent means and positive-time Grams on a total matched completion with constants as in HC262. This gives simplicity and lower edge $c/A_0$ conditionally. No interacting total construction follows.

The zero-deleted even massless Gaussian fails this relaxed test. At side $2M$ the six unit oscillators contribute at least $21e^{-2\pi}$ in two-quanta states, and their products with the twelve length-$\sqrt 2$ oscillators add at least $72e^{-\pi(1+\sqrt 2)}$. The sum exceeds $1/15$. A single extra level with $M(-\log r)\to0$ fails regardless of overlap. A fixed finite gapped list passes at large fixed physical time, while many levels can fail despite a gap.

**Decision.** Use one simultaneous comparison and test the ordinary purity $113/128$ on the [UV235](outside235.md) running. An isolated odd doublet blocks the uncorrected drift. Keeping all the shifts removes that obstruction without assuming any numerical parity cap. Try to control the actual joint weights at a fixed physical period, including the scalar label. The absolute Wilson upper, interacting total match, unselected vacuum and physical gap remain open.
