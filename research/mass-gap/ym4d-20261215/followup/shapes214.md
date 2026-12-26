# SH214. Typical disclosure of complete rows defeats the label test

26 December 2026 UTC. Working proof for [RC214 §5](copies214.md). At **every fixed positive coupling**, an adjacent pair of Wilson rows is distinguishable from independent rows with exponentially small error in the spatial volume, even after all time links are hidden. This gives an obstruction for the actual Wilson law, not just the product controls. It does not assert that a slowly propagating physical state exists.

## 1. Two rows with no copy labels

Use RC214's isotropic four-dimensional Wilson SU(2) stationary cylinder, side $s\ge4$, probability Haar, action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$ and the true Perron normalization. Let $J$ be the joint probability of consecutive spatial rows $X,Y$, and $\pi$ their common marginal. For absolute $c>0$,
$$
  \boxed{\qquad
    \int\sqrt{dJ\,d(\pi\otimes\pi)}
      \ \le\ \exp[-c s^3 e^{-80\beta}\min(1,\beta^8)] .
  \qquad}                                                        \tag{1}
$$
The same estimate holds on row orbits since both measures are invariant under independent vertex transformations at the two ends. Compare [SC129i](seam129i.md), where a **spatial reconnection** changes the gauge action on the slots. Here the two hypotheses have exactly the same gauge action and single-row law.

### A common augmentation under both hypotheses

Write the unnormalized step as $T(x,y)=M(x)A(x,y)M(y)$ with $M$ the spatial half weight and $A$ the temporal crossing integrated over time links. If $\lambda,\psi$ are the Perron data, $\int\psi^2=1$, then with $w=M\psi$,
$$
 dJ=\lambda^{-1}w(x)A(x,y)w(y)\,dx\,dy,\qquad
 \pi(dx)=\psi^2(x)\,dx,\qquad
 w(x)=\lambda^{-1}M(x)^2\int A(x,z)w(z)\,dz .
$$
Use a set of $k\ge c_0 s^3$ elementary spatial plaquettes such that their four-edge patches have disjoint vertices and no spatial face meets two patches. Greedy packing works since the exclusion neighborhood has bounded size. Expand the last formula, keeping the auxiliary row $z$ and time links of $A(x,z)$. With these and the spatial patch complement fixed, the integrand separates over the patches. Each patch-dependent factor $\phi_i$ lies between $\alpha=e^{-40\beta}$ and one, because its four links touch at most 16 spatial faces and four temporal faces. Split it into the constant term $\alpha$ and the residual $\phi_i-\alpha$.

For a given observed row sample this expansion of $w$ conditionally on that row. Keep the auxiliary variables and the flags indicating the constant terms. Apply this **same** auxiliary kernel separately at $x$ and $y$ under both hypotheses, so the full augmented affinity is unchanged. Given the rows and the auxiliary fields the flags are independent, with success probabilities $\alpha/\phi_i\ge\alpha$. Let $K_0$ count patches flagged at both ends. Given all flags, keep also the spatial row values **outside** these common patches on each side. Under the product hypothesis, conditional on all this side information the two remaining collections are still independent of one another. Indeed after fixing both flag arrays, the index set is determined and the conditions on the two collections separate. There need be no independence within a collection.

### A conditionally universal plaquette channel

Under $J$, the two factors $w$ were precisely the ones expanded, leaving the crossing $A(x,y)$ intact. Given the side information, condition temporarily on the temporal transports of that remaining crossing. Each free pair of edge variables has the joint kernel
$$
       \mathrm{const}\ \exp\{\beta\,\operatorname{Re}(x_e(g_v y_e g_w^{-1})^*)\}
$$
against two Haar probabilities for $e:v\to w$, in quaternion notation. The pairs are independent and their normalizations do not depend on $g$. The transports at the vertices act as a gauge transformation on $Y$. Hence on taking just the two plaquette half traces at each free patch, the conditional law is exactly a product of $K_0$ copies of a fixed two-variable law $p_\beta$, still after integrating $g$ with its actual posterior. No disclosure of these last transports to the product hypothesis is made.

