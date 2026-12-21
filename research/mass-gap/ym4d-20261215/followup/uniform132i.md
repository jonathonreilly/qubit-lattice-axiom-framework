# UP132i. Uniform power after the spatial limit and finite-torus bounds

21 December 2026 UTC. OpenAI Codex. Working proof on the ordinary pure isotropic four-dimensional Wilson SU(2) model of [CT132i](corner132i.md) and [PW132i](power132i.md). Use those proofs, with one change in the corner convention. For even $n\ge4$,
$$
 \boxed{\displaystyle
                  \sup_{\beta>0}a_\beta(n)\le C n^{-1/11}.}          \tag{1}
$$
This uses the short-period bound of [UC129i (3)](uniform129i.md) on its stated inputs. Without that input, on every periodic spatial cube of even side $N\ge4$ at every even $n\ge4$,
$$
      \boxed{\displaystyle
     0\le G_{n,N}/N^3\le C \log(1+\beta)\min(n,N)^{-1/11}.}         \tag{2}
$$
Here $G$ uses the actual full transfer on that cube divided by its own Perron value. All constants are absolute. The powers are upper bounds. There is no assertion of optimality or a physical gap.

## 1. Fixed corner links

Keep the two periodic spectator lengths fixed with product $B$. In $K_{x,y}$ keep **every** plaquette. Fix the two spectator link arrays at each of the four corners. Use weight fraction $1/4$ on the spectator pair plaquettes there, $1/2$ on every other plaquette contained in a side, and one on the rest. The four side arguments still exclude the corner arrays. Denote the resulting kernel by $K_{x,y;\omega}$, with four fixed corner arrays $\omega$. Define $P$ as in PW132i §1 with the supremum over $\omega$ **outside** the squared norm. Write $b_\beta=\log(1+\beta)$.

For the ordinary bulk $|f|\le C b_\beta$. For $\beta\le1$ this follows from the action range. Otherwise restrict every link to a ball of radius $\beta^{-1/2}$ at identity. A ball of chord radius $0<r\le1$ has Haar volume at least $c r^3$ by the sphere area element. Each plaquette then costs at most an absolute constant by the triangle inequality and the half squared chord formula. The same test on a torus, sending the transfer duration to infinity, gives $F_j\ge-C Bj b_\beta$. In particular CT132i (2) holds with $C b_\beta$ in place of $C\beta$.

PW132i (2) holds for this new $P$. At fixed pins the two-copy integral is
$$
          \langle b_{y,\mathrm{left}},T_{2y}^{x-2}
                                   b_{y,\mathrm{right}}\rangle .
$$
The end functions are obtained as there, with the two pinned arrays at their respective ends. At each folded endpoint, two quarter weights make the end half weight. The end vectors can differ. Apply Cauchy to the positive power, then normalized power monotonicity down to $z-2$. Each resulting diagonal pairing uses identical left and right pins on a rectangle of length $z$ and is bounded by the same supremum. Consequently PW132i (3) still holds with $C b_\beta$ as the initial cost, since the kernel is at most one.

For clarity check the mixed square estimate PW132i (4). Call the four pins southwest $s$, northeast $h$, southeast $l$, northwest $k$. At fixed $s,h$, the Gaussian splitting at the diagonal gives a Gram form indexed by **both** the off-diagonal pin and a two-side test. The two factors in the mixed pairing have pins $l$ and $k$. In the first quadratic term place $l$ at both off-diagonal corners, in the second place $k$ at both. The resulting adjacent kernels are positive, the second after the half-turn including the permutation of pins. Every other step of the singular-vector Cauchy estimate works for these two different kernels.

To bound each adjacent norm repeat the four-square joining of CT132i (3). At the common center all four quadrants have the same pin. Opposite outer edges of the resulting large tile have identical pin data, invariant under edge reversal. Indeed the two endpoints on each edge come from the far corner and its midpoint from one of the two other outer corners. Tiling now restores the full periodic array with **prescribed** spectator links at the grid points. Each joined corner receives four quarters. For $q$ by $q$ large tiles there are $4q^2$ such points with $2B$ fixed links each. The log of the pinned partition exceeds the ordinary log integral by at most $C Bq^2 b_\beta$. For $\beta\le1$ use bounded incidence. Otherwise integrate those links in chord balls of radius $1/\beta$ around their prescribed values. Changing one link in the integrand changes the log weight by at most $6\beta$ times its chord displacement, by the linearity of the quaternion trace in that slot. The ball prices and this oscillation give the assertion. This proves the fourth norm and hence PW132i (4) with $C b_\beta$ at the corners.

