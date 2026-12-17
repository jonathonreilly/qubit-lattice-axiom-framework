# PW43. A uniform degree bound for the neutral trial

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead43 with the sharper radial derivative argument of neutralcheck43. A strengthening of [NT43](neutral43.md) using its deterministic path average, color change of variables and direct angular comparison. Same-family working proof. Constants below are absolute. In this note $B$ denotes a scale ratio, and the polynomial full winding called $B$ in NT43 is denoted by $\mathcal U$.

## 1. Quantifiers

Take ordinary isotropic pure Wilson SU(2) in four dimensions, probability Haar and half trace, spatial period $n\ge8$ even, infinite time first, the actual Perron normalization and the full flat-neutral physical transfer $R^0$ of NT43. Let $\beta\to\infty$ and put
$$
  L=\log(2\beta),\qquad B=\sqrt\beta/n,\qquad
       h\ge1,\qquad \frac{B^{1/4}}{L^4h}\longrightarrow\infty.
$$
In particular $n\le\sqrt\beta/L^{20}$ suffices for $h=1$. For all sufficiently large cutoffs, after removing the constant,
$$
 \boxed{\quad
 \operatorname{rank}1_{[1-d,1]}(R^0|_{1^\perp})
        \ \ge\ c\,\frac{B^{1/4}}{L^4h},\qquad
             d=\frac1{n L h^2}.\quad}                             \tag{1}
$$
Thus at every wait and every increment of $k$ steps all nonzero vectors in the indicated subspace have normalized return ratio at least $(1-d)^k$. In particular the **neutral** heat diverges even at periods $k\le CnLh^2$ for every fixed $C$. This is an obstruction to [LC43 (9)](liftcheck43.md) on these seed sides. If $an$ is bounded below and $a\downarrow0$, the physical energies in this subspace are at most $2/(anLh^2)$ eventually. For $an\to0$ use the explicit bound, which need not be small. These directions come from winding tests and do not establish any local continuum sector.

The new point is to let both the degree of the radial normalization and the number of winding turns grow. Expanding the radial polynomial into words with alternating signs before estimating its derivatives would introduce an exponential cost in its degree.

## 2. The all-order estimate with a growing radial degree

Put
$$
   p=\lceil L\rceil,\qquad K=\lfloor\sqrt\beta/(L^3 h)\rfloor,
   \qquad U(Y)=Y\sum_{j=0}^{p-1}4^{-j}\binom{2j}{j}(1-|Y|^2)^j.
$$
Use the two half path averages $Y_1,Y_2$ of NT43 §2 and $\mathcal U=U(Y_1)U(Y_2)$ with the return half in its prescribed orientation. At unit links $|Y_i|\le1$. For any ordered $r\ge1$ real coordinate derivatives, uniformly on the quaternion unit ball,
$$
                         |\partial^r U|\le (C p)^r.
$$
Indeed assign each derivative in the $j$th term to one of $j+1\le p$ factors, including the initial $Y$. The untouched factors have norm at most one and positive-order derivatives of any one factor cost at most two, vanishing past order two. To save the sum over $j$, put $t=|Y|$ and $v=1-t^2$. Terms hitting the initial factor have at most $r p^{r-1}$ assignments at each $j$. For those leaving it alone retain the extra bound $t v^{\max(0,j-r)}$. The terms with $j<2r$ cost at most $2r$ after removing $(2p)^r$. For $j\ge2r$ what remains is bounded by
$$
 t\sum_{j\ge0}4^{-j}\binom{2j}{j}v^{j/2}
   = t/\sqrt{1-\sqrt v}\le\sqrt 2
$$
for $t>0$, and costs zero at $t=0$ by the untouched factor. This gives the asserted bound. The undifferentiated *whole* polynomial has norm at most one by the positive inverse-root series, including at zero. Assigning derivatives to its $4k$ occurrences gives
$$
 |\partial^r_{Y_1,Y_2}\operatorname{Re}(\mathcal U^{2k})|
   \le (C K p)^r,\qquad 1\le k\le K.
$$
All such derivatives vanish beyond order $4K(2p-1)$.

