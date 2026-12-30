# OC288. Momentum and charge orbits with two ordinary periodic draws

30 December 2026 UTC. Working extension of [AH288 §§1,3–4](heat288.md) and [CP142 §6](period142.md). [Exact replay](orbit288.py). Same lineage, without empirical input or independent verification.

## 1. Transform only the proposed alternative

Use AH288's ordinary Wilson transfer with $n=4t=2M$, $t$ even. For $D$ from AH288 or from §2 below, the purity test needs just **two ordinary untwisted periodic circles**, sampled independently. All changes of boundary occur in the alternative at the last assignment. Write
$$
 L=T^{t/2},\quad Z=\operatorname{Tr}L^2,\quad Z_D=\operatorname{Tr}L^2 D^2,
 \quad S_D=\operatorname{Tr}(LD)^4/Z_D^2 .
$$
The transformations are spatial translations and electric flips. They act by Haar-preserving maps and induce a finite abelian group on gauge-invariant functions. Their prior is inversion-symmetric, with average operator $D$. For each of two terminal rows, independently compose **two** fresh transformations with this prior, giving $g_1,g_2$ of operator mean $D^2$. No Wilson weighting enters these four choices.

Use the ordered opposite rows $(x_i,y_i)$ of the two circles, joint density $l^2/Z^2$, where $l=L(x_1,y_1)L(x_2,y_2)$. Choose a permutation $\pi$ of the terminals, crossing with probability $8/13$ and identity otherwise. Given these choices and the rows, offer exactly two assignments of weights $l$ and
$$
 v=L(x_1,g_1 y_{\pi(1)}) L(x_2,g_2 y_{\pi(2)}).
$$
With the crossed permutation, count success if the alternative is chosen. With the identity permutation, count success if the original is chosen. The choice is by first powers. The resulting probability is
$$
 \boxed{\quad P=\frac5{13}+\frac4{13}\left(\frac{Z_D}{Z}\right)^2
                         \left(S_D-\frac58\right) .\quad}              \tag{1}
$$
Indeed at fixed $\pi$ change the terminal variables to $g_i y_{\pi(i)}$ and the transformations to $g_{\pi(i)}^{-1}$. This involution preserves the Haar and prior measures and exchanges $l,v$. The average of $2 l^2 v/(l+v)$ is consequently the integral of $lv$. Averaging the two transformed kernels inserts $LD^2$ separately in each. Closing gives $\operatorname{Tr}(L^4D^4)$ for the transposition and $Z_D^2$ for the identity. Both use the unmodified divisor $Z^2$. This proves (1), including the two factors of two from the assignment probabilities.

If $D$ has eigenvalues in $[\alpha,1]$, then $\alpha^2\le Z_D/Z\le1$. Thus the margin is reduced by at most the explicit constant in $(4/13)\alpha^4|S_D-5/8|\le|P-5/13|$. To realize the assignment by ideal rejection, hold the permutation, transformations and rows on every retry, propose either assignment fairly and fill both half interiors and temporal links independently with probability Haar. The total expected cost per success-indicator trial including the two roots is at most $3\exp(12\beta t n^3)$ by the action bound of AH288. For absolute error $\epsilon$ on $P$ and failure probability $\eta$, $\lceil\log(2/\eta)/(2\epsilon^2)\rceil$ independent trials suffice. The criterion is the exact mean inequality $P\ge5/13$. It requires no estimate of either divisor.

A sufficient **one-sided** event also uses the unmodified roots. With $U_\pi=v/l$, the same involution gives $E[U_\pi^2 f(1/U_\pi)]=E f(U_\pi)$ and
$$
 1-EU_\pi=E\frac{(1-U_\pi)^2}{1+U_\pi^2}.
$$
Both ratios are finite by strict Wilson positivity. On the transposition branch alone, it suffices to have
$$
                         \Pr(U_{\rm cross}\ge1/2)\ge25/32 .             \tag{1a}
$$
Indeed group $u$ and $1/u$ for $0<u\le1$, with relative masses $1,u^2$. The group mean of $U$ is $2u/(1+u^2)$. If $u\ge1/2$ this is at least $4/5$. Otherwise only the large partner passes and its relative probability is $u^2/(1+u^2)$, giving the same lower of $4/5$ times the passing probability. An atom at one obeys it too. Thus $E U_{\rm cross}\ge5/8\ge(5/8) E U_{\rm id}$, which is (1)'s sign test. This stronger sufficient event requires control of the held-endpoint half integrals. It has no claimed realization by one assignment. It also loses some passing cases. For a fair singleton reset bit with nonconstant half-arc eigenvalue $1/2$, $S_D=17/25$ passes. Each ordinary endpoint pair agrees with probability $9/10$. When both agree internally and their first rows differ, probability $81/200$, the alternative ratio is $1/9$. Thus (1a) fails.

## 2. A prior from the nine spatial reflections

