# ER313. A finite thermal list at one Wilson cube fixes the limiting partitions of all larger rectangles

31 December 2026 UTC. Working proof on the ordinary transfer and pressure comparisons of [PW312 §§1–3](crit312.md), [LF43 §1](lift43.md) and [PV109 §2](phase109.md). [Exact checks](rank313.py). Same family. No empirical premise or independent verification.

## 1. One spatial side and three ordinary readings

Use pure isotropic four-dimensional Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face. At every comparison use one $0<\beta<\infty$, allowed to vary along $4\mid n\to\infty$. Integrate the time links and split spatial actions at the cuts. Write $W$ for the ordinary raw partition, $T_n$ for the full row transfer on spatial side $n$, $\lambda_n$ for its Perron value and $Z_n(h)=\operatorname{Tr}(T_n/\lambda_n)^h$. Put
$$
 P_n=n^{-3}\log\lambda_n,\quad C_n=n^4(P_n-p_\infty),\qquad
 A_l=\log W(l,l,l,l)-l^4p_\infty
$$
with the bulk pressure at this coupling. Only the late vacuum question is addressed.

Let $a_{n,i}$ list the eigenvalues of $(T_n/\lambda_n)^n$ in decreasing order, with multiplicities and $a_{n,1}=1$. For fixed integer $r\ge1$ let $e_k$ be the elementary symmetric sum of degree $k=r+1$. For each integer $T\ge2$ we obtain
$$
 \boxed{\quad \sup Z_n(n/2)\le B<\infty,\quad e_k(a_n)\to0
 \quad\Longrightarrow\quad C_n\to0,\qquad
 A_{Tn}-\log Z_n(T^4 n)\to0 .\quad}                                      \tag{1}
$$
This permits a residual list of $r$ levels, including static multiplicities. Section 3 allows a fixed positive error in the symmetric sum.

Indeed everything needed for a sufficient test can be expressed without the Perron value. Use the ordinary purities $\alpha(h)=Z_n(2h)/Z_n(h)^2$ of [L29 §1](lift29.md), and take $k$ independent rows $X_i$ at time zero on ordinary circles of length $n$. With $D(x,y)$ the kernel of $T_n^n$ and product Haar on rows, put
$$
 H_{ij}=D(X_i,X_j)/\sqrt{D(X_i,X_i)D(X_j,X_j)},\qquad
 0\le\det H\le1,\qquad
 \mathbb E\det H= k! e_k(a_n)/Z_n(n)^k .                              \tag{2}
$$
The kernel is a Gram integral by the two half periods. Its diagonal is positive, and the row density is this diagonal divided by the trace. In the determinant expansion the diagonal denominators cancel. Each permutation cycle of length $j$ integrates to $\operatorname{Tr}T_n^{nj}$. Dividing by the trace normalization cancels all Perron powers. Summing signed cycle products gives $k!e_k$ by expanding the formal identity
$\prod_i(1+za_i)=\exp(\sum_{j\ge1}(-1)^{j-1}z^j\sum_i a_i^j/j)$
through degree $k$ or by finite truncation and summability. No small probability was removed.

For any fixed integer $K\ge1$ it suffices for the vacuum test below that
$$
 \inf\alpha(n/2)>0,\qquad \mathbb E\det H\to0,\qquad
 \liminf\alpha(Kn)>1/2.                                                \tag{3}
$$
In fact $Z_n(h)\le1/\alpha(h)$ since every eigenratio is at most one. Use (2) and (1) at any integer $T\ge2$ with $T^4\ge K$. Then $\limsup A_{Tn}<\log2$. The last purity in (3) can instead be replaced by $\limsup Z_n(Kn)<2$. No high purity near $n/2$ is required. This adds a determinant condition to a late test and does not dominate all previous criteria.