Each one-variable marginal of $p_\beta$ is the Haar half-trace distribution, centered with second moment $1/4$. Write $a_\beta=E_\beta\operatorname{Re}U$ for the Haar density proportional to $e^{\beta\operatorname{Re}U}$. The mixed moment of the two half traces is $a_\beta^4/4$. Indeed each transported output link has conditional mean $a_\beta$ times the input link, also after adjointing, and all four noises are conditionally independent. The derivative of $a_\beta$ is the strictly positive variance and $a_0=0$, giving $a_\beta\ge c_1\min(1,\beta)$.

If a product probability lies within total variation $v$ of $p_\beta$, its two means have modulus at most $2v$, so $a_\beta^4/4\le2v+4v^2\le6v$. By Cauchy, $v^2\le2(1-\text{affinity})$. Thus the kernel given by the square root of the joint density against its two Haar-trace marginals has operator norm at most $\kappa=1-c_2\min(1,\beta^8)$. Indeed the norm is the supremum of pairings with nonnegative unit vectors by positivity of the kernel, equivalently the supremum of affinities against product densities. Its $K_0$-fold tensor product has norm at most $\kappa^{K_0}$. This also bounds the conditional affinity with the possibly dependent-within-side collections above, since forgetting everything except the traces can only increase affinity. At fixed parameters all relevant conditional measures have densities on the free patches.

Finally disintegrate over the side information and use Cauchy. The square of the original affinity is at most $E_J\kappa^{2K_0}$, at most $(1-\alpha^2(1-\kappa^2))^k$ by the conditional flag probabilities **before** the complement is exposed. This proves (1). In particular writing $J_1=dJ/d(\pi\otimes\pi)$, Hölder gives $1\le(E\sqrt{J_1})^{2/3}(E J_1^2)^{1/3}$ under $\pi\otimes\pi$. Thus $\operatorname{Tr}P^2$ is at least the inverse square of this affinity. This last lower is microscopic and is not the physical upper.

## 2. Nearly preserved permutations after the extra disclosure

Use $N$ independent histories and reveal **complete** unordered sets of spatial rows at each of $t+1$ consecutive interior times. The ordinary lists in RC214 instead forget how different spatial links at the same time fit together. Test each candidate adjacent pair by comparing the true likelihood ratio $dJ/d(\pi\otimes\pi)$ to one. The sum of the two testing errors is at most the affinity by the pointwise minimum bound. The matched pairs have law $J$ and the unmatched ones have law $\pi\otimes\pi$. Testing every pair and resolving any inconsistencies arbitrarily, the probability of any wrong relative permutation is at most
$$
       \epsilon=t N^2 \exp[-c s^3 e^{-80\beta}\min(1,\beta^8)] .      \tag{2}
$$
This is a decision bound, not an efficient numerical evaluation of the likelihood. It needs no time links. The assertion holds for a fixed ordering by any measurable rule, since correctness of all pair tests is invariant under the ordering. It applies in particular when $\log(tN)=o(s^3)$ at each fixed $\beta>0$.

One can now condition on both the complete shapes and all the original displays. The posterior probability of any matching error still has expectation at most $\epsilon$. Hence except on probability $\sqrt\epsilon$ the conditional expected permutation matrix across the entire path lies within $2\sqrt\epsilon$ in norm of a permutation. Independence of the relative permutations conditional on the shape path identifies this matrix with the ordered product in RC214 §5. Every singular value on the zero-sum label space is then at least $1-2\sqrt\epsilon$. This is a failure even on typical paths of the proposed estimate obtained by bounding the norm **before** integrating these shapes. It places no positive lower on the norm after mixing over the intermediate shapes. With the one-replacement reference of RC214 the same conclusion in probability holds when its $\sigma=o(1)$ by (3) there, if the conditional shapes are then sampled from the actual Wilson posterior.

## 3. A different dependence on the coupling

### A direct decoder using the temporal lists

