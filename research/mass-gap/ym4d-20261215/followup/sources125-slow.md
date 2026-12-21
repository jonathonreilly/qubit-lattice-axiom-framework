# Round 125. A signed approximation on rare parts of the Wilson wall law

21 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-family working arguments, not independently or formally verified. Ordinary four-dimensional pure isotropic Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$ on each face. Keep both spatial half-weights, integrate all temporal transports and divide by the true Perron value. The neutral *comparison* circle has two spatial flat-center averages. There are no such seams in the selected phase. No empirical input or framework axiom. [CR59](critic59.md) and [MA59](match59.md) are present. This continues [round 124](sources124-slow.md). The mass gap remains open.

## 1. How rare a part suffices

Take [MP112 (1)–(2), §4](match112.md)'s moving phase calibration with its stated assumptions. Use infinite volume first at each dyadic inverse spacing $m$, then the corresponding coupling on the auxiliary torus $s=m^{12}$, $S=s/m$. Fix $C>0$, take $L=2d\sim Cm\log S$ and possibly a second period $2u\in[L,s]$. Use [ST125 (1)–(4)](strip125.md)'s mesh $b$ dividing $s$, with
$$
  4\le b\le\sqrt m,\qquad b^5\log(2+\beta)\le c_*\beta.
$$
Choose $U=U_m\ge\log m$ such that $bU=o(m)$. At either period $j$ define $P_j$ to be the joint law of the two [NW124](neutral124.md) adjoint records, on independently translated grids of our choice, with wall padding $O(bU)$ and thickening $O(1+U/\beta)$. Constants in those orders are fixed sufficiently large below. Let $g_j=\log Z_j^0$ for the actual neutral trace.

Let $\nu$ be **any** submeasure of $P_j$ of mass $q>0$. It may be chosen after looking at both records. Take any signed rank-$k$ density $F$ against a common product reference as in [RK125](rank125.md). With the first norm defined without a half, put
$$
     r=q-\|\nu-F\|_1 .
$$
For each fixed $A>1$, the indicated padding and thickening can be chosen so that
$$
             \boxed{\qquad r\le k e^{-g_j}+2e^{-AU}.\qquad}         \tag{1}
$$
In particular obtaining $r\ge e^{-U}$ gives $g_j\le\log k+U+o(1)$. One can take $F=qF'$ for an approximation $F'$ to a postselected probability. No bound on signed coefficient heights and no lower bound on the mass of each retained letter is needed.

**Proof including the growing tolerance.** In [WS124 §§2–3,5](walls124.md) take $n=\lceil C_1 U/\log(2+\beta)\rceil$ candidates of length $T=\lceil C_0 b\log(2+\beta)\rceil$. By [CW124 (5)](tensor124.md) the eligible rejection probability is at most $(2+\beta)^{-8}$ after choosing $C_0$. By ST125 (4) take the single-field bracket at most $(2+\beta)^{-40}$ by taking $c_*$ small. The joint event estimate of NW124 (2) followed by two-copy Cauchy gives, for any $l$ specified failed windows of one tube and side, probability at most $8\,2^l(2+\beta)^{-10l}$ after assigning the copies. Thus no successful thinning mark costs at most
$$
 8\cdot 4^n(2+\beta)^{-5n}+(2+\beta)^{-4n}.
$$
The first term allows at least half ineligible, the second uses only the conditional thinning coins. Sum over at most $2s^3$ sides. Choose $C_1$ sufficiently large in terms of $A$. The total padding is $O(bU)$ since $\log(2+\beta)=O(\log m)$. The intervals are disjoint after padding as in WS124 and the entire band fits strictly within a half-circle.

Next take the thickening $k_0=\lceil C_2(1+U/\beta)\rceil$. In NW124 §3 a component touching the grid with at least $\lfloor k_0/10\rfloor$ marked faces costs at most $m^{C_3}\exp[-c\beta\lfloor k_0/10\rfloor]$ after summing over roots and connected sets. The counting constant is still polynomial since $k_0=o(m)$ and $j\le s$. The compact primitives and the two seam changes apply unchanged. Taking the constants large makes the sum of the four total variation errors at most $e^{-AU}$. The two separate local draws therefore recover the opposite row pair with that accuracy. This argument uses TV directly before any entropy conversion. Finally $\|P_j-F\|_1\le 1-q+\|\nu-F\|_1=1-r$. Apply RK125 (1).

For a fixed sparse choice let
$$
 b\asymp\min\{\sqrt m,(\beta/\log(2+\beta))^{1/5}\}
 \quad\text{dyadic with small constant},\qquad U=(\log m)\sqrt b.
