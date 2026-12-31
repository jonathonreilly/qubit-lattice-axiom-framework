# HV307. A narrow Wilson history controls the whole row overlap

31 December 2026 UTC. Same-family working proof with [finite tests](vacuum307.py). Use [VG264 §§1–2](vacuum264.md), [MT200 §§2–4](match200.md), [BP302 §§1–5](extension302.md) and [TV306](votes306.md) with their stated inputs. No empirical premise, heat assumption or independent verification.

Use isotropic pure four-dimensional Wilson SU(2), probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, at the same $0<\beta<\infty$ on every volume in a comparison. Take any stationary infinite Gibbs law. Write $\Pi$ for the joint translation invariant projection. For $b\ge2$ real gauge-invariant readings of raw second norm at most one in an even $w$-cube, let $\gamma$ be the smallest eigenvalue of the Gram of their $\Pi$ projections.

On the auxiliary even spatial side $s\ge8$ take ordinary stationary time, both spatial half weights, integrated temporal links and the actual Perron divisor $\lambda_s$. With bulk log pressure per site $P_\infty$ and BP302's scalar levels $1=r_0>r_1\ge\cdots$ counted with multiplicity, set
$$
 d=\log\lambda_s-s^3P_\infty\ge0,\qquad
 M_*=1-\frac{2(1-e^{-d})}{1-r_{b-1}},\qquad
 L(u)=\exp(C\sqrt{\log(e/u)})\quad(0<u\le1).
$$
The scalar space fixes vertex gauge, flat flips, all spatial translations and signed spatial permutations. For $M_*>0$, with an absolute $C$ sufficiently large,
$$
  \boxed{\displaystyle
  \sqrt\gamma\le C_b w\left(\frac1s+\frac{d}{M_*}L(M_*)\right).}       \tag{1}
$$
Also $\sqrt\gamma\le C_b (w/s)L(M_*)$ if $M_*>36wd$, with this last restriction relaxed to $M_*>0$ for row readings. The proof controls the full overlap of the two row mixtures, including the region of arbitrarily unequal densities in TV306 (6).

## 1. No length cost along one axis

Use the infinite law here, never the auxiliary cylinder. Let $h$ be a gauge-invariant reading in the future in a spatial cube of even side $\ell\ge2$, with **arbitrary time extent**. Write $Vh$ for its reflected vector, $R$ for the infinite law's positive time contraction and $e_0=-\log R$ in lattice units, allowing infinity. Then
$$
 \|1_{(0,u]}(e_0)Vh\|^2\le C\ell u\,\|h\|_2^2,\qquad u>0 .           \tag{2}
$$
First take a finite history. Use the raw translation measure $\rho_h$ of just the three **spatial** angles $p$, with $|p|=\max_j|p_j|$ on the principal cube and probability Haar. We claim
$$
 d\rho_h(p)\le C\ell |p|^{-2}\|h\|_2^2\,dp
 \qquad (0<|p|\le c/\ell).                                          \tag{3}
$$
Here and below a bound off the origin leaves its atom untouched.

We give the dimension change in MT200 §§2–3. Suppose first that $h$ is odd about the spatial midpoint plane normal to $i$. Conditional on the two other spatial angles, the Fourier coefficients along $i$ are real nonpositive from lag $C_0\ell$ on. Indeed apply reflected positivity halfway between disjoint copies to arbitrary tangential translation polynomials of the mark. Reflection changes sign and commutes with those polynomials. Testing their squared moduli yields the assertion for the conditional measures. Nonnegative Fejér sums at zero bound the sum of absolute tail coefficients by $O(\ell)$, since each earlier coefficient has modulus at most one. The conditional density is bounded by $C_1\ell$. Thus the strip $|p_i|\ge c_1/\ell$ carries at least half the conditional mass for sufficiently small absolute $c_1>0$.

On that strip the conditional angular density in either other spatial coordinate $j$, given the remaining two, is also bounded by $C\ell$. Indeed the disjoint lags at $r+n$, $r=O(\ell)$ beyond the $j$ width, have the form $\int x^n\,d\nu(x)$ for a measure of variation at most one in the conditional normalization. This is MT200 §2's two reflected vectors, with tangential polynomials in the retained angles alone. The forward and reversed diagonal measures are bounded by the same raw tangential marginal by contraction. Conditional Cauchy gives the variation bound. The reverse cone $\sqrt x|1-e^{ip_i}|\le1-x$ on the reflected $j$ transfer gives $x\le1-c_2/\ell$. Summing the geometric tail and the first $r$ coefficients proves the density bound. No time width enters. Keep $i$ while successively integrating the other two angles on the strip, ignoring a removed coordinate in the next test. The strip marginal on those two angles is bounded by $C\ell^2\|h\|_2^2$ times Haar. By the half-mass property this bounds their full marginal up to two. Reinsert the $i$ conditional density to obtain $C\ell^3\|h\|_2^2$ for all three angles.

