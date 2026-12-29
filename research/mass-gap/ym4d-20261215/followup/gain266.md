# HG266. A strict power gain for singular Wilson readings

29 December 2026 UTC. Working deduction from [IP266 §§1,2,5,6](pole266.md), [VG264 §§1–3](vacuum264.md) and their named inputs. Same-family review only. [Finite checks](gain266.py) concern the normalization and scale selection. No independent or formal verification.

## 1. Statements

Use stationary Gibbs laws on the infinite lattice for the ordinary four-dimensional isotropic pure SU(2) Wilson action $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, probability Haar, same $0<\beta<\infty$ in each comparison. The **compact premise** at a dyadic spatial side $n$ is either bound of VG264 §3, namely $\operatorname{Tr} R_n^{9n/32}\le K<2$ or $\operatorname{Tr}R_n^{n/2}\le K<8/7^{7/8}$ with fixed $K$ and $n$ sufficiently large. Here $R_n=T_n/\|T_n\|$ uses integrated time links and both spatial half weights. Use the estimates there for every dyadic even box length $\ell\le n$. Let $J=n/\ell$.

For two such stationary laws let $\nu=(\nu_1+\nu_2)/2$. On the gauge-invariant $\ell$-box record let $d_\ell$ be the density of $\nu_1-\nu_2$ with respect to $\nu$. For every fixed $p>2$ there exist $\delta=\delta(p,K)>0$ and $C_{p,K}<\infty$ such that
$$
 \boxed{\quad \int|d_\ell|^p\,d\nu\le C_{p,K} J^{-2-\delta} .\quad}       \tag{1}
$$
Thus events of mixture probability $u>0$ have relative discrepancy at most $C_{p,K}(u J^{2+\delta})^{-1/p}$. This goes below the $J^{-2}$ endpoint of IP266 by a fixed power. For example take $p=3$. Common readings with raw second norm bounded under one law and supremum $O(J^{1+\delta/4})$ transfer in means and all fixed translated and reflected Grams on boxes of side $O(\ell)$. Indeed a reading $f$ of this class satisfies
$$
  |(\nu_1-\nu_2)(|f|^2)|
  \le \|d_\ell\|_p\|f\|_\infty^{2/p}
                   (\nu |f|^2)^{1-1/p}.
$$
This first bounds the other second norm by absorption and then gives convergence of the difference to zero as $J\to\infty$. Enlarge by a fixed dyadic factor for sums, include constants and polarize. Individual products must themselves satisfy the hypotheses when used as readings.

There is also an estimate **without the compact premise** in any jointly translation-ergodic stationary Wilson law. Let $S$ average signed coordinate permutations about the box center and let $A_L$ average the $L^4$ translates with centers at the stride-$\ell$ grid $\{0,\ldots,L-1\}^4$. For $1<q<2$ there are $C_q<\infty,\eta_q>0$ such that for every gauge-invariant box reading in raw $L^q$ and every dyadic $L$,
$$
  \|A_L S f-\nu f\|_q^q
    \le C_q L^{-2(q-1)-\eta_q}\|f\|_q^q .                              \tag{2}
$$
Here $\nu$ denotes that law. Under the compact premise (2) holds for any stationary Gibbs law at $L\le J$, now with constants depending also on $K$. Simple first-norm and second-norm interpolation only gives $2(q-1)$. The gain is qualitative and uniform, with no effective numerical value claimed.

## 2. Average the comparisons before interpolation

Use either regime, with $J=\infty$ in the ergodic case. Let $N\ge1$, $J\ge 2^{2N}$. The same linear operator for all marks is
$$
  Tf(j,\cdot)=L^2(A_L S f-\nu f),\quad L=2^j,\quad 1\le j\le N,
 \qquad d\tau(j,\cdot)=\frac{L^{-2}}{N}\,d\nu .
$$
We claim uniformly over the stated regimes at fixed constants that
$$
             \|T:L^q(\nu)\to L^q(\tau)\|=o_{N\to\infty}(1)
                         \qquad (1<q<2).                              \tag{3}
$$
The domain is the local gauge-invariant algebra. First take $f=1_D$ with probability $u>0$, $b=S1_D$, $g=(b-u)/\sqrt u$, and $Z=L^2(A_L b-u)$. Then
$$
 E|Z|\le 2u L^2,\qquad E|Z|^2\le C u L^2.                            \tag{4}
$$
Indeed for $g$ the invariant pairing $v$ is at most $C J^{-2}$ by VG264 (2), zero in the ergodic case. The density $F$ of the rest satisfies IP266 (1)–(2) uniformly, since that argument needs only the reflection and cone inputs and the raw second norm bound. Against the squared Fourier multiplier of the average the $C/|\theta|^2$ bound integrates to $O(L^{-2})$. Inside $|\theta|\le1/L$ use the multiplier bound one, outside use Parseval mass $L^{-4}$. This proves (4) even for centers in adjacent boxes.