Now take $q\ge1$ ordered ambient link-coordinate derivatives of $f_k=\operatorname{Re}(\mathcal U^{2k})$. Partition their positions into $j$ nonempty classes according to the chain rule. Choose one of the eight real half-average coordinates per class and differentiate it in all positions of the class. There are at most $\binom qj j^{q-j}$ partitions by choosing the first elements and assigning the rest. After costing the outer derivative and summing over these choices the total coefficient bound is
$$
  \sum_{j=1}^{\min(q,8Kp)}\binom qj j^{q-j}(8C K p)^j
                                      \le(C' K p)^q .
$$
A particular derivative of a half-average is bounded by the probability that one path contains all indicated links, by multilinearity on distinct links. Use one independent path draw per class to bound a product, and independent copies across the two factors when squaring. For each pair of partitions and half-coordinate lists, sum the ordered link-coordinate lists last. At position $i$ both associated paths must contain that link. Thus the count is at most $\prod_{i=1}^q4J_i$ for the respective common link counts. Repeated intersections can be dependent. By Hölder and [NT43 (2)](neutral43.md) the mean of this product is at most $q!(C L^2)^q$. This argument uses the **same paths within a class** and never treats repeated membership as independent. Divide by $q!$ to pass to the multi-index sum. Hence
$$
 \sup_X\sum_{\alpha\ne0}\frac{\beta^{-|\alpha|}}{\alpha!}
     |\partial^\alpha f_k(X)|^2
 \le\sum_{q\ge1}(C K^2 p^2 L^2/\beta)^q
 \le D_*:=\frac{C'}{L^2h^2}.                                      \tag{2}
$$
The supremum is on unit links. The $k=0$ coordinate costs zero. NT43 (5) now gives the one-step energy of each transverse average at most $D_*/(2n)$ and the mean squared difference from its untranslated version at most $C D_*\log(2n)=o(1)$. Both are on the true slice law.

## 3. Angular scale and projection

Keep the ordinary time torus of NT43 before taking infinite time. Set
$$
 A=\sqrt{L/\beta},\qquad
 \ell=n\lceil \sqrt B\rceil,\qquad
 \kappa=B^{-1/2},\qquad
 \theta=\frac{B^{1/4}}{L\sqrt\beta}.
$$
All lengths used for the piecewise rectangle estimates of NT43 are below $\beta$ eventually. Take even time period exceeding $4\ell+4$ before sending it to infinity. At moment $2p$, [FC43 (1)](fancheck43.md) still gives the rectangle bound $C\sqrt{ij}\,A$ for sides $i,j$ after the same bounded number of cuts as in NT43, since $p\le2L$. Bisection and Minkowski therefore cost $Cn L A=C L^{3/2}/B$ in that norm for a half-path error. In NT43 (3), (6), (13), and (16) the radial error terms at order $2p$ can all be taken to be
$$
             C (C L^{3/2}/B)^{2p}=o(\beta^{-j})
                          \quad\text{for each fixed }j>0 .
$$
Indeed for the radial defect use the mean squared chord before taking the $p$th power and Jensen. For the probability of $|Y_i|<3/4$ use Markov at the same moment with threshold $1/4$. This costs only another absolute factor inside the power.

For clarity, in the transported field of NT43 §§4–5 the bounds on a unit-edge difference $G$, axis error $\rho$, and displacement of the reference winding are now
$$
 nG+\rho\le C\left(\frac{L^{3/2}}{B}+\frac1{\sqrt B}
                +\sqrt{L/B}+\frac{\sqrt L}{B^{3/4}}\right)
       \le C\sqrt{L/B},\qquad
 \|H-W_x'\|_2\le C\left(\frac{L^{3/2}}B+
                  \frac{\sqrt L}{B^{3/4}}\right)=o(\kappa).
$$
In particular the exceptional large-angle probability is $o(1)$, and $\theta=o(\kappa)$ since $B\le\sqrt\beta$. The sum of the two relative entropies in NT43 (11) costs at most
$$
 C\beta\theta^2\left[
       (\ell/n)\big((nG)^2+n^2A^2\big)+n/\ell\right]\le C/L .
$$
Thus the total variation error vanishes. The direct angular comparison of NT43 §8 applies since also $K\theta\rho\le C B^{-1/4}/(L^{7/2}h)=o(1)$. Its common event has mass at least $1/3$, the folded angular density of the comparison is at most $C/\theta$ outside the discarded set, and the cost of any fixed rank-$r$ coordinate projection of the normalized cosine vector on this event is at most $Cr/(K\theta)+o(1)$. This bound is uniform in the choice of that linear space. None of these errors is multiplied by its dimension.

Take the stationary limit first as in NT43 §6. By (2), the squared projection error in NT43 §7 is at most $D_*/(2nd)=O(1/L)$. Together with the radial and translation errors just estimated this makes the total squared error $o(1)$. The cosine norm floor on the common event forces rank at least $c K\theta$ by NT43 (17). Removing one Perron vector still gives (1) since $K\theta\asymp B^{1/4}/(L^4 h)\to\infty$. The spectral consequences follow by integrating powers on this band.

For example at $n\le\beta^{1/2-\epsilon}$, one may take $h=\beta^\gamma$ for any $0\le\gamma<\epsilon/4$. Then the lower count grows at least as $\beta^{\epsilon/4-\gamma}/L^4$ up to an absolute constant, and the controlled interval grows as $nL\beta^{2\gamma}$. This tradeoff cannot be extrapolated to $B$ bounded. A fixed neutral heat threshold at a large physical size remains a separate test. See NT43 §9 for the circle and static controls. The [diagnostic](power43.py) and [log](POWER43.txt) check derivative and parameter estimates, without any empirical premise.
