# PH215. What the finite labels recover on one infinite Wilson phase

27 December 2026 UTC. Working extension of [LT215 §§1–3](letters215.md) and [LN215](line215.md). Use the same $a,D,Q$, including inversion symmetry, at each fixed cutoff. Take a translation-invariant infinite-volume Gibbs law of the stated isotropic four-dimensional Wilson SU(2) model, with time reflections and the positive time-reflected transfer $P$ assumed in [AX211b §1](axes211b.md). No assumption that ordinary periodic boundaries select this law. Below, the physical cutoff space is the completion of local gauge-invariant future cylinders in its reflected norm.

## 1. Labels and the gauge projection

Sample marks $A$ on the true links as in LT215 (1). For a function $G$ of finitely many labels, define its expectation by the signed lift of LT215 §2 integrated over these links and marks. Write $L G$ for that lift **after** averaging marks conditionally on the true links. The resulting local expectations are consistent because $\sum_q Q(q)K_q(u)=1$. They are positive. Conditional on all marks and the true exterior of the finitely many requested links, the density inside uses the indicated products of $R_p,L_p$ on touching faces, normalized against Haar. This follows directly from the Gibbs condition since only those mark probabilities read the interior. At the requested good links it is polynomial of degree at most $6D$ separately. Integrating the reproducing kernels substitutes the requested nodes with positive weights. The remaining integrations are ordinary positive integrals. This defines the infinite label law by consistency. No infinite product of densities is used.

Take label cylinders with a collar such that all links needed for the lift and for the conditional mark probabilities have both endpoints at time at least one. Let $\Gamma$ average over independent Haar gauges at all vertices of the resulting finite support. Then
$$
 E_{\rm lab}[(\theta\bar G)F]
       =E[(\theta\overline{\Gamma L G})\,\Gamma L F].                \tag{1}
$$
Indeed the lifts have disjoint link and mark sets and the conditional marks are independent. Reflection commutes with the lift by the inverted rule and reproducer. The Gibbs condition makes the true law invariant under any finite vertex gauge change, by conditioning outside its incident stars. The two sets of vertices are disjoint, so one may gauge-average each side separately. Equation (1) gives an isometry from the buffered label completion to the closed span $\mathcal K$ of these true vectors. This subspace reduces $P$ because forward translation commutes with the map and $P$ is selfadjoint. No assertion of reflection positivity is needed for labels that meet the reflection plane.

Even if one works first with the full true reflected space of all bounded future cylinders, shifting any such $F$ one step gives $P[F]=P[\Gamma F]$. In the reflected pairing with an arbitrary past test the shifted vertices are strictly in the future. Thus the range of $P$ lies in the physical closure and the orthogonal complement is killed by $P$. Possible gauge-variant boundary states do not give additional eigenvectors at eigenvalue one. This statement does not average independently on the two sides of a shared plane.

## 2. The full low-energy subspace at this cutoff

Let $f$ be a bounded gauge-invariant cylinder with finite future link set $S$. Use the decoder of LT215 §3 translated to $\tau_n S$, $n\ge16$, stopping on exit from distance $n-4$ in maximum coordinate norm from its vertex set. In measuring distance require both endpoints inside. The domain includes the translated $S$ and precisely the bad components meeting or sharing a plaquette with it. The exploration needs only marks and nodes within the collar of §1. Each additional adjacent marked face advances by at most two. With $\psi$ the conditional probability of success given the true links,
$$
          1-\psi\le C|S| e^{-a\lfloor n/4\rfloor}.
$$
This is the same rooted count as LT215 (3), with finitely many starting links instead of a full spatial row.

For the decoder $G_n$ with zero on failure one has the **vector identity**
$$
             [\Gamma L G_n]=[(\tau_n f)\psi] .                      \tag{2}
