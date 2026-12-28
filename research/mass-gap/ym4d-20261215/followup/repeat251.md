# RE251. Repeated readings of one Wilson direction at arbitrary time separations

28 December 2026 UTC. Use [FP251 §§1–4](forest251.md)'s joint limit and posterior at fixed $K$, $b\sim m$, $R=O(\log m)$ and $k/(\beta N)\to\infty$ even. Assume [LL247 §2](local247.md)'s one-cell estimate on its stated inputs. Fix **any constant** $h$. If the core left by FP251's spatial deletions consists of at most $h$ observations of one spatial edge at arbitrary distinct times of the block, then for some $c_h>0$, uniformly in the placements and the event,
$$
                   \min\{D_k(A),D_k(A^c)\}^{1/k}\le 1-c_h          \tag{1}
$$
for sufficiently large cutoffs. Constants may depend on the fixed running and block bounds. There is no time separation restriction. In [TP251](temporal251.md) uniform conditional minorization failed for a short gap. Here the comparison uses averaged motion under **every slow squared tilt**. It allows unboundedly rare events.

## 1. A short displacement bound under the tilt

Use the true unprojected stationary process with normalized Markov transfer $P$, spatial rows $X_t$ in temporal gauge and the **normalized** capped spatial posterior of directions attached independently at each row. Denote one selected link by $x_t$ and its direction by $u_t$. Write $E_f$ for expectation weighted by $f(X_0)^2$ where $f$ is any real unit on the band $[e^{-1/m},1]$. It is gauge invariant by GH250 §1. Uniformly over the indicated times, for $l\ge1$,
$$
 E_f|x_{t+l}-x_t|^2\le Cl/\beta,\qquad
 E_f|u_t-x_t|^2\le C/\beta,\qquad
 E_f|u_{t+l}-u_t|^2\le Cl/\beta .                                 \tag{2}
$$
A change of tilt row anywhere within $[-R-2,R+2]$ costs $O(\sqrt{(R+2)/m})$ in first norm by spectral displacement and Cauchy. This is $o(1/\beta)$. LL247 §2 bounds $E_f\beta|x_{t+1}-x_t|^2$ by a constant. Indeed half the integrand is a temporal plaquette action in temporal gauge, bounded by four times its incident cell action. The gauge-invariant tilt permits restoring the time links on the stationary segment. For the longer displacement use the four real coordinates of $F(X)=f(X)x$. By the one-step estimate and the squared triangle inequality,
$$
 E|F(X_1)-F(X_0)|^2\le C/\beta+C/m .
$$
The same stationary second moment at separation $l$ is at most $l$ times this by $1-z^l\le l(1-z)$ on the full transfer. Subtract the motion of $f$ at squared cost at most $2l/m$ and shift the tilt, proving the first inequality.

For the middle inequality move the tilt to $t-1$. Conditional on the rows at $t-1,t+1$, the joint law at $t$ of the row and its posterior directions differs by factors $e^{\pm\varepsilon}$ from the corresponding capped conditional law, by GH250 (3) and normalization. Under the latter, given directions, the link has field $\beta(Ku_t+x_{t-1}+x_{t+1})$. Its expected squared distance to that axis is at most $3/((K-2)\beta)$ by GH250 §3. The chord between the axis and $u_t$ is at most $2(|x_{t-1}-u_t|+|x_{t+1}-u_t|)/(K+2)$ by normalizing about $(K+2)u_t$. Returning to the true law and inserting $x_t$ in each distance gives
$$
 E_f|u_t-x_t|^2\le C/\beta+(C/K^2) E_f|u_t-x_t|^2.
$$
Absorb at large fixed $K$. The last inequality of (2) follows by the triangle inequality.

## 2. Spread a gauge rotation over the time interval