For general $h$, split into even and odd parts in $i$. Apply the odd bound in a cube of side $3\ell$ to $(\tau_{\ell e_i}-\tau_{-\ell e_i})h_{\rm even}$. Its measure is $4\sin^2(\ell p_i)\rho_{h_{\rm even}}$. Take $i$ maximizing $|p_i|$ on the region of (3), use $|\sin(\ell p_i)|\ge c'\ell|p_i|$, and combine the two parts by spectral Cauchy. This proves (3).

At $p=0$ the raw spatial projection is $\Pi$ by VG264 §2 and its axial input. Spatial averages intertwine with $V$ by contraction, so that part of $Vh$ is fixed by time translation. Conversely the cone forces spatial angle zero at transfer one. On $(0,u]$ the time cone restricts $|p|\le C_3u$ for small $u$. The reflected spatial measure is dominated by the raw one. For $C_3u\le c/\ell$ integrate (3), using $\int_{|p|\le v}|p|^{-2}dp=24v/(2\pi)^3$. Otherwise use contraction with an enlarged constant. Approximate by finite histories in second norm to include the entire future tube.

Consequently for two real such histories $F,G$ facing each other across a gap $n\ge1$, each in its own transverse cube of side $\ell$, along any axis,
$$
 \left|E(FG)-E[(\Pi F)(\Pi G)]\right|
                 \le C\ell\,\|F\|_2\|G\|_2/n .                       \tag{4}
$$
Use the two reflected vectors at the facing planes. The invariant pairing follows by taking Cesàro averages of additional separation as in VG264 §2. On its complement each squared norm after $R^{n/2}$ costs at most $C\ell/n$ times its raw square by integrating (2) against $ne^{-nu}\,du$. Cauchy proves (4). The estimate holds again after conditioning on any invariant event of positive probability by [RM302 §2](critic302.md). In particular it is uniform over rare marks.

## 2. Three separated votes at each scale

Assume $\gamma>0$. Use the $b$ conditioned laws $\nu_i$ of TV306 §1, on which for the vector $f$ of readings
$$
 |\Pi f-a_i|<\delta t_i/8,\quad \Pi|f|^2\le4t_i^2,\quad
 |a_i-a_j|>\delta(t_i+t_j),\qquad \delta=\sqrt{\gamma/(18(b+1))}.
$$
Take $\ell$ the ceiling of $D_b w/\sqrt\gamma$ in multiples of $w$, with $D_b$ large. In one spatial $\ell$-cube average $f$ at stride $w$ in the three spatial directions over a common duration $w$. Vote for $i$ if the average lies within $\delta t_i/2$ of $a_i$. These votes are disjoint. Under $\nu_i$ the conditional probability given the invariants of failing to vote for $i$ is at most $1/60$. Indeed BP302 §2 bounds the variance about $\Pi f$ by $C t_i^2(w/\ell)^2$ using the summable-in-average spatial kernel $(1+|z|)^{-2}$ in stride units. Apply Chebyshev also on every further invariant conditioning.

Enclose the vote in a time interval of length $T_0=D\ell$ for an absolute integer $D$ with $C\ell/T_0\le1/60$ in (4). Set $T_k=5^kT_0$. At the next scale keep the first, third and fifth of five consecutive child intervals and accept a label receiving at least two of their votes. An abstention counts as failure under the intended label. Disjointness persists. Let $q_k$ bound the conditional failure probabilities uniformly in the labels. For each pair of child failures the invariant contribution is at most $q_k^2$ and (4) bounds the remainder by $5^{-k}q_k/60$. The same holds under every further invariant conditioning, hence for the conditional probabilities. Failure requires a pair. Thus one can use
$$
 q_0=1/60,\qquad q_{k+1}=3q_k(q_k+5^{-k}/60),\qquad
 q_k\le\frac{10^{-k}5^{-k(k-1)/2}}{60}.                             \tag{5}
$$
Indeed $q_k\le5^{-k}/60$ gives the factor $5^{-k}/10$ for the next step. No independence or Markov property of the observed record is used.

