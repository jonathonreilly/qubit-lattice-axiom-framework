# CE287. A common restriction for the Wilson band and angular recovery after cube deletions

30 December 2026 UTC. Working argument on [PL220x §§1,5](critic220x-length.md), [DM254 §2](margin254.md), including its [CF155i (1)](fold155i.md) and [RC155i §2](replica155i.md) inputs. We first extend the joint face estimate of [ST227 §1](tilt227.md). The common restriction is needed for the linear comparison. The angular conclusion on [AH286](signal286.md) requires no flag. [Tests](critic287cube.py).

## 1. The crossing slab on an odd period

Use ordinary isotropic four-dimensional pure Wilson SU(2) on rectangular tori of all integer sides at least eight, probability Haar, $H_p=\beta(1-\operatorname{Tr}U_p/2)$ on each face and $\beta\ge2$. For any set $D$ of distinct faces, any fixed $0<\theta<1$,
$$
 E\exp(\theta\textstyle\sum_{p\in D} H_p)\le e^{C_\theta |D|}.         \tag{1}
$$
For every marked unit four-cube include $\exp((\theta/4)\sum_{p\subset c}H_p)$ over its 24 faces, as in ST227. Write $F(S)$ for the log expectation with a set $S$ of marked cells, $W$ for the number of cells. We show $F(S)\le |S| F(\mathrm{all})/W$.

Choose a coordinate and cut between two adjacent cell layers at a vertex plane. For even length keep also the opposite vertex plane, and reflect either half as in ST227. For odd length $2k+1$, the opposite layer is one whole slab of cells, between planes $k$ and $k+1$ counting from the cut. **Hold the entire pattern on that slab fixed.** Integrate in the cut direction. On each crossing use the temporal link integrals and both spatial half weights. A cell mark supplies its own full share of every incident face including both boundary planes. Thus the fixed slab defines a symmetric positive semidefinite kernel $J$. Indeed its spatial multipliers at both ends are identical, and the crossing coefficients at the transverse links $e$ are
$$
                       \beta_e=\beta(1-\theta n_e/4)>0 ,
$$
where $n_e\le4$ counts incident marked cells for that crossing face. Before integrating the crossing links the aligned kernel is, up to positive constants, the product of $e^{\beta_e x_e\cdot y_e}$ on unit quaternions. It is positive semidefinite by the power expansion and commutes with simultaneous vertex gauge changes even at unequal $\beta_e$. Integration projects onto invariants, preserving positivity. Multiplying on both sides by the common spatial multiplier preserves it again. This argument concerns the **fixed cell marks**, and need not work for arbitrary observables across that slab.

At fixed links in the cut plane the two arm integrations give functions $a,b$ on the ends of $J$. Apply Cauchy to $\langle a,J b\rangle$, then again in the cut-plane integration. The two squares use slab $J$ once apiece with either arm doubled. This proves $2F(S)\le F(S_1)+F(S_2)$ with the two reflected patterns. Equivalently use Hilbert–Schmidt Cauchy on the two arm products each multiplied by $J^{1/2}$. There is no ratio of partition functions on different periods.

Maximize $F(S)-|S|F(\mathrm{all})/W$ and minimize the number of disagreeing nearest-neighbor cell pairs among maximizers. If there is a disagreement, cut at it. The sum of the two marked counts is twice the original count, so both reflected patterns still maximize. All disagreements at the cut disappear. In the odd case the disagreements on the two sides of the fixed slab are preserved **in the average**, since the slab is held fixed and each incident half is copied twice in its reflected pattern. All within-slab transverse pairs stay unchanged. Other pairs away from reflection planes also count twice in sum. This contradicts minimality, proving the claim. Mark every cell incident to a face of $D$, using at most $4|D|$ marks. These dominate the desired tilt. Full occupancy has $F(\mathrm{all})=\log[Z((1-\theta)\beta)/Z(\beta)]\le C_\theta W$ by PL220x (12)–(13), using a fixed finite number of halvings and the bounded-coupling estimate if needed. This proves (1).

