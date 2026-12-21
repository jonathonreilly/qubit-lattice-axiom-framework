# MC141. A volume factor in the lower bound on the orientation defect

21 December 2026 UTC. Working proof on [CQ111 §§1–3](calibrate111.md), [NF138 (1)](match138.md), [FX138 §§1–3](flux138.md), [the two orientations](orientation141.md) and [CR141 §§2–3](critic141.md). Independent verification remains open. The estimate applies at the actual first finite Wilson crossing without assuming that any heat test succeeds.

Use pure isotropic Wilson SU(2) in four dimensions, probability Haar, face cost $\beta(1-\operatorname{ReTr}U_p/2)$, ordinary transfers with both spatial halves, temporal links and vertex projection. Take dyadic $m$, spacing $1/m$, $s=m^{12}$, the ordinary $s^4$ probability $P$ and precisely the coupling and fixed $0<\delta<10^{-6},0<\xi<1/4,0<\epsilon<\delta/100$ of CQ111 (5). At that coupling let $r$ be [the defect (1)](orientation141.md) at period $M$ and spatial side $2M$. Put
$$
 k=\lceil12/\xi\rceil,\quad L=1-1/(10k^2),\quad d=(2-\epsilon)\delta,\quad
 b(z)=z^{17/16}(1-z)\left(\int_0^1 z^{\xi u/4}\,du\right)^2.
$$
Let $z_*$ solve $b(z_*)=d/L$ in $(0,e^{-8})$, and set $G=-\tfrac14\log z_*>2$. The root exists uniquely by monotonicity there and $b(e^{-8})\ge e^{-9.5}(1-e^{-8})>d/L$.

**Claim.** There exist $c>0,T_0,m_0$ depending only on the fixed calibration inputs and comparison constants such that for every dyadic $m\ge m_0$ and integer $M$ in the indicated range,
$$
 \boxed{\qquad r\ge c T^3 e^{-GT},\qquad T=M/m,\qquad T_0\le T\le m^{11}/4 .\qquad}   \tag{1}
$$
The factor $L$ strictly decreases the exponent compared with using time smoothing alone. The intervals may grow here. For a sufficient test of a physical gap they should still be fixed as in the two-orientation argument.

## 1. What a small defect gives at two different sizes

If $r>e^{-2T}$ then (1) holds for sufficiently large $T$, since $G>2$. Throughout the proof of the other case suppose $r\le e^{-2T}$. All subsequent assertions concern this case, increasing $m_0,T_0$ by fixed amounts when necessary.

By the two-orientation bound (2), on $N=2M$ one of the two unit-coefficient sums has excess $u_M\le 8e^{-2T}$ at $M$. Choose that sum for all enlargements. Its list contains the full ordinary neutral spectrum. Keep the initial logarithm in the second row of CR141. The numerator of the rate there is at least
$$
             2T-\log8-3.767(1+1/M)\ge T .
$$
Hence at every side $l\ge N$ the centered ordinary neutral norm per step is at most $e^{-1/m}$. Also $u(t;(2t)^3)\le e^{-t/m}$ for every $t\ge M$ and these excesses never increase.

Write $\mu$ for the unique translation-invariant Gibbs law from CR141 at this coupling and $\pi_l$ for the stationary cylinder of spatial side $l$. Existence and uniqueness use the growing cubes at fixed cutoff. At side $N$ itself the pressure bound in CR141 §3 is at most $58 u_M$ in units of $N^4$, using monotonicity of the excesses at all doubling steps. Thus [NF138 (1)](match138.md) on any open half-cell gives
$$
  \|\mu-\pi_N\|_{\rm TV}\le\sqrt{59u_M/2}+2u_M\le32 e^{-T}          \tag{2}
$$
on its restricted records. At side $s$ we have $s/4\ge M$, so the same proof gives $O(e^{-s/(2m)})$ in units of $s^4$ for the pressure correction and $O(e^{-s/(4m)})$ for the neutral excess at $s/4$ throughout $[s,2s]^3$. Apply NF138 and FX138 there with parameter $e^{-s/(8m)}$ to get
$$
                 \|P-\mu\|_{\rm TV}\le C e^{-c_1 m^{11}}              \tag{3}
