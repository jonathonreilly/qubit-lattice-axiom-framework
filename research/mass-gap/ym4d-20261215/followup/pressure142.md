# TH142. A pressure difference for the slowest local signal

21 December 2026 UTC. Working proof on [TP142 §§2–6](tensor142.md) and its inputs. Use pure four-dimensional isotropic Wilson SU(2), probability Haar and face cost $\beta(1-\operatorname{ReTr}U_p/2)$. The transfer includes spatial half weights, all time links and physical gauge projection. The aim is to test an intensive quantity without a count of sectors or a vacuum-energy subtraction. A separate estimate at a growing length still matters.

## 1. A thermodynamic estimate

Keep exactly the first moving coupling of [AP138](application138.md), determined on the ordinary $s_0^4$ cube with $s_0=m^{12}$, dyadic $m$, spacing $1/m$. Do not change this definition when taking auxiliary volumes. Write $u=\log^2 m$ and take $v$ even with $v/(mu)\to1$. The physical interval in this test diverges, so a loss of any **fixed** fraction only over $v$ steps would be insufficient.

At fixed $m$ let $W(l;s)$ be the ordinary periodic partition on $l\times s^3$ and define
$$
 p(l)=\lim_{s\to\infty}\frac{\log W(l;s)}{ls^3},\qquad
 P_m=m^3v[p(v)-p(2v)] .
$$
For every fixed $E>g_*$ of [TP142 §6](tensor142.md) there is $c_E>0$ such that at every sufficiently large $m$,
$$
             r(v)>1/108\qquad\text{or}\qquad
             P_m\ge c_E e^{-Ev/m}.                                \tag{1}
$$
Here $r$ is the exact [two-orientation defect](orientation141.md). Conversely suppose at all sufficiently large cutoffs, or on the chosen common subsequence,
$$
     r(v)\le1/108,\qquad P_m\le e^{-(a+o(1))u},\qquad a>0 .           \tag{2}
$$
On the stated motion, angular and comparison inputs, the entire common strictly buffered local completion with uniformly bounded raw second norms then has a simple vacuum, a moving state and centered spectral edge at least $a$. In particular, after any prior wait, the norm ratio over every fixed additional time $T>0$ is at most $e^{-aT}$ on all nonzero centered survivors. The conclusion takes space first at each coupling, then the common fixed-window limit. Neither upper in (2) is proved on the moving coupling. This does not identify an interacting continuum theory. The weaker seed $\min(O,D)-1\le1/44$ at $M=v$ can replace the first inequality using precisely the propagation in [CR141 §2](critic141.md). In that formulation replace the first alternative of (1) by failure of the weaker seed.

## 2. Finite and infinite volume prices

Let $R_s$ be divided by the ordinary Perron root on $s^3$, $Z_l(s)=\operatorname{Tr}R_s^l$, $G_s=\log\operatorname{Tr}P_0R_s^v$ for the projection onto invariants of the eight spatial flat flips, and $S=s/m$. Positivity of the original twisted integrals and powering the same list give
$$
 G_s\le\log Z_v(s)\le G_s+\log8,\qquad
 \frac{\log Z_v(s)}{2S^3}\le
 P_m(s):=\frac{\log[W(v;s)^2/W(2v;s)]}{2S^3}
 \le\frac{\log Z_v(s)}{S^3}.                                      \tag{3}
$$
Indeed the Perron terms cancel and $1\le Z_{2v}\le Z_v$. Partition functions include the full normalization, even when the logarithms are extensive.

The pressure limits exist by tiling. Tile a larger periodic spatial cube of side a multiple of $s$ with independent $s$-cubes, identifying each oriented link by its base site and direction. The same product Haar measure serves both integrals. Only faces meeting spatial wrap cuts change. Their number is at most nine times the four-volume divided by $s$ by counting three spatial cuts and three incident coordinate pairs per cut. Each action changes by at most $2\beta_m$. Thus the per-site pressures differ by at most $18\beta_m/s$. Comparing arbitrary sides through common multiples proves existence and
$$
                 |P_m(s)-P_m|\le 36\beta_m v m^3/s .                \tag{4}
$$
Both signs are allowed in this error. In particular (2) is an estimate on an ordinary finite-temperature pressure difference, payable also by (3) with $s/m=\exp(Au+O(1))$ for any fixed $A>a$ on AP138's $\beta_m=O(m^6\log^2(2m))$ input.

## 3. Why the volume may grow this fast

Choose $A>0$ fixed and $S=2^{\lceil Au/\log2\rceil}$, $s=mS$. Use the same coupling as at $s_0$. We give explicitly the changes to [TP142](tensor142.md), whose original large volume is polynomial. Assume the successful seed in §1.

