# WM275. A one-field bound for the static profile and a limit of single-link resampling

29 December 2026 UTC. Same-family exploratory argument. [Checks](match275.py). Use [GP274 §§1,4](match274.md) on [HM273](match273.md)'s fixed construction and subsequence. The finite estimates need neither that construction nor reflection positivity. Their use for the matched vacuum requires the named inputs of HM273, including the separation of the invariant atom.

## Clarifications to GP274

* In §2 the summable estimate at the lower threshold uses the **upper bound on lower-tail probability** $\sqrt{ex}$, with $x=(j+1)^{-4}$. The upper threshold uses Markov. There are at most two endpoint tests per interval per projection.
* The sum on the left of (4) at cutoff is over the included tests. Restoring any remaining defined bounded tests costs at most $4\sum_{i\text{ omitted}}p_i^2=o(1)$ by eventual inclusion at each index and dominated convergence. Eventual inclusion gives no rate for that error.

## 1. One ordinary field and subsets of its independent random inputs

Use isotropic Wilson SU(2) in four dimensions, probability Haar and one cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face. Write $W$ for the normalized ordinary periodic law of side $s$, $V=s^4$. Use $\beta=x_N$ from [UV235](outside235.md) with $m=m_N$, as in GP274, for the continuum application. There is no displacement of coupling or selection of phase. For that application take stationary time with both spatial half weights, time links integrated and each cylinder's own Perron divisor, then the unselected spatial limit through multiples of eight at fixed cutoff, then the fixed depth subsequence.

Let $F$ be a real reading bounded by one with support of radius $r<s/4$. On the torus use any exact realization $U=G(X)$ of $W$ with finitely many independent standard Borel inputs. One input can supply an entire random tape. For each site $z$ specify a deterministic subset $S_z$ of the inputs. Assume no input belongs to more than $k\ge1$ sets. Put
$$
 L_z=\operatorname{ess\,inf}(F_z(G(X))\mid X_{S_z}),\quad
 U_z=\operatorname{ess\,sup}(F_z(G(X))\mid X_{S_z}),\quad
 w_z=U_z-L_z,\quad \overline w=V^{-1}\sum_z E w_z .
$$
Here $F_z$ denotes translation. Use the **unperturbed** product law of $X$. Measurability follows by testing rational thresholds. Any measurable enclosing intervals in $[-1,1]$ work. Only their average widths appear. Neither independence of the readings nor equivariance of the sampler is required.

For any two stationary Wilson Gibbs laws $\mu,\nu$ at this coupling,
$$
             |\mu F-\nu F|\le \overline w+
                      C\sqrt{k\beta/s}+C(r+1)/s .                      \tag{1}
$$
In particular along $s=8\lceil m^5/8\rceil$ a test at a time with $k=o(m^5/\log m)$ suffices if $\overline w\to0$. For windows of radius $R$ in site-indexed independent inputs this allows $R=o(m^{5/4}/(\log m)^{1/4})$. One may take larger $s$ or a separate sequence of sizes and samplers for each fixed test.

**Proof.** Restrict $\mu$ to positive links based in the periodic box. Its entropy against $W$ is at most $C\beta s^3$ by the DLR seam comparison of GP274 (4), including normalizers. Weight the product inputs by the density of that restriction relative to $W$ evaluated at $G(X)$. This lifts the restriction to an input law $P$ with exactly the same relative entropy against the original input law $P_0$. For any $P\ll P_0$,
$$
          \sum_z D(P_{S_z}\Vert P_{0,S_z})\le k D(P\Vert P_0).       \tag{2}
$$
Order the inputs. The chain rule within each set conditions on only its own previous coordinates. Enlarging to all previous coordinates increases the expected divergence by convexity because the reference is product. Sum over the sets. Thus the change in the average of the upper endpoints is at most $\sqrt{2kD(P\Vert P_0)/V}$ by Pinsker and Cauchy. The upper endpoints still dominate the readings almost surely after this change of law. Off the seam the lifted field gives mean $\mu F$. Repeat with the lower endpoints and $\nu$, subtract, then reverse the laws. This gives (1).

