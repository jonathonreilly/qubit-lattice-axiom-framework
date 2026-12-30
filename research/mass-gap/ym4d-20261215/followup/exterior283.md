# EX283. Short ordinary heat and the squared mass lost by clipping a block

30 December 2026 UTC. Working computation with the [PA283](pair283.md) coordinate comparison and [RT280 §2](threshold280.md) free spatial modes. [Finite controls](exterior283.py). Compare [SH170i §4](heat170i.md) for much longer periods and different limit orders. The same leading heat term for periods at least four already follows in the overlapping range from [SQ160i §5, proof of (7)](pressure160i.md), which includes much longer periods and uses spatial corners. Here a short calculation with a single remaining temporal holonomy per open spatial cell also treats period two. The main point is the comparison with the clipped operator in §§3–4.

## 1. Close time inside the cell

Take the ordinary model, $u,v,B,s,V,W,b,D_b$ and $G_j$ of PA283. Then
$$
                  G_{2b}=2VD_b+o(W).                                  \tag{1}
$$
In particular if $b\to\infty$, $(2b)^3G_{2b}/V\to\pi^2/15$. These periods are ultraviolet on logarithmic running. The spatial side may be arbitrarily large.

Write $I_t=\operatorname{Tr} T^t$ for $t=2b$ or $B$. Use the same decomposition of space into boxes of side lengths in $[B,2B]$ for both times, but retain the time circle inside each box. At $t=2$ keep both distinct oriented time steps as prescribed by the transfer. In one box fix the coordinate tree of PA283 in every spatial row, joining its roots by all but the closing time edge. Haar on all remaining links is product in the reference. Write $Q$ for the closing time link at the spatial root. At each spatial vertex $x$ use $h_x Q$ for the closing time link, $h_0=1$. This is a product Haar change. Use exponential coordinates on all free variables except $Q$.

All small-field bounds in PA283 (3) hold uniformly in $Q$ with the following interpretation. For nonclosing links the same strips apply. To express $h_x$ telescope the two spatial tree paths to $x$ against the closing time edges. There is one plaquette for each spatial path edge. The root factor $Q$ cancels by right multiplication. These extra strips have length $O(B)$ and any one face is used at most $O(B^3)$ times. The same estimates in the linear problem use the twisted curl $d_Q$, with last time difference between the final spatial list and $\operatorname{Ad}_Q$ of the first, plus the gradient of the last temporal list. Indeed the seam plaquette of a positive spatial edge $e=(x,y)$ in these coordinates is
$$
        U_e(t-1)h_y Q U_e(0)^{-1}Q^{-1} h_x^{-1}.
$$
The spatial tree edges at both ends are identity, so the linear telescoping there just sums the differences of the temporal potential. Thus $\|A\|_2\le CB^2\|d_Q A\|_2$ and the maximum estimates hold with the same powers. Conjugation preserves norms. The quadratic error estimate in PA283 is uniform as well.

Let $\mathcal G_t(Q)$ denote the free Gaussian integral in this box with precision $\beta d_Q^*d_Q$, using Haar density at zero on the free chart coordinates and no volume factor for $Q$. There are $O(tB^3)$ coordinates. The good region $\beta\sum h_p\le B^4\log^2\beta$ from PA283 gives the same relative error $O(\delta)$ for $\delta=B^{9/2}\log\beta/\sqrt\beta$. The whole bad integral per box is at most $e^{-B^4\log^2\beta}$ against a Gaussian integral at least $e^{-CtB^3\log\beta}$. This uses only $t\le B$ and the uniform small coordinate cube. For a lower bound use the real quadratic region in PA283 §2. Drop spatial crossing faces for the upper. For the lower keep each crossing link of the gauge-fixed model in the identity cap of radius $\beta^{-1/2}$ and restrict each $Q$ to distance $\beta^{-K}$ of identity for a fixed large $K$. All crossing plaquette costs are bounded in sum by $Ct B^2$ per box plus a constant times $\beta$ times the squares of the bordering chart coordinates, since the number of affected edges per box is $O(t B^2)$ including the closing time slice. This positive quadratic has rank $O(tB^2)$, and costs $O(t B^2\log\beta)$ by the inverse estimate above. The real-region restriction still costs at most a fixed factor as $E[\beta\|d_Q A\|_2^2]\le CtB^3$. The single $Q$ cap per box costs $O_K(\log\beta)$. The perturbation from $\beta$ to $\beta_\pm$ costs $O(tB^3\delta)$ in either Gaussian normalization.

