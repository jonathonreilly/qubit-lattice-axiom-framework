# BR208. A relative estimate on every pinned neutral Wilson bridge

26 December 2026 UTC. Working argument, OpenAI Codex. [HP208](pressure208.md) replaces the hard sign integral at the level of pressure. This companion estimates the **kernel** and compares all ordered spectral values. A restriction is integrated in the bridge. It is never assumed to be detectable from a projective record.

## 1. Claim

Use the ordinary pure four-dimensional isotropic Wilson SU(2) theory, probability Haar, cost $\beta h_f=\beta(1-\operatorname{Tr}U_f/2)$ and the transfer $T$ with both spatial half weights and temporal links integrated. On the periodic spatial cube of side $s$ put $R=T/\|T\|$. Write $\Pi$ for the average of closed spatial link signs. On the vertex gauge invariant range this is the eight flat periods' average since gradients act trivially. It commutes with $T$ and fixes the positive Perron vector. $R$ is positive semidefinite by the positive crossing convolution and commuting gauge projection. Use the arbitrary-pin bound [PX114i (1)](pins114i.md) at **fixed box sizes** as input.

Take $\beta,k$ sufficiently large, $k$ an integer, $s\ge 64k$, $d=72k$, and
$$
             \epsilon=C s^3 k \exp(-c\beta k)\le 1/4
$$
with suitable absolute constants. Put $K=\Pi T^d$ in spatial probability Haar. We construct a compact symmetric nonnegative kernel $B$ on rows and a self-adjoint trace-class operator $H$ **on a band of projective links** with the same nonzero eigenvalues as $B$ including multiplicities, such that for all boundary rows
$$
                      e^{-\epsilon} K(x,y)\le B(x,y)
                                      \le e^\epsilon K(x,y).         \tag{1}
$$
The construction uses finite pinned Wilson integrals. It does not use the Perron eigenvalue or any low-energy spectrum. There is no claim that $H$ or $B$ is positive semidefinite. Let $\mu=\|B\|$. Then for positive integers $j$,
$$
 \begin{split}
 \left|\log\operatorname{Tr}(\Pi R^{2jd})
          -\log\operatorname{Tr}(H/\mu)^{2j}\right| &\le 4j\epsilon,\\
 \sup_i |\lambda_i(\Pi R^{2jd})-\lambda_i((H/\mu)^{2j})|
          &\le e^{4j\epsilon}-1 .                                  \tag{2}
 \end{split}
$$
Eigenvalues here are in decreasing order with zero padding. The first comparison is at the **actual** Perron root. A small absolute error in each eigenvalue alone would not prove the trace estimate.

## 2. Cost of the restriction at fixed endpoints

Represent $K(x,y)$ by a bridge of length $d$, starting at $x$ multiplied by a uniform closed sign and ending at $y$. The average over the full group of closed signs is taken **before** weighting the bridge. Write $[u,v]$ for the closed time band with all spatial coordinates. Observe $A$, the projective links in $[16k,56k]$. The working band is $D=[24k,48k]$. For faces of $D$ compute the reference bits $a$ by the radius-$4k$ minimizers of HP208 §2 using $A$. All requisite data are present. Reject nonunique minima and zero half traces in the observed band. These are null even at fixed endpoint rows. Define success by the following tests.

* On $D$, $d_2 a=\sigma$, the true cube condition, and every connected set of $k$ faces in $D$ costs less than $k/16$ in $a$.
* Every component of the difference between the actual physical plaquette bits and $a$ on $D$ has fewer than $k$ faces.

Faces are adjacent in a common three-cube in the region in use. The first test uses only $A$. The second uses lifts. Allow components to touch the two walls of $D$.

**Uniform price.** For any endpoints, including any fixed initial sign,
$$
   \Pr(\text{failure}\mid \text{endpoints})\le C s^3 k e^{-c\beta k}.    \tag{3}
$$
Here are details since ordinary periodic moments do not condition directly. It suffices that every connected set of **exactly** $k$ faces in $[12k,60k]$ has actual cost below $k/256$. Then any connected set of $l\ge k$ faces there costs less than $l/64$, by the tree walk cover of HP208 §4. The comparison of two minimizers in HP208 §2 applies. In that argument only connected sets inside the two balls or their union and the enlarged $k$-set are tested, all inside this padded band. Hence on $D$ the central decisions are consistent, no $k$-set is marked, and all actual disagreements with $a$ have small components. Restriction at either wall can only split these components.

