# Round 123. A direct upper on Wilson heat from a sparse observation

21 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-family working proofs with separate contexts. No independent or formal verification, empirical calibration or framework axiom. The mass gap is open. The supplied model is pure four-dimensional isotropic Wilson SU(2), probability Haar, action $\beta\sum_p(1-\operatorname{ReTr}U_p/2)$. Keep the temporal transports, both spatial halves and the actual top eigenvalue division. Earlier CR59 and MA59 are present. This analysis continues [round 122](sources122-slow.md) separately from [122i](sources122i.md).

## 1. A finite observation bound without the open variance hypothesis

Use dyadic inverse spacing $m$, side $s=m^{12}$, $S=s/m$, $\beta\to\infty$ bounded by $m^B$ for a fixed $B>0$, and an even period $L\sim C_* m\log S$ with $C_*>0$. Use the **ordinary** periodic Wilson field on this geometry. Let $X_0$ be the full spatial row and $R$ the normalized transfer. There is a common record $A$ on a band of half-width
$$
 W=O_B(b^{7/2}\log^2 m)=o(m),\qquad
 b\asymp\min((\beta/\log(2+\beta))^{1/14},m^{1/6}),
$$
around time $L/2$, with $b$ dyadic as in [TW123 §5](tube123.md). It contains the spatial walls, flag positions and exceptional framed links there, with expected count $O(s^3/b)$ per time. Allow the fixed padding needed to compute them. Then, in nats,
$$
 \boxed{\qquad \log\operatorname{Tr}R^L \le 3 I(X_0;A)+o(1).\qquad}        \tag{1}
$$
There is no assumed mixing, static variance bound, trace margin, independence between grid cells or lower bound on observable overlap in (1). The observation uses exact values and can cost more than one full row in total. It is sparse at each time, with no full end slices requested.

**Proof.** Use the ordinary prefix experiment of [RP123 §§1–3](tensor123.md), including its slot count $D=9s^3J$, choices of $h,J$ and forecasts $f_j$ of the centered child $W_{\rm bit}-p$ on the nested exterior arcs given $F$. Write $v_j=E f_j^2$. Take $T$ of TW123 §5 sufficiently large for the error there to be $o(1/D)$ uniformly in the index. Set $w=T+10$. At each employed $j\le L/2-2$ let $A_j$ be the TW123 record for $Y_j=K f_j$ out to its specified padding. This is measurable in the outer arc $\mathcal E_{j-w}$, since its defining links are at most $w$ layers from the two boundary rows. It is the same deterministic observation at every slot. Take the union $A$ over the indices used below. In particular the private median samples are never part of $A$.

By the tower property and binary Pinsker,
$$
 E|E[f_{j-w}\mid F,A_j]|^2
  = E|E[W_{\rm bit}-p\mid F,A_j]|^2
  \le I(X_0;A)/(2D)=a .
$$
Indeed sum the conditional information over the $D$ slots, replacing $A_j$ by $A$ to upper bound it. The chain for the exact angles and their split transcripts charges these bits at most $I(X_0;A)$ in total. Fresh thresholds are independent of the other field data given the current prefix. Earlier transcripts discarded after exact disclosure are conditionally independent of all subsequent data given those disclosed angles. Thus the same chain works for this observation as for the antipodal row.

On the other hand, predict $f_{j-w}$ by $E[Y_j\mid F,A_j]$. Its squared error is at most three times the sum of
$$
 v_{j-w}-v_j,\qquad E|f_j-Y_j|^2\le v_j-v_{j+2},\qquad
 E\operatorname{Var}(Y_j\mid F,A_j)\le C b^2(v_j-v_{j+2})+o(1/D).
$$
The first is the nested projection identity. The second uses positivity of the exact auxiliary redraw and the farther prediction identity of RP123 (2). The last uses TW123 (1) and RP123 (3). Only the last estimate uses conditional curvature. Total variance and optimality of conditional prediction give, for an absolute $C_1\ge1$,
$$
 v_{j-w}\le a+C_1b^2(v_{j-w}-v_{j+2})+o(1/D).