Consequently $E|Z|^q/(u L^2)$ is uniformly bounded by interpolation and tends to zero if $uL^2\to\infty$ by the second bound alone. For the restricted version of (3) we must also handle $u L^2\to0$. At these latter scales the following selection prevents a moving massive pole from replacing the required harmonic kernel.

## 3. Control of the rare scales

By IP266 (1) the axial function
$$
 a(t)=\frac{t F(t,0,0,0)}{4-t}
      =\frac{tF(4,0,0,0)}{4-t}
         +\int\frac{t\,d\alpha_0(x)}{(1-x)^2+xt}
$$
is nondecreasing and uniformly bounded on $0<t\le1$. For $D_N=2^{\sqrt N}$ omit the $O(\sqrt N)$ indices where $L<D_N$ or $uL^2\in [D_N^{-1},D_N]$. On the other indices the intervals
$$
                    [1/(D_N L^2),D_N/L^2]
$$
overlap at most $O(\sqrt N)$ times. The sum of their oscillations of $a$ is thus $O(\sqrt N)$. Omit the $O(N^{3/4})$ indices with oscillation above $N^{-1/4}$. The bound (4) pays $o(1)$ for **all** omitted indices in the normalized average. No choice of an index that works for every mark is required.

Consider any remaining sequence with $uL^2\to0$. We show
$$
                  E|Z|^q/(u L^2)\longrightarrow0 .                    \tag{5}
$$
Write $F_N$ for the respective densities. Pass to any locally uniform subsequential limit of $L^{-2}F_N(t/L^2)$ on the nonnegative quadrant off the origin, possible by IP266 (2). Flatness on the expanding windows gives the axial values $A/t$ for one $A\ge0$ after extraction, since $4-t/L^2\to4$ for fixed $t$. The Stieltjes passage in IP266 §2 only uses the uniform bounds of its (1)–(2), the cone and these axial values. Thus its proof with the reciprocal and transverse interpolation applies without first fixing a density. The limit is $A/\sum_i t_i$. This step would fail on a forced scale $L$ for $F_N(t)=(L^{-2}+\sum t_i)^{-1}$.

For the same sequence put
$$
 \Phi_N=L^{-2}\sum_{z\in\mathbb Z^4}\tau_{\ell z} b\,\delta_{z/L},
 \qquad Q_N=\nu/(u L^2).
$$
Here $\tau_{\ell z}$ denotes translation, unrelated to the output measure $\tau$. We verify IP266 (8) on this diagonal. First moments are Riemann sums. In the second moment the constant terms cost $O(L^2(u+v))=o(1)$. For smooth compactly supported tests $h,k$, define $\widehat h_L(\xi)=L^{-4}\sum_z h(z/L)e^{i z\cdot\xi/L}$. The other contribution is
$$
 \int_{[-\pi L,\pi L]^4} L^{-2}F_N\big((4\sin^2(\xi_i/(2L)))_i\big)
       \widehat h_L(\xi)\widehat k_L(-\xi)\,\frac{d^4\xi}{(2\pi)^4}.
$$
Repeated lattice summation by parts in a maximizing coordinate gives $|\widehat h_L(\xi)|\le C_d(1+|\xi|)^{-d}$ for every fixed $d$, since the $d$th differences cost $O(L^{-d})$. The first factor is bounded by $C|\xi|^{-2}$ and converges away from zero to $A|\xi|^{-2}$. Dominated convergence and the heat integral in IP266 §2 give the required second moment with kernel $A/(4\pi^2|x-y|^2)$. Uniform test perturbations on a common compact are again allowed by positive majorization.

Consequently every extracted measure on **nonzero** positive Radon fields in IP266 §§5–6 is zero. To specify the logical use of that argument, omit the contrast paragraph of §5 there. The weighted extraction uses only first moments and the convergence for a clipped cylinder times one linear test uses the second bound. The reflection inequality applies on the present laws to the same symmetrized marks. Thus the Laplacian test and local operator of §6 still force the field to be harmonic in the exterior orthants of every occupied rational box, then globally by the diffuse pair bound. Its squared constant is zero by decay of that bound. Neither a nonzero discrepancy nor a lower on $uJ^2$ is used in this vanishing argument.

Choose a nonnegative smooth majorant $h$ of the unit cube. Under $Q_N$, $\Phi_N(h)$ has bounded first and second moments. Its $q$th moment tends to zero. Indeed on $[\epsilon,M]$ use a bounded continuous majorant supported away from zero and the vanishing of every extracted limit. The other contributions are at most $C(\epsilon^{q-1}+M^{q-2})$. Since $L^2 A_L b\le\Phi_N(h)$ and the centered constant costs $(uL^2)^{q-1}$, (5) follows. This proves the indicator estimate uniformly, by subsequence contradiction for the good indices and (4) on the discarded ones.

## 4. One operator for all levels and a strict gain

Fix $1<q_0<q<q_1<2$. For $r=q_0,q_1$ the preceding argument gives $\|T1_D\|_{L^r(\tau)}\le\epsilon_N\nu(D)^{1/r}$ with one $\epsilon_N\to0$. For real $f_i=f 1_{2^i\le|f|<2^{i+1}}$, $p_i=\nu(f_i\ne0)$, integration over positive and negative levels gives
$$
                 \|Tf_i\|_{L^r(\tau)}\le4\epsilon_N 2^i p_i^{1/r}.