Apply this to each fixed HM273 test, including products on independent histories of one field. If the right side vanishes, all the limiting profile coordinates are constant by conditioning above and below any two separating continuity thresholds as in GP274. Even a vanishingly rare positive-probability invariant event preserves the specifications at that cutoff. No lower bound on its probability enters. This proves simplicity **on the match** under the width hypothesis. It does not exclude positive spectrum tending to zero.

## 2. The original four-field upper

One can also control GP274's actual exponential moment. Use the included list there with $u=m^{-9/2}$. Allow a separate exact sampler for each $i$, with widths $w_{iz}$ and maximal input occurrence $k_i$. Then
$$
 0\le J_m\le\sum_i p_i^2\left[V^{-1}\sum_z E w_{iz}^2+54 u k_i\right].       \tag{3}
$$
Any summand in brackets may instead be replaced by $4$. Thus $k_i=o(m^{9/2})$ and vanishing mean widths at each fixed index suffice. The direct test (1) permits **larger** occurrence counts at this same side.

For one test write its four independent copies using the same sampler map and separate product inputs. Let $D_{ab}=F^a-F^b$, $A_{ab}$ the corresponding difference of conditional interval midpoints, and $B_{ab}=D_{ab}-A_{ab}$. Suppress site labels. Pointwise,
$$
 D_{12}D_{34}\le A_{12}D_{34}+B_{12}A_{34}+\tfrac14\sum_{a=1}^4 (w^a)^2 .
$$
Indeed $|B_{ab}|\le (w^a+w^b)/2$. Condition on inputs 3,4 in the first sum over sites, and on 1,2 in the second. In either case the terms have conditional mean zero and range in $[-4,4]$. They use subsets of the remaining independent inputs of occurrence at most $k_i$. The last sum uses all four lists with the same occurrence bound and site range $[0,4]$.

For local terms $Y_z$ on product inputs with such occurrence $k$ and ranges of length at most $b$, (2) and the entropy variational formula give
$$
 \log E\exp(t\sum_z Y_z)
 \le k^{-1}\sum_z\log E\exp(ktY_z)
 \le t\sum_z E Y_z+ k V t^2 b^2/8.
$$
Indeed charge $1/k$ of the marginal entropy to each term before optimizing. The last bound follows by integrating a tilted variance bounded by $b^2/4$. Apply Hölder with three equal exponents and use the conditional estimates at $t=3u$. This pays $3(8+8+2)u k_i$ after normalization. Finally use convexity of log moment under the weights $p_i^2$ completed by zero, so no simultaneous coupling across different samplers is required. Jensen gives the lower bound. The midpoint subtraction is important when the unresolved widths are small.

## 3. Testing the cost on Wilson updates

Start at an exact ordinary $W$ sample from one common input. Make $T$ full sweeps of the eight classes indexed by link direction and parity of the sum of the base coordinates, $s$ even and at least eight. No two links of one class share a face. Simultaneously resample that class given its complement using fresh independent random tapes for each link and sweep. These updates preserve $W$ and are unrelated to physical time. The six incident faces at a link give the conditional density
$$
  e^{\beta q\cdot h}/Z(\beta|h|),\qquad
  |h|\le6,\qquad Z(t)=\int_{S^3} e^{t q_1}\,dq
$$
in quaternion coordinates and probability Haar. Here $h$ is the sum of six oriented unit staples. The largest mass that can be drawn independently of **all** surrounding values is
$$
                  c_\beta=e^{-6\beta}/Z(6\beta).                     \tag{4}
$$
The sphere density is bounded below by this constant, since $Z$ increases for $t\ge0$ by symmetry. Conversely for each $q$ all staples can simultaneously be $-q$ since their three-link paths have disjoint links. Take a countable dense set of such configurations to bound any common submeasure by the pointwise infimum. The surrounding links have full support. Thus the split into a Haar draw of probability $c_\beta$ and a residual normalized density of probability $1-c_\beta$ is sharp for this all-input step.

