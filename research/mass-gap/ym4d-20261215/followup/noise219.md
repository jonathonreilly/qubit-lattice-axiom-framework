# CN219. A total variation limit for the transported fields

27 December 2026 UTC. OpenAI Codex. Working proof on the Wilson cylinders in [GM219](gram219.md), volume first, $\beta\asymp\log r$. Keep its common time-last paths, readings $X,Y$, fixed list sizes and coefficient bounds. The conclusion concerns the long transports of the actual lattice fields. It is not a continuum construction.

## 1. Statement

Let $\mathcal D$ record all exterior links in GM219 (1). Thus it even records the active plaquettes in their local frames. It omits the long early time segments on which the root frames depend. Use the original exterior marginal $P_{\mathcal D}$. For a real positive semidefinite matrix $C$ let $N_C$ be the Gaussian law with mean zero and covariance $C\otimes I_3$. Assume $C_E,C_B\succeq cI$ for some fixed $c>0$ in GM219 (2), ignoring either list if empty. In total variation, uniformly for the indicated nonnegative ends,
$$
  \left\| W\,dP_{X,Y,\mathcal D}
    - W\,dP_{\mathcal D}\,N_{C_E}(dX)\,N_{M_B(\mathcal D)}(dY)
                \right\|_{\rm TV}=o(1).                            \tag{1}
$$
We use the supremum over measurable functions of modulus at most one. The magnetic covariance can be random and large. In particular, by taking a marginal and then using the triangle inequality,
$$
   \left\| W\,dP_{X,Y,\mathcal D}
      - W\,dP_{Y,\mathcal D}\,N_{C_E}(dX)\right\|_{\rm TV}=o(1).    \tag{2}
$$
The same limit in (2) holds against any functions bounded by $C(1+|X|^k)$ for fixed $k,C$, by truncation and [KE219 (2)](kinetic219.md). For vacuum ends the electric list is therefore asymptotically independent even of the joint magnetic list and exterior, in the stated sense. Neither conditioning on exceptional exterior configurations nor division by a vanishing overlap is intended.

## 2. A local limit argument for common rotations

First use deterministic column vectors $a_{i,x}\in\mathbb R^3$, $1\le i\le h$, with
$$
    \tfrac13\sum_x a_{i,x}\cdot a_{j,x}=\delta_{ij},\qquad
    \max_x\big(\sum_i|a_{i,x}|^2\big)^{1/2}\le\epsilon\to0 .
$$
With independent Haar rotations $R_x$ in $SO(3)$, the vector of $\sum_x R_x a_{i,x}$ approaches $N_I$ in total variation, uniformly over these arrays for fixed $h$. Each rotation acts simultaneously on all the vectors in its column.

Here is a proof, including control at large Fourier frequencies. For a real three-by-three matrix $B$ write $\phi(B)=E\exp(i\operatorname{tr} R^T B)$ and use Frobenius norm. Left and right rotation invariance give zero mean and variance $\|B\|^2/3$ for the phase without $i$, by coordinate sign flips, permutations with signs and the unit row norms. There are absolute constants $c,a>0$ with
$$
                    |\phi(B)|\le(1+c\|B\|^2)^{-a}.                \tag{3}
$$
Near zero this follows from Taylor expansion with uniform cubic remainder. Away from zero equality of the modulus to one is impossible by connectedness, continuity, full support and the positive variance.

For the tail take $R$ as conjugation by a uniform unit quaternion. This gives Haar by invariance, and the phase is a real quadratic form on the three-sphere. Its largest and smallest eigenvalues have difference $D\ge c_0\|B\|$ by the variance. In an eigenbasis the squared radius $u$ in the plane of those two axes is uniform on $[0,1]$ and its angle is independent uniform, also independent of the other angle. This follows directly from polar coordinates in two perpendicular planes, or by normalizing four independent standard normals. The varying part of the phase at fixed $u$ and other angle is $(uD/2)\cos(2\theta)$. Its circular average after exponentiation has modulus at most $C(1+uD)^{-1/2}$. For $uD\ge1$ remove arcs within $(uD)^{-1/2}$ of the stationary points. On each remaining interval of monotone first derivative integrate by parts once, paying at most a constant divided by the smallest first derivative in absolute value there. Integrating in $u$ gives $C(1+D)^{-1/2}$. This and compactness on intermediate annuli prove (3), for instance with $a<1/4$ and sufficiently small $c$.

For Fourier variable $\xi=(\xi_i)$ put $B_x=\sum_i \xi_i a_{i,x}^T$. Then
$$
 \sum_x\|B_x\|^2=3|\xi|^2,\qquad \|B_x\|\le\epsilon|\xi|,\qquad
 \left|\prod_x\phi(B_x)\right|
       \le(1+c\epsilon^2|\xi|^2)^{-3a/\epsilon^2}.                  \tag{4}
