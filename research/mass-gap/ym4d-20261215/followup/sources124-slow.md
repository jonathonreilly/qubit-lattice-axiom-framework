# Round 124. The information that survives on the neutral walls

21 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same family, separate contexts. Working proofs without independent or formal verification. Pure four-dimensional isotropic Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$ per face. The transfer keeps all temporal transports and both spatial halves and is divided by the actual top eigenvalue. No framework axiom, simulation, measured scale or empirical running is used. [CR59](critic59.md) and [MA59](match59.md) are present. This continues [round 123](sources123-slow.md). The mass gap remains open.

## 1. A smaller physical obligation and a quantitative obstruction

Use [MP112 (1)–(2), §4](match112.md)'s **phase** selection, with its existence, symmetry, axial and swap positivity and ergodicity inputs. Use [MA63 (2), §4](match63.md) and [PE55 (1)–(2)](period55.md). At each dyadic inverse spacing $m$ first choose the infinite-volume phase attaining the prescribed crossing at $\beta_m^{\rm ph}$. Take the auxiliary spatial torus at the same coupling, $s=m^{12}$, $S=s/m$, even $L=2d\sim C m\log S$ for fixed $C>0$. Write
$$
 g=\log Z^0_L,\qquad I_L=I(C_0;C_1).
$$
Here $Z^0$ is the normalized **neutral** trace and $C_0,C_1$ are precisely [NW124](neutral124.md)'s adjoint records with two seam averages. In particular $b$ can be dyadic of order $\min(\beta^{1/6},\sqrt m)$ with sufficiently small constant. The MP112 lower on $\beta$ makes the thickening bounded. The ordinary SU(2) law in the selected phase has no inserted seams.

On these inputs it suffices to prove, on a single common subsequence,
$$
                I_L=o(S).                                            \tag{1}
$$
The consequence is a simple vacuum and physical edge at least $2/C$ on the closed span of the **bounded buffered** generators, including the moving witness. More generally if additionally $I_L\le S^{\gamma+o(1)}$, $0\le\gamma\le1$, the lower is $(3-\gamma)/C$. No separate bound on the last level of the auxiliary torus is used. One can replace $I_L$ by $g$ in either hypothesis.

**Proof.** By NW124, $g\le I_L+o(1)$. Use [TL124 (1)–(3)](lifts124.md) with a single jump from $d$ to $s/64$. Then
$$
 D=B_d\le g+42(d/s)(\log8+g),
$$
by PE55 and the twist comparison. Thus $D=o(S)$ and $B_d\le S^{\gamma+o(1)}$. With a fixed amplitude cap per generator, the choice of $v$ in TL124 gives $M^2N=S^{3+o(1)}$ and makes the first term in TL124 (2) vanish. The fourth-root term vanishes through every $E<(3-\gamma)/C$. Use fixed-window refinement of translated reflected Grams, continuous energy cutoffs, then density as in TL124. In the limit every nonzero centered survivor after any wait $w\ge0$ has
$$
 \|e^{-(w+t)H}u\|/\|e^{-wH}u\|\le e^{-(3-\gamma)t/C},\qquad t>0 .
$$
There is no minimum overlap. This does not amplify a vanishing vector after a cutoff-dependent diverging wait. Uniformly integrable raw squares are included by clipping, but that argument does not cover all raw units. For the larger raw second-norm completion MA63 supplies simplicity on its own inputs. A positive edge there needs extra control, for example the larger auxiliary sides and amplitude allowance of MP112 (4). The replacement in [CF124](match124.md) by a finite invariant alphabet with one flag preserves such vectors but gives no uniform bound on their heights.

**A lower on the actual price.** Denote MP112's fixed crossing threshold by $\delta_{\rm mot}$, and put
$$
 f(E)=e^{-4E}-e^{-8E},\qquad
 E_*=-\tfrac14\log\left(\frac{1-\sqrt{1-4\delta_{\rm mot}}}{2}\right).
$$
For every fixed $E>E_*$ with $CE<4$, along this calibration,
$$
 \boxed{\quad g\ \ge\ c_E\min\{S,\; S^3 e^{-LE/m}/(\log S)^2\} \quad}       \tag{2}
$$
for large $m$ (constants can depend on $C$ and the fixed test). In particular for $C<2/E_*$ even (1) fails. For $C<3/E_*$ the strict neutral heat margin fails. No estimate on the bare running beyond MP112 is used.

Indeed choose readings within $o(1)$ of the supremum defining the selected phase crossing. Centering preserves the two-delay difference, gives raw norm at most one and amplitude at most two. The spectral measure of the reflected vector integrates $f$ to at least $\delta_{\rm mot}-o(1)$, by the actual delays $4m,8m$. Its mass is at most one. Since $f\le1/4$ everywhere and $\sup_{x>E} f(x)=f(E)<\delta_{\rm mot}$, the band through $E$ has norm at least a fixed $q_E>0$. In TL124 (2) use the same single jump, this time with $v=\lceil K_E m\rceil$. The spatial return term under the square root can be made below $q_E^2/16$ by choosing the fixed $K_E$ large, since the support width is $O(m)$. Either $B_d\ge c_E N$ or the fourth-root term is at least $q_E/2$, giving $B_d\ge c_E M^2N e^{-LE/m}$. Use $N\asymp_E S$, $M\asymp_C S/\log S$ and the displayed upper on $B_d$.