Orient the edge out of a vertex $v$. Write $\mu_f$ for the law of its directions at $t_1<\cdots<t_h$ (use fewer when needed). The first direction is Haar by a common gauge rotation at $v$. Put $l_i=t_{i+1}-t_i$, $d_i=\min(1,\sqrt{l_i/\beta})$. For deterministic $r_i\in SU(2)$ of chord distance at most $M d_i$ from identity, set $q_1=1$, $q_{i+1}=r_i q_i$. Transform the observations into $q_i u_{t_i}$. Their law $\mu_f'$ satisfies
$$
                     D_{\rm KL}(\mu_f'\Vert\mu_f)\le C h M^2.       \tag{3}
$$
Here is the cost on the true dynamics. Interpolate the frames at $v$ by equal steps on shortest arcs, constant outside, all other frames identity. Rotate the full rows and directions. Spatial weights, Perron factors, the squared tilt and the conditional posterior transform equivariantly, with Haar preserved. The relative entropy on the whole segment is therefore the expected increase of the temporal action. On a bond touched by two consecutive frames the changed dot product is the real part of a unit quaternion product multiplied by their relative rotation or its inverse, using cyclicity. The product without the rotation has real expectation as a quaternion by invariance under a common conjugation at $v$. Thus the expected increase per incident link is at most $\beta$ times half the squared step chord. There are six links, and the step arc length is at most $\pi M d_i/(2l_i)$. Sum and use $\beta d_i^2/l_i\le1$. Marginalization decreases relative entropy by Jensen. This proves (3) without conditioning on atypical neighboring increments.

Choose $H$ large depending on $h$. By (2), with probability at least $1/2$ all consecutive original direction chords are at most $H d_i$. Call this event $G$. Conditional on $G$ the first direction is still Haar by the common gauge transformation. Average (3) over independent $r_i$ uniform on chord balls of radii $(H+1)d_i$ about identity (the whole group for radius at least two). Write $\bar\mu_f$ for the resulting law. By convexity its entropy against $\mu_f$ remains bounded. Moreover, for a single probability $\sigma$ independent of $f$,
$$
                     \bar\mu_f\ge c_h'\sigma,\qquad c_h'>0.         \tag{4}
$$
Use a Haar first entry and successive uniform chord balls of radius $d_i$ about the preceding entry for $\sigma$. Given the original path on $G$ and the previous rotations, the next random direction is uniform on the larger ball centered at $q_i u_{t_{i+1}}$. It contains the required small ball centered at $q_i u_{t_i}$. Their Haar volume ratio is bounded below by a positive constant depending on $H$, by cubic small-ball volume. Iterate for the fixed number of observations and pay $\Pr(G)$.

## 3. The pressure consequence

Suppose both roots approach one along a sequence. The near-maximizer argument in FP251 §5 applied at the fixed band above gives real units $f_+,f_-$ there with
$$
                 E_{f_+}(1-\phi)\to0,\qquad E_{f_-}\phi\to0,
$$
where $0\le\phi\le1$ is the same residual test on these directions after deletion. No boundedness of the band units is used. For the event $B=\{\phi>1/2\}$ this gives $\mu_{f_+}(B^c),\mu_{f_-}(B)\to0$. By (3) the same is true for the averaged laws: for any event of original probability $p\in(0,1)$, its new probability is at most $(D_{\rm KL}+\log 2)/\log(1/p)$ by the two-point entropy inequality. Null events remain null. But (4) now forces both $\sigma(B)$ and $\sigma(B^c)$ to tend to zero. This contradiction proves the uniform (1).

**Decision.** The spacing obstruction disappears at bounded multiplicity on one edge. Both entropy and the reciprocal common mass deteriorate as the number of observations grows. Next seek a common comparison for many repetitions or for spatial plaquette cycles, where a vertex frame cannot vary a loop holonomy. An independent slow sign can survive outside this observed law. The full all-split upper, unselected vacuum uniqueness, interacting total match and physical edge are open. Same-family proof, [finite controls](repeat251.py). No empirical input.

## 4. Simultaneous repetitions on a bounded forest

In (1) the same fixed-loss conclusion holds if the residual contains at most $h$ entries and its graph **after removing multiplicities** is any forest. Fill in the whole forest at the ordered union of the observation times. There are at most $h^2$ readings now. Use (2) and take $H$ large enough that the simultaneous small-displacement event still has probability at least half. Conditional on it, the initial forest is product Haar. This follows by averaging one common independent vertex frame at each vertex, since all the displacement conditions are unchanged by these frames.

Root each tree. Give every nonroot vertex independent left increments uniform on balls of radius $h(H+1)d_i$, keeping roots fixed. Interpolate each sequence as in §2. The entropy cost is still bounded in terms of $h$ alone. In detail, perform the deterministic frame changes at all vertices simultaneously. On an oriented link with both endpoints moving the expected changed dot product is the original expected dot product times the two real parts of the endpoint increment quaternions. To see this, conjugate the two fixed increments independently by constant frames at the two vertices and average, using gauge invariance. Their averages are their scalar parts. For $a,b\in[-1,1]$, $1-ab\le (1-a)+(1-b)$, so the bound used for (3) adds over the incidences. No composition inequality for relative entropy is needed.

Fix a good original path and all preceding rotations. At the next time first carry the previous frames forward unchanged. The resulting forest entries $z_e$ differ from the preceding transformed entries by at most $H d_i$. Orient each edge away from the root. The new targets $y_e$ satisfy
$$
               y_e=r_{\rm parent} z_e r_{\rm child}^{-1}.
$$
With root increment identity this is a measure-preserving bijection between independent Haar nonroot increments and product Haar targets, by successive translations and inversions. For targets within $d_i$ of their respective preceding transformed entries we have $|y_e-z_e|\le(H+1)d_i$. The unique required child increment is within $(H+1)d_i$ of its parent, hence within $h(H+1)d_i$ of identity. Thus the independent truncated increments dominate a fixed positive multiple of the product of the desired small-ball probabilities by the same volume comparison. Iterate and apply §3. The comparison constants deteriorate with $h$. A spatial plaquette still violates the forest hypothesis because the target equations must also agree around its loop.
