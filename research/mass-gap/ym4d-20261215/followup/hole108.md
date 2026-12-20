# RH108. Removing both neighboring time rows for a fixed hole

20 December 2026 UTC. Working argument using the surface gauges and paths of [BG107 §§2–3](bulk107.md) and [CHM58 (1)](chm58.md), and the buffered tail [BG107 (2)](bulk107.md). Same family, separate contexts. These inputs and the proof below need independent verification. No empirical scale, continuum law or framework assumption.

## 1. Physical estimate

Use pure isotropic four-dimensional SU(2) Wilson theory, probability Haar, $h_p=|1-U_p|^2/2$, weight $\exp(-\beta\sum_p h_p)$, periodic spatial side $n$, infinite stationary time first. The row law is the squared positive vacuum times Haar. The reversible transition $0\le P\le I$ divides by the Perron eigenvalue and conjugates by that vacuum. Write $d(f)=\langle f,(I-P)f\rangle$.

Delete from row zero a **fixed** set $D$ of spatial links in an embedded finite cube. Let $S$ consist of all the other links of that row, and $Z$ additionally of both adjacent rows and the intervening temporal rails. Initially suppose the two ends of each deleted link can be joined along undeleted row links inside a fixed larger cube. This includes three parallel links on consecutive transverse lines. For every $\varepsilon>0$ there are $c>0,C,\beta_0,n_0$ depending on $D$, the detours and $\varepsilon$ such that for every $n\ge n_0,\ \beta\ge\beta_0$ and every square integrable row reading,
$$
 E\operatorname{Var}(f\mid S)
 \le e^{\varepsilon\beta}E\operatorname{Var}(f\mid Z)
       +C d(f)+C e^{-c\beta}\|f\|^2
 \le C e^{\varepsilon\beta}d(f)+C e^{-c\beta}\|f\|^2.             \tag{1}
$$
The second inequality uses prediction by $f(X_1)$, with mean square cost $2d(f)$. The final inequality also holds for an arbitrary fixed set $D$, by enlargement and gauge averaging below. In particular the conditioning on the left retains **no** time neighbors. Simply applying an angle estimate conditional on $Z$ would miss the entire variation of $E[f\mid Z]$ at fixed $S$.

For a unit vector centered conditionally on $S$, $d(f)\ge c_\varepsilon e^{-\varepsilon\beta}$. This is a form bound and need not persist after a wait since the conditional centering can be lost. In the other direction, let $j\to\infty$ with $\liminf \log j/\beta>0$, $\beta\to\infty$ and $n\to\infty$. On the **whole** spectral band $P\ge e^{-H/j}$, with $H<\infty$ fixed, (1) makes the squared error of prediction from $S$ at most $C(e^{\varepsilon\beta}H/j+e^{-c\beta})\|f\|^2$. Choose $\varepsilon$ below the liminf. This applies to any normalized survivor in that band after any wait, however small its initial weight. For an arbitrary normalized survivor use its actual $d(f)$ in (1). No scale relation between $n$ and $\beta$ is needed beyond embedding.

## 2. Fixing a punctured row

Here is the extra boundary estimate. Fix a central radius $m$ containing $D$ and all detours, and a threshold $u>0$. There exist a fixed radius $R>2m$ and $\eta,b>0$ with the following property. Pin all undeleted spatial row links inside the radius-$R$ four-cube within chord distance $\eta$ of identity in some common vertex gauge. Pin the surface and exterior arbitrarily, consistently with those pins. Then
$$
 \Pr\{H_m\ge u\mid\text{pins}\}\le C e^{-b\beta},                 \tag{2}
$$
where $H_l$ sums all plaquette costs of the closed radius-$l$ cube. The assertion also holds with only the row pins by conditioning. The pin-free tail from BG107 cannot be applied across this frozen plane.

