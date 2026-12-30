# SV286. A single signed Wilson cube for the unselected vacuum

30 December 2026 UTC. Same-family working argument using [CR141 §1](critic141.md), [VM263 §§2–4](median263.md), [VI263 §3](vac263extra.md), [VP263 §§3–4](vac263.md), [VG264 §§1–3](vacuum264.md) and their geometric inputs. [Finite checks](vacuum286.py). No empirical premise or independent verification.

## 1. The ordinary laws and the signed test

Use four-dimensional isotropic pure SU(2), Haar probability and cost $\beta(1-\operatorname{Tr} U_p/2)$ once per positive face. Keep the same $0<\beta<\infty$ at all sizes of a comparison. On periodic spatial side $n$, the ordinary transfer includes both spatial half actions and the temporal link integrations. Write $\lambda_n$ for its Perron root, $R$ for the operator divided by this root, $P_n=n^{-3}\log\lambda_n$ and $P_\infty$ for the ordinary bulk log pressure per site. For the six center twists $z$ in CR141 (1), denote the unnormalized partition with insertion $A$ by $W_z(A)$. Set
$$
 D(A)=\tfrac18\sum_z(-1)^{z_{01}z_{23}+z_{02}z_{13}+z_{03}z_{12}}W_z(A),
 \qquad D=D(1).
$$
A subscript on $D$ gives the time period. In any time reading let $e,b$ be the three electric and three magnetic bits respectively in CR141's order. Then
$$
 D_t=\sum_b\operatorname{Tr} P_b T_b^t,\qquad
 P_q=\tfrac18\sum_e(-1)^{q\cdot e} S_e ,
$$
with $S_e$ the flat cut flips and $T_b$ the transfer with magnetic signs, before normalization. Here $P_q$ denotes an electric projection, distinct from the pressures. All signs are on boundary seams. This signed partition has one copy of the ordinary neutral block and seven magnetic blocks with electric label equal to the magnetic label. No ordinary charged block appears.

For dyadic sides $n$ and even dyadic $\ell\le n$, take any stationary Wilson Gibbs law $\mu$ on the infinite lattice at that same coupling. Write $\Pi$ for conditional expectation on joint translation invariants. The result is
$$
 \boxed{\displaystyle
  \frac{D_{t_0}}{\lambda_n^{t_0}}\le K<2,\quad t_0=9n/32
  \quad\Longrightarrow\quad
  \operatorname{Var}_\mu(\Pi f)\le C_K(\ell/n)^2\operatorname{Var}_\mu f
  }                                                               \tag{1}
$$
for all raw square-integrable readings of an $\ell$-cube and all sufficiently large $n$. Take $1<K<2$ fixed. This replaces the ordinary full heat in the first single-cube test of VG264. A slowly decaying magnetic block can still obstruct (1).

At inverse spacing $m$ with $m=o(n)$, an eventual bound as in (1) at the actual running gives simplicity on [SH229 §3](shell229.md)'s unselected all-family buffered completion, using VG264 §2 and [MT200 (6a)](match200.md). In particular use stationary time on each ordinary spatial cylinder, then its local spatial limit at fixed cutoff, then refinement. A centered raw unit of width $O(m)$ has invariant weight $O_K((m/n)^2)$ and positive-energy return at extra physical delay $T\ge1$ bounded by $C(1+T)^{-2}$. Take the mesh limit before $T\to\infty$, then use totality in that completion. Positive-energy weight arbitrarily close to zero remains possible.

## 2. A cell which distinguishes the laws

By CR141 §1 the magnetic transfers are positive semidefinite and have norm at most $\lambda_n$. The ordinary neutral trace is at most $D_l$ at every period $l$, and at least one eighth of the ordinary trace by positivity of the untwisted summand in the electric average and all the other raw integrals. Consequently
$$
       Z_l=\operatorname{Tr}R^l\le8K\quad(l\ge t_0),\qquad
       r_{\rm N}^{t_0}\le K-1,                                    \tag{2}
