# ER78. A clean exterior beyond a missing annulus

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. [Search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round78.md). Working proof on [MR78](reveal78.md), [TR78](trace78.md), [WD78](width78.md) and [two-slab][two] (506), (512)–(514), (698)–(701), (708), (823)–(825), (1070), (1074). Independent verification open.

## 1. Two scales for the exterior

At fixed Wilson coupling $\beta>0$ use a jointly translation-ergodic infinite Gibbs law. Write $D=Q_n=[-n,n]^3$, $L=2n+1$, $V=L^3$, $A=O_p|_D$ including the mask on the starting plane $X$. Let $Y_R$ be **all** lattice links except those internal to the four-dimensional vertex cube of radius $R$ about zero. In the coplanar version keep just $X|_{Q_R^c}$. Suppose $n\to\infty$, $R-n\to\infty$. Then, with $r(p)=\int_0^p(h-k)$,
$$
 \boxed{\begin{split}
    I(A;Y_R)/V&\longrightarrow r(p) && (R=O(n)),\\
    I(A;Y_R)/V&\le (r(p)-(\log\log R)/(4V))_++o(1)
                                          &&\text{in general}.
 \end{split}}                                                     \tag{1}
$$
In the first line one can discard **all** distant links except the coplanar ones, or except a separating shell in four dimensions. The constants in the second line refer to the order of limits in this note. The gap between the two radii is large.

For $R=O(n)$, use a fixed larger concentric spatial cube of side $K L$ past $R$ and write $B$ for its spatial exterior. By (823) and (737),
$$
 I(X|_D;X|_{D^c}\mid B)=o(V),\qquad
 I(X|_D;Y_R\mid B)=o(V).
$$
Processing the first slot by the independent mask preserves both upper bounds. Thus $I(A;B)/V\to r(p)$ by MR78 (4), and $B$ is in either exterior. A shell separating the interior from the rest in the finite Gibbs rule is sufficient for the four-dimensional exterior. For any $R-n\to\infty$ keep $K=3$ and add $B$ to obtain the upper $r(p)+o(1)$, even if $B$ is no longer contained in $Y_R$. Therefore we need only prove the second line on subsequences with $V=O(\log\log R)$.

## 2. Using the past before moving to the exterior

