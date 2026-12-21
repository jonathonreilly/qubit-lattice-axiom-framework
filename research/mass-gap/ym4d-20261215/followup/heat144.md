# HV144. Neutral Wilson log heat from simultaneous slab readings

21 December 2026 UTC. Working proof given [RB143i](blocking143i.md) and the representation estimates of [GL143i](gaussian143i.md), including their November source inputs. No formal replay or independent verification. Two independent Wilson systems serve as a comparison law. All spatial readings within either system can be dependent. The result gives a volume-order obstruction beyond the single vector of [MS143i](signal143i.md).

## 1. Result and orders

Use pure isotropic four-dimensional SU(2) Wilson, probability Haar, cost $\beta(1-\operatorname{ReTr} U_p/2)$ per positive face. On spatial cube side $s$ take the ordinary transfer with both spatial half weights, integrated time links, physical vertex projection and division by its own Perron value $\lambda_s$. Write $R_s$ for this transfer, $P_0$ for the projection onto the eight flat-flip invariants and
$$
 g_s(v)=\log\operatorname{Tr}R_s^v,\qquad
 g_s^0(v)=\log\operatorname{Tr}P_0 R_s^v,\qquad
 \kappa=11/(3\pi^2).
$$
For each $\eta>0$ there are $c_\eta>0$ and $v_\eta$ such that for all integers $v\ge v_\eta$, all $\beta\ge(\kappa+\eta)\log v$ and all integers $s>v$,
$$
 \boxed{\quad g_s(v)\ \ge\ c_\eta(s/v-1)^3,\qquad
          g_s^0(v)\ \ge\ c_\eta(s/v-1)^3-\log 8.\quad}              \tag{1}
$$
Also for the ordinary pressure $p_\beta(v)$ of [TH142 §1](pressure142.md), taking space first at each $\beta,v$,
$$
              v[p_\beta(v)-p_\beta(2v)]\ \ge\ c_\eta/(2v^3).         \tag{2}
$$
The positive constant is not evaluated. No assumption of a heat seed, coupling monotonicity, unique infinite-volume law, matching, empirical running or mass gap enters.

First use very large auxiliary volumes. Their small seam cost is essential. Then use the ordinary crossed inequality to return to **every** cube. This avoids an upper restriction on how fast $\beta$ can grow.

## 2. Readings and their joint exponential moment

Take arbitrary sequences $v\to\infty$ and $\beta$ as stated. Choose $r=L^{\lfloor\log_L v\rfloor}$ by RB143i at this $\eta$, so $r\le v<Lr$. First take $s$ along any sequence with $\beta r^4/s\to0$. Fix an integer $b_0>C_J+3$ for the support radius in coarse units, and a fixed even integer $B>2b_0+2$.

Use an auxiliary fine four-torus of side $rP$. Choose $P$ divisible by $s,2B$ and every possible Gaussian tile size $\lceil\log^5 b\rceil$ in the allowed coefficient range of RB143i (the finite list of integer sizes, since $b$ need not be known beforehand). It may be arbitrarily large at this cutoff. Require $\log\operatorname{Tr}R_s^{rP}\le1$. This is allowed since the finite ordinary transfer has a simple top, spectrum in $[0,1]$ and a trace-class square. The coarse kinetic data can depend on this choice throughout.

Take the time-even fine reading $F$ of [MS143i §1](signal143i.md), the conditional mean of $X=\exp(-b|\operatorname{Im}U_{12}|^2)$ on one spatial coarse face, and put $f=F-\mu$, $\mu=(1+2\mathcal G_{12,12}(0))^{-3/2}$ from its one-face Gaussian law. Use its fixed local formula also on the stationary $s$-cylinder. By MS143i (1)–(2) and its stationary-cylinder comparison there are a fixed integer $k>2b_0+L+2$ and $d>0$ with
$$
                \mathbb E_{\rm stat} f\,\tau_{kr} f\ \ge d            \tag{3}
$$
eventually. Indeed the covariance alone suffices. The separated randomizations are conditionally independent. Keep $k$ fixed before the limit.

Even the precise Fourier asymptotic there can be avoided. Allow a bounded extra spatial shift on the second face. If no fixed finite set of such spacetime offsets gave a uniform positive maximum of the Gaussian covariances, take a uniformly converging subsequence of the kinetic symbols by GL143i (5) and their common smoothness. The $12,12$ Gaussian curl multiplier converges off zero and is uniformly bounded. Its limiting Fourier coefficients would vanish at all spatial displacements and all time lags $|k|>2b_0+L+2$, since the covariance of the exponential readings is strictly positive for every nonzero curl coefficient. For almost every fixed spatial momentum the time symbol would be a trigonometric polynomial of bounded degree, hence uniformly Lipschitz by the coefficient bound. Continuity away from zero extends this estimate to every nonzero spatial momentum. But at spatial momentum $(z,0,0)$ comparing time frequencies $0,z$ gives limits $1,1/2$ as $z\to0$ by $K(0)=I$ and the curl projection. This is impossible. A spatial translation of the later cylinder leaves the independent comparison law below unchanged.