At fixed coupling on a diverging sequence this gives uniqueness among Gibbs laws stationary under all translations by PW312 (2). For inverse spacing $m$ with $m=o(n)$, use the same tuning, stationary time and then the unselected spatial limit at each cutoff. On the geometric and matching inputs of PW312 §3, its (7) at side $Tn$ bounds the centered weight on $[0,E]$ by $C[(\ell/(Tn))^2+(\ell E/m)^2]\operatorname{Var} f$ for readings of width $\ell=O(m)$, with $C$ depending on the strict margin. Pass fixed positive delays and means on the total buffered match with bounded raw second norms, then send delay to infinity and $E$ to zero. This gives a simple vacuum there, including rare families and collapsing positive energies. No choice of phase enters. A physical edge requires a different estimate.

## 2. Proof by crossing all powers of the same list

For a four-vector $b$ of positive rational factors let $l_i$ be $nb_i$ rounded up to a multiple of four, $v_n=\prod_i(l_i/n)$ and
$$
 F_n(b)=W(l_1,l_2,l_3,l_4)\exp(-n^4 v_n P_n),\qquad Q_n=e^{C_n}.
$$
Use exact $n/2$ when needed as a shorter period, regardless of rounding. Positive spectral lists in each direction give decreasing pressure in each length. Thus $C_n\ge0$ and by PW312 (3) and $\alpha(n/2)\ge B^{-2}$, $Q_n\le B^{30}$. For any three rational spectators $s,u,v\ge1$, put $V=suv$ and $V_n$ their rounded product in units of $n^3$. Read the remaining axis as time. Let $y_i$ be the decreasing eigenvalues of the actual rectangular transfer to power $n/2$ multiplied by $\exp(-n^4 V_n P_n/2)$. Then
$$
 \sum_i y_i\le B^{V_n},\qquad F_n(t,s,u,v)=\sum_i y_i^{2l_t/n},
 \qquad F_n(b)\ge Q_n^{-v_n}.                                          \tag{4}
$$
The first bound shortens all spectators to $n$ in the pressure at time $n/2$. The last uses the bulk lower bound. All statements hold in every reading. The common subtraction by $P_n$ is essential.

Take a diagonal subsequence on rational spectators in every orientation, ordered entries and $Q_n$. Write $Q$ for the latter limit. For each list the limit entries have sum at most $B^V$. At every fixed rational $t>1/2$ the series in (4) converges to $F(t,s,u,v)=\sum_i y_i^{2t}$ with $y_i$ now the limiting entries. Indeed the tail after $N$ terms is bounded by $B^{V_n}(B^{V_n}/(N+1))^{2l_t/n-1}$. Thus modes disappearing at zero make no extra term, even though half-period heat can escape. The series is analytic in $t$ on $\Re t>1/2$ by locally uniform absolute convergence, omitting zeros. In particular it extends through $1$ in the active variable. The limits agree under every crossing when all factors are at least one and $F\ge Q^{-tsuv}>0$.

Fix the time direction and two spectators $u,v$. For rational $t\ge1$ and rational $s\ge1$ form
$$
 E_j(t,s)=e_j((y_i(s)^{2t})_i).
$$
For each such $t$ it is analytic in $s$ through every $s_0\ge1$. Indeed it is a polynomial with rational coefficients in $F(ht,s,u,v)$ for $1\le h\le j$, and these have the crossed analytic series. Its values at rational $s\ge1$ determine the extension. No analyticity of eigenvectors or individual eigenvalues is assumed.

If $E_j(1,s_0)=0$ at rational $s_0\ge1$, then $E_j(1,s)=0$ for every rational $s\ge1$. Otherwise, at some rational $s$ there are at least $j$ positive entries, making every $E_j(t,\cdot)$ nonzero as an analytic function. Let $d(t)$ be its finite integer order of vanishing at $s_0$. Since $E_j(t,s)$ is a sum of $t$-th powers of nonnegative products,
$$
 E_j(t,s)\le E_j(1,s)^t,\qquad
 E_j((1-a)t+aw,s)\le E_j(t,s)^{1-a}E_j(w,s)^a
$$
for rational $0<a<1$, $t,w\ge1$. Approach $s_0$ from above through rationals. The first inequality gives $d(t)\ge t$. The second makes $d$ concave on the rationals. Such an integer-valued function is constant on $(1,\infty)\cap\mathbb Q$. On a compact interior interval its secant slopes lie between the slopes on two disjoint flanking rational intervals, so it is Lipschitz there and extends continuously with integer values. This contradicts $d(t)\ge t$. The argument applies at every rational basepoint, hence also excludes rank drops.