Here are the size details needed for (701). Put $M=\log R$, $a=\lfloor M^\gamma\rfloor$ for fixed $0<\gamma<1/8$ and $b=n+2=O((\log M)^{1/3}+1)$. With $W$ all the internal links of the radius-$b$ cube, the comparison through (701) gives a record $Y'$ of the same law as $Y_R$ and a past $\mathcal P$ through time $-a$ such that
$$
 W\ \perp\ Y'\mid\mathcal P,\qquad
 d_{\rm TV}\big({\cal L}(W,Y_R),{\cal L}(W,Y')\big)
                                           \le C R^{-c_\gamma}.    \tag{2}
$$
We use only the infinite-lattice comparison with the past retained. Here the near radius is allowed to grow, so invoking the fixed-radius conclusion of (695) directly would be insufficient.

Specifically, use (699) at one center with $w=a+b+2$, block side $l$ an odd integer of order $C_0(w^2\log(2+M)+b+1)$. The disjoint block count gives $I(\text{block};Y_R\mid\mathcal P)\le C\beta l^3/R$ after translation. Resample $Y'$ given this past independently of all else. The starting log norm for the signed comparison at width one in (700) is at most $C\beta l^3+\tfrac14\log(\beta l^3/R)+O(1)\le-cM$. The entire inversion to width $w$ uses radii at most $b+2+\lceil C_1w^2\log(2+M)\rceil$ and widths at most $2w$. Choose $C_0$ large after $C_1$. The strips, all needed neighbors and the translated exterior have precisely the separation of (701). For the additional sizes here,
$$
       (1+\beta)w^2 l^3=O_\beta(M^{8\gamma}\log^3(2+M))
                                              \le M^{1-\eta}
$$
for some $\eta>0$, as required in (506), (698). The upper log norms are $O_\beta(w l^3)=o(M)$ by finite energy. In (512)–(514) with the exterior variable retained as in (701), the width walk has probability at least $1/4$ of hitting the initial width within the stated radius budget, and total additive error $O_\beta(w^2 l^3\log(2+M))=o(M)$. The final signed norm is therefore at most $e^{-c_\gamma M}$. The strip ends at time $b+1$ and starts at $-a-1$, hence contains $W$. This proves (2) on the indicated inversion inputs, with no finite-torus removal of the past.

Project to $A$ with independent coins. Both actual and resampled pair densities relative to the common product of marginals lie in $[e^{-72\beta V},e^{72\beta V}]$, by the local Gibbs bound and by averaging given the disjoint past for the resampled law. The derivative of $x\log x$ on this interval has magnitude at most $1+72\beta V$. Hence
$$
       I(A;Y_R)\le I(A;Y')+O_\beta(VR^{-c_\gamma})
                 \le I(A;X_{-a})+O_\beta(VR^{-c_\gamma}) .         \tag{3}
$$
The second inequality uses (708) at the **whole** plane. By MR78 (1) this gives the second line of (1) with $2\gamma$ in place of $1/4$. On sequences with $\log\log R/V$ bounded, increase $\gamma$ to $1/8$ after taking the upper limit. If the ratio tends to infinity, any fixed positive $\gamma$ suffices. Subsequence selection covers all cases.

## 3. The advantage at a single site

For almost every $0<p<1$ and every $Z\in L^2(X,\text{mask})$,
$$
 E(Z\mid O_p|_{Q_n},Y_R)\longrightarrow
 \begin{cases}
 E(Z\mid C_p), & R=O(n),\\
 E(Z\mid O_p), & \limsup 4r(p)V/\log\log R<1 ,
 \end{cases}                                                       \tag{4}
$$
in mean square, with $R-n\to\infty$ as above. Either version of $Y_R$ works. Independent mask bits can all be disclosed.

For the first line use initially just the coplanar exterior, forcing the origin missing. Write $b_{n,R}$ for the resulting conditional entropy of the origin triple. With $k$ as in WD78,
$$
             b_{n,R}\ge H(W_0\mid O_p, X|_{Q_R^c})\to k(p)
$$
as the clean exteriors decrease, where $W_0$ is now the one triple. In the opposite direction expand the first line of (1) at reveal probability one on a centered starting cube of radius $m=\lfloor n/3\rfloor$ against the coplanar exterior of radius $R+2m$. In each translated summand both the starting observation and that exterior are contained in the target readings. Thus
$$
    \int_0^1 b_{n,R}(u)\,du
       \le |Q_m|^{-1} H(X|_{Q_m}\mid X|_{Q_{R+2m}^c})
       \longrightarrow h_3(X)-s=\int_0^1 k.
$$
Boundedness and the lower comparison give integral convergence of the absolute difference. For the full exterior, any extra gain beyond the coplanar lower comparison tends to zero. Indeed first keep $O_p$ and $X|_{Q_d^c}$ for fixed $d$ with $R>d$. Adding the four-dimensional exterior to these data costs at most $I(X|_{Q_d};Y_R\mid X|_{Q_d^c})\to0$ by (824) and the information chain with the independent mask. These enlarged data include the target readings. Then take $d\to\infty$. This gives the same lower limit and integral convergence for the full exterior.

For the second line at $r(p)>0$, enlarge the starting side by a fixed factor slightly above one and the reveal probability to $p'>p$ as in MR78 §2. Use the second line of (1) on that cube with the full exterior of radius $R-2L$ to allow translations. For each translated interior site fitting $Q_n$ this exterior includes the desired one in site coordinates. The ordered information sum therefore bounds a fixed positive fraction times the integral through $p'$ of $h-b_{n,R}$ as in WD78 (3). The negative part is bounded by the error from using the starting cube alone. The enlargement leaves the strict inequality intact, so the integral of the absolute difference tends to zero. If $r(p)=0$ and $h,k$ are continuous there, $h(p)=k(p)$ and the lower comparison from the previous paragraph suffices.

Pass to continuity points by monotonicity, and to finite patterns as in WD78 §5. For clarity in the first line, the coplanar posterior and the target posterior are compared through the larger field $O_p\vee X|_{Q_R^c}$, whose limiting projection is onto $C_p$. The full posterior differs from the coplanar one by an entropy cost tending to zero. Fixed translations can be sandwiched by changing the radii by constants. For the second line use the smaller field of starting observations in $Q_n$. This proves (4). There is no exchange of a limit at fixed $n$ with an increasing annulus.

## 4. Few starting readings

In the same ergodic state, for $0<\epsilon<1/4$ and small $p>0$,
$$
 \boxed{\quad
 h(p)-k(p)\le C_{\beta,\epsilon}p^2(\log(1/p))^{-1/4+\epsilon},
 \qquad
 r(p)\le C_{\beta,\epsilon}p^3(\log(1/p))^{-1/4+\epsilon} .
 \quad}                                                          \tag{5}
$$
Here the constants may change at each use. The upper bound concerns the **gain from the tail**. The entropy of the local observations alone also sees ordinary plaquettes.

First, for a fixed spatial patch $P$ of triples about the origin,
$$
 I(P;Y_R)\le C_{\beta,P,\epsilon}(\log R)^{-1/4+\epsilon}.          \tag{6}
$$
Use (3) with no mask and fixed cube containing $P$. For that cube the likelihood operator from $X_{-a}$ into the cube has centered squared operator norm at most $C_P/a^2$ by TR78 (5). Its centered squared Hilbert–Schmidt norm bounds the information by $\log x\le x-1$. To pass between the norms, the conditional Haar density on the cube given $X_{-a}$ is a mixture of normalized exponentials of bounded polynomials of degree at most four in the real quaternion coordinates. Indeed condition first on every other link. The incident exponent is uniformly bounded at fixed cube and coupling and the normalization is bounded away from zero. Taylor polynomials of order $\lceil\log a\rceil$ in this exponent therefore approximate the density uniformly to $O_{\beta,P}(a^{-3})$ for large $a$, by the factorial remainder. Divide by the fixed marginal Haar density bounded away from zero, and include the constant. The resulting subspace has dimension at most $C_P(1+\log a)^{d_P}$ for a fixed integer $d_P$, by counting monomials. Orthogonal projection there costs at most this dimension times the squared operator bound. The remaining squared norm is $O_{\beta,P}(a^{-6})$ by integrating the approximation error. Choose $\gamma$ sufficiently close to $1/8$ in (3). This proves (6).

Omit the origin and take $R=\lfloor p^{-1/12}\rfloor$. The probability of at least three selected bases in $Q_R$ is at most $C p^3 R^9\le C p^{9/4}$. Pay the one-triple entropy bound there. Otherwise the selected links inside are at most two three-edge stars. Condition also on the entire clean spatial exterior. Unless a path of those stars connects two of the four origin-star vertices, the three origin links have independent Haar law given all these readings. Indeed each component meeting the origin star lies strictly in the interior. A gauge change at its marked vertex can be continued along a spanning tree to fix the observed edges. A pair of distinct positive stars shares at most one vertex, so there are no cycles in their union. Equivalently first fix the observed forest by gauge and integrate the independent vertex gauges of its components. The latter justification can be obtained by applying independent Haar vertex changes to the finite affected components before conditioning on the changed observations. Given the original links and the transformed tree edges the root gauges stay independent Haar. Distinct marked components therefore give exactly the product law on the origin star.

A single other positive star cannot contain two of these marked vertices. The marked set is $\{0,e_1,e_2,e_3\}$ and every nonzero ordered difference occurs once, so a nontrivial translate meets it at most once. A connecting path thus requires **two** selected bases, both in a fixed neighborhood of zero since each star has diameter at most two in graph distance. There are only a bounded number of candidate pairs, of total probability at most $C p^2$. Given any such mask with inside readings $T$, the gain from adjoining the relative tail to the observations is at most
$$
           I(W_0; X|_{Q_R^c}\mid T)
              \le I((W_0,T);Y_R).
$$
For the first bound keep $T$ in the first conditioning and enlarge the second to the entire clean exterior. The mask is independent. All the displayed near links belong to a fixed patch so (6) applies. Summing proves the first part of (5), then integrate for the second.

Thus the coefficient in the starting-volume lower bound of MR78 for sparse observations, when an advantage exists, is at least of order $p^{-3}(\log(1/p))^{1/4-\epsilon}$. The distance limit here is taken for each fixed $p$. These estimates do not show that the gain vanishes at any fixed interior reveal probability. Even a strictly positive curve of sufficiently small amplitude supported in a middle interval is consistent with the endpoint bounds alone.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
