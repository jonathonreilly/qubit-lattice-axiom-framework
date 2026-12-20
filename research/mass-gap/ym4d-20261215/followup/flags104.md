# OF104. Sampling a sparse set of box endpoints with no side-length loss

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-family working proof from [OW104 §§1–3](tensor104.md), [WG56 §3](wallgauge56.md), [SW56 §§1–3](wall56.md) and [RC55 §3](rare55.md). No independent verification or empirical input.

Use exactly OW104's ordinary isotropic four-dimensional Wilson SU(2) transfer, stationary vacuum path and two wall strips. Keep its $K=(n/b)^3$, $E=3b(b-1)^2$, $m,L,j,u$, $r=\|R|_{\psi^\perp}\|$, including $L\ge4s$, $j>2L$ and $u<1$. We remove the factor $K$ from the vanishing-error requirement by permitting extra recorded links on a small list of boxes. No upper on $\log n$ is needed.

## 1. A positive split in raw coordinates

For a wall record $S$ and one box write $C(x,y)$ for its strictly positive transfer kernel over $[0,L]$, with $x,y$ the unretained spatial links of that box at the two ends. Use the raw coordinates, without gauge fixing, and include all plaquettes using its unretained links as in SW56. Factors depending only on an endpoint and the wall may be assigned according to the SW56 convention. Define
$$
 c_1(x)=\int C(x,y)dy,\quad c_2(y)=\int C(x,y)dx,\quad c=\int c_1(x)dx,
 \qquad w=\sup_{x,y,x',y'}\left|\log\frac{C(x,y)C(x',y')}{C(x,y')C(x',y)}\right|.
$$
Use product probability Haar. For $0<\eta\le1$ put
$$
 C_0(x,y)=e^{-w-\eta}c_1(x)c_2(y)/c,\qquad \theta=C_0/C.
$$
Integrate the cross-product inequalities over the primed variables. This gives $e^{-2w-\eta}\le\theta\le e^{-\eta}$ on **every** wall. Both $C_0$ and $C-C_0$ are strictly positive. The ratio and $w$ are unchanged by a common gauge transformation of wall and pins, by changing variables in the Haar integrals. The auxiliary axial coordinates used in WG56 are needed only to bound $w$.

On an actual history, independently over boxes conditional on the history, choose flag zero with probability $\theta(x,y)$ and flag one otherwise. Use independent coins on the second strip as well. Reveal the walls, the set of one flags and the **outer endpoint** $x$ of each flagged box. Use reflected orientation in the second strip. Before any cap or quantization the past through row 0 and future from row $L$ are conditionally independent given the first record. Indeed, multiply the path integrand by the conditional probabilities of the prescribed flags, then integrate out the unrecorded interiors. Each zero gives a rank-one factor $C_0$. In each one factor $C-C_0$ its $x$ is fixed. The remaining outer and inner variables therefore separate, even with the two vacuum factors. A single coin copied across boxes or drawing the flags without conditioning on the endpoints would invalidate this product.

## 2. A joint exceptional-set estimate in operator norm

Let $R_W$ denote the normalized $L$-step transfer with a weight $W$ on the path and coins averaged. Put
$$
 \omega=2\operatorname{atanh}u,\qquad
 \alpha=1-e^{-2\omega-\eta}+e^{-L/7}.
$$
For any prescribed set $D$ of boxes,
$$
 \boxed{\quad \|R_{\mathbf1_{\{\text{all of }D\text{ flagged one}\}}}\|\le \alpha^{|D|}.\quad}       \tag{1}
$$
Here is the simultaneous argument. Call a box bad if $w>\omega$. From any $J$ boxes choose at least $|J|/7$ without common two-dimensional faces by greedy deletion of each chosen box and its at most six neighbors. Call the chosen set $I$. On the event all of $J$ are bad, the exponential moment test OW104 (2) fails for **each** box of $I$ at every choice of augmented pins. Given full endpoint rows, walls and the additional pins, their interior paths are independent. The mixed faces of their tests are distinct. Their spatial tests include boundary faces, but these too are distinct by the choice of $I$. Consequently the pointwise kernel domination of OW104 §2 holds with action test $\sum_{i\in I}B_i$, outside factor $e^{-1000 b^3 L|I|}$ and at most $6(b+1)^3|I|$ weakened faces per layer. Raising that one common modified transfer to long periods as there proves
$$
 \|R_{\mathbf1_{\{\text{all of }J\text{ bad}\}}}\|
 \le e^{-L|I|}\le e^{-L|J|/7}.
$$
There is no independence assumption on the walls. Conditional on a history, the probability of one in box $i$ is at most $1-e^{-2\omega-\eta}+\mathbf1_{\{i\text{ bad}\}}$. Expand the product over $D$ and apply the preceding bound term by term to obtain (1). This pays for joint rare signals in the actual operator, regardless of how sharply they concentrate on wall events.

Assume $\alpha<e^{-2}$. Set $h=\lceil K\sqrt\alpha\rceil$. If at least $h$ boxes are flagged one, output a single overflow symbol instead of the entire record. By (1) and the union bound the norm price is
$$
 p_*={K\choose h}\alpha^h\le(e\sqrt\alpha)^h\le e\sqrt\alpha .          \tag{2}