$$
where $r_{\rm N}$ is the largest ordinary neutral ratio off the Perron vector. In particular $C_n=n^4(P_n-P_\infty)$ belongs to $[0,14\log(8K)]$ by [TV195 (1)](thermal195.md), using the ordinary half-period. We can extract $C_n\to C$.

First prove $\|\Pi F-\mu F\|_\infty\le C_K/J$ for gauge-invariant $|F|\le1$ in an $\ell$-cube, $J=n/\ell$. Suppose $J$ times this left side is unbounded and take a sequence tending to infinity, hence $J\to\infty$. Replace $F$ by its scalar average under signed coordinate permutations about the cell center. VG264 §§1–2 and MT200 §§2–3 imply that this leaves $\Pi F$ unchanged, including under a mixture. This avoids any comparison of medians using an ordinary torus probability exceeding one half.

Set
$$
    L=4096,\quad w=n/L,\quad a=289/1024,\quad t=an,\quad k=t/w=1156 .
$$
Form $Y$ by averaging the scalar $F$ in a $w$-cell at stride $\ell$ with VM263 §2's product weights. In each axis with $P=w/\ell$ and $Q=P/4$, use the weights of $P/2-Q+A+B$ for independent uniforms on $A\in\{0,\ldots,Q-1\}$ and $B\in\{0,\ldots,Q\}$. This gives strict margins, invariance under every signed cell permutation and maximum weight $O_L(J^{-4})$ in four dimensions. On the ordinary $n^4$ torus, for any translate $Y'$ at an integer multiple of $\ell$ in each coordinate,
$$
                E|Y-Y'|^2=O_K(J^{-2}).                            \tag{3}
$$
Indeed the proof of VM263 (2) uses only the zero of the difference at the origin and its multiplier bound two, [AV255 §2](angular255.md)'s punctured cube estimate at bounded ordinary half-period heat, and the two uniform averages with lengths comparable to $J$. The fixed $L$ changes only constants.

On the ordinary stationary $n$ cylinder take a median $c$ of $Y$. Then for $Jv\to\infty$, $\Pr_{\rm st}(|Y-c|\ge v)=o(1)$. To check the change to (2), take $Y'$ at temporal displacement $n/4$ and $H$ the square of the difference after clipping $(Y-c)/v,(Y'-c)/v$ to $[-1,1]$. The half-circle Hilbert–Schmidt estimate of VM263 §3 gives
$$
 (E_{\rm st}H)^2\le 4 Z_n v^{-2} E_{\rm ord}|Y-Y'|^2 .
$$
Both centered predictions for the clipped reading are neutral. A flat flip can be moved outside the spatial cell by a center gauge transformation, including on every intermediate row, as in [OW256 §3](oriented256.md). The empty interval has length at least $n/8$, so the covariance is bounded in absolute value by $(K-1)^{4/9}$ times the variance by (2). Hence the clipped variance vanishes. The median is zero after clipping, proving the tail claim.

By the assumed violation $J\|\Pi F-c\|_\infty\to\infty$. Choose $v$ with $Jv\to\infty$ and $\{|\Pi F-c|>4v\}$ of positive mass at each cutoff. The law $\nu$ obtained by conditioning $\mu$ there remains stationary Gibbs, since invariant events are exterior measurable by translation of local approximants. The conditional mean given invariants is the same restriction as before. VM263 (4) on $\nu$ gives $E_\nu|Y-\Pi F|^2=O_K(J^{-2})$, by summing the $O((1+j)^{-2})$ covariance after invariant removal over pairs of grid sites at maximum displacement $j$. This uses the infinite-law geometry of VG264, with no inverse of the conditioning probability.

Take $U=\{|Y-c|>s\}$, $s\in[v,2v]$. Thus $\Pr_{\rm st}(U)=o(1)$ and $\nu(U^c)=o(1)$ throughout this range. Choose one $s$ so the ordinary $n^4$ probabilities of disagreement of $1_U$ on adjacent $w$-cells are $o(1)$ for all four directions. Averaging $s$ uniformly costs at most $E|Y-Y'|/v$ per direction by (3). No continuity of $Y$ is needed.

## 3. Agreement on the short twisted rectangles