$$
on each open half-cell. FX138 permits the charged alternative. Only absolute errors on bounded marks are used. All constants are uniform in $T$ in this range.

In $\mu$, for two bounded contractibly supported gauge-invariant marks separated by $j$ empty transfer steps along any axis,
$$
             |\operatorname{Cov}_\mu(f,g)|\le
                 \|f\|_\infty\|g\|_\infty e^{-j/m}.                 \tag{4}
$$
Indeed read that axis as time in growing stationary cylinders. An insertion of a bounded mark has norm at most its supremum by domination by the unmarked kernel. The boundary vectors from the Perron vector are neutral since a simultaneous cut flip can be moved outside the support by vertex gauges. The covariance removes the intervening Perron projection. Apply the centered bound and send the spatial cube to infinity at fixed $m$ and fixed placements, using NF138. Uniqueness gives the same law in every orientation and reflection.

## 2. The crossing and the spatial smoothing loss

For clarity, the population calibration uses the unit spatial box and time window $[1/8,9/8]$ of CQ111. A mark $Q$ is a real gauge-invariant reading $|f|\le1$ times the indicator that every plaquette of its box has nonnegative half trace. Let $F$ average translates of $Q$ by displacements in $\{0,\dots,w\}^4$, $w=\lfloor\xi m\rfloor$. Put
$$
       D(F)=(\Theta F)(\tau_{4m}F-\tau_{8m}F)
$$
with reflection at zero and forward translation. In CQ111, $Y(F)$ is the average over the sixteen reflected half-cell images of spatial arrays of $D(F)$, each with $J^3$ entries at stride $32m$, $J=\lfloor s/(64m)\rfloor$. The function $\Phi$ is zero up to $\delta$, affine up to $2\delta$ and one thereafter. Choose a reading at each $m$ within $1/m$ of $\sup_f E_P\Phi(Y(F))=1-\epsilon$. No optimizer or simultaneous event over the function class is needed.

For any one image the variance of its average under $\mu$ is $O(J^{-3})$. At grid separation $a$ in maximum norm, (4) costs at most $4e^{-32(a-1)}$ for $a\ge1$, with $O((1+a)^2)$ neighbors at each distance. The mean is $\mu D(F)$ by the symmetries. Apply (3) to the bounded squared deviation for each image separately, then convexity for their average. The Lipschitz constant $1/\delta$ of $\Phi$ gives
$$
                     \mu D(F)=d+o_m(1)                             \tag{5}
$$
uniformly in the small-defect case, since the limiting value of $\Phi$ is strictly inside its affine range. This variance argument also explains the use of the exact crossing level instead of the weaker mean guarantee.

Retract $Q$ by $\ell=m/8-1$ steps toward the time wall, leaving its support in the future. Write $H$ for its spatial average over $\{0,\dots,w\}^3$ after retraction, without time averaging. Then
$$
   \operatorname{Var}_{\pi_N}H\le L'=1-1/(7k^2)<L.                  \tag{6}
$$
To see the strict saving, in raw $L^2(\mu)$ center the retracted $Q$ to obtain $v$ of squared norm $V\le1$. For the difference $a$ of two independent uniform spatial displacements in the averaging cube, $|a_1|\ge \xi m/2$ with probability $p_m\ge1/5$ for large $m$, by the elementary triangular difference law. On this event translating by $ka$ separates the boxes by at least $3m$ empty steps along the first axis. Thus $|\langle v,U_{ka}v\rangle|\le e^{-3}$ by (4) on the original uncentered marks. Telescoping the unitary translations gives
$$
   V-\operatorname{Re}\langle v,U_a v\rangle
       \ge k^{-2}(V-\operatorname{Re}\langle v,U_{ka}v\rangle).
$$
Outside the event the left side is nonnegative. Averaging shows
$\operatorname{Var}_\mu H\le(1-p_m/k^2)V+p_m e^{-3}/k^2\le1-1/(6k^2)$.
Equation (2) changes the variance by at most $192 e^{-T}$, proving (6) for large $T_0$.

## 3. A finite spectral lower bound for one reading