For one prescribed connected $k$-set use the fixed-box argument of [FD126 (3)](match126.md). Here is its application with the smaller threshold. Choose an integer $l$ sufficiently large and fixed, then $k\gg l$. Divide the lattice into boxes of side between $l$ and $2l$, assigning the faces by initial vertex. A tree walk of length at most $2k$ visits at most $C k/l$ boxes, by cutting the walk into lengths $l$. Each piece meets only a bounded number of boxes, also across periodic cuts. Enclose the assigned faces of each box in a cube of radius $3l$ and enlarge to radius $6l$. A bounded number $J_0$ of colors separates the enlarged cubes of each color by at least two steps, by bounded degree of the proximity graph. The enlarged cubes miss the bridge ends.

At identity tangential pins on an enlarged cube, the moment of $\exp((\beta/12)\sum h_f)$ for any subset of the assigned faces is at most $\exp(C_l\log(2+\beta))$. The tilted integrand is at most one, and requiring all integrated links in a cap of radius $\beta^{-1/2}$ proves the lower for its denominator. PX114i (1) with second event the whole space changes the log upper under arbitrary pins by at most
$$
                    C\beta+C_l\beta^{17/80}(\log\beta)^{3/4}
$$
where $C$ is independent of $l$. At least one color must cost $k/(256 J_0)$ or more in the event of interest. Condition on the exteriors of its separated cubes. The interiors are independent with the prescribed boundary links. Markov's inequality now pays $\beta k/(12\cdot256 J_0)$ in the exponent against the above costs on at most $C k/l$ boxes. First choose $l$ to absorb the absolute linear term, then $\beta$ to absorb all smaller terms. There are at most $C s^3 k\,24^{2k}$ candidate sets. This proves (3) and hence the same bound under the weighted initial sign average.

## 3. Uniform factorization on success

Let $M_A(x,y)$ be the **unnormalized** bridge integral restricted to success, disintegrated over product projective Haar on $A$. In this disintegration sum over the two lifts with equal prior weight on every observed link. The success rule is symmetric in time up to null ties. Thus $M_{\theta A}(y,x)=M_A(x,y)$, where $\theta$ reverses the band and oriented time links. Indeed the initial closed sign can be moved to the other end by multiplying every spatial row by that sign, leaving all projective data and physical face costs unchanged. For each admissible $A$ admitting success, $M_A$ is positive for every pair of endpoint rows since the constraints are internal and other weights strictly positive. Otherwise use zero throughout.

At the same $A$ take two independent success bridges with respective endpoints $(x,y),(u,v)$. In $D$ take the **union** of the supports of their changes from $a$. A component joining the walls has probability at most
$$
                           \delta=C s^3 k e^{-c\beta k}             \tag{4}
$$
uniformly over admissible records and all endpoints. To prove this take a simple path across $D$, and $k$ consecutive faces starting when it first reaches time $36k$ (using initial vertices). The path moves at most one in time per step. Include every whole individual change component in either word meeting this segment. The resulting union $T$ is connected, has $l\ge k$ faces and lies within $2k+1$ of the middle time. Every selected individual component is separately closed since the two words and $a$ satisfy the same cube conditions. It is small and deep inside the band. By the box primitive of [FS208 §1](free208.md) delete it by a central link flip supported strictly inside $D$. Choose fixed primitives and sum them separately in each copy.

These deletions preserve $A$, both boundary rows and success. For given $T$ and its two support labels the map is injective. No other face costs change. The pair's original cost exceeds its new one by at least $2(l-2H_T(a))\ge l$ by the tree walk cover and the first success test. Each face has three possible nonempty labels. Counting the connected set at any root in $D$ and summing $C s^3 k\sum_{l\ge k}(3\cdot24^2 e^{-\beta})^l$ proves (4). It was essential to delete only the individual components meeting the middle segment. A whole crossing need not have a primitive fixing the endpoints.

On the complementary event, swap the two initial portions of the paths. For clarity, on $D$ the two link lifts differ by signs $z$. Their difference of face bits is $d_1z$. Restrict it to the union components meeting the initial wall to obtain $w$. Every cube still sees even parity, and $w$ equals $d_1z$ on the initial wall and zero on the final wall. Choose $b'$ with $d_1 b'=w$ vanishing on final wall links. Indeed $D$ retracts onto the final spatial torus, so its relative cohomology modulo that wall vanishes. On the initial wall $h=b'+z$ is a closed spatial sign. Choose the primitive deterministically from $z$ and the union.