Keep in $S_z$ all update tapes within radius $r+16T+2$ of $z$, excluding the common initial input. This costs $k\le (2r+32T+5)^4$ since a backward step reaches only neighboring plaquette links. Trace the desired output links backwards. A Haar draw terminates a branch. On every other draw retain **all eighteen** neighbor links. Along each unresolved path there are at least $T$ updated links before the initial field, with strictly decreasing substep times. For $a$ requested links a union bound over prefixes gives
$$
      \overline w\le 2\min\{1,a[18(1-c_\beta)]^T\}.                  \tag{5}
$$
If all branches terminate the reading is determined by the kept tapes, even for a discontinuous reading. All prefixes along an individual path use independent split coins. At fixed $18(1-c_\beta)<1$, fixed local support, $T=\lceil\log s\rceil$, (1) therefore gives agreement of all stationary Gibbs laws in the infinite-size limit. This is a small-coupling check only.

At $\beta=x_N$ the displayed sufficient bound fails. In fact this particular backward rule retains an ancestor with probability tending to one for any nonempty requested list and $T=O(m^{5/4})$. Follow one prescribed neighbor at each residual update until the initial time. At most $8T$ coins are met. The probability this path survives is at least $(1-c_\beta)^{8T}=1-o(1)$ since $c_\beta\le e^{-6\beta}=m^{-22/\pi^2+o(1)}$ on UV235. This defeats the procedure assigning full width whenever any branch remains. It gives **no lower bound** on the true conditional diameter of a gauge-invariant reading. Cancellations, local changes of gauge and less conservative couplings remain possible.

## 4. Controls, sources and decision

A small **mean square prediction error** in place of the conditional width can fail. Give every site on a four-torus one common bit of mass $a=e^{-s}$ for $+1$ and the rest for $-1$. The empty input set gives squared error $4a(1-a)$ about its mean, but width two. The lifted point masses cost at most $s+1$ in entropy each and their site means differ by two. In (3) with just this one test of weight one, two suitably oriented positive bits and two negative ones give the lower $4+2\log(a(1-a))/(uV)\to4$ at the GP274 sizes. A single omitted input read at every site also shows why the occurrence factor in (2) is needed.

For a control of the distinction from a physical gap, take independent stationary two-state processes at each spatial site, each refreshed at Poisson rate $b>0$ and otherwise unchanged, with fair refresh law. The sign has centered return $e^{-bt}$ and the orthogonal products of signs have rates adding across sites, giving gap $b$. Adding independent layers indexed by $n\ge1$ at rates $1/n$ still gives a simple constant by density of finite products, but no positive edge. Every finite list of layers admits the same local random-input construction after truncating the past, with probability of unresolved dependence at most the sum of $e^{-T/n}$ for the requested signs at depth $T$. An unobserved static layer changes neither of the previously observed laws. These controls test logical implications only.

Compared J.-R. Chazottes, S. Gallo and D. Y. Takahashi, [Finitary coding and Gaussian concentration for random fields, v2, §3.1 pp. 9–13](https://arxiv.org/pdf/2602.14618#page=9), Theorems 3.1–3.2, the truncated coding proof and Proposition 3.1 (7)–(9). Their second coding-volume moment bounds a sum of expected overlaps after telescoping in output coordinates. Here deterministic input subsets with bounded occurrence permit (2) directly. We use only finite codings, allow unresolved amplitudes and need no coding moment uniform in the cutoff. The positivity of the Wilson finite-volume density alone supplies no small width. Searches of main and open PRs for finitary coding and Wilson finitary inputs found no matching result. No priority claim.

**Decision.** Retire full unresolved ancestry as the width estimator for the stated number of single-link sweeps at the UV235 coupling. Keep (1) for signed gauge-invariant readings with conditional oscillation bounded directly after the updates. Seek vanishing mean width for each fixed joint reading, allowing different samplers. Neither that bound on this tuning, the nontrivial interacting total match, unselected vacuum simplicity nor a physical gap has been established.
