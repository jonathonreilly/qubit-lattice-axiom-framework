# WT74. Sparse wall pressure with one normalization at every period

19 December 2026 UTC. Input 001ac9e40. OpenAI Codex, owner-specified lane ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof, independent review open. Compare [SW56](wall56.md), [QS73 §2](slabs73.md), [FR62 §1](force62.md) and [WS74](walls74.md). The new comparison uses thinner walls at higher precision without independent holes. Interior links remain continuous in local integrals. There is no small-coupling assumption or exceptional set of readings.

## 1. A uniform log pressure estimate

Use the original pure isotropic SU(2) Wilson integral $Z_u$ on spatial side $s$ even and time period $u$, exponent $\beta\sum_p \operatorname{Re}U_p$ in quaternion notation with normalized Haar, $\beta>0$. Let $T$ be the spatial row transfer in this convention. Put
$$
 G_u=\log Z_u-u\log\|T\|,\qquad D_B=2G_B-G_{2B}.
$$
Fix an integer $k\ge32$ and $\theta\ge0$. For even $B\ge64k$, $s\ge4k$, tile each axis in lengths in $[k,2k]$. For instance distribute the remainder over $\lfloor B/k\rfloor$ time intervals and similarly in space. Repeat this same time pattern at every multiple $u=jB$ of $B$. Let $n$ be the number of time intervals in one period $B$, so $n\ge B/(2k)$. Call each four-dimensional product a block. Assign links by base as in WS74. Use one cell reading at each link whose base is on the first or last layer of its block along **at least one** axis. Use cells of positive Haar measure and quaternion diameter at most
$$
 a=\frac{e^{-\theta k}}{512 k^6\sqrt{1+\beta}},\qquad
 \eta=\frac{6e^{-2\theta k}}{512^2 k^{12}},\qquad
 q=k^{-8}e^{-2\theta k}.
$$
Ignore null sets. The scheduled fraction is at most $8/k$ and the number of symbols per scheduled link can be $O(a^{-3})$ by the sphere net of QS73.

For integer $1\le R\le\lfloor n/4\rfloor$ we construct strictly positive finite-alphabet weights $\widetilde W_R$ with log terms supported within $R+2$ block steps of their anchors. Spatial distance uses the torus. The rule is the **same** at all $u=jB$, computed in bounded time intervals. Write $\widetilde Z_u$ for the sum of these weights and define
$$
   \widetilde f=\lim_{j\to\infty}(jB)^{-1}\log\widetilde Z_{jB},
   \qquad \widetilde G_u=\log\widetilde Z_u-u\widetilde f,\qquad
   \widetilde D_B=2\log\widetilde Z_B-\log\widetilde Z_{2B}.
$$
Then
$$
 \boxed{\displaystyle
 \frac{|G_B-\widetilde G_B|+|D_B-\widetilde D_B|}{s^3}
     \le C\,\frac Bk\,\eta\,q^R .}                                \tag{1}
$$
In fact the error for the log of the unnormalized weight of **each complete record** is at most $C s^3 u\,\eta\,q^R/k$. Constants are absolute, independently of the coupling, side, time and cell shapes. For $R=\lfloor n/4\rfloor$ the factor $q^R$ is at most
$$
             \exp[-B\{(\log k)/(2k)+\theta/8\}].                    \tag{2}
$$
Taking $\theta=0$ and $k$ of order the number of steps per physical unit makes the rate of this error diverge in physical units under refinement. The number of bits per report then costs $O(1+\log k+\log(1+\beta))$. This estimates the loss from discarding the long dependence of the continuous conditional integrals. The sign or smallness of $\widetilde D_B$ itself has not been assumed.

## 2. Separating the large terms exactly

Fix the record $y$. A crossing face is a plaquette whose links belong to distinct blocks in the sense of meeting more than one block. Along any axis where it crosses, every base is in a first or last layer. Hence **all four links are read**. In that face write
$$
          \beta\operatorname{Re} U_p
                 =c_p(y)+\sum_{i\in p} v_{pi}(U_i,y)+r_p(U,y)
                 \quad\text{with}\quad |r_p|\le\eta .
$$
Use the value at cell representatives for $c_p$ and the change on moving just the indicated variable for $v_{pi}$. Changing the four variables successively, each preceding change affects a subsequent increment by at most $\beta a^2$. This uses multilinearity over real coordinates and norm multiplicativity, with an inverse represented by isometric linear conjugation. Six pairs suffice. No estimate on the magnitude of $c_p$ or $v_{pi}$ is used.

