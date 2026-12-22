# LY148i. A full spatial density of slow neutral Wilson modes

22 December 2026 UTC. OpenAI Codex. Working proof on [RB143i](blocking143i.md), [GL143i](gaussian143i.md), [MS143i](signal143i.md) and [HV144 §2](heat144.md), including their stated November inputs. No independent verification. No framework axiom or empirical input. The new step combines HV's stationary exponential moment and [BI146i §2](bits146i.md)'s noisy prefix with a spectral projection. Orthogonality counts modes even when the late log heat is tiny.

## 1. Result

Use isotropic pure Wilson SU(2), probability Haar and positive-face cost $\beta(1-\operatorname{ReTr} U_p/2)$. On the periodic spatial cube of side $s$, write $R_s$ for the ordinary symmetric transfer with spatial half weights, time links integrated and vertices projected, divided by its own Perron value. Put $G_B(s)=\log\operatorname{Tr}R_s^B$, $G_B^0(s)=\log\operatorname{Tr}P_0R_s^B$ with $P_0$ the eight-flip neutral projection. Use lattice energies $E=-\log R_s$ on positive eigenvalues.

Fix $\eta,\epsilon>0$. Use the odd block ratio $L$ of RB143i at this $\eta$. For all sufficiently large $\beta$ and **every**
$$
    r=L^n,\quad n\ge1,\qquad (\kappa+\eta)\log r\le\beta,\qquad
                   \kappa=11/(3\pi^2),
$$
there are uniform $c,C>0$, $0<\alpha<\epsilon$ depending only on the choices above such that, for integers $s\ge C\beta r^4$,
$$
 \boxed{\quad
 \begin{aligned}
 \operatorname{rank}P_0\mathbf1_{[\alpha/r,\epsilon/r]}(E)
                  &\ge c(s/r)^3,\\
 G_B^0(s)&\ge c(s/r)^3 e^{-\epsilon B/r}\qquad(B\ge2).
 \end{aligned} \quad}                                               \tag{1}
$$
One bounded gauge-invariant time-even local mark of radius $O(r)$ has squared weight at least $c$ in that band when placed just to one side of a time cut. The rank and log estimates are different. Counting the indicated levels alone gives only a logarithm of one plus their total Boltzmann weight. The log estimate uses simultaneous information. Compare [LT143i (1)](late143i.md)'s spacing $\lceil\beta^2r^4\rceil$ even at large spatial volume.

Write $a_\beta(B)=\lim_{s\to\infty}G_B(s)/s^3$ at fixed $\beta,B$. Then
$$
 \begin{aligned}
 a_\beta(B)&\ge c r^{-3} e^{-\epsilon B/r} &&(B\ge2),\\
 \min\{G_B(s),G_B^D(s)\}&\ge c ((s-B)/r)^3 e^{-\epsilon B/r}
                                     &&(s>B\ge4),\\
 G_B^0(s)&\ge G_B(s)-\log8 .
 \end{aligned}                                                       \tag{2}
$$
Here $D$ is the Pfaffian sum of [CR141 (1)–(2)](critic141.md), divided by the ordinary Perron power before taking the log. The middle line has no large-side or $\log B$ restriction on $\beta$ beyond the one on **$r$**. In particular $B/r$ can diverge arbitrarily fast. All constants may deteriorate as $\epsilon$ decreases or $\eta$ decreases.

## 2. Two short inputs

Here is the exact interface needed on a stationary cylinder, so the argument also applies with a different source of the two estimates. In the Perron path law take time-even real fine marks $f_i$, $|f_i|\le1$, on $N\ge c_1(s/r)^3$ sites in one slab of width $w=2c_0r$. Use fixed integral $c_0$ larger than the radius constant including a margin. The marks are gauge and flat-flip invariant. Distinct supports can overlap. Denote stationarity expectation by $\mathbb E$. Use the same translated marks at every time.

* At $j=k/2,k,2k$ for a large fixed even $k>4c_0+4$, require
$$
 N^{-1}\sum_i\mathbb E f_i(0) f_i(jr)
              =\lambda j^{-8}+O(j^{-9})+o_k(1),\quad
                 0<\lambda_{\min}\le\lambda\le\lambda_{\max}.      \tag{3}
$$
Use one common $\lambda$. For the assertion about one mark require this also for one particular index.
* On **two independent stationary paths**, for each fixed $0<h\le1$, require
$$
 N^{-1}\log\mathbb E_{1,2}\exp\left(h\sum_i f_i^{(1)} f_i^{(2)}\right)
                              \le C_2 h^2+o_h(1).                   \tag{4}
