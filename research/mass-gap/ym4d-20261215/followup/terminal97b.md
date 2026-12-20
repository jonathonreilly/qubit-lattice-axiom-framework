# TE97b. A shorter terminal wait for the full Wilson transfer

19 December 2026 UTC. Candidate argument, awaiting independent review. Input d055f73fe14b7c01db420f705ab38d7bf120ee89. Only the supplied ordinary four-dimensional isotropic SU(2) Wilson model enters.

Use [PE97a](period97a.md) notation, probability Haar, $h(U)=|1-U|^2/2$, $V=s^3$, $J=\log(2\beta)$. Assume the deterministic torus gauge estimate used in [CR59 §2](critic59.md), from [CHM58 (1)](chm58.md), namely for each row $X$, $Y(X)=\sum_{p\text{ spatial}} h(X_p)$ and $1\le L\le c s$ there is a gauge with
$$
 \sum_e|1-X_e|^4\le C(Y(X)+V/L^4).                              \tag{A}
$$
For sufficiently large $\beta$ and $s\ge C\beta^{7/24}$ I obtain
$$
 1-r_1\ge \exp[-C V\beta^{1/8}J^2].                            \tag{1}
$$
Here $r_1$ is the largest eigenvalue on the full orthogonal complement after normalization by the top. CR59 (1)–(3) with arbitrarily large $d$ gives a cost of order $V\beta^{1/4}$ in its exponent. Its estimate is on all pairs of pinned rows. This proof uses rows typical under **each** slow eigenstate. The result is still exponential in spatial volume. It supplies neither a positive uniform physical rate nor a matched continuum theory.

## 1. A stationary law for each eigenstate

Write $A(x,y)=\exp[-\beta(Y(x)/2+\sum_e|x_e-y_e|^2/2+Y(y)/2)]$ for the temporal-gauge transfer before gauge projection. It commutes with vertex gauges, has strictly positive kernel, and is positive semidefinite by the exponential Gram series. Its simple positive unit top $\psi$ is invariant. Thus $T=PA=AP$ with $P$ the gauge projection, $\lambda=\|T\|=\|A\|$, $R=T/\lambda$. The crude bounds $\lambda\ge e^{-CVJ}$, $\|\psi\|_\infty\le e^{CVJ}$ follow by testing on all links in caps of radius $\beta^{-1/2}$ about identity, then the eigenfunction equation.

Take a real Haar-unit eigenvector $v$ of $T$ at $r\lambda$ with $r\ge1/2$, including $\psi$. Then $Av=r\lambda v$. Put $h_0=|v|$, $c_0=\langle h_0,A h_0\rangle$, so $r\lambda\le c_0\le\lambda$. The reversible stationary Markov chain with consecutive law
$$
 q(dx,dy)=h_0(x)A(x,y)h_0(y)\,dx\,dy/c_0
$$
has marginal $\mu=h_0 Ah_0/c_0\ge r|v|^2$ by pointwise positivity. Its one-step conditional entropy relative to Haar (negative conditional divergence) minus its mean single-step action including $\beta$ is
$$
 E_\mu\log[(Ah_0)/h_0]=\log c_0+D(\mu\Vert h_0^2 dx)
 \ge\log\lambda-\log 2.                                        \tag{2}
$$
The equality follows by substituting the transition density $A(x,y)h_0(y)/(Ah_0)(x)$. Zero sets have zero marginal mass. Finiteness follows at each fixed geometry from bounded $h_0$, strictly positive $Ah_0$ and bounded $u|\log u|$ near zero.

The individual spatial and temporal chords under $q$ obey
$$
 E_\mu|1-X_p|^4+E_q|X_e-X'_e|^4\le C J^2/\beta^2.               \tag{3}