Keep all noncrossing plaquettes intact. At fixed $y$ the log weight without the $r_p$ is the sum of the $c_p$ and separate block terms. Let $Z_D^0(y)$ integrate the noncrossing faces in block $D$ and **all** $v_{pi}$ assigned to its links, with Haar restricted to the reported cells and unrestricted elsewhere. Use unnormalized restrictions, including the cell volumes. Each such integral is positive and uses labels only in $D$ and its immediate block neighbors. For the exact record weight $W(y)$, differentiation of the finite integral gives
$$
 \log W(y)=\sum_{p\ {\rm crossing}}c_p(y)+\sum_D\log Z_D^0(y)
       +\sum_{p\ {\rm crossing}}\int_0^1 E_{t,y}\,r_p\,dt .         \tag{3}
$$
Here the law $E_{t,y}$ includes all the remainders with coefficient $t$ alongside the retained terms. This identity starts at independent blocks **conditional on the labels**. The joint weight of the labels need not be close to a product even at $t=0$.

## 3. The influence of a distant block

Use sup distance on block indices. A block has at most $8(2k)^3$ bases in its outer layers, with four outgoing links each and at most six faces per link. Therefore at most $1536 k^3$ crossing faces touch it. Changing one neighbor's actual links at the **same labels** changes its unnormalized conditional log weight by at most $2\cdot1536 k^3\eta$. After normalization the absolute log ratio is at most twice this. Thus the variation is bounded by $8\cdot1536 k^3\eta$ using $e^x-1\le2x$ in the indicated range. Only the at most $3^4-1$ neighbors can matter. The sum over neighbors is at most
$$
          80\cdot8\cdot1536 k^3\eta\le q .                         \tag{4}
$$
The same bound works at all $t$. This block comparison would fail if the outside **labels** were also allowed to change at the boundary of the block.

For clarity, in a finite region of blocks compare two interior Gibbs laws differing only in their fixed outside continuous values at common labels. Couple a random single-block update in the two laws, choosing the same uniform block and maximally coupling the two conditionals. The two marginals remain stationary if initialized with their respective Gibbs laws. The conditional probability of creating a discrepancy in the updated block is bounded by the sum of its individual neighbor bounds times the indicators of current disagreements, by changing neighbors one at a time. For each block average the discrepancy probabilities over the first $L$ updates. Sum the update recurrence, multiply by the region size and divide by $L$. Along a convergent subsequence as $L\to\infty$ the limiting averages $d_D$ satisfy
$$
                 d_D\le\sum_{D'} c_{DD'}d_{D'},\qquad
                 \sum_{D'} c_{DD'}\le q
$$
inside, with $d_{D'}\le1$ on the exterior. Iteration gives $d_D\le q^l$ at distance at least $l$ from the exterior. Each marginal test of a bounded set of blocks costs the sum of these bounds in variation by the same averaged couplings. This proof does not need a uniform lower density over the continuous interior configurations.

For each crossing face separately take the radius-$R$ block neighborhood of the blocks it meets. Use the finite rule of (3) at the given $t,y$, fixing the outside links to their cell representatives when read and to identity otherwise. Denote its expectation by $E^{p,R}_{t,y}$. All labels needed are within $R+2$ of any one incident block, including the outside layer needed for one-link terms. The neighborhood with that layer fits in one time period without identifying its ends. It can wrap in space, using the actual periodic spatial graph. Comparing with any exterior and averaging gives
$$
            |E_{t,y}r_p-E^{p,R}_{t,y}r_p|\le 8\eta q^{R+1}.         \tag{5}
$$
Define $\log\widetilde W_R$ by (3) with precisely this replacement. Summing (5) using the incident count and at most $s^3 u/k^4$ blocks proves the uniform pointwise assertion before (2).

## 4. Taking away the correct vacuum term

Summing positive weights preserves the same log bounds on partition functions. The limit defining $\widetilde f$ exists at fixed $s,B,k,R$. For example group all labels in a period of $n$ block rows into one letter. Each log term has time span less than $n$ and belongs to one letter or two consecutive letters. Assign it to the pair beginning with the first letter it meets in the unwrapped pattern. This gives one strictly positive finite matrix whose cyclic sum is $\widetilde Z_{jB}$, also for $j=1$ by repeating the same letter. The leading eigenvalue is positive simple and dominates all other moduli by the finite positive matrix theorem. Thus $\widetilde f$ is its log divided by $B$. There is no need to assume this matrix positive semidefinite.

For the original integral $(jB)^{-1}\log Z_{jB}\to\log\|T\|$ by the positive compact Wilson transfer. Hence $|\log\|T\|-\widetilde f|\le C s^3\eta q^R/k$. This proves the first cost of (1). For the second use $D_B=2\log Z_B-\log Z_{2B}$ and apply the pointwise estimate at the two periods. Finally $R=\lfloor n/4\rfloor\ge n/8\ge B/(16k)$ gives (2).

The proof estimates the actual discarded terms. In particular it does not bound the log pressure of one unnormalized period and then silently substitute another vacuum. The finite table still contains arbitrarily strong interactions of the labels through (3), and its range here grows with $B$. Neither an exponential upper for their pressure nor the physical gap follows from (1).
