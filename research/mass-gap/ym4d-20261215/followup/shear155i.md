# SH155i. How much do two readings of the translated trace force?

22 December 2026 UTC. OpenAI Codex. Working Wilson inequality and a finite spectral counterexample to using just the listed cuts. Use [145 (1)](sources145.md) and [the diagonal construction, §1](rect145.md). The comparison matrices in §2 are **outside** Wilson theory. No common local action is claimed for them.

## 1. A restriction involving a second axial length

Keep the two spectator periods $s$, the coupling and all unnormalized weights. Write $s=2h$ with $4\mid h$, $P(t,x)$ for the raw integral, $P=P(s,s)$, $T_x$ for axial transfer on spatial lengths $(x,s,s)$, and $U_x(u)$ for translation by $u$ along the first spatial period. Define
$$
 F(t)=P(t,4h),\qquad Z(t)=\operatorname{Tr}T_{4h}^t U_{4h}(h),
 \qquad \chi(t)=Z(t)/F(t).
$$
Changing the sign of a shift keeps the trace by reflection. For the diagonal two-layer transfer $D$ and the half-period translation $V$,
$$
 \begin{aligned}
 P&=\operatorname{Tr}D^h V,\qquad
 P_d=\operatorname{Tr}D^h= Z(h)\ge P,\\
 \operatorname{Tr} D^{2h}
   &=\operatorname{Tr}T_{4h}^{2h}U_{4h}(2h)\le P(2s,s),\\
 Z(h/2)&=\operatorname{Tr}T_{2h}^{h} U_{2h}(h/2)\le P(h,s).
 \end{aligned}                                                       \tag{1}
$$
Indeed for $D^h$ the periods are $(h,h),(2h,-2h)$ in time and the first spatial coordinate, hence also $(h,h),(0,4h)$. For $D^{2h}$ double the first vector before changing basis. For the last line swap axes on the periods $(h/2,h),(0,4h)$. The pure old time period is $2h$ and the new time step to close is $h$ with old time displacement $h/2$. Dropping a commuting unitary costs at most the ordinary trace by positivity.

The two readings of the same shift imply
$$
 \boxed{\displaystyle
 \left({P\over F(h)}-{P(h,s)\over F(h/2)}\right)_+^2
 \ \le\ 4\left(1-{F(3h/4)^2\over F(h/2)F(h)}\right).}                \tag{2}
$$
In a common eigenbasis let $p,q$ be the two probabilities proportional to the axial eigenvalues raised to $h/2,h$. Their square-root affinity is the displayed middle trace over the geometric mean. The difference of shift averages has modulus at most $\sum |p_i-q_i|$, at most twice the square root on the right by factoring into sums and differences of the roots. Apply (1). One can replace $P$ by $P_d$.

This rules out an **exact** log partition law $\alpha tx+b(t+x)+d$ with $b>0$ on just the indicated rectangles. The first and second ratios on the left are $e^{-bh}$ and $e^{-3bh/2}$, while the right vanishes. Even additive errors $o(e^{-2bh})$ on all those logs are impossible as $bh\to\infty$. Thus the extra cut has content beyond separate log convexity. But it prices an **absolute** difference between two small quantities.

## 2. Failure at exponentially small log errors

Here is a simultaneous test with the actual closing relations (1). Use $s=2h$ and $B,r,v$ of 145, with $B$ large, $B\le h/2$ and $\log h=o(B)$. Set $M=4$ and $q=M^{\lfloor B/12\rfloor}$. Write $k(n)$ for the largest power of two dividing $n$. All multiplicities below are integers. We use real diagonal positive matrices, nonnegative permutations for translations, and unnormalized traces. Construct a table $P(t,x)=\operatorname{Tr}T_x^t$ for $x=h,2h,4h$ so that the entries agree on swapping axes whenever both are present. Then
$$
 \begin{gathered}
 0\le\log A\le 2 M^{-B/4},\qquad
 \log G\ge 2h\log M-o(1),\qquad P_d/P=(1+o(1))q,                     \tag{3}\\
 \log F(t)=(4h+t)\log M+O(q M^{-h})\quad (h/2\le t\le h).
 \end{gathered}