Let $R$ be the ordinary transfer on $N^3$ divided by its ordinary Perron value and use stationary row coordinates. Let $v_0$ be the centered conditional expectation of $H$ given the separating row under $\pi_N$. It is neutral and $\|v_0\|^2\le L'$ by (6). The spectral measure $\nu$ on $v_0$ of $z=R^{4m}$ is supported in $[0,e^{-4}]$. The centered vector of $F$ is
$R^\ell(w+1)^{-1}\sum_{j=0}^w R^j v_0$ by the stationary Markov rule. The constant component cancels in $D(F)$. Consequently
$$
 \pi_N D(F)=\int z^{1+\ell/(2m)}(1-z)
       \left((w+1)^{-1}\sum_{j=0}^w z^{j/(4m)}\right)^2\,d\nu(z).
$$
The multiplier converges uniformly to $b$ by ordinary Riemann sums away from zero and the leading factor $z$ near zero. Equation (2) applies to the entire contrast for large $T_0$ since its widths are bounded in physical units. By (5), increasing $m_0,T_0$ uniformly if needed,
$$
                \int b(z)\,d\nu(z)> L'd/L=L' b(z_*).               \tag{7}
$$
Here the fixed slack $d(1-L'/L)>0$ absorbs both $o_m(1)$ and $128 e^{-T}$. This happens before raising anything to a growing power.

Put $p=T/4\ge3$. The function $y\mapsto b(y^{1/p})$ is increasing and concave for $0\le y\le e^{-4p}$. Indeed it averages $y^{a/p}(1-y^{1/p})$ for $a=17/16+\xi(u+v)/4$ with $u,v\in[0,1]$. Each second derivative is nonpositive for $y^{1/p}\le a(p-a)/((a+1)(p-a-1))$, whose right side exceeds $1/2$. Monotonicity follows from $y^{1/p}\le a/(a+1)$. Pad $\nu$ to mass $L'$ at zero and apply Jensen to $y=z^p$. Equation (7) yields
$$
                     \langle v_0,R^M v_0\rangle
                    \ge L' z_*^p=L'e^{-GT}.                         \tag{8}
$$

## 4. How many translates must be paid for

Take a spatial grid with stride $4m$ and $\lfloor N/(16m)\rfloor$ sites per axis. Place its translated $H$ marks and their time reflections together strictly within an open half-cell, translating the time wall with them if necessary. Let $v_x$ be the corresponding centered row vectors. Their Gram entries are the covariances in $\pi_N$ of the reflected mark at $x$ and the unreflected one at $y$. At grid distance $a\ge1$, (2) and (4) bound the absolute value by $e^{-a}+192 e^{-T}$, since the support width per axis is at most $2m$ and the empty separation is at least $am$. The diagonal is bounded by one. Hence every absolute row sum is at most
$$
              C_0+C_1 T^3 e^{-T}\le C_2
$$
with absolute constants. The same norm bound holds for $\sum_x |v_x\rangle\langle v_x|$ by equality of its nonzero spectrum with that of the Gram matrix. This operator is supported on the centered neutral space. Taking its trace against $R^M$, using translation covariance and (8), gives
$$
 C_2\left(\operatorname{Tr}P_0 R^M-1\right)
      \ge \sum_x \langle v_x,R^M v_x\rangle
      \ge \lfloor T/8\rfloor^3 L'e^{-GT}.
$$
The orientation identity (4) there gives $r\ge\operatorname{Tr}P_0 R^M-1$, proving (1). Without centering the diagonal return could come entirely from the vacuum. If all translated vectors coincide, their absolute Gram row sums grow like the grid volume and the claimed gain disappears. A single common bit obeys that adverse pattern and violates (4) at large separation.

**Decision.** Any upper sought at the finite crossing must allow this lower, including the volume factor and spatial smoothing. It still permits a sufficiently small positive defect at a long fixed physical period. The needed upper, total matching and identification with interacting Yang–Mills fields remain open. [Exact controls](motion141c.py) test the variance saving, Jensen domain, volume bound and common-bit failure. This develops the spatial-translation argument of [GA30](activation30.md) using a single second moment after a small defect already enforces exponential spatial decay. Targeted main and open-PR searches for Wilson Bessel translates and exponential clustering multiplicity and a literature search on translated local states and thermal lower bounds supplied no additional input used here.
