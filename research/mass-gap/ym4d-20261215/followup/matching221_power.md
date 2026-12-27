# PS221b. The mesoscopic point return through a larger power

27 December 2026 UTC. Working argument with [PS221](matching221.md) §§1–4, 6 and the coordinate-segment expansions in [PS221a](matching221_extra.md). Take the same laws and time convention. The claims **(1)–(3) of PS221**, including the positive-band asymptotic for $J=o(R)$, hold with
$$
                   R=\lfloor\beta^{1/8}\rfloor,\qquad \epsilon=\beta^{-1/2}\le R^{-4}.
$$
For the intermediate fourth moment we prove the full power on a common color. A different estimate suffices for the mixed colors paired in the scalar. We do not assert the uniform mixed fourth bound of PS221 (10) at this radius.

## 1. Preliminary estimates

Use the same rooted paths in cubes of radius an arbitrary fixed multiple of $R$. The notation $X$ designates a single component tested against $a_r$ at any base, $r/R$ bounded above by one and below by a fixed positive number. Norms of all fixed orders are bounded by the point estimates. By [PS221 (4), (6)–(9)](matching221.md), replacing each of a fixed number of point slots by its smooth average first costs $O(\epsilon R^2)=O(R^{-2})$ in $H_k$. At $k=2$ the reflected test gives $|H_2|+E X^2\le C R^{-2}$.

For any fixed even $k$, (5)–(6) there apply with $B$ bounding all odd raw point expectations through degree $k+1$. This follows by the same counting. The force and cube errors at first order multiply two fields by the untouched Wick block of $k-1$, and the differentiated-slot error multiplies one by the block of $k-2$. The replacement cost is
$$
                   O(R^{-2} B+R^{-5}).                             \tag{1}
$$
In particular a three-point expectation costs $O(R^{-5/3})$ by the rough replacement, $H_1=0$ and $E|X|^3\le(EX^2)^{5/6}(EX^8)^{1/6}$. Hence (1) at $k=2$ and diagonal absorption improve $|H_2|+E X^2$ to $O(R^{-11/3})$. The same interpolation now puts the third moment below $O(R^{-2})$, and the rough replacement still costs $O(R^{-2})$. A further use of (1) and absorption gives $|H_2|+E X^2\le C R^{-4}$.

Now for $j=3,5,7$,
$$
 E|X|^j\le (EX^2)^{1/2}(E|X|^{2j-2})^{1/2}\le C R^{-2}.
$$
Expand odd point products into Wick products, use rough replacement in those products and undo their smooth subtractions. Each smooth contraction costs $O(R^{-4})$ and the other smooth variables cost bounded moments. Thus all the required odd raw point expectations through seven are $O(R^{-2})$. Apply (1) to orders four and six. In both cases the diagonal absorption of PS221 §4 works with $D_k=R^{-4}$. At order six the proof of (8) there and the passage from the Wick difference to its raw moment use only the cost $O_\delta(R^{-4})$ of one contraction and bounded moments for the rest. In (9) there take $f(v)=v^3$. Indeed
$$
  2E|U|^6\le E|U^3-V^3|^2
      \le C(E|U-V|^6)^{1/3}(E|U|^6)^{2/3}
$$
by reflection and Hölder. The six differences of coefficients still produce the factor $C\delta^6$ on the diagonal to absorb. Thus
$$
 |H_2|+|H_4|+|H_6|\le C R^{-4},\qquad
              E X^2+E X^4+E X^6\le C R^{-4}.                      \tag{2}
$$
The point entries in (2) allow any colors, orientations and coinciding bases.

## 2. Keeping track of the three-point positions

Use sup distances in four dimensions and the functions
$$
 K(v)=(1+|v|)^{-3},\quad L(v)=(1+|v|)^{-4},\quad
                         J_2(v)=(1+|v|)^{-2}.
$$
All have bounded sums on any single coordinate segment, uniformly in its translate. As in PS221a, the transferred Green difference is dominated by $C K$ and a free pair by $C L$. We also use
$$
 K*L\le C J_2,\quad
 \sup_x(K*J_2)(x)<\infty,\quad
                  \sup_x\sum_b|a_R(b)|J_2(b-x)\le C R^{-2}.         \tag{3}
