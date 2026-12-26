# BI198. Move only a low spectral band through the empty parts of a Wilson slab

26 December 2026 UTC. Working deduction from [MT198 (1)](match198.md), including all preceding hypotheses on the charts, pressure and coupling. No assumption of an interacting identification. The bound improves MT198 (11) and (12) and yields a separate restriction at logarithmic running.

## 1. Inverse powers only on the band

Use the ordinary isotropic four-dimensional SU(2) pure Wilson theory with action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$ and probability Haar. At even spatial side $s$ take the stationary infinite-time cylinder. Let $R$ include both spatial half weights, the temporal link average, division by the Perron value on this very cube, and conjugation to row probability. First let $m\to\infty$, $s/m\to\infty$, $m^{2+\epsilon}\le\beta\le m^5$ with fixed $0<\epsilon\le3$. Set $A=\lceil m\rceil$ and $P=1_{[0,\eta]}(1-R^A)$ for small fixed $0<\eta\le1/2$.

Let $I$ consist of raw links contained in a box of side at most $rm$ for fixed $r>0$. Put it in a slab of width $d=O_r(m)$, including any bounded physical buffers. For a local matrix mark $G=G(I)$ of pointwise operator norm at most one let $B_G$ be the insertion between the two faces, defined by the form $E[u(X_0)^*G v(X_d)]$ on physical row functions with the corresponding vector dimensions. The dimensions may vary with the lattice. Then
$$
 \limsup_m\ \sup_G
 \|(P\otimes 1)(B_G-R^d\otimes E G)(P\otimes 1)\|
                         \le C_{r,\epsilon}\eta.                    \tag{1}
$$
The same statement holds for raw marks without gauge invariance, by using the form on physical endpoint functions. The mean in (1) is the finite stationary mean. For a scalar reading $g$ write $H_g=E[g\mid X_0]$, projected to physical row functions if necessary. For $2\le p\le\infty$,
$$
 \boxed{\quad
 \limsup_m\ \sup_{\|g(I)\|_{L^p}\le1}
       \|P H_{g-Eg}\|_2^2\le C_{r,\epsilon}\eta^{\,2-2/p}.
 \quad}                                                            \tag{2}
$$
The $L^p$ norms here are in the raw stationary measure. In particular even at $p=2$ no tail regularity is imposed. The upper limit is at each fixed $\eta$, with a uniform constant. This is an absolute estimate, with no positive threshold below which the projection vanishes.

**Proof of (1).** Enlarge the fixed box constant to include the buffer, and place the original slab inside the larger comparison slab of MT198 (1) with both new gaps of lengths $k_1,k_2=O_r(am)$. For unit vector-valued endpoints $u,v$ in the band replace them at the two outer faces by
$$
         \widetilde u=R^{-k_1}u,\qquad \widetilde v=R^{-k_2}v .
$$
These are well defined by restriction to $P$ and their product of norms costs at most $(1-\eta)^{-(k_1+k_2)/A}$. Conditioning the two new arms on the original faces gives **exactly** the original form, by reversibility and the Markov property. This holds also for the mean term, without replacing $R^d$ by identity. Both new endpoints are in the exterior. Conditional total variation against the stationary marginal controls the centered integrand by twice the variation distance times the product of the pointwise vector norms. Those norms are scalar physical row functions, so MT198 (1) applies after normalization. The limsup is at most $C_\epsilon \exp(C_r a\eta)/a$. For sufficiently small $\eta$ take $a=1/\eta$ fixed during the limit. For the other $\eta$ in the statement the trivial bound of two suffices after enlarging the constant. This proves (1). It would be invalid to run inverse powers on an arbitrary local word or the entire complement.

## 2. The rare part of a normalized word

Take any event $E_0$ of the local record, and any unit $v$ in the band. Set $x=E[|v(X_0)|^2 1_{E_0}]$. By (1) with the indicator and Cauchy,
$$
 \begin{aligned}
 x&\le |E[\overline{v(X_0)}v(X_d)1_{E_0}]|
                  +\sqrt{x}\,(E|v(X_0)-v(X_d)|^2)^{1/2}\\
 &\le P_{\rm stat}(E_0)+C_{r,\epsilon}\eta+o_m(1)
                  +\sqrt{x}\sqrt{2\lceil d/A\rceil\eta}.
 \end{aligned}