$$
Here is a proof to specify the scope of the period-power input [AB24](audit24.md). Weaken a single temporal face coupling to $\beta/2$ in $A$ or a single spatial face to $\beta/2$ in both halves. The modified positive operator $A'$ still commutes with gauges and has its top on invariants. For a period $u\ge4$, $\operatorname{Tr}(PA')^u/\operatorname{Tr}T^u$ is the Wilson partition ratio with $u$ weakened faces, one on each step. By [S19.2–3](sharpen19.md) this is at most $\exp(CuJ)$. Indeed, in an axis of length $b$ write each step as $M_j^{1/2}K_jM_{j+1}^{1/2}$ for tangential weights and positive gauge-projected crossing. Trace Hölder, then Schatten Hölder through $K_j^{1/2}$, bound the partition by the geometric mean of the $2b$ partitions repeating one crossing layer with either adjacent tangential layer. The expected mark count is preserved. After the four axes every marked orientation fills the torus, so a nonempty final mark occurs with weight at most $u/(uV)$. The empty ratio is one and every ratio costs at most $\exp(CuVJ)$ by the full-torus cap lower bound. Take $u$th roots and $u\to\infty$ at fixed geometry. Thus $\langle h_0,A'h_0\rangle/c_0\le 2e^{CJ}$, giving a moment of $\exp(\beta\,\mathrm{chord}^2/8)$ in either case. Integrating the resulting tail above a sufficiently large multiple of $J$ in scaled squared chord proves (3).

The time displacement satisfies
$$
 \|X_{j,e}-X_{0,e}\|_{L^4(q\ {\rm chain})}\le C\sqrt{jJ/\beta}. \tag{4}
$$
For a real component $f$ of a link and chain transition $M$, subtract the reverse martingale sum of $f_i-Mf_{i+1}$ from the forward sum of $f_{i+1}-Mf_i$, where $Mf_i$ denotes $(Mf)(X_i)$. The result is the increment of $(I+M)f$. Add the increment of $(I-M)f$ and divide by two. Each difference and each boundary residual has fourth norm at most $2\|f_1-f_0\|_4$ by conditional Jensen. A martingale sum of $j$ such differences has fourth norm at most $C\sqrt j$ times that bound. To see this, expand the fourth power after adding a difference of fourth norm at most one. The linear term averages to zero and the increase is at most $6a^2+4a+1$ for the previous fourth norm $a$, giving $a\le C\sqrt j$ by induction.

## 2. The Gaussian cost over a block

Put $K=\lfloor\beta^{1/6}\rfloor$, $m=\lceil\beta^{7/24}\rceil$, $N=3V$ and $b_\beta=(2\pi^2)^{-1}\beta^{-3/2}$. For a list $z_j$ of three real coordinates per link, $z_0=0$, write $d_s$ for ordinary oriented spatial curl and
$$
 Q(z)=\tfrac12\sum_{j=1}^K\|z_j-z_{j-1}\|^2
       +\tfrac12\sum_{j=1}^K w_j\|d_s z_j\|^2,\qquad
 w_j=1\ (j<K),\quad w_K=1/2 .
$$
Use Lebesgue measure on the free coordinates. Define
$$
 F=NK\log b_\beta+\log\int e^{-Q(z)}\,dz,\qquad
 F_D=N(K-1)\log b_\beta+\log\int_{z_K=0}e^{-Q(z)}\,dz_{1:K-1}.
$$
The precision is bounded above by an absolute constant and below by the time difference precision with fixed initial point. Every marginal coordinate has variance at most $K$, by the independent-increment covariance comparison. The terminal covariance has eigenvalues between $c$ and $K$. Evaluating its Gaussian density at zero gives $|F-F_D|\le CVJ$. These statements include the spatial zero and gradient modes.

Let $B_0,\ldots,B_K$ be an arbitrary deterministic list of rows in temporal gauge. Write $H(B)$ for the full action including $\beta$ and half endpoints over this list and $W(B)=\sum_{j,e}|1-B_{j,e}|^2$. Then
$$
 \log A^K(B_0,B_K)
 \ge F_D-C\{H(B)+K^2 W(B)+V\}.                                \tag{5}
$$
For the proof take the Gaussian of density proportional to $e^{-Q}$ with both endpoints zero. Integrate the interior rows as $U_{j,e}=\sigma(z_{j,e}/\sqrt\beta)B_{j,e}$ where
$$
 \sigma(u)=\frac{1-|u|^2/4+u}{1+|u|^2/4}
