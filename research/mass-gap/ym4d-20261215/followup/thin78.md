# TH78. Sparse revealed sets and adaptive selection within one plane

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [SC78](count78.md), the vertex gauge argument of [ER78 §4](range78.md), [TR78 §3](trace78.md) and [two-slab][two] (1070). Compare [IM75](mask75.md) and [AN76](annulus76.md) for sparse **omissions**. Independent verification open.

## 1. Sparse observations with a clean remote exterior

In the fixed-coupling state of SC78, reveal the outgoing spatial triples of plane $X=X_0$ on a fixed set $D$, generating $\mathcal O$. Connect two selected sites if their three-edge stars meet. Let $B$ be the selected sites belonging to components with at least three sites, including infinite components. Put $Q_R=[-R,R]^3$. For sufficiently small $c_\beta>0$,
$$
 \boxed{\quad
 \liminf_{R\to\infty}\frac{|B\cap Q_R|}{(\log R)^{1/9}}<c_\beta
 \quad\Longrightarrow\quad
 \bigcap_n(\mathcal O\vee X|_{Q_n^c})=\mathcal O\vee\mathcal I .
 \quad}                                                          \tag{1}
$$
The relative time tail of (1070) is then the same field. All fields are completed. For an ergodic state the exterior adds nothing in the limit. The condition permits a positive density of selected sites if arranged as separated single stars or pairs away from $B$.

Fix a finite target sublist of $X$, enclosed by the triples at a fixed set $F$. Take large $R$ on the indicated subsequence. There is an $L$ between $\sqrt R$ and $R/5$ for which $Q_{4L}\setminus Q_L$ contains no site of $B$. Indeed there are order $\log R$ disjoint such annuli and fewer than this number of exceptional sites.

Keep the selected sites of $B$ inside $Q_L$ and all selected components of size at most two meeting any vertex of the target stars. Write $T$ for their readings. These sites and $F$ together give a set $S\subset Q_L$ of size at most $c_\beta(\log R)^{1/9}+O_F(1)$. Let $H$ be the remaining selected readings in $Q_{2L}$ and $U$ all selected readings beyond $Q_{2L}$. Then $H$ consists only of forest edges disjoint in vertices from $F,T$ and from the vertices read by the clean exterior $V=X|_{Q_{3L}^c}$. If a two-site component crosses the radius $2L$, include **both** sites in $H$ and remove its other one from $U$. This keeps $H$ disjoint from $U$ too. Independent vertex gauge averaging on these finite trees makes $H$ independent of $(X|_F,T,U,V)$ in each ergodic component.

Writing $\mathcal C$ for the intersection in (1), we get
$$
 \begin{split}
 I(X|_F;\mathcal C\mid\mathcal O,\mathcal I)
   &\le I(X|_F;V\mid T,U,\mathcal I)\\
   &\le I(X|_F,T;U,V\mid\mathcal I)
    \le I(A_S;Y_{\lfloor L/2\rfloor}(S)\mid\mathcal I).
 \end{split}
$$
The full exterior on the last line includes the two far lists. This bound tends to zero by SC78 (1) and $\log L\ge(\log R)/2$, choosing $c_\beta$ small. Exhaust the plane by finite targets. The invariant field is represented on $X$ and hence on each spatial exterior by translated approximation as in TR78 §3. This proves (1). By stationarity it is represented on each other plane as well, so (1070) gives the time assertion.

For independent reveals of probabilities $p_x$ a sufficient condition almost surely is
$$
              \liminf_{R\to\infty}
           \frac{\sum_{x\in Q_R}p_x^3}{(\log R)^{1/9}}<c'_\beta .   \tag{2}
