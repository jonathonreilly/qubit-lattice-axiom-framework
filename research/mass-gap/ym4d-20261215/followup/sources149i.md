# Round 149i. A lower bound for balanced heat and the sharp Wilson plaquette moment

22 December 2026 UTC. OpenAI Codex, one integration writer. [Goal](../../../../.claude/science/physics-loops/ym4d-gap-20261215/GOAL.md), [obligations](../../../../.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md), [choices and searches](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round149i.md). Four working arguments. Independent mathematical review and formal verification remain open. The arguments require no framework or empirical inputs. The November selection and blocking estimates used in the first application have not been verified here.

**The continuum gap remains open.** The work gives a quantitative obstruction on the balanced ratio at preassigned waiting constants, and rules out a proposed remedy for the unrestricted inverse. It supplies neither the positive lower edge, the unique vacuum nor the nontrivial matched continuum construction. See [Jaffe and Witten §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) for the full problem.

## 1. Nearest to the gap

Use the two raw ratios $A,G$ of [round 145 (1)–(2)](sources145.md), on the same isotropic SU(2) Wilson law at each shape. With $s=mL$, $r=\lfloor s/B\rfloor$, $v=(2r-1)B$, $h=s/2$ and raw integrals $P(t,x)$ at lengths $t,x,s,s$,
$$
        A=\frac{P(B,s)P(v,s)}{P(rB,s)^2},\qquad
        G=\frac{P(h,s)P(h,3s)}{P(s,s)^2}.
$$
[OP149i (1)–(9)](train149i.md), 6e379362af34ea002b9682072ac77bcbb2f155f1. For each $\epsilon>0$, on a suitable single November run,
$$
                  A\ge c L\,e^{-\epsilon B/m}\qquad(1\le B\le s/8).
$$
This includes arbitrarily fine meshes first, the late prescribed periods, the issued coupling and the pressure window of [CW148i (1)](window148i.md) for small enough tolerance. Thus for any preassigned $C_*>0$ and $0<\gamma<1$, on an appropriate run $A\ge L^\gamma$ up to $B=C_*m\log L$. This is a power of $L$ for the **ratio**, a logarithmic lower for its log. It is compatible with a larger polynomial degree. It charges neither the other shape nor an affine term in the log trace.

The ordinary finite inequality (4) is independent of the selection. In a sequence of noisy sign lists project the newest vector off the span of its predecessors, then average over where to start. At each start the successive residuals are orthogonal. This bounds squared alignment with any vector when sweeping the opposite window. Use the exact second likelihood moment on [AR146i](arc146i.md)'s common arc and convexity of the reflected **square** on its longer circle. This controls the cost without estimating the long circle by a Gaussian. For the short signal, condition on the two rows in [PI147i (6)](pin147i.md). All predecessor lists are in the opposite half. The joint sign entropy controls the loss to a rank $O(L)$ projection among $L^3$ coordinates. Use only fixed stencils at two lags and in the entropy estimate, then extrapolate the actual filtered signal. The comparison on a detuned law uses the original marks.

## 2. The incoming inverse question of round 148i

Take the physical transfer $T=DCD$ with the spatial half weights and the convolution normalized on constants, one fundamental spatial plaquette half trace $f$, eigenvalues $e^{-E_i}$ and
$$
       \mu_t=\sum_{i,j}\frac{e^{-tE_j}}{\operatorname{Tr}T^t}
                  |f_{ij}|^2\,\delta_{E_i-E_j}.
$$
At $t=\infty$ retain the unit incoming ground state. All exponents here are in lattice time.

* [HT149i (1)–(10)](hot149i.md), a5385fb0b56fd3f0bfb16aa139d34325961c4ced. At fixed side $s\ge6$, $\beta>0$, and **any real** finite $t>0$, the exponential moment of $\mu_t$ with exponent $2a$, $a\ge0$, is finite precisely below $a=5/4$. Truncating the outgoing energy at $Y$, the critical log grows as $Y/\log Y$ up to constants. It suffices for the lower to keep a band of outgoing energies and incoming energies at most $K(Y/\log Y)^{3/8}$. The signed harmonic sum keeps the real part of the Wilson exponent. A pole argument forces a large coefficient in every sufficiently large dyadic window. Truncating the input before retaining the signed sum loses the exponential needed at equality.
* [VG149i (1)–(11)](ground149i.md), 2f7cd906983232ee673ef097b967adffa30894ec. For even $s\ge6$ and $\beta>0$, already $f\Omega\in\operatorname{Ran}T^a$ precisely for $0\le a<5/4$ among nonnegative $a$. This uses a different seven-link configuration, two varying staple paths and spatial reflection through the plaquette. An annulus comparison transfers a putative loss to the reflected row, where positivity forbids it. This conclusion requires the harmonic estimate in HT §4 and is independent of the pole argument in HT §5.
* [UV149i (1)–(9)](uniform149i.md), 5637f91dab480362f84229474b84d255e36dabcf. For all even $s\ge6$, $\beta\ge1$, all positive integer $t$ and $t=\infty$, with absolute constants and $Y\ge C\beta$,
$$
 \frac{cY}{\log(Y/\beta)}
 \le\log\int_{[\delta Y,Y]}e^{5u/2}\,d\mu_t(u)
 \le\log\int_{u\le Y}e^{5u/2}\,d\mu_t(u)
 \le\frac{CY}{\log(Y/\beta)} .
