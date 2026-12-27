# WC231. No spatial winding in the Wilson law seen from a slow update

27 December 2026 UTC. Working argument for isotropic pure four-dimensional Wilson SU(2) as in [WD229](ward229.md), probability Haar, round metric, potential $V=\sum_p(1-\operatorname{Tr}U_p/2)$ and density proportional to $e^{-\beta V}$. Use its tori or pinned boxes, gauges, windows and full conditional update band through $t=A_0/m^2$, $\beta\asymp\log m$. Write $X=\sum_i q_i^2 E|h_i f|^2$, $F=\sum_i q_i^2 E(6-s_i)|h_i f|^2$ as in [WF230](fluctuation230.md).

For each fixed $c>0$, along every such sequence with $X\ge cD(f)>0$ and $F=o(X)$, the rooted unscaled field of WF230 is almost surely flat in every subsequential limit. In fact for every fixed radius $r$,
$$
  \frac1X\sum_i q_i^2 E\!\left[|h_i f|^2
   \max_{p\text{ in radius }r\text{ of }i}|1-U_p|^2\right]\longrightarrow0.
                                                                    \tag{1}
$$
All face orientations are included. Consequently the stronger coefficient of WF230 holds **without** its flat-background assumption, even without assuming $F=o(X)$ for (2).
$$
          X\ge cD(f)>0\quad\Longrightarrow\quad
                   \liminf\frac{\beta F}{X}\ge3 .                    \tag{2}
$$
The proof of (1) tests the unscaled Wilson Hessian in three dimensions. This number of dimensions comes from the marked link direction. A generic four-dimensional stability problem has two more faces per link.

## 1. The spatial problem and the field being sampled

Take $a_i=q_i b_i/\sqrt{\max(3,s_i)}$ and root at link $i=(x,\nu)$ with density $|a_i|^2/A$ summed over links, $A=\sum_i E|a_i|^2$. Under just $F=o(X)$, WF230 §1 through its (2) gives $A=X/6+o(X)$, translation invariance of any local limiting law conditional on $\nu$, and asymptotic insensitivity of the weight to any one fixed-offset update. These steps use WD229 (1),(3) and the distant square bound, without a rate on $F/X$. Every face containing $\nu$ is identity in the limit by the unscaled six-face identity there, since the rooted mean of $6-s_i$ tends to zero and $E_i d_i=O(1/\beta)$. The loop test in that section gives a common invariant unit color under all based loops.

No tightness of the scaled plaquettes is needed. Keep only $Z_j=\sqrt\beta\nabla_j V$ on every finite set of links. The conditional integration in WF230 gives a uniform second moment under the weight omitting $j$. Apply the replacement to bounded truncations, giving tightness and finite second moments in the limit. Thus all unscaled forces vanish. The proof of WF230 (4) with compact tests of $Z$ alone gives
$\mathbb E[ZZ^t\mid U,\nu]=B$,
the principal Hessian at the unscaled field. Indeed replace the weight at the differentiated link, integrate by parts with derivative divided by $\sqrt\beta$, and restore on bounded terms before removing the cutoff as there. This proves nonnegativity of every finite principal block. Take a countable exhaustion.

Use the resulting common circle gauge and set the $\nu$-links to identity as in WF230 §1. The spatial links are repeated along $\nu$. They solve the stationary spatial Wilson equations. Their three-dimensional Hessian, including every incident spatial face, is nonnegative on compactly supported velocities. Repeat a given spatial test over $T$ slices. Its spatial cost is multiplied by $T$ and just two end layers contribute the extra squared norms. Send $T$ to infinity **after** taking the local limit. The next two sections exclude large angles and cube winding in this spatial problem.

## 2. A large angle fails a test on 24 links

Work in the spatial lattice. For a face of signed angle $t$ in the circle with axis $\mathbf k$, represent transverse velocities in the $\mathbf i,\mathbf j$ plane by complex numbers. Use left velocities and transport to the base along the preceding edges of the oriented square. Reversing an edge with link angle $\alpha$ changes its left velocity $v$ to $-e^{-2i\alpha}v$. In transported variables the face Hessian is the Hermitian matrix $H(t)$ with diagonal $\cos t$, strict upper triangle $e^{-it}$ and lower triangle $e^{it}$. This is the mixed term $2\operatorname{Re}(e^{it}v_j\overline{v_k})$ for $j<k$ by direct differentiation of the four quaternion factors, as in [FL230 §1](flux230.md). All off-diagonal entries have modulus one. Direct multiplication gives an eigenvector and eigenvalue
$$
 (1,z,z^2,z^3),\quad z=\exp(i(t-\pi)/2),\qquad
 \lambda(t)=\cos t-1-2\sin(t/2).                                  \tag{3}