$$
Then $bU=o(m)$, $k_0=O(\sqrt b)$ by MP112's lower on $\beta$, and only $O(s^3/\sqrt b)$ adjoint links per layer are needed by counting grid planes. The saving $e^{-U}$ can be smaller than **every** inverse power. This costs a wider band. Even smaller savings with $U=o(m/b)$ are possible if all the original SU(2) wall links are retained instead, by stopping before lift removal. Neither version supplies the saving itself.

## 2. The resulting physical test and its falsifiers

Use [TL125 (1)–(6)](lifts125.md) with its MA63, PE55, TT62, TL124 and phase inputs. It suffices, on one common subsequence of this calibration, to attain $r\ge e^{-U}$ at $L$ with $\log k=o(s)$. This gives $g_L=o(s)$ and conditional physical edge at least $21/(11C)$ on the bounded buffered completion, since $s=S^{12/11}$. More generally one may use (1) twice. For $0\le\delta<3$ it suffices to have
$$
 \log k_L+U\le S^{\delta+o(1)},\qquad
 \log k_{2u}=o(s),\qquad
 (u/m)^2(\log k_L+U+1)=o(S^3/\log S),\qquad u\ge d,              \tag{2}
$$
with the stated saving at each period. The edge becomes $(3-\delta)/C$. In both cases, after the joint fixed-window refinement, every nonzero centered survivor after any wait loses at least the fraction $1-e^{-t(3-\delta)/C}$ in norm over a fixed additional $t>0$, using $\delta=12/11$ in the first case. No minimum positive overlap is imposed. No division by a disappearing vector after a cutoff-dependent wait is justified.

For [CR125 (1)](critic125.md)'s filtered threshold $E_\xi$, the first test is impossible at $C\le21/(11 E_\xi)$, including equality. Indeed use its fixed $E_0<E_\xi$ in TL125 (5). The motion weight forces $g_L\gtrsim s$ there. The zero-deleted massless gas has $g_L\gtrsim(S/\log S)^3$ and fails the early power in (2). A fixed massive gas with mass above $3/C$ passes both heat prices. A single hidden neutral level of energy $S^{-2}$ can pass as well. No wall law is assigned to these gases. Simplicity and the control of surviving levels use the selected phase returns. Dropping them would be unsafe.

A small Shannon mean at the very same period is a stronger demand than the rank saving in (1). In [HI125 §2](information125.md)'s tuned isotropic scalar comparison, retaining the inactive atom gives a rank-one approximation of error $O(1/s)$ while the information on the two translated grids is $\gg S$ and even $\gg s$. A two-step period change suffices there. [IQ125 (3)–(5)](tensor125.md) gives a converse allowing a period shift of $o(m\log S)$ in the actual model. Its proof and RK125 §2 also work with $s$ in place of $S$ in the little-oh target and the denominator defining $v$. The wider slabs still have width $o(m)$.

## 3. Decision

Prioritize (1) at sufficiently large fixed $C$. Try a **common** low-rank approximation after integrating the interiors of the two grids, starting with a restriction on the observed adjoint data. For a concrete target use the sparse choice in §1, a sublaw of mass at least $2e^{-U}$ and first-norm error at most half that mass. Keep the full thermal normalization. If one conditions on a label with $N$ values and supplies rank $k_i$ arrays there, the summed rank may be $\sum_{i=1}^N k_i$ even for disjoint supports. A perfect copy of $N$ uniform labels attains this price with rank one in every fiber. Trying to omit the label cost is falsified by RK125 (1). Test the two-period allowance (2) before ruling out an early price larger than $s$.

[LT125](transport125.md) bounds joint long holonomy motion, including full turns. Its exponent is insufficient at logarithmic running, and small motion alone is consistent with a common static signal. Retire that direct accumulation approach as a heat proof. [AC125](match125.md) and [PO125](posterior125.md) remove the lift flag on sufficiently wide collars and charge remaining dependence across many boxes after product tilts. Pursue small-set returns of **unbounded adjoint** readings separately. On the MA63 assumptions simplicity holds on the larger raw second-norm completion. Neither the height control needed for the positive rate there nor identification with a full interacting continuum field follows.

IQ125 §3 and RK125 §3 record the primary Euclidean, arithmetic, adelic, simultaneous and Dedekind readings and their limitations. TL125 §5 separately records Alpöge's November outline, iterated lifts, multiplicity and common periods and the December Alpöge–Anonymous–Claude project-zeros texts. The selected Lean readings used unofficial mirrors without distribution comparison or replay. No arithmetic result is a premise. Additional methods and original proof locations are recorded in HI125 and AC125.

Python 3.12.16 finite diagnostics accompany the nine notes. In the long-rectangle control the unnormalized two-state matrix with diagonal three and off-diagonal one has levels four and two, so the unprojected trace is $4^p+2^p$. The checks test finite algebra, not asymptotic estimates. The union bounds and substitution in (1)–(2) are analytic. All thirteen named obligations remain open. There is no independent verification or solution of the SU(2) or general Yang–Mills problem.
