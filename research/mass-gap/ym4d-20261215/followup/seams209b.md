# SE209b. A stationary Wilson state needs no exceptional cell readings

26 December 2026 UTC. Working argument for ordinary four-dimensional isotropic Wilson SU(2), probability Haar, plaquette cost $\beta(1-\operatorname{Tr} U_p/2)$, $\beta\ge1$. Both spatial halves and all temporal transports are included. We use [TM138 (1)](tails138.md), [SV208b §§2–4](survivor208b.md) and optionally [WS208b](wider208b.md) as working inputs. No arbitrary-pin estimate in a surrounding four-dimensional box is needed here.

## 1. Claim

Use the stationary infinite-time cylinder at **any** finite spatial side $s\ge4(r+1)$ divisible by $r+1$, $r\ge2$. Use the cells of SV208b §1. Let $W$ contain only the raw grid wall links through all times. In particular no private reading, selected by the walls or otherwise, is in $W$. Write $D=E[\,\cdot\mid W]$. For arbitrary row functions $f=f(X_0),g=g(X_d)$ in second norm, and absolute constants,
$$
 |\langle (1-D) f,g\rangle|
 \le C\left(e^{-c d e^{-C r^5}}+e^{-c d r^2}\right)\|f\|_2\|g\|_2,
 \qquad d\ge C(\beta r+e^{C r^5}).                         \tag{1}
$$
Without WS208b replace $r^5$ by $r^6$, $r^2$ by $r^3$ in the decays and $\beta r$ by $\beta$ in the threshold. The assertion is averaged over the ordinary Wilson law. It does not hold by the argument for functions which can also read the middle walls.

In particular for any unit row vector $v$ and actual stationary transfer $P$ with the Perron divisor, putting $\epsilon_d=1-\langle v,P^d v\rangle$ gives
$$
 E\operatorname{Var}(v(X_0)\mid W)
 \le 2\epsilon_d+C(e^{-c d e^{-C r^5}}+e^{-c d r^2}).       \tag{2}
$$
Indeed the sum of the two residual squared norms is at most the mean square difference of the two row readings plus twice (1). The norms are equal by time translation. Real and complex functions are allowed. Centering, the size of the initial overlap and any previous wait before normalization play no role. For $\beta(m)\asymp\log m$ and $d=\lceil hm\rceil$, fixed $h>0$, one can use $r+1$ dyadic up to $(c_*\log m)^{1/5}$ with small enough $c_*$. There is no restriction on $\log s$.

## 2. Keep the exceptional positions in the tensor expansion

Conditional on $W$, the private path laws form a product across cells by SV208b §4. Let $\mu_i$ be the joint law of the two private spatial rows in cell $i$ and $\nu_i$ the product of their marginals. In the middle third of the time gap take a strip of $w=\lfloor d/4\rfloor$ steps with both ends at least two steps from the tested rows. Let $B$ be the cells where the low-action filling in SV208b §1 fails on this strip, or either of the two end-face tests in WS208b fails there. The three thresholds are $Awr^3,Awr^2,Awr^2$, with one sufficiently large absolute $A$. These tests use only $W$. In the version without WS208b omit both face tests.

In a cell outside $B$ the conditional maximal correlation under $\mu_i$ is at most $\rho=C e^{-c d e^{-C r^5}}$. Here are the details of the input. Use the paired path exchange on the interfaces in the strip. The time line is open, so the sign correlation is just the product of the signed $\tanh K_t$ between the end blocks. The two outer halves can first be cut off at fixed identical distant pins in both replicas, then the pins sent to infinity by SV208b §4. A pin term at an extreme block is invariant under exchanging the two copies. From (4) of SV208b with arbitrary strip endpoints and the paired gauge of WS208b, $S=\sum |K_t|$ satisfies $E(e^{cS/r^2}\mid W)\le e^{Cwr^3}$. Hence outside conditional probability $e^{-cwr^3}$, at least half the interfaces cost $\le C r^5$ and the product $\theta$ has magnitude $\le e^{-c w e^{-C r^5}}$. Always $(1-|\theta|)^{-1}\le e^{2S/w}$ by the smallest factor. Jensen and the moment bound give cost $\le e^{Cr^5}$ for the second moment of the reciprocal. Apply Cauchy on the exception and the one-cell likelihood bound $4E[\theta^2/(1-|\theta|)\mid W]$ for squared maximal correlation in [TB208b §§6,8](tube208b.md). The sixth-power proof uses $S/r^3$ instead.

Replacing $\mu_i$ by $\nu_i$ on $B$ now gives a product with the same endpoint marginals and centered correlation at most $\rho$ by orthogonal tensorization. Its contribution to (1) is at most $\rho\|f\|_2\|g\|_2$. The **signed difference** between the true product and the replacement is
$$
 \sum_{\varnothing\ne S\subset B}(-1)^{|S|+1}
 \bigotimes_{i\in S}(\mu_i-\nu_i)\ \bigotimes_{j\notin S}\mu_j .  \tag{3}
