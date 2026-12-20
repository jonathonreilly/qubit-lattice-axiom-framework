# SQ103i. A sum over square positions that may change at every step

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof using [RC103i](row103i.md) at 3a8fdfcb4 and [OA64](outside64.md). Independent verification open. No framework premises.

Use the signed pressure of [MB103i](motion103i.md). Let $V=s^3$, $l=\lceil(\beta\log(2\beta))^{1/5}\rceil$, $\delta=\beta^{-1/5}\log^{4/5}(2\beta)$, and $s\ge4l$ even. A label is a spatial unit plaquette in one of three orientations, with no distinction between a path and its inverse. For a cyclic word $\mathbf p=(p_0,\ldots,p_{B-1})$, let $D_{\mathbf p}$ be the sum of $d(A)$ with exactly the four temporal faces erected on the edges of $p_i$ at each step $i$. There is **no restriction on the spatial plaquettes** of $A$.

For each step and possible previous label $p$, prescribe any set of allowed next labels of size at most $c/\delta$ for a sufficiently small absolute $c>0$. Positions need not be nearby. Use the last-to-first rule too. For large $\beta$ and even $B\ge4$,
$$
             \boxed{\qquad \frac1V\sum_{\mathbf p\ {\rm allowed}}
                        |D_{\mathbf p}|\le 12\,2^{-B} .\qquad}      \tag{1}
$$
For instance, all changes of orientation and all changes of the base by at most $c_1\beta^{1/15}\log^{-4/15}(2\beta)$ in maximum distance are allowed for sufficiently small $c_1>0$. No bound on total motion is imposed. The absolute value is **after** the sum over spatial supports for that entire word. In particular any selection of words by their temporal supports is allowed, including those outside MB103i (2).

## 1. Transfer on the conjugacy class of one plaquette

At every selected temporal crossing any proper subset of the four sides is a forest. Its integrated temporal kernel is constant. Thus by inversion and OA64 §3 the stated group sum is exactly the log defect on the maximum mask with all spatial faces and the indicated temporal faces. Use independent spatial rows with the three-dimensional law $\mu$ of RC103i as the reference, dividing out its partition factors which cancel from the defect.

Let $k$ be the probability density proportional to $\exp[-\beta(1-\operatorname{Re}g)]$ on SU(2) and $k^{*j}$ its $j$-fold convolution. For $\lambda=\sqrt\beta$ and an arbitrary fixed unit imaginary quaternion $e$, put $g_r=\exp(e r/\lambda)$. Up to a scalar, the temporal kernel between plaquette radii $r,t$ is
$$
 K_\beta(r,t)=\frac{\int k^{*4}(g_r h g_t^{-1}h^{-1})\,dh}{k^{*4}(1)} .
                                                                    \tag{2}
$$
Indeed along the oriented circuit the factors are $k(x_j h_{j+1} y_j^{-1}h_j^{-1})$. One can first gauge both trees of three sides to identity, placing the two products on the last sides. Successive integration of the intervening $h_j$ convolves the four central factors and leaves the one conjugation. All other temporal links integrate to one. This explains why replacing the radial kernel by an unaveraged heat step would change the estimate.

Let $\phi(r)$ be the average over the conjugacy class of $g_r$ of the corresponding translates of $k^{*2}$, divided by $\|k^{*2}\|_2$, in real Haar $L^2$. Then $K_\beta(r,t)=\langle\phi(r),\phi(t)\rangle$ by centrality and inversion symmetry. The norm is at most one and the feature is Lipschitz with absolute constant, even with this periodic definition for all $r\ge0$. In detail $\|k\|_2\asymp\lambda^{3/2}$, $\|\nabla k\|_2\le C\lambda^{5/2}$ by the radial integral with density proportional to $\sin^2\theta$. Convolution with a probability does not increase that derivative norm. Also $\|k^{*2}\|_2\ge c\lambda^{3/2}$ since a fixed positive mass lies in the radius $2/\lambda$ ball by restricting both factors. The speed of the translating group element is $1/\lambda$.

