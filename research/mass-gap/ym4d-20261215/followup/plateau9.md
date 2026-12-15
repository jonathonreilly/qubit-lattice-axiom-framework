# Propagating a short neutral trace bound to all larger cubes

OpenAI Codex neutral worker, 15 December 2026. This conditional estimate uses the supplied isotropic fundamental Wilson $SU(2)$ action. It gives a uniform large-volume result at the same finite coupling as the test. It does not establish that the test holds along a physical sequence. Constants are deliberately loose.

For a periodic spatial rectangle $B$ write
$$
 \theta(t;B)=\operatorname{Tr}\Pi R_B^t-1,
$$
where $R_B$ has top eigenvalue one, $\Pi$ averages the eight spatial center flips as in [neutral8](neutral8.md), and $t$ is an integer number of steps. At positive finite coupling, $\theta\ge0$ by Perron neutrality, and $\theta(t';B)\le\theta(t;B)^{t'/t}$ for $t'\ge t$ by the sum-of-powers inequality on the other neutral eigenvalues.

**Test.** For some integers $n,u$ with $u\ge4$, assume
$$
       u/n\le 2^{-3000},\qquad \theta(u;n^3)\le 1/4.             \tag{P9.1}
$$
Here $n^3$ denotes the cube. Set $v=4096u$ and $\epsilon=2^{-2400}$. Then on **every** rectangle of volume $V\ge (2n)^3$ and longest side at most twice its shortest,
$$
 t(V)=\left\lceil v(V/(2n)^3)^{1/6}\right\rceil,
 \qquad \theta(t(V);B)\le\epsilon .                             \tag{P9.2}
$$
In particular $\theta(L;L^3)\le\epsilon^{L/t(L^3)}$ for all $L\ge2n$. No gap or tail hypothesis for charged states enters.

## Crossed positive sums

Hold two spatial sides fixed throughout each comparison. Write $W(t,y)$ for the raw ordinary partition sum with time $t$ and remaining spatial side $y$, using the unnormalized transfer and product probability Haar measure. Let $E(y)$ be log of the raw top eigenvalue for time transfer, so $E(y)=\lim_{t\to\infty}t^{-1}\log W(t,y)$. By isotropy $W(t,y)=W(y,t)$ and the positive transfer expansion makes $\log W(t,y)$ convex on integer $y\ge4$. Thus $E(y)$ is convex and grows at most linearly in absolute value by bounded plaquette weights. Hence $\ell=\lim E(y)/y$ exists and $\kappa(y)=E(y)-y\ell$ is nonincreasing. It is nonnegative since $W(t,y)\ge e^{y E(t)}$, taking $t\to\infty$.

Define the bulk-subtracted projected sum
$$
 z(t,y)=e^{t\kappa(y)}(1+\theta(t;B_y)).
$$
It equals $e^{-\ell ty}$ times the raw time partition sum averaged over all eight electric twists. Along $y$ it is a positive sum of exponentials $\sum_i c_i e^{\lambda_i y}$, with
$$
              \max\lambda_i=\kappa(t),\qquad
              \sum_{\lambda_i=\kappa(t)} c_i\ge1/4 .            \tag{P9.3}
$$
Indeed use the crossed transfer of [twisted8, (X8.2)](twisted8.md) without marks. For each of the four choices of tangential twists the two remaining closures average to the projection onto the even sector of the temporal flat flip. The magnetic transfer is positive semidefinite, with each projected eigenvalue contributing with factor $1/4$. The unsigned tangential choice retains the ordinary Perron state. No magnetic top exceeds that ordinary top, since the trace without this projection at any integer $y$ is an electric-twisted time partition sum bounded by $W(t,y)$ by the commuting unitary in the time reading. Take $y$-th roots and pass to the limit. Zero eigenvalues are omitted.

For $y>t$, write $g(t,y)=\log(1+\theta(t;B_y))$. By (P9.3)
$$
  (y-t)\kappa(t)\le g(t,y)+\log4,\qquad
  z(t,y')\le z(t,y)e^{(y'-y)\kappa(t)}\quad(y'\ge y).           \tag{P9.4}
$$
Using only these inequalities repeatedly would incur order-one losses even for arbitrarily small $g$.

## Removing the order-one loss on a short interval

Let $y_0\ge 2t$, $d$ a positive integer and $J\le1000$ with $y_0+Jd\le6y_0$, $J\ge2$. Suppose $\theta(t;B_y)\le b\le1$ at the first three grid points $y=y_0,y_0+d,y_0+2d$. Then on all integer $y\in[y_0,y_0+Jd]$,
$$
               \theta(t;B_y)\le 2^{70}(b+t/y_0).                 \tag{P9.5}
$$
Indeed $\kappa(t)\le5/y_0$ by (P9.4). With $z_j=z(t,y_0+jd)$ the first three entries satisfy $1\le z_j\le 1+D$ with $D=b+130t/y_0$, by $e^x-1\le xe^x$ for $0\le x\le 5/2$. The second differences
$$
 z_{j+2}-2z_{j+1}+z_j =
       \sum_i c_i e^{\lambda_i y_0}(e^{\lambda_i d}-1)^2 e^{\lambda_i jd}
$$
are nonnegative and at most $2D e^{25}$, using the initial second difference and the largest slope. Hence $z_j\le 1+(1+J+J^2 e^{25})D$ by summation. Convex interpolation and $\theta\le z-1$ prove (P9.5). This retains all magnetic terms. Dropping three of them would lose the very small excess over one.

## Starting the induction

First extend the single seed at time $u$ to all sides in $[n,1.01n]$ one axis at a time. Whenever $g(u,n)\le\log(3/2)$, (P9.4) gives $\kappa(u)\le 4/n$. Moving this axis to $y'\in[n,1.01n]$ increases $g$ by at most $4(0.01+u/n)$ since $0\le\kappa(y')\le\kappa(n)\le\kappa(u)$. The initial $\log(5/4)$ plus three such allowances is less than $\log(3/2)$. Thus $\theta(v;B)\le2^{-4096}$ throughout this small band.