Compare Marek Biskup, [Reflection Positivity and Phase Transitions, Theorem 5.8, (5.34), (5.42)–(5.45), pp. 50–52](https://www.math.ucla.edu/~biskup/PDFs/private/2008-2010/Biskup-LNM08.pdf#page=50). His block argument assumes reflection positivity between neighboring blocks and maximizes over a cycle of $2n$ functions using a longest repeated block. The odd fixed-layer inequality used here is established directly from the marked Wilson crossing.

## 2. Many masks, one retained part of row space

Take stationary time first at finite side $s\ge2M$, $M/m\to A_0>0$, $\beta\sim(11/(3\pi^2))\log m$. There is no divisibility or upper growth condition on $s$. Use the actual Perron divisor and both spatial halves. Write $P$ for the ground-state transform of the integrated Wilson transfer on $\pi=\Omega^2dx$, $d(f)=\langle f,(I-P)f\rangle$. All forms and norms here allow real separable Hilbert-valued invariant functions. Gauge changes on open arms preserve the readings used below.

Use a deterministic collection $\mathcal H$ of masks. Each deletes all links contained in its closed spatial cubes of integer radii $h_i\ge1$. Their fourfold enlargements must be embedded and vertex-disjoint within that mask. For sufficiently small absolute $c_0>0$ require
$$
 A_H=\sum_{i\in H} h_i^4\le c_0\beta,\qquad
                 \log |\mathcal H|\le c_0\beta.                      \tag{2}
$$
Different masks can overlap. Let $B_H$ denote the undeleted links of the row. There exists **one** invariant good row set $G$ independent of $f$ and common to every mask, such that for $Q_H$ orthogonal projection in $L^2(\pi)$ onto functions $1_G v(B_H)$,
$$
 \|(I-Q_H) f\|^2\le C e^{-c\beta}\big(\|f\|^2+m d(f)\big)
                  \qquad (H\in\mathcal H).                         \tag{3}
$$
In particular $\pi(G^c)\le C e^{-c\beta}$ and (3) covers every unit in $P\ge e^{-a/m}$ for fixed $a$, with error uniform in the unit, after any prior wait. The coefficient $v$ is measured using the pushforward of $1_G\pi$ to $B_H$. The projection is zero outside $G$. It gives no assertion about an arbitrary extension there of an unweighted conditional mean.

For each nonempty mask use $D_H=4\max_i h_i+1$. In DM254 §2 let $\mathbb P_x$ denote the path law on $[-D_H,D_H]$ conditioned on row zero, with temporal links restored and both true Perron ends. Write $L_H$ for the event that the total scaled face action in the indicated four-cubes of radii $4h_i$ is at most $z=\zeta\beta$, $\zeta$ a small positive constant. Set
$$
 G_H=\{x:\mathbb P_x(L_H)\ge1/2\},\qquad G=\bigcap_H G_H.
$$
The empty mask has $G_H$ the whole space. At every fixed mesh all conditional laws are given by the positive kernels. These sets are gauge invariant. By (1),
$$
 \int_{G_H^c}\|f\|^2d\pi
 \le C e^{C A_H-c_1 z}\|f\|^2 + C D_H d(f).                         \tag{4}
$$
Indeed on the path, writing $u=f(X_0)$, $v=f(X_{-D_H})$, $w=f(X_{D_H})$, use
$$
 \|u\|^2\le2\|v\|\|w\|+\|u-v\|^2+\|u-w\|^2
$$
by expanding $\|v+w-u\|^2$. Multiply by $1_{L_H^c}$ and apply the definition of $G_H$. Each squared difference costs at most $2D_H d(f)$ even without the indicator. For the end product use exponential Markov at fraction $1/4$. The marked segment has norm at most $e^{C A_H}$ by taking trace powers of its product with its adjoint. In each trace the marked faces are strictly away from the joins and occur once per segment. Apply (1), then take roots at fixed mesh, where the unmarked normalized trace root tends to one. This also works on the scalar invariant end $\|f\|$. No bound on $\sup\|f\|$ enters.

If $x,x'\in G$ agree on $B_H$, their endpoint laws at $D_H$ have common subprobability mass at least
$$
              \delta_H=\tfrac12\exp[-C_2(z+A_H)] .                   \tag{5}
$$
This uses precisely [DM254 (5)](margin254.md), with the higher Haar density of $\pi$ taken first. In that orientation the law at $x'$ dominates $e^{-C_2(z+A_H)}$ times the endpoint sublaw at $x$ restricted to $L_H$. The filling comparison uses embedded disjoint four-cubes, the common row exterior, surface averaging, CF155i and the triangular integral with the prescribed disk held fixed. None requires a lattice divisibility, an eigenfunction or a polynomial bound on $s$. Only the marked norm input in DM254 (4) required the period restriction, replaced above by (1). The posterior construction in its later sections is not used.

Put $b_H(x)=E_x\|f(X_{D_H})-f(x)\|^2$. By integrating through the common mass,
$$
 \delta_H\|f(x)-f(x')\|^2\le2(b_H(x)+b_H(x')) .