By (1)'s hypotheses the limiting unit cube list has $1\le d\le r$ positive entries, counted with multiplicity. Vary the three spectators in turn while keeping the same time direction. The preceding argument preserves $d$ exactly. Start again at the unit cube for each other time direction. Every crossed reading with rational spectators at least one now has $d$ terms.

In fact writing $a_i$ for the positive limiting unit entries we have
$$
             F(t,s,u,v)=\sum_{i=1}^{d}a_i^{tsuv}\qquad(t,s,u,v\ge1
                   \text{ rational}).                                  \tag{5}
$$
For fixed $t,u,v$, read $s$ as time. The difference between $s^{-1}\log F(t,s,u,v)$ and $\log F(t,1,u,v)$ lies in $[-\log d,0]$ by the largest term and the power inequality. Divide by $t$ and send integer $t\to\infty$. This says that the largest base in the $t$ reading is the $s$-th power of its value at $s=1$. Repeating in $u,v$ gives $a_1^{suv}$. The argument works in every direction. Subtract the common term $a_1^{tsuv}$ in each reading, including just one copy if tied. The residual is again a positive sum of the same finite length in all directions until exhausted. Induction proves (5).

At integers $L\ge2$, PW312 (3) on side $Ln$ gives in the limit
$$
  1\le Q^{L^4}F(L,L,L,L)
   \le \left[ F(L/2,L,L,L)^2 / F(L,L,L,L)\right]^{15}.                  \tag{6}
$$
By (5) the right side is at most $d^{15}$ by Cauchy and the middle factor $F$ is at least one. Let $L\to\infty$ to obtain $Q=1$. Applying (5) again proves (1) on this subsequence. Every initial subsequence admits the same argument.

For finite real factors at least one, the same formula for $F$ follows by squeezing the pressure between nearby rational rectangles, using the exact factor one on unchanged sides. This also treats varying sides at least $n$ converging in ratio to those factors. The statement is along a subsequence on which the unit list converges. It gives no uniform error on factors tending to infinity with the cutoff.

## 3. A positive tolerance, with a terminating search

For rational $B\ge1$, $\eta>0$ and integers $r\ge1,T\ge2$, there exists a computable integer $M$ for which the following implication holds on all sufficiently large $4\mid n$, uniformly in the coupling.
$$
 Z_n(n/2)\le B,\qquad e_k(a_n)\le 1/M
 \quad\Longrightarrow\quad e^{A_{Tn}}<(1+\eta)Z_n(T^4n).               \tag{7}
$$
Hence in (3) one may take $\alpha(n/2)\ge1/B$, $\alpha(Kn)\ge a>1/2$, $T^4\ge K$, $1+\eta<2a$ and a **fixed** bound $\mathbb E\det H\le k!/(MB^k)$. No tractable estimate for $M$ is claimed.

Here is a finite feasibility algorithm using only rational operations and nonnegative rational powers. At stage $h\ge1$ use all factors $p/q\ge1$ with $1\le q\le p\le h$, together with $1,\ldots,k$, $T,T^4$, and $L,L/2$ for $2\le L\le h$ integral. Use one variable $F$ for each four-tuple of factors and $1\le Q\le B^{30}$. Require
$$
 Q^{-tsuv}\le F(t,s,u,v)\le B^{2tsuv},\qquad
 Q^{T^4}F(T,T,T,T)\ge(1+\eta) F(T^4,1,1,1)
$$
and (6) for $2\le L\le h$, clearing its positive denominator. In every orientation and for every spectator triple use a single ordered nonnegative list $y_1,\ldots,y_h$ of sum at most $B^V$ with $y_1=1$ for unit spectators. For all active factors impose
$$
 0\le F(t,s,u,v)-\sum_{i=1}^{h} y_i^{2t}
      \le B^V(B^V/(h+1))^{2t-1}.
$$
Require $0\le E_k(1,1)\le1/h$ for unit spectators, via the power-sum polynomial in $F(j,1,1,1)$, not by deleting the tail of the symmetric sum.

