# Linking the shear and pressure tests

Here is a consequence of using the two continuum arguments **on the same vacuum**. Suppose the normalized shear $f(t)=t^8 C_X(t,0)$ is bounded for $t\ge1$. In the setting of [the rotation argument](detect.md) and with the local approximation hypothesis below, gaplessness forces
$$
                    \liminf_{t\to\infty} t^3\mathcal R(t)>0,         \tag{B}
$$
where $\mathcal R$ is the three-time log ratio per spatial volume in [the entropy argument](outside.md), equation (6). Thus arbitrarily sparse dips of the scaled pressure to zero suffice if this shear envelope and the matching hold. The bound here requires neither a known limiting value for the pressure coefficient nor a thermal convergence rate. It costs an extra shear hypothesis and a local matching hypothesis compared with the positive-density argument in §592. No estimate of either observable on large Wilson boxes is assumed established.

**Approximation hypothesis.** Use a common finite heat threshold $Q$ on the approximating sections. For every bounded localized contraction used below with physical radius $r$, assume the packing and commutation of the entropy argument and the single difference below on a common sequence, with approximating radius at most $C r$ and common packing constants. It suffices to have these statements separately at each fixed test scale, with the same limiting pressure observable. The full convergence (7) of that argument suffices. One may use a local net containing the bounded transforms of the time-smeared fields. Membership in that net by itself does not give approximation on Wilson sections. This is a significant open interface.

## Proof

Suppose the spectrum is gapless. For large $t$ put $A=1/t$ and fix the exponent $d>\max(5,p)$ of (1) in the rotation argument. The almost-maximizer $B$ of that proof lies between $A$ and one, and for the largest of the three curl components we have
$$
 c B^5(B/A)^{d-5}\le N(B),\qquad
 c' N(B)^2\le\sum_{i<j}\|P_{LB}W_{ij}\Omega\|^2
                    \le C B^{10} f(1/B)
$$
with a fixed $L$. Thus $1\le B/A\le C_0$ uniformly. In units of $B$, use the component $F=W_{ij}(\cdot/B)/N(B)$ attaining the largest compression. The local measurement proof for (4) gives $\|P_{LB}F(0)\Omega\|\ge c_0$ for that component, with constants independent of $A$. The portion below $\delta B$ has norm at most $C\delta^5$ by the same upper bound on the curl sum applied at $\delta B$ and the bounded shear. Choose a fixed positive $\delta$ so this is at most $c_0/4$. Hence a fixed fraction of vacuum weight lies in the scaled energy interval $[\delta,L]$.

To use the entropy argument we need bounded local probes. Smear $F$ at the spatial origin with a fixed real smooth time probability of scaled compact support near zero, with transform at least $1/2$ in modulus on $[0,L]$. Call the closed operator $V$. Its band norm on the vacuum is bounded below. It has uniform bounds on $\|V\Omega\|$ and $\|V^*V\Omega\|$. Indeed the almost-maximizer gives $\|P_{yB}F P_{yB}\|\le C(1+y)^d$ at all $y$, and on unit input and output energy shells $i,j$ in scaled units integration by parts gives
$$
 \|P_{[j,j+1)}^{\rm sc} V P_{[i,i+1)}^{\rm sc}\|
 \le C_m(1+i+j)^d(1+|i-j|)^{-m}.
$$
The adjoint agrees on the common power domain. For products, the first action on the vacuum decays faster than any power in shell number, sufficient for the second action by summation. Now truncate $V$ on the right to $|V|\le K$. The discarded vacuum norm is at most $\|V^* V\Omega\|/K$. Fix $K$ large and divide the truncated operator by $K$. By affiliation this is a local contraction, of radius $O(1/B)$, with a uniform positive vacuum weight in $[\delta B,LB]$.

## One correlation difference suffices

For that contraction $A_t$ the difference $C_{A_t}(t)-C_{A_t}(2t)$ is bounded below by a constant $d_0>0$ independent of $t$. Indeed, on the band with fixed positive weight, $tE\in[\delta,LC_0]$, where the multiplier $e^{-x}-e^{-2x}$ has strictly positive minimum. For the section contractions require only
$$
 \liminf_{\ell\to\infty}
 [C^{(\ell)}_{A_t}(t)-C^{(\ell)}_{A_t}(2t)]\ \ge d_0/2
$$
for each fixed large $t$, where $\ell$ is the section side and the two readings are the sums on the left of (7) in the entropy argument with $b=\ell$. This allows a fixed absolute error. Negative transfers contribute nonpositively. Positive transfers outside $[\epsilon/t,J/t]$ contribute at most $\epsilon+e^{-J}$ since the measure has mass at most one. Choose fixed $\epsilon,J$ making this at most $d_0/4$. The interval then carries at least $d_0/8$ of finite-section weight eventually. A fixed finite cover by bands $[\lambda/2,\lambda]$ with $\lambda\asymp 1/t$ gives a winning band on each such section, possibly different from one section to the next. In (1) of the entropy argument $D\le C t$ and $t\lambda\le C$. Take the spatial limit first, then let $t$ grow. This proves (B).

## Two alternatives to stronger matching

**Polynomial readings.** One can instead require a uniform positive lower bound for the same difference for the *untruncated* localized $V$ on the sections, together with a common upper bound $M$ on $\omega((V^*V)^2)$. Require that $V$ is closed, affiliated and has the indicated finite moments and Euclidean readings. The total transition weight is then at most $\sqrt M$. Choose $\epsilon,J$ accordingly. Once the band has fixed weight, replace $V$ on the sections by $V_K=V1_{[0,K]}(|V|)$. The discarded matrix entries have total weighted squared norm $\|(V-V_K)\rho_b^{1/2}\|_{\rm HS}^2\le M/K^2$. Restricting the norm to the band only decreases it. A fixed large $K$ retains positive weight for $V_K/K$, to which the bounded argument applies. This avoids matching the nonlinear operation across a limit.

**Ground state on each section.** If one has the packing and the difference for the normalized ground projection of rank $d_\ell$ instead, start the entropy proof in that state. In (4) there the reverse weight on the positive band vanishes. Off the band only filter leakage remains. The initial entropy is $\log d_\ell$ and the energy is zero, so one bounds $[\log M_\ell(t)-\log d_\ell]/\ell^3$ from below. If $\log M_\ell(\ell)=o(\ell^3)$, then $0\le\log d_\ell\le\log M_\ell(2\ell-t)\le\log M_\ell(\ell)$ for large $\ell$. This gives the same liminf in (6). The section ground state may still select a different vacuum or a mixture. Neither alternative proves matches for the Wilson model.

## Attempt to remove the envelope

The comparison above gives a lower bound on $B/A$. Without a shear upper bound it gives no uniform upper bound on this ratio. The thermal argument then pays $\exp[-C B/A]$. A polynomial loss in a spectral weight and a loss in that exponent have different consequences. For example $B/A=\log t$ can already erase a constant lower bound after scaling by $t^3$. This is the unproved step in that extension. Likewise, sparse dips averaged over different phases cannot be combined with a separately chosen vacuum unless the approximation hypothesis is met.

The finite controls in [bridge.py](../tests/bridge.py) test bounded truncation, the band scaling and the sharp distinction between a mass at $1/t$ and one at $(\log t)/t$. They do not test existence of the matched operators.
