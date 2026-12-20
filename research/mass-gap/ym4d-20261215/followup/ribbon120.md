# RB120. Thin spatial rectangles under a returning Wilson boundary

20 December 2026 UTC. Working argument on [TH120 §§1–3](theta120.md), [PF115 §2](prefix115.md) and [RC55 §3](rare55.md). Independent verification open. For the true isotropic SU(2) transfer, the cost in the exponent for a fixed rank-$k$ noisy linear reading improves from $C k\sqrt\beta$ to $C k\beta^{1/3}$ when the lengths below fit. No lower uniform in the number of readings follows.

## 1. A strip tilt in one time step

Use the ordinary four-dimensional path and physical transfer $R$ of TH120 with true top one, Haar probability, both spatial halves and all temporal transports. Let $\beta\ge2$ and $s$ dyadic, $s\ge 8$, $s\ge\log(2+\beta)$. For any spatial $1\times l$ rectangle, $1\le l\le \min(s/4,\beta^{1/3})$, write $D$ for its holonomy, $Z=\sqrt{\beta/l}\,|1-D|$ and $M$ for multiplication on a row. We claim
$$
                         \|M_{\exp(c Z)}R\|\le C.                    \tag{1}
$$
All constants are absolute. The same holds after neutral projection, since the mark is invariant under all flat flips. Merely taking the expectation of the rectangle on an ordinary periodic lattice would not suffice for an arbitrary returning endpoint.

**Reading transported plaquettes.** Use the short direction as transfer axis temporarily. Take temporal gauge there, with the seam off the marked crossing. Write $x_j,y_j$, $1\le j\le l$, for the parallel edges along the bottom and top. Put
$$
 P_j=x_1\cdots x_{j-1},\quad D_j=P_j(x_j y_j^{-1})P_j^{-1},\quad
 A=\sqrt{\beta/l}\sum_j \operatorname{Im} D_j .
$$
Use these formulas with parallel transport along the short edges before gauge fixing. The vector rotates at the strip root, so $|A|$ is a gauge-invariant mark on one original spatial row. With the appropriate orientation $D=D_l\cdots D_1$. Expanding the product to first order with integral remainder, or telescoping and bounding each prefix by its sum of chord lengths, gives
$$
 Z\le |A| + C\sqrt{\beta/l}\,l \sum_j|D_j-1|^2
 \le |A|+C\sqrt{l^3/\beta}\ l^{-1}\sum_j \beta(1-\operatorname{Re}D_j). \tag{2}
$$
The real parts of the linear terms obey the same error bound.

On the ordinary $s^3\times N$ torus, $N$ dyadic tending to infinity, repeat this mark at all physical times $t$. We will show
$$
 E\exp\left(c_1\sum_t |A_t|\right)\le e^{C N}.                       \tag{3}
$$
For each $t$ take six choices of signed unit coordinate vector $v_t$, so a sum over $6^N$ choices bounds the left by the corresponding sums with $c_1|A_t|$ replaced by $a v_t\cdot A_t$, $a=\sqrt3 c_1$. In the transfer along the short direction the $N$ lines of length $l$ are disjoint, on **one crossing**. Keep a separate unaveraged root for each line. Use the shift of PF115 §2 on this crossing, with each edge rotated on the left by
$$
            \exp\big(\pm a\,\operatorname{Ad}_{P_j^{-1}}v_t/\sqrt{\beta l}\big)
$$
using the sign giving the desired linear term. If $K$ is the unprojected temporal Gaussian chord factor, $g=K(Wx,y)/K(x,y)$ and $g_2=K(Wx,Wy)/K(x,y)$, Taylor gives $\log g\ge a\sum_t v_t\cdot A_t-Na^2/2$. For the second ratio set $z_j=\sqrt{\beta}|x_j-y_j|$. The change of the shifted chord after a common rotation is removed has norm at most
$C a(\beta\sqrt l)^{-1}\sum_{i<j}z_i$ by telescoping the path. Dropping the negative square in the log ratio and using $2z_i z_j\le z_i^2+z_j^2$ gives
$$
                  g_2\le\exp\left(w\sum_{t,j}z_{tj}^2\right),
          \qquad w=C_0 a\sqrt{l/\beta}\le1/24 .
$$
Take $a>0$ sufficiently small. In particular $lw\le C$ under the length hypothesis. No common root path between different times is charged.

For detail let $U$ be the unprojected transfer in this spatial axis with its two magnetic halves, $P$ the vertex average and $P_*$ the average omitting precisely the $N$ roots. The tilted kernels $U_g,U_{g_2}$ commute with $P_*$ by equivariance fixing the roots. The single modified trace has all remaining $s-1$ factors $PU$, so insert $P_*$ at the marked crossing. Schatten Hölder and the exponential Gram factorization in PF115 §2 give
$$
 E g\le\frac{\|P_* U_g\|_s}{\|PU\|_s}
 \le\frac{\|P_* U_{g_2}\|_s^{1/2}\|P_* U\|_s^{1/2}}{\|PU\|_s}.