$$
For the first split at half the distance $d$ of the two centers. The two near regions cost $O((1+d)^{-3}\log(2+d))$ by shell counting. In the remaining region the part within twice $d$ of either center costs $O((1+d)^{-3})$, and the farther shells are summable with the same cost. The second estimate follows by Hölder with exponents $5/3,5/2$. The third uses $\|a_R\|_\infty\le C R^{-4}$ from [MC218 (6)](match218.md) and its annulus proof, counting within distance $R$ and using the first norm beyond.

The $H_5$ replacement error at radius $R$ is $O(R^{-6})$. For $H_3$ a replacement in the first point $x$, keeping the other two bases $b,c$, costs at most
$$
              C R^{-6}+C\epsilon\{J_2(x-b)+J_2(x-c)+J_2(b-c)\}.    \tag{4}
$$
Indeed at first order expand the extra monomial against the untouched Wick block by contractions leaving one Wick polynomial. No pair internal to the untouched block is allowed. Every nonempty remainder costs $O(R^{-4})$ by (2), hence $O(\epsilon R^2 R^{-4})$ after integration. At second order use [PS221a, The fourth slots](matching221_extra.md) for the expansion of the local equations themselves. All terms have odd degree through seven, with coefficient sum $O(R^2)$, hence total cost $O(\epsilon^2 R^3 R^{-2})$. The remaining error is $O(\epsilon^3 R^4)$. These costs are $O(R^{-6})$ or smaller.

Only $H_3$ can have a full contraction at first order. At equation site $z$ one field in each quadratic term is local to $z$ and the other is local or summed along a bounded number of coordinate segments of total length $O(R)$. Sum the nonlocal contraction on its segments first. The local one leaves $L(z-b)$ or $L(z-c)$ up to a constant. Convolution with $K(z-x)$ gives the first two profiles in (4). A direct derivative on the face at $b$ occurs only on the four incident links. Its possibly extended linear factor is again summed against one fixed contraction. For the derivative of its frame the field at $b$ pairs with $c$, hence costs $C L(b-c)$ times the sum of $K(z-x)$ along the path to $b$. This gives the third profile. The same bounds hold with $b,c$ exchanged.

Suppose $E X^4\le C R^{-d}$ with $4\le d\le8$. Smoothing all five slots, using $E|X|^5\le(E X^4)^{5/6}(E|X|^{10})^{1/6}$, gives
$$
                    |H_5|\le C(R^{-6}+R^{-5d/6}).                  \tag{5}
$$
A smooth pair costs $O(R^{-4})$ and a remaining raw triple costs $O(R^{-4})$ by (2) and Cauchy. After reaching $d=8$, the smooth raw triple instead costs $O(R^{-6})$ by the second and fourth moments. Smoothing all three slots in (4), with the last estimate of (3) on each previously averaged position, then gives
$$
 |H_3(x,b,c)|\le C R^{-6}+C\epsilon\{J_2(x-b)+J_2(x-c)+J_2(b-c)\}.
                                                                        \tag{6}
$$
Only (5) is used to reach $d=8$.

## 3. Fourth moments with a common color

In the replacement of a fourth slot all terms beyond first order cost $O(R^{-8})$ after summation. The remainder is $O(\epsilon^3 R^4)$. In the second-order terms, nonempty even Wick remainders cost $O(\epsilon^2 R^3 R^{-4})$ by (2). In a complete contraction each field from the cubic term is paired to a separate fixed slot. At least one field is local to the equation site $z$. Indeed the force is linear in the imaginary face with a transported generator, and each imaginary cube term contains an imaginary face. Each summed field carries its own segment index as in PS221a. Drop ordering restrictions, bound repeated indices by unrestricted sums and use the segment sums of $L$. The local pair leaves a factor $C L(z-b)$ at one fixed slot $b$, so (3) bounds the Green sum. A direct differentiated face at second order only occurs at one of its four links, and the frame derivative has no second order. Thus the complete contractions cost $O(\epsilon^2)$.

For the first-order terms call the varying color $\alpha$. Every quadratic force or Bianchi term has its two fields coupled by the imaginary quaternion cross product, with output $\alpha$, up to sign and scalar factors. This follows from the commutator in a conjugation, or the imaginary part of the product of two imaginary quaternions. Consequently:

* A contraction between those two fields vanishes by color diagonality. Neither field can pair with color $\alpha$.
* For a derivative in color $\alpha$ the first-order error on a slot of that same color is zero. The generator correction, the imaginary part of its product with a field and the frame commutator are perpendicular to $\alpha$.