The additive pressure contribution $O_C((\log S)/S)$ from the eight sectors is negligible here because $CE<4$ with strict slack. For the two exclusions take $E$ close enough to $E_*$ from above.

## 2. A direct transport estimate

On the ordinary even circle, transport the next row into the frame of the present row using the intervening time links. Let $F$ be a real quaternion component of a product of $n$ distinct spatial links or their inverses. For these two rows $x,y$ and odd positive integers $p$,
$$
                  \|F(x)-F(y)\|_{2p}\le Cp\sqrt{n/\beta}.          \tag{3}
$$
Indeed their density is proportional to $H(x,y)K(x,y)$, $K=\exp(-\beta|x-y|^2/2)$, where $H$ is the positive kernel of the other arc $R^{L-1}$ multiplied by the two remaining spatial half-weights, unchanged by the frame change. Extend $F$ using quaternion conjugation for inverses. For $f_x(z)=(F(z)-F(x))^p$ apply to the Gaussian kernel in the first variable the functional
$$
 D_xK=\left.f_x(\partial_u)
 [e^{x\cdot u+|u|^2/(2\beta)}K(x+u/\beta,y)]\right|_{u=0}
$$
and similarly in the second. The integral of $H D_xD_yK$ is nonnegative by the Gaussian Fourier representation, using positivity of $H$ at each frequency with the two conjugate functions. Gaussian moments are finite. The joint generating factor divided by $K$ is $\exp(y\cdot u+x\cdot v+u\cdot v/\beta)$. The zero contraction is $-|F(x)-F(y)|^{2p}$. The others are $\beta^{-j}\langle\nabla^j f_x(y),\nabla^j f_y(x)\rangle/j!$ for $1\le j\le np$. Any coordinate derivative of $F$ on unit links is at most one in modulus. By Leibniz each derivative tensor norm above is bounded by $(4p\sqrt n)^j |F(x)-F(y)|^{(p-j)_+}$, allowing a factor two per excess undifferentiated factor. Thus for $a=16p^2 n/\beta$ and $t=\|F(x)-F(y)\|_{2p}^2$, Hölder gives
$$
 t^p\le\sum_{j=1}^{np}a^jt^{(p-j)_+}/j!.
$$
If $a\ge1$ use $t\le4$. Otherwise $t>4a$ would give after division at most $\sum_{j=1}^p4^{-j}+4^{-p}\sum_{j>p}1/j!<1$. This extends [WS124 (7)](walls124.md). At $p$ of order $\log(2+\beta)$ it gives inverse-power tails in $\beta$ at chord $C_A\log(2+\beta)\sqrt{n/\beta}$. It does not control accumulation over $m\log S$ steps.

## 3. Decision and checks

Prioritize (1) at **large** fixed $C$, or TL124 (3)'s weighted lag sum if the early price is larger. [BR124](bridge124.md), [CW124](tensor124.md) and WS124 remove every exceptional link after conditioning on fixed grids. NW124 removes raw lift signs at bounded thickening on this calibration. Try (3) for the transport between shifted grids in CW124 §4, retaining the full joint history before estimating the signed changes. A common static signal can survive both conditional exchanges. Small density on each layer alone gives no saving.

[CR124](critic124.md) separates the strict overlap route from Shannon cost. A single rare slow bit fails that strict heat margin but passes (1)'s size test on the heat side. MA63's selected phase and spatial returns are indispensable here. The zero-deleted massless gas has log heat at least $c(S/\log S)^3$ by [GA30](activation30.md) and fails both heat prices. A massive gas of mass above $3/C$ passes both. No comparison gas is assigned Wilson walls.

CW124 §5 records the Euclidean, arithmetic, adelic, simultaneous and Dedekind proof steps. TL124 §5 separately records Alpöge's outline, iterated lifts, multiplicity and common periods, and December Alpöge–Anonymous–Claude project-zeros readings. Selected Lean texts used unofficial mirrors without archive comparison or replay. No arithmetic claim supplies a Wilson estimate.

Python 3.12.16 standard-library diagnostics accompany bridge, tensor, walls, critic, neutral, lifts and match. They test the curvature algebra, exchanges, seams, spectral comparisons and adverse controls. The massless cube in the lifts diagnostic uses spacing $2\pi/S$. The new upper implication and lower use TL124 (2) directly. The higher moments in (3) have no separate replay beyond WS124's first case. All thirteen named critical obligations remain open. No independent verification, total interacting identification, or solution for SU(2) or general gauge groups follows.