$$
Pair with any bounded reflected past test. At fixed marks integrate out redundant displayed indices in the lift by its constant identity. On success the only needed nodes are good neighbors in faces meeting the domain. They miss the past test. Reproduce on these neighbors alone, leaving the domain and all other links continuous. In the Gibbs integral the conditional domain denominator cancels the one in the decoder because no external bad link shares a plaquette with the domain. The remaining inserted $\tau_n f$ uses only domain links, so all reproduced neighbors can now be integrated back by Haar exactness. This leaves $\tau_n f$ times the success indicator against the original marked law. Average marks and use the disjoint gauge argument of (1). This proves (2) also against past tests touching time zero.

Consequently
$$
 \operatorname{dist}(P^n[f],\mathcal K)
    \le C |S| e^{-a\lfloor n/4\rfloor}\|f\|_{2,\rm raw},
 \qquad
 \boxed{\ \mathbf1_{(e^{-a/4},1]}(P)\mathcal H\subseteq\mathcal K.\ } \tag{3}
$$
The first estimate uses raw Cauchy on the reflected error. For any $E<a/4$, the norm on the left dominates $e^{-nE}$ times the norm of the projection of $[f]$ onto $\mathcal K^\perp$ in $[e^{-E},1]$. Send $n$ to infinity for each cylinder and use density, then take the union of bands. This includes the entire cutoff vacuum space. Neither its dimension nor the size of a gap follows. There is no interchange with refinement, no common bound on raw lift norms and no conclusion about a larger continuum representation.

## 3. No loss from the order of the signed array

On an ordinary side-$2dp$ four-torus with $p$ even, allow a different bounded real, axially even mark $g_j$ of radius $<d$ at each regular position $2dj$. Then
$$
 \left|E_{\rm tor}\prod_j g_j(2dj)\right|
      \le \prod_j J_{d,p}(g_j),
 \qquad
       |J_{d,p}(g)-J_{d,p}(h)|\le\|g-h\|_\infty .                  \tag{4}
$$
In time use LN215 (2) on the $p$ distinct arrays in the layers, with zero extra gaps. Each term repeats one layer identically along time. Slice each repeated array in the next direction, again obtaining $p$ factors to power $1/p$ per array. After four directions every original grid position has been chosen once and the corresponding factor is its homogeneous expectation to power $1/p^4$. This proves the first bound. Expand the homogeneous product of $h+(g-h)$, apply the bound termwise and take the $p^4$th root. Interchange $g,h$ and use the raw supremum for the difference.

For an axially even gauge-invariant $g$ of radius $w$, use a reflection-symmetric support set $S$ and the same decoder with radius $n$ about each grid position, $w+n+2<d$. The lifted support neighborhoods are disjoint. The **ordinary label array** of these decoder readings has signed expectation exactly
$$
                      E_{\rm tor}\prod_j(g\psi)(2dj).
$$
The cancellation in (2) applies simultaneously in the disjoint domains, after which success indicators average independently conditional on the true links. Here $\psi$ is the probability of local success for the untranslated mark, translated at each use. The exploration respects all axial reflections. Thus this expectation is nonnegative and its $p^4$th root differs from $J_{d,p}(g)$ by at most
$$
                         C |S| e^{-a\lfloor n/4\rfloor}\|g\|_\infty  \tag{5}
$$
uniformly in $p$, by (4). This is an estimate for the root, not a relative-error bound on the signed integral.

At $\beta\asymp\log m$ the normalized incident-face scalar of [MC214 §5](match214.md) has $\log^+\|g_m\|_\infty=o(m)$ on its stated inputs. Choose integers $n=o(m)$ with $n/(1+\log^+\|g_m\|_\infty)\to\infty$. Then (5) vanishes at each fixed $d/m\to b>0$. The same choice makes the absolute error for every fixed separated product vanish by direct expansion, since its order is fixed. Thus LN215 (5) can be tested using these finite labels with all actual erased interiors integrated. The upper itself, nontrivial total identification and a positive physical edge remain open. [Finite checks](phase215.py) test the local lift, a mixed true pairing and the shared-plane precaution. No independent or formal verification.