## 2. The twisted determinant

At each step integrate the temporal gradients, with the potential zero at the root. Orthogonal projection of the tree-fixed spatial coordinates onto transverse edges is an isomorphism as in RT280. This map commutes with color rotations. All chart constants, the gradient determinant and the spatial change of variables contribute a factor $C_{\mathrm{cell}}^t$, identical per step for both periods and independent of $Q$. The remaining transverse modes are the spatial ones from RT280, counting multiplicity per color. With spatial eigenvalue $\lambda=2\cosh w-2>0$ and color eigenvalue $e^{i\theta}$ of $\operatorname{Ad}_Q$, the time determinant is
$$
 \prod_{j=0}^{t-1}\left(2\cosh w-2\cos\frac{2\pi j+\theta}{t}\right)
      =e^{tw}|1-e^{-tw+i\theta}|^2 .
$$
Diagonalize by the $t$ roots of $e^{i\theta}$ and multiply the factors by the roots-of-unity identity. This includes $t=2$, with the kinetic difference counted twice. Complexifying the real precision leaves its determinant unchanged. All three color eigenvalues are counted, and the Gaussian integral takes the inverse square root. Consequently $\mathcal G_t(Q)\le\mathcal G_t(1)$, and on the cap the logarithmic difference is at most $CB^3\beta^{-K} B=o(1)$ per cell for large $K$, since $1-e^{-tw}\ge c/B$. Combining the bounds and absorbing the cap charge gives
$$
 \log I_t = \sum_{\rm cells}\log\mathcal G_t(1)
                   +O\left(Vt\left[\delta+\frac{\log\beta}B\right]\right).
$$
Subtract $2b/B$ times the calculation at $B$ from that at $2b$. The per-step constants and the terms linear in $tw$ cancel. On the left this gives $G_{2b}-(2b/B)G_B$, with $G_B\le CV\log\beta$. On the right the residual at $B$ costs $O(V b/B)$ since $Bw\ge c$. The errors are $o(W)$ by $b^4\log\beta/B=o(1)$ and $b^4\delta=o(1)$. The remaining sum of $-\log(1-e^{-2bw})$ with three colors is $2VD_b+o(W)$ by PA283 §3. This proves (1).

## 3. Removing rare large entries has a different cost on slow states

Let $p=g_B/\sqrt{Z_B}$ be an amplitude in PA283 notation. Then $G_B=o(W)$, by PA283 (1) on the circle at $M=B$ with $b'=\lfloor\beta^{u'}\rfloor$, $u<u'<v$. The bound follows from (1) of PA283 alone. Put
$$
 F=\left\{(x,y):\left|\log\frac{R^b(x,y)}{p(x)p(y)}-VD_b\right|>\eta W\right\},
 \qquad L(x,y)=R^b(x,y)1_{F^c}.
$$
At fixed $\eta>0$ let $a=\lfloor(H-b)/2\rfloor$, $j=H-a-b$, $q=B/2$. Then for some $c_\eta>0$
$$
 \|R^{q+a}(R^b-L)R^{q+j}\|\le e^{-c_\eta W}.                            \tag{2}
$$
Indeed failure along a sequence for every exponent supplies nonnegative unit ends with the marked matrix element $e^{-o(W)}$ or larger, by taking absolute values. Absorb $R^q$ into each end. The unmarked return $z$ is at least this large. Normalizing both absorbed ends can only increase $z$, leaving the path law unchanged. Thus PA283 (1) applies in the inner length-$H$ interval. In (5) of PA283 use the **unnormalized** absorbed ends and the original $z$, so the identity still holds. Each of the first two ratios on the right has reciprocal expectation at most $1/z$. Each ratio itself is at most $\sqrt{Z_B}$ pointwise, by Cauchy against the original unit ends at a distance at least $q$, as $2q=B$. Hence the discarded event has conditional probability $e^{-\Omega_\eta(W)}$, a contradiction.

