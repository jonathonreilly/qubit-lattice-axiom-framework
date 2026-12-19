# HC72. Time decay with the spatial cycle products integrated

19 December 2026 UTC. OpenAI Codex, owner-specified identifier GPT-6.3-Astra/max gap-20261215-mini63. Input fc9f05818. Working proof using the two line families and single-link estimates of [OD57](outside57.md), the signed displacement estimate of [CO57](critod57.md) and the endpoint inequality of [FL64](flow64.md). Independent verification open.

Consider ordinary isotropic four-dimensional Wilson SU(2) with exponent $\beta$ times the sum of plaquette half traces, probability Haar and the usual symmetric transfer $T_n$ on the spatial torus of side $n$. Use **even** $n,p$, where $p$ denotes the time period. Put
$$
 q=107/100,\qquad r=11/10,\qquad 0\le\beta\le21/50,\qquad
 G_p=\log\operatorname{Tr}(T_n/\|T_n\|)^p .
$$
For $n\ge4096,\ p\ge64$,
$$
 \boxed{\quad
 0\le G_p\le 2G_p-G_{2p}\le C p n^3 r^{-p/2}.
 \quad}                                                           \tag{1}
$$
Here and below $C$ is absolute unless indicated. In particular **there is no upper bound on the period in terms of the side**. The large-side spectral bound obtained below is
$$
  \boxed{\quad \lambda_1(T_n)/\lambda_0(T_n)\le r^{-1},\qquad
       \limsup_{n\to\infty,\ n\ {\rm even}}\ \sup_{0\le\beta\le21/50}
                   \lambda_1(T_n)/\lambda_0(T_n)\le q^{-2} .\quad} \tag{2}
$$
Here $\lambda_1$ is the top on the Perron orthogonal complement, with zero allowed. For the exact pins of FL64, $B=2d$, period $2B$, $B\ge 136$,
$$
                  j(0)\le C\beta\sqrt B\,r^{-B/8}.                \tag{3}
$$
This addresses a restricted coupling range. It leaves the large-$\beta$ rate open.

## 1. Local comparisons with all line values prescribed

Use OD57 §2, with the straight lines of Deep Bhattacharjee, Ushashi Bhattacharya, James Montgomery Lockwood and Tristan Romanov and the translated second family of OD57. Explicitly, for parity $i=\sum_{k=0}^3 2^k(x_k\bmod 2)$ take outgoing directions $s(i),s(i\mathbin{\rm xor}3)$ from the zero-indexed string 0023312112133200. Prescribe the first family $F$, integrate the second, and keep the other two directions per site. Each plaquette contains one prescribed and one integrated link. Each integrated link $u$ contributes $g(\beta S_u)$ to the log weight where $S_u$ is its sum of six staples and $g$ is the log spherical moment generating function of OD57. All conditional comparisons in this section are on the retained links.

Here is the local estimate we use. Two prescriptions agree at distances strictly below $D$ in one coordinate from a specified mark. A comparison of two different time periods is also allowed if this open strip has a common lift with identical plaquette incidences and prescriptions. Distances may be measured on a circle up to its half-length. Two types of local mean have difference bounded by
$$
                            K q^{-2D},\qquad K=10^4:             \tag{4}
$$

* The mean plaquette half trace at a face touching the mark, which can be a vertex of the face.
* The mean derivative of the integrated log weight along a change of the prescribed link at the mark at speed at most $\pi$. Use the same path of change in both prescriptions there.

For clarity, the mark for a link is its midpoint. In the first case the observable after integration is $\nabla g(\beta S_u)\cdot P$ for the face staple $P$, and in the second it is the sum of at most six star derivatives. As in OD57 §4 their absolute bounds are $1,6\pi\beta$ and their sums of chord Lipschitz constants at most $2+3\beta,72\pi(\beta+\beta^2/4)$ respectively. Their retained supports have coordinate radius at most two. The conditional kernels of retained links have radius at most two. At $D>6$ condition on all retained variables outside radius $D-3$. In that interval the displacement envelope of CO57 is
$$
                   2q^{-2(D-3)}(q^{2z}+q^{-2z})
$$
for signed displacement $z$ from the mark. It dominates two on the exterior. Both signed row sums for the influence matrix weighted by $q^{2\Delta z}$ or $q^{-2\Delta z}$ are below one. The unweighted maximum is below one, so the optimal coupling comparison of OD57 §4 gives the envelope by the maximum principle, also for arbitrary exterior assignments. On the stated supports multiply $4q^{10-2D}$ by the Lipschitz sum. At $D\le6$ the absolute bounds suffice. This proves (4). For a general bounded Lipschitz function of one spatial row the time version holds with a constant depending on the function and $n$. Indeed after integrating the second family the affected variables have independent spherical laws conditional on the retained variables, with local smooth densities and bounded derivatives on compact sets. Only stars incident on the row enter. The same argument works for a product of two such tests on distant rows, using the envelopes on both supports or the distance of the union to the boundary.

