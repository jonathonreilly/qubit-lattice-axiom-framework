# TM168i. Two successive angular spectra on one triangle

22 December 2026 UTC. OpenAI Codex. Working proof using [AT168i](angular168i.md) and [DC167i](corner167i.md). Same finite Wilson integrals, arbitrary spectator periods at least four, both frames and $\beta>0$. Write $P_h(m,m)$ for the log squared norm of the open square per spectator site, supremized over its four pins and with twice its bulk removed.

## 1. The joint estimate

Use subscript $0$ at side $m\ge4$ in frame $h$, subscript $1$ at side $jm$ in frame $\bar h$, and $2$ at side $2m$ in the original frame. Capitals $Q,R,P$ are excess logs per spectator site throughout. There is an absolute $c$ such that
$$
       \boxed{5 Q_2\le 5 R_1\le 4 Q_0 +2 P_0+2 Q_1+cb .}             \tag{1}
$$
In particular, growth by $4/3$ at each of the two turns to leading order would demand $P_0\ge(10/9)Q_0$ to the same order. This tests a different constraint from AT (3). It keeps the matrix on the first leg inside the test for the next hypotenuse.

## 2. Retain the common triangle

In the coordinates of frame $h$ use $S=(0,0)$, $E=(m,m)$, $N=(0,2m)$, $W=(-m,m)$ and $M=(0,m)$. Put pins $s,l,t,l$ around this larger square and condition on $p$ at $M$. Let $X$ be its partially closed kernel at level 1, i.e. identify $SE$ and $SW$, leaving lists $x,y$ on $EN,WN$ toward $N$. Let $H(u,z,x)$ be the level 0 triangle $MEN$ with legs $u,z$ on $ME,MN$ out of $M$ and with hypotenuse $x$. Thus $H$ depends on $p,l,t$.

Write $C=C_{spl}$ at level 0, with legs directed from the common pin $p$ to $l$. Then
$$
 X(x,y)=\int dp\int H(u,z,x)\,C(u,u')\,H(u',z,y)\,du\,du'\,dz.        \tag{2}
$$
Indeed the southern triangles $SME,SMW$ are joined along the two identified outer lists and along $SM$. Unfold across $SM$ as in DC §2 to get exactly $C$ on $ME,MW$. The northern triangles share $MN$ and the reflection in $SN$ identifies their coordinates. The two quarter weights at $M$ in the southern pair and the two in the northern pair add to one. At each of $E,W$ the two eighths give a quarter. At $S,N$ the two eighths there also give a quarter. The marked sides are paired by integrating the Gaussian once, the axial sides retain the full list of links. In particular (2) leaves the center pin integrated once, even when the turned edge has $2m$ links.

View $H$ as a vector on three lists with product reference measure. Its unnormalized one-leg Gram operators on $u,x$ will be denoted by $D,G$. At fixed pins,
$$
 D=C_{tpl}\quad\text{at level 0},\qquad
                     \operatorname{Tr} G^2\le \exp(2F+B P_0).          \tag{3}
$$
For the first identity glue two copies on $x$, then identify the $MN$ legs. This is the rising split of AT with right-angle pin $p$ and hypotenuse endpoints $t,l$. An orientation change on a common list is an orthogonal change of coordinates. For the second, take the other Gram on the pair $(u,z)$ instead of $x$. It is one open square with the off-diagonal pin duplicated. Its squared Hilbert–Schmidt norm is at most the supremum defining $P_0$. Here $F=Bm^2 f_h$ as in AT.

## 3. Two moment tests

Set $Y=\operatorname{Tr} X^2>0$. Pair (2) with $X$ itself. At fixed $p$, the integrand is
$$
 \begin{aligned}
 \langle H,(C\otimes I\otimes X)H\rangle
   &\le(\operatorname{Tr} DC^3)^{1/3}
           (\operatorname{Tr} G X^{3/2})^{2/3},\\
 \operatorname{Tr} DC^3
   &\le(\operatorname{Tr} D^4)^{1/4}(\operatorname{Tr} C^4)^{3/4},\\
 \operatorname{Tr} G X^{3/2}
   &\le(\operatorname{Tr}G^2)^{1/2}Y^{1/4}(\operatorname{Tr}X^4)^{1/4}.
 \end{aligned}                                                       \tag{4}
$$
The first estimate is scalar Hölder on the squared coefficients of $H$ in the eigenbases of $C$ and $X$ on **different** legs. Both are positive trace class by AT. The next inequality is Schatten Hölder, requiring no commutation of $C,D$. The last uses Hilbert–Schmidt Cauchy and $(\operatorname{Tr} X^3)^2\le Y\operatorname{Tr} X^4$.

At either level $i=0,1$, AT (1) bounds the fourth log moment at every pin choice by $4\cdot 2^i F+2B Q_i+cBb$. Hence (3)–(4) hold with the following uniform upper after cubing the first line. Integrate the uniform bound in (2) against probability Haar before cubing to get
$$
 Y^3 \le
 e^{4F+2B Q_0+cBb}\,
 e^{2F+B P_0}\,
 Y^{1/2} e^{4F+B Q_1+cBb}.
$$
The three bulk exponents sum to $10F$. Divide by $Y^{1/2}$, take twice the log and subtract $20F$. Taking the supremum gives (1) by AT. No lower on conditional eigenvalues or common maximizer across pin choices entered.

The loss in (4) tests the *joint* distribution of the two eigenvalue lists under $H$. Arbitrary replacement by independent samples would change the inequality's input. A check of (2) at unequal pins, the directions of the two free lists and the factor $5$ in (1) is requested.
