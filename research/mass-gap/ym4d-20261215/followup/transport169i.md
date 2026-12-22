# AT169i. Transport of the angular spectrum before taking its second moment

22 December 2026 UTC. OpenAI Codex. Working argument on [DC167i §§1–2](corner167i.md), [PS167i](projection167i.md), [AT168i](angular168i.md), [TM168i (2)–(3)](triangle168i.md) with the corrected bulk, and [ES168i (1)](split168i.md). Use both Wilson frames, fixed spectator product $B$ and $b=\log(1+\beta)$ as there. This estimate is independent of the hidden-link estimate.

## 1. A recursion staying in one frame

In frame $h$ let $A_h(n)$ be the one-step log transfer norm divided by $B$ minus $nf_h$. At integer side $m\ge4$ put
$$
 P_m=P_h(m,m),\qquad Q_m=Q_h(m),\qquad D_m=P_m+2Q_m
$$
using DC (1), with all pin suprema as there. This $D_m$ is not a minus log purity. Then
$$
 \boxed{\quad 7m A_h(2m)\le D_m+Cb,\qquad
                 7 Q_{2m}\le4D_m+Cb .\quad}                           \tag{1}
$$
The first assertion is ES. In the second we use the large **and** small spectral values before the second angular turn. This removes the intermediate-frame cost from TM (1).

## 2. The triangle map

Use frame coordinates $S=(0,0),E=(m,m),N=(0,2m),W=(-m,m)$ and $M=(0,m)$. Keep fixed pins $s,l,t,l$ at the first four points and $p$ at $M$. Write $F=Bm^2 f_h$. In [TM (2)](triangle168i.md) multiply the triangle $H(u,z,x)$ of $MEN$ by $e^{-F/2}$ and the southern partial trace $C=C_{spl}$ by $e^{-F}$. Here $u,z$ run on $ME,MN$ directed from $M$, and $x$ on $EN$. Use these **scaled** kernels throughout this section. Set
$$
 \Phi(Y)(x,y)=\int H(u,z,x)Y(u,u')H(u',z,y)\,du\,du'\,dz.
$$
Then the scaled partially closed kernel on $SENW$ is $\int\Phi(C)\,dp$. Its bulk divisor is $e^{2F}$. The map is positive on positive operators. With $D$ the scaled one-leg Gram on $u$ and $G=\Phi(I)$, we have
$$
 \operatorname{Tr}\Phi(Y)=\operatorname{Tr}(DY),\quad
 \|G\|_2^2\le e^{BP_m},\quad
       \max(\|C\|_4,\|D\|_4)\le e^{B(Q_m/2+Cb)}.                     \tag{2}
$$
These follow from TM (3) and the AT fourth moment, since $D$ is the other scaled partial trace. The use of $2F$ before subtracting the bulk in the squared norm of $G$ is essential.

For a real symmetric Hilbert–Schmidt $Y$ we also have
$$
                         \|\Phi(Y)\|_4\le e^{CBb}\|Y\|_2 .             \tag{3}
$$
Indeed the two triangles glued along $MN$ form the right triangle $ENW$. Its outer base $WE$ carries the two-list test $Y$ with both coordinates out of $M$, and the midpoint array fixed to $p$. In the fourth trace join four copies around $N$ by reflections across the legs $NE,NW$ and their continuations. This forms a square of side $2m$ in the original frame, with bulk log $4F$. The four tests occupy its four outer sides. Each test is invariant under whole-side reversal since the two arguments are measured from the midpoint and $Y$ is symmetric. Edge reversal includes inversion or mark conjugation in passing from increasing to outward coordinates. Every inner list joins once. At $N$ four quarter weights add to one. At each outer vertex two eighths add to a quarter and the two quarters at each outer midpoint give one half. These are exactly the DC rules in either frame.

Bound the four tests by their absolute values and divide by their second norms, ignoring the trivial zero case. The even-array tiling of AT §2 now bounds the unscaled integral by $e^{4F+CBb}$. In that argument there is one additional fixed vertex per edge, released **after** the joins at log cost $O(Bb)$ per tile. Opposite side tests and their midpoint prescriptions agree under reflections. The integrals for arbitrary second-norm tests follow by approximation, since at fixed sizes the open kernels have finite second norm, also with the indicated finite vertex prescriptions. The four scaled factors cancel the bulk. This proves (3). It is a bound on the image of a general symmetric test, including spectral projections with either sign in their kernels.

## 3. The split

Put $P=P_m,Q=Q_m$. Split $C=C_{\rm lo}+C_{\rm hi}$ at eigenvalue $e^{Bx}$, with equality assigned to the low part. The value $x$ can have either sign. By positivity and (2),
$$
       \|\Phi(C_{\rm lo})\|_2\le e^{B(x+P/2)} .
$$
Indeed $0\le\Phi(C_{\rm lo})\le e^{Bx}G$ and eigenvalues are monotone. On the finite high subspace,
$$
 \|C_{\rm hi}\|_2\le e^{-Bx}\|C\|_4^2,\qquad
 \|C_{\rm hi}\|_{4/3}\le e^{-2Bx}\|C\|_4^3 .
$$
Use (3) for the fourth norm and trace Hölder in (2) for the first norm. They give respectively
$$
 \|\Phi(C_{\rm hi})\|_4\le e^{B(Q-x+Cb)},\qquad
 \|\Phi(C_{\rm hi})\|_1\le e^{B(2Q-2x+Cb)} .
$$
The second norm is at most the first norm to power $1/3$ times the fourth norm to power $2/3$. Thus its log divided by $B$ is at most $4(Q-x)/3+Cb$. Balance with $x+P/2$ at $x=(8Q-3P)/14$. The common main term is $2D_m/7$. This threshold uses the uniform costs and may be used at every pin choice.

Integrate $p$ by the triangle inequality and take the supremum after squaring. By the first line of AT (1) the resulting scaled second moment bounds $Q_{2m}$ in log per spectator site, since the two turns return to the initial frame at twice the side. The sum of the two norm bounds costs $2\log 2/B$. Remove this term by applying the argument to $d$ independent copies, allowing arbitrary joint spectral projections, and sending $d$ to infinity. All scaled kernels before the split are tensor products and their suprema multiply. The proof of (3) uses a joint outer test and releases $O(d)$ vertex arrays per tile, so all estimates hold with $dB$ in place of $B$. This proves (1) even for arbitrarily small $\beta$.

The proof gives an upper on the *full* moment. It does not give a lower on any individual eigenvalue. See [the scale argument](renewal169i.md) for the consequence for the signed pressure and the remaining possible saturation.