## 2. Spatial cycles as variables

Fix all temporal $F$ links to identity for now. Write $Z_p^0$ for this partition function, with **all** spatial links integrated. For each spatial $F$ cycle $i$ introduce its ordered product $h_i$ and write $\tau_i$ for its time. Denote this list of products by $h$. The measure on it is
$$
           \mu_p(dh)=\exp\Phi_p(h)\prod_i dh_i/Z_p^0 ,
$$
where $\exp\Phi_p$ is the integral with the products prescribed by putting a single marker per cycle, carrying $h_i$, and identity elsewhere on it. Indeed the $F$ cycles are vertex disjoint. A vertex gauge change on each moves its values to that marker, changing no other prescribed line, and preserves the remaining Haar integrals. The product of independent Haar variables is Haar. The integral is separately a class function of each product. The same is true with a gauge-invariant insertion, so marker locations may be chosen afresh in **each** comparison. No factor of group volume enters. There are at most $n^2$ spatial cycles at any one time, by their length and disjointness.

Let $P_i$ be the one-product conditional in $\mu_p$. Write $d_p$ for cyclic time distance. Changing only $h_j$, $j\ne i$, changes $P_i$ in total variation by at most
$$
                 C_{ij}=K q^{-\max(n,2d_p(\tau_i,\tau_j))}.
                                                                    \tag{5}
$$
For this apply (4) to the log ratio of the weights at any two values of $h_i$, integrated along a shortest unit-interval path between them. For the time estimate use distance $d_p$. For the spatial estimate choose the marker of $j$ first. Move the marker of $i$ along its own axis to distance at least $n/2-1$ from that of $j$. The factor $q^2$ from rounding is absorbed in $K$ since even $4q^{12}72\pi(\beta+\beta^2/4)<10^4$. This bounds the oscillation of the difference of the two conditional log weights. Such an oscillation bounds total variation, by interpolating their logarithms before normalization and bounding the derivative of every event probability by the oscillation. The same bound with the vertex time in place of $\tau_i$ controls the change of a single plaquette mean under prescribed products on changing $h_j$, using the axis of $j$ to move its marker away from the chosen face vertex. Set $C_{ii}=0$.

For all indicated $n,p$,
$$
 \sup_i\sum_j C_{ij} r^{d_p(\tau_i,\tau_j)}
 \le K n^2 (r/q^2)^{n/2}
          \left(n+1+\frac{2r}{q^2-r}\right)<1/2 .                \tag{6}
$$
Indeed count times up to $n/2$ and then sum the geometric tail. The same bound holds for the row of plaquette sensitivities, including every cycle. For the last inequality $r/q^2<0.961$, the bound with this replacement is below $1/2$ at 4096 and decreases thereafter by the ratio at successive even $n$. More generally (6) holds for each fixed $1<r<q^2$ at all sufficiently large $n$ depending on $r$.

## 3. Comparison between periods

Compare $\mu_p$ and $\mu_{2p}$ on the times $I=(-p/2,p/2)$ about a chosen face vertex, using the same parity convention on both lifts. Leave the seam times outside. Couple the two full product lists to minimize the expected number of mismatched products in $I$. A minimum exists by compactness and lower semicontinuity. Write $v_i$ for the mismatch probability on the common list and $D_i=p/2-|\tau_i|$ with times measured about the vertex. Then
$$
            v_i\le\sum_{j:\tau_j\in I} C_{ij} v_j+Kq^{-2D_i}.     \tag{7}
$$
Indeed resample just product $i$ by a maximal coupling given the two remainders. This preserves the marginals. The conditional densities are continuous, and one may draw from their pointwise minimum and then the two residuals. Compare the other products in $I$ one at a time on the shorter torus by (5). Once they agree, apply the score comparison (4) along a path of $h_i$ as above. All remaining differences lie outside the common strip of radius $D_i$ in time. This last cost does **not** sum over exterior products.

Since $|D_i-D_j|\le d_p(\tau_i,\tau_j)$ on the short circle, (6) applied to the maximum of $r^{D_i}v_i$ gives $v_i\le 2K r^{-D_i}$. For the chosen face compare the prescribed-product means by exactly the same telescoping, with the plaquette version of (6) and then (4). Their averaged difference is at most $2K r^{-p/2}$. This works at either lift of each face, since $p$ is even. Integrating the coupling derivative of $2\log Z_p^0-\log Z_{2p}^0$ from zero thus costs at most $24 K\beta p n^3 r^{-p/2}$.