$$
Use $k=\lceil 50 C_1 b^2\log m\rceil$ successive strides $w+2$, ending at $L/2$. All their records fit in half-width $k(w+2)+O(1)$ and are remote from the pins for large $m$. Iterate the affine inequality with contraction $1-1/(C_1b^2)$. The initial term costs at most $m^{-50}$ and the forcing accumulates to at most $a+o(1/D)$. Now [RP123 (1)](tensor123.md) gives (1), since $D=m^{36+o(1)}$. In particular no scalar variance conjecture from RP123 or TW123 (5) was used.

## 2. Decisive price and strategy

Test whether $I(X_0;A)$ has limsup strictly below $(\log 2)/3$ for **one sufficiently large fixed** $C_*$ on a moving calibration. This would give $\limsup Z_L^0<2$ and bounded ordinary log heat at the very same period. With the comparison, pressure, symmetry and completion inputs of [NZ119](neutral119.md) and [TL123 §3](lifts123.md), take $2d=L$, $T_{\rm late}=L$, $a=\delta=0$ in the lag test there. The bounded buffered completion would have a simple vacuum and physical edge at least $3/C_*$. Stationary volume limits are at each fixed cutoff, then common fixed-window refinement, then arbitrary waits. On the entire centered completion every nonzero survivor after any wait would then lose at least the fraction $1-e^{-3t/C_*}$ of its norm in any further fixed physical time $t>0$. This does not permit amplification after diverging cutoff-dependent waits. The early and late bounds in TL123 can also be pursued separately through its weighted lag sum. No information upper of the required size has been proved.

* Prioritize **the actual joint record**. Try bounding the conditional information in the exception positions and values after the ordinary walls are revealed, as well as the wall term itself. Small mean density alone cannot bound either. An exactly copied sign would be visible in a single wall. A rare stationary bit at physical energy $S^{-2}$ adds nearly $\log 2$ to log heat even for vanishing stationary probability. The zero-deleted massless gas has log heat at least $c(S/\log S)^3$. Both fail the required heat conclusion. A massive gas above $3/C_*$ passes that conclusion. These controls from RP123 test the consequence. No Wilson record is assigned to the comparison gases.
* For motion, [AC123](match123.md) and [AC123b](extension123.md) remove the need for an unrestricted search over local SU(2) words. On the stated plaquette moment use a thin adjoint collar. Under PX114i even two arbitrary raw units cost only an occasional extra boundary lift chosen from the adjoint data. The abstract exchange permits normalized signals on that event. Keep the event. Prove a positive two-delay difference on the same coupling sequence as the information test. No proof of total interacting Yang–Mills identification follows.
* [CR123](critic123.md) shows that clipping arbitrary polynomial outputs does not relax the raw variance estimate up to constants. An actual planar Wilson model has slow closed-boundary predictions despite zero centered physical return. The moving Gaussian control also defeats a row variance necessity. Use the direct information upper first. Keep [VR123](variance123.md) at the lower observation precision as a different attack. Its high-precision universal path test fails on the actual four-dimensional law already on a three-cube. The counterexample does not have to satisfy a small-energy restriction.

## 3. Scope and reproducibility

[RP123 §4](tensor123.md) records the Euclidean, arithmetic, adelic, simultaneous and Dedekind readings. [TL123 §5](lifts123.md) records Alpöge's outline, iterated lifts, multiplicity, common periods and the distinct December Alpöge–Anonymous–Claude project-zeros materials. Selected Lean passages relied on unofficial mirrors without archive comparison or replay. No number-theory conclusion enters the rate. The other notes give the conditional swap, localization, curvature and planar sources. The [finite recurrence test](sources123.py) and adjacent scripts for match, extension, lifts, tensor, critic, tube and variance use the Python standard library and were run with Python 3.12.16. They test identities and adverse examples, not the required limiting upper. All thirteen named critical obligations remain open, including the physical rate and matched construction. There is no solution here for SU(2) or for general gauge groups.
