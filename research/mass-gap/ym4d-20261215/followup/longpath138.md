# LP138. Longer temporal rectangles by a fourth moment at the common midpoint

21 December 2026 UTC. Working extension of [PH138](path138.md), same family, independent verification open. In the notation and on the assumptions of PH138, for every $1\le a\le\beta$,
$$
 E|B(X)-B(Y)|^2 \ \le\
        C\left(\frac a\beta+\frac{a^2\log^2(2a)}{\beta^2}\right).       \tag{1}
$$
Thus PH138 (1) and its actual Wilson conclusion (5), including arbitrary prior waits, hold unchanged for $a\log^2(2a)\le\beta$. For $a=1$ use PH138 directly. The larger range still constrains only motion of distinct-edge paths at short enough times. The stationary gap is open.

## 1. Shift the common Gaussian by a vector depending on itself

For every subinterval $I$ of $n\ge1$ factors of the path let $B_I$ denote their product. We first show
$$
 E|DB_I(M)[\Delta]|^4\le C(n/\beta)^2.                                \tag{2}
$$
Assume $\beta\ge64$ as bounded $\beta$ costs only a constant by $n\le\beta$. Put $h=G/(2\sqrt\beta)$. For $K\ge1$ let $O_K$ require $\prod_{i\in J}|h_i|\le K$ for all consecutive $J\subseteq I$. Then $\Pr(O_K^c)\le C K^{-36}$. Indeed condition on $X,Y$. For the standard Gaussian noise of PH138,
$$
 \log |h_i|\le (|h_i|^2-1)/2
       \le M_i\cdot N_i/(2\sqrt\beta)+|N_i|^2/(8\beta).
$$
Any interval sum of the first terms is bounded above by twice the maximum absolute prefix sum. Those prefix sums have independent centered Gaussian increments with total variance at most $1/4$. The chance their absolute maximum exceeds $u$ is at most $2e^{-2u^2}$ by stopping the exponential martingale at the first crossing for each sign. The sum of the second terms over $I$ has exponential moment at 72 bounded by $(1-18/\beta)^{-2n}\le C$. Cauchy and Markov give the claim.

Fix one real component and put $c(g)=\nabla B_{I,\mathrm{component}}(g/(2\sqrt\beta))$ with the gradient in the input row. On $O_K$,
$$
 |c(g)|\le C K^2\sqrt n,\qquad
 \|Dc(g)\|_{\rm HS}\le C K^3 n/\sqrt\beta .
$$
Each derivative removes one factor leaving two intervals, each second derivative leaves at most three. Moreover the latter is a Lipschitz constant for $c$ on the set even if it is nonconvex. Indeed telescope each once-differentiated product between two points in the set, changing one remaining factor at a time in path order. The unchanged pieces are at most three intervals from those points. Sum the differences over the changed position by Cauchy, then over gradient coordinates in squared norm.

For an absolute sufficiently small $\epsilon>0$ put $t=\epsilon K^{-3}\sqrt{\beta/n}$. The maps $\Phi_\pm(g)=g\pm t c(g)/\sqrt\beta$ are injective on $O_K$, and their Jacobian determinants there are at least an absolute positive constant. In fact the perturbations have Lipschitz constants and differential Hilbert–Schmidt norms at most $1/2$, since $n\le\beta$. Their differentials $D$ have trace zero by multilinearity. The log determinant series for $I+D$ starts in degree two, with $|\operatorname{Tr}D^k|\le\|D\|_{\rm HS}^2\|D\|^{k-2}$ for $k\ge2$.

Using the exact density $p(g)\propto e^{-|g|^2/2} Z(g)^2$ of PH138, the pointwise split of the two shifted factors gives
$$
 E[1_{O_K}e^{t c(G)\cdot\Delta}]
   =\int_{O_K} e^{t^2|c(g)|^2/(2\beta)}
             \sqrt{p(\Phi_+(g))p(\Phi_-(g))}\,dg\le C.               \tag{3}
$$
The first factor is bounded. Cauchy and change of variables on the set bound the two other integrals. One can cover the set by countably many local inverse charts and disjointify, using injectivity on the set. The same holds with the opposite sign. Taking $K=x^{1/6}$ for $x\ge1$ bounds the probability that $|c(G)\cdot\Delta|>x\sqrt{n/\beta}$ by $C(x^{-6}+e^{-\epsilon\sqrt x})$. Integrate the fourth moment, then use the conditional multilinear Jensen step of PH138 on each component. This proves (2). Treating the adaptive shift as a fixed translation would have missed the determinant.

## 2. Sum the nonlinear terms along a binary tree

Pad the path on the right with deterministic identity factors up to a power of two $A<2a$ or use $A=a$ if already dyadic. Use consecutive dyadic intervals down to singletons. Write
$$
 U_I=B_I(X)-B_I(M),\quad
 l_I=\tfrac12|DB_I(M)[\Delta]|,\quad
 S_I=\sum_{J\subseteq I}l_J^2
$$
where $J$ runs over nodes. Padding has zero derivative. For a split into $L,R$,
$$
 U_I=U_L B_R(M)+B_L(M) U_R+U_L U_R.
$$
The linear terms follow the first two terms of this recursion and are exact on the leaves. Since midpoint products are contractions, expanding the remainders gives
$$
              |U_I|\le l_I+\tfrac12\sum_{J\subsetneq I}|U_J|^2.       \tag{4}
$$
By (2) and the triangle inequality level by level,
$$
              \|S_I\|_2\le C |I|\log(2|I|)/\beta.
$$
Take the event $S_I\le\eta(|I|/A)^{1/4}$ for every node, where $4\eta\sum_{k\ge1}2^{-k/4}\le1$. Its complement costs at most $C(A\log(2A)/\beta)^2$ in probability. Indeed at depth $k$ there are $2^k$ nodes of size $2^{-k}A$, giving an extra $2^{-k/2}$ after the union bound.

On this event $|U_I|\le l_I+2S_I$ by induction. Substitution in (4) gives at most $l_I+S_I+4\sum_{J\subsetneq I}S_J^2$. At relative depth $k$, the sum of $S_J$ is at most $S_I$ and the largest summand at most $\eta 2^{-k/4}$. The claimed bound follows. Take second moments at the root and use $|U_I|\le2$ on the exceptional event. Exchange $X,Y$ to finish (1).

For an actual spatial path with $a\le\beta$ and any real invariant Haar-unit input $w=\psi f$, (1) replaces the $a/\beta$ term in PH138 (6)'s one-step estimate by its right hand side. All remaining operations and the stationary normalization are unchanged. No replicated history is needed for the fourth moment in (2). It is a moment on the same pair with the same Gaussian. Neither independent shifts on the two densities in (3) nor conditioning on a single endpoint would implement it. The source comparison and unequal-weight and repeated-link controls of PH138 still apply. [Finite controls](longpath138.py) test (4), the absorption and the determinant issue. No physical-time uniform strict loss follows.