Uniformly on bounded $r,t$, as $\beta\to\infty$,
$$
   K_\beta(r,t)\longrightarrow
   K(r,t)=E_{\xi,\zeta}\exp(-|r\xi-t\zeta|^2/8)                     \tag{3}
$$
for independent uniform directions in $\mathbb R^3$. To verify, express the first three factors of $k^{*4}$ by their scaled principal logs. Each density converges to the standard normal by the sine Jacobian and $1-\cos\theta\asymp\theta^2$. They are bounded by $C e^{-c|x|^2}$. In the fourth factor divide by $\lambda^3$ and use the uniform constant bound. On compact sets the scaled log of the product converges uniformly to the sum, including inversion signs. The Gaussian integral for the four-fold sum divided by its value at zero gives $\exp(-|z|^2/8)$ at displacement $z$. The bounds justify truncation uniformly on compact displacements. Averaging the relative direction gives (3).

## 2. The two-copy term

Write $\phi_p=\phi(r_p)$ on one spatial row and
$$
            M_{pq}=E_\mu\,\phi_p\otimes\phi_q,\qquad
            T_{pq}=\operatorname{Cov}_\mu(\phi_p,\phi_q).
$$
Use the convention $(f\otimes g)h=f\langle g,h\rangle$. Set $M$ to the cyclic product of $M_{p_{i-1},p_i}$ in increasing time. The single and doubled integrals after scalar cancellation are $Z=\operatorname{Tr}M$ and $Z'=\operatorname{Tr}(M^2)$. This follows by integrating the separate rows in the product of inner products. All factors are trace class of trace norm at most one. The antisymmetric tensor projection gives
$$
       Z^2-Z'=2\operatorname{Tr}(\wedge^2 M),\qquad
       |Z^2-Z'|\le 2\prod_i\|T_{p_{i-1},p_i}\|_{\rm HS}.           \tag{4}
$$
Indeed for the singular values $a_j$ of a factor in decreasing order,
$$
 \|\wedge^2 M_{pq}\|_{\rm HS}^2
       =\sum_{i<j}a_i^2a_j^2
       \le \|M_{pq}\|_{\rm HS}^2\sum_{j\ge2}a_j^2
       \le \|T_{pq}\|_{\rm HS}^2 .
$$
Use the rank-one product of means as an approximant (or project the output off the mean). Apply the Hilbert–Schmidt trace bound on two factors and the operator norm bound on the rest. These identities also follow by finite-dimensional projection and passage in trace norm.

Uniformly in the word, $Z\ge 2^{-B}$ for sufficiently large $\beta$. To see this, restrict every row's two participating radii to $[0,H]$ for fixed large $H$. The probability per row is at least $1-\epsilon$ by OA64 (2). By (3) and Jensen on directions the kernel there is at least $(1-\epsilon)\exp[-(r^2+t^2)/8]$ at large coupling. Under $\mu$, $E r_p^2\le2+o(1)$ uniformly by RC103i (1),(4). After restriction this bound increases by at most a factor $1/(1-\epsilon)$. Independence of the rows before weighting and Jensen therefore bound $Z^{1/B}$ below by
$(1-\epsilon)^2\exp[-(4+o(1))/(8(1-\epsilon))]$.
Choose $\epsilon$ small since $e^{-1/2}>1/2$. This does not assume independence between the two plaquettes of a row.

## 3. Pay for the choices by squared correlations

I claim for every label $p$ and list $S$ of at most $c/\delta$ distinct labels,
$$
                         \sum_{q\in S}\|T_{pq}\|_{\rm HS}\le1/8.    \tag{5}
$$
Use the joint coupling of RC103i. Center the Gaussian features $\phi(|Z_p|)$ to get $G_p$ and put $\Delta_p=\phi_p-E\phi_p-G_p$. By the Lipschitz bound $E\|\Delta_p\|^2\le C\delta$. Put $\sigma^2=P_{pp}$ as in RC103i and $u_{pq}=P_{pq}/\sigma^2$. For the Gaussian features,
$$
 \|E G_p\otimes G_q\|_{\rm HS}\le v_\beta u_{pq}^2,\qquad
       v_\beta=E\|G_p\|^2,\qquad \sum_q u_{pq}^2=1/\sigma^2 .      \tag{6}
