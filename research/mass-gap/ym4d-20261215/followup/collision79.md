# RI79. The thermal pressure is the order-two information rate

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof using [TS73 §§1–4](seam73.md) and [two-slab][two] (708), (710), (721)–(724), (742)–(748). The new estimate is the reverse diagonal comparison in §2. Independent checks of these inputs and the argument are open. No framework premise.

## 1. Result for a single infinite state

Use any translation-invariant infinite isotropic pure Wilson SU(2) Gibbs probability $\eta$ at fixed $0<\beta<\infty$. On the spatial cube $D$ of side $L\ge4$ put $V=L^3$. Read $x=X_{0,D}$, **all** of $Y=X_{j,\mathrm{all}}$ and let $p$ be their joint law and $p_0$ the product of their marginals. Put $i=\log(dp/dp_0)$ and
$$
                C_2(D,j)=\log E_p e^i = D_2(p\Vert p_0).
$$
This is Rényi divergence to the actual product, with no marginal optimization. The entire closed future beginning at $j$ gives the same answer by (708). As in TS73 use $P$ for the spatially periodic transfer on $D$ divided by its Perron value, $G_{2j}=\log\operatorname{Tr}P^{2j}$. For $1\le j\le L$,
$$
 \boxed{\displaystyle
 G_{2j}-C\beta jL^2[1+\log(L/j)]
          \le C_2(D,j)\le G_{2j}+C\beta jL^2 .}                    \tag{1}
$$
Consequently at **every** fixed positive integer $j$,
$$
                 \lim_{L\to\infty} V^{-1} C_2(D,j)=a_\beta(2j).     \tag{2}
$$
The limit does not require $\eta$ to be maximizing or ergodic. The same rate difference tends to zero for $j=o(L)$ at fixed coupling. This uses the pressure comparison $|G_{2j}-V a_\beta(2j)|\le C\beta jL^2$ as in [EL79](likelihood79.md). Only the upper is asserted for the version of $C_2$ with the distant reading restricted to $D$. The Shannon rates of these two experiments agree by (723).

## 2. Propagate the interior, then test the exterior

Write $dx$ for the cube Haar reference, $\mu(db)$ for the law of the rest of the plane, and $f_x(b)=\sqrt{\pi_b(x)}$ for the square root of the conditional density. Thus $\|f_x\|^2_{L^2(\mu)}=\pi(x)$, the true marginal density. Under conjugation by $f$ the full-plane step is a contraction $T$ on $L^2(dx\,d\mu)$ with $Tf=f$. The TS73 (5)–(6) transfer comparison gives, for $B=C\beta L^2$,
$$
      e^{-B}P\otimes M\ \le T\le\ e^B P\otimes M,\qquad
                         \|M\|\le e^B .                            \tag{3}
$$
These are comparisons on nonnegative functions. We use $M$ symmetric. Indeed $T$ is self-adjoint, $P$ is symmetric and both comparisons hold also with $M^*$ by transposing the nonnegative pairings. Replace $M$ by their average. This positive-preserving operator has the same norm bound and the same comparisons. It need not be positive semidefinite. The constant in $B$ is absolute by counting the changed plaquettes before integrating the seam.

Write $q_n$ for the joint Haar density on **two cubes** at distance $n$. Iterating (3) and putting the amplitudes back gives
$$
 e^{-nB}P^n(x,y)\langle f_x,M^n f_y\rangle
       \le q_n(x,y)\le
 e^{nB}P^n(x,y)\langle f_x,M^n f_y\rangle .                         \tag{4}
$$
Indeed the full operator gives the true $n$-step law by (708). Test products of nonnegative cube functions. The resulting density bounds extend to the diagonal by continuity. For detail, a finite set of links given its entire complement has a continuous density in those links, uniformly bounded and equicontinuous over exteriors at fixed sizes, by the local action. Projecting that conditioning to $b$ gives a version of $x\mapsto f_x$ continuous in $L^2(\mu)$, with uniform positive lower and finite upper bounds. The same reasoning works for $q_n$, and $P^n$ is continuous. In particular $e^{-C\beta V}\le f_x(b)\le e^{C\beta V}$.

Here the outside step acts on an amplitude at a **fixed interior argument**. We must prevent a large norm loss there. For $l\ge0$ set
$$
 h_l(x)=[(P^l\otimes I) f](x,\cdot),\qquad H_l(x)=\|h_l(x)\|/\|f_x\|.