For example, on the entire band with $-B\log\lambda=o(W)$ uniformly, inversion of the two smoothing powers gives exponentially small error in the compressed form. This includes normalized survivors in that band after every wait. But
$$
  VD_b-\eta W-o(W)\le\log\|L\|_2^2\le VD_b+\eta W .                       \tag{3}
$$
Here $\|\cdot\|_2$ is Hilbert–Schmidt. On its support bound one factor of $L$ by $p(x)p(y)\exp(VD_b\pm\eta W)$ on the two sides. The remaining integral $\langle p,Lp\rangle$ is at most one. It is at least $Z_B^{-1}(1-e^{-c_\eta W})$ since $g_B\ge\Omega$ pointwise for the positive unit Perron vector and (2) tests that vector. Thus in the limit of small tolerance, clipping retains half the leading **log** squared mass. For fixed sufficiently small tolerance the retained fraction vanishes exponentially by (1). The discarded tail can therefore dominate a short Hilbert–Schmidt estimate while contributing exponentially little on the physical band.

## 4. Repeated clipping without smoothing the final ends

Take $A=R^b$, $E=A-L$ and $m_0=\lceil(q+\max(a,j))/b\rceil$. Then
$$
 \|A^k-L^k\|\le k e^{-c_\eta W/2}\qquad(k\ge 2m_0+1).                    \tag{4}
$$
Indeed $0\le L,E\le A$ entrywise and all three kernels are symmetric, with $A$ a positive semidefinite contraction. Entrywise domination by a nonnegative kernel bounds the operator norm by testing absolute functions. Hence
$$
 \|E A^{m_0}\|^2=\|A^{m_0} E^2 A^{m_0}\|
 \le\|A^{m_0} E A^{m_0+1}\|\le e^{-c_\eta W}
$$
by (2) with extra powers on both sides. The same holds with the order reversed. Each telescoping term is dominated entrywise by $A^i E A^{k-1-i}$ and one adjacent length is at least $m_0$. This proves (4).

