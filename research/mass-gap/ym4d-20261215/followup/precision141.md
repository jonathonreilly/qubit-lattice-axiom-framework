# Arbitrary fixed precision for the local adjoint integral

21 December 2026. Working argument extending [the local signed heat §§1–4](local141.md). The additional local factors sum the ambiguous small closed components. This allows polynomially large insertions and avoids a fixed precision ceiling from the six-face components. Independent verification remains open.

## 1. A uniform comparison

Use the same pure isotropic four-dimensional Wilson SU(2) law, probability Haar and face costs $h_p(c)=1-(-1)^{c_p}r_p$ in units of $\beta$ on choosing lifts of the projective links $A$. Write $H_E(c)=\sum_{p\in E}h_p(c)$ and omit the subscript for all faces. As in the earlier §3, with six independent twists before weighting, the raw positive sum is
$$
 N=2^{-3v}\int \sum_{dc=0} e^{-\beta H(c)}\,dA
   =\tfrac18\sum_z W_z .
$$
Here the torus has $v$ sites and $[c]=z$ denotes the six binary periods. Two faces are neighbors when they share an elementary three-cube, with degree at most 20.

Fix an integer $J\ge8$. For sides at least $4J+4$ there is a nonnegative bounded-range product $L_J(A)$ and a locally computed closed word $c_0(A)$ on its support, independent of the observable, such that for **every** measurable $|f(A,z)|\le1$ and sufficiently large $\beta$,
$$
 \left| 2^{-3v}\int L_J(A) f(A,[c_0])\,dA
      -2^{-3v}\int\sum_{dc=0}e^{-\beta H(c)} f(A,[c])\,dA\right|
      \le C_J v e^{-\beta J/20} N .                                  \tag{1}
$$
The bound as written applies when $v e^{-\beta J/20}\le1$. The convention on null ties is rejection. The product can depend on a chosen order of faces. No extra continuous or binary integrations remain outside the projective link integral. The cost per site depends strongly on $J$.

Apply (1) with $f=1$, the Pfaffian sign, the indicator of the zero class, or the indicator of zero spatial periods in a given orientation. This recovers respectively $N$, $D$, the ordinary raw partition divided by eight, or the oriented raw projected partition. Relative errors obey the same order since $N\le8W_0$ by twist deletion, $D\ge N/8$, and each indicated unsigned target is at least $W_0/8$. The Pfaffian sign is itself a local product by the earlier §2. A period indicator can be expanded in finitely many sign characters on coordinate two-tori. A very small individual twist need not have a small relative error.

On [NG140](gate140c.md)'s lower for $\beta/\log m$ at the first finite calibration, for $v=O(m^a)$ and any fixed $K>0$, taking $J>12(a+K)$ gives $o(m^{-K})$ relative errors. Indeed $4/(20\cdot 2.226)>1/12$. Thus (1) also controls normalized integrals with any prescribed polynomial growth of the supremum of the insertion, increasing $J$ first. It does not replace arbitrary SU(2) insertions which distinguish exact lift bits.

## 2. Finding a reference and checking it locally

Call a true word $c$ good if
$$
              H_E(c)\le |E|/10
       \quad\text{on every connected } E,\quad |E|\ge J .
$$
Under the joint positive law the bad event has probability at most
$$
     64\cdot 6v\sum_{k\ge J} (1600 e^{-\beta/20})^k .                 \tag{2}
$$
Indeed a connected set containing a given face is encoded by a depth-first walk of length $2(k-1)$ on a tree, hence at most $400^k$ choices. Apply the earlier §3 at $u=1/2$. No independence of Wilson plaquettes is used.

Compute the central bit of a minimizer of $H$ on each radius-$2J$ ball with even parity required on all complete three-cubes in the ball. Use the induced face adjacency even for pairs on a partially tested three-cube. Assemble these bits as $c_0$. When a good true word exists the result agrees with a global minimizing closed word almost surely. To see this take one local and one global minimum. Each connected component of either difference from the true word may be toggled in the corresponding problem, because all differing faces of a tested three-cube are adjacent. Its true cost is therefore at least its size. Any connected component of the union of the two differences has true cost at least half its size, by counting each face at most twice. Thus every such component has size less than $J$. A disagreement between the two minima through the center is then interior to the ball. Exchanging that disagreement component preserves both sets of equations and the sum of the two costs. This contradicts uniqueness of the minima off the null tie set.

