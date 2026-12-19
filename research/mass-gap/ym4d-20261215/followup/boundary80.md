# BE80. Conditioning on just the starting exterior recovers the finite transfer

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof under [UP80 (2)](posterior80.md), [TS73 (5)–(6)](seam73.md), [OS80](step80.md) and the plane Markov property [two-slab][two] (708). Independent check pending.

## 1. Statement

Use the notation and hypotheses of [FC80](cubes80.md). Hold fixed $b$, the entire spatial exterior **on the initial plane only**. Under this conditional law the pair of finite readings at zero and $j$ has Haar density $q_{j,b}(x,y)$ with marginals $f_b(x)^2$ and $\tau_{j,b}(y)$, where $f_b(x)=f_x(b)$. Put
$$
       U_{j,b}(x,y)=\frac{q_{j,b}(x,y)}{f_b(x)\sqrt{\tau_{j,b}(y)}} .
$$
For every $a>0$, $1\le j\le L$ and fixed $\beta>0$ there is a set of $b$ of $\mu$-probability at least $1-e^{-aV}$ on which
$$
 \boxed{\displaystyle
    \sup_{x,y}\left|\log\frac{U_{j,b}(x,y)}{P^j(x,y)}\right|
       +\sup_y\left|\log\frac{\tau_{j,b}(y)}{f_b(y)^2}\right|
        \le C_{\beta,a} V \sqrt{\frac jL\log\frac{eL}j}.}           \tag{1}
$$
Consequently at **any** $j=o(L)$ the conditional order-two divergence
$$
             \log\int U_{j,b}^2\,dx\,dy=G_{2j}+o(V)               \tag{2}
$$
on this set. This holds for almost every realization along the whole sequence by summability, as well as for the expectation of the log. The latter uses the $O_\beta(V)$ bound from the finite Gibbs rule on the two cubes even given $b$. There is no optimizing choice of a second exterior. A mean of laws before taking the divergence is a different experiment.

## 2. Comparing the two factors at the same argument

Write $s_b(x)=(P^j f_b)(x)$, $r_b(x)=(M^j f_x)(b)$ using the positive semidefinite compression $M$ of UP80. In addition to (1) the method gives, with the same error scale, **both** $s_b(x)$ and $r_b(x)$ within that logarithmic error of $f_b(x)$, uniformly in $x$ on the good set. This is stronger than bounding just the norm of the second vector. We give details since the exterior has infinitely many links.

Suppress tensor identities and use $e^{-mB}P^m M^m f\le f\le e^{mB}P^m M^m f$ for each $m$. Set $h_m(x)=(P^m f)(x,\cdot)$. For every $n\ge4$ OS80 (2) at $k=2$ gives
$$
      P^{n+j}\ge e^{-C\beta V j/n}P^n
$$
pointwise. Insert this into $P^{n+j}M^n f$ and $P^n M^{n+j}f$, respectively. Thus almost surely,
$$
       s_b(x)\ge e^{-D} f_b(x),\qquad
       r_b(x)\le e^D f_b(x),\qquad
       D=(2n+j)B+C\beta Vj/n .                                    \tag{3}
$$
For the second estimate, first bound $r$ above by $e^{nB}P^nM^{n+j} f$, increase the interior power to $n+j$ paying the indicated cost, then use the fixed-vector comparison.

For the **other directions**, test with any nonnegative nonzero $w\in L^2(\mu)$. At fixed $x$ write $F=\langle w,f_x\rangle$, $S=\int w(b)s_b(x)d\mu$, $R=\int w(b)r_b(x)d\mu$ and $H=e^{C\beta V}\|w\|_2$. We have $\|h_m(x)\|_2\le e^{C\beta V}$ for $m\ge1$ by contraction and the last one-step kernel, and we take the same bound on $\|f_x\|_2$. OS80 (1) on the **exterior** gives
$$
 \begin{split}
   S &\le e^{nB}\langle w,M^n h_{n+j}(x)\rangle
     \le e^{nB}\left(e^{(n+j)B} F\right)^{n/(n+j)} H^{j/(n+j)},\\
   R &\ge e^{-nB}\langle w,M^{n+j} h_n(x)\rangle
     \ge e^{-nB}\left(e^{-nB} F\right)^{1+j/n} H^{-j/n}.
 \end{split}                                                       \tag{4}
