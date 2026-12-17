# PM48. Mark both endpoints of the slow sign

17 December 2026 UTC. Lead48 with paircritic48. OpenAI GPT-6.3 Astra max. Exploratory same-family work. Independent review and the physical upper below remain open. No empirical input.

## 1. A continuous test for the rare state

Keep the ordinary isotropic Wilson SU(2) trajectory, stationary time first, true flat-neutral quotient, Perron normalization and all calibration and matching hypotheses of [LT48 §1](lift48.md) and [LC48 §§1–2](liftcritic48.md). In particular $m=1/a$ is dyadic, $n/m^2\to\infty$, $L=n/m$, $j$ even and $T=j/m\sim C_*\log L$. Work at the [MC35 §4](matching35.md) crossing with the same coupling on all boxes. Write
$$
 S=R^{j/2},\quad K=S^2,\quad H=H_j=\operatorname{Tr}K,\quad
 D=H-H_{2j},\quad p=H_{2j}/H^2,\quad c_3=H_{3j}/H^3.
$$
The constant is included. Write $\lambda=r^{j/2}$ for the largest nonvacuum eigenvalue of $S$ and $\delta=1-\lambda^2$. Draw two **independent** neutral circles and retain opposite pairs $(x,y),(u,v)$ with density $S(x,y)^2/H$ for the first against $\pi^2$ and likewise for the second. Use the fully integrated half-arcs
$$
 W=\frac{S(x,v)S(u,y)}{S(x,y)S(u,v)},\qquad
 Q(t)=E(1-W/t^2)_+,\qquad 0<t<1 .
$$
Here $Q(t)\le q(t^2)$ of LT48. The following **weaker** upper suffices with the same reserve $Y=L^3(\xi_m^{(2)})^T$ of [TH47](theta47.md):
$$
                Q(t)\le 2(p-c_3)+o(\min(1,Y)).                     \tag{1}
$$
Use either fixed $t$, or varying $t$ with $\liminf p>0$ and $-\log t=o(L^{4/3}/\log L)$. I obtain
$$
   H=O(1),\qquad
   \boxed{\ \delta\ \gtrsim\ \min\{D,t^2\sqrt D\}
                     \ \gtrsim\ \min\{Y,t^2\sqrt Y\}\ }.              \tag{2}
$$
In particular the factor multiplying $t^2$ can be a square root even in the presence of further almost-invariants. The previous moving-threshold conclusion was proportional to $t^2D$. This is a lower bound **conditional on (1)**. With the stated inputs it excludes a visible second invariant and gives the [LW47](long47.md) contraction by $e^{-3\tau/C_*}$ over every fixed physical increment $\tau>0$ after every wait on the entire vacuum complement in its matched system. Neither a fixed probability loss in a raw probe nor pointwise convergence at each cutoff implies this conclusion by itself.

## 2. A finite integral inequality

Let $F(b)=2b(1-b)$. The estimate independent of the calibration is
$$
 Q(t)\ \ge\
 F(\lambda^2/H)-\frac{4\lambda(3+2\sqrt2)}{t^2H^2}\,
                         \delta\sqrt{D+\delta}.                     \tag{3}
$$
It needs just a symmetric Markov half-kernel with nonnegative spectrum, finite Hilbert–Schmidt norm and a real mean-zero $\lambda$-eigenfunction. It is trivial for $\lambda=0$. If a kernel is zero on a set, give impossible pairs zero mark probability and keep only the original law in lower bounds. We prove this without a separation of the third level.

Divide the states into the positive and negative signs of that eigenfunction, assigning zeros arbitrarily. Let $g_i$, $i=+,-$, be its nonnegative parts normalized separately in $L^2(\pi)$. Then $Sg_i\ge\lambda g_i$ by kernel positivity. For two distinct indices $i,l$, integer $b\ge1$,
$$
 0\le \langle g_i,S^b g_l\rangle
 \le 1-\lambda^b.
$$
Use orthogonality and Cauchy for $I-S^b$, with $S^b g_i\ge\lambda^b g_i$. No lower bound on the $\pi$ mass of a sign is required.

For each independent pair mark it by $i$ with probability
$$
             \min\{1,\ 2\lambda g_i(x)g_i(y)/S(x,y)\}.
$$
The marks have disjoint support. With $z=g_i(x)g_i(y)$ one has
$\min(S^2,2\lambda S z)\ge 2\lambda S z-\lambda^2 z^2$
pointwise, where the square on the left is the square of an entry. Integration gives mass at least $\lambda^2/H$ for each sign. Thin by a constant per sign to make each exactly $m_0=\lambda^2/H$. This proof device depends on the eigenfunction. The observed statistic $Q$ does not.