$$
In particular the factors outside $S$ are the true pairs, even on $B\setminus S$.

## 3. Charge a component at each endpoint

Keep the full law of all links except the two private spatial rows. Conditionally at either endpoint $t=0,d$, the one-row laws $\pi_i^t$ in the cells are independent across cells and times. They use only the wall spatial links at $t$, neighboring rows and intervening temporal links. Call these local data $N_t$. The kernels are ordinary local Wilson heat baths. For a function on this row write
$$
 Q_S^t=\prod_{i\in S}(1-\pi_i^t)\prod_{j\notin S}\pi_j^t,
 \qquad F_S(N_0)=\|Q_S^0 f\|_{\otimes\pi_i^0},\qquad
 G_S(N_d)=\|Q_S^d g\|_{\otimes\pi_i^d}.
$$
Each $\pi_i^t$ here integrates only its own variable. Orthogonality in each conditional product yields
$$
 \sum_S E F_S^2=\|f\|_2^2,\qquad \sum_S E G_S^2=\|g\|_2^2 .       \tag{4}
$$

To integrate the $S$ term in (3), sample the retained links under their true law given $W$. Use $\pi_j^0\pi_j^d$ for $j\notin S$ and the fixed signed factors in (3) for $i\in S$, ignoring the sampled neighbors there in the signed measures. This gives exactly that term by conditional independence of the tubes. Each signed factor has zero marginal in both arguments. We can therefore replace the endpoint functions by $Q_S^0 f,Q_S^d g$, even using the sampled $\pi_i^t$ to subtract constants for $i\in S$. Every two one-row kernels for a cell at the same wall are mutually bounded by $e^{C\beta r^3}$ by the number of incident plaquettes. Since the true joint law is a mixture of products of such kernels given $W$, both $\mu_i$ and $\nu_i$ are bounded by $e^{C\beta r^3}\pi_i^0\pi_i^d$ for **every** sampled set of neighbors, increasing $C$. Total variation of the signed factor costs at most twice this. Thus the absolute integrated term, including its indicator, costs at most
$$
             e^{C\beta r^3|S|} E[1_{\{S\subset B\}} F_S G_S].        \tag{5}
$$

## 4. The middle is paid for by the actual transfer

For each $i\in S$ choose one of the failed tests. One of at most $3^{|S|}$ lists is realized if $S\subset B$. In the actual filling a failed existence test implies actual action above the threshold. For a list put $H=\sum_{i\in S} r^{a_i}$ with $a_i=3$ for a cell and $2$ for a face. Extend the spatial footprint of the selected plaquettes through one extra step on either side of the strip, giving spatial end faces half weight at the new ends. Use the union of each type, counting each plaquette at most once. The multiplicity in the original sum is absolutely bounded, so the corresponding action $S^*$ exceeds $c A w H$. This domination uses the original path measure of the retained data. The strip misses both rows integrated in §3.

Weaken the footprint by the factor $3/4$ in each step including the spatial halves. Its symmetric transfer $T'$ satisfies $\|T'\|/\|T\|\le e^{C H}$ by applying TM138 at $u=1/4$ to the repeated footprint on an ordinary time torus, taking the even root and sending the time length to infinity at this fixed spatial side. The estimate is uniform in both side and footprint. Project $F_S,G_S$ onto the spatial rows at the new strip ends from their respective outer sides. Markov separation gives
$$
 E[F_S G_S e^{S^*/4}]
 \le e^{C(w+2)H}\|F_S\|_2\|G_S\|_2.
$$
Indeed the two projected functions times the unit Perron vector are separated by $(T'/\|T\|)^{w+2}$. Both projections contract second norm. This step uses **two** endpoint norms, and would not justify a claim at each fixed initial row.

Taking $A$ large absorbs the list count and gives $e^{-c d r^2|S|}$ times the two norms before the prefactor in (5). For $d\ge C\beta r$ this still gives $e^{-c' d r^2|S|}$ after that prefactor. Cauchy over all nonempty $S$ and (4) finish (1). The alternative version has just the cell test. Its threshold and exponent follow by $H=r^3|S|$.

## 5. Limits of the gain

A common static bit on every wall and both rows has zero residual in (1) and zero centered loss. A reversible bit with eigenvalue $e^{-1/m^2}$ copied on the walls has a simple top and the same obstruction in the limit. Thus the estimate removes the exceptional private observations without settling the decisive loss. The natural next step is to replace one endpoint by a prediction based on the whole exterior **and the walls**, which requires extra control since the proof of (5)–(4) at the two ends uses separated supports. See [exact finite controls](seams209b.py) for (3)–(5). They do not verify the Wilson inputs. Independent review is open.