$$
Here $d$ is the **original** width. The last estimate uses $1-\lambda^d\le\lceil d/A\rceil(1-\lambda^A)$ on $[0,1]$. Thus $x\le2P_{\rm stat}(E_0)+C_{r,\epsilon}\eta+o_m(1)$, uniformly over events and band vectors. At finite $p$ take $E_0=\{|g|>\eta^{-1/p}\}$. Its probability is at most $\eta$. The centered part off $E_0$ contributes at most $C\eta^{1-1/p}+o_m(1)$ to the norm by (1) using the constant at the other endpoint. On $E_0$ the uncentered pairing costs at most
$$
      \sqrt{x}\,\|g1_{E_0}\|_2 \le
      \sqrt{x}\,P_{\rm stat}(E_0)^{1/2-1/p}
$$
with the last factor taken as one at $p=2$. The mean term costs at most $\eta^{1-1/p}$. This proves (2) by duality and the $p=\infty$ case follows directly from (1). The first-moment conclusion on the rare part would be false from unweighted exterior variation alone, as in the [rare sign control](match198.py).

For every fixed integer $n\ge1$ the limiting upper on the returns $E_{\rm row}\overline{H_{g-Eg}} R^{nA}H_{g-Eg}$ is $C_{r,\epsilon}(1+n)^{-2+2/p}$. Indeed integrate $n(1-u)^{n-1}$ against the cumulative spectral mass on $1-R^A\le u$. For fixed $n$ the integrand has an integrable majorant and (2) applies pointwise in $u$ after the supremum, extending the bound to $u\in[0,1]$ by increasing its constant. The integral is bounded by the indicated power using $1-u\le e^{-u}$. For every sequence of diverging physical waits the limsup is zero by monotonicity at every fixed $n$ first. This gives vacuum simplicity on compatible reconstructions generated by these bounded-raw-norm words, as in MT198 §5. It cannot imply a strict loss **relative to the surviving norm**. The radial difference of [round 197 (2)](sources197.md) still has ratio tending to one over every fixed physical increment after every diverging wait. For comparison a single state at energy $\mu>0$ has no spectral mass for $\eta<1-e^{-\mu}$ and the ratio is $e^{-h\mu}$ for the same increment $h$.

## 3. What remains at a different physical calibration

Now use **physical** inverse spacing $M\to\infty$, $\beta\to\infty$, $\beta=O(\log M)$, $s/M\to\infty$ with the same Wilson action and stationary normalization. Fix $0<\epsilon\le3$ and set $m=\beta^{1/(2+\epsilon)}$. This is only a probe resolution. It does not change any probability, eigenvalue or physical time. For every sequence $E_M\ge0$ with $E_M m/M\to0$,
$$
 \lim_M\ \sup_{\|g\|_2\le1}
   \left\|1_{[0,E_M]}(-M\log R)\,H_{g-Eg}\right\|_2=0              \tag{3}
$$
for marks in boxes and original slabs of widths at most $C m$ **in lattice steps**, with $C$ fixed before the supremum. A zero transfer eigenvalue lies outside the projection. Indeed this physical band lies in $P$ eventually for every fixed $\eta>0$, since $1-e^{-A E_M/M}\to0$. Use (2) and send $\eta$ down last. The analogous centered matrix compression tends to zero by (1). Thus such bounded-raw-norm local words cannot give a nonzero centered separated limit even at logarithmic running. For any fixed positive physical time first split at fixed $E_M=E$, then send $E$ to infinity to kill the upper band. Additional positive-time shifts cost at most one by contraction. A proposed match using just these words or uniformly absolutely summable deterministic linear combinations of them with common size and norm constants in the future of the cut fails this test. The projection argument does not cover an increasing normalization cost or growing physical support.

The result does **not** exclude low-energy states at logarithmic running. They can be invisible to every such shrinking box. At that calibration test coherent sums over a fixed physical region, retaining the full quadratic form on their coefficients and the actual normalization cost. A per-box upper without a rate cannot bound the operator obtained by summing over a growing array. The full interacting match and its vacuum and edge are open.

[Finite controls](band198.py) use nonuniform stationary weights, the inverse restricted to a band, a corrupted endpoint shift and coherent accumulation. The calculation and review share a model lineage. No independent or formal verification.