Let $\Lambda$ be a rectangular array of spatial centers of mesh $r$, with $\lfloor s/r\rfloor-2b_0-6$ positions on each axis. Denote by $Q$ two independent stationary cylinders and write
$$
         H=\sum_{x\in\Lambda} f_x^{(1)}f_x^{(2)}.
$$
Here $f_x$ is the same mark translated to spatial site $x$ at time zero. For each fixed $|h|\le1$ we claim
$$
        \log\mathbb E_Q e^{hH}
           \le (s/r)^3 [C_B h^2+o(1)].                              \tag{4}
$$
The following details matter because a one-site Gaussian comparison alone would not justify (4).

**Masked two-copy bound on the auxiliary torus.** For two independent blocked outputs on that torus and any deterministic mask $0\le a_z\le1$, one has
$$
 \log\mathbb E\exp\left(h\sum_z a_z(X_z^{(1)}-\mu)(X_z^{(2)}-\mu)\right)
       \le P^4[Ch^2+o(1)].                                           \tag{5}
$$
Here is the extension of GL143i §§3–5. Pair the two copies' tiles. When both are good extend both charts to Gaussian space as in (6) there. If either is bad, bound the tilt in that tile by $e^{q^4}$, discard the nonnegative local costs except for one bad-face price and integrate both Haar copies, where $q=\lceil\log^5 b\rceil$. The ratio of this error to the two good Gaussian factors is at most $3\exp[-c b t_{\rm clip}^2+O(q^4\log b)]$ by that proof, tending to zero. The lower normalizer is squared. The Gaussian tile statistic is Lipschitz with constant $C q^2$ in the joint standard normals by bounded derivatives, the norm bound for the curl covariance and bounded overlap. Its mean per site tends to zero uniformly over masks after averaging. Indeed the mean of each centered product is the square of the one-copy mean error, bounded by its absolute value, whose average tends to zero by the trace-norm comparison of GL143i §5. Omitted tile faces cost $O(P^4/q)$. Gaussian concentration there gives (5). By Jensen conditional on the two fine inputs, the same upper holds replacing the factors by $f_z^{(j)}$ on their fine neighborhoods at $rz$. This step uses independence **between** copies and no independence between marks of one copy.

**From four dimensions to a time slab.** Tile each fine torus spatially by $J^3=(rP/s)^3$ independent periodic cylinders of spatial side $s$ and temporal period $rP$. Their log density relative to the original torus is bounded above by $O(\beta (rP)^4/s)=o(P^4)$, counting changed faces and both normalizers as in GL143i §6. In each spatial tile use a translated copy of $\Lambda$ on the global coarse grid and away from joins by more than $b_0r$. The discarded margin permits any residue of the join modulo $r$. Mark only times separated by $Br$, centered in consecutive slabs. This is an allowed mask in (5). Each cylinder pair gives the same integral by translation invariance.

Let $A_h$ denote the two-copy transfer through one such slab with insertion $e^{hH}$, divided by $\lambda_s^{2Br}$. It is self-adjoint by time reflection, and Hilbert–Schmidt by bounded insertion on this finite box. For $N=P/B$ even and the unit two-copy Perron vector $\Omega_2$,
$$
  (\mathbb E_Q e^{hH})^N=\langle\Omega_2,A_h\Omega_2\rangle^N
                \le \operatorname{Tr} A_h^N.
$$
This uses convexity of the even power on the entire real axis. The tiled exponential moment is exactly
$(\operatorname{Tr} A_h^N/(\operatorname{Tr}R_s^{rP})^2)^{J^3}$.
Take logs, use (5) with the seam price, and divide by $J^3 N$. Since $P^4/(J^3 N)=B(s/r)^3$ and the extra normalizer costs at most $2/N$, this proves (4).

## 3. The information price at the two facing rows

Now use the **same** two sets of observations on a single stationary cylinder at center separation $kr$. Restrict the comparison to the intervals of radius $b_0r$ containing the marks. Their facing rows are $l=(k-2b_0)r$ steps apart. Randomly apply a uniform flat spatial sign flip to the entire second interval. This preserves every local reading since each enlarged support is contractible and the flip there is a vertex gauge. It also preserves the independent law $Q$ restricted to the intervals.

Write $P_*$ for the resulting pair law and $\Omega$ for the positive ordinary Perron eigenfunction. In stationary coordinates the density against $Q$ is
$$
          \frac{(P_0 R_s^l)(x,y)}{\Omega(x)\Omega(y)}
$$
at the two facing rows $x,y$ with marginals $\Omega^2\,d{\rm Haar}$. Indeed the Markov law gives this quotient without $P_0$ before averaging. The conditional distributions of the outer histories cancel and the flips commute with the transfer. Thus the second moment of the density is exactly $\operatorname{Tr}P_0 R_s^{2l}$. Jensen under $P_*$ and the entropy inequality give
$$
 g_s^0(v)\ \ge\ g_s^0(2l)\ \ge\ D(P_*\Vert Q)
 \ \ge\ h\,d|\Lambda|-\log\mathbb E_Q e^{hH}