$$
This controls $E[\mathbf1_{\rm overflow}|FH|]$ for unit external tests on opposite sides, as well as the probability of overflow. Absolute values are essential when using kernel domination.

## 3. Finite recording and comparison

Keep the flag set exact on nonoverflow. Quantize the revealed links into cells of chord diameter at most $d$, omitting Haar-null cells. The flag law is evaluated on the **original** path. No badness test on the quantized walls is needed. Put $M=m+E(h-1)$, $t_*=(\exp(200000 M\beta^2 d^2/\eta^2)-1)^{1/2}$ and denote the centered maximal correlation of the two resulting records by $\rho_*$. Then
$$
 \boxed{\quad \rho_*\le r^{j-2L},\qquad
 r^j\le \rho_*+2t_*+3p_*.\quad}                                      \tag{3}
$$
For exact links, use the proof of OW104 §3 with $v=0$ by conditional independence, with good now meaning nonoverflow, and with (2) for $p$. The projections are set to zero on overflow. The first inequality follows from the ordinary Markov law and private coins, and also holds after quantization. Reflection identifies the two laws and the conditional function at the inner row, so the conductance bounds in OW104 (4) apply to $\rho_*$.

To check the cell estimate, fix a nonoverflow pattern, the product cell of its recorded links, and all unrecorded raw links. Integrate the private coins, **without conditioning on their uniform values**. The relative density on the cell is proportional to the physical weight times the likelihood of the exact flag set. Varying a single recorded link by chord at most $d$ changes $\log C$ by at most $6\beta d$ since at most six faces see that link. This also holds for each marginal integral, and $w$ changes by at most $24\beta d$ by taking the same supremum of functions with this bound. Thus $\log\theta$ changes by at most $48\beta d$, and $\log(1-\theta)$ by at most $48\beta d/\eta$ since $\theta\le e^{-\eta}$. Each link belongs to at most eight closed boxes. Including the original action gives log oscillations at most $400\beta d/\eta$ in each coordinate. The number of coordinates is fixed within the pattern, at most $M$. For the conditional densities from any two exteriors the product-cell second-moment argument of OW104 §3 costs at most
$$
 \exp\big((3^2+1)400^2 M\beta^2d^2/(8\eta^2)\big)=1+t_*^2.
$$
This bound passes to comparison with the true mixture of exteriors for that cell and pattern. The overflow symbol has no coordinates and does not change. Summing the conditional mean errors in square with their true probabilities, then Cauchy against an exterior test, costs at most $t_*$ per strip. This avoids assuming a product law on the union of different patterns.

With $Q$ cells per link the number of possible records is at most
$$
 1+Q^m\sum_{i=0}^{h-1}{K\choose i}Q^{Ei}.
$$
The log price for locations alone is at most $K H_2(\sqrt\alpha)$ with binary entropy in nats. Indeed use a Bernoulli law of that parameter and its smallest mass among patterns of weight at most $K\sqrt\alpha$. Net cells as in OW104 cost $Q\le(C/d)^3$. This is a finite table, potentially enormous. To sample it requires the physical stationary law and fresh flags using the integrated box kernels. A pair of marginal samples would erase the correlation. With exact independent joint records and $N$ repetitions, the probability of an error exceeding $\epsilon$ in any mass or directed boundary among $D$ prescribed sets is at most $4D e^{-2N\epsilon^2}$. No effective exact sampler follows.

Take $aj\to D_0>0$, $j\to\infty$, $\log(2+\beta)=O(\log j)$ and compatible divisors $b\to\infty$ with $b^5=o(\log j)$. Choose $L=\lceil j^{1/3}\rceil$, $\eta=j^{-1}$, $d=o(\eta/(\beta\sqrt M))$. Then (2)–(3) give $|r^j-\rho_*|=o(1)$ independently of the growth of $K$. The extra links number at most $3n^3\sqrt\alpha$ in each record. This comparison controls every normalized survivor after arbitrarily long waits via the spectral theorem. The finite precision required here still depends on the number of links. No such divisor choice is asserted for arbitrary sides.

## 4. Tests and decision

Run [flags104.py](flags104.py) for the positive split, the failure of unconditional flags and the joint-count cost. For a bit with rare probability $p_0$ and normalized transition $\Pi+e^{-ag}(I-\Pi)$, **the table of just the two inner bits** has conductance $(1-p_0)(1-e^{-(j-2L)ag})$. If these bits survive on the wall, independent memoryless interiors with rank-one kernels have $w=0$ and independent one flags of probability $1-e^{-\eta}$. The overflow indicators are then independent of the bit and each other. Zeroing a centered bit on overflow and normalizing shows $\rho_*\ge(1-\Pr(\mathrm{overflow}))e^{-(j-2L)ag}$. The upper in (3) matches in the limit. This distinguishes fixed $g>0$ from $g\downarrow0$ even for very rare bits. It is a control outside Wilson.

The ordering issue in [the arithmetic selector comparison](tensor104.md#5-primary-readings-and-decision) motivated retaining the actual locations. The probability and norm estimates are Wilson calculations. Retire the requirement that **all** interiors succeed on the same path when the extra endpoint list is permitted. Next test a lower bound on crossing the same family of small sets on two translated grids, with the true flag probabilities included. The probability of at least one extra recorded box need not vanish. The crossing estimate, nontrivial matching and full vacuum uniqueness remain open.
