# OR263. Summing eleven shifted Wilson partitions before taking the derivative

29 December 2026 UTC. Working argument on [HS263 §§1–3,5](drift263.md), [JP262 §2](parity262.md) and [DP256 (1)](drift256.md). [Exact rational certificate and controls](orbit263.py). Same-family work. No empirical input or independent review.

## 1. A single ordinary test

Use the isotropic pure four-dimensional Wilson SU(2) model of HS263 with probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face, integrated time links and both spatial half actions. Hold $0<\beta<\infty$ fixed throughout the comparison. Let $R=T/\|T\|$ on each periodic spatial box, $Z(t)=\operatorname{Tr}R^t=1+u(t)$. For all sufficiently large even $M$, a test on the ordinary cube of side $2M$ gives the following implication with absolute $c>0$ independent of $\beta$.
$$
  \boxed{u(M)\le1/9\quad\Longrightarrow\quad
  \|R_l^h v\|\le e^{-ch/M}\|v\|\quad(l\ge2M,\ h\ge0,\ v\perp\Omega_l).}       \tag{1}
$$
Here $l,h$ are integers and $\Omega_l$ is the Perron vector on the side $l$ cube. The ordinary purity $Z(2M)/Z(M)^2\ge41/50$ suffices. Indeed purity is at most both $p=1/Z(M)$ and $p^2+(1-p)^2$, so $p\ge9/10$. The shifted partitions below need no separate measurement. The ordinary heat bound at a fixed positive physical period on the interacting tuning remains open.

## 2. Why sum the amplitudes

Use HS263 (2)–(3). On a rectangular cover with sides $n_i$ divisible by four, $I$ is the ordinary raw partition. For nonempty subsets $D$ of the four axes, $J_D$ adjoins one period with entries $n_j/2$ on $D$ and zero elsewhere. Put
$$
 L_D=\log(J_D/\sqrt I),\quad X_i=L_{\{i\}},\quad Y_D=e^{L_D},
 \quad S=\sum_{|D|\ge2}(Y_D-1).
$$
There are eleven terms. With $\epsilon=10^{-7}$, $g=7/25$, $f=23/100$, track
$$
 \Phi=\sum_i X_i+\epsilon S+\tfrac g2(S-f)_+^2,\qquad b=g(S-f)_+.            \tag{2}
$$
The positive linear term charges any loss on any of the eleven quotients. The quadratic term increases the coefficient when the joint zero label is large.

Read $i$ as time, with excited weights $x=r^{n_i/2}$ from the ordinary eigenratios, counted with multiplicities. Use the **joint** parities of the three spatial half translations. In this note $e$ is the excited mass at label $000$, $o$ the mass at the other seven labels. Write
$$
 u=e+o,\quad Z=1+u,\quad V=1+\sum x^2,\quad
 A=E+O=\sum x\log(1/x),\qquad B=\sum x^2\log(1/x)
$$
where $E,O$ split $A$ on the same labels. Ignore zeros. By the common cover, $X_i=\log Z-\frac12\log V$. For $D\ni i$, $Y_D=(1+\sum\sigma_D x)/\sqrt V$, with $\sigma_D$ the character of the spatial half shifts on $D\setminus\{i\}$. These expressions cancel precisely the ordinary Perron powers in this reading. Summing the seven nonidentity characters gives $7$ on the zero label and $-1$ everywhere else. Thus
$$
 U_i:=\sum_{D\ni i,\ |D|\ge2}Y_D=\frac{7+7e-o}{\sqrt V},
 \qquad \dot U_i=\frac{-7E+O}{\sqrt V}+U_i B/V.                             \tag{3}
$$
Here and below a dot differentiates in log length along one change $n_i=n$ to $n+4$. As in HS263, interpolate in this axis only, by real powers of fixed transfers. For $i\notin D$ the spatial quotient carries the positive semidefinite Wilson transfer, so the entropy inequality gives
$$
 \dot X_i=-A/Z+B/V,\quad
 \dot L_D\le L_D+\tfrac12\log V+B/V\quad(i\notin D).                       \tag{4}
$$
The active derivatives use a single list throughout each step, including the signed numerator in (3). For the spectator inequality, a positive trace $Q$ has $(\log Q)^{\cdot}=\log Q-H_Q$, where $H_Q$ is the entropy of its normalized powers. Use $H_{J_D}\ge0$ and $H_I=\log V+2B/V$. No spatial lattice is differentiated. The endpoint expressions are the same raw integrals in all permitted readings.