$$
for imaginary quaternion $u$. This chart covers the sphere except one point, with Haar density $b_\beta(1+|z|^2/(4\beta))^{-3}$ in the scaled coordinates, by differentiation. Jensen costs at most $CVK^2/\beta$ in addition to the action difference and $F_D$.

For each square compare its scaled quaternion chord $\sqrt\beta(U_p-1)$ with the deterministic chord $\sqrt\beta(B_p-1)$ plus the oriented linear sum of its $z$'s (temporal links fixed). The error has norm bounded by
$$
 C\left\{ \left(\sum_{e\in p}|1-B_e|\right)
               \left(\sum_{e\in p}|z_e|\right)
              +\beta^{-1/2}\left(\sum_{e\in p}|z_e|\right)^2\right\}.       \tag{6}
$$
Indeed the derivative of the product at zero differs from the identity-background derivative by the first coefficient, and second derivatives are bounded, including inverse factors. The same inequality holds for the quaternion exponential. With half weights on the appropriate squares, the total expected squared error is at most $C(K W(B)+VK^3/\beta)$. The square of the linear sum contributes exactly $E Q$ to expected half squared norm, and its cross term with the deterministic chord averages to zero. Since $E Q\le CVK$, Cauchy with coefficient $1/K$ bounds the remaining cross terms by $C(H(B)+V+K^2W(B)+VK^4/\beta)$. This proves (5).

In particular taking both endpoint rows in caps of radius $\beta^{-1/2}$ about the identity and all intervening $B_j=1$ gives $H(B)\le CV$, $K^2 W(B)\le CV$. Testing $A^K$ on the normalized indicator of that product cap gives
$$
                 K\log\lambda\ge F-CVJ.                          \tag{7}
$$

## 3. The cost of smoothing a slow row

Start the stationary chain of §1 at $X=X_0$. Use (A) with $L=m$ to choose a gauge of $X$ and use it for the entire path in this block. The gauge may be chosen measurably by taking the first element of a countable dense list giving the estimate with twice its constant. Conditional on the initial row the change preserves all later row Haar measures. Set
$$
 X_{j,e}=\exp(z_{j,e}/\sqrt\beta)\,X_e
$$
using principal logs off a null set. Write $\bar z=E[z\mid X]$ with the conditioning on the original initial row, and $B_j=\exp(\bar z_j/\sqrt\beta)X$ linkwise. Define $Q_X(z)$ to be $Q(z)$ with the spatial curl at each time replaced by $\sqrt\beta(X_p-1)+(d_s z_j)_p$ and with the half initial spatial action included. These are quaternion sums with imaginary linear term.

The common error estimate is
$$
 E|H(X_{0:K})-Q_X(z)|\le CVJ^2,\qquad
 E H(B)\le E Q_X(\bar z)+CVJ^2 .                               \tag{8}
$$
In fact (3), (4) and (A) give
$$
 E\sum_e|1-X_e|^4\le CVJ/\beta,\qquad
 E|z_{j,e}|^4\le C K^2 J^2
$$
also for $\bar z$. The latter uses the chord-to-angle bound, unchanged by a common spatial gauge. Apply (6) with constant background $X$. Summing the expected squared errors over the block and using Cauchy on the edge fourth moments gives
$$
 C V\{K^2 J^{3/2}/\sqrt\beta+K^3 J^2/\beta\}\le CV J^{3/2}/K
$$
for sufficiently large $\beta$. This holds also at the conditional means. The actual expected action is at most $CVKJ$ by (3). Hence the affine quadratic expectation is $O(VKJ)$ and by convexity so is its value at the conditional means. Expanding the squares and using Cauchy proves (8).

Conditional Haar entropy of the path given the initial row is bounded above by conditional coordinate entropy plus $NK\log b_\beta$, since the exponential chart density relative to that constant is $(\sin t/t)^2\le1$. Subtracting the affine action subtracts $E Q_X(\bar z)$ and the ordinary centered quadratic $E Q(z-\bar z)$ exactly. The Gibbs inequality for this centered vector bounds its entropy minus expected quadratic by the Gaussian log integral defining $F$. Using the Markov chain rule, (2), (8) and then (7),
$$
 K(\log\lambda-\log2)
 \le F-E Q_X(\bar z)+CVJ^2,\qquad
 E H(B)\le CVJ^2,\qquad K\log\lambda\le F+CVJ^2.                \tag{9}
