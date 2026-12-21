# CR125. A stricter motion threshold and a visible neutral band

21 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working argument in a separate context of the same family. No independent or formal verification. Pure isotropic four-dimensional Wilson SU(2), probability Haar, plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$. No empirical or framework premise.

## 1. The full filter at the selected crossing

Use [MP112 (1)](match112.md) and its phase, positivity and symmetry premises, [CQ111 §§1–2](calibrate111.md)'s exact box, gate and smoothing, [MA63](match63.md), [PE55 (1)–(2)](period55.md) and [TL124 §§1–2](lifts124.md). The phase at $\beta_m^{\rm ph}$ is chosen in infinite volume first. At the same coupling let the auxiliary periodic spatial side be $s=m^{12}$ for dyadic inverse spacing $m$, $S=s/m$. Write $R$ for its transfer with both spatial half weights and all time links, divided by its own Perron eigenvalue. Write $Z^0_L=\operatorname{Tr}P_0R^L$ for the average over eight flat spatial center flips. Set $\delta=\delta_{\rm mot}\in(0,1/8)$ and take the fixed $0<\xi<1/4$ of the calibration. Define
$$
 f(x)=e^{-4x}-e^{-8x},\qquad
 f_\xi(x)=e^{-x/4}\left(\frac{1-e^{-\xi x}}{\xi x}\right)^2 f(x)
$$
by continuity, with both functions zero at infinity. Denote their respective upper roots at height $\delta$ by $E_*,E_\xi$. Both functions exceed $\delta$ at $x=(\log 2)/4$, then decrease strictly to zero. Thus $E_\xi<E_*$.

There exist fixed $0<e_0<E_0<E_\xi$ and $c>0$ such that at all sufficiently large $m$ one may take a **spatially** smoothed centered witness $Y$ in $[0,m]$ in time with raw norm at most one, amplitude at most two and
$$
 \|1_{[e_0,E_0]}(H_\mu)[Y]\|^2\ge c,\qquad H_\mu=-m\log R_\mu .        \tag{1}
$$
The original fully smoothed, buffered centered witness also satisfies (1), after changing $c$. In particular [round 124 (2)](sources124-slow.md) holds with $E=E_0$ whenever $CE_0<4$. For even $L\sim C m\log S$ the sublinear neutral log heat test is impossible for $C\le 2/E_\xi$, **including equality**. The strict heat margin is impossible for $C\le3/E_\xi$. The same exclusions apply to the corresponding information tests by [NW124 (1)](neutral124.md).

**Proof.** Choose the allowed $f_{\rm read}$ within $o(1)$ of the phase supremum. Center the gated reading $G f_{\rm read}$ and move its first time back by $m/8$ to zero, giving $Y_0$. Its raw squared norm $b_0^2$ is at most one. Set $n=\lfloor\xi m\rfloor+1$ and let $Y$ be its average over the $n^3$ spatial shifts. The centered original vector is
$$
 R_\mu^{m/8} n^{-1}\sum_{a=0}^{n-1} R_\mu^a[Y].
$$
Centering preserves the delayed difference. Consequently the spectral integral on $[Y]$ of
$$
 f_m(x)=e^{-x/4}\left(n^{-1}\sum_{a=0}^{n-1}e^{-a x/m}\right)^2 f(x)          \tag{2}
$$
is at least $\delta-o(1)$. These filters converge uniformly to $f_\xi$ by Riemann sums on compact intervals and the common exponential tail. The two actual delays remain $4m,8m$.

Spatial smoothing also gives **strict** slack. For any spatial unit direction and $a\ge K m$, the raw correlation of $Y_0$ with its translate by $a$ has modulus at most $b_0^2/2$ for a large absolute $K$. Indeed reverse the first box across its far face and use the reflected pairing with a gap $a-m$. Both readings are centered with widths at most $m$. Apply Cauchy and MA63 (2) to the two returns. For every $j\in[n/2,n)$ take $k=\lceil K m/j\rceil$. Then
$$
 b_0\le\|Y_0-\tau_{kj}Y_0\|_{\rm raw}
 \le k\|Y_0-\tau_jY_0\|_{\rm raw},\qquad k\le1+2K/\xi .
$$
The squared norm lost by averaging the $n$ shifts in this one direction equals half the average squared distance of two shifts. At least $1/8$ of the ordered pairs have separation at least $n/2$ for large $n$. The remaining spatial averages are contractions. Hence $\|Y\|_{\rm raw}^2\le v_\xi b_0^2$ with $v_\xi=1-[16(1+2K/\xi)^2]^{-1}<1$. This reasoning uses no bound on the probability of the gate.

Choose $e_0$ small and $E_0<E_\xi$ sufficiently close to $E_\xi$ that
$$
 v_\xi\sup_{x\notin[e_0,E_0]} f_\xi(x)<\delta .
$$
The filter is at most $1/4$, and reflected norm is bounded by raw norm. The strict inequality and (2) give (1). The buffer and temporal average have multipliers bounded below on this compact band, preserving positive weight. Apply TL124 (2) to the original centered reading as in round 124, choosing the long line pitch a sufficiently large fixed multiple of $m$. This yields
$$
 \log Z_L^0\ \ge\ c_C\min\{S,\ S^3 e^{-LE_0/m}/(\log S)^2\}
 \quad(CE_0<4).                                                      \tag{3}
$$
Indeed the additive cost $O_C(\log S/S)$ of the eight sectors is smaller than either term there. At each stated endpoint $CE_0$ is strictly smaller than the corresponding integer, giving the two exclusions.

## 2. A weighted count through the same energy