$$
Conditional on $G,B_H$, average over two independent rows. Multiply by the **actual** mass of that fiber in the restricted measure $1_G\pi$ before integrating. The good-set squared projection error is at most $2\delta_H^{-1}\int b_H d\pi\le4\delta_H^{-1}D_H d(f)$. No reciprocal of the good fraction of a fiber appears. Off $G$, sum (4). Choose $\zeta$ first with $C_2\zeta$ strictly below $3\pi^2/11$, then $c_0$ small enough that $C_2(\zeta+c_0)$ is still below it, $(C+1)c_0<c_1\zeta$ and the threshold in DM254 §2 is met. Since $D_H=O(1+\beta^{1/4})$, these bounds give (3), including the empty mask.

## 3. Full interval and what the erased signs can detect

The isometry $U_H v=1_G v(B_H)$ into row space has $Q_H=U_HU_H^*$. Since $\sup_{0\le t\le1}(1-t)t^{2M}\le(2M+1)^{-1}$, (3) gives
$$
 \|P^M-Q_H P^M Q_H\|\le C e^{-c'\beta}.
$$
Here apply (3) to $P^M f$, invariant even on raw input, then take the adjoint for the other side. Thus $U_H^*P^M U_H$ captures every ordered interval level with this uniform additive accuracy, including after normalizing by its own top. No trace or eigenvector accuracy follows. The two end restrictions are substantive. This is a compression of the powered operator, not a replacement of each microscopic step.

Apply (3) to $F=w u/\Omega$ of PS287. Its squared norm is two, $Md(F)\le\Lambda$. Normalize the coefficient of $Q_H F$ to a unit vector $u_H(B_H)$, taking a fixed unit direction when zero or undefined. Everywhere
$$
 \|F-\|F\|u_H\|\le2\|F-Q_H F\|.
$$
Consequently
$$
 \int w^2\|u-u_H\|^2 dx\le C e^{-c\beta}(1+\Lambda).              \tag{6}
$$
The predictor requires only the undeleted links at inference. It does not receive the good flag. With the same Gaussian direction, classify by the sign of $g(u_H)$. The unconditional Gaussian mismatch at an individual row is at most $\|u-u_H\|/2$ by the planar angle inequality. Integrate and apply Cauchy. Conditioning on AH286 retention, a fair side and its density costs at most $40$ on the sum of unnormalized side errors. This yields mismatch at most $C e^{-c\beta/2}\sqrt{1+\Lambda}$ for the actual selected label. One may shrink $c_0$ further for simultaneous classifiers by a union bound, keeping strict slack in (3).

This holds also for a **gapped** interval edge bounded away from zero and one when $\log Z=o(p)$, since then $\Lambda=O(1)$. At collapse it remains true. A decoupled additional two-state variable retained in $B_H$ can still carry any slow sign. For that product use the same $G$ on the Wilson coordinate, apply (3) on each bit fiber and use $I-P\otimes P_{\rm bit}\succeq(I-P)\otimes I$. A ratio $e^{-1/m^2}$ defeats a strict interval loss, while $e^{-g/m}$ would preserve an existing fixed positive physical gap. Removing the bit itself would not be covered. There is no bound here for all $M$ classifications simultaneously along a path.

[SD157i (1)–(2)](solid157i.md) already controls the full conditional variance without a flag for its single-scale separated or grid placements at any fixed exponent below four. [DM254 §2](margin254.md) has the fourth-power budget for two nodal tilts. Here the linear comparison keeps one common restriction, permits the fourth-power budget on arbitrary locally separated mixed radii, and includes every side above the physical minimum. The exact same fourth-power budget with **unrestricted** full conditional variance is not established.

**Decision.** Drop an attempt to force the required AH286 lower by making the label unreadable after just these cube deletions. The conclusion (6) survives on either side of that distinction. Test a collective change beyond the budget or the accumulated conditional opportunities of PS287, retaining the ordinary divisor. No strict Wilson lower, nontrivial total matching, simple vacuum or physical gap follows.

## 4. A current path argument tested against the Wilson estimate

J. E. Björnberg and K. Ryan, [Exponential Decay in O(n)-Invariant Quantum Spin Systems](https://link.springer.com/article/10.1007/s00023-026-01690-3), Theorem 2.1, treat their loop law in dimension $d\ge1$, $0\le u\le1/2$, integer loop weight $n$ sufficiently large and inverse temperature above $\alpha_d/n$ on the stated spatial tori with periods $4k_i$. Their §3.2 proof of Lemma 3.2 follows the actual connecting loop via last exits. A fixed fraction of the resulting path has a local obstruction. Proposition 3.1 applies to events independent of boundary link type, because its §4 proof uses a coupled reflection-positive representation. Lemma 3.3 and (3.5)–(3.6) then beat the number of choices of the path and marked blocks. These hypotheses are specific to that loop model. Its integer $n$ is unrelated to Wilson mesh size.

One portion can be tested directly. On the PS287 path with ends $v_T$, call two distinct interior faces adjacent if they share an edge. For a prescribed starting face and fixed $0<\alpha\le1$, the probability of some simple path of $l\ge L$ faces with at least $\alpha l$ actions $H_p\ge t$ is at most
$$
            q_T^{-1}\sum_{l\ge L}20^{l-1}
                      \exp[(C_{1/2}-\alpha t/2)l].                    \tag{7}
$$
Use only faces strictly between the endpoints. For a fixed path apply (1) at fraction $1/2$ by the segment norm argument of (4). The total action is at least $\alpha tl$, and there are at most $4(6-1)$ neighbors per face. Thus for large fixed $t$ this decays exponentially in $L$ whenever $q_T\ge1/2$. A free starting point costs at most $6Ms^3$. The estimate continues to hold after tensoring with a hidden bit since each marked segment gains only a contraction. In particular (7) still holds on collapsing products, where PS287 proves persistence of the selected sign. No implication from sign persistence to such a path on the pure Wilson theory is known. The missing geometric implication, not the path count, is decisive for this proposal.

Search on 30 December 2026 covered the branch records DM254, SD157i, CF155i, ST227, PL220x, DE269, AH286 and sources286, main code and open PR queries for odd torus, odd chessboard and marked slab, and primary literature on maximal Markov type and reflection positivity. See [sources286](sources286.md) separately for the OpenAI shared tensor labels and the distinct Alpöge remark and December verification record. Here one common Gaussian functional is used on all rows and recovered directions. The label tests and mask ensemble do not create independent preparations or copies of the transfer. No arithmetic result is used. The diagnostics enumerate noncommuting positive layer products, including odd cycles, and show failure for an entrywise positive indefinite slab and for extrapolation of the restricted conditional mean.