$$
Use this eigenvector even for negative $t$ in §3, without claiming it is lowest there.

Orient the central face so $0\le t\le\pi$. On its four links take the trial (3), denoted by $v$ after undoing transports. Other faces give at most $3\|v\|^2$ in addition. Enlarge the trial by the following 20 links.

* Include the other three edges of each of the four coplanar squares adjacent to the center.
* Include the two normal translates of the four central links by one step, one on each side.

Let $C$ couple central to added links, so the cross term is $2\operatorname{Re}\langle w,Cv\rangle$ for added velocities $w$. Each added link meets just one central link on a face and each central link has five such partners. Thus $\|Cv\|^2=5\|v\|^2$. The added principal block has norm at most seven by row sums. Four diagonal contributions have magnitude at most one each. A coplanar edge has two partners on its own adjacent square and at most one more on a corner square. A translated edge has three on its translation. These two groups share no face. Put $w=-Cv/7$. The full quotient with denominator $\|v\|^2$ is at most
$$
                \lambda(t)+3-5/7< -1/50
                         \quad(t\ge b=151/100).
$$
Here $\lambda$ decreases on $[0,\pi]$. Nonnegative spatial Hessian thus requires every principal angle to have magnitude below $b$.

## 3. One velocity for all six faces of a winding cube

Orient faces of an elementary cube outwards. Its signed principal angles have sum in $2\pi\mathbb Z$. As $6b<4\pi$, after reversing the common axis the only nonzero case to exclude is $\sum_f t_f=2\pi$. Put $t_0=\pi/3$, $\delta_f=t_f-t_0$, $d=b-t_0$. We will use a single transverse velocity on each of the twelve edges.

First take a reference connection with all outward angles $t_0$. Give the three outgoing edge velocities at each vertex unit modulus with ratios $-z_0=e^{2\pi i/3}$ from the reverse of the incoming edge of a face to its outgoing edge, where $z_0=\exp(i(t_0-\pi)/2)$. The three outward face turns form a cycle on these edges and the prescribed ratios multiply to one. One common phase per vertex remains. Propagate these phases along edges by the reversal rule of §2. Around each square the multiplier is $z_0^4 e^{-2it_0}=1$, so all phases are consistent since the square boundaries generate the cycles of the cube. In transported coordinates this gives exactly (3) up to one common phase per face. This consistency is needed before summing the six estimates.

To construct the reference from the actual field, write $\bar f$ for the opposite face and set
$$
 h_f=\frac{\delta_f-\delta_{\bar f}}8+
       \frac{\delta_f+\delta_{\bar f}}{12},
 \qquad u_e=h_f-h_g
$$
on an edge traversed in face $f$ and shared with $g$. The reversed orientation changes the sign. The sum of $u$ on face $f$ is $\delta_f$ since the four neighboring faces are all except $f,\bar f$ and $\sum\delta=0$. Subtract these angles from actual links to obtain the reference. Return to the actual connection by multiplying the reference left velocity on each directed edge by $e^{iu_e}$. This respects reversal since transport uses twice the angle.

On a face with successive corrections $u_1,\ldots,u_4$ the transported phases of the trial have shifted by $2\sum_{l<k}u_l+u_k$. The corresponding eigenvector phases at $t_f$ shift by $(k-1)\delta_f/2$. Subtract these expressions and center over $k$, calling the resulting four real numbers $\chi_k$. Their cyclic differences are $u_k+u_{k+1}-\delta_f/2$. Hence
$$
 \sum_{k=1}^4\chi_k^2=\tfrac12\big[(u_1-u_3)^2+(u_2-u_4)^2\big],\qquad
 \sum_{f,k}\chi_k^2
    =\tfrac18\sum_{\{g,\bar g\}}(\delta_g-\delta_{\bar g})^2
    \le\tfrac92 d^2 .                                              \tag{4}
$$
Indeed $2\chi_1=u_4-u_2$, $2\chi_2=u_1-u_3$, $\chi_3=-\chi_1$, $\chi_4=-\chi_2$. Each opposite neighbor pair contributes $(h_g-h_{\bar g})^2/2=(\delta_g-\delta_{\bar g})^2/32$ on four faces. For the last bound the six numbers $d-\delta_g$ are nonnegative with sum $6d$.