In the seven spatial boxes of [NS110a §3](neutral110full.md) place one such cube each. If $\ell$ does not fit then $\sqrt\gamma\le C_b w/s$ already. At every displacement at least four boxes are safe. Each reproduces its whole history. Accept a label globally if at least four boxes accept. The events are disjoint and the failure under each corresponding extension is at most $7q_k$ by a union bound before displacement averaging.

## 3. The scalar comparison

Fix the BP302 §3 odd zero and the two mixture roots $h_\pm$, with weights $\sigma,\tau>0$ and $\sigma^2+\tau^2=1$. Their row overlap $y=2\sigma\tau\langle h_+,h_-\rangle$ obeys
$$
 M_*\le y\le18dT_k+4\sqrt{7q_k}.                                     \tag{6}
$$
This uses BP302 §§3–4 exactly as in TV306 §2. The first inequality uses the one-step energy on the difference of the roots. For the upper use the two unions of label events by sign. On time $2T_k$ with $x=dT_k$ the weighted sum $S$ of the two deficits $2x-\mathcal E_{2T_k}(h_\pm)$ is at most $4x^2+2xy$ by spectral comparison, where $\mathcal E_t(h)=\langle h,(I-R_s^t)h\rangle$ on the cylinder. The reflected double failures give $y\le x+2\sqrt{7q_k}+2\sqrt S$. Absorbing $\sqrt{8xy}\le4x+y/2$ gives (6). No comparison of $\Pi$ with a finite-cylinder projection was made.

Take $k\le C'\sqrt{\log(e/M_*)}$ large enough that $4\sqrt{7q_k}\le M_*/2$ by (5). Then $M_*\le36dT_k$, giving (1), including the contradiction when $d=0$ and $\ell$ fits. More directly for $0<z=d\ell\le1$ choose $k$ using $z$ in place of $M_*$. Then $y\le C z L(z)$, and $y=0$ for $d=0$ by sending $k$ to infinity. In particular this bounds $y_{\rm skew}(\kappa)$ for every $\kappa\ge1$ simultaneously.

Alternatively perform the same vote recursion along one **spatial** axis, keeping the other two widths at $\ell$ and the time width at $w$. If $T_k$ fits inside each of the seven boxes, (6) now holds with duration $w$ instead of $T_k$. For row readings use BP302 §3's direct row comparison without duration cost. With $k$ chosen using $M_*$, the stated spatial hypotheses force nonfit, so $s\le C T_k$, proving the second bound.

## 4. Scope and tests

At inverse spacing $m\to\infty$ use the unselected stationary time then spatial limit at each cutoff and the common buffered completion of [SH229 §3](shell229.md) with BP302 §5's convergence, raw norm and density inputs. On even auxiliary sides with $s/m\to\infty$ it suffices that
$$
      M_*>0,\qquad md\,L(M_*)=o(M_*)                                  \tag{7}
$$
to give $\dim\ker H<b$. Indeed $b$ independent projected real generators would lie in a common $w=O(m)$ box with bounded raw norms. Their invariant Gram after rescaling would have $\gamma$ bounded below on a set of the chosen ultrafilter, or eventually for converging Grams. To pass the exact atom use VG264 §2's uniform off-atom return bound at fixed physical delay and send that delay to infinity last. This contradicts (1). For $b=2$ this gives simplicity with the vacuum present. The right side of (1) also replaces $C D$ in the proof of TV306 (5) for discrimination of any two stationary laws.

Condition (7) includes $md=o(M_*^{1+\epsilon})$ for every fixed $\epsilon>0$, in particular the exponent $3/2$ asked about in TV306. At the illustrative scales $M_*=v$, $m/s=v^{1/2}$ and $md=v^{4/3}$ as $v\downarrow0$, (1) forces vanishing while neither TV306 (1) nor BP302 (1) does. These are algebraic controls. A slowly refreshed bit with retention $1-n^{-2}$ has normalized correlation tending to one across $n$ steps, violating (4) for fixed $\ell$ despite trivial invariants. A frozen bit forces the invariant subtraction in (4).