## 3. How the joint labels behave if descent fails

On a cube write $X=X_i$. If $u\le1/9$ then $X\le\log(10/9)$ and $S\le11/9$, giving $\Phi/4<.1399$. Maintain $\Phi/4\le .14$. Since $S\ge-11$, this gives $X\le.140001$. First $X\ge\frac12\log(1+u)$ by $V\le Z$, then $X\ge u-u^2$ by $V\le1+u^2$. These give $u<.175$ with fixed slack. Stop when $u\le1/31$.

Increase each side by four once. Put $h_0=\log(1+4/n)$ on the initial cube. Each active $u$ decreases on its own step, $\dot X_i\le0$, and the spectator $X_j$ can increase by only $O(h_0)$ by (4), using $B\le u^2\log(1/u)$ at these masses. Successively applying the same two lower bounds on $X_j$ at the integer endpoints keeps each active $u<.175$ for large $n$. Each spectator $Y_D$ starts at most $1.175$ by any reading in $D$, and its total positive variation is $O(h_0)$ by (4). The active $Y_D$ have positive numerator even during interpolation. All estimates are uniform in the coupling.

Suppose along a sequence $n\to\infty$ the change over four steps satisfies $\Delta\Phi\ge-.001h_0$. In any step put $\lambda=b+\epsilon$. We have $\lambda\le.476$ since every $Y_D\le1.175+O(h_0)$. If $o\ge.06$, (3) and the four spectator bounds give
$$
 S\le7u-8o+4(.175)+O(h_0),\qquad \lambda\le.342
$$
for sufficiently large $n$. Each nonzero label has a reflected partner for every level, because an odd momentum index cannot be self-inverse on a side divisible by four. Thus $B\le eE+(o/2)O$. By (3)–(4),
$$
 \dot X_i+\lambda\dot U_i
 \le-\left[1/Z+7\lambda/\sqrt V-(1+8.225\lambda)e\right]E
     -\left[1/Z-\lambda-(1+8.225\lambda)o/2\right]O
 \le-.1 A.                                                              \tag{5}
$$
For the first coefficient use $\sqrt V\le1.175$, $e\le.175$. For the second use $o/2\le.03$ or $\lambda\le.342$ and $o/2\le.0875$.

All positive spectator contributions to $\dot\Phi$ integrate to $O(h_0)$. Consequently $\int A=O(h_0)$ and the weighted negative spectator variations also total $O(h_0)$. Since $\lambda\ge\epsilon$, the changes of all $Y_D$ with $|D|\ge2$ are $O(h_0/\epsilon)$, including inside every step. Indeed each active $|\dot Y_D|\le A/\sqrt V+Y_D B/V\le 2A$ by the character formula. All $X_j$ change by $O(h_0)$. In particular the active $u\ge X_i>.020$ as the starting cube has $u>1/31$ and $X\ge u-u^2$.

At every point the eight active character means are $Y_D e^{-X_i}$ for $D\ni i$. Fourier inversion gives each thermal parity probability within $O(h_0/\epsilon)$ of its initial cube value. The cube law is permutation invariant. Write $x_j$ for the total excited mass of labels with $j$ ones, $j=1,2,3$. Within each group the masses of the individual labels differ by $O(h_0/\epsilon)$, after multiplying by the current $Z$. Reflection multiplicities of $2^j$ hold on the actual mixed box by JP262. Each level in that group thus has $x\le x_j/(\binom3j 2^j)+O(h_0/\epsilon)$. The three denominators are $6,12,8$, giving
$$
 x\le o/6+o(1)\quad\text{on every nonzero label},\qquad
 V-1\le v+o(1),\quad v=e^2+o^2/6.                                      \tag{6}
$$
The little-oh terms here and below tend uniformly to zero along the supposed failures, with $\epsilon$ fixed. No permutation of unequal sides is used.

Every spectator $Y_D$ can now be replaced up to $o(1)$ by an active one of the same cardinality, by comparison with the initial cube. Averaging within the three groups gives $Y_D=(1+y_D)/\sqrt V+o(1)$ where

| $\lvert D\rvert$ | count | $y_D$ |
|---|---:|---|
| 2 | 6 | $e+x_1/3-x_2/3-x_3$ |
| 3 | 4 | $e-x_1/3-x_2/3+x_3$ |
| 4 | 1 | $e-x_1+x_2-x_3$ |