First let the specified row links equal identity. For $r>m$ the equator of the boundary $\Sigma_r$ consists entirely of identity links. Complete the top hemisphere by a fictitious bottom hemisphere with all links identity. Apply the BG107 surface gauge on this closed boundary, using the small-action estimate (3) there for $rY\le c_0$ and CHM58 (1) at $L=\lfloor r/100\rfloor$ otherwise, where $Y$ is its face action. Thus the fourth sum of edge errors is bounded by **both** $C Y$ and $C rY^2$ for large $r$. With reflection $\sigma$ in time zero, replace the gauge on the real half by
$$
                      k(x)=g(x)g(\sigma x)^{-1}.
$$
It is identity on the equator. In the convention $|g(x)-U_{xy}g(y)|$ the new error is at most the old error plus the reflected fictitious error by bi-invariance. Do the same on the bottom half, using a separate flat completion. The gauges agree at the equator, and the two fourth-sum bounds hold with $Y_r$ the genuine whole surface action.

Use the radial taper in BG107 (4) on the glued gauge. Round equatorial vertices within the equator and choose joining paths for projected equatorial edges in the equatorial cubical two-sphere. Such paths have bounded length since the projected endpoints are a bounded distance apart on incident or equal faces for large $r$. These choices retain the bounded fillings on the full three-dimensional surface and the bounded multiplicity at each depth used there. Every such equatorial transporter is identity. Extend the boundary gauge by identity on the interior row before undoing it. This fills the row with identities, including the hole, and is an admissible competitor. The full taper has cost at most $CrY_r$. For thickness $\lfloor \delta r\rfloor$, $0<\delta\le1/100$, $r\ge2/\delta$, the cost is at most $C\delta rY_r+C\delta^{-3}$ by the fourth sum and $L^{-2}z^2\le z^4+L^{-4}$. Here $C$ is absolute.

An absolute minimizer in the large cube minimizes in each concentric inner cube with these frozen row values. Average the two bounds over $l<r\le2l$, using $\sum_r Y_r\le H_{2l}-H_l$ and adding back the surface cost if needed. For sufficiently large $l$ above the hole,
$$
 H_l\le q H_{2l}+C_\delta,\qquad H_l\le\theta H_{2l},
 \qquad q<1/32,\quad 0<\theta<1
$$
after fixing $\delta$ small. Apply the first from $l\asymp R^{1/6}$ toward $R$, with the crude terminal bound $CR^4$, giving $O(1)$ there. Apply the second from a fixed sufficiently large radius through that intermediate scale. Hence $H_m=o(1)$ uniformly on all such minimizers. No entropy estimate for a gauge forest crossing the frozen plane is needed.

Choose $R$ so the last bound is $<u/2$. On this **fixed** compact cube the minimum over the free variables is continuous in the pins. By compactness, for all sufficiently small perturbations $\eta$, $H_m\ge u$ costs a uniform positive excess above that minimum, or is impossible. A fixed positive Haar mass around a minimum has excess at most half that amount, uniformly in the pins. This proves (2) with the finite Wilson conditional law. Unchanged Perron factors cancel outside this local resampling.

## 3. Uniform center comparison and exceptional readings

Call $S$ good if its local pins admit the gauge of (2). Choose such a gauge from $S$ alone, for instance by a countable dense search with a strict tolerance, reducing the tolerance for guaranteed success by half. Extend vertex gauges arbitrarily. Let $B_S$ be the cap where every selected link is within $\rho$ of identity in this gauge. Choose $\rho$ first, then $u,\eta$ small. A detour and its deleted link form a fixed contractible loop, a finite product of conjugated face boundaries or their inverses in the central cube, enlarging $m$ at the outset if necessary. Thus on $H_m<u$ each selected link is within $C_D(\sqrt u+\eta)$ of identity. By (2), for good $S$,
$$
                \mu_S(B_S^c)\le C e^{-b\beta},                   \tag{3}
$$
where $\mu_S$ is the selected-link law given $S$.