Some stage is infeasible. Otherwise a diagonal subsequence gives limiting ordered lists and $F,Q$. The same tail bound with any fixed $N<h$ controls the terms $N+1$ through $h$ in the finite lists. Let $h\to\infty$ then $N\to\infty$. The limiting rational data therefore satisfy the full power representations at every factor at least one and the bounded square-root sums. These alone give analyticity through one, (5) and (6), whence $Q=1$ and $F(T,T,T,T)=F(T^4,1,1,1)>0$, a contradiction.

To find an infeasible stage, dovetail subdivisions of the bounded closed variable boxes for all $h$. Enclose each side of every inequality by outward rational intervals, evaluating rational powers on nonnegative endpoints by bisection to error tending to zero. Reject a box when any inequality is strictly violated throughout. A fixed infeasible stage eventually rejects every box by compactness and continuity. Take $M$ equal to that stage. For an actual violating sequence with $e_k\le1/M$, the subsequential limits in (4) restricted to this finite stage satisfy every constraint. This proves (7). If $n$ is divisible by four times every denominator in that stage, (4) has no rounding there, so the same test works already at each such $n\ge8$. The search is a mathematical bound, not a numerical certificate at a claimed value of $M$.

## 4. Discrimination and comparison

* With abstract unit weights $(1,1/2,1/2,1/2)$ and $F=\sum_i a_i^{tsuv}$, the fourth residual level is retained by taking $r=4$. The half-period purity is below $1/2$, yet the length $4n$ purity exceeds $1/2$. An independent frozen sign doubles each list and forces every purity to be at most $1/2$. A second weight tending to one has the same limiting obstruction at fixed $K$, even if concentrated on events of probability tending to zero. On a two-state stationary reset chain the stationary probabilities can be chosen arbitrarily without changing this weight. The runner tests both an arbitrarily small overlap and the unchanged late thermal contribution.
* Finitely many fixed gapped levels pass (3) at $L=n/m\to\infty$. A level of physical energy $(\log2)/\sqrt L$ passes too. Its retention at one physical unit tends to one. Even adding a state of this type with tiny nonzero amplitude defeats a uniform loss after arbitrary waits. A massless grid with independent two-level modes of energies $20\log(2)|j|_\infty/L$, $0<|j|_\infty\le L$, has bounded half heat since $\sum_{h\ge1}(24h^2+2)2^{-10h}<1/32$. Both purities in (3) pass, but every fixed $e_k$ stays positive, using the vacuum and $k-1$ distinct fixed one-particle states. These are discrimination examples, without Wilson realization claims.
* At fixed physical $n/m\to A>0$ the finite-rank premise is restrictive. On every fixed larger aspect the $(r+1)$st normalized weight at time $n$ must tend to zero by (5) and the ordered list convergence. Hence a positive-delay semigroup limit there tested on bounded-norm vectors with convergent Grams has rank at most $r$ at time $A$ by finite minors. A strongly continuous self-adjoint positive-time Hamiltonian semigroup is injective at positive time, precluding an infinite-dimensional total match there. This is why (3) is used at a growing physical side.

For the determinant identity compare Yifan Chen, Ethan N. Epperly, Joel A. Tropp and Robert J. Webber, [Appendix C, (C.2)–(C.3)](https://arxiv.org/pdf/2207.06503#page=31) on principal minors of finite positive semidefinite matrices and Folkmar Bornemann, [§3, (3.3)–(3.4)](https://arxiv.org/pdf/0804.2543#page=10) for a trace-class operator. Formula (2) was derived with the actual thermal row density. No finite matrix approximation theorem or sampling-error estimate is imported. Main and open PR searches for Wilson analytic rank transfer elementary symmetric spectrum, Yang Mills thermal rank rigidity exterior powers torus, Wilson phase pressure entropy purity secant and Wilson stationary transfer vacuum pressure convexity returned no matches. Compare [TC310 §§2–4](twocut310.md) for a different one-size test and [PW312 (1)](crit312.md) for a window.

**Decision.** Test the ordinary determinant and delayed purity together when the short purity is small. Bounded heat alone does not imply the rank premise. Obtaining these Wilson estimates on the interacting tuning, total identification and a physical edge remain open.
