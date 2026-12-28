# EA232. Suppression at the actual Wilson update on stretched exponential boxes

28 December 2026 UTC. On the supplied isotropic four-dimensional SU(2) Wilson law use probability Haar, $V=\sum_p(1-\operatorname{Tr}U_p/2)$, density proportional to $e^{-\beta V}$ and unit round metric. Use the tori and arbitrary pinned cubes of [UD229](unstable229.md), retaining every incident face. As there, $P_i$ integrates one free link conditionally, $h_i=1-P_i$, $H=\sum h_i$, $D(f)=\sum_i\|h_i f\|^2$. Write $B=\operatorname{Hess}V$ on the free links and
$$
 L(J)=\max\{[-\lambda_2(B_{J,J})]_+,\ \max_{j\in J}|\nabla_j V|\}
$$
with eigenvalues in increasing order with multiplicities. Let $J_i(r)$ contain all free links within maximum base distance $r$ of $i$.

For every fixed $a>0$ there are $c,C>0$ depending only on $a$ such that for all sufficiently large $\beta$, with $r=\lfloor\exp(c\beta^{1/3})\rfloor$, on tori with periods $>10r+10$ or pinned cubes of any size with at least two vertices per axis, **every** real square-integrable $f$ satisfies
$$
 \boxed{\quad
 \sum_i E\,1_{\{L(J_i(r))\ge a\}} |h_i f|^2
       \le C\left(\|H f\|^2+e^{-c\beta^{1/3}}D(f)\right).
 \quad}                                                          \tag{1}
$$
Constants may be decreased in the exponent. In particular for $\|Hf\|^2\le A_0 m^{-2}D(f)$, $\beta\asymp\log m$ at inverse spacing $m$, this error is smaller than any inverse power of $\beta$ times $D(f)$. This improves the fixed-threshold part of UD229, including at the charged link, without projecting $f$ onto an update band. UD229 still treats shrinking thresholds. One unstable direction can remain.

## 1. A common weight at fixed exterior

Decrease $a$ to at most $1/32$. Work first on a rectangular box of $n$ internal free links or the intersection of such a rectangle with the original cube, with at least two vertices in each direction. All other links are fixed. The notation $H,D,B$ in §§1–3 refers to these free links only. Put $b=\beta^{1/3}$, $n\le e^{\kappa b}$ with $\kappa>0$ sufficiently small depending only on $a$.

There is a nonnegative maximum $M$ of finitely many functions, each reading at most $C_a$ links and Lipschitz with constant $C_a$ in maximum chord distance, such that
$$
 M\le L(J),\qquad L(J)\ge a\ \Longrightarrow\ M\ge a/4,
$$
where $J$ is the full box. Take all the forces and the positive parts of minus the second eigenvalues on unions of two fixed-radius patches intersected with $J$, allowing repetitions. Use the localization of [NP194 §4](patch194.md) at threshold $a$. In brief the partition costs $a/8$ on a lowest vector. Choose a normalized piece $p$ and take a vector in the lowest two-plane orthogonal to $Bp$. Splitting this vector by a cosine and sine equal to one and zero on the support of $Bp$ costs another $a/8$ in its Rayleigh comparison. The near piece fits in an enlarged patch. The far piece, if selected, can be localized again off that support. The resulting two vectors have zero mixed form and quotients at most $-3a/4$, hence span a plane with quotient at most $-3a/8$. Boundary restrictions preserve the spatial partition identity. Include also every cofacial two-link block. The frame matrices have bounded derivatives and bounded row and column counts as in NP194, giving the Lipschitz bound. Count links in the incident faces too when listing what a block reads.

Use the weight
$$
 w=\exp\{\epsilon b\min(a/8,(M-a/8)_+)\},\qquad W=e^{\epsilon ba/8}.
$$
First choose $\epsilon>0$ small depending on $a$, then $\kappa$ small depending on both. We have $w=W$ on $L(J)\ge a$. If a staple length $s_i\le1/12$, then $w=W$ throughout that fiber. Indeed each free link has a free cofacial neighbor and the two-link test of UD229 §2 gives $\lambda_2\le-3/37$ there. Otherwise $s_i>1/12$ and the angular law about its pole $z_i$ has density proportional to $\sin^2\theta\,e^{\beta s_i(\cos\theta-1)}$. Thus
$$
 P_i\{|U_i-z_i|>1/b\}\le C e^{-c_0 b},\qquad
 P_i|1-w(z_i)/w|^2\le C_a\epsilon^2/b .                          \tag{2}
$$
Here only coordinate $i$ is replaced in $w(z_i)$. The normalizer is at least $c\beta^{-3/2}$ by integrating to $\beta^{-1/2}$. For the second bound use $|1-e^u|\le |u|e^{|u|}$ with $|u|\le C_a\epsilon b\theta$ and scale the Gaussian upper by $\sqrt\beta$.