Let $d_s=\log\lambda_s-s^3p_\infty$ be PE55's pressure error per step, with $\lambda_s$ the auxiliary Perron value and $p_\infty$ the bulk pressure. In the **time** direction take any one PE55 extension as in TL124, with the gauge-invariant inner history $\mathcal A$ through time zero, weights $h_j$ and neutral eigenvalues $r_j$. For some $a_*>0,c_1>0$ independent of $m$, at all sufficiently large $m$,
$$
 m d_s\le a_*\quad\Longrightarrow\quad
 \sum_{e_0\le -m\log r_j\le E_0} h_j \ \ge\ c_1 S^3 .              \tag{4}
$$
This extends the translated Gram estimate of [RM111 (5)–(7)](match111.md) to the projected weights of TL124. In particular an independent invisible tensor factor or finitely many slow neutral states cannot by themselves pay for this band. There is no separate assumption that the auxiliary vacuum agrees locally with the selected phase. On the same phase premises, for either pressure case and every integer $2\le L\le s/2$,
$$
 \log Z_L^0\ \ge\ \log(1+c_1 S^3 e^{-LE_0/m}) .                     \tag{5}
$$
Thus the lower need not end at $CE_0=4$. The logarithm in (5) matters when its argument is large.

**Proof.** Use stationary row coordinates with law $\pi$ and extension row law $l^2\pi$. Define the contraction
$$
 T:L^2(\mathcal A,\widehat\mu)\longrightarrow L^2(\pi),\qquad
 T U=l E_{\widehat\mu}[U\mid X_0].
$$
For a neutral unit eigenvector $\phi_j$, $\|T^*\phi_j\|^2=h_j$ by conditional projection, with the ratio on $l=0$ taken as zero. Let $W$ have as columns $U_z$ the reflected past copies of $Y$ at $N\asymp S^3$ spatial translates on a grid of stride $w=2m$ strictly inside the half-side cell. Each $B_z=T U_z$ is neutral by joint gauge and flat invariance.

Write $P_s$ for the stationary path measure and $u$ for the square root density of the extension on $[-w,0]$ relative to $P_s$. By PE55 (2), $\|u-l(X_i)\|_2\le\sqrt{wd_s}$ at both $i=-w,0$. Write $V_z=E_{P_s}[U_z l(X_{-w})\mid X_0]$. Then
$$
 \|B_z-V_z\|_2\le 4\sqrt{wd_s}.
$$
Indeed with $l_i=l(X_i)$ the difference is the conditional expectation under $P_s$ of
$U_z[u(u-l_0)/l_0+u-l_{-w}]$. Use conditional Cauchy, $E_{P_s}[u^2\mid X_0]=l_0^2$ and $|U_z|\le2$. On $l_0=0$ the first term is zero almost surely.

For each integer $0\le t\le9m$, reflection and the stationary path formula identify $\langle V_z,R^t V_z\rangle$ with the reflected pair integral against $l(X_{-w})l(X_{w+t})P_s$. Its difference from the true phase pairing is $O(\sqrt{md_s})$ uniformly by PE55 (2), Cauchy on the two square root errors and the bounded readings. The extension reproduces the whole inner history and need not be Markov. Replacing $V_z$ by $B_z$ preserves the order. All powers in (2) have these integer delays after expanding the square, with absolute coefficient sum at most two. Thus the integral of $f_m$ on $B_z$ against $-m\log R$ is at least $\delta-o(1)-O(\sqrt{md_s})$. Its squared norm is at most $v_\xi$. Take $a_*$ small against the fixed strict slack in §1. For the neutral band projection $P$ of (4), each $\|P B_z\|^2\ge c_2>0$.

Now $T^*P T$ is a positive contraction of trace $k=\sum_{\rm band} h_j$. For $D=W^* T^*P T W$ one has
$$
 c_2 N\le \operatorname{Tr}D\le C N\min\{1,(k/N)^{2/3}\}.
$$
Indeed $W^*W$ is the raw translated Gram under the phase. By MA63 (1) its quadratic form is dominated by integration of $e(q)e(q)^*$ against $C\,dq/|q|_\infty$ on the coarse three-torus with probability Haar and $e(q)_z=e^{\mathrm i z\cdot q}$ in grid indices. This follows by integrating out the time angle. The nonzero spectra of $WW^*$ and $W^*W$ coincide. The polar decomposition therefore reduces the upper estimate to testing the latter against a positive contraction of trace at most $k$. For $0<k<N$ the ball of radius $(k/N)^{1/3}$ costs $CN(k/N)^{2/3}$ by $\|e(q)\|^2=N$. Outside the ball use $\int e(q)e(q)^*dq=I$ and the trace bound. The endpoints follow directly. This proves (4).

Since $h_j\le1$ and $e_0>0$, (4) implies (5) including the separate ground contribution. If $m d_s>a_*$, then PE55 (1) and the eight-sector comparison give $\log Z_L^0\ge a_* S/14-\log 8$ for $L\le s/2$, which dominates (5) at large $m$.

## 3. Scope and tests

The moving witness forces visible multiplicity under the small pressure hypothesis even if a family of much slower states is invisible to the past. It supplies no upper on the latter or proof of a positive gap. The rate inference in round 124 is restricted to its bounded buffered completion and its stated clipping extension. Neither the argument nor the controls identify the full interacting field.

The [finite diagnostic](critic125.py) tests exact delay counts, a discarded buffer, the smoothing loss, and the weighted rather than unweighted trace. It uses rational arithmetic for the signs and projected columns and floating point for the illustrative roots. The comparison models have no Wilson wall interpretation. Main and open PR searches for Wilson buffered motion, visible multiplicity and neutral spectral count, and a literature search on Wilson lattice reflection positivity and smeared spectral multiplicity yielded no additional estimate used here. The proof uses the cited phase and extension inputs. The decision is to test the neutral price at longer periods on that same calibration, retaining the pressure alternative for a proposed small weighted count.
