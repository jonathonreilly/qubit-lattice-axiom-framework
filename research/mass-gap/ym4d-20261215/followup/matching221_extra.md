# PS221a. Counting the contractions on the coordinate segments

27 December 2026 UTC. Working extension of [PS221](matching221.md), given its local inputs and §4. The estimates (1)–(3) and (10) there hold with $R=\lfloor\beta^{1/10}\rfloor$ as well. Here is a replacement for §5. Use $\epsilon\le R^{-5}$. All cubes can be enlarged by fixed factors as in §2.

First (4), (6) and (7) there give $|H_2|\le C R^{-3}$ and the same second moment bound for each smoothed component $X$ at radius $R$. The raw odd point products of lengths three and five are $O(R^{-3/2})$ by the first interpolation of §5, including smoothing cost $O(R^{-3})$. Estimate (5) holds also at $k=2$, since the same first-order terms then have degrees one or three. Thus the replacement errors for $k=2,4$ are now $O(R^{-9/2})$. First apply (7) at $k=2$, then at $k=4$, to give
$$
 |H_2|+E X^2\le C R^{-4},\qquad |H_4|+E X^4\le C R^{-9/2}.
$$
We also have $|H_6|\le C R^{-2}$. Use (4), (6) to smooth all six slots and $E|X|^6\le(E|X|^2 E|X|^{10})^{1/2}$. Every smooth contraction costs $O(R^{-4})$.

## The odd slots

We claim the replacement error for $H_3,H_5$ is $O(R^{-5})$. Use the same first-order expansions of §3. Terms beyond first order already cost $O(\epsilon^2 R^3)$ after Green summation. In a first-order expectation expand by Wick contractions leaving a single Wick polynomial, allowing all pairs except internal pairs in the untouched Wick block. Every nonempty remainder costs $O(R^{-2})$ by the even bounds just obtained, including the case of coinciding positions. Its total cost is $O(\epsilon R^2 R^{-2})$. For $H_5$ there is no complete contraction. The two fields from the force or Bianchi error cannot exhaust the untouched block of four. One from a differentiated slot cannot exhaust the block of three.

For $H_3$ write $z$ for the varying location of the equation, $q,r$ for the other two points, and let
$$
 K(z)=(1+|z|)^{-3},\qquad L(z)=(1+|z|)^{-4}.
$$
The one-difference Green weight is bounded by $C K(z-x)$ for the point $x$ being replaced. The free contraction of two points is bounded by $C L$ at their difference. Each function has bounded sum on any coordinate segment, uniformly in its translate. The quadratic Bianchi or force term has one face within bounded distance of $z$ and the other either local or summed on a bounded number of coordinate segments of total length $O(R)$. This is exactly the rooted link recursion of §3, moving a single link in one later coordinate at a time. Complete contraction hits each of $q,r$ once. Summing over the segments first leaves at most $C(L(z-q)+L(z-r))$. The Green sum is uniformly bounded by Cauchy since $K,L\in\ell^2$. A differentiated face at $q$ contributes directly on its four links and then the same segment bound applies. The frame derivative occurs only along the path to $q$, with bounded coefficient and one field at $q$. Sum $K$ on that path. The same argument applies at $r$. Thus the full contraction costs $O(\epsilon)$ after summation, proving the claim.

## The fourth slots

For the fourth replacement we need one more order. In the two expansions of §3 and in the Bianchi error keep the coefficient of $\epsilon^2$. It is cubic for the force and Bianchi terms, quadratic for the derivative of a slot. The new remainders cost $O_{L^p}(\epsilon^3 R^3)$ before summation for every fixed finite $p$. Here are details of both the order and the support.

In each rooted face use $q=1-\epsilon^2 |F|^2/2-(1-q)^2/2$. The last term costs $O_{L^p}(\epsilon^4)$. In a prefix of boundedly many rooted links use their ordered face products. The second coefficient comes from one quadratic face correction or two ordered linear factors. The error after extracting terms through two chord differences is bounded by the sum of products of three chord norms over ordered triples, by expanding with unit remainders. Replacing the retained chord differences by their linear and quadratic pieces adds $O_{L^p}(\epsilon^3 R^3)$. In a conjugated imaginary face or generator this gives the same orders by multiplication. For the cube product after division by $\epsilon$, the purely scalar part has no imaginary contribution. A term with one imaginary face uses the conjugation through second order, two such faces use it through first order, and three use the leading term. The direct differentiated face needs the generator through second order and the displayed face expansion. Its frame derivative is already exactly the linear commutator. Thus the coefficient first norm at second order is $O(R^2)$. Each summation index comes with its own field on one of the bounded number of coordinate segments. Two such indices can be ordered or equal. Unsummed fields are local to the corresponding face or edge.

The expectation for this coefficient pairs a cubic term against the untouched Wick block of three, or a quadratic against the block of two. A nonempty Wick remainder costs $O(R^{-2})$ as above. If fully contracted, each summed field is paired with one fixed slot of the untouched block. Dropping order restrictions and summing each $L$ along a segment bounds the complete contraction by a constant. For coincident indices either keep one factor bounded or enlarge the sum to two independent indices. Thus the second-order cost after Green summation is $O(\epsilon^2 R(1+R^2 R^{-2}))$. The higher remainder costs $O(\epsilon^3 R^4)$. Both are $O(R^{-9})$.

Finally if $E X^4\le C R^{-d}$, the raw odd point expectations through degree five are bounded by
$$
 C(R^{-5}+R^{-(4+d)/2}+R^{-5d/6}).
$$
Indeed use the odd replacement just proved. In a smooth odd product a single free contraction costs $O(R^{-4})$ times a vanishing first moment or a three-slot expectation bounded by Hölder from the second and fourth moments. The third moment costs $(E X^2 E X^4)^{1/2}$ and the fifth costs $(E X^4)^{5/6}(E X^{10})^{1/6}$. Undoing point contractions only adds lower odd orders. The first-order fourth replacement costs $\epsilon R^2$ times this bound. Starting at $d=9/2$, (7) now gives $d=27/4$ and then $d=8$. This proves (10) at the larger radius. The point length error $O(\epsilon^2)$ in §6 remains smaller than $R^{-8}$.

This extension has no separate numerical verification. In particular the path count and diagonal moments require direct review. The length scale is still a power of the inverse coupling. The fixed physical ratio at logarithmic running is open.