If all four colors agree, only $H_5$ remains at first order. The replacement error is therefore $O(R^{-8}+R^{-2-5d/6})$. Apply [PS221 §4](matching221.md) on this single color for every orientation. All second moment inputs are already available from (2). The argument for the diagonal only uses entries of that same color, and gives $E X^4\le C R^{-d'}$ with $d'=\min(8,2+5d/6)$. Starting from $4$, the successive exponents are $16/3,58/9,199/27,8$. This proves (6), $|H_5|\le C R^{-6}$ and the needed fourth moments of all individual smooth components. The common-color point entries of $H_4$ are $O(R^{-8})$.

## 4. A pair of one color and a pair of another

The required estimate for the remaining terms of [PS221 (11)](matching221.md) is
$$
 |H_4(p,p,q,q)|\le C(R^{-8}+R^{-7}(1+t)^{-2}),                      \tag{7}
$$
where the two faces are incident at sites separated axially by $4\le t\le R$ and the component colors differ. In particular the extra term is at most $C t^{-4}R^{-4}$ in this range.

Replace the four slots in succession by their averages at radius $R$. At a given step let the varying point be $x$ of color $\alpha$. The first-order terms with $H_5$ cost $O(R^{-8})$, and all higher terms have already been bounded. The only possible single contraction of a quadratic term is with a slot $a$ of the opposite color. The other two positions $b,c$ in the remaining triple therefore come one from each original pair. Double contractions leave $H_1=0$. A differentiated slot giving a first-order error must likewise be of the opposite color and leaves the same two types of positions. We bound the error of this step on point slots by
$$
                         C(R^{-8}+R^{-7}J_2(b-c))                  \tag{8}
$$
summed over the finitely many choices of the opposite slot.

Here is the accounting. Write $\Gamma(z)$ for any of the bounded unions of coordinate segments arising from the equation at $z$, including bounded local lists as degenerate segments. The absolute multiplicity of each summand is bounded by a constant by the rooted-link recursion in PS221 §3.

1. Pair the local field with $a$. We must sum, up to constants and fixed lattice shifts,
$$
 \epsilon\sum_z K(z-x)L(z-a)
                    \sum_{s\in\Gamma(z)}|H_3(s,b,c)|.
$$
By (6) and segment summability, the inner sum is at most $C[R^{-5}+\epsilon(1+R J_2(b-c))]$. The outer convolution is bounded by (3). This gives (8). A uniform bound $O(\epsilon)$ on the triple alone would lose an entire factor $R$ here.

2. Pair the field on the segment with $a$. The sum of $L(s-a)$ along it is bounded, leaving at most
$$
                C\epsilon\sum_z K(z-x)|H_3(z,b,c)|.
$$
The sum is confined to a cube of radius $O(R)$. Use (6), the second inequality in (3) and the bound $C R$ on the truncated sum of $K$. This also gives (8).

3. A direct derivative on the opposite face $a$ has only four possible edges. Sum the remaining triple on its segments as in item 1. For a frame derivative on that face the triple is at $a,b,c$ and the Green weight is summed on the path to $a$. Its sum is bounded and the triple costs $O(R^{-4})$ by (6), proving the same estimate.

The error for the current step is averaged with the absolute values of weights on slots already smoothed. These weights have bounded first norm. If neither $b$ nor $c$ has yet been smoothed, then $J_2(b-c)\le C(1+t)^{-2}$ by the original bases. Otherwise integrate in a previously smoothed one of these two slots using (3), obtaining $O(R^{-2})$. In particular coincidences introduced by smoothing do not invalidate (7). Once all slots have been replaced, Hölder with the individual fourth moment bounds gives $O(R^{-8})$ for the raw fourth moment. The smooth Wick subtractions cost the same order by (2). This proves (7).

Use [PS221 §6](matching221.md) with (2) here for its $H_2$ term and (7) here for its mixed fourth term. The point-length correction now costs $O(\epsilon^2)=O(R^{-8})$, including in the covariance. The proof of the positive-band mass and the ratio bound is unchanged. The stronger intermediate bound on all placements of mixed colors was unnecessary.

**Scope and checks.** This is a local argument at fixed cutoff before refinement. It still permits a vanishing ratio at extra times of order $m$ for $\beta_m\asymp\log m$. The second-order local field, absence of contractions on identical colors and the three profiles in (6) require direct review. The [PS221 controls](matching221.py) address the preceding local algebra and spectral consequences only. No independent or formal verification.

The [finite power checks](point221.py) test the color restriction, both iterations of exponents and the need for the spatial factor in the final mixed remainder. The analytic Green sums and all limiting assertions remain working arguments.
