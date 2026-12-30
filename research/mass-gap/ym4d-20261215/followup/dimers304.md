# PD304. Rare pairs with exact reflection positivity and two different physical edges

30 December 2026 UTC. Same-family working comparison for [AM304 (2)–(4)](critic304.md). [Finite controls](dimers304.py). This model is a point process in Euclidean four-space. No Wilson interaction, Markov property of a separating row or uniform compact heat is assumed. The comparison tests whether the analytic and triple bounds alone force a vanishing pair.

## 1. The law and its reflection

For $0<g\le1$ let
$$
 K_g(x)=g^2\int_0^\infty e^{-g^2t}(4\pi t)^{-2}
                         e^{-|x|^2/(4t)}\,dt .
$$
This is a probability density with Fourier transform $g^2/(g^2+|p|^2)$. For label $l$ draw an independent Poisson process of ordered pairs $(x,y)$ of intensity
$$
             \tfrac12\lambda_l K_{g_l}(x-y)\,dx\,dy .
$$
Observe **only** their endpoints with labels, counting both without keeping the pairing. At index $r\ge2$ use labels $l=(a,j)$, $1\le a\le r$, with $\lambda_l=r^{-2}w_j$. In the first law use $w_1=g_1=1$ only. In the second use $w_j=2^{-j}$, $g_j=1/j$ for every $j\ge1$. A bounded region $B$ has expected total count $|B|/r$, so every uniformly bounded local reading in a fixed region has vanishing centered second norm as $r\to\infty$.

For finite label lists and simple $u_l$ supported on bounded positive-time regions with $-1<u_l\le0$, take the product of $1+u_l(x)$ over observed endpoints and divide by its expectation, obtaining $F_u$. The Poisson product expectation for a factor $f$ on pairs is $\exp\int(f-1)\,d\Lambda$ at intensity $\Lambda$, by independent Poisson counts on the finite partition where $f$ differs from one. For time reflection $\theta$ this gives
$$
 E[(\theta F_u)F_v]=\exp\!\left(
   \sum_l \lambda_l\int u_l(x) K_{g_l}(\theta x-y)v_l(y)\,dx\,dy
                                  \right).                          \tag{1}
$$
The two choices of orientation cancel the half. The hyperplane has zero count almost surely. In spatial Fourier variables the reflected kernel at positive times $s,t$ is
$$
 \frac{g^2}{2\omega} e^{-\omega(s+t)},\qquad
               \omega=\sqrt{g^2+|p|^2},
$$
by inverting $(\omega^2+p_0^2)^{-1}$ in one dimension. Thus the exponent is a Gram kernel. Expanding its exponential gives a sum of positive tensor Grams with weights $1/n!$. These tests span densely in the raw second norm. On any finite partition of the marked region, orthogonality to all the products makes a convergent power series in the count variables' generating parameters vanish on an open cube. All its coefficients vanish, and the finite count cylinders generate the record. This proves reflection positivity, also for every rotated plane by isotropy.

An extra temporal displacement contributes $e^{-\omega T}$ per tensor factor and a spatial shift contributes its Fourier phase. The resulting energies and momenta obey $|\sum p_i|\le\sum\omega_i$. In the first law all nonconstant terms have energy at least one, uniformly in $r$. The scalar term is exactly the mean product. In the tensor realization the closed span of the generating vectors is invariant under these translations, since translating a generating product translates its test. Hence the positive semigroup restricts to the reflected completion. Use a common free ultralimit as $r\to\infty$ of the reflected pairings of sequences of readings, each sequence supported in a fixed bounded region with uniformly bounded raw second norms and a fixed positive time buffer. Take the closed linear span of these families after quotient by the null space. The pairing bounds pass to this space. Regions and buffers can differ between generators. No sequence with support growing without bound or with vanishing buffer is added as a generator. Strong continuity there follows from the fixed positive buffer and the cone, since displacements of size $d$ cost at most $C d\sup_{E\ge0} E e^{-bE}$ for a remaining buffer $b>0$ on a raw unit.

## 2. Triple suppression and surviving pairs

For three disjoint bounded boxes $A,B,C$ let $U,V$ be arbitrary unit second-norm readings on $A,C$, respectively. Then
$$
 E\,|UV|\mathbf1_{\{B\ {\rm occupied}\}}\le 2\sqrt{|B|/r}.          \tag{2}