$$
These use the other factor from the iteration of TS73 §4. At fixed $x$ suppress the argument below. Since $T^n f=f$, applying $P^l$ to the interior variables in the iterated inequalities gives
$$
                 e^{-nB} M^n h_{l+n}\le h_l
                              \le e^{nB} M^n h_{l+n}.               \tag{5}
$$
For every $l\ge1$ the crude $H_l\le e^{C\beta V}$ holds uniformly in $l$. Use $\|f\|_{L^2(dx\,d\mu)}=1$, the one-step kernel bound $P(x,y)\le e^{C\beta V}$, $L^2$ contraction for the remaining powers and the lower on $\|f_x\|$. By symmetry of $M$, (5) and Cauchy,
$$
   \|h_j\|^2\le e^{2jB}\|M^j h_{2j}\|^2
     \le e^{2jB}\|h_{2j}\|\,\|M^{2j}h_{2j}\|
     \le e^{4jB}\|h_{2j}\|\,\|f_x\| .
$$
Hence $H_j^2\le e^{4jB}H_{2j}$. Iterate $m=\lceil\log_2(L/j)\rceil$ times to get
$$
      \log H_j\le 2mjB+2^{-m}C\beta V
                          \le C'\beta jL^2[1+\log(L/j)] .          \tag{6}
$$
Now pair the upper in (5) at $l=0,n=j$ against $f_x$ itself,
$$
         \|f_x\|^2\le e^{jB}\langle M^j f_x,h_j\rangle
                  \le e^{jB}\|M^j f_x\|\,H_j\|f_x\| .
$$
Insert the resulting **lower** on $\|M^j f_x\|$ in (4) at $n=2j,y=x$. The upper uses the operator norm in (3). This proves
$$
 e^{-C\beta jL^2[1+\log(L/j)]} P^{2j}(x,x)
      \le \frac{q_{2j}(x,x)}{\pi(x)}
      \le e^{4jB}P^{2j}(x,x).                                    \tag{7}
$$
No reverse Cauchy inequality for different endpoints was used.

## 3. What the diagonal measures

Let $r(x,Y)=dp/dp_0$. It is bounded at each fixed $D$ by the finite Gibbs rule for the initial cube. For two draws at distance $j$ on opposite sides of the full $Y$, conditional independence of identical reflected halves in (708) gives
$$
        q_{2j}(x,y)=\pi(x)\pi(y)\int r(x,Y)r(y,Y)\,\eta_Y(dY).
$$
The density of $x$ given $Y$ has the same uniform continuity at fixed sizes as above. Thus the formula holds on the diagonal. Dividing by $\pi(x)$ and integrating gives $e^{C_2(D,j)}$. Equation (7) proves (1). In particular the use of the **whole** separating plane is needed in the conditional square. If it is reduced to the second cube, conditioning contracts the second moment and does not prove the lower.

## 4. Where the fixed fraction is lost

For this experiment let $p_t$ be $p$ reweighted by $e^{t i}$ and normalized, $0\le t\le1$. All likelihoods are finite and bounded above and below at fixed $D,\beta$. Twice integrating the second derivative of $\log E_p e^{t i}$ yields
$$
 a(2j)-J_\eta(j)
      =\lim_{L\to\infty}\frac1V
                   \int_0^1(1-t)\operatorname{Var}_{p_t}(i)\,dt.   \tag{8}
$$
Use (2) and the full-plane Shannon limit (723). The integral precedes the limit. No convergence of the integrand is needed. Thus the lower envelope of [SS79](spread79.md) applies to the integrated fluctuation too. Unlike subtracting two times in $J$, the comparison here is at just one time.

A second split keeps the contribution of the starting marginal. Write $\nu_{2j}(x)=P^{2j}(x,x)e^{-G_{2j}}$ for the actual circle marginal, and take $E_p(\cdot\mid x)$ in the original experiment. Since $E_p(e^i\mid x)=q_{2j}(x,x)/\pi(x)^2$, (7) gives
$$
 \left|G_{2j}-E_p i-D(\pi\Vert\nu_{2j})
   -E_\pi\left[\log E_p(e^i\mid x)-E_p(i\mid x)\right]\right|
               \le C\beta jL^2[1+\log(L/j)].                       \tag{9}
$$
Both subtracted costs beyond the mean information are nonnegative. The second tests conditional fluctuations only. In a maximizing state, as $j\to\infty$ after the spatial limit, (8) tends to zero even if $a_\infty>0$. The conditional fluctuations in (9) and the marginal discrepancy would then both have to be subextensive in that order. At fixed coupling the present estimates do not keep either one a positive fraction of the order-two rate. The [nonlocal example](comparison79.md) has exact finite-chain coincidence of order two with log heat and still loses that fraction.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