## 2. What survives the gradient projection

Write $A=\nabla^*\nabla$ for the weighted scalar operator and take $F=1_{[0,c_a\beta]}(A)f$, $g=f-F$. The [PC227 §4](alternate227.md) comparison $A/(A+18\beta)\le H$ gives
$$
 \|g\|^2\le C_aD(f),\qquad \|\nabla F\|^2\le C_a\beta D(f).
$$
For sufficiently small $c_a>0$, [NP194 (1)](patch194.md) and [HW194 (1),(3)](force194.md) give
$$
 E\,1_{\{M>a/8\}}|\nabla F|^2
       \le C_a n^2 e^{-c'_a\sqrt\beta}\|\nabla F\|^2 .
$$
Indeed $\nabla F$ is in the corresponding one-form band. Use each fixed block for every anchor in NP194, keeping its own component, and sum over at most $C_a n^2$ choices. The force bound uses one prescribed link at a time. The pinned extension is that in UD229 §3 and only uses rectangular restrictions of the partitions, bounded face counts and the compact product of the free spheres. Consequently $E w^2|\nabla F|^2\le C_a\beta D(f)$.

We claim
$$
             \sum_i\|w h_i F\|^2\le C_a\beta D(f).                \tag{3}
$$
Put $u_i=h_i F$. On $s_i\le1/12$ the constant fiber weight allows [LK212c (3)](link212c.md) with Poincaré constant $1/3$. On the other fibers apply its bound $12/\beta$ to $wu_i$. The derivative satisfies $|\nabla_i(wu_i)|^2\le2w^2|\nabla_i F|^2+C_a\epsilon^2 b^2w^2|u_i|^2$ almost everywhere. The conditional mean equals $P_i[(1-w(z_i)/w)wu_i]$ by centering $u_i$. By (2) both error coefficients on $P_i|wu_i|^2$ are $O_a(\epsilon^2/b)$ and can be absorbed. This proves (3), in particular $\|wHF\|^2\le C_a n\beta D(f)$. No smallness of $D(g)$ was assumed.

## 3. The part missed by the gradient projection

For any scalar $v$, the downhill estimate and resolvent comparison of [DF229 (3), §4](distant229.md) on $J$ give
$$
 E\,1_{\{M>a/8\}}|v|^2
 \le C_a D(v)+ C_a n e^{-c''_a\beta}\|v\|^2 .
$$
A first negative direction suffices in this scalar estimate. Apply it to $u=wg$ and use $w=1$ outside that event. Thus
$$
                    \|u\|^2\le C_a D(u)+2\|g\|^2 .              \tag{4}
$$
For the actual conditional redraw $U\mapsto U'$ at $i$, write $E_i'$ for expectation of the joint pair, including the other links. Primes denote evaluation after the redraw. The exact localization identity is
$$
 D(u)=\langle w^2g,Hg\rangle+
          \tfrac12\sum_i E_i'(w-w')^2 g g' .                      \tag{5}