$$
The $K\log 2$ is absorbed using the stated lower bound on $s$. All entropy changes are at fixed finite geometry. The path density is bounded for that geometry by positivity of $Ah_0$ and bounded $h_0$, and the log chart density is integrable against Haar.

By Markov and $\mu\ge r|v|^2$, with probability at least $0.99$ under $|v|^2dx$ there exists a path of action $\le CVJ^2$ from this row, of length $\le K$, ending at some row $U$ with
$$
                         Y(U)\le C VJ^2/(\beta K).               \tag{10}
$$
Choose an interior time in the last half by averaging. The constants can be taken common for all the eigenvectors. Existence at these fixed weak inequalities defines one common closed good set, by compactness, also invariant under vertex gauges. The argument retains the individual small-overlap states.

## 4. Comparing two good rows

For a row of the good set choose the path in (10), then re-gauge the whole path by a single vertex gauge chosen for $U$ via (A). Thus
$$
 \sum_e|1-U_e|^4\le C VJ^2/m^4,\qquad
 \sum_e|1-U_e|^2\le C VJ/m^2.
$$
The latter bound with a larger constant holds throughout the prefix since the squared distance to $U$ is at most $2K H(B)/\beta\le C VKJ^2/\beta\le CVJ/m^2$. Append $m$ steps tapering the principal logarithms of $U$ linearly to zero. A fixed choice is allowed at $-1$. At each intermediate fraction $t$ the plaquette chord differs from $t(U_p-1)$ by at most $C\sum_{e\in p}|1-U_e|^2$, by a second derivative estimate on the four exponentials and the chord-to-angle bound. Temporal action on the taper is at most $(C\beta/m)\sum_e|1-U_e|^2$. Thus the entire path has action at most
$$
 CVJ^2+C\beta m\{Y(U)+VJ^2/m^4\}+CV\beta J/m^3
       \le CV\beta^{1/8}J^2 .
$$
Pad with identity rows to reach length $K\lceil(m+K)/K\rceil$. Follow this with the reversed construction for the second good row. The common length $D$ is twice this padded length, and $D/K=O(\beta^{1/8})$.