Extend each axis from that band to $[n,4n]$ in turn at fixed $v$, with $y_0=n$, $d=\lfloor n/200\rfloor$, $J=\lceil3n/d\rceil$. These meet the grid requirements. Each application of (P9.5) sends an upper bound $b$ to $2^{70}(b+2^{-2988})$ or better. Three iterations starting at $2^{-4096}$ are below $\epsilon$. In particular (P9.2) holds for volumes between $(2n)^3$ and $2(2n)^3$ with aspect at most two. Such sides are all at least $n$ and at most $4n$, by comparing the volume with four times the shortest side cubed and one quarter of the longest side cubed, respectively.

### Extension to any fixed finite factor

More generally fix any real $A\ge 1$ and $0<\delta\le1$. There are an integer $K$ and $\eta>0$ depending only on $A,\delta$ such that if $u\ge4$, $u/n\le\eta$ and $\theta(u;n^3)\le1/4$, then
$$
             \sup_{B\text{ with sides in }[n,An]}
                     \theta(Ku;B)\le\delta .                      \tag{P9.6}
$$
Indeed take $s\ge1$ an integer with $4^s\ge A$, $C=2^{70}$ and choose $K$ so $(2C)^{3s}2^{-K}\le\delta$. Take $\eta=2^{-K}/K$. The first small band argument above works since $\eta<0.001$, giving excess at most $2^{-K}$ at time $Ku$. To grow a single side from $[n,1.01n]$ first extend to $[n,4n]$ as before. For each following extension from $[n,4^j n]$ to $[n,4^{j+1} n]$ take $y_0=3\cdot4^j n/4$, $d=4^j n/8$ rounded down, $J=\lceil(4^{j+1} n-y_0)/d\rceil$. Then $y_0+2d\le4^j n$, $J\le1000$ and $y_0+Jd\le 6y_0$. Each step sends the current upper bound $b\ge2^{-K}$ to $2Cb$ or better by (P9.5), since $Ku/y_0\le2^{-K}$. Extend one axis at a time, taking $3s$ steps altogether. This proves (P9.6) at constant $K$ for arbitrarily small initial aspect, including further reductions of $\eta$.

## All larger volumes

Use strong induction on integer volume $V$. For $V>2(2n)^3$ choose a longest side $h$ and take $y_0=\lceil h/2\rceil$, $d=\lfloor h/10\rfloor$, $J=\lceil(h-y_0)/d\rceil$. The first three replacements of $h$ have $h/2\le y\le3h/4$, so the aspect condition persists and $V'=Vy/h$ is a smaller eligible volume. Moreover
$$
  \frac{t(V)}{t(V')}\ge\frac{(4/3)^{1/6}}{1+1/v}>1+1/25,
  \qquad \frac{t(V)}{y_0}\le \frac{v+1}{n}\le 2^{-2987}.
$$
The latter uses $V\le h^3$, $h\ge2n$. Thus the three initial excesses at the target time are at most $\epsilon^{1+1/25}$. The grid requirements hold and (P9.5) gives $2^{70}(\epsilon^{1+1/25}+2^{-2987})\le\epsilon$, completing the induction. None of the box changes varies the bare coupling.

## Scope and failure cases

Along a matching sequence satisfying (P9.1) with possibly varying $n,u$ and actual $L/n\to\infty$, the neutral excess tends to zero. Hence [dyadic8](dyadic8.md) gives agreement with the Perron reading under its fixed reflected returns. Under the additional full thermal tail, matching and signature hypotheses of [twisted8](twisted8.md) there is only one phase, since the only surviving neutral index is the Perron index. These latter hypotheses have not been derived here. At fixed physical seed size the direct bound $-\log\epsilon/(a t(L^3))$ on the second neutral physical energy may tend to zero. Neither physical vacuum uniqueness within a phase nor a nontrivial matched construction follows from the propagation estimate.

As an algebraic degeneracy check, an eight-dimensional regular center representation with all energies zero has $M=8$, $M_0=1$ at every time. It lacks a simple finite Perron eigenvalue but illustrates why inferring decay of the charged thermal weight would be wrong. A second neutral zero level violates the seed. The massless scalar of [gaussian8](gaussian8.md), with trivial center and spatial zero mode deleted, already has one excitation with weight $\exp(-2u\operatorname{arsinh}\sin(\pi/n))\ge e^{-2\pi u/n}$, too large for (P9.1). The [finite checks](plateau9.py) test the constants, rounding, and sensitivity to a maximal slope. The next obligation is a dynamical estimate for one neutral seed, or an independent route. The [simultaneous estimate](joint9.md) obtains a uniform neutral gap for sufficiently small seed aspect. No such seed on the desired trajectory has been exhibited.