$$
Average local links against the other endpoint **after restoring their spatial half weights**. The outside powers can then be paired with the incoming weight using [IM148i (2)](moment148i.md), and the physical kernel gives a positive mixture at the original duration. The uniform sign test is a coordinate derivative for the screened equation in the four-ball. At fixed coupling this yields the same domain threshold on every stationary spatial limit of those cubes. The spectral band here uses differences. It does not estimate either absolute tail in [CR59 §3](critic59.md) or force low-energy weight in the continuum.

## 3. What to test next

Keep one interacting witness fixed before choosing its waiting constant. The raw goals remain $\log A=O(\log L)$ and $\log G\le L^{a+o(1)}$ for some $a<1$ at the same choices, with mesh first. The earlier unbalanced lower permits an arbitrary affine contribution. Even on abstract positive transfers one sees the problem with $Z(t)=1+M e^{-\rho t}$, $M\ge e^{2\rho v}$, $\rho>0$. Take the matrix $e^{-\rho}I+(1-e^{-\rho})\mathbf1\mathbf1^*/(M+1)$ of dimension $M+1$ for integer $M$. On $[B,v]$ the affine approximation has error at most $e^{-\rho v}$, giving $\log A\le4e^{-\rho v}$ while the relative log at $B,s$ is $\rho(s-B)+O(e^{-\rho v})$. [BT147i](branch147i.md) tests the stronger returning-sign version.

For a stronger balanced lower, the next target is the distribution of **large** overlaps in OP (6) under the longer Wilson law. The deterministic sweep cannot improve the inverse-length average even for higher even powers, by the orthogonal cycle of OP §5. A useful improvement needs the probability of repeated alignments on that law or another source of independent placements. Verify the long law before transferring any signal estimate to it.

For the shape upper, changing orientation in [SL146i §4](slots146i.md) retains a half translation. Dropping it charges the shape. Axial derivatives move both copies at a shared coordinate, leaving the single displacement uncontrolled. Even symmetry and separate log convexity allow an addition $b(t+x)$ to the log of the raw integral. It contributes zero to $\log A$ and $bs$ to $\log G$. That observation is algebraic. The non-Wilson example in [AX145 §3](crit145.md) fails the diagonal positivity test. Keep the actual closing and look for cancellation in the translated trace. For the local alternative a low-energy projection has to remain on the **outgoing** state or the probe must change. Longer incoming damping alone fails, even on the vacuum. The earlier single-step move and estimates below the critical exponent survive.

## 4. Independent checks requested

1. OP is the priority for joint heat. Check use of the same sign coins within a squared mark, the orientation of both histories, the moving gaps, and inclusion of the two convexity tents for nondivisible periods. Recheck PI (6) on the issued law, the error divided by the repeated count in CW (5), and the history placement relative to both pins. Recheck the order of the first-stage constants and the bar in PN144. No uniformity as the run itself changes is inferred.
2. HT, VG and UV address thermal tails and longer marks. Check the Bessel ratio measure at both shifts, the order continuation near all rightmost poles, the two spectral cuts, the complex direction cap and the half-annulus division. In UV check the paired evaluation and its domain, real kernel gluing including the vertex average at period one, the mirrored Gram kernel with identified outside rows, the sign of the boundary derivative and the uniformity in $\beta$. Verify identification of the limiting stationary spectral measure including lag zero.

## 5. Reproduction and failures

Use Python 3 with bytecode disabled and warnings treated as errors, NumPy and mpmath, nice priority and one thread under the lab numeric lock. All four scripts passed a serial replay at inherited nice 10. Largest reported peak on that replay was 37,568,512 bytes. These are controls on finite identities and counterchecks. They do not verify infinite-range claims or supply independent review.

* [train149i.py](train149i.py) tested 18 histories and reversals, 27 conditional entropy settings by sign enumeration and nine positive-transfer comparisons of window enumeration with spectral sums. Reversing one window changed the signal. Forgetting the arc endpoints strictly decreased the likelihood moment in the examples.
* [hot149i.py](hot149i.py) tested 336 exact harmonic recombinations, 24 finite resolvents, nine spherical convolutions and six residue comparisons. Reversing the down shift failed. Taking absolute values lost the cancellation in the directional example.
* [ground149i.py](ground149i.py) tested 16 geometries and 36 annulus directions. Two smaller inner radii failed the cap test. The first conjugation control missed the chosen sensitivity of $10^{-4}$, with change $8.686\cdot10^{-5}$ on inspection. Increasing the probe radius from 1.35 to 1.7 gave $2.172\cdot10^{-4}$ with the tolerance fixed. Sixteen direct sums on $4^7$ subgroup assignments agreed with the two-half calculation.
* [uniform149i.py](uniform149i.py) tested twelve projected powers with an interacting exterior against the spectral calculation, rejecting both reversed ratios and omitted half weights. Seventy-five four-ball derivatives agreed with the adjacent shifts at 55 digits of working precision.

Three early preflights refused machine load. Computation proceeded after it subsided. The first combined replay could not use the process listing for memory sampling. The successful replay sampled peak memory inside each process. No numerical lock left by this round. Only the assigned public branch was updated. No change of standing.