Let $A$ be the row event that $S$ is bad or the selected point is outside $B_S$. This implies that some spatial plaquette in the fixed larger row cube has cost above a fixed positive threshold. Indeed a tree gauge on the entire row cube makes all its links close to identity when every face is sufficiently close, by the same finite loop argument. This supplies a good gauge on $S$. In the actual chosen gauge the detours still give membership of $B_S$. By BG107 (2), a union bound and a sufficiently distant **fixed** row $X_l$, increasing $n_0$ for the buffers,
$$
 E[1_A|f(X_0)|^2]\le 2E|f(X_0)-f(X_l)|^2+2E[1_A|f(X_l)|^2]
             \le 4l d(f)+C e^{-c\beta}\|f\|^2.                    \tag{4}
$$
This step is why a small unweighted probability does not have to absorb arbitrarily large readings.

Given $Z$, the density of $\mu_Z$ with respect to product Haar has log oscillation at most $C_D\beta\rho$ on $B_S$, since only the faces touching $D$ vary. The same ratio bound holds for its mixture $\mu_S$ at fixed $S$. Their **normalized restrictions** to $B_S$ therefore have density ratio at least $e^{-2C_D\beta\rho}$. Take $2C_D\rho\le\varepsilon$. Minimizing the square error over constants, and averaging over $Z$ given $S$, gives
$$
 E[\operatorname{Var}(f\mid Z)\mid S]\ge
     e^{-\varepsilon\beta}\mu_S(B_S)\operatorname{Var}_{\mu_S(\cdot\mid B_S)} f .
$$
Only one cap mass occurs. For good $S$, test the full conditional variance at the cap mean. The extra cost off the cap is at most $2E[1_{B_S^c}|f|^2\mid S]+4\mu_S(B_S^c)E[|f|^2\mid S]$ by (3) and cap mass at least half. For bad $S$ use the conditional second moment. Integrate and use (3)–(4), proving (1).

For arbitrary fixed $D$ enlarge it to all spatial edges of a closed row cube, which can only increase the left side. Its undeleted graph has one exterior component and isolated strictly interior vertices. Put back a forest attaching each of the latter to the exterior with one root per tree. All new detours can be taken in a fixed larger cube. For a gauge invariant reading the conditional mean given the exterior and forest is exactly the mean given the exterior, since gauges at interior vertices act transitively on the forest at fixed exterior and preserve the law. For any $f$ first project onto gauge invariant readings. The remainder has squared norm at most $d(f)$ since temporal gauge integration kills it under $P$. Contractivity of the residual projection and the squared triangle inequality give the final bound of (1) with changed constants.

## 4. A test that still fails

On a physical schedule $aj\to D_0>0,\ a\downarrow0,\ an\to\infty$ satisfying the log condition above, a slow row can be reconstructed without **any one prescribed fixed patch**. This is compatible with a macroscopic sector invisible to every individual deletion. For an exact comparison take $N$ independent stationary fair spins with one-step centered eigenvalue $e^{-\varepsilon_N/j}$ on each. The centered unit sum has squared residual $k/N$ on deleting $k$ spins and physical return $e^{-\varepsilon_N}$. Both $\varepsilon_N=1$ and $\varepsilon_N\downarrow0$ give small fixed-hole residual. Even (1)'s last inequality holds for every test on this product if every local spin is instead refreshed each step and an extra slow spin is retained outside the holes. Its squared overlap $j^{-4}$ beats a unit-energy contribution after physical time $20\log j$ when its physical energy is $1/j$. A proof needs growing sets that actually remove such collective information.

Next use the same frozen-plane argument with a growing array of holes. The boundary of a concentric cube can then meet other holes. Conditional independence given both neighboring rows does not imply independence given the remaining single row. Both issues must be paid before multiplying any gains. A lower bound on the total loss, the two physical heat bounds of [MC107](match107x.md), nontrivial total matching and a unique vacuum remain open.

[Exact checks](hole108.py) and [output](HOLE108.txt) exercise the cap mass, the missing between-pin variance and the thin scale iteration. They do not test the geometric inputs. Searches of the main repository and open PRs for Wilson maximal correlation, shifted pairings and shared rotations returned no matching argument. An external screen for weak coupling Wilson conditional Poincaré estimates and lattice Dirichlet gauge fixing found no matching boundary proof. No priority claim.