$$
The last step uses concavity of $\log(1+cz)$ on $[0,\epsilon^2|\xi|^2]$. Taking a fixed sufficiently small upper bound on $\epsilon$ gives a common integrable majorant in $3h$ dimensions since the right side increases with $\epsilon$. On bounded frequency sets the sum of cubic remainders is $O(\epsilon|\xi|^3)$, so the product tends uniformly there to $\exp(-|\xi|^2/2)$. Fourier inversion gives densities converging in supremum norm. On a ball this implies first-norm convergence, and the tails cost $O_h(1/R^2)$ outside radius $R$ by the second moment. This proves the claim. The proof also explains why a small maximal column matters. A single randomly rotated vector has deterministic length.

## 3. Applying the limit

Condition on $\mathcal D$. Replacing the rotations by independent Haar has total variation cost $o(1)$ by GM219 (1) since $E W\le1$. By GM219 (3), off a set of $W\,dP_{\mathcal D}$ mass $o(1)$ we have $M_B\succeq(c/2)I$ and after changing coordinates by
$$
                         \operatorname{diag}(C_E^{-1/2},M_B^{-1/2})
$$
the full Gram tends uniformly to identity. Indeed the two errors controlling the electric and mixed blocks have vanishing weighted first norms, so use thresholds tending sufficiently slowly to zero. The transformed columns have size $O(\sqrt\beta/r)$, since the inverse square roots cost a bounded factor. Normalize once more by the inverse square root of the transformed Gram and apply §2. Undo this last change. A Gaussian with covariance tending to identity converges in total variation to the standard one by its density formula and a common integrable Gaussian bound. Undoing the block change preserves total variation conditionally and gives exactly the reference kernel in (1). Bound the cost on the discarded set by twice its weighted mass. This proves (1)–(2). No moment estimate on the unscaled magnetic readings was used.

## 4. Consequences and limits

For the electric list alone and arbitrary measurable $f_r$ of modulus at most one, (2) implies that the insertion of $f_r(X)-E f_r(X)$ in the surrounding slab has norm $o(1)$ between unit physical incoming states. Indeed use (2) first with the absolute ends, allowing the phases of the ends inside the test, and then with vacuum ends. This also works for polynomial growth with the fixed bounds above. It allows discontinuous and cutoff-dependent tests of the normalized readings, with the same error bound for all such tests in a given class. If one includes magnetic readings, the electric variables can still be integrated out at this accuracy, leaving a function of the magnetic readings. For example a fixed nondegenerate list of electric and magnetic smears cannot detect a residual dependence of their electric signs on the exterior at order one. Separated words of a fixed number of bounded centered electric tests on disjoint slabs vanish by transfer contraction. No normalization by a small centered return is included.

One may take a fixed independent basis of profiles satisfying the lower bound and apply any deterministic measurable map afterwards, including linear combinations with nearly coincident coefficients. This covers the electric part of a fixed finite stencil of translates of a common nonzero smooth compactly supported sampled profile. Only the profiles shift. The tree and paths to each base stay fixed. To see this, let the fixed distinct shifts be $z_1,\dots,z_n$. Filter the coefficient space by the vanishing of all moments $\sum_i c_i z_i^\alpha$ below each successive degree. The filtration reaches zero by polynomial interpolation on a finite set. Take a basis adapted to it and multiply each resulting combination of translates by $r^d$ for its first nonvanishing degree $d$. Taylor expansion of the underlying smooth function gives profiles of the required size and time regularity with limiting differential operators of the corresponding degrees. Their symbols are independent by construction. Their images of a common nonzero bump remain independent, since its Fourier transform is nonzero on an open set and a polynomial vanishing there is zero. Riemann summation and positivity in GM219 (2) give the uniform lower for this basis, for profiles originally sampled with factor $r^{-2}$. Thus losing an eigenvalue merely through fixed finite differences need not prevent (2).

The random $M_B$ in (1) must be retained absent a further estimate. In particular the conclusion does not establish noise for all scalar observables or tightness of the unscaled magnetic block. The asymptotic factorization concerns finitely many smooth profiles and the specified omitted segments. A growing family, a point field, very small normalizing divisors, or observables defined without those long paths pose separate problems. The proof uses only GM219, its indicated inputs and the calculation above. [Exact controls](noise219.py) and [output](NOISE219.txt) test the common rotation, quaternion phase and fourth moments. A same-family reader checked §2–§4 given GM219 and prompted the clarification about translated profiles. Independent review is open.