Indeed one flipped coordinate has mean sign $1-2j/3$ at weight $j$, two give this times $(-1)^j$ and three give $(-1)^j$. In particular
$$
 S+11=\frac{11+11e-x_1/3-7x_2/3-3x_3}{\sqrt V}+o(1).
$$
Using $(1+z)^{-1/2}\ge1-z/2$ we obtain, up to $o(1)$ at each endpoint,
$$
 s_-=(11e-3o-11v(1+u)/2-f)_+\le b/g\le s_+=(11e-o/3-f)_+ .                \tag{7}
$$
Also $\Phi/4\le.14+o(1)$ throughout. Thus
$$
 u-u^2/2+u^3/3-u^4/4-v/2+g s_-^2/8\le .1401                             \tag{8}
$$
for all sufficiently large $n$, by the lower Taylor bound on $\log(1+u)$, (6) and $S\ge-11$.

## 4. Charge only the four spectators

The three spectator $X_j$ contribute at most $3\log Z+3B/V+o(1)$ to $\dot\Phi$. For the four spectator amplitudes put
$$
 K=\sum_{i\notin D,\ |D|\ge2}Y_D\big(L_D+\tfrac12\log V\big).
$$
As $|y_D|\le u$, Taylor's formula gives $(1+y_D)\log(1+y_D)\le y_D+y_D^2/(2\cdot .825)$. The four linear terms divided by $\sqrt V$ sum to $S+11-U_i-4/\sqrt V+o(1)$. This retains the common cover normalization even for a negative sum. Therefore
$$
 \begin{split}
 K&\le S+11-\frac{11+7e-o}{\sqrt V}+2.45u^2+o(1)\\
  &\le C+o(1),\qquad
 C=b/g+f-7e+o+\tfrac{11}2v(1+u)+2.45u^2 .                             \tag{9}
 \end{split}
$$
Here $S\le f+b/g$. In the first line $4/(2\cdot .825)<2.45$.

Combining (3)–(4) and (9) gives
$$
 \dot\Phi\le 3\log Z+\lambda C+
 [4+\lambda(S+11)]B/V-(E+O)/Z-\lambda(7E-O)/\sqrt V+o(1).
$$
In the coefficient of $B$ use $S+11\le11(1+u)+o(1)$. Define
$$
 H=4+11b(1+u),\qquad
 a_0=1/Z+\frac{7b}{1+v/2}-He,\qquad a_1=1/Z-b-Ho/6.
$$
By (6), $B\le eE+(o/6+o(1))O$. Thus the two entropy terms have negative coefficients with magnitudes at least $a_j-4\epsilon-o(1)$, using $\sqrt V\le1+v/2+o(1)$. Also $\lambda C\le bC+4\epsilon$ since $C\le4$. The margins $a_j>1/2$ on (7)–(8) are certified below. Hence we can insert $E\ge e\log(1/e)$ and $O\ge o\log(6/o)-o(1)$. The second estimate is uniform up to $o=0$ since $o\log(1+6\delta/o)\le6\delta$ when the upper in (6) is $o/6+\delta$. These replacements avoid assuming a uniform upper on $A$ for pointwise derivatives. We have
$$
 \begin{split}
 \dot\Phi &\le D_*+12\epsilon+o(1),\\
 D_* &=3(u-u^2/2+u^3/3)+b C-a_0 e\log(1/e)-a_1 o\log(6/o).
                                                                            \tag{10}
 \end{split}
$$
Both displayed entropy costs are below one here and take value zero at zero. In (7) an endpoint error $o(1)$ changes this scalar bound by $o(1)$ by continuity.

**Exact bound.** [orbit263.py](orbit263.py) checks $D_*<-.0012$ on $.020\le e+o\le.175$ under (7)–(8). Cover the strip with closed cells of mesh $1/4000$ in the nonnegative quadrant. Use the lower corner for $u$ in the increasing fourth-order polynomial of (8), the upper corner for $v$, and the smallest cell lower on $s_-$, shrinking the strip only by (8). For all upper bounds on $u$ cap its upper corner by $.175$. Take the smallest possible lower in (7) using the lower $e$ and upper $o,v,u$, and the largest upper using upper $e$ and lower $o$. For $b$ at either end of this enlarged interval, take upper endpoints in the subtractions defining $a_j$, upper $u,v$ in the denominators, upper $o,v,u$ and lower $e$ for $C$. This gives the asserted margins and an upper on (10). The interval endpoints suffice because the coefficients $a_j$ are affine in $b$ and the only quadratic term in $D_*$ is $b^2/g$ with positive sign. The costs $x\log(k/x)$ increase throughout this range. Bound them below at the lower corner by reducing $k/x$ by factors of two and using the first six positive terms of the series for $2\operatorname{arctanh}((y-1)/(y+1))$ at the remaining $1\le y<2$ and at two. The certificate keeps 163926 cells and gives $-1220/10^6$ rounded upward. All arithmetic is rational.