$$
Split the pairs hitting $B$ according to whether they also hit $A$. Those hitting $A$ cannot hit $C$, and their existence is independent of $V$. The existence of a pair in the other class is independent of $U$. Apply Cauchy to each piece and bound its probability by the expected count on $B$. For the direction insertion AM304 (2), discard the at most one-dimensional direction on the empty record, costing at most the reciprocal of the list size in mean squared norm by raw orthonormality. Use a common projection discarding both orientations if needed. Then (2) gives the triple bound for **all** such lists, including arbitrarily rare readings. It also works for end regions extending to disjoint half-spaces.

Write $N_l(B)$ for an endpoint count, $K_g(B,C)=\int_B\int_C K_g(x-y)\,dx\,dy$. The exact covariance is
$$
 \operatorname{Cov}(N_l(B),N_l(C))
       =\lambda_l\big(|B\cap C|+K_{g_l}(B,C)\big).                  \tag{3}
$$
Indeed in the same-pair integral expand the two sums of endpoint indicators. Distinct pairs cancel the mean product. Fix a positive-volume bounded box $B$ strictly in the future. For each fixed $j$ center its counts and divide by $\sqrt{\lambda_l(|B|+K_{g_j}(B,B))}$. These $r$ raw units are orthogonal and their reflected Gram after extra delay $T\ge0$ is
$$
       \frac{K_{g_j}(\theta B,B+Te_0)}{|B|+K_{g_j}(B,B)}\, I_r .       \tag{4}
$$
The scalar is strictly positive and independent of $r$. Hence the singular tail survives at every fixed physical buffer. In the all-family ultralimit there are uncountably many orthogonal nonzero vectors by indexing these columns with binary prefixes of length $\lfloor\log_2 r\rfloor$. Each diagonal spectral measure has lower edge exactly $g_j$ since the spatial Fourier transform with time weight $e^{-\omega t}$ is continuous and nonzero at $p=0$. Thus the first edge equals one and the second law has positive energies arbitrarily close to zero.

## 3. No collapsing vacuum in the second law

Even for the second law there is a uniform bound on centered raw unit pairings of two fixed-size boxes at distance $D\to\infty$, of order $O_B(D^{-4})$. To see it, enlarge **each** record separately to retain its internal pairs and the positions and labels of its singleton endpoints whose partners are outside that box. Do not reveal the outside partners. Internal pairs are independent of the opposite record and of all singletons. Conditional averaging removes them contractively.

On a box $B$ the singleton process for label $l$ is Poisson of intensity
$$
 d\nu_{B,l}(x)=\lambda_l\mathbf1_B(x)
        \left(1-\int_B K_{g_l}(x-y)\,dy\right)dx .
$$
The parenthesis is bounded below uniformly over $0<g_l\le1$ by the $K_1$ probability outside a ball of radius $\operatorname{diam}(B)$, since $K_g(x)=g^4 K_1(gx)$. Between disjoint boxes $B,C$ the shared pairs have intensity $\kappa_l(dx\,dy)=\lambda_l K_{g_l}(x-y)\,dx\,dy$ on $B\times C$. The bilinear form of $\kappa$ on the two singleton second-norm spaces has norm $\rho\le1$ by Cauchy and marginal domination. Also $\rho\le C_{B,C}D^{-4}$ for fixed shapes by the preceding lower bound and $K_g(x)\le C|x|^{-4}$ uniformly. The latter follows by $g^2e^{-g^2t}\le1/t$ in the integral. Use the direct sum over labels, so no inverse intensity remains.

For normalized generating products on the singleton processes the same-side Gram is $\exp\int uv\,d\nu$, and the cross Gram is $\exp\int u(x)v(y)\,d\kappa$ by the Poisson formula. On centered products drop the constant terms. Each degree $n\ge1$ now costs at most $\rho^n$ between its two tensor norms. Sum by Cauchy with weights $1/n!$ and use density as in §1. This gives the claimed centered bound for arbitrary raw units. Apply it to reflected translates, take the common limit at fixed $T$, then $T\to\infty$. The zero projection vanishes on every centered generator and hence on their closed span. The second law has a simple vacuum and zero positive edge. Tensoring either law with an independent frozen sign leaves (2) for the original readings and (4) unchanged while adding an invariant.

## 4. The same nonstatic bounded match in both laws

One may tensor **both** comparisons with one independent visible copy at fixed positive intensity and mass one, observing all endpoints as before. Equations (3)–(4) for the rare labels and the two different edge conclusions persist. Section 3 applies to all labels together. A uniformly bounded reading in a fixed region now differs by $o(1)$ in raw norm from the function obtained by setting its rare record empty. The bounded sector therefore sees the same visible law in both cases. A truncated visible count has a nonzero reflected centered return at some finite truncation, by (4) and second-norm convergence. Conversely a rare normalized column in (4) pairs with any uniformly bounded test by at most its bound times $O(\sqrt{\lambda_l})$, by the first absolute moment. These columns are orthogonal to the bounded span in the limit.