Multiply both paths in $D$ by $b'$. Before $D$ exchange the two paths and multiply both by the constant-in-time spatial flat sign $h$, leaving the exchanged time links as they are. This agrees on the initial wall. After $D$ keep both paths fixed. Thus the new initial rows are $u,x$ with the two original initial signs exchanged and shifted by $h$, which preserves their counting reference. This is the reason for the neutral projection. On each selected union component the entire pair of face values exchanges, including identical pairs. All other face values in $D$ stay fixed. In particular individual components remain small in both copies since distinct union components are nonadjacent. The union, $A$ and $z$ are unchanged, so the operation is involutive. At fixed discrete band data it permutes lifts and swaps Haar variables, with unchanged product weight including the boundary halves. This uses the union exchange of [CF124 §1](match124.md) with a different criterion and the periodic wall correction.

Consequently $(1-\delta)M_A(x,y) M_A(u,v)\le M_A(u,y) M_A(x,v)$ and conversely after exchanging the initial endpoints. Define
$$
 l_A(x)=\int M_A(x,v)\,dv,\quad r_A(y)=\int M_A(u,y)\,du,\quad
 m_A=\int l_A(x)\,dx .
$$
Integrating both inequalities yields
$$
 (1-\delta)M_A(x,y)\le l_A(x)r_A(y)/m_A
                         \le (1-\delta)^{-1}M_A(x,y).               \tag{5}
$$
Use zero for the ratio on impossible records. The estimate has no inverse probability of the original endpoint pair, or of success at a prescribed projective field.

## 4. A projective operator and a limitation

Define $B$ by integrating the middle of (5) over $A$. Equations (3) and (5) give (1) on increasing $C$. Put $L(x,A)=l_A(x)/\sqrt{m_A}$ with the same zero convention. This is a Hilbert–Schmidt kernel since $\int L(x,A)^2 dx\le\sup_x l_A(x)\le1$. Writing $S$ for reflection on the projective band, $B=LSL^*$ by reversal. Set
$$
                H=(L^*L)^{1/2} S (L^*L)^{1/2}.
$$
This is self-adjoint trace class. By polar decomposition it agrees with $B$ up to partial isometry and added zeros. It uses only the projective band as operator variables. The finite integral defining $L$ still sums lifts and integrates a full end. There is no free sampling or rank saving implied by this representation.

Testing against absolute values and the positive Perron vector in (1) gives $e^{-\epsilon}\le\mu/\|T\|^d\le e^\epsilon$. Multiplying the normalized kernel comparisons around the cycle proves the log estimate in (2). The normalized kernels of the two $2j$th powers also compare pointwise within $e^{4j\epsilon}$. Bound their difference in operator norm by testing absolute values against $\Pi R^{2jd}$ of norm one. Min-max and the polar decomposition give the second claim. This is not an inference of quadratic-form ordering from entrywise order. In particular the whole neutral row comparison is on one Hilbert space before transporting the ordered eigenvalues.

The ordinary heat at that period is between the neutral heat and eight times it. The lower follows by positivity and the commuting projection, the upper by retaining the identity term in the eight positive twisted integrals. At $s=mL$ and periods asymptotic to $C_*m\log L$ take $k=\lceil D\log s/\beta\rceil$ for sufficiently large fixed $D$ and then $m$ sufficiently large with $\beta\asymp\log m$. At each fixed $m$ the nearest **lower** multiple of $2d$ loses at most $144k$ steps, a relative loss $O(D/(m\beta C_*))$ as $L\to\infty$. For an upper on heat one can use monotonicity of the true heat at this lower multiple. The term $j\epsilon$ there tends to zero with room for any specified fixed inverse power of $s$ on increasing $D$. If $s$ is polynomial in $m$ and $\beta\ge b\log m$ for fixed $b>0$, a large constant $k$ already suffices at polynomial periods.

This handles an endpoint accuracy issue left by average sign reconstructions. It does not bound the norm below the Perron level away from one in physical units. For example an independent two-state Markov factor with second eigenvalue $\exp(-1/s)$ per step can be retained as an extra visible state at the middle time with exact factorization. The relative comparison survives while this factor has vanishing energy in units $m/s$ as $L\to\infty$. This is a control on the inference, not a counterexample to Wilson. [HP208 (5)](pressure208.md) offers a local ordinary pressure without arbitrary pins. Neither construction replaces the actual decay estimate or the construction of the fields.