For a single adjacent disagreement $A$, take a containing time slab of width $d\le 2w$. Its marked ordinary kernel $K_A$ in Perron units has norm at most one by pointwise domination by $R^d$. On the ordinary cube, Hilbert–Schmidt squaring and reflection give
$$
        \|K_A R^{n/2-d}\|_{\rm HS}^2
          \le Z_n\Pr_{\rm ord}(A)=o(1).
$$
The product imposes both $A$ and a reflected copy in the raw positive integral. At period $t$ the same marked trace is $\operatorname{Tr} K_A R^{t-d}$. In a transfer eigenbasis, the at most $8K/\delta$ entries with $r^n\ge\delta>0$ have $|\langle i,K_A i\rangle|=o(1)\delta^{-1/2}$. On the rest the absolute sum costs at most
$$
         Z_{t_0}\delta^{(t-d-t_0)/n}\le8K\delta^{1/2048}.
$$
Send $\delta\downarrow0$ after the cutoff limit. The small increase in period over $t_0$ pays for the entire marked width. Thus $W_0(A)=o(\lambda_n^t)$ on the short rectangle.

For any twists on that rectangle use any one axis of length $l$ as time. Write $z'$ for $z$ with the incident bits on this axis deleted. We claim
$$
               W_z(A)^2\le W_0(1) W_{z'}(A).                         \tag{4}
$$
Arrange the marked cells consecutively inside width $d'\le2w<l/2$ in this reading. The electric seam may be moved to a cell face outside the mark by a flat flip on all rows between the two seam positions. This multiplies spatial links only on a wrap cut, which can be taken along a cell boundary. The marks use strictly interior links. Equivalently translate by whole cells and move every displaced twist sheet back to the wrap. To move the sheet in an $ij$ pair along $i$, negate the $j$ links at the old $j$ cut in a strip of $i$ coordinates, constant in the other two axes. Only the two bounding $ij$ sheets change sign. Both cuts lie between cells. Products of such changes handle a pair across the original wrap.

In this reading denote the **raw** marked slab kernel by $B$, with the magnetic signs retained, and the corresponding unmarked transfer by $T_b$. Use Hilbert–Schmidt Cauchy on $S_e T_b^{l/2}$ and $T_b^{l/2-d'} B$ in the trace product. Cyclicity and commutation of $S_e$ with $T_b$ give
$$
 \big|\operatorname{Tr} S_e B T_b^{l-d'}\big|^2
       \le \operatorname{Tr} T_b^l \,
             \operatorname{Tr} B B^* T_b^{l-2d'} .
$$
The first factor is at most $W_0(1)$ by twist deletion. The second imposes $A$ and its reflection without the electric seam, so it is at most $W_{z'}(A)$ by dropping one copy in a positive integral. Translating a magnetic seam never changes the denominator. This proves (4). Iterating in the four axes and using (2) gives $W_z(A)=o(\lambda_n^t)$ for every $z$.

The number $N=kL^3$ of cells is fixed. The union of adjacent disagreements is exactly the event that the cell bits are not all the same, by connectedness. If $N_U$ counts hits, let $G_h=\exp(-hN_U)$ and $B_h=\exp(-h(N-N_U))$, with $h>0$. On the complementary event $G_h+B_h=1+e^{-hN}$. Thus, **before** using any signed comparison, (4) bounds the sum of absolute errors over all raw twists and yields
$$
          D_t(G_h)+D_t(B_h)=(1+e^{-hN})D_t+o(\lambda_n^t).             \tag{5}
$$
This avoids the false inference that deleting a positive integrand decreases every signed trace.

## 4. The two penalties and their crossed spectra

For either penalty, repeat its cell weights on any rectangular torus with even cell counts in each axis, each of side at least two cells. Each one-cell-thick slab operator is self-adjoint with a strictly positive Hilbert–Schmidt kernel by time reflection and strict support margins. It need not be positive semidefinite. The spatial cut flips commute because the insertions are internal to cells. Consequently CR141 (2) applies with the corresponding slab operators and the number of cells as exponent. Even powers give a nonnegative sum of absolute eigenvalues to that power, with integer multiplicities and with one copy of the ordinary neutral block. Deleting incident twists again increases an unprojected trace, since all powers in that comparison are even. In particular the magnetic slab norms are at most the untwisted norm, by taking long even roots at fixed spectators. The simple positive untwisted top is neutral by its uniqueness.

For $G_h$ on side $n$ let $\rho$ be the untwisted one-slab norm in ordinary $\lambda_n^w$ units. Then
$$
 1\ge\rho\ge 1-hL^3\Pr_{\rm st}(U)=1-o(1)
$$
by testing the ordinary stationary vector. For $B_h$ the analogous norm $\sigma$ obeys
$$
             \log\sigma\ge-C_n/L-h L^3\nu(U^c).                       \tag{6}
$$
Indeed its ordinary infinite-time pressure is at least its bulk pressure by even-length monotonicity. The latter is at least $P_\infty-h\nu(U^c)/w^4$ by [VI263 (2)](vac263extra.md). On an ordinary period $M$ divisible by $2w$, a stationary Gibbs restriction changes relative entropy against the periodic law by $O(\beta M^3)$, counting the changed plaquettes and both normalizers. Jensen charges the expected penalty $h(M/w)^4\nu(U^c)$. Send $M$ to infinity first at fixed cutoff. Subtract $P_n$ and multiply by $wn^3$ to obtain (6). Thus $D_t(B_h)/\lambda_n^t\ge \sigma^k\ge e^{-aC-o(1)}$ at fixed $h$.

Define the excited sum $x_n$ by $D_t(G_h)/\lambda_n^t=\rho^k(1+x_n)$. Equations (2), (5), (6) imply
$$
     0\le\limsup x_n\le (1+e^{-hN})K-1-e^{-aC}.                       \tag{7}
$$
The unmarked signed trace decreases after normalization by the ordinary Perron power. This uses $t>t_0$ and the magnetic norm bounds, without an event on a signed probability space.

Write $Q_j$ for the signed $G_h$ log pressure per site with $j+1$ lengths infinite and $3-j$ lengths $n$. Its positive spectral lists give convexity and monotonicity in each reciprocal length on the even cell counts, by Hölder and monotonicity of sequence norms. Their infima give the successive limits. The limit $Q_3$ is at most $P_\infty$, by the raw upper $D(G_h)\le8W_0(1)$ on every such rectangle. The top computation gives $Q_0=P_n+(\log\rho)/(w n^3)$. Put $d_j=n^4(Q_0-Q_j)$. Thus $d_0=0$ and $C_n\le d_3-L\log\rho$.

For $p=a,2a$, shortening one finite length to $pn$ and extending it to infinity gives the VP263 secant
$$
       d_{j+1}\le\frac{d_j+\log(1+x_n^{p/a})}{1-p}.                   \tag{8}
$$
Indeed the shortened pressure is at most that on $(pn,n,n,n)$ by spectator monotonicity and permutation symmetry of the penalty and the signs. The latter exceeds $Q_0$ by at most $\log(1+x_n^{p/a})/(pn^4)$ by powering the excited list. Convexity at reciprocal length $1/n$ uses weight $p$ on the shortened endpoint.

Use $p=2a,a,a$ successively, take the cutoff limit in the upper bounds, then $h\to\infty$. By (7), $x=K-1-e^{-aC}$ lies in $[0,1)$, and
$$
 -\log(1-x)< aC\le A\log(1+x^2)+B\log(1+x),\qquad
 A=\frac{a}{(1-2a)(1-a)^2},\quad B=\frac{a(2-a)}{(1-a)^2}.             \tag{9}
$$
Strictness uses $K<2$. To check the contradiction at $a=289/1024$, put $b=A-(1+B)/2$, $p_*=(1+B+2A)/4-b/3$. The left side minus the right side of (9) is at least
$$
            x(1-B-bx+p_* x^3).
$$
Indeed before subtracting $A\log(1+x^2)$ combine the other two logs into $(1+B)(-\log(1-x^2))/2+(1-B)\operatorname{arctanh}x$. Keep the first three terms of the first series, the first of the second and the upper $x^2-x^4/2+x^6/3$ for $\log(1+x^2)$. Use $-bx^6/3\ge-bx^4/3$. Rational substitution gives $b,p_*,1-B>0$ and $27p_*(1-B)^2>4b^3$, so the cubic is positive by minimization on $x\ge0$. This also excludes $x=0$ by the strict side of (9). The claimed bounded-test estimate follows.

## 5. Singular readings, source comparison and controls

For (1) use the median argument of VG264 §3 with the bounded-test estimate just proved. In detail take an even dyadic $D_*\ge2$ so large that $C_K/D_*\le1/4$ for that estimate. If $\ell\le n/(2D_*)$, average translates of $f$ over a four-cube of side $n/(2D_*)$ at unit spacing. Call the result $Y_*$. Its support fits inside an $n/D_*$ cube, $\Pi Y_*=\Pi f$, and
$$
 E|Y_*-\Pi f|^2\le C_K(\ell/n)^2\operatorname{Var}_\mu f
$$
by VG264 (1) integrated against the squared averaging multiplier. For a real reading take a median $c_*$ of $Y_*$. Both events $Y_*\le c_*$ and $Y_*\ge c_*$ have invariant conditional probability at least $1/4$ almost surely, by the bounded estimate on the larger cube. Therefore $|\Pi f-c_*|^2\le4\Pi(|Y_*-\Pi f|^2)$, giving (1). Use contraction for larger $\ell$. First apply this to gauge-invariant readings. Averaging over the finite vertex gauges of the support preserves $\Pi f$ by exterior measurability of invariant events and Wilson gauge invariance, and decreases variance. Splitting into real and imaginary parts gives the complex assertion. This covers centered readings on events of arbitrarily small positive probability.

For the folding step compare Václav Rozhoň, [Classifying graph norms by cut-percolation, Theorem 1.2, Lemma 4.1 and proof, pp. 10–11](https://hexagonmath.org/pdf/2612.00836v1#page=10), 7 December 2026. A stable fold has an independent fixed set. Conditioning on the fixed vertices factors the two interiors, and Cauchy–Schwarz duplicates the decorations of either half. The graph seminorm implication requires a word of stable folds collapsing the edges. The Wilson geometry has plaquettes and nonconstant boundary weights. Here the two half weights stay in the slab, one reflected mark is discarded in a positive raw integral, and the signed sum is taken only after the four comparisons. No graph norm theorem is imported. Compare also the skew geometric Cauchy step in AV255 §1. The new use is the joint agreement of all interior penalty bits across twist backgrounds in (5).

* A positive two-state transfer with diagonal three and off-diagonal two commutes with the flip. Decreasing the off-diagonal to one doubles the odd eigenvalue. Thus even powers on an individual electric sector need not decrease under a pointwise penalty. Replacing (5) by such monotonicity would be invalid.
* At one period the symmetric raw twist table $W_0=8-7\epsilon$ and $W_z=\epsilon$ for $z\ne0$, $0<\epsilon<1/2$, has ordinary neutral entry one, all seven ordinary charged entries $1-\epsilon$, and every nonzero magnetic block supported only at electric zero. In these units $D=1$. It separates the heat tests algebraically. No Wilson realization or common period family is asserted. A hidden neutral static copy multiplies $D$ by two and fails the strict test.
* A vanishingly rare stationary state can retain order-one trace. In a reversible two-state chain with probabilities $1-p,p$ and nonconstant eigenvalue $r$, the trace with the rare-state indicator is $p+(1-p)r^t$. It need not vanish for $p\to0$. Thus stationary rarity alone cannot pay the signed deletion.

**Decision.** Test the signed upper (1) at a single auxiliary side $n/m\to\infty$ alongside [GA30.5](activation30.md) on the same tuning. The first uses a period proportional to the auxiliary side. GA30.5 uses logarithmic physical time, the matched bounded family and the separate reconstruction and sector requirements there. No implication between the two heat bounds is claimed. Neither upper, a nontrivial interacting total match, unselected simplicity without the test nor a physical mass gap has been established.