On each face the trial differs from a phase multiple of the desired eigenvector by squared norm at most $\sum_k\chi_k^2$. Since $H(t)-\lambda(t)I$ kills the latter and has upper bound six by the row sums after subtracting the diagonal from $H$, the face cost is at most $4\lambda(t)+6\sum_k\chi_k^2$. The following tangent bound holds throughout:
$$
       \lambda(t)\le -3/2-\sqrt3(t-\pi/3)\qquad (-b\le t\le b).
$$
Indeed $\lambda''(t)=-\cos t+\tfrac12\sin(t/2)$ is negative through $\pi/3$ and has at most one sign change thereafter, to positive. At $b$ the left minus right is below $-1/125$. The endpoint inequalities here and in §2 follow by the alternating sine and cosine bounds through orders 13 and 14, $3.14159<\pi<3.14160$ and $1.73205<\sqrt3<1.73206$.

Every spatial square other than the six touches at most one cube edge. The remaining diagonal cost is at most $2\cdot12$. Therefore the whole second variation is at most
$$
           24+4\sum_f\lambda(t_f)+27d^2
                   \le -12+27(1.51-\pi/3)^2 < -6 .
$$
This contradicts nonnegativity. A common phase rotation gives the same cost on a real two-plane. In particular the winding example with all six angles $\pi/3$ in [CU230 §5](curl230.md) is excluded here by the transverse SU(2) variations. An Abelian Hessian restricted to its circle would miss the instability.

## 4. Eliminating the unwound remainder

The spatial angles $\theta$ in a common circle now satisfy $d\theta=0$, $d^*\sin\theta=0$ and $\cos\theta\ge\cos b>0$. Use the forward-difference exterior derivative of CU230. For each spatial direction $j$,
$$
 \partial_j\theta=d(\iota_j\theta),\qquad d^*\partial_j\sin\theta=0 .
$$
On a spatial cube of side $N$ sum $\partial_j\theta\cdot\partial_j\sin\theta$ over its bases. Summation by parts and boundedness give an upper $O(N^2)$ from the boundary alone. Each summand dominates $\cos b\,|\partial_j\theta|^2$. This squared norm is gauge independent when written using transported principal logarithms, since the same circle axes transport into each other. In particular its expectation is translation invariant at fixed $\nu$, without needing a translation-equivariant choice of gauge or sign. Divide by $N^3$, integrate and send $N\to\infty$. All spatial angles are constant almost surely. The remaining four-dimensional constant Abelian flux is zero by the compact negative trial of FL230 §§1–2, since we have nonnegativity on every finite block. This last step uses the four-dimensional repeated field. The summation argument alone would give no pointwise classification for an arbitrary nonstationary law.

Thus the rooted unscaled field is flat. For (1) transfer the bounded test back to the update residual. The omitted component outside the conditional score has squared norm $o(X)$ by WD229 (3). In the score component $q_i Z_i^{\rm score}\cdot b_i$, cut the standardized score at size $M$. The bounded part costs at most $6M^2 A$ times the rooted mean of the test. The tail costs $O(X/M^2)$ by the conditional fourth moment in WD229 §4. Send $m\to\infty$ then $M\to\infty$. For (2), any finite-ratio subsequence already satisfies $F=o(X)$, so the flat trace computation of WF230 §3 applies.

**Decision.** Remove nonflat unscaled backgrounds from the small-$F$ case, including winding. Do not discard the fluctuations. The flat Gaussian of WF230 §4 attains the local coefficient 3 in the limit. The hidden light oscillator of [PC227 §5](alternate227.md) can still survive every prior wait with physical-interval ratio tending to one. Next estimate the signed pair form on this flat limit through order $1/\beta$, including any loss of uniform integrability and the cost of coefficient variation. For $F$ of positive relative size the translation and circle inputs are unavailable. Keep the separate four-dimensional instability test and the rare-event approach. No uniform physical loss, [GA30.5](activation30.md#limits-and-discrimination), unique vacuum or nontrivial total matched construction follows.

[Reproducible checks](winding231.py) test the edge geometry, signs, tangent endpoints and winding cost. Main at de138ed5e845d9bce916d6c91d4e20b413fc55f6 and open PR queries on Wilson monopole Hessian, charged winding and SU(2) Wilson stationary supplied no matching result. Searches on Abelian Wilson monopole instabilities found the continuum magnetic problem of [R. A. Brandt and F. Neri](https://www.sciencedirect.com/science/article/pii/0550321379902116). No continuum monopole classification enters this lattice argument. Same-lineage working argument, no empirical input or independent or formal verification.