$$
For the tail above $2^{k+1}$, split $\sum Tf_i$ at $i=k$ and test each part above $2^k$. Use Markov and the triangle inequality at $r=q_0$ on $i\ge k$ and $r=q_1$ on $i<k$. Multiply each tail by $2^{kq}$ and sum in $k$. For the first part this costs at most
$$
 (4\epsilon_N)^r\sum_k
  \left[\sum_{i\ge k}2^{-(i-k)(q/r-1)}(2^{iq}p_i)^{1/r}\right]^r
   \le C\epsilon_N^r\sum_i 2^{iq}p_i .
$$
The last step is the triangle inequality in sequence $r$-norm with summable geometric coefficients. The other part has the same bound with $i<k$ and $q/r-1<0$. The sum of weighted tails controls the $q$th moment by a fixed factor. This proves (3) first for finite sums, then by density and separately on real and imaginary parts.

Take $q=p/(p-1)$ and fix $N$ so the norm in (3) is at most $1/2$. By stationarity and the common signed permutation symmetries for each law,
$$
   \int f d_\ell\,d\nu=\int Tf(j,\cdot)\,d_{L\ell}\,d\tau(j,\cdot).
$$
Place each larger box on the union of the translated boxes. Their side is exactly $L\ell$. The density is on this larger record, so integration against the centered reading gives the difference of original means. The factors $L^2$ and $L^{-2}$ cancel for **each** index. Hölder and duality give
$$
    \|d_\ell\|_p^p\le 2^{-p}\frac1N\sum_{j=1}^N L^{-2}\|d_{L\ell}\|_p^p.
                                                                         \tag{6}
$$
Choose $\delta>0$ with $2^{-p}2^{N\delta}<1$. Multiply by $J^{2+\delta}$ and induct on dyadic $J$ starting with $J<2^{2N}$, where $|d_\ell|\le2$ suffices. This proves (1).

For (2), start with $f_0=S f-\nu f$. Set $f_i=A_{2^i} f_0$, now averaging over the original grid. It remains scalar about the enlarged center and centered. Indeed the signed coordinate permutations permute the grid and act identically on the centered scalar at each grid point. Averaging at stride $2^i\ell$ over the next $2^j$ gives $f_{i+j}$ exactly. With $U_i=2^{2i(q-1)}\|f_i\|_q^q$, (3) gives
$$
                 \frac1N\sum_{j=1}^N U_{i+j}\le 2^{-q}U_i
                  \qquad (J/2^i\ge2^{2N}).                            \tag{7}
$$
Toward any target $k$ with $2^k\le J$, advance to one such smaller value whenever $k-i\ge 2N$. At least $(k-2N)/N$ advances occur when this quantity is positive. The remaining fewer than $2N$ steps cost at most $2^{4N(q-1)}$ by ordinary contraction of averages. This proves (2) with $\eta_q=q/N$, enlarging $N$ beforehand so $\eta_q<2-q$. The same proof has no stopping restriction in the ergodic case.

## 5. Controls and decision

The hypotheses and the strict interval $1<q<2$ matter.

* At the second-norm endpoint a centered massless lattice Gaussian of covariance multiplier $1/\sum t_i$ gives variance of order $L^{-2}$ for the block average. For a lower bound integrate over the central frequency box of radius $1/(10L)$. The upper follows from the multiplier argument for (4). For a Gaussian variable the $q$th moment is a constant times its standard deviation to power $q$. Thus the power in (2) still allows a truly gapless field. A fixed positive mass has bounded multiplier and variance at most $C L^{-4}$. Neither field is being identified with Wilson SU(2).
* At the first-norm endpoint even independent Bernoulli readings of probability $u=o(L^{-4})$ have centered average of first norm comparable to $u$, by the outcome of no hits. A static binary label would violate (2) at large $L$ if it were available on each small box. Such a label also violates VG264 (2) for $J$ large. The stationary conclusion (1) is about differences of laws. It does not remove the $J^{-2}$ invariant variance possibility for bounded signed units.
* In (6) taking a different favorable scale on each level and then commuting it through duality is unjustified. Here all indices remain in the same output measure. In (7) one may choose a favorable scale **after** the whole scalar mark is fixed. The proof consumes one fixed number of scales for a strict but unspecified power. There is no estimate on the size of the physical energy gap.

**Decision.** The finite-rank and smoothing hypotheses at the probability endpoint have been removed on the cited inputs, and a range of rarer events is included. Retain this comparison for singular matching. To advance the physical result, prove the compact premise itself on the prescribed tuning or the stronger ordinary purity lower of [OR263 (1)](orbit263.md). The latter tests surviving directions after every wait. The power gain alone allows a massless limit. Nontrivial interacting total matching, unconditional unselected simplicity, a physical lower edge and the general group problem remain open.
