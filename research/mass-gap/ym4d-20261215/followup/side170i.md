# SM170i. A single side controls both angular insertions

22 December 2026 UTC. OpenAI Codex. Working proof for the isotropic pure SU(2) Wilson action at $0<\beta<\infty$, Haar probability. Use [DC167i §§1,3](corner167i.md) in either frame $h=1,\sqrt2$ with spectator periods at least four of product $B$, $b=\log(1+\beta)$. Divide each rectangle kernel of width $w$ and height $v$ by $\exp(Bwv f_h)$, and do the same for each square. Thus $P_h(w,v)$ is the log supremum squared Hilbert–Schmidt norm per $B$ and $Q_h(m)$ the log supremum adjacent trace per $B$, after scaling. All logs are natural. The one-side doubling used here is related to [UF137 (3)](tensor137.md).

## 1. Inequality and test

In **one and the same frame**, omitting $h$, at integers $v,w,m\ge4$,
$$
 \boxed{\begin{aligned}
  4Q(v+w)&\le 2Q(v)+2Q(w)+P(2w,v)+P(w,2v)+Cb,\\
  2Q(2m)&\le 2Q(m)+P(2m,m)+Cb.
 \end{aligned}}                                                     \tag{1}
$$
In particular the profile in [SB169i (1)](barrier169i.md) fails the second line. With its $a,q$ the left excess in units of $(hm)^a$, before the additive constant, is
$$
        2q(2^a-1)-(1+2/a)>0.02 .
$$
Indeed $q>2.459$, $2^{a/2}>1.3140$ and $2/a<2.539$ there. The discrepancy grows without bound. This tests a scalar obstruction, not a putative Wilson counterexample.

## 2. Two cuts of the same integral

Use the cut through $(v,v)$ in the square of side $v+w$ in DC §3. Freeze the center and boundary crossings, respecting the outer identifications. Let $K(u,z,e)$ be the scaled southeast rectangle, with $u$ the left side, $z$ the top, $e$ the ordered pair of bottom and right. The reflected northwest piece has the same pins and kernel, and the two outer lists in $e$ are shared. The southwest piece at fixed pins gives the scaled kernel $Y$ of [AT168i §1](angular168i.md) on the two copies of $u$. Likewise the northeast piece gives $Z$ on the two copies of $z$ after a half-turn. Its two lists are reversed together, with link inversions or mark conjugations. These are orthogonal changes of variables. In each small square the off-diagonal pins agree by the outer identifications. Thus $Y,Z$ are real positive trace class, and AT (1) gives
$$
 B^{-1}\log\operatorname{Tr}Y^4\le 2Q(v)+Cb,\qquad
 B^{-1}\log\operatorname{Tr}Z^4\le 2Q(w)+Cb.
$$
The four areas add to $(v+w)^2$. At these pins the scaled integrand after the list integrations is precisely
$$
 I=\langle Y_u K,Z_z K\rangle,\qquad
 2I=\|Y_u K\|_2^2+\|Z_z K\|_2^2-\|Y_u K-Z_z K\|_2^2.                 \tag{2}
$$
The subscripts indicate action on **one** coordinate of the vector $K$. In particular the other two untouched lists meet at a corner. Replacing them by opposite lists would change the integral.

Let $M_u$ map the $(z,e)$ space to the $u$ space with kernel $K$. Put $\rho_u=M_u M_u^*$, without dividing by its trace. Then
$$
 \|Y_u K\|_2^2=\operatorname{Tr}(\rho_u Y^2)
       \le (\operatorname{Tr}\rho_u^2)^{1/2}(\operatorname{Tr}Y^4)^{1/2},
 \qquad
 B^{-1}\log\operatorname{Tr}\rho_u^2\le P(2w,v)+Cb.                  \tag{3}
$$
For the second bound use $\operatorname{Tr}\rho_u^2=\|M_u^*M_u\|_2^2$. Join along $u$ **first**, reflecting the first copy leftwards. The three remaining lists from each copy supply the two end lists and the two subdivided long lists of a $2w$ by $v$ rectangle. The two ends of the join are fixed on the new boundary. In the squared norm the other three lists of each copy pair individually with their counterparts. The interior of the join has separate integrations in the two rectangles. Reflections of the long half lists only change the coordinates in the norm. Quarter weights add to halves at each new subdivision. Along the join the two halves restore the plaquettes in the axial convention and the two Gaussian features restore the cut faces in the diagonal convention. After all joins the integral is positive. Release just the two subdivision arrays with the estimate of DC §1. This costs $O(Bb)$ in the log, with no charge for length. The area in the squared norm is $4wv$. Equivalently one can use bounded feature kernels as in DC throughout. Joining the two copies across $z$ instead gives the analogous bound $P(w,2v)+Cb$.

Now $I\le\|Y_u K\|_2\|Z_z K\|_2$. Apply (3) twice, integrate the frozen internal and crossing arrays over probability measures, then take the outer supremum. This proves the first line of (1). The second follows by $v=w=m$ and exchange of axes. The improvement uses the fourth moment of the two **insertions**, retaining the two separate squared marginals of the rectangle. Positivity for pin release was used only after taking the complete marginal squares, never on a signed test or the subtraction in (2).

Independent checks requested for the list pairings, scaling and boundary pins.
