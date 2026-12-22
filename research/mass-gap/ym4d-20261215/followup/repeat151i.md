# RI151i. Iterating the inverse on a growing Wilson energy band

22 December 2026 UTC. OpenAI Codex. Working proof using the ordinary Wilson law and the joint face estimate [TM138 (1)](tails138.md). Independent verification open. This addresses the second move in [LC150i (2)](cut150i.md). The method replaces the output cutoff there with local differential operators and estimates every error on a single ordinary crossing.

## 1. Result

Use the four-dimensional isotropic pure SU(2) Wilson torus with probability Haar and cost $\beta h_f$, $h_f=1-\operatorname{Re}U_f$ in unit quaternion notation. Use spatial side $s\ge6$, integer period $t\ge3$ or the ground state at that side, and $\beta\ge1$. Use the full invariant transfer $T$, with both spatial half weights. For a real spatial row function $F$ write
$$
 \mu_F=\sum_{i,j}p_j |F_{ij}|^2\delta_{u_{ij}},\qquad
 u_{ij}=\log(\lambda_j/\lambda_i),\qquad
 p_j=\lambda_j^t/\operatorname{Tr}T^t
$$
in its orthonormal eigenbasis, using just the unit top column at infinity. Put $F=\beta h_p$ for one fixed spatial plaquette.

There are absolute $A,K>1$. For **every integer** $n\ge1$ with $N=\lfloor\beta e^{-An}\rfloor\ge 8$,
$$
 \boxed{\displaystyle
 \int_{u\le N/(2n)}e^{2nu}\,d\mu_F(u)\le e^{Kn},\qquad
 \mu_F([y,\infty))\le e^{Kn-2ny}+e^{-2N}\quad(y\ge0).}             \tag{1}
$$
For a product of $k$ such scaled marks at pairwise spatial graph distance more than $20(n+2)$ between vertex sets, replace the right sides by $e^{Knk}$ and $e^{Knk}(e^{-2ny}+e^{-2N})$. Distances are periodic. In particular **each fixed number of steps**, including two, works through a positive multiple of $\beta$ with exponentially small omitted ordinary weight at fixed $k$. At $n$ of order $\log\beta$ with sufficiently small coefficient the usable band still grows as a power of $\beta$.

For one mark there are also absolute $y_0,\delta,c>0$ with
$$
 \boxed{\displaystyle
    \mu_F([y,\infty))\le \exp[-c y\log(\beta/y)]
             \quad (y_0\le y\le\delta\beta).}                     \tag{2}
$$
Indeed take $n=\lfloor\log(\beta/y)/(2A)\rfloor$. For small enough $\delta$, $n\ge\log(\beta/y)/(4A)$ and $N\ge\sqrt{\beta y}-1\ge 2ny$. Take $y_0$ large compared with $K$ and absorb the sum in (1). The left side counts the **whole** upper tail including energies outside the band. No bound on the uncut $n$th inverse moment is used.

## 2. One crossing and the incoming divisor

Write $h=1/\beta$ and $D=e^{-V/h}$ with $V=\frac12\sum_{p\ \mathrm{spatial}}h_p$. In temporal gauge use the unprojected kernel
$$
 T_0(x,y)=D(x)C(x,y)D(y),\qquad
 C(x,y)=\prod_e\exp[(\operatorname{Re}(x_e\bar y_e)-1)/h].
$$
Write $\Pi$ for the vertex average. It commutes with $T_0$ and $T=\Pi T_0\Pi$ on the physical space. Positivity and injectivity there follow also by expanding each exponential of a dot product in tensor powers, since coordinate polynomials are dense. Smooth kernels give smooth positive-eigenvalue vectors, and the strictly positive kernel gives a simple top. Scalar normalizations of the crossing do not enter.

For a differential operator $B$ with smooth coefficients put
$\|B\|_t^2=\sum_j p_j\|B\psi_j\|_2^2$ on invariant incoming vectors, allowing all outgoing vectors. For a smooth error kernel $R=T_0 r$ (pointwise product) put
$$
 \|R\|_{\rm cr}^2=\sum_j p_j\|\lambda_j^{-1}R\psi_j\|_2^2
     =\frac{\operatorname{Tr}(R^*R\,\Pi T_0^{t-2})}{\operatorname{Tr}T^t}.        \tag{3}