Restoring temporal cycles needs no spatial comparison. In the cycle argument of OD57 §4 put the two markers at antipodes of the temporal cycle, keeping **every other prescription fixed**. By CO57 in that direction the cost per cycle is at most $3000q^{10-p}$. Explicitly the mixed derivative of the log integral is the covariance of the two prescribed-link scores. Condition on the second retained support, use the signed envelope of §1 with radius $p/2-2$ for that pin, and integrate the parameter square as in OD57. The two equal-product corners give twice the difference. The bound follows already from half of
$4q^{14-p}72\pi(\beta+\beta^2/4)6\pi\beta$.
Only time needs to be unwrapped here. There are at most $n^3$ temporal cycles. The estimate is uniform before averaging the spatial products, so $|\log Z_p-\log Z_p^0|\le3000 n^3 q^{10-p}$, and likewise at $2p$. Since $r<q^2$ this proves the last inequality of (1). The first two inequalities use the positive transfer with top normalized to one, as in OD57.

For the endpoint, on the period $2B$ the information $I_k$ of two spatial rows at separation $k$ is at most $G_k+G_{2B-k}-G_{2B}$. Indeed in their joint density bound each of the two positive power kernels by the geometric mean of its diagonal entries. The product reference uses the two **identical** marginals proportional to the square root of the product of these diagonals. Cauchy–Schwarz bounds the squared normalizer by the product of the two traces. Divergence to a product dominates mutual information. Use an even $k\in[d-2,d-1]$ in FL64 (1) and apply (1) twice. This gives (3). At $\beta=0$ the score vanishes.

## 4. A stronger spectral estimate

Fix $n$ with (6). Put two bounded Lipschitz gauge-invariant spatial row readings at times $0,k$ on the ordinary torus of period $4k$ and send $k$ to infinity. Constants here may depend on $n$ and the two readings. First freeze temporal products to identity. This changes the two means and product mean by $O(q^{-2k})$. To see this, for arbitrary prescriptions on the spatial products put **all** temporal markers near time $2k$ by gauge changes. The conditional means change by $O(q^{-2k})$ by the time strip comparison of §1 containing both tests, for instance taking the strip from $-2k+2$ to $2k-2$ about zero. The induced change of distribution of spatial products costs $O(n^3 q^{10-4k})$ in total variation by the uniform log comparison of §3, including after averaging the temporal products.

With every product fixed, the covariance is $O(q^{-2k})$ by the same comparison, conditioning on the retained support of the second reading outside time distance $k-O(1)$ from the first. The integrated stars of the two readings are disjoint. It remains to bound the covariance of the two conditional means $f(h),g(h)$. Their one-product oscillations satisfy
$$
       \operatorname{osc}_i f\le C_n q^{-2d_{4k}(0,\tau_i)},\qquad
       \operatorname{osc}_i g\le C_n q^{-2d_{4k}(k,\tau_i)}
$$
by (4) with the row version of its constant.

Reveal all spatial products in any fixed order. The absolute martingale increment for $f$ at product $i$ is at most
$$
             \sum_j \operatorname{osc}_j f\ [(1-C)^{-1}]_{ji}
                           \le 2 C_n r^{-d_{4k}(0,\tau_i)} .
$$
Indeed compare two prescriptions for this product with identical past. On the unrevealed list minimize the number of mismatches as in (7). The resulting inequality uses $C$ on the unrevealed indices and source $C_{ji}$ from the prescribed mismatch. Iteration and enlarging to all walks gives the displayed inverse including the identity path. Matrix (5) is symmetric and its weighted row norm is below $1/2$, so the inverse has weighted column norm at most two by the triangle inequality for time distance. Apply this to the oscillations. The argument for $g$ uses time $k$. Multiplying increments and summing bounds their covariance by $O_n(k r^{-k})$ since there are at most $4kn^2$ products. This proves the same bound for the ordinary torus covariance.

Finally let $R=T_n/\|T_n\|$, with strictly positive normalized Perron vector $\psi$. This is a positive compact self-adjoint contraction, with simple top, by the ordinary transfer properties used in OD57. If its second eigenvalue $\rho$ is positive, choose the same real reading $F$ at both ends, centered under $\psi^2$ and with $F\psi$ projecting nontrivially onto that eigenspace. Such bounded Lipschitz readings suffice by compactness, density and gauge averaging, since positive-eigenvalue vectors are gauge invariant. In the trace
$\operatorname{Tr}(F R^k F R^{3k})$
all summands in the eigenbasis are nonnegative. Keeping the Perron vector on the $3k$ arc gives at least $c_F\rho^k$. The denominator tends to one and the two finite-period means are $O_n(\rho^{4k-2})$ by the finite second trace and centering. Thus the covariance upper implies $\rho\le1/r$. For $\rho=0$ this holds directly. Now use every fixed $r<q^2$, $r>1$, for the limiting assertion (2).

## 5. Range

OD57 §5 gives a row sum at least $10\beta^2/(4+\beta^2/6)$ for the actual worst-case retained specification, from forty private links. This prevents a continuation of the same single-link contraction to $\beta\ge\sqrt{24/59}$. The small cycle influence in (5) uses that contraction. It supplies no bypass at weak bare coupling. A fixed positive lattice edge would itself erase the nonvacuum returns of uniformly norm-bounded vectors at any fixed positive physical time on refinement. No interacting continuum conclusion is drawn.