The following $D$ uses the orbits of the **joint** label $(k,q)$ of momentum and electric charge. It requires no dominance between charge sectors. With $e_i$ the coordinate unit vectors, take

* probability $9/25$ on the identity,
* probability $2/25$ for each axis $i$ on a uniform even translation along that axis,
* probability $1/15$ for each of six choices $i<j$, $\sigma=\pm1$, on a uniform translation along $e_i-\sigma e_j$ and independently a fair choice of applying the simultaneous electric flips $i,j$.

All translations are modulo $n$. These probabilities sum to one. Its eigenvalue at $(k,q)$ is
$$
 d=\frac9{25}+\frac2{25}r+\frac1{15}p,                               \tag{2}
$$
where $r$ counts $2k_i=0$ and $p$ counts the signed pairs with $k_i=\sigma k_j$ and $q_i=q_j$. This follows by summing the characters as in AH288 §2. In particular a pair of identical labels with self-inverse momentum counts twice. Equivalently $r,p$ count the sign reflections and the signed transpositions, respectively, fixing the joint label. No actual reflection is performed on either row.

Let $N$ be its orbit size under signed permutations. Coordinate types are the pairs $(\{k_i,-k_i\},q_i)$. With multiplicities $m_j$ of the distinct types, $N=2^{3-r}6/\prod_j m_j!$. Equal types with non-self-inverse momentum contribute one to $p$ per pair, and self-inverse types contribute two. The following table lists all possibilities.

| $r$ | Possible $(p,N)$ |
|---:|---|
| 0 | $(0,48),(1,24),(3,8)$ |
| 1 | $(0,24),(1,12)$ |
| 2 | $(0,12),(2,6)$ |
| 3 | $(0,6),(2,3),(6,1)$ |

In the last case $(r,p)=(3,6)$ the multiplier is one. Every orbit with $N>1$ has
$$
                         N\ge3,\qquad N d^4\ge3/4                     \tag{3}
$$
by rational substitution in (2). In particular a generic momentum only retains $81/625$ of its $t$-weight. This differs from AH288's uniform multiplier of at least $1/\sqrt8$ on all such weights. Some small orbits are retained more strongly here.

Exclude the marked Perron one. Write $a$ for the sum of $y=r_j^t$ on singleton orbits of labels, and $b=\sum d^2 y$ on all remaining levels with multiplicities. Each non-singleton orbit contributes groups of $N$ equal $y$'s by the ordinary spatial symmetries. Their unweighted sum of squares is $N y^2\le4(N d^2 y)^2/3$, and their weighted sum of squares is $N d^4 y^2\le (N d^2 y)^2/3$. Summing and using positivity gives precisely [AH288 (4)](heat288.md), also when many distinct eigenvectors have a singleton label. Its scalar argument and OR263 therefore give
$$
 P\ge5/13\quad\Longrightarrow\quad \operatorname{Tr}R^M-1\le1/9
 \quad\Longrightarrow\quad\text{AH288 (2) on the full ordinary complement}.    \tag{4}
$$
The all-waits estimate holds on all integer sides $s\ge 2M$ for sufficiently large $M$. The total matching and fixed physical scale conditions in AH288 §1 remain in force.

## 3. Which tests this changes

On the uniform reset walk on $(\mathbb Z/n)^3$ with trivial electric action, set the nonconstant $t$-power to $3/[2(n^3-1)]$. The single-step transition is the corresponding positive $t$th root, also a reset. All but $O(n^2)$ momentum indices have $(r,p)=(0,0)$ since each excluded equality cuts the count to $O(n^2)$. Hence $S_D\to(1+(3/2)81/625)^{-2}>5/8$, while for AH288's $w=9/25$ it tends to $(1+(3/2)9/25)^{-2}<5/8$. The unweighted $M$-excess tends to zero. These are transfer controls, without a Wilson identification. In the opposite direction the two-state rare bit of AH288 on a singleton label receives full weight even at vanishing stationary mass. A static or collapsing singleton fails the test. A lone singleton with $t$-weight $1/4$ passes. On the even zero-deleted massless scalar with $n$ sufficiently large, the 21 lowest two-quantum terms include three at zero, six at $\pm2e_i$ and twelve at $\pm e_i\pm e_j$ with $i<j$. Thus
$$
 a+b\ge e^{-\pi}\{3+6(49/75)^2+12(38/75)^2\}>1/3,
$$
so the proposed lower fails. Using only complete spatial averaging would lose the nonzero momentum states altogether.

The group input is the elementary character calculation, continuing [Della Morte and Giusti §§4.3–5](https://arxiv.org/pdf/1012.2562#page=8) as in AH288. The orbit table and shifted alternative are finite calculations. **Decision.** Keep the exact lower $P\ge5/13$ in the ordinary periodic law at fixed $M/m$ on the same interacting tuning. Try the one-sided estimate (1a) first. If this pays too much for the common displacement, compare the two alternative probabilities with the same direct weight. Neither term is uniformly small even for a rank-one kernel. No such interacting lower or matched construction has been obtained.