At $k=2m_0+1$ the power is odd. In decreasing order the positive eigenvalues of $L$ padded by zeros differ from the ordinary eigenvalues of $A$ by at most $e^{-c'_\eta Wb/B}$. Every negative eigenvalue has absolute value bounded by the same error. Indeed min–max applied to the powers bounds their ordered differences by (4), and taking the positive $k$th root costs at most the $1/k$ power of that error. The bottom is bounded by comparison to $A^k\ge0$. Here $\log k=o(W)$ and $Wb/B\to\infty$. The odd power distinguishes positive and negative levels.

For $bk\ge 2(B+H)+b$ we also have
$$
 0\le Z_{bk}-\operatorname{Tr}L^k
       \le k e^{-c_\eta W} Z_B .
$$
Each telescoping trace is at most $\operatorname{Tr}(E R^{b(k-1)})$ by nonnegative kernels. Cut $q+a$ and $q+j$ steps from the return and apply (2) against the positive remaining power of length at least $B$. Thus for $b\mid M$, $M\gg B$, $\log M=o(W)$ the clipped trace has vanishing absolute error, even though (1) and (3) give exponentially small retained fraction at two blocks. Equation (4) also yields $|\|L\|^k-1|\le k e^{-c_\eta W/2}$, so normalizing by the clipped top changes the relative trace by $o(1)$ on this range.

**Decision.** Estimate the physical traces of the clipped kernel on its retained entries, keeping the entire power before bounding the trace. The time scale of (1) shrinks in physical units. Appending a single independent collapsing bit adds at most $\log 2$ to each log heat and leaves the leading term unchanged, while defeating the ordinary physical heat test. No physical gap, uniqueness or matched construction is proved.


## 5. Unequal blocks and the price of independent proposals

Use any ordered list of $n$ lengths $1\le b_i\le b_*\le\beta^u$, summing to $M\gg B$, with $\log M=o(W_*)$, $W_*=V/b_*^3$. Use the same amplitude $p$ but clip each length at its own tolerance $\eta V/b_i^3$, calling the result $L_i$. No divisibility by $b_i$ is necessary. Then, for some $c>0$,
$$
  \left\|R^M-\prod_i L_i\right\|
   +\left|Z_M-\operatorname{Tr}\prod_i L_i\right|
      \le e^{-cW_*}.                                                   \tag{5}
$$
Indeed in the telescoping product each term is dominated entrywise by $R^a (R^{b_i}-L_i)R^d$, $a+d=M-b_i$. At least one of $a,d$ exceeds $B+H$. Apply the squared norm argument of §4 with this many uncut time steps on that side, using $E_i^2\le E_i R^{b_i}$ entrywise where $E_i=R^{b_i}-L_i$. For the trace, integrate the cyclic nonnegative kernels and make exactly the cut in §4 at that one omitted block. The remaining factor is bounded in trace norm by $Z_B=\exp(o(W_*))$. Uniformity follows from (2) for all admissible sequences of lengths, and $\log n=o(W_*)$. There is no separate top normalization for a noncommuting list in (5).

For one length $b$ abbreviate $D=VD_b$, $\mu(dx)=p(x)^2dx$, and $S_x=\{y:(x,y)\notin F\}$. Equations (2)–(3) give
$$
 e^{-D-\eta W-o(W)}\le\int\mu(S_x)\,\mu(dx)\le e^{-D+\eta W}
$$
by bounding the ratio in $\langle p,Lp\rangle$ on its support. More sharply, for $X$ from any ordinary circle of length $M\gg B$, outside probability $e^{-c_\eta W}$,
$$
                   e^{-D-2\eta W}\le\mu(S_X)\le e^{-D+2\eta W}.            \tag{6}
$$
The upper follows by Markov since the actual marginal is at most $Z_B\mu$ by diagonal monotonicity. For the lower, the true pair misses its retained set with probability at most $e^{-c_\eta W} Z_B/Z_M$ by the single cut in §4. On that set its density relative to $\mu^2$ is at most $Z_B e^{D+\eta W}$ since $R^{M-b}(x,y)\le Z_B p(x)p(y)$ by spectral Cauchy. Integrate over $x$ violating the lower. Thus $D$ is the leading logarithmic proposal cost even to hit the retained set under this particular independent marginal as $\eta$ decreases.

There is a sampler obstruction **independent of the choice of proposal law** for reproducing the true pair. Start with $X$ at the actual circle marginal $\nu$. Generate $k$ candidates, each independent of $X$, with arbitrary dependence among candidates and individual laws averaging to $Q$. Output one of them, using any full-data rule. At fixed $\epsilon>0$, if $\log k\le D-\epsilon W$ then the total variation distance of the resulting pair from the true joint law $P$ is at least $1-e^{-c_\epsilon W}$. In fact the output law is dominated by $k\nu\otimes Q$. Under $P$, outside probability $e^{-c_\epsilon W}$, its information density relative to $\nu^2$ is above $D-\epsilon W/3$ by PA283 (1), and the density of the absolutely continuous part of $Q$ relative to $\nu$ at $Y$ is at most $e^{\epsilon W/3}$ by Markov. Remove also a supporting null set for the singular part. On the remaining event the output mass is at most $e^{-\epsilon W/3}$ times the true mass. The same proof charges a further factor $e^\kappa$ in the list budget if the joint laws of individual candidates with $X$ are only dominated by $e^\kappa$ times their respective product laws.

Conversely let $\log k\ge D+\epsilon W$. With independent proposals from $\nu$, exact information density $J_b$, and fresh uniforms accept the first success with individual probability
$\min(1,\exp(J_b-D-\epsilon W/2))$.
Use any candidate on total failure. The resulting pair is within $e^{-c_\epsilon W}$ in total variation. Indeed conditional on $X$ the accepted law is the desired density clipped against $e^{D+\epsilon W/2}\nu$ then renormalized. Its mean removed mass is at most the upper tail from PA283 (1). Outside exponentially small marginal probability the retained mass is at least half. There the probability of no success is at most $\exp(-e^{\epsilon W/2}/2)$. This argument prices independent candidates, not the cost of evaluating the true conditional. Reuse of the same proposal cannot supply the upper bound.

The scale in (6) is ultraviolet. The same hidden bit from §4 changes true cycle weights and preserves the leading ultraviolet information. The unresolved step is to control the **integrated product** in (5) at physical time, for example through the fixed-label tail of [AS283 (9)](assign283.md), without treating successive acceptances as independent tests of a gap.