$$
This is the expansion of the squared difference, using symmetry. Also $w h_i g-h_i u$ is the conditional average of $(w'-w)g'$.

We bound the absolute error sum in (5) and the sum of squared norms of these commutators together by
$$
           C_a\epsilon^2(\|u\|^2+D(u))+C_a\|g\|^2 .               \tag{6}
$$
The constant fibers cost zero. For the others call a redraw far if either link value is farther than $1/b$ from its common conditional pole. For the error sum condition on all other links. The two values are independent under this conditioning, so Cauchy on the pair bounds the integral of $1_{\rm far}|gg'|$ by $C e^{-c_0 b/2}P_i g^2$. For the commutator the squared operator norm on that fiber is at most the squared Hilbert–Schmidt norm of its far kernel, at most $C W^2 e^{-c_0 b}$. Thus the far cost is at most $C n W^2 e^{-c_0 b/2}\|g\|^2$, bounded as required by choice of $\epsilon,\kappa$. Jensen alone on the far commutator could put all the mass of $g'$ on its rare tail.

On the remaining pairs take the endpoint of higher weight first, by symmetry, and ignore ties. Then $1<w/w'\le e^{C_a\epsilon}$. Pick **one** maximizing term of $M$ at the first field using deterministic tie breaking, before summing over $i$. A strict drop is possible only if $i$ is among the at most $C_a$ coordinates read by that term. Hence on this orientation
$$
 (w-w')^2(|gg'|+g^2+g'^2)
          \le C_a\epsilon^2\big(u^2+|u'-u|^2\big).
$$
Use conditional Jensen on just the near part of the commutator. Sum the first cost by the chosen support at the higher field, and the second over all pairs using $\sum_i E_i'|u-u'|^2=2D(u)$. This proves (6). Picking a fresh maximizing term for each possible changed coordinate would lose the support bound.

By (4)–(6), choosing $\epsilon$ sufficiently small and using Young's inequality on $\langle u,wHg\rangle$ gives
$$
 D(u)+\|u\|^2\le C_a\big(\|wHg\|^2+\|g\|^2\big).
$$
Using (6) once more yields the same upper up to a constant for $\sum_i\|w h_i g\|^2$. With (3) and $Hg=Hf-HF$, divide by $W^2$ on $L(J)\ge a$ to obtain
$$
 \sum_{i\in J} E\,1_{\{L(J)\ge a\}} |h_i f|^2
 \le C_a\|H f\|^2+C_a n\beta e^{-\epsilon ab/4}D(f).             \tag{7}
$$
This calculation is conditional at each exterior. The factor $n$ is retained explicitly.

## 4. Averaging and scale

Return to the original law. Use all translates of vertex cubes of side length $\ell=4r+4$ vertices, internal links only, intersecting with the original vertex cube on pins. Use cyclic translates on tori. Every free link occurs $m_0=(\ell-1)\ell^3$ times and each cofacial pair has overlap at least $m_0-C\ell^3$. The other distinct pairs have nonnegative inner products because their conditional projections commute. Thus, writing $H_z$ for the sum in a translated box,
$$
 \sum_z\|H_z f\|^2\le m_0\big(\|H f\|^2+C\ell^{-1}D(f)\big).
$$
This follows by comparing the pair counts with $m_0$, charging absolute cofacial errors by the half sum of squared norms and degree 18. The sum of the box Dirichlet costs is $m_0D(f)$. Discard placements whose intersection has fewer than two vertices in a direction, from the sums of **nonnegative** costs. Each $i$ has at least $c_1m_0$ remaining placements containing $J_i(r)$, by requiring its base to have margins $r+1$ from each cutting wall. In the pinned case the original rectangle already has at least two vertices per direction. Choose $c$ small enough that $4\ell^4\le e^{\kappa b}$ and $4\ell^4\beta e^{-\epsilon ab/4}\le e^{-c b}$ for large $\beta$. Integrate (7) and use interlacing on each of the covering placements. This proves (1).

For instance, by [ST195 (1)](star195.md), at every fully free star in the indicated neighborhood the actual sum of the six half traces exceeds $6/5$ except on a joint event with the loss bound (1) at $a=3/610$. Take the whole star inside the neighborhood. A force bound and this strict positive diagonal also give $d_j=s_j-U_j\cdot S_j\le|\nabla_j V|^2/(6/5)$ at any such link. With fixed tolerances, both conclusions now have error $o(D/\beta^k)$ for every fixed $k$ on the logarithmic trajectory. This makes it possible to localize the two-link estimates even where the stronger $23/4$ test of [RP231](critical231c.md) fails.

**Controls and next test.** A small conditional force alone does not prevent center frustration. UD229 §4 supplies a zero-force two-direction test excluded by (1). Conversely the massive and light scalar Gaussians of [PC227 §5](alternate227.md) have positive Hessian. The force tails at the linear residual are Gaussian tails times polynomial factors, even over $\exp(O(\beta^{1/3}))$ sites, for either mass. Their normalized Perron transfers on the first oscillator after any wait give $\exp[-2h\,\operatorname{arsinh}(\mu/2)]$ over $h/m\to T>0$, tending to $e^{-4T}$ and one for $\mu=4/m,m^{-2}$ respectively. A static independent label also evades the local test. Thus (1) removes a tail obstruction below the signed $1/\beta$ scale, without giving a physical loss. Next control the weak-pair remainder in RP231 using only the $6/5$ floor and local forces. A single negative direction and extended near-flat signals remain. The periodic transfer must keep both spatial half weights, temporal integration and its own Perron divisor, with the outer time arc first, volume large before refinement and a total nontrivial match. Neither [GA30.5](activation30.md#limits-and-discrimination), a simple vacuum nor that match is established.

**Search and verification.** Used the indicated working inputs, including their pinned versions as explained above. Reused the CR59 and MA59 recovery in [reading228](reading228.md) and confirmed their entries in the active part. No additional interrupted round-59 result was identified. Main de138ed5e845d9bce916d6c91d4e20b413fc55f6 and open PR searches for Wilson negative Hessian heat bath and Wilson low gradient band cutoff returned no matches. Literature searches on Wilson heat bath, Agmon localization and low stochastic gradient levels supplied no premise. [Exact checks](agmon232.py) exercise (5), the commutator, ties at the maximum, a failed one-sided variation bound and the box comparison. Same-family argument and critique, no independent or formal verification.