For matching, even entire future histories in a spatial $\ell=o(m)$ cube with raw norm $o(\sqrt{m/\ell})$ lose all fixed positive bands and the positive return after every fixed physical buffer by (2). No conclusion concerns an arbitrary renormalization after waiting. The power is sharp on the geometry inputs. Use the free lattice scalar of [TS228 §3](thin228.md) at mass $\mu/m$ with either $\mu=0$ or $\mu>0$ fixed. Take $h=m^{-1/2}\sum_{j=0}^{m-1}\phi(j,0)$. Its raw variance is comparable to one. Indeed its four-angle integral has the time Fejér kernel of mass one times the reciprocal lattice precision, bounded above after spatial integration by integrability of $|p|^{-2}$ and below by bounded precision. The reflected measure in spatial angles is
$$
 \frac{|\sum_{j=0}^{m-1}e^{-j\omega}|^2}{2m\sinh\omega}\,dp,\qquad
 2\cosh\omega=2+(\mu/m)^2+4\sum_i\sin^2(p_i/2).
$$
On $1/m\le |p|\le2/m$, $m\omega$ stays between positive constants. The density is comparable to $m^2$ and the volume to $m^{-3}$, giving order $1/m$ there even after an $m$-step gap. Both mass choices pass. Likewise $d=0$ with $r_1=e^{-2\pi/s}$ passes (7) while $-m\log r_1\to0$. A frozen extra scalar violates the positive denominator.

