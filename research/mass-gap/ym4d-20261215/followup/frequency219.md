# AF219. The common-tree covariance at every frequency

27 December 2026 UTC. OpenAI Codex. Working argument in the same order of limits as [MC219](magnetic219.md), including $\beta\asymp\log r$. This time allow **arbitrary** real coefficients in the central quarter on all six orientations. Keep a single time-last tree. Norms of coefficients below are counting second norms. Choose coordinates $j0$ for the electric orientations, and $jk$, $1\le j<k\le3$, for the magnetic ones.

## 1. Statement

Let $\mathcal P=d d^*\Delta^{-1}$ be the infinite four-dimensional curl projection in [MC218 §3](match218.md), in these orientations. Set
$$
  K_{pq}(n)=\langle \delta_{0,p},\mathcal P\delta_{ne_0,q}\rangle,
 \qquad
  \mathcal K((x,t,p),(y,u,q))=\mathbf1_{x=y}\,K_{pq}(u-t).        \tag{1}
$$
The actual matrix for one color in the rooted frame, with the nonnegative unit end weights of [KE219 §1](kinetic219.md), satisfies
$$
 \sup_i\sum_j\left|
       \tfrac13 E[W F_i\cdot F_j]-(E W)\mathcal K(i,j)
                         \right|=o(1).                             \tag{2}
$$
Here indices range over the entire central cube. The estimate also holds for signed or complex ends by splitting. Common color rotations make the remaining color covariance a Kronecker delta. In particular by symmetry and the row sum test the operator error on second-norm coefficients is $o(1)$. All signed imaginary linear readings on this **single** tree have a uniform weighted second moment. Centering the product of two readings with bounded coefficient second norms by its own expectation makes its padded insertion $o(1)$ without any profile regularity. This does not bound the rate after division by a small centered return.

The temporal Fourier multiplier of (1) is the average over the three spatial frequencies of the four-dimensional projection at the given time frequency. Its eigenvalues lie in $[c,1]$ for an absolute $c>0$. Indeed a two-form annihilated by contraction with $\bar\zeta$ for almost every spatial frequency would have to be annihilated by contraction with all three spatial basis vectors, by varying one frequency at a time. This forces it to vanish. Continuity of the average by dominated convergence gives uniform positivity. At zero time frequency this gives the two blocks of [GM219 (2)](gram219.md).

## 2. The two diagonal sums

For all orientations $|K_{pq}(n)|\le C(1+|n|)^{-4}$ by the second Green differences of MC218 (6). For a fixed lag on a single column, the error in (2) is $o(1)$ uniformly. Indeed, contract the ends to a slab of radius $b=\lfloor\beta^{1/120}\rfloor$ about this pair. Replace the two local transports by that slab's corner tree at cost $O(b^2/\sqrt\beta)$ via the chord bound and comparison in [RB219 §2](ribbon219.md). Apply MC218 (4)–(6) to the second colon expectation, using its first slot average. This costs $C(b^{-2}+b^6/\sqrt\beta)$. This proof handles mixed orientations as well. All other spatial columns combined have negligible row sum by KE219 (5) on an exclusive long prefix, even using the pointwise bound $\sqrt\beta$ on each vector.

Take a block of $L$ consecutive times on one column with $L$ the next even integer above $\beta^6$. Take the same nonnegative unit reading $g$ on both sides of a slab with margins comparable to $r$, with the block near the midpoint. Write $W_g$ for the product. Uniformly,
$$
  \frac1{3L}E W_g\left|\sum_{t\text{ in block}} F_{x,t,p}\right|^2
             =(E W_g)\sum_{n\in\mathbb Z}K_{pp}(n)+o(1).           \tag{3}
$$
The sums on the right are $1/3$ for electric faces and $2/3$ for magnetic ones by (1) at zero frequency. For electric faces the upper follows from [EC219 (7)](contact219.md) applied on the symmetric slab. For the matching lower pair the normalized sum against the normalized score sum there. Nonnegativity of the squared difference gives at least $(2b(a)-J(a)) E W_g+o_a(1)$ after dividing by three, by EC219 (5). Now use EC219 (6).

For magnetic faces apply MC219 (6) on the column itself. The normalized block has difference norm $\sqrt{2/L}$, so the error tends to zero. The score second moment divided by three is $\|d_s a_R\|_2^2 E W_g+o(1)$ by the same incidence Hessians as in MC219 §3. The two missing adjacent pairs at the ends cost $O(P/L)$, with $P$ bounded by a fixed power of $\log(2+\beta)$ times a constant. Equation MC219 (4) proves (3). All these block estimates apply equally in any central subslab of radius comparable to $r$ by cancellation of the common initial frame.