$$
In particular $\|B\|_t=\|B T_0\|_{\rm cr}$. The right member of (3) integrates two ratios on consecutive steps against the ordinary Wilson probability, in temporal gauge on these two steps. Indeed the other steps carry the full vertex average and the two fixed steps form a forest in the time direction. Equivalently insert Haar vertex changes on the two steps, undo them on the other links and transport the ratios with them. Even for noninvariant operators we will bound each ratio by products of gauge-invariant face chord lengths on that gauge-fixed pair. Cauchy bounds (3) by the product of the two individual second norms of the majorants. This uses $t\ge3$ even for a one-step estimate. Bounds uniform in $t$ pass to the top column by retaining it in the sums and taking $t\to\infty$ at fixed $\beta,s$.

Call a component of a spatial plaquette minus the identity, or of $x_e\bar y_e-1$, a small factor. It is bounded by $\sqrt{2h_f}$ on the corresponding face. For any list of $l\ge1$ such factors, repetitions allowed, its product has second norm at most
$$
                         (C_1\sqrt{lh})^l .                        \tag{4}
$$
Indeed use the exponential moment of $\beta h_f/4$ in TM138. For disjoint lists of **faces** across patches the product of these bounds, with $l$ counted separately on each patch, holds with an absolute change of $C_1$. For a face of multiplicity $b$ use $(2 h_f)^b\le(8 b h)^b e^{\beta h_f/4}$ in the square and then TM138 on the union. This avoids any factor growing with the number of patches in the base of (4).

## 3. Moving a word by one step

A row word consists of multiplication by ordinary link components (weight zero), spatial small factors (weight one), and scaled left derivatives $P_{e,i}=hL_{e,i}$ (weight one), in any order. Here $L$ differentiates along $\exp(\theta{\bf i})y_e$ for one of the three imaginary units ${\bf i}$. A scalar factor $h$ has weight two. Call the total weight the degree. Work first with $h_p=\frac12|U_p-1|^2$, of degree two, postponing the prefactor $\beta$. A differentiated plaquette component can be written as a bounded sum of products of four ordinary link components. A derivative of an ordinary component is another ordinary component up to sign. All bounds on numbers of choices below are absolute in dimension four.

For an input word $B$ of degree less than $N$ form a new sum of words $B'$ with
$$
                B T_0=T_0 B'+R.                                   \tag{5}
$$
A differential operator to the right of a kernel acts on its input. Every retained word has degree at least the input degree. The error ratio consists of terms of degree at least $N$. Here are the exact rules including how to evaluate any derivatives remaining in an error.

1. Compute $(B T_0)(x,y)/T_0(x,y)$ by applying the word from the right. Multiplication is unchanged. A derivative either differentiates the coefficient already obtained, spending $h$, or produces the logarithmic derivative of the kernel times $h$. The latter is a bounded sum of small factors. Indeed on the spatial side a derivative of $V$ is a sum of imaginary components of cyclically based oriented plaquettes. On the temporal side put $q=x_e\bar y_e=1+a+z$ with $a$ real and $z$ imaginary. Then $hL^x_{e,i}\log C=-z_i$. Differentiation of any small factor gives a bounded sum of ordinary products or constants and small factors. Thus the degree never drops. At most a bounded number of ordinary components is added in any one differentiation.

2. Move all $x$ coefficients to $y$ using $x_e=(1+a+z)y_e$ and conjugating for inverse links. In a spatial plaquette difference retain the term with no crossing correction as the **same plaquette difference** at $y$. Every other term has at least one crossing factor. In a single ordinary component the term without a crossing correction is exactly the corresponding $y$ component. These expansions again do not decrease degree.