Here are details ensuring bounded compactness and the triple estimate even with this visible record. For any two or three bounded boxes separated by positive distances the **fixed visible law** on the boxes has a density in second norm relative to the product of its marginals. To prove this, use the enlarged records of §3. Internal pairs are independent and it suffices to consider singletons. On the direct sum of their one-point spaces $L^2(\nu_i)$ let $D$ have diagonal blocks zero and off-diagonal forms $\kappa_{ij}$ of §3. It is symmetric Hilbert–Schmidt by separation and the intensity lower. Also $\|D\|<1$. Given a singleton in one box, the probability its other endpoint misses the whole union is bounded below by the probability of displacement greater than the union diameter. Thus the row integrals of the nonnegative kernel are uniformly below one. Use symmetry and Cauchy. These bounds are uniform on fixed bounded configurations with a fixed minimum gap.

For the products of singly normalized generating functions, the Gram under the product reference is $\exp\langle u,v\rangle$ and their joint-law mean is $\exp(\langle u,Du\rangle/2)$, by expanding the same pair formula. For clarity diagonalize $D$ with real orthonormal basis and eigenvalues $d_k$. The first Gram is realized by vectors with entries $\prod_k (u_k^{n_k}/\sqrt{n_k!})$ for finite-support multi-indices, where $u_k$ are the basis coefficients. The joint mean is pairing with a vector whose odd occupancies have coefficient zero and whose coefficient at $(2n_k)_k$ is
$$
             \prod_k d_k^{n_k}\frac{\sqrt{(2n_k)!}}{2^{n_k}n_k!}.
$$
Its squared norm is $\prod_k(1-d_k^2)^{-1/2}<\infty$ by the binomial series, the strict norm bound and $\sum d_k^2<\infty$. Thus the joint mean is bounded in the reference second norm. Its representing density agrees on all generating tests, hence on finite count cylinders by power series uniqueness. Passing to the original readings contracts this density norm. For two reflected boxes at fixed positive gap this gives a Hilbert–Schmidt Gram operator and hence compactness of the buffered raw unit ball for the visible copy. This gives uniform finite nets for the bounded families and, by exhaustion with rational boxes and positive buffers, the same separable bounded match in the two laws.

For a list of length $d\to\infty$ take the projection in AM304 §2 discarding directions where the visible-law second-moment matrix of the unit direction $v$ **at empty rare record** has eigenvalues above $d^{-1/2}$, for both orientations. This costs at most $2\sqrt d$ dimensions. The part of the triple with rare occupation in the middle still obeys (2). Otherwise fix the entire rare record. Cauchy against the visible three-box density bounds the triple by
$$
        C d^{-1/4}\|F_A\|_{2,\mathrm{vis}}\|F_C\|_{2,\mathrm{vis}}.
$$
Indeed under the product reference use the fourth power of one directional overlap bounded by its square, the other by one, then integrate the middle variable first. Average over the rare record and use Cauchy again. This proves the vanishing triple for arbitrary lists at fixed separated boxes. Thus the same nonstatic bounded match and the vanishing triple allow different edges on the larger family of readings.

**Decision.** The unrestricted isolated pair cannot be excluded using just these symmetries, cones, bounded local compactness and the triple estimate. This does not counter the bounded ordinary heat premise of JS261. For example on a spatial torus periodize $K_g$ spatially and integrate the counts over the entire torus in a bounded positive time interval. The zero spatial momentum in (1) gives $r$ nonzero orthogonal eigenvectors at energy $g_1$ by (3), so the time-$T$ trace is at least $1+r e^{-Tg_1}$. A Wilson argument must use more than the displayed consequences.

**Comparison.** Günter Last and Mathew Penrose, [Lectures on the Poisson Process, Theorem 3.9 (3.4) and Exercise 3.5](https://www.math.kit.edu/stoch/~last/seite/lehrbuch_poissonp/media/lastpenrose2017.pdf#page=35). The simple-function step in their proof suffices and is given above. Compared JS261, AM304, [BN260 §5](net260.md) and [MC239 §1](match239.md). Searches on main and open PRs for Poisson dimer reflection positivity and Wilson Poisson rare pair gave no matching argument in returned excerpts. No priority claim.