$$
The errors only have to be sufficiently small at finitely many fixed arguments, chosen below. No approximation at the tested late period enters.

For (1) take the array of [HV144 §2](heat144.md) at mesh $r$. Use $f_i=F_i-\mu$, the fine conditional mean of $\exp(-b|\operatorname{Im}U_{12}|^2)$ on a blocked spatial face minus its one-face Gaussian mean. A flat sign change is a gauge change on any of these local lifts. Choose the auxiliary side $rP$ there using this $r$ and $s$, with $P$ a multiple of $s$, of the fixed even slab spacing in coarse units and of all candidate tile sizes. $P$ can be made large enough to have $G_{rP}(s)\le1$. The same kernel, coefficient and symbol are used at all three short lags. Disjoint randomness at separated times gives (3) by [MS143i (1)–(2)](signal143i.md) and the stationary piece comparison of [HT143i §3](heat143i.md), with $\lambda=6/[\pi^4(1+2u_0)^5]$ in that notation. Centering at $\mu$ adds only the squared one-point error. The cylinder mean follows by the same one-point comparison.

More explicitly, along $\beta\to\infty$, $\beta r^4/s\to0$, an array of independent cylinder pieces of side $s$ replacing the fine torus costs $O(\beta r^4/s)$ in entropy per coarse site. The retained fraction tends to one for each fixed short test. Apply GL143i to get (3). For (4) use [HV144 (4)–(5)](heat144.md). Its slab proof only uses the inequality on $r$ in RB143i, a fixed spacing wider than the slab, and this same vanishing seam price. In detail, tile the two tori spatially by independent side-$s$ cylinders of common time period $rP$. Mark every $d$th coarse row, $d>2c_0$ fixed, $P/d$ even. Shift the spatial array by a residue in each tile to align with the coarse grid. The two-copy centered sum over all retained positions has log moment at most $P^4(C h^2+o_h(1))$ by the deterministic mask bound and the seam price. If $W$ is the marked transfer through $dr$ steps divided by the two ordinary Perron powers, it is self-adjoint by time reflection (take $d$ even). With the product unit top $\Omega$,
$$
 (\mathbb E_{1,2} e^{h\sum f_i^{(1)} f_i^{(2)}})^{P/d}
       =\langle\Omega,W\Omega\rangle^{P/d}\le\operatorname{Tr}W^{P/d}.
$$
The tiled moment is $(\operatorname{Tr}W^{P/d}\,e^{-2G_{rP}(s)})^{(rP/s)^3}$. Divide its log by $(rP/s)^3(P/d)N\asymp P^4$ and take $P$ large. This gives (4) without a factor growing in $s$ or $r$. In both comparisons $r$ can stay bounded. Uniform eventual smallness at fixed tolerances for $\beta\ge C$, $s\ge C\beta r^4$ follows by contradiction along $C\to\infty$, using a large enough auxiliary period for each instance.

## 3. Remove predictable signs and count positive energies

Use independent signs $X_i$ **conditional on the slab**, with conditional means $\tau f_i$, $0<\tau<1$. For a fixed ordering set $p_i=\mathbb E(X_i\mid X_{<i})$ and $A_i=X_i-p_i$. For the sign law $P$ and uniform product $U$, the chain rule, binary Pinsker, Jensen and a sum over each sign give
$$
 V=N^{-1}\sum_i\mathbb E p_i^2\le 2D(P\Vert U)/N
 \le (2/N)\log\mathbb E_{1,2}\prod_i(1+\tau^2 f_i^{(1)} f_i^{(2)})
 \le 2 C_2\tau^4+o_\tau(1).                                        \tag{5}
$$
At each translated slab draw fresh signs with the same prediction functions. After averaging over signs the mark is $a_i=\tau f_i-\mathbb E(p_i\mid\text{slab})$. At a gap $u\ge0$ between facing ends the mean return is
$$
 C(u)=N^{-1}\sum_i\mathbb E A_i(0)A_i(w+u)
     = N^{-1}\sum_i\langle v_i,R_s^u v_i\rangle,\qquad
 v_i(x)=\psi(x)\mathbb E(a_i\mid\text{ending row}=x).
$$
Here $\psi$ is the Haar-unit Perron function. Reversibility, time evenness and conditional independence given the facing rows give the identity, also when the adjoining row is shared. Each $v_i$ is neutral and orthogonal to $\psi$. The average difference from $\tau^2 N^{-1}\sum_i\mathbb E f_i(0) f_i(w+u)$ is at most $2\tau\sqrt V+V$ by conditional Jensen and Cauchy. Use the conditional sign means in the cross terms.