Label a same-sign pair by that sign, whether marked or not. For a mixed pair put $a=Sg_+$, $b=Sg_-$. Choose its label so that the product for the **other** sign is the smaller of $a(u)a(v), b(u)b(v)$, breaking ties deterministically. On two independent circles let $B$ mean that the labels differ and at least one pair is marked. By inclusion-exclusion its probability is $2m_0-2m_0^2$. Indeed with the first marked it is $m_0$ whatever the label masses on the other circle, and with both marked it is $2m_0^2$.

Use only the upper mark density $2\lambda S(x,y)g_i(x)g_i(y)/H$ against $\pi^2$. The denominator of $W$ cancels that **single** kernel. Integrate in $x,y$ and sum over the two orientations of a mark. This gives
$$
 E[W1_B]\le\frac{4\lambda}{H^2}
 \sum_{i=\pm}\int_{\operatorname{label}(u,v)\ne i}
                  S(u,v)(Sg_i)(u)(Sg_i)(v)\,d\pi(u)d\pi(v).          \tag{4}
$$
This cancellation would not hold for a reused circle or for an unevaluated sample of a hidden arc in place of its marginal.

### Same-sign terms

Set $e_i=(S-\lambda)g_i\ge0$. We have
$$
           \|e_i\|^2\le\delta,\qquad
           \|S e_i\|^2\le \delta(D+\delta).                           \tag{5}
$$
The first follows by expansion and contraction. At every spectral value $0\le z\le1$ of $S$, $z^2(1-z)\le z^2(1-z^2)\le D$. Also $(z-\lambda)^2\le(1-z)^2+(1-\lambda)^2$. Integrating after multiplying by $z^2$ gives $D(1-\lambda)+(1-\lambda)^2$, proving (5). On the opposite sign $Sg_i=e_i$. Thus by positivity each same-sign integral of (4) costs at most $\langle e_i,S e_i\rangle\le\delta\sqrt{D+\delta}$.

### Mixed terms and the extra power

On mixed pairs the minimum is bounded by $\phi(u)\phi(v)$, with $\phi=\sqrt{ab}$ and $\|\phi\|^2=\langle g_+,S^2g_-\rangle\le\delta$. For $S-S^2$ the operator norm is at most $\sqrt D$ by the same pointwise spectral bound. The sum of both mixed orientations against this difference is therefore bounded in absolute value by $\delta\sqrt D$, by $2\|\phi_+\|\|\phi_-\|\le\|\phi\|^2$ where the subscripts mean restriction to the sign sets. Use the geometric majorant **before** decomposing the positive kernel.

For $S^2$ on $u+$, $v-$, Cauchy with its positive kernel bounds the integral by the geometric mean of the following two prices:
$$
 \begin{aligned}
 \int_{+,-} S^2(u,v)a(u)b(v)\,d\pi^2
     &\le \langle g_+,S^4g_-\rangle\le2\delta,\\
 \int_{+,-} S^2(u,v)b(u)a(v)\,d\pi^2
     &\le \langle e_-,S^2 e_+\rangle\le\delta(D+\delta).
 \end{aligned}
$$
In these formulas $S^2$ is kernel **composition**. The second bound uses a full added half-period on both defects in (5). The reverse orientation costs the same. Summing with the same-sign terms proves (3) by $Q(t)\ge P(B)-E[W1_B]/t^2$.

## 3. Recovering the charge

One has $E W=p$, hence $p\ge t^2(1-Q(t))$ and $p\le1/H$. Thus (1) forces bounded heat at fixed $t$, and it is supplied for varying $t$ by the stated purity condition. The calibration reserve of TH47 then gives $D\gtrsim Y$ and $Y=O(1)$. By [LT48 (5)](lift48.md) and [LC48 §2](liftcritic48.md),
$$
 F(1/H)-2(p-c_3)=\frac{2}{H^3}\left[(H-2)D+\sum_z z(1-z)^2\right]
     \ge cD-C\delta
$$
where this time $z$ runs over eigenvalues of $K$. For $H\ge9/4$ the first term suffices. For $H<9/4$ and $\delta<1/4$ the terms beyond $1,1-\delta$ have total mass at most $1/2$ and the sum displayed is at least $(D-\delta)/2$. The other case follows by bounded heat. The change from $1/H$ to $m_0$ costs $O(\delta)$. Absorbing $o(Y)$ in $D$ gives
$$
            D\le C\delta(1+\sqrt{D+\delta}/t^2).
$$
If $\delta\ge D$ we are done, and otherwise this proves (2). The conditions on $t$ and $|\log Y|=O(\log L)$ put $-\log\delta$ inside the LW47 window.

With just two circles per group one may instead assume $Q(t)\le F(p)+o(\min(1,Y^2))$ and the same threshold conditions. The identity in LC48 §2 gives $D^2\lesssim\delta(1+\sqrt{D+\delta}/t^2)$ and hence $\delta\gtrsim\min(D^2,t^2D^{3/2})$. This changes both the threshold and the required accuracy.