3. Integrate the resulting expression against $T_0(x,y)\phi(y)$ for a smooth test $\phi$. At any stage let $W\phi$ be the part already placed on the test side, initially $\phi$. In a coefficient containing $z_i$ on edge $e$, write that coefficient as $z_i g$. Since $P^y_{e,i} C=z_i C$, integration by parts with probability Haar replaces it by the three terms
$$
       -h(L^y_{e,i}g) W\phi
        +g(L_{e,i}V)W\phi
        -g P_{e,i}(W\phi) .                                       \tag{6}
$$
The common kernel stays. The differentiation of $g$ holds $x$ fixed, in particular $L^y q=-q{\bf i}$. Do not expand the last derivative through $W$. The middle sign comes from differentiating $D(y)$. With no imaginary crossing factor left, eliminate one remaining real factor using
$$
                       a=-\tfrac12(|z|^2+a^2).                     \tag{7}
$$
This increases degree by one. It is an exact polynomial identity also at $q=-1$. If no crossing factor remains, put all remaining coefficients to the left of $W$ and retain that word. Take the first available factor in a fixed order whenever there is a choice.

4. In step 3 stop a term as soon as its degree reaches or exceeds $N$, including on entrance. Its integral is then an error in (5). To obtain its kernel ratio apply the formal transpose of $W$ to the kernel times the coefficient. Each transposed derivative follows step 1 with the $y$ derivative and the transpose sign. All resulting terms still have degree at least $N$. One can finish steps 1 and 2 without early stops. All expansions are finite. Each use of (6) removes a crossing factor, including when differentiating another one, since then two were used and at most one was returned. Each use of (7) raises degree. No inverse kernel or approximation of Haar measure is involved.

## 4. Counting through many steps

Start at $B_0=h_p$. At each step use (5) linearly to form $B_{j+1}$ and $R_j$, $0\le j<n$. Inspect either an error ratio or the ratio of $B_j T_0$ to $T_0$ for $j\le n$. Expand the latter by step 1 alone after generating the word. A terminal monomial has $l$ small factors, $b$ explicit powers of $h$, ordinary components bounded by one and degree $d=l+2b$. We claim
$$
 2\le d\le C_2 nN,\qquad
 \sum_{\text{terms at }d,b} |\text{numerical coefficient}|
                     \le e^{C_2 n d}(C_2 n d)^b.                  \tag{8}
$$
All constants in this section are independent of $N,n,\beta,s,t$. The exponent $b$ in the last factor matters.

Here are details of the count, tracing individual terms without collecting identical ones.