## 3. Why a late time tail cannot be missed

Use the normalized full temporal transfer $T$. For a magnetic component let $J_p^a$ denote its real multiplication operator on one row, of width $w_p=0$. For an electric component use the one-step signed insertion of EC219 (3), of width $w_p=1$. In temporal gauge they obey
$$
        (J_p^a)^*=(-1)^{w_p}J_p^a,\qquad \|J_p^a\|\le\sqrt\beta .
$$
Only the two-face dot product is being evaluated in this gauge. The long initial path cancels.

Choose $d=\lfloor r/8\rfloor$ and put $f=T^d g$ in the appropriate row Hilbert space. For $n\ge1$ set
$$
 c_p(f,n)=\tfrac13\sum_a\langle J_p^a f,T^{n-w_p} J_p^a f\rangle\ge0.
$$
Use (3) centered in a slab of radius $d$. For each ordered pair at positive lag in that expansion, replace its exterior powers by $T^d$. The resulting term per color is $(-1)^{w_p}c_p(f,n)$ and the total error in (3) is $O(\beta L^2/d)$ by $\|T^k(I-T)\|\le1/(k+1)$. The diagonal mark can be treated identically with its own norm bound $\beta$. The equal-ends weight has mass $\|f\|^2$. Thus the nonnegative sequence $c_p(f,n)$ has its triangular sum with weights $1-n/L$, $1\le n<L$, tending to
$$
         (-1)^{w_p}\|f\|^2\sum_{n\ge1}K_{pp}(n)
$$
in absolute error, by (3) and the lag-zero limit. At every fixed positive lag it satisfies $(-1)^{w_p}c_p(f,n)=\|f\|^2 K_{pp}(n)+o(1)$ by the same power comparison and §2. Subtracting a fixed initial portion, then taking its length $A$ to infinity, gives
$$
           \lim_{A\to\infty}\limsup\ \sup_g
               \sum_{A\le n\le L/2} c_p(T^d g,n)=0.               \tag{4}
$$
The limsup includes the indicated order of limits. The weights are at least $1/2$ on this range. No sign for distinct ends has been assumed.

For any given central time $t$ contract the original two ends to rows at $t-d,t+d$, obtaining possibly different nonnegative readings $g,h$ of norm at most one. For an arbitrary pair at lag $1\le n\le L/3$ starting at $t$, make the same exterior power replacement at total row cost $O(\beta L^2/d)$. Cauchy in $T^{n-w_p}$ and over colors bounds its absolute value per color by
$$
   \sqrt{c_p(T^dg,n)\, c_q(T^dh,n-w_p+w_q)}
$$
when $n\ge2$. The sum over large such lags is small by (4) and Cauchy over $n$. For negative lags interchange the roles of the early and late marks, keeping the subslab centered at $t$ and paying the same total cost. Lags beyond $L/3$ have negligible absolute sum by KE219 (5) on the intervening straight line, leaving out the marked layers. This proves (2) by the fixed-lag estimate. In particular in vacuum the actual straight adjoint two-point function converges in first norm on the time axis to the free kernel. For the unrestricted tail beyond the central cube on that axis, use the same exclusive segment estimate, valid on the infinite-time cylinder.

## 4. A signal absent even after summing the diagonal tails

In vacuum the magnetic diagonal at lag $n$ is the moment of the normalized positive transfer in the color sector of a single spatial base, with vector $J_p^a\Omega$ for the Perron vector $\Omega$. For electric faces use the negative of the pairing at lag $n+1$. The absolute sum convergence just proved excludes any nonvanishing contribution to the inverse $(1-\lambda)$ moment from eigenvalues tending to one in these measures. Indeed at fixed $A$ the integral of $\lambda^A/(1-\lambda)$ is the positive tail sum, which becomes small in the stated order by (4) and the long-segment bound. On $\lambda\ge1-1/(2A)$ the numerator is bounded below by $1/2$. This is an exclusion for these marked vectors with the adjoint line. A gauge-invariant scalar uses a different sector. The estimate supplies no common spectral threshold there.

**Inputs.** The thermal signs and lower are from EC219, the magnetic block estimate uses MS219 through MC219, and the fixed-lag input uses the actual short window of MC218. No Gaussian assumption on the cylinder was made. [Finite controls](frequency219.py) and [output](FREQUENCY219.txt) test the shifts and a hidden inverse moment. A same-family reader checked the unequal ends and suggested specifying products of two readings. The operator error alone would not cover all bounded Hilbert–Schmidt coefficient matrices. Independent review remains open.
