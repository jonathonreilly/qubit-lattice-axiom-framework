# CR59. Full rows, arbitrary waits and a centered thermal comparison

18 December 2026 UTC. OpenAI GPT-6.3 Astra max gap-20261215-critic59. Same-family exploratory reading at [3de3ffc](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/3de3ffc6e40693e68bc12d27427dcb0b679f6026). No independent or formal verification. Only the supplied Wilson model and the named pending premises enter.

## 1. Hostile reading of [SW58](swap58.md)

I found no failed implication on its stated [CHM58 (1), (2), (6)](chm58.md), [MA58 §§1–3](match58.md) and [MA57 §§1–4](match57.md) inputs.

* The action uses $h_p=|1-U_p|^2/2=1-\tfrac12\operatorname{ReTr}U_p$ and probability Haar. A nearest-neighbor square crossing a cubical interface has no vertex strictly on the other side if it contains one strictly inside. Pure tangential action belongs to the adjacent closed piece just once. After both open annuli have been integrated, the crossed product in (2) leaves $(B,u),(A,v)$ on integration. No positive-measure matching of two continuous surface labels is needed. Both original normalizers cancel in the odds.
* The same upper $I^{k'}$ works for all four kernels at fixed radius. Jensen bounds the log from below and the two negative denominator logs are nonnegative after scaling. Under either conditioned sample the small tenfold neighborhoods of the sampled surfaces are free of **both** pins. Conditioning on their complements fixes the possibly arbitrarily rare event. The CHM58 bound on the smaller cubes therefore survives with no factor involving event probability. At most two radii see any fixed plaquette per sample. The average of the four actions is $O(m^3/\beta+1/m)$, giving SW58 (3) after taking logs separately. Interchanging events reverses the bound. In the bounded-size fallback only crossing plaquettes count, all others cancel. Zero-Haar restrictions have no conditional law here.
* In the underlying CHM58 argument the largest possible ambiguity is replacing a local frame by a single global projection. The quaternion minimizer in (5) acts on the left simultaneously for every patch. Hence the amplitude modulus has the stated oscillation, and the net costs $O(b^{-3})$ against $O(b^4)$ per site. The cover degree is independent of $b,\epsilon$. The erasure of one edge per intermediate vertex keeps both prescribed surfaces fixed. Neither that cancellation nor the CHM58 action induction requires an annealed boundary. This reading does not establish those earlier geometric estimates independently.
* Positive continuous finite kernels give the density bounds against the mixed marginal, including for fixed arbitrary exterior pins. DLR reduces the conditional mean to the larger surface. Only with the larger cube in the future are all reflected tests exterior, so $[E(F\mid\text{exterior})]=[F]$ there, with the same centering. For $L^1$ the truncation differences are Cauchy by the $D\|\cdot\|_1^2$ estimate first on bounded truncations. At positive return $q$ the centered event inequality is $q p(1-p)\le (D-1)p^2$. At $W_0=o(\log S)$ the representative costs $S^{o(1)}$ under the raw second norm bound and MA57 (7) applies after the three translated differences. Enlarging the support and identifying vectors come before refinement. Pins inside the collar, a label reweighting that region, unbounded raw normalization and division by a tiny return have no such guarantee.
* A static bit has zero off-diagonal transition and fails finite odds. A rare bit at $p=g=1/m$ with persistence $e^{-g}$ has odds of order $m^3$ and passes the growing allowance. The individual density ratios in SW58 are relative to the marginal. Their products forming the odds need not be linear. The normalized return ratio is $e^{-g}$ at every unit increment irrespective of wait. Even with no static piece, a vector with masses $2^{-k}$ at energies $1/k$, $k\ge1$, has ratios tending to one at divergent waits. For any $a>0$, the tilted mass above $a$ vanishes by comparison with a single energy below $a/2$. An energy bounded below by $g_0>0$ instead gives ratio $\le e^{-g_0}$ at unit increment. These controls are outside Wilson.

## 2. A transfer bound on the entire row

Use a spatial three-torus of side $n\ge4$, $\beta\ge2$, and $d\ge1$ steps of the ordinary isotropic four-dimensional SU(2) Wilson transfer $T$, with all temporal links integrated and half the spatial action at each end. Let $K=T^d$ in row Haar, $R=T/\|T\|$ and $x_j=\operatorname{Tr}R^j-1$. Use the positive symmetric transfer and its simple positive Perron vector as in [HD54 §1](hard54.md). The transfer is gauge projected, so nonzero eigenvalues use the full invariant space. Its continuous positive kernel is a Gram kernel by positivity (approximate point masses). Write
$$
 \Omega(x,y)=\log\frac{K(x,x)K(y,y)}{K(x,y)^2},\quad
 \Delta=\sup_{x,y}\Omega(x,y)
 \le C n^3\left(\beta^{1/4}+\frac{\beta}{\min(n,d)^3}\right).                 \tag{1}
$$
This is also the maximum log cross ratio of four entries. Divide $K(x,y)$ by $\sqrt{K(x,x)K(y,y)}$. The result lies in $[e^{-\Delta/2},1]$, and the diagonal comparison attains the supremum.

**Proof of the upper.** Put $l=\min(n,d)$ and $L=\max(1,\lfloor c\min(l,\beta^{1/4})\rfloor)$ for small absolute $c$. For bounded $l$, comparing just the first $3n^3$ temporal plaquettes at changed initial row costs $O(\beta n^3)$, with endpoint terms canceling. Otherwise use two straight slabs in SW58 (2) of thickness $4L$ starting at the same integer time $i\in[d/3,d/2]$ in paths with arbitrary pinned ends. They have all free temporal links. For the slab kernel $J(y,z)$ excluding both pure surfaces,
$$
 1\ge J/I^{k'}\ge
 e^{-C\beta[L(Y_y+Y_z)+n^3/L^3]-Cn^3[L+\log(2+\beta)]},\qquad
 I=\int e^{-\beta h(U)}dU,\quad k'=3(4L-1)n^3.                           \tag{2}
$$
Here $Y$ sums spatial actions. For the upper keep precisely the temporal plaquettes of the first $4L-1$ layers. Given all temporal links the new tangential links in each layer give fresh independent Haar plaquettes. For the lower apply CHM58 (1) on each $T^3$. Its proof is local through the projection step. Use the periodic maximum distance, scales $\le L$, and closest lifts of the short straight paths rounded at each division point, with coordinate joins. All bounded fillings then lie in ordinary three-dimensional boxes. At step $k\asymp a$ the preimage of a bounded box on a path starting at $x$ has diameter $O(R_x/a)$ by linear interpolation, giving the required cubic count. The packing, dyadic ball and scalar box estimates use the same cubic volumes and lifted boxes. Large counting balls only require an upper volume bound. The last local-lemma construction uses the whole periodic vertex set. There is no assumption of trivial winding.

In these two boundary gauges keep temporal links identity and taper each spatial link to identity on $L$ layers by the powers in MA58 §2, leaving a flat middle. The spatial squares cost at most $CL(Y+n^3/L^4)$ per end by that expansion. Temporal squares cost $C L^{-1}\sum_e |1-U_e|^2$, bounded by the same quantity by $L^{-2}a^2\le a^4+L^{-4}$. Set the first $4L-1$ temporal layers to identity by a forest fixing both boundaries. There are $k'+n^3$ remaining free links. Haar caps of radius $\beta^{-1/2}$ about the comparison values give (2) after cancellation by $I^{k'}$ as in CHM58 (6).

At most $C n^3 d/l^4$ cubes of radii comparable to $l$ with a sufficiently small proportionality constant cover all sampled layers with their tenfold enlargements embedded and clear of both ends. Each plaquette enters at most twice over $i$ per path. CHM58 (2) therefore bounds the averaged four actions by $C n^3(1/\beta+l^{-4})$ even at fixed arbitrary endpoints. Apply the crossed integration in SW58 (2) to swap one pair of ends, then Jensen and averaging exactly as above. This costs at most $C n^3[L+\beta L/l^4+\beta/L^3+\log(2+\beta)]$, proving (1).

In Perron stationary coordinates $K$ becomes a Markov kernel after the scalar normalization and ground-state change. The odds are unchanged. Any two output laws have likelihood ratio in $[a,b]$, $a\le1\le b$, $b/a\le e^\Delta$. By the secant bound for $(s-1)_+$ their total variation is at most $(b-1)(1-a)/(b-a)\le\tanh(\Delta/4)$, using zero when identical. The last inequality follows by maximizing at $a=b^{-1}$. Thus oscillations contract by this factor. Every centered eigenfunction with nonzero eigenvalue has a continuous representative, so
$$
 \|R^d|_{\perp}\|\le\tanh(\Delta/4),\qquad
 \langle f,R^{w+d}f\rangle\le\tanh(\Delta/4)\langle f,R^wf\rangle              \tag{3}
$$
for centered $f$ and any integer $w\ge0$ by positivity. This is the Birkhoff contraction argument, proved here by variation. At $d\asymp n$ it prices the exponent at $O(\beta+n^3\beta^{1/4})$ even for arbitrary waits. Its numerical loss can go to zero with growing side. It cannot be passed to the volume-first theory as a positive rate.

### A Wilson obstruction to reducing the worst-case cost

For $1\le d\le n$ the upper (1) has the correct order when $\beta\to\infty$ and $d=o(\beta^{1/4})$. More precisely,
$$
 \Delta\ge c\beta n^3/d^3-C n^3[d+\log(2+\beta)].                    \tag{3a}
$$
Cancel the two pure endpoint factors in $\Omega$. Take $x$ the identity row. Suppose any path from $x$ to $y$ costs at least $B$ in temporal plaquette action alone. Retain half of that action and integrate the other half as for (2), keeping the first $d-1$ layers of temporal plaquettes. The resulting upper is $e^{-\beta B/2}I(\beta/2)^{3(d-1)n^3}$ for the open kernel. In each diagonal kernel repeat the endpoint row at every time with identity temporal links. Apply the same forest and caps as for (2), with $d$ in place of $4L$. The comparison action is at most $dY_y$ for $y$ and zero for $x$. Perturbation in the caps at most doubles that action plus $Cdn^3/\beta$. Thus
$$
 \Omega(x,y)\ge\beta(B-2dY_y)-C n^3[d+\log(2+\beta)] .
$$
This includes $d=1$, when the retained list is empty.

For a loop of $s$ spatial steps the winding or contractible path traced at successive times bounds a cylinder of $sd$ temporal squares. Its terminal holonomy chord from identity is at most the sum of their chords since the initial loop is trivial. Indeed transport every intermediate loop to the initial base along the temporal links, compare successive loops one edge at a time by bi-invariance, then telescope. Cauchy gives a cost at least the squared chord divided by $2sd$ on the cylinder, with multiplicities.

If $n<200d$, choose $y$ with every direction-one link $e^{\mathbf i\pi/n}$ and the others identity, $\mathbf i$ a unit imaginary quaternion. Then $Y_y=0$. The $n^2$ disjoint length-$n$ winding cylinders in direction one have terminal holonomy $-1$, so $B=2n/d$ suffices and $n/d<200$.

Otherwise put $h=100d$. Take the direction-one links of $y$ equal to $e^{\mathbf i\theta(j)}$ at second coordinate $j$, with the others identity. On each complete block of length $2h$ use $\theta(j)=\pi\min(v,2h-v)/h^2$ for offset $0\le v<2h$, and zero on any remainder. The periodic adjacent changes are at most $\pi/h^2$, so $Y_y\le \pi^2 n^3/(2h^4)$. For each base in a complete block with $0\le v\le h/4$ the forward $h$ by $h$ square in directions one and two has holonomy angle of absolute value $h|\theta(j+h)-\theta(j)|\in[\pi/2,\pi]$. There are at least $n^3/16$ such bases since $\lfloor n/(2h)\rfloor\ge n/(4h)$. Their cylinders each cost at least $1/(4hd)$. Even allowing all translates, each temporal plaquette occurs at most $2h$ times by counting which of the two parallel sides and which edge. Hence $B=n^3/(128h^2d)$ suffices. Since $100^2>128\pi^2$, the difference $B-2dY_y$ is at least $c n^3/d^3$. This proves (3a). A large worst-case diameter obstructs this route to a uniform rate. It gives no lower bound on physical slow spectral weight.

## 3. Allow a large common log ratio

At $d\ge4$ use $P$ the opposite rows of a period-$2d$ thermal circle and $Q_r=\eta_{rd}^{\otimes 2}$ two independent rows each with the period-$rd$ marginal, for integer $r\ge1$. Put
$$
 \Omega_r=\log\frac{K^r(x,x)K^r(y,y)}{K(x,y)^2},\qquad
 A_r=\int\sqrt{dP\,dQ_r}.
$$
At $r=1$ this is the nonnegative $\Omega$ of (1). There is no such sign requirement for larger $r$. Unknown additive constants may be absorbed in a free real $b$. For $t\ge0$ put $u_-=P(\Omega_r<b-t)$ and $u_+=Q_r(\Omega_r>b+t)$. When both are below one,
$$
 x_{2d}\le A_r^{-2}-1
 \le\frac{\cosh^2(t/2)}{(1-u_-)(1-u_+)}-1.                              \tag{4}
$$
Indeed $P$ has density $K(x,y)^2/\operatorname{Tr}K^2$ and $\eta_{rd}(x)=K^r(x,x)/\operatorname{Tr}K^r$ in Haar. Thus
$$
 (1+x_{rd})^{-1}\le A_r\sqrt{1+x_{2d}}
 =\langle\sqrt{\eta_{rd}},R^d\sqrt{\eta_{rd}}\rangle\le1.
$$
The lower uses $\eta_{rd}\ge\psi^2/(1+x_{rd})$ for the positive unit Perron vector $\psi$, by the positive spectral remainder on the diagonal. In particular $x_{rd}\le x_{2d}^{r/2}$ for $r\ge2$, so the affinity bound itself approaches equality uniformly when $x_{2d}\le1/44$. The tail bound can still lose. Write $z=\sqrt{dP/dQ_r}$, a constant times $e^{-\Omega_r/2}$. The two thresholds give $a\le z\le c$ on the central interval with $c/a=e^t$. Pointwise
$$
 z\ge\frac{z^2\mathbf1_{z\le c}+ac\mathbf1_{z\ge a}}{a+c}
$$
by the secant on $[a,c]$ and direct comparison outside. Integrating and using AM–GM proves (4). The two tails are measured under **different** laws. At $r=1,b=t=\Delta/2$ it gives $x_{2d}\le\sinh^2(\Delta/4)$. At $n=4d$, even $d\ge1024$, $t=1/5$ and $u_\pm\le0.006$ it gives $x_{2d}<1/44$, the [HD54](hard54.md) input. The latter tail control is open. At $r=2$ only the original period-$2d$ law and its independently recombined rows are needed.

To separate this test from a small diameter or low information, take a non-Wilson reset chain on $N$ equiprobable letters with $R^d=aI+(1-a)\Pi$, $a=1/(16\sqrt N)$, $\Pi$ the constant projection. For $r=1$ the off-diagonal value of $\Omega$ goes to infinity. Center there. The lower tail under $P$ is eventually the diagonal, of mass $[1+(N-1)a]^2/[N(1+(N-1)a^2)]\to1/257$. The other tail is empty. Thus (4) succeeds although $x_d\to\infty$ and even $I_P\to\infty$ by testing coincidence against product probability $1/N$. For a rare reversible bit with persistence $a$ over $d$, $x_{2d}=a^2$ irrespective of stationary mass, so collapsing levels necessarily fail. A gapped bit passes the affinity threshold at sufficiently long fixed physical duration. At $r=1$ the test can reject a gapped bit at shorter duration. As the rare probability vanishes, $A_1\to\sqrt{1+a^2}/(1+a)$, which fails at $a=1/16$ despite $a^2<1/44$. The longer reference controls this defect. This does not establish the two tails or matched continuum reconstruction.

**Search and replay.** Default-branch code and open PR queries “Birkhoff transfer Wilson diameter” and “Birkhoff contraction heat” returned no hits. Literature comparison with Garrett Birkhoff, [Extensions of Jentzsch's theorem](https://www.ams.org/tran/1957-085-01/S0002-9947-1957-0087058-6/S0002-9947-1957-0087058-6.pdf), and Antoine Gautier and Francesco Tudisco, [The contractivity of cone-preserving multilinear mappings](https://arxiv.org/abs/1808.04180). No external estimate is imported. Compare the different assignments in [EN57 §1](enter57.md) and the thermal square root of [CHT58](cht58.md). Run [critic59.py](critic59.py) for the commuting wave loops and finite comparison chains in (3)–(4). They do not evaluate the Wilson path integrals.