In $T^D(x,y)=\int A^D(x^g,y^\omega)\,d\omega$ keep $g$ fixed at the first chosen gauge and restrict $\omega$ to product caps of radius $\beta^{-1/2}$ about the second chosen gauge. Integrate the rows joining the $K$-step blocks over independent product caps of the same radius about their chosen values. The combined log volume loss is $O(VDJ/K)$. Changing these rows costs at most twice the original action plus $CV D/K$ by the chord triangle bound and bounded plaquette incidence. In every block $W\le CVKJ/m^2+CV/\beta$ after the changes, and $K^2 W\le CVJ$ since $K^3/m^2\le C$. Apply (5) block by block and subtract the true $D\log\lambda$ using (9). This yields, uniformly on the common good set,
$$
 R^D(x,y)\ge e^{-C V\beta^{1/8}J^2}
         \ge e^{-C' V\beta^{1/8}J^2}\psi(x)\psi(y).             \tag{11}
$$
Only one integration over the terminal gauge is needed. Using independent Haar caps at every time would lose the Gaussian determinant cancellation in (9).

Choose a real unit eigenvector at $r_1\ge1/2$ orthogonal to $\psi$. For $f=v/\psi$ the Dirichlet identity gives
$$
 1-r_1^D=\tfrac12\iint (f(x)-f(y))^2\psi(x)R^D(x,y)\psi(y)\,dx\,dy .
$$
By (11) the remaining factor on restricting to good $x,y$ is at least $0.99^2-0.01^2$, since the integral of $\psi v$ on the good set is minus its complement integral. Divide by $D$ using $1-r_1^D\le D(1-r_1)$ to obtain (1), increasing the absolute constant. The case $r_1<1/2$ is immediate.

## 5. Consequences and limitations

Put $b_0=C V\beta^{1/8}J^2$ with $C$ sufficiently large. Every centered state after every surviving wait contracts in correlation by at most $\exp(-u e^{-b_0})$ at integer increment $u$. Since $G_2\le CVJ$ by the cap bound and $A(x,y)\le1$, for $t\ge2$
$$
             Z_t-1\le \exp(CVJ-(t-2)e^{-b_0}).
$$
Thus the terminal threshold $1/16$ in PE97a §6 is reached once $t\ge2+e^{b_0}(CVJ+\log16)$. For the relative rule PE97a (3) take $t=2^k B$ with $(2^k-1)B\ge e^{b_0}(CVJ+\log16)$. Indeed $Z_B-1\le e^{G_B}G_B$. This gives a shorter sufficient dyadic list of length $O(1+V\beta^{1/8}J^2)$ on these sides. No estimate on the remaining costs of that list follows.

A massive level of energy $g>0$ satisfies the resulting contraction for large boxes, as does an independent level of energy $e^{-b_0/2}$ collapsing much faster than any inverse power in the side at fixed coupling. Giving this latter level squared weight $\varepsilon$ beside unit weight at energy one hides it for fixed waits as $\varepsilon\downarrow0$, yet it dominates once the correlation wait exceeds $2\log(1/\varepsilon)$ for sufficiently small energy. A second exact zero level fails the finite inequality. None of these abstract checks determines the vacuum in a limit where $b_0$ diverges. For a physical rate one would still have to bound the costs before the terminal cutoff or avoid paying the volume in (11).

The geometric input (A), ordinary period fold and spectral setup above are inherited as indicated. The calculation uses no continuum chart identification. The stationary entropy estimate concerns the particular reversible chain built from each absolute eigenfunction. It does not say that its finite-dimensional law is the original thermal circle. Verification remains open.


## 6. The logarithms and scope of the proof

One may take $t=\beta/J$, $K=\lfloor t^{1/6}\rfloor$, $m=\lceil t^{7/24}\rceil$ and $s\ge C m$. With the same assumptions the exponent $b_0$ may then be taken as
$$
                   C V J t^{1/8}=C V\beta^{1/8}J^{7/8}.             \tag{12}
$$
Indeed (3) and (4) give the same bounds as written. In §3 the sum of squared errors now costs
$C V J(K^2/\sqrt t+K^3/t)\le C V J/K$.
Cauchy against the action bound $CVKJ$ costs $CVJ$. This replaces $CVJ^2$ by $CVJ$ in (8)–(9) and gives $Y(U)\le CV/(tK)\le CV/m^4$ in (10). Consequently the endpoint and prefix squared link norms are at most $CV/m^2$, using $K/t\le C/m^2$. The bound (5) still applies since $K^4/\beta$ is bounded. In §4 the seam and block losses are $O(VJm/K)$, and the taper costs $O(V\beta/m^3)$, both of order at most (12). This adjustment does not justify growth past $K\asymp t^{1/6}$ in the estimate $K^2/\sqrt t\lesssim1/K$.

**Next estimate.** In (6) retain the derivative at the actual background. Its block determinant must then be compared to the free determinant, including the spatial gradient modes. Test the linear times quadratic error before Cauchy. A cancellation uniform in the slow state could allow a longer block and a shorter list. Even (12) admits exponentially slow states. It cannot replace the required physical-period upper or selection of a continuum space.

**Sources and checks.** The outside comparison is Assaf Naor, Yuval Peres, Oded Schramm and Scott Sheffield, [Lemma 4.3, proof (9)–(10), pp. 9–10](https://arxiv.org/pdf/math/0410422#page=9). Their forward and reverse increments use an odd-time summation. Here the scalar identity includes the boundary term and the fourth moment is proved directly. The branch comparison was with [CR59](critic59.md), [PE97a](period97a.md) and the indicated fold estimates. Targeted open PR search on Wilson terminal minorization returned no match. [Exact finite diagnostics](terminal97b.py) and [output](TERMINAL97B.txt) test the stationary marginal, entropy identity, reverse increments, omitted boundary term and powers in (1). They do not test the geometric input (A), the Wilson path integrals or the asymptotic constants.