$$
Indeed the shifted and unshifted features give a mixed product and two positive Gram products. On taking $s$th powers of the latter norms the trace is a positive integral. Dominate the shifted factors pointwise by reducing the crossing couplings on the indicated lines to $\beta(1-2w)$ on **every** repeated sheet. For this invariant kernel the missing root averages fix $N$ holonomies. The ratio to the trace including those averages is at most $(C\beta^{3/2})^N$. Each holonomy uses a disjoint column and one last link with conditional Haar density at most $C\beta^{3/2}$ by its six staples. The bound persists after conditioning on the other columns, by averaging the single-link conditional bound. The unrestricted changed trace divided by the original costs at most $\exp[C s N l w]$ by RC55 §3 on the indicated orientation, using Hölder to scale the half-coupling reduction by $4w$. The finite-volume term $6\log\beta/(Ns^3)$ in its constant is bounded here. The unshifted comparison costs just the root price. Thus
$$
                  \log E g\le C N(lw+\log(2+\beta)/s)\le C N .
$$
This proves (3) with the cost for the choices of $v_t$ included.

Use (2), (3), Cauchy and RC55 §3 again on the $Nl$ faces with reduction of order $1/l$. For sufficiently small absolute $c$,
$$
      \frac{\operatorname{Tr}[(M_{e^{cZ}} R M_{e^{cZ}})^N]}
           {\operatorname{Tr}R^N}
           = E e^{2c\sum_t Z_t}\le e^{C N}.
$$
Now return to physical time and take $N$th roots at fixed $\beta,s,l$. The top of $R$ is one. The positive marked transfer therefore has norm at most $e^C$. Since $R^2\preceq R$, this also bounds the square of the norm in (1). The repeated marks were paid on one torus. No sampling independence in time was assumed.

## 2. Arbitrary open boundaries and the rank price

Use TH120's one-bond self-law with $b_1=\langle f,R f\rangle\ge1/2$ for a unit nonnegative invariant endpoint $f$. By (1) and Cauchy,
$$
 E_{Q_f} e^{c Z}=\langle f,M_{e^{cZ}}R f\rangle/b_1\le 2C,
 \qquad E_{Q_f}|1-D|^2\le C l/\beta.                               \tag{4}
$$
Take $1\le b\le\min(s/8,\beta^{1/3})$. The two coordinate paths used for each difference of adjacent Gaussian sections in TH120 (7) differ by at most two strips of length at most $b$, up to conjugations and cancellations. Indeed commute the extra edge through each earlier straight run before combining it with the run along its own axis. Both orientations of a strip have (4). By the squared triangle inequality, in TH120 (7) we can use $C(b^{-2}+b/\beta)$. The common final Haar rotations and Gaussian affinity calculation there now give
$$
 1-\min(a_H,a_{H^c})\ge c'\exp[-C' k(\beta/b^2+b)]                    \tag{5}
$$
for **every** fixed rank-$k$ linear reading followed by an arbitrary measurable decision. The claim includes the neutral version with its own top predictions. Choose $b\asymp\beta^{1/3}$ if it fits. If $\beta\asymp\log m$ this excludes both losses being $O(m^{-1})$ whenever $k=o((\log m)^{2/3})$. That running is a benchmark, not established by this argument.

For TH120 (8) a further price is needed. In its notation put $\ell=L^{-1}\log(1/(b_f b_g))$. Then
$$
 \frac1L\sum_{i<L}F_i(D_i)\ge
 \exp[-C k(\beta/b^2+b+\ell\sqrt{\beta b})] .                         \tag{6}
$$
To see this, maximize the expected squared chord separately at each position over all strips with length at most $b$. For each choice put $X=\sqrt{\beta/b}|1-D|$, so $X\le Z$ and $X\le 2\sqrt{\beta/b}$. At $u=c\sqrt{b/\beta}/4$ we have $e^{u X^2}\le1+C u e^{cX}$ by the mean value theorem. Positivity of the kernel and (1) yield $\|M_{e^{u X^2}} R\|\le1+C u$. Multiply the $L$ norms with each chosen strip at its own incoming row. Jensen gives
$$
 L^{-1}\sum_{i<L} E_{Q_f}X_i^2\le C+(u L)^{-1}\log(1/b_f).
$$
Use the same argument for $g$. This replaces the strip errors in the gauge construction by $C[b/\beta+\ell\sqrt{b/\beta}]$ on average. The mixed square errors cost $C(1+\ell)/\beta$ by TH120 §3. Apply the affinity argument and Jensen as there, proving (6). On the TH119 qualifying events at polynomial coupling, $L\gtrsim m$, $\ell=O((\log m)/L)$, this retains the $O(k\beta^{1/3})$ exponent whenever $\beta^{1/3}\log m=O(L)$ and the strips fit. This does not justify replacing the full affinity by a projected one in the opposite direction.

**Decision.** The gain uses the load of the straight paths before taking a product of traces. For a longer path the proof pays $l^{3/2}/\sqrt\beta$ per repetition. Even eliminating that price would leave the aggregate rank problem. A decision encoding a sign jointly across many links survives the present exclusion. Next test whether a low-loss decision can be localized by its conditional influence, charging the approximation error relative to the smaller of its two losses. No bound on that error or the full physical gap is claimed. [Finite tests](ribbon120.py) check the ordered products, shift load, scale powers and the returning-boundary comparison.
