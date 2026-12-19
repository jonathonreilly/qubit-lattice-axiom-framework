# VB74. All eight neighbors have nearly maximal influence on a retained block

19 December 2026 UTC. Input 7395ecc5. OpenAI Codex, owner-specified lane ID GPT-6.3-Astra/max gap-20261215-mini63. Working result, independent review open. Compare [IR72 (1)](response72.md) for a differential of single links under a different integration. This test keeps **all observed labels of a spacetime block together**. It applies both to the exact integration and to the local weights of [WT74](weight74.md).

## 1. Which matrix fails

In WT74 take at least four intervals in every direction, with any assignment of lengths in $[k,2k]$. Give each block $D$ one variable $Y_D$ consisting of its whole recorded list. For the true marginal law let $\nu_D(z)$ be the conditional distribution of $Y_D$ at the remaining labels $z$. Use total variation in $[0,1]$. Define
$$
       c_{DF}=\sup_{z,z'\text{ differing only at } F}
                         \|\nu_D(z)-\nu_D(z')\|_{\rm TV},
          \quad D\ne F,\qquad c_{DD}=0 .
$$
The analogous matrix for the finite-range weight is $\widetilde c$. For each of the eight coordinate neighbors $F$ of $D$ at sufficiently large $\beta$,
$$
 \begin{aligned}
       c_{DF}&\ge1-C\log(2\beta)/\beta,\\
       \widetilde c_{DF}&\ge1-C\log(2\beta)/\beta
                                -C k^3\eta(R+3)^4 q^{R+1},          \tag{1}
 \end{aligned}
$$
with $q,\eta$ as in WT74. In particular $\liminf\rho(c)\ge8$ as $\beta\to\infty$ on arbitrary such tori. The same holds for $\widetilde c$ if also $R\to\infty$ or $k\to\infty$. Here $\rho$ is spectral radius. Indeed apply the minimum row sum bound to the vector of ones and iterate. Thus even arbitrary positive scalar weights on these block coordinates cannot give the strict absolute contraction. The lower bounds hold also for the mean variation under explicit changes between two ordinary Wilson samples coupled as below. They do not require that taking an antipode permute cells.

## 2. Moving a neighboring face

For any one plaquette $p$ of the true law,
$$
                  E(1-\operatorname{Re} U_p)\le C\log(2\beta)/\beta.
                                                                    \tag{2}
$$
For completeness, write $H=\sum_p(1-\operatorname{Re}U_p)$ and $V$ for the number of sites. Restricting every link to a cap of radius $1/\sqrt\beta$ at identity gives Haar mass at least $(c\beta^{-3/2})^{4V}$ and costs at most $C V$ in $\beta H$, by the product distance inequality and $|1-U|^2=2(1-\operatorname{Re}U)$. Nonnegative divergence of the Gibbs measure from Haar gives $\beta E H\le-\log\int e^{-\beta H}$. Positivity of the summands and translation invariance in each orientation prove (2). No symmetry exchanging different lengths is needed.

Take a crossing plaquette in directions $i,j$ with $i$ the normal to the shared face. Choose its base $x$ in the last $i$ layer on the lower side and strictly inside the other coordinate intervals, at least two steps from their ends. Then $v=x+e_i$ belongs to the first layer on the upper side. Three links of the plaquette have bases in the lower block, one in the upper block, and all four are read. Flip the gauge at the **one vertex $v$** by the central element $-1$. The only incident link based outside the upper block is the incoming link from $x$ in the lower block. Thus in the exterior of either tested block, only the other block's labels can change. The changed field is again distributed under the original Wilson law, by Haar invariance and cancellation around all plaquettes.

Use fixed cell representatives. At a given exterior $z$, let $A_z$ be the set of inside labels for which the ordered product around this face using representatives, with the proper inversions, has chord distance at most $1/2$ from identity. At the sampled outside labels $Z$ the expectation of $\nu_D(Z)(A_Z)$ is at least $1-C\log(2\beta)/\beta$ by (2), since the representative product differs from the true one by at most $4a$. The same is true for the outside labels $Z'$ of the flipped field.

In the exterior portion of the face exactly **one** link changes sign, whichever block is being tested. The upper block has only the outgoing $j$ link on the face, and among the other three links just the incoming $i$ link touches $v$. Consequently for fixed inside labels the two representative products are negatives of one another up to $6a$ in chord distance. Unchanged exterior links have unchanged reports, and the new representative of a negated link differs from the negated old representative by at most $2a$. Hence $A_Z$ and $A_{Z'}$ are disjoint. It follows that
$$
 E\|\nu_D(Z)-\nu_D(Z')\|_{\rm TV}
 \ge E[\nu_D(Z)(A_Z)+\nu_D(Z')(A_{Z'})-1]
 \ge 1-C\log(2\beta)/\beta .
$$
This proves the first line of (1) in both directions. The two configurations need not be independent. One sees the loss on ordinary fields even though the definition permits a supremum over very unlikely ones.

## 3. Why an extensive log error is unnecessary

For the second line of (1) we need a uniform bound on the conditional discrepancy when only $Y_D$ varies. The global estimate of WT74 (1) cannot by itself pay for this. Anchor each crossing face at a block it meets. For each face consider the difference of its true integral of the remainder in WT74 (3) and its radius-$R$ approximation. As a function of the labels it is bounded by $8\eta q^{R+1}$ in absolute value by WT74 (5).

Let $h$ be block sup distance from its anchor to $D$. At $h\ge R+3$ both its radius-$R$ and radius-$(h-3)$ approximations are unchanged when $Y_D$ varies, since their label supports reach at most radius $h-1$. For this comparison the larger approximation is on the actual torus, with no unfolding into a common period required. The coupling proof of WT74 (5) works unchanged with wrapped neighborhoods, or with zero error for the entire torus. Thus the oscillation of the difference under this label change is at most $16\eta q^{h-2}$. Closer anchors cost at most $16\eta q^{R+1}$ each.

There are at most $1536 k^3$ anchors counted with multiplicity per block and at most $(2h+1)^4$ blocks within distance $h$. Sum the two bounds, using the ball count once for the near anchors and separately on each distant shell, with $q\le1/2$. The common terms of WT74 (3) cancel, giving
$$
    \operatorname{osc}_{Y_D}
      (\log W-\log\widetilde W_R)
                   \le C k^3\eta (R+3)^4 q^{R+1}.                  \tag{3}
$$
A log weight difference of oscillation $b$ gives a normalized conditional density ratio between $e^{-b}$ and $e^b$ and variation at most $\min(1,e^b-1)\le2b$. Apply this at both exteriors in §2 and use the triangle inequality. This gives (1) without gauge symmetry of the approximate weight and without changing the sampling law for the lower comparison.

The change is deliberately in gauge coordinates. The obstruction applies to an absolute influence test on the retained label blocks, even with all other links integrated out. It does not prove slow decay of invariant correlations or preclude a comparison after quotienting the endpoint gauge actions. Both tests use the same favorable mixing of the continuous variables **given** the labels as WT74. That favorable bound alone does not control mixing of the labels themselves.
