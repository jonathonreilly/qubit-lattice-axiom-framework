# Round 171i. Wilson curvature two steps apart and a single-link test

22 December 2026 UTC. OpenAI Codex, one integration writer under the assigned lead ID. [Contract](../../../../.claude/science/physics-loops/ym4d-gap-20261215/GOAL.md), [obligations and requests](../../../../.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md) 88296b310, [selection and prior search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round171i.md) ec80414ad. Incoming [170i](sources170i.md) 068c435f6, renewal 8192e221b. Main 8b11ae2bb95e641494fe75ed83d108ee712fa3a9.

**The continuum mass gap remains open.** These are working arguments on the specified inputs. They give bounds on the actual Wilson law, including a lower at every even period in the stated range. They leave room for masslessness and for a positive lattice rate much smaller than $1/\sqrt\beta$. There is no nontrivial total continuum identification, proof of vacuum uniqueness or positive physical exponential. All 13 obligations and independent review remain open. No framework axiom, external solution, priority or formal verification.

## 1. The nearest periods

Use the ordinary isotropic SU(2) Wilson transfer with the projection and both spatial half weights. At even period $n=2j$ on the even spatial cube of side $s$ write $N=3s^3$, $K_i=(T/\|T\|)^i$ and $G_i=\log\operatorname{Tr}K_i$. With $a=j-k$, $b=j+k$, $1\le k\le j/2$, observe the two rows $x,z$ with density $Q=K_a K_b/e^{G_n}$ (pointwise). Set
$$
 D_a=D_{\rm KL}(Q\Vert K_a^2/e^{G_{2a}}),\qquad
 w=N^{-1}E_Q|\nabla_x\log(K_a/K_b)|^2 .
$$
Draw two independent $a$-step bridges given the same pins. Compared with the ordinary $2a$ circle the likelihood is proportional to $K_b/K_a$. Let $\eta$ be the conditional divergence per starting-row link when one of the six spatial colors at $x$ is erased and everything else is displayed, including temporal links.

[NP171i (1)–(8)](near171i.md) 9b21b85f2. For large dyadic $J$, $\beta\ge J^2$, $s,n\ge64J$, $u=\min(1,k/J)$,
$$
 \frac{G_{n-2k}+G_{n+2k}-2G_n}{N}\ge D_a/N
       \ge c J^{-3}u^2 e^{-Cn/J},\qquad
 \min(\eta,w/\beta)\ge c J^{-4}u^2 e^{-Cn/J}.
$$
At $k=1$ these give powers five and six at **individual** periods. The curvature cancels every affine term in log partition. One may use $J$ the dyadic floor of $\min(s,n,\sqrt\beta)/64$. In particular an eventual upper exponent per period on a joint growing sequence for any one of these three costs is at most $C/\sqrt\beta$ for large fixed coupling.

The signed trace in [ED152i](shift152i.md) need not keep its sign. Use it at one early separation to activate a positive squared matrix element. Read the remaining interval of length $\min(k,J)$ on the same circle. Moving from one side of that interval to the other changes the sign of the skew pairing. This forces a variance loss in one root direction. Use the first rotated arm score as the velocity for **both** arms, paying its random-time Jacobian. [FM171i (1)–(5)](moment171i.md) 23b5c8ddf proves the required fourth moment. A cube in the Gram calculation yields a sixth-power estimate on one bond. Doubling by reflection and spreading into both spare directions gives the strictly sublinear fourth-norm rectangle exponent $11/12$.

## 2. Which information survives

[ER171i](erase171i.md) afcf86e08. At $n=4d$ and $a=d$, the actual different-pins endpoint $j(0)$ of FL64 obeys
$$
           2w\le j(0)\le C\beta\sqrt{\eta}.
$$
The longer arm contributes with the negative sign in the decomposition of $w$. At every split, $\eta$ is at most the last-step increment of the common arc divergence per link. There is also a linear estimate for projections of the score on any ordered prefix.

[MI171i](info171i.md) fa3605f1d. In the original $n$ circle put $I_h=I(X_h;X_a\mid X_0,X_j)$ for $1\le h<a$. Retaining the short marked segment in the reference gives
$$
 I_h/N\ge c J^{-3}\min(1,h/J)u e^{-Cn/J}.
$$
In the other direction $\eta\le I_1/N\le C\log(1+\beta)/(n\min(n,s)^p)$ on the heat input [SH170i](heat170i.md), $p$ just over $0.2151298712$. A marked information lower cannot be transferred to the smaller unmarked cost by forgetting the segment.