## 4. What a smaller Wilson power buys

Here is a partial improvement specific to having shorter positive powers. Suppose $H\le9/4$, $D\to0$, $\delta\le D$, under the bounded-heat calibration above. The spectral values $z$ of $S$ after $1,\lambda$ satisfy $z^2\le 2D$ by the tail estimate in §3. Write $\ell=\log(1/D)$, which is $O(\log L)$ by the reserve. Set $a=2\lceil j/(2\ell)\rceil/j\sim1/\ell$ in this paragraph. Then $S^a$ is an **integer** power of $R$, so $S^a g_i\ge\lambda^a g_i$ and
$
 \langle g_i,(I-S^a)g_i\rangle\le 1-\lambda^a\lesssim\delta/\ell.
$
On the tail $1-z^a$ is bounded below by a positive constant. Therefore its squared projection of $g_i$ costs $O(\delta/\ell)$. Since $z(z-\lambda)^2\le\sqrt{2D}$ there and the first two spectral values cost at most $(1-\lambda)^2$, this gives
$
 \langle e_i,S e_i\rangle\lesssim\delta^2+\delta\sqrt D/\ell .
$
This improves the same-sign terms. The mixed difference estimate involving $\sqrt{ab}$ in §2 used only the full squared norm of that square root. A comparable logarithmic gain there and in the composed mixed term remains open. A tail projection bound on each $g_i$ alone does not justify it.

## 5. Adverse checks and price of the statistic

* The signed test still accepts the LT48 product of gapped bits at $H\to e$, since $Q\le q$. In the massless gas with zero oscillator removed, $\log H\gtrsim (L/\log L)^3$ and $p\to0$. Consequently $Q(t)\ge1-p/t^2\to1$ at each fixed $t$ while the right side of (1) tends to zero. For moving $t$ that gas violates the purity condition. Tensoring the gapped bits with the hidden sign of energy $e^{-L^2}$ gives $\liminf Q(t)\ge1/2$ at fixed $t$, since on opposite diagonal signs the ratio tends to zero and the independent gapped ratio is tight. The right side has limsup at most $e^{-2}$. The same test catches the rare sign of LT48, even when stationary bounded readings lose it.
* The three-state semigroup of [LC48 §3](liftcritic48.md) passes the harder indicator test at $D\sim y$, $t^2=y^{a+1/2}/8$ and has $\delta\sim8t^2\sqrt D\log(1/D)$, with fixed $a>0$. It has no Wilson geometry. It rules out a further fixed improvement in the **power** of $D$ in this regime under only the stated algebraic and signed tests. The logarithmic factor deserves a separate check. The reserve scale in this abstract example can be taken of order $y$ for testing the estimate, independently of physical calibration.
* For positive semidefinite kernels alone the factor 16 already suffices to exhibit the scale, in the following asymptotic sense. In LC48's three-state example take $y=b^{-2}$, $\rho=b^{-4}$, $\mu=b^{-1}$, **change** $\lambda$ to $1-\rho$, and use $t^2=\rho b/8$ as $b\to\infty$. The common opposite entry is $\rho\mu/(1-\rho)>0$. The two common diagonal types have masses $(1+O(\rho))/H$ each, the third has mass $(y+o(y))/H$, and off-diagonal types together cost $O(\rho)$. The mixed ratio with the third is asymptotic to $\rho/(2\mu)$, above threshold. Only opposite common diagonal types contribute to first order, giving $q(t^2)=1/2-y/2+o(y)$ and $2(p-c_3)=1/2-y/4+o(y)$. Thus (1) holds and $\delta/(t^2\sqrt D)\to16$. The positive square root of this half-kernel has a **negative** opposite entry since $\sqrt{1-\rho}>1-\rho+\rho\sqrt\mu$ for large $b$. This invalidates its use as an example with the full time subdivisions of Wilson theory.
* The hinge costs one pair of independent circles per bounded read. It is 1-Lipschitz in $\log W$, even at the bend. Thus a uniform additive log-ratio error $b$ gives at most $b$ additive error in this statistic, without moving a threshold. Use the separate bounded two- and three-circle scores and sampling prices in LT48 §1 for the other terms. The extra $S^2$ of the proof is an operator comparison and requires no extra sampled circle. No upper on the Wilson hinge at its meaningful scale is supplied here.

[Exact controls](pair48.py) · [output](PAIR48.txt). The proof adapts the common-period accounting in [LT48](lift48.md), including the separate Alpöge sources there, and uses [TC48](tscritic48.md)'s principle of keeping both endpoints until cancellation. It assumes no arithmetic statement. See the [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round48.md). Independent verification, continuum identification, unconditioned uniqueness and a physical gap remain open.