For connected $E$ of size at least $J$, enlarge it to $E'$ by including every component of the global difference from $c$ meeting $E$. Then $|E'|-|E|\le H_{E'}(c)\le |E'|/10$ and $H_{E'}(c_0)\le H_{E'}(c)$ by minimality. In particular $H_E(c_0)\le |E|/9$.

Accept projective records when the assembled word is closed and passes both local checks below.

* Flipping any connected closed set of fewer than $J$ faces cannot decrease its cost.
* $H_E(c_0)\le 3|E|/20$ for every connected $E$ with $J\le |E|\le21J$.

Thus every good pair is accepted up to null sets. On any accepted record, every connected $E$ of size at least $J$ satisfies $H_E(c_0)\le 3|E|/10$. Indeed in a rooted spanning tree take the deepest subtree of size at least $J$, whose children each have size below $J$. Cut it off and repeat. Each detached piece has size at most $1+20(J-1)$. If a remainder of size below $J$ remains at the root, attach it to an adjacent detached piece, still of size at most $21J$. This even yields the stronger $3/20$ bound. All local checks have range bounded in terms of $J$.

## 3. A product of finite sums with no mixing hypothesis

Work on an accepted record. Write $w=c+c_0$ over bits. The positive sum relative to the reference has weights
$$
       \rho(w)=\exp[-2\beta\sum_{p\in w}(1-h_p(c_0))],\qquad dw=0.
$$
Use any ordinary total ordering of the faces. At face $i$ define $p_i$ to be the probability of $w_i=0$ with all earlier faces frozen to zero. Define $\hat p_i$ by additionally freezing the exterior of its radius-$2J$ ball to zero, still testing every closure equation meeting the unfrozen faces. Put
$$
 L_J=1_{\rm accepted}\, e^{-\beta H(c_0)}\prod_i \hat p_i^{-1}.        \tag{3}
$$
Each quotient uses at most two enumerations of the $2^{|B_{2J}|}$ assignments in its ball. Fewer than $400^{21J+1}$ candidate sets per site up to fixed factors suffice in the local checks. These are fixed costs at fixed $J$, not practical complexity estimates. With $p_i$ instead, (3) is the exact positive sum on acceptance by the chain rule for the zero word.

We give the uniform error argument. Under either restriction, deleting the connected support component through $i$ is allowed, and for each fixed component the deletion is injective. The ratio of weights is at most one for size below $J$ and at most $e^{-1.4\beta k}$ for size $k\ge J$. The sum over components therefore bounds the odds of presence by a constant depending only on $J$, yielding a positive uniform lower on $p_i,\hat p_i$.

Take **independent** words from the two restrictions. If the union of their supports through $i$ stays inside the ball, exchange that entire connected component. This is a weight-preserving involution, including for words overlapping on some faces. Its contribution to the difference of the two probabilities cancels. A union component reaching outside has size $k\ge J$. Delete it in both words, fixing the two occupancy patterns there for injectivity. Each face carries one or two occupancies. The exponent before multiplying by $-2\beta$ is at least
$$
                  k-2H_E(c_0)\ge .4 k .
$$
There are at most $3^k$ patterns. Consequently
$$
              |p_i-\hat p_i|\le\sum_{k\ge J}(1200 e^{-.8\beta})^k .
$$
The same deletion in just the unrestricted word bounds the probability of a nonzero period by $6v\sum_{k\ge J}(400 e^{-1.4\beta})^k$. A nonzero class needs a component with a nonzero period, hence a face in every parallel coordinate two-torus, by [H18 §2](heat18.md).

The log error of (3) on acceptance is $O_J(v e^{-.8\beta J})$ after summing over the faces. Exponentiating, using the period estimate and then adding the rejected mass (2) proves (1). All conditionings on earlier faces are included in the deletion argument, with no assumed decay under arbitrary exterior values. Changing lifts amounts to the same coboundary translation of the true and reference words, preserving their difference.

## 4. Decision

Use (1) for the two short orientations and the doubled partition of [the defect](orientation141.md). It controls the relative error of $1+r$ to any fixed polynomial order. For the signed heat use the same local phase and ratio threshold as [before](local141.md), taking even $M$ when invoking the stated purity criterion. By [MC141](motion141c.md) and the earlier §5 the uniform log-deficit approximation now reaches $T_0\le M/m\le b\log m$ for **any fixed** $b$, choosing $J$ after $b$ so the decay power exceeds $bG$. This still does not exchange the rate limits. The bound controls lift ambiguity even when a single guessed word is unreliable at the desired precision. The dominant question is now a comparison of adjoint normalizers including all the local corrections, on a fixed physical interval. The proof gives no small upper on $r$. Keep the hidden-level and massless controls of the orientation test. [Finite checks](precision141.py) include overlapping components, conditioned exterior zeros, a long component, a nonconstant energy and the choice of $J$.