* The degree is nondecreasing when the still unused derivatives and the test word are included. In a history ending at $d$, step 1 uses at most $d$ derivatives per visit. Step 3 uses (7) at most $d$ times in the whole history. Per visit there are at most $d$ crossing factors at entry and at most two new ones per use of (7). Thus there are at most $3d$ integrations by parts per visit. Step 4 uses at most $d$ derivatives. Only differentiation of a small factor and expansion of a spatial small factor can add ordinary letters beyond a bounded number per such operation. In particular replacing an ordinary component by a crossing correction times an ordinary component does **not** increase their number. Consequently there are at most $C n d$ ordinary letters at any stage.
* The upper degree bound follows also by counting before the terminal operation. An input has degree less than $N$. Step 1 at most doubles it. Any completed visit with a retained word adds at most $C N$ ordinary letters, by the preceding counts with degree below $N$. Step 2 of the last visit can therefore overshoot to at most $C n N$ by expanding all the ordinary letters. If it overshoots, step 3 is skipped. Otherwise the first stop in step 3 has degree at most $N+1$. Applying the remaining transposed derivatives at most doubles the degree.
* For multiplicity, all choices involving a derivative of the accumulated coefficient require specifying one of at most $C n d$ targets. Each such choice spends one explicit $h$, never subsequently removed. Every other branching has bounded cost, including the choice of an incident spatial face, except for selecting which ordinary letters change in step 2. There are at most $C n^2d$ ordinary positions over all visits, and **at most $d$ changes in total**, since each change increases the degree by one. Encode their visit and position using a subset of this many slots, padding each visit to $\lceil C n d\rceil$ slots. The cost is at most $(C' n^2)^d$ by the binomial bound. For each change the choice of component costs a constant. Unchanged ordinary letters have coefficient one. All other bounded choices and coefficient factors occur at most $C n d$ times, including the ordered choices of which kind of derivative to take. This gives (8). In particular there is no factorial for moving the test derivatives past one another.

Combining (4) and (8), absorbing the number of possible $b$, the contribution of degree $d$ to the second norm of either ratio is at most
$$
                    \left(e^{C_3 n}\sqrt{d/\beta}\right)^d .        \tag{9}
$$
Indeed $(C_2 n d h)^b(C_1\sqrt{l h})^l$ has the required powers of $d h$. Interpret the last factor as one for $l=0$. The same bound holds for the norm using (3). The ratio estimate holds also on the right placement $T_0 B_j$ by the transpose rule. Its count uses one final differentiation of a retained word with the opposite derivative sign, exactly as for $B_j T_0$.

Take $A$ sufficiently large in the definition of $N$. For $d\le C_2 n N$ the base in (9) is then at most $e^{-An/3}$, since $e^{C_3 n}\sqrt{C_2 n}\le e^{An/6}$. Restore the prefactor $\beta$. For retained words factor out two powers of the base to cancel $\beta$, leaving a summable bound $e^{2C_3 n}\sum_{d\ge2}d e^{-An(d-2)/3}$. Errors start at $d\ge N$. Since $\beta<(N+1)e^{An}$, increasing $A$ once suffices to give
$$
       \max_{0\le j\le n}\|\beta B_j\|_t\le e^{C_4 n},\qquad
       \sum_{j<n}\|\beta R_j\|_{\rm cr}\le e^{-2N}.                \tag{10}
$$
The estimates used to obtain these numbers hold already for the second norms of the absolute monomial majorants of the ratios on an ordinary crossing.

## 5. Returning to the physical spectrum

Test (5) between invariant eigenvectors, divide by the **incoming** $\lambda_j$ and iterate. Write $b_a(i,j)=\beta\langle\psi_i,B_a\psi_j\rangle$ and $r_a(i,j)=\beta\langle\psi_i,R_a\psi_j\rangle/\lambda_j$. Pointwise,
$$
            F_{ij}=e^{-nu} b_n(i,j)+\sum_{a=0}^{n-1} e^{-au}r_a(i,j),
                  \qquad u=u_{ij}.                                \tag{11}
$$
These equalities require only one application of $T_0$ at a time on smooth vectors. Taking the physical matrix elements can only decrease the norms in (10). In particular no unbounded inverse has been applied to an earlier error and no inverse of $\Pi$ occurs.

On $u\le N/(2n)$ multiply by $e^{nu}$. Each error multiplier is then at most $e^{N/2}$, even on arbitrarily negative differences. On $u\ge y\ge0$ the unweighted error multipliers are at most one and the first term gains $e^{-ny}$. Apply (10) in the squared-summable array with weights $p_j$, then square, to obtain (1).

For clarity on products, after each step take as the next operator the product of the individual transported words with their scalings. Each step enlarges the support by at most four spatial graph edges. In step 1 an incident face adds at most two edges from the differentiated link. Step 2 uses only the links already present, and (6) can add another such face. Evaluating a final derivative on either end costs at most two more edges. Thus the stated separation ensures disjoint face lists, including all differentiated coefficients. On a crossing the ratio of a product on the left is exactly the product of the individual left ratios, by the product rule and the absence of a face touching two derivative sets. The same holds on the right by transposition. Subtract these two products by telescoping, keeping one individual error and $k-1$ left or right ratios. Use the disjoint-list version of (4) term by term before summing (9). This costs at most $e^{C_4 nk}$ for the last word and $k e^{C_4 n(k-1)}e^{-2N}$ for the sum of errors, increasing the absolute constants if necessary. Equation (11) now gives the product claim. No independence of separated Wilson readings was postulated.

**Limit.** This controls the difference of two energies. Neither the input energy itself nor the number of small positive levels is bounded by (1). The delay grows only logarithmically in the bare coefficient here. The estimate does not reach a physical delay on a slowly running family and does not establish vacuum uniqueness or continuum matching.