Choose $k$ large enough that $24\log 2/k\le\epsilon$ and the relative large-$j$ errors are below $1/10$ at all three arguments. Next take $\tau$ small enough that the limiting (5) error in the return is less than $.001\tau^2\lambda_{\min} k^{-8}$, then require the remaining errors together below the same tolerance. Write $u_j=jr-w$, $M=\tau^2\lambda k^{-8}$. We have
$$
 C(u_k)\ge M/2,\qquad C(u_{k/2})\le512 M,\qquad C(u_{2k})\le M/50 .
$$
The part of $C(u_k)$ with $E<\log 2/(kr)$ costs at most $2C(u_{2k})$. The part with $E>24\log 2/(kr)$ costs at most $2^{-12}C(u_{k/2})$. A zero transfer eigenvalue contributes nothing. Hence for the projection $Q$ onto that closed band in the neutral space,
$$
 N^{-1}\sum_i\|Qv_i\|^2\ge M/4,\qquad
             C(u)\ge(M/4)\exp(-\epsilon u/r)\quad(u>0).             \tag{6}
$$
For the single local reading use (3) directly in the same argument with $\tau=1$ and no predictions. The positive band removes any static part, including a possible mean. This gives the stated local weight, with $\alpha=\log 2/k$.

The $A_i$ are orthogonal in raw slab and sign probability, with squared norms at most one, by the martingale difference property. Taking conditional expectations on the ending row and multiplying by $\psi$ is a contraction into Haar space. Thus the synthesis map $e_i\mapsto v_i$ has norm at most one. Summing squared projections in (6) costs at most $\operatorname{rank}Q$ by Bessel. No spatial decorrelation of fine observables was used here.

## 4. Information and the rate tests

For the two sign lists $X,Y$ at gap $u$, the correlation of $A_i$ with the opposite residual equals the expectation of that opposite residual times $\mathbb E(X_i\mid X_{<i},Y)-p_i$. Conditional Pinsker bounds the mean square of this change by $2I(X_i;Y\mid X_{<i})$. Using $|A_i|\le2$, Cauchy and the chain rule yields
$$
 N C(u)^2\le8 I(X;Y)\le8G^0_{2u}(s).                              \tag{7}
$$
For the last inequality independently flip the second slab by a uniform spatial flat flip. This preserves every observed sign law. Relative to independent slabs the resulting density is $(P_0R_s^u)(x,y)/[\psi(x)\psi(y)]$ on the facing rows by [HV144 §3](heat144.md). Its second moment under independence is $\operatorname{Tr}P_0R_s^{2u}$. Apply Jensen under the joint law and data processing. Set $u=\lceil B/2\rceil$ in (6)–(7) and absorb $e^{-\epsilon/r}$ into the constant. This proves (1).

For (2) take space first at fixed $\beta,B$ as in [HT143i §§3–4](heat143i.md). The pressure limits exist by tiling. In each orientation the ordinary and $D$ lists have the same top and contain the ordinary neutral list. The crossed inequality there bounds the log on a larger side $S$ by $((S-B)/(s-B))^3$ times the log at $s>B$. Divide by $S^3$ and let $S$ grow. The neutral comparison follows by positivity of all eight raw electric twists.

For the force of [FR62 (7)](force62.md) with $a>0$ fixed use $D_B=2G_B-G_{2B}\ge G_B$. For large even $B\ge r$, even $s\ge2B$,
$$
 J_{s,B}\ \ge\ \frac{c_a}{B r^3}e^{-\epsilon B/r}                  \tag{8}
$$
after decreasing $\epsilon$ **in the proof** to at most $12a$. The $O(e^{-24aB})$ tail is absorbed since $r\le B$. The same holds at arbitrary $B\ge r$ sufficiently large and even when $s\ge C\beta r^4$ is even. These bounds include the hypotheses used in FR62 for its force tail.

At fixed allowed $\beta,r$, $B\sim K_\beta\log s$ and $G_B^0(s)\le s^{\delta_\beta+o(1)}$ require $3-\delta_\beta\le K_\beta\epsilon/r$. A long-period force upper as in FR62 requires $\gamma_\beta\le\epsilon/r$. In particular with $r$ maximal in the stated range both rates, multiplied by $e^{\beta/(\kappa+\eta)}$, tend to zero as $\beta\to\infty$ at fixed $\eta$ by the arbitrary fixed $\epsilon$. This is a restriction on calibrations. No such estimate is shown at $\eta=0$, no conclusion about a system dropping the readings follows from the band count, and there is no positive physical lower edge here.