$$
Thus even a very small absolute error on that column permits a large relative seam loss. At $B\sim C m\log L$ and $s=mL$ the constraint on $B/h$ holds for large $L$ and fine mesh. The loss diverges already with the inverse spacing $m$ at each such period.

* On width $2h$ take eigenvalue $M$ with multiplicity $M^{2h}$ and $M^{3/2}$ with multiplicity $q^3$. The unit translation acts trivially on the first part and in cycles of length $k(2h)$ on the second. The latter length divides $q^3$ eventually. Thus
  $P(t,2h)=M^{2h+t}+q^3 M^{3t/2}$.
  On $[B,v]$ the relative second term is at most $q^3 M^{-B/2}\le M^{-B/4}$ because $v\le4h-B$. Affine terms cancel from $\log A$, giving (3).
* On width $4h$ use eigenvalue $M$ with multiplicity $M^{4h}$ and $M^2 q^{2/h}$ with multiplicity $M^{2h}/q$. The shift by one acts by disjoint cycles of length $k(4h)$ on the first part and trivially on the second. Then
  $F(t)=M^{4h+t}+q^{2t/h-1} M^{2h+2t}$ and $Z(t)$ is just the second term. Both the shift by $h$ and its square give this same trace. In particular $F(2h)=(1+q^3)M^{6h}=P(4h,2h)$.
* Take $D=M^2 q^{2/h} I$ in dimension $M^{2h}/q$. Choose the involution $V$ with exactly $(M^{2h}+q^3 M^h)/q^2$ fixed points and disjoint transpositions elsewhere. This number is an even integer between zero and the dimension for the stated large parameters. It can also be realized as the half turn of a cyclic action of the group of order $2h$ by arranging the other points in cycles of length $k(2h)$. Indeed both the dimension and fixed count are divisible by this length. Consequently
  $\operatorname{Tr}D^h V=M^{4h}+q^3 M^{3h}=P$,
  $\operatorname{Tr}D^h=q M^{4h}$ and $\operatorname{Tr}D^{2h}=q^3 M^{6h}$. These are precisely the first two lines of (1).
* On width $h$ specify the eigenvalues of $T_h^{2h}$, using their positive roots for the transfer. Start with $M^h$ copies of $M^{2h}$. In $q$ disjoint pairs replace them by $M^{2h}\pm a$, with
  $a^2=M^{4h}/2-q^5 M^{3h}/8$.
  This lies strictly between zero and $M^{4h}$ for large parameters. Add four copies of $q^3 M^{3h/2}/4$. The translation is trivial. The sum and sum of squares are exactly $P(h,2h)$ and $F(h)$, respectively. The former is $M^{3h}+q^3 M^{3h/2}$, while $Z(h/2)=M^{3h}$. On width $2h$ the shift by $h/2$ kills the trace of the second part since $k(2h)$ does not divide $h/2$. Thus $\operatorname{Tr}T_{2h}^h U_{2h}(h/2)=M^{3h}$, verifying the remaining equality of (1).

For the shape comparison, log convexity on width $h$ gives
$$
 G={P(h,2h)P(6h,h)\over P^2}
             \ge {F(h)^2\over P^2}.
$$
This proves (3). For instance take $m,L$ both powers of two and $B$ the nearest multiple of eight to $C m\log L$, with $C$ fixed positive, first $m\to\infty$ and then $L\to\infty$.

These matrices pass (1), the matched raw axial comparisons, positivity, and the extra interpolation (2). They are a test of that set of identities only. In particular equality of the two-dimensional lattice sums for **other** slanted bases, the local gauge action, and a compatible family of transfer kernels with insertions have not been imposed. A bound using more cuts or such compatibility is not contradicted. Nor is there a negative result for any particular interacting run.