**Method comparison.** Marcelo Hilário, Marcos Sá, Remy Sanchis and Augusto Teixeira, [Percolation on stretched lattices, §3, (3.7), Lemma 3.2 proof, (3.17) and (3.20)–(3.22)](https://link.springer.com/article/10.1007/s00440-026-01470-4#Sec3) (2026), separate a single inherited defect from several bad subintervals and use independence in (3.21) for their independent stretching variables. Here a single defective child cannot defeat a vote. A pair costs the extra term in (5), since the product in their (3.21) need not hold. Their probability estimates are not inputs. Default-branch and open PR searches for “vacuum phase testing Wilson overlap” and “Wilson majority pressure Hellinger” returned no matches.

**Decision.** Use (7) on the same logarithmic tuning. Next bound $2(1-e^{-d})/(1-r_1)$ on actual auxiliary Wilson cubes with a positive margin large enough for (7), or exhibit a scalar obstruction on that tuning. A second comparison for $M_*$ of order $md$ would need to avoid paying for the full deterministic duration in (6). No such pressure estimate, total interacting identification, unselected simple vacuum or positive physical edge is established.

## 5. The positive band of an arbitrarily long sheet

The following extension addresses matching on large physical widths. Use [TS228 §§1–2](thin228.md) on the same infinite law as §1. Let $h$ be a gauge-invariant future reading of unit raw second norm with link endpoints in a box of widths $w,w,L,N$ in **any order**, $2\le w\le L\le N$, with even widths. Write $\mu(I)=\|1_I(e_0)Vh\|^2$. Then for $u>0$,
$$
 \mu((0,u])\le C\min(1,Nu)\frac{\log(1+Lu)}{\log(1+L/w)},\qquad
 \mu([u,2u])\le\frac C{1+\log^+(1/(wu))}.                            \tag{8}
$$
The first permits $N=\infty$ and the second permits **both** $L=N=\infty$, by approximating in raw norm. The first recovers (2) for $L=w$ without fixing the orientation. The second concerns a positive annulus and does not include arbitrarily low energies.

Choose the first thin coordinate $a$ spatial, call the others $b,c,d$ in width order, and put $r=(w,w,L,N)$, $\delta=wu$, $D=L/w$, $B=N/w$. It suffices to treat $\delta$ sufficiently small. Write $q,p_b,p_c,p_d$ for the stride-$r_i$ raw angles and $\rho$ for their measure. Define
$$
 W=\prod_{i=b,c,d} \min(1,(r_i u/|p_i|)^2).
$$
Each factor at zero angle is one. The time cone forces each spatial angle into $|p_i|\le C r_i u$ on the band. In time average the future reading over $\lceil1/(r_i u)\rceil$ successive stride translates starting with itself. Its reflected multiplier is at least $e^{-1}$ on the band and its raw squared multiplier is bounded by the time factor of $C W$. Use raw contraction after the spatial projections. The exact $q=0$ contributes only a time invariant by TS228 §2. Thus
$$
                     \mu((0,u])\le C\int_{0<|q|\le C\delta} W\,d\rho. \tag{9}
$$
Only on the raw side split into the sixteen parity pieces about the box midplanes, paying a constant by spectral Cauchy. Normalize each nonzero piece separately.

For an $a$-even piece, let $\eta(dx,dp)$ be its reflected joint measure in direction $a$, $x=-\log(R_a^w)$, retaining the three tangential angles. Set $A_v^W=\int_{v/2<x\le v} W\,d\eta$ at dyadic $v\le1/8$. Put $z=\min(v,\delta)$. The weighted version of TS228 (3) is
$$
 A_v^W\le C\frac{(z/v)\min(1,Dz)\min(1,Bz)}{1+\log\min(D,1/v)} .         \tag{10}
$$
Indeed the cone on this octave gives $J=\{|p_i|\le C r_i v/w,\ i=b,c,d\}$. For $\max(v,1/D)\le q\le3/2$, TS228 (2) after subtracting its nonnegative value at $\pi$ gives
$$
 c A_v^W\,v\,dq/q^2
 \le\int 1_J W\,\rho(dq,dp)
 \le C(z/q)\min(1,Dz)\min(1,Bz)\,\rho_a(dq).
$$
In the second inequality keep $q$ and successively remove the other angles. Their conditional densities are at most $C(1+w/(r_i q))$ by the reverse cone, including all stride aliases. The integral of each factor restricted to $J$ against Haar is at most $C\min(1,r_i z/w)$. Multiplying by $q/v$ and integrating proves (10).

Each such octave costs at most $C\min(1,\delta/v) A_v^W$ in (9), by integrating the positive remainder of TS228 (2). The background costs at most $C\delta^2\min(1,D\delta)\min(1,B\delta)$. Indeed for the even piece the term at $\pi$ and the remainder at $x>1/8$ are uniformly bounded by a constant times the conditional mass on $1\le |q|\le 3/2$, by the explicit positive numerator there. At $x=0$ the remainder vanishes off zero. For an odd piece the whole conditional density is at most three with no atom, so the strip $|q|\ge1/3$ carries at least half the mass. In both cases use the preceding reverse bounds on the strip with $W$ alone and pay $C\delta$ for the small $q$ interval.

For $D\delta\le1$, the sum at $v\le\delta$ is bounded by $C D\delta\min(1,B\delta)/(1+\log D)$ by geometric summation. Above $\delta$ keep the factor $(\delta/v)^2$ from (10) and (9). Up to $v=D^{-1/2}$ the denominator is comparable to $1+\log D$, and the remaining geometric weights sum to $O(D^{-1})$. For $D\delta\ge1$ the result is trivial when $\delta\ge D^{-1/2}$. Otherwise $v\le1/D$ costs $C/(1+\log D)$, there are $O(1+\log(D\delta))$ intermediate octaves through $\delta$, and the upper tail uses the same squared factor, splitting at $D^{-1/4}$ instead. This proves the first bound.

For the second take $n=w\lfloor1/\delta\rfloor$ and replace $h$ by $h-\tau_{n e_{\rm time}} h$ **before raw contraction**. Its reflected multiplier is bounded below on $[u,2u]$. Thus in (9) one may replace $W$ by $|1-e^{in\theta}|^2$ with $\theta$ the unit time angle, and use the raw measure retaining that angle. Use the original parity pieces of $h$. The conditional identity in $a$ works with the unit time angle since it is tangential. In the octave bound omit the $c,d$ restrictions entirely and use only the two thin strides as in TS228 immediately after (3). That gives $A_v^1\le C/(1+\log(1/v))$. On this reflected octave the cone gives $|\theta|\le Cv/w$, so the new multiplier costs at most $C\min(1,(v/\delta)^2)$. The background costs $C\delta$ by the bounded multiplier. Therefore
$$
 \mu([u,2u])\le C\delta+
 C\sum_v\frac{\min(1,\delta/v)\min(1,(v/\delta)^2)}{1+\log(1/v)} .
$$
Split at $\delta$ and $\sqrt\delta$ to obtain (8).

At $w=o(m)$ even a joint reading of two entire longitudinal directions loses every fixed compact physical band strictly above zero if its raw norm is $o(\sqrt{\log(m/w)})$. This includes nonlinear readings with no restrictions on the number or correlation of the observed paths. One unrestricted length and $L=O(m)$ suffice for the first bound through arbitrarily low positive energies. The gapped and massless square sums of TS228 §3 attain the inverse logarithm on a physical annulus. Its massless square of side $m^2$ retains a collapsed component, showing why the second statement cannot reach all the way to zero. Thus any putative nonstatic matching by such sheets must pay for the growing normalization, or use support leaving this class. An arbitrary nonlinear function of records in incompatible orientations need not be covered.

Main and open PR searches for “Wilson thin sheet positive spectral annulus” returned no matches. The inputs and free-field controls here come from TS228. The time difference in the second bound is essential to exclude the accumulated very low octaves.