$$
by (3) and $2l\ge v$, for $h>0$. Choose fixed $0<h\le1$ with $C_B h<d/2$. By (4) this proves $g_s^0(v)\ge c_\eta(s/v)^3$ eventually along every sequence with the stated small seam cost, for a common smaller positive $c_\eta$. This lower uses the physical neutral sector directly. Static and very rare modes were not removed by an overlap cut.

## 4. Returning to smaller cubes

At each cutoff let $S$ denote an arbitrarily large integer spatial side. For $S\ge s>v$ the ordinary version of [CR141 (5)](critic141.md) with $x=t=v$, applied in the three spatial directions, gives
$$
                    g_S(v)\le [(S-v)/(s-v)]^3 g_s(v).
$$
If the first inequality of (1) failed on a sequence with $v\to\infty$, choose $S$ large enough at each cutoff that $\beta r^4/S\to0$ and apply §3 there. This contradicts the last display. The eight electric twists have nonnegative original Wilson integrals, so $\operatorname{Tr}P_0R_s^v\ge\operatorname{Tr}R_s^v/8$. This finishes (1). Finally $2g_s(v)-g_s(2v)\ge g_s(v)$, and the Perron terms cancel on the left. Divide by $2s^3$ and let $s\to\infty$ for (2), using the ordinary pressure limit in TH142. The first step never tiled an aspect-two box at a prohibitive seam price.

## 5. Which tests fail

* For spacing $1/m$, $s=m^{12}$ and $S_{\rm phys}=s/m$, take any $v/m\sim C\log S_{\rm phys}$, $C>0$. Whenever $\liminf\beta_m/\log m>\kappa$, (1) forces $g_s^0(v)\gtrsim (S_{\rm phys}/\log S_{\rm phys})^3$. This violates [GA30.5](activation30.md#limits-and-discrimination) for every $\delta<1$. The same proof allows arbitrary $s/m\to\infty$ provided $(\kappa+\eta)\log v\le\beta_m$. At $v\sim m\log^2m$, (2) forces $m^3v[p_\beta(v)-p_\beta(2v)]\gtrsim(\log m)^{-6}$, excluding every positive TH142 exponent even without its seed. The [AP138](application138.md) finite moving coupling is in this regime by [MS143i (6)](signal143i.md). The conclusion is conditional on the blocking inputs.
* At any $M\to\infty$ with $\liminf\beta/\log M>\kappa$, neither ordinary nor complementary excess at $M;(2M)^3$ can be $\le1/44$ on an infinite subsequence. Indeed [CR141 §2](critic141.md) would give excess $\le e^{-.012 v/M}$ on $(2v)^3$ at $v=\lceil M\log M\rceil$. At side $s=v^2$ the same sum has log heat at most $(s/v-1)^3 e^{-.012 v/M}$ by CR141 (5). That contradicts (1) for its ordinary neutral part. Thus [PU142 (1)](purity142.md) forces its purity below the threshold at each fixed $k\ge27$, in particular $C_{2t}/C_t^2<.50175$ eventually at $k=32$ and the gated moving scale. More generally, at side $n>t$ with $t$ in the range of (1), [CP142 (3)](period142.md) and the untwisted term of the positive raw average give $C_{2t}/C_t^2\le 8\exp[-c_\eta(n/t-1)^3]$. This last estimate is useful at growing aspect but has no explicit constant for aspect 64.
* The zero-deleted massless Bose comparison has a volume-order lower from counting momenta of physical size $m/v$ when $s/v\to\infty$. Restricting to even parity loses at most $\log2$. A single static binary label by itself gives only $\log 2$, and a fixed finite set of positive physical energies gives vanishing log heat as $v/m\to\infty$. Thus this obstruction detects more than a single anomalous state. The finite controls in [heat144.py](heat144.py) also test the flip, slab replication and sign of the entropy comparison.

**Decision.** Retire the proposed physical heat upper on the gated sequence while these premises stand. The obstruction does not reach $\beta/\log m\to\kappa$. Test the ordinary thermal pressure and neutral trace directly on the separately matched November hierarchy in [MP142](match142.md), with that hierarchy's actual periods, and check which readings belong to its physical algebra. The new proof gives no assertion of gaplessness for the intended interacting construction or for arbitrary gauge groups.

**Source checks.** In the [November tree](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM) the relevant interfaces inspected here were Extension/UV/Canon/Finish.lean 23–25, Producer.lean 22–47 and Core.lean 74–87, Shoot/Criteria.lean 59–106, Price/Intent.lean 123–162, the divisor theorem linked in RB143i lines 21–26 of its source, and RG/History.lean 109–125. In particular the uses are of an enlarged wait, interval advance and time reflection before shooting. The representation and transitive proofs remain imported. Main search on Wilson thermodynamic pressure and heat trace, the open mass-gap PRs including #10133, and a search on mutual information and transfer matrices supplied no additional physical estimate used here.