$$
For the first assertion expand the common Hilbert-valued function of a standard normal triple in normalized product Hermite polynomials, with coefficients $b_\alpha$. The constant and linear coefficients vanish by centering and evenness. Two triples with matching coordinate correlations $u$ and no cross-coordinate correlations pair equal indices with value $u^{|\alpha|}$, and distinct indices with zero, by the Gaussian exponential generating function. The Hilbert–Schmidt norm of $\sum u^{|\alpha|} b_\alpha\otimes b_\alpha$ is bounded by $u^2\sum\|b_\alpha\|^2$. This works at $u=\pm1$ as well. The last identity in (6) is projection idempotence.

The Gaussian contribution to (5) is strictly below $1/16$ eventually. Indeed by (3), bounded convergence and $\sigma^2\to2/3$,
$$
 v_\beta\longrightarrow
   \int_0^1(1+2x/3)^{-3/2}\,dx-(1+1/3)^{-3/2}
          =3(1-\sqrt{3/5})-(3/4)^{3/2}.
$$
For the diagonal kernel the angle cosine is uniform on $[-1,1]$, giving the integral. For the squared mean use two independent Gaussian triples. Multiplication by $3/2$ gives less than $1/16$ (also by squaring rational bounds on the roots).

Here is why the mixed errors cost a square root of the list size. For any centered square-integrable Hilbert-valued $U$ on the coupling space,
$$
     \sum_q\|E U\otimes G_q\|_{\rm HS}^2\le C E\|U\|^2 .           \tag{7}
$$
In fact the map $(h_q)\mapsto\sum_q\langle h_q,G_q\rangle$ from the Hilbert direct sum into scalar $L^2$ has norm bounded absolutely. Its squared norm is bounded using (6), $2ab\le a^2+b^2$ and the row and column sums. Apply its adjoint to each component of $U$ and sum. Thus the term with $\Delta_p,G_q$ summed in (5) costs $C\sqrt{|S|\delta}$. For the reversed mixed term one needs the coupling symmetry. The coupling was averaged over translations and coordinate permutations in RC103i. By translating each $q$ to the origin and permuting its orientation to a common one, the reversed term is of the preceding type at one fixed first label. Each new second label has multiplicity at most three if the permutation depends only on the orientation. The radius uses no orientation sign. This gives the same bound with another constant. Finally the two-error term costs $C|S|\delta$ by Cauchy. Choose $c$ sufficiently small to get (5). This argument would lose the asserted number of choices with an absolute first-moment error at each destination separately.

## 4. Summation

Equations (4)–(5) and the lower bound on $Z$ give
$$
       |1-Z'/Z^2|\le 2\prod_i(4\|T_{p_{i-1},p_i}\|_{\rm HS})
                           \le 2^{1-B}
$$
on each allowed word. Bound $|\log(Z'/Z^2)|$ by twice the first right hand side. Each matrix of allowed weights $4\|T_{pq}\|_{\rm HS}$ has row sums at most $1/2$. Summing closed products therefore costs at most $3V\,2^{-B}$ by summing all forward walks from each of $3V$ initial labels. This proves (1).

**Scope.** This is a uniform exponential estimate on an actual signed portion of the complement. It allows order $B$ changes of arbitrary prescribed displacements with growing branching. There is still only one square at each crossing. Neither (6) for the Gaussian nor (7) for a mixed term supplies an unrestricted row sum for the Wilson error against itself as $s\to\infty$. Multiple loops at a crossing and unrestricted temporal graphs remain. The spatial row comparison concerns a different law from a marginal of the full four-dimensional torus. It enters here exactly because inversion retains all the spatial interactions of each isolated row.