Integrating (10) over the four steps now contradicts $\Delta\Phi\ge-.001h_0$ for sufficiently large $n$, since $4(-.0012+12\epsilon)<-.001$. All margins are independent of coupling. This proves the descent and preserves the cube bound.

## 5. Limits and discrimination

Because $\Phi\ge-11\epsilon$ on cubes, summing the logarithmic increments gives a side $n_*\le C_0M$ with $u(n_*/2)\le1/31$ for an absolute $C_0$. Apply DP256 (1) there. For intermediate integer sides use [CR141 (5)](critic141.md) on each enlargement from $n$ to at most $n+4$ at time and comparison time $n/2$. The log heat grows by a factor at most $(1+8/n)^3$. Its excess therefore stays below $1/2$ for sufficiently large $M$. Taking $n/2$ roots and using $n\le C_0 M$ proves (1) also on these sides.

With $M/m\to A_0\in(0,\infty)$ this contraction applies after every earlier wait with a nonzero centered survivor. Take stationary time first, then the spatial limit at each cutoff. On a total common matched completion with constants, convergent means and translated positive-time Grams, passing the centered inequality for $h=\lfloor mT\rfloor$ at each fixed physical $T>0$ gives a simple vacuum and lower edge $c/A_0$ as in [HC262 §2](half262.md). The ordinary seed on the [UV235](outside235.md) running, interacting identification and unconditional physical conclusions remain open.

* A single extra state with $M(-\log r)\to0$ fails the seed, irrespective of its stationary visibility. A static factor of size two doubles the heat. A fixed finite list with physical energies bounded below by a common positive constant passes at sufficiently large fixed $A_0$.
* Growing multiplicities can defeat both tests despite a growing physical gap. For the local isotropic directional reset bits of [JP262 §5](parity262.md) set $M=m$, $N=(2M)^3$, $\rho^M=1/(8N)$, keeping this $\rho$ on every comparison box. On the initial cube the time species give $N$ independent bits and the spatial species give a rank-one factor. Hence $Z(M)=(1+1/(8N))^N\ge1+1/8$ and the purity tends to $e^{-1/4}<41/50$. On every cube the physical gap is $\log(8N)$. This spin comparison preserves the geometric symmetries.
* For the zero-mode-deleted massless Gaussian with even total occupation, on side $2M$ the real oscillators at squared index lengths $1,2,3,4,5$ have multiplicities $6,12,8,6,24$ for large $M$. The single-quantum factors are at least $q_j=\exp(-\pi\sqrt{j})$ by the lattice dispersion. With $Q,Q_2$ the sums of $q_j,q_j^2$ counting multiplicities, the two-quantum contribution is at least $(Q^2+Q_2)/2>23/200>1/9$, as checked by rational exponential bounds. No crossed Wilson identity is asserted for this projected theory.
* Without the shift term, a single scalar of weight $1/10$ gives positive $3\log Z+4B/V-A/Z$. With all mass on a hypothetical isolated nonzero doublet of total weight $.12$, the same expression is positive and the prescription (7) would set $b=0$. The latter tests the loss of the sixfold constraint in the scalar estimates. It is incompatible with the full cubic orbit. These are perturbations of the proof, with no claim that either list realizes a Wilson comparison.

The translation trace convention agrees with Leonardo Giusti and Harvey B. Meyer, [§II (1)–(6)](https://arxiv.org/pdf/1011.2727#page=2). Only the finite characters, ordinary transfer and period comparisons enter. No Ward identity or thermodynamic approximation is used.

**Decision.** Test one ordinary purity at $41/50$ on the interacting tuning. Equations (3) and (9) keep the whole zero label and charge only the four spectator amplitudes. The proof does not estimate this purity at positive physical duration.