[OL171i](link171i.md) e284c2542 and [BX171i](box171i.md) 98759f164. For a single link at the duplicated start let $\Delta_R$ be the mean conditional divergence from its Wilson conditional given a box of radius $R$ minus the link. Superscript $+$ includes another box at the other end. A star displays just the other links of the six incident faces. We obtain
$$
 \Delta_R\le\Delta_R^+\le C(1+R)^3\eta,\quad
 \Delta_{\rm star}\ge c J^{-8}u^2 e^{-Cn/J},\quad
 \Delta_{12J}\ge c J^{-4}u^2 e^{-Cn/J}.
$$
At fixed coupling, on an ordinary local weak limit with spectral mass in $(0,E]$, for some fixed $R$ we have $\liminf\Delta_R^{1/(4a)}\ge e^{-E}$ and $\liminf(\Delta_R^+)^{1/(2a)}\ge e^{-E}$ on the same sequence, on the DE64 and SK170i inputs. One link can detect each such band using a sufficiently large neighborhood. This does not say one fixed star sees all bands or any additional invariant.

In the separate massless scalar control of GF170i, after space first, the one-box divergence is comparable to $k^2\min(R,j)^4 j^{-10}$ and the two-box version to $k^2\min(R,j)^2 j^{-8}$. The star alone is of order $k^2 j^{-10}$. Thus even very fast power decay on a fixed box can pass a massless control.

## 3. Next decision and open checks

Prioritize an upper for the single-link law in OL (4) at **every fixed radius** with one exponent, on one common thermal sequence with a surviving, total family. At fixed starting row and opposite row the two near arms under ordinary sampling are independent. In the duplicate they share the intermediate label. Their local difference on product marks is a conditional covariance as in OL (5). Bound this covariance while discarding distant observations, and test the loss against the radius dependence in BX (2). A proof using only the six faces must also show why the band-dependent radii in OL can be dropped. A power estimate consistent with BX cannot pay the late exponential. Keep the nontrivial interacting calibration and invariant-space tests separate. Independent checks are requested on all six notes in the active part. The most sensitive steps are the two opposite signs in NP (3), the active-link exclusion in FM, the conditional comparisons in MI and the one-end adjoint in OL.

## 4. Reproduction and failures

Used Python 3.12.8, NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0 in a temporary environment with the two pinned requirements files. All four new diagnostics passed separately, outside the historical replay glob. They check finite identities only.

* [Neighbor](checks171i/neighbor.py) 7ebd3deea. A fixed displacement 0.03 first failed the positive-gain assertion with $-0.000763242$. Retained it as a negative control. Using a quarter of the first variation gave $0.00001677869$, below the conditional cost $0.001927933$. Across 145 identities the maximum scaled error was $2.83\cdot10^{-16}$. Omitting the Jacobian changed the normalization by 0.00231917.
* [Feature](checks171i/feature.py) 7ebd3deea. Monomial features versus the derivative formula gave error $5.43\cdot10^{-15}$. In 80 quaternion variations the maximum mixed error was $8.53\cdot10^{-9}$ versus 0.216 reversing the factors.
* [Local](checks171i/local.py) fa3605f1d. Direct two-bit sums and Gaussian precision restrictions gave maximum scaled error $1.55\cdot10^{-14}$ over 216 identities. Wrong adjoint and time shift detected.
* [Prefix](checks171i/prefix.py) 4cb22c90e. Four-row enumeration and the prefix likelihood gave maximum absolute error $2.78\cdot10^{-16}$ on 216 comparisons. Omitting normalization changed a result by 0.03181.

**Historical replay failed comparison.** Ran the unchanged replay.py --compare once. All 278 commands completed without a reported child assertion failure. The 861 inventory discrepancies are all paths present at 068c435f6. Six reports differed only in Python version (saved 3.12.16) and eight had numerical differences. NumPy issued divide-by-zero, overflow and invalid-value warnings in slogdet. Cause unresolved. No fixture, inventory or driver changes. The later local and prefix controls were run separately.

Inherited nice 10 and one thread for BLAS and OpenMP. Process listing and hard resource-limit attempts were unavailable. The serial runner recorded a maximum reported child peak of 160219136 bytes. Numeric lock released. Logs in /private/tmp/ym4d-mini63.UzrwaOVI/ include usage.log, neighbor.log, diagnose.log, neighbor_final.log, feature.log, local.log, prefix.log, replay.log and status.log. The supplied checkout denied writing FETCH_HEAD. Used a separate writable sparse clone, pulled and pushed only the requested branch and verified the remote. Recent commits carried the same assigned lead ID. Doctor reported matching rules and stale model rows. No configuration, main-branch or PR changes.