Use $t$ consecutive steps between the observed interior spatial rows under the actual $N$ independent stationary Wilson laws. Give the decoder the complete unordered row shapes at every one of the $t+1$ times, together with the original displays. For all sufficiently large $\beta$ the entire sequence of relative permutations can be recovered with error probability at most
$$
 \epsilon=C tN e^{-c\beta s^3}+C t N^2 e^{-c s^3/N^2}.
$$
In particular at fixed large coupling, $t=O(\log s)$ and $N=O((s^3\log s)^{1/4})$ this error vanishes. This prices the extra disclosure, not the original posterior norm.

Fix one step. Denote its true spatial rows by $X_i,Y_i$ and the temporal links by $U_{i,v}$. Write $A_v=N^{-1}\sum_i U_{i,v}$ in the quaternion representation. This is observable from the list. For the $d=3s^3$ positive spatial edges $e:v\to w$ the decoder scores a candidate pair by
$$
 S_{ij}=\sum_e \tfrac12\operatorname{Tr}
              (X_{i,e} A_w Y_{j,e}^* A_v^*) .
$$
Use the highest scoring partner for each row, with an arbitrary permutation fallback if the rule is ambiguous or fails to give a bijection. Although the scores here are indexed by true labels for the probability estimate, the strict best-match event is independent of how each unordered row shape is sorted.

First, with $F_{i,e}$ the true half trace of this temporal plaquette, [TM138 (1)](tails138.md) at $u=1/4$ gives
$$
 \Pr\{\sum_e F_{i,e}<d/2\}\le 2^d e^{-\beta d/8}
       \le e^{-c\beta d}.
$$
Use the ordinary periodic estimate and send the temporal period to infinity at fixed spatial size. No conditional version given displays is used.

Now hold the histories fixed and apply independent random center signs at every vertex of each copy. This preserves their joint law. Expand the two list means. At the initial and terminal times, independence at the two endpoints forces both temporal choices to equal the initial label $i$ and the final label $j$ for a summand to survive. The conditional mean over signs is therefore $\mathbf 1_{i=j} N^{-2}\sum_e F_{i,e}$. Each real edge term $Z$ has modulus bounded by $|A_v||A_w|\le1$ in the rotated variables. Its conditional second moment is at most $N^{-2}$, since the means at distinct vertices are independent and $E|A_v|^2=1/N$.

Partition the edges into a bounded number $k$ of vertex-disjoint matchings. For fixed $i,j$ the summands in one matching are independent under the sign randomization. For $|\lambda|\le 1/2$, the Taylor bound for $e^x$ on $[-1,1]$ gives
$$
 E e^{\lambda(Z-E Z)}\le e^{C\lambda^2/N^2}.
$$
An absolute deviation $d/(8N^2)$ in a score needs one matching to deviate by $d/(8kN^2)$. Multiply the moment bounds on that matching and use Markov with either sign of a sufficiently small fixed $\lambda$. The error probability is at most $C e^{-cd/N^2}$ per score. Averaging over the original histories and taking the union over pairs, steps and true plaquette failures gives the stated $\epsilon$. No independence between steps or scores is needed.

Conditional on the complete shape path and the displays, the posterior probability of an error anywhere has mean at most $\epsilon$. Except on probability $\sqrt\epsilon$, the decoded sequence therefore has posterior probability at least $1-\sqrt\epsilon$. The ordered product of the conditional mean permutation matrices is the conditional mean of the composed permutation by independence of increments. It lies within $2\sqrt\epsilon$ in operator norm of the decoded permutation matrix. For $\sqrt\epsilon<1/2$ all singular values on the zero-sum subspace are at least $1-2\sqrt\epsilon$. This lower bound need not survive averaging over the intervening shapes.


**Decision.** Stop trying to contract the relative permutation for already disclosed complete row shapes. Integrate a spatial matching across a time interval first, with the true transitions of the intervening shapes retained. At fixed coupling the failure holds even for subexponentially many replicas in the spatial volume. The second calculation gives a stronger estimate at polynomial widths in the weak-coupling regime. Neither argument bounds the genuine centered return from above. [Finite controls](shapes214.py) test flag splitting, the two-row overlap and the center-label score. No independent or formal standing.