## 2. Integration at the short strip

In PW132i §2 now **condition the integrals** on the spectator arrays over the six end points of the three cuts, using product Haar as the outer integration. No plaquette deletion is needed. At either open end, the two quarter weights reconstruct a half. Denote the three pins on the right by $p$ and those on the left by $q$. The vectors are $v_{p,i}$ and $v_{q,j}$ with
$\int\|v_{p,i}\|_2^2\,dp\,di=1$ and likewise on the left. After the mixed square estimate use Cauchy on all $p,q,i,j$. The other squared factor is the integral of $\|H_{ij;p,q}\|_{4/3}^2$ on the same lists.

The first line of PW132i (5) now follows with no extra factor. The two intermediate spectator arrays at the ends of the middle cut are integrated once as parts of the short side lists of the large rectangle. For the trace norm line, keep all pins fixed first. The product of squared Hilbert–Schmidt norms integrates over the disjoint half-side lists to at most the product of the **two suprema**, regardless of the shared midpoint pins. Integrate the pins last. Thus, writing $P$ for the supremum version throughout,
$$
 \begin{aligned}
  L A(L+r)&\le \tfrac14 P(L,r)+\tfrac12 P(L,r/2)+C b_\beta,\\
  P(x,y)&\le(x-y)A(2y)+2\sum_{j=4}^y A(2j)+C b_\beta
                  \quad (x\ge y\ge4).                              \tag{3}
 \end{aligned}
$$
Here $L\ge r\ge8$, $r$ even. By PW132i §3,
$$
                   A(n)\le C b_\beta n^{-1/11}.                      \tag{4}
$$

## 3. One finite torus and the uniform spatial limit

At $n,N\ge8$ even with $N\ge n$ put $x=N/2$, $y=n/2$ and take the two spectator lengths equal to $N$. Tile the $(u,t)$ torus by four $x$ by $y$ rectangles, keeping the four vertex pins fixed. Each side list appears in two kernels. Condition on the side arguments of one checkerboard color by grouping the two kernels of that color into a product, and do the same for the other color. More precisely the two kernels **within** either product use disjoint side lists, and the whole integral is the pairing of the two products over those lists. Cauchy bounds it by the product of four Hilbert–Schmidt norms at fixed pins. Integrate the pins and subtract $nF_N\ge nBNf$ to obtain
$$
                 G_{n,N}/B\le 2P(x,y).
$$
Equations (3)–(4) give (2). For $n>N$ decrease the time power to $N$ by monotonicity. The bounded initial sizes use CT132i (2) with the improved small-ball price. The same calculation holds with arbitrary spectator lengths at least four when normalizing by $NB$.

For (1), take the spectator limit in the **combined** recurrence (3) at each fixed $n=L+r$. Only finitely many $A$ occur. The resulting recurrence in $a_\beta$ has additive cost $C b_\beta/L$. The starting values $a_\beta(k)$ are bounded uniformly over couplings at every fixed even $k\ge4$ by [UC129i (3)](uniform129i.md), using the constant test on bounded couplings. In the induction at $n$, if $b_\beta\le\sqrt n$ the cost is $O(n^{-1/2})$ and the same absolute slack as in PW132i §3 closes the step. Otherwise $\beta>e^{\sqrt n}-1$, and for large $n$ UC129i (3) gives directly
$$
            a_\beta(n)\le C(n^{-3}+n\beta^{-1/9})\le C' n^{-3}.
$$
This proves (1). The high-coupling input here uses [TP65 (4),(5),(9)](pressure65.md) and the unit-cube estimate and axial charts in UC129i §2. It involves no decay estimate at arbitrarily late time for a fixed coupling.

In particular (1) gives $\sup_\beta s_+(x)\le C x^{1/12}$ for small $x$ in [DB130](doubling130.md), and $\sup_\beta\limsup_N J_{N,n}\le C n^{-12/11}/a_0$ by [FR62](force62.md) as in PW132i. Equation (2) gives the corresponding finite-volume estimate $J_{N,n}\le C b_\beta\min(n,N)^{-1/11}/(a_0 n)$ at the indicated even sizes $N\ge8$. At $n$ of order $\log N$ the improvement in (2) at fixed coupling is still only a power of $\log N$, insufficient for [CR62 (2)](critic62.md). The dependence on $\beta$ in (2) has not been removed. The uniform estimate (1) takes spatial volume first.