$$
Indeed every site counted in $B$ belongs to a connected selected triple within two graph steps. Count the candidate connected triples in $Q_R$ for the bound on $B\cap Q_{R-2}$. The mean of their count is at most $C\sum_{Q_R}p_x^3$ by the arithmetic-geometric mean inequality and bounded degree. The variance is at most a constant times this mean since only overlapping triples can covary and each has boundedly many overlaps. Choose a subsequence satisfying the strict bound with $\sum_n(\log R_n)^{-1/9}<\infty$. Chebyshev and summation give (1) with room to count three sites per triple. For example $p_x=1/[(2+|x|)\log^a(2+|x|)]$ capped at one with $a>8/27$ works by summing on three-dimensional shells. These probabilities need not be summable or square summable.

## 2. Choosing the next site using previously returned values

For the bound (2) of SC78 one may select the sites on the size-limited side **adaptively** from earlier readings of that side, the whole independent mask and independent coins. Fix the mask and coins. No response from the other plane can be used to choose these sites. The other plane may be given in full to the final predictor, retaining the stipulated mask on the starting side. Use one ergodic state.

Here is why an arbitrary measurable selection rule causes no factor for the number of possible lists. For $k$ distinct queried bases on one plane let $V$ be the entire other clean plane at distance $|j|$, $M=\log(|j|/2)$. For a fixed ordered list $S$ write $f_S(a\mid V)$ and $f_S(a)$ for Haar densities of the answers. By Pinsker and SC78 (1),
$$
        E\int|f_S(a\mid V)-f_S(a)|\,da
            \le C_\beta \exp(C_\beta k^3-M/(1024 k^6)).
$$
We need the expectation at **each answer tuple**. Suppose $1\le k\le c_\beta M^{1/9}$. Project in Haar measure to the polynomials of degree at most $4\lceil M\rceil$. The kernel is bounded everywhere by its dimension, at most $\exp(C k\log(2+M))$ by QJ78 §4. Each density is uniformly approximated in sup norm to $e^{-2M}$ by this subspace for large $M$, by Taylor expansion of the conditional Gibbs densities on $3k$ links. One may use continuous versions by integrating the finite Gibbs kernels. Thus projection of the difference costs the dimension times its mean integrated absolute value, and the remainder costs at most $2(1+\dim)e^{-2M}$. It follows that
$$
       \sup_S\sup_a E|f_S(a\mid V)-f_S(a)|=o(1)
$$
for $c_\beta$ sufficiently small, since the negative exponent dominates $k\log(2+M)$ uniformly and absorbs $C_\beta k^3$.

For a deterministic rule read exactly $k$ distinct sites, padding with fresh sites if necessary and using stored values for repeats. The answer space is the same product of $k$ copies of triple Haar space for every possible list. Partition it into the countably many sets on which the answers prescribe a particular ordered list $S$. On each set the answer density is exactly the fixed-list density there, also given $V$. This follows by intersecting the fixed-list event with the decision sets at each preceding answer. The last displayed estimate integrates over this **one** answer space to give vanishing TV between the joint law of answers and $V$ and their product. The locations are functions of the answers. If fewer than $k$ eligible sites are available, pad with additional clean sites only for the bound and project them away. The same applies if a fixed finite list must be included as well, querying it first, simulating the original decisions and decreasing the admissible constant.

For a small starting transcript include the support of a bounded cylinder target. Replacing the opposite plane by an independent draw changes the risk of any bounded predictor by $o(1)$ uniformly, by this TV bound. One can clip the predictions to the range of the target, or project onto its bounding disk. Under independence even optimal error is at least the error with all starting observations, since the actual decisions use only eligible readings. For a small remote transcript keep the entire clean starting plane as $V$ in the bound, then supply its masked observation and evaluate the target under the resulting joint law. The same risk comparison applies. Average over the mask and coins and approximate square integrable targets by bounded cylinders as in SC78. This proves the claimed extension.

An unrestricted exchange of observations during the site selection would put the remote plane inside the decision sets in the density argument. Also (2) above still excludes a homogeneous positive reveal probability. Neither extension gives a zero pressure residual.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