$$
In the first line the longer pairing is at most $e^{(n+j)B} F$. In the second the shorter one is at least $e^{-nB}F$. No point mass was used as an exterior test. The comparisons for fixed $x$ follow first almost everywhere in $x$, then by continuity in $L^2(\mu)$.

Take $w$ the indicator of an event of probability $p>0$. Since $F\ge p e^{-C\beta V}$,
$$
      \log(S/F),\ \log(F/R)
           \le (2n+j)B+\frac jn(C'\beta V+\tfrac12\log(1/p)).      \tag{5}
$$
In particular these upper bounds apply to a bad event itself. This use of the probability in (5) is necessary. There is no uniform lower bound on probabilities of arbitrary exterior events.

## 3. Uniformity and the true marginals

For clarity about versions, use the maximum of the SU(2) chordal distances over the $3V$ links. The finite Gibbs formula gives a $C\beta V$ log Lipschitz bound for $f_b(x)$, uniformly outside a null set. Indeed each affected plaquette contributes a bounded multiple of $\beta$ times the sum of changes of its links, and averaging positive conditional densities preserves both ratio inequalities. The same bound holds for $s$ by the last step of $P$ and for $r$ by order preservation of $M^j$. For the latter take a countable dense set first and then continuous extension, using also (5) to exclude a zero on a positive-measure set at any one chosen point. This gives the $L^2$ versions by continuity. For $q_{j,b}$ one can use the finite two-cube Gibbs bound conditioned down to $b$.

Set $\delta=j/L$, $h=\log(e/\delta)$. A $\delta$-net has size at most $\exp(C V h)$ by covering the compact group in four real coordinates separately on each link. Let $n=\lceil 4\sqrt{j L h}\rceil$. At one net point apply (5) separately where $s/f$ or $f/r$ exceeds the exponential of the right side of (5) evaluated at $p_0=\exp[-(a+C h+2)V]$, increasing $C$ for the net. Each such event has probability at most $p_0$. Otherwise its average ratio would exceed the permissible bound, testing with its indicator. Union over the net and use (3). The net interpolation adds at most $C\beta V\delta$ to the log errors. All costs together are bounded by $C_{\beta,a}V\sqrt{\delta h}$ with exception probability at most $e^{-aV}$.

Finally disintegrate the iterated comparison UP80 (2) at the starting exterior, reinserting the original two amplitudes and integrating out the second exterior. It gives
$$
 e^{-jB} f_b(x)P^j(x,y)r_b(y)
   \le q_{j,b}(x,y)\le e^{jB} f_b(x)P^j(x,y)r_b(y).               \tag{6}
$$
For example test also against an indicator of the starting exterior and then use a countable generating class of rectangles. The bounds extend by continuity. Integrating $x$ gives $\tau_{j,b}(y)$ between $e^{\pm jB}s_b(y)r_b(y)$. Therefore $U_{j,b}/P^j$ lies between $e^{\pm 3jB/2}\sqrt{r_b(y)/s_b(y)}$. This proves (1) and (2) with **both** true marginals. It also gives for all $x$ on the good set
$$
 \left|\log \frac{\int q_{j,b}(x,y)^2/\tau_{j,b}(y)\,dy}
                        {f_b(x)^2 P^{2j}(x,x)}\right|
       \le C_{\beta,a}V\sqrt{\delta h}.
$$

## 4. The remaining loss

In particular the start-conditioned chain is approximately the periodic transfer with end factors $f_b$ at both ends in log density per spatial base. But when $b$ is forgotten the end factors are averaged **together**. The result involves the overlap of two different posterior vectors. Even a pointwise estimate for $U_{j,b}$ cannot justify replacing this overlap by one. The conditioning in (2) is why (2) is compatible with the possible loss in FC80.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