* Keep its proofs of (4)–(9). Take $K=m^{10}$ and $L$ the next allowed stride above $vK\log m$. The spacing of the activation cells is still $8L$. Then $L=o(s)$ and $L/v\ge K\log m$. In the convention $\mathcal E=O(e^{-cL/v})$ every fixed positive root, factor $e^{O(K)}$, and now **every fixed power of $s$** is absorbed by decreasing $c>0$. This covers the three enlargement factors, the four-volume multiplying the pressure error, the charged leaders propagated up to $2s$, and the telescope over intervals in each of at most four induction steps. In particular $(1+\mathcal E)^{O(s)}=1+O(e^{-c'L/v})$. A bound exponential in the number of option words would invalidate this argument. TP142 (6) contracts the entire adjointed slab before taking its norm.
* For the angular estimate use the original choice of even filter degree $30\log S+O(1)$. The strides still divide the cube and the shifted images fit, since a fixed multiple of $m\log S$ is $o(s)$. The coefficient price is $e^{O(\log S)}$. The geometric tails and comparison errors used on the full cube are $e^{-cs/v}$ up to absorbed factors. Thus (8) and its small-strip consequence use the same bounds in $S$. The estimate of the single zero angle is $O(v/s)=o(1)$. No replacement of $S$ by $m^{11}$ is needed.
* The fixed physical windows on the new cylinder and on the original $s_0^4$ torus each compare to the translation-invariant Gibbs law by TP142 §5. For the latter comparison use its original geometry, with $s_0/v\asymp m^{11}/u\gg\beta_m m^3$. For the new one the ratio is still larger. Use both comparisons through that common law. Conditioning on the exterior of a slightly larger box in the buffered future gives the same reflected vector and costs $e^{O(\beta_m m^3)}\le e^{O(K)}$. This is why the argument includes raw $L^2$ families without a separate likelihood estimate.

With the notation of TP142 §4 let $c$ be the stationary return of the spatial difference across $v$ steps. If $c\ge S^{-4}$, the scalar normalization in the product proof costs at most $S^4$, absorbed above. The marked time width is $O(v)<L$. Its (2) therefore gives
$$
    G_s\ge N\log(1+Dc)-O(e^{-c_0 L/v}),\quad
    N\asymp (s/L)^3,\quad D\asymp(L/m)^3=\exp(o(u)).                 \tag{5}
$$
In particular $ND\asymp S^3$. This step uses the same field for a product and its adjoint. There is no independent replica limit.

For (1) take $A>E$. The TP142 §6 motion witness, stationary comparison and thin-strip removal give $c\ge c'_E e^{-Ev/m}$ for the difference, eventually above $S^{-4}$. Apply (5) with this **lower** value inside the logarithm. Its product with $D$ tends to zero. Then (3)–(4) give (1), since the surface error is $\exp(-Au+o(u))$.

For (2) take $A>a$. Equations (3)–(4) give $G_s\le S^3 e^{-au+o(u)}$, so $G_s/N\to0$ regardless of $a>0$. Equation (5) yields $c\le e^{-au+o(u)}$, also valid below the cutoff $S^{-4}$. For each $E<a$ the spectral weight through $E$ is at most $e^{Ev/m}c=o(1)$ on the differenced mark. Remove the difference off the thin strip, then send its width to zero by the angular bound. As in TP142 §5 this excludes zero energy too on the centered span, using the common comparisons and strong continuity from the spare buffer. The motion survives by the original AP138 input. This proves the assertion, and (1) also forces $a\le g_*$.

## 4. Falsification and decision

The pressure condition discriminates a continuum of slow states. In the free zero-deleted massless Bose control at inverse physical temperature $v/m$, a shell of physical momenta of order $m/v$ contributes at least a constant times $(m/v)^3$ per physical volume to log heat. This follows by counting lattice momenta in that shell in the spatial thermodynamic limit, with a positive cost per mode. Even total parity costs at most $\log2$ in log trace. By (3) this violates every positive exponent in (2). A fixed mass $\mu>0$ permits any $a<\mu$ by the exponential bound in TP142 §6. In contrast, adjoining one static two-state factor changes the finite log heat by $\log2$ and leaves $P_m$ unchanged in infinite volume. The seed condition detects such a second neutral level when present on its cube. The pressure alone cannot exclude it.

For (3) at even $v$, twice the conditional swap probability of two independent **ordinary** circles is $\rho=W(2v;s)/W(v;s)^2$ by the symmetrization in [CP140 §2](common140p.md) without twist labels. Thus $P_m(s)=-\log\rho/(2S^3)$. For a supplied lower $\rho_0>0$, Chebyshev gives relative error $\eta$ except with probability $\xi$ using $\lceil 2/(\xi\eta^2\rho_0)\rceil$ independent trials. Each costs at most $3e^{12\beta_m v s^3}$ proposals in expectation by independent circle rejection and a fresh conditional assignment. The exponentially large volume and the reciprocal probability prevent treating this as a cheap simulation.

**Decision.** Near $v/m=\log^2 m$, attack the ordinary pressure increment by comparing the two periodic systems with identical local costs. No separate Perron derivative is needed. The exponent must be strictly positive, with no fixed lower threshold tied to the conditioning price. A bound only polynomial in $m^{-1}$ is insufficient at this time. Retain the seed and the distinct fixed-interval purity route. [Finite checks](pressure142.py) exercise the two limits, the surface count and the suppressed static mode.
